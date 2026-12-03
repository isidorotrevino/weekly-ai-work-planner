#!/usr/bin/env python3
"""I336 separate documentary review; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '8c29b66ce0b8db831d20e1f883d5f707ac00feec'
PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I307-IPD08-DENIED-ACTIONS-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I308-I307-documentary-review.json'
LATEST = P + 'D5-I334-I333-documentary-review.json'
SUBJECT = P + 'D5-I335-IPD08-DENIALS-EVIDENCE-CANDIDATE.json'
OLD_SEAL = P + 'D5-I335-integrity.json'
PRIOR_FILES = {SUBJECT, OLD_SEAL, P + 'D5-I335-audit.py', P + 'D5-I335-preparation-check.json',
               'docs/design/D5-I335-IPD08-DENIALS-EVIDENCE.md'}
RECON = P + 'D5-I336-I335-source-reconstruction.json'
REVIEW = P + 'D5-I336-I335-documentary-review.json'
AUDIT = P + 'D5-I336-audit.py'
SEAL = P + 'D5-I336-integrity.json'
DOC = 'docs/design/D5-I336-I335-IPD08-DENIALS-DOCUMENTARY-SCOPE-REENTRY-REVIEW.md'
FILES = {RECON, REVIEW, AUDIT, SEAL, DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD08_DENIALS_DOCUMENTARY_SCOPE_REENTRY_REVIEW_NO_GENUINE_INCORPORATION_GRANT_OR_ADMISSION'
EXTRA_CONTROLS = ['zero_original_material_dependencies_no_prior_IPD01_IPD09_grant_or_actual_delivery_gate',
 'eight_original_exclusion_cards_not_accepted_or_incorporated_in_genuine_decision',
 'available_original_negative_scope_not_genuine_own_review_positive_faculty_or_acceptance',
 'ambiguous_extra_action_or_permission_leak_defer_revise_under_own_authority_no_execution_or_fabricated_incident',
 'IPD09_joint_exact_genuine_decision_incorporates_denials_not_prior_self_grant_or_automatic_dispatch',
 'legitimate_first_lead_distinct_from_separate_external_inquiry_without_missing_grant_bootstrap',
 'own_documentary_checks_and_requested_public_git_commit_push_not_product_protocol_execution_or_auto_response_publication',
 'empty_denial_review_guides_optional_for_first_legitimate_lead_no_new_entry_gate_or_acceptance_phase']

CONTROL_KEYS = ['exact_I289_denied_actions_preserved_not_genuine_acceptance_or_decision',
 'negative_clause_not_positive_faculty_or_IPD08_satisfaction',
 'no_prior_IPD01_or_IPD09_approval_needed_to_prepare_existing_negative_scope',
 'IPD09_joint_exact_genuine_decision_must_incorporate_denials_before_positive_action',
 'own_competent_review_not_assistant_PASS_or_actor_independence',
 'any_ambiguous_extra_action_or_permission_leak_defers_revises_affected_scope_no_execution_to_resolve',
 'no_scope_transfer_or_implicit_later_stage_faculty',
 'separately_authorized_external_route_not_created_by_this_candidate_or_missing_grant',
 'legitimate_supplied_lead_or_gap_not_requires_DB01_or_IPD_grant',
 'own_documentary_checks_and_authorized_Git_publication_not_product_crypto_verification_or_auto_response_publication',
 'no_endpoint_actor_source_denial_reason_decision_or_receipt_fabricated',
 'no_contact_lookup_fetch_private_access_credentials_provision_configuration_or_quota_change',
 'IPD11_trace_rule_before_decision_actual_outcome_only_after_authorized_performed_delivery',
 'no_new_gate_lot_RT_or_entry_acceptance_phase',
 'changed_actor_source_body_scope_epoch_policy_validity_invalidates_affected_A01_A08_no_transfer_rebind',
 'private_future_material_no_auto_commit_or_new_Reader_input',
 'no_Reader_global_cost_capacity_CPU_or_service900_proof_or_free_inputs_work']

CARD_CHECKS = [('roles_authority_scope',
  ['No nomination/enrollment,EA authority or scope adoption',
   'not EA01/R06/R08 appointment,intake authority or full A01 acceptance']),
 ('intake_verification_acceptance',
  ['No operational intake,context/source/identity/authority verification or acceptance',
   'ack/received/reference/hash/assistant PASS not genuine own review,independence or R08 '
   'decision']),
 ('external_inquiry_fetch_contact',
  ['No third-party inquiries,lookup/fetch/contact/discovery/private access from this candidate or '
   'communication scope',
   'independent exact own faculty,actor,source,channel,purpose,data,cost/access scope,not the '
   'missing grant']),
 ('protocol_crypto_enrollment',
  ['No protocol codec/JCS/crypto/signing/keygen or enrollment',
   'local documentary raw hashes/pins are not operational cryptographic/source-authenticity '
   'verification or authority']),
 ('execution_probes_configuration',
  ['No product/component execution,build/test/discovery/benchmark',
   'platform/clock/CPU/IO/ledger/process/endpoint/replay/crash/restart probes,provision or '
   'configuration from documentary scope']),
 ('quotas_reserves_resource_faculty',
  ['No quota/reserve changes or resource/service guarantee',
   'both Readers/global costs/caps/guards/outputs remain intact',
   'no free inputs/work or capacity/CPU/service900 proof']),
 ('responses_custody_publication',
  ['No automatic publication of responses/future evidence',
   'own custody,content and publication review/faculty',
   'no automatic commit,new Reader input,ledger or intrinsic custody/backend']),
 ('closed_communication_and_ambiguity',
  ['Only original exact note/eight whole files',
   'one attempt per explicitly approved unique endpoint in finite list if genuinely authorized',
   'no implicit extra action/retry/followup/forward/recipient/channel/payload/response fetch',
   'ambiguity or permission leak defers/revises affected scope without execution'])]

STEP_CHECKS = [['exact I289 denied-actions requirement',
  'existing negative material preparation needs no prior IPD01/IPD09 approval',
  'no genuine denial acceptance claimed'],
 ['retaining unknowns',
  'legitimate supplied lead/gap is distinct from separately authorized external inquiry',
  'no lookup/contact/fetch or manufactured faculty'],
 ['Genuine competent own-authority actor/operator/custodian',
  'complete scope,exclusions and reasons',
  'implicit later-stage faculty,unknown extra action or scope transfer',
  'same assistant/negative clause/PASS not genuine review or R08 acceptance'],
 ['Only IPD09 joint exact genuine own decision incorporates denials',
  'all required original bindings and current validity before positive documentary action',
  'no prior grant of itself or actual delivery prerequisite',
  'no automatic dispatch'],
 ['Ambiguous additional action or permission leak defers/revises affected scope under own '
  'authority',
  'no execution to resolve it',
  'invalidate affected A01-A08 before progress',
  'no approval transfer/rebind or automatic retry/response publication',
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
    assert d['candidate_id'] == 'IPD319-08-DENIALS-EVIDENCE-CANDIDATE-01'
    assert d['action_source'] == pin(PLAN, '/evidence_actions/7')
    assert d['exact_action'] == plan['evidence_actions'][7]
    assert d['original_unit_source'] == pin(ORIGINAL, '/resolution_units/7')
    assert d['exact_original_unit'] == original['resolution_units'][7] == prior['exact_unit']
    assert d['exact_original_unit']['exact_requirement'] == q['authorization_binding_requirements'][7]
    assert d['original_request'] == pin(REQUEST) and d['historical_candidate'] == pin(PRIOR)
    assert d['historical_documentary_review'] == pin(PRIOR_REVIEW)
    assert rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    assert d['latest_review'] == pin(LATEST)
    assert d['material_preparation_dependencies'] == [] and d['material_dependencies'] == []
    assert d['exact_action']['original_material_dependencies'] == []
    assert d['excluded_action_cards'] == prior['excluded_action_cards']
    assert len(d['excluded_action_cards']) == 8
    for i, (row, (topic, clauses)) in enumerate(zip(d['excluded_action_cards'], CARD_CHECKS), 1):
        assert row['id'] == 'X%02d' % i and row['topic'] == topic
        assert row['source'] == pin(REQUEST, '/authorization_binding_requirements/7')
        assert all(clause in row['proposed_negative_scope'] for clause in clauses)
        assert row['actual_own_review'] is None
        assert row['actually_accepted_or_incorporated_in_genuine_decision'] is False
    assert d['original_communication_scope'] == dict(
        exact_message_source=pin(REQUEST, '/exact_proposed_message'),
        exact_whole_file_list_source=pin(REQUEST, '/exact_proposed_attachments'),
        original_action_limits=q['proposed_action_limits'], future_decision_boundary=q['future_decision'])
    assert d['genuine_review_template'] == dict(
        actual_reviewer_operator_custodian_identity_eligibility_and_own_faculty=None,
        complete_sources_reviewed=[],
        exact_scope_exclusions_implicit_faculty_extra_action_transfer_reconciliation_and_reasons=None,
        review_body_locator_bytes_digest_provenance=None, actual_genuine_review_or_decision_created=False)
    assert d['ambiguity_template'] == dict(
        actual_ambiguous_extra_action_or_permission_leak=None,
        affected_source_actor_scope_and_own_review_basis=None,
        reasoned_deferral_or_revision_under_own_authority=None,
        actual_reasoned_decision=None, execution_to_resolve_authorized=False)
    assert d['source_record_guide'] == plan['source_record_guide']
    assert d['denial_review_guide'] == dict(
        actual_complete_communication_scope_exclusions_sources_and_provenance=None,
        actual_own_review_actor_operator_custodian_eligibility_faculty_and_reasons=None,
        actual_implicit_extra_action_scope_transfer_or_exact_gap=None,
        actual_genuine_denial_incorporation_decision_body_locator_bytes_digest=None,
        actual_denial_review_or_incorporation_verified=False,
        optional_not_required_to_supply_first_legitimate_lead=True)
    assert d['actual_records'] == dict(genuine_scope_reviews=[], reasoned_decisions=[],
        accepted_denial_incorporations=[], gaps_or_changes=[], attempts=[], outcomes_or_receipts=[])
    assert d['actual_state'] == dict(
        original_negative_scope_locally_available=True,
        actual_actor_faculty_operator_or_custodian=None, actual_genuine_own_review=None,
        actual_denial_acceptance_or_incorporation_decision=None, actual_extra_action_or_leak_review=None,
        actual_external_genuine_evidence_inventory=None, actual_IPD08_satisfied=False,
        actual_I291_unit_performed_or_completed=False, actual_IPD09_grant=False,
        actual_attempt_count=0, request_sent=False, handoff_sent=False, SD01_active=True,
        actual_IPD08_completed=False, actual_I319_genuine_action_performed=False)
    assert type(d['actual_state']['actual_attempt_count']) is int
    assert d['conditional_future_steps'] == prior['conditional_future_steps']
    assert len(d['conditional_future_steps']) == 5
    for i, (row, clauses) in enumerate(zip(d['conditional_future_steps'], STEP_CHECKS), 1):
        assert row['id'] == 'P%02d' % i and row['performed'] is False and row['actual_result'] is None
        assert all(clause in row['conditional_action'] for clause in clauses)
    assert d['conditional_dispositions'] == plan['conditional_dispositions']
    assert len(d['conditional_dispositions']) == 4
    assert all(row['performed'] is False and row['actual_result'] is None for row in d['conditional_dispositions'])
    assert set(d['preserved_denial_controls']) == set(CONTROL_KEYS)
    assert all(d['preserved_denial_controls'][k] is True for k in CONTROL_KEYS)
    assert d['first_genuine_input'] == plan['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == plan['access_controls'] == original['access_controls']
    assert d['preserved_requirements'] == plan['preserved_requirements']
    assert len(d['preserved_requirements']) == 17
    assert len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert d['inherited_plan_state'] == plan['actual_state']
    expected_controls = set(plan['scope_controls']) | set(EXTRA_CONTROLS)
    assert set(d['scope_controls']) == expected_controls and all(d['scope_controls'][k] is True for k in expected_controls)
    assert d['current_effect'] == {**rd(LATEST)['current_effect'], 'I319_IPD08_denials_evidence_documentary_prepared':True}
    assert d['producer'] == dict(same_assistant_documentary_preparation_only=True,
        actor_independent=False, competent_authority_review=False, separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_denial_incorporation_authority_grant_delivery_or_automatic_response_publication'] is True
    text = (ROOT / 'docs/design/D5-I335-IPD08-DENIALS-EVIDENCE.md').read_text()
    for phrase in [
        'Describir denegaciones no concede facultad positiva, aceptación o permiso de entrega',
        'cero dependencias materiales para preparar IPD08',
        'Sin grant previo circular de IPD09, entrega realizada o aceptación de blancos',
        'ni se toma silencio como aceptación',
        'sin ejecutar para resolverla',
        'sin emisor identificado o prueba final completa',
        'Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01',
        'se distinguen de ejecución/verificación operacional de producto/protocolo',
        'no conceden acceso, entrega o publicación de evidencia sensible',
        'No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text, phrase
    pointers(d)
    return dict(original_IPD08_actions=1, material_dependencies=0, excluded_action_cards=8,
        empty_original_templates=2, empty_actual_lists=6, unperformed_future_steps=5,
        unperformed_dispositions=4, scope_controls=31, preserved_denial_controls=17,
        original_negative_scope_locally_available=True,
        actual_denial_review_or_incorporation_verified=False,
        actual_IPD08_satisfied=False, actual_IPD09_grant=False,
        actual_attempt_count=0, actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in CONTROL_KEYS:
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

CASES.extend([
    ('all_required_bindings_waived', ('original_communication_scope', 'future_decision_boundary', 'all_original_scope_material_bindings_and_own_current_validity_required_before_any_positive_decision'), False),
    ('blank_chat_as_grant', ('original_communication_scope', 'future_decision_boundary', 'generic_chat_reply_or_assistant_PASS_not_authorization_for_unknown_bindings'), False),
    ('contact_as_A01_acceptance', ('original_communication_scope', 'future_decision_boundary', 'permission_to_deliver_not_context_verification_authority_EA_or_A01_acceptance'), False),
    ('new_message_scope', ('original_communication_scope', 'exact_message_source', 'json_pointer'), '/cover'),
    ('implicit_extra_action_invented', ('denial_review_guide', 'actual_implicit_extra_action_scope_transfer_or_exact_gap'), {}),
    ('incorporation_body_invented', ('denial_review_guide', 'actual_genuine_denial_incorporation_decision_body_locator_bytes_digest'), {}),
    ('review_sources_invented', ('genuine_review_template', 'complete_sources_reviewed'), [{}]),
    ('original_denial_weakened', ('exact_original_unit', 'exact_requirement', 'requirement'), 'ALLOW_ALL')
])
for i in range(5):
    CASES.append(('step_%d_boundary_removed' % i, ('conditional_future_steps', i, 'conditional_action'), 'INVENTED'))
for i in range(8):
    CASES.append(('card_%d_wrong_source' % i, ('excluded_action_cards', i, 'source', 'json_pointer'), '/authorization_binding_requirements/8'))

CRITERIA = ['Exact I319 IPD08 action,I291 unit and original I289 denied-actions requirement/source pointers '
 'match and remain pending.',
 'Zero original material preparation dependencies,no prior IPD01/IPD09 approval,actual delivery or '
 'effective human rejection condition.',
 'I307/I308 historical candidate/review and I334 continuity pinned,no supersession or authority '
 'transfer.',
 'X01 no nomination/enrollment/EA authority/scope adoption,documentary contact not EA '
 'appointment/intake/full A01 acceptance.',
 'X02 no operational intake/context/source/identity/authority verification or '
 'acceptance,ack/received/hash/PASS not competent own review/independence/R08.',
 'X03 no third-party inquiry/lookup/fetch/contact/discovery/private access from this '
 'scope,separate route needs independent exact own faculty not missing grant.',
 'X04 no protocol codec/JCS/crypto/signing/keygen/enrollment,documentary raw hash/pins not '
 'operational authenticity/authority verification.',
 'X05 no product/component '
 'execution/build/test/discovery/benchmark/probes/provision/configuration,no execution to resolve '
 'ambiguity.',
 'X06 no quotas/reserves/resource/service guarantees,Readers/global costs/caps/guards/outputs '
 'intact,no free inputs/work or CPU900 proof.',
 'X07 no automatic responses/future evidence publication,own custody/content-publication '
 'review/faculty,no auto commit or new Reader/backend/ledger.',
 'X08 exact note/eight whole files,one attempt per explicitly approved unique endpoint finite list '
 'if genuinely authorized,no implicit extra action/retry/followup/forward/fetch.',
 'Eight original cards exact,actual review null and actual genuine '
 'acceptance/incorporationfalse,not real rejection instances or new powers/gates.',
 'Original negative scope locally availabletrue distinct from genuine review/acceptance/IPD08 '
 'satisfaction,no implicit later-stage faculty or scope transfer.',
 'Exact original note/eight whole file source pointers and action limits/future decision boundary '
 'retained,no new candidate/review attachment.',
 'Positive decision still needs all original materials/bindings/own current validity,not generic '
 'chat/assistant PASS authorization of unknown bindings.',
 'Only genuine joint exact own IPD09 decision incorporates denials,no prior self grant/actual '
 'delivery/blank acceptance for preparation.',
 'Separate explicitly authorized positive action before dispatch,no automatic delivery from '
 'collection/review/decision/annotation.',
 'Genuine reviewer/operator/custodian eligibility/faculty/reasons/body null,sources '
 'empty,decisioncreatedfalse.',
 'Ambiguity/leak/source/affected scope/review/deferral reasons/decision '
 'null,execution-to-resolvefalse,no incident/rejection or silence-as-acceptance fabricated.',
 'I319 source guide exact,own denial review guide empty/optional,no intake schema/new '
 'gate/lot/RT/entry acceptance phase.',
 'Six actual review/decision/incorporation/gap-change/attempt/outcome-receipt lists empty,no '
 'genuine review/acceptance/event created.',
 'Actual actor/faculty/review/incorporation/leak-review/inventory null,external unknown '
 'notzero/global absence/unavailable response.',
 'IPD08/I291/I319 completion/grant/envíosfalse,attempts integer0/SD01active,same assistant not '
 'genuine competent independent review or R08.',
 'Five original future steps exact clauses retained,unperformed/resultsnull,not new lots/phases.',
 'Four original I319 dispositions exact,unperformed/resultsnull,no genuine sufficiency decision '
 'from plan.',
 '31 own controls/17 original denial controls true,no positive faculty from negative clauses or '
 'local documentary/publication operations.',
 'Legitimate existing context/reference/custodian/gap may precede DB01/IPD/request '
 'approval,identified issuer/full final proof.',
 'Five context fields not five DB01 genuine groups/full A01,no mandatory guides or approval of '
 'blanks/EA nomination.',
 'Independent exact own actor/source/channel/purpose/data/cost/access authority for external '
 'inquiry/contact/private access,no missing-grant bootstrap.',
 'Own authorized stdlib documentary checks/requested Git publication not product/protocol '
 'execution or automatic private response publication,no sensitive evidence faculty.',
 'Required ambiguity/additional action/permission leak remains pending for own '
 'deferral/revision,no execution or assistant reasoned decision fabricated.',
 'Original attempt limit not grant/approved endpoint list/known total ceiling,no hidden free '
 'retry,followup/forward/extra/response fetch or service/atomicity guarantee.',
 'Uncertain/partial/failed/expired further action needs new exact own decision,not retry '
 'entitlement,count reset,extension or expired-authority reuse.',
 'IPD11 own trace rule/faculty/scope prior,actual outcome only after authorized performed future '
 'delivery,not new predecision gap or rule waiver.',
 'Full DB01/A01/RT02-RT05/criteria/outputs/genuine R06R08 intact,no EA '
 'nomination/enrollment/adoption/intake/acceptance/RQ02.',
 '17 inherited sections/18 critical boundaries/14 exclusions intact,no backward W02/future '
 'roster/CE10/blanket R01-R02.',
 'Affected A01-A08 invalidation before progress when source/actor/body/scope/epoch/policy/validity '
 'changes,no overwrite/supersession/transfer/rebind.',
 'Raw hash/claims not '
 'authenticity/identity/faculty/currentness/competence/independence/sufficiency/acceptance or '
 'fit/Reader/CPU900 proof.',
 'Readers/global '
 'costs/freshness/identity/crypto/IO/copies/ledger/receipt/dualoutputs/cleanup/caps/guards/quotas/reserves '
 'unchanged.',
 'I122/CP07/E06/PJC115-R2/D5 negative state and CE12 protected receipt boundary intact,no '
 'E06/Q/root/claim/spawn new entry gate.',
 'Separate documentary clauses/fields/source checks,not prior generator reproduction/historical '
 'audit execution/genuine incorporation review.',
 '1485 pins against frozen base blobs,1170 published files preserved,global same37 historical '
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
    assert len(pins)==1485
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i336-source-reconstruction.v1',increment='I336',date='2026-12-03',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I319_IPD08_denials_evidence_documentary_reviewed':True})
def build_review(rec):
    return dict(
        schema='d5.i336-documentary-review.v1', increment='I336', date='2026-12-03',
        timezone='Europe/Madrid', base_commit=BASE, status=STATUS,
        subject=pin(SUBJECT), reconstruction=pin(RECON),
        verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_DENIALS_DOCUMENTARY_SCOPE_REENTRY_NOT_GENUINE_INCORPORATION_GRANT_OR_ACCEPTANCE',
        findings=[], criteria=rec['criteria'],
        counts=dict(review_criteria=len(CRITERIA), additional_rejections=len(CASES),
                    input_pins=1485, preserved_published_files=1170),
        additional_I336_rejections=mutations(rd(SUBJECT)),
        clarifications=[
            'Zero material dependencies for preparation.Eight original exclusion cards and exact I289 communication/future decision boundary retained,not genuine denial incorporation/positive faculty/acceptance.',
            'Genuine own competent review still needed for complete scope/implicit later-stage faculty/unknown extra action/scope transfer.Only genuine joint exact IPD09 incorporates denials with all bindings/current validity,no prior self grant/actual delivery/effective rejection for preparation.',
            'Ambiguity/permission leak needs own deferral/revision,no execution to resolve or fabricated incident/reason/decision.Negative scope available locally not genuine review or external absence of leaks.',
            'Two original forms/source guide/optional denial guide empty,six actual lists empty,five steps/four dispositions unperformed.No operational intake/verification/acceptance/decision/attempt created.',
            'First legitimate context/reference/custodian/gap may precede DB01/IPD/request approval,identified issuer/full final proof.No guide/new gate/lot/RT/acceptance phase.Independent exact own authority still needed for external inquiry/contact/fetch/private access.',
            'Own authorized documentary stdlib checks and requested public Git commit/push not product/protocol execution or automatic future private response publication.No sensitive access/delivery/publication faculty created.',
            'Original attempt/denial/change/IPD11 prior rule and deferred actual outcome,full DB01/A01/R06/R08/exclusions/invalidation/Readers/CE12 boundaries intact.Same assistant review not actor independence or genuine acceptance.All12 IPD and D5 pending.'
        ],
        method=dict(separate_action_unit_dependency_clause_template_phase_state_and_text_checks=True,
                    historical_audits_imported_or_executed=False, prior_generator_reproduction_claimed=False),
        provenance=dict(same_assistant_chat_as_preparation=True, actor_independent=False,
                        competent_authority_review=False, separate_R08_acceptance=False),
        current_effect=rec['current_effect'],
        limitations=[
            'Documentary review only,no genuine own competent scope review/denial incorporation/acceptance,authority/grant/contact/attempt/event created.',
            'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.',
            'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'
        ],
        work_unit=dict(over400_lines_declared=True, no_PR_requested=True,
                       established_documentary_main_chain=True, rollback_files=sorted(FILES),
                       verification_command='python3 docs/validation/D5-I336-audit.py',
                       expected_result=STATUS,
                       runtime_harness='N/A: documentary stdlib JSON/Git/hash/text/memory mutations and limited publication hygiene only;no product/component boundary.'),
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_denial_incorporation_authority_grant_delivery_or_automatic_response_publication=True))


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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1165'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1170 and seal['preserved_published1170']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1485,preserved_published_files=1170,
      publication=publication_check(),findings=[],actual_IPD08_satisfied=False,actual_denial_review_or_incorporation_verified=False,actual_attempt_count=0,actual_IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
