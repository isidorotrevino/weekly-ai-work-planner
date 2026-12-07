#!/usr/bin/env python3
"""I354 separate documentary IPD03 review; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'b270e8110b8257b74f6dcd9d1a137aac3a7d7d3a'
PLAN = P + 'D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE.json'
ORIGINAL_PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I326-I325-documentary-review.json'
COVERAGE_SOURCE = P + 'D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY-CANDIDATE.json'
LATEST = 'docs/validation/D5-I352-I351-documentary-review.json'
SUBJECT = P + 'D5-I353-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json'
OLD_SEAL = P + 'D5-I353-integrity.json'
PRIOR_FILES = {SUBJECT, OLD_SEAL, P + 'D5-I353-audit.py', P + 'D5-I353-preparation-check.json',
               'docs/design/D5-I353-IPD03-RECIPIENTS-CONTACT-EVIDENCE.md'}
RECON = P + 'D5-I354-I353-source-reconstruction.json'
REVIEW = P + 'D5-I354-I353-documentary-review.json'
AUDIT = P + 'D5-I354-audit.py'
SEAL = P + 'D5-I354-integrity.json'
DOC = 'docs/design/D5-I354-I353-IPD03-RECIPIENTS-CONTACT-REENTRY-REVIEW.md'
FILES = {RECON, REVIEW, AUDIT, SEAL, DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_I347_IPD03_RECIPIENTS_CONTACT_REENTRY_REVIEW_NO_GENUINE_SOURCE_FACULTY_GRANT_OR_ADMISSION'
EXTRA_CONTROLS = ['I347_IPD03_task_exact_IPD01_material_dependency_not_prior_approval_or_grant',
 'I325_I326_I297_I298_coverage_preserved_not_genuine_recipient_or_contact_evidence',
 'I349_I350_issuer_basis_not_genuine_contact_chain_or_scope_match_review',
 'eight_recipient_cards_not_EA_appointments_or_mandatory_first_lead_proof',
 'optional_recipient_mapping_and_empty_inventory_not_approved_roster_or_contact_permission',
 'no_alias_merge_unique_human_count_or_identity_inferred_from_string_account_endpoint',
 'IPD04_channel_endpoint_custodian_material_IPD09_joint_recipients_channel_payload_decision',
 'actual_I347_task_not_performed_sources_reviews_decisions_empty_no_material_or_contact_permission']

SCOPE_KEYS = ['plan_only_no_material_contact_delivery_or_decision_performed',
 'original_twelve_bindings_groups_and_material_dependencies_not_new_lots_or_gates',
 'first_legitimate_context_reference_custodian_or_gap_before_DB01_IPD_or_request_approval',
 'record_guide_not_mandatory_lead_intake_checklist_or_new_protocol_acceptance',
 'external_inquiry_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty',
 'expected_sources_not_received_material_or_contact_permission_no_missing_grant_bootstrap',
 'IPD05_local_payload_available_own_content_review_missing_no_new_payload_acquisition',
 'IPD09_joint_binding_endpoint_decision_no_prior_self_grant_or_presatisfied_flags',
 'IPD11_trace_rule_faculty_scope_predecision_actual_outcome_only_after_authorized_performed_future_delivery',
 'IPD12_no_self_approval_future_event_gap_or_global_absence_inference',
 'any_actually_required_missing_source_binding_faculty_scope_currentness_constraint_no_grant_no_send_SD01',
 'no_genuine_reject_defer_or_positive_decision_fabricated_from_plan_PASS_or_pending_state',
 'no_invented_people_channels_calendar_provider_duration_external_count_or_unavailable_response',
 'no_auto_dispatch_after_collection_review_decision_annotation_separate_authorized_action_before_dispatch',
 'original_attempt_denial_change_uncertainty_no_free_retry_and_all_inherited_boundaries_intact',
 'affected_A01_A08_invalidation_before_progress_no_transfer_supersession_rebind',
 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_or_Reader_input',
 'full_DB01_A01_RT02_RT05_genuine_R06_R08_not_satisfied_by_IPD_contact_permission',
 'all14_exclusions_no_W02_acceptance_future_roster_CE10_reverse_gate_or_blanket_R01_R02',
 'both_Readers_global_costs_caps_guards_outputs_quotas_reserves_unchanged_no_fit_CPU900_or_free_work',
 'CE12_private_deferred_no_final_event_new_entry_prelaunch_condition_claim_not_own_precondition',
 'same_assistant_checks_not_genuine_competent_independent_authority_review_or_R08_acceptance',
 'no_product_component_crypto_probe_config_or_quota_reserve_change',
 'I319_IPD03_action_exact_IPD01_material_dependency_not_prior_grant_or_new_gate',
 'historical_I297_I298_basis_not_superseded_or_genuine_contact_authority',
 'eight_coverage_cards_and_guides_not_mandatory_full_proof_for_first_legitimate_lead',
 'optional_recipient_mapping_not_approved_roster_intake_or_contact_permission',
 'human_identity_or_record_availability_not_contact_faculty_or_private_access',
 'no_EA01_R06_R08_nomination_enrollment_or_role_prerequisite_to_supply_lead',
 'no_person_or_alias_merge_unique_human_count_or_distinctness_inferred_from_string_account_endpoint',
 'IPD04_owns_channel_endpoint_custodian_evidence_IPD09_joint_recipients_channel_payload_approval',
 'IPD01_documentary_candidates_not_genuine_contact_chain_or_scope_match_review',
 'IPD01_material_dependency_not_approval_first_gate_for_legitimate_lead_or_empty_preparation']

CHAIN_FIELDS = ['supplied_candidate_human_aliases_and_ambiguities_claim',
 'existing_project_context_knowledge_or_record_custody_function',
 'existing_contact_authority_body_and_complete_antecedents_or_exact_gap',
 'exact_clause_locator_and_IPD01_contact_faculty_scope_match',
 'finite_recipient_source_function_scope_mapping_and_unresolved_duplicates',
 'source_validity_currentness_revocation_claim_and_limits',
 'provider_custodian_provenance_and_own_read_supply_access_basis',
 'raw_bytes_supplied_digest_and_separate_authenticity_claims',
 'affected_dependencies_assumptions_changes_or_conflicts',
 'actual_competent_own_review_identity_contact_scope_reasons_body']

CARD_CLAUSES = [['not canonical human identity or contact legitimacy',
  'Do not infer person or merge aliases',
  'assign EA01/R06/R08'],
 ['not EA01/R06/R08 appointment or evidence acceptance',
  'do not require final authority roles to report a lead'],
 ['not genuine IPD01 faculty',
  'does not authorize contact or private access',
  'No external lookup/contact/fetch'],
 ['IPD04 owns finite channel/endpoints/custodian evidence',
  'IPD09 approves exact recipients jointly',
  'no recipient approval or dispatch'],
 ['not external absence or complete approved roster',
  'No predictive names/digests/unique-human counts',
  'without automatic supersession'],
 ['Host time/hash/new assertion not currentness proof',
  'Unknown required validity/contact scope or mismatch keeps IPD03 pending'],
 ['integrity not authenticity/canonical human/contact faculty/currentness/acceptance',
  'No crypto/codec/signing/keygen/operational verification'],
 ['not genuine identity/contact review or R08 acceptance',
  'Applicable14 exclusions/current preparers preserved',
  'no automatic satisfaction/grant/contact or transfer']]

def rd(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path, pointer=''):
    return dict(path=path, sha256=sha(path), json_pointer=pointer)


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


def inspect(d):
    plan,original_plan,original,q,prior,coverage=rd(PLAN),rd(ORIGINAL_PLAN),rd(ORIGINAL),rd(REQUEST),rd(PRIOR),rd(COVERAGE_SOURCE)
    task=plan['acquisition_tasks'][2]
    assert d['schema']=='d5.i353-ipd03-recipients-contact-evidence-candidate.v1'
    assert d['increment']=='I353' and d['date']=='2026-12-07' and d['timezone']=='Europe/Madrid'
    assert d['base_commit']=='60c05322b7d53296afe4f65fdc82059307b9df84'
    assert d['status']=='PASS_STATIC_SOURCE_ONLY_I347_IPD03_RECIPIENTS_CONTACT_PREPARED_NO_GENUINE_SOURCE_REVIEW_FACULTY_GRANT_OR_ADMISSION'
    assert d['candidate_id']=='IPD347-03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE-01'
    assert d['task_source']==pin(PLAN,'/acquisition_tasks/2') and d['exact_acquisition_task']==task
    assert rd(LATEST)['subject']==pin(P+'D5-I351-IPD02-OPERATOR-AUTHORITY-EVIDENCE-CANDIDATE.json') and d['latest_review']==pin(LATEST)
    assert d['action_source']==pin(ORIGINAL_PLAN,'/evidence_actions/2')
    assert d['exact_action']==task['exact_original_action']==original_plan['evidence_actions'][2]==prior['exact_action']
    assert d['original_unit_source']==pin(ORIGINAL,'/resolution_units/2')
    assert d['exact_original_unit']==original['resolution_units'][2]==prior['exact_original_unit']
    assert d['original_request']==pin(REQUEST)
    assert d['exact_original_unit']['exact_requirement']==q['authorization_binding_requirements'][2]
    assert d['historical_candidate']==pin(PRIOR) and d['historical_documentary_review']==pin(PRIOR_REVIEW)
    assert rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    assert d['material_preparation_dependencies']==task['original_material_dependencies']==['IPD01']
    assert d['material_dependencies']==['IPD01']
    assert d['conditional_genuine_work']==task['conditional_genuine_work']
    assert d['expected_material_or_own_review_output']==task['expected_material_or_own_review_output']
    assert 'From legitimately supplied existing context/custody sources' in d['conditional_genuine_work']
    assert 'no stranger inquiry or endpoint-to-human inference' in d['conditional_genuine_work']
    assert 'no EA role nomination or approved list claimed' in d['expected_material_or_own_review_output']
    dep=d['issuer_dependency']; historical=prior['issuer_dependency']
    assert dep=={**historical,'current_task_source':pin(PLAN,'/acquisition_tasks/0'),
        'current_documentary_candidate':pin(P+'D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE-CANDIDATE.json'),
        'current_documentary_review':pin(P+'D5-I350-I349-documentary-review.json')}
    assert dep['actual_genuine_IPD01_chain_or_faculty'] is None
    assert dep['actual_recipient_contact_scope_match_review'] is None
    assert dep['documentary_basis_not_genuine_IPD01_chain_review_or_grant'] is True
    assert dep['IPD01_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation'] is False
    assert d['recipient_contact_inventory']==dict(
        actual_candidate_humans_or_aliases=[],actual_source_function_contact_mappings=[],
        actual_approved_recipient_list=None,actual_external_candidate_inventory_or_count=None,
        actual_genuine_contact_review=None,actual_contact_granted=False,
        no_alias_merge_or_unique_human_inference_from_strings_accounts_or_endpoints=True)
    assert d['coverage_cards']==prior['coverage_cards'] and len(d['coverage_cards'])==8
    for i,(card,clauses) in enumerate(zip(d['coverage_cards'],CARD_CLAUSES)):
        source=coverage['evidence_cards'][i]
        assert card['id']==source['id']=='R%02d'%(i+1) and card['topic']==source['topic']
        assert card['source']==pin(COVERAGE_SOURCE,'/evidence_cards/'+str(i))
        assert card['exact_documentary_coverage']==source
        assert all(c in source['review_boundary'] for c in clauses)
        assert source['actual_material_or_reference'] is None and source['actual_supplier_claim'] is None
        assert source['actual_verified_fact_or_competent_review'] is None
        assert source['provided'] is False and source['verified'] is False
        assert card['actual_material_received'] is None and card['actual_genuine_own_review'] is None
        assert card['provided'] is False and card['verified'] is False
    assert d['source_record_guide']==plan['source_record_guide']==prior['source_record_guide']
    guide=d['source_record_guide']
    assert len(guide['fields'])==len(guide['actual_record'])==9
    assert all(v is None for v in guide['actual_record'].values())
    assert guide['actual_record_created'] is False and guide['actual_material_received'] is False
    assert guide['actual_verified_or_accepted'] is False
    assert guide['optional_guide_not_prerequisite_for_legitimate_lead'] is True
    assert guide['complete_actually_required_bodies_and_own_review_still_needed_for_positive_decision'] is True
    assert d['recipient_contact_mapping_guide']==dict(fields=CHAIN_FIELDS,actual_mapping={k:None for k in CHAIN_FIELDS},
        actual_record_created=False,actual_material_received=False,actual_verified_or_accepted=False,
        optional_not_prerequisite_for_first_legitimate_lead=True,
        complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision=True)
    assert d['first_material_packet']==plan['first_material_packet']
    packet=d['first_material_packet']
    assert packet['actual_supplier_or_custodian'] is None and packet['actual_material_or_gap_received'] is None
    assert packet['actual_material_received'] is False and packet['actual_external_inquiry_authorized'] is False
    assert packet['identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead'] is True
    assert packet['complete_source_chain_and_own_review_required_for_positive_decision'] is True
    assert packet['expected_reference_not_actual_access_or_contact_permission'] is True
    assert packet['external_route_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty'] is True
    assert packet['no_independent_external_faculty_means_stop_that_route_not_global_absence'] is True
    assert d['conditional_dispositions']==plan['conditional_dispositions']==prior['conditional_dispositions']
    assert len(d['conditional_dispositions'])==4
    assert all(row['performed'] is False and row['actual_result'] is None for row in d['conditional_dispositions'])
    assert d['first_genuine_input']==plan['first_genuine_input']==original['first_genuine_input']
    assert d['access_controls']==plan['access_controls']==original['access_controls']
    assert d['preserved_requirements']==plan['preserved_requirements']
    assert len(d['preserved_requirements'])==17 and len(d['preserved_requirements']['preserved_critical_boundaries'])==18
    assert d['original_payload_sources']==plan['original_payload_sources']==prior['original_payload_sources']
    assert d['original_payload_sources']['total_raw_bytes']==842209
    assert d['original_payload_sources']['new_handoff_automatically_attached'] is False
    assert d['preserved_recipient_controls']==prior['scope_controls']
    assert set(d['preserved_recipient_controls'])==set(SCOPE_KEYS)
    assert all(d['preserved_recipient_controls'][k] is True for k in SCOPE_KEYS)
    assert d['inherited_plan_state']==plan['actual_state']
    assert d['actual_state']==dict(context=None,canonical_human_recipients_or_aliases=None,
        context_custody_and_contact_authority_bodies=None,source_provider_custodian_or_provenance=None,
        own_access_basis=None,identity_function_contact_faculty_scope_or_currentness_verified=None,
        actual_competent_reviewer_or_body=None,external_complete_source_inventory=None,
        sources_received=[],own_reviews=[],reasoned_decisions=[],gaps_or_changes=[],
        IPD03_satisfied=False,IPD03_completed=False,I319_action_performed=False,
        other_IPD_bindings_satisfied=0,actual_IPD09_grant=False,actual_attempts=0,
        request_sent=False,handoff_sent=False,IP01_completed=False,IP02_started=False,SD01_active=True,
        actual_I347_task_performed=False,actual_I347_task_completed=False,actual_material_received=False)
    assert type(d['actual_state']['actual_attempts']) is int
    assert type(d['actual_state']['other_IPD_bindings_satisfied']) is int
    assert d['execution_authorized_by_candidate'] is False
    expected=set(plan['scope_controls'])|set(EXTRA_CONTROLS)
    assert set(d['scope_controls'])==expected and all(d['scope_controls'][k] is True for k in expected)
    assert d['current_effect']=={**rd(LATEST)['current_effect'],'I347_IPD03_recipients_contact_evidence_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,
        competent_authority_review=False,separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_source_receipt_review_authority_contact_grant_or_acceptance'] is True
    text=(ROOT/'docs/design/D5-I353-IPD03-RECIPIENTS-CONTACT-EVIDENCE.md').read_text()
    for phrase in ['IPD03 conserva exactamente una dependencia material original: IPD01',
        'No se identifica destinatario, aprueba lista o contacta a nadie',
        'sin asignar', 'sin consultar desconocidos o inferir humano de endpoint',
        'sin convertir IPD02 en dependencia material nueva de IPD03',
        'No se sobrescriben antecedentes',
        'La dependencia material IPD01 no exige aprobación previa o grant',
        'No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text,phrase
    pointers(d)
    return dict(original_IPD03_tasks=1,material_dependencies=1,coverage_cards=8,
        source_guide_fields=9,clause_mapping_fields=10,empty_actual_lists=4,
        unperformed_conditional_dispositions=4,scope_controls=39,preserved_recipient_controls=33,
        actual_material_received=False,genuine_recipients_or_contact_legitimacy_verified=False,
        actual_I347_task_performed=False,IPD03_satisfied=False,external_source_inventory=None,
        actual_attempts=0,actual_IPD09_grant=False,actual_dispatch=False,D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in SCOPE_KEYS:
    CASES.append((k, ('preserved_recipient_controls', k), False))
for i in range(8):
    for k, v in [('actual_material_received', {}), ('actual_genuine_own_review', {}), ('provided', True), ('verified', True)]:
        CASES.append(('coverage_%d_%s' % (i, k), ('coverage_cards', i, k), v))
    for k, v in [('actual_material_or_reference', {}), ('actual_supplier_claim', {}), ('actual_verified_fact_or_competent_review', {}),
                 ('provided', True), ('verified', True), ('review_boundary', 'INVENTED')]:
        CASES.append(('coverage_nested_%d_%s' % (i, k), ('coverage_cards', i, 'exact_documentary_coverage', k), v))
for k in rd(PRIOR)['recipient_contact_mapping_guide']['actual_mapping']:
    CASES.append(('mapping_' + k, ('recipient_contact_mapping_guide', 'actual_mapping', k), 'INVENTED'))
for k, v in rd(PRIOR)['actual_state'].items():
    CASES.append(('state_' + k, ('actual_state', k), 1 if type(v) is int else not v if type(v) is bool else [{}] if v == [] else 'INVENTED'))
for k,v in rd(PRIOR)['recipient_contact_inventory'].items():
    CASES.append(('inventory_'+k,('recipient_contact_inventory',k),
                  not v if type(v) is bool else [{}] if v==[] else 'INVENTED'))
CASES.extend([
 ('wrong_schema',('schema',),'INVENTED'),
 ('wrong_increment',('increment',),'INVENTED'),
 ('wrong_base',('base_commit',),'INVENTED'),
 ('wrong_status',('status',),'INVENTED'),
    ('wrong_task', ('task_source', 'json_pointer'), '/acquisition_tasks/0'),
    ('issuer_dependency_waived', ('material_dependencies',), []),
    ('issuer_chain_invented', ('issuer_dependency','actual_genuine_IPD01_chain_or_faculty'), {}),
    ('scope_review_invented', ('issuer_dependency','actual_recipient_contact_scope_match_review'), {}),
    ('issuer_approval_before_lead', ('issuer_dependency','IPD01_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation'), True),
    ('issuer_current_task_wrong', ('issuer_dependency','current_task_source','json_pointer'), '/acquisition_tasks/2'),
    ('prior_grant_dependency', ('material_preparation_dependencies',), ['IPD09']),
    ('full_proof_before_lead', ('first_material_packet', 'identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead'), False),
    ('external_inquiry_granted', ('first_material_packet', 'actual_external_inquiry_authorized'), True),
    ('context_invented', ('first_material_packet', 'actual_material_or_gap_received'), {}),
    ('source_record_created', ('source_record_guide', 'actual_record_created'), True),
    ('source_record_mandatory', ('source_record_guide', 'optional_guide_not_prerequisite_for_legitimate_lead'), False),
    ('mapping_created', ('recipient_contact_mapping_guide', 'actual_record_created'), True),
    ('mapping_accepted', ('recipient_contact_mapping_guide', 'actual_verified_or_accepted'), True),
    ('mapping_mandatory', ('recipient_contact_mapping_guide', 'optional_not_prerequisite_for_first_legitimate_lead'), False),
    ('positive_chain_waived', ('recipient_contact_mapping_guide', 'complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision'), False),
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

for i in range(8):
    CASES.append(('coverage_%d_wrong_source'%i,('coverage_cards',i,'source','json_pointer'),'/evidence_cards/8'))
    CASES.append(('coverage_%d_requirement_removed'%i,('coverage_cards',i,'exact_documentary_coverage','required_information'),'INVENTED'))
CASES.extend([
 ('own_access_inferred',('first_material_packet','expected_reference_not_actual_access_or_contact_permission'),False),
 ('external_faculty_waived',('first_material_packet','external_route_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty'),False),
 ('external_stop_as_absence',('first_material_packet','no_independent_external_faculty_means_stop_that_route_not_global_absence'),False),
 ('positive_chain_waived_in_packet',('first_material_packet','complete_source_chain_and_own_review_required_for_positive_decision'),False)
])

CRITERIA = ['Exact I347 IPD03 task, I319 action, I291 unit and I289 requirement coherent with I325/I326 and '
 'I297 coverage.',
 'IPD01 single original material dependency preserved; not prior approval or grant for legitimate '
 'first lead or empty preparation.',
 'Conditional supplied-context/custody finite human/contact mapping and exact output preserved; no '
 'stranger inquiry or endpoint-to-human inference.',
 'Historical I321/I322 and current I349/I350 issuer dependency preserved; I352 continuity not new '
 'IPD02 material dependency or approval transfer.',
 'Actual genuine IPD01 chain/faculty and recipient contact scope match review null; documentary '
 'sources not genuine authority.',
 'Eight R01-R08 coverage cards exact I325/I297 source/body/topic pointers; local coverage IDs not '
 'EA role appointments or new bindings.',
 'R01 finite proposed canonical humans/aliases need support; '
 'Git/accounts/strings/keys/titles/endpoints not human identity/contact legitimacy.',
 'No person/alias merge, unique-human count or blanket distinctness inferred from equal '
 'strings/accounts/endpoints; no EA nomination/enrollment.',
 'R02 legitimate context/custody sources and functions not EA appointment or evidence acceptance; '
 'first lead may precede final roles/approval.',
 'R03 own preexisting contact faculty chain/scope must be genuine; identity/record availability '
 'not contact/private access permission; no external lookup.',
 'R04 IPD04 owns finite channel/endpoints/custodian evidence; IPD09 approves exact recipients '
 'jointly with channel/payload without prior self-grant.',
 'R05 preserve supplied claims/conflicts/gaps/completeness unknowns; empty list not external '
 'absence or approved roster; no predictive names/digests/counts.',
 'R06 identity/function/contact scope currentness/revocation needs sources and IPD01 match; host '
 'time/hash/assertion not proof; no polling/probes.',
 'R07 raw supplied/recomputed/canonical/encoding/signature claims separate; integrity not '
 'authenticity/canonical human/faculty/currentness/acceptance.',
 'R08 genuine competent own identity/contact review and complete bodies/reasons required; same '
 'assistant not that review/R08;14 exclusions preserved.',
 'All eight outer and nested material/review fields null and provided/verified false; no actual '
 'human, source or reviewer invented.',
 'Optional source guide exact nine empty fields and negative creation/receipt/verification flags; '
 'not mandatory intake for first lead.',
 'Exact optional recipient-contact mapping ten null fields preserves '
 'human/aliases/context-custody/chain/clauses/IPD01 scope/finite unresolved '
 'duplicates/validity/provenance/claims/changes/own review distinctions.',
 'Mapping optional with no actual record/receipt/acceptance; all actually required complete bodies '
 'and own review still needed for positive decision.',
 'Recipient inventory exact: two supplied-human/mapping lists empty, approved roster/external '
 'inventory-count/genuine contact review null,contact grant false and no alias-inference guard '
 'true.',
 'First I347 packet exact, source/custodian/material null and inquiry-authorized/material-received '
 'false; expected reference not permission.',
 'First legitimate project/org context, preexisting reference/custodian/gap under own '
 'read/share/custody basis may precede issuer identification or approval.',
 'External inquiry/contact/private access requires independent exact own '
 'actor/source/channel/purpose/data/cost/access faculty; route stop not global absence.',
 'Five context fields not five DB01 genuine groups/full A01; conversation that authority remains '
 'unidentified not source proof.',
 'Four original dispositions unperformed and results null; positive sufficiency, genuine '
 'reject/defer each require actual own authority/body/reasons.',
 'Actual humans/aliases/context-custody-contact bodies/provider/access/identity-function-contact '
 'scope/reviewer/inventory null; four actual source/review/decision/gap lists empty.',
 'IPD03/I319/I347 performance/completion/material, grant/envíos/IP01/IP02 false; attempts and '
 'other satisfied counts integer zero; SD01 active.',
 '39 own controls and33 historical recipient controls exact/true; execution_authorized false.',
 'IPD09 can decide genuine bindings/endpoints jointly without prior self-grant, presatisfied flags '
 'or actual future delivery; no auto dispatch.',
 'IPD05 original note2505 plus eight whole files839704 =842209 raw bytes with repetitions; no '
 'missing local payload/reacquisition/new attachments.',
 'IPD11 own trace rule/faculty/scope required before positive decision; outcome only after '
 'authorized performed future delivery, not first-grant input/IPD12 gap.',
 'Separate genuine explicitly authorized action before dispatch; finite endpoint attempt limit not '
 'grant or known aggregate ceiling.',
 'Uncertain/partial/failed/expired action needs fresh exact own decision; no free '
 'retry/reset/nondelivery presumption/expired faculty reuse.',
 '17 inherited sections,18 critical boundaries, full DB01/A01/RT02-RT05 '
 'criteria/deliverables/exits and genuine R06/R08 retained.',
 'No backward W02 acceptance/future roster/CE10 prerequisites or new general separation; contact '
 'authority not EA appointment/scope adoption/intake/acceptance.',
 'Changes invalidate affected A01-A08 before progress while preserving '
 'originals/unknowns/assumptions/dependencies; no automatic transfer or rebind.',
 'Private future material needs own custody/content/publication faculty; no auto commit, private '
 'source disclosure or new Reader/backend/ledger.',
 'Both Readers/global costs/caps/guards/quotas/reserves unchanged; no free '
 'work/capacity-fit/CPU900/transport guarantee.',
 'CE12 private deferred, four external preclaim requirements and protected one-use claim '
 'preserved; no E06/Q/root/claim/spawn new entry gate.',
 'I122 not admitted, CP07 false, E06/components NOT_RUN, PJC115-R2 disabled and D5/H07 open; all '
 'genuine IPDs pending.',
 'Own separate source/field/clause/pointer/text review; no reproduction or execution/import of '
 'historical auditor; not independent actor or genuine contact review.',
 '1575 input pins verified against frozen base Git blobs and local hashes;1260 published files '
 'preserved.',
 'Publication exit1 same37 historical findings with no own new configured patterns; no global or '
 'exhaustive security PASS.']

def mutations(d):
    results=[]
    for name,path,value in CASES:
        m=copy.deepcopy(d);node=m
        for key in path[:-1]:node=node[key]
        assert path[-1] in node
        node[path[-1]]=value
        try:inspect(m)
        except AssertionError:results.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return results

def verify_pins(pins):
    assert len(pins)==1575
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i354-source-reconstruction.v1',increment='I354',date='2026-12-07',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I347_IPD03_recipients_contact_evidence_documentary_reviewed':True})
def build_review(rec):
    return dict(
        schema='d5.i354-documentary-review.v1', increment='I354', date='2026-12-07',
        timezone='Europe/Madrid', base_commit=BASE, status=STATUS,
        subject=pin(SUBJECT), reconstruction=pin(RECON),
        verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_RECIPIENT_IDENTITY_CONTACT_LEGITIMACY_REENTRY_NOT_GENUINE_SOURCE_REVIEW_FACULTY_GRANT_OR_ACCEPTANCE',
        findings=[], criteria=rec['criteria'],
        counts=dict(review_criteria=len(CRITERIA), additional_rejections=len(CASES),
                    input_pins=1575, preserved_published_files=1260),
        additional_I354_rejections=mutations(rd(SUBJECT)),
        clarifications=[
            'IPD03 one material dependency IPD01 retained,not approval prerequisite for legitimate lead;no canonical recipients,approved roster or contact faculty created.',
            'Historical I321/I322 and current I349/I350 are documentary issuer sources only;I352 is continuity,not new IPD02 material dependency.Actual chain/faculty/contact-scope review null.',
            'Eight R01-R08 coverage cards are local documentary IDs,not final-role appointments.Optional source9/mapping10 empty;two inventory lists empty,approved list/external count/review null,no grant.',
            'Identity or available record not contact/private access permission.No alias merge or unique-human inference from strings/accounts/endpoints.IPD04 channel material and IPD09 joint exact decision remain pending.',
            'Positive decision needs actually required complete sources and own review;genuine reject/defer needs actual actor/faculty/body/reasons without fabricated positive evidence.',
            'All inherited reentry,external own-access faculty,attempt/denial/change/separate dispatch,IPD11 deferred outcome and DB01/A01/Readers/CE12 boundaries intact.'
        ],
        method=dict(separate_task_source_card_clause_mapping_reentry_state_and_text_checks=True,
                    historical_audits_imported_or_executed=False, prior_generator_reproduction_claimed=False),
        provenance=dict(same_assistant_chat_as_preparation=True, actor_independent=False,
                        competent_authority_review=False, separate_R08_acceptance=False),
        current_effect=rec['current_effect'],
        limitations=[
            'Documentary review only,no genuine recipient/source receipt/own competent faculty review/authority decision/acceptance,grant/contact/dispatch/attempt/event created.',
            'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.',
            'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'
        ],
        work_unit=dict(over400_lines_declared=True, no_PR_requested=True,
                       established_documentary_main_chain=True, rollback_files=sorted(FILES),
                       verification_command='python3 docs/validation/D5-I354-audit.py',
                       expected_result=STATUS,
                       runtime_harness='N/A: documentary stdlib JSON/Git/hash/text/pointer/memory mutations and limited publication hygiene only;no product/component boundary.'),
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_source_receipt_review_authority_contact_grant_or_acceptance=True))


def publication_check():
    baseline = rd(P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json')['publication_hygiene']['baseline_location_category_findings']
    result = subprocess.run(['python3','scripts/check-publication.py'],cwd=ROOT,text=True,capture_output=True)
    assert result.returncode == 1 and [s.strip() for s in result.stdout.splitlines() if s.startswith('  ')] == baseline
    checker = runpy.run_path(str(ROOT/'scripts/check-publication.py'))
    for path in FILES:
        raw = (ROOT/path).read_bytes()
        assert checker['check_path'](path) is None and len(raw) <= checker['MAX_TEXT_BYTES'] and b'\0' not in raw
        content = raw.decode()
        assert all(not pattern.search(content) for _,pattern in checker['SECRET_PATTERNS']),path
        assert all(checker['PLACEHOLDERS'].search(m.group(1)) for m in checker['CREDENTIAL_ASSIGNMENT'].finditer(content)),path
    return dict(global_exit=1,unchanged_historical_findings=37,new_file_findings=0,global_PASS=False)

def main():
    rec=reconstruct();assert rec==rd(RECON) and build_review(rec)==rd(REVIEW)
    old=rd(OLD_SEAL);preserved={**old['preserved_published1255'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1260 and seal['preserved_published1260']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1575,preserved_published_files=1260,
      publication=publication_check(),findings=[],IPD03_satisfied=False,actual_material_received=False,external_source_inventory=None,genuine_recipients_or_contact_legitimacy_verified=False,actual_I347_task_performed=False,actual_attempts=0,actual_IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
