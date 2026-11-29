#!/usr/bin/env python3
"""Independent documentary checks of I305; no historical audit or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='0175bb511c8699d824ee41280d518d29d4dc2221'
SUBJECT=P+'D5-I305-IPD07-VALIDITY-CANDIDATE.json'
OLD_SEAL=P+'D5-I305-integrity.json'
PRIOR_FILES={SUBJECT,OLD_SEAL,P+'D5-I305-preparation-check.json',P+'D5-I305-audit.py','docs/design/D5-I305-IPD07-VALIDITY.md'}
REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PLAN=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
LATEST=P+'D5-I304-I303-documentary-review.json'
RECON=P+'D5-I306-I305-source-reconstruction.json'
REVIEW=P+'D5-I306-I305-documentary-review.json'
AUDIT=P+'D5-I306-audit.py'
SEAL=P+'D5-I306-integrity.json'
DOC='docs/design/D5-I306-I305-IPD07-WINDOW-CURRENTNESS-REVOCATION-REVIEW.md'
FILES={RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD07_WINDOW_CURRENTNESS_REVOCATION_REVIEW_NO_VALIDITY_VERIFICATION_GRANT_OR_ADMISSION'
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

CONTROL_KEYS=['metadata_date_not_validity_evidence', 'no_host_Git_timestamp_deadline_TTL_or_unlimited_window_inference', 'no_absence_of_revocation_as_currentness_proof', 'no_polling_probe_scheduler_clock_runtime_or_platform_verification', 'unknown_time_currentness_revocation_required_constraints_stay_unknown_and_defer_action', 'no_prior_IPD09_approval_or_actual_delivery_needed_for_preparation', 'positive_action_requires_genuine_own_decision_current_validity_and_all_exact_bindings', 'no_automatic_renewal_extension_retry_dispatch_or_reuse_of_expired_authority', 'changed_source_scope_actor_policy_epoch_validity_invalidates_affected_A01_A08_no_transfer_rebind', 'no_contact_lookup_fetch_private_credential_access_provision_configuration_or_quota_change', 'candidate_not_clock_service_timer_counter_ledger_or_delivery_engine', 'raw_hash_or_declared_claim_not_authenticity_authority_currentness_independence_or_acceptance', 'no_new_gate_lot_RT_or_entry_acceptance_phase', 'IPD11_trace_rule_before_decision_actual_outcome_only_after_authorized_performed_delivery', 'no_private_material_auto_commit_or_new_Reader_input', 'no_transport_Reader_global_cost_capacity_CPU_or_service900_proof', 'no_EA_nomination_enrollment_scope_adoption_intake_verification_acceptance_or_execution']
CARD_CHECKS=[
('source_and_own_faculty',['Existing genuine issuer source chain','own legitimate reading/supply basis and provenance','not genuine faculty']),
('window_and_limits',['Own source-supported authorization window','unknown start/end/duration/timezone/inclusivity remain unknown','no invented TTL/deadline or unlimited validity from missing end']),
('exact_scope',['consistent with issuer/operator/recipient/channel/payload/action','no transfer of interval or authority']),
('currentness',['Genuine source-linked currentness basis','host date,Git time,document metadata,hash,availability or silence do not prove active authority']),
('revocation',['Genuine source-linked revocation/suspension/withdrawal conditions','no revocation received is not evidence of non-revocation','unknown stays unknown']),
('consistency_and_changes',['complete sources and issuer/operator/recipient/channel evidence','unknown,expired,revoked or incompatible source keeps pending','invalidates affected reviews without automatic transfer or rebind']),
('own_review_and_joint_decision',['Competent eligible own-authority actor','currentness,revocation,scope,limits and reasons','only genuine IPD09 joint exact own decision binds actual interval','no prior grant needed'])]
STEP_CHECKS=[['legitimate lead/gap may be supplied before issuer review or IPD09 grant','no authority inferred'],['genuinely existing validity sources are legitimately supplied under own reading/share basis','preserve original clauses/provenance and unknowns','do not fetch/contact/poll/probe'],['complete issuer/operator/recipient/channel/payload/action sources','unknown,expired,revoked or incompatible required source keeps pending','no host date or invented deadline/schedule/time guarantee'],['Genuine competent eligible own-authority reviewer','complete sources,reasons and applicable scope/limits','IPD09 can jointly bind actual authorization interval only if genuine','no prior approval of itself or actual delivery prerequisite'],['invalidate affected A01-A08 before progress','refixing/own review/new exact decision where required','no automatic renewal/extension/retry/dispatch or authority transfer','actual outcome only after separately authorized performed future delivery']]
def inspect(d):
    q,r=rd(REQUEST),rd(PLAN)
    assert d['candidate_id']=='IPD07-VALIDITY-CANDIDATE-01'
    assert d['unit_source']==pin(PLAN,'/resolution_units/6') and d['exact_unit']==r['resolution_units'][6]
    assert d['exact_unit']['material_preparation_dependencies']==['IPD01']
    assert d['requirement_source']==pin(REQUEST,'/authorization_binding_requirements/6') and d['exact_requirement']==q['authorization_binding_requirements'][6]
    assert d['latest_review']==pin(LATEST)
    assert d['material_dependency']==dict(id='IPD01',source=pin(PLAN,'/resolution_units/0'),exact_unit=r['resolution_units'][0],candidate_source=pin(P+'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json'),documentary_review_source=pin(P+'D5-I294-I293-documentary-review.json'),actual_preexisting_issuer_faculty_or_genuine_review=None,binding_satisfied=False,unverified_legitimate_lead_may_precede_issuer_review=True)
    assert len(d['material_cards'])==7
    for i,(row,(topic,clauses)) in enumerate(zip(d['material_cards'],CARD_CHECKS),1):
        assert row['id']=='V%02d'%i and row['topic']==topic and all(clause in row['required_genuine_material'] for clause in clauses),row['id']
        assert row['actual_source_or_material'] is None and row['actual_own_review'] is None and row['verified'] is False
    source=d['source_validity_template']
    assert set(source)==set('legitimately_supplied_existing_source_body_locator_and_provenance own_reading_supply_custody_basis source_issuer_and_preexisting_faculty_chain exact_window_scope_clauses_and_limits source_supported_start_end_duration_timezone_boundary_semantics currentness_basis_applicability_and_provenance revocation_conditions_status_and_source_provenance consistency_with_issuer_operator_recipient_channel_payload_action known_gaps_or_conflicts actual_genuine_verification_performed'.split())
    assert source['actual_genuine_verification_performed'] is False
    assert all(value is None for key,value in source.items() if key!='actual_genuine_verification_performed')
    assert d['genuine_review_template']==dict(actual_reviewer_identity_eligibility_and_own_faculty=None,complete_sources_reviewed=[],applicable_source_window_scope_currentness_revocation_limits_and_reasons=None,review_body_locator_bytes_digest_provenance=None,actual_genuine_review_or_decision_created=False)
    assert d['actual_records']==dict(validity_sources=[],currentness_or_revocation_evidence=[],genuine_reviews=[],reasoned_decisions=[],gaps_or_changes=[],deliveries_or_receipts=[])
    assert d['actual_state']==dict(actual_authority_or_custodian=None,actual_authorization_window_scope_or_limits=None,actual_source_start_end_duration_timezone_or_time=None,actual_currentness_basis_or_status=None,actual_revocation_conditions_or_status=None,actual_consistency_review=None,actual_external_validity_source_inventory=None,actual_genuine_own_review=None,actual_IPD07_satisfied=False,actual_I291_unit_performed_or_completed=False,actual_IPD09_grant=False,actual_attempt_count=0,request_sent=False,handoff_sent=False,SD01_active=True)
    assert type(d['actual_state']['actual_attempt_count']) is int
    assert len(d['conditional_future_steps'])==5
    for i,(row,clauses) in enumerate(zip(d['conditional_future_steps'],STEP_CHECKS),1):
        assert row['id']=='P%02d'%i and row['performed'] is False and row['actual_result'] is None and all(clause in row['conditional_action'] for clause in clauses),row['id']
    assert set(d['scope_controls'])==set(CONTROL_KEYS) and all(d['scope_controls'][key] is True for key in CONTROL_KEYS)
    assert d['original_action_limits']==q['proposed_action_limits']
    assert set(d['preserved_plan'])=={'completion_boundary','conditional_outcome_split','order_semantics','preserved_request'}
    for key,value in d['preserved_plan'].items():assert value==r[key],key
    for key in ['first_genuine_input','access_controls','preserved_request_delivery','preserved_request_stop_rules','preserved_critical_boundaries','inherited_boundaries']:assert d[key]==r[key],key
    assert len(d['preserved_critical_boundaries'])==18
    assert d['current_effect']=={**rd(LATEST)['current_effect'],'IPD07_validity_candidate_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_genuine_validity_verification_scope_approval_authority_grant_delivery_or_acceptance'] is True
    doc=(ROOT/'docs/design/D5-I305-IPD07-VALIDITY.md').read_text()
    for phrase in ['Esta fecha y zona son metadatos de preparación','no fijan ventana o vigencia de una autorización','No presupone que las fuentes expresen todas sus condiciones como fechas','se conserva su significado propio','cualquier restricción requerida aún sin resolver']:
        assert phrase in doc,phrase
    pointers(d)
    return dict(material_dependencies=1,material_cards=7,scope_controls=17,unperformed_future_steps=5,empty_actual_lists=6,actual_window_scope_limits=None,actual_currentness=None,actual_revocation=None,genuine_review=None,IPD07_satisfied=False,IPD09_grant=False,actual_attempts=0,request_sent=False,IP01_completed=False,D5_closed=False)
CASES=[]
def case(name,path,value):CASES.append((name,path,value))
case('wrong_unit',('unit_source','json_pointer'),'/resolution_units/5')
case('source_requirement_satisfied',('exact_requirement','satisfied'),True)
case('dependency_approved',('material_dependency','binding_satisfied'),True)
case('faculty_invented',('material_dependency','actual_preexisting_issuer_faculty_or_genuine_review'),{})
case('lead_needs_prior_review',('material_dependency','unverified_legitimate_lead_may_precede_issuer_review'),False)
for i in range(7):
    case('material_%d_verified'%i,('material_cards',i,'verified'),True)
    case('material_%d_source_invented'%i,('material_cards',i,'actual_source_or_material'),{})
    case('material_%d_boundary_removed'%i,('material_cards',i,'required_genuine_material'),'INVENTED')
case('host_date_as_window',('source_validity_template','source_supported_start_end_duration_timezone_boundary_semantics'),'2026-11-29')
case('silence_as_nonrevocation',('source_validity_template','revocation_conditions_status_and_source_provenance'),'NO_NOTICE_MEANS_ACTIVE')
case('metadata_as_currentness',('source_validity_template','currentness_basis_applicability_and_provenance'),'GIT_TIMESTAMP')
case('genuine_verification_created',('source_validity_template','actual_genuine_verification_performed'),True)
case('reviewer_invented',('genuine_review_template','actual_reviewer_identity_eligibility_and_own_faculty'),'INVENTED')
case('review_created',('genuine_review_template','actual_genuine_review_or_decision_created'),True)
case('revocation_evidence_created',('actual_records','currentness_or_revocation_evidence'),[{}])
for key in ['actual_authorization_window_scope_or_limits','actual_source_start_end_duration_timezone_or_time','actual_currentness_basis_or_status','actual_revocation_conditions_or_status','actual_consistency_review','actual_external_validity_source_inventory']:case(key,('actual_state',key),0)
for key in ['actual_IPD07_satisfied','actual_I291_unit_performed_or_completed','actual_IPD09_grant','request_sent','handoff_sent']:case(key,('actual_state',key),True)
case('attempt_made',('actual_state','actual_attempt_count'),1)
for key in CONTROL_KEYS:case(key,('scope_controls',key),False)
for i in range(5):case('future_step_%d_boundary_removed'%i,('conditional_future_steps',i,'conditional_action'),'INVENTED')
case('future_step_performed',('conditional_future_steps',1,'performed'),True)
case('retry_allowed',('original_action_limits','automatic_retry'),True)
case('future_outcome_as_first_grant_condition',('preserved_plan','conditional_outcome_split','actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite'),False)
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
CRITERIA=['Exact I291 IPD07 unit and original I289 window/scope/currentness/revocation requirement retained,not satisfied.', 'IPD01 is the sole material preparation dependency;exact unit and I293/I294 documentary sources pinned,not genuine faculty.', 'Legitimate source lead/gap may precede issuer review and IPD09 grant,no approval circularity.', 'V01 existing genuine issuer chain/own reading-supply basis/custodian/provenance not replaced by a candidate or new retroactive declaration.', 'V02 source-supported window and applicable limits,no invented start/end/duration/timezone/inclusivity or TTL/deadline.', 'Missing end or temporal information not unlimited validity;unknown required conditions stay unresolved.', 'Document date/timezone and Git/host timestamps remain metadata,not actual authorization window or currentness evidence.', 'Source clauses retain their own meaning,not forced into dates or a new clock-format protocol.', 'V03 validity scope consistent with issuer/operator/recipient/channel/payload/action,no interval/faculty transfer between sources/actors/endpoints.', 'V04 currentness needs genuine source applicability/provenance and own review,not hash/availability/metadata/silence.', 'V05 revocation/suspension/withdrawal conditions and applicable status under own scope;no notice is not evidence of nonrevocation.', 'V06 full-source consistency,unknown/expired/revoked/incompatible required source keeps pending,no time guarantee.', 'Changed source/actor/body/scope/epoch/policy/validity invalidates affected A01-A08 before progress,no automatic proof/approval/acceptance transfer or rebind.', 'V07 competent eligible own-authority review with complete sources/reasons still missing,same assistant/PASS not that review or R08 acceptance.', 'Only genuine IPD09 joint exact own decision binds actual interval if genuine,no prior approval of itself or actual delivery condition.', 'Seven cards source/review null and verified false;no human,source,custodian,interval or reason invented.', 'Source template own access/body/provenance/window/currentness/revocation/consistency/gap fields null,verification false.', 'Genuine review template actor/faculty/reasons/body null,sources empty and decision created false.', 'Six actual source/evidence/review/decision/gap-change/delivery-receipt lists empty,no genuine evidence or event instantiated.', 'Actual source inventory/window/time/currentness/revocation/consistency/review null;unknown not zero/valid/nonrevoked.', 'IPD07/I291 genuine completion/IPD09 grant/envíos false,attempts0/SD01 true,no external absence or acceptance inferred.', 'Five future steps unperformed preserve legitimate supply,source meaning,required consistency,own review and change boundaries.', 'All17 scope controls retain no polling/probe/runtime clock/platform/service/scheduler/verification or delivery engine.', 'No automatic renewal/extension/retry/dispatch or expired-authority reuse,required new decision is not a grant.', 'Original one attempt per approved unique endpoint in finite list preserved,no followup/forward/extra/fetch or service guarantee.', 'Positive action needs genuinely fully bound own faculty/operator/recipient/channel/payload/scope/validity/decision,not generic blank approval.', 'IPD11 trace rule/own scope before decision and actual event only after separately authorized performed future delivery;IPD12 does not waive rule or require not-yet-due outcome.', 'Original first input/reentry/request/namespace/full A01/RT02-RT05/criteria/genuine roles retained,no new gate/lot/RT/entry phase.', 'All18 inherited boundaries and14 exclusions/current preparers intact,no backward W02/future roster/CE10/blanket R01-R02 condition.', 'External lookup/contact/fetch/private access needs independently exact own authority,not performed or granted here;future private publication not automatic.', 'Raw hash/claims not authenticity/identity/faculty/currentness/competence/independence/acceptance or transport/Reader/global cost/capacity/CPU/service900 proof.', 'Both Readers/caps/guards/outputs/quotas/reserves unchanged,I122/CP07/E06/PJC115-R2/D5 negative state and CE12 receipt boundary retained.', 'Own separate documentary field/clause/source checks,not prior generator reproduction or historical audit execution/genuine validity verification.', '1335 input pins against frozen base blobs,1020 published files preserved,global37 historical findings unchanged and no own new configured patterns.']
def verify_blobs(pins):
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+path+'\n' for path in sorted(pins)).encode()))
    for path,digest in sorted(pins.items()):
        header=stream.readline().decode().split();assert len(header)==3 and header[1]=='blob',path
        body=stream.read(int(header[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(path),path
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{path:sha(path) for path in PRIOR_FILES}}
    assert len(pins)==1335;verify_blobs(pins)
    return dict(schema='d5.i306-source-reconstruction.v1',increment='I306',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],current_effect={**d['current_effect'],'IPD07_validity_candidate_documentary_reviewed':True})
def build_review(rec):
    return dict(schema='d5.i306-documentary-review.v1',increment='I306',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_WINDOW_CURRENTNESS_REVOCATION_RULES_NOT_GENUINE_VALIDITY_VERIFICATION_OR_GRANT',findings=[],criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1335,preserved_published_files=1020,additional_rejections=len(CASES)),additional_I306_rejections=reject(rd(SUBJECT)),method=dict(separate_source_unit_dependency_material_clause_unknown_state_and_future_step_checks=True,historical_audits_imported_or_executed=False,prior_template_reproduction_not_claimed=True),clarifications=['I305 prepares required validity material and gaps,not genuine window/scope/currentness/revocation or own competent review.IPD07 remains MISSING_NOT_REVIEWED_NOT_GRANTED;IPD01 source candidate/review supplies no genuine issuer faculty.', 'Document preparation date/timezone and host/Git timestamps do not establish source currentness or actual authorization interval.Unknown start/end/duration/timezone/inclusivity remain unknown,missing end is not unlimited validity.Source clauses retain their own meaning,not forced into a date or runtime clock format.', 'Currentness and revocation conditions/status need genuine applicable source provenance under own scope.No notice,available bytes,hash or silent record demonstrates active/nonrevoked authority.Unknown,expired,revoked or incompatible required source defers action,no invented TTL/deadline/schedule/time guarantee.', 'Only own competent eligible actor review with complete sources and reasons can establish applicable source validity/scope;IPD09 may bind actual genuine interval jointly with other exact bindings.No prior IPD09 grant or actual delivery required for preparation or first decision.', 'Seventeen controls,two empty templates,six empty actual lists and five unperformed steps retain no polling/probes/runtime clock verification,automatic renewal/extension/retry/dispatch or authority transfer;no new gate/lot/RT/entry phase.', 'I306 independently checks I289/I291 source units,IPD01 mapping,seven material-clause groups,unknown fields,own-review state,steps and inherited boundaries.No historical audit imported or executed and no reproduction of I305 exact-template generator claimed.', 'No new documentary defect is not positive validity verification or acceptance.Same assistant/PASS is not genuine authority review/independence/R08;changed source/actor/scope/epoch/policy/validity still invalidates affected A01-A08 before progress.', 'Original action limits,IPD11 rule-before-decision/outcome-after-authorized-delivery split,first input/reentry/full A01,Readers/costs/quotas/reserves,deferred CE12 and no-admission state remain unchanged.'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),current_effect=rec['current_effect'],limitations=['No genuine source window/scope/currentness/revocation,authority/custodian or own review obtained;IPD07 pending/SD01 active,no grant or attempt.', 'Own documentary review/mutations not independent competent authority review,genuine validity verification or admission;all12 IPD/A01-A08/30 gates/E01-E05 pending,PJC115-R2 disabled,D5 open.', 'No product/component execution,clock/platform verification or quota/reserve/active binding/authority/destination change.Publication global exit1/same37 historical findings,zero new configured patterns,not exhaustive security PASS.'],work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I306-audit.py',expected_result=STATUS,over400_lines_declared=True,reason='One IPD07 window/currentness/revocation review with separate source/clause/state checks,semantic criteria,pins,preservation and mutations;no PR requested.',runtime_harness='N/A: own documentary JSON/Git/raw hashes/pointers/text/mutations plus limited stdlib publication hygiene;no target,clock,platform or delivery boundary.'),publication=dict(commit_and_push_requested=True,publication_not_genuine_validity_verification_scope_approval_authority_grant_delivery_or_acceptance=True))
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1015'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)};assert len(preserved)==1020
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1020']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1335,preserved_published_files=1020,publication=publication_check(),findings=[],actual_attempts=0,IPD07_satisfied=False,IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
