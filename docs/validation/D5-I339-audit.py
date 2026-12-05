#!/usr/bin/env python3
"""I339 documentary preparation only; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'eccfc8edf70e2a5ec06d9d7a311b7c8b3846c03e'
PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I311-IPD10-CHANGE-CONTROL-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I312-I311-documentary-review.json'
LATEST = P + 'D5-I338-I337-documentary-review.json'
JOINT = P + 'D5-I337-IPD09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE.json'
OLD_SEAL = P + 'D5-I338-integrity.json'
CANDIDATE = P + 'D5-I339-IPD10-CHANGE-CONTROL-EVIDENCE-CANDIDATE.json'
CHECK = P + 'D5-I339-preparation-check.json'
AUDIT = P + 'D5-I339-audit.py'
SEAL = P + 'D5-I339-integrity.json'
DOC = 'docs/design/D5-I339-IPD10-CHANGE-CONTROL-EVIDENCE.md'
FILES = {CANDIDATE, CHECK, AUDIT, SEAL, DOC}
PRIOR_FILES = {LATEST, OLD_SEAL, P + 'D5-I338-I337-source-reconstruction.json',
               P + 'D5-I338-audit.py',
               'docs/design/D5-I338-I337-IPD09-JOINT-DECISION-DISPATCH-REENTRY-REVIEW.md'}
STATUS = 'PASS_STATIC_SOURCE_ONLY_I319_IPD10_CHANGE_CONTROL_EVIDENCE_PREPARED_NO_GENUINE_CHANGE_IMPACT_DECISION_REBIND_OR_ADMISSION'
EXTRA_CONTROLS = [
    'zero_original_material_dependencies_no_prior_IPD09_grant_or_actual_delivery_gate',
    'eleven_original_triggers_and_five_inherited_topics_not_actual_changed_material_or_new_bindings',
    'before_after_original_proposed_claims_separate_no_overwrite_automatic_supersession_or_transfer',
    'eight_A01_A08_cards_unassessed_not_automatically_all_affected_or_unaffected',
    'unknown_impact_trace_faculty_or_dependency_keeps_affected_scope_pending_stop_action',
    'fresh_own_review_and_new_exact_own_decision_before_changed_action_not_grant_retry_or_active_rebind',
    'current_IPD09_candidate_review_documentary_only_not_prior_grant_or_approval_transfer',
    'empty_change_review_guides_optional_for_first_legitimate_lead_no_new_entry_gate_or_acceptance_phase'
]


def rd(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path, pointer=''):
    return dict(path=path, sha256=sha(path), json_pointer=pointer)


def input_pins():
    return {**rd(P + 'D5-I338-I337-source-reconstruction.json')['input_pins'],
            **{p: sha(p) for p in PRIOR_FILES}}


def build():
    plan, prior = rd(PLAN), rd(PRIOR)
    action = plan['evidence_actions'][9]
    return dict(
        schema='d5.i339-ipd10-change-control-evidence-candidate.v1', increment='I339',
        date='2026-12-05', timezone='Europe/Madrid', base_commit=BASE,
        candidate_id='IPD319-10-CHANGE-CONTROL-EVIDENCE-CANDIDATE-01', status=STATUS,
        action_source=pin(PLAN, '/evidence_actions/9'), exact_action=action,
        original_unit_source=action['original_unit_source'],
        exact_original_unit=action['exact_original_unit'], original_request=pin(REQUEST),
        historical_candidate=pin(PRIOR), historical_documentary_review=pin(PRIOR_REVIEW),
        latest_review=pin(LATEST), input_pins=input_pins(),
        material_preparation_dependencies=action['original_material_dependencies'], material_dependencies=[],
        original_change_triggers=prior['original_change_triggers'],
        supplemental_inherited_triggers=prior['supplemental_inherited_triggers'],
        original_boundary_sources=prior['original_boundary_sources'],
        current_joint_decision_basis=dict(candidate_source=pin(JOINT), documentary_review_source=pin(LATEST),
            documentary_basis_not_genuine_decision_approval_or_authority=True,
            not_material_dependency_or_prior_grant_requirement=True, actual_genuine_joint_decision=None),
        before_after_change_template=prior['before_after_change_template'],
        affected_review_cards=prior['affected_review_cards'], own_review_template=prior['own_review_template'],
        source_record_guide=plan['source_record_guide'],
        change_review_guide=dict(
            actual_original_and_proposed_sources_claims_provenance_and_own_access_basis=None,
            actual_exact_difference_trigger_scope_and_required_unknowns=None,
            actual_affected_A01_A08_dependencies_and_invalidation_reasons=None,
            actual_fresh_own_review_actor_faculty_and_new_exact_decision_body_provenance=None,
            actual_change_impact_review_or_new_decision_created=False,
            optional_not_required_to_supply_first_legitimate_lead=True),
        actual_records=prior['actual_records'],
        actual_state={**prior['actual_state'], 'actual_IPD10_completed':False,
                      'actual_I319_genuine_action_performed':False},
        conditional_dispositions=plan['conditional_dispositions'],
        conditional_future_steps=prior['conditional_future_steps'],
        preserved_change_controls=prior['scope_controls'],
        first_genuine_input=plan['first_genuine_input'], access_controls=plan['access_controls'],
        preserved_requirements=plan['preserved_requirements'], inherited_plan_state=plan['actual_state'],
        scope_controls={**plan['scope_controls'], **{k:True for k in EXTRA_CONTROLS}},
        producer=dict(same_assistant_documentary_preparation_only=True, actor_independent=False,
                      competent_authority_review=False, separate_R08_acceptance=False),
        current_effect={**rd(LATEST)['current_effect'],
                        'I319_IPD10_change_control_evidence_documentary_prepared':True},
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_change_impact_review_new_decision_grant_rebind_or_dispatch=True))


def inspect(d):
    # Exact preparation contract, not independent review or actual change/invalidation.
    assert d == build(), 'preparation contract changed'
    prior, plan, original, q = rd(PRIOR), rd(PLAN), rd(ORIGINAL), rd(REQUEST)
    assert d['material_preparation_dependencies'] == [] and d['material_dependencies'] == []
    assert d['exact_action'] == plan['evidence_actions'][9]
    assert d['exact_original_unit'] == original['resolution_units'][9] == prior['exact_unit']
    assert d['exact_original_unit']['exact_requirement'] == q['authorization_binding_requirements'][9]
    assert rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    assert rd(LATEST)['subject'] == pin(JOINT)
    assert rd(JOINT)['exact_original_unit'] == original['resolution_units'][8]
    assert len(d['original_change_triggers']) == 11
    topics = ['note', 'file', 'digest', 'recipient', 'channel', 'endpoint', 'custodian',
              'operator', 'issuer', 'scope', 'validity']
    for i, (row, topic) in enumerate(zip(d['original_change_triggers'], topics), 1):
        assert row['id'] == 'T%02d' % i and row['topic'] == topic
        assert row['source'] == pin(REQUEST, '/authorization_binding_requirements/9')
        assert row['actual_before'] is None and row['actual_after'] is None
        assert row['actual_genuine_change_or_impact_review'] is None and row['change_performed'] is False
    supplement = d['supplemental_inherited_triggers']
    assert supplement['topics'] == ['source', 'body', 'actor', 'epoch', 'policy']
    assert supplement['actual_changes'] == []
    boundary = d['original_boundary_sources']
    assert boundary['exact_message'] == pin(REQUEST, '/exact_proposed_message')
    assert boundary['exact_eight_whole_files'] == pin(REQUEST, '/exact_proposed_attachments')
    assert boundary['action_limits'] == q['proposed_action_limits']
    assert boundary['future_decision'] == q['future_decision']
    assert boundary['binding_namespace'] == q['binding_namespace']
    before_after = d['before_after_change_template']
    assert before_after['actual_original_or_changed_material_received'] is False
    assert before_after['actual_change_applied'] is False
    assert all(v is None for k, v in before_after.items()
               if k not in ['actual_original_or_changed_material_received', 'actual_change_applied'])
    assert len(d['affected_review_cards']) == 8
    for i, row in enumerate(d['affected_review_cards'], 1):
        assert row['id'] == 'A%02d' % i
        assert row['rule_source'] == pin(ORIGINAL, '/resolution_units/9')
        assert row['actual_change_source'] is None and row['actual_affectedness_and_reason'] is None
        assert row['actual_review_or_dependency_invalidation'] is None
        assert row['actual_required_fresh_review_and_decision'] is None
        assert row['affectedness_assessed'] is False and row['accepted_or_reapproved'] is False
    assert d['own_review_template']['complete_sources_reviewed'] == []
    assert d['own_review_template']['actual_genuine_review_or_decision_created'] is False
    assert len(d['actual_records']) == 6 and all(v == [] for v in d['actual_records'].values())
    state = d['actual_state']
    assert state['original_change_rule_locally_available'] is True
    assert type(state['actual_attempt_count']) is int and state['actual_attempt_count'] == 0
    assert state['actual_IPD10_satisfied'] is False and state['actual_IPD09_grant'] is False
    assert state['actual_change_applied'] is False and state['active_rebind_performed'] is False
    assert len(d['conditional_future_steps']) == 5
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_future_steps'])
    assert len(d['conditional_dispositions']) == 4
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_dispositions'])
    assert len(d['preserved_change_controls']) == 19 and all(d['preserved_change_controls'].values())
    assert len(d['preserved_requirements']) == 17
    assert len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert d['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == original['access_controls']
    return dict(original_IPD10_actions=1, material_dependencies=0, original_change_triggers=11,
                supplemental_inherited_topics=5, unassessed_affected_review_cards=8,
                empty_original_templates=2, empty_actual_lists=6, conditional_future_steps=5,
                conditional_dispositions=4, scope_controls=len(d['scope_controls']),
                preserved_change_controls=19, input_pins=1500, preserved_published_files=1185,
                original_change_rule_locally_available=True, actual_change_applied=False,
                actual_change_impact_review_or_new_decision_created=False, actual_IPD10_satisfied=False,
                active_rebind_performed=False, actual_IPD09_grant=False,
                actual_attempt_count=0, actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in rd(PRIOR)['scope_controls']:
    CASES.append((k, ('preserved_change_controls', k), False))
for i in range(11):
    for k, v in [('actual_before', {}), ('actual_after', {}), ('actual_genuine_change_or_impact_review', {}),
                 ('change_performed', True), ('conditional_rule', 'INVENTED')]:
        CASES.append(('trigger_%d_%s' % (i, k), ('original_change_triggers', i, k), v))
for i in range(8):
    for k, v in [('actual_affectedness_and_reason', {}), ('actual_review_or_dependency_invalidation', {}),
                 ('actual_required_fresh_review_and_decision', {}), ('affectedness_assessed', True),
                 ('accepted_or_reapproved', True)]:
        CASES.append(('affected_card_%d_%s' % (i, k), ('affected_review_cards', i, k), v))
for k, v in rd(PRIOR)['before_after_change_template'].items():
    CASES.append(('before_after_' + k, ('before_after_change_template', k), True if v is False else 'INVENTED'))
for k in rd(PRIOR)['actual_records']:
    CASES.append(('actual_record_' + k, ('actual_records', k), [{}]))
for k, v in rd(PRIOR)['actual_state'].items():
    CASES.append(('state_' + k, ('actual_state', k), 1 if type(v) is int else not v if type(v) is bool else 'INVENTED'))
CASES.extend([
    ('wrong_action', ('action_source', 'json_pointer'), '/evidence_actions/8'),
    ('prior_grant_dependency', ('material_preparation_dependencies',), ['IPD09']),
    ('issuer_approval_dependency', ('material_dependencies',), ['IPD01']),
    ('supplement_changed', ('supplemental_inherited_triggers', 'actual_changes'), [{}]),
    ('supplement_waived', ('supplemental_inherited_triggers', 'topics'), []),
    ('joint_decision_invented', ('current_joint_decision_basis', 'actual_genuine_joint_decision'), {}),
    ('joint_grant_prerequisite', ('current_joint_decision_basis', 'not_material_dependency_or_prior_grant_requirement'), False),
    ('impact_verified', ('change_review_guide', 'actual_change_impact_review_or_new_decision_created'), True),
    ('guide_mandatory', ('change_review_guide', 'optional_not_required_to_supply_first_legitimate_lead'), False),
    ('genuine_reviewer_invented', ('own_review_template', 'actual_competent_change_authority_custodian_identity_eligibility_and_faculty'), {}),
    ('genuine_review_created', ('own_review_template', 'actual_genuine_review_or_decision_created'), True),
    ('genuine_action_performed', ('actual_state', 'actual_I319_genuine_action_performed'), True),
    ('IPD10_completed', ('actual_state', 'actual_IPD10_completed'), True),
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
    assert len(pins)==1500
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
    return dict(schema='d5.i339-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/source/unit/eleven-triggers/before-after/affected-review/change-invalidation/phase checks,no historical audit execution or independent genuine scope/authority review.',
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1180'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1185 and seal['preserved_published1185']==preserved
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
