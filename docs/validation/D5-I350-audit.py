#!/usr/bin/env python3
"""I350 separate documentary IPD01 review; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '3f272e182703c7d8f4525c28364436f4f945c4e3'
PLAN = P + 'D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE.json'
ORIGINAL_PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I322-I321-documentary-review.json'
COVERAGE_SOURCE = P + 'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json'
LATEST = P + 'D5-I348-I347-documentary-review.json'
SUBJECT = P + 'D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE-CANDIDATE.json'
OLD_SEAL = P + 'D5-I349-integrity.json'
PRIOR_FILES = {SUBJECT, OLD_SEAL, P + 'D5-I349-audit.py', P + 'D5-I349-preparation-check.json',
               'docs/design/D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE.md'}
RECON = P + 'D5-I350-I349-source-reconstruction.json'
REVIEW = P + 'D5-I350-I349-documentary-review.json'
AUDIT = P + 'D5-I350-audit.py'
SEAL = P + 'D5-I350-integrity.json'
DOC = 'docs/design/D5-I350-I349-IPD01-ISSUER-AUTHORITY-REENTRY-REVIEW.md'
FILES = {RECON, REVIEW, AUDIT, SEAL, DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_I347_IPD01_ISSUER_AUTHORITY_REENTRY_REVIEW_NO_GENUINE_SOURCE_FACULTY_GRANT_OR_ADMISSION'
EXTRA_CONTROLS = ['I347_IPD01_task_exact_zero_original_material_dependencies_no_prior_grant_or_entry_gate',
 'historical_I321_I322_and_I293_I294_coverage_not_superseded_or_genuine_authority',
 'eight_coverage_cards_not_human_nomination_or_mandatory_full_proof_for_first_legitimate_lead',
 'optional_chain_clause_mapping_not_actual_source_receipt_faculty_verification_or_review',
 'preexisting_exact_documentary_contact_faculty_not_Git_user_assistant_title_hash_key_or_new_retroactive_declaration',
 'first_context_reference_custodian_or_gap_under_own_provenance_read_share_basis_before_issuer_identification_or_approval',
 'issuer_source_evidence_not_exercise_of_IPD09_grant_EA_appointment_full_A01_or_R08_acceptance',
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
 'I319_IPD01_action_exact_zero_material_dependencies_not_new_binding_or_gate',
 'historical_I293_I294_basis_not_superseded_or_genuine_authority',
 'eight_coverage_cards_not_mandatory_full_proof_for_first_legitimate_lead',
 'optional_chain_clause_mapping_not_authority_body_receipt_or_source_verification',
 'issuer_faculty_evidence_not_exercise_of_IPD09_grant_or_EA_A01_acceptance']

CHAIN_FIELDS = ['existing_body_reference_and_complete_antecedents_or_exact_gap',
 'canonical_human_aliases_and_ambiguities_claim',
 'exact_source_clause_locator_and_original_claim',
 'preexisting_faculty_chain_link_and_documentary_contact_action',
 'competence_appointment_allowed_denied_scope_and_limits',
 'source_validity_currentness_revocation_claim_and_unknowns',
 'provider_custodian_provenance_and_own_read_supply_access_basis',
 'raw_bytes_supplied_digest_and_separate_authenticity_claims',
 'affected_dependencies_assumptions_changes_or_conflicts',
 'actual_competent_own_review_source_faculty_scope_reasons_body']

CARD_CLAUSES = [['Unverified legitimate lead/gap can be supplied before DB01/IPD01/request approval',
  'no external query/contact/private access'],
 ['Git account/license/NOTICE/title/label/user/assistant claim alone cannot identify/appoint '
  'issuer',
  'no actor nomination,enrollment or EA role assignment'],
 ['No self-authorization',
  'New governance,if needed,is separate prospective work,not retrospective proof',
  'Missing body/antecedent remains a gap'],
 ['Proof of faculty is not exercise of grant',
  'IPD02-12 and IPD09 exact joint decision stay pending',
  'no cross-scope'],
 ['Do not infer competence/independence from strings/keys/title or same-assistant PASS',
  'Retain14 exclusions/current preparers',
  'no backward W02 acceptance/future full roster/CE10 or blanket R01/R02'],
 ['Host date/document hash/newly written assertion not validity proof',
  'no invented deadline,clock/platform/provider probe,polling'],
 ['supplied raw digest versus any later authorized recomputation versus '
  'canonical/encoding/signature claims distinct',
  'raw integrity not authenticity/authority/currentness/independence/acceptance',
  'no private evidence auto-publish'],
 ['Same assistant candidate/check is not this review or R08 acceptance',
  'not automatic IPD01 satisfaction,IPD09 grant or dispatch',
  'invalidates affected A01-A08,no automatic transfer']]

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
    task=plan['acquisition_tasks'][0]
    assert d['candidate_id']=='IPD347-01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE-CANDIDATE-01'
    assert d['task_source']==pin(PLAN,'/acquisition_tasks/0') and d['exact_acquisition_task']==task
    assert rd(LATEST)['subject']==pin(PLAN) and d['latest_review']==pin(LATEST)
    assert d['action_source']==pin(ORIGINAL_PLAN,'/evidence_actions/0')
    assert d['exact_action']==task['exact_original_action']==original_plan['evidence_actions'][0]==prior['exact_action']
    assert d['original_unit_source']==pin(ORIGINAL,'/resolution_units/0')
    assert d['exact_original_unit']==original['resolution_units'][0]==prior['exact_original_unit']
    assert d['original_request']==pin(REQUEST)
    assert d['exact_original_unit']['exact_requirement']==q['authorization_binding_requirements'][0]
    assert d['historical_candidate']==pin(PRIOR) and d['historical_documentary_review']==pin(PRIOR_REVIEW)
    assert rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    assert d['material_preparation_dependencies']==task['original_material_dependencies']==[]
    assert d['material_dependencies']==[]
    assert d['conditional_genuine_work']==task['conditional_genuine_work']
    assert d['expected_material_or_own_review_output']==task['expected_material_or_own_review_output']
    assert 'legitimately supplied existing project/organization context' in d['conditional_genuine_work']
    assert 'No issuer lookup/contact or retroactive declaration' in d['conditional_genuine_work']
    assert 'complete preexisting chain or legitimate pointer/gap' in d['expected_material_or_own_review_output']
    assert d['coverage_cards']==prior['coverage_cards'] and len(d['coverage_cards'])==8
    for i,(card,clauses) in enumerate(zip(d['coverage_cards'],CARD_CLAUSES)):
        source=coverage['evidence_cards'][i]
        assert card['id']==source['id']=='M%02d'%(i+1) and card['topic']==source['topic']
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
    assert d['chain_clause_mapping_guide']==dict(fields=CHAIN_FIELDS,actual_mapping={k:None for k in CHAIN_FIELDS},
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
    assert d['preserved_issuer_controls']==prior['scope_controls']
    assert set(d['preserved_issuer_controls'])==set(SCOPE_KEYS)
    assert all(d['preserved_issuer_controls'][k] is True for k in SCOPE_KEYS)
    assert d['inherited_plan_state']==plan['actual_state']
    assert d['actual_state']==dict(context=None,canonical_human_issuer_or_aliases=None,
        preexisting_authority_body_or_chain=None,source_provider_custodian_or_provenance=None,
        own_access_basis=None,competence_faculty_scope_or_currentness_verified=None,
        actual_competent_reviewer_or_body=None,external_complete_source_inventory=None,
        sources_received=[],own_reviews=[],reasoned_decisions=[],gaps_or_changes=[],
        IPD01_satisfied=False,IPD01_completed=False,I319_action_performed=False,
        other_IPD_bindings_satisfied=0,actual_IPD09_grant=False,actual_attempts=0,
        request_sent=False,handoff_sent=False,IP01_completed=False,IP02_started=False,SD01_active=True,
        actual_I347_task_performed=False,actual_I347_task_completed=False,actual_material_received=False)
    assert type(d['actual_state']['actual_attempts']) is int
    assert type(d['actual_state']['other_IPD_bindings_satisfied']) is int
    assert d['execution_authorized_by_candidate'] is False
    expected=set(plan['scope_controls'])|set(EXTRA_CONTROLS)
    assert set(d['scope_controls'])==expected and all(d['scope_controls'][k] is True for k in expected)
    assert d['current_effect']=={**rd(LATEST)['current_effect'],'I347_IPD01_issuer_preexisting_authority_evidence_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,
        competent_authority_review=False,separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_source_receipt_review_authority_contact_grant_or_acceptance'] is True
    text=(ROOT/'docs/design/D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE.md').read_text()
    for phrase in ['Cero dependencias materiales originales de preparación',
        'sin humanos asignados', 'No se obtiene evidencia, identifica/nomina humano',
        'Los cinco campos originales de contexto permanecen íntegros',
        'no sustituyen los cinco grupos genuinos DB01/full A01',
        'no nuevos bindings/gates/lotes/RT/fases, nombramientos o checklist obligatorio',
        'La primera referencia no necesita ser prueba final completa',
        'Evidencia de facultad de emisor no es ejercicio del grant IPD09',
        'Referencia esperada no acredita permiso para obtenerla',
        'no prueba retroactiva', 'No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text,phrase
    pointers(d)
    return dict(original_IPD01_tasks=1,material_dependencies=0,coverage_cards=8,
        source_guide_fields=9,clause_mapping_fields=10,empty_actual_lists=4,
        unperformed_conditional_dispositions=4,scope_controls=39,preserved_issuer_controls=28,
        actual_material_received=False,genuine_issuer_or_authority_identified=False,
        actual_I347_task_performed=False,IPD01_satisfied=False,external_source_inventory=None,
        actual_attempts=0,actual_IPD09_grant=False,actual_dispatch=False,D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in SCOPE_KEYS:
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

for i in range(8):
    CASES.append(('coverage_%d_wrong_source'%i,('coverage_cards',i,'source','json_pointer'),'/evidence_cards/8'))
    CASES.append(('coverage_%d_requirement_removed'%i,('coverage_cards',i,'exact_documentary_coverage','required_information'),'INVENTED'))
CASES.extend([
 ('own_access_inferred',('first_material_packet','expected_reference_not_actual_access_or_contact_permission'),False),
 ('external_faculty_waived',('first_material_packet','external_route_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty'),False),
 ('external_stop_as_absence',('first_material_packet','no_independent_external_faculty_means_stop_that_route_not_global_absence'),False),
 ('positive_chain_waived_in_packet',('first_material_packet','complete_source_chain_and_own_review_required_for_positive_decision'),False)
])

CRITERIA = ['Exact I347 IPD01 task/I348 review,I319 original action,I291 unit/I289 requirement and I321/I322 '
 'historical candidate-review sources coherent.',
 'Original genuine work/output and zero material dependencies preserved,no prior DB01/IPD/request '
 'grant,identified issuer,full final proof or actual delivery required to prepare/first legitimate '
 'lead.',
 'Eight M01-M08 coverage cards exact I321/I293 sources/topics/body pointers,not new '
 'bindings/gates/roles or mandatory complete-proof checklist for first lead.',
 'M01 legitimate existing project-org context/preexisting reference/custodian/gap under own '
 'provenance/read-share-custody basis,availability not lawful access or source truth.',
 'M02 genuinely supported canonical human/aliases distinct from repository/service account,no '
 'Git/license/NOTICE/title/label/user/assistant identity or nomination/enrollment/EA authority '
 'inferred.',
 'M03 complete preexisting mandate/delegation/appointment bodies/antecedents/source chain,missing '
 'antecedent remains gap,no request/pin/assistant/new declaration/future W02-bundle-root self '
 'authorization.',
 'New governance prospective separate work not retroactive authority proof,no invented sources or '
 'chain completion.',
 'M04 exact clauses linking issuer to own contact faculty/allowed-denied actions/scope/limits for '
 'original IP01 note/eightfiles,proof not exercise of grant or cross-scope EA/intake/A01 faculty.',
 'M05 genuine competence/appointment/delegation/own review scope from sources,not '
 'strings/keys/title/same-assistant PASS;14 exclusions/current preparers intact.',
 'M06 window/scope/currentness/revocation source-supported with unknowns,host date/hash/new '
 'assertion not validity,no deadline/polling/clock-platform-provider probe.',
 'M07 complete available originals/locators/bytes/declared digests/provider/custody/access '
 'provenance/completeness unknowns preserved,inventorynull notzero.',
 'Supplied raw digest/later authorized recomputation/canonical-encoding-signature claims '
 'separate,integrity not authenticity/faculty/currentness/independence/acceptance,no positive '
 'crypto/source verification or private auto-publication.',
 'M08 competent eligible own-authority reviewer/full '
 'bodies/clauses/scope/reasons/dependencies/provenance needed,same assistant not that review or '
 'R08.',
 'Descriptive support/reject/defer reasons not automatic IPD01 satisfaction/IPD09 '
 'grant/dispatch,changes invalidate affected A01-A08 before progress,no transfer.',
 'All eight outer received/reviewnull/provided-verifiedfalse;all nested '
 'material/reference/supplier/fact-reviewnull/provided-verifiedfalse,no genuine source or reviewer '
 'invented.',
 'Exact optional source guide nine fieldsnull,created/received/verifiedacceptedfalse,not '
 'intake/first-lead prerequisite;actual required bodies/review still needed for positive decision.',
 'Exact optional chain-clause mapping ten fieldsnull,created/received/acceptedfalse,not authority '
 'body/receipt/verification or mandatory full proof before first legitimate lead.',
 'Clause mapping retains body-antecedents/canonical '
 'aliases/clauses-chain-actions/competence-scope-validity/access-provenance/rawclaims/dependencies/review '
 'reasons distinctions.',
 'First I347 material packet '
 'exact:provider/materialnull,inquiry-authorized/materialreceivedfalse,reference not '
 'permission,independent own inquiry faculty required.',
 'First legitimate context/reference/custodian/gap may precede DB01/IPD/request '
 'approval,identified issuer/full final proof,no new permission chain or approval of blanks.',
 'Complete actually required bodies/chain and genuine own review still required for positive '
 'decision,no waiver from optional leads/gaps.',
 'No source/context/own-access basis/antecedent/identity/faculty/currentness or ambiguity keeps '
 'IPD01 pending and external route stopped,not global authority absence.',
 'Independent exact own actor/source/channel/purpose/data/cost/access faculty for external '
 'inquiry/contact/fetch/private access,no missing-grant bootstrap or permission from reentry list.',
 'Five context fields not five DB01 genuine groups/full A01,unidentified conversational note not '
 'canonical identity/faculty proof.',
 'Four original conditional dispositions exact,unperformed/resultsnull,only genuine own actor may '
 'reason sufficiency/reject/defer,no fabricated human decision from pending/PASS.',
 'Issuer evidence not exercise of IPD09,operator-recipient-custodian/EA nomination/scope '
 'adoption/intake/verification/A01/R08 acceptance.',
 'Actual '
 'context/issuer-aliases/chain/provider-provenance/access/competence-currentness/reviewer/inventorynull,four '
 'sources-reviews-decisions-gaps lists empty.',
 'IPD01/I319/I347 performance-completion/materialreceived/grant-envíos-IP01-IP02false,other '
 'IPDs/attempts integer0/SD01active,no external zero/unavailable response/absence/infeasibility '
 'inferred.',
 '39 own controls/28 original issuer controls true,executionauthorizedfalse,no '
 'product/component/crypto/probe/config/quota/reserve work granted.',
 'IPD09 genuine joint binding/endpoint approval allowed without prior self grant/satisfied '
 'flags/outcome,all actually required other IPDs/reviews remain pending.',
 'IPD05 original note2505/eightwholefiles839704,total842209 repetitions preserved and available,no '
 'missing local payload/reacquisition/new candidate-review attachments/transformations.',
 'IPD11 required predecision trace-rule/faculty/scope intact,actual outcome only after authorized '
 'performed future delivery,not first-grant input/IPD12 gap,no trace waiver.',
 'Separate explicitly authorized positive action before dispatch,not automatic from '
 'collection/inventory/review/decision/annotation.',
 'Original attempt maximum not grant/list/known total,no hidden free '
 'retry/followup/forward/extra/fetch or service/atomicity guarantee.',
 'Uncertain/partial/failed/expired further action needs new exact own decision,not '
 'retry/reset/nondelivery presumption/extension/expired-authority reuse;ack not '
 'authority/authenticity/intake/contextverification/acceptance.',
 'Full DB01/A01/RT02-RT05/criteria/outputs/genuine R06R08 intact,no EA '
 'nomination/enrollment/adoption/intake/acceptance/RQ02 from contact or candidate.',
 '17 inherited sections/18 critical boundaries/14 exclusions intact,no backward W02/future '
 'roster/CE10/blanket R01-R02.',
 'Affected A01-A08 invalidation before progress when '
 'sources/actors/bodies/scope/epoch/policy/validity changes,originals/unknowns/dependencies '
 'preserved,no transfer/rebind.',
 'Private future custody/content-publication own faculty,no auto commit/private evidence or new '
 'Reader/backend/ledger.',
 'Readers/global '
 'costs/freshness/identity/crypto/IO/copies/ledger/receipt/dualoutputs/cleanup/caps/guards/quotas/reserves '
 'unchanged,no free work or transport-fit/capacity/CPU900 proof.',
 'I122/CP07/E06/PJC115-R2/D5 negative state and CE12 protected receipt boundary intact,no '
 'E06/Q/root/claim/spawn new entry gate.',
 'Separate documentary task/source/card/clause/mapping/reentry/state/text checks,not prior '
 'generator reproduction/historical audit execution/genuine issuer review.',
 '1555 pins against frozen base blobs,1240 published files preserved,global same37 historical '
 'findings/no own new configured patterns.']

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
    assert len(pins)==1555
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i350-source-reconstruction.v1',increment='I350',date='2026-12-07',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I347_IPD01_issuer_preexisting_authority_evidence_documentary_reviewed':True})
def build_review(rec):
    return dict(
        schema='d5.i350-documentary-review.v1', increment='I350', date='2026-12-07',
        timezone='Europe/Madrid', base_commit=BASE, status=STATUS,
        subject=pin(SUBJECT), reconstruction=pin(RECON),
        verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_ISSUER_PREEXISTING_AUTHORITY_REENTRY_NOT_GENUINE_SOURCE_REVIEW_FACULTY_GRANT_OR_ACCEPTANCE',
        findings=[], criteria=rec['criteria'],
        counts=dict(review_criteria=len(CRITERIA), additional_rejections=len(CASES),
                    input_pins=1555, preserved_published_files=1240),
        additional_I350_rejections=mutations(rd(SUBJECT)),
        clarifications=[
            'Exact I347 IPD01 task/I319 action/I291-I289 unit-requirement and I321/I322/I293 coverage coherent,zero original material dependencies.No genuine issuer/faculty from preparation,Git/name/title/user/assistant/hash/key or new retroactive declaration.',
            'Eight original coverage cards empty/not provided/not verified.Optional source guide9 and chain-clause mapping10 fields empty,not source receipt/verification/own review or mandatory complete-proof intake before legitimate first lead.',
            'First legitimate existing context/preexisting authority reference/custodian/gap under own provenance/read-share-custody basis may precede issuer identification/full final proof/DB01-IPD approval.Positive decision still needs actually required complete bodies/chain and competent own review.',
            'Expected source not access/contact permission.External inquiry needs independent exact own actor/source/channel/purpose/data/cost/access faculty;without it stop route,not global absence.Canonical issuer/chain/faculty/reviewer/materialnull,sources/reviews/decisions/gapsempty.',
            'Evidence of exact own documentary-contact faculty not exercise of IPD09 grant or EA/operator-recipient-custodian appointment/full A01/R08 acceptance.All actual I347 work/source receipt/approval/grant/attempts/envíos remain false/zero.',
            'Original four dispositions unperformed,no genuine reject/defer/positive decision fabricated from PASS or pending state.IPD09 may bind genuine material/endpoints jointly without prior self grant;IPD11 actual future outcome not first-grant input/no trace waiver.',
            'Original attempt/denial/change/separate dispatch and full DB01/A01/R06/R08/exclusions/invalidation/private publication/Readers/CE12 boundaries intact.Same assistant documentary review not actor independence,genuine faculty or acceptance.All12 IPD and D5 pending.'
        ],
        method=dict(separate_task_source_card_clause_mapping_reentry_state_and_text_checks=True,
                    historical_audits_imported_or_executed=False, prior_generator_reproduction_claimed=False),
        provenance=dict(same_assistant_chat_as_preparation=True, actor_independent=False,
                        competent_authority_review=False, separate_R08_acceptance=False),
        current_effect=rec['current_effect'],
        limitations=[
            'Documentary review only,no genuine issuer/source receipt/own competent faculty review/authority decision/acceptance,grant/contact/dispatch/attempt/event created.',
            'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.',
            'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'
        ],
        work_unit=dict(over400_lines_declared=True, no_PR_requested=True,
                       established_documentary_main_chain=True, rollback_files=sorted(FILES),
                       verification_command='python3 docs/validation/D5-I350-audit.py',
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1235'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1240 and seal['preserved_published1240']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1555,preserved_published_files=1240,
      publication=publication_check(),findings=[],IPD01_satisfied=False,actual_material_received=False,external_source_inventory=None,genuine_issuer_or_authority_identified=False,actual_I347_task_performed=False,actual_attempts=0,actual_IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
