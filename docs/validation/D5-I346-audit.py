#!/usr/bin/env python3
"""I346 separate documentary handoff review; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '206499ccd8dd1873fcde5146ef126aded78ff655'
PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
PLAN_REVIEW = P + 'D5-I320-I319-documentary-review.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I317-IPD01-IPD12-CONSOLIDATED-HANDOFF-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I318-I317-documentary-review.json'
INVENTORY = P + 'D5-I343-IPD12-MISSING-BINDINGS-EVIDENCE-CANDIDATE.json'
LATEST = P + 'D5-I344-I343-documentary-review.json'
SUBJECT = P + 'D5-I345-IPD01-IPD12-CONSOLIDATED-EVIDENCE-HANDOFF-CANDIDATE.json'
OLD_SEAL = P + 'D5-I345-integrity.json'
PRIOR_FILES = {SUBJECT, OLD_SEAL, P + 'D5-I345-audit.py', P + 'D5-I345-preparation-check.json',
               'docs/design/D5-I345-IPD01-IPD12-CONSOLIDATED-EVIDENCE-HANDOFF.md'}
RECON = P + 'D5-I346-I345-source-reconstruction.json'
REVIEW = P + 'D5-I346-I345-documentary-review.json'
AUDIT = P + 'D5-I346-audit.py'
SEAL = P + 'D5-I346-integrity.json'
DOC = 'docs/design/D5-I346-I345-IPD-HANDOFF-REENTRY-REVIEW.md'
FILES = {RECON, REVIEW, AUDIT, SEAL, DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_I319_IPD_HANDOFF_REENTRY_REVIEW_NO_GENUINE_RECEIPT_GRANT_DISPATCH_OR_ADMISSION'
EXTRA_CONTROLS = ['twelve_current_candidate_review_pairs_and_exact_I343_rows_not_genuine_evidence_or_approval',
 'IPD12_current_I343_I344_card_preserves_historical_own_row_basis_no_cyclic_self_approval',
 'local_handoff_note_not_I289_message_attachment_new_payload_or_delivery_authority',
 'original_I319_material_order_not_satisfied_flags_prior_grant_or_new_entry_gates',
 'IPD05_bytes_available_IPD09_joint_approval_IPD11_deferred_event_IPD12_no_self_approval_intact',
 'handoff_delivery_actors_faculty_channel_validity_decision_null_not_authorized_not_sent_zero_attempts',
 'no_new_acquisition_plan_protocol_dispatch_or_approval_chain_to_report_legitimate_lead',
 'optional_source_handoff_guides_not_full_proof_or_issuer_approval_prerequisite_for_reentry']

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
  'D5-I343-IPD12-MISSING-BINDINGS-EVIDENCE-CANDIDATE.json',
  'D5-I344-I343-documentary-review.json')]

CONTROL_KEYS = ['local_index_not_delivery_route_or_revision_of_I289_payload',
 'all12_pending_not_complete_genuine_inventory_or_sufficiency_review',
 'no_new_gate_lot_RT_protocol_or_entry_acceptance_phase',
 'legitimate_existing_lead_or_gap_before_DB01_IPD_or_request_approval',
 'external_inquiry_needs_independent_exact_own_authority_not_missing_grant',
 'expected_material_and_access_rules_not_received_sources_or_permissions',
 'IPD05_local_bytes_available_not_missing_payload_or_genuine_approval_capacity',
 'IPD09_joint_binding_endpoint_decision_no_prior_self_grant_or_satisfied_flags',
 'IPD11_own_trace_rule_faculty_scope_required_predecision',
 'not_yet_due_outcome_receipt_ID_time_not_predecision_gap_or_dependency',
 'IPD12_inventory_not_self_approval_or_genuine_reasoned_reject_defer',
 'any_actually_required_missing_binding_source_faculty_scope_currentness_keeps_SD01',
 'unknown_not_external_zero_unavailable_response_global_absence_or_infeasibility',
 'no_auto_dispatch_after_collection_review_decision_or_annotation_separate_authorized_action',
 'original_single_attempt_denials_change_uncertainty_no_free_retry_preserved',
 'changed_sources_scope_actor_epoch_policy_validity_invalidate_affected_A01_A08_no_transfer',
 'private_future_material_own_custody_content_publication_faculty_no_auto_commit',
 'full_A01_RT02_RT05_genuine_R06_R08_not_satisfied_by_IPD_or_contact_permission',
 'all14_exclusions_no_backward_W02_roster_CE10_or_blanket_R01_R02',
 'both_Readers_costs_caps_guards_outputs_quotas_reserves_unchanged_no_capacity_CPU900_proof',
 'CE12_private_deferred_no_final_events_as_new_prelaunch_or_claim_self_condition',
 'same_assistant_checks_publication_not_genuine_authority_independence_or_acceptance',
 'no_product_component_execution_crypto_probes_config_or_quota_reserve_change']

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
    plan, original, q, prior, inventory = rd(PLAN), rd(ORIGINAL), rd(REQUEST), rd(PRIOR), rd(INVENTORY)
    assert d['candidate_id'] == 'IPD319-CONSOLIDATED-EVIDENCE-HANDOFF-CANDIDATE-01'
    assert d['plan_source'] == pin(PLAN) and d['plan_documentary_review'] == pin(PLAN_REVIEW)
    assert rd(PLAN_REVIEW)['subject'] == pin(PLAN)
    assert d['original_plan_source'] == pin(ORIGINAL) and d['original_request_source'] == pin(REQUEST)
    assert d['historical_handoff'] == pin(PRIOR) and d['historical_handoff_review'] == pin(PRIOR_REVIEW)
    assert rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    assert d['inventory_source'] == pin(INVENTORY) and d['latest_review'] == pin(LATEST)
    assert rd(LATEST)['subject'] == pin(INVENTORY)
    assert len(d['binding_cards']) == 12
    assert [card['id'] for card in d['binding_cards']] == ['IPD%02d' % i for i in range(1, 13)]
    for card, (identity, i, candidate, review) in zip(d['binding_cards'], BASIS_FILES):
        row = inventory['documentary_gap_inventory'][i]
        assert card == dict(id=identity, topic=row['topic'],
            action_source=pin(PLAN, '/evidence_actions/' + str(i)), exact_action=plan['evidence_actions'][i],
            inventory_source=pin(INVENTORY, '/documentary_gap_inventory/' + str(i)), exact_inventory_row=row,
            candidate_source=pin(P + candidate), documentary_review_source=pin(P + review),
            current_pair_differs_from_inventory_historical_own_basis=i == 11,
            documentary_basis_not_genuine_evidence_approval_or_authority=True,
            actual_genuine_receipts=[], actual_own_review=None, actual_reasoned_decision=None, binding_satisfied=False)
        assert row['exact_unit'] == original['resolution_units'][i] == card['exact_action']['exact_original_unit']
        assert row['exact_requirement'] == q['authorization_binding_requirements'][i]
        assert rd(P + review)['subject'] == pin(P + candidate)
        c = rd(P + candidate)
        assert c.get('exact_original_unit', c.get('exact_unit')) == row['exact_unit']
        if i == 11:
            assert card['candidate_source'] == pin(INVENTORY) and card['documentary_review_source'] == pin(LATEST)
            assert row['basis_is_historical_for_own_IPD12_row'] is True
            assert row['candidate_source'] == pin(P + 'D5-I315-IPD12-MISSING-BINDINGS-CANDIDATE.json')
            assert row['documentary_review_source'] == pin(P + 'D5-I316-I315-documentary-review.json')
        else:
            assert card['candidate_source'] == row['candidate_source']
            assert card['documentary_review_source'] == row['documentary_review_source']
        assert row['actual_genuine_material_received'] is None
        assert row['actual_own_sufficiency_or_gap_review'] is None
        assert row['actual_genuine_reasoned_decision'] is None and row['binding_satisfied'] is False
    note = d['handoff_note'];raw = note['text'].encode('utf-8')
    assert set(note) == {'text', 'encoding', 'line_endings', 'normalization', 'bytes', 'sha256',
                         'local_review_only', 'not_I289_message_or_attachment', 'actual_sent'}
    assert note['encoding'] == 'UTF-8' and note['line_endings'] == 'LF' and note['normalization'] == 'NONE'
    assert note['text'].endswith('\n') and '\r' not in note['text']
    assert len(raw) == note['bytes'] == 1123
    assert hashlib.sha256(raw).hexdigest() == note['sha256'] == 'bc74b0d84118d1d4da1057a794f76b3a01158363e8e67f8d2499ab4e692494e2'
    assert note['local_review_only'] is True and note['not_I289_message_or_attachment'] is True
    assert note['actual_sent'] is False
    for clause in ['Para revisión local', 'handoff consolidado IPD01–IPD12 de I319',
        'los doce bindings siguen pendientes', 'sin evidencia genuina recibida, review competente, decisión o permiso',
        'puede preceder DB01/IPD/solicitud aprobados, sin emisor identificado o prueba final completa',
        'IPD05 conserva bytes locales disponibles, no review genuina o cabida probada',
        'IPD09 puede decidir bindings/endpoints conjuntamente sin grant propio anterior o flags satisfechos',
        'IPD11 exige regla/facultad/scope previos, no outcome/recibo/ID-tiempo futuro aún no debido',
        'IPD12 no se autoaprueba', 'no concedido/no enviado, SD01 y no admisión',
        'Sin contacto/consulta externa/fetch/acceso privado, nueva aceptación de entrada o dispatch automático',
        'no modifica el mensaje ni añade adjuntos al payload I289', 'no autoriza entrega o publicación de respuestas']:
        assert clause in note['text'], clause
    assert d['proposed_material_order'] == plan['proposed_material_order'] == original['proposed_material_order'] == prior['proposed_material_order']
    assert d['order_semantics'] == plan['order_semantics'] == original['order_semantics'] == prior['order_semantics']
    assert d['first_genuine_input'] == plan['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == plan['access_controls'] == original['access_controls']
    assert d['preserved_requirements'] == plan['preserved_requirements']
    assert len(d['preserved_requirements']) == 17
    assert len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert d['original_payload_sources'] == plan['original_payload_sources']
    assert d['original_payload_sources']['message'] == pin(REQUEST, '/exact_proposed_message')
    assert d['original_payload_sources']['attachments'] == pin(REQUEST, '/exact_proposed_attachments')
    assert d['original_payload_sources']['total_raw_bytes'] == 842209
    assert d['original_payload_sources']['new_handoff_automatically_attached'] is False
    assert d['source_record_guide'] == plan['source_record_guide']
    assert d['optional_handoff_record_guide'] == dict(
        actual_legitimate_context_reference_custodian_or_exact_gap=None,
        actual_existing_source_provenance_and_own_read_supply_custody_basis=None,
        actual_affected_bindings_dependencies_assumptions_changes_and_unknowns=None,
        actual_genuine_review_actor_faculty_reasons_and_body_provenance=None,
        actual_genuine_record_created=False, optional_not_required_to_supply_first_legitimate_lead=True)
    assert d['conditional_dispositions'] == plan['conditional_dispositions']
    assert len(d['conditional_dispositions']) == 4
    assert all(row['performed'] is False and row['actual_result'] is None for row in d['conditional_dispositions'])
    assert d['actual_state'] == plan['actual_state']
    assert type(d['actual_state']['genuine_bindings_satisfied']) is int and d['actual_state']['genuine_bindings_satisfied'] == 0
    assert type(d['actual_state']['actual_attempts']) is int and d['actual_state']['actual_attempts'] == 0
    assert d['actual_state']['genuine_sources_received'] == [] and d['actual_state']['genuine_own_reviews'] == []
    assert d['actual_state']['genuine_decisions'] == [] and d['actual_state']['actual_dispatches_or_receipts'] == []
    assert d['actual_state']['external_genuine_body_inventory'] is None
    assert d['handoff_delivery'] == prior['handoff_delivery'] == dict(
        actual_sender=None, actual_operator=None, actual_recipients=None, actual_channel_or_endpoints=None,
        actual_custodian=None, actual_own_authority=None, actual_validity=None, actual_decision=None,
        actual_dispatch_or_receipt=None, authorized=False, sent=False, attempts=0)
    assert type(d['handoff_delivery']['attempts']) is int
    assert d['reentry_disposition'] == prior['reentry_disposition'] == dict(
        actual_legitimate_input=None, actual_source_provenance_or_own_access_basis=None,
        actual_material_received=False, actual_verified_or_accepted=False,
        actual_external_genuine_body_inventory=None, actual_competent_sufficiency_or_gap_review=None,
        actual_reasoned_decision=None, new_entry_gate_created=False)
    assert set(d['preserved_handoff_controls']) == set(CONTROL_KEYS)
    assert all(d['preserved_handoff_controls'][k] is True for k in CONTROL_KEYS)
    expected_controls = set(plan['scope_controls']) | set(EXTRA_CONTROLS)
    assert set(d['scope_controls']) == expected_controls and all(d['scope_controls'][k] is True for k in expected_controls)
    assert d['current_effect'] == {**rd(LATEST)['current_effect'], 'I319_IPD01_IPD12_consolidated_evidence_handoff_documentary_prepared':True}
    assert d['producer'] == dict(same_assistant_documentary_preparation_only=True,
        actor_independent=False, competent_authority_review=False, separate_R08_acceptance=False)
    assert d['publication']['publication_not_delivery_permission_genuine_evidence_review_decision_or_acceptance'] is True
    text = (ROOT / 'docs/design/D5-I345-IPD01-IPD12-CONSOLIDATED-EVIDENCE-HANDOFF.md').read_text()
    assert '> ' + note['text'].rstrip('\n') in text
    for phrase in ['los doce bindings siguen pendientes', 'Preparar/publicar este índice no lo entrega a terceros',
        'Doce pares no son doce aprobaciones o cuerpos genuinos externos',
        'Son niveles documentales distintos', 'no flags satisfechos, grants previos o nuevos gates',
        'sin emisor identificado o prueba final completa',
        'Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01',
        'Lista de información para reentrada no es permiso para preguntar a terceros',
        'No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text, phrase
    pointers(d)
    return dict(binding_cards=12, current_documentary_pairs=12, genuine_bindings_satisfied=0,
        preserved_handoff_controls=23, scope_controls=31, handoff_note_bytes=1123,
        original_payload_raw_bytes=842209, actual_material_received=False, external_genuine_body_inventory=None,
        actual_handoff_authorized=False, actual_handoff_sent=False, actual_attempts=0,
        actual_grant=False, actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in CONTROL_KEYS:
    CASES.append((k, ('preserved_handoff_controls', k), False))
for i in range(12):
    for k, v in [('actual_genuine_receipts', [{}]), ('actual_own_review', {}), ('actual_reasoned_decision', {}),
                 ('binding_satisfied', True), ('candidate_source', None), ('documentary_review_source', None)]:
        CASES.append(('card_%d_%s' % (i, k), ('binding_cards', i, k), v))
for k, v in rd(PRIOR)['handoff_delivery'].items():
    CASES.append(('delivery_' + k, ('handoff_delivery', k), 1 if type(v) is int else not v if type(v) is bool else 'INVENTED'))
for k, v in rd(PRIOR)['reentry_disposition'].items():
    CASES.append(('reentry_' + k, ('reentry_disposition', k), not v if type(v) is bool else 'INVENTED'))
for k, v in rd(PLAN)['actual_state'].items():
    CASES.append(('state_' + k, ('actual_state', k), 1 if type(v) is int else not v if type(v) is bool else [{}] if v == [] else 'INVENTED'))
CASES.extend([
    ('cards_removed', ('binding_cards',), []),
    ('note_changed', ('handoff_note', 'text'), 'INVENTED'),
    ('note_sent', ('handoff_note', 'actual_sent'), True),
    ('note_as_payload', ('handoff_note', 'not_I289_message_or_attachment'), False),
    ('handoff_attached', ('original_payload_sources', 'new_handoff_automatically_attached'), True),
    ('wrong_material_order', ('proposed_material_order',), [['IPD09']]),
    ('order_as_approvals', ('order_semantics', 'material_or_rule_evidence_preparation_not_satisfied_flags'), False),
    ('guide_mandatory', ('optional_handoff_record_guide', 'optional_not_required_to_supply_first_legitimate_lead'), False),
    ('genuine_record_created', ('optional_handoff_record_guide', 'actual_genuine_record_created'), True),
    ('lead_needs_grant', ('first_genuine_input', 'no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'), False),
    ('inquiry_granted', ('access_controls', 'no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'), False),
    ('future_event_required', ('preserved_requirements', 'excluded_future_event_fields', 'not_yet_due_event_missing_is_not_predecision_gap'), False),
    ('D5_closed', ('current_effect', 'D5_closed'), True),
    ('quota_changed', ('current_effect', 'quotas_changed'), True),
    ('assistant_as_authority', ('producer', 'competent_authority_review'), True)
])
for i in range(4):
    CASES.append(('disposition_%d_performed' % i, ('conditional_dispositions', i, 'performed'), True))

for i in range(12):
    CASES.append(('card_%d_wrong_action_source' % i,
                  ('binding_cards', i, 'action_source', 'json_pointer'), '/evidence_actions/12'))
    CASES.append(('card_%d_wrong_inventory_source' % i,
                  ('binding_cards', i, 'inventory_source', 'json_pointer'), '/documentary_gap_inventory/12'))
CASES.extend([
    ('own_IPD12_basis_flattened', ('binding_cards', 11, 'current_pair_differs_from_inventory_historical_own_basis'), False),
    ('new_entry_gate', ('reentry_disposition', 'new_entry_gate_created'), True),
    ('external_zero_inferred', ('actual_state', 'external_genuine_body_inventory'), 0),
    ('handoff_role_assigned', ('actual_state', 'coordinator'), 'INVENTED'),
    ('payload_original_replaced', ('original_payload_sources', 'original_payload_unchanged'), False),
    ('handoff_as_reader_capacity', ('original_payload_sources', 'total_raw_bytes'), 1123)
])

CRITERIA = ['Exact I319 plan/I320 review,I291 original plan/I289 request,I343 inventory/I344 review and '
 'I317/I318 historical handoff pinned.',
 'Twelve ordered IPD01-IPD12 cards exact I319 actions/I343 rows/I291 units/I289 requirements and '
 'actual current candidate-review pairs coherent.',
 'All twelve current pairs documentary only,not genuine evidence/competent review/material '
 'sufficiency/authority approval or acceptance.',
 'IPD12 card I343/I344 differs deliberately from exact inventory row historical I315/I316 own '
 'basis,no overwrite/cyclic I345 self hash/self approval.',
 'Twelve actual genuine receipt lists empty,card own reviews/decisionsnull/bindingsfalse,nested '
 'row material/review/decisionnull/bindingfalse.',
 'Twelve cards not external genuine body count or evidence inventory,unknown notzero/global '
 'absence/unavailable response/infeasibility.',
 'Local note UTF8/LF/non-normalized1123 raw bytes/SHA checked,readable quote exact,not I289 '
 'message/attachment or new protocol codec.',
 'Note preserves all12 pending/no genuine evidence/review/decision/permission,IPD05 '
 'availability/IPD09 joint/IPD11 phase split/IPD12 no self approval.',
 'Note and handoff local review only,actualsentfalse,no contact/inquiry/fetch/private '
 'access/dispatch or new entry acceptance authorized.',
 'Handoff delivery '
 'sender/operator/recipients/channel/endpoints/custodian/faculty/validity/decision/dispatch-receiptnull,authorized/sentfalse/attempts '
 'integer0.',
 'No assigned people/services/calendar/duration or new delivery route/acquisition '
 'plan/backend/gate/lot/RT/protocol/acceptance phase.',
 'I319/I291/I317 original five preparation groups and order semantics exact,material/rule order '
 'not satisfied flags/prior grants or new gates.',
 'Legitimate unverified leads can precede issuer review,order not prior DB01/IPD/request approval '
 'for first legitimate context/gap.',
 'IPD09 competent own actor may establish faculty/sufficiency and approve bindings/finite '
 'endpoints jointly,no prior self grant/list-approved flags.',
 'Positive decision still requires actual complete same-scope genuine '
 'material/faculty/reasons/current validity,no approval of unknowns.',
 'IPD05 exact local I289 note2505/eightwholefiles839704,total842209 raw bytes/repetitions '
 'available,not missing payload reacquisition.',
 'Original message/attachment source pointers intact,no I345/current candidate-review attachment '
 'or payload transformation.',
 'Payload/local integrity not genuine content review/authenticity/transport '
 'envelope-encoding-expansion-count-types-fit/Reader/global cost/capacity/CPU900 proof.',
 'IPD11 required predecision trace-rule/faculty/scope review intact,actual '
 'outcome/receipt/ID-time/contextreturn deferred until separately authorized performed future '
 'delivery.',
 'IPD12 not-yet-due outcome not predecision missing input/first-grant dependency/new '
 'entry-prelaunch condition,no trace-rule waiver.',
 'IPD12 inventory not self approval or genuine own reject/defer/positive decision/receipt,missing '
 'actually required material retains no grant/no send/SD01.',
 'Original one-attempt per approved unique endpoint finite list,maximum not grant/list/known '
 'total,no hidden free retry/followup/forward/extra/fetch or service/atomicity guarantee.',
 'Uncertain/partial/failed/expired further action needs new exact own decision,not '
 'retry/reset/nondelivery presumption/extension/expired-authority reuse.',
 'Separate explicitly authorized positive action before dispatch,not automatic from '
 'collection/inventory/review/decision/annotation.',
 'First legitimate existing project-org context/preexisting mandate-delegation-governance '
 'reference or custodian/gap under own provenance/read-share-custody basis.',
 'First legitimate lead may precede DB01/IPD/request approval,identified issuer/full final '
 'proof,no new generic approve-blanks or nomination request.',
 'Five context fields not five DB01 genuine groups/full A01,note unidentified conversational not '
 'canonical authority proof.',
 'Independent exact own actor/source/channel/purpose/data/cost/access authority for external '
 'inquiry/contact/private access,no missing-grant bootstrap or permission from reentry list.',
 'I319 source guide exact,own handoff guide empty/optional,no intake schema/new gate/lot/RT/entry '
 'acceptance phase.',
 'Reentry disposition '
 'input/provenance/access/inventory/review/decisionnull,materialreceived/verifiedaccepted/newgatefalse,no '
 'event instantiated.',
 'Four original I319 dispositions exact,unperformed/resultsnull,no genuine sufficiency decision '
 'from plan.',
 'Actual '
 'coordinator/suppliers/custodians/reviewers/authority/channel/endpoints/calendar/duration/externalinventorynull,no '
 'actor assignment or schedule.',
 'Actual genuine sources/reviews/decisions/dispatch-receipts empty,genuinesatisfied/attempts '
 'integer0/grant-envíos-IP01-IP02false/SD01active.',
 '31 own controls/23 historical handoff controls true,same assistant preparation/check/publication '
 'not competent independent authority review or R08.',
 '17 inherited sections/18 critical boundaries/14 exclusions intact,no backward W02/future '
 'roster/CE10/blanket R01-R02.',
 'Full DB01/A01/RT02-RT05/criteria/outputs/genuine R06R08 intact,no EA '
 'nomination/enrollment/adoption/intake/acceptance/RQ02 from contact or index.',
 'Affected A01-A08 invalidation before progress when source/actor/body/scope/epoch/policy/validity '
 'changes,originals/unknowns/dependencies preserved,no transfer/rebind.',
 'Raw hash/claims not '
 'authenticity/identity/faculty/currentness/competence/independence/sufficiency/acceptance or '
 'legitimate source access.',
 'Private future custody/content-publication own faculty,no auto commit/private evidence or new '
 'Reader/backend/ledger.',
 'Readers/global '
 'costs/freshness/identity/crypto/IO/copies/ledger/receipt/dualoutputs/cleanup/caps/guards/quotas/reserves '
 'unchanged.',
 'I122/CP07/E06/PJC115-R2/D5 negative state and CE12 protected receipt boundary intact,no '
 'E06/Q/root/claim/spawn new entry gate.',
 'Separate documentary plan/card/source/note/phase/state/text checks,not prior generator '
 'reproduction/historical audit execution/genuine sufficiency review or receipt.',
 '1535 pins against frozen base blobs,1220 published files preserved,global same37 historical '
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
    assert len(pins)==1535
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i346-source-reconstruction.v1',increment='I346',date='2026-12-06',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I319_IPD01_IPD12_consolidated_evidence_handoff_documentary_reviewed':True})
def build_review(rec):
    return dict(
        schema='d5.i346-documentary-review.v1', increment='I346', date='2026-12-06',
        timezone='Europe/Madrid', base_commit=BASE, status=STATUS,
        subject=pin(SUBJECT), reconstruction=pin(RECON),
        verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_CONSOLIDATED_HANDOFF_REENTRY_NOT_GENUINE_RECEIPT_REVIEW_GRANT_DISPATCH_OR_ACCEPTANCE',
        findings=[], criteria=rec['criteria'],
        counts=dict(review_criteria=len(CRITERIA), additional_rejections=len(CASES),
                    input_pins=1535, preserved_published_files=1220),
        additional_I346_rejections=mutations(rd(SUBJECT)),
        clarifications=[
            'Twelve current candidate/review pairs and exact I319 actions/I343 rows/I291-I289 requirements coherent,all pending.Card IPD12 I343/I344 distinct from nested historical own I315/I316 basis,no cyclic handoff self approval.',
            'Note1123 UTF8/LF raw bytes/hash/readable quote exact,local review only,not I289 note/attachment or new acquisition-delivery route.Handoff actors/faculty/channel/validity/decisionnull,not authorized/not sent/attempts0.',
            'Original five material-preparation groups/semantics retained,not satisfied flags/prior grants/new gates.IPD09 genuine joint binding/endpoint approval allowed without prior self grant,positive decision still needs genuine faculty/complete same-scope sufficiency/reasons/validity.',
            'IPD05 local original payload available not genuine review/fit proof.IPD11 own trace rule/faculty/scope predecision,actual outcome only after authorized performed future delivery,not first-grant input/IPD12 predecision gap;no trace waiver.IPD12 inventory not self approval or genuine reasoned decision.',
            'First legitimate context/reference/custodian/gap may precede DB01/IPD/request approval,identified issuer/full final proof.Optional guides not new intake/gate/lot/RT/acceptance phase.Independent exact own authority still needed for external inquiry/contact/fetch/private access,no permission from reentry list.',
            'No genuine material/review/decision/receipt,external inventorynull/genuine satisfied0/grant-envíosfalse.No automatic dispatch from index/review/decision/annotation,original attempt/denial/change/uncertainty rules intact.',
            'Full DB01/A01/R06/R08/exclusions/invalidation/private publication/Readers/CE12 boundaries intact.Same assistant documentary review not actor independence,genuine sufficiency/authority or acceptance.All12 IPD and D5 pending.'
        ],
        method=dict(separate_plan_card_source_note_phase_delivery_reentry_state_and_text_checks=True,
                    historical_audits_imported_or_executed=False, prior_generator_reproduction_claimed=False),
        provenance=dict(same_assistant_chat_as_preparation=True, actor_independent=False,
                        competent_authority_review=False, separate_R08_acceptance=False),
        current_effect=rec['current_effect'],
        limitations=[
            'Documentary review only,no genuine receipt/own competent sufficiency review/authority decision/acceptance,grant/contact/handoff delivery/dispatch/attempt/event created.',
            'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.',
            'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'
        ],
        work_unit=dict(over400_lines_declared=True, no_PR_requested=True,
                       established_documentary_main_chain=True, rollback_files=sorted(FILES),
                       verification_command='python3 docs/validation/D5-I346-audit.py',
                       expected_result=STATUS,
                       runtime_harness='N/A: documentary stdlib JSON/Git/hash/text/memory mutations and limited publication hygiene only;no product/component boundary.'),
        publication=dict(commit_and_push_requested=True,
            publication_not_delivery_permission_genuine_evidence_review_decision_or_acceptance=True))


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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1215'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1220 and seal['preserved_published1220']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1535,preserved_published_files=1220,
      publication=publication_check(),findings=[],genuine_bindings_satisfied=0,actual_material_received=False,external_genuine_body_inventory=None,actual_handoff_authorized=False,actual_handoff_sent=False,actual_attempts=0,actual_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
