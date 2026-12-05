#!/usr/bin/env python3
"""I342 separate documentary review; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '8d7532c1b4cc1db3ff068ef3de096f454a423e25'
PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I313-IPD11-OUTCOME-TRACE-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I314-I313-documentary-review.json'
LATEST = P + 'D5-I340-I339-documentary-review.json'
JOINT = P + 'D5-I337-IPD09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE.json'
JOINT_REVIEW = P + 'D5-I338-I337-documentary-review.json'
CHANGE = P + 'D5-I339-IPD10-CHANGE-CONTROL-EVIDENCE-CANDIDATE.json'
SUBJECT = P + 'D5-I341-IPD11-OUTCOME-TRACE-EVIDENCE-CANDIDATE.json'
OLD_SEAL = P + 'D5-I341-integrity.json'
CONTEXT_FILES = [('IPD09', 8, JOINT, JOINT_REVIEW), ('IPD10', 9, CHANGE, LATEST)]
PRIOR_FILES = {SUBJECT, OLD_SEAL, P + 'D5-I341-audit.py', P + 'D5-I341-preparation-check.json',
               'docs/design/D5-I341-IPD11-OUTCOME-TRACE-EVIDENCE.md'}
RECON = P + 'D5-I342-I341-source-reconstruction.json'
REVIEW = P + 'D5-I342-I341-documentary-review.json'
AUDIT = P + 'D5-I342-audit.py'
SEAL = P + 'D5-I342-integrity.json'
DOC = 'docs/design/D5-I342-I341-IPD11-PREDECISION-DEFERRED-OUTCOME-REENTRY-REVIEW.md'
FILES = {RECON, REVIEW, AUDIT, SEAL, DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD11_PREDECISION_DEFERRED_OUTCOME_REENTRY_REVIEW_NO_GENUINE_TRACE_REVIEW_DELIVERY_ANNOTATION_OR_ADMISSION'
EXTRA_CONTROLS = ['zero_original_material_dependencies_no_prior_IPD09_grant_or_actual_delivery_gate',
 'six_predecision_trace_rule_cards_not_genuine_faculty_review_or_role_appointments',
 'actual_future_outcome_not_yet_due_not_first_grant_input_IPD12_gap_or_new_entry_gate',
 'missing_required_own_trace_rule_faculty_scope_still_defers_positive_decision',
 'six_outcome_cases_conditional_event_decision_null_record_retry_false_no_fabricated_fact',
 'no_ack_transport_hash_or_annotation_as_authority_authenticity_operational_receipt_or_acceptance',
 'current_IPD09_IPD10_documentary_context_not_material_dependencies_grants_or_approval_transfer',
 'empty_trace_review_guides_optional_for_first_legitimate_lead_no_full_final_proof_or_issuer_approval_gate']

CONTROL_KEYS = ['exact_I289_IPD11_requirement_and_I291_predecision_postdelivery_split_preserved',
 'no_prior_IPD09_grant_actual_delivery_outcome_receipt_or_time_needed_to_prepare_rule',
 'own_trace_uncertainty_rule_authority_scope_still_required_before_positive_decision',
 'actual_outcome_only_after_separately_genuinely_authorized_and_performed_future_delivery',
 'IPD12_does_not_require_not_yet_due_outcome_or_waive_required_trace_rule',
 'no_fake_outcome_delivery_ID_timestamp_receipt_context_return_or_claim_of_material_received',
 'ack_transport_not_authority_authenticity_operational_receipt_intake_context_verification_or_acceptance',
 'no_free_replay_retry_count_reset_presumed_success_nondelivery_followup_forward_or_response_fetch',
 'uncertain_partial_failed_expired_requires_new_exact_own_decision_before_further_action_not_granted',
 'no_delivery_engine_provider_service_clock_probe_backend_ledger_intrinsic_custody_or_guarantee',
 'only_own_authority_legitimately_supplied_sources_original_claims_and_provenance_no_automatic_lookup',
 'no_automatic_dispatch_after_material_review_decision_or_annotation_separate_authorized_action_needed',
 'no_new_gate_lot_RT_entry_acceptance_phase_or_future_event_prelaunch_condition',
 'changed_actor_source_body_scope_epoch_policy_validity_invalidates_affected_A01_A08_no_transfer_rebind',
 'legitimate_supplied_context_lead_gap_before_DB01_IPD_grant_external_route_independent_exact_own_authority',
 'private_future_outcomes_responses_own_custody_content_publication_faculty_no_auto_commit_Reader_input',
 'no_contact_fetch_private_credentials_provision_configuration_probes_product_or_quota_reserve_changes',
 'own_documentary_hash_or_check_not_genuine_source_review_actor_independence_or_R08_acceptance',
 'no_Reader_global_cost_capacity_CPU_service900_proof_or_free_inputs_work',
 'no_EA_nomination_enrollment_scope_adoption_intake_verification_acceptance_full_A01_or_RQ02_from_trace']

CARD_CHECKS = [('own_authority_custody',
  ['Own exact documentary outcome annotation faculty',
   'legitimate custodian/operator,source provenance and custody/content/access scope required',
   'no actor/storage/backend/ledger/intrinsic custody created or independent faculty inferred from '
   'transport']),
 ('same_exact_scope',
  ['original exact message/eight files,actor/operator/recipient/unique '
   'endpoint/channel/custodian/action/validity and genuine decision/separate dispatch scope',
   'only actual later authorized and performed delivery can support actual outcome',
   'no earlier approval or future event needed to prepare rule']),
 ('factual_sources_provenance',
  ['Only genuinely supplied actual delivery/outcome source bodies or references with own '
   'access/custody basis',
   'locators/bytes/digests/claims/provenance and source-supported time/ID if available',
   'unknown stays unknown,no fabricated event/receipt/host timestamp or automatic provider '
   'lookup']),
 ('uncertainty_limits',
  ['uncertain/partial/failed/expired or conflicting facts as such under own scope',
   'no presumed success/non-delivery,free replay/retry,count reset or automatic '
   'followup/forward/fetch',
   'New exact own decision required before further action,not granted by this rule']),
 ('fact_not_authority_acceptance',
  ['Ack/transport/factual annotation/raw integrity not authority,authenticity,operational '
   'receipt,intake,verified context or acceptance',
   'Declared/raw/canonical/signature claims and genuine source faculty/review remain separate',
   'no atomicity/durability/transport/ledger guarantee']),
 ('predecision_review_split',
  ['Own competent review of trace/uncertainty scope and faculty required before positive IPD09 '
   'decision',
   'actual outcome/receipt/time only after separately genuinely authorized and performed delivery',
   'not prerequisite for first grant/material dependency/entry-prelaunch',
   'IPD12 does not waive trace rule or demand not-yet-due event'])]

OUTCOME_CHECKS = [('KNOWN_COMPLETED_FUTURE_AUTHORIZED_DELIVERY',
  ['Only actual supported fact under own authority after separately authorized performed delivery',
   'ack not authority/authenticity/operational receipt/context verification/acceptance',
   'no automatic next action']),
 ('UNCERTAIN',
  ['Preserve uncertainty and unknowns',
   'no presumed success or non-delivery/count reset',
   'new exact own decision before further action',
   'not free retry/replay or authority from uncertainty']),
 ('PARTIAL',
  ['Preserve actual partial fact/unknowns',
   'no automatic fragment completion,resend remaining files or substitute endpoint',
   'new exact own decision/affected scope refixing before further action']),
 ('FAILED',
  ['Preserve actual failure/unknowns without presumed unused entitlement',
   'new exact own decision before further attempt',
   'no free retry/replay/followup/fetch']),
 ('EXPIRED',
  ['No reuse/extension/retry of expired authority',
   'genuine current validity and new exact own decision before further action',
   'source time not invented from host date']),
 ('CHANGED_OR_CONFLICTING_EVIDENCE_SCOPE',
  ['Preserve originals,conflicts and gaps with provenance',
   'no overwriting/supersession/approval transfer/dedup by assumption or active rebind',
   'invalidate affected A01-A08 before progress',
   'own review/new exact decision before changed action'])]

STEP_CHECKS = [['exact I289/I291 conditional outcome-trace requirement,denials and predecision/postdelivery '
  'split',
  'no actual delivery ID,timestamp,outcome,receipt or context return',
  'no prior IPD09 grant required to prepare'],
 ['own source/provenance/custody/access and uncertainty limits',
  'competent trace-scope review before positive IPD09 decision',
  'legitimate lead/gap may precede DB01/IPD approval',
  'no source/custodian invented or external lookup/contact/fetch'],
 ['Genuine competent own-authority review must establish trace rule/faculty/scope',
  'IPD09 can jointly bind exact required material',
  'actual future outcome is not first-grant or preparation/prelaunch prerequisite',
  'missing own rule/authority still keeps pending'],
 ['Only after a separately genuinely authorized and actually performed future delivery',
  'actual supported outcome could be annotated under own authority',
  'original source/provenance/custody/unknowns',
  'this plan performs none',
  'no event/ID/time/receipt invented or service/clock/ledger guarantee'],
 ['actual uncertainty/partial/failure/expiry/conflicts',
  'changed affected A01-A08 invalidation before progress',
  'new exact own decision before further action',
  'no free replay/retry/count reset/automatic dispatch/followup/forward/fetch or response '
  'publication',
  'ack not authority/authenticity/intake/verified context/acceptance']]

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
    plan, original, q, prior = rd(PLAN), rd(ORIGINAL), rd(REQUEST), rd(PRIOR)
    assert d['candidate_id'] == 'IPD319-11-OUTCOME-TRACE-EVIDENCE-CANDIDATE-01'
    assert d['action_source'] == pin(PLAN, '/evidence_actions/10')
    assert d['exact_action'] == plan['evidence_actions'][10]
    assert d['original_unit_source'] == pin(ORIGINAL, '/resolution_units/10')
    assert d['exact_original_unit'] == original['resolution_units'][10] == prior['exact_unit']
    assert d['exact_original_unit']['exact_requirement'] == q['authorization_binding_requirements'][10]
    assert d['original_request'] == pin(REQUEST) and d['historical_candidate'] == pin(PRIOR)
    assert d['historical_documentary_review'] == pin(PRIOR_REVIEW)
    assert rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    assert d['latest_review'] == pin(LATEST)
    assert d['material_preparation_dependencies'] == [] and d['material_dependencies'] == []
    assert d['exact_action']['original_material_dependencies'] == []
    assert len(d['current_documentary_context']) == 2
    for row, (identity, i, candidate, review) in zip(d['current_documentary_context'], CONTEXT_FILES):
        assert row == dict(id=identity, candidate_source=pin(candidate), documentary_review_source=pin(review),
            documentary_basis_not_genuine_decision_approval_or_authority=True,
            not_material_dependency_or_prior_grant_requirement=True, actual_genuine_own_review_or_decision=None)
        assert rd(review)['subject'] == pin(candidate)
        assert rd(candidate)['exact_original_unit'] == original['resolution_units'][i]
    assert d['predecision_trace_rule_cards'] == prior['predecision_trace_rule_cards']
    assert len(d['predecision_trace_rule_cards']) == 6
    for i, (row, (topic, clauses)) in enumerate(zip(d['predecision_trace_rule_cards'], CARD_CHECKS), 1):
        assert row['id'] == 'R%02d' % i and row['topic'] == topic
        assert all(clause in row['proposed_rule'] for clause in clauses)
        assert row['actual_own_authority_or_review'] is None and row['genuinely_bound_or_approved'] is False
    phase = d['exact_phase_split']
    assert phase == prior['exact_phase_split'] == original['conditional_outcome_split']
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
    assert boundary == prior['original_boundary_sources']
    assert boundary['exact_message'] == pin(REQUEST, '/exact_proposed_message')
    assert boundary['exact_eight_whole_files'] == pin(REQUEST, '/exact_proposed_attachments')
    assert boundary['action_limits'] == q['proposed_action_limits']
    assert boundary['future_decision'] == q['future_decision']
    assert boundary['binding_namespace'] == q['binding_namespace']
    assert d['own_trace_review_template'] == dict(
        actual_custodian_operator_reviewer_identity_eligibility_and_own_faculty=None,
        complete_sources_reviewed=[],
        actual_annotation_scope_provenance_custody_access_uncertainty_limits_and_reasons=None,
        actual_review_body_locator_bytes_digest_provenance=None, actual_genuine_review_or_decision_created=False)
    outcome = d['deferred_actual_outcome_template']
    assert outcome == prior['deferred_actual_outcome_template']
    assert set(outcome) == set('actual_genuine_decision_and_separate_authorized_dispatch_source actual_performed_delivery_source_and_exact_scope actual_operator_recipient_unique_endpoint_channel_custodian_and_own_annotation_faculty actual_source_body_locator_bytes_digest_claims_and_provenance actual_source_supported_delivery_ID_or_time actual_outcome_and_uncertainty_or_conflicting_facts actual_ack_or_receipt_source_if_genuinely_available actual_custody_access_and_publication_scope actual_genuine_delivery_performed actual_outcome_annotation_performed'.split())
    assert outcome['actual_genuine_delivery_performed'] is False and outcome['actual_outcome_annotation_performed'] is False
    assert all(v is None for k, v in outcome.items()
               if k not in ['actual_genuine_delivery_performed', 'actual_outcome_annotation_performed'])
    assert d['conditional_outcome_guidance'] == prior['conditional_outcome_guidance']
    assert len(d['conditional_outcome_guidance']) == 6
    for i, (row, (condition, clauses)) in enumerate(zip(d['conditional_outcome_guidance'], OUTCOME_CHECKS), 1):
        assert row['id'] == 'O%02d' % i and row['condition'] == condition
        assert all(clause in row['conditional_rule'] for clause in clauses)
        assert row['actual_event'] is None and row['actual_decision'] is None
        assert row['actual_record_created'] is False and row['further_action_or_retry_granted'] is False
    assert d['source_record_guide'] == plan['source_record_guide']
    assert d['trace_review_guide'] == dict(
        actual_predecision_trace_actor_faculty_scope_custody_and_access_sources=None,
        actual_source_supported_uncertainty_limits_and_own_review_reasons=None,
        actual_own_review_body_locator_bytes_digest_and_provenance=None,
        actual_required_predecision_gaps_distinct_from_not_yet_due_event=None,
        actual_genuine_trace_review_created=False, optional_not_required_to_supply_first_legitimate_lead=True)
    assert d['actual_records'] == dict(genuine_trace_authority_sources=[], competent_own_trace_reviews=[],
        genuine_delivery_authorizations=[], performed_deliveries=[], actual_outcomes_receipts_or_context_returns=[],
        uncertainty_gaps_changes_or_fresh_decisions=[])
    assert d['actual_state'] == dict(
        original_trace_rule_locally_available=True, actual_custodian_operator_or_own_faculty=None,
        actual_competent_trace_scope_review=None, actual_delivery_or_outcome_source=None,
        actual_delivery_ID_or_time=None, actual_outcome_or_receipt=None, actual_external_genuine_event_inventory=None,
        actual_IPD11_satisfied=False, actual_I291_unit_performed_or_completed=False,
        actual_IPD09_grant=False, actual_delivery_performed=False, actual_outcome_annotation_performed=False,
        actual_attempt_count=0, request_sent=False, handoff_sent=False, SD01_active=True,
        actual_IPD11_completed=False, actual_I319_genuine_action_performed=False)
    assert type(d['actual_state']['actual_attempt_count']) is int
    steps = d['conditional_future_steps']
    assert steps == prior['conditional_future_steps'] and len(steps) == 5
    for i, (row, clauses) in enumerate(zip(steps, STEP_CHECKS), 1):
        assert row['id'] == 'P%02d' % i and row['performed'] is False and row['actual_result'] is None
        assert all(clause in row['conditional_action'] for clause in clauses)
    assert d['conditional_dispositions'] == plan['conditional_dispositions']
    assert len(d['conditional_dispositions']) == 4
    assert all(row['performed'] is False and row['actual_result'] is None for row in d['conditional_dispositions'])
    assert set(d['preserved_trace_controls']) == set(CONTROL_KEYS)
    assert all(d['preserved_trace_controls'][k] is True for k in CONTROL_KEYS)
    assert d['first_genuine_input'] == plan['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == plan['access_controls'] == original['access_controls']
    assert d['preserved_requirements'] == plan['preserved_requirements']
    assert len(d['preserved_requirements']) == 17
    assert len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert d['inherited_plan_state'] == plan['actual_state']
    expected_controls = set(plan['scope_controls']) | set(EXTRA_CONTROLS)
    assert set(d['scope_controls']) == expected_controls and all(d['scope_controls'][k] is True for k in expected_controls)
    assert d['current_effect'] == {**rd(LATEST)['current_effect'], 'I319_IPD11_outcome_trace_evidence_documentary_prepared':True}
    assert d['producer'] == dict(same_assistant_documentary_preparation_only=True,
        actor_independent=False, competent_authority_review=False, separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_trace_review_event_annotation_grant_dispatch_or_acceptance'] is True
    text = (ROOT / 'docs/design/D5-I341-IPD11-OUTCOME-TRACE-EVIDENCE.md').read_text()
    for phrase in [
        'Cero dependencias materiales originales de preparación',
        'no timestamp de entrega, evento real o prueba de vigencia',
        'Resultado futuro aún no debido no es input de la primera autorización',
        'Tampoco se dispensa la regla/facultad/scope propios',
        'no nombramientos de roles EA ni decisiones R06/R08',
        'I337/I338 e I339/I340 se enlazan por separado',
        'sin convertir el evento aún no debido en gap previo',
        'sin emisor identificado o prueba final completa',
        'Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01',
        'No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text, phrase
    pointers(d)
    return dict(original_IPD11_actions=1, material_dependencies=0, predecision_trace_rule_cards=6,
        conditional_outcome_cases=6, empty_original_templates=2, empty_actual_lists=6,
        unperformed_future_steps=5, unperformed_dispositions=4, scope_controls=31, preserved_trace_controls=20,
        original_trace_rule_locally_available=True, actual_genuine_trace_review_created=False,
        actual_delivery_performed=False, actual_outcome_annotation_performed=False,
        actual_IPD11_satisfied=False, actual_IPD09_grant=False, actual_attempt_count=0,
        actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in CONTROL_KEYS:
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

for i in range(5):
    CASES.append(('step_%d_boundary_removed' % i, ('conditional_future_steps', i, 'conditional_action'), 'INVENTED'))
for i in range(6):
    CASES.append(('trace_card_%d_wrong_topic' % i, ('predecision_trace_rule_cards', i, 'topic'), 'INVENTED'))
    CASES.append(('outcome_%d_wrong_condition' % i, ('conditional_outcome_guidance', i, 'condition'), 'INVENTED'))
CASES.extend([
    ('current_joint_wrong_pointer', ('current_documentary_context', 0, 'candidate_source', 'json_pointer'), '/actual_state'),
    ('review_sources_invented', ('own_trace_review_template', 'complete_sources_reviewed'), [{}]),
    ('required_gap_as_event', ('trace_review_guide', 'actual_required_predecision_gaps_distinct_from_not_yet_due_event'), 'ACTUAL_RECEIPT_REQUIRED')
])

CRITERIA = ['Exact I319 IPD11 action,I291 unit and original I289 conditional outcome-trace requirement/source '
 'pointers match and remain pending.',
 'Zero original material preparation dependencies,no prior IPD09 grant/actual '
 'delivery/outcome/receipt/ID-time or completed trace review for preparation.',
 'I313/I314 historical candidate/review and I340 continuity pinned,no supersession or authority '
 'transfer.',
 'Original I289 note/eightfiles/actionlimits/futuredecision/namespace exact source boundaries '
 'retained,no changed payload/actor/channel/interval or grant.',
 'Original historical IPD09 I309/I310 and IPD10 I311/I312 references preserved alongside separate '
 'current I337/I338 and I339/I340 documentary context.',
 'Both current candidate/review pairs coherent with original units,not genuine '
 'faculty/review/decision,material dependencies or prior grant requirements.',
 'Exact I313/I291 phase split:predecision own trace/uncertainty rule and authority scope,not '
 'actual postdelivery event or receipt.',
 'Actual outcome requires separately genuinely authorized and performed future delivery,delivery '
 'outcome/receipt/postdelivery timenull.',
 'Not-yet-due actual outcome not first-grant input/preparation dependency/new entry-prelaunch gate '
 'or IPD12 required gap.',
 'Missing actually required own trace rule/faculty/scope still blocks positive decision,no waiver '
 'from deferred event.',
 'Six original rule cards exact,actual faculty/reviewnull/boundfalse,no appointments of EA roles '
 'or genuine R06R08 decisions.',
 'R01 exact own annotation faculty/legitimate '
 'custodian-operator/provenance/custody/content/access,not transport faculty or new '
 'actor/storage/backend/ledger.',
 'R02 same original exact '
 'payload/actors/endpoints/channel/custodian/action/validity/decision/separate dispatch,only '
 'actual later authorized performed delivery supports actual outcome.',
 'R03 genuinely supplied factual sources under own '
 'access/custody/locators/bytes/digests/claims/provenance,source-supported timeID if available,no '
 'host timestamp or provider lookup.',
 'R04 preserve uncertainty/partial/failure/expiry/conflicts,no presumed success/nondelivery/free '
 'retry/count reset/followup/forward/fetch,new exact own decision required not granted.',
 'R05 ack/transport/annotation/rawintegrity not authority/authenticity/operational '
 'receipt/intake/verified context/acceptance,no atomicity/durability/transport/ledger guarantee.',
 'R06 own competent trace-rule/faculty/scope review before positive IPD09,actual outcome only '
 'after authorized performed delivery,not first-grant requirement or trace-rule waiver.',
 'Own review template '
 'actor/custodian/operator/eligibility/faculty/reasons/bodynull,sourcesempty/decisioncreatedfalse.',
 'Deferred outcome template '
 'exact,decision/dispatch/performed-delivery/source/scope/operator/faculty/timeID/facts/receipt/custody/publicationnull,delivery/annotationfalse.',
 'Six original outcome guidance conditions/clauses '
 'exact,events/decisionsnull,recordcreated/retrygrantedfalse,no fabricated genuine '
 'fact/rejection/defer/grant.',
 'Completed future authorized delivery supports actual annotation only,no automatic next action or '
 'authority/acceptance from ack.',
 'Uncertain case preserves unknowns,no success/nondelivery/count reset,new exact own decision not '
 'retry/replay entitlement.',
 'Partial case no automatic fragment completion/resend remaining files/endpoint substitution,new '
 'exact decision/refixed affected scope before action.',
 'Failed case no presumed unused entitlement/free retry/replay/followup/fetch,new exact decision '
 'before further attempt.',
 'Expired case no reuse/extension/retry of expired authority,genuine current validity/new exact '
 'decision,source time not host date.',
 'Changed/conflicting case originals/conflicts/gaps preserved,no '
 'overwrite/supersession/transfer/dedup assumption/rebind,affected A01-A08 invalidation before '
 'progress.',
 'I319 source guide exact,own trace guide empty/optional,no intake schema/new gate/lot/RT/entry '
 'acceptance phase.',
 'Six actual authority/review/authorization/delivery/outcome/uncertainty lists empty,no genuine '
 'event or approval created.',
 'Actual custodian/operator/faculty/review/delivery-outcome '
 'source/timeID/receipt/externalinventorynull,ruleavailabletrue not faculty/review/event.',
 'IPD11/I291/I319 completion/IPD09grant/delivery/annotation/envíosfalse,attempts '
 'integer0/SD01active,same assistant not genuine competent independent review or R08.',
 'Five original future steps exact clauses retained,unperformed/resultsnull,not new lots/phases.',
 'Four original I319 dispositions exact,unperformed/resultsnull,no genuine sufficiency decision '
 'from plan.',
 '31 own controls/20 original trace controls true,no delivery '
 'engine/provider/service/clock/probe/backend/ledger/intrinsic custody/guarantee created.',
 'Legitimate existing context/reference/custodian/gap may precede DB01/IPD/request '
 'approval,identified issuer/full final proof.',
 'Five context fields not five DB01 genuine groups/full A01,no mandatory guides or approval of '
 'blanks/EA nomination.',
 'Independent exact own actor/source/channel/purpose/data/cost/access authority for external '
 'inquiry/contact/private access,no missing-grant bootstrap.',
 'IPD09 may bind material/endpoints jointly if genuine,no prior self grant/satisfied flags or '
 'actual future outcome requirement.',
 'Separate explicitly authorized positive action before dispatch,not automatic from '
 'collection/review/decision/annotation.',
 'Original attempt maximum not grant/list/known total,no hidden free '
 'retry/followup/forward/extra/fetch or service/atomicity guarantee.',
 'Full DB01/A01/RT02-RT05/criteria/outputs/genuine R06R08 intact,no EA '
 'nomination/enrollment/adoption/intake/acceptance/RQ02.',
 '17 inherited sections/18 critical boundaries/14 exclusions intact,no backward W02/future '
 'roster/CE10/blanket R01-R02.',
 'Raw hash/claims not '
 'authenticity/identity/faculty/currentness/competence/independence/sufficiency/acceptance or '
 'fit/Reader/CPU900 proof.',
 'Private future custody/content-publication own faculty,no auto commit/private evidence or new '
 'Reader/backend/ledger.',
 'Readers/global '
 'costs/freshness/identity/crypto/IO/copies/ledger/receipt/dualoutputs/cleanup/caps/guards/quotas/reserves '
 'unchanged.',
 'I122/CP07/E06/PJC115-R2/D5 negative state and CE12 protected receipt boundary intact,no '
 'E06/Q/root/claim/spawn new entry gate.',
 'Separate documentary clauses/fields/source checks,not prior generator reproduction/historical '
 'audit execution/genuine trace review or outcome annotation.',
 '1515 pins against frozen base blobs,1200 published files preserved,global same37 historical '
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
    assert len(pins)==1515
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i342-source-reconstruction.v1',increment='I342',date='2026-12-05',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I319_IPD11_outcome_trace_evidence_documentary_reviewed':True})
def build_review(rec):
    return dict(
        schema='d5.i342-documentary-review.v1', increment='I342', date='2026-12-05',
        timezone='Europe/Madrid', base_commit=BASE, status=STATUS,
        subject=pin(SUBJECT), reconstruction=pin(RECON),
        verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_PREDECISION_RULE_DEFERRED_OUTCOME_REENTRY_NOT_GENUINE_TRACE_REVIEW_DELIVERY_ANNOTATION_OR_ACCEPTANCE',
        findings=[], criteria=rec['criteria'],
        counts=dict(review_criteria=len(CRITERIA), additional_rejections=len(CASES),
                    input_pins=1515, preserved_published_files=1200),
        additional_I342_rejections=mutations(rd(SUBJECT)),
        clarifications=[
            'Zero material dependencies for preparation.Six original trace-rule cards/phase split retain own rule/faculty/scope review before positive IPD09.Actual outcome only after separately genuinely authorized performed future delivery.',
            'Not-yet-due outcome/receipt/timeID/context return not first-grant input,IPD12 gap or new preparation/entry/prelaunch condition.Missing required own trace rule/faculty/scope still blocks positive decision,no waiver.',
            'Six conditional outcome cases exact,events/decisionsnull,record/retryfalse.Ack/transport/annotation/hash not authority/authenticity/operational receipt/context verification/acceptance.Uncertainty/partial/failure/expiry requires new exact own decision before further action,not retry/reset/unused entitlement.',
            'Two original forms/source guide/optional trace guide empty,six actual lists empty,five steps/four dispositions unperformed.No actual delivery/source/timeID/receipt/outcome/annotation invented.',
            'Original I309-312 references preserved,current I337/I338 and I339/I340 context separate,not material dependencies/prior grants or genuine review/approval.No automatic dispatch from review/decision/annotation.',
            'First legitimate context/reference/custodian/gap may precede DB01/IPD/request approval,identified issuer/full final proof.No guide/new gate/lot/RT/acceptance phase.Independent exact own authority still needed for external inquiry/contact/fetch/private access.',
            'Original attempt/denial/change/missing rules,full DB01/A01/R06/R08/exclusions/invalidation/private publication/Readers/CE12 boundaries intact.Same assistant documentary review not actor independence,genuine trace review/outcome or acceptance.All12 IPD and D5 pending.'
        ],
        method=dict(separate_action_unit_trace_clause_phase_template_outcome_state_and_text_checks=True,
                    historical_audits_imported_or_executed=False, prior_generator_reproduction_claimed=False),
        provenance=dict(same_assistant_chat_as_preparation=True, actor_independent=False,
                        competent_authority_review=False, separate_R08_acceptance=False),
        current_effect=rec['current_effect'],
        limitations=[
            'Documentary review only,no genuine own competent trace review/authorization/delivery/outcome annotation/acceptance,grant/contact/dispatch/attempt/event created.',
            'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.',
            'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'
        ],
        work_unit=dict(over400_lines_declared=True, no_PR_requested=True,
                       established_documentary_main_chain=True, rollback_files=sorted(FILES),
                       verification_command='python3 docs/validation/D5-I342-audit.py',
                       expected_result=STATUS,
                       runtime_harness='N/A: documentary stdlib JSON/Git/hash/text/memory mutations and limited publication hygiene only;no product/component boundary.'),
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_trace_review_event_annotation_grant_dispatch_or_acceptance=True))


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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1195'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1200 and seal['preserved_published1200']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1515,preserved_published_files=1200,
      publication=publication_check(),findings=[],actual_IPD11_satisfied=False,actual_delivery_performed=False,actual_outcome_annotation_performed=False,actual_attempt_count=0,actual_IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
