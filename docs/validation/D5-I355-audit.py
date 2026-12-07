#!/usr/bin/env python3
"""I355 IPD04 documentary preparation only; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '0f74f71ce89341ddf3f761a479abca60ccff3cbd'
PLAN = P + 'D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE.json'
ORIGINAL_PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I328-I327-documentary-review.json'
LATEST = P + 'D5-I354-I353-documentary-review.json'
OLD_SEAL = P + 'D5-I354-integrity.json'
CANDIDATE = P + 'D5-I355-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json'
CHECK = P + 'D5-I355-preparation-check.json'
AUDIT = P + 'D5-I355-audit.py'
SEAL = P + 'D5-I355-integrity.json'
DOC = 'docs/design/D5-I355-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE.md'
FILES = {CANDIDATE, CHECK, AUDIT, SEAL, DOC}
PRIOR_FILES = {LATEST, OLD_SEAL, P + 'D5-I354-I353-source-reconstruction.json',
               P + 'D5-I354-audit.py',
               'docs/design/D5-I354-I353-IPD03-RECIPIENTS-CONTACT-REENTRY-REVIEW.md'}
STATUS = 'PASS_STATIC_SOURCE_ONLY_I347_IPD04_CHANNEL_ENDPOINTS_CUSTODIAN_PREPARED_NO_GENUINE_SOURCE_REVIEW_FACULTY_GRANT_OR_ADMISSION'
EXTRA_CONTROLS = ['I347_IPD04_task_exact_IPD01_IPD03_material_dependencies_not_prior_approvals_or_grants',
 'I327_I328_I299_I300_coverage_preserved_not_genuine_channel_use_evidence',
 'I349_I350_and_I353_I354_documentary_basis_not_genuine_faculty_contact_or_scope_match_reviews',
 'eight_channel_cards_and_optional_mapping_not_first_lead_full_proof_or_approved_endpoint_roster',
 'no_endpoint_dedup_normalization_equivalence_or_person_inferred_from_strings_or_probes',
 'empty_channel_inventory_not_service_selection_use_grant_or_transport_fit_verification',
 'unknown_required_attachment_transport_counting_access_cost_constraints_remain_gaps_no_quota_or_service_workaround',
 'actual_I347_task_not_performed_sources_reviews_decisions_empty_no_material_or_contact_permission']


def rd(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path, pointer=''):
    return dict(path=path, sha256=sha(path), json_pointer=pointer)


def input_pins():
    return {**rd(P + 'D5-I354-I353-source-reconstruction.json')['input_pins'],
            **{p: sha(p) for p in PRIOR_FILES}}


def pointers(node):
    if isinstance(node, dict):
        if {'path', 'sha256', 'json_pointer'} <= node.keys():
            assert sha(node['path']) == node['sha256']
            value = rd(node['path'])
            for token in node['json_pointer'].split('/')[1:]:
                token = token.replace('~1', '/').replace('~0', '~')
                value = value[int(token)] if isinstance(value, list) else value[token]
        for value in node.values():
            pointers(value)
    elif isinstance(node, list):
        for value in node:
            pointers(value)


def build():
    plan, prior = rd(PLAN), rd(PRIOR)
    task = plan['acquisition_tasks'][3]
    return dict(
        schema='d5.i355-ipd04-channel-endpoints-custodian-evidence-candidate.v1', increment='I355',
        date='2026-12-07', timezone='Europe/Madrid', base_commit=BASE,
        candidate_id='IPD347-04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE-01', status=STATUS,
        task_source=pin(PLAN, '/acquisition_tasks/3'), exact_acquisition_task=task,
        action_source=task['action_source'], exact_action=task['exact_original_action'],
        original_unit_source=task['exact_original_action']['original_unit_source'],
        exact_original_unit=task['exact_original_action']['exact_original_unit'], original_request=pin(REQUEST),
        historical_candidate=pin(PRIOR), historical_documentary_review=pin(PRIOR_REVIEW),
        latest_review=pin(LATEST), input_pins=input_pins(),
        material_preparation_dependencies=task['original_material_dependencies'], material_dependencies=task['original_material_dependencies'],
        issuer_dependency={**prior['issuer_dependency'],
            'current_task_source':pin(PLAN, '/acquisition_tasks/0'),
            'current_documentary_candidate':pin(P + 'D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE-CANDIDATE.json'),
            'current_documentary_review':pin(P + 'D5-I350-I349-documentary-review.json')},
        recipient_dependency={**prior['recipient_dependency'],
            'current_task_source':pin(PLAN, '/acquisition_tasks/2'),
            'current_documentary_candidate':pin(P + 'D5-I353-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json'),
            'current_documentary_review':pin(LATEST)},
        conditional_genuine_work=task['conditional_genuine_work'],
        expected_material_or_own_review_output=task['expected_material_or_own_review_output'],
        coverage_cards=prior['coverage_cards'], channel_endpoint_inventory=prior['channel_endpoint_inventory'], source_record_guide=plan['source_record_guide'],
        channel_endpoint_mapping_guide=prior['channel_endpoint_mapping_guide'],
        first_material_packet=plan['first_material_packet'],
        conditional_dispositions=plan['conditional_dispositions'],
        first_genuine_input=plan['first_genuine_input'], access_controls=plan['access_controls'],
        preserved_requirements=plan['preserved_requirements'], original_payload_sources=plan['original_payload_sources'],
        preserved_channel_controls=prior['scope_controls'], inherited_plan_state=plan['actual_state'],
        actual_state={**prior['actual_state'], 'actual_I347_task_performed':False,
                      'actual_I347_task_completed':False, 'actual_material_received':False},
        execution_authorized_by_candidate=False,
        scope_controls={**plan['scope_controls'], **{k:True for k in EXTRA_CONTROLS}},
        producer=dict(same_assistant_documentary_preparation_only=True, actor_independent=False,
                      competent_authority_review=False, separate_R08_acceptance=False),
        current_effect={**rd(LATEST)['current_effect'],
                        'I347_IPD04_channel_endpoints_custodian_evidence_documentary_prepared':True},
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_source_receipt_review_authority_contact_grant_or_acceptance=True))


def inspect(d):
    # Exact preparation contract, not independent review or genuine channel/use evidence.
    assert d == build(), 'preparation contract changed'
    prior, plan, original_plan, original, q = rd(PRIOR), rd(PLAN), rd(ORIGINAL_PLAN), rd(ORIGINAL), rd(REQUEST)
    task = plan['acquisition_tasks'][3]
    assert d['task_source'] == pin(PLAN, '/acquisition_tasks/3') and d['exact_acquisition_task'] == task
    issuer = P + 'D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE-CANDIDATE.json'
    assert rd(LATEST)['subject'] == pin(P + 'D5-I353-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json') and rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    assert d['exact_action'] == original_plan['evidence_actions'][3] == prior['exact_action']
    assert d['exact_original_unit'] == original['resolution_units'][3] == prior['exact_original_unit']
    assert d['exact_original_unit']['exact_requirement'] == q['authorization_binding_requirements'][3]
    assert d['material_preparation_dependencies'] == ['IPD01', 'IPD03'] and d['material_dependencies'] == ['IPD01', 'IPD03']
    dep=d['issuer_dependency']
    assert dep['current_task_source'] == pin(PLAN, '/acquisition_tasks/0')
    assert dep['current_documentary_candidate'] == pin(issuer) and dep['current_documentary_review'] == pin(P + 'D5-I350-I349-documentary-review.json')
    assert dep['actual_genuine_IPD01_chain_or_faculty'] is None
    assert dep['actual_channel_use_scope_match_review'] is None
    assert dep['IPD01_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation'] is False
    assert d['conditional_genuine_work'] == task['conditional_genuine_work']
    assert d['expected_material_or_own_review_output'] == task['expected_material_or_own_review_output']
    recipient=d['recipient_dependency']
    assert recipient['current_task_source'] == pin(PLAN, '/acquisition_tasks/2')
    assert recipient['current_documentary_candidate'] == pin(P + 'D5-I353-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json')
    assert recipient['current_documentary_review'] == pin(LATEST)
    assert recipient['actual_genuine_recipient_contact_mapping'] is None
    assert recipient['actual_channel_scope_match_review'] is None
    assert recipient['IPD03_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation'] is False
    inventory=d['channel_endpoint_inventory']
    assert inventory == prior['channel_endpoint_inventory']
    assert inventory['actual_proposed_exact_endpoints'] == []
    assert inventory['actual_recipient_endpoint_channel_custodian_mappings'] == []
    for key in ['actual_approved_endpoint_list','actual_external_endpoint_inventory_or_count',
                'actual_genuine_channel_use_constraint_review','actual_required_constraint_inventory']:
        assert inventory[key] is None
    for key in ['actual_use_or_delivery_granted','actual_channel_selected_or_provisioned','actual_transport_fit_verified']:
        assert inventory[key] is False
    assert inventory['no_endpoint_dedup_normalization_or_equivalence_inferred_from_strings'] is True
    assert len(d['coverage_cards']) == 8
    for i, card in enumerate(d['coverage_cards'], 1):
        assert card['id'] == 'C%02d' % i
        assert card['actual_material_received'] is None and card['actual_genuine_own_review'] is None
        assert card['provided'] is False and card['verified'] is False
        nested = card['exact_documentary_coverage']
        assert nested['actual_material_or_reference'] is None and nested['actual_supplier_claim'] is None
        assert nested['actual_verified_fact_or_competent_review'] is None
        assert nested['provided'] is False and nested['verified'] is False
    assert d['source_record_guide'] == prior['source_record_guide']
    assert len(d['source_record_guide']['fields']) == 9
    assert all(v is None for v in d['source_record_guide']['actual_record'].values())
    mapping = d['channel_endpoint_mapping_guide']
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
    assert len(d['preserved_channel_controls']) == 35 and all(d['preserved_channel_controls'].values())
    state = d['actual_state']
    for key in ['sources_received', 'own_reviews', 'reasoned_decisions', 'gaps_or_changes']:
        assert state[key] == []
    assert state['IPD04_satisfied'] is False and state['actual_IPD09_grant'] is False
    assert state['actual_I347_task_performed'] is False and state['actual_material_received'] is False
    assert type(state['actual_attempts']) is int and state['actual_attempts'] == 0
    assert state['external_complete_source_inventory'] is None
    assert d['execution_authorized_by_candidate'] is False
    return dict(original_IPD04_tasks=1, material_dependencies=2, coverage_cards=8,
                source_guide_fields=9, clause_mapping_fields=10, empty_actual_lists=4,
                unperformed_conditional_dispositions=4, scope_controls=len(d['scope_controls']),
                preserved_channel_controls=35, input_pins=1580, preserved_published_files=1265,
                actual_material_received=False, genuine_channel_endpoints_custodian_or_use_verified=False,
                actual_I347_task_performed=False, IPD04_satisfied=False, external_source_inventory=None,
                actual_attempts=0, actual_IPD09_grant=False, actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in rd(PRIOR)['scope_controls']:
    CASES.append((k, ('preserved_channel_controls', k), False))
for i in range(8):
    for k, v in [('actual_material_received', {}), ('actual_genuine_own_review', {}), ('provided', True), ('verified', True)]:
        CASES.append(('coverage_%d_%s' % (i, k), ('coverage_cards', i, k), v))
    for k, v in [('actual_material_or_reference', {}), ('actual_supplier_claim', {}), ('actual_verified_fact_or_competent_review', {}),
                 ('provided', True), ('verified', True), ('review_boundary', 'INVENTED')]:
        CASES.append(('coverage_nested_%d_%s' % (i, k), ('coverage_cards', i, 'exact_documentary_coverage', k), v))
for k in rd(PRIOR)['channel_endpoint_mapping_guide']['actual_mapping']:
    CASES.append(('mapping_' + k, ('channel_endpoint_mapping_guide', 'actual_mapping', k), 'INVENTED'))
for k, v in rd(PRIOR)['actual_state'].items():
    CASES.append(('state_' + k, ('actual_state', k), 1 if type(v) is int else not v if type(v) is bool else [{}] if v == [] else 'INVENTED'))
for k,v in rd(PRIOR)['channel_endpoint_inventory'].items():
    CASES.append(('inventory_'+k,('channel_endpoint_inventory',k),
                  not v if type(v) is bool else [{}] if v==[] else 'INVENTED'))
CASES.extend([
    ('recipient_mapping_invented', ('recipient_dependency','actual_genuine_recipient_contact_mapping'), {}),
    ('channel_review_invented', ('recipient_dependency','actual_channel_scope_match_review'), {}),
    ('recipient_approval_before_lead', ('recipient_dependency','IPD03_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation'), True),
    ('recipient_task_wrong', ('recipient_dependency','current_task_source','json_pointer'), '/acquisition_tasks/3')
])
CASES.extend([
    ('issuer_current_task_wrong', ('issuer_dependency','current_task_source','json_pointer'), '/acquisition_tasks/3'),
    ('wrong_task', ('task_source', 'json_pointer'), '/acquisition_tasks/0'),
    ('issuer_dependency_waived', ('material_dependencies',), []),
    ('issuer_review_invented', ('issuer_dependency','actual_channel_use_scope_match_review'), {}),
    ('issuer_chain_invented', ('issuer_dependency','actual_genuine_IPD01_chain_or_faculty'), {}),
    ('issuer_approval_before_lead', ('issuer_dependency','IPD01_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation'), True),
    ('prior_grant_dependency', ('material_preparation_dependencies',), ['IPD09']),
    ('full_proof_before_lead', ('first_material_packet', 'identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead'), False),
    ('external_inquiry_granted', ('first_material_packet', 'actual_external_inquiry_authorized'), True),
    ('context_invented', ('first_material_packet', 'actual_material_or_gap_received'), {}),
    ('source_record_created', ('source_record_guide', 'actual_record_created'), True),
    ('source_record_mandatory', ('source_record_guide', 'optional_guide_not_prerequisite_for_legitimate_lead'), False),
    ('mapping_created', ('channel_endpoint_mapping_guide', 'actual_record_created'), True),
    ('mapping_accepted', ('channel_endpoint_mapping_guide', 'actual_verified_or_accepted'), True),
    ('mapping_mandatory', ('channel_endpoint_mapping_guide', 'optional_not_prerequisite_for_first_legitimate_lead'), False),
    ('positive_chain_waived', ('channel_endpoint_mapping_guide', 'complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision'), False),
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
    assert len(pins)==1580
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
    return dict(schema='d5.i355-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/I347-task/original-action/channel-endpoint-custodian-coverage/two-dependencies/channel-mapping-inventory/reentry/phase checks,no historical audit execution or independent genuine scope/authority review.',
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1260'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1265 and seal['preserved_published1265']==preserved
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
