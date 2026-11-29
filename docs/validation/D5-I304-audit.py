#!/usr/bin/env python3
"""Independent documentary checks of I303; no historical audit or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='c60f2f9da7ad6b7f30484f0a25c61e5c5e17c5df'
SUBJECT=P+'D5-I303-IPD06-ACTION-ATTEMPT-LIMITS-CANDIDATE.json'
OLD_SEAL=P+'D5-I303-integrity.json'
PRIOR_FILES={SUBJECT,OLD_SEAL,P+'D5-I303-preparation-check.json',P+'D5-I303-audit.py','docs/design/D5-I303-IPD06-ACTION-ATTEMPT-LIMITS.md'}
REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PLAN=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
LATEST=P+'D5-I302-I301-documentary-review.json'
RECON=P+'D5-I304-I303-source-reconstruction.json'
REVIEW=P+'D5-I304-I303-documentary-review.json'
AUDIT=P+'D5-I304-audit.py'
SEAL=P+'D5-I304-integrity.json'
DOC='docs/design/D5-I304-I303-IPD06-ACTION-ATTEMPT-LIMITS-REVIEW.md'
FILES={RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD06_ACTION_ATTEMPT_LIMITS_REVIEW_NO_GRANT_ATTEMPT_OR_ADMISSION'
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
RULE_TRUE='communication_only_exact_note_and_eight_whole_files finite_proposed_mapping_not_approved_mapping no_prior_IPD09_grant_needed_for_documentary_preparation positive_action_needs_genuine_fully_bound_own_IPD09_decision_and_current_validity no_automatic_retry_followup_forward_extra_recipient_channel_payload_or_response_fetch source_established_endpoint_identity_not_human_alias_string_dedup any_transport_or_attempt_unit_ambiguity_required_for_scope_remains_gap no_assumption_provider_retries_are_free_outside_the_one_attempt_scope uncertainty_partial_failure_expiration_needs_new_exact_own_decision_before_further_action new_decision_required_not_a_grant_or_automatic_retry_entitlement changed_scope_requires_refixed_candidate_fresh_affected_review_and_own_decision no_implementation_service_transport_atomicity_durability_or_delivery_guarantee'.split()
CONTROLS='candidate_not_delivery_engine_counter_scheduler_or_backend no_actual_endpoint_or_person_or_authority_or_outcome_fabricated no_contact_lookup_fetch_private_credential_access_provision_configuration_probe_or_quota_change no_new_gate_lot_RT_or_entry_acceptance_phase raw_payload_not_transport_Reader_cost_capacity_or_service900_proof own_competent_review_not_assistant_PASS_required IPD11_trace_rule_before_decision_actual_outcome_only_after_authorized_performed_delivery unknown_required_scope_transport_or_counting_constraints_defer_delivery no_EA_nomination_enrollment_adoption_intake_verification_acceptance_or_product_execution_from_action_rule no_private_material_auto_publication_or_new_Reader_input'.split()
OUTCOMES=[('NO_GENUINE_GRANT_OR_EXACT_FINITE_SCOPE',['Do not act','positive action does']),('KNOWN_COMPLETED_FUTURE_AUTHORIZED_ATTEMPT',['Only record actual outcome under own authority','no followup/forward/response fetch or new attempt','Ack not authority']),('UNCERTAIN',['no presumed non-delivery or reset of count','new exact own decision','not granted here']),('PARTIAL',['no completing fragments/re-sending remaining files/other endpoint automatically','New exact own decision','changed scope re-fixed/re-reviewed']),('FAILED',['No automatic retry or inferred unused entitlement','new exact own decision']),('EXPIRED',['No reuse/extension/automatic retry of expired authority','Genuine current validity','new exact own decision']),('CHANGED_SCOPE_OR_SOURCE',['Invalidate affected note/files/actors/recipients/channel/endpoint/custodian/scope/validity','new fixed scope and own decision','no approval transfer or rebind']),('AMBIGUOUS_ENDPOINT_EQUALITY_OR_ATTEMPT_UNIT',['Defer action','genuinely source-supported and decided','no string dedup','credential/network probe'])]
STEPS=[['exact I289 note/eight files','do not satisfy recipients/channel/action approval'],['genuinely'],['source-established endpoint equality','Do not infer unique count from aliases','Required unresolved counting/transport constraints defer delivery'],['Genuine competent own-authority actor','IPD09 jointly approves exact endpoints and action','no earlier grant prerequisite'],['affected A01-A08 invalidations','only actual later authorized/performed outcome','No event/receipt before first decision','automatic retry/followup/forward/fetch or dispatch']]
# The second source step spells genuine with uppercase/lowercase context; exact meaningful clauses below.
STEPS[1]=['genuine recipient/finite unique endpoint/channel/custodian/use sources are legitimately supplied','No prior IPD09 grant needed','no lookup/contact/service/probe']
def inspect(d):
    q,r=rd(REQUEST),rd(PLAN)
    assert d['candidate_id']=='IPD06-ACTION-ATTEMPT-LIMITS-CANDIDATE-01'
    assert d['unit_source']==pin(PLAN,'/resolution_units/5') and d['exact_unit']==r['resolution_units'][5]
    assert d['exact_unit']['material_preparation_dependencies']==['IPD03','IPD04','IPD05']
    assert d['requirement_source']==pin(REQUEST,'/authorization_binding_requirements/5') and d['exact_requirement']==q['authorization_binding_requirements'][5]
    assert d['latest_review']==pin(LATEST)
    expected=[('IPD03',2,'D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY-CANDIDATE.json','D5-I298-I297-documentary-review.json'),('IPD04',3,'D5-I299-IPD04-CHANNEL-UNIQUE-ENDPOINTS-CUSTODIAN-CANDIDATE.json','D5-I300-I299-documentary-review.json'),('IPD05',4,'D5-I301-IPD05-EXACT-PAYLOAD-CANDIDATE.json','D5-I302-I301-documentary-review.json')]
    assert len(d['material_dependencies'])==3
    for row,(key,index,candidate,review) in zip(d['material_dependencies'],expected):
        assert row==dict(id=key,source=pin(PLAN,'/resolution_units/'+str(index)),exact_unit=r['resolution_units'][index],candidate_source=pin(P+candidate),documentary_review_source=pin(P+review),actual_genuine_review_or_binding_approval=None,binding_satisfied=False,documentary_basis_not_genuine_authority_or_approval=True,exact_local_payload_available_only=(key=='IPD05'))
    assert d['exact_message']==q['exact_proposed_message'] and d['exact_files']==q['exact_proposed_attachments'] and d['payload_totals']==q['payload_totals']
    note=d['exact_message']['exact_requirement'];raw=note['text'].encode('utf-8')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256'] and note['newline']=='LF' and '\r' not in note['text']
    assert len(d['exact_files'])==8 and sum(x['bytes'] for x in d['exact_files'])==839704
    for row in d['exact_files']:
        assert len((ROOT/row['path']).read_bytes())==row['bytes'] and sha(row['path'])==row['sha256'] and row['whole_document'] is True
    assert d['original_action_limits']==q['proposed_action_limits']
    rule=d['proposed_action_rule'];assert set(rule)==set(RULE_TRUE)|{'max_attempts_per_explicitly_approved_unique_endpoint','actual_approved_unique_endpoint_list','actual_unique_endpoint_count','actual_total_approved_attempt_ceiling'}
    assert all(rule[key] is True for key in RULE_TRUE)
    assert type(rule['max_attempts_per_explicitly_approved_unique_endpoint']) is int and rule['max_attempts_per_explicitly_approved_unique_endpoint']==1
    assert all(rule[key] is None for key in ['actual_approved_unique_endpoint_list','actual_unique_endpoint_count','actual_total_approved_attempt_ceiling'])
    template=d['proposed_endpoint_action_template']
    assert set(template)==set('recipient_canonical_identity_or_alias_source proposed_exact_endpoint_and_channel source_established_uniqueness_and_alias_mapping custodian_and_own_use_faculty operator_and_issuer_faculty_source exact_note_and_eight_file_scope_source proposed_max_attempts actual_endpoint_approval own_authorization_scope_window_currentness_or_revocation required_transport_or_counting_constraints actual_attempt_record_or_count actual_outcome_or_receipt'.split())
    assert template['exact_note_and_eight_file_scope_source']==pin(REQUEST) and type(template['proposed_max_attempts']) is int and template['proposed_max_attempts']==1
    assert all(v is None for k,v in template.items() if k not in {'exact_note_and_eight_file_scope_source','proposed_max_attempts'})
    assert len(d['outcome_guidance'])==8
    for i,(row,(condition,words)) in enumerate(zip(d['outcome_guidance'],OUTCOMES),1):
        assert row['id']=='O%02d'%i and row['condition']==condition and all(word in row['required_boundary'] for word in words)
        assert row['actual_event'] is None and row['actual_decision'] is None and row['action_or_retry_authorized'] is False
    assert d['genuine_scope_review_template']==dict(actual_reviewer_identity_eligibility_and_own_faculty=None,complete_sources_reviewed=[],closed_finite_scope_operator_recipient_endpoint_payload_validity_denial_reasons=None,review_body_locator_bytes_digest_provenance=None,actual_genuine_review_or_decision_created=False)
    assert d['actual_records']==dict(proposed_genuine_endpoint_mappings=[],genuine_scope_reviews=[],decisions=[],attempts=[],outcomes_or_receipts=[])
    assert d['actual_state']==dict(approved_recipients_endpoints_channel_custodian=None,actual_finite_endpoint_inventory=None,actual_operator_issuer_faculty_or_scope_validity=None,actual_attempt_count=0,actual_event_or_receipt=None,actual_genuine_own_review=None,actual_IPD06_satisfied=False,actual_I291_unit_performed_or_completed=False,actual_IPD09_grant=False,request_sent=False,handoff_sent=False,SD01_active=True)
    assert type(d['actual_state']['actual_attempt_count']) is int
    assert len(d['conditional_future_steps'])==5
    for i,(row,words) in enumerate(zip(d['conditional_future_steps'],STEPS),1):
        assert row['id']=='A%02d'%i and row['performed'] is False and row['actual_result'] is None and all(word in row['conditional_action'] for word in words),row['id']
    assert set(d['scope_controls'])==set(CONTROLS) and all(d['scope_controls'][key] is True for key in CONTROLS)
    assert set(d['preserved_plan'])=={'completion_boundary','conditional_outcome_split','order_semantics','preserved_request'}
    for key,value in d['preserved_plan'].items():assert value==r[key],key
    for key in ['first_genuine_input','access_controls','preserved_request_delivery','preserved_request_stop_rules','preserved_critical_boundaries','inherited_boundaries']:assert d[key]==r[key],key
    assert len(d['preserved_critical_boundaries'])==18
    assert d['current_effect']=={**rd(LATEST)['current_effect'],'IPD06_action_attempt_limits_candidate_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_genuine_scope_review_authority_grant_attempt_delivery_or_acceptance'] is True
    pointers(d)
    return dict(material_dependencies=3,conditional_outcomes=8,unperformed_future_steps=5,note_bytes=2505,whole_files=8,file_bytes=839704,note_plus_files_bytes=842209,max_proposed_attempts_per_approved_unique_endpoint=1,approved_endpoint_list=None,unique_endpoint_count=None,total_approved_attempt_ceiling=None,actual_attempts=0,IPD06_satisfied=False,IPD09_grant=False,request_sent=False,IP01_completed=False,D5_closed=False)
CASES=[]
def case(name,path,value):CASES.append((name,path,value))
case('wrong_unit',('unit_source','json_pointer'),'/resolution_units/4')
case('source_requirement_satisfied',('exact_requirement','satisfied'),True)
case('dependency_removed',('material_dependencies',),[])
case('dependency_approved',('material_dependencies',0,'binding_satisfied'),True)
case('payload_modified',('exact_message','exact_requirement','text'),'INVENTED')
case('extra_file',('exact_files',),[])
case('original_retry',('original_action_limits','automatic_retry'),True)
case('raised_limit',('proposed_action_rule','max_attempts_per_explicitly_approved_unique_endpoint'),2)
for key in ['actual_approved_unique_endpoint_list','actual_unique_endpoint_count','actual_total_approved_attempt_ceiling']:case(key,('proposed_action_rule',key),0)
for key in RULE_TRUE:case(key,('proposed_action_rule',key),False)
case('endpoint_invented',('proposed_endpoint_action_template','proposed_exact_endpoint_and_channel'),'INVENTED')
case('unknown_count_as_zero',('proposed_endpoint_action_template','actual_attempt_record_or_count'),0)
for i in range(8):case('outcome_%d_granted'%i,('outcome_guidance',i,'action_or_retry_authorized'),True)
case('uncertainty_reset_rule_removed',('outcome_guidance',2,'required_boundary'),'INVENTED')
case('outcome_invented',('outcome_guidance',1,'actual_event'),{})
case('genuine_review_created',('genuine_scope_review_template','actual_genuine_review_or_decision_created'),True)
case('attempt_created',('actual_records','attempts'),[{}])
for key in ['actual_IPD06_satisfied','actual_I291_unit_performed_or_completed','actual_IPD09_grant','request_sent','handoff_sent']:case(key,('actual_state',key),True)
case('attempt_count',('actual_state','actual_attempt_count'),1)
case('future_step_performed',('conditional_future_steps',3,'performed'),True)
case('new_grant_circularity',('conditional_future_steps',3,'conditional_action'),'INVENTED')
for key in CONTROLS:case(key,('scope_controls',key),False)
case('post_outcome_precondition',('preserved_plan','conditional_outcome_split','actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite'),False)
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
CRITERIA=['Exact I291 IPD06 unit and I289 requirement retained,not a different binding or approval.', 'Three material dependencies IPD03/IPD04/IPD05 pinned to exact units,candidates and reviews;none genuinely approved.', 'Known local IPD05 availability distinguished from genuine content/faculty/scope review and action grant.', 'Exact note2505 UTF8/LF bytes and eight original whole files839704 bytes retained,raw842209 with repetitions.', 'No ninth attachment or latest-review payload expansion,normalization or transport export inferred.', 'Original one-attempt action rule unchanged,not a new delivery mechanism or service contract.', 'One proposed attempt per explicitly approved unique endpoint of finite exact list,not per human or alias.', 'Approved list,unique endpoint count and aggregate approved ceiling remain null,not invented zero or one.', 'Actual global attempts0 distinguished from unknown per-endpoint actual records and approved scope.', 'Proposed endpoint template retains canonical mapping,source-established identity,channel,custody,use faculty and own validity unknown.', 'Endpoint equality source-established,no normalization/string alias dedup or person inferred from endpoint.', 'No automatic retry,followup,forward,extra recipient/channel/payload or response fetch.', 'Provider/transport retries not assumed free or outside attempt scope;required ambiguity defers delivery.', 'Preparation does not require prior IPD09 grant,positive action needs genuine fully bound own decision/current validity.', 'IPD09 may jointly approve finite endpoints and action,no circular prior approval or performed delivery condition.', 'Known completed hypothetical attempt creates no further action entitlement;ack not authority/authenticity/intake/acceptance.', 'Uncertain delivery stops action,no assumed non-delivery or count reset;new exact own decision required,not granted.', 'Partial delivery allows no automatic fragment completion,resending remaining files or endpoint substitution.', 'Failed delivery yields no automatic retry or unused entitlement;new exact own decision required.', 'Expired authority yields no extension/reuse/retry;genuine current validity and new exact own decision required.', 'Changed source/scope invalidates affected review,requires refixing/fresh decision,no approval transfer/rebind.', 'Ambiguous attempt unit or endpoint equality remains gap,no network/credential probe or assumed atomicity/durability.', 'All8 conditional rows event/decision null and authorized false,no actual incident or receipt invented.', 'Genuine own scope-review form empty;five actual lists empty,same assistant PASS not competent independent review/R08 acceptance.', 'Five future steps unperformed with exact material,source,identity,counting,own review/change boundaries.', 'All10 scope controls retained,no engine/counter/scheduler/backend,provision,contact,private fetch or quota change.', 'IPD11 trace rule/own authority reviewable before decision;actual outcome only after separately authorized performed future delivery.', 'IPD12 excludes not-yet-due actual outcome from first-grant conditions without waiving trace rule or required binding evidence.', 'Original reentry/context/gaps/namespace/full A01/RT02-RT05/criteria and genuine roles retained,no additional gate/lot/RT/entry phase.', 'All18 boundaries and14 exclusions retained,no backward W02/future roster/CE10/blanket R01-R02 condition.', 'Raw bytes not transport/envelope/encoding/expansion/Reader/global cost/capacity/service900 or resource proof;unknown required constraints defer.', 'Future private material requires own custody/content-publication faculty,no automatic commit or new Reader input.', 'Both Readers/caps/guards/outputs/quotas/reserves and negative I122/CP07/E06/PJC115-R2/D5 state retained,CE12 receipt deferred.', 'Own source-only checks and mutations separate from prior exact-template generator,not historical audit execution or genuine approval.', '1325 input pins verified against base Git blobs,1010 historical published files preserved,global37 historical publication findings unchanged.']
def verify_blobs(pins):
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+path+'\n' for path in sorted(pins)).encode()))
    for path,digest in sorted(pins.items()):
        header=stream.readline().decode().split();assert len(header)==3 and header[1]=='blob',path
        body=stream.read(int(header[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(path),path
    assert not stream.read()
def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{path:sha(path) for path in PRIOR_FILES}}
    assert len(pins)==1325;verify_blobs(pins)
    return dict(schema='d5.i304-source-reconstruction.v1',increment='I304',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],current_effect={**d['current_effect'],'IPD06_action_attempt_limits_candidate_documentary_reviewed':True})
def build_review(rec):
    return dict(schema='d5.i304-documentary-review.v1',increment='I304',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_ACTION_ATTEMPT_RULES_NOT_GENUINE_SCOPE_REVIEW_GRANT_ATTEMPT_OR_ADMISSION',findings=[],criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1325,preserved_published_files=1010,additional_rejections=len(CASES)),additional_I304_rejections=reject(rd(SUBJECT)),method=dict(separate_source_rule_dependency_payload_state_outcome_and_future_step_checks=True,historical_audits_imported_or_executed=False,prior_template_reproduction_not_claimed=True),clarifications=['I303 prepares proposed action limits,not an instantiated finite endpoint mapping,genuine authority scope review or IPD09 joint decision.IPD06 remains MISSING_NOT_REVIEWED_NOT_GRANTED.', 'One attempt is per explicitly approved unique endpoint of a finite exact list.The list,count and total ceiling remain unknown;actual attempts0 does not turn unknown scope into an approved empty set.', 'Uncertain/partial/failed/expired delivery requires a separately new exact own decision before further action.This requirement is not a new grant,retry entitlement,count reset,automatic completion or replacement endpoint.', 'Provider/internal transport retries cannot be presumed outside scope.Required unknown endpoint equality,attempt-unit or transport constraints defer action;no service,atomicity or durability guarantee is constructed.', 'Preparation/legitimately supplied references do not require prior IPD09 permission;positive action needs exact genuine actor/faculty/operator/recipient/channel/payload/validity decision.Joint approval can bind endpoints/action without prior approval of itself.', 'IPD11 rule and own trace authority are reviewable before decision;actual outcome/receipt/time remain deferred until a separately authorized and actually performed delivery.IPD12 does not require a future event for the first decision and does not waive trace rules.', 'I304 separately checks sources,dependency cards,payload raw bytes,rule fields,unknown state,eight hypothetical outcomes and five unperformed future steps.No historical audit scripts are imported or executed;I303 preparation check is historical source material,not rerun or claimed independently reproduced.', 'No new documentary defect found does not establish authentic faculty,competent review,acceptance or admission.All genuine bindings,30 gates and E01-E05 remain pending;PJC115-R2 disabled,D5 open.'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),current_effect=rec['current_effect'],limitations=['Documentary consistency review only;genuine finite endpoint mapping,actors/faculties/currentness/own decision remain missing.IPD06 pending,SD01 active,no attempt or grant.', 'All12 IPD/A01-A08/30 gates/E01-E05 remain pending,PJC115-R2 disabled,D5 open.No product/component execution or quota/reserve change.', 'Publication global exit1/same37 historical findings,zero new configured patterns;not exhaustive/global security PASS.'],work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I304-audit.py',expected_result=STATUS,over400_lines_declared=True,reason='One source-only IPD06 action/attempt-limit review with source pins,preservation,semantic criteria and negative mutations;no PR requested.',runtime_harness='N/A: own documentary JSON/Git/raw hashes/pointers/text/mutations and limited publication hygiene;no product/component or delivery boundary.'),publication=dict(commit_and_push_requested=True,publication_not_delivery_scope_approval_authority_grant_attempt_or_acceptance=True))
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1005'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)};assert len(preserved)==1010
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1010']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1325,preserved_published_files=1010,publication=publication_check(),findings=[],actual_attempts=0,IPD06_satisfied=False,IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
