#!/usr/bin/env python3
"""I315 source-only missing-binding inventory candidate; no genuine decision or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='3dd64a8b646aa5015ba3be7f66038cdf2d8ebee6'
PLAN=P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REVIEW=P+'D5-I314-I313-documentary-review.json'
PRIOR_SEAL=P+'D5-I314-integrity.json'
PRIOR_FILES={REVIEW,PRIOR_SEAL,P+'D5-I314-I313-source-reconstruction.json',P+'D5-I314-audit.py','docs/design/D5-I314-I313-IPD11-PREDECISION-DEFERRED-OUTCOME-REVIEW.md'}
CANDIDATE=P+'D5-I315-IPD12-MISSING-BINDINGS-CANDIDATE.json'
CHECK=P+'D5-I315-preparation-check.json'
AUDIT=P+'D5-I315-audit.py'
SEAL=P+'D5-I315-integrity.json'
DOC='docs/design/D5-I315-IPD12-MISSING-BINDINGS.md'
FILES={CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD12_MISSING_BINDINGS_INVENTORY_CANDIDATE_PREPARED_NO_GENUINE_RECEIPT_DECISION_OR_GRANT_NOT_ADMITTED'
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)





DOCUMENTARY_BASIS=[('D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json', 'D5-I294-I293-documentary-review.json'), ('D5-I295-IPD02-ACCOUNTABLE-ELIGIBLE-OPERATOR-CANDIDATE.json', 'D5-I296-I295-documentary-review.json'), ('D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY-CANDIDATE.json', 'D5-I298-I297-documentary-review.json'), ('D5-I299-IPD04-CHANNEL-UNIQUE-ENDPOINTS-CUSTODIAN-CANDIDATE.json', 'D5-I300-I299-documentary-review.json'), ('D5-I301-IPD05-EXACT-PAYLOAD-CANDIDATE.json', 'D5-I302-I301-documentary-review.json'), ('D5-I303-IPD06-ACTION-ATTEMPT-LIMITS-CANDIDATE.json', 'D5-I304-I303-documentary-review.json'), ('D5-I305-IPD07-VALIDITY-CANDIDATE.json', 'D5-I306-I305-documentary-review.json'), ('D5-I307-IPD08-DENIED-ACTIONS-CANDIDATE.json', 'D5-I308-I307-documentary-review.json'), ('D5-I309-IPD09-EXACT-JOINT-DECISION-CANDIDATE.json', 'D5-I310-I309-documentary-review.json'), ('D5-I311-IPD10-CHANGE-CONTROL-CANDIDATE.json', 'D5-I312-I311-documentary-review.json'), ('D5-I313-IPD11-OUTCOME-TRACE-CANDIDATE.json', 'D5-I314-I313-documentary-review.json'), (None, None)]
GAP_REASONS=['Canonical issuer and complete preexisting own exact contact faculty/chain,currentness and genuine competent review not supplied;unidentified not proven nonexistent authority.', 'Accountable eligible operator and own appointment/faculty mapping not supplied;candidate form/review not genuine assignment or IPD01 approval.', 'Canonical recipients/aliases/legitimate context-or-record-custody contact source not supplied;no EA01/R06/R08 appointment prerequisite for legitimate lead.', 'Actual finite exact unique endpoint/channel/custodian/use faculty and required constraints not supplied;no discovery/contact/fetch to fill gaps.', 'Exact note/eight whole-file raw bytes locally fixed and reconciled in I301/I302;not missing local payload bytes.Genuine own content/scope review and joint incorporation still missing,no transport/Reader/capacity proof.', 'Closed action rule exists,but genuine source-supported finite endpoint mapping,own competent scope review and joint approval missing;one attempt rule not grant.', 'Genuine own window/scope/currentness/revocation and limits/review not supplied;host date or silence not validity/nonrevocation proof.', 'Negative scope exists,but genuine own review/incorporation of denials missing;negative clause not acceptance or later-stage faculty.', 'Genuine preexisting competent actor/material sufficiency/reasoned exact decision body not supplied;not a requirement for earlier IPD09 grant or presatisfied flags before joint first decision.', 'Change/invalidation/fresh-decision rule exists,but own competent scope review/incorporation missing;no actual change/impact/rebind or prior approval invented.', 'Predecision own trace/uncertainty rule/faculty/scope review not supplied;actual future delivery outcome/receipt/time not yet due and excluded from predecision missing evidence,trace requirement not waived.', 'Original missing-binding rule exists,but genuine own complete predecision sufficiency/gap review/incorporation not supplied;this inventory not IPD12 satisfaction or earlier approval prerequisite for legitimate lead/joint decision.']
CONTROL_KEYS=['exact_twelve_original_IPD_requirements_and_I291_IPD12_unit_preserved', 'zero_material_preparation_dependencies_no_prior_IPD09_IPD12_or_DB01_grant_for_legitimate_lead', 'finite_twelve_row_documentary_inventory_not_external_genuine_evidence_count_or_new_protocol', 'known_local_IPD05_bytes_available_not_missing_payload_or_genuine_review_approval_capacity', 'IPD11_only_required_predecision_trace_rule_authority_scope_missing_not_not_yet_due_outcome', 'no_future_outcome_receipt_ID_time_as_first_grant_dependency_or_entry_prelaunch_condition', 'IPD09_joint_own_decision_can_bind_endpoints_material_no_prior_self_grant_or_presatisfied_flags', 'any_actually_required_unknown_binding_body_faculty_currentness_scope_constraint_no_grant_no_send_SD01', 'no_generic_or_conditional_approval_of_unknown_people_channel_scope_calendar', 'no_fabricated_actor_source_custodian_endpoint_calendar_reason_genuine_review_receipt_or_decision', 'unknown_not_zero_unavailable_response_global_absence_or_verified_infeasibility', 'expected_material_and_own_access_scope_rules_not_actual_access_contact_permission', 'external_route_requires_independent_exact_own_authority_not_missing_grant_no_lookup_contact_fetch_private_access', 'pending_gap_inventory_not_actual_genuine_reject_defer_decision_or_material_receipt', 'own_review_of_required_sources_complete_or_positive_decision_deferred_rejected_no_assistant_substitute', 'changes_preserve_originals_dependencies_assumptions_affected_A01_A08_invalidation_no_transfer_rebind', 'no_new_gate_lot_RT_protocol_or_entry_acceptance_phase_or_approval_to_report_legitimate_gap', 'no_automatic_dispatch_after_inventory_review_decision_or_annotation_separate_authorized_action_needed', 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_Reader_input', 'no_product_components_crypto_probes_provision_configuration_or_quota_reserve_changes', 'own_documentary_check_not_genuine_source_review_actor_independence_or_R08_acceptance', 'no_Reader_global_cost_capacity_CPU_service900_proof_or_free_inputs_work']
STEPS=[('P01', 'Preserve all twelve original requirements and source-linked documentary bases,known local payload availability and missing genuine authority/review/decision distinctions. Inventory known rows not external genuine body count or global absence,no prior grant needed to prepare/report legitimate lead.'), ('P02', 'If existing context/reference/custodian/gap is legitimately supplied under own access/provenance basis,record original sources/unknowns/reasons per binding with expected material and affected dependencies/assumptions/changes;no fabricated person/channel/calendar/body or lookup/contact/fetch/private access to obtain it.'), ('P03', 'Genuine own competent review checks all actually required predecision bodies/bindings/faculty/currentness/scope/channel constraints and reasons. IPD09 may approve exact bindings/endpoints jointly,no earlier self grant;IPD11 trace rule/authority still required,not-yet-due actual outcome excluded from missing inputs.'), ('P04', 'If actual required material remains missing,keep not granted/not sent,SD01/no admission;only genuine own actor can reasonedly defer/reject,inventory/assistant PASS not that decision or generic approval of blanks. Reentry information list not new acceptance phase or permission to ask strangers.'), ('P05', 'Preserve changes/assumptions/dependencies and originals,invalidating affected A01-A08 before progress,fresh own review/new exact decision where required,no proof/approval/acceptance transfer or rebind.No automatic dispatch/retry/followup/forward/fetch/response publication;separate authorized action before delivery,actual outcome only after separately authorized performed future delivery.')]
def build_candidate():
    q,r,review=rd(AUTH_REQUEST),rd(RESOLUTION_PLAN),rd(REVIEW)
    return dict(schema='d5.i315-ipd12-missing-bindings-candidate.v1',increment='I315',date='2026-11-30',timezone='Europe/Madrid',base_commit=BASE,candidate_id='IPD12-MISSING-BINDINGS-CANDIDATE-01',status=STATUS,
        unit_source=pin(RESOLUTION_PLAN,'/resolution_units/11'),exact_unit=copy.deepcopy(r['resolution_units'][11]),requirement_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/11'),exact_requirement=copy.deepcopy(q['authorization_binding_requirements'][11]),latest_review=pin(REVIEW),
        input_pins={**rd(P+'D5-I314-I313-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},material_preparation_dependencies=[],
        documentary_gap_inventory=[dict(id=unit['id'],topic=unit['topic'],unit_source=pin(RESOLUTION_PLAN,'/resolution_units/'+str(i)),exact_unit=copy.deepcopy(unit),requirement_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/'+str(i)),exact_requirement=copy.deepcopy(q['authorization_binding_requirements'][i]),candidate_source=pin(P+candidate) if candidate else None,documentary_review_source=pin(P+prior) if prior else None,documentary_basis='PRIOR_CANDIDATE_AND_DOCUMENTARY_REVIEW_NOT_GENUINE_APPROVAL' if candidate else 'ORIGINAL_IPD12_RULE_NOT_SELF_APPROVAL_PREREQUISITE',documentary_missing_reason=GAP_REASONS[i],expected_existing_material=unit['required_genuine_or_existing_material'],own_access_and_source_scope_rule=copy.deepcopy(r['access_controls']),affected_material_dependencies=copy.deepcopy(unit['material_preparation_dependencies']),assumptions_changes_and_affected_reviews_rule='Preserve unknowns/dependencies/changes/original claims;affected A01-A08 review invalidation before progress,no automatic proof/approval/acceptance transfer or rebind.',local_exact_payload_bytes_available_only=(i==4),not_yet_due_actual_outcome_excluded_from_predecision_gap=(i==10),actual_genuine_material_received=None,actual_own_sufficiency_or_gap_review=None,actual_genuine_reasoned_decision=None,binding_satisfied=False) for i,(unit,(candidate,prior)) in enumerate(zip(r['resolution_units'],DOCUMENTARY_BASIS))],
        exact_phase_split=copy.deepcopy(r['conditional_outcome_split']),original_action_limits=copy.deepcopy(q['proposed_action_limits']),original_future_decision=copy.deepcopy(q['future_decision']),binding_namespace=copy.deepcopy(q['binding_namespace']),
        own_gap_review_template=dict(actual_source_provider_custodian_or_competent_decision_actor_identity_eligibility_and_own_faculty=None,complete_sources_reviewed=[],actual_required_predecision_binding_sufficiency_gaps_reasons_dependencies_assumptions_changes_and_reentry_scope=None,actual_reasoned_review_decision_body_locator_bytes_digest_provenance=None,actual_genuine_review_or_decision_created=False),
        legitimate_reentry_information_template=dict(actual_legitimately_supplied_context_reference_custodian_or_exact_gap=None,actual_existing_source_body_pointer_and_provenance=None,actual_own_reading_supply_custody_basis=None,actual_scope_currentness_or_known_missing_details=None,actual_affected_dependency_assumption_or_change=None,actual_material_received=False,actual_verified_or_accepted=False),
        excluded_future_event_fields=dict(actual_future_delivery_outcome=None,actual_future_receipt=None,actual_future_delivery_ID_or_time=None,actual_future_context_return=None,not_yet_due_event_missing_is_not_predecision_gap=True,required_own_trace_rule_and_authority_not_waived=True),
        actual_records=dict(genuine_material_receipts=[],competent_sufficiency_or_gap_reviews=[],reasoned_authority_decisions=[],legitimate_context_or_gap_returns=[],actual_changes_or_reentry_dispositions=[],dispatches_outcomes_or_receipts=[]),
        actual_state=dict(original_missing_rule_and_documentary_bases_locally_available=True,actual_source_provider_custodian_or_actor_faculty=None,actual_complete_genuine_material_inventory=None,actual_own_sufficiency_or_gap_review=None,actual_genuine_reject_defer_or_positive_decision=None,actual_external_genuine_body_count=None,actual_IPD12_satisfied=False,actual_I291_unit_performed_or_completed=False,actual_IPD09_grant=False,actual_material_received=False,actual_attempt_count=0,request_sent=False,handoff_sent=False,SD01_active=True),
        conditional_future_steps=[dict(id=key,conditional_action=text,performed=False,actual_result=None) for key,text in STEPS],scope_controls={key:True for key in CONTROL_KEYS},
        preserved_plan={key:copy.deepcopy(r[key]) for key in ['completion_boundary','conditional_outcome_split','order_semantics','preserved_request']},
        first_genuine_input=copy.deepcopy(r['first_genuine_input']),access_controls=copy.deepcopy(r['access_controls']),preserved_request_delivery=copy.deepcopy(r['preserved_request_delivery']),preserved_request_stop_rules=copy.deepcopy(r['preserved_request_stop_rules']),preserved_critical_boundaries=copy.deepcopy(r['preserved_critical_boundaries']),inherited_boundaries=copy.deepcopy(r['inherited_boundaries']),
        current_effect={**review['current_effect'],'IPD12_missing_bindings_inventory_candidate_documentary_prepared':True},producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),publication=dict(commit_and_push_requested=True,publication_not_genuine_material_receipt_sufficiency_review_decision_grant_or_acceptance=True))
def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary missing-binding contract'
    assert d['exact_unit']['id']=='IPD12' and d['exact_unit']['material_preparation_dependencies']==[] and d['material_preparation_dependencies']==[]
    assert len(d['input_pins'])==1380 and len(d['documentary_gap_inventory'])==12 and len(d['scope_controls'])==22
    assert [row['id'] for row in d['documentary_gap_inventory']]==['IPD%02d'%i for i in range(1,13)]
    assert all(row['binding_satisfied'] is False and row['actual_genuine_material_received'] is None and row['actual_own_sufficiency_or_gap_review'] is None for row in d['documentary_gap_inventory'])
    assert d['documentary_gap_inventory'][4]['local_exact_payload_bytes_available_only'] is True and d['documentary_gap_inventory'][10]['not_yet_due_actual_outcome_excluded_from_predecision_gap'] is True
    assert d['exact_phase_split']==rd(RESOLUTION_PLAN)['conditional_outcome_split'] and all(v==[] for v in d['actual_records'].values())
    assert len(d['preserved_critical_boundaries'])==18 and d['actual_state']['actual_external_genuine_body_count'] is None
CASES=[]
def case(name,path,value):CASES.append((name,path,value))
case('wrong_unit',('unit_source','json_pointer'),'/resolution_units/10')
case('requirement_satisfied',('exact_requirement','satisfied'),True)
case('prior_grant_dependency',('material_preparation_dependencies',),['IPD09'])
case('inventory_removed',('documentary_gap_inventory',),[])
for i in range(12):
    case('binding_%d_satisfied'%i,('documentary_gap_inventory',i,'binding_satisfied'),True)
    case('binding_%d_reason_removed'%i,('documentary_gap_inventory',i,'documentary_missing_reason'),'INVENTED')
case('payload_marked_unavailable',('documentary_gap_inventory',4,'local_exact_payload_bytes_available_only'),False)
case('future_outcome_as_missing',('documentary_gap_inventory',10,'not_yet_due_actual_outcome_excluded_from_predecision_gap'),False)
case('IPD12_self_approval',('documentary_gap_inventory',11,'candidate_source'),{})
case('own_access_permission_invented',('documentary_gap_inventory',0,'own_access_and_source_scope_rule','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False)
case('genuine_review_created',('own_gap_review_template','actual_genuine_review_or_decision_created'),True)
case('actor_invented',('own_gap_review_template','actual_source_provider_custodian_or_competent_decision_actor_identity_eligibility_and_own_faculty'),'INVENTED')
case('material_received',('legitimate_reentry_information_template','actual_material_received'),True)
case('context_verified',('legitimate_reentry_information_template','actual_verified_or_accepted'),True)
case('actual_receipt_invented',('excluded_future_event_fields','actual_future_receipt'),{})
case('future_event_required',('excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False)
case('trace_rule_waived',('excluded_future_event_fields','required_own_trace_rule_and_authority_not_waived'),False)
case('material_record_created',('actual_records','genuine_material_receipts'),[{}])
for key in ['actual_IPD12_satisfied','actual_I291_unit_performed_or_completed','actual_IPD09_grant','actual_material_received','request_sent','handoff_sent']:case(key,('actual_state',key),True)
case('external_body_count_zero',('actual_state','actual_external_genuine_body_count'),0)
case('genuine_defer_invented',('actual_state','actual_genuine_reject_defer_or_positive_decision'),'DEFER')
case('attempt_made',('actual_state','actual_attempt_count'),1)
for key in CONTROL_KEYS:case(key,('scope_controls',key),False)
case('future_step_performed',('conditional_future_steps',2,'performed'),True)
case('joint_gap_rule_removed',('conditional_future_steps',2,'conditional_action'),'INVENTED')
case('phase_first_grant_outcome_required',('exact_phase_split','actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite'),False)
case('retry_original_allowed',('original_action_limits','automatic_retry'),True)
case('IP01_completed',('preserved_plan','preserved_request','preserved_handoff','preserved_packet','transition','IP01_completed'),True)
case('D5_closed',('current_effect','D5_closed'),True)
case('assistant_as_authority',('producer','competent_authority_review'),True)
def build_check():
    d=rd(CANDIDATE);inspect(d);results=[]
    for name,path,value in CASES:
        m=copy.deepcopy(d);node=m
        for key in path[:-1]:node=node[key]
        node[path[-1]]=value
        try:inspect(m)
        except AssertionError:results.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return dict(schema='d5.i315-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),checks=[
        'Exact I291 IPD12/I289 missing-binding requirement/latest I314 review retained,zero material dependencies or prior-grant/reporting approval conditions added.',
        'All12 source-linked original rows preserve exact units/requirements,reasons,expected existing material,own access rules and affected dependencies/assumptions/change boundaries;none satisfied.',
        'IPD01-11 candidate/review links documentary only,IPD12 original rule no self-approval prerequisite;finite12-row inventory not external genuine-body count.',
        'IPD05 exact local raw bytes available distinguished from missing genuine content/scope review/incorporation;no false missing payload or capacity claim.',
        'IPD11 predecision own trace rule/authority still required,actual future outcome/receipt/time excluded from predecision missing inputs;IPD12 no event prerequisite or trace waiver.',
        'IPD09 own genuine joint decision may bind approvals/endpoints,no prior self grant/presatisfied flags;documentary no-grant/gaps not genuine reject/defer body.',
        'Expected sources/access rules not actual source acquisition/contact authority;legitimate locally supplied lead/gap may precede DB01/IPD approval,no fabricated people/channel/calendar or global absence inference.',
        'Two empty forms,four deferred future-event fields,six empty actual lists,five future steps unperformed;all genuine material/review/decision/body-count unknown,no acceptance/grant/send.',
        'Missing actually required source/binding/faculty/currentness/scope/constraints keeps no grant/no send/SD01,no generic approval of blanks,new gate/lot/RT/entry phase or automatic dispatch.',
        '1380 input pins base-verified and1065 published files preserved;exact-template/mutations documentary consistency not independent semantic sufficiency/authority review.'],counts=dict(material_dependencies=0,documentary_gap_rows=12,prior_documentary_candidate_review_pairs=11,scope_controls=22,future_steps=5,empty_actual_lists=6,actual_attempts=0,input_pins=1380,preserved_published_files=1065),rejection_checks=results,current_effect=d['current_effect'],limitations=[
        'Inventory prepared,not genuine material receipt/complete source inventory/own sufficiency review/reasoned decision;all12 IPD pending,IPD12 not self-approved,SD01 active,no grant/dispatch.',
        'Known local documentary availability not genuine source sufficiency/acceptance;external body count unknown,actual future outcome not required predecision,trace rule/faculty still required.',
        'Same-assistant exact-template/mutation checks not genuine independent competent review or R08 acceptance.Global publication exit1/same37 historical findings,zero new configured patterns,not exhaustive/global security PASS.'],runtime_harness='N/A: own documentary JSON/Git/hash checks and mutations plus limited stdlib publication hygiene;no product/component,sufficiency engine or delivery boundary.',rollback_files=sorted(FILES),over400_lines_declared=True,overage_reason='One IPD12 finite twelve-binding gap inventory with exact source units/reasons/known documentary bases,predecision/future-event split,pins,preservation and checks;no PR requested.')
def verify_blobs(pins):
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,
        input=''.join(BASE+':'+path+'\n' for path in sorted(pins)).encode()))
    for path,digest in sorted(pins.items()):
        header=stream.readline().decode().split();assert len(header)==3 and header[1]=='blob',path
        body=stream.read(int(header[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(path),path
    assert not stream.read()

def publication_check():
    baseline=rd(PLAN)['publication_hygiene']['baseline_location_category_findings']
    r=subprocess.run(['python3','scripts/check-publication.py'],cwd=ROOT,text=True,capture_output=True)
    assert r.returncode==1 and [s.strip() for s in r.stdout.splitlines() if s.startswith('  ')]==baseline
    checker=runpy.run_path(str(ROOT/'scripts/check-publication.py'))
    for path in FILES:
        data=(ROOT/path).read_bytes();assert checker['check_path'](path) is None and len(data)<=checker['MAX_TEXT_BYTES'] and b'\0' not in data
        content=data.decode();assert all(not pattern.search(content) for _,pattern in checker['SECRET_PATTERNS']),path
        assert all(checker['PLACEHOLDERS'].search(m.group(1)) for m in checker['CREDENTIAL_ASSIGNMENT'].finditer(content)),path
    return dict(global_exit=1,unchanged_historical_findings=37,new_file_findings=0,global_PASS=False)


def main():
    d=rd(CANDIDATE);inspect(d);assert build_check()==rd(CHECK);verify_blobs(d['input_pins'])
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published1060'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==1065
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1065']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,material_dependencies=0,documentary_gap_rows=12,scope_controls=22,future_steps=5,rejections=len(CASES),input_pins=1380,preserved_published_files=1065,publication=publication_check(),IPD12_satisfied=False,IPD09_grant=False,actual_attempts=0,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
