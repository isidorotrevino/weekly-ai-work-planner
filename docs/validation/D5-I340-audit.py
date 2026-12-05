#!/usr/bin/env python3
"""I340 separate documentary review; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '98dc797637e2e48f6a46faacbc40d842e3266afd'
PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I311-IPD10-CHANGE-CONTROL-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I312-I311-documentary-review.json'
LATEST = P + 'D5-I338-I337-documentary-review.json'
JOINT = P + 'D5-I337-IPD09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE.json'
SUBJECT = P + 'D5-I339-IPD10-CHANGE-CONTROL-EVIDENCE-CANDIDATE.json'
OLD_SEAL = P + 'D5-I339-integrity.json'
PRIOR_FILES = {SUBJECT, OLD_SEAL, P + 'D5-I339-audit.py', P + 'D5-I339-preparation-check.json',
               'docs/design/D5-I339-IPD10-CHANGE-CONTROL-EVIDENCE.md'}
RECON = P + 'D5-I340-I339-source-reconstruction.json'
REVIEW = P + 'D5-I340-I339-documentary-review.json'
AUDIT = P + 'D5-I340-audit.py'
SEAL = P + 'D5-I340-integrity.json'
DOC = 'docs/design/D5-I340-I339-IPD10-CHANGE-CONTROL-INVALIDATION-REENTRY-REVIEW.md'
FILES = {RECON, REVIEW, AUDIT, SEAL, DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD10_CHANGE_CONTROL_INVALIDATION_REENTRY_REVIEW_NO_GENUINE_CHANGE_IMPACT_DECISION_REBIND_OR_ADMISSION'
EXTRA_CONTROLS = ['zero_original_material_dependencies_no_prior_IPD09_grant_or_actual_delivery_gate',
 'eleven_original_triggers_and_five_inherited_topics_not_actual_changed_material_or_new_bindings',
 'before_after_original_proposed_claims_separate_no_overwrite_automatic_supersession_or_transfer',
 'eight_A01_A08_cards_unassessed_not_automatically_all_affected_or_unaffected',
 'unknown_impact_trace_faculty_or_dependency_keeps_affected_scope_pending_stop_action',
 'fresh_own_review_and_new_exact_own_decision_before_changed_action_not_grant_retry_or_active_rebind',
 'current_IPD09_candidate_review_documentary_only_not_prior_grant_or_approval_transfer',
 'empty_change_review_guides_optional_for_first_legitimate_lead_no_new_entry_gate_or_acceptance_phase']

CONTROL_KEYS = ['exact_I289_IPD10_requirement_and_originals_preserved_no_actual_change_invented',
 'no_prior_IPD09_approval_or_actual_delivery_needed_to_prepare_change_rule',
 'change_requires_traceable_before_after_sources_claims_and_own_provenance',
 'changed_scope_cannot_reuse_prior_approval_affected_review_invalidated_before_progress',
 'fresh_own_competent_review_and_new_exact_own_decision_before_action',
 'unknown_impact_required_trace_authority_or_dependency_keeps_affected_scope_pending_stop_action',
 'no_overwrite_automatic_supersession_proof_approval_acceptance_transfer_or_active_rebind',
 'original_claims_declared_raw_canonical_signature_authenticity_faculty_review_separate',
 'affected_A01_A08_assessed_under_own_scope_not_assumed_all_accepted_or_unaffected',
 'source_body_actor_epoch_policy_scope_validity_changes_preserve_inherited_invalidation',
 'IPD09_joint_decision_not_prior_satisfied_flags_no_generic_approval_of_unknowns',
 'no_automatic_dispatch_retry_followup_forward_extra_fetch_or_publication_of_responses',
 'IPD11_rule_before_decision_actual_outcome_only_after_authorized_performed_delivery',
 'legitimate_supplied_lead_gap_before_DB01_IPD_grant_external_route_independent_exact_own_authority',
 'no_contact_fetch_private_credentials_provision_configuration_probes_product_or_quota_reserve_changes',
 'no_new_gate_lot_RT_or_entry_acceptance_phase_or_required_future_event',
 'future_private_material_own_custody_content_publication_authority_no_auto_commit_Reader_input',
 'own_documentary_check_not_genuine_authority_review_actor_independence_or_R08_acceptance',
 'no_Reader_global_cost_capacity_CPU_service900_proof_or_free_inputs_work']

TRIGGER_TOPICS = ['note',
 'file',
 'digest',
 'recipient',
 'channel',
 'endpoint',
 'custodian',
 'operator',
 'issuer',
 'scope',
 'validity']

RULE_CLAUSES = ['Preserve original and proposed changed claims with traceable before/after sources',
 'invalidate affected reviews before progress',
 'fresh own competent review and new exact own decision before action',
 'no automatic supersession/transfer/rebind']

STEP_CLAUSES = [['exact I289/I291 IPD10 source/payload/action/actor/channel/validity boundary and original claims',
  'no actual change or approval invented',
  'no prior IPD09 grant needed'],
 ['changed material is legitimately supplied under own access/provenance basis',
  'original and proposed before/after bodies/locators/bytes/digests/claims/reasons separately',
  'all eleven original triggers plus source/body/actor/epoch/policy',
  'without overwrite,normalization or retrospective approval'],
 ['Own competent actor/custodian',
  'affected A01-A08 reviews/dependencies/scope,currentness and unknowns',
  'invalidate affected reviews before progress',
  'unknown impact,missing trace/authority or unresolved dependency keeps affected scope pending '
  'and stops action',
  'not assumed unaffected'],
 ['Refix changed candidate scope',
  'fresh own competent review/new exact own decision before action',
  'cannot reuse prior approval',
  'automatically supersede/transfer proof/approval/acceptance or active rebind',
  'IPD09 may jointly bind exact material',
  'no prior satisfaction of itself or actual future outcome prerequisite'],
 ['Preserve originals,changes,gaps and genuine reasons/decisions',
  'without automatic dispatch/retry/followup/forward/fetch/response publication',
  'Separate explicit genuinely authorized action still required before dispatch',
  'only actual outcome after separately authorized performed future delivery',
  'no free retry or guarantee']]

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
    assert d['candidate_id'] == 'IPD319-10-CHANGE-CONTROL-EVIDENCE-CANDIDATE-01'
    assert d['action_source'] == pin(PLAN, '/evidence_actions/9')
    assert d['exact_action'] == plan['evidence_actions'][9]
    assert d['original_unit_source'] == pin(ORIGINAL, '/resolution_units/9')
    assert d['exact_original_unit'] == original['resolution_units'][9] == prior['exact_unit']
    assert d['exact_original_unit']['exact_requirement'] == q['authorization_binding_requirements'][9]
    assert d['original_request'] == pin(REQUEST) and d['historical_candidate'] == pin(PRIOR)
    assert d['historical_documentary_review'] == pin(PRIOR_REVIEW)
    assert rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    assert d['latest_review'] == pin(LATEST)
    assert d['material_preparation_dependencies'] == [] and d['material_dependencies'] == []
    assert d['exact_action']['original_material_dependencies'] == []
    assert d['original_change_triggers'] == prior['original_change_triggers']
    assert len(d['original_change_triggers']) == 11
    for i, (row, topic) in enumerate(zip(d['original_change_triggers'], TRIGGER_TOPICS), 1):
        assert row['id'] == 'T%02d' % i and row['topic'] == topic
        assert row['source'] == pin(REQUEST, '/authorization_binding_requirements/9')
        assert all(clause in row['conditional_rule'] for clause in RULE_CLAUSES)
        assert row['actual_before'] is None and row['actual_after'] is None
        assert row['actual_genuine_change_or_impact_review'] is None and row['change_performed'] is False
    supplement = d['supplemental_inherited_triggers']
    assert supplement == prior['supplemental_inherited_triggers']
    assert supplement['source'] == pin(ORIGINAL, '/preserved_critical_boundaries')
    assert supplement['topics'] == ['source', 'body', 'actor', 'epoch', 'policy']
    assert supplement['actual_changes'] == []
    assert 'not new bindings,acceptance phases or automatic invalidation of every scope' in supplement['meaning']
    boundary = d['original_boundary_sources']
    assert boundary == prior['original_boundary_sources']
    assert boundary['exact_message'] == pin(REQUEST, '/exact_proposed_message')
    assert boundary['exact_eight_whole_files'] == pin(REQUEST, '/exact_proposed_attachments')
    assert boundary['action_limits'] == q['proposed_action_limits']
    assert boundary['future_decision'] == q['future_decision']
    assert boundary['binding_namespace'] == q['binding_namespace']
    assert boundary['IPD09_candidate'] == pin(P + 'D5-I309-IPD09-EXACT-JOINT-DECISION-CANDIDATE.json')
    assert boundary['IPD09_documentary_review'] == pin(P + 'D5-I310-I309-documentary-review.json')
    assert d['current_joint_decision_basis'] == dict(
        candidate_source=pin(JOINT), documentary_review_source=pin(LATEST),
        documentary_basis_not_genuine_decision_approval_or_authority=True,
        not_material_dependency_or_prior_grant_requirement=True, actual_genuine_joint_decision=None)
    assert rd(LATEST)['subject'] == pin(JOINT)
    assert rd(JOINT)['exact_original_unit'] == original['resolution_units'][8]
    before_after = d['before_after_change_template']
    assert before_after == prior['before_after_change_template']
    assert set(before_after) == set('actual_legitimately_supplied_change_and_own_access_custody_basis actual_original_source_body_locator_bytes_digest_claims_and_provenance actual_proposed_changed_source_body_locator_bytes_digest_claims_and_provenance actual_exact_differences_and_reasons actual_source_actor_scope_epoch_policy_validity_mapping actual_affected_reviews_and_dependency_reconciliation actual_unknowns_and_stop_scope actual_fresh_own_review_and_new_exact_decision_body actual_original_or_changed_material_received actual_change_applied'.split())
    assert before_after['actual_original_or_changed_material_received'] is False
    assert before_after['actual_change_applied'] is False
    assert all(v is None for k, v in before_after.items()
               if k not in ['actual_original_or_changed_material_received', 'actual_change_applied'])
    assert d['affected_review_cards'] == prior['affected_review_cards']
    assert len(d['affected_review_cards']) == 8
    for i, row in enumerate(d['affected_review_cards'], 1):
        assert row == dict(id='A%02d' % i, rule_source=pin(ORIGINAL, '/resolution_units/9'),
            actual_change_source=None, actual_affectedness_and_reason=None,
            actual_review_or_dependency_invalidation=None, actual_required_fresh_review_and_decision=None,
            affectedness_assessed=False, accepted_or_reapproved=False)
    assert d['own_review_template'] == dict(
        actual_competent_change_authority_custodian_identity_eligibility_and_faculty=None,
        complete_sources_reviewed=[],
        trace_before_after_scope_affected_reviews_unknowns_currentness_and_reasons=None,
        actual_review_and_new_exact_decision_body_locator_bytes_digest_provenance=None,
        actual_genuine_review_or_decision_created=False)
    assert d['source_record_guide'] == plan['source_record_guide']
    assert d['change_review_guide'] == dict(
        actual_original_and_proposed_sources_claims_provenance_and_own_access_basis=None,
        actual_exact_difference_trigger_scope_and_required_unknowns=None,
        actual_affected_A01_A08_dependencies_and_invalidation_reasons=None,
        actual_fresh_own_review_actor_faculty_and_new_exact_decision_body_provenance=None,
        actual_change_impact_review_or_new_decision_created=False,
        optional_not_required_to_supply_first_legitimate_lead=True)
    assert d['actual_records'] == dict(changed_material=[], before_after_claims=[],
        affectedness_or_invalidation_reviews=[], fresh_own_reviews_and_decisions=[],
        gaps_or_dependencies=[], dispatches_outcomes_or_receipts=[])
    assert d['actual_state'] == dict(
        original_change_rule_locally_available=True, actual_changed_material_or_before_after_trace=None,
        actual_competent_authority_or_custodian=None,
        actual_affected_scope_A01_A08_or_dependency_review=None,
        actual_fresh_own_review_or_new_exact_decision=None, actual_external_genuine_material_inventory=None,
        actual_IPD10_satisfied=False, actual_I291_unit_performed_or_completed=False,
        actual_IPD09_grant=False, actual_change_applied=False, active_rebind_performed=False,
        actual_attempt_count=0, request_sent=False, handoff_sent=False, SD01_active=True,
        actual_IPD10_completed=False, actual_I319_genuine_action_performed=False)
    assert type(d['actual_state']['actual_attempt_count']) is int
    steps = d['conditional_future_steps']
    assert steps == prior['conditional_future_steps'] and len(steps) == 5
    for i, (row, clauses) in enumerate(zip(steps, STEP_CLAUSES), 1):
        assert row['id'] == 'P%02d' % i and row['performed'] is False and row['actual_result'] is None
        assert all(clause in row['conditional_action'] for clause in clauses)
    assert d['conditional_dispositions'] == plan['conditional_dispositions']
    assert len(d['conditional_dispositions']) == 4
    assert all(row['performed'] is False and row['actual_result'] is None for row in d['conditional_dispositions'])
    assert set(d['preserved_change_controls']) == set(CONTROL_KEYS)
    assert all(d['preserved_change_controls'][k] is True for k in CONTROL_KEYS)
    assert d['first_genuine_input'] == plan['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == plan['access_controls'] == original['access_controls']
    assert d['preserved_requirements'] == plan['preserved_requirements']
    assert len(d['preserved_requirements']) == 17
    assert len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert d['inherited_plan_state'] == plan['actual_state']
    expected_controls = set(plan['scope_controls']) | set(EXTRA_CONTROLS)
    assert set(d['scope_controls']) == expected_controls and all(d['scope_controls'][k] is True for k in expected_controls)
    assert d['current_effect'] == {**rd(LATEST)['current_effect'], 'I319_IPD10_change_control_evidence_documentary_prepared':True}
    assert d['producer'] == dict(same_assistant_documentary_preparation_only=True,
        actor_independent=False, competent_authority_review=False, separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_change_impact_review_new_decision_grant_rebind_or_dispatch'] is True
    text = (ROOT / 'docs/design/D5-I339-IPD10-CHANGE-CONTROL-EVIDENCE.md').read_text()
    for phrase in [
        'Cero dependencias materiales originales de preparación',
        'ningún cambio genuino recibido/aplicado', 'no fecha de cambio genuino',
        'No se presupone que todo esté afectado ni que nada lo esté',
        'desconocido no equivale a no afectado',
        'Las referencias históricas I309/I310', 'I337/I338 se enlazan por separado',
        'no instancia un cambio genuino de fuente/autoridad/scope',
        'Un ámbito cambiado no puede reutilizar automáticamente aprobación previa',
        'sin emisor identificado o prueba final completa',
        'Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01',
        'No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text, phrase
    pointers(d)
    return dict(original_IPD10_actions=1, material_dependencies=0, original_change_triggers=11,
        supplemental_inherited_topics=5, unassessed_affected_review_cards=8,
        empty_original_templates=2, empty_actual_lists=6, unperformed_future_steps=5,
        unperformed_dispositions=4, scope_controls=31, preserved_change_controls=19,
        original_change_rule_locally_available=True, actual_change_applied=False,
        actual_change_impact_review_or_new_decision_created=False, actual_IPD10_satisfied=False,
        active_rebind_performed=False, actual_IPD09_grant=False,
        actual_attempt_count=0, actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in CONTROL_KEYS:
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

for i in range(11):
    CASES.append(('trigger_%d_wrong_source' % i,
                  ('original_change_triggers', i, 'source', 'json_pointer'), '/authorization_binding_requirements/8'))
for i in range(8):
    CASES.append(('affected_card_%d_wrong_rule_source' % i,
                  ('affected_review_cards', i, 'rule_source', 'json_pointer'), '/resolution_units/8'))
for i in range(5):
    CASES.append(('step_%d_boundary_removed' % i, ('conditional_future_steps', i, 'conditional_action'), 'INVENTED'))
CASES.extend([
    ('all_scopes_automatically_invalidated', ('supplemental_inherited_triggers', 'meaning'), 'ALL_SCOPES_ALWAYS_INVALIDATED'),
    ('current_joint_wrong_pointer', ('current_joint_decision_basis', 'candidate_source', 'json_pointer'), '/actual_state'),
    ('review_sources_invented', ('own_review_template', 'complete_sources_reviewed'), [{}]),
    ('new_decision_body_invented', ('change_review_guide', 'actual_fresh_own_review_actor_faculty_and_new_exact_decision_body_provenance'), {})
])

CRITERIA = ['Exact I319 IPD10 action,I291 unit and original I289 change/invalidation requirement/source '
 'pointers match and remain pending.',
 'Zero original material preparation dependencies,no prior IPD09 grant/actual delivery/genuine '
 'change/completed impact review for preparation.',
 'I311/I312 historical candidate/review and I338 continuity pinned,no supersession or authority '
 'transfer.',
 'Eleven original T01-T11 topics exactly '
 'note/file/digest/recipient/channel/endpoint/custodian/operator/issuer/scope/validity.',
 'Each trigger preserves traceable original/proposed before-after sources/claims,invalidation '
 'before progress,fresh own competent review/new exact decision before action.',
 'All eleven actual before/after/impact reviewnull and changeperformedfalse,no original/proposed '
 'material or effective change fabricated.',
 'Five inherited source/body/actor/epoch/policy topics and critical-boundary source '
 'exact,actualchangesempty,not new bindings or automatic all-scope invalidation.',
 'Original I289 note/eightfiles/actionlimits/futuredecision/namespace exact source boundaries '
 'retained,no changed payload/actor/channel/interval or grant.',
 'Original historical IPD09 I309/I310 references preserved alongside separate current I337/I338 '
 'documentary basis.',
 'Current IPD09 candidate/review coherent with original unit,not genuine '
 'decision/approval/authority,material dependency or prior grant requirement.',
 'Before-after form preserves own access/custody basis,original/proposed '
 'body/locator/bytes/digest/claims/provenance,differences/reasons/mapping/gaps/affected '
 'reviews/newdecision as null.',
 'Before-after actual material received/change appliedfalse,no overwrite/normalization/automatic '
 'supersession/retroactive approval.',
 'Eight A01-A08 affected-review cards exact,source '
 'pinned,change/reason/invalidation/newreview-decisionnull,assessment/reapprovalfalse.',
 'Affected cards organize existing scopes,not new A01-A08 bindings/acceptance phases or actual '
 'invalidation decisions.',
 'No automatic assumption all scopes affected or unaffected,accepted or reapproved;unknown impact '
 'not nonaffected.',
 'Missing required trace/own faculty/impact/dependency keeps relevant unresolved scope pending and '
 'stops action.',
 'Changed scope cannot automatically reuse prior approval;refix affected candidate,fresh competent '
 'own review/new exact own decision before action.',
 'No overwrite/supersession/proof-approval-acceptance transfer/rebind/retrospective approval from '
 'changed claims or reference refresh.',
 'Own review template '
 'actor/custodian/eligibility/faculty/reasons/body/provenancenull,sourcesempty/decisioncreatedfalse.',
 'I319 source guide exact,own change guide empty/optional,no intake schema/new gate/lot/RT/entry '
 'acceptance phase.',
 'Six actual '
 'changedmaterial/beforeafter/impact-invalidation/newreview-decision/gap-dependency/dispatch-outcome '
 'lists empty,no genuine event or approval created.',
 'Actual '
 'changedmaterial/trace/authority/custodian/impact/review/newdecision/externalinventorynull,ruleavailabletrue '
 'not impact/faculty/sufficiency.',
 'IPD10/I291/I319 completion/IPD09grant/change/rebind/envíosfalse,attempts '
 'integer0/SD01active,same assistant not genuine competent independent review or R08.',
 'Five original future steps exact clauses retained,unperformed/resultsnull,not new lots/phases.',
 'Four original I319 dispositions exact,unperformed/resultsnull,no genuine sufficiency decision '
 'from plan.',
 '31 own controls/19 original change controls true,no active enforcement/ledger/runtime change or '
 'authority generated.',
 'Legitimate existing context/reference/custodian/gap may precede DB01/IPD/request '
 'approval,identified issuer/full final proof.',
 'Five context fields not five DB01 genuine groups/full A01,no mandatory guides or approval of '
 'blanks/EA nomination.',
 'Independent exact own actor/source/channel/purpose/data/cost/access authority for external '
 'inquiry/contact/private access,no missing-grant bootstrap.',
 'IPD09 may bind material/endpoints jointly if genuine,no prior self grant/satisfied flags or '
 'actual future outcome requirement.',
 'Required new own decision not grant/retry/count reset/extension or expired-authority reuse,no '
 'automatic dispatch.',
 'Separate explicitly authorized positive action before dispatch,not automatic from '
 'collection/review/decision/annotation.',
 'IPD11 own trace rule/faculty/scope prior,actual outcome only after authorized performed future '
 'delivery,not new predecision gap or rule waiver.',
 'Original one-attempt per approved unique endpoint finite list,maximum not grant/list/known '
 'total,no hidden free retry/followup/forward/extra/fetch or service/atomicity guarantee.',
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
 'audit execution/genuine impact or decision review.',
 '1505 pins against frozen base blobs,1190 published files preserved,global same37 historical '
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
    assert len(pins)==1505
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i340-source-reconstruction.v1',increment='I340',date='2026-12-05',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I319_IPD10_change_control_evidence_documentary_reviewed':True})
def build_review(rec):
    return dict(
        schema='d5.i340-documentary-review.v1', increment='I340', date='2026-12-05',
        timezone='Europe/Madrid', base_commit=BASE, status=STATUS,
        subject=pin(SUBJECT), reconstruction=pin(RECON),
        verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_CHANGE_CONTROL_INVALIDATION_REENTRY_NOT_GENUINE_CHANGE_IMPACT_DECISION_REBIND_OR_ACCEPTANCE',
        findings=[], criteria=rec['criteria'],
        counts=dict(review_criteria=len(CRITERIA), additional_rejections=len(CASES),
                    input_pins=1505, preserved_published_files=1190),
        additional_I340_rejections=mutations(rd(SUBJECT)),
        clarifications=[
            'Zero material dependencies for preparation.Eleven original triggers and five inherited source/body/actor/epoch/policy topics preserved,no genuine changed material or new bindings.',
            'Original/proposed before-after claims and provenance stay separate.Required trace/own authority/impact/dependency gaps keep scope pending and stop action,no assumed unaffected or automatically all-scope invalidation.',
            'Eight A01-A08 cards unassessed,actual source/affectedness/invalidation/newdecisionnull.Need invalidate genuinely affected reviews before progress,refix/fresh own competent review/new exact decision before changed action,no transfer/supersession/active rebind.',
            'I309/I310 original boundary references preserved.Current I337/I338 documentary basis separate,not material dependency/prior grant or genuine decision.Reference refresh/publication not actual authority/scope change or impact assessment.',
            'Two original forms/source guide/optional change guide empty,six actual lists empty,five steps/four dispositions unperformed.No actual change/invalidation/reapproval/decision/event fabricated.',
            'First legitimate context/reference/custodian/gap may precede DB01/IPD/request approval,identified issuer/full final proof.No guide/new gate/lot/RT/acceptance phase.Independent exact own authority still needed for external inquiry/contact/fetch/private access.',
            'Original joint decision/separate dispatch/attempt/denial/IPD11 prior rule and deferred outcome,full DB01/A01/R06/R08/exclusions/invalidation/private publication/Readers/CE12 boundaries intact.Same assistant documentary review not actor independence,genuine impact/newdecision or acceptance.All12 IPD and D5 pending.'
        ],
        method=dict(separate_action_unit_trigger_clause_template_affected_review_phase_state_and_text_checks=True,
                    historical_audits_imported_or_executed=False, prior_generator_reproduction_claimed=False),
        provenance=dict(same_assistant_chat_as_preparation=True, actor_independent=False,
                        competent_authority_review=False, separate_R08_acceptance=False),
        current_effect=rec['current_effect'],
        limitations=[
            'Documentary review only,no genuine change/own competent impact-invalidation review/newdecision/rebind/acceptance,grant/contact/dispatch/attempt/event created.',
            'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.',
            'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'
        ],
        work_unit=dict(over400_lines_declared=True, no_PR_requested=True,
                       established_documentary_main_chain=True, rollback_files=sorted(FILES),
                       verification_command='python3 docs/validation/D5-I340-audit.py',
                       expected_result=STATUS,
                       runtime_harness='N/A: documentary stdlib JSON/Git/hash/text/memory mutations and limited publication hygiene only;no product/component boundary.'),
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_change_impact_review_new_decision_grant_rebind_or_dispatch=True))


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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1185'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1190 and seal['preserved_published1190']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1505,preserved_published_files=1190,
      publication=publication_check(),findings=[],actual_IPD10_satisfied=False,actual_change_applied=False,active_rebind_performed=False,actual_attempt_count=0,actual_IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
