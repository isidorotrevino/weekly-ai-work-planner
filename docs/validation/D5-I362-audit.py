#!/usr/bin/env python3
"""I362 separate documentary review; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '5a5225a5aa040d0539e097838328b72ca96a825e'
PLAN = P + 'D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE.json'
ORIGINAL_PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I333-IPD07-VALIDITY-EVIDENCE-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I334-I333-documentary-review.json'
LATEST = P + 'D5-I360-I359-documentary-review.json'
ISSUER = P + 'D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE.json'
ISSUER_REVIEW = P + 'D5-I322-I321-documentary-review.json'
SUBJECT = P + 'D5-I361-IPD07-VALIDITY-EVIDENCE-CANDIDATE.json'
OLD_SEAL = P + 'D5-I361-integrity.json'
PRIOR_FILES = {SUBJECT, OLD_SEAL, P + 'D5-I361-audit.py', P + 'D5-I361-preparation-check.json',
               'docs/design/D5-I361-IPD07-VALIDITY-EVIDENCE.md'}
RECON = P + 'D5-I362-I361-source-reconstruction.json'
REVIEW = P + 'D5-I362-I361-documentary-review.json'
AUDIT = P + 'D5-I362-audit.py'
SEAL = P + 'D5-I362-integrity.json'
DOC = 'docs/design/D5-I362-I361-IPD07-WINDOW-CURRENTNESS-REVOCATION-REENTRY-REVIEW.md'
FILES = {RECON, REVIEW, AUDIT, SEAL, DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_I347_IPD07_WINDOW_CURRENTNESS_REVOCATION_REENTRY_REVIEW_NO_VALIDITY_VERIFICATION_GRANT_OR_ADMISSION'
EXTRA_CONTROLS = [
    'original_IPD01_only_material_dependency_not_satisfied_flag_or_prior_IPD09_grant',
    'seven_original_validity_cards_source_and_review_empty_no_actual_validity_verified',
    'no_metadata_host_Git_hash_silence_or_missing_end_as_currentness_nonrevocation_or_unlimited_validity',
    'no_invented_start_end_duration_timezone_inclusivity_TTL_refresh_deadline_or_time_guarantee',
    'required_unknown_expired_revoked_or_conflicting_validity_defers_action_no_renewal_extension_retry_or_count_reset',
    'no_clock_timer_scheduler_polling_probe_runtime_platform_or_validity_engine_created',
    'source_consistency_across_issuer_operator_recipients_channel_payload_action_not_extra_material_dependencies',
    'empty_validity_review_guides_optional_for_first_legitimate_lead_no_new_entry_gate_or_acceptance_phase'
]
CONTROL_KEYS = ['metadata_date_not_validity_evidence',
 'no_host_Git_timestamp_deadline_TTL_or_unlimited_window_inference',
 'no_absence_of_revocation_as_currentness_proof',
 'no_polling_probe_scheduler_clock_runtime_or_platform_verification',
 'unknown_time_currentness_revocation_required_constraints_stay_unknown_and_defer_action',
 'no_prior_IPD09_approval_or_actual_delivery_needed_for_preparation',
 'positive_action_requires_genuine_own_decision_current_validity_and_all_exact_bindings',
 'no_automatic_renewal_extension_retry_dispatch_or_reuse_of_expired_authority',
 'changed_source_scope_actor_policy_epoch_validity_invalidates_affected_A01_A08_no_transfer_rebind',
 'no_contact_lookup_fetch_private_credential_access_provision_configuration_or_quota_change',
 'candidate_not_clock_service_timer_counter_ledger_or_delivery_engine',
 'raw_hash_or_declared_claim_not_authenticity_authority_currentness_independence_or_acceptance',
 'no_new_gate_lot_RT_or_entry_acceptance_phase',
 'IPD11_trace_rule_before_decision_actual_outcome_only_after_authorized_performed_delivery',
 'no_private_material_auto_commit_or_new_Reader_input',
 'no_transport_Reader_global_cost_capacity_CPU_or_service900_proof',
 'no_EA_nomination_enrollment_scope_adoption_intake_verification_acceptance_or_execution']
CARD_CHECKS = [('source_and_own_faculty',
  ['Existing genuine issuer source chain',
   'own legitimate reading/supply basis and provenance',
   'not genuine faculty']),
 ('window_and_limits',
  ['Own source-supported authorization window',
   'unknown start/end/duration/timezone/inclusivity remain unknown',
   'no invented TTL/deadline or unlimited validity from missing end']),
 ('exact_scope',
  ['consistent with issuer/operator/recipient/channel/payload/action',
   'no transfer of interval or authority']),
 ('currentness',
  ['Genuine source-linked currentness basis',
   'host date,Git time,document metadata,hash,availability or silence do not prove active '
   'authority']),
 ('revocation',
  ['Genuine source-linked revocation/suspension/withdrawal conditions',
   'no revocation received is not evidence of non-revocation',
   'unknown stays unknown']),
 ('consistency_and_changes',
  ['complete sources and issuer/operator/recipient/channel evidence',
   'unknown,expired,revoked or incompatible source keeps pending',
   'invalidates affected reviews without automatic transfer or rebind']),
 ('own_review_and_joint_decision',
  ['Competent eligible own-authority actor',
   'currentness,revocation,scope,limits and reasons',
   'only genuine IPD09 joint exact own decision binds actual interval',
   'no prior grant needed'])]
STEP_CHECKS = [['legitimate lead/gap may be supplied before issuer review or IPD09 grant',
  'no authority inferred'],
 ['genuinely existing validity sources are legitimately supplied under own reading/share basis',
  'preserve original clauses/provenance and unknowns',
  'do not fetch/contact/poll/probe'],
 ['complete issuer/operator/recipient/channel/payload/action sources',
  'unknown,expired,revoked or incompatible required source keeps pending',
  'no host date or invented deadline/schedule/time guarantee'],
 ['Genuine competent eligible own-authority reviewer',
  'complete sources,reasons and applicable scope/limits',
  'IPD09 can jointly bind actual authorization interval only if genuine',
  'no prior approval of itself or actual delivery prerequisite'],
 ['invalidate affected A01-A08 before progress',
  'refixing/own review/new exact decision where required',
  'no automatic renewal/extension/retry/dispatch or authority transfer',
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
    task=plan['acquisition_tasks'][6]
    assert d['schema']=='d5.i361-ipd07-validity-evidence-candidate.v1'
    assert d['increment']=='I361' and d['date']=='2026-12-07' and d['timezone']=='Europe/Madrid'
    assert d['base_commit']=='63715313ba9fd361658d19b8d94d596659d133d4'
    assert d['status']=='PASS_STATIC_SOURCE_ONLY_I347_IPD07_VALIDITY_EVIDENCE_PREPARED_NO_WINDOW_CURRENTNESS_REVOCATION_GRANT_OR_ADMISSION'
    assert d['candidate_id']=='IPD347-07-VALIDITY-EVIDENCE-CANDIDATE-01'
    assert d['task_source']==pin(PLAN,'/acquisition_tasks/6') and d['exact_acquisition_task']==task
    assert d['action_source']==pin(ORIGINAL_PLAN,'/evidence_actions/6')
    assert d['exact_action']==task['exact_original_action']==rd(ORIGINAL_PLAN)['evidence_actions'][6]==prior['exact_action']
    assert d['original_unit_source']==pin(ORIGINAL,'/resolution_units/6')
    assert d['exact_original_unit']==original['resolution_units'][6]==prior['exact_original_unit']
    assert d['exact_original_unit']['exact_requirement']==q['authorization_binding_requirements'][6]
    assert d['original_request']==pin(REQUEST) and d['historical_candidate']==pin(PRIOR)
    assert d['historical_documentary_review']==pin(PRIOR_REVIEW) and rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    assert d['latest_review']==pin(LATEST) and rd(LATEST)['subject']==pin(P+'D5-I359-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json')
    assert d['material_preparation_dependencies']==task['original_material_dependencies']==['IPD01']
    assert d['conditional_genuine_work']==task['conditional_genuine_work']
    assert d['expected_material_or_own_review_output']==task['expected_material_or_own_review_output']
    assert 'including unknown/expired/revoked/conflicting limits' in d['conditional_genuine_work']
    assert 'No host date,TTL/deadline,unlimited-window/silence inference,polling or clock probe' in d['conditional_genuine_work']
    assert 'no actual interval approved' in d['expected_material_or_own_review_output']
    historical_dependency=dict(id='IPD01',action_source=pin(ORIGINAL_PLAN,'/evidence_actions/0'),
        exact_action=rd(ORIGINAL_PLAN)['evidence_actions'][0],candidate_source=pin(ISSUER),
        documentary_review_source=pin(ISSUER_REVIEW),documentary_basis_not_genuine_review_approval_or_authority=True,
        actual_preexisting_issuer_faculty_or_genuine_review=None,binding_satisfied=False,
        unverified_legitimate_lead_may_precede_issuer_review=True)
    assert prior['material_dependencies']==[historical_dependency]
    current_candidate=P+'D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE-CANDIDATE.json'
    current_review=P+'D5-I350-I349-documentary-review.json'
    assert d['material_dependencies']==[{**historical_dependency,
        'current_task_source':pin(PLAN,'/acquisition_tasks/0'),
        'current_candidate_source':pin(current_candidate),'current_documentary_review_source':pin(current_review)}]
    assert rd(current_review)['subject']==pin(current_candidate)
    assert rd(current_candidate)['exact_original_unit']==original['resolution_units'][0]
    packet=d['first_material_packet']
    assert packet==plan['first_material_packet']
    assert packet['actual_supplier_or_custodian'] is None and packet['actual_material_or_gap_received'] is None
    assert packet['actual_material_received'] is False and packet['actual_external_inquiry_authorized'] is False
    assert packet['identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead'] is True
    assert packet['complete_source_chain_and_own_review_required_for_positive_decision'] is True
    assert packet['expected_reference_not_actual_access_or_contact_permission'] is True
    assert packet['external_route_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty'] is True
    assert packet['no_independent_external_faculty_means_stop_that_route_not_global_absence'] is True
    assert d['execution_authorized_by_candidate'] is False
    assert rd(ISSUER_REVIEW)['subject'] == pin(ISSUER)
    assert rd(ISSUER)['exact_original_unit'] == original['resolution_units'][0]
    assert d['material_cards'] == prior['material_cards'] and len(d['material_cards']) == 7
    for i, (row, (topic, clauses)) in enumerate(zip(d['material_cards'], CARD_CHECKS), 1):
        assert row['id'] == 'V%02d' % i and row['topic'] == topic
        assert all(clause in row['required_genuine_material'] for clause in clauses)
        assert row['actual_source_or_material'] is None and row['actual_own_review'] is None
        assert row['verified'] is False
    source = d['source_validity_template']
    assert source == prior['source_validity_template']
    assert set(source) == set('legitimately_supplied_existing_source_body_locator_and_provenance own_reading_supply_custody_basis source_issuer_and_preexisting_faculty_chain exact_window_scope_clauses_and_limits source_supported_start_end_duration_timezone_boundary_semantics currentness_basis_applicability_and_provenance revocation_conditions_status_and_source_provenance consistency_with_issuer_operator_recipient_channel_payload_action known_gaps_or_conflicts actual_genuine_verification_performed'.split())
    assert source['actual_genuine_verification_performed'] is False
    assert all(v is None for k, v in source.items() if k != 'actual_genuine_verification_performed')
    assert d['genuine_review_template'] == dict(
        actual_reviewer_identity_eligibility_and_own_faculty=None, complete_sources_reviewed=[],
        applicable_source_window_scope_currentness_revocation_limits_and_reasons=None,
        review_body_locator_bytes_digest_provenance=None, actual_genuine_review_or_decision_created=False)
    assert d['source_record_guide'] == plan['source_record_guide']
    assert d['validity_record_guide'] == dict(
        actual_source_supported_window_and_temporal_interpretation=None,
        actual_exact_scope_and_cross_source_consistency=None,
        actual_currentness_and_revocation_sources_provenance=None,
        actual_genuine_own_review_body_scope_faculty_and_reasons=None,
        actual_validity_verified=False, optional_not_required_to_supply_first_legitimate_lead=True)
    assert d['actual_records'] == dict(validity_sources=[], currentness_or_revocation_evidence=[],
        genuine_reviews=[], reasoned_decisions=[], gaps_or_changes=[], deliveries_or_receipts=[])
    assert d['actual_state'] == dict(
        actual_authority_or_custodian=None, actual_authorization_window_scope_or_limits=None,
        actual_source_start_end_duration_timezone_or_time=None, actual_currentness_basis_or_status=None,
        actual_revocation_conditions_or_status=None, actual_consistency_review=None,
        actual_external_validity_source_inventory=None, actual_genuine_own_review=None,
        actual_IPD07_satisfied=False, actual_I291_unit_performed_or_completed=False,
        actual_IPD09_grant=False, actual_attempt_count=0, request_sent=False, handoff_sent=False,
        SD01_active=True, actual_IPD07_completed=False, actual_I319_genuine_action_performed=False,
        actual_I347_task_performed=False,actual_I347_task_completed=False,actual_genuine_material_received=False)
    assert type(d['actual_state']['actual_attempt_count']) is int
    assert d['conditional_future_steps'] == prior['conditional_future_steps']
    assert len(d['conditional_future_steps']) == 5
    for i, (row, clauses) in enumerate(zip(d['conditional_future_steps'], STEP_CHECKS), 1):
        assert row['id'] == 'P%02d' % i and row['performed'] is False and row['actual_result'] is None
        assert all(clause in row['conditional_action'] for clause in clauses)
    assert d['conditional_dispositions'] == plan['conditional_dispositions']
    assert len(d['conditional_dispositions']) == 4
    assert all(row['performed'] is False and row['actual_result'] is None for row in d['conditional_dispositions'])
    assert set(d['preserved_validity_controls']) == set(CONTROL_KEYS)
    assert all(d['preserved_validity_controls'][k] is True for k in CONTROL_KEYS)
    assert d['preserved_validity_controls']==prior['preserved_validity_controls']
    assert d['preserved_evidence_controls']==prior['scope_controls'] and len(d['preserved_evidence_controls'])==31
    assert all(v is True for v in d['preserved_evidence_controls'].values())
    assert d['original_action_limits'] == q['proposed_action_limits'] == prior['original_action_limits']
    assert d['first_genuine_input'] == plan['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == plan['access_controls'] == original['access_controls']
    assert d['preserved_requirements'] == plan['preserved_requirements']
    assert len(d['preserved_requirements']) == 17
    assert len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert d['inherited_plan_state'] == plan['actual_state']
    expected_controls = set(plan['scope_controls']) | set(EXTRA_CONTROLS)
    assert set(d['scope_controls']) == expected_controls and all(d['scope_controls'][k] is True for k in expected_controls)
    assert d['current_effect'] == {**rd(LATEST)['current_effect'], 'I347_IPD07_validity_evidence_documentary_prepared':True}
    assert d['producer'] == dict(same_assistant_documentary_preparation_only=True,
        actor_independent=False, competent_authority_review=False, separate_R08_acceptance=False)
    assert d['publication']['publication_not_validity_verification_authority_grant_contact_permission_or_acceptance'] is True
    text = (ROOT / 'docs/design/D5-I361-IPD07-VALIDITY-EVIDENCE.md').read_text()
    for phrase in [
        'IPD07 sigue pendiente', 'no ventana ni prueba de vigencia',
        'Las fuentes pueden expresar condiciones distintas de fechas',
        'se conserva su significado propio', 'No recibir revocación no prueba ausencia de revocación',
        'sin emisor identificado o prueba final completa',
        'Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01',
        'el máximo no concede intento o techo total conocido',
        'exigirla no concede retry, reinicia conteos',
        'No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text, phrase
    pointers(d)
    return dict(original_IPD07_actions=1, material_dependencies=1, validity_cards=7,
        empty_original_templates=2, empty_actual_lists=6, unperformed_future_steps=5,
        unperformed_dispositions=4, scope_controls=39, preserved_validity_controls=17,preserved_evidence_controls=31,
        actual_I347_task_performed=False,actual_genuine_material_received=False,
        actual_window_scope_limits=None, actual_currentness=None, actual_revocation=None,
        actual_validity_verified=False, actual_IPD07_satisfied=False, actual_IPD09_grant=False,
        actual_attempt_count=0, actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in rd(PRIOR)['preserved_validity_controls']:
    CASES.append((k, ('preserved_validity_controls', k), False))
for k in rd(PRIOR)['scope_controls']:
    CASES.append((k, ('preserved_evidence_controls', k), False))
for i in range(7):
    for key, value in [('actual_source_or_material', {}), ('actual_own_review', {}), ('verified', True)]:
        CASES.append(('card_%d_%s' % (i, key), ('material_cards', i, key), value))
for k, v in rd(PRIOR)['source_validity_template'].items():
    CASES.append(('source_template_' + k, ('source_validity_template', k), True if v is False else 'INVENTED'))
for k in rd(PRIOR)['actual_records']:
    CASES.append(('actual_record_' + k, ('actual_records', k), [{}]))
for k, v in rd(PRIOR)['actual_state'].items():
    CASES.append(('state_' + k, ('actual_state', k), 1 if type(v) is int else not v if type(v) is bool else 'INVENTED'))
for key,value in rd(PRIOR)['validity_record_guide'].items():
    CASES.append(('validity_guide_'+key,('validity_record_guide',key),
                  not value if type(value) is bool else 'INVENTED'))
for key,value in rd(PRIOR)['genuine_review_template'].items():
    CASES.append(('review_template_'+key,('genuine_review_template',key),
                  not value if type(value) is bool else [{}] if value==[] else 'INVENTED'))
CASES.extend([
 ('wrong_task',('task_source','json_pointer'),'/acquisition_tasks/5'),
 ('issuer_current_task_wrong',('material_dependencies',0,'current_task_source','json_pointer'),'/acquisition_tasks/6'),
 ('I347_work_performed',('actual_state','actual_I347_task_performed'),True),
 ('I347_work_completed',('actual_state','actual_I347_task_completed'),True),
 ('genuine_material_received',('actual_state','actual_genuine_material_received'),True),
 ('execution_granted',('execution_authorized_by_candidate',),True),
 ('first_lead_needs_full_proof',('first_material_packet','identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead'),False),
 ('external_inquiry_granted',('first_material_packet','actual_external_inquiry_authorized'),True)
])
CASES.extend([
    ('wrong_action', ('action_source', 'json_pointer'), '/evidence_actions/5'),
    ('dependencies_waived', ('material_preparation_dependencies',), []),
    ('prior_grant_dependency', ('material_preparation_dependencies',), ['IPD01', 'IPD09']),
    ('issuer_satisfied', ('material_dependencies', 0, 'binding_satisfied'), True),
    ('issuer_review_invented', ('material_dependencies', 0, 'actual_preexisting_issuer_faculty_or_genuine_review'), {}),
    ('validity_verified', ('validity_record_guide', 'actual_validity_verified'), True),
    ('guide_mandatory', ('validity_record_guide', 'optional_not_required_to_supply_first_legitimate_lead'), False),
    ('genuine_reviewer_invented', ('genuine_review_template', 'actual_reviewer_identity_eligibility_and_own_faculty'), {}),
    ('genuine_review_created', ('genuine_review_template', 'actual_genuine_review_or_decision_created'), True),
    ('genuine_action_performed', ('actual_state', 'actual_I319_genuine_action_performed'), True),
    ('IPD07_completed', ('actual_state', 'actual_IPD07_completed'), True),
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
 ('wrong_schema',('schema',),'INVENTED'),('wrong_increment',('increment',),'INVENTED'),
 ('wrong_base',('base_commit',),'INVENTED'),('wrong_status',('status',),'INVENTED'),
 ('positive_review_waived',('first_material_packet','complete_source_chain_and_own_review_required_for_positive_decision'),False),
 ('reference_as_permission',('first_material_packet','expected_reference_not_actual_access_or_contact_permission'),False),
 ('inquiry_faculty_waived',('first_material_packet','external_route_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty'),False),
 ('route_stop_as_absence',('first_material_packet','no_independent_external_faculty_means_stop_that_route_not_global_absence'),False),
 ('lead_after_issuer',('material_dependencies',0,'unverified_legitimate_lead_may_precede_issuer_review'),False),
 ('wrong_issuer_pointer',('material_dependencies',0,'action_source','json_pointer'),'/evidence_actions/1'),
 ('metadata_as_window',('validity_record_guide','actual_source_supported_window_and_temporal_interpretation'),'HOST_DATE'),
 ('silence_as_currentness',('validity_record_guide','actual_currentness_and_revocation_sources_provenance'),'NO_NOTICE_MEANS_ACTIVE'),
 ('retry_granted',('original_action_limits','automatic_retry'),True)
])
for i in range(7):
    CASES.append(('card_%d_boundary_removed'%i,('material_cards',i,'required_genuine_material'),'INVENTED'))
for i in range(5):
    CASES.append(('step_%d_boundary_removed'%i,('conditional_future_steps',i,'conditional_action'),'INVENTED'))
CRITERIA = ['Exact I347 IPD07 task,I319 action,I291 unit and original I289 requirement/source pointers match '
 'and remain pending.',
 'IPD01 sole material dependency,historical I321/I322 and current I349/I350 pairs/tasks and '
 'original action coherent,not satisfied/genuine faculty.',
 'I333/I334 and I305/I306 historical candidate/review preserved,I360 continuity pinned,no '
 'supersession,approval transfer or new IPD06 dependency.',
 'V01 existing issuer chain,own reading/supply basis,custodian/provenance not candidate or '
 'retroactive declaration.',
 'V02 own source-supported window and limits,unknown start/end/duration/timezone/inclusivity not '
 'invented.',
 'No missing-end unlimited validity,TTL/deadline/refresh schedule or time guarantee inferred.',
 'Temporal clauses retain own source meaning,not necessarily dates or new clock-format protocol.',
 'Host/Git/preparation date and timezone metadata not actual window or currentness evidence.',
 'V03 consistent issuer/operator/recipients/channel/payload/action scope,no interval/authority '
 'transfer.',
 'Cross-source consistency not expanded material dependency list or prior approved flags.',
 'V04 genuine currentness basis/applicability/provenance and own review,not '
 'hash/availability/metadata/silence.',
 'V05 revocation/suspension/withdrawal conditions and applicable status under own scope,no notice '
 'not nonrevocation.',
 'V06 required unknown/expired/revoked/incompatible source keeps pending,no assistant '
 'positive/reject/defer decision.',
 'Affected A01-A08 invalidation before progress when source/actor/body/scope/epoch/policy/validity '
 'changes,no transfer/rebind.',
 'V07 competent eligible own-authority review with full sources/reasons still missing,same '
 'assistant/PASS not authority or R08.',
 'Genuine joint IPD09 binds actual interval only if genuine,no prior grant of itself or actual '
 'delivery prerequisite.',
 'Seven original cards exact,source/review null and verifiedfalse,no invented '
 'people/intervals/calendar/provider.',
 'Source template exact empty fields,verificationfalse,source access/custody basis not inferred '
 'from locator/hash.',
 'Genuine review template reviewer/faculty/reasons/body null,sources empty,decisioncreatedfalse.',
 'I347 source guide exact,own validity guide empty and optional for first legitimate lead,no '
 'operational schema.',
 'Six actual lists empty,no external source/currentness/revocation/review/decision/event receipt '
 'fabricated.',
 'Actual authority/window/scope/time/currentness/revocation/consistency/review/inventory '
 'null,unknown notzero/valid/nonrevoked.',
 'IPD07/I291/I319 completion/grant/envíosfalse,attempts integer0/SD01active,no external global '
 'absence inferred.',
 'Five original future steps exact clauses retained,unperformed/resultsnull,not new lots/phases.',
 'Four original I319 dispositions exact,unperformed/resultsnull,no genuine sufficiency decision '
 'from plan.',
 '39 own controls,31 historical evidence controls and17 original validity controls true,no '
 'polling/probe/runtime clock/platform/validity engine.',
 'No automatic renewal/extension/retry/dispatch/expired-authority reuse,new exact decision not '
 'grant or counter reset.',
 'Original one attempt per explicitly approved unique endpoint finite list,maximum not grant/known '
 'aggregate ceiling.',
 'No automatic followup/forward/extra recipient/channel/payload/response fetch or '
 'atomicity/durability/service guarantee.',
 'Separate explicitly authorized positive action before dispatch,not automatic from '
 'collection/review/decision/annotation.',
 'Legitimate existing context/reference/custodian/gap may precede DB01/IPD/request '
 'approval,identified issuer/full final proof.',
 'Five context fields not five DB01 genuine groups/full A01;no mandatory guide/new '
 'gate/lot/RT/entry acceptance phase.',
 'Independent exact own actor/source/channel/purpose/data/cost/access authority for external '
 'inquiry/contact/private access,no missing-grant bootstrap.',
 'IPD11 own trace rule/faculty/scope prior,actual outcome only after authorized performed future '
 'delivery,not new predecision gap.',
 'Full DB01/A01/RT02-RT05/criteria/outputs/genuine R06R08 intact,no EA nomination/enrollment/scope '
 'adoption/intake/acceptance/RQ02.',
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
 'audit execution/genuine validity verification.',
 '1615 pins against frozen base blobs,1300 published files preserved,global same37 historical '
 'findings/no own new configured patterns.',
 'Exact I347 conditional work/output retained:source clauses and temporal '
 'meaning,unknown/expired/revoked/conflicting limits,no '
 'host-date/TTL/deadline/unlimited-window/silence inference or probes;no actual interval approved.',
 'I347 first packet source/custodian/material null,received/inquiryfalse:refers to genuine input '
 'and does not mark locally available payload missing.',
 'I347 genuine task performed/completed and genuine material receipt false,execution '
 'unauthorized;no validity verification or review manufactured from preparation.',
 'Optional first lead without identified issuer/final proof does not waive actually required '
 'complete sources/reviews for positive decision;genuine reject/defer needs actual '
 'actor/faculty/body/reasons,no invented positive evidence.']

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
    assert len(pins)==1615
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i362-source-reconstruction.v1',increment='I362',date='2026-12-07',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I347_IPD07_validity_evidence_documentary_reviewed':True})
def build_review(rec):
    return dict(
        schema='d5.i362-documentary-review.v1', increment='I362', date='2026-12-07',
        timezone='Europe/Madrid', base_commit=BASE, status=STATUS,
        subject=pin(SUBJECT), reconstruction=pin(RECON),
        verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_WINDOW_CURRENTNESS_REVOCATION_REENTRY_NOT_GENUINE_VALIDITY_VERIFICATION_GRANT_OR_ACCEPTANCE',
        findings=[], criteria=rec['criteria'],
        counts=dict(review_criteria=len(CRITERIA), additional_rejections=len(CASES),
                    input_pins=1615, preserved_published_files=1300),
        additional_I362_rejections=mutations(rd(SUBJECT)),
        clarifications=[
            'IPD01 remains sole original material dependency.Historical I321/I322 and current I349/I350 plus I333/I334/I305/I306 documentary sources not genuine authority/currentness review or satisfied bindings.I360 continuity not new material dependency.',
            'Window and temporal clauses retain source meaning.Unknown start/end/duration/timezone/inclusivity/currentness/revocation remain unknown.No host/Git/document date,hash,availability,silence or missing end as validity/nonrevocation/unlimited window.',
            'Source consistency across issuer/operator/recipient/channel/payload/action not extra material dependencies or prior approved flags.IPD09 binds exact actual interval only if genuine,not prior grant of itself or actual delivery required to prepare.',
            'Required unknown/expired/revoked/conflicting validity keeps pending.No renewal/extension/reuse/retry/count reset,time guarantee,clock/timer/scheduler/polling/probe/validity engine created or performed.',
            'Seven cards/two original forms/source guide/optional validity guide empty.Six actual lists empty,five steps/four dispositions unperformed.No genuine decision or event fabricated.',
            'First legitimate context/reference/custodian/gap may precede DB01/IPD/request approval,identified issuer or full final proof.No guide/new gate/lot/RT/acceptance phase.Independent exact own authority still needed for external inquiry/contact/fetch/private access.',
            'Original action limits/IPD11 prior rule and deferred actual outcome,full DB01/A01/R06/R08/exclusions/invalidation/private publication/Readers/CE12 boundaries intact.Same assistant documentary review not authority verification,actor independence or acceptance.All12 IPD and D5 pending.'
        ],
        method=dict(separate_action_unit_dependency_clause_template_phase_state_and_text_checks=True,
                    historical_audits_imported_or_executed=False, prior_generator_reproduction_claimed=False),
        provenance=dict(same_assistant_chat_as_preparation=True, actor_independent=False,
                        competent_authority_review=False, separate_R08_acceptance=False),
        current_effect=rec['current_effect'],
        limitations=[
            'Documentary review only,no genuine source or own competent review received,validity/window/currentness/revocation verified,interval bound,grant/contact/attempt/acceptance created.',
            'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.',
            'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'
        ],
        work_unit=dict(over400_lines_declared=True, no_PR_requested=True,
                       established_documentary_main_chain=True, rollback_files=sorted(FILES),
                       verification_command='python3 docs/validation/D5-I362-audit.py',
                       expected_result=STATUS,
                       runtime_harness='N/A: documentary stdlib JSON/Git/hash/text/memory mutations and limited publication hygiene only;no product/component boundary.'),
        publication=dict(commit_and_push_requested=True,
            publication_not_validity_verification_authority_grant_contact_permission_or_acceptance=True))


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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1295'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1300 and seal['preserved_published1300']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1615,preserved_published_files=1300,
      publication=publication_check(),findings=[],actual_I347_task_performed=False,actual_genuine_material_received=False,actual_IPD07_satisfied=False,actual_validity_verified=False,actual_attempt_count=0,actual_IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
