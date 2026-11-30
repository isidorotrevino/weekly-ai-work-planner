#!/usr/bin/env python3
"""I313 source-only outcome-trace rule candidate; no actual outcome annotation or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='a77b8dafb22f06575ffe3967fcfb70b9c2bb21f8'
PLAN=P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REVIEW=P+'D5-I312-I311-documentary-review.json'
PRIOR_SEAL=P+'D5-I312-integrity.json'
PRIOR_FILES={REVIEW,PRIOR_SEAL,P+'D5-I312-I311-source-reconstruction.json',P+'D5-I312-audit.py','docs/design/D5-I312-I311-IPD10-CHANGE-CONTROL-INVALIDATION-REVIEW.md'}
CANDIDATE=P+'D5-I313-IPD11-OUTCOME-TRACE-CANDIDATE.json'
CHECK=P+'D5-I313-preparation-check.json'
AUDIT=P+'D5-I313-audit.py'
SEAL=P+'D5-I313-integrity.json'
DOC='docs/design/D5-I313-IPD11-OUTCOME-TRACE.md'
FILES={CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD11_OUTCOME_TRACE_RULE_CANDIDATE_PREPARED_NO_ACTUAL_DELIVERY_OUTCOME_OR_RECEIPT_NOT_ADMITTED'
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)




TRACE_CARDS=[('R01', 'own_authority_custody', 'Own exact documentary outcome annotation faculty,legitimate custodian/operator,source provenance and custody/content/access scope required;no actor/storage/backend/ledger/intrinsic custody created or independent faculty inferred from transport.'), ('R02', 'same_exact_scope', 'Relate original exact message/eight files,actor/operator/recipient/unique endpoint/channel/custodian/action/validity and genuine decision/separate dispatch scope;only actual later authorized and performed delivery can support actual outcome,no earlier approval or future event needed to prepare rule.'), ('R03', 'factual_sources_provenance', 'Only genuinely supplied actual delivery/outcome source bodies or references with own access/custody basis,locators/bytes/digests/claims/provenance and source-supported time/ID if available;unknown stays unknown,no fabricated event/receipt/host timestamp or automatic provider lookup.'), ('R04', 'uncertainty_limits', 'Preserve uncertain/partial/failed/expired or conflicting facts as such under own scope;no presumed success/non-delivery,free replay/retry,count reset or automatic followup/forward/fetch. New exact own decision required before further action,not granted by this rule.'), ('R05', 'fact_not_authority_acceptance', 'Ack/transport/factual annotation/raw integrity not authority,authenticity,operational receipt,intake,verified context or acceptance. Declared/raw/canonical/signature claims and genuine source faculty/review remain separate,no atomicity/durability/transport/ledger guarantee.'), ('R06', 'predecision_review_split', 'Own competent review of trace/uncertainty scope and faculty required before positive IPD09 decision;actual outcome/receipt/time only after separately genuinely authorized and performed delivery,not prerequisite for first grant/material dependency/entry-prelaunch;IPD12 does not waive trace rule or demand not-yet-due event.')]
OUTCOMES=[('KNOWN_COMPLETED_FUTURE_AUTHORIZED_DELIVERY', 'Only actual supported fact under own authority after separately authorized performed delivery;ack not authority/authenticity/operational receipt/context verification/acceptance,no automatic next action.'), ('UNCERTAIN', 'Preserve uncertainty and unknowns,no presumed success or non-delivery/count reset;new exact own decision before further action,not free retry/replay or authority from uncertainty.'), ('PARTIAL', 'Preserve actual partial fact/unknowns,no automatic fragment completion,resend remaining files or substitute endpoint;new exact own decision/affected scope refixing before further action.'), ('FAILED', 'Preserve actual failure/unknowns without presumed unused entitlement,new exact own decision before further attempt;no free retry/replay/followup/fetch.'), ('EXPIRED', 'No reuse/extension/retry of expired authority;genuine current validity and new exact own decision before further action,source time not invented from host date.'), ('CHANGED_OR_CONFLICTING_EVIDENCE_SCOPE', 'Preserve originals,conflicts and gaps with provenance,no overwriting/supersession/approval transfer/dedup by assumption or active rebind;invalidate affected A01-A08 before progress,own review/new exact decision before changed action.')]
CONTROL_KEYS=['exact_I289_IPD11_requirement_and_I291_predecision_postdelivery_split_preserved', 'no_prior_IPD09_grant_actual_delivery_outcome_receipt_or_time_needed_to_prepare_rule', 'own_trace_uncertainty_rule_authority_scope_still_required_before_positive_decision', 'actual_outcome_only_after_separately_genuinely_authorized_and_performed_future_delivery', 'IPD12_does_not_require_not_yet_due_outcome_or_waive_required_trace_rule', 'no_fake_outcome_delivery_ID_timestamp_receipt_context_return_or_claim_of_material_received', 'ack_transport_not_authority_authenticity_operational_receipt_intake_context_verification_or_acceptance', 'no_free_replay_retry_count_reset_presumed_success_nondelivery_followup_forward_or_response_fetch', 'uncertain_partial_failed_expired_requires_new_exact_own_decision_before_further_action_not_granted', 'no_delivery_engine_provider_service_clock_probe_backend_ledger_intrinsic_custody_or_guarantee', 'only_own_authority_legitimately_supplied_sources_original_claims_and_provenance_no_automatic_lookup', 'no_automatic_dispatch_after_material_review_decision_or_annotation_separate_authorized_action_needed', 'no_new_gate_lot_RT_entry_acceptance_phase_or_future_event_prelaunch_condition', 'changed_actor_source_body_scope_epoch_policy_validity_invalidates_affected_A01_A08_no_transfer_rebind', 'legitimate_supplied_context_lead_gap_before_DB01_IPD_grant_external_route_independent_exact_own_authority', 'private_future_outcomes_responses_own_custody_content_publication_faculty_no_auto_commit_Reader_input', 'no_contact_fetch_private_credentials_provision_configuration_probes_product_or_quota_reserve_changes', 'own_documentary_hash_or_check_not_genuine_source_review_actor_independence_or_R08_acceptance', 'no_Reader_global_cost_capacity_CPU_service900_proof_or_free_inputs_work', 'no_EA_nomination_enrollment_scope_adoption_intake_verification_acceptance_full_A01_or_RQ02_from_trace']
STEPS=[('P01', 'Carry exact I289/I291 conditional outcome-trace requirement,denials and predecision/postdelivery split as candidate rule;no actual delivery ID,timestamp,outcome,receipt or context return and no prior IPD09 grant required to prepare.'), ('P02', 'Prepare own source/provenance/custody/access and uncertainty limits for competent trace-scope review before positive IPD09 decision;legitimate lead/gap may precede DB01/IPD approval,no source/custodian invented or external lookup/contact/fetch to obtain it.'), ('P03', 'Genuine competent own-authority review must establish trace rule/faculty/scope and IPD09 can jointly bind exact required material;actual future outcome is not first-grant or preparation/prelaunch prerequisite,missing own rule/authority still keeps pending.'), ('P04', 'Only after a separately genuinely authorized and actually performed future delivery,actual supported outcome could be annotated under own authority with original source/provenance/custody/unknowns;this plan performs none,no event/ID/time/receipt invented or service/clock/ledger guarantee.'), ('P05', 'Preserve actual uncertainty/partial/failure/expiry/conflicts and changed affected A01-A08 invalidation before progress;new exact own decision before further action,no free replay/retry/count reset/automatic dispatch/followup/forward/fetch or response publication,ack not authority/authenticity/intake/verified context/acceptance.')]
def build_candidate():
    q,r,review=rd(AUTH_REQUEST),rd(RESOLUTION_PLAN),rd(REVIEW)
    return dict(schema='d5.i313-ipd11-outcome-trace-candidate.v1',increment='I313',date='2026-11-30',timezone='Europe/Madrid',base_commit=BASE,candidate_id='IPD11-OUTCOME-TRACE-CANDIDATE-01',status=STATUS,
        unit_source=pin(RESOLUTION_PLAN,'/resolution_units/10'),exact_unit=copy.deepcopy(r['resolution_units'][10]),requirement_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/10'),exact_requirement=copy.deepcopy(q['authorization_binding_requirements'][10]),latest_review=pin(REVIEW),
        input_pins={**rd(P+'D5-I312-I311-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},material_preparation_dependencies=[],
        predecision_trace_rule_cards=[dict(id=key,topic=topic,proposed_rule=text,actual_own_authority_or_review=None,genuinely_bound_or_approved=False) for key,topic,text in TRACE_CARDS],
        exact_phase_split=copy.deepcopy(r['conditional_outcome_split']),
        original_boundary_sources=dict(exact_message=pin(AUTH_REQUEST,'/exact_proposed_message'),exact_eight_whole_files=pin(AUTH_REQUEST,'/exact_proposed_attachments'),action_limits=copy.deepcopy(q['proposed_action_limits']),future_decision=copy.deepcopy(q['future_decision']),binding_namespace=copy.deepcopy(q['binding_namespace']),IPD09_candidate=pin(P+'D5-I309-IPD09-EXACT-JOINT-DECISION-CANDIDATE.json'),IPD09_documentary_review=pin(P+'D5-I310-I309-documentary-review.json'),IPD10_candidate=pin(P+'D5-I311-IPD10-CHANGE-CONTROL-CANDIDATE.json'),IPD10_documentary_review=pin(REVIEW)),
        own_trace_review_template=dict(actual_custodian_operator_reviewer_identity_eligibility_and_own_faculty=None,complete_sources_reviewed=[],actual_annotation_scope_provenance_custody_access_uncertainty_limits_and_reasons=None,actual_review_body_locator_bytes_digest_provenance=None,actual_genuine_review_or_decision_created=False),
        deferred_actual_outcome_template=dict(actual_genuine_decision_and_separate_authorized_dispatch_source=None,actual_performed_delivery_source_and_exact_scope=None,actual_operator_recipient_unique_endpoint_channel_custodian_and_own_annotation_faculty=None,actual_source_body_locator_bytes_digest_claims_and_provenance=None,actual_source_supported_delivery_ID_or_time=None,actual_outcome_and_uncertainty_or_conflicting_facts=None,actual_ack_or_receipt_source_if_genuinely_available=None,actual_custody_access_and_publication_scope=None,actual_genuine_delivery_performed=False,actual_outcome_annotation_performed=False),
        conditional_outcome_guidance=[dict(id='O%02d'%(i+1),condition=key,conditional_rule=text,actual_event=None,actual_decision=None,actual_record_created=False,further_action_or_retry_granted=False) for i,(key,text) in enumerate(OUTCOMES)],
        actual_records=dict(genuine_trace_authority_sources=[],competent_own_trace_reviews=[],genuine_delivery_authorizations=[],performed_deliveries=[],actual_outcomes_receipts_or_context_returns=[],uncertainty_gaps_changes_or_fresh_decisions=[]),
        actual_state=dict(original_trace_rule_locally_available=True,actual_custodian_operator_or_own_faculty=None,actual_competent_trace_scope_review=None,actual_delivery_or_outcome_source=None,actual_delivery_ID_or_time=None,actual_outcome_or_receipt=None,actual_external_genuine_event_inventory=None,actual_IPD11_satisfied=False,actual_I291_unit_performed_or_completed=False,actual_IPD09_grant=False,actual_delivery_performed=False,actual_outcome_annotation_performed=False,actual_attempt_count=0,request_sent=False,handoff_sent=False,SD01_active=True),
        conditional_future_steps=[dict(id=key,conditional_action=text,performed=False,actual_result=None) for key,text in STEPS],scope_controls={key:True for key in CONTROL_KEYS},
        preserved_plan={key:copy.deepcopy(r[key]) for key in ['completion_boundary','conditional_outcome_split','order_semantics','preserved_request']},
        first_genuine_input=copy.deepcopy(r['first_genuine_input']),access_controls=copy.deepcopy(r['access_controls']),preserved_request_delivery=copy.deepcopy(r['preserved_request_delivery']),preserved_request_stop_rules=copy.deepcopy(r['preserved_request_stop_rules']),preserved_critical_boundaries=copy.deepcopy(r['preserved_critical_boundaries']),inherited_boundaries=copy.deepcopy(r['inherited_boundaries']),
        current_effect={**review['current_effect'],'IPD11_outcome_trace_rule_candidate_documentary_prepared':True},producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),publication=dict(commit_and_push_requested=True,publication_not_genuine_trace_review_authority_grant_delivery_annotation_receipt_or_acceptance=True))
def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary outcome-trace contract'
    assert d['exact_unit']['id']=='IPD11' and d['exact_unit']['material_preparation_dependencies']==[] and d['material_preparation_dependencies']==[]
    assert len(d['input_pins'])==1370 and len(d['predecision_trace_rule_cards'])==6 and len(d['conditional_outcome_guidance'])==6 and len(d['scope_controls'])==20
    assert d['exact_phase_split']==rd(RESOLUTION_PLAN)['conditional_outcome_split']
    assert all(row['actual_event'] is None and row['actual_record_created'] is False and row['further_action_or_retry_granted'] is False for row in d['conditional_outcome_guidance'])
    assert all(v==[] for v in d['actual_records'].values()) and len(d['preserved_critical_boundaries'])==18
    assert d['actual_state']['actual_outcome_annotation_performed'] is False and d['actual_state']['actual_outcome_or_receipt'] is None
CASES=[]
def case(name,path,value):CASES.append((name,path,value))
case('wrong_unit',('unit_source','json_pointer'),'/resolution_units/9')
case('source_requirement_satisfied',('exact_requirement','satisfied'),True)
case('prior_grant_dependency',('material_preparation_dependencies',),['IPD09'])
for i in range(6):
    case('trace_rule_%d_removed'%i,('predecision_trace_rule_cards',i,'proposed_rule'),'INVENTED')
    case('trace_rule_%d_approved'%i,('predecision_trace_rule_cards',i,'genuinely_bound_or_approved'),True)
case('future_outcome_required_before_first_grant',('exact_phase_split','actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite'),False)
case('trace_authority_waived',('exact_phase_split','missing_required_trace_rule_or_own_scope_still_blocks_positive_decision'),False)
case('actual_outcome_in_split',('exact_phase_split','actual_delivery_outcome'),{})
case('custodian_invented',('own_trace_review_template','actual_custodian_operator_reviewer_identity_eligibility_and_own_faculty'),'INVENTED')
case('genuine_review_created',('own_trace_review_template','actual_genuine_review_or_decision_created'),True)
case('host_time_as_event',('deferred_actual_outcome_template','actual_source_supported_delivery_ID_or_time'),'2026-11-30')
case('outcome_invented',('deferred_actual_outcome_template','actual_outcome_and_uncertainty_or_conflicting_facts'),'SUCCESS')
case('annotation_performed',('deferred_actual_outcome_template','actual_outcome_annotation_performed'),True)
for i in range(6):
    case('guidance_%d_event_invented'%i,('conditional_outcome_guidance',i,'actual_event'),{})
    case('guidance_%d_retry_granted'%i,('conditional_outcome_guidance',i,'further_action_or_retry_granted'),True)
case('outcome_record_created',('actual_records','actual_outcomes_receipts_or_context_returns'),[{}])
for key in ['actual_IPD11_satisfied','actual_I291_unit_performed_or_completed','actual_IPD09_grant','actual_delivery_performed','actual_outcome_annotation_performed','request_sent','handoff_sent']:case(key,('actual_state',key),True)
case('external_inventory_zero',('actual_state','actual_external_genuine_event_inventory'),0)
case('attempt_made',('actual_state','actual_attempt_count'),1)
for key in CONTROL_KEYS:case(key,('scope_controls',key),False)
case('future_step_performed',('conditional_future_steps',3,'performed'),True)
case('phase_rule_removed',('conditional_future_steps',2,'conditional_action'),'INVENTED')
case('retry_original_allowed',('original_boundary_sources','action_limits','automatic_retry'),True)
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
    return dict(schema='d5.i313-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),checks=[
        'Exact I291 IPD11/I289 conditional outcome requirement/latest I312 review retained,zero material dependencies or prior-grant/event prerequisites invented.',
        'Predecision own trace/uncertainty rule/faculty/scope still required for positive decision;actual outcome/receipt/time only after separately authorized and performed future delivery,IPD12 no not-yet-due outcome prerequisite.',
        'Six source/provenance/custody/factual-scope/uncertainty/ack-not-authority/review-split cards unapproved,no actual competent own review or custodian invented.',
        'Own review and deferred actual-outcome templates empty,no IDs/timestamps/provider facts/receipts/context returns,actual annotation false.',
        'Six conditional outcome guidance rows event/decision null,record/further-action grant false;uncertain/partial/failed/expired/conflicting facts not free replay/retry/count reset or presumed success/non-delivery.',
        'Original communication/action/decision/namespace plus IPD09/IPD10 candidate-review sources fixed,not retroactively replaced/approved by trace rule.',
        'Six actual source/review/authorization/delivery/outcome/gap-change-decision lists empty,five future steps unperformed,SD01/no-grant/no-send/no admission intact.',
        'Ack/transport/raw integrity not authority/authenticity/operational receipt/intake/verified context/acceptance,no atomicity/durability/ledger/custody/transport guarantee or backend created.',
        'No automatic dispatch after material/review/decision/annotation,new gate/lot/RT/entry phase,private auto-publication,external lookup/contact/fetch,execution/configuration/probes/quotas.',
        '1370 input pins base-verified and1055 published files preserved;exact-template/mutations documentary consistency not independent semantic authority or genuine outcome review.'],counts=dict(material_dependencies=0,predecision_trace_cards=6,conditional_outcome_guidance=6,scope_controls=20,future_steps=5,empty_actual_lists=6,actual_attempts=0,input_pins=1370,preserved_published_files=1055),rejection_checks=results,current_effect=d['current_effect'],limitations=[
        'Only predecision trace/uncertainty rule prepared,not own competent review/faculty or actual delivery/outcome annotation;all event/ID/time/receipt fields null,IPD11 pending,SD01 active,no grant/dispatch.',
        'Same-assistant exact-template/mutation preparation checks not genuine independent competent review or acceptance;no event fabricated or future event required for first decision/prelaunch.',
        'Global publication exit1/same37 historical findings,zero new configured patterns;not exhaustive/global security PASS.'],runtime_harness='N/A: own documentary JSON/Git/hash checks and mutations plus limited stdlib publication hygiene;no product/component,trace backend or delivery boundary.',rollback_files=sorted(FILES),over400_lines_declared=True,overage_reason='One IPD11 predecision-rule/deferred-outcome candidate with six trace cards,six conditional guidance rows,phase split,pins,preservation and checks;no PR requested.')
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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published1050'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==1055
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1055']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,material_dependencies=0,predecision_trace_cards=6,conditional_outcome_guidance=6,scope_controls=20,future_steps=5,rejections=len(CASES),input_pins=1370,preserved_published_files=1055,publication=publication_check(),IPD11_satisfied=False,IPD09_grant=False,actual_attempts=0,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
