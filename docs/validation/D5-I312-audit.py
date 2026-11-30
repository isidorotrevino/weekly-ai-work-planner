#!/usr/bin/env python3
"""Independent documentary checks of I311; no historical audit or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='bacf167dae3cccd58b1c1a5d138b03f382825703'
SUBJECT=P+'D5-I311-IPD10-CHANGE-CONTROL-CANDIDATE.json'
OLD_SEAL=P+'D5-I311-integrity.json'
PRIOR_FILES={SUBJECT,OLD_SEAL,P+'D5-I311-preparation-check.json',P+'D5-I311-audit.py','docs/design/D5-I311-IPD10-CHANGE-CONTROL.md'}
REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PLAN=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
LATEST=P+'D5-I310-I309-documentary-review.json'
RECON=P+'D5-I312-I311-source-reconstruction.json'
REVIEW=P+'D5-I312-I311-documentary-review.json'
AUDIT=P+'D5-I312-audit.py'
SEAL=P+'D5-I312-integrity.json'
DOC='docs/design/D5-I312-I311-IPD10-CHANGE-CONTROL-INVALIDATION-REVIEW.md'
FILES={RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD10_CHANGE_CONTROL_INVALIDATION_REVIEW_NO_ACTUAL_CHANGE_DECISION_OR_REBIND_NOT_ADMITTED'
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




CONTROL_KEYS=['exact_I289_IPD10_requirement_and_originals_preserved_no_actual_change_invented', 'no_prior_IPD09_approval_or_actual_delivery_needed_to_prepare_change_rule', 'change_requires_traceable_before_after_sources_claims_and_own_provenance', 'changed_scope_cannot_reuse_prior_approval_affected_review_invalidated_before_progress', 'fresh_own_competent_review_and_new_exact_own_decision_before_action', 'unknown_impact_required_trace_authority_or_dependency_keeps_affected_scope_pending_stop_action', 'no_overwrite_automatic_supersession_proof_approval_acceptance_transfer_or_active_rebind', 'original_claims_declared_raw_canonical_signature_authenticity_faculty_review_separate', 'affected_A01_A08_assessed_under_own_scope_not_assumed_all_accepted_or_unaffected', 'source_body_actor_epoch_policy_scope_validity_changes_preserve_inherited_invalidation', 'IPD09_joint_decision_not_prior_satisfied_flags_no_generic_approval_of_unknowns', 'no_automatic_dispatch_retry_followup_forward_extra_fetch_or_publication_of_responses', 'IPD11_rule_before_decision_actual_outcome_only_after_authorized_performed_delivery', 'legitimate_supplied_lead_gap_before_DB01_IPD_grant_external_route_independent_exact_own_authority', 'no_contact_fetch_private_credentials_provision_configuration_probes_product_or_quota_reserve_changes', 'no_new_gate_lot_RT_or_entry_acceptance_phase_or_required_future_event', 'future_private_material_own_custody_content_publication_authority_no_auto_commit_Reader_input', 'own_documentary_check_not_genuine_authority_review_actor_independence_or_R08_acceptance', 'no_Reader_global_cost_capacity_CPU_service900_proof_or_free_inputs_work']
TRIGGER_TOPICS=['note','file','digest','recipient','channel','endpoint','custodian','operator','issuer','scope','validity']
RULE_CLAUSES=['Preserve original and proposed changed claims with traceable before/after sources','invalidate affected reviews before progress','fresh own competent review and new exact own decision before action','no automatic supersession/transfer/rebind']
STEP_CLAUSES=[['exact I289/I291 IPD10 source/payload/action/actor/channel/validity boundary and original claims','no actual change or approval invented','no prior IPD09 grant needed'],['changed material is legitimately supplied under own access/provenance basis','original and proposed before/after bodies/locators/bytes/digests/claims/reasons separately','all eleven original triggers plus source/body/actor/epoch/policy','without overwrite,normalization or retrospective approval'],['Own competent actor/custodian','affected A01-A08 reviews/dependencies/scope,currentness and unknowns','invalidate affected reviews before progress','unknown impact,missing trace/authority or unresolved dependency keeps affected scope pending and stops action','not assumed unaffected'],['Refix changed candidate scope','fresh own competent review/new exact own decision before action','cannot reuse prior approval','automatically supersede/transfer proof/approval/acceptance or active rebind','IPD09 may jointly bind exact material','no prior satisfaction of itself or actual future outcome prerequisite'],['Preserve originals,changes,gaps and genuine reasons/decisions','without automatic dispatch/retry/followup/forward/fetch/response publication','Separate explicit genuinely authorized action still required before dispatch','only actual outcome after separately authorized performed future delivery','no free retry or guarantee']]
def inspect(d):
    q,r=rd(REQUEST),rd(PLAN)
    assert d['candidate_id']=='IPD10-CHANGE-CONTROL-CANDIDATE-01'
    assert d['unit_source']==pin(PLAN,'/resolution_units/9') and d['exact_unit']==r['resolution_units'][9]
    assert d['exact_unit']['material_preparation_dependencies']==[] and d['material_preparation_dependencies']==[]
    assert d['requirement_source']==pin(REQUEST,'/authorization_binding_requirements/9') and d['exact_requirement']==q['authorization_binding_requirements'][9]
    assert d['latest_review']==pin(LATEST) and len(d['original_change_triggers'])==11
    for i,(row,topic) in enumerate(zip(d['original_change_triggers'],TRIGGER_TOPICS),1):
        assert row['id']=='T%02d'%i and row['topic']==topic and row['source']==pin(REQUEST,'/authorization_binding_requirements/9')
        assert all(clause in row['conditional_rule'] for clause in RULE_CLAUSES),topic
        assert row['actual_before'] is None and row['actual_after'] is None and row['actual_genuine_change_or_impact_review'] is None and row['change_performed'] is False
    supplement=d['supplemental_inherited_triggers']
    assert supplement['source']==pin(PLAN,'/preserved_critical_boundaries') and supplement['topics']==['source','body','actor','epoch','policy'] and supplement['actual_changes']==[]
    assert all(clause in supplement['meaning'] for clause in ['affected A01-A08 invalidation','source/body/actor/scope/epoch/policy/validity','not new bindings,acceptance phases or automatic invalidation of every scope'])
    assert d['original_boundary_sources']==dict(exact_message=pin(REQUEST,'/exact_proposed_message'),exact_eight_whole_files=pin(REQUEST,'/exact_proposed_attachments'),action_limits=q['proposed_action_limits'],future_decision=q['future_decision'],binding_namespace=q['binding_namespace'],IPD09_candidate=pin(P+'D5-I309-IPD09-EXACT-JOINT-DECISION-CANDIDATE.json'),IPD09_documentary_review=pin(LATEST))
    template=d['before_after_change_template']
    assert set(template)==set('actual_legitimately_supplied_change_and_own_access_custody_basis actual_original_source_body_locator_bytes_digest_claims_and_provenance actual_proposed_changed_source_body_locator_bytes_digest_claims_and_provenance actual_exact_differences_and_reasons actual_source_actor_scope_epoch_policy_validity_mapping actual_affected_reviews_and_dependency_reconciliation actual_unknowns_and_stop_scope actual_fresh_own_review_and_new_exact_decision_body actual_original_or_changed_material_received actual_change_applied'.split())
    assert template['actual_original_or_changed_material_received'] is False and template['actual_change_applied'] is False
    assert all(value is None for key,value in template.items() if key not in {'actual_original_or_changed_material_received','actual_change_applied'})
    assert len(d['affected_review_cards'])==8
    for i,row in enumerate(d['affected_review_cards'],1):
        assert row==dict(id='A%02d'%i,rule_source=pin(PLAN,'/resolution_units/9'),actual_change_source=None,actual_affectedness_and_reason=None,actual_review_or_dependency_invalidation=None,actual_required_fresh_review_and_decision=None,affectedness_assessed=False,accepted_or_reapproved=False)
        assert row['affectedness_assessed'] is False and row['accepted_or_reapproved'] is False
    assert d['own_review_template']==dict(actual_competent_change_authority_custodian_identity_eligibility_and_faculty=None,complete_sources_reviewed=[],trace_before_after_scope_affected_reviews_unknowns_currentness_and_reasons=None,actual_review_and_new_exact_decision_body_locator_bytes_digest_provenance=None,actual_genuine_review_or_decision_created=False)
    assert d['actual_records']==dict(changed_material=[],before_after_claims=[],affectedness_or_invalidation_reviews=[],fresh_own_reviews_and_decisions=[],gaps_or_dependencies=[],dispatches_outcomes_or_receipts=[])
    assert d['actual_state']==dict(original_change_rule_locally_available=True,actual_changed_material_or_before_after_trace=None,actual_competent_authority_or_custodian=None,actual_affected_scope_A01_A08_or_dependency_review=None,actual_fresh_own_review_or_new_exact_decision=None,actual_external_genuine_material_inventory=None,actual_IPD10_satisfied=False,actual_I291_unit_performed_or_completed=False,actual_IPD09_grant=False,actual_change_applied=False,active_rebind_performed=False,actual_attempt_count=0,request_sent=False,handoff_sent=False,SD01_active=True)
    assert type(d['actual_state']['actual_attempt_count']) is int
    assert len(d['conditional_future_steps'])==5
    for i,(row,clauses) in enumerate(zip(d['conditional_future_steps'],STEP_CLAUSES),1):
        assert row['id']=='P%02d'%i and row['performed'] is False and row['actual_result'] is None and all(clause in row['conditional_action'] for clause in clauses),row['id']
    assert set(d['scope_controls'])==set(CONTROL_KEYS) and all(d['scope_controls'][key] is True for key in CONTROL_KEYS)
    assert set(d['preserved_plan'])=={'completion_boundary','conditional_outcome_split','order_semantics','preserved_request'}
    for key,value in d['preserved_plan'].items():assert value==r[key],key
    for key in ['first_genuine_input','access_controls','preserved_request_delivery','preserved_request_stop_rules','preserved_critical_boundaries','inherited_boundaries']:assert d[key]==r[key],key
    assert len(d['preserved_critical_boundaries'])==18 and d['current_effect']=={**rd(LATEST)['current_effect'],'IPD10_change_control_candidate_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_genuine_change_review_invalidation_decision_authority_grant_or_rebind'] is True
    doc=(ROOT/'docs/design/D5-I311-IPD10-CHANGE-CONTROL.md').read_text()
    for phrase in ['Si no existe aprobación anterior, no se inventa','no reemplaza retroactivamente las fichas IPD10 originales congeladas en I309','desconocer el impacto no permite marcar ámbitos como no afectados','No se supone que cualquier cambio afecte automáticamente a todos los ámbitos ni que ninguno esté afectado','no implementación de control de versiones']:
        assert phrase in doc,phrase
    pointers(d)
    return dict(material_dependencies=0,original_change_triggers=11,inherited_trigger_topics=5,unassessed_impact_cards=8,scope_controls=19,unperformed_future_steps=5,empty_actual_lists=6,actual_before_after=None,actual_impact_review=None,actual_new_decision=None,change_applied=False,active_rebind=False,IPD10_satisfied=False,IPD09_grant=False,actual_attempts=0,request_sent=False,IP01_completed=False,D5_closed=False)
CASES=[]
def case(name,path,value):CASES.append((name,path,value))
case('wrong_unit',('unit_source','json_pointer'),'/resolution_units/8')
case('requirement_satisfied',('exact_requirement','satisfied'),True)
case('prior_IPD09_grant_dependency',('material_preparation_dependencies',),['IPD09'])
for i in range(11):
    case('trigger_%d_rule_removed'%i,('original_change_triggers',i,'conditional_rule'),'INVENTED')
    case('trigger_%d_changed'%i,('original_change_triggers',i,'change_performed'),True)
    case('trigger_%d_review_invented'%i,('original_change_triggers',i,'actual_genuine_change_or_impact_review'),{})
case('before_claim_invented',('before_after_change_template','actual_original_source_body_locator_bytes_digest_claims_and_provenance'),'INVENTED')
case('after_claim_invented',('before_after_change_template','actual_proposed_changed_source_body_locator_bytes_digest_claims_and_provenance'),'INVENTED')
case('material_received',('before_after_change_template','actual_original_or_changed_material_received'),True)
case('change_applied_in_form',('before_after_change_template','actual_change_applied'),True)
case('supplemental_change',('supplemental_inherited_triggers','actual_changes'),[{}])
case('supplemental_scope_removed',('supplemental_inherited_triggers','meaning'),'INVENTED')
for i in range(8):
    case('A%02d_reapproved'%(i+1),('affected_review_cards',i,'accepted_or_reapproved'),True)
    case('A%02d_assumed_unaffected'%(i+1),('affected_review_cards',i,'actual_affectedness_and_reason'),'UNAFFECTED')
case('impact_review_invented',('affected_review_cards',0,'actual_review_or_dependency_invalidation'),{})
case('review_actor_invented',('own_review_template','actual_competent_change_authority_custodian_identity_eligibility_and_faculty'),'INVENTED')
case('new_decision_created',('own_review_template','actual_genuine_review_or_decision_created'),True)
case('actual_material',('actual_records','changed_material'),[{}])
for key in ['actual_IPD10_satisfied','actual_I291_unit_performed_or_completed','actual_IPD09_grant','actual_change_applied','active_rebind_performed','request_sent','handoff_sent']:case(key,('actual_state',key),True)
case('external_inventory_zero',('actual_state','actual_external_genuine_material_inventory'),0)
case('attempt_made',('actual_state','actual_attempt_count'),1)
for key in CONTROL_KEYS:case(key,('scope_controls',key),False)
for i in range(5):case('future_step_%d_boundary_removed'%i,('conditional_future_steps',i,'conditional_action'),'INVENTED')
case('future_step_performed',('conditional_future_steps',2,'performed'),True)
case('retry_allowed',('original_boundary_sources','action_limits','automatic_retry'),True)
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
CRITERIA=['Exact I291 IPD10 unit/I289 change requirement retained verbatim,not satisfied;latest I310 documentary review pinned.', 'Zero material-preparation dependencies,no prior IPD09 grant or actual delivery required to define change rule.', 'All11 original note/file/digest/recipient/channel/endpoint/custodian/operator/issuer/scope/validity triggers ordered and source-pinned.', 'Each trigger requires original/proposed changed claims with traceable before/after sources,affected review invalidation before progress,new own competent review/exact decision before action.', 'No automatic supersession/proof-approval-acceptance transfer or active rebind from change rule;original claims preserved.', 'Inherited source/body/actor/epoch/policy triggers preserve existing A01-A08 affected invalidation,not new bindings or automatic invalidation of every scope.', 'Before/after actual claims/own review null and change performed false for all11 triggers,no genuine changed material invented.', 'Original note/eight-file source pointers/action limits/future-decision/namespace preserved,no replacement/extra attachment or active scope change.', 'IPD09 I309 candidate and I310 review basis pinned,not retroactively replaced or satisfied by IPD10 preparation.', 'Change template own access-custody/original/proposed sources/bodies/locators/bytes/digests/claims/provenance/differences/reasons null.', 'Change template affected dependencies/unknowns/fresh review/new exact decision null,material received/change applied false.', 'Eight ordered A01-A08 cards retain exact rule source,actual change/affectedness/reasons/invalidation/dependency/fresh review-decision null.', 'All impact cards unassessed/not reapproved,not actual impact decisions or certificates;unknown not unaffected,accepted or external absence.', 'Changed scope cannot reuse prior approval,fresh competent review/new exact own decision before action;no prior approval invented if none exists.', 'Change missing trace/new competent decision or unresolved dependency keeps affected scope pending and stops action,no retroactive approval.', 'Own actor/custodian must trace affected A01-A08 reviews/dependencies/scope/currentness/unknowns;not assume all scopes affected or unaffected.', 'Own review form identity/eligibility/faculty/reasons/body/provenance null,sources empty,decision created false,same assistant/PASS not genuine review/independence/R08.', 'Six actual change/claim/impact/new-review-decision/gap-dependency/dispatch-outcome-receipt lists empty,no actual invalidation/approval/event invented.', 'Actual changed material/trace/authority/custodian/impact/new decision/inventory null,rule locally available true not genuine acceptance.', 'IPD10/I291 genuine completion/IPD09 grant/change applied/active rebind/envíos false,attempts0/SD01 true.', 'Five future steps unperformed preserve original source rule,legitimate changed-material supply,impact/stop boundaries,refixing/new decision and no automatic action.', 'IPD09 joint exact decision may approve bindings/endpoints,no earlier IPD09 grant or presatisfied flags for preparation/first decision.', 'IPD11 own trace rule/authority before positive decision,actual event/receipt/time only after separately authorized performed delivery;IPD12 no future-event prerequisite or trace waiver.', 'Separate explicit genuinely authorized action before dispatch retained,no automatic dispatch after collecting/refixing/reviewing/deciding or new acceptance phase.', 'Original one attempt per approved unique endpoint/finite exact list/payload/denials/no retry-followup-forward-extra-fetch preserved;new decision required not grant/free retry/transport guarantee.', 'Legitimate context/reference/custodian/gap may precede DB01/IPD grant,external inquiry/private access needs independent exact own authority,not missing grant.', 'Original first input/reentry/request/namespace/full A01/RT02-RT05/criteria/genuine roles intact,no EA nomination/enrollment/adoption/intake/verification/acceptance or RQ02 grant.', 'All19 controls/18 boundaries/14 exclusions/current preparers intact,no new gate/lot/RT/entry phase,backward W02/future roster/CE10/blanket R01-R02.', 'Changed actor/source/body/scope/epoch/policy/validity affected invalidation/no overwrite/supersession/automatic proof-approval-acceptance transfer/rebind retained.', 'Raw/declared/canonical/signature claims separated from authenticity/identity/competence/faculty/currentness/independence/acceptance,no operational codec/crypto.', 'Both Readers/costs/caps/guards/outputs/quotas/reserves unchanged,no free inputs/work/transport-capacity-CPU-service900 proof;future private material own custody/publication no auto-commit/Reader input.', 'Negative I122/CP07/E06/PJC115-R2/D5 state and deferred private CE12 retained,no final event added to prelaunch or claim as its own prerequisite.', 'Own separate source/field/clause/state checks not historical audit execution,prior generator reproduction,genuine impact/invalidation review or competent acceptance.', '1365 input pins verified against base blobs,1050 published files preserved,same37 global historical findings/no own new configured patterns.']
def verify_blobs(pins):
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+path+'\n' for path in sorted(pins)).encode()))
    for path,digest in sorted(pins.items()):
        header=stream.readline().decode().split();assert len(header)==3 and header[1]=='blob',path
        body=stream.read(int(header[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(path),path
    assert not stream.read()




def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{path:sha(path) for path in PRIOR_FILES}}
    assert len(pins)==1365;verify_blobs(pins)
    return dict(schema='d5.i312-source-reconstruction.v1',increment='I312',date='2026-11-30',timezone='Europe/Madrid',base_commit=BASE,subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],current_effect={**d['current_effect'],'IPD10_change_control_candidate_documentary_reviewed':True})
def build_review(rec):
    return dict(schema='d5.i312-documentary-review.v1',increment='I312',date='2026-11-30',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_CHANGE_CONTROL_AND_INVALIDATION_RULE_NOT_ACTUAL_IMPACT_REVIEW_OR_NEW_DECISION',findings=[],criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1365,preserved_published_files=1050,additional_rejections=len(CASES)),additional_I312_rejections=reject(rd(SUBJECT)),method=dict(separate_source_unit_trigger_impact_card_before_after_review_state_and_step_clause_checks=True,historical_audits_imported_or_executed=False,prior_template_reproduction_not_claimed=True),clarifications=['I311 prepares original IPD10 before-after/invalidation/new-decision rule,not changed genuine material or impact assessment.No prior IPD09 approval or actual delivery prerequisite,zero material-preparation dependencies.', 'All11 original triggers and inherited source/body/actor/epoch/policy invalidation retained.Original/proposed claims and raw/declared/canonical/signature sources remain separate,no overwrite,automatic supersession,proof-approval-acceptance transfer or active rebind.', 'Changed scope cannot reuse prior approval:traceable affected review invalidation before progress,refixing/fresh own competent review/new exact decision before action.If no earlier approval exists,it is not invented;missing trace/authority/impact/required dependency keeps affected scope pending and stops action.', 'Eight A01-A08 cards stay unassessed with source/affectedness/reason/invalidation/new-review-decision null and reapproval false.No assumption all scopes affected or unaffected,no verified no-impact or new invalidation certificate.', 'Original note/eight-file/action/decision/namespace and IPD09 candidate/review links intact.IPD10 candidate does not retroactively replace frozen I309 source cards;future changed scope requires fresh source fixing/review/decision,no borrowed approval.', 'Two empty change/review forms,six actual lists and five future steps preserve no genuine source receipt,change,impact review,invalidation,new decision or rebind.Same assistant/PASS not genuine own competent review,actor independence or R08 acceptance.', 'IPD09 may bind approvals jointly without earlier grant.IPD11 own trace rule/scope before positive decision,real outcome only after separately authorized performed future delivery;IPD12 no future-event prerequisite or trace waiver.Separate explicit action before dispatch remains,no automatic retry or new gate/lot/RT.', 'I312 separately checks exact source units,trigger/impact cards,before-after and review fields,scope/step clauses and inherited controls.No historical audit imported/executed,no prior generator reproduction or genuine impact/invalidation decision claimed;original reentry/full A01/negative state unchanged.'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),current_effect=rec['current_effect'],limitations=['No genuine changed material/trace/impact review/invalidation/fresh decision obtained or change/rebind applied,IPD10 pending,SD01 active,no grant/dispatch.', 'Same-assistant documentary review/mutations not genuine independent competent review,acceptance or admission;all12 IPD/A01-A08/30 gates/E01-E05 pending,PJC115-R2 disabled,D5 open.', 'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.Publication global exit1/same37 historical findings,zero new configured patterns,not exhaustive/global security PASS.'],work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I312-audit.py',expected_result=STATUS,over400_lines_declared=True,reason='One IPD10 change-control/invalidation review with exact-source/trigger/impact/before-after/form/state/step controls,criteria,pins,preservation and mutations;no PR requested.',runtime_harness='N/A: own documentary JSON/Git/raw hashes/pointers/text/mutations and limited stdlib publication hygiene;no product/component,change engine or delivery boundary.'),publication=dict(commit_and_push_requested=True,publication_not_genuine_change_impact_review_invalidation_decision_grant_or_rebind=True))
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1045'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)};assert len(preserved)==1050
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1050']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1365,preserved_published_files=1050,publication=publication_check(),findings=[],actual_attempts=0,IPD10_satisfied=False,IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
