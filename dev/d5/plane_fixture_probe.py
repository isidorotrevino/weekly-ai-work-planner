# SPDX-License-Identifier: GPL-3.0-only
"""Bounded synthetic CREATE probe. Requires a separate explicit fixture approval."""
import argparse
import datetime
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import ssl
import threading
import urllib.error
import urllib.parse
import urllib.request
from unittest.mock import patch
import yaml
from dev.d5.requirement_import import plan_digest
from testing.D5.import_contract import _uuid

SOURCE = 'weekly-ai-work-planner-verification'
FIELDS = {'name','description_html','state','external_source','external_id'}


class ProbeFailure(Exception):
    pass


class Guard:
    def __init__(self, plan):
        self.plan = plan
        target = plan['target']
        root = target['base_url'].rstrip('/')
        url = urllib.parse.urlsplit(root)
        if url.scheme != 'https' or not url.hostname or url.username or url.password or url.query or url.fragment:
            raise ProbeFailure('INVALID_TARGET')
        _uuid(target['project_id']); _uuid(target['backlog_state_id'])
        slug = urllib.parse.quote(target['workspace_slug'], safe='')
        self.project = root + '/api/v1/workspaces/' + slug + '/projects/' + target['project_id'] + '/'
        self.collection = self.project + 'work-items/'
        self.body = plan['body']
        if (set(self.body) != FIELDS or self.body['external_source'] != SOURCE
                or not self.body['external_id'].startswith('i405-')
                or self.body['external_id'] in plan['excluded_product_external_ids']
                or not self.body['name'].startswith('d5-fixture: I405 ')
                or self.body['state'] != target['backlog_state_id']
                or plan['product_dispatch_permitted'] is not False):
            raise ProbeFailure('FIXTURE_SCOPE_REQUIRED')
        self.owned = set()
        self.counts = {'GET':0,'POST':0}
        self.lock = threading.Lock()

    def authorize(self, method, url, body):
        parts = urllib.parse.urlsplit(url)
        base = urllib.parse.urlunsplit((parts.scheme,parts.netloc,parts.path,'',''))
        if parts.fragment:
            raise ProbeFailure('FRAGMENT_REJECTED')
        with self.lock:
            if method == 'POST':
                if url != self.collection or body != self.body or self.counts['POST'] >= 2:
                    raise ProbeFailure('POST_SCOPE_OR_BUDGET')
            elif method == 'GET':
                pair = urllib.parse.parse_qs(parts.query)
                preflight = url in (self.project, self.project+'states/?per_page=100')
                detail = base in {self.collection + item + '/' for item in self.owned} and not parts.query
                lookup = (base == self.collection and set(pair) == {'external_id','external_source'}
                          and pair['external_id'] == [self.body['external_id']]
                          and pair['external_source'] == [SOURCE])
                if not (preflight or detail or lookup) or body is not None or self.counts['GET'] >= 6:
                    raise ProbeFailure('GET_SCOPE_OR_BUDGET')
            else:
                raise ProbeFailure('METHOD_NOT_AUTHORIZED')
            self.counts[method] += 1

    def register_created(self, item):
        _uuid(item['id'])
        if (item.get('project') != self.plan['target']['project_id']
                or item.get('external_id') != self.body['external_id']
                or item.get('external_source') != SOURCE
                or item.get('name') != self.body['name']):
            raise ProbeFailure('CREATED_IDENTITY_MISMATCH')
        with self.lock:
            self.owned.add(item['id'])


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class BoundedResponse:
    def __init__(self, response, record, secret, emit=lambda record: None):
        self.response, self.record, self.secret, self.emit = response, record, secret, emit

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.response.close()

    def read(self, size=-1):
        raw = self.response.read(262145 if size < 0 else min(size,262145))
        if len(raw) > 262144:
            raise ProbeFailure('RESPONSE_TOO_LARGE_OUTCOME_UNCONFIRMED')
        if self.secret.encode() in raw:
            raise ProbeFailure('CREDENTIAL_ECHO_BODY_SUPPRESSED')
        self.record['body_sha256'] = hashlib.sha256(raw).hexdigest()
        try:
            self.record['response_json'] = json.loads(raw) if raw else None
        except ValueError:
            self.record['response_json'] = None
        self.emit(self.record)
        return raw


def run(plan, approval, config, helper_path, emit=lambda record: None):
    if (approval.get('plan_sha256') != plan_digest(plan)
            or approval.get('scope') != 'SYNTHETIC_FIXTURES_ONLY'
            or approval.get('fixture_exception_granted') is not True
            or approval.get('product_dispatch_permitted') is not False
            or config['read_only'] is not True or config['test_project_confirmed'] is not True):
        raise ProbeFailure('EXPLICIT_FIXTURE_EXCEPTION_REQUIRED')
    for key in ('base_url','workspace_slug','project_id'):
        if config[key].rstrip('/') != plan['target'][key].rstrip('/'):
            raise ProbeFailure('TARGET_CHANGED')
    if hashlib.sha256(helper_path.read_bytes()).hexdigest() != plan['helper_sha256']:
        raise ProbeFailure('HELPER_CHANGED')
    spec = importlib.util.spec_from_file_location('d5_plane_ticket_transport', helper_path)
    helper = importlib.util.module_from_spec(spec); spec.loader.exec_module(helper)
    secret = Path(config['api_key_file']).read_text().strip()
    if not secret or '\n' in secret:
        raise ProbeFailure('INVALID_CREDENTIAL_FILE')
    guard = Guard(plan)
    network_barrier = threading.Barrier(2)
    records, records_lock, active = [], threading.Lock(), threading.local()
    env_name = 'D5_PLANE_FIXTURE_PROBE_TOKEN'
    old_env = os.environ.get(env_name)
    os.environ[env_name] = secret
    cfg = {'base_url':config['base_url'],'workspace':config['workspace_slug'],'token_env':env_name}

    def opened(request, timeout=30):
        body = json.loads(request.data) if request.data else None
        guard.authorize(request.method,request.full_url,body)
        record = {'operation':active.operation,'method':request.method,'client_attempts':1}
        with records_lock:
            records.append(record)
        active.record = record
        record['started_at_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        emit(dict(record,journal_event='REQUEST_STARTED_BEFORE_NETWORK'))
        opener = urllib.request.build_opener(NoRedirect(),urllib.request.HTTPSHandler(context=ssl.create_default_context()))
        if request.method == 'POST':
            network_barrier.wait(timeout=15)
        try:
            response = opener.open(request,timeout=timeout)
        except urllib.error.HTTPError as error:
            record['http_status'] = error.code
            try:
                raw = BoundedResponse(error,record,secret,emit).read()
            finally:
                error.close()
            raise urllib.error.HTTPError(request.full_url,error.code,'HTTP_ERROR',error.headers,io.BytesIO(raw))
        record['http_status'] = response.status
        record['etag_present'] = response.headers.get('ETag') is not None
        return BoundedResponse(response,record,secret,emit)

    def fail(_):
        raise ProbeFailure('HELPER_REJECTED_REQUEST')

    def call(operation,method,path,body=None):
        active.operation = operation
        active.record = None
        try:
            value = helper.Plane(cfg).call(method,path,body)
            return value, active.record
        except Exception as error:
            if active.record is not None:
                active.record['error_type'] = type(error).__name__
                emit(dict(active.record,journal_event='CLIENT_ERROR_NO_RETRY'))
            return None, active.record

    try:
        with patch.object(helper.urllib.request,'urlopen',opened), patch.object(helper,'die',fail):
            project,_ = call('preflight-project','GET',guard.project)
            states,_ = call('preflight-states','GET',guard.project+'states/?per_page=100')
            states = states.get('results',[]) if isinstance(states,dict) else states
            if not isinstance(project,dict) or project.get('id') != config['project_id']:
                raise ProbeFailure('PROJECT_PREFLIGHT_FAILED')
            if not isinstance(states,list) or not any(s.get('id') == plan['target']['backlog_state_id'] and s.get('group') == 'backlog' for s in states):
                raise ProbeFailure('BACKLOG_PREFLIGHT_FAILED')
            barrier = threading.Barrier(2)
            def create(number):
                barrier.wait(timeout=10)
                return call('create-'+str(number),'POST',guard.collection,deepcopy(plan['body']))
            with ThreadPoolExecutor(max_workers=2) as pool:
                replies = list(pool.map(create,[1,2]))
            for item,record in replies:
                if record and record.get('http_status') == 201 and isinstance(item,dict):
                    guard.register_created(item)
            details = []
            for item_id in sorted(guard.owned):
                item,record = call('read-created','GET',guard.collection+item_id+'/')
                if isinstance(item,dict) and record and record.get('http_status') == 200:
                    guard.register_created(item); details.append(item)
            query = urllib.parse.urlencode({'external_source':SOURCE,'external_id':guard.body['external_id']})
            lookup,lookup_record = call('lookup-correlation','GET',guard.collection+'?'+query)
    finally:
        if old_env is None: os.environ.pop(env_name,None)
        else: os.environ[env_name] = old_env
    distinct = {item['id'] for item in details}
    duplicate = len(distinct) == 2
    return {'schema':'d5.i405.synthetic-create-probe-result.v1','records':records,
            'owned_created_ids':sorted(guard.owned),'verified_details':details,
            'lookup_result':lookup,'request_counts':guard.counts,
            'duplicate_creation_observed':duplicate,
            'creation_HTTP_statuses':[r.get('http_status') for r in records if r['method']=='POST'],
            'lookup_HTTP_status':lookup_record.get('http_status') if lookup_record else None,
            'lookup_confirms_owned_identity':isinstance(lookup,dict) and lookup.get('id') in guard.owned,
            'exact_submitted_HTML_preserved_in_all_verified_items':bool(details) and all(x.get('description_html') == plan['body']['description_html'] for x in details),
            'native_atomic_creation_guarantee_passed':False,
            'cleanup_performed':False,'fixture_records_retained_for_review':len(guard.owned),
            'product_dispatch_permitted':False,'D5_closed':False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan','approval','config','helper','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text()); approval = json.loads(args.approval.read_text())
        if plan.get('runner_sha256') != hashlib.sha256(Path(__file__).read_bytes()).hexdigest():
            raise ProbeFailure('RUNNER_CHANGED')
        journal = args.plan.parent / ('fixture-probe-'+plan_digest(plan)+'.journal')
        if (args.out.exists() or journal.exists() or args.out.parent.stat().st_mode & 0o077
                or args.plan.parent.stat().st_mode & 0o077):
            raise ProbeFailure('NEW_PRIVATE_OUTPUT_AND_UNUSED_PLAN_REQUIRED')
        config = yaml.safe_load(args.config.read_text())['project_integration']['plane']
        log_lock = threading.Lock()
        descriptor = os.open(journal,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
        os.close(descriptor)
        def emit(record):
            with log_lock:
                descriptor = os.open(journal,os.O_WRONLY|os.O_APPEND)
                with os.fdopen(descriptor,'a') as stream:
                    stream.write(json.dumps(record,ensure_ascii=False)+'\n');stream.flush();os.fsync(stream.fileno())
        emit({'journal_event':'FIXTURE_PLAN_APPROVED','plan_sha256':plan_digest(plan),
              'product_dispatch_permitted':False})
        result = run(plan,approval,config,args.helper,emit)
        descriptor = os.open(args.out,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
        with os.fdopen(descriptor,'w') as stream:json.dump(result,stream,ensure_ascii=False,indent=2);stream.write('\n')
        print(json.dumps({k:v for k,v in result.items() if k not in ('records','owned_created_ids','verified_details','lookup_result')}))
    except (Exception, SystemExit) as error:
        parser.exit(1,'Fixture probe stopped; do not retry writes; reconcile private records before proceeding\n')


if __name__ == '__main__':
    main()
