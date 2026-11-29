#!/usr/bin/env python3
"""I309 source-only joint-decision preparation only; no genuine decision or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='421b6708c8cbc80ea9e35083b36b75cfbc5eb0e4'
PLAN=P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REVIEW=P+'D5-I308-I307-documentary-review.json'
PRIOR_SEAL=P+'D5-I308-integrity.json'
PRIOR_FILES={REVIEW,PRIOR_SEAL,P+'D5-I308-I307-source-reconstruction.json',P+'D5-I308-audit.py','docs/design/D5-I308-I307-IPD08-DENIALS-DOCUMENTARY-SCOPE-REVIEW.md'}
CANDIDATE=P+'D5-I309-IPD09-EXACT-JOINT-DECISION-CANDIDATE.json'
CHECK=P+'D5-I309-preparation-check.json'
AUDIT=P+'D5-I309-audit.py'
SEAL=P+'D5-I309-integrity.json'
DOC='docs/design/D5-I309-IPD09-EXACT-JOINT-DECISION.md'
FILES={CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD09_EXACT_JOINT_DECISION_CANDIDATE_PREPARED_NO_GENUINE_DECISION_GRANT_OR_DISPATCH_NOT_ADMITTED'
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)



DEPENDENCY_BASIS=[(0, 'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json', 'D5-I294-I293-documentary-review.json'), (1, 'D5-I295-IPD02-ACCOUNTABLE-ELIGIBLE-OPERATOR-CANDIDATE.json', 'D5-I296-I295-documentary-review.json'), (2, 'D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY-CANDIDATE.json', 'D5-I298-I297-documentary-review.json'), (3, 'D5-I299-IPD04-CHANNEL-UNIQUE-ENDPOINTS-CUSTODIAN-CANDIDATE.json', 'D5-I300-I299-documentary-review.json'), (4, 'D5-I301-IPD05-EXACT-PAYLOAD-CANDIDATE.json', 'D5-I302-I301-documentary-review.json'), (5, 'D5-I303-IPD06-ACTION-ATTEMPT-LIMITS-CANDIDATE.json', 'D5-I304-I303-documentary-review.json'), (6, 'D5-I305-IPD07-VALIDITY-CANDIDATE.json', 'D5-I306-I305-documentary-review.json'), (7, 'D5-I307-IPD08-DENIED-ACTIONS-CANDIDATE.json', 'D5-I308-I307-documentary-review.json'), (9, None, None), (10, None, None), (11, None, None)]
CONTROL_KEYS=['candidate_not_genuine_decision_review_authority_grant_or_IPD09_satisfaction', 'eleven_material_dependencies_same_scope_not_presatisfied_flags_or_new_gates', 'joint_decision_may_express_binding_and_finite_endpoint_approvals_no_prior_IPD09_grant', 'no_actual_IPD11_delivery_outcome_receipt_or_time_as_first_decision_prerequisite', 'required_own_trace_rule_scope_and_all_predecision_bindings_still_needed_for_positive_decision', 'positive_decision_requires_genuine_preexisting_competent_own_contact_faculty_complete_sources_reasons_current_validity', 'boolean_PASS_generic_chat_approval_hash_or_template_not_genuine_decision_or_acceptance', 'no_fabricated_actor_body_locator_evidence_digest_provenance_reason_option_or_decision', 'local_raw_payload_bytes_not_genuine_content_review_authenticity_transport_Reader_capacity_or_service900_proof', 'no_automatic_dispatch_after_material_review_or_decision_separate_explicit_authorized_action_needed', 'no_delivery_engine_endpoint_channel_custody_ledger_or_runtime_enforcement_created', 'missing_required_source_binding_currentness_scope_channel_constraints_or_faculty_no_grant_inferred', 'conditional_reject_defer_options_not_actual_genuine_rejection_or_deferral_without_actor_reasons', 'changed_actor_source_body_scope_epoch_policy_validity_invalidates_affected_A01_A08_no_transfer_rebind', 'original_action_denials_change_trace_missing_rules_intact_no_extra_retry_followup_forward_fetch', 'legitimate_supplied_context_lead_gap_before_DB01_IPD_approval_external_route_needs_independent_exact_own_faculty', 'no_contact_lookup_fetch_private_credentials_provision_configuration_probes_or_quota_reserve_changes', 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_or_new_Reader_input', 'no_EA_nomination_enrollment_scope_adoption_intake_verification_acceptance_full_A01_or_RQ02_from_documentary_decision', 'no_new_gate_lot_RT_or_entry_prelaunch_condition_and_no_future_event_requirement', 'own_assistant_documentary_check_not_actor_independence_competent_review_or_R08_acceptance']
OPTIONS=[('AUTHORIZE_EXACT_FULLY_BOUND_DOCUMENTARY_DELIVERY', 'Only a genuine preexisting competent own-contact authority with complete sufficient same-scope bodies/rules,reasons and actual current validity may jointly authorize only the exact fully bound note/eight files,operator,recipient finite unique endpoint/channel/custodian scope,interval,action/denials/change/trace/missing controls. No prior IPD09 grant,already-approved endpoint list or actual post-delivery outcome required;approval can be expressed jointly,no unknown required binding waived.'), ('REJECT_WITH_TRACEABLE_REASON', 'Only genuine own-authority actor can issue reasoned rejection with actual source/faculty,body locator/bytes/digest/provenance and traceable grounds. This candidate invents no human rejection,reason or receipt;rejection authorizes no dispatch or retry.'), ('DEFER_MISSING_BINDINGS', 'Only genuine own-authority actor can issue reasoned deferral for actually required missing/unknown/incompatible sources,bindings,currentness,scope or channel constraints. Documentary gaps/no-grant state are not such a genuine decision;future post-delivery outcome not due before first grant is not a predecision missing input,no new acceptance phase.')]
BINDING_FIELDS=[('B01', 'decision_actor_faculty', 'Preexisting canonical competent eligible human and complete own exact documentary-contact authority chain,scope/currentness/revocation/provenance;no Git/license/chat/assistant identity or retroactive declaration.'), ('B02', 'material_same_scope', 'Complete exact source bodies/locators/bytes/digests/provenance and reasoned sufficiency reconciliation for all actually required IPD01-08/10-12 material in same scope;not presatisfied flags or borrowed approval.'), ('B03', 'operator_recipients_endpoints_channel', 'Canonical eligible accountable operator,recipient/contact legitimacy,finite exact proposed unique endpoints/source-established equality,channel/custodian/use faculty and required transport constraints;joint exact approval allowed,unknown required constraints unresolved.'), ('B04', 'payload', 'Original exact I289 note/eight whole files and original bytes/hashes,count repetitions;no new latest-candidate/review attachments,normalization/export/dedup/compression/split or protocol codec.'), ('B05', 'interval_scope_currentness', 'Actual own source-supported authorization window/scope/limits,currentness/revocation with reasons and consistency across actors/recipient/channel/payload/action;no host/Git date,deadline invention or silence as nonrevocation.'), ('B06', 'action_denials', 'One attempt per explicitly approved unique endpoint in finite list,only exact payload,no automatic retry/followup/forward/additional recipient/channel/payload/response fetch;all original denials incorporated,no implicit later-stage faculty.'), ('B07', 'change_trace_missing', 'Original IPD10 change/invalidation/fresh-decision rule,IPD11 own trace/uncertainty authority/rule and IPD12 required missing-binding controls;actual outcome/receipt/time deferred,not first-grant input.'), ('B08', 'reasoned_body_provenance', 'Actual reasoned authorize/reject/defer body and own authority,complete source locators/bytes/digests/provenance,limits and grounds;declared/raw/canonical/signature claims separate from genuine authenticity/faculty/review,not boolean/PASS/generic approval.'), ('B09', 'separate_action_boundary', 'No action follows automatically;separate explicit genuinely authorized action still required before any dispatch. Changed scope invalidates affected reviews and requires new exact own decision,no transfer/rebind or retroactive approval.')]
STEPS=[('P01', 'Carry exact I289/I291 IPD09 unit and eleven original dependency units/source rules as candidate material,including IPD10-12 original rules without claiming dedicated candidates or binding approval;no prior grant required to prepare.'), ('P02', 'If complete genuine sources are legitimately supplied under own access/provenance basis,map bodies and reasons to same exact actor/operator/recipient/endpoints/channel/payload/interval/control scope and required gaps;no lookup/contact/fetch/probe or invented source/actor to obtain them.'), ('P03', 'Genuine preexisting competent own-contact authority reviews complete material sufficiency,currentness,channel constraints and all required rules;may express binding/finite-endpoint approvals jointly,not require earlier IPD09 grant or actual future outcome.'), ('P04', 'Only genuine actor makes reasoned exact authorize/reject/defer body with own authority,source locators/bytes/digests/provenance and scope/limits;this preparation makes none. Missing actually required source/binding/faculty keeps no grant;no PASS/boolean/generic approval or invented rejection.'), ('P05', 'Preserve originals/gaps/changed scope,invalidating affected A01-A08 before progress and requiring fresh own review/new exact decision where required. No automatic dispatch after decision;separate explicit authorized action needed,actual outcome only after separately authorized performed future delivery,no free retry or automatic response publication.')]
def build_candidate():
    q,r,review=rd(AUTH_REQUEST),rd(RESOLUTION_PLAN),rd(REVIEW)
    return dict(schema='d5.i309-ipd09-exact-joint-decision-candidate.v1',increment='I309',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,candidate_id='IPD09-EXACT-JOINT-DECISION-CANDIDATE-01',status=STATUS,
        unit_source=pin(RESOLUTION_PLAN,'/resolution_units/8'),exact_unit=copy.deepcopy(r['resolution_units'][8]),requirement_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/8'),exact_requirement=copy.deepcopy(q['authorization_binding_requirements'][8]),latest_review=pin(REVIEW),
        input_pins={**rd(P+'D5-I308-I307-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},
        material_dependencies=[dict(id=r['resolution_units'][index]['id'],source=pin(RESOLUTION_PLAN,'/resolution_units/'+str(index)),exact_unit=copy.deepcopy(r['resolution_units'][index]),candidate_source=pin(P+candidate) if candidate else None,documentary_review_source=pin(P+prior) if prior else None,documentary_basis='CANDIDATE_AND_DOCUMENTARY_REVIEW_ONLY' if candidate else 'ORIGINAL_I289_I291_RULE_ONLY_NO_DEDICATED_CANDIDATE_CLAIM',actual_same_scope_genuine_source_review_or_approval=None,binding_satisfied=False,prior_satisfied_flag_not_a_precondition_for_joint_decision=True) for index,candidate,prior in DEPENDENCY_BASIS],
        exact_message=copy.deepcopy(q['exact_proposed_message']),exact_files=copy.deepcopy(q['exact_proposed_attachments']),payload_totals=copy.deepcopy(q['payload_totals']),original_action_limits=copy.deepcopy(q['proposed_action_limits']),original_future_decision=copy.deepcopy(q['future_decision']),binding_namespace=copy.deepcopy(q['binding_namespace']),
        conditional_decision_options=[dict(option=key,conditional_rule=text,actual_selected=False,actual_actor_body_or_reason=None,actual_grant=False,dispatch_authorized_by_candidate=False) for key,text in OPTIONS],
        exact_decision_binding_cards=[dict(id=key,topic=topic,required_source_and_reasoned_binding=text,actual_genuine_binding_or_review=None,complete_or_approved=False) for key,topic,text in BINDING_FIELDS],
        genuine_decision_body_template=dict(actual_canonical_decision_actor_eligibility_and_preexisting_own_faculty=None,actual_complete_sources_reviewed=[],actual_same_scope_material_sufficiency_and_gaps_reconciliation=None,actual_operator_recipients_finite_unique_endpoints_channel_custodian_and_own_use_faculty=None,actual_exact_note_eight_whole_files_scope=None,actual_window_scope_limits_currentness_revocation=None,actual_action_denials_change_trace_missing_controls=None,actual_option_and_traceable_reasons=None,actual_decision_body_locator_bytes_digest_and_provenance=None,actual_genuine_review_or_decision_created=False),
        separate_dispatch_boundary=dict(no_automatic_action_after_material_collection_review_or_decision=True,separate_explicit_genuinely_authorized_action_needed_before_dispatch=True,actual_dispatch_authorization_or_instruction=None,actual_delivery_outcome=None,actual_receipt=None,actual_post_delivery_time=None,no_outcome_required_for_first_grant_but_own_trace_rule_and_scope_required=True),
        actual_records=dict(genuine_source_material=[],competent_own_reviews=[],reasoned_decision_bodies=[],binding_or_endpoint_approvals=[],separate_dispatch_authorizations=[],deliveries_receipts_or_context_returns=[]),
        actual_state=dict(original_decision_rule_locally_available=True,actual_preexisting_competent_actor_or_faculty=None,actual_complete_same_scope_evidence_or_own_review=None,actual_selected_option=None,actual_reasoned_decision_body=None,actual_approved_unique_endpoint_list=None,actual_authorization_interval_or_scope=None,actual_external_genuine_evidence_inventory=None,actual_IPD09_satisfied=False,actual_I291_unit_performed_or_completed=False,actual_genuine_grant=False,actual_attempt_count=0,request_sent=False,handoff_sent=False,SD01_active=True),
        conditional_future_steps=[dict(id=key,conditional_action=text,performed=False,actual_result=None) for key,text in STEPS],scope_controls={key:True for key in CONTROL_KEYS},
        preserved_plan={key:copy.deepcopy(r[key]) for key in ['completion_boundary','conditional_outcome_split','order_semantics','preserved_request']},
        first_genuine_input=copy.deepcopy(r['first_genuine_input']),access_controls=copy.deepcopy(r['access_controls']),preserved_request_delivery=copy.deepcopy(r['preserved_request_delivery']),preserved_request_stop_rules=copy.deepcopy(r['preserved_request_stop_rules']),preserved_critical_boundaries=copy.deepcopy(r['preserved_critical_boundaries']),inherited_boundaries=copy.deepcopy(r['inherited_boundaries']),
        current_effect={**review['current_effect'],'IPD09_exact_joint_decision_candidate_documentary_prepared':True},producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),publication=dict(commit_and_push_requested=True,publication_not_genuine_decision_review_grant_dispatch_or_acceptance=True))
def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary joint-decision contract'
    assert d['exact_unit']['id']=='IPD09' and len(d['exact_unit']['material_preparation_dependencies'])==11
    assert [row['id'] for row in d['material_dependencies']]==d['exact_unit']['material_preparation_dependencies']
    assert len(d['input_pins'])==1350 and len(d['conditional_decision_options'])==3 and len(d['exact_decision_binding_cards'])==9 and len(d['scope_controls'])==21
    assert all(row['actual_same_scope_genuine_source_review_or_approval'] is None and row['binding_satisfied'] is False for row in d['material_dependencies'])
    assert all(row['actual_selected'] is False and row['actual_grant'] is False for row in d['conditional_decision_options'])
    assert all(v==[] for v in d['actual_records'].values()) and len(d['preserved_critical_boundaries'])==18
    assert d['actual_state']['actual_selected_option'] is None and d['actual_state']['actual_attempt_count']==0
CASES=[]
def case(name,path,value):CASES.append((name,path,value))
case('wrong_unit',('unit_source','json_pointer'),'/resolution_units/7')
case('source_requirement_satisfied',('exact_requirement','satisfied'),True)
case('dependency_removed',('material_dependencies',),[])
case('IPD09_self_dependency',('exact_unit','material_preparation_dependencies'),['IPD09'])
for i in range(11):case('dependency_%d_preapproved'%i,('material_dependencies',i,'binding_satisfied'),True)
case('IPD10_candidate_fabricated',('material_dependencies',8,'candidate_source'),{})
case('required_source_review_invented',('material_dependencies',0,'actual_same_scope_genuine_source_review_or_approval'),{})
case('prior_satisfaction_required',('material_dependencies',3,'prior_satisfied_flag_not_a_precondition_for_joint_decision'),False)
case('payload_changed',('exact_message','exact_requirement','text'),'INVENTED')
case('automatic_retry',('original_action_limits','automatic_retry'),True)
for i in range(3):
    case('option_%d_selected'%i,('conditional_decision_options',i,'actual_selected'),True)
    case('option_%d_reason_invented'%i,('conditional_decision_options',i,'actual_actor_body_or_reason'),'INVENTED')
    case('option_%d_rule_removed'%i,('conditional_decision_options',i,'conditional_rule'),'INVENTED')
for i in range(9):case('binding_%d_approved'%i,('exact_decision_binding_cards',i,'complete_or_approved'),True)
case('review_actor_invented',('genuine_decision_body_template','actual_canonical_decision_actor_eligibility_and_preexisting_own_faculty'),'INVENTED')
case('decision_body_created',('genuine_decision_body_template','actual_genuine_review_or_decision_created'),True)
case('auto_dispatch',('separate_dispatch_boundary','no_automatic_action_after_material_collection_review_or_decision'),False)
case('explicit_action_waived',('separate_dispatch_boundary','separate_explicit_genuinely_authorized_action_needed_before_dispatch'),False)
case('outcome_invented',('separate_dispatch_boundary','actual_delivery_outcome'),{})
case('actual_decision_instantiated',('actual_records','reasoned_decision_bodies'),[{}])
for key in ['actual_selected_option','actual_reasoned_decision_body','actual_approved_unique_endpoint_list','actual_authorization_interval_or_scope','actual_external_genuine_evidence_inventory']:case(key,('actual_state',key),0)
for key in ['actual_IPD09_satisfied','actual_I291_unit_performed_or_completed','actual_genuine_grant','request_sent','handoff_sent']:case(key,('actual_state',key),True)
case('attempt_made',('actual_state','actual_attempt_count'),1)
for key in CONTROL_KEYS:case(key,('scope_controls',key),False)
case('future_step_performed',('conditional_future_steps',2,'performed'),True)
case('joint_review_rule_removed',('conditional_future_steps',2,'conditional_action'),'INVENTED')
case('outcome_as_first_grant_precondition',('preserved_plan','conditional_outcome_split','actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite'),False)
case('trace_rule_waived',('preserved_plan','conditional_outcome_split','missing_required_trace_rule_or_own_scope_still_blocks_positive_decision'),False)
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
    return dict(schema='d5.i309-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),checks=[
        'Exact I291 IPD09/I289 reasoned joint-decision requirement/latest I308 review and all11 dependencies retained in same scope;no self/prior-approved-flag dependency.',
        'IPD01-08 available documentary candidate/review links,IPD10-12 original I289/I291 rule links only,no dedicated candidates or genuine approvals fabricated.',
        'Three conditional authorize/reject/defer options and9 binding cards,no actual selection/reason/body/review/approval or competent decision instantiated.',
        'Complete exact sources/faculty/currentness/same scope needed for positive decision;finite endpoint/binding approvals may be expressed jointly,no circular earlier IPD09 grant.',
        'IPD11 own trace rule/authority before decision;actual outcome/receipt/time deferred until separately authorized performed delivery,not first-grant input;IPD12 required missing controls retained.',
        'Exact note/eight files/action/future-decision/namespace retained,raw bytes not genuine content/source authenticity/transport/Reader cost/capacity/service900 proof.',
        'Separate explicit authorized action still needed before actual dispatch,no action automatic after material/review/decision,no engine/endpoints/service created.',
        'Genuine decision-body template empty,six actual lists empty,five future steps unperformed;unknown required source/faculty/channel constraints no grant inferred,not fabricated genuine rejection/deferral.',
        'No cross-scope EA/intake/acceptance/full A01/RQ02 grant,new gate/lot/RT/entry phase or execution/quotas;changed affected A01-A08 invalidation/deferred CE12 intact.',
        '1350 input pins base-verified and1035 published files preserved;exact-template/mutations are documentary preparation consistency,not independent semantic authority review.'],counts=dict(material_dependencies=11,conditional_options=3,exact_binding_cards=9,scope_controls=21,future_steps=5,empty_actual_lists=6,actual_attempts=0,input_pins=1350,preserved_published_files=1035),rejection_checks=results,current_effect=d['current_effect'],limitations=[
        'No genuine competent authority/material sufficiency/joint decision obtained;all actual options/bodies/approved endpoints/intervals null,IPD09 pending,SD01 active,no grant or dispatch.',
        'Candidate and same-assistant exact-template/mutation checks do not create genuine review/independence/acceptance or satisfy other bindings;IPD10-12 remain original rules pending their own material preparation/review.',
        'Global publication exit1/same37 historical findings,zero new configured patterns;not exhaustive/global security PASS.'],runtime_harness='N/A: own documentary JSON/Git/hash checks and mutations plus limited stdlib publication hygiene;no product/component,decision engine or delivery boundary.',rollback_files=sorted(FILES),over400_lines_declared=True,overage_reason='One IPD09 exact joint-decision candidate with eleven source dependencies,three conditional options,nine binding cards,state/scope preservation,pins and checks;no PR requested.')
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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published1030'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==1035
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1035']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,material_dependencies=11,conditional_options=3,exact_binding_cards=9,scope_controls=21,future_steps=5,rejections=len(CASES),input_pins=1350,preserved_published_files=1035,publication=publication_check(),IPD09_satisfied=False,genuine_grant=False,actual_attempts=0,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
