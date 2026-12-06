#!/usr/bin/env python3
"""I344 separate documentary review; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '6b6475f9adb8e24b4a3a792cb22a479b0dcb235f'
PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I315-IPD12-MISSING-BINDINGS-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I316-I315-documentary-review.json'
LATEST = P + 'D5-I342-I341-documentary-review.json'
SUBJECT = P + 'D5-I343-IPD12-MISSING-BINDINGS-EVIDENCE-CANDIDATE.json'
OLD_SEAL = P + 'D5-I343-integrity.json'
PRIOR_FILES = {SUBJECT, OLD_SEAL, P + 'D5-I343-audit.py', P + 'D5-I343-preparation-check.json',
               'docs/design/D5-I343-IPD12-MISSING-BINDINGS-EVIDENCE.md'}
RECON = P + 'D5-I344-I343-source-reconstruction.json'
REVIEW = P + 'D5-I344-I343-documentary-review.json'
AUDIT = P + 'D5-I344-audit.py'
SEAL = P + 'D5-I344-integrity.json'
DOC = 'docs/design/D5-I344-I343-IPD12-GAP-INVENTORY-REENTRY-REVIEW.md'
FILES = {RECON, REVIEW, AUDIT, SEAL, DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD12_GAP_INVENTORY_REENTRY_REVIEW_NO_GENUINE_RECEIPT_SUFFICIENCY_DECISION_GRANT_OR_ADMISSION'
EXTRA_CONTROLS = ['zero_original_material_dependencies_no_prior_DB01_IPD09_IPD12_grant_or_actual_delivery_gate',
 'twelve_original_documentary_rows_not_external_genuine_inventory_count_global_absence_or_new_protocol',
 'current_IPD01_11_pairs_and_historical_own_IPD12_basis_not_genuine_review_approval_or_self_satisfaction',
 'local_IPD05_exact_payload_available_own_content_scope_review_missing_no_payload_reacquisition_or_fit_proof',
 'IPD11_required_predecision_trace_rule_faculty_scope_missing_not_not_yet_due_actual_outcome',
 'missing_required_binding_no_grant_no_send_SD01_not_fabricated_genuine_reject_defer_decision',
 'IPD09_joint_binding_endpoint_approval_not_prior_self_grant_presatisfied_flags_or_approval_of_blanks',
 'empty_gap_review_reentry_guides_optional_for_first_legitimate_lead_no_full_final_proof_issuer_approval_or_new_entry_gate']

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

CONTROL_KEYS = ['exact_twelve_original_IPD_requirements_and_I291_IPD12_unit_preserved',
 'zero_material_preparation_dependencies_no_prior_IPD09_IPD12_or_DB01_grant_for_legitimate_lead',
 'finite_twelve_row_documentary_inventory_not_external_genuine_evidence_count_or_new_protocol',
 'known_local_IPD05_bytes_available_not_missing_payload_or_genuine_review_approval_capacity',
 'IPD11_only_required_predecision_trace_rule_authority_scope_missing_not_not_yet_due_outcome',
 'no_future_outcome_receipt_ID_time_as_first_grant_dependency_or_entry_prelaunch_condition',
 'IPD09_joint_own_decision_can_bind_endpoints_material_no_prior_self_grant_or_presatisfied_flags',
 'any_actually_required_unknown_binding_body_faculty_currentness_scope_constraint_no_grant_no_send_SD01',
 'no_generic_or_conditional_approval_of_unknown_people_channel_scope_calendar',
 'no_fabricated_actor_source_custodian_endpoint_calendar_reason_genuine_review_receipt_or_decision',
 'unknown_not_zero_unavailable_response_global_absence_or_verified_infeasibility',
 'expected_material_and_own_access_scope_rules_not_actual_access_contact_permission',
 'external_route_requires_independent_exact_own_authority_not_missing_grant_no_lookup_contact_fetch_private_access',
 'pending_gap_inventory_not_actual_genuine_reject_defer_decision_or_material_receipt',
 'own_review_of_required_sources_complete_or_positive_decision_deferred_rejected_no_assistant_substitute',
 'changes_preserve_originals_dependencies_assumptions_affected_A01_A08_invalidation_no_transfer_rebind',
 'no_new_gate_lot_RT_protocol_or_entry_acceptance_phase_or_approval_to_report_legitimate_gap',
 'no_automatic_dispatch_after_inventory_review_decision_or_annotation_separate_authorized_action_needed',
 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_Reader_input',
 'no_product_components_crypto_probes_provision_configuration_or_quota_reserve_changes',
 'own_documentary_check_not_genuine_source_review_actor_independence_or_R08_acceptance',
 'no_Reader_global_cost_capacity_CPU_service900_proof_or_free_inputs_work']

REASON_CLAUSES = [['Canonical issuer and complete preexisting own exact contact faculty/chain,currentness and '
  'genuine competent review not supplied',
  'unidentified not proven nonexistent authority'],
 ['Accountable eligible operator and own appointment/faculty mapping not supplied',
  'candidate form/review not genuine assignment or IPD01 approval'],
 ['Canonical recipients/aliases/legitimate context-or-record-custody contact source not supplied',
  'no EA01/R06/R08 appointment prerequisite for legitimate lead'],
 ['Actual finite exact unique endpoint/channel/custodian/use faculty and required constraints not '
  'supplied',
  'no discovery/contact/fetch'],
 ['Exact original note/eight whole-file raw bytes locally available and reconciled',
  'I329/I330 current documentary basis and I301/I302 historical basis',
  'not missing local payload bytes',
  'Genuine own content/scope review and joint incorporation still missing',
  'no transport/Reader/capacity proof'],
 ['Closed action rule exists',
  'genuine source-supported finite endpoint mapping,own competent scope review and joint approval '
  'missing',
  'one attempt rule not grant'],
 ['Genuine own window/scope/currentness/revocation and limits/review not supplied',
  'host date or silence not validity/nonrevocation proof'],
 ['Negative scope exists',
  'genuine own review/incorporation of denials missing',
  'negative clause not acceptance or later-stage faculty'],
 ['Genuine preexisting competent actor/material sufficiency/reasoned exact decision body not '
  'supplied',
  'not a requirement for earlier IPD09 grant or presatisfied flags before joint first decision'],
 ['Change/invalidation/fresh-decision rule exists',
  'own competent scope review/incorporation missing',
  'no actual change/impact/rebind or prior approval invented'],
 ['Predecision own trace/uncertainty rule/faculty/scope review not supplied',
  'actual future delivery outcome/receipt/time not yet due and excluded from predecision missing '
  'evidence',
  'trace requirement not waived'],
 ['Original missing-binding rule exists',
  'genuine own complete predecision sufficiency/gap review/incorporation not supplied',
  'this inventory not IPD12 satisfaction or earlier approval prerequisite for legitimate '
  'lead/joint decision']]

STEP_CLAUSES = [['all twelve original requirements and source-linked documentary bases',
  'known local payload availability and missing genuine authority/review/decision distinctions',
  'Inventory known rows not external genuine body count or global absence',
  'no prior grant needed to prepare/report legitimate lead'],
 ['existing context/reference/custodian/gap is legitimately supplied under own access/provenance '
  'basis',
  'original sources/unknowns/reasons per binding',
  'expected material and affected dependencies/assumptions/changes',
  'no fabricated person/channel/calendar/body or lookup/contact/fetch/private access'],
 ['Genuine own competent review checks all actually required predecision '
  'bodies/bindings/faculty/currentness/scope/channel constraints and reasons',
  'IPD09 may approve exact bindings/endpoints jointly,no earlier self grant',
  'IPD11 trace rule/authority still required',
  'not-yet-due actual outcome excluded from missing inputs'],
 ['If actual required material remains missing,keep not granted/not sent,SD01/no admission',
  'only genuine own actor can reasonedly defer/reject',
  'inventory/assistant PASS not that decision or generic approval of blanks',
  'Reentry information list not new acceptance phase or permission to ask strangers'],
 ['Preserve changes/assumptions/dependencies and originals',
  'invalidating affected A01-A08 before progress',
  'fresh own review/new exact decision',
  'no proof/approval/acceptance transfer or rebind',
  'No automatic dispatch/retry/followup/forward/fetch/response publication',
  'separate authorized action before delivery',
  'actual outcome only after separately authorized performed future delivery']]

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
    assert d['candidate_id'] == 'IPD319-12-MISSING-BINDINGS-EVIDENCE-CANDIDATE-01'
    assert d['action_source'] == pin(PLAN, '/evidence_actions/11')
    assert d['exact_action'] == plan['evidence_actions'][11]
    assert d['original_unit_source'] == pin(ORIGINAL, '/resolution_units/11')
    assert d['exact_original_unit'] == original['resolution_units'][11] == prior['exact_unit']
    assert d['exact_original_unit']['exact_requirement'] == q['authorization_binding_requirements'][11]
    assert d['original_request'] == pin(REQUEST) and d['historical_candidate'] == pin(PRIOR)
    assert d['historical_documentary_review'] == pin(PRIOR_REVIEW)
    assert rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    assert d['latest_review'] == pin(LATEST)
    assert d['material_preparation_dependencies'] == [] and d['material_dependencies'] == []
    assert d['exact_action']['original_material_dependencies'] == []
    assert d['historical_inventory_source'] == pin(PRIOR, '/documentary_gap_inventory')
    rows = d['documentary_gap_inventory']
    assert len(rows) == 12
    assert [row['id'] for row in rows] == ['IPD%02d' % i for i in range(1, 13)]
    for row, (identity, i, candidate, review), clauses, historical in zip(
            rows, BASIS_FILES, REASON_CLAUSES, prior['documentary_gap_inventory']):
        unit = original['resolution_units'][i]
        assert row['id'] == identity == unit['id'] and row['topic'] == unit['topic']
        assert row['exact_unit'] == unit == plan['evidence_actions'][i]['exact_original_unit']
        assert row['exact_requirement'] == q['authorization_binding_requirements'][i]
        assert row['unit_source'] == pin(ORIGINAL, '/resolution_units/' + str(i))
        assert row['requirement_source'] == pin(REQUEST, '/authorization_binding_requirements/' + str(i))
        assert row['action_source'] == pin(PLAN, '/evidence_actions/' + str(i))
        assert row['historical_inventory_row_source'] == pin(PRIOR, '/documentary_gap_inventory/' + str(i))
        assert row['candidate_source'] == pin(P + candidate)
        assert row['documentary_review_source'] == pin(P + review)
        assert rd(P + review)['subject'] == pin(P + candidate)
        c = rd(P + candidate)
        assert c.get('exact_original_unit', c.get('exact_unit')) == unit
        assert row['documentary_basis'] == ('HISTORICAL_OWN_IPD12_CANDIDATE_REVIEW_NOT_SELF_APPROVAL'
            if i == 11 else 'CURRENT_CANDIDATE_AND_DOCUMENTARY_REVIEW_NOT_GENUINE_APPROVAL')
        assert row['basis_is_historical_for_own_IPD12_row'] is (i == 11)
        assert row['not_a_prior_satisfied_flag_or_self_approval_prerequisite'] is True
        added = {'action_source', 'historical_inventory_row_source', 'basis_is_historical_for_own_IPD12_row',
                 'not_a_prior_satisfied_flag_or_self_approval_prerequisite'}
        assert set(row) == set(historical) | added
        for k, v in historical.items():
            if k not in ['candidate_source', 'documentary_review_source', 'documentary_basis', 'documentary_missing_reason']:
                assert row[k] == v
        if i != 4:
            assert row['documentary_missing_reason'] == historical['documentary_missing_reason']
        assert all(clause in row['documentary_missing_reason'] for clause in clauses)
        expected = ('Already fixed I289 note2505 UTF8/LF bytes/digest and eight whole files839704 raw bytes by ID/path/bytes/SHA256;I287 record/guide plus six sources.'
                    if i == 4 else unit['required_genuine_or_existing_material'])
        assert row['expected_existing_material'] == expected
        assert row['own_access_and_source_scope_rule'] == plan['access_controls'] == original['access_controls']
        assert row['affected_material_dependencies'] == unit['material_preparation_dependencies']
        assert row['local_exact_payload_bytes_available_only'] is (i == 4)
        assert row['not_yet_due_actual_outcome_excluded_from_predecision_gap'] is (i == 10)
        assert row['actual_genuine_material_received'] is None
        assert row['actual_own_sufficiency_or_gap_review'] is None
        assert row['actual_genuine_reasoned_decision'] is None and row['binding_satisfied'] is False
    assert d['exact_phase_split'] == original['conditional_outcome_split'] == prior['exact_phase_split']
    assert d['excluded_future_event_fields'] == dict(
        actual_future_delivery_outcome=None, actual_future_receipt=None,
        actual_future_delivery_ID_or_time=None, actual_future_context_return=None,
        not_yet_due_event_missing_is_not_predecision_gap=True, required_own_trace_rule_and_authority_not_waived=True)
    assert d['original_action_limits'] == q['proposed_action_limits'] == prior['original_action_limits']
    assert d['original_future_decision'] == q['future_decision'] == prior['original_future_decision']
    assert d['binding_namespace'] == q['binding_namespace'] == prior['binding_namespace']
    assert d['own_gap_review_template'] == dict(
        actual_source_provider_custodian_or_competent_decision_actor_identity_eligibility_and_own_faculty=None,
        complete_sources_reviewed=[],
        actual_required_predecision_binding_sufficiency_gaps_reasons_dependencies_assumptions_changes_and_reentry_scope=None,
        actual_reasoned_review_decision_body_locator_bytes_digest_provenance=None,
        actual_genuine_review_or_decision_created=False)
    assert d['legitimate_reentry_information_template'] == dict(
        actual_legitimately_supplied_context_reference_custodian_or_exact_gap=None,
        actual_existing_source_body_pointer_and_provenance=None, actual_own_reading_supply_custody_basis=None,
        actual_scope_currentness_or_known_missing_details=None, actual_affected_dependency_assumption_or_change=None,
        actual_material_received=False, actual_verified_or_accepted=False)
    assert d['source_record_guide'] == plan['source_record_guide']
    assert d['gap_review_guide'] == dict(
        actual_required_binding_sources_scope_and_reasoned_gap_reconciliation=None,
        actual_expected_existing_material_own_access_provenance_dependencies_assumptions_changes=None,
        actual_genuine_competent_review_actor_faculty_and_reasoned_decision_body_provenance=None,
        actual_legitimate_reentry_information_distinct_from_future_not_yet_due_event=None,
        actual_genuine_receipt_sufficiency_or_gap_review_created=False,
        optional_not_required_to_supply_first_legitimate_lead=True)
    assert d['actual_records'] == dict(genuine_material_receipts=[], competent_sufficiency_or_gap_reviews=[],
        reasoned_authority_decisions=[], legitimate_context_or_gap_returns=[],
        actual_changes_or_reentry_dispositions=[], dispatches_outcomes_or_receipts=[])
    assert d['actual_state'] == dict(
        original_missing_rule_and_documentary_bases_locally_available=True,
        actual_source_provider_custodian_or_actor_faculty=None, actual_complete_genuine_material_inventory=None,
        actual_own_sufficiency_or_gap_review=None, actual_genuine_reject_defer_or_positive_decision=None,
        actual_external_genuine_body_count=None, actual_IPD12_satisfied=False,
        actual_I291_unit_performed_or_completed=False, actual_IPD09_grant=False, actual_material_received=False,
        actual_attempt_count=0, request_sent=False, handoff_sent=False, SD01_active=True,
        actual_IPD12_completed=False, actual_I319_genuine_action_performed=False)
    assert type(d['actual_state']['actual_attempt_count']) is int
    steps = d['conditional_future_steps']
    assert steps == prior['conditional_future_steps'] and len(steps) == 5
    for i, (row, clauses) in enumerate(zip(steps, STEP_CLAUSES), 1):
        assert row['id'] == 'P%02d' % i and row['performed'] is False and row['actual_result'] is None
        assert all(clause in row['conditional_action'] for clause in clauses)
    assert d['conditional_dispositions'] == plan['conditional_dispositions']
    assert len(d['conditional_dispositions']) == 4
    assert all(row['performed'] is False and row['actual_result'] is None for row in d['conditional_dispositions'])
    assert set(d['preserved_gap_controls']) == set(CONTROL_KEYS)
    assert all(d['preserved_gap_controls'][k] is True for k in CONTROL_KEYS)
    assert d['first_genuine_input'] == plan['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == plan['access_controls'] == original['access_controls']
    assert d['preserved_requirements'] == plan['preserved_requirements']
    assert len(d['preserved_requirements']) == 17
    assert len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert d['inherited_plan_state'] == plan['actual_state']
    expected_controls = set(plan['scope_controls']) | set(EXTRA_CONTROLS)
    assert set(d['scope_controls']) == expected_controls and all(d['scope_controls'][k] is True for k in expected_controls)
    assert d['current_effect'] == {**rd(LATEST)['current_effect'], 'I319_IPD12_missing_bindings_evidence_documentary_prepared':True}
    assert d['producer'] == dict(same_assistant_documentary_preparation_only=True,
        actor_independent=False, competent_authority_review=False, separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_receipt_sufficiency_review_decision_grant_dispatch_or_acceptance'] is True
    text = (ROOT / 'docs/design/D5-I343-IPD12-MISSING-BINDINGS-EVIDENCE.md').read_text()
    for phrase in [
        'Cero dependencias materiales originales de preparación',
        'IPD12 cita I315/I316 como antecedente propio, sin hash circular de I343 o autoaprobación',
        'Once pares IPD01–11 actualizados y un par histórico propio IPD12',
        'Inventario/conteo externo genuino sigue desconocido/null',
        'no faltan ni hay que adquirirlos de nuevo', 'IPD12 no los convierte en faltantes previos',
        'Inventario/PASS/no grant documental no es ese rechazo/defer humano o aprobación de blancos',
        'sin emisor identificado o prueba final completa',
        'Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01',
        'Lista de información para reentrada no es permiso para preguntar a terceros',
        'No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text, phrase
    pointers(d)
    return dict(original_IPD12_actions=1, material_dependencies=0, documentary_inventory_rows=12,
        refreshed_IPD01_IPD11_documentary_pairs=11, historical_own_IPD12_pair=1,
        empty_original_templates=2, empty_actual_lists=6, unperformed_future_steps=5,
        unperformed_dispositions=4, scope_controls=31, preserved_gap_controls=22, external_genuine_body_count=None,
        actual_genuine_receipt_sufficiency_or_gap_review_created=False, actual_IPD12_satisfied=False,
        actual_IPD09_grant=False, actual_material_received=False, actual_attempt_count=0,
        actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in CONTROL_KEYS:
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

for i in range(12):
    CASES.append(('gap_%d_wrong_action_source' % i,
                  ('documentary_gap_inventory', i, 'action_source', 'json_pointer'), '/evidence_actions/12'))
    CASES.append(('gap_%d_expected_material_removed' % i,
                  ('documentary_gap_inventory', i, 'expected_existing_material'), 'INVENTED'))
for i in range(5):
    CASES.append(('step_%d_boundary_removed' % i, ('conditional_future_steps', i, 'conditional_action'), 'INVENTED'))
CASES.extend([
    ('own_IPD12_as_current_self_approval', ('documentary_gap_inventory', 11, 'basis_is_historical_for_own_IPD12_row'), False),
    ('gap_review_body_invented', ('gap_review_guide', 'actual_genuine_competent_review_actor_faculty_and_reasoned_decision_body_provenance'), {}),
    ('review_sources_invented', ('own_gap_review_template', 'complete_sources_reviewed'), [{}])
])

CRITERIA = ['Exact I319 IPD12 action,I291 unit and original I289 missing-binding requirement/source pointers '
 'match and remain pending.',
 'Zero original material preparation dependencies,no prior DB01/IPD09/IPD12 approval,identified '
 'issuer,full genuine proof or actual delivery for preparation/legitimate lead.',
 'I315/I316 historical candidate/review and I342 continuity pinned,no supersession or authority '
 'transfer.',
 'Exactly twelve original ordered IPD01-IPD12 documentary rows,not external genuine inventory/body '
 'count or new protocol/acceptance phase.',
 'Every row exact I291 unit/I289 requirement/I319 action/historical I315 row pointers and own '
 'access/dependency/invalidation rules retained.',
 'Eleven refreshed IPD01-IPD11 pairs coherent with original units;own IPD12 historical I315/I316 '
 'pair not cyclic I343 hash or self approval.',
 'Every candidate/review pair documentary only,material/review/decisionnull/bindingfalse,no '
 'presatisfied flag/self approval prerequisite.',
 'Only references/added source metadata and IPD05 current I329/I330 historical I301/I302 '
 'explanation updated,other row fields/reasons preserved.',
 'IPD01 missing canonical issuer/preexisting complete own exact faculty/currentness/genuine '
 'review,unidentified not nonexistent authority.',
 'IPD02 missing accountable eligible operator/own appointment-faculty mapping,form/review not '
 'genuine assignment/IPD01 approval.',
 'IPD03 missing canonical recipients/contact legitimacy,not EA nomination/full final role approval '
 'for legitimate first lead.',
 'IPD04 missing finite endpoints/channel/custodian/use faculty/constraints,no '
 'discovery/contact/fetch to obtain them.',
 'IPD05 raw exact local payload available,not missing bytes/reacquisition;genuine own '
 'content/scope review/joint incorporation missing,no fit/Reader/capacity proof.',
 'IPD06 closed action rule exists,genuine source-supported finite mapping/own review/joint '
 'approval missing,one-attempt maximum not grant.',
 'IPD07 genuine window/scope/currentness/revocation/limits review missing,host date/silence not '
 'validity/nonrevocation.',
 'IPD08 negative scope exists,genuine review/incorporation missing,negative clause not acceptance '
 'or later-stage faculty.',
 'IPD09 actor/faculty/sufficiency/reasoned exact body missing,joint bindings/endpoints allowed,no '
 'prior self grant/satisfied flags or generic approval of blanks.',
 'IPD10 change/invalidation/newdecision rule exists,own review/incorporation missing,no actual '
 'change/impact/rebind or approval invented.',
 'IPD11 required predecision trace-rule/faculty/scope review missing,not-yet-due actual outcome '
 'excluded from predecision missing evidence,rule not waived.',
 'IPD12 genuine own complete predecision sufficiency/gap review/incorporation missing,inventory '
 'not satisfaction/earlier approval prerequisite.',
 'Expected existing material and own source/access scope per row not actual receipt or '
 'contact/access permission.',
 'Exact I315/I291 phase split and excluded outcome/receipt/ID-time/context returnnull,no future '
 'event as first-grant input/new entry/prelaunch gate.',
 'Missing actually required binding/body/faculty/currentness/scope/channel constraint keeps no '
 'grant/no send/SD01/no admission,no conditional unknown-person/channel/calendar approval.',
 'Own competent genuine actor supplies sufficiency/reject/defer reasons/body;pending '
 'inventory/PASS/no-grant not actual genuine decision or receipt.',
 'Own gap-review template actor/faculty/reasons/bodynull,sourcesempty/decisioncreatedfalse.',
 'Legitimate reentry form context/reference/custodian/gap/source/access/scope/dependency '
 'fieldsnull,received/verifiedacceptedfalse.',
 'I319 source guide exact,own gap guide empty/optional,no intake schema/new gate/lot/RT/entry '
 'acceptance phase.',
 'Six actual receipt/review/decision/context/change-disposition/dispatch-outcome lists empty,no '
 'genuine event or approval created.',
 'Actual '
 'provider/custodian/faculty/genuineinventory/review/decision/externalbodycountnull,available '
 'documentary rule not genuine sufficiency.',
 'IPD12/I291/I319 completion/IPD09grant/materialreceived/envíosfalse,attempts '
 'integer0/SD01active,same assistant not genuine competent independent review or R08.',
 'External unknown notzero/global absence/unavailable response/verified infeasibility,no invented '
 'actor/source/custodian/endpoint/calendar/reason/receipt.',
 'Five original future steps exact clauses retained,unperformed/resultsnull,not new lots/phases.',
 'Four original I319 dispositions exact,unperformed/resultsnull,no genuine sufficiency decision '
 'from plan.',
 '31 own controls/22 original gap controls true,no active enforcement/ledger/runtime authority '
 'created.',
 'Legitimate existing context/reference/custodian/gap may precede DB01/IPD/request '
 'approval,identified issuer/full final proof.',
 'Five context fields not five DB01 genuine groups/full A01,no mandatory guides or approval of '
 'blanks/EA nomination.',
 'Independent exact own actor/source/channel/purpose/data/cost/access authority for external '
 'inquiry/contact/private access,no missing-grant bootstrap or permission from reentry list.',
 'Separate explicitly authorized positive action before dispatch,not automatic from '
 'inventory/review/decision/annotation.',
 'Original attempt maximum not grant/list/known total,no hidden free '
 'retry/followup/forward/extra/fetch or service/atomicity guarantee.',
 'Uncertain/partial/failed/expired further action needs new exact own decision,not '
 'retry/reset/nondelivery presumption/extension/expired-authority reuse.',
 'Full DB01/A01/RT02-RT05/criteria/outputs/genuine R06R08 intact,no EA '
 'nomination/enrollment/adoption/intake/acceptance/RQ02.',
 '17 inherited sections/18 critical boundaries/14 exclusions intact,no backward W02/future '
 'roster/CE10/blanket R01-R02.',
 'Affected A01-A08 invalidation before progress when source/actor/body/scope/epoch/policy/validity '
 'changes,originals/unknowns/dependencies preserved,no transfer/rebind.',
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
 'audit execution/genuine sufficiency review or receipt.',
 '1525 pins against frozen base blobs,1210 published files preserved,global same37 historical '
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
    assert len(pins)==1525
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i344-source-reconstruction.v1',increment='I344',date='2026-12-06',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I319_IPD12_missing_bindings_evidence_documentary_reviewed':True})
def build_review(rec):
    return dict(
        schema='d5.i344-documentary-review.v1', increment='I344', date='2026-12-06',
        timezone='Europe/Madrid', base_commit=BASE, status=STATUS,
        subject=pin(SUBJECT), reconstruction=pin(RECON),
        verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_MISSING_BINDING_INVENTORY_REENTRY_NOT_GENUINE_RECEIPT_SUFFICIENCY_DECISION_GRANT_OR_ACCEPTANCE',
        findings=[], criteria=rec['criteria'],
        counts=dict(review_criteria=len(CRITERIA), additional_rejections=len(CASES),
                    input_pins=1525, preserved_published_files=1210),
        additional_I344_rejections=mutations(rd(SUBJECT)),
        clarifications=[
            'Zero material dependencies for preparation.Twelve exact original documentary rows with reasons/expected material/own access/dependencies/assumptions/changes,not external genuine body count or global absence.',
            'Eleven refreshed IPD01-11 documentary pairs and historical own IPD12 I315/I316 pair coherent with original units.No cyclic I343 self hash/self approval or prior satisfied flags.All rows material/review/decisionnull/bindingfalse.',
            'Known local IPD05 payload bytes available,not missing/reacquired or genuine content/scope review/fit proof.IPD11 only actual required predecision rule/faculty/scope missing,not not-yet-due actual outcome/receipt/timeID/context return,no trace waiver.',
            'Actually required unknown source/binding/faculty/currentness/scope/channel constraints retain no grant/no send/SD01.No pending inventory/PASS as genuine reject/defer/positive decision or receipt.Only genuine competent own actor reasons sufficiency/decision,IPD09 may bind endpoints/material jointly without prior self grant.',
            'Two original forms/source guide/optional gap guide empty,six actual lists empty,five steps/four dispositions unperformed.External genuine inventory/countnull,notzero/unavailable response/infeasibility.',
            'First legitimate context/reference/custodian/gap may precede DB01/IPD/request approval,identified issuer/full final proof.No guide/new gate/lot/RT/acceptance phase.Independent exact own authority still needed for external inquiry/contact/fetch/private access,no permission from reentry list.',
            'Original attempt/denial/change/separate dispatch and full DB01/A01/R06/R08/exclusions/invalidation/private publication/Readers/CE12 boundaries intact.Same assistant documentary review not actor independence,genuine sufficiency/decision or acceptance.All12 IPD and D5 pending.'
        ],
        method=dict(separate_action_unit_row_source_reason_template_phase_state_and_text_checks=True,
                    historical_audits_imported_or_executed=False, prior_generator_reproduction_claimed=False),
        provenance=dict(same_assistant_chat_as_preparation=True, actor_independent=False,
                        competent_authority_review=False, separate_R08_acceptance=False),
        current_effect=rec['current_effect'],
        limitations=[
            'Documentary review only,no genuine receipt/own competent sufficiency-gap review/decision/acceptance,grant/contact/dispatch/attempt/event created.',
            'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.',
            'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'
        ],
        work_unit=dict(over400_lines_declared=True, no_PR_requested=True,
                       established_documentary_main_chain=True, rollback_files=sorted(FILES),
                       verification_command='python3 docs/validation/D5-I344-audit.py',
                       expected_result=STATUS,
                       runtime_harness='N/A: documentary stdlib JSON/Git/hash/text/memory mutations and limited publication hygiene only;no product/component boundary.'),
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_receipt_sufficiency_review_decision_grant_dispatch_or_acceptance=True))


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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1205'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1210 and seal['preserved_published1210']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1525,preserved_published_files=1210,
      publication=publication_check(),findings=[],actual_IPD12_satisfied=False,actual_material_received=False,external_genuine_body_count=None,actual_attempt_count=0,actual_IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
