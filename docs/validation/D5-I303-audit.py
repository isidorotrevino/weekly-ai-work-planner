#!/usr/bin/env python3
"""I303 documentary action/attempt-limit candidate only; no delivery implementation/execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '60bf6dfb608460cc0b7731848350dff4542cee75'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REVIEW = P+'D5-I302-I301-documentary-review.json'
REVIEW_DOC = 'docs/design/D5-I302-I301-IPD05-PAYLOAD-INTEGRITY-AUTHORIZATION-REVIEW.md'
PRIOR_SEAL = P+'D5-I302-integrity.json'
PRIOR_FILES = {REVIEW,REVIEW_DOC,PRIOR_SEAL,P+'D5-I302-I301-source-reconstruction.json',P+'D5-I302-audit.py'}
CANDIDATE = P+'D5-I303-IPD06-ACTION-ATTEMPT-LIMITS-CANDIDATE.json'
CHECK = P+'D5-I303-preparation-check.json'
AUDIT = P+'D5-I303-audit.py'
SEAL = P+'D5-I303-integrity.json'
DOC = 'docs/design/D5-I303-IPD06-ACTION-ATTEMPT-LIMITS.md'
FILES = {CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD06_ACTION_ATTEMPT_LIMITS_CANDIDATE_PREPARED_NO_APPROVED_ENDPOINTS_GRANT_OR_ATTEMPTS_NOT_ADMITTED'

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path,pointer=''):
    return dict(path=path,sha256=sha(path),json_pointer=pointer)

DEPENDENCIES = [
('IPD03',2,P+'D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY-CANDIDATE.json',P+'D5-I298-I297-documentary-review.json'),
('IPD04',3,P+'D5-I299-IPD04-CHANNEL-UNIQUE-ENDPOINTS-CUSTODIAN-CANDIDATE.json',P+'D5-I300-I299-documentary-review.json'),
('IPD05',4,P+'D5-I301-IPD05-EXACT-PAYLOAD-CANDIDATE.json',REVIEW)]
OUTCOMES = [
('NO_GENUINE_GRANT_OR_EXACT_FINITE_SCOPE','Do not act;keep not granted/not sent and gaps. Preparing rules does not require prior grant,positive action does.'),
('KNOWN_COMPLETED_FUTURE_AUTHORIZED_ATTEMPT','Only record actual outcome under own authority;no followup/forward/response fetch or new attempt from success. Ack not authority,authenticity,intake/context verification or acceptance.'),
('UNCERTAIN','Stop further action;no presumed non-delivery or reset of count. Separately new exact own decision required before any further attempt;not granted here.'),
('PARTIAL','Stop further action;no completing fragments/re-sending remaining files/other endpoint automatically. New exact own decision before further attempt,changed scope re-fixed/re-reviewed.'),
('FAILED','No automatic retry or inferred unused entitlement. Preserve actual failure/unknowns under own authority;new exact own decision before further attempt.'),
('EXPIRED','No reuse/extension/automatic retry of expired authority. Genuine current validity and separately new exact own decision needed before further action.'),
('CHANGED_SCOPE_OR_SOURCE','Invalidate affected note/files/actors/recipients/channel/endpoint/custodian/scope/validity reviews before progress;new fixed scope and own decision,no approval transfer or rebind.'),
('AMBIGUOUS_ENDPOINT_EQUALITY_OR_ATTEMPT_UNIT','Defer action until exact scope/identity/counting semantics are genuinely source-supported and decided;no string dedup,assumed provider retry/atomicity/durability or credential/network probe.')]
STEPS = [
('A01','Carry forward exact I289 note/eight files and original one-attempt/denial rule as candidate scope;known local payload bytes do not satisfy recipients/channel/action approval.'),
('A02','If genuine recipient/finite unique endpoint/channel/custodian/use sources are legitimately supplied,map proposed per-endpoint actions with exact source links and unknowns. No prior IPD09 grant needed to prepare mapping,no lookup/contact/service/probe to obtain it.'),
('A03','Keep source-established endpoint equality,recipient mappings and transport/attempt-unit restrictions explicit. Do not infer unique count from aliases or hide automatic provider/transport retries. Required unresolved counting/transport constraints defer delivery,not quota or implementation changes.'),
('A04','Genuine competent own-authority actor reviews closed finite action scope,operator/faculty/recipients/channel/payload/validity/denials and uncertainty rules with complete sources/reasons. Same assistant/check not review;IPD09 jointly approves exact endpoints and action,no earlier grant prerequisite.'),
('A05','Preserve originals/gaps/changes and affected A01-A08 invalidations;only actual later authorized/performed outcome can be annotated under own authority. No event/receipt before first decision,automatic retry/followup/forward/fetch or dispatch from this plan.')]

def build_candidate():
    request,resolution,review=rd(AUTH_REQUEST),rd(RESOLUTION_PLAN),rd(REVIEW)
    return dict(schema='d5.i303-ipd06-action-attempt-limits-candidate.v1',increment='I303',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,
        candidate_id='IPD06-ACTION-ATTEMPT-LIMITS-CANDIDATE-01',status=STATUS,
        unit_source=pin(RESOLUTION_PLAN,'/resolution_units/5'),exact_unit=copy.deepcopy(resolution['resolution_units'][5]),
        requirement_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/5'),exact_requirement=copy.deepcopy(request['authorization_binding_requirements'][5]),latest_review=pin(REVIEW),
        input_pins={**rd(P+'D5-I302-I301-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},
        material_dependencies=[dict(id=key,source=pin(RESOLUTION_PLAN,'/resolution_units/'+str(index)),exact_unit=copy.deepcopy(resolution['resolution_units'][index]),
            candidate_source=pin(candidate),documentary_review_source=pin(previous),actual_genuine_review_or_binding_approval=None,
            binding_satisfied=False,documentary_basis_not_genuine_authority_or_approval=True,
            exact_local_payload_available_only=(key=='IPD05')) for key,index,candidate,previous in DEPENDENCIES],
        exact_message=copy.deepcopy(request['exact_proposed_message']),exact_files=copy.deepcopy(request['exact_proposed_attachments']),payload_totals=copy.deepcopy(request['payload_totals']),
        original_action_limits=copy.deepcopy(request['proposed_action_limits']),
        proposed_action_rule=dict(communication_only_exact_note_and_eight_whole_files=True,
            max_attempts_per_explicitly_approved_unique_endpoint=1,actual_approved_unique_endpoint_list=None,
            actual_unique_endpoint_count=None,actual_total_approved_attempt_ceiling=None,
            finite_proposed_mapping_not_approved_mapping=True,no_prior_IPD09_grant_needed_for_documentary_preparation=True,
            positive_action_needs_genuine_fully_bound_own_IPD09_decision_and_current_validity=True,
            no_automatic_retry_followup_forward_extra_recipient_channel_payload_or_response_fetch=True,
            source_established_endpoint_identity_not_human_alias_string_dedup=True,
            any_transport_or_attempt_unit_ambiguity_required_for_scope_remains_gap=True,
            no_assumption_provider_retries_are_free_outside_the_one_attempt_scope=True,
            uncertainty_partial_failure_expiration_needs_new_exact_own_decision_before_further_action=True,
            new_decision_required_not_a_grant_or_automatic_retry_entitlement=True,
            changed_scope_requires_refixed_candidate_fresh_affected_review_and_own_decision=True,
            no_implementation_service_transport_atomicity_durability_or_delivery_guarantee=True),
        proposed_endpoint_action_template=dict(recipient_canonical_identity_or_alias_source=None,proposed_exact_endpoint_and_channel=None,
            source_established_uniqueness_and_alias_mapping=None,custodian_and_own_use_faculty=None,operator_and_issuer_faculty_source=None,
            exact_note_and_eight_file_scope_source=pin(AUTH_REQUEST),proposed_max_attempts=1,actual_endpoint_approval=None,
            own_authorization_scope_window_currentness_or_revocation=None,required_transport_or_counting_constraints=None,
            actual_attempt_record_or_count=None,actual_outcome_or_receipt=None),
        outcome_guidance=[dict(id='O%02d'%(i+1),condition=key,required_boundary=text,actual_event=None,actual_decision=None,
            action_or_retry_authorized=False) for i,(key,text) in enumerate(OUTCOMES)],
        genuine_scope_review_template=dict(actual_reviewer_identity_eligibility_and_own_faculty=None,complete_sources_reviewed=[],
            closed_finite_scope_operator_recipient_endpoint_payload_validity_denial_reasons=None,review_body_locator_bytes_digest_provenance=None,
            actual_genuine_review_or_decision_created=False),
        actual_records=dict(proposed_genuine_endpoint_mappings=[],genuine_scope_reviews=[],decisions=[],attempts=[],outcomes_or_receipts=[]),
        actual_state=dict(approved_recipients_endpoints_channel_custodian=None,actual_finite_endpoint_inventory=None,
            actual_operator_issuer_faculty_or_scope_validity=None,actual_attempt_count=0,actual_event_or_receipt=None,
            actual_genuine_own_review=None,actual_IPD06_satisfied=False,actual_I291_unit_performed_or_completed=False,
            actual_IPD09_grant=False,request_sent=False,handoff_sent=False,SD01_active=True),
        conditional_future_steps=[dict(id=key,conditional_action=text,performed=False,actual_result=None) for key,text in STEPS],
        scope_controls=dict(candidate_not_delivery_engine_counter_scheduler_or_backend=True,
            no_actual_endpoint_or_person_or_authority_or_outcome_fabricated=True,
            no_contact_lookup_fetch_private_credential_access_provision_configuration_probe_or_quota_change=True,
            no_new_gate_lot_RT_or_entry_acceptance_phase=True,
            raw_payload_not_transport_Reader_cost_capacity_or_service900_proof=True,
            own_competent_review_not_assistant_PASS_required=True,
            IPD11_trace_rule_before_decision_actual_outcome_only_after_authorized_performed_delivery=True,
            unknown_required_scope_transport_or_counting_constraints_defer_delivery=True,
            no_EA_nomination_enrollment_adoption_intake_verification_acceptance_or_product_execution_from_action_rule=True,
            no_private_material_auto_publication_or_new_Reader_input=True),
        preserved_plan=dict(completion_boundary=copy.deepcopy(resolution['completion_boundary']),conditional_outcome_split=copy.deepcopy(resolution['conditional_outcome_split']),
            order_semantics=copy.deepcopy(resolution['order_semantics']),preserved_request=copy.deepcopy(resolution['preserved_request'])),
        first_genuine_input=copy.deepcopy(resolution['first_genuine_input']),access_controls=copy.deepcopy(resolution['access_controls']),
        preserved_request_delivery=copy.deepcopy(resolution['preserved_request_delivery']),preserved_request_stop_rules=copy.deepcopy(resolution['preserved_request_stop_rules']),
        preserved_critical_boundaries=copy.deepcopy(resolution['preserved_critical_boundaries']),inherited_boundaries=copy.deepcopy(resolution['inherited_boundaries']),
        current_effect={**review['current_effect'],'IPD06_action_attempt_limits_candidate_documentary_prepared':True},
        producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),
        publication=dict(commit_and_push_requested=True,publication_not_genuine_scope_review_authority_grant_attempt_delivery_or_acceptance=True))

def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary action contract'
    assert d['exact_unit']['id']=='IPD06' and d['exact_unit']['material_preparation_dependencies']==['IPD03','IPD04','IPD05']
    assert len(d['input_pins'])==1320 and len(d['material_dependencies'])==3 and len(d['outcome_guidance'])==8
    assert d['proposed_action_rule']['actual_total_approved_attempt_ceiling'] is None and d['actual_state']['actual_attempt_count']==0
    assert all(value==[] for value in d['actual_records'].values()) and len(d['preserved_critical_boundaries'])==18
    assert all(row['actual_event'] is None and row['action_or_retry_authorized'] is False for row in d['outcome_guidance'])

CASES = [
('unit_reassigned',('unit_source','json_pointer'),'/resolution_units/4'),('source_requirement_satisfied',('exact_requirement','satisfied'),True),
('dependency_removed',('material_dependencies',),[]),('IPD03_approval_invented',('material_dependencies',0,'binding_satisfied'),True),
('payload_as_approval',('material_dependencies',2,'actual_genuine_review_or_binding_approval'),{}),('message_changed',('exact_message','exact_requirement','text'),'INVENTED'),
('payload_changed',('payload_totals','attachment_raw_bytes'),0),('max_attempts_raised',('proposed_action_rule','max_attempts_per_explicitly_approved_unique_endpoint'),2),
('approved_endpoint_list_invented',('proposed_action_rule','actual_approved_unique_endpoint_list'),['INVENTED']),
('unique_endpoint_count_zero',('proposed_action_rule','actual_unique_endpoint_count'),0),('total_attempt_ceiling_invented',('proposed_action_rule','actual_total_approved_attempt_ceiling'),1),
('prior_grant_required',('proposed_action_rule','no_prior_IPD09_grant_needed_for_documentary_preparation'),False),
('automatic_retry_enabled',('proposed_action_rule','no_automatic_retry_followup_forward_extra_recipient_channel_payload_or_response_fetch'),False),
('dedup_by_human_alias',('proposed_action_rule','source_established_endpoint_identity_not_human_alias_string_dedup'),False),
('provider_retries_free',('proposed_action_rule','no_assumption_provider_retries_are_free_outside_the_one_attempt_scope'),False),
('new_decision_as_retry_entitlement',('proposed_action_rule','new_decision_required_not_a_grant_or_automatic_retry_entitlement'),False),
('uncertain_retry_without_decision',('proposed_action_rule','uncertainty_partial_failure_expiration_needs_new_exact_own_decision_before_further_action'),False),
('partial_auto_completion',('outcome_guidance',3,'action_or_retry_authorized'),True),('failed_retry_granted',('outcome_guidance',4,'actual_decision'),{}),
('expired_outcome_invented',('outcome_guidance',5,'actual_event'),{}),('outcome_row_removed',('outcome_guidance',),[]),
('endpoint_template_filled',('proposed_endpoint_action_template','proposed_exact_endpoint_and_channel'),'INVENTED'),
('actual_count_per_endpoint_invented',('proposed_endpoint_action_template','actual_attempt_record_or_count'),0),
('review_actor_invented',('genuine_scope_review_template','actual_reviewer_identity_eligibility_and_own_faculty'),'INVENTED'),
('actual_attempt_instantiated',('actual_records','attempts'),[{}]),('attempt_count_advanced',('actual_state','actual_attempt_count'),1),
('IPD06_satisfied',('actual_state','actual_IPD06_satisfied'),True),('IPD09_grant_created',('actual_state','actual_IPD09_grant'),True),
('genuine_review_created',('actual_state','actual_genuine_own_review'),{}),('handoff_sent',('actual_state','handoff_sent'),True),
('future_step_performed',('conditional_future_steps',0,'performed'),True),('delivery_engine_added',('scope_controls','candidate_not_delivery_engine_counter_scheduler_or_backend'),False),
('quota_change_allowed',('scope_controls','no_contact_lookup_fetch_private_credential_access_provision_configuration_probe_or_quota_change'),False),
('new_entry_gate',('scope_controls','no_new_gate_lot_RT_or_entry_acceptance_phase'),False),('raw_bytes_as_service',('scope_controls','raw_payload_not_transport_Reader_cost_capacity_or_service900_proof'),False),
('future_outcome_as_first_grant_condition',('preserved_plan','conditional_outcome_split','actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite'),False),
('retry_original_allowed',('original_action_limits','automatic_retry'),True),('IP01_completed',('preserved_plan','preserved_request','preserved_handoff','preserved_packet','transition','IP01_completed'),True),
('D5_closed',('current_effect','D5_closed'),True),('assistant_as_authority',('producer','competent_authority_review'),True)]

def build_check():
    d=rd(CANDIDATE);inspect(d);results=[]
    for name,path,value in CASES:
        mutant=copy.deepcopy(d);node=mutant
        for key in path[:-1]:node=node[key]
        node[path[-1]]=value
        try:inspect(mutant)
        except AssertionError:results.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return dict(schema='d5.i303-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),
        checks=['Exact I291 IPD06/I289 action requirement and latest I302 review retained,material dependencies IPD03/IPD04/IPD05 not satisfied grants.',
            'One proposed attempt per actually approved unique endpoint of finite exact list,not one total/human/alias or implied total count;actual endpoint count/list/total ceiling unknown.',
            'No automatic retries/followups/forward/extra recipients-channel-payload/fetch or free provider retries;uncertainty/partial/failure/expiry needs new exact own decision,not automatic retry entitlement.',
            'Eight conditional outcome-guidance rows/five future steps unperformed,no endpoint/actor/source/decision/attempt/outcome/receipt created.',
            'Exact I289 note2505/eight839704-file scope retained,no capacity/transport/atomicity/durability guarantee or implementation/service/credential/quota change.',
            'IPD09 joint exact own decision distinct from scope preparation;IPD11 rule/event split,original reentry/full A01/negative state preserved.',
            '1320 base-pinned inputs and1005 published files preserved,no historical audit mains/chains rerun.'],
        counts=dict(material_dependencies=3,outcome_guidance_rows=8,future_steps=5,max_proposed_attempts_per_approved_unique_endpoint=1,actual_attempts=0,input_pins=1320,preserved_published_files=1005),
        rejection_checks=results,current_effect=d['current_effect'],
        limitations=['Exact-template/mutation checks establish documentary action planning consistency,not independent semantic or competent authority review.',
            'No genuinely approved finite endpoint list/operator/faculty/channel/validity/decision or attempts/outcomes obtained,IPD06 pending/request-handoff unsent.',
            'Global publication scanner exit1/same37 historical findings;zero new configured patterns,not global/exhaustive security PASS.'],
        runtime_harness='N/A: own documentary JSON/Git/hash checks and mutations;no delivery mechanism or runtime product/component boundary.',
        rollback_files=sorted(FILES),over400_lines_declared=True,
        overage_reason='One IPD06 exact-action/attempt-limit candidate with source dependencies,outcome guidance,scope preservation,pins and documentary checks;no PR requested.')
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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published1000'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==1005
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1005']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,material_dependencies=3,outcome_guidance_rows=8,future_steps=5,rejections=len(CASES),input_pins=1320,preserved_published_files=1005,
        publication=publication_check(),request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
