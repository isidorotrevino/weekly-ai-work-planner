#!/usr/bin/env python3
"""I361 documentary preparation only; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '63715313ba9fd361658d19b8d94d596659d133d4'
PLAN = P + 'D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE.json'
ORIGINAL_PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I333-IPD07-VALIDITY-EVIDENCE-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I334-I333-documentary-review.json'
LATEST = P + 'D5-I360-I359-documentary-review.json'
OLD_SEAL = P + 'D5-I360-integrity.json'
ISSUER = P + 'D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE.json'
ISSUER_REVIEW = P + 'D5-I322-I321-documentary-review.json'
CANDIDATE = P + 'D5-I361-IPD07-VALIDITY-EVIDENCE-CANDIDATE.json'
CHECK = P + 'D5-I361-preparation-check.json'
AUDIT = P + 'D5-I361-audit.py'
SEAL = P + 'D5-I361-integrity.json'
DOC = 'docs/design/D5-I361-IPD07-VALIDITY-EVIDENCE.md'
FILES = {CANDIDATE, CHECK, AUDIT, SEAL, DOC}
PRIOR_FILES = {LATEST, OLD_SEAL, P + 'D5-I360-I359-source-reconstruction.json',
               P + 'D5-I360-audit.py',
               'docs/design/D5-I360-I359-IPD06-ACTION-ATTEMPT-REENTRY-REVIEW.md'}
STATUS = 'PASS_STATIC_SOURCE_ONLY_I347_IPD07_VALIDITY_EVIDENCE_PREPARED_NO_WINDOW_CURRENTNESS_REVOCATION_GRANT_OR_ADMISSION'
EXTRA_CONTROLS = [
    'original_IPD01_only_material_dependency_not_satisfied_flag_or_prior_IPD09_grant',
    'seven_original_validity_cards_source_and_review_empty_no_actual_validity_verified',
    'no_metadata_host_Git_hash_silence_or_missing_end_as_currentness_nonrevocation_or_unlimited_validity',
    'no_invented_start_end_duration_timezone_inclusivity_TTL_refresh_deadline_or_time_guarantee',
    'required_unknown_expired_revoked_or_conflicting_validity_defers_action_no_renewal_extension_retry_or_count_reset',
    'no_clock_timer_scheduler_polling_probe_runtime_platform_or_validity_engine_created',
    'source_consistency_across_issuer_operator_recipients_channel_payload_action_not_extra_material_dependencies',
    'empty_validity_review_guides_optional_for_first_legitimate_lead_no_new_entry_gate_or_acceptance_phase'
]


def rd(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path, pointer=''):
    return dict(path=path, sha256=sha(path), json_pointer=pointer)


def input_pins():
    return {**rd(P + 'D5-I360-I359-source-reconstruction.json')['input_pins'],
            **{p: sha(p) for p in PRIOR_FILES}}


def pointers(node):
    if isinstance(node,dict):
        if {'path','sha256','json_pointer'} <= node.keys():
            assert sha(node['path'])==node['sha256']
            value=rd(node['path'])
            for token in node['json_pointer'].split('/')[1:]:
                token=token.replace('~1','/').replace('~0','~')
                value=value[int(token)] if isinstance(value,list) else value[token]
        for value in node.values():pointers(value)
    elif isinstance(node,list):
        for value in node:pointers(value)


def build():
    plan, prior = rd(PLAN), rd(PRIOR)
    task = plan['acquisition_tasks'][6]
    action = task['exact_original_action']
    dependency = {**prior['material_dependencies'][0],
        'current_task_source':pin(PLAN, '/acquisition_tasks/0'),
        'current_candidate_source':pin(P + 'D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE-CANDIDATE.json'),
        'current_documentary_review_source':pin(P + 'D5-I350-I349-documentary-review.json')}
    return dict(
        schema='d5.i361-ipd07-validity-evidence-candidate.v1', increment='I361',
        date='2026-12-07', timezone='Europe/Madrid', base_commit=BASE,
        candidate_id='IPD347-07-VALIDITY-EVIDENCE-CANDIDATE-01', status=STATUS,
        task_source=pin(PLAN, '/acquisition_tasks/6'), exact_acquisition_task=task,
        conditional_genuine_work=task['conditional_genuine_work'],
        expected_material_or_own_review_output=task['expected_material_or_own_review_output'],
        action_source=task['action_source'], exact_action=action,
        original_unit_source=action['original_unit_source'],
        exact_original_unit=action['exact_original_unit'], original_request=pin(REQUEST),
        historical_candidate=pin(PRIOR), historical_documentary_review=pin(PRIOR_REVIEW),
        latest_review=pin(LATEST), input_pins=input_pins(),
        material_preparation_dependencies=action['original_material_dependencies'],
        material_dependencies=[dependency], material_cards=prior['material_cards'],
        source_validity_template=prior['source_validity_template'],
        genuine_review_template=prior['genuine_review_template'],
        source_record_guide=plan['source_record_guide'],
        validity_record_guide=dict(
            actual_source_supported_window_and_temporal_interpretation=None,
            actual_exact_scope_and_cross_source_consistency=None,
            actual_currentness_and_revocation_sources_provenance=None,
            actual_genuine_own_review_body_scope_faculty_and_reasons=None,
            actual_validity_verified=False,
            optional_not_required_to_supply_first_legitimate_lead=True),
        actual_records=prior['actual_records'],
        actual_state={**prior['actual_state'], 'actual_IPD07_completed':False,
                      'actual_I319_genuine_action_performed':False,
                      'actual_I347_task_performed':False,'actual_I347_task_completed':False,
                      'actual_genuine_material_received':False},
        conditional_dispositions=plan['conditional_dispositions'],
        conditional_future_steps=prior['conditional_future_steps'],
        preserved_validity_controls=prior['preserved_validity_controls'],
        preserved_evidence_controls=prior['scope_controls'],
        first_material_packet=plan['first_material_packet'],execution_authorized_by_candidate=False,
        original_action_limits=rd(REQUEST)['proposed_action_limits'],
        first_genuine_input=plan['first_genuine_input'], access_controls=plan['access_controls'],
        preserved_requirements=plan['preserved_requirements'], inherited_plan_state=plan['actual_state'],
        scope_controls={**plan['scope_controls'], **{k:True for k in EXTRA_CONTROLS}},
        producer=dict(same_assistant_documentary_preparation_only=True, actor_independent=False,
                      competent_authority_review=False, separate_R08_acceptance=False),
        current_effect={**rd(LATEST)['current_effect'],
                        'I347_IPD07_validity_evidence_documentary_prepared':True},
        publication=dict(commit_and_push_requested=True,
            publication_not_validity_verification_authority_grant_contact_permission_or_acceptance=True))


def inspect(d):
    # Preparation contract checks, not an independent genuine authority review.
    assert d == build(), 'preparation contract changed'
    prior, plan, original, request = rd(PRIOR), rd(PLAN), rd(ORIGINAL), rd(REQUEST)
    task=plan['acquisition_tasks'][6]
    assert d['task_source']==pin(PLAN, '/acquisition_tasks/6') and d['exact_acquisition_task']==task
    assert d['material_preparation_dependencies']==task['original_material_dependencies']==['IPD01']
    assert d['exact_action']==task['exact_original_action']==rd(ORIGINAL_PLAN)['evidence_actions'][6]==prior['exact_action']
    assert d['exact_original_unit']==original['resolution_units'][6]==prior['exact_original_unit']
    assert d['exact_original_unit']['exact_requirement']==request['authorization_binding_requirements'][6]
    assert d['conditional_genuine_work']==task['conditional_genuine_work']
    assert d['expected_material_or_own_review_output']==task['expected_material_or_own_review_output']
    assert rd(LATEST)['subject']==pin(P + 'D5-I359-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json')
    assert d['preserved_evidence_controls']==prior['scope_controls'] and len(d['preserved_evidence_controls'])==31
    assert all(v is True for v in d['preserved_evidence_controls'].values())
    assert d['first_material_packet']==plan['first_material_packet']
    assert d['execution_authorized_by_candidate'] is False
    state=d['actual_state']
    assert state['actual_I347_task_performed'] is False and state['actual_I347_task_completed'] is False
    assert state['actual_genuine_material_received'] is False
    assert rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    assert rd(ISSUER_REVIEW)['subject'] == pin(ISSUER)
    assert rd(ISSUER)['exact_original_unit'] == original['resolution_units'][0]
    dep = d['material_dependencies'][0]
    assert dep=={**prior['material_dependencies'][0],
        'current_task_source':pin(PLAN,'/acquisition_tasks/0'),
        'current_candidate_source':pin(P + 'D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE-CANDIDATE.json'),
        'current_documentary_review_source':pin(P + 'D5-I350-I349-documentary-review.json')}
    assert dep['binding_satisfied'] is False
    assert dep['actual_preexisting_issuer_faculty_or_genuine_review'] is None
    assert len(d['material_cards']) == 7
    for i, card in enumerate(d['material_cards'], 1):
        assert card['id'] == 'V%02d' % i
        assert card['actual_source_or_material'] is None and card['actual_own_review'] is None
        assert card['verified'] is False
    assert all(v is None for k, v in d['source_validity_template'].items()
               if k != 'actual_genuine_verification_performed')
    assert d['source_validity_template']['actual_genuine_verification_performed'] is False
    assert d['genuine_review_template']['complete_sources_reviewed'] == []
    assert d['genuine_review_template']['actual_genuine_review_or_decision_created'] is False
    assert len(d['actual_records']) == 6 and all(v == [] for v in d['actual_records'].values())
    state = d['actual_state']
    assert type(state['actual_attempt_count']) is int and state['actual_attempt_count'] == 0
    assert state['actual_IPD07_satisfied'] is False and state['actual_IPD09_grant'] is False
    assert len(d['conditional_future_steps']) == 5
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_future_steps'])
    assert len(d['conditional_dispositions']) == 4
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_dispositions'])
    assert len(d['preserved_validity_controls']) == 17 and all(d['preserved_validity_controls'].values())
    assert len(d['preserved_requirements']) == 17
    assert len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert d['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == original['access_controls']
    assert d['original_action_limits'] == prior['original_action_limits']
    return dict(original_IPD07_actions=1, material_dependencies=1, validity_cards=7,
                empty_original_templates=2, empty_actual_lists=6, conditional_future_steps=5,
                conditional_dispositions=4, scope_controls=len(d['scope_controls']),
                preserved_validity_controls=17, preserved_evidence_controls=31,
                actual_I347_task_performed=False,actual_genuine_material_received=False,input_pins=1610, preserved_published_files=1295,
                actual_validity_verified=False, actual_IPD07_satisfied=False,
                actual_IPD09_grant=False, actual_attempt_count=0, actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in rd(PRIOR)['preserved_validity_controls']:
    CASES.append((k, ('preserved_validity_controls', k), False))
for k in rd(PRIOR)['scope_controls']:
    CASES.append((k, ('preserved_evidence_controls', k), False))
for i in range(7):
    for key, value in [('actual_source_or_material', {}), ('actual_own_review', {}), ('verified', True)]:
        CASES.append(('card_%d_%s' % (i, key), ('material_cards', i, key), value))
for k, v in rd(PRIOR)['source_validity_template'].items():
    CASES.append(('source_template_' + k, ('source_validity_template', k), True if v is False else 'INVENTED'))
for k in rd(PRIOR)['actual_records']:
    CASES.append(('actual_record_' + k, ('actual_records', k), [{}]))
for k, v in rd(PRIOR)['actual_state'].items():
    CASES.append(('state_' + k, ('actual_state', k), 1 if type(v) is int else not v if type(v) is bool else 'INVENTED'))
for key,value in rd(PRIOR)['validity_record_guide'].items():
    CASES.append(('validity_guide_'+key,('validity_record_guide',key),
                  not value if type(value) is bool else 'INVENTED'))
for key,value in rd(PRIOR)['genuine_review_template'].items():
    CASES.append(('review_template_'+key,('genuine_review_template',key),
                  not value if type(value) is bool else [{}] if value==[] else 'INVENTED'))
CASES.extend([
 ('wrong_task',('task_source','json_pointer'),'/acquisition_tasks/5'),
 ('issuer_current_task_wrong',('material_dependencies',0,'current_task_source','json_pointer'),'/acquisition_tasks/6'),
 ('I347_work_performed',('actual_state','actual_I347_task_performed'),True),
 ('I347_work_completed',('actual_state','actual_I347_task_completed'),True),
 ('genuine_material_received',('actual_state','actual_genuine_material_received'),True),
 ('execution_granted',('execution_authorized_by_candidate',),True),
 ('first_lead_needs_full_proof',('first_material_packet','identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead'),False),
 ('external_inquiry_granted',('first_material_packet','actual_external_inquiry_authorized'),True)
])
CASES.extend([
    ('wrong_action', ('action_source', 'json_pointer'), '/evidence_actions/5'),
    ('dependencies_waived', ('material_preparation_dependencies',), []),
    ('prior_grant_dependency', ('material_preparation_dependencies',), ['IPD01', 'IPD09']),
    ('issuer_satisfied', ('material_dependencies', 0, 'binding_satisfied'), True),
    ('issuer_review_invented', ('material_dependencies', 0, 'actual_preexisting_issuer_faculty_or_genuine_review'), {}),
    ('validity_verified', ('validity_record_guide', 'actual_validity_verified'), True),
    ('guide_mandatory', ('validity_record_guide', 'optional_not_required_to_supply_first_legitimate_lead'), False),
    ('genuine_reviewer_invented', ('genuine_review_template', 'actual_reviewer_identity_eligibility_and_own_faculty'), {}),
    ('genuine_review_created', ('genuine_review_template', 'actual_genuine_review_or_decision_created'), True),
    ('genuine_action_performed', ('actual_state', 'actual_I319_genuine_action_performed'), True),
    ('IPD07_completed', ('actual_state', 'actual_IPD07_completed'), True),
    ('future_event_required', ('preserved_requirements', 'excluded_future_event_fields', 'not_yet_due_event_missing_is_not_predecision_gap'), False),
    ('lead_needs_grant', ('first_genuine_input', 'no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'), False),
    ('inquiry_granted', ('access_controls', 'no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'), False),
    ('D5_closed', ('current_effect', 'D5_closed'), True),
    ('quota_changed', ('current_effect', 'quotas_changed'), True),
    ('assistant_as_authority', ('producer', 'competent_authority_review'), True)
])
for i in range(5):
    CASES.append(('step_%d_performed' % i, ('conditional_future_steps', i, 'performed'), True))
for i in range(4):
    CASES.append(('disposition_%d_performed' % i, ('conditional_dispositions', i, 'performed'), True))

def verify_pins(pins):
    assert len(pins)==1610
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def preparation_check(d):
    summary=inspect(d);rejected=[]
    for name,path,value in CASES:
        m=copy.deepcopy(d);node=m
        for k in path[:-1]:node=node[k]
        assert path[-1] in node
        node[path[-1]]=value
        try:inspect(m)
        except AssertionError:rejected.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return dict(schema='d5.i361-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/source/unit/dependency/validity/currentness/revocation/phase checks,no historical audit execution or independent genuine scope/authority review.',
      publication_limit='Global exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.',current_effect=d['current_effect'])

def publication_check():
    baseline=rd(P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json')['publication_hygiene']['baseline_location_category_findings']
    result=subprocess.run(['python3','scripts/check-publication.py'],cwd=ROOT,text=True,capture_output=True)
    assert result.returncode==1 and [s.strip() for s in result.stdout.splitlines() if s.startswith('  ')]==baseline
    checker=runpy.run_path(str(ROOT/'scripts/check-publication.py'))
    for path in FILES:
        raw=(ROOT/path).read_bytes()
        assert checker['check_path'](path) is None and len(raw)<=checker['MAX_TEXT_BYTES'] and b'\0' not in raw
        content=raw.decode()
        assert all(not pattern.search(content) for _,pattern in checker['SECRET_PATTERNS']),path
        assert all(checker['PLACEHOLDERS'].search(m.group(1)) for m in checker['CREDENTIAL_ASSIGNMENT'].finditer(content)),path
    return dict(global_exit=1,unchanged_historical_findings=37,new_file_findings=0,global_PASS=False)

def main():
    d=rd(CANDIDATE);pointers(d);verify_pins(d['input_pins']);assert preparation_check(d)==rd(CHECK)
    old=rd(OLD_SEAL);preserved={**old['preserved_published1290'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1295 and seal['preserved_published1295']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==d['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,checks=inspect(d),rejected_mutations=len(CASES),publication=publication_check()),sort_keys=True))
if __name__=='__main__':main()
