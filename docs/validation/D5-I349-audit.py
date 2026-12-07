#!/usr/bin/env python3
"""I349 IPD01 documentary preparation only; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '606599876a88be51b8cce4ce14c68f3bfc58ac55'
PLAN = P + 'D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE.json'
ORIGINAL_PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I322-I321-documentary-review.json'
LATEST = P + 'D5-I348-I347-documentary-review.json'
OLD_SEAL = P + 'D5-I348-integrity.json'
CANDIDATE = P + 'D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE-CANDIDATE.json'
CHECK = P + 'D5-I349-preparation-check.json'
AUDIT = P + 'D5-I349-audit.py'
SEAL = P + 'D5-I349-integrity.json'
DOC = 'docs/design/D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE.md'
FILES = {CANDIDATE, CHECK, AUDIT, SEAL, DOC}
PRIOR_FILES = {LATEST, OLD_SEAL, P + 'D5-I348-I347-source-reconstruction.json',
               P + 'D5-I348-audit.py',
               'docs/design/D5-I348-I347-GENUINE-EVIDENCE-ACQUISITION-REENTRY-REVIEW.md'}
STATUS = 'PASS_STATIC_SOURCE_ONLY_I347_IPD01_ISSUER_PREEXISTING_AUTHORITY_PREPARED_NO_GENUINE_SOURCE_REVIEW_FACULTY_GRANT_OR_ADMISSION'
EXTRA_CONTROLS = [
    'I347_IPD01_task_exact_zero_original_material_dependencies_no_prior_grant_or_entry_gate',
    'historical_I321_I322_and_I293_I294_coverage_not_superseded_or_genuine_authority',
    'eight_coverage_cards_not_human_nomination_or_mandatory_full_proof_for_first_legitimate_lead',
    'optional_chain_clause_mapping_not_actual_source_receipt_faculty_verification_or_review',
    'preexisting_exact_documentary_contact_faculty_not_Git_user_assistant_title_hash_key_or_new_retroactive_declaration',
    'first_context_reference_custodian_or_gap_under_own_provenance_read_share_basis_before_issuer_identification_or_approval',
    'issuer_source_evidence_not_exercise_of_IPD09_grant_EA_appointment_full_A01_or_R08_acceptance',
    'actual_I347_task_not_performed_sources_reviews_decisions_empty_no_material_or_contact_permission'
]


def rd(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path, pointer=''):
    return dict(path=path, sha256=sha(path), json_pointer=pointer)


def input_pins():
    return {**rd(P + 'D5-I348-I347-source-reconstruction.json')['input_pins'],
            **{p: sha(p) for p in PRIOR_FILES}}


def build():
    plan, prior = rd(PLAN), rd(PRIOR)
    task = plan['acquisition_tasks'][0]
    return dict(
        schema='d5.i349-ipd01-issuer-preexisting-authority-evidence-candidate.v1', increment='I349',
        date='2026-12-07', timezone='Europe/Madrid', base_commit=BASE,
        candidate_id='IPD347-01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE-CANDIDATE-01', status=STATUS,
        task_source=pin(PLAN, '/acquisition_tasks/0'), exact_acquisition_task=task,
        action_source=task['action_source'], exact_action=task['exact_original_action'],
        original_unit_source=task['exact_original_action']['original_unit_source'],
        exact_original_unit=task['exact_original_action']['exact_original_unit'], original_request=pin(REQUEST),
        historical_candidate=pin(PRIOR), historical_documentary_review=pin(PRIOR_REVIEW),
        latest_review=pin(LATEST), input_pins=input_pins(),
        material_preparation_dependencies=task['original_material_dependencies'], material_dependencies=[],
        conditional_genuine_work=task['conditional_genuine_work'],
        expected_material_or_own_review_output=task['expected_material_or_own_review_output'],
        coverage_cards=prior['coverage_cards'], source_record_guide=plan['source_record_guide'],
        chain_clause_mapping_guide=prior['chain_clause_mapping_guide'],
        first_material_packet=plan['first_material_packet'],
        conditional_dispositions=plan['conditional_dispositions'],
        first_genuine_input=plan['first_genuine_input'], access_controls=plan['access_controls'],
        preserved_requirements=plan['preserved_requirements'], original_payload_sources=plan['original_payload_sources'],
        preserved_issuer_controls=prior['scope_controls'], inherited_plan_state=plan['actual_state'],
        actual_state={**prior['actual_state'], 'actual_I347_task_performed':False,
                      'actual_I347_task_completed':False, 'actual_material_received':False},
        execution_authorized_by_candidate=False,
        scope_controls={**plan['scope_controls'], **{k:True for k in EXTRA_CONTROLS}},
        producer=dict(same_assistant_documentary_preparation_only=True, actor_independent=False,
                      competent_authority_review=False, separate_R08_acceptance=False),
        current_effect={**rd(LATEST)['current_effect'],
                        'I347_IPD01_issuer_preexisting_authority_evidence_documentary_prepared':True},
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_source_receipt_review_authority_contact_grant_or_acceptance=True))


def inspect(d):
    # Exact preparation contract, not independent review or genuine issuer/authority evidence.
    assert d == build(), 'preparation contract changed'
    prior, plan, original_plan, original, q = rd(PRIOR), rd(PLAN), rd(ORIGINAL_PLAN), rd(ORIGINAL), rd(REQUEST)
    task = plan['acquisition_tasks'][0]
    assert d['task_source'] == pin(PLAN, '/acquisition_tasks/0') and d['exact_acquisition_task'] == task
    assert rd(LATEST)['subject'] == pin(PLAN) and rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    assert d['exact_action'] == original_plan['evidence_actions'][0] == prior['exact_action']
    assert d['exact_original_unit'] == original['resolution_units'][0] == prior['exact_original_unit']
    assert d['exact_original_unit']['exact_requirement'] == q['authorization_binding_requirements'][0]
    assert d['material_preparation_dependencies'] == [] and d['material_dependencies'] == []
    assert d['conditional_genuine_work'] == task['conditional_genuine_work']
    assert d['expected_material_or_own_review_output'] == task['expected_material_or_own_review_output']
    assert len(d['coverage_cards']) == 8
    for i, card in enumerate(d['coverage_cards'], 1):
        assert card['id'] == 'M%02d' % i
        assert card['actual_material_received'] is None and card['actual_genuine_own_review'] is None
        assert card['provided'] is False and card['verified'] is False
        nested = card['exact_documentary_coverage']
        assert nested['actual_material_or_reference'] is None and nested['actual_supplier_claim'] is None
        assert nested['actual_verified_fact_or_competent_review'] is None
        assert nested['provided'] is False and nested['verified'] is False
    assert d['source_record_guide'] == prior['source_record_guide']
    assert len(d['source_record_guide']['fields']) == 9
    assert all(v is None for v in d['source_record_guide']['actual_record'].values())
    mapping = d['chain_clause_mapping_guide']
    assert len(mapping['fields']) == 10 and all(v is None for v in mapping['actual_mapping'].values())
    assert mapping['actual_record_created'] is False and mapping['actual_material_received'] is False
    assert mapping['actual_verified_or_accepted'] is False
    assert mapping['optional_not_prerequisite_for_first_legitimate_lead'] is True
    assert mapping['complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision'] is True
    assert d['first_material_packet'] == plan['first_material_packet']
    assert d['first_material_packet']['actual_supplier_or_custodian'] is None
    assert d['first_material_packet']['actual_material_or_gap_received'] is None
    assert d['first_material_packet']['actual_external_inquiry_authorized'] is False
    assert len(d['conditional_dispositions']) == 4
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_dispositions'])
    assert d['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == original['access_controls']
    assert len(d['preserved_requirements']) == 17 and len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert len(d['preserved_issuer_controls']) == 28 and all(d['preserved_issuer_controls'].values())
    state = d['actual_state']
    for key in ['sources_received', 'own_reviews', 'reasoned_decisions', 'gaps_or_changes']:
        assert state[key] == []
    assert state['IPD01_satisfied'] is False and state['actual_IPD09_grant'] is False
    assert state['actual_I347_task_performed'] is False and state['actual_material_received'] is False
    assert type(state['actual_attempts']) is int and state['actual_attempts'] == 0
    assert state['external_complete_source_inventory'] is None
    assert d['execution_authorized_by_candidate'] is False
    return dict(original_IPD01_tasks=1, material_dependencies=0, coverage_cards=8,
                source_guide_fields=9, clause_mapping_fields=10, empty_actual_lists=4,
                unperformed_conditional_dispositions=4, scope_controls=len(d['scope_controls']),
                preserved_issuer_controls=28, input_pins=1550, preserved_published_files=1235,
                actual_material_received=False, genuine_issuer_or_authority_identified=False,
                actual_I347_task_performed=False, IPD01_satisfied=False, external_source_inventory=None,
                actual_attempts=0, actual_IPD09_grant=False, actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in rd(PRIOR)['scope_controls']:
    CASES.append((k, ('preserved_issuer_controls', k), False))
for i in range(8):
    for k, v in [('actual_material_received', {}), ('actual_genuine_own_review', {}), ('provided', True), ('verified', True)]:
        CASES.append(('coverage_%d_%s' % (i, k), ('coverage_cards', i, k), v))
    for k, v in [('actual_material_or_reference', {}), ('actual_supplier_claim', {}), ('actual_verified_fact_or_competent_review', {}),
                 ('provided', True), ('verified', True), ('review_boundary', 'INVENTED')]:
        CASES.append(('coverage_nested_%d_%s' % (i, k), ('coverage_cards', i, 'exact_documentary_coverage', k), v))
for k in rd(PRIOR)['chain_clause_mapping_guide']['actual_mapping']:
    CASES.append(('mapping_' + k, ('chain_clause_mapping_guide', 'actual_mapping', k), 'INVENTED'))
for k, v in rd(PRIOR)['actual_state'].items():
    CASES.append(('state_' + k, ('actual_state', k), 1 if type(v) is int else not v if type(v) is bool else [{}] if v == [] else 'INVENTED'))
CASES.extend([
    ('wrong_task', ('task_source', 'json_pointer'), '/acquisition_tasks/1'),
    ('prior_grant_dependency', ('material_preparation_dependencies',), ['IPD09']),
    ('full_proof_before_lead', ('first_material_packet', 'identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead'), False),
    ('external_inquiry_granted', ('first_material_packet', 'actual_external_inquiry_authorized'), True),
    ('context_invented', ('first_material_packet', 'actual_material_or_gap_received'), {}),
    ('source_record_created', ('source_record_guide', 'actual_record_created'), True),
    ('source_record_mandatory', ('source_record_guide', 'optional_guide_not_prerequisite_for_legitimate_lead'), False),
    ('mapping_created', ('chain_clause_mapping_guide', 'actual_record_created'), True),
    ('mapping_accepted', ('chain_clause_mapping_guide', 'actual_verified_or_accepted'), True),
    ('mapping_mandatory', ('chain_clause_mapping_guide', 'optional_not_prerequisite_for_first_legitimate_lead'), False),
    ('positive_chain_waived', ('chain_clause_mapping_guide', 'complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision'), False),
    ('genuine_task_performed', ('actual_state', 'actual_I347_task_performed'), True),
    ('genuine_task_completed', ('actual_state', 'actual_I347_task_completed'), True),
    ('material_received', ('actual_state', 'actual_material_received'), True),
    ('execution_granted', ('execution_authorized_by_candidate',), True),
    ('future_event_required', ('preserved_requirements', 'excluded_future_event_fields', 'not_yet_due_event_missing_is_not_predecision_gap'), False),
    ('lead_needs_grant', ('first_genuine_input', 'no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'), False),
    ('inquiry_permission', ('access_controls', 'no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'), False),
    ('D5_closed', ('current_effect', 'D5_closed'), True), ('quota_changed', ('current_effect', 'quotas_changed'), True),
    ('assistant_as_authority', ('producer', 'competent_authority_review'), True)
])
for i in range(4):
    CASES.append(('disposition_%d_performed' % i, ('conditional_dispositions', i, 'performed'), True))

def verify_pins(pins):
    assert len(pins)==1550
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
    return dict(schema='d5.i349-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/I347-task/original-action/issuer-source-coverage/clause-mapping/reentry/phase checks,no historical audit execution or independent genuine scope/authority review.',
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
    d=rd(CANDIDATE);verify_pins(d['input_pins']);assert preparation_check(d)==rd(CHECK)
    old=rd(OLD_SEAL);preserved={**old['preserved_published1230'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1235 and seal['preserved_published1235']==preserved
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
