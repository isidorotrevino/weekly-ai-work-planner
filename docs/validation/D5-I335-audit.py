#!/usr/bin/env python3
"""I335 documentary preparation only; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'dd1a6c4a4e527bb5fe66307cc6959462d6f824ff'
PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I307-IPD08-DENIED-ACTIONS-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I308-I307-documentary-review.json'
LATEST = P + 'D5-I334-I333-documentary-review.json'
OLD_SEAL = P + 'D5-I334-integrity.json'
CANDIDATE = P + 'D5-I335-IPD08-DENIALS-EVIDENCE-CANDIDATE.json'
CHECK = P + 'D5-I335-preparation-check.json'
AUDIT = P + 'D5-I335-audit.py'
SEAL = P + 'D5-I335-integrity.json'
DOC = 'docs/design/D5-I335-IPD08-DENIALS-EVIDENCE.md'
FILES = {CANDIDATE, CHECK, AUDIT, SEAL, DOC}
PRIOR_FILES = {LATEST, OLD_SEAL, P + 'D5-I334-I333-source-reconstruction.json',
               P + 'D5-I334-audit.py',
               'docs/design/D5-I334-I333-IPD07-WINDOW-CURRENTNESS-REVOCATION-REENTRY-REVIEW.md'}
STATUS = 'PASS_STATIC_SOURCE_ONLY_I319_IPD08_DENIALS_EVIDENCE_PREPARED_NO_GENUINE_INCORPORATION_GRANT_OR_ADMISSION'
EXTRA_CONTROLS = [
    'zero_original_material_dependencies_no_prior_IPD01_IPD09_grant_or_actual_delivery_gate',
    'eight_original_exclusion_cards_not_accepted_or_incorporated_in_genuine_decision',
    'available_original_negative_scope_not_genuine_own_review_positive_faculty_or_acceptance',
    'ambiguous_extra_action_or_permission_leak_defer_revise_under_own_authority_no_execution_or_fabricated_incident',
    'IPD09_joint_exact_genuine_decision_incorporates_denials_not_prior_self_grant_or_automatic_dispatch',
    'legitimate_first_lead_distinct_from_separate_external_inquiry_without_missing_grant_bootstrap',
    'own_documentary_checks_and_requested_public_git_commit_push_not_product_protocol_execution_or_auto_response_publication',
    'empty_denial_review_guides_optional_for_first_legitimate_lead_no_new_entry_gate_or_acceptance_phase'
]


def rd(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path, pointer=''):
    return dict(path=path, sha256=sha(path), json_pointer=pointer)


def input_pins():
    return {**rd(P + 'D5-I334-I333-source-reconstruction.json')['input_pins'],
            **{p: sha(p) for p in PRIOR_FILES}}


def build():
    plan, prior = rd(PLAN), rd(PRIOR)
    action = plan['evidence_actions'][7]
    return dict(
        schema='d5.i335-ipd08-denials-evidence-candidate.v1', increment='I335',
        date='2026-12-03', timezone='Europe/Madrid', base_commit=BASE,
        candidate_id='IPD319-08-DENIALS-EVIDENCE-CANDIDATE-01', status=STATUS,
        action_source=pin(PLAN, '/evidence_actions/7'), exact_action=action,
        original_unit_source=action['original_unit_source'],
        exact_original_unit=action['exact_original_unit'], original_request=pin(REQUEST),
        historical_candidate=pin(PRIOR), historical_documentary_review=pin(PRIOR_REVIEW),
        latest_review=pin(LATEST), input_pins=input_pins(),
        material_preparation_dependencies=action['original_material_dependencies'],
        material_dependencies=[], excluded_action_cards=prior['excluded_action_cards'],
        original_communication_scope=prior['original_communication_scope'],
        genuine_review_template=prior['genuine_review_template'],
        ambiguity_template=prior['ambiguity_template'],
        source_record_guide=plan['source_record_guide'],
        denial_review_guide=dict(
            actual_complete_communication_scope_exclusions_sources_and_provenance=None,
            actual_own_review_actor_operator_custodian_eligibility_faculty_and_reasons=None,
            actual_implicit_extra_action_scope_transfer_or_exact_gap=None,
            actual_genuine_denial_incorporation_decision_body_locator_bytes_digest=None,
            actual_denial_review_or_incorporation_verified=False,
            optional_not_required_to_supply_first_legitimate_lead=True),
        actual_records=prior['actual_records'],
        actual_state={**prior['actual_state'], 'actual_IPD08_completed':False,
                      'actual_I319_genuine_action_performed':False},
        conditional_dispositions=plan['conditional_dispositions'],
        conditional_future_steps=prior['conditional_future_steps'],
        preserved_denial_controls=prior['scope_controls'],
        first_genuine_input=plan['first_genuine_input'], access_controls=plan['access_controls'],
        preserved_requirements=plan['preserved_requirements'], inherited_plan_state=plan['actual_state'],
        scope_controls={**plan['scope_controls'], **{k:True for k in EXTRA_CONTROLS}},
        producer=dict(same_assistant_documentary_preparation_only=True, actor_independent=False,
                      competent_authority_review=False, separate_R08_acceptance=False),
        current_effect={**rd(LATEST)['current_effect'],
                        'I319_IPD08_denials_evidence_documentary_prepared':True},
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_denial_incorporation_authority_grant_delivery_or_automatic_response_publication=True))


def inspect(d):
    # Exact preparation contract checks, not independent genuine authority acceptance.
    assert d == build(), 'preparation contract changed'
    prior, plan, original, request = rd(PRIOR), rd(PLAN), rd(ORIGINAL), rd(REQUEST)
    assert d['material_preparation_dependencies'] == [] and d['material_dependencies'] == []
    assert d['exact_action'] == plan['evidence_actions'][7]
    assert d['exact_original_unit'] == original['resolution_units'][7] == prior['exact_unit']
    assert d['exact_original_unit']['exact_requirement'] == request['authorization_binding_requirements'][7]
    assert rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    assert len(d['excluded_action_cards']) == 8
    for i, card in enumerate(d['excluded_action_cards'], 1):
        assert card['id'] == 'X%02d' % i
        assert card['source'] == pin(REQUEST, '/authorization_binding_requirements/7')
        assert card['actual_own_review'] is None
        assert card['actually_accepted_or_incorporated_in_genuine_decision'] is False
    scope = d['original_communication_scope']
    assert scope['exact_message_source'] == pin(REQUEST, '/exact_proposed_message')
    assert scope['exact_whole_file_list_source'] == pin(REQUEST, '/exact_proposed_attachments')
    assert scope['original_action_limits'] == request['proposed_action_limits']
    assert scope['future_decision_boundary'] == request['future_decision']
    assert d['genuine_review_template']['complete_sources_reviewed'] == []
    assert d['genuine_review_template']['actual_genuine_review_or_decision_created'] is False
    assert all(v is None for k, v in d['ambiguity_template'].items()
               if k != 'execution_to_resolve_authorized')
    assert d['ambiguity_template']['execution_to_resolve_authorized'] is False
    assert len(d['actual_records']) == 6 and all(v == [] for v in d['actual_records'].values())
    state = d['actual_state']
    assert state['original_negative_scope_locally_available'] is True
    assert type(state['actual_attempt_count']) is int and state['actual_attempt_count'] == 0
    assert state['actual_IPD08_satisfied'] is False and state['actual_IPD09_grant'] is False
    assert len(d['conditional_future_steps']) == 5
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_future_steps'])
    assert len(d['conditional_dispositions']) == 4
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_dispositions'])
    assert len(d['preserved_denial_controls']) == 17 and all(d['preserved_denial_controls'].values())
    assert len(d['preserved_requirements']) == 17
    assert len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert d['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == original['access_controls']
    return dict(original_IPD08_actions=1, material_dependencies=0, excluded_action_cards=8,
                empty_original_templates=2, empty_actual_lists=6, conditional_future_steps=5,
                conditional_dispositions=4, scope_controls=len(d['scope_controls']),
                preserved_denial_controls=17, input_pins=1480, preserved_published_files=1165,
                original_negative_scope_locally_available=True,
                actual_denial_review_or_incorporation_verified=False, actual_IPD08_satisfied=False,
                actual_IPD09_grant=False, actual_attempt_count=0, actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in rd(PRIOR)['scope_controls']:
    CASES.append((k, ('preserved_denial_controls', k), False))
for i in range(8):
    for key, value in [('actual_own_review', {}), ('actually_accepted_or_incorporated_in_genuine_decision', True),
                       ('proposed_negative_scope', 'INVENTED')]:
        CASES.append(('card_%d_%s' % (i, key), ('excluded_action_cards', i, key), value))
for k, v in rd(PRIOR)['ambiguity_template'].items():
    CASES.append(('ambiguity_template_' + k, ('ambiguity_template', k), True if v is False else 'INVENTED'))
for k in rd(PRIOR)['actual_records']:
    CASES.append(('actual_record_' + k, ('actual_records', k), [{}]))
for k, v in rd(PRIOR)['actual_state'].items():
    CASES.append(('state_' + k, ('actual_state', k), 1 if type(v) is int else not v if type(v) is bool else 'INVENTED'))
CASES.extend([
    ('wrong_action', ('action_source', 'json_pointer'), '/evidence_actions/6'),
    ('prior_grant_dependency', ('material_preparation_dependencies',), ['IPD09']),
    ('issuer_approval_dependency', ('material_dependencies',), ['IPD01']),
    ('incorporation_verified', ('denial_review_guide', 'actual_denial_review_or_incorporation_verified'), True),
    ('guide_mandatory', ('denial_review_guide', 'optional_not_required_to_supply_first_legitimate_lead'), False),
    ('genuine_reviewer_invented', ('genuine_review_template', 'actual_reviewer_operator_custodian_identity_eligibility_and_own_faculty'), {}),
    ('genuine_review_created', ('genuine_review_template', 'actual_genuine_review_or_decision_created'), True),
    ('genuine_action_performed', ('actual_state', 'actual_I319_genuine_action_performed'), True),
    ('IPD08_completed', ('actual_state', 'actual_IPD08_completed'), True),
    ('retry_granted', ('original_communication_scope', 'original_action_limits', 'automatic_retry'), True),
    ('two_attempts', ('original_communication_scope', 'original_action_limits', 'max_attempts_per_explicitly_approved_unique_endpoint'), 2),
    ('unknown_bindings_grant', ('original_communication_scope', 'future_decision_boundary', 'actual_genuine_grant'), True),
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
    assert len(pins)==1480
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
    return dict(schema='d5.i335-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/source/unit/dependency/denials/communication/ambiguity/phase checks,no historical audit execution or independent genuine scope/authority review.',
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1160'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1165 and seal['preserved_published1165']==preserved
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
