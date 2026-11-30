#!/usr/bin/env python3
"""I311 source-only change-control candidate; no actual scope change or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='bb028485251d794ab588ae3adc1836113979ab1a'
PLAN=P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REVIEW=P+'D5-I310-I309-documentary-review.json'
PRIOR_SEAL=P+'D5-I310-integrity.json'
PRIOR_FILES={REVIEW,PRIOR_SEAL,P+'D5-I310-I309-source-reconstruction.json',P+'D5-I310-audit.py','docs/design/D5-I310-I309-IPD09-JOINT-DECISION-DISPATCH-REVIEW.md'}
CANDIDATE=P+'D5-I311-IPD10-CHANGE-CONTROL-CANDIDATE.json'
CHECK=P+'D5-I311-preparation-check.json'
AUDIT=P+'D5-I311-audit.py'
SEAL=P+'D5-I311-integrity.json'
DOC='docs/design/D5-I311-IPD10-CHANGE-CONTROL.md'
FILES={CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD10_CHANGE_CONTROL_CANDIDATE_PREPARED_NO_ACTUAL_CHANGE_REVIEW_DECISION_OR_REBIND_NOT_ADMITTED'
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)



TRIGGERS=[('T01', 'note'), ('T02', 'file'), ('T03', 'digest'), ('T04', 'recipient'), ('T05', 'channel'), ('T06', 'endpoint'), ('T07', 'custodian'), ('T08', 'operator'), ('T09', 'issuer'), ('T10', 'scope'), ('T11', 'validity')]
CONTROL_KEYS=['exact_I289_IPD10_requirement_and_originals_preserved_no_actual_change_invented', 'no_prior_IPD09_approval_or_actual_delivery_needed_to_prepare_change_rule', 'change_requires_traceable_before_after_sources_claims_and_own_provenance', 'changed_scope_cannot_reuse_prior_approval_affected_review_invalidated_before_progress', 'fresh_own_competent_review_and_new_exact_own_decision_before_action', 'unknown_impact_required_trace_authority_or_dependency_keeps_affected_scope_pending_stop_action', 'no_overwrite_automatic_supersession_proof_approval_acceptance_transfer_or_active_rebind', 'original_claims_declared_raw_canonical_signature_authenticity_faculty_review_separate', 'affected_A01_A08_assessed_under_own_scope_not_assumed_all_accepted_or_unaffected', 'source_body_actor_epoch_policy_scope_validity_changes_preserve_inherited_invalidation', 'IPD09_joint_decision_not_prior_satisfied_flags_no_generic_approval_of_unknowns', 'no_automatic_dispatch_retry_followup_forward_extra_fetch_or_publication_of_responses', 'IPD11_rule_before_decision_actual_outcome_only_after_authorized_performed_delivery', 'legitimate_supplied_lead_gap_before_DB01_IPD_grant_external_route_independent_exact_own_authority', 'no_contact_fetch_private_credentials_provision_configuration_probes_product_or_quota_reserve_changes', 'no_new_gate_lot_RT_or_entry_acceptance_phase_or_required_future_event', 'future_private_material_own_custody_content_publication_authority_no_auto_commit_Reader_input', 'own_documentary_check_not_genuine_authority_review_actor_independence_or_R08_acceptance', 'no_Reader_global_cost_capacity_CPU_service900_proof_or_free_inputs_work']
STEPS=[('P01', 'Carry exact I289/I291 IPD10 source/payload/action/actor/channel/validity boundary and original claims as candidate change rule;no actual change or approval invented,no prior IPD09 grant needed to define rule.'), ('P02', 'If changed material is legitimately supplied under own access/provenance basis,preserve original and proposed before/after bodies/locators/bytes/digests/claims/reasons separately. Map all eleven original triggers plus source/body/actor/epoch/policy changes without overwrite,normalization or retrospective approval.'), ('P03', 'Own competent actor/custodian assesses traceable affected A01-A08 reviews/dependencies/scope,currentness and unknowns. Changes invalidate affected reviews before progress;unknown impact,missing trace/authority or unresolved dependency keeps affected scope pending and stops action,not assumed unaffected.'), ('P04', 'Refix changed candidate scope and obtain fresh own competent review/new exact own decision before action;changed scope cannot reuse prior approval or automatically supersede/transfer proof/approval/acceptance or active rebind. IPD09 may jointly bind exact material,no prior satisfaction of itself or actual future outcome prerequisite.'), ('P05', 'Preserve originals,changes,gaps and genuine reasons/decisions without automatic dispatch/retry/followup/forward/fetch/response publication. Separate explicit genuinely authorized action still required before dispatch;only actual outcome after separately authorized performed future delivery,no free retry or guarantee.')]
def build_candidate():
    q,r,review=rd(AUTH_REQUEST),rd(RESOLUTION_PLAN),rd(REVIEW)
    return dict(schema='d5.i311-ipd10-change-control-candidate.v1',increment='I311',date='2026-11-30',timezone='Europe/Madrid',base_commit=BASE,candidate_id='IPD10-CHANGE-CONTROL-CANDIDATE-01',status=STATUS,
        unit_source=pin(RESOLUTION_PLAN,'/resolution_units/9'),exact_unit=copy.deepcopy(r['resolution_units'][9]),requirement_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/9'),exact_requirement=copy.deepcopy(q['authorization_binding_requirements'][9]),latest_review=pin(REVIEW),
        input_pins={**rd(P+'D5-I310-I309-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},material_preparation_dependencies=[],
        original_change_triggers=[dict(id=key,topic=topic,source=pin(AUTH_REQUEST,'/authorization_binding_requirements/9'),conditional_rule='Preserve original and proposed changed claims with traceable before/after sources;invalidate affected reviews before progress,fresh own competent review and new exact own decision before action,no automatic supersession/transfer/rebind.',actual_before=None,actual_after=None,actual_genuine_change_or_impact_review=None,change_performed=False) for key,topic in TRIGGERS],
        supplemental_inherited_triggers=dict(source=pin(RESOLUTION_PLAN,'/preserved_critical_boundaries'),topics=['source','body','actor','epoch','policy'],meaning='Preserve inherited affected A01-A08 invalidation for changed source/body/actor/scope/epoch/policy/validity;not new bindings,acceptance phases or automatic invalidation of every scope.',actual_changes=[]),
        original_boundary_sources=dict(exact_message=pin(AUTH_REQUEST,'/exact_proposed_message'),exact_eight_whole_files=pin(AUTH_REQUEST,'/exact_proposed_attachments'),action_limits=copy.deepcopy(q['proposed_action_limits']),future_decision=copy.deepcopy(q['future_decision']),binding_namespace=copy.deepcopy(q['binding_namespace']),IPD09_candidate=pin(P+'D5-I309-IPD09-EXACT-JOINT-DECISION-CANDIDATE.json'),IPD09_documentary_review=pin(REVIEW)),
        before_after_change_template=dict(actual_legitimately_supplied_change_and_own_access_custody_basis=None,actual_original_source_body_locator_bytes_digest_claims_and_provenance=None,actual_proposed_changed_source_body_locator_bytes_digest_claims_and_provenance=None,actual_exact_differences_and_reasons=None,actual_source_actor_scope_epoch_policy_validity_mapping=None,actual_affected_reviews_and_dependency_reconciliation=None,actual_unknowns_and_stop_scope=None,actual_fresh_own_review_and_new_exact_decision_body=None,actual_original_or_changed_material_received=False,actual_change_applied=False),
        affected_review_cards=[dict(id='A%02d'%i,rule_source=pin(RESOLUTION_PLAN,'/resolution_units/9'),actual_change_source=None,actual_affectedness_and_reason=None,actual_review_or_dependency_invalidation=None,actual_required_fresh_review_and_decision=None,affectedness_assessed=False,accepted_or_reapproved=False) for i in range(1,9)],
        own_review_template=dict(actual_competent_change_authority_custodian_identity_eligibility_and_faculty=None,complete_sources_reviewed=[],trace_before_after_scope_affected_reviews_unknowns_currentness_and_reasons=None,actual_review_and_new_exact_decision_body_locator_bytes_digest_provenance=None,actual_genuine_review_or_decision_created=False),
        actual_records=dict(changed_material=[],before_after_claims=[],affectedness_or_invalidation_reviews=[],fresh_own_reviews_and_decisions=[],gaps_or_dependencies=[],dispatches_outcomes_or_receipts=[]),
        actual_state=dict(original_change_rule_locally_available=True,actual_changed_material_or_before_after_trace=None,actual_competent_authority_or_custodian=None,actual_affected_scope_A01_A08_or_dependency_review=None,actual_fresh_own_review_or_new_exact_decision=None,actual_external_genuine_material_inventory=None,actual_IPD10_satisfied=False,actual_I291_unit_performed_or_completed=False,actual_IPD09_grant=False,actual_change_applied=False,active_rebind_performed=False,actual_attempt_count=0,request_sent=False,handoff_sent=False,SD01_active=True),
        conditional_future_steps=[dict(id=key,conditional_action=text,performed=False,actual_result=None) for key,text in STEPS],scope_controls={key:True for key in CONTROL_KEYS},
        preserved_plan={key:copy.deepcopy(r[key]) for key in ['completion_boundary','conditional_outcome_split','order_semantics','preserved_request']},
        first_genuine_input=copy.deepcopy(r['first_genuine_input']),access_controls=copy.deepcopy(r['access_controls']),preserved_request_delivery=copy.deepcopy(r['preserved_request_delivery']),preserved_request_stop_rules=copy.deepcopy(r['preserved_request_stop_rules']),preserved_critical_boundaries=copy.deepcopy(r['preserved_critical_boundaries']),inherited_boundaries=copy.deepcopy(r['inherited_boundaries']),
        current_effect={**review['current_effect'],'IPD10_change_control_candidate_documentary_prepared':True},producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),publication=dict(commit_and_push_requested=True,publication_not_genuine_change_review_invalidation_decision_authority_grant_or_rebind=True))
def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary change-control contract'
    assert d['exact_unit']['id']=='IPD10' and d['exact_unit']['material_preparation_dependencies']==[] and d['material_preparation_dependencies']==[]
    assert len(d['input_pins'])==1360 and len(d['original_change_triggers'])==11 and len(d['affected_review_cards'])==8 and len(d['scope_controls'])==19
    assert all(row['actual_before'] is None and row['actual_after'] is None and row['change_performed'] is False for row in d['original_change_triggers'])
    assert all(row['actual_affectedness_and_reason'] is None and row['affectedness_assessed'] is False and row['accepted_or_reapproved'] is False for row in d['affected_review_cards'])
    assert all(v==[] for v in d['actual_records'].values()) and len(d['preserved_critical_boundaries'])==18
    assert d['actual_state']['actual_change_applied'] is False and d['actual_state']['active_rebind_performed'] is False
CASES=[]
def case(name,path,value):CASES.append((name,path,value))
case('wrong_unit',('unit_source','json_pointer'),'/resolution_units/8')
case('source_requirement_satisfied',('exact_requirement','satisfied'),True)
case('prior_IPD09_grant_dependency',('material_preparation_dependencies',),['IPD09'])
for i in range(11):
    case('trigger_%d_rule_removed'%i,('original_change_triggers',i,'conditional_rule'),'INVENTED')
    case('trigger_%d_change_applied'%i,('original_change_triggers',i,'change_performed'),True)
case('before_claim_invented',('original_change_triggers',0,'actual_before'),'INVENTED')
case('after_claim_invented',('before_after_change_template','actual_proposed_changed_source_body_locator_bytes_digest_claims_and_provenance'),'INVENTED')
case('change_received',('before_after_change_template','actual_original_or_changed_material_received'),True)
case('changed_material_applied',('before_after_change_template','actual_change_applied'),True)
case('supplemental_scope_changed',('supplemental_inherited_triggers','actual_changes'),[{}])
for i in range(8):case('A%02d_assumed_reapproved'%(i+1),('affected_review_cards',i,'accepted_or_reapproved'),True)
case('assumed_unaffected',('affected_review_cards',0,'actual_affectedness_and_reason'),'UNAFFECTED')
case('actual_impact_review',('affected_review_cards',0,'affectedness_assessed'),True)
case('genuine_review_created',('own_review_template','actual_genuine_review_or_decision_created'),True)
case('actual_changed_material',('actual_records','changed_material'),[{}])
for key in ['actual_IPD10_satisfied','actual_I291_unit_performed_or_completed','actual_IPD09_grant','actual_change_applied','active_rebind_performed','request_sent','handoff_sent']:case(key,('actual_state',key),True)
case('unknown_external_inventory_zero',('actual_state','actual_external_genuine_material_inventory'),0)
case('attempt_made',('actual_state','actual_attempt_count'),1)
for key in CONTROL_KEYS:case(key,('scope_controls',key),False)
case('future_step_performed',('conditional_future_steps',2,'performed'),True)
case('fresh_review_rule_removed',('conditional_future_steps',3,'conditional_action'),'INVENTED')
case('retry_original_allowed',('original_boundary_sources','action_limits','automatic_retry'),True)
case('future_event_required_before_first_grant',('preserved_plan','conditional_outcome_split','actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite'),False)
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
    return dict(schema='d5.i311-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),checks=[
        'Exact I291 IPD10/I289 change requirement/latest I310 review retained,no material or prior-IPD09 approval dependencies invented.',
        'All11 original triggers plus inherited source/body/actor/epoch/policy invalidation preserved;before/after sources and claims not overwritten or changed.',
        'Original claims/declared/raw/canonical/signature integrity separated from authenticity/faculty/acceptance;candidate rule not actual changed material or approval.',
        'Eight A01-A08 impact cards unassessed/no assumed affectedness,reapproval or acceptance;unknown impact/required trace/authority/dependency keeps affected scope pending,stop action.',
        'Fresh own competent review/new exact own decision before action,changed scope cannot reuse prior approval;no supersession/proof-approval-acceptance transfer or active rebind.',
        'Original communication sources/action/decision/namespace and IPD09 candidate/review preserved;changed candidate requires refixing not automatic attachment substitution.',
        'Two empty genuine change/review forms,six actual lists empty,five future steps unperformed,no change applied or genuine review/decision instantiated.',
        'IPD09 no self-prior-grant circularity,IPD11 rule/event split and separate explicit action before dispatch intact,no free retry,new gate/lot/RT/entry phase or future-event precondition.',
        'Original reentry/full A01/18 boundaries/14 exclusions/deferred CE12/Readers-costs-caps-quotas-reserves/negative state intact,no execution/lookup/private access/configuration/probes.',
        '1360 input pins base-verified and1045 published files preserved,exact-template/mutations documentary consistency not independent semantic authority or impact review.'],counts=dict(material_dependencies=0,original_change_triggers=11,inherited_additional_trigger_topics=5,affected_review_cards=8,scope_controls=19,future_steps=5,empty_actual_lists=6,actual_attempts=0,input_pins=1360,preserved_published_files=1045),rejection_checks=results,current_effect=d['current_effect'],limitations=[
        'Rule prepared,not an actual scope-change receipt/impact assessment/review/invalidation/new decision;all genuine fields null,IPD10 pending,SD01 active,no grant/change/rebind/dispatch.',
        'Same-assistant exact-template/mutation preparation checks are not genuine independent competent review or acceptance;unknowns not verified unaffectedness or external absence.',
        'Global publication exit1/same37 historical findings,zero new configured patterns;not exhaustive/global security PASS.'],runtime_harness='N/A: own documentary JSON/Git/hash checks and mutations plus limited stdlib publication hygiene;no product/component,change engine or delivery boundary.',rollback_files=sorted(FILES),over400_lines_declared=True,overage_reason='One IPD10 source-linked before-after/invalidation/new-decision candidate with eleven triggers,eight unassessed impact cards,preservation,pins and checks;no PR requested.')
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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published1040'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==1045
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1045']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,material_dependencies=0,original_change_triggers=11,affected_review_cards=8,scope_controls=19,future_steps=5,rejections=len(CASES),input_pins=1360,preserved_published_files=1045,publication=publication_check(),IPD10_satisfied=False,IPD09_grant=False,actual_attempts=0,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
