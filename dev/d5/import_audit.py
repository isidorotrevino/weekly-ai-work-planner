# SPDX-License-Identifier: GPL-3.0-only
"""Read-only post-commit verification of an explicitly approved private D2 plan."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
from dev.d5 import database as db
from dev.d5.requirement_import import plan_digest
from testing.D5.import_contract import _uuid
from testing.D5.import_reconstruction import canonical


def require(condition, category):
    if not condition:
        raise ValueError('IMPORT_AUDIT_' + category)


def check(plan, snapshot):
    """Compare persisted values, not just receipt counters. Never grants admission."""
    project = plan['project']
    require(project.get('status') == 'PAUSED' and project.get('workflow_type') == 'DRIVE_PLANE'
            and plan['scope'].get('Plane_dispatch_permitted') is False
            and plan['scope'].get('operations_permitted') is False, 'PLAN_SCOPE')
    actual = snapshot['project']
    require(isinstance(actual, dict), 'PROJECT_MISSING')
    require(canonical({k:actual.get(k) for k in project}) == canonical(project), 'PROJECT_MISMATCH')
    require(type(actual.get('row_version')) is int and actual['row_version'] == 0
            and actual.get('priority_weight_override') is None, 'PROJECT_CONTROL_FIELDS')
    sources = plan['sources']
    requirements = plan['requirements']
    for key, count in [('documents',3), ('revisions',3), ('blobs',3), ('requirements',6), ('links',7), ('intents',6)]:
        require(isinstance(snapshot.get(key), list) and len(snapshot[key]) == count, 'CARDINALITY')
    require({x['id'] for x in snapshot['documents']} == {s['document_id'] for s in sources}, 'DOCUMENT_IDS')
    require({x['id'] for x in snapshot['revisions']} == {s['revision_id'] for s in sources}, 'REVISION_IDS')
    require({x['sha256'] for x in snapshot['blobs']} == {s['sha256'] for s in sources}, 'BLOB_IDS')
    for source in sources:
        document = next(x for x in snapshot['documents'] if x['id'] == source['document_id'])
        require(document['project_id'] == project['id'] and document['source_type'] == 'GOOGLE_DRIVE'
                and document['source_uri'] == source['source_uri'] and document['current_revision_id'] is None, 'DOCUMENT_VALUES')
        revision = next(x for x in snapshot['revisions'] if x['id'] == source['revision_id'])
        require(revision['document_id'] == source['document_id'] and revision['sha256'] == source['sha256']
                and revision['content_ref'] == source['content_ref'] and revision['external_revision'] is None, 'REVISION_VALUES')
        blob = next(x for x in snapshot['blobs'] if x['sha256'] == source['sha256'])
        stored = base64.b64decode(''.join(blob['bytes_base64'].split()), validate=True)
        require(stored == base64.b64decode(source['bytes_base64'], validate=True)
                and hashlib.sha256(stored).hexdigest() == source['sha256']
                and blob['capture_grade'] == source['capture_grade'], 'CAPTURE_BYTES')
    require({x['id'] for x in snapshot['requirements']} == {r['id'] for r in requirements}, 'REQUIREMENT_IDS')
    require({x['requirement_id'] for x in snapshot['intents']} == {r['id'] for r in requirements}, 'INTENT_IDS')
    expected_links = []
    for wanted in requirements:
        row = next(x for x in snapshot['requirements'] if x['id'] == wanted['id'])
        fields = {'project_id':project['id'], 'requirement_key':wanted['key'], 'title':wanted['title'],
                  'description':wanted['description'], 'status':'DRAFT', 'row_version':0}
        require(canonical({k:row.get(k) for k in fields}) == canonical(fields), 'REQUIREMENT_VALUES')
        intent = next(x for x in snapshot['intents'] if x['requirement_id'] == wanted['id'])
        require(intent['project_id'] == project['id'] and intent['proposal_id'] == plan['proposal_id']
                and intent['state'] == 'BLOCKED_REVIEW' and canonical(intent['payload']) == canonical(wanted['plane_candidate']), 'INTENT_BLOCK_OR_PAYLOAD')
        expected_links.extend(dict(requirement_id=wanted['id'], **link) for link in wanted['links'])
    require(sorted(json.dumps(x, sort_keys=True) for x in snapshot['links'])
            == sorted(json.dumps(x, sort_keys=True) for x in expected_links), 'LINKS_MISMATCH')
    record = snapshot['receipt']
    require(isinstance(record, dict) and record['plan_sha256'] == plan_digest(plan)
            and record['candidate_sha256'] == plan['candidate_sha256']
            and record['project_id'] == project['id'] and record['proposal_id'] == plan['proposal_id'], 'RECEIPT_BINDING')
    expected_receipt = {'status':'DRAFT_IMPORTED_NOT_ADMITTED', 'project_id':project['id'],
                        'proposal_id':plan['proposal_id'], 'plan_sha256':plan_digest(plan), 'sources':3,
                        'requirements':6, 'source_links':7, 'projection_intents':6,
                        'write_permitted':False, 'D5_closed':False}
    require(canonical(record['receipt']) == canonical(expected_receipt), 'RECEIPT_CONTENT')
    require(all(type(value) is int and value == 0 for value in snapshot['business_counts'].values())
            and set(snapshot['business_counts']) == set(BUSINESS_TABLES), 'BUSINESS_SCOPE')
    return {'status':'PERSISTED_DRAFT_LOT_VERIFIED_NOT_ADMITTED', 'sources':3, 'requirements':6,
            'source_links':7, 'capture_blobs':3, 'receipt_verified':True, 'blocked_intents':6,
            'Plane_dispatch_permitted':False, 'D5_closed':False}


BUSINESS_TABLES = ('public.tasks', 'public.operations', 'public.resources', 'd2.accounts',
                   'd2.capacity_limits', 'd2.reservations', 'd2.journal')


def read_snapshot(plan):
    project = _uuid(plan['project']['id'])
    proposal = _uuid(plan['proposal_id'])
    where = "project_id='" + project + "'::uuid AND proposal_id='" + proposal + "'::uuid"
    pins = [s['sha256'] for s in plan['sources']]
    require(all(isinstance(x, str) and len(x) == 64 and all(c in '0123456789abcdef' for c in x) for x in pins), 'CAPTURE_PIN_FORMAT')
    counts = ','.join("'" + name + "',(SELECT count(*) FROM " + name + ')' for name in BUSINESS_TABLES)
    query = """BEGIN ISOLATION LEVEL REPEATABLE READ READ ONLY;
SET LOCAL statement_timeout = '15s';
SELECT json_build_object(
 'project',(SELECT row_to_json(p) FROM public.projects p WHERE id='PROJECT'::uuid),
 'documents',(SELECT json_agg(d) FROM public.source_documents d WHERE project_id='PROJECT'::uuid),
 'revisions',(SELECT json_agg(r) FROM public.source_revisions r JOIN public.source_documents d ON d.id=r.document_id WHERE d.project_id='PROJECT'::uuid),
 'requirements',(SELECT json_agg(r) FROM public.requirements r WHERE project_id='PROJECT'::uuid),
 'links',(SELECT json_agg(s) FROM public.requirement_sources s WHERE project_id='PROJECT'::uuid),
 'blobs',(SELECT json_agg(json_build_object('sha256',sha256,'bytes_base64',encode(bytes,'base64'),'capture_grade',capture_grade)) FROM d5_import.capture_blobs WHERE sha256 IN (PINS)),
 'intents',(SELECT json_agg(i) FROM d5_import.projection_intents i WHERE PAIR),
 'receipt',(SELECT row_to_json(r) FROM d5_import.receipts r WHERE PAIR),
 'business_counts',json_build_object(COUNTS));
ROLLBACK;
"""
    query = query.replace('PROJECT', project).replace('PAIR', where).replace('PINS', ','.join("'"+x+"'" for x in pins)).replace('COUNTS', counts)
    return json.loads(db.sql(query))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--approval', type=Path, required=True)
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text())
        approval = json.loads(args.approval.read_text())
        require(approval.get('plan_sha256') == plan_digest(plan)
                and approval.get('scope') == 'ONLY_THIS_D2_DRAFT_LOT'
                and approval.get('Plane_dispatch_permitted') is False
                and approval.get('admission_granted') is False, 'APPROVAL_PIN')
        print(json.dumps(check(plan, read_snapshot(plan))))
    except (ValueError, KeyError, TypeError, OSError, StopIteration, db.subprocess.SubprocessError):
        parser.exit(1, 'Import audit failed; private values suppressed; no writes or admission\n')


if __name__ == '__main__':
    main()
