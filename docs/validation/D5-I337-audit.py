#!/usr/bin/env python3
"""I337 documentary preparation only; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '24f8e87dfea99e0c804097510eb4f20678cb56b2'
PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I309-IPD09-EXACT-JOINT-DECISION-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I310-I309-documentary-review.json'
LATEST = P + 'D5-I336-I335-documentary-review.json'
OLD_SEAL = P + 'D5-I336-integrity.json'
TRACE = P + 'D5-I313-IPD11-OUTCOME-TRACE-CANDIDATE.json'
GAPS = P + 'D5-I315-IPD12-MISSING-BINDINGS-CANDIDATE.json'
CANDIDATE = P + 'D5-I337-IPD09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE.json'
CHECK = P + 'D5-I337-preparation-check.json'
AUDIT = P + 'D5-I337-audit.py'
SEAL = P + 'D5-I337-integrity.json'
DOC = 'docs/design/D5-I337-IPD09-EXACT-JOINT-DECISION-EVIDENCE.md'
FILES = {CANDIDATE, CHECK, AUDIT, SEAL, DOC}
PRIOR_FILES = {LATEST, OLD_SEAL, P + 'D5-I336-I335-source-reconstruction.json',
               P + 'D5-I336-audit.py',
               'docs/design/D5-I336-I335-IPD08-DENIALS-DOCUMENTARY-SCOPE-REENTRY-REVIEW.md'}
STATUS = 'PASS_STATIC_SOURCE_ONLY_I319_IPD09_EXACT_JOINT_DECISION_EVIDENCE_PREPARED_NO_GENUINE_DECISION_GRANT_DISPATCH_OR_ADMISSION'
# Explicit current documentary pairs, not genuine approvals or new dependencies.
DEPENDENCY_FILES = [
    ('IPD01', 0, 'D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE.json', 'D5-I322-I321-documentary-review.json'),
    ('IPD02', 1, 'D5-I323-IPD02-OPERATOR-AUTHORITY-EVIDENCE-CANDIDATE.json', 'D5-I324-I323-documentary-review.json'),
    ('IPD03', 2, 'D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json', 'D5-I326-I325-documentary-review.json'),
    ('IPD04', 3, 'D5-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json', 'D5-I328-I327-documentary-review.json'),
    ('IPD05', 4, 'D5-I329-IPD05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE.json', 'D5-I330-I329-documentary-review.json'),
    ('IPD06', 5, 'D5-I331-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json', 'D5-I332-I331-documentary-review.json'),
    ('IPD07', 6, 'D5-I333-IPD07-VALIDITY-EVIDENCE-CANDIDATE.json', 'D5-I334-I333-documentary-review.json'),
    ('IPD08', 7, 'D5-I335-IPD08-DENIALS-EVIDENCE-CANDIDATE.json', 'D5-I336-I335-documentary-review.json'),
    ('IPD10', 9, 'D5-I311-IPD10-CHANGE-CONTROL-CANDIDATE.json', 'D5-I312-I311-documentary-review.json'),
    ('IPD11', 10, 'D5-I313-IPD11-OUTCOME-TRACE-CANDIDATE.json', 'D5-I314-I313-documentary-review.json'),
    ('IPD12', 11, 'D5-I315-IPD12-MISSING-BINDINGS-CANDIDATE.json', 'D5-I316-I315-documentary-review.json')
]
EXTRA_CONTROLS = [
    'eleven_original_material_dependencies_exact_not_IPD09_self_dependency_or_presatisfied_flags',
    'current_eleven_candidate_review_pairs_documentary_only_IPD10_12_now_available_not_genuine_evidence',
    'joint_binding_and_finite_endpoint_approval_not_prior_IPD09_grant_or_approved_endpoint_list',
    'three_options_unselected_no_genuine_authorize_reject_defer_body_or_reason_invented',
    'nine_binding_cards_empty_not_new_IPD_gate_lot_RT_or_protocol',
    'IPD11_predecision_own_trace_rule_required_actual_outcome_not_yet_due_not_missing_before_first_grant',
    'no_dispatch_from_decision_separate_explicit_authorized_action_before_dispatch_no_new_acceptance_phase',
    'empty_decision_guides_optional_for_first_legitimate_lead_no_full_final_proof_or_issuer_approval_gate'
]


def rd(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path, pointer=''):
    return dict(path=path, sha256=sha(path), json_pointer=pointer)


def input_pins():
    return {**rd(P + 'D5-I336-I335-source-reconstruction.json')['input_pins'],
            **{p: sha(p) for p in PRIOR_FILES}}


def payload():
    q = rd(REQUEST)
    note = q['exact_proposed_message']['exact_requirement']
    raw = note['text'].encode('utf-8')
    assert len(raw) == note['bytes'] == 2505
    assert hashlib.sha256(raw).hexdigest() == note['sha256']
    files = q['exact_proposed_attachments']
    assert len(files) == 8 and sum(f['bytes'] for f in files) == 839704
    for f in files:
        assert f['whole_document'] is True
        assert len((ROOT / f['path']).read_bytes()) == f['bytes']
        assert sha(f['path']) == f['sha256']
    return q


def build():
    plan, prior, q = rd(PLAN), rd(PRIOR), payload()
    action = plan['evidence_actions'][8]
    dependencies = []
    for identity, i, candidate, review in DEPENDENCY_FILES:
        dependencies.append(dict(
            id=identity, action_source=pin(PLAN, '/evidence_actions/' + str(i)),
            exact_action=plan['evidence_actions'][i], candidate_source=pin(P + candidate),
            documentary_review_source=pin(P + review),
            documentary_basis_not_genuine_review_approval_or_authority=True,
            exact_local_payload_available_only=identity == 'IPD05',
            actual_same_scope_genuine_source_review_or_approval=None, binding_satisfied=False,
            prior_satisfied_flag_not_a_precondition_for_joint_decision=True))
    steps = copy.deepcopy(prior['conditional_future_steps'])
    steps[0]['conditional_action'] = (
        'Carry exact I319/I291/I289 IPD09 action and eleven original dependency units/rules as candidate material.'
        'Pin current IPD01-08 candidate/review pairs and now-existing dedicated IPD10-12 pairs without'
        ' claiming genuine evidence/review/approval;no prior grant required to prepare.'
        'I309 earlier rules-only IPD10-12 description remains historical,not a present absence claim.')
    return dict(
        schema='d5.i337-ipd09-exact-joint-decision-evidence-candidate.v1', increment='I337',
        date='2026-12-03', timezone='Europe/Madrid', base_commit=BASE,
        candidate_id='IPD319-09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE-01', status=STATUS,
        action_source=pin(PLAN, '/evidence_actions/8'), exact_action=action,
        original_unit_source=action['original_unit_source'],
        exact_original_unit=action['exact_original_unit'], original_request=pin(REQUEST),
        historical_candidate=pin(PRIOR), historical_documentary_review=pin(PRIOR_REVIEW),
        latest_review=pin(LATEST), input_pins=input_pins(),
        historical_dependency_table_source=pin(PRIOR, '/material_dependencies'),
        material_preparation_dependencies=action['original_material_dependencies'],
        material_dependencies=dependencies,
        exact_message=q['exact_proposed_message'], exact_files=q['exact_proposed_attachments'],
        payload_totals=prior['payload_totals'], original_action_limits=q['proposed_action_limits'],
        original_future_decision=q['future_decision'], binding_namespace=q['binding_namespace'],
        conditional_decision_options=prior['conditional_decision_options'],
        exact_decision_binding_cards=prior['exact_decision_binding_cards'],
        genuine_decision_body_template=prior['genuine_decision_body_template'],
        separate_dispatch_boundary=prior['separate_dispatch_boundary'],
        trace_phase_split=rd(TRACE)['exact_phase_split'],
        excluded_future_event_fields=rd(GAPS)['excluded_future_event_fields'],
        source_record_guide=plan['source_record_guide'],
        joint_decision_review_guide=dict(
            actual_complete_same_scope_sources_and_required_gap_reconciliation=None,
            actual_genuine_actor_preexisting_faculty_eligibility_currentness_and_own_reasons=None,
            actual_joint_binding_finite_endpoint_interval_denial_change_trace_missing_decision=None,
            actual_reasoned_option_body_locator_bytes_digest_and_provenance=None,
            actual_genuine_joint_decision_created=False,
            optional_not_required_to_supply_first_legitimate_lead=True),
        actual_records=prior['actual_records'],
        actual_state={**prior['actual_state'], 'actual_IPD09_completed':False,
                      'actual_I319_genuine_action_performed':False},
        conditional_dispositions=plan['conditional_dispositions'], conditional_future_steps=steps,
        preserved_decision_controls=prior['scope_controls'],
        first_genuine_input=plan['first_genuine_input'], access_controls=plan['access_controls'],
        preserved_requirements=plan['preserved_requirements'], inherited_plan_state=plan['actual_state'],
        scope_controls={**plan['scope_controls'], **{k:True for k in EXTRA_CONTROLS}},
        producer=dict(same_assistant_documentary_preparation_only=True, actor_independent=False,
                      competent_authority_review=False, separate_R08_acceptance=False),
        current_effect={**rd(LATEST)['current_effect'],
                        'I319_IPD09_exact_joint_decision_evidence_documentary_prepared':True},
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_decision_authority_grant_dispatch_delivery_or_acceptance=True))


def inspect(d):
    # Exact preparation contract, not independent review or a genuine joint decision.
    assert d == build(), 'preparation contract changed'
    prior, plan, original, q = rd(PRIOR), rd(PLAN), rd(ORIGINAL), rd(REQUEST)
    expected = ['IPD%02d' % i for i in list(range(1, 9)) + [10, 11, 12]]
    assert d['material_preparation_dependencies'] == expected
    assert d['exact_action'] == plan['evidence_actions'][8]
    assert d['exact_original_unit'] == original['resolution_units'][8] == prior['exact_unit']
    assert d['exact_original_unit']['exact_requirement'] == q['authorization_binding_requirements'][8]
    assert rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    assert len(d['material_dependencies']) == 11
    for dep, (identity, i, candidate, review) in zip(d['material_dependencies'], DEPENDENCY_FILES):
        c, r = rd(P + candidate), rd(P + review)
        assert dep['id'] == identity and dep['exact_action'] == plan['evidence_actions'][i]
        assert r['subject'] == pin(P + candidate)
        assert c.get('exact_original_unit', c.get('exact_unit')) == original['resolution_units'][i]
        assert dep['actual_same_scope_genuine_source_review_or_approval'] is None
        assert dep['binding_satisfied'] is False
        assert dep['prior_satisfied_flag_not_a_precondition_for_joint_decision'] is True
    assert d['exact_message'] == prior['exact_message'] and d['exact_files'] == prior['exact_files']
    assert d['original_action_limits'] == prior['original_action_limits']
    assert d['original_future_decision'] == prior['original_future_decision']
    assert d['binding_namespace'] == prior['binding_namespace']
    options = d['conditional_decision_options']
    assert [o['option'] for o in options] == q['future_decision']['options']
    assert len(options) == 3
    assert all(o['actual_selected'] is False and o['actual_actor_body_or_reason'] is None
               and o['actual_grant'] is False and o['dispatch_authorized_by_candidate'] is False for o in options)
    assert len(d['exact_decision_binding_cards']) == 9
    for i, card in enumerate(d['exact_decision_binding_cards'], 1):
        assert card['id'] == 'B%02d' % i
        assert card['actual_genuine_binding_or_review'] is None and card['complete_or_approved'] is False
    body = d['genuine_decision_body_template']
    assert body['actual_complete_sources_reviewed'] == []
    assert body['actual_genuine_review_or_decision_created'] is False
    assert all(v is None for k, v in body.items()
               if k not in ['actual_complete_sources_reviewed', 'actual_genuine_review_or_decision_created'])
    assert len(d['actual_records']) == 6 and all(v == [] for v in d['actual_records'].values())
    state = d['actual_state']
    assert state['original_decision_rule_locally_available'] is True
    assert type(state['actual_attempt_count']) is int and state['actual_attempt_count'] == 0
    assert state['actual_IPD09_satisfied'] is False and state['actual_genuine_grant'] is False
    assert len(d['conditional_future_steps']) == 5
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_future_steps'])
    assert d['conditional_future_steps'][1:] == prior['conditional_future_steps'][1:]
    assert len(d['conditional_dispositions']) == 4
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_dispositions'])
    assert len(d['preserved_decision_controls']) == 21 and all(d['preserved_decision_controls'].values())
    assert len(d['preserved_requirements']) == 17
    assert len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert d['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == original['access_controls']
    return dict(original_IPD09_actions=1, material_dependencies=11, current_documentary_pairs=11,
                unselected_decision_options=3, empty_binding_cards=9, empty_actual_lists=6,
                conditional_future_steps=5, conditional_dispositions=4,
                scope_controls=len(d['scope_controls']), preserved_decision_controls=21,
                input_pins=1490, preserved_published_files=1175, original_payload_raw_bytes=842209,
                actual_genuine_joint_decision_created=False, actual_IPD09_satisfied=False,
                actual_genuine_grant=False, actual_attempt_count=0, actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in rd(PRIOR)['scope_controls']:
    CASES.append((k, ('preserved_decision_controls', k), False))
for i in range(11):
    CASES.extend([
        ('dependency_%d_satisfied' % i, ('material_dependencies', i, 'binding_satisfied'), True),
        ('dependency_%d_review_invented' % i, ('material_dependencies', i, 'actual_same_scope_genuine_source_review_or_approval'), {}),
        ('dependency_%d_preapproved' % i, ('material_dependencies', i, 'prior_satisfied_flag_not_a_precondition_for_joint_decision'), False),
        ('dependency_%d_source_removed' % i, ('material_dependencies', i, 'candidate_source'), None)])
for i in range(3):
    for k, v in [('actual_selected', True), ('actual_actor_body_or_reason', {}),
                 ('actual_grant', True), ('dispatch_authorized_by_candidate', True), ('conditional_rule', 'INVENTED')]:
        CASES.append(('option_%d_%s' % (i, k), ('conditional_decision_options', i, k), v))
for i in range(9):
    for k, v in [('actual_genuine_binding_or_review', {}), ('complete_or_approved', True),
                 ('required_source_and_reasoned_binding', 'INVENTED')]:
        CASES.append(('card_%d_%s' % (i, k), ('exact_decision_binding_cards', i, k), v))
for k, v in rd(PRIOR)['genuine_decision_body_template'].items():
    CASES.append(('body_template_' + k, ('genuine_decision_body_template', k), True if v is False else [{}] if v == [] else 'INVENTED'))
for k in rd(PRIOR)['actual_records']:
    CASES.append(('actual_record_' + k, ('actual_records', k), [{}]))
for k, v in rd(PRIOR)['actual_state'].items():
    CASES.append(('state_' + k, ('actual_state', k), 1 if type(v) is int else not v if type(v) is bool else 'INVENTED'))
for k, v in rd(PRIOR)['separate_dispatch_boundary'].items():
    CASES.append(('dispatch_' + k, ('separate_dispatch_boundary', k), False if v is True else 'INVENTED'))
CASES.extend([
    ('wrong_action', ('action_source', 'json_pointer'), '/evidence_actions/7'),
    ('dependencies_waived', ('material_preparation_dependencies',), []),
    ('self_grant_dependency', ('material_preparation_dependencies',), ['IPD09']),
    ('decision_created', ('joint_decision_review_guide', 'actual_genuine_joint_decision_created'), True),
    ('guide_mandatory', ('joint_decision_review_guide', 'optional_not_required_to_supply_first_legitimate_lead'), False),
    ('genuine_action_performed', ('actual_state', 'actual_I319_genuine_action_performed'), True),
    ('IPD09_completed', ('actual_state', 'actual_IPD09_completed'), True),
    ('payload_changed', ('exact_files',), []),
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
    assert len(pins)==1490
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
    return dict(schema='d5.i337-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/source/unit/eleven-dependencies/joint-decision/payload/separate-dispatch/phase checks,no historical audit execution or independent genuine scope/authority review.',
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1170'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1175 and seal['preserved_published1175']==preserved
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
