#!/usr/bin/env python3
"""Independent documentary checks of I309; no historical audit or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='dcffc93c74dae0790e922972145baa6c5fc95bea'
SUBJECT=P+'D5-I309-IPD09-EXACT-JOINT-DECISION-CANDIDATE.json'
OLD_SEAL=P+'D5-I309-integrity.json'
PRIOR_FILES={SUBJECT,OLD_SEAL,P+'D5-I309-preparation-check.json',P+'D5-I309-audit.py','docs/design/D5-I309-IPD09-EXACT-JOINT-DECISION.md'}
REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PLAN=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
LATEST=P+'D5-I308-I307-documentary-review.json'
RECON=P+'D5-I310-I309-source-reconstruction.json'
REVIEW=P+'D5-I310-I309-documentary-review.json'
AUDIT=P+'D5-I310-audit.py'
SEAL=P+'D5-I310-integrity.json'
DOC='docs/design/D5-I310-I309-IPD09-JOINT-DECISION-DISPATCH-REVIEW.md'
FILES={RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD09_JOINT_DECISION_DISPATCH_REVIEW_NO_GENUINE_DECISION_GRANT_OR_ADMISSION'
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)
def pointers(node):
    if isinstance(node,dict):
        if {'path','sha256','json_pointer'}<=node.keys():
            assert sha(node['path'])==node['sha256']
            value=rd(node['path'])
            for token in node['json_pointer'].split('/')[1:]:
                token=token.replace('~1','/').replace('~0','~')
                value=value[int(token)] if isinstance(value,list) else value[token]
        for value in node.values():pointers(value)
    elif isinstance(node,list):
        for value in node:pointers(value)



DEPENDENCY_BASIS=[(0, 'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json', 'D5-I294-I293-documentary-review.json'), (1, 'D5-I295-IPD02-ACCOUNTABLE-ELIGIBLE-OPERATOR-CANDIDATE.json', 'D5-I296-I295-documentary-review.json'), (2, 'D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY-CANDIDATE.json', 'D5-I298-I297-documentary-review.json'), (3, 'D5-I299-IPD04-CHANNEL-UNIQUE-ENDPOINTS-CUSTODIAN-CANDIDATE.json', 'D5-I300-I299-documentary-review.json'), (4, 'D5-I301-IPD05-EXACT-PAYLOAD-CANDIDATE.json', 'D5-I302-I301-documentary-review.json'), (5, 'D5-I303-IPD06-ACTION-ATTEMPT-LIMITS-CANDIDATE.json', 'D5-I304-I303-documentary-review.json'), (6, 'D5-I305-IPD07-VALIDITY-CANDIDATE.json', 'D5-I306-I305-documentary-review.json'), (7, 'D5-I307-IPD08-DENIED-ACTIONS-CANDIDATE.json', 'D5-I308-I307-documentary-review.json'), (9, None, None), (10, None, None), (11, None, None)]
CONTROL_KEYS=['candidate_not_genuine_decision_review_authority_grant_or_IPD09_satisfaction', 'eleven_material_dependencies_same_scope_not_presatisfied_flags_or_new_gates', 'joint_decision_may_express_binding_and_finite_endpoint_approvals_no_prior_IPD09_grant', 'no_actual_IPD11_delivery_outcome_receipt_or_time_as_first_decision_prerequisite', 'required_own_trace_rule_scope_and_all_predecision_bindings_still_needed_for_positive_decision', 'positive_decision_requires_genuine_preexisting_competent_own_contact_faculty_complete_sources_reasons_current_validity', 'boolean_PASS_generic_chat_approval_hash_or_template_not_genuine_decision_or_acceptance', 'no_fabricated_actor_body_locator_evidence_digest_provenance_reason_option_or_decision', 'local_raw_payload_bytes_not_genuine_content_review_authenticity_transport_Reader_capacity_or_service900_proof', 'no_automatic_dispatch_after_material_review_or_decision_separate_explicit_authorized_action_needed', 'no_delivery_engine_endpoint_channel_custody_ledger_or_runtime_enforcement_created', 'missing_required_source_binding_currentness_scope_channel_constraints_or_faculty_no_grant_inferred', 'conditional_reject_defer_options_not_actual_genuine_rejection_or_deferral_without_actor_reasons', 'changed_actor_source_body_scope_epoch_policy_validity_invalidates_affected_A01_A08_no_transfer_rebind', 'original_action_denials_change_trace_missing_rules_intact_no_extra_retry_followup_forward_fetch', 'legitimate_supplied_context_lead_gap_before_DB01_IPD_approval_external_route_needs_independent_exact_own_faculty', 'no_contact_lookup_fetch_private_credentials_provision_configuration_probes_or_quota_reserve_changes', 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_or_new_Reader_input', 'no_EA_nomination_enrollment_scope_adoption_intake_verification_acceptance_full_A01_or_RQ02_from_documentary_decision', 'no_new_gate_lot_RT_or_entry_prelaunch_condition_and_no_future_event_requirement', 'own_assistant_documentary_check_not_actor_independence_competent_review_or_R08_acceptance']
OPTION_CLAUSES=[['genuine preexisting competent own-contact authority','complete sufficient same-scope bodies/rules,reasons and actual current validity','exact fully bound note/eight files,operator','finite unique endpoint/channel/custodian scope,interval,action/denials/change/trace/missing controls','No prior IPD09 grant,already-approved endpoint list or actual post-delivery outcome required','no unknown required binding waived'],['Only genuine own-authority actor','body locator/bytes/digest/provenance and traceable grounds','invents no human rejection,reason or receipt','rejection authorizes no dispatch or retry'],['Only genuine own-authority actor','actually required missing/unknown/incompatible sources,bindings,currentness,scope or channel constraints','Documentary gaps/no-grant state are not such a genuine decision','future post-delivery outcome not due before first grant is not a predecision missing input','no new acceptance phase']]
BINDING_CHECKS=[('decision_actor_faculty',['Preexisting canonical competent eligible human','complete own exact documentary-contact authority chain','no Git/license/chat/assistant identity or retroactive declaration']),('material_same_scope',['Complete exact source bodies/locators/bytes/digests/provenance','all actually required IPD01-08/10-12 material in same scope','not presatisfied flags or borrowed approval']),('operator_recipients_endpoints_channel',['Canonical eligible accountable operator,recipient/contact legitimacy','finite exact proposed unique endpoints/source-established equality','channel/custodian/use faculty and required transport constraints','joint exact approval allowed,unknown required constraints unresolved']),('payload',['Original exact I289 note/eight whole files and original bytes/hashes,count repetitions','no new latest-candidate/review attachments,normalization/export/dedup/compression/split or protocol codec']),('interval_scope_currentness',['Actual own source-supported authorization window/scope/limits,currentness/revocation','consistency across actors/recipient/channel/payload/action','no host/Git date,deadline invention or silence as nonrevocation']),('action_denials',['One attempt per explicitly approved unique endpoint in finite list,only exact payload','no automatic retry/followup/forward/additional recipient/channel/payload/response fetch','all original denials incorporated,no implicit later-stage faculty']),('change_trace_missing',['Original IPD10 change/invalidation/fresh-decision rule','IPD11 own trace/uncertainty authority/rule and IPD12 required missing-binding controls','actual outcome/receipt/time deferred,not first-grant input']),('reasoned_body_provenance',['Actual reasoned authorize/reject/defer body and own authority','complete source locators/bytes/digests/provenance,limits and grounds','separate from genuine authenticity/faculty/review,not boolean/PASS/generic approval']),('separate_action_boundary',['No action follows automatically','separate explicit genuinely authorized action still required before any dispatch','Changed scope invalidates affected reviews and requires new exact own decision,no transfer/rebind or retroactive approval'])]
STEP_CLAUSES=[['eleven original dependency units/source rules','IPD10-12 original rules without claiming dedicated candidates or binding approval','no prior grant required to prepare'],['complete genuine sources are legitimately supplied under own access/provenance basis','same exact actor/operator/recipient/endpoints/channel/payload/interval/control scope','no lookup/contact/fetch/probe or invented source/actor'],['Genuine preexisting competent own-contact authority','complete material sufficiency,currentness,channel constraints and all required rules','binding/finite-endpoint approvals jointly','not require earlier IPD09 grant or actual future outcome'],['Only genuine actor makes reasoned exact authorize/reject/defer body','source locators/bytes/digests/provenance and scope/limits','this preparation makes none','Missing actually required source/binding/faculty keeps no grant','no PASS/boolean/generic approval or invented rejection'],['invalidating affected A01-A08 before progress','fresh own review/new exact decision','No automatic dispatch after decision','separate explicit authorized action needed','actual outcome only after separately authorized performed future delivery','no free retry or automatic response publication']]
def inspect(d):
    q,r=rd(REQUEST),rd(PLAN)
    assert d['candidate_id']=='IPD09-EXACT-JOINT-DECISION-CANDIDATE-01'
    assert d['unit_source']==pin(PLAN,'/resolution_units/8') and d['exact_unit']==r['resolution_units'][8]
    assert d['requirement_source']==pin(REQUEST,'/authorization_binding_requirements/8') and d['exact_requirement']==q['authorization_binding_requirements'][8]
    assert d['latest_review']==pin(LATEST) and len(d['material_dependencies'])==11
    assert [x['id'] for x in d['material_dependencies']]==r['resolution_units'][8]['material_preparation_dependencies']
    for row,(index,candidate,review) in zip(d['material_dependencies'],DEPENDENCY_BASIS):
        assert row==dict(id=r['resolution_units'][index]['id'],source=pin(PLAN,'/resolution_units/'+str(index)),exact_unit=r['resolution_units'][index],candidate_source=pin(P+candidate) if candidate else None,documentary_review_source=pin(P+review) if review else None,documentary_basis='CANDIDATE_AND_DOCUMENTARY_REVIEW_ONLY' if candidate else 'ORIGINAL_I289_I291_RULE_ONLY_NO_DEDICATED_CANDIDATE_CLAIM',actual_same_scope_genuine_source_review_or_approval=None,binding_satisfied=False,prior_satisfied_flag_not_a_precondition_for_joint_decision=True)
    assert d['exact_message']==q['exact_proposed_message'] and d['exact_files']==q['exact_proposed_attachments'] and d['payload_totals']==q['payload_totals']
    note=d['exact_message']['exact_requirement'];raw=note['text'].encode('utf-8')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256'] and note['newline']=='LF' and '\r' not in note['text']
    assert len(d['exact_files'])==8 and sum(row['bytes'] for row in d['exact_files'])==839704
    for row in d['exact_files']:assert len((ROOT/row['path']).read_bytes())==row['bytes'] and sha(row['path'])==row['sha256'] and row['whole_document'] is True
    assert d['original_action_limits']==q['proposed_action_limits'] and d['original_future_decision']==q['future_decision'] and d['binding_namespace']==q['binding_namespace']
    assert len(d['conditional_decision_options'])==3 and [row['option'] for row in d['conditional_decision_options']]==q['future_decision']['options']
    for row,clauses in zip(d['conditional_decision_options'],OPTION_CLAUSES):
        assert all(clause in row['conditional_rule'] for clause in clauses),row['option']
        assert row['actual_selected'] is False and row['actual_actor_body_or_reason'] is None and row['actual_grant'] is False and row['dispatch_authorized_by_candidate'] is False
    assert len(d['exact_decision_binding_cards'])==9
    for i,(row,(topic,clauses)) in enumerate(zip(d['exact_decision_binding_cards'],BINDING_CHECKS),1):
        assert row['id']=='B%02d'%i and row['topic']==topic and all(clause in row['required_source_and_reasoned_binding'] for clause in clauses),row['id']
        assert row['actual_genuine_binding_or_review'] is None and row['complete_or_approved'] is False
    template=d['genuine_decision_body_template']
    assert set(template)==set('actual_canonical_decision_actor_eligibility_and_preexisting_own_faculty actual_complete_sources_reviewed actual_same_scope_material_sufficiency_and_gaps_reconciliation actual_operator_recipients_finite_unique_endpoints_channel_custodian_and_own_use_faculty actual_exact_note_eight_whole_files_scope actual_window_scope_limits_currentness_revocation actual_action_denials_change_trace_missing_controls actual_option_and_traceable_reasons actual_decision_body_locator_bytes_digest_and_provenance actual_genuine_review_or_decision_created'.split())
    assert template['actual_complete_sources_reviewed']==[] and template['actual_genuine_review_or_decision_created'] is False
    assert all(v is None for k,v in template.items() if k not in {'actual_complete_sources_reviewed','actual_genuine_review_or_decision_created'})
    assert d['separate_dispatch_boundary']==dict(no_automatic_action_after_material_collection_review_or_decision=True,separate_explicit_genuinely_authorized_action_needed_before_dispatch=True,actual_dispatch_authorization_or_instruction=None,actual_delivery_outcome=None,actual_receipt=None,actual_post_delivery_time=None,no_outcome_required_for_first_grant_but_own_trace_rule_and_scope_required=True)
    assert d['actual_records']==dict(genuine_source_material=[],competent_own_reviews=[],reasoned_decision_bodies=[],binding_or_endpoint_approvals=[],separate_dispatch_authorizations=[],deliveries_receipts_or_context_returns=[])
    assert d['actual_state']==dict(original_decision_rule_locally_available=True,actual_preexisting_competent_actor_or_faculty=None,actual_complete_same_scope_evidence_or_own_review=None,actual_selected_option=None,actual_reasoned_decision_body=None,actual_approved_unique_endpoint_list=None,actual_authorization_interval_or_scope=None,actual_external_genuine_evidence_inventory=None,actual_IPD09_satisfied=False,actual_I291_unit_performed_or_completed=False,actual_genuine_grant=False,actual_attempt_count=0,request_sent=False,handoff_sent=False,SD01_active=True)
    assert type(d['actual_state']['actual_attempt_count']) is int and len(d['conditional_future_steps'])==5
    for i,(row,clauses) in enumerate(zip(d['conditional_future_steps'],STEP_CLAUSES),1):
        assert row['id']=='P%02d'%i and row['performed'] is False and row['actual_result'] is None and all(clause in row['conditional_action'] for clause in clauses),row['id']
    assert set(d['scope_controls'])==set(CONTROL_KEYS) and all(d['scope_controls'][key] is True for key in CONTROL_KEYS)
    assert set(d['preserved_plan'])=={'completion_boundary','conditional_outcome_split','order_semantics','preserved_request'}
    for key,value in d['preserved_plan'].items():assert value==r[key],key
    for key in ['first_genuine_input','access_controls','preserved_request_delivery','preserved_request_stop_rules','preserved_critical_boundaries','inherited_boundaries']:assert d[key]==r[key],key
    assert len(d['preserved_critical_boundaries'])==18 and d['current_effect']=={**rd(LATEST)['current_effect'],'IPD09_exact_joint_decision_candidate_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_genuine_decision_review_grant_dispatch_or_acceptance'] is True
    doc=(ROOT/'docs/design/D5-I309-IPD09-EXACT-JOINT-DECISION.md').read_text()
    for phrase in ['El dictamen actual de no admisión permanece como estado documental','no suplanta ninguna decisión genuina','sin crear nueva fase de aceptación/gate/RT','sin afirmar candidatas dedicadas o revisión genuina','no añaden bindings IPD, gates, lotes, RT o fases de entrada/aceptación']:
        assert phrase in doc,phrase
    pointers(d)
    return dict(material_dependencies=11,conditional_options=3,unselected_options=3,exact_binding_cards=9,scope_controls=21,unperformed_future_steps=5,empty_actual_lists=6,note_bytes=2505,whole_files=8,file_bytes=839704,raw_total_bytes=842209,actual_decision=None,actual_dispatch_authorization=None,actual_outcome=None,IPD09_satisfied=False,genuine_grant=False,actual_attempts=0,request_sent=False,IP01_completed=False,D5_closed=False)
CASES=[]
def case(name,path,value):CASES.append((name,path,value))
case('wrong_unit',('unit_source','json_pointer'),'/resolution_units/7')
case('requirement_satisfied',('exact_requirement','satisfied'),True)
case('self_dependency',('exact_unit','material_preparation_dependencies'),['IPD09'])
case('dependency_missing',('material_dependencies',),[])
for i in range(11):case('dependency_%d_preapproved'%i,('material_dependencies',i,'binding_satisfied'),True)
case('prior_flag_required',('material_dependencies',3,'prior_satisfied_flag_not_a_precondition_for_joint_decision'),False)
case('IPD10_candidate_fabricated',('material_dependencies',8,'candidate_source'),{})
case('payload_changed',('exact_message','exact_requirement','text'),'INVENTED')
case('extra_files',('exact_files',),[])
case('retry_allowed',('original_action_limits','automatic_retry'),True)
for i in range(3):
    case('option_%d_selected'%i,('conditional_decision_options',i,'actual_selected'),True)
    case('option_%d_rule_removed'%i,('conditional_decision_options',i,'conditional_rule'),'INVENTED')
    case('option_%d_granted'%i,('conditional_decision_options',i,'actual_grant'),True)
    case('option_%d_dispatch'%i,('conditional_decision_options',i,'dispatch_authorized_by_candidate'),True)
for i in range(9):
    case('binding_%d_boundary_removed'%i,('exact_decision_binding_cards',i,'required_source_and_reasoned_binding'),'INVENTED')
    case('binding_%d_approved'%i,('exact_decision_binding_cards',i,'complete_or_approved'),True)
case('actor_invented',('genuine_decision_body_template','actual_canonical_decision_actor_eligibility_and_preexisting_own_faculty'),'INVENTED')
case('decision_created',('genuine_decision_body_template','actual_genuine_review_or_decision_created'),True)
for key in ['no_automatic_action_after_material_collection_review_or_decision','separate_explicit_genuinely_authorized_action_needed_before_dispatch','no_outcome_required_for_first_grant_but_own_trace_rule_and_scope_required']:case(key,('separate_dispatch_boundary',key),False)
for key in ['actual_dispatch_authorization_or_instruction','actual_delivery_outcome','actual_receipt','actual_post_delivery_time']:case(key,('separate_dispatch_boundary',key),{})
case('actual_decision_instantiated',('actual_records','reasoned_decision_bodies'),[{}])
for key in ['actual_selected_option','actual_reasoned_decision_body','actual_approved_unique_endpoint_list','actual_authorization_interval_or_scope','actual_external_genuine_evidence_inventory']:case(key,('actual_state',key),0)
for key in ['actual_IPD09_satisfied','actual_I291_unit_performed_or_completed','actual_genuine_grant','request_sent','handoff_sent']:case(key,('actual_state',key),True)
case('attempt_made',('actual_state','actual_attempt_count'),1)
for key in CONTROL_KEYS:case(key,('scope_controls',key),False)
for i in range(5):case('future_step_%d_rule_removed'%i,('conditional_future_steps',i,'conditional_action'),'INVENTED')
case('future_step_performed',('conditional_future_steps',2,'performed'),True)
case('outcome_first_grant_precondition',('preserved_plan','conditional_outcome_split','actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite'),False)
case('trace_rule_waived',('preserved_plan','conditional_outcome_split','missing_required_trace_rule_or_own_scope_still_blocks_positive_decision'),False)
case('IP01_completed',('preserved_plan','preserved_request','preserved_handoff','preserved_packet','transition','IP01_completed'),True)
case('D5_closed',('current_effect','D5_closed'),True)
case('assistant_as_authority',('producer','competent_authority_review'),True)
def reject(d):
    results=[]
    for name,path,value in CASES:
        m=copy.deepcopy(d);node=m
        for key in path[:-1]:node=node[key]
        node[path[-1]]=value
        try:inspect(m)
        except AssertionError:results.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return results
CRITERIA=['Exact I291 IPD09 unit and I289 genuine reasoned authorize/reject/defer requirement retained,not satisfied.', 'Eleven material dependencies exactly IPD01-08/10-12,no self-dependency or circular prior IPD09 satisfaction.', 'Each exact unit/source and documentary candidate/review mapping pinned;IPD01-08 documentary bases not genuine sufficient material or approvals.', 'IPD10-12 retain original rules only,no dedicated candidate/review fabricated and no later preparation requirement used as a new gate.', 'All same-scope genuine dependency review/approval fields null,binding satisfaction false;prior satisfied flags not preconditions for joint approval.', 'Exact I289 note2505 UTF8/LF bytes/eight whole files839704 bytes/raw842209 with repetition retained,source pointers resolve.', 'Original action limits/future-decision/namespace intact,no latest review/candidate extra attachments or payload transformation.', 'Positive decision needs genuine preexisting competent own contact faculty,complete sufficient exact same-scope bodies/rules/reasons/current validity.', 'Joint decision may express binding and finite endpoint approvals,not require earlier IPD09 grant or already-approved endpoint list.', 'Authorize option covers exact note/files/operator/recipient/endpoints/channel/custodian/scope/interval/action/denials/change/trace/missing controls,no required unknown waived.', 'Reject option requires own genuine actor/body/source/provenance/traceable reasons,no fictional human rejection or retry/dispatch authority.', 'Defer option requires own genuine reasons for actually required missing/incompatible bindings,currentness,scope or constraints;documentary gap state is not that decision.', 'All3 options unselected/actor-body-reason null/grant false/candidate dispatch false,not generic approval of blanks.', 'Nine binding cards organize exact decision scope,no new IPD/gate/lot/RT/entry phase;all actual binding/review null and approval false.', 'B01 canonical eligible competent preexisting actor/own chain,currentness/revocation/provenance,no Git/chat/license/assistant/retroactive authority.', 'B02 complete actual source bodies/locators/bytes/digests/provenance with same-scope sufficiency/gaps,not borrowed approval/presatisfied flags.', 'B03 operator/accountability,recipient/contact,finite unique endpoints/source equality,channel/custodian/use faculty and required constraints retained.', 'B04 original exact note/eight files/raw bytes,not protocol codec/normalization/export/dedup/compression/split.', 'B05 source-supported window/scope/limits/currentness/revocation consistent across actors/channel/payload/action,no host/Git date/silence as proof.', 'B06 one attempt per explicitly approved unique endpoint,exact payload/all denials,no implicit later-stage faculty/retry/followup/forward/extra/fetch.', 'B07 IPD10 change/new-decision,IPD11 own trace-authority/rule and IPD12 required gaps preserved;actual outcome/receipt/time deferred.', 'B08 actual reasoned body and sources/grounds distinct from boolean/PASS/generic chat/hash/claims or genuine authenticity/faculty/review.', 'B09 no automatic action;separate explicit genuinely authorized action needed before dispatch,changed scope new exact decision/no transfer/rebind.', 'Genuine decision template all actual identity/faculty/sufficiency/scope/option/reason/body fields null,source list empty,decision created false.', 'Separate dispatch authorization/instruction/outcome/receipt/time null,no delivery engine/channel/endpoint/ledger/custody or runtime enforcement created.', 'IPD11 outcome is not first-decision input,but own trace rule/authority/scope still required before positive decision;IPD12 does not waive this.', 'No dispatch automatic after collecting/reviewing/deciding,no decision reinterpreted as an execution instruction or added acceptance phase.', 'Six actual material/review/body/approval/dispatch/delivery-receipt-context lists empty,no fabricated actor/source/body/digest/reason/event.', 'Actual actor/evidence/review/option/body/approved endpoints/interval/inventory unknown,IPD09/I291 genuine completion/grant/envíos false,attempts0/SD01 true.', 'Five future steps unperformed preserve legitimate material preparation,own joint review/reasoned body,no automatic dispatch and affected invalidation.', 'All21 controls and18 boundaries retained,14 exclusions/current preparers intact,no backward W02/future roster/CE10/blanket R01-R02.', 'Legitimate supplied lead/context/gap before DB01/IPD grant allowed;external inquiry/private access needs independent exact own authority,not missing grant.', 'Only documentary-contact scope,no EA nomination/enrollment/adoption/intake/verification/acceptance/full A01/RQ02/CE12/PJC115-R2 grant or execution.', 'Changed actor/source/body/scope/epoch/policy/validity invalidates affected A01-A08,no automatic proof/approval/acceptance transfer/supersession/rebind.', 'Both Readers/costs/caps/guards/outputs/quotas/reserves intact,no raw-byte transport/capacity/CPU/service900 proof/free work;negative I122/CP07/E06/D5 state and deferred CE12 retained.', 'Separate source/field/clause/state/raw-byte checks not historical audit execution,generator reproduction,genuine independent competent review or acceptance.', '1355 input pins checked against frozen base blobs,1040 published files preserved,same37 global historical findings/no new own configured patterns.']
def verify_blobs(pins):
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+path+'\n' for path in sorted(pins)).encode()))
    for path,digest in sorted(pins.items()):
        header=stream.readline().decode().split();assert len(header)==3 and header[1]=='blob',path
        body=stream.read(int(header[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(path),path
    assert not stream.read()



def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{path:sha(path) for path in PRIOR_FILES}}
    assert len(pins)==1355;verify_blobs(pins)
    return dict(schema='d5.i310-source-reconstruction.v1',increment='I310',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],current_effect={**d['current_effect'],'IPD09_exact_joint_decision_candidate_documentary_reviewed':True})
def build_review(rec):
    return dict(schema='d5.i310-documentary-review.v1',increment='I310',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_EXACT_JOINT_DECISION_AND_SEPARATE_DISPATCH_NOT_GENUINE_DECISION_OR_GRANT',findings=[],criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1355,preserved_published_files=1040,additional_rejections=len(CASES)),additional_I310_rejections=reject(rd(SUBJECT)),method=dict(separate_source_unit_dependency_payload_option_binding_clause_state_and_dispatch_checks=True,historical_audits_imported_or_executed=False,prior_template_reproduction_not_claimed=True),clarifications=['I309 prepares eleven dependencies and three conditional choices,not a genuine decision or grant.IPD01-08 links are documentary candidates/reviews,IPD10-12 original rules only;neither establishes genuine same-scope sufficiency or approval.', 'Own competent authority establishes faculty/material sufficiency jointly;exact binding and finite endpoint approvals may be expressed in IPD09.No earlier IPD09 grant,presatisfied flags,already-approved endpoints or actual IPD11 delivery outcome required for first decision.', 'Positive option needs all actual required exact bindings,currentness,complete source bodies/reasons/provenance.No unknown authority/scope/channel constraint waived;boolean/PASS/generic chat/hash/template not actual reasoned body.Reject/defer also need own genuine actor/reasons,no fictitious human rejection or deferral.', 'Nine binding cards organize original decision scope and sources,not new gates/IPD requirements or wire/runtime schemas.All actual binding/review fields null;all three options unselected/no grant/candidate dispatch false.', 'Decision and actual dispatch remain separated:separate explicit genuinely authorized action needed before dispatch,no automatic action from material/review/decision and no engine/channel/endpoint/ledger created.This is the existing I291 boundary,not a new acceptance phase.', 'IPD11 own trace/uncertainty rule and authority/scope remain predecision requirements;actual event/receipt/time only after separately authorized performed future delivery.IPD12 does not require an outcome not yet due for first grant and does not waive own trace rule.', 'Empty genuine body/dispatch templates,six actual lists and five unperformed future steps preserve no actor/body/option/endpoint/interval/dispatch authorization/event.Missing required source/faculty/currentness/scope/channel constraints keep no grant;documentary no-admission state not genuine defer/reject decision.', 'I310 separately checks exact source units/dependency links,payload raw bytes,option and binding clauses,unknown state,dispatch boundary and future steps.No historical audit imported/executed,no I309 generator reproduction or genuine independent competent acceptance claimed.Original reentry/full A01/negative D5 state unchanged.'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),current_effect=rec['current_effect'],limitations=['No genuine authority/sufficient same-scope material/competent joint decision/dispatch authorization obtained,IPD09 pending,SD01 active,no grant or delivery.', 'Same-assistant documentary review/mutations not genuine independent competent review,acceptance or admission;all12 IPD/A01-A08/30 gates/E01-E05 pending,PJC115-R2 disabled,D5 open.', 'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.Publication global exit1/same37 historical findings,zero new configured patterns,not exhaustive/global security PASS.'],work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I310-audit.py',expected_result=STATUS,over400_lines_declared=True,reason='One IPD09 exact-joint-decision/separate-dispatch review with source/dependency/payload/option/body/state controls,criteria,pins,preservation and mutations;no PR requested.',runtime_harness='N/A: own documentary JSON/Git/raw hashes/pointers/text/mutations and limited stdlib publication hygiene;no product/component,decision engine or delivery boundary.'),publication=dict(commit_and_push_requested=True,publication_not_genuine_decision_review_grant_dispatch_or_acceptance=True))
def publication_check():
    baseline=rd(P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json')['publication_hygiene']['baseline_location_category_findings']
    result=subprocess.run(['python3','scripts/check-publication.py'],cwd=ROOT,text=True,capture_output=True)
    assert result.returncode==1 and [s.strip() for s in result.stdout.splitlines() if s.startswith('  ')]==baseline
    checker=runpy.run_path(str(ROOT/'scripts/check-publication.py'))
    for path in FILES:
        raw=(ROOT/path).read_bytes();assert checker['check_path'](path) is None and len(raw)<=checker['MAX_TEXT_BYTES'] and b'\0' not in raw
        content=raw.decode();assert all(not pattern.search(content) for _,pattern in checker['SECRET_PATTERNS']),path
        assert all(checker['PLACEHOLDERS'].search(m.group(1)) for m in checker['CREDENTIAL_ASSIGNMENT'].finditer(content)),path
    return dict(global_exit=1,unchanged_historical_findings=37,new_file_findings=0,global_PASS=False)
def main():
    rec=reconstruct();assert rec==rd(RECON) and build_review(rec)==rd(REVIEW)
    old=rd(OLD_SEAL);preserved={**old['preserved_published1035'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)};assert len(preserved)==1040
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1040']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1355,preserved_published_files=1040,publication=publication_check(),findings=[],actual_attempts=0,IPD09_satisfied=False,genuine_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
