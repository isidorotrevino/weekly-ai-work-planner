#!/usr/bin/env python3
"""I305 source-only validity candidate; no clock,platform or target verification."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='e0ba5cd4f97f504ec68a11c1106ff4d202baa73d'
PLAN=P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REVIEW=P+'D5-I304-I303-documentary-review.json'
PRIOR_SEAL=P+'D5-I304-integrity.json'
PRIOR_FILES={REVIEW,PRIOR_SEAL,P+'D5-I304-I303-source-reconstruction.json',P+'D5-I304-audit.py','docs/design/D5-I304-I303-IPD06-ACTION-ATTEMPT-LIMITS-REVIEW.md'}
CANDIDATE=P+'D5-I305-IPD07-VALIDITY-CANDIDATE.json'
CHECK=P+'D5-I305-preparation-check.json'
AUDIT=P+'D5-I305-audit.py'
SEAL=P+'D5-I305-integrity.json'
DOC='docs/design/D5-I305-IPD07-VALIDITY.md'
FILES={CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD07_VALIDITY_CANDIDATE_PREPARED_NO_CURRENTNESS_WINDOW_REVOCATION_OR_GRANT_VERIFIED_NOT_ADMITTED'
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)

MATERIALS=[('V01', 'source_and_own_faculty', 'Existing genuine issuer source chain,scope/validity authority and custodian with own legitimate reading/supply basis and provenance;IPD01 documentary candidate/review not genuine faculty.'), ('V02', 'window_and_limits', 'Own source-supported authorization window,applicable limits and interpretation of temporal clauses;unknown start/end/duration/timezone/inclusivity remain unknown,no invented TTL/deadline or unlimited validity from missing end.'), ('V03', 'exact_scope', 'Own source-supported scope consistent with issuer/operator/recipient/channel/payload/action;no transfer of interval or authority between distinct sources,actors or endpoints.'), ('V04', 'currentness', 'Genuine source-linked currentness basis,applicability and own review with provenance;host date,Git time,document metadata,hash,availability or silence do not prove active authority.'), ('V05', 'revocation', 'Genuine source-linked revocation/suspension/withdrawal conditions and applicable status evidence under own scope;no revocation received is not evidence of non-revocation;unknown stays unknown.'), ('V06', 'consistency_and_changes', 'Reconcile required validity/currentness/revocation clauses against complete sources and issuer/operator/recipient/channel evidence;unknown,expired,revoked or incompatible source keeps pending,changed source/scope invalidates affected reviews without automatic transfer or rebind.'), ('V07', 'own_review_and_joint_decision', 'Competent eligible own-authority actor reviews source validity,currentness,revocation,scope,limits and reasons;only genuine IPD09 joint exact own decision binds actual interval,no prior grant needed for preparation or first decision.')]
CONTROL_KEYS=['metadata_date_not_validity_evidence', 'no_host_Git_timestamp_deadline_TTL_or_unlimited_window_inference', 'no_absence_of_revocation_as_currentness_proof', 'no_polling_probe_scheduler_clock_runtime_or_platform_verification', 'unknown_time_currentness_revocation_required_constraints_stay_unknown_and_defer_action', 'no_prior_IPD09_approval_or_actual_delivery_needed_for_preparation', 'positive_action_requires_genuine_own_decision_current_validity_and_all_exact_bindings', 'no_automatic_renewal_extension_retry_dispatch_or_reuse_of_expired_authority', 'changed_source_scope_actor_policy_epoch_validity_invalidates_affected_A01_A08_no_transfer_rebind', 'no_contact_lookup_fetch_private_credential_access_provision_configuration_or_quota_change', 'candidate_not_clock_service_timer_counter_ledger_or_delivery_engine', 'raw_hash_or_declared_claim_not_authenticity_authority_currentness_independence_or_acceptance', 'no_new_gate_lot_RT_or_entry_acceptance_phase', 'IPD11_trace_rule_before_decision_actual_outcome_only_after_authorized_performed_delivery', 'no_private_material_auto_commit_or_new_Reader_input', 'no_transport_Reader_global_cost_capacity_CPU_or_service900_proof', 'no_EA_nomination_enrollment_scope_adoption_intake_verification_acceptance_or_execution']
STEPS=[('P01', 'Carry existing I289/I291 requirement and IPD01 source requirements as candidate scope;legitimate lead/gap may be supplied before issuer review or IPD09 grant,no authority inferred.'), ('P02', 'If genuinely existing validity sources are legitimately supplied under own reading/share basis,preserve original clauses/provenance and unknowns for window/scope/currentness/revocation;do not fetch/contact/poll/probe to obtain them.'), ('P03', 'Relate genuinely supported temporal/currentness/revocation limits to complete issuer/operator/recipient/channel/payload/action sources;unknown,expired,revoked or incompatible required source keeps pending,no host date or invented deadline/schedule/time guarantee.'), ('P04', 'Genuine competent eligible own-authority reviewer supplies complete sources,reasons and applicable scope/limits;IPD09 can jointly bind actual authorization interval only if genuine,no prior approval of itself or actual delivery prerequisite.'), ('P05', 'Preserve gaps and changes,invalidate affected A01-A08 before progress and require refixing/own review/new exact decision where required;no automatic renewal/extension/retry/dispatch or authority transfer,actual outcome only after separately authorized performed future delivery.')]
def build_candidate():
    q,r,review=rd(AUTH_REQUEST),rd(RESOLUTION_PLAN),rd(REVIEW)
    return dict(schema='d5.i305-ipd07-validity-candidate.v1',increment='I305',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,candidate_id='IPD07-VALIDITY-CANDIDATE-01',status=STATUS,
        unit_source=pin(RESOLUTION_PLAN,'/resolution_units/6'),exact_unit=copy.deepcopy(r['resolution_units'][6]),requirement_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/6'),exact_requirement=copy.deepcopy(q['authorization_binding_requirements'][6]),latest_review=pin(REVIEW),
        input_pins={**rd(P+'D5-I304-I303-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},
        material_dependency=dict(id='IPD01',source=pin(RESOLUTION_PLAN,'/resolution_units/0'),exact_unit=copy.deepcopy(r['resolution_units'][0]),candidate_source=pin(P+'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json'),documentary_review_source=pin(P+'D5-I294-I293-documentary-review.json'),actual_preexisting_issuer_faculty_or_genuine_review=None,binding_satisfied=False,unverified_legitimate_lead_may_precede_issuer_review=True),
        material_cards=[dict(id=key,topic=topic,required_genuine_material=text,actual_source_or_material=None,actual_own_review=None,verified=False) for key,topic,text in MATERIALS],
        source_validity_template=dict(legitimately_supplied_existing_source_body_locator_and_provenance=None,own_reading_supply_custody_basis=None,source_issuer_and_preexisting_faculty_chain=None,exact_window_scope_clauses_and_limits=None,source_supported_start_end_duration_timezone_boundary_semantics=None,currentness_basis_applicability_and_provenance=None,revocation_conditions_status_and_source_provenance=None,consistency_with_issuer_operator_recipient_channel_payload_action=None,known_gaps_or_conflicts=None,actual_genuine_verification_performed=False),
        genuine_review_template=dict(actual_reviewer_identity_eligibility_and_own_faculty=None,complete_sources_reviewed=[],applicable_source_window_scope_currentness_revocation_limits_and_reasons=None,review_body_locator_bytes_digest_provenance=None,actual_genuine_review_or_decision_created=False),
        actual_records=dict(validity_sources=[],currentness_or_revocation_evidence=[],genuine_reviews=[],reasoned_decisions=[],gaps_or_changes=[],deliveries_or_receipts=[]),
        actual_state=dict(actual_authority_or_custodian=None,actual_authorization_window_scope_or_limits=None,actual_source_start_end_duration_timezone_or_time=None,actual_currentness_basis_or_status=None,actual_revocation_conditions_or_status=None,actual_consistency_review=None,actual_external_validity_source_inventory=None,actual_genuine_own_review=None,actual_IPD07_satisfied=False,actual_I291_unit_performed_or_completed=False,actual_IPD09_grant=False,actual_attempt_count=0,request_sent=False,handoff_sent=False,SD01_active=True),
        conditional_future_steps=[dict(id=key,conditional_action=text,performed=False,actual_result=None) for key,text in STEPS],scope_controls={key:True for key in CONTROL_KEYS},
        original_action_limits=copy.deepcopy(q['proposed_action_limits']),
        preserved_plan={key:copy.deepcopy(r[key]) for key in ['completion_boundary','conditional_outcome_split','order_semantics','preserved_request']},
        first_genuine_input=copy.deepcopy(r['first_genuine_input']),access_controls=copy.deepcopy(r['access_controls']),preserved_request_delivery=copy.deepcopy(r['preserved_request_delivery']),preserved_request_stop_rules=copy.deepcopy(r['preserved_request_stop_rules']),preserved_critical_boundaries=copy.deepcopy(r['preserved_critical_boundaries']),inherited_boundaries=copy.deepcopy(r['inherited_boundaries']),
        current_effect={**review['current_effect'],'IPD07_validity_candidate_documentary_prepared':True},producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),publication=dict(commit_and_push_requested=True,publication_not_genuine_validity_verification_scope_approval_authority_grant_delivery_or_acceptance=True))
def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary validity contract'
    assert d['exact_unit']['id']=='IPD07' and d['exact_unit']['material_preparation_dependencies']==['IPD01']
    assert len(d['input_pins'])==1330 and len(d['material_cards'])==7 and len(d['scope_controls'])==17
    assert all(row['actual_source_or_material'] is None and row['actual_own_review'] is None and row['verified'] is False for row in d['material_cards'])
    assert all(v==[] for v in d['actual_records'].values()) and len(d['preserved_critical_boundaries'])==18
    assert d['actual_state']['actual_attempt_count']==0 and d['actual_state']['actual_currentness_basis_or_status'] is None
CASES=[]
def case(name,path,value):CASES.append((name,path,value))
case('wrong_unit',('unit_source','json_pointer'),'/resolution_units/5')
case('source_requirement_satisfied',('exact_requirement','satisfied'),True)
case('dependency_approved',('material_dependency','binding_satisfied'),True)
case('issuer_faculty_invented',('material_dependency','actual_preexisting_issuer_faculty_or_genuine_review'),{})
case('lead_needs_prior_review',('material_dependency','unverified_legitimate_lead_may_precede_issuer_review'),False)
for i in range(7):case('material_%d_verified'%i,('material_cards',i,'verified'),True)
case('host_date_as_window',('source_validity_template','source_supported_start_end_duration_timezone_boundary_semantics'),'2026-11-29')
case('new_declaration_as_source',('source_validity_template','source_issuer_and_preexisting_faculty_chain'),'INVENTED')
case('verification_performed',('source_validity_template','actual_genuine_verification_performed'),True)
case('genuine_reviewer_invented',('genuine_review_template','actual_reviewer_identity_eligibility_and_own_faculty'),'INVENTED')
case('currentness_evidence_created',('actual_records','currentness_or_revocation_evidence'),[{}])
for key in ['actual_authorization_window_scope_or_limits','actual_currentness_basis_or_status','actual_revocation_conditions_or_status','actual_external_validity_source_inventory']:case(key,('actual_state',key),0)
for key in ['actual_IPD07_satisfied','actual_I291_unit_performed_or_completed','actual_IPD09_grant','request_sent','handoff_sent']:case(key,('actual_state',key),True)
case('attempt_count_advanced',('actual_state','actual_attempt_count'),1)
for key in CONTROL_KEYS:case(key,('scope_controls',key),False)
case('future_step_performed',('conditional_future_steps',1,'performed'),True)
case('own_review_rule_removed',('conditional_future_steps',3,'conditional_action'),'INVENTED')
case('retry_original_allowed',('original_action_limits','automatic_retry'),True)
case('future_event_required_for_first_grant',('preserved_plan','conditional_outcome_split','actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite'),False)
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
    return dict(schema='d5.i305-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),checks=[
        'Exact I291 IPD07/I289 validity requirement,IPD01 material dependency and latest I304 review preserved;documentary candidates not genuine faculty or approval.',
        'Seven material cards preserve source/provenance/own access,window limits,exact scope,currentness,revocation,consistency/change and genuine own review/IPD09 boundary.',
        'Source/review templates null and actual lists empty,all material unverified and future steps unperformed;unknown not zero/unlimited/valid.',
        'No host/Git/document date/hash/silence as currentness,no invented TTL/deadline/window/timezone/schedule or time guarantee.',
        'No polling/probe/clock/platform/service/runtime verification,automatic renewal/extension/retry/dispatch or reuse of expired authority.',
        'Preparation has no prior IPD09 grant requirement;genuine joint decision binds actual authorization interval only if genuine,positive action fully bound under own scope.',
        'Unknown/expired/revoked/incompatible required source keeps pending,changed actor/source/scope/epoch/policy/validity invalidates affected A01-A08 before progress,no transfer or rebind.',
        'Original IPD11 rule/event split,first genuine input,reentry/full A01/namespace/exclusions/deferred CE12/negative state and original action limits preserved.',
        '1330 inputs base-pinned and1015 historical files preserved;own template/mutation consistency not independent semantic authority review or genuine validity verification.'],counts=dict(material_dependencies=1,material_cards=7,scope_controls=17,future_steps=5,actual_attempts=0,input_pins=1330,preserved_published_files=1015),rejection_checks=results,current_effect=d['current_effect'],limitations=[
        'No genuine source window/scope/currentness/revocation,authority/custodian or own review obtained,IPD07 pending/SD01 active/no IPD09 grant or delivery.',
        'Same assistant exact-template check and mutations are documentary preparation controls,not competent independent review,acceptance or admission.',
        'Global publication exit1/same37 historical findings,zero new configured patterns;not exhaustive/global security PASS.'],runtime_harness='N/A: own documentary JSON/Git/hash checks and mutations,limited stdlib publication hygiene;no product/component or clock/platform boundary.',rollback_files=sorted(FILES),over400_lines_declared=True,overage_reason='One IPD07 validity material/source scope/currentness/revocation candidate with inherited boundaries,pins,preservation and checks;no PR requested.')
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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published1010'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==1015
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1015']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,material_dependencies=1,material_cards=7,scope_controls=17,future_steps=5,rejections=len(CASES),input_pins=1330,preserved_published_files=1015,publication=publication_check(),IPD07_satisfied=False,IPD09_grant=False,actual_attempts=0,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
