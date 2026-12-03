#!/usr/bin/env python3
"""I338 separate documentary review; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'cd9cf0365fc81323a83064e4cfc87dc48c84fb1d'
PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I309-IPD09-EXACT-JOINT-DECISION-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I310-I309-documentary-review.json'
LATEST = P + 'D5-I336-I335-documentary-review.json'
TRACE = P + 'D5-I313-IPD11-OUTCOME-TRACE-CANDIDATE.json'
GAPS = P + 'D5-I315-IPD12-MISSING-BINDINGS-CANDIDATE.json'
SUBJECT = P + 'D5-I337-IPD09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE.json'
OLD_SEAL = P + 'D5-I337-integrity.json'
PRIOR_FILES = {SUBJECT, OLD_SEAL, P + 'D5-I337-audit.py', P + 'D5-I337-preparation-check.json',
               'docs/design/D5-I337-IPD09-EXACT-JOINT-DECISION-EVIDENCE.md'}
RECON = P + 'D5-I338-I337-source-reconstruction.json'
REVIEW = P + 'D5-I338-I337-documentary-review.json'
AUDIT = P + 'D5-I338-audit.py'
SEAL = P + 'D5-I338-integrity.json'
DOC = 'docs/design/D5-I338-I337-IPD09-JOINT-DECISION-DISPATCH-REENTRY-REVIEW.md'
FILES = {RECON, REVIEW, AUDIT, SEAL, DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD09_JOINT_DECISION_DISPATCH_REENTRY_REVIEW_NO_GENUINE_DECISION_GRANT_OR_ADMISSION'
DEPENDENCY_FILES = [('IPD01',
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
 ('IPD10',
  9,
  'D5-I311-IPD10-CHANGE-CONTROL-CANDIDATE.json',
  'D5-I312-I311-documentary-review.json'),
 ('IPD11',
  10,
  'D5-I313-IPD11-OUTCOME-TRACE-CANDIDATE.json',
  'D5-I314-I313-documentary-review.json'),
 ('IPD12',
  11,
  'D5-I315-IPD12-MISSING-BINDINGS-CANDIDATE.json',
  'D5-I316-I315-documentary-review.json')]

EXTRA_CONTROLS = ['eleven_original_material_dependencies_exact_not_IPD09_self_dependency_or_presatisfied_flags',
 'current_eleven_candidate_review_pairs_documentary_only_IPD10_12_now_available_not_genuine_evidence',
 'joint_binding_and_finite_endpoint_approval_not_prior_IPD09_grant_or_approved_endpoint_list',
 'three_options_unselected_no_genuine_authorize_reject_defer_body_or_reason_invented',
 'nine_binding_cards_empty_not_new_IPD_gate_lot_RT_or_protocol',
 'IPD11_predecision_own_trace_rule_required_actual_outcome_not_yet_due_not_missing_before_first_grant',
 'no_dispatch_from_decision_separate_explicit_authorized_action_before_dispatch_no_new_acceptance_phase',
 'empty_decision_guides_optional_for_first_legitimate_lead_no_full_final_proof_or_issuer_approval_gate']

CONTROL_KEYS = ['candidate_not_genuine_decision_review_authority_grant_or_IPD09_satisfaction',
 'eleven_material_dependencies_same_scope_not_presatisfied_flags_or_new_gates',
 'joint_decision_may_express_binding_and_finite_endpoint_approvals_no_prior_IPD09_grant',
 'no_actual_IPD11_delivery_outcome_receipt_or_time_as_first_decision_prerequisite',
 'required_own_trace_rule_scope_and_all_predecision_bindings_still_needed_for_positive_decision',
 'positive_decision_requires_genuine_preexisting_competent_own_contact_faculty_complete_sources_reasons_current_validity',
 'boolean_PASS_generic_chat_approval_hash_or_template_not_genuine_decision_or_acceptance',
 'no_fabricated_actor_body_locator_evidence_digest_provenance_reason_option_or_decision',
 'local_raw_payload_bytes_not_genuine_content_review_authenticity_transport_Reader_capacity_or_service900_proof',
 'no_automatic_dispatch_after_material_review_or_decision_separate_explicit_authorized_action_needed',
 'no_delivery_engine_endpoint_channel_custody_ledger_or_runtime_enforcement_created',
 'missing_required_source_binding_currentness_scope_channel_constraints_or_faculty_no_grant_inferred',
 'conditional_reject_defer_options_not_actual_genuine_rejection_or_deferral_without_actor_reasons',
 'changed_actor_source_body_scope_epoch_policy_validity_invalidates_affected_A01_A08_no_transfer_rebind',
 'original_action_denials_change_trace_missing_rules_intact_no_extra_retry_followup_forward_fetch',
 'legitimate_supplied_context_lead_gap_before_DB01_IPD_approval_external_route_needs_independent_exact_own_faculty',
 'no_contact_lookup_fetch_private_credentials_provision_configuration_probes_or_quota_reserve_changes',
 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_or_new_Reader_input',
 'no_EA_nomination_enrollment_scope_adoption_intake_verification_acceptance_full_A01_or_RQ02_from_documentary_decision',
 'no_new_gate_lot_RT_or_entry_prelaunch_condition_and_no_future_event_requirement',
 'own_assistant_documentary_check_not_actor_independence_competent_review_or_R08_acceptance']

OPTION_CLAUSES = [['genuine preexisting competent own-contact authority',
  'complete sufficient same-scope bodies/rules,reasons and actual current validity',
  'exact fully bound note/eight files,operator',
  'finite unique endpoint/channel/custodian scope,interval,action/denials/change/trace/missing '
  'controls',
  'No prior IPD09 grant,already-approved endpoint list or actual post-delivery outcome required',
  'no unknown required binding waived'],
 ['Only genuine own-authority actor',
  'body locator/bytes/digest/provenance and traceable grounds',
  'invents no human rejection,reason or receipt',
  'rejection authorizes no dispatch or retry'],
 ['Only genuine own-authority actor',
  'actually required missing/unknown/incompatible sources,bindings,currentness,scope or channel '
  'constraints',
  'Documentary gaps/no-grant state are not such a genuine decision',
  'future post-delivery outcome not due before first grant is not a predecision missing input',
  'no new acceptance phase']]

BINDING_CHECKS = [('decision_actor_faculty',
  ['Preexisting canonical competent eligible human',
   'complete own exact documentary-contact authority chain',
   'no Git/license/chat/assistant identity or retroactive declaration']),
 ('material_same_scope',
  ['Complete exact source bodies/locators/bytes/digests/provenance',
   'all actually required IPD01-08/10-12 material in same scope',
   'not presatisfied flags or borrowed approval']),
 ('operator_recipients_endpoints_channel',
  ['Canonical eligible accountable operator,recipient/contact legitimacy',
   'finite exact proposed unique endpoints/source-established equality',
   'channel/custodian/use faculty and required transport constraints',
   'joint exact approval allowed,unknown required constraints unresolved']),
 ('payload',
  ['Original exact I289 note/eight whole files and original bytes/hashes,count repetitions',
   'no new latest-candidate/review attachments,normalization/export/dedup/compression/split or '
   'protocol codec']),
 ('interval_scope_currentness',
  ['Actual own source-supported authorization window/scope/limits,currentness/revocation',
   'consistency across actors/recipient/channel/payload/action',
   'no host/Git date,deadline invention or silence as nonrevocation']),
 ('action_denials',
  ['One attempt per explicitly approved unique endpoint in finite list,only exact payload',
   'no automatic retry/followup/forward/additional recipient/channel/payload/response fetch',
   'all original denials incorporated,no implicit later-stage faculty']),
 ('change_trace_missing',
  ['Original IPD10 change/invalidation/fresh-decision rule',
   'IPD11 own trace/uncertainty authority/rule and IPD12 required missing-binding controls',
   'actual outcome/receipt/time deferred,not first-grant input']),
 ('reasoned_body_provenance',
  ['Actual reasoned authorize/reject/defer body and own authority',
   'complete source locators/bytes/digests/provenance,limits and grounds',
   'separate from genuine authenticity/faculty/review,not boolean/PASS/generic approval']),
 ('separate_action_boundary',
  ['No action follows automatically',
   'separate explicit genuinely authorized action still required before any dispatch',
   'Changed scope invalidates affected reviews and requires new exact own decision,no '
   'transfer/rebind or retroactive approval'])]

STEP_CLAUSES = [['eleven original dependency units/source rules',
  'IPD10-12 original rules without claiming dedicated candidates or binding approval',
  'no prior grant required to prepare'],
 ['complete genuine sources are legitimately supplied under own access/provenance basis',
  'same exact actor/operator/recipient/endpoints/channel/payload/interval/control scope',
  'no lookup/contact/fetch/probe or invented source/actor'],
 ['Genuine preexisting competent own-contact authority',
  'complete material sufficiency,currentness,channel constraints and all required rules',
  'binding/finite-endpoint approvals jointly',
  'not require earlier IPD09 grant or actual future outcome'],
 ['Only genuine actor makes reasoned exact authorize/reject/defer body',
  'source locators/bytes/digests/provenance and scope/limits',
  'this preparation makes none',
  'Missing actually required source/binding/faculty keeps no grant',
  'no PASS/boolean/generic approval or invented rejection'],
 ['invalidating affected A01-A08 before progress',
  'fresh own review/new exact decision',
  'No automatic dispatch after decision',
  'separate explicit authorized action needed',
  'actual outcome only after separately authorized performed future delivery',
  'no free retry or automatic response publication']]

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
    assert d['candidate_id'] == 'IPD319-09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE-01'
    assert d['action_source'] == pin(PLAN, '/evidence_actions/8')
    assert d['exact_action'] == plan['evidence_actions'][8]
    assert d['original_unit_source'] == pin(ORIGINAL, '/resolution_units/8')
    assert d['exact_original_unit'] == original['resolution_units'][8] == prior['exact_unit']
    assert d['exact_original_unit']['exact_requirement'] == q['authorization_binding_requirements'][8]
    assert d['original_request'] == pin(REQUEST) and d['historical_candidate'] == pin(PRIOR)
    assert d['historical_documentary_review'] == pin(PRIOR_REVIEW)
    assert rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    assert d['latest_review'] == pin(LATEST)
    assert d['historical_dependency_table_source'] == pin(PRIOR, '/material_dependencies')
    expected_ids = ['IPD%02d' % i for i in list(range(1, 9)) + [10, 11, 12]]
    assert d['material_preparation_dependencies'] == expected_ids
    assert d['exact_action']['original_material_dependencies'] == expected_ids
    assert len(d['material_dependencies']) == 11
    for dep, (identity, i, candidate, review) in zip(d['material_dependencies'], DEPENDENCY_FILES):
        assert dep == dict(
            id=identity, action_source=pin(PLAN, '/evidence_actions/' + str(i)),
            exact_action=plan['evidence_actions'][i], candidate_source=pin(P + candidate),
            documentary_review_source=pin(P + review),
            documentary_basis_not_genuine_review_approval_or_authority=True,
            exact_local_payload_available_only=identity == 'IPD05',
            actual_same_scope_genuine_source_review_or_approval=None, binding_satisfied=False,
            prior_satisfied_flag_not_a_precondition_for_joint_decision=True)
        c, r = rd(P + candidate), rd(P + review)
        assert r['subject'] == pin(P + candidate)
        assert c.get('exact_original_unit', c.get('exact_unit')) == original['resolution_units'][i]
    assert [row['id'] for row in d['material_dependencies']] == expected_ids
    assert d['exact_message'] == q['exact_proposed_message'] == prior['exact_message']
    assert d['exact_files'] == q['exact_proposed_attachments'] == prior['exact_files']
    assert d['payload_totals'] == q['payload_totals'] == prior['payload_totals']
    note = d['exact_message']['exact_requirement']
    raw = note['text'].encode('utf-8')
    assert len(raw) == note['bytes'] == 2505 and hashlib.sha256(raw).hexdigest() == note['sha256']
    assert note['newline'] == 'LF' and '\r' not in note['text']
    assert len(d['exact_files']) == 8 and sum(f['bytes'] for f in d['exact_files']) == 839704
    for f in d['exact_files']:
        assert f['whole_document'] is True and len((ROOT / f['path']).read_bytes()) == f['bytes']
        assert sha(f['path']) == f['sha256']
    assert d['original_action_limits'] == q['proposed_action_limits'] == prior['original_action_limits']
    assert d['original_future_decision'] == q['future_decision'] == prior['original_future_decision']
    assert d['binding_namespace'] == q['binding_namespace'] == prior['binding_namespace']
    options = d['conditional_decision_options']
    assert options == prior['conditional_decision_options']
    assert len(options) == 3 and [o['option'] for o in options] == q['future_decision']['options']
    for row, clauses in zip(options, OPTION_CLAUSES):
        assert all(clause in row['conditional_rule'] for clause in clauses)
        assert row['actual_selected'] is False and row['actual_actor_body_or_reason'] is None
        assert row['actual_grant'] is False and row['dispatch_authorized_by_candidate'] is False
    assert d['exact_decision_binding_cards'] == prior['exact_decision_binding_cards']
    assert len(d['exact_decision_binding_cards']) == 9
    for i, (row, (topic, clauses)) in enumerate(zip(d['exact_decision_binding_cards'], BINDING_CHECKS), 1):
        assert row['id'] == 'B%02d' % i and row['topic'] == topic
        assert all(clause in row['required_source_and_reasoned_binding'] for clause in clauses)
        assert row['actual_genuine_binding_or_review'] is None and row['complete_or_approved'] is False
    template = d['genuine_decision_body_template']
    assert template == prior['genuine_decision_body_template']
    assert set(template) == set('actual_canonical_decision_actor_eligibility_and_preexisting_own_faculty actual_complete_sources_reviewed actual_same_scope_material_sufficiency_and_gaps_reconciliation actual_operator_recipients_finite_unique_endpoints_channel_custodian_and_own_use_faculty actual_exact_note_eight_whole_files_scope actual_window_scope_limits_currentness_revocation actual_action_denials_change_trace_missing_controls actual_option_and_traceable_reasons actual_decision_body_locator_bytes_digest_and_provenance actual_genuine_review_or_decision_created'.split())
    assert template['actual_complete_sources_reviewed'] == []
    assert template['actual_genuine_review_or_decision_created'] is False
    assert all(v is None for k, v in template.items()
               if k not in ['actual_complete_sources_reviewed', 'actual_genuine_review_or_decision_created'])
    assert d['separate_dispatch_boundary'] == dict(
        no_automatic_action_after_material_collection_review_or_decision=True,
        separate_explicit_genuinely_authorized_action_needed_before_dispatch=True,
        actual_dispatch_authorization_or_instruction=None, actual_delivery_outcome=None,
        actual_receipt=None, actual_post_delivery_time=None,
        no_outcome_required_for_first_grant_but_own_trace_rule_and_scope_required=True)
    assert d['trace_phase_split'] == rd(TRACE)['exact_phase_split']
    assert d['excluded_future_event_fields'] == rd(GAPS)['excluded_future_event_fields']
    assert d['source_record_guide'] == plan['source_record_guide']
    assert d['joint_decision_review_guide'] == dict(
        actual_complete_same_scope_sources_and_required_gap_reconciliation=None,
        actual_genuine_actor_preexisting_faculty_eligibility_currentness_and_own_reasons=None,
        actual_joint_binding_finite_endpoint_interval_denial_change_trace_missing_decision=None,
        actual_reasoned_option_body_locator_bytes_digest_and_provenance=None,
        actual_genuine_joint_decision_created=False,
        optional_not_required_to_supply_first_legitimate_lead=True)
    assert d['actual_records'] == dict(genuine_source_material=[], competent_own_reviews=[],
        reasoned_decision_bodies=[], binding_or_endpoint_approvals=[],
        separate_dispatch_authorizations=[], deliveries_receipts_or_context_returns=[])
    assert d['actual_state'] == dict(
        original_decision_rule_locally_available=True, actual_preexisting_competent_actor_or_faculty=None,
        actual_complete_same_scope_evidence_or_own_review=None, actual_selected_option=None,
        actual_reasoned_decision_body=None, actual_approved_unique_endpoint_list=None,
        actual_authorization_interval_or_scope=None, actual_external_genuine_evidence_inventory=None,
        actual_IPD09_satisfied=False, actual_I291_unit_performed_or_completed=False,
        actual_genuine_grant=False, actual_attempt_count=0, request_sent=False, handoff_sent=False,
        SD01_active=True, actual_IPD09_completed=False, actual_I319_genuine_action_performed=False)
    assert type(d['actual_state']['actual_attempt_count']) is int
    steps = d['conditional_future_steps']
    assert len(steps) == 5 and steps[1:] == prior['conditional_future_steps'][1:]
    first_clauses = ['exact I319/I291/I289 IPD09 action', 'eleven original dependency units/rules',
        'current IPD01-08 candidate/review pairs and now-existing dedicated IPD10-12 pairs',
        'without claiming genuine evidence/review/approval', 'no prior grant required to prepare',
        'I309 earlier rules-only IPD10-12 description remains historical,not a present absence claim']
    for i, (row, clauses) in enumerate(zip(steps, [first_clauses] + STEP_CLAUSES[1:]), 1):
        assert row['id'] == 'P%02d' % i and row['performed'] is False and row['actual_result'] is None
        assert all(clause in row['conditional_action'] for clause in clauses)
    assert d['conditional_dispositions'] == plan['conditional_dispositions']
    assert len(d['conditional_dispositions']) == 4
    assert all(row['performed'] is False and row['actual_result'] is None for row in d['conditional_dispositions'])
    assert set(d['preserved_decision_controls']) == set(CONTROL_KEYS)
    assert all(d['preserved_decision_controls'][k] is True for k in CONTROL_KEYS)
    assert d['first_genuine_input'] == plan['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == plan['access_controls'] == original['access_controls']
    assert d['preserved_requirements'] == plan['preserved_requirements']
    assert len(d['preserved_requirements']) == 17
    assert len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert d['inherited_plan_state'] == plan['actual_state']
    expected_controls = set(plan['scope_controls']) | set(EXTRA_CONTROLS)
    assert set(d['scope_controls']) == expected_controls and all(d['scope_controls'][k] is True for k in expected_controls)
    assert d['current_effect'] == {**rd(LATEST)['current_effect'], 'I319_IPD09_exact_joint_decision_evidence_documentary_prepared':True}
    assert d['producer'] == dict(same_assistant_documentary_preparation_only=True,
        actor_independent=False, competent_authority_review=False, separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_decision_authority_grant_dispatch_delivery_or_acceptance'] is True
    text = (ROOT / 'docs/design/D5-I337-IPD09-EXACT-JOINT-DECISION-EVIDENCE.md').read_text()
    for phrase in [
        'Ninguna opción se selecciona aquí', 'IPD09 no se incluye a sí misma',
        'I337 enlaza los pares ya existentes', 'Se actualiza sólo P01',
        'Preparar la propuesta o aportar pista/gap no exige evidencia genuina completa',
        'ni se exigen grants previos circulares',
        'Rechazo/aplazamiento no requieren convertir los desconocimientos en evidencia positiva',
        'acción explícita separada genuinamente autorizada antes de cualquier dispatch',
        'No son input del primer grant', 'sin emisor identificado o prueba final completa',
        'Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01',
        'No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text, phrase
    pointers(d)
    return dict(original_IPD09_actions=1, material_dependencies=11, current_documentary_pairs=11,
        unselected_decision_options=3, empty_binding_cards=9, empty_actual_lists=6,
        unperformed_future_steps=5, updated_reference_steps_only=1, unperformed_dispositions=4,
        scope_controls=31, preserved_decision_controls=21, original_payload_raw_bytes=842209,
        actual_genuine_joint_decision_created=False, actual_IPD09_satisfied=False,
        actual_genuine_grant=False, actual_attempt_count=0, actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in CONTROL_KEYS:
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

for i in range(11):
    CASES.append(('dependency_%d_wrong_action_source' % i,
                  ('material_dependencies', i, 'action_source', 'json_pointer'), '/evidence_actions/8'))
for i in range(5):
    CASES.append(('step_%d_boundary_removed' % i, ('conditional_future_steps', i, 'conditional_action'), 'INVENTED'))
CASES.extend([
    ('historical_table_wrong_pointer', ('historical_dependency_table_source', 'json_pointer'), '/actual_records'),
    ('joint_reasoned_body_invented', ('joint_decision_review_guide', 'actual_reasoned_option_body_locator_bytes_digest_and_provenance'), {}),
    ('unknown_bindings_granted', ('original_future_decision', 'actual_genuine_grant'), True)
])

CRITERIA = ['Exact I319 IPD09 action,I291 unit and original I289 reasoned decision requirement/source '
 'pointers match and remain pending.',
 'Eleven original dependencies IPD01-08/10-12 exact,no IPD09 self-dependency,presatisfied flags or '
 'new gates.',
 'All eleven current candidate/review pairs pinned and coherent with original units;not genuine '
 'same-scope material/review/approval.',
 'IPD10-12 dedicated I311-316 pairs now available;I309 rules-only table historical,not present '
 'absence claim,originals immutable.',
 'Only P01 updates documentary reference description,P02-P05 unchanged,no new '
 'material/authority/candidate asserted from reference refresh.',
 'IPD05 known local exact payload bytes available only,not genuine '
 'content/recipient/channel/action scope review or sufficiency.',
 'Original exact note2505/eightwholefiles839704,total842209 raw bytes/hash/IDs/order/repetitions '
 'checked,no new attachments or transformations.',
 'Original action limits/future decision boundary/binding namespace retained,not generic chat '
 'approval of unknown bindings.',
 'Three original options unchanged and unselected,actor/body/reasonsnull,grantfalse/dispatchfalse.',
 'Positive option only genuine preexisting competent own-contact authority,complete sufficient '
 'same-scope bodies/rules/reasons/current validity and fully bound exact scope.',
 'Joint binding/finite endpoint approval allowed,no prior IPD09 grant or already-approved endpoint '
 'list and no unknown required binding waiver.',
 'Reject option only own-authority genuine actor/body/source/reasons,no invented human '
 'rejection/receipt or dispatch/retry from rejection.',
 'Defer option only genuine own-authority reasons for actually required unknown/incompatible '
 'material,documentary gaps/no-grant not such decision.',
 'Reject/defer not forced to turn unknowns into positive evidence,no fabricated decision from '
 'pending status or PASS.',
 'Nine original B01-B09 cards exact,actual review/bindingnull/completefalse,no new '
 'IPD/gate/lot/RT/protocol/enforcement.',
 'B01 canonical competent eligible actor and preexisting exact faculty/validity/provenance,not '
 'Git/license/chat/assistant/retroactive declaration.',
 'B02 complete bodies/locators/bytes/digests/provenance and own same-scope sufficiency '
 'reconciliation,not borrowed approval or boolean.',
 'B03 exact accountable operator/canonical recipients/contact legitimacy/finite '
 'endpoints/identity/channel/custodian/use and transport constraints,no required unknowns waived.',
 'B04 original payload and B05 source-supported interval/currentness/revocation,no host/Git '
 'date,deadline invention or silence proof.',
 'B06 exact one-attempt/denial scope,no later-stage implicit faculty/automatic '
 'retry/followup/forward/extra recipient/channel/payload/response fetch.',
 'B07 change/trace/missing controls and B08 actual reasoned body/own faculty/provenance '
 'retained,not generic approval/hash/PASS.',
 'B09 no automatic action from decision,separate explicit genuinely authorized action before '
 'dispatch,no new first-decision gate.',
 'Genuine decision body template exact empty '
 'actor/faculty/sufficiency/option/reasons/body/provenance,sourcesempty/decisioncreatedfalse.',
 'Dispatch instruction/outcome/receipt/post-delivery time null,no runtime delivery '
 'engine/endpoints/ledger/service/custody/enforcement.',
 'I313 trace phase split/I315 excluded future event fields exact,own trace authority/rule prior '
 'still required,actual outcome not first-grant input.',
 'I319 source guide exact,own joint decision guide empty/optional,no intake schema/new '
 'gate/lot/RT/entry acceptance phase.',
 'Six actual material/review/body/approval/dispatch/delivery-receipt lists empty,no genuine event '
 'or approval created.',
 'Actual '
 'actor/faculty/evidence/review/option/body/approvedendpointlist/interval/externalinventorynull,ruleavailabletrue '
 'not sufficiency.',
 'IPD09/I291/I319 completion/genuinegrant/envíosfalse,attempts integer0/SD01active,same assistant '
 'not genuine competent independent review or R08.',
 'Five conditional steps retain original review/sufficiency/reason/body/change/dispatch '
 'boundaries,unperformed/resultsnull.',
 'Four original I319 dispositions exact,unperformed/resultsnull,no genuine sufficiency decision '
 'from plan.',
 '31 own controls/21 original decision controls true,no fabricated '
 'actor/body/locator/digest/provenance/reason/option or positive faculty.',
 'Legitimate existing context/reference/custodian/gap may precede DB01/IPD/request '
 'approval,identified issuer/full final proof.',
 'Five context fields not five DB01 genuine groups/full A01,no mandatory guides or approval of '
 'blanks/EA nomination.',
 'Independent exact own actor/source/channel/purpose/data/cost/access authority for external '
 'inquiry/contact/private access,no missing-grant bootstrap.',
 'Required source/binding/currentness/scope/channel constraints/faculty gaps remain notgranted/not '
 'sent,external unknown not global absence/zero.',
 'Uncertain/partial/failed/expired further action needs new exact own decision,not retry '
 'entitlement,count reset,extension or expired-authority reuse.',
 'Original attempt maximum not grant/approved endpoint list/known total ceiling,no hidden free '
 'retry or service/atomicity/durability guarantee.',
 'Full DB01/A01/RT02-RT05/criteria/outputs/genuine R06R08 intact,no EA '
 'nomination/enrollment/adoption/intake/acceptance/RQ02.',
 '17 inherited sections/18 critical boundaries/14 exclusions intact,no backward W02/future '
 'roster/CE10/blanket R01-R02.',
 'Affected A01-A08 invalidation before progress when '
 'note/file/digest/actor/source/body/recipients/channel/endpoint/custodian/scope/epoch/policy/validity '
 'changes,no transfer/rebind.',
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
 'audit execution/genuine decision review.',
 '1495 pins against frozen base blobs,1180 published files preserved,global same37 historical '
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
    assert len(pins)==1495
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i338-source-reconstruction.v1',increment='I338',date='2026-12-03',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I319_IPD09_exact_joint_decision_evidence_documentary_reviewed':True})
def build_review(rec):
    return dict(
        schema='d5.i338-documentary-review.v1', increment='I338', date='2026-12-03',
        timezone='Europe/Madrid', base_commit=BASE, status=STATUS,
        subject=pin(SUBJECT), reconstruction=pin(RECON),
        verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_EXACT_JOINT_DECISION_SEPARATE_DISPATCH_REENTRY_NOT_GENUINE_DECISION_GRANT_OR_ACCEPTANCE',
        findings=[], criteria=rec['criteria'],
        counts=dict(review_criteria=len(CRITERIA), additional_rejections=len(CASES),
                    input_pins=1495, preserved_published_files=1180),
        additional_I338_rejections=mutations(rd(SUBJECT)),
        clarifications=[
            'Eleven exact IPD01-08/10-12 dependencies/current documentary pairs,not genuine material/review/approval.IPD09 not self dependency;no prior grant/satisfied flags/approved endpoint list or actual future outcome for joint decision.',
            'I309 rules-only IPD10-12 table historical.I337 uses now-existing I311-316 dedicated pairs.Only conditional P01 documentary reference description updated,P02-P05 original.No authority or evidence from reference refresh.',
            'Three exact original options unselected,nine cards empty,genuine decision template empty,six actual lists empty,five steps/four dispositions unperformed.Positive decision needs actual preexisting competent own faculty/complete sufficient same-scope bodies/reasons/current validity.Reject/defer genuine own reasons not fabricated from gaps or PASS.',
            'Exact original note/eightfiles2505+839704=842209 raw bytes verified,not genuine content review/authenticity/transport fit/Reader/global cost/capacity/CPU900 proof.',
            'No automatic dispatch from collection/review/decision.Separate explicit genuinely authorized action before dispatch retained,not new acceptance phase.Dispatch instruction/outcome/receipt/time null;IPD11 own trace rule/faculty prior,actual outcome deferred until separately authorized performed future delivery,not first-grant input.',
            'First legitimate context/reference/custodian/gap may precede DB01/IPD/request approval,identified issuer/full final proof.No guide/new gate/lot/RT/acceptance phase.Independent exact own authority still needed for external inquiry/contact/fetch/private access.',
            'Original attempt/denial/change/missing rules,full DB01/A01/R06/R08/exclusions/invalidation/private publication/Readers/CE12 boundaries intact.Same assistant documentary review not actor independence,genuine decision or acceptance.All12 IPD and D5 pending.'
        ],
        method=dict(separate_action_unit_dependency_clause_template_payload_phase_state_and_text_checks=True,
                    historical_audits_imported_or_executed=False, prior_generator_reproduction_claimed=False),
        provenance=dict(same_assistant_chat_as_preparation=True, actor_independent=False,
                        competent_authority_review=False, separate_R08_acceptance=False),
        current_effect=rec['current_effect'],
        limitations=[
            'Documentary review only,no genuine own competent sufficiency/authority/decision/acceptance,grant/contact/dispatch/attempt/event created.',
            'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.',
            'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'
        ],
        work_unit=dict(over400_lines_declared=True, no_PR_requested=True,
                       established_documentary_main_chain=True, rollback_files=sorted(FILES),
                       verification_command='python3 docs/validation/D5-I338-audit.py',
                       expected_result=STATUS,
                       runtime_harness='N/A: documentary stdlib JSON/Git/hash/text/memory mutations and limited publication hygiene only;no product/component boundary.'),
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_decision_authority_grant_dispatch_delivery_or_acceptance=True))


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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1175'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1180 and seal['preserved_published1180']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1495,preserved_published_files=1180,
      publication=publication_check(),findings=[],actual_IPD09_satisfied=False,actual_genuine_joint_decision_created=False,actual_attempt_count=0,actual_genuine_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
