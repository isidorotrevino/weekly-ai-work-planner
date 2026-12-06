#!/usr/bin/env python3
"""I343 documentary preparation only; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'a6e9ed952f214a6a57a08260bb686805d030c274'
PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I315-IPD12-MISSING-BINDINGS-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I316-I315-documentary-review.json'
LATEST = P + 'D5-I342-I341-documentary-review.json'
OLD_SEAL = P + 'D5-I342-integrity.json'
CANDIDATE = P + 'D5-I343-IPD12-MISSING-BINDINGS-EVIDENCE-CANDIDATE.json'
CHECK = P + 'D5-I343-preparation-check.json'
AUDIT = P + 'D5-I343-audit.py'
SEAL = P + 'D5-I343-integrity.json'
DOC = 'docs/design/D5-I343-IPD12-MISSING-BINDINGS-EVIDENCE.md'
FILES = {CANDIDATE, CHECK, AUDIT, SEAL, DOC}
PRIOR_FILES = {LATEST, OLD_SEAL, P + 'D5-I342-I341-source-reconstruction.json',
               P + 'D5-I342-audit.py',
               'docs/design/D5-I342-I341-IPD11-PREDECISION-DEFERRED-OUTCOME-REENTRY-REVIEW.md'}
STATUS = 'PASS_STATIC_SOURCE_ONLY_I319_IPD12_MISSING_BINDINGS_EVIDENCE_PREPARED_NO_GENUINE_RECEIPT_SUFFICIENCY_DECISION_GRANT_OR_ADMISSION'
EXTRA_CONTROLS = [
    'zero_original_material_dependencies_no_prior_DB01_IPD09_IPD12_grant_or_actual_delivery_gate',
    'twelve_original_documentary_rows_not_external_genuine_inventory_count_global_absence_or_new_protocol',
    'current_IPD01_11_pairs_and_historical_own_IPD12_basis_not_genuine_review_approval_or_self_satisfaction',
    'local_IPD05_exact_payload_available_own_content_scope_review_missing_no_payload_reacquisition_or_fit_proof',
    'IPD11_required_predecision_trace_rule_faculty_scope_missing_not_not_yet_due_actual_outcome',
    'missing_required_binding_no_grant_no_send_SD01_not_fabricated_genuine_reject_defer_decision',
    'IPD09_joint_binding_endpoint_approval_not_prior_self_grant_presatisfied_flags_or_approval_of_blanks',
    'empty_gap_review_reentry_guides_optional_for_first_legitimate_lead_no_full_final_proof_issuer_approval_or_new_entry_gate'
]
BASIS_FILES = [('IPD01',
  0,
  'D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE.json',
  'D5-I322-I321-documentary-review.json'),
 ('IPD02',
  1,
  'D5-I323-IPD02-OPERATOR-AUTHORITY-EVIDENCE-CANDIDATE.json',
  'D5-I324-I323-documentary-review.json'),
 ('IPD03',
  2,
  'D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json',
  'D5-I326-I325-documentary-review.json'),
 ('IPD04',
  3,
  'D5-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json',
  'D5-I328-I327-documentary-review.json'),
 ('IPD05',
  4,
  'D5-I329-IPD05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE.json',
  'D5-I330-I329-documentary-review.json'),
 ('IPD06',
  5,
  'D5-I331-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json',
  'D5-I332-I331-documentary-review.json'),
 ('IPD07',
  6,
  'D5-I333-IPD07-VALIDITY-EVIDENCE-CANDIDATE.json',
  'D5-I334-I333-documentary-review.json'),
 ('IPD08',
  7,
  'D5-I335-IPD08-DENIALS-EVIDENCE-CANDIDATE.json',
  'D5-I336-I335-documentary-review.json'),
 ('IPD09',
  8,
  'D5-I337-IPD09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE.json',
  'D5-I338-I337-documentary-review.json'),
 ('IPD10',
  9,
  'D5-I339-IPD10-CHANGE-CONTROL-EVIDENCE-CANDIDATE.json',
  'D5-I340-I339-documentary-review.json'),
 ('IPD11',
  10,
  'D5-I341-IPD11-OUTCOME-TRACE-EVIDENCE-CANDIDATE.json',
  'D5-I342-I341-documentary-review.json'),
 ('IPD12',
  11,
  'D5-I315-IPD12-MISSING-BINDINGS-CANDIDATE.json',
  'D5-I316-I315-documentary-review.json')]

def rd(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path, pointer=''):
    return dict(path=path, sha256=sha(path), json_pointer=pointer)


def input_pins():
    return {**rd(P + 'D5-I342-I341-source-reconstruction.json')['input_pins'],
            **{p: sha(p) for p in PRIOR_FILES}}


def build():
    plan, prior, q = rd(PLAN), rd(PRIOR), rd(REQUEST)
    action = plan['evidence_actions'][11]
    rows = copy.deepcopy(prior['documentary_gap_inventory'])
    for row, (identity, i, candidate, review) in zip(rows, BASIS_FILES):
        row['action_source'] = pin(PLAN, '/evidence_actions/' + str(i))
        row['historical_inventory_row_source'] = pin(PRIOR, '/documentary_gap_inventory/' + str(i))
        row['candidate_source'] = pin(P + candidate)
        row['documentary_review_source'] = pin(P + review)
        row['documentary_basis'] = ('HISTORICAL_OWN_IPD12_CANDIDATE_REVIEW_NOT_SELF_APPROVAL'
            if identity == 'IPD12' else 'CURRENT_CANDIDATE_AND_DOCUMENTARY_REVIEW_NOT_GENUINE_APPROVAL')
        row['basis_is_historical_for_own_IPD12_row'] = identity == 'IPD12'
        row['not_a_prior_satisfied_flag_or_self_approval_prerequisite'] = True
        if identity == 'IPD05':
            row['documentary_missing_reason'] = (
                'Exact original note/eight whole-file raw bytes locally available and reconciled;'
                'I329/I330 current documentary basis and I301/I302 historical basis,not missing local payload bytes.'
                'Genuine own content/scope review and joint incorporation still missing,no transport/Reader/capacity proof.')
    return dict(
        schema='d5.i343-ipd12-missing-bindings-evidence-candidate.v1', increment='I343',
        date='2026-12-06', timezone='Europe/Madrid', base_commit=BASE,
        candidate_id='IPD319-12-MISSING-BINDINGS-EVIDENCE-CANDIDATE-01', status=STATUS,
        action_source=pin(PLAN, '/evidence_actions/11'), exact_action=action,
        original_unit_source=action['original_unit_source'],
        exact_original_unit=action['exact_original_unit'], original_request=pin(REQUEST),
        historical_candidate=pin(PRIOR), historical_documentary_review=pin(PRIOR_REVIEW),
        latest_review=pin(LATEST), input_pins=input_pins(),
        material_preparation_dependencies=action['original_material_dependencies'], material_dependencies=[],
        historical_inventory_source=pin(PRIOR, '/documentary_gap_inventory'), documentary_gap_inventory=rows,
        exact_phase_split=prior['exact_phase_split'], excluded_future_event_fields=prior['excluded_future_event_fields'],
        original_action_limits=q['proposed_action_limits'], original_future_decision=q['future_decision'],
        binding_namespace=q['binding_namespace'],
        own_gap_review_template=prior['own_gap_review_template'],
        legitimate_reentry_information_template=prior['legitimate_reentry_information_template'],
        source_record_guide=plan['source_record_guide'],
        gap_review_guide=dict(
            actual_required_binding_sources_scope_and_reasoned_gap_reconciliation=None,
            actual_expected_existing_material_own_access_provenance_dependencies_assumptions_changes=None,
            actual_genuine_competent_review_actor_faculty_and_reasoned_decision_body_provenance=None,
            actual_legitimate_reentry_information_distinct_from_future_not_yet_due_event=None,
            actual_genuine_receipt_sufficiency_or_gap_review_created=False,
            optional_not_required_to_supply_first_legitimate_lead=True),
        actual_records=prior['actual_records'],
        actual_state={**prior['actual_state'], 'actual_IPD12_completed':False,
                      'actual_I319_genuine_action_performed':False},
        conditional_dispositions=plan['conditional_dispositions'],
        conditional_future_steps=prior['conditional_future_steps'],
        preserved_gap_controls=prior['scope_controls'],
        first_genuine_input=plan['first_genuine_input'], access_controls=plan['access_controls'],
        preserved_requirements=plan['preserved_requirements'], inherited_plan_state=plan['actual_state'],
        scope_controls={**plan['scope_controls'], **{k:True for k in EXTRA_CONTROLS}},
        producer=dict(same_assistant_documentary_preparation_only=True, actor_independent=False,
                      competent_authority_review=False, separate_R08_acceptance=False),
        current_effect={**rd(LATEST)['current_effect'],
                        'I319_IPD12_missing_bindings_evidence_documentary_prepared':True},
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_receipt_sufficiency_review_decision_grant_dispatch_or_acceptance=True))


def inspect(d):
    # Exact preparation contract, not independent review or genuine material receipt/sufficiency decision.
    assert d == build(), 'preparation contract changed'
    prior, plan, original, q = rd(PRIOR), rd(PLAN), rd(ORIGINAL), rd(REQUEST)
    assert d['material_preparation_dependencies'] == [] and d['material_dependencies'] == []
    assert d['exact_action'] == plan['evidence_actions'][11]
    assert d['exact_original_unit'] == original['resolution_units'][11] == prior['exact_unit']
    assert d['exact_original_unit']['exact_requirement'] == q['authorization_binding_requirements'][11]
    assert rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    rows = d['documentary_gap_inventory']
    assert len(rows) == 12
    for row, (identity, i, candidate, review) in zip(rows, BASIS_FILES):
        assert row['id'] == 'IPD%02d' % (i + 1) == identity
        assert row['exact_unit'] == original['resolution_units'][i] == plan['evidence_actions'][i]['exact_original_unit']
        assert row['exact_requirement'] == q['authorization_binding_requirements'][i]
        assert row['unit_source'] == pin(ORIGINAL, '/resolution_units/' + str(i))
        assert row['requirement_source'] == pin(REQUEST, '/authorization_binding_requirements/' + str(i))
        assert row['own_access_and_source_scope_rule'] == plan['access_controls']
        assert row['affected_material_dependencies'] == original['resolution_units'][i]['material_preparation_dependencies']
        assert rd(P + review)['subject'] == pin(P + candidate)
        c = rd(P + candidate)
        assert c.get('exact_original_unit', c.get('exact_unit')) == row['exact_unit']
        assert row['local_exact_payload_bytes_available_only'] is (identity == 'IPD05')
        assert row['not_yet_due_actual_outcome_excluded_from_predecision_gap'] is (identity == 'IPD11')
        assert row['actual_genuine_material_received'] is None
        assert row['actual_own_sufficiency_or_gap_review'] is None
        assert row['actual_genuine_reasoned_decision'] is None and row['binding_satisfied'] is False
        assert row['not_a_prior_satisfied_flag_or_self_approval_prerequisite'] is True
    assert d['exact_phase_split'] == original['conditional_outcome_split'] == prior['exact_phase_split']
    excluded = d['excluded_future_event_fields']
    assert excluded['not_yet_due_event_missing_is_not_predecision_gap'] is True
    assert excluded['required_own_trace_rule_and_authority_not_waived'] is True
    assert all(v is None for k, v in excluded.items() if k.startswith('actual_'))
    assert d['original_action_limits'] == prior['original_action_limits']
    assert d['original_future_decision'] == prior['original_future_decision']
    assert d['binding_namespace'] == prior['binding_namespace']
    assert d['own_gap_review_template']['complete_sources_reviewed'] == []
    assert d['own_gap_review_template']['actual_genuine_review_or_decision_created'] is False
    entry = d['legitimate_reentry_information_template']
    assert entry['actual_material_received'] is False and entry['actual_verified_or_accepted'] is False
    assert all(v is None for k, v in entry.items() if k not in ['actual_material_received', 'actual_verified_or_accepted'])
    assert len(d['actual_records']) == 6 and all(v == [] for v in d['actual_records'].values())
    state = d['actual_state']
    assert state['original_missing_rule_and_documentary_bases_locally_available'] is True
    assert type(state['actual_attempt_count']) is int and state['actual_attempt_count'] == 0
    assert state['actual_IPD12_satisfied'] is False and state['actual_IPD09_grant'] is False
    assert state['actual_material_received'] is False
    assert state['actual_external_genuine_body_count'] is None
    assert len(d['conditional_future_steps']) == 5
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_future_steps'])
    assert len(d['conditional_dispositions']) == 4
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_dispositions'])
    assert len(d['preserved_gap_controls']) == 22 and all(d['preserved_gap_controls'].values())
    assert len(d['preserved_requirements']) == 17
    assert len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert d['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == original['access_controls']
    return dict(original_IPD12_actions=1, material_dependencies=0, documentary_inventory_rows=12,
                refreshed_IPD01_IPD11_documentary_pairs=11, historical_own_IPD12_pair=1,
                empty_original_templates=2, empty_actual_lists=6, conditional_future_steps=5,
                conditional_dispositions=4, scope_controls=len(d['scope_controls']), preserved_gap_controls=22,
                input_pins=1520, preserved_published_files=1205, external_genuine_body_count=None,
                actual_genuine_receipt_sufficiency_or_gap_review_created=False, actual_IPD12_satisfied=False,
                actual_IPD09_grant=False, actual_material_received=False,
                actual_attempt_count=0, actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in rd(PRIOR)['scope_controls']:
    CASES.append((k, ('preserved_gap_controls', k), False))
for i in range(12):
    for k, v in [('actual_genuine_material_received', {}), ('actual_own_sufficiency_or_gap_review', {}),
                 ('actual_genuine_reasoned_decision', {}), ('binding_satisfied', True),
                 ('documentary_missing_reason', 'INVENTED'), ('candidate_source', None),
                 ('not_a_prior_satisfied_flag_or_self_approval_prerequisite', False)]:
        CASES.append(('gap_%d_%s' % (i, k), ('documentary_gap_inventory', i, k), v))
for k, v in rd(PRIOR)['excluded_future_event_fields'].items():
    CASES.append(('excluded_' + k, ('excluded_future_event_fields', k), False if v is True else 'INVENTED'))
for k, v in rd(PRIOR)['legitimate_reentry_information_template'].items():
    CASES.append(('entry_' + k, ('legitimate_reentry_information_template', k), True if v is False else 'INVENTED'))
for k in rd(PRIOR)['actual_records']:
    CASES.append(('actual_record_' + k, ('actual_records', k), [{}]))
for k, v in rd(PRIOR)['actual_state'].items():
    CASES.append(('state_' + k, ('actual_state', k), 1 if type(v) is int else not v if type(v) is bool else 'INVENTED'))
CASES.extend([
    ('wrong_action', ('action_source', 'json_pointer'), '/evidence_actions/10'),
    ('prior_grant_dependency', ('material_preparation_dependencies',), ['IPD09']),
    ('self_approval_dependency', ('material_dependencies',), ['IPD12']),
    ('inventory_removed', ('documentary_gap_inventory',), []),
    ('payload_marked_missing', ('documentary_gap_inventory', 4, 'local_exact_payload_bytes_available_only'), False),
    ('future_outcome_as_gap', ('documentary_gap_inventory', 10, 'not_yet_due_actual_outcome_excluded_from_predecision_gap'), False),
    ('receipt_created', ('gap_review_guide', 'actual_genuine_receipt_sufficiency_or_gap_review_created'), True),
    ('guide_mandatory', ('gap_review_guide', 'optional_not_required_to_supply_first_legitimate_lead'), False),
    ('genuine_reviewer_invented', ('own_gap_review_template', 'actual_source_provider_custodian_or_competent_decision_actor_identity_eligibility_and_own_faculty'), {}),
    ('genuine_review_created', ('own_gap_review_template', 'actual_genuine_review_or_decision_created'), True),
    ('genuine_action_performed', ('actual_state', 'actual_I319_genuine_action_performed'), True),
    ('IPD12_completed', ('actual_state', 'actual_IPD12_completed'), True),
    ('external_zero_inferred', ('actual_state', 'actual_external_genuine_body_count'), 0),
    ('retry_granted', ('original_action_limits', 'automatic_retry'), True),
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
    assert len(pins)==1520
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
    return dict(schema='d5.i343-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/source/unit/twelve-gap-rows/documentary-bases/reentry/future-event-exclusion/phase checks,no historical audit execution or independent genuine scope/authority review.',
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1200'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1205 and seal['preserved_published1205']==preserved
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
