#!/usr/bin/env python3
"""Independent documentary checks of I307; no historical audit or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='cad1408342700320799f88e8d650e94dbb833d5a'
SUBJECT=P+'D5-I307-IPD08-DENIED-ACTIONS-CANDIDATE.json'
OLD_SEAL=P+'D5-I307-integrity.json'
PRIOR_FILES={SUBJECT,OLD_SEAL,P+'D5-I307-preparation-check.json',P+'D5-I307-audit.py','docs/design/D5-I307-IPD08-DENIED-ACTIONS.md'}
REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PLAN=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
LATEST=P+'D5-I306-I305-documentary-review.json'
RECON=P+'D5-I308-I307-source-reconstruction.json'
REVIEW=P+'D5-I308-I307-documentary-review.json'
AUDIT=P+'D5-I308-audit.py'
SEAL=P+'D5-I308-integrity.json'
DOC='docs/design/D5-I308-I307-IPD08-DENIALS-DOCUMENTARY-SCOPE-REVIEW.md'
FILES={RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD08_DENIALS_DOCUMENTARY_SCOPE_REVIEW_NO_GENUINE_ACCEPTANCE_GRANT_OR_ADMISSION'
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


CONTROL_KEYS=['exact_I289_denied_actions_preserved_not_genuine_acceptance_or_decision', 'negative_clause_not_positive_faculty_or_IPD08_satisfaction', 'no_prior_IPD01_or_IPD09_approval_needed_to_prepare_existing_negative_scope', 'IPD09_joint_exact_genuine_decision_must_incorporate_denials_before_positive_action', 'own_competent_review_not_assistant_PASS_or_actor_independence', 'any_ambiguous_extra_action_or_permission_leak_defers_revises_affected_scope_no_execution_to_resolve', 'no_scope_transfer_or_implicit_later_stage_faculty', 'separately_authorized_external_route_not_created_by_this_candidate_or_missing_grant', 'legitimate_supplied_lead_or_gap_not_requires_DB01_or_IPD_grant', 'own_documentary_checks_and_authorized_Git_publication_not_product_crypto_verification_or_auto_response_publication', 'no_endpoint_actor_source_denial_reason_decision_or_receipt_fabricated', 'no_contact_lookup_fetch_private_access_credentials_provision_configuration_or_quota_change', 'IPD11_trace_rule_before_decision_actual_outcome_only_after_authorized_performed_delivery', 'no_new_gate_lot_RT_or_entry_acceptance_phase', 'changed_actor_source_body_scope_epoch_policy_validity_invalidates_affected_A01_A08_no_transfer_rebind', 'private_future_material_no_auto_commit_or_new_Reader_input', 'no_Reader_global_cost_capacity_CPU_or_service900_proof_or_free_inputs_work']
CARD_CHECKS=[
('roles_authority_scope',['No nomination/enrollment,EA authority or scope adoption','not EA01/R06/R08 appointment,intake authority or full A01 acceptance']),
('intake_verification_acceptance',['No operational intake,context/source/identity/authority verification or acceptance','ack/received/reference/hash/assistant PASS not genuine own review,independence or R08 decision']),
('external_inquiry_fetch_contact',['No third-party inquiries,lookup/fetch/contact/discovery/private access from this candidate or communication scope','independent exact own faculty,actor,source,channel,purpose,data,cost/access scope,not the missing grant']),
('protocol_crypto_enrollment',['No protocol codec/JCS/crypto/signing/keygen or enrollment','local documentary raw hashes/pins are not operational cryptographic/source-authenticity verification or authority']),
('execution_probes_configuration',['No product/component execution,build/test/discovery/benchmark','platform/clock/CPU/IO/ledger/process/endpoint/replay/crash/restart probes,provision or configuration from documentary scope']),
('quotas_reserves_resource_faculty',['No quota/reserve changes or resource/service guarantee','both Readers/global costs/caps/guards/outputs remain intact','no free inputs/work or capacity/CPU/service900 proof']),
('responses_custody_publication',['No automatic publication of responses/future evidence','own custody,content and publication review/faculty','no automatic commit,new Reader input,ledger or intrinsic custody/backend']),
('closed_communication_and_ambiguity',['Only original exact note/eight whole files','one attempt per explicitly approved unique endpoint in finite list if genuinely authorized','no implicit extra action/retry/followup/forward/recipient/channel/payload/response fetch','ambiguity or permission leak defers/revises affected scope without execution'])]
STEP_CHECKS=[['exact I289 denied-actions requirement','existing negative material preparation needs no prior IPD01/IPD09 approval','no genuine denial acceptance claimed'],['retaining unknowns','legitimate supplied lead/gap is distinct from separately authorized external inquiry','no lookup/contact/fetch or manufactured faculty'],['Genuine competent own-authority actor/operator/custodian','complete scope,exclusions and reasons','implicit later-stage faculty,unknown extra action or scope transfer','same assistant/negative clause/PASS not genuine review or R08 acceptance'],['Only IPD09 joint exact genuine own decision incorporates denials','all required original bindings and current validity before positive documentary action','no prior grant of itself or actual delivery prerequisite','no automatic dispatch'],['Ambiguous additional action or permission leak defers/revises affected scope under own authority','no execution to resolve it','invalidate affected A01-A08 before progress','no approval transfer/rebind or automatic retry/response publication','actual outcome only after separately authorized performed future delivery']]
def inspect(d):
    q,r=rd(REQUEST),rd(PLAN)
    assert d['candidate_id']=='IPD08-DENIED-ACTIONS-CANDIDATE-01'
    assert d['unit_source']==pin(PLAN,'/resolution_units/7') and d['exact_unit']==r['resolution_units'][7]
    assert d['exact_unit']['material_preparation_dependencies']==[] and d['material_preparation_dependencies']==[]
    assert d['requirement_source']==pin(REQUEST,'/authorization_binding_requirements/7') and d['exact_requirement']==q['authorization_binding_requirements'][7]
    assert d['latest_review']==pin(LATEST)
    assert len(d['excluded_action_cards'])==8
    for i,(row,(topic,clauses)) in enumerate(zip(d['excluded_action_cards'],CARD_CHECKS),1):
        assert row['id']=='X%02d'%i and row['topic']==topic and row['source']==pin(REQUEST,'/authorization_binding_requirements/7')
        assert all(clause in row['proposed_negative_scope'] for clause in clauses),row['id']
        assert row['actual_own_review'] is None and row['actually_accepted_or_incorporated_in_genuine_decision'] is False
    assert d['original_communication_scope']==dict(exact_message_source=pin(REQUEST,'/exact_proposed_message'),exact_whole_file_list_source=pin(REQUEST,'/exact_proposed_attachments'),original_action_limits=q['proposed_action_limits'],future_decision_boundary=q['future_decision'])
    assert d['genuine_review_template']==dict(actual_reviewer_operator_custodian_identity_eligibility_and_own_faculty=None,complete_sources_reviewed=[],exact_scope_exclusions_implicit_faculty_extra_action_transfer_reconciliation_and_reasons=None,review_body_locator_bytes_digest_provenance=None,actual_genuine_review_or_decision_created=False)
    assert d['ambiguity_template']==dict(actual_ambiguous_extra_action_or_permission_leak=None,affected_source_actor_scope_and_own_review_basis=None,reasoned_deferral_or_revision_under_own_authority=None,actual_reasoned_decision=None,execution_to_resolve_authorized=False)
    assert d['actual_records']==dict(genuine_scope_reviews=[],reasoned_decisions=[],accepted_denial_incorporations=[],gaps_or_changes=[],attempts=[],outcomes_or_receipts=[])
    assert d['actual_state']==dict(original_negative_scope_locally_available=True,actual_actor_faculty_operator_or_custodian=None,actual_genuine_own_review=None,actual_denial_acceptance_or_incorporation_decision=None,actual_extra_action_or_leak_review=None,actual_external_genuine_evidence_inventory=None,actual_IPD08_satisfied=False,actual_I291_unit_performed_or_completed=False,actual_IPD09_grant=False,actual_attempt_count=0,request_sent=False,handoff_sent=False,SD01_active=True)
    assert type(d['actual_state']['actual_attempt_count']) is int
    assert len(d['conditional_future_steps'])==5
    for i,(row,clauses) in enumerate(zip(d['conditional_future_steps'],STEP_CHECKS),1):
        assert row['id']=='P%02d'%i and row['performed'] is False and row['actual_result'] is None and all(clause in row['conditional_action'] for clause in clauses),row['id']
    assert set(d['scope_controls'])==set(CONTROL_KEYS) and all(d['scope_controls'][key] is True for key in CONTROL_KEYS)
    assert set(d['preserved_plan'])=={'completion_boundary','conditional_outcome_split','order_semantics','preserved_request'}
    for key,value in d['preserved_plan'].items():assert value==r[key],key
    for key in ['first_genuine_input','access_controls','preserved_request_delivery','preserved_request_stop_rules','preserved_critical_boundaries','inherited_boundaries']:assert d[key]==r[key],key
    assert len(d['preserved_critical_boundaries'])==18
    assert d['current_effect']=={**rd(LATEST)['current_effect'],'IPD08_denied_actions_candidate_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_genuine_denial_review_scope_acceptance_authority_grant_delivery_or_automatic_response_publication'] is True
    doc=(ROOT/'docs/design/D5-I307-IPD08-DENIED-ACTIONS.md').read_text()
    for phrase in ['ni se exige un rechazo efectivo antes de preparar o revisar las exclusiones','controles documentales locales autorizados de JSON/Git/hashes/mutaciones','este commit/push de archivos públicos candidatos','publicación automática de respuestas privadas futuras','No crean permiso para leer, entregar o publicar evidencia genuina sensible','no archivos adicionales de la entrega']:
        assert phrase in doc,phrase
    pointers(d)
    return dict(material_dependencies=0,excluded_action_cards=8,scope_controls=17,unperformed_future_steps=5,empty_actual_lists=6,negative_scope_locally_available=True,actual_genuine_review=None,actual_denial_acceptance=None,actual_ambiguity_review=None,IPD08_satisfied=False,IPD09_grant=False,actual_attempts=0,request_sent=False,IP01_completed=False,D5_closed=False)
CASES=[]
def case(name,path,value):CASES.append((name,path,value))
case('wrong_unit',('unit_source','json_pointer'),'/resolution_units/6')
case('requirement_satisfied',('exact_requirement','satisfied'),True)
case('requirement_removed',('exact_requirement','requirement'),'INVENTED')
case('prior_approval_added',('material_preparation_dependencies',),['IPD09'])
for i in range(8):
    case('excluded_action_%d_removed'%i,('excluded_action_cards',i,'proposed_negative_scope'),'INVENTED')
    case('excluded_action_%d_accepted'%i,('excluded_action_cards',i,'actually_accepted_or_incorporated_in_genuine_decision'),True)
    case('excluded_action_%d_review_created'%i,('excluded_action_cards',i,'actual_own_review'),{})
case('message_pointer_changed',('original_communication_scope','exact_message_source','json_pointer'),'/future_decision')
case('retry_allowed',('original_communication_scope','original_action_limits','automatic_retry'),True)
case('grant_created',('original_communication_scope','future_decision_boundary','actual_genuine_grant'),True)
case('all_bindings_waived',('original_communication_scope','future_decision_boundary','all_original_scope_material_bindings_and_own_current_validity_required_before_any_positive_decision'),False)
case('reviewer_invented',('genuine_review_template','actual_reviewer_operator_custodian_identity_eligibility_and_own_faculty'),'INVENTED')
case('review_created',('genuine_review_template','actual_genuine_review_or_decision_created'),True)
case('execution_to_resolve_leak',('ambiguity_template','execution_to_resolve_authorized'),True)
case('denial_reason_invented',('ambiguity_template','reasoned_deferral_or_revision_under_own_authority'),'INVENTED')
case('denial_accepted',('actual_records','accepted_denial_incorporations'),[{}])
for key in ['actual_actor_faculty_operator_or_custodian','actual_denial_acceptance_or_incorporation_decision','actual_extra_action_or_leak_review','actual_external_genuine_evidence_inventory']:case(key,('actual_state',key),0)
for key in ['actual_IPD08_satisfied','actual_I291_unit_performed_or_completed','actual_IPD09_grant','request_sent','handoff_sent']:case(key,('actual_state',key),True)
case('attempt_made',('actual_state','actual_attempt_count'),1)
for key in CONTROL_KEYS:case(key,('scope_controls',key),False)
for i in range(5):case('future_step_%d_boundary_removed'%i,('conditional_future_steps',i,'conditional_action'),'INVENTED')
case('future_step_performed',('conditional_future_steps',2,'performed'),True)
case('future_event_before_first_grant',('preserved_plan','conditional_outcome_split','actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite'),False)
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
CRITERIA=['Exact I291 IPD08 unit and I289 denied-actions requirement retained verbatim,not satisfied or accepted.', 'Zero material-preparation dependencies,no prior IPD01/IPD09 approval or actual delivery prerequisite invented.', 'Eight excluded-action cards fixed to original denial requirement,not human denials or runtime enforcement instances.', 'X01 no nomination/enrollment/EA authority/adoption or EA01/R06/R08 appointment/intake/full A01 acceptance by communication.', 'X02 no operational intake/context-source-identity-faculty verification or acceptance;ack/reference/hash/PASS not own competent review,independence or R08.', 'X03 no third-party inquiry/lookup/fetch/contact/discovery/private access from candidate;separate route needs independent exact own authority,not missing grant.', 'Legitimate supplied context/reference/custodian/gap remains preparable without DB01/IPD grant,no bootstrap authority to inquire for itself.', 'X04 no protocol codec/JCS/crypto/signing/keygen/enrollment;local documentary raw hashing distinct from operational authenticity/authority verification.', 'X05 no product/components/build/test/discovery/benchmark/probes/provision/configuration from documentary scope.', 'X06 no quota/reserve changes or resource/service guarantee;both Readers/global costs/caps/guards/outputs intact,no free inputs/work/capacity/CPU/service900 proof.', 'X07 no automatic response/evidence publication;private material requires own custody/content-publication review/faculty,no automatic commit/Reader input/ledger/backend.', 'X08 only exact original note/eight files and one attempt per explicitly approved unique endpoint of finite list if genuinely authorized,no implicit extra scope or retry/followup/forward/fetch.', 'Original exact-message/file-list source pointers and I289 action/future-decision fields retained,latest candidate/reviews not new attachments.', 'Future positive decision still requires all exact genuine bindings/current validity,no generic chat or assistant PASS as blank authorization.', 'Communication permission not EA authority/intake/context verification/full A01 acceptance or approval of other IPD/DB requirements.', 'All8 cards genuine review null/accepted-incorporated false,local negative availability distinguished from genuine acceptance/IPD08 satisfaction.', 'Genuine reviewer/operator/custodian form identity/faculty/reasons/body null,sources empty,decision created false.', 'Ambiguity template action/leak/source/scope/reasons/decision null,execution-to-resolve false;no fictitious incident/reason/rejection.', 'Ambiguous extra action or permission leak requires deferral/revision under own scope,no execution to resolve or implicit later-stage faculty transfer.', 'No genuine rejection event required before preparing/reviewing denials,own competent review and IPD09 incorporation still required.', 'Six actual review/decision/incorporation/gap-change/attempt/outcome lists empty,no fabricated person/faculty/source/decision/receipt.', 'Actual actor/review/accepted-incorporation/extra-action review/external inventory unknown,not zero or actual verified no-leak.', 'IPD08/I291 genuine completion/IPD09 grant/envíos false,attempts0/SD01 true,local availability true not authority.', 'Five conditional steps unperformed preserve exact negative scope,source mapping,own review,joint decision and changes/ambiguity boundaries.', 'IPD09 genuine joint own decision incorporates denials before positive action,no approval of itself or actual delivery prerequisite,no automatic dispatch.', 'Authorized own documentary checks/Git publication distinct from target/protocol execution or automatic private-response publication,no broad access permission.', 'All17 controls and18 boundaries retained,no new gate/lot/RT/entry phase;14 exclusions/current preparers intact,no backward W02/future roster/CE10/blanket R01-R02.', 'Changed actor/source/body/scope/epoch/policy/validity invalidates affected A01-A08 before progress,no automatic proof/approval/acceptance transfer/supersession/rebind.', 'IPD11 rule/own authority before decision,actual outcome only after separately authorized performed future delivery;IPD12 no future-event prerequisite or trace-rule waiver.', 'Original first genuine input/reentry/namespace/full A01/RT02-RT05/criteria/roles retained,no human/context/custody source or decision fabricated.', 'Both Readers/costs/quotas/reserves and I122/CP07/E06/PJC115-R2/D5 negative state preserved;CE12 private receipt deferred,no claim as its own precondition.', 'Own separate source/field/clause/state checks not historical audit execution,generator reproduction or genuine independent authority acceptance.', '1345 input pins verified against base blobs,1030 published files preserved,publication same37 historical findings/no own new configured patterns.']
def verify_blobs(pins):
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+path+'\n' for path in sorted(pins)).encode()))
    for path,digest in sorted(pins.items()):
        header=stream.readline().decode().split();assert len(header)==3 and header[1]=='blob',path
        body=stream.read(int(header[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(path),path
    assert not stream.read()


def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{path:sha(path) for path in PRIOR_FILES}}
    assert len(pins)==1345;verify_blobs(pins)
    return dict(schema='d5.i308-source-reconstruction.v1',increment='I308',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],current_effect={**d['current_effect'],'IPD08_denied_actions_candidate_documentary_reviewed':True})
def build_review(rec):
    return dict(schema='d5.i308-documentary-review.v1',increment='I308',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_DENIALS_AND_DOCUMENTARY_SCOPE_NOT_GENUINE_ACCEPTANCE_OR_GRANT',findings=[],criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1345,preserved_published_files=1030,additional_rejections=len(CASES)),additional_I308_rejections=reject(rd(SUBJECT)),method=dict(separate_source_unit_excluded_action_clause_communication_form_state_and_future_step_checks=True,historical_audits_imported_or_executed=False,prior_template_reproduction_not_claimed=True),clarifications=['I307 prepares original negative scope,not a genuine rejection,own competent acceptance or incorporation into IPD09.IPD08 remains MISSING_NOT_REVIEWED_NOT_GRANTED,zero material-preparation dependencies and no prior-grant requirement.', 'All original denied categories retained:roles/EA/adoption,intake/verification/acceptance,external third-party inquiry/fetch/contact,protocol codec/crypto/signing/keygen,product/components/probes/configuration,quota/reserve changes and automatic response publication.Eight cards organize existing scope,not new operational enforcement or authority.', 'Original exact-note/eight-whole-file sources,one attempt per explicitly approved unique endpoint of finite list and I289 future decision preserved.Unknown extra action or permission leak requires defer/revise affected scope under own authority,no execution to resolve or transfer of later-stage faculty.', 'Legitimate supplied context/reference/custodian/gap may precede DB01/IPD approval.Separate external route needs independent exact own faculty/access scope,not the missing grant.Neither candidate nor denial clause creates lookup/contact/fetch/private access permission.', 'Own authorized local documentary controls and Git publication of public candidates do not execute/verify target or protocol and do not authorize automatic publication or access of future private replies/evidence.No extra payload attachment is created.', 'Genuine-review/ambiguity forms empty,six actual lists empty,five future steps unperformed.Negative scope locally available is not actual accepted denial/review/IPD08 satisfaction;no fictitious human/incident/reason/rejection or prerequisite actual rejection is introduced.', 'Only genuine competent own review/IPD09 joint exact own decision incorporates denials with all original exact bindings/current validity before positive action.Same assistant/PASS is not competent independent review or R08 acceptance;no prior IPD09 approval of itself or actual delivery required.', 'I308 separately checks source units,excluded-card clauses,communication boundary,unknown state,forms and future-step clauses.No historical audit imported/executed,no I307 generator reproduction or genuine acceptance claimed.IPD11 split,original reentry/full A01,negative D5 state and deferred CE12 remain intact.'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),current_effect=rec['current_effect'],limitations=['No genuine own negative-scope review/accepted incorporation/authority decision obtained,IPD08 pending,SD01 active,no grant or delivery.', 'Own documentary checks/mutations not independent competent authority review or acceptance;all12 IPD/A01-A08/30 gates/E01-E05 pending,PJC115-R2 disabled,D5 open.', 'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.Publication global exit1/same37 historical findings,zero new configured patterns,not exhaustive/global security PASS.'],work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I308-audit.py',expected_result=STATUS,over400_lines_declared=True,reason='One IPD08 denied-action/documentary-scope review with separate source/clause/state controls,criteria,pins,preservation and mutations;no PR requested.',runtime_harness='N/A: own documentary JSON/Git/raw hashes/pointers/text/mutations and limited stdlib publication hygiene;no target/product/component or delivery boundary.'),publication=dict(commit_and_push_requested=True,publication_not_genuine_denial_acceptance_authority_grant_delivery_or_automatic_response_publication=True))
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1025'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)};assert len(preserved)==1030
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1030']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1345,preserved_published_files=1030,publication=publication_check(),findings=[],actual_attempts=0,IPD08_satisfied=False,IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
