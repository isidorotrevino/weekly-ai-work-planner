# SPDX-License-Identifier: GPL-3.0-only
"""Explicit live tests on an owned synthetic clone; never invoked by unittest."""
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import uuid
from dev.d5 import database as db
from dev.d5.requirement_import import transaction, plan_digest, psql_literal
from dev.d5.test_requirement_import import sample_plan


def main():
    name = 'd5_import_check_' + uuid.uuid4().hex[:8]
    script = Path(__file__).with_name('requirement_import.sql').read_text()
    report = {'schema':'d5.i399.atomic-first-import-live-tests.v1',
              'synthetic_clone_only':True, 'real_candidate_imported':False, 'tests':[]}

    def sql(text):
        return db.compose('exec', '-T', 'db', 'psql', '-X', '-qAt', '-U', 'd5_owner',
                          '-d', name, '-v', 'ON_ERROR_STOP=1', input=text)

    def apply(plan):
        return json.loads(sql(transaction(plan, approved_digest=plan_digest(plan), sql_template=script)))

    def counts():
        return json.loads(sql("""SELECT json_build_object(
 'projects',(SELECT count(*) FROM public.projects),'sources',(SELECT count(*) FROM public.source_documents),
 'requirements',(SELECT count(*) FROM public.requirements),'links',(SELECT count(*) FROM public.requirement_sources));"""))

    def reject(plan, message):
        try:
            apply(plan)
        except subprocess.CalledProcessError as error:
            assert message in error.stderr
        else:
            raise AssertionError('Expected rejected synthetic import')

    empty = db.sql('SELECT (SELECT count(*) FROM public.projects)+(SELECT count(*) FROM public.source_documents)+(SELECT count(*) FROM public.requirements);')
    if empty.strip() != '0':
        raise ValueError('LIVE_TEST_REQUIRES_EMPTY_DEVELOPMENT_TARGET')
    created = False
    try:
        db.sql('CREATE DATABASE ' + name + ' TEMPLATE planner_d5;')
        created = True
        bad = sample_plan()
        bad['requirements'][-1]['links'][0]['revision_id'] = str(uuid.uuid4())
        reject(bad, 'foreign key constraint')
        assert all(v == 0 for v in counts().values())
        assert sql("SELECT to_regnamespace('d5_import') IS NULL;").strip() == 't'
        report['tests'].append('LATE_FOREIGN_KEY_FAILURE_ROLLS_BACK_SCHEMA_BLOBS_PROJECT_AND_DRAFTS')

        malformed = sample_plan()
        malformed['requirements'] = None
        reject(malformed, 'CLOSED_DRAFT_IMPORT_SCOPE_REQUIRED')
        assert all(v == 0 for v in counts().values())
        report['tests'].append('JSON_NULL_BATCH_REJECTED_WITHOUT_FALSE_SUCCESS_RECEIPT')

        plan = sample_plan()
        with ThreadPoolExecutor(max_workers=3) as pool:
            receipts = list(pool.map(lambda _: apply(plan), range(3)))
        assert receipts[0] == receipts[1] == receipts[2]
        expected = {'projects':1, 'sources':3, 'requirements':6, 'links':7}
        assert counts() == expected
        report['tests'].append('THREE_CONCURRENT_FIRST_CALLS_ONE_IMPORT_IDENTICAL_RECEIPT')

        data = json.loads(sql("""SELECT json_build_object(
 'blobs',(SELECT count(*) FROM d5_import.capture_blobs),
 'intents',(SELECT count(*) FROM d5_import.projection_intents WHERE state='BLOCKED_REVIEW'),
 'receipts',(SELECT count(*) FROM d5_import.receipts),'tasks',(SELECT count(*) FROM public.tasks),
 'operations',(SELECT count(*) FROM public.operations),'accounts',(SELECT count(*) FROM d2.accounts));"""))
        assert data == {'blobs':3, 'intents':6, 'receipts':1, 'tasks':0, 'operations':0, 'accounts':0}
        report['tests'].append('DURABLE_BYTES_AND_SIX_BLOCKED_INTENTS_WITHOUT_TASKS_OPERATIONS_OR_QUOTAS')

        # Reconcile a hypothetical lost response; this is not a crash experiment.
        recovered = json.loads(sql("SELECT receipt FROM d5_import.receipts WHERE plan_sha256='" + plan_digest(plan) + "';"))
        assert recovered == receipts[0]
        report['tests'].append('RECEIPT_LOOKUP_RECOVERS_CONFIRMED_RESULT_WITHOUT_DISPATCH_OR_REPLAY')
        changed = deepcopy(plan)
        changed['project']['name'] = 'Different payload'
        reject(changed, 'IDEMPOTENCY_PAYLOAD_CONFLICT')
        assert counts() == expected
        report['tests'].append('SAME_ID_DIFFERENT_PAYLOAD_REJECTED_WITHOUT_CHANGES')

        another = deepcopy(plan)
        another['proposal_id'] = str(uuid.uuid4())
        another['project']['id'] = str(uuid.uuid4())
        reject(another, 'FIRST_IMPORT_TARGET_NOT_EMPTY')
        report['tests'].append('NEW_PROPOSAL_CANNOT_ADOPT_EXISTING_PROJECT_OR_SOURCE_ALIAS')
        value = "apostrophe' and backslash\\ plus SQL-looking ; SELECT 1;"
        roundtrip = sql('\\set value ' + psql_literal(value) + "\nSELECT json_build_object('value', :'value');")
        assert json.loads(roundtrip)['value'] == value
        report['tests'].append('PSQL_QUOTING_ROUNDTRIP_PRESERVES_LITERAL_WITHOUT_EXECUTION')
        report.update(counts_after_import=data, passed=len(report['tests']))
    finally:
        if created:
            db.sql('DROP DATABASE ' + name + ';')
    report['owned_test_clone_removed'] = True
    print(json.dumps(report))


if __name__ == '__main__':
    main()
