#!/usr/bin/env python3
"""I332 separate action/attempt documentary review; no historical audit or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='a3714ce2b1b906df089feb38614c0c7b4f12c7bf'
PLAN=P+'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR=P+'D5-I303-IPD06-ACTION-ATTEMPT-LIMITS-CANDIDATE.json'
PRIOR_REVIEW=P+'D5-I304-I303-documentary-review.json'
LATEST=P+'D5-I330-I329-documentary-review.json'
SUBJECT=P+'D5-I331-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json'
OLD_SEAL=P+'D5-I331-integrity.json'
PRIOR_FILES={SUBJECT,OLD_SEAL,P+'D5-I331-audit.py',P+'D5-I331-preparation-check.json','docs/design/D5-I331-IPD06-ACTION-ATTEMPT-EVIDENCE.md'}
RECON=P+'D5-I332-I331-source-reconstruction.json'
REVIEW=P+'D5-I332-I331-documentary-review.json'
AUDIT=P+'D5-I332-audit.py'
SEAL=P+'D5-I332-integrity.json'
DOC='docs/design/D5-I332-I331-IPD06-ACTION-ATTEMPT-REENTRY-REVIEW.md'
FILES={RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD06_ACTION_ATTEMPT_REENTRY_REVIEW_NO_APPROVAL_ATTEMPT_GRANT_OR_ADMISSION'
SCOPE_KEYS=['plan_only_no_material_contact_delivery_or_decision_performed', 'original_twelve_bindings_groups_and_material_dependencies_not_new_lots_or_gates', 'first_legitimate_context_reference_custodian_or_gap_before_DB01_IPD_or_request_approval', 'record_guide_not_mandatory_lead_intake_checklist_or_new_protocol_acceptance', 'external_inquiry_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty', 'expected_sources_not_received_material_or_contact_permission_no_missing_grant_bootstrap', 'IPD05_local_payload_available_own_content_review_missing_no_new_payload_acquisition', 'IPD09_joint_binding_endpoint_decision_no_prior_self_grant_or_presatisfied_flags', 'IPD11_trace_rule_faculty_scope_predecision_actual_outcome_only_after_authorized_performed_future_delivery', 'IPD12_no_self_approval_future_event_gap_or_global_absence_inference', 'any_actually_required_missing_source_binding_faculty_scope_currentness_constraint_no_grant_no_send_SD01', 'no_genuine_reject_defer_or_positive_decision_fabricated_from_plan_PASS_or_pending_state', 'no_invented_people_channels_calendar_provider_duration_external_count_or_unavailable_response', 'no_auto_dispatch_after_collection_review_decision_annotation_separate_authorized_action_before_dispatch', 'original_attempt_denial_change_uncertainty_no_free_retry_and_all_inherited_boundaries_intact', 'affected_A01_A08_invalidation_before_progress_no_transfer_supersession_rebind', 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_or_Reader_input', 'full_DB01_A01_RT02_RT05_genuine_R06_R08_not_satisfied_by_IPD_contact_permission', 'all14_exclusions_no_W02_acceptance_future_roster_CE10_reverse_gate_or_blanket_R01_R02', 'both_Readers_global_costs_caps_guards_outputs_quotas_reserves_unchanged_no_fit_CPU900_or_free_work', 'CE12_private_deferred_no_final_event_new_entry_prelaunch_condition_claim_not_own_precondition', 'same_assistant_checks_not_genuine_competent_independent_authority_review_or_R08_acceptance', 'no_product_component_crypto_probe_config_or_quota_reserve_change', 'original_IPD03_IPD04_IPD05_material_dependencies_not_satisfied_flags_or_prior_IPD09_grant', 'proposed_finite_mapping_not_approved_endpoint_list_no_new_prior_approval_or_actual_delivery_gate', 'one_attempt_per_explicitly_approved_unique_endpoint_not_grant_or_known_total_ceiling', 'endpoint_identity_and_attempt_unit_provider_transport_retries_require_genuine_own_sources_no_free_hidden_retries', 'uncertain_partial_failed_expired_stop_further_action_new_exact_own_decision_not_retry_entitlement_or_count_reset', 'no_attempt_counter_engine_scheduler_implementation_ledger_or_transport_guarantee_created', 'known_local_payload_bytes_not_genuine_recipient_channel_content_scope_review_or_action_approval', 'empty_templates_optional_for_first_legitimate_lead_not_new_entry_acceptance_phase']
DEPENDENCIES=[('IPD03',2,P+'D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json',P+'D5-I326-I325-documentary-review.json'),
 ('IPD04',3,P+'D5-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json',P+'D5-I328-I327-documentary-review.json'),
 ('IPD05',4,P+'D5-I329-IPD05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE.json',P+'D5-I330-I329-documentary-review.json')]
OUTCOME_CLAUSES=[
 ('NO_GENUINE_GRANT_OR_EXACT_FINITE_SCOPE',['Do not act','Preparing rules does not require prior grant,positive action does']),
 ('KNOWN_COMPLETED_FUTURE_AUTHORIZED_ATTEMPT',['Only record actual outcome under own authority','no followup/forward/response fetch or new attempt from success','Ack not authority']),
 ('UNCERTAIN',['Stop further action','no presumed non-delivery or reset of count','new exact own decision required']),
 ('PARTIAL',['Stop further action','no completing fragments/re-sending remaining files/other endpoint automatically','New exact own decision']),
 ('FAILED',['No automatic retry or inferred unused entitlement','new exact own decision before further attempt']),
 ('EXPIRED',['No reuse/extension/automatic retry of expired authority','separately new exact own decision']),
 ('CHANGED_SCOPE_OR_SOURCE',['Invalidate affected','new fixed scope and own decision,no approval transfer or rebind']),
 ('AMBIGUOUS_ENDPOINT_EQUALITY_OR_ATTEMPT_UNIT',['Defer action','genuinely source-supported and decided','no string dedup,assumed provider retry/atomicity/durability or credential/network probe'])]
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)

def inspect(d):
    plan,original,q,prior=rd(PLAN),rd(ORIGINAL),rd(REQUEST),rd(PRIOR)
    assert d['candidate_id']=='IPD319-06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE-01'
    assert d['action_source']==pin(PLAN,'/evidence_actions/5') and d['exact_action']==plan['evidence_actions'][5]
    assert d['original_unit_source']==pin(ORIGINAL,'/resolution_units/5')
    assert d['exact_original_unit']==original['resolution_units'][5]==d['exact_action']['exact_original_unit']==prior['exact_unit']
    assert d['original_request']==pin(REQUEST) and d['historical_candidate']==pin(PRIOR)
    assert d['historical_documentary_review']==pin(PRIOR_REVIEW) and rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    assert d['latest_review']==pin(LATEST) and d['material_preparation_dependencies']==['IPD03','IPD04','IPD05']
    assert len(d['material_dependencies'])==3
    for dep,(identity,i,candidate,review) in zip(d['material_dependencies'],DEPENDENCIES):
        assert dep==dict(id=identity,action_source=pin(PLAN,'/evidence_actions/'+str(i)),exact_action=plan['evidence_actions'][i],
          candidate_source=pin(candidate),documentary_review_source=pin(review),documentary_basis_not_genuine_review_approval_or_authority=True,
          exact_local_payload_available_only=identity=='IPD05',actual_genuine_scope_review_or_binding_approval=None,binding_satisfied=False)
        assert rd(review)['subject']==pin(candidate) and rd(candidate)['exact_original_unit']==original['resolution_units'][i]
    assert d['exact_message']==q['exact_proposed_message']==prior['exact_message'] and d['exact_files']==q['exact_proposed_attachments']==prior['exact_files']
    note=d['exact_message']['exact_requirement'];raw=note['text'].encode('utf-8')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256']
    files=d['exact_files'];assert len(files)==8 and sum(f['bytes'] for f in files)==839704
    for f in files:assert f['whole_document'] is True and len((ROOT/f['path']).read_bytes())==f['bytes'] and sha(f['path'])==f['sha256']
    assert d['payload_totals']==prior['payload_totals']
    assert d['original_action_limits']==q['proposed_action_limits']==prior['original_action_limits']
    limits=d['original_action_limits'];assert limits['max_attempts_per_explicitly_approved_unique_endpoint']==1 and limits['actual_approved_unique_endpoint_list'] is None
    assert limits['automatic_retry'] is False and limits['automatic_followup'] is False and limits['automatic_forward'] is False
    assert d['proposed_action_rule']==prior['proposed_action_rule']
    rule=d['proposed_action_rule'];assert type(rule['max_attempts_per_explicitly_approved_unique_endpoint']) is int and rule['max_attempts_per_explicitly_approved_unique_endpoint']==1
    for k in ['actual_approved_unique_endpoint_list','actual_unique_endpoint_count','actual_total_approved_attempt_ceiling']:assert rule[k] is None
    assert all(v is True for k,v in rule.items() if not k.startswith('actual_') and k!='max_attempts_per_explicitly_approved_unique_endpoint')
    assert d['proposed_endpoint_action_template']==prior['proposed_endpoint_action_template']
    template=d['proposed_endpoint_action_template'];assert template['proposed_max_attempts']==1 and template['actual_endpoint_approval'] is None
    assert template['actual_attempt_record_or_count'] is None and template['actual_outcome_or_receipt'] is None
    assert d['outcome_guidance']==prior['outcome_guidance'] and len(d['outcome_guidance'])==8
    for i,(row,(condition,clauses)) in enumerate(zip(d['outcome_guidance'],OUTCOME_CLAUSES),1):
        assert row['id']=='O%02d'%i and row['condition']==condition and all(c in row['required_boundary'] for c in clauses)
        assert row['actual_event'] is None and row['actual_decision'] is None and row['action_or_retry_authorized'] is False
    assert d['genuine_scope_review_template']==dict(actual_reviewer_identity_eligibility_and_own_faculty=None,complete_sources_reviewed=[],
      closed_finite_scope_operator_recipient_endpoint_payload_validity_denial_reasons=None,review_body_locator_bytes_digest_provenance=None,
      actual_genuine_review_or_decision_created=False)
    assert d['source_record_guide']==plan['source_record_guide']
    assert d['counting_scope_template']==dict(actual_source_established_endpoint_identity_or_equivalence=None,
      actual_attempt_unit_and_provider_transport_retry_policy=None,actual_required_counting_transport_use_constraints=None,
      actual_genuine_own_review_scope_reasons_body=None,actual_counting_or_retry_scope_verified=False,optional_not_required_to_supply_first_legitimate_lead=True)
    assert d['actual_records']==dict(proposed_genuine_endpoint_mappings=[],genuine_scope_reviews=[],decisions=[],attempts=[],outcomes_or_receipts=[])
    assert d['actual_state']=={**prior['actual_state'],'actual_IPD06_completed':False,'actual_I319_genuine_action_performed':False}
    assert d['actual_state']['actual_attempt_count']==0 and type(d['actual_state']['actual_attempt_count']) is int
    assert d['conditional_future_steps']==prior['conditional_future_steps'] and len(d['conditional_future_steps'])==5
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_future_steps'])
    assert d['conditional_dispositions']==plan['conditional_dispositions'] and len(d['conditional_dispositions'])==4
    assert d['preserved_action_controls']==prior['scope_controls'] and len(d['preserved_action_controls'])==10
    assert all(v is True for v in d['preserved_action_controls'].values())
    assert d['first_genuine_input']==plan['first_genuine_input']==original['first_genuine_input']
    assert d['access_controls']==plan['access_controls']==original['access_controls']
    assert d['preserved_requirements']==plan['preserved_requirements'] and len(d['preserved_requirements'])==17
    assert d['inherited_plan_state']==plan['actual_state']
    assert set(d['scope_controls'])==set(SCOPE_KEYS) and all(d['scope_controls'][k] is True for k in SCOPE_KEYS)
    assert d['current_effect']=={**rd(LATEST)['current_effect'],'I319_IPD06_action_attempt_evidence_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_scope_review_endpoint_approval_attempt_grant_contact_permission_or_acceptance'] is True
    text=(ROOT/'docs/design/D5-I331-IPD06-ACTION-ATTEMPT-EVIDENCE.md').read_text()
    for phrase in ['IPD06 sigue pendiente','No se aprueba lista, concede intento o realiza entrega',
      'No se exige IPD03/IPD04/IPD05 aprobados, IPD09 ya concedido o entrega realizada para preparar mapping propuesto o aportar pista legítima',
      'ese máximo no concede la tentativa','exigirla no la concede ni reinicia conteos',
      'no reintentos ocultos o gratis fuera del límite','sin emisor identificado o prueba final completa',
      'Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01','No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text,phrase
    return dict(original_IPD06_actions=1,material_dependencies=3,max_attempts_per_approved_unique_endpoint=1,
      actual_unique_endpoint_count=None,actual_total_approved_attempt_ceiling=None,outcome_cases=8,conditional_future_steps=5,
      conditional_dispositions=4,empty_actual_lists=5,scope_controls=31,preserved_action_controls=10,original_payload_raw_bytes=842209,
      actual_attempt_count=0,actual_IPD06_satisfied=False,actual_IPD09_grant=False,actual_dispatch=False,D5_closed=False)

CASES=[]
for k in SCOPE_KEYS:CASES.append((k,('scope_controls',k),False))
for k in rd(PRIOR)['scope_controls']:CASES.append((k,('preserved_action_controls',k),False))
for i in range(3):
    CASES.extend([('dependency_%d_satisfied'%i,('material_dependencies',i,'binding_satisfied'),True),
      ('dependency_%d_review_invented'%i,('material_dependencies',i,'actual_genuine_scope_review_or_binding_approval'),{}),
      ('dependency_%d_wrong_source'%i,('material_dependencies',i,'action_source','json_pointer'),'/evidence_actions/99')])
for i in range(8):
    CASES.extend([('outcome_%d_rule_removed'%i,('outcome_guidance',i,'required_boundary'),'INVENTED'),
      ('outcome_%d_event_invented'%i,('outcome_guidance',i,'actual_event'),{}),
      ('outcome_%d_retry_granted'%i,('outcome_guidance',i,'action_or_retry_authorized'),True)])
CASES.extend([
 ('wrong_action',('action_source','json_pointer'),'/evidence_actions/4'),
 ('dependencies_waived',('material_preparation_dependencies',),[]),
 ('prior_grant_dependency',('material_preparation_dependencies',),['IPD09']),
 ('two_attempts',('proposed_action_rule','max_attempts_per_explicitly_approved_unique_endpoint'),2),
 ('approved_list',('proposed_action_rule','actual_approved_unique_endpoint_list'),[]),
 ('unique_count_zero',('proposed_action_rule','actual_unique_endpoint_count'),0),
 ('total_ceiling',('proposed_action_rule','actual_total_approved_attempt_ceiling'),1),
 ('provider_retry_free',('proposed_action_rule','no_assumption_provider_retries_are_free_outside_the_one_attempt_scope'),False),
 ('grant_first',('proposed_action_rule','no_prior_IPD09_grant_needed_for_documentary_preparation'),False),
 ('new_decision_as_grant',('proposed_action_rule','new_decision_required_not_a_grant_or_automatic_retry_entitlement'),False),
 ('endpoint_invented',('proposed_endpoint_action_template','proposed_exact_endpoint_and_channel'),'INVENTED'),
 ('template_approved',('proposed_endpoint_action_template','actual_endpoint_approval'),True),
 ('template_outcome',('proposed_endpoint_action_template','actual_outcome_or_receipt'),{}),
 ('scope_verified',('counting_scope_template','actual_counting_or_retry_scope_verified'),True),
 ('guide_mandatory',('counting_scope_template','optional_not_required_to_supply_first_legitimate_lead'),False),
 ('attempt_created',('actual_records','attempts'),[{}]),
 ('actual_attempt',('actual_state','actual_attempt_count'),1),
 ('IPD06_satisfied',('actual_state','actual_IPD06_satisfied'),True),
 ('genuine_action_performed',('actual_state','actual_I319_genuine_action_performed'),True),
 ('IPD09_grant',('actual_state','actual_IPD09_grant'),True),
 ('request_sent',('actual_state','request_sent'),True),
 ('payload_changed',('exact_files',),[]),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('inquiry_granted',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)])
CRITERIA=[
 'Exact I319 IPD06 action,I291 unit,I289 request,I303 candidate/I304 subject and latest I330 review pinned.',
 'Original material dependencies exactly IPD03/IPD04/IPD05;three current candidate/review pairs and source pointers match,no genuine binding approvals.',
 'Known local IPD05 bytes available only,not genuine content/recipient/channel/action scope review or satisfaction.',
 'Original I289 action limits and I303 proposed rule exact,one attempt per explicitly approved unique endpoint not grant or approved roster.',
 'Approved list,unique endpoint count,total approved attempt ceiling null,actual attempts integer0,not one total grant or external zero.',
 'Finite proposed mapping distinct from approval,IPD09 may bind exact endpoints/action jointly,no earlier self grant/satisfied flags/delivery prerequisite.',
 'Positive action needs genuine fully-bound own decision/current validity and separate explicit action before dispatch,no automatic delivery after preparation/review/decision.',
 'Endpoint identity/uniqueness and attempt-unit/provider-transport retry policies need genuine own sources,no alias/string dedup,hidden free retries or count reset.',
 'Required unresolved transport/counting/use/scope constraints defer delivery,no implementation/service/probe/quota/payload workaround or guarantee.',
 'Eight exact original outcome situations retain stop/new decision/no-grant boundaries,all actual events/decisions null,retry authorized false.',
 'Completed future authorized attempt supports later actual annotation only,no followup/forward/fetch/new attempt or authority/intake/acceptance from ack.',
 'Uncertain/partial/failed/expired stop further action,no presumed non-delivery/reset/unused entitlement/fragment completion/extension;new exact own decision required not grant.',
 'Changed scope/source invalidates affected reviews before progress,new fixed scope/own decision,no proof/approval transfer/rebind.',
 'Ambiguous endpoint equality/attempt unit defers until genuinely source-supported scope decided,no probes or assumed transport atomicity/durability.',
 'Original endpoint template empty except exact payload reference/proposed maximum,not approved mapping/actual count/event.',
 'Genuine scope review/source guide/counting guide empty and optional for first legitimate lead,no engine/counter/scheduler/backend/ledger or operational schema.',
 'Five actual lists empty,five historical steps/four original dispositions unperformed/results null,no real outcome,reject/defer/positive body or receipt.',
 'First legitimate context/reference/custodian/gap before DB01/IPD/request approval,identified issuer/full final proof,no guide/new gate/lot/RT/protocol/acceptance requirement.',
 'Five context fields not genuine DB01/full A01 groups,RT02-RT05/genuine R06/R08 intact,no EA nomination/enrollment/scope adoption/intake/acceptance/RQ02.',
 'Independent exact own inquiry/contact/fetch/private access authority required,expected source not permission,no missing-grant bootstrap.',
 'Original note2505/eightfiles839704,total842209 raw bytes/hash checked,no additional/extracted/rewritten/dedup/compressed/split/transcoded payload or fit/Reader/CPU900 proof.',
 'Actual endpoint list/scope/faculty/operator/issuer/validity/review/event/inventory null,IPD06/I319/I291/grant/envios false,attempts0/SD01 active.',
 'Seventeen inherited sections/negative state,31 controls/10 original action controls,all14 exclusions/no backward W02/roster/CE10/blanket R01-R02 retained.',
 'IPD11 own rule/faculty prior,actual future outcome not-yet-due excluded without waiver or new entry/prelaunch condition.',
 'Private future custody/content-publication own authority,no auto commit/Reader input;Readers/global costs/caps/guards/outputs/quotas/reserves/negative I122-CP07-E06-D5/CE12 unchanged.',
 'Same assistant documentary controls not genuine actor independence/action authority/sufficiency/R08 acceptance,no historical audit execution or prior generator reproduction.',
 '1465 pins verified against base blobs,1150 published files preserved,publication same37 historical findings/no own new configured patterns.']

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
    assert len(pins)==1465
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i332-source-reconstruction.v1',increment='I332',date='2026-12-03',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I319_IPD06_action_attempt_evidence_documentary_reviewed':True})
def build_review(rec):
    return dict(schema='d5.i332-documentary-review.v1',increment='I332',date='2026-12-03',timezone='Europe/Madrid',base_commit=BASE,
      status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),
      verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_ACTION_ATTEMPT_REENTRY_NOT_GENUINE_SCOPE_APPROVAL_ATTEMPT_GRANT_OR_ACCEPTANCE',findings=[],
      criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1465,preserved_published_files=1150),
      additional_I332_rejections=mutations(rd(SUBJECT)),
      clarifications=['I331 prepares exact I319 IPD06 unit with original I289/I303 action rules and current IPD03/IPD04/IPD05 documentary dependencies.Not genuine finite endpoint/action approval,operator assignment,attempt counter or delivery engine.',
        'Maximum one attempt per explicitly approved unique endpoint not grant or known aggregate ceiling.Approved list/unique count/total ceiling null,actual attempts0.No inferred alias identity/provider free retries or counting reset.Required attempt-unit/transport ambiguity remains gap.',
        'IPD09 may approve exact endpoints/action and other bindings jointly,no prior self grant/satisfied flags/actual delivery needed for proposed mapping.Separate explicitly authorized action before dispatch still required,no automatic action from review/decision.',
        'Eight outcome cases remain conditional,null event/decision/retryfalse.Uncertain/partial/failed/expired stop further action;new exact own decision required not retry entitlement,unused right or count reset.No actual success/failure/receipt fabricated.',
        'Templates empty/optional for legitimate first lead,not entry gate/schema/new lot/RT/acceptance phase.Complete genuine closed scope/source/authority/currentness review remains needed for positive decision,not supplied by same-assistant PASS/local bytes.',
        'First legitimate existing context/reference/custodian/gap with own provenance/read-share basis may precede DB01/IPD/request approval and full final proof.Independent exact own external inquiry/contact/private access authority still required,not missing grant.',
        'Original payload/denial/change/trace/future-event split,full A01/R06/R08/exclusions,affected invalidation/private publication,Readers/quotas and CE12 boundaries intact.All12 IPD and D5 pending.'],
      method=dict(separate_action_unit_dependency_rule_outcome_template_payload_phase_and_state_checks=True,historical_audits_imported_or_executed=False,prior_generator_reproduction_claimed=False),
      provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),current_effect=rec['current_effect'],
      limitations=['Documentary review only,no genuine action/scope/authority review,endpoint approval,decision,attempt,grant,contact or acceptance.All12 IPD/A01-A08/30 gates/E01-E05 pending,PJC115-R2 disabled,D5 open.',
       'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.',
       'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'],
      work_unit=dict(over400_lines_declared=True,no_PR_requested=True,established_documentary_main_chain=True,rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I332-audit.py',expected_result=STATUS,
       runtime_harness='N/A: documentary stdlib JSON/Git/hash/text/memory mutations and limited publication hygiene only;no product/component boundary.'),
      publication=dict(commit_and_push_requested=True,publication_not_genuine_scope_review_action_endpoint_approval_attempt_grant_contact_permission_or_acceptance=True))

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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1145'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1150 and seal['preserved_published1150']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1465,preserved_published_files=1150,
      publication=publication_check(),findings=[],actual_IPD06_satisfied=False,actual_attempt_count=0,actual_IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
