#!/usr/bin/env python3
"""I341 documentary preparation only; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'd953a485346fdb5f2007414bebdeab65a926d74c'
PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I313-IPD11-OUTCOME-TRACE-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I314-I313-documentary-review.json'
LATEST = P + 'D5-I340-I339-documentary-review.json'
JOINT = P + 'D5-I337-IPD09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE.json'
JOINT_REVIEW = P + 'D5-I338-I337-documentary-review.json'
CHANGE = P + 'D5-I339-IPD10-CHANGE-CONTROL-EVIDENCE-CANDIDATE.json'
OLD_SEAL = P + 'D5-I340-integrity.json'
CANDIDATE = P + 'D5-I341-IPD11-OUTCOME-TRACE-EVIDENCE-CANDIDATE.json'
CHECK = P + 'D5-I341-preparation-check.json'
AUDIT = P + 'D5-I341-audit.py'
SEAL = P + 'D5-I341-integrity.json'
DOC = 'docs/design/D5-I341-IPD11-OUTCOME-TRACE-EVIDENCE.md'
FILES = {CANDIDATE, CHECK, AUDIT, SEAL, DOC}
PRIOR_FILES = {LATEST, OLD_SEAL, P + 'D5-I340-I339-source-reconstruction.json',
               P + 'D5-I340-audit.py',
               'docs/design/D5-I340-I339-IPD10-CHANGE-CONTROL-INVALIDATION-REENTRY-REVIEW.md'}
STATUS = 'PASS_STATIC_SOURCE_ONLY_I319_IPD11_OUTCOME_TRACE_EVIDENCE_PREPARED_NO_GENUINE_TRACE_REVIEW_DELIVERY_OUTCOME_GRANT_OR_ADMISSION'
CONTEXT_FILES = [('IPD09', 8, JOINT, JOINT_REVIEW), ('IPD10', 9, CHANGE, LATEST)]
EXTRA_CONTROLS = [
    'zero_original_material_dependencies_no_prior_IPD09_grant_or_actual_delivery_gate',
    'six_predecision_trace_rule_cards_not_genuine_faculty_review_or_role_appointments',
    'actual_future_outcome_not_yet_due_not_first_grant_input_IPD12_gap_or_new_entry_gate',
    'missing_required_own_trace_rule_faculty_scope_still_defers_positive_decision',
    'six_outcome_cases_conditional_event_decision_null_record_retry_false_no_fabricated_fact',
    'no_ack_transport_hash_or_annotation_as_authority_authenticity_operational_receipt_or_acceptance',
    'current_IPD09_IPD10_documentary_context_not_material_dependencies_grants_or_approval_transfer',
    'empty_trace_review_guides_optional_for_first_legitimate_lead_no_full_final_proof_or_issuer_approval_gate'
]


def rd(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path, pointer=''):
    return dict(path=path, sha256=sha(path), json_pointer=pointer)


def input_pins():
    return {**rd(P + 'D5-I340-I339-source-reconstruction.json')['input_pins'],
            **{p: sha(p) for p in PRIOR_FILES}}


def build():
    plan, prior = rd(PLAN), rd(PRIOR)
    action = plan['evidence_actions'][10]
    context = [dict(id=identity, candidate_source=pin(candidate), documentary_review_source=pin(review),
                    documentary_basis_not_genuine_decision_approval_or_authority=True,
                    not_material_dependency_or_prior_grant_requirement=True, actual_genuine_own_review_or_decision=None)
               for identity, i, candidate, review in CONTEXT_FILES]
    return dict(
        schema='d5.i341-ipd11-outcome-trace-evidence-candidate.v1', increment='I341',
        date='2026-12-05', timezone='Europe/Madrid', base_commit=BASE,
        candidate_id='IPD319-11-OUTCOME-TRACE-EVIDENCE-CANDIDATE-01', status=STATUS,
        action_source=pin(PLAN, '/evidence_actions/10'), exact_action=action,
        original_unit_source=action['original_unit_source'],
        exact_original_unit=action['exact_original_unit'], original_request=pin(REQUEST),
        historical_candidate=pin(PRIOR), historical_documentary_review=pin(PRIOR_REVIEW),
        latest_review=pin(LATEST), input_pins=input_pins(),
        material_preparation_dependencies=action['original_material_dependencies'], material_dependencies=[],
        predecision_trace_rule_cards=prior['predecision_trace_rule_cards'],
        exact_phase_split=prior['exact_phase_split'], original_boundary_sources=prior['original_boundary_sources'],
        current_documentary_context=context,
        own_trace_review_template=prior['own_trace_review_template'],
        deferred_actual_outcome_template=prior['deferred_actual_outcome_template'],
        conditional_outcome_guidance=prior['conditional_outcome_guidance'],
        source_record_guide=plan['source_record_guide'],
        trace_review_guide=dict(
            actual_predecision_trace_actor_faculty_scope_custody_and_access_sources=None,
            actual_source_supported_uncertainty_limits_and_own_review_reasons=None,
            actual_own_review_body_locator_bytes_digest_and_provenance=None,
            actual_required_predecision_gaps_distinct_from_not_yet_due_event=None,
            actual_genuine_trace_review_created=False,
            optional_not_required_to_supply_first_legitimate_lead=True),
        actual_records=prior['actual_records'],
        actual_state={**prior['actual_state'], 'actual_IPD11_completed':False,
                      'actual_I319_genuine_action_performed':False},
        conditional_dispositions=plan['conditional_dispositions'],
        conditional_future_steps=prior['conditional_future_steps'],
        preserved_trace_controls=prior['scope_controls'],
        first_genuine_input=plan['first_genuine_input'], access_controls=plan['access_controls'],
        preserved_requirements=plan['preserved_requirements'], inherited_plan_state=plan['actual_state'],
        scope_controls={**plan['scope_controls'], **{k:True for k in EXTRA_CONTROLS}},
        producer=dict(same_assistant_documentary_preparation_only=True, actor_independent=False,
                      competent_authority_review=False, separate_R08_acceptance=False),
        current_effect={**rd(LATEST)['current_effect'],
                        'I319_IPD11_outcome_trace_evidence_documentary_prepared':True},
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_trace_review_event_annotation_grant_dispatch_or_acceptance=True))


def inspect(d):
    # Exact preparation contract, not independent review or actual delivery/outcome annotation.
    assert d == build(), 'preparation contract changed'
    prior, plan, original, q = rd(PRIOR), rd(PLAN), rd(ORIGINAL), rd(REQUEST)
    assert d['material_preparation_dependencies'] == [] and d['material_dependencies'] == []
    assert d['exact_action'] == plan['evidence_actions'][10]
    assert d['exact_original_unit'] == original['resolution_units'][10] == prior['exact_unit']
    assert d['exact_original_unit']['exact_requirement'] == q['authorization_binding_requirements'][10]
    assert rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    for row, (identity, i, candidate, review) in zip(d['current_documentary_context'], CONTEXT_FILES):
        assert row['id'] == identity and rd(review)['subject'] == pin(candidate)
        assert rd(candidate)['exact_original_unit'] == original['resolution_units'][i]
        assert row['actual_genuine_own_review_or_decision'] is None
    assert len(d['predecision_trace_rule_cards']) == 6
    for i, row in enumerate(d['predecision_trace_rule_cards'], 1):
        assert row['id'] == 'R%02d' % i and row['actual_own_authority_or_review'] is None
        assert row['genuinely_bound_or_approved'] is False
    phase = d['exact_phase_split']
    assert phase['source'] == pin(REQUEST, '/authorization_binding_requirements/10')
    assert phase['actual_delivery_outcome'] is None and phase['actual_receipt'] is None
    assert phase['actual_post_delivery_time'] is None
    for k in ['actual_outcome_requires_separate_genuine_authorization_and_performed_delivery',
              'actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite',
              'missing_required_trace_rule_or_own_scope_still_blocks_positive_decision',
              'IPD12_missing_predecision_bindings_does_not_include_not_yet_due_actual_outcome',
              'no_future_event_as_new_entry_prelaunch_condition']:
        assert phase[k] is True
    boundary = d['original_boundary_sources']
    assert boundary['exact_message'] == pin(REQUEST, '/exact_proposed_message')
    assert boundary['exact_eight_whole_files'] == pin(REQUEST, '/exact_proposed_attachments')
    assert boundary['action_limits'] == q['proposed_action_limits']
    assert boundary['future_decision'] == q['future_decision']
    assert boundary['binding_namespace'] == q['binding_namespace']
    assert d['own_trace_review_template']['complete_sources_reviewed'] == []
    assert d['own_trace_review_template']['actual_genuine_review_or_decision_created'] is False
    outcome = d['deferred_actual_outcome_template']
    assert outcome['actual_genuine_delivery_performed'] is False
    assert outcome['actual_outcome_annotation_performed'] is False
    assert all(v is None for k, v in outcome.items()
               if k not in ['actual_genuine_delivery_performed', 'actual_outcome_annotation_performed'])
    assert len(d['conditional_outcome_guidance']) == 6
    for i, row in enumerate(d['conditional_outcome_guidance'], 1):
        assert row['id'] == 'O%02d' % i
        assert row['actual_event'] is None and row['actual_decision'] is None
        assert row['actual_record_created'] is False and row['further_action_or_retry_granted'] is False
    assert len(d['actual_records']) == 6 and all(v == [] for v in d['actual_records'].values())
    state = d['actual_state']
    assert state['original_trace_rule_locally_available'] is True
    assert type(state['actual_attempt_count']) is int and state['actual_attempt_count'] == 0
    assert state['actual_IPD11_satisfied'] is False and state['actual_IPD09_grant'] is False
    assert state['actual_delivery_performed'] is False and state['actual_outcome_annotation_performed'] is False
    assert len(d['conditional_future_steps']) == 5
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_future_steps'])
    assert len(d['conditional_dispositions']) == 4
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_dispositions'])
    assert len(d['preserved_trace_controls']) == 20 and all(d['preserved_trace_controls'].values())
    assert len(d['preserved_requirements']) == 17
    assert len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert d['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == original['access_controls']
    return dict(original_IPD11_actions=1, material_dependencies=0, predecision_trace_rule_cards=6,
                conditional_outcome_cases=6, empty_original_templates=2, empty_actual_lists=6,
                conditional_future_steps=5, conditional_dispositions=4, scope_controls=len(d['scope_controls']),
                preserved_trace_controls=20, input_pins=1510, preserved_published_files=1195,
                original_trace_rule_locally_available=True, actual_genuine_trace_review_created=False,
                actual_delivery_performed=False, actual_outcome_annotation_performed=False,
                actual_IPD11_satisfied=False, actual_IPD09_grant=False,
                actual_attempt_count=0, actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in rd(PRIOR)['scope_controls']:
    CASES.append((k, ('preserved_trace_controls', k), False))
for i in range(6):
    for k, v in [('actual_own_authority_or_review', {}), ('genuinely_bound_or_approved', True), ('proposed_rule', 'INVENTED')]:
        CASES.append(('trace_card_%d_%s' % (i, k), ('predecision_trace_rule_cards', i, k), v))
    for k, v in [('actual_event', {}), ('actual_decision', {}), ('actual_record_created', True),
                 ('further_action_or_retry_granted', True), ('conditional_rule', 'INVENTED')]:
        CASES.append(('outcome_%d_%s' % (i, k), ('conditional_outcome_guidance', i, k), v))
for k, v in rd(PRIOR)['deferred_actual_outcome_template'].items():
    CASES.append(('deferred_outcome_' + k, ('deferred_actual_outcome_template', k), True if v is False else 'INVENTED'))
for k, v in rd(PRIOR)['exact_phase_split'].items():
    if k != 'source':
        CASES.append(('phase_' + k, ('exact_phase_split', k), False if v is True else 'INVENTED'))
for k in rd(PRIOR)['actual_records']:
    CASES.append(('actual_record_' + k, ('actual_records', k), [{}]))
for k, v in rd(PRIOR)['actual_state'].items():
    CASES.append(('state_' + k, ('actual_state', k), 1 if type(v) is int else not v if type(v) is bool else 'INVENTED'))
CASES.extend([
    ('wrong_action', ('action_source', 'json_pointer'), '/evidence_actions/9'),
    ('prior_grant_dependency', ('material_preparation_dependencies',), ['IPD09']),
    ('delivery_dependency', ('material_dependencies',), ['ACTUAL_DELIVERY']),
    ('context_joint_decision_invented', ('current_documentary_context', 0, 'actual_genuine_own_review_or_decision'), {}),
    ('context_change_decision_invented', ('current_documentary_context', 1, 'actual_genuine_own_review_or_decision'), {}),
    ('context_grant_required', ('current_documentary_context', 0, 'not_material_dependency_or_prior_grant_requirement'), False),
    ('trace_review_created', ('trace_review_guide', 'actual_genuine_trace_review_created'), True),
    ('guide_mandatory', ('trace_review_guide', 'optional_not_required_to_supply_first_legitimate_lead'), False),
    ('genuine_reviewer_invented', ('own_trace_review_template', 'actual_custodian_operator_reviewer_identity_eligibility_and_own_faculty'), {}),
    ('genuine_review_created', ('own_trace_review_template', 'actual_genuine_review_or_decision_created'), True),
    ('genuine_action_performed', ('actual_state', 'actual_I319_genuine_action_performed'), True),
    ('IPD11_completed', ('actual_state', 'actual_IPD11_completed'), True),
    ('retry_granted', ('original_boundary_sources', 'action_limits', 'automatic_retry'), True),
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
    assert len(pins)==1510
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
    return dict(schema='d5.i341-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/source/unit/predecision-trace/deferred-outcome/uncertainty/phase checks,no historical audit execution or independent genuine scope/authority review.',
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1190'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1195 and seal['preserved_published1195']==preserved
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
