#!/usr/bin/env python3
"""I307 source-only denied-action candidate; no target execution or genuine scope decision."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='99ed53b8a8a7647ddd5c5079055e3afb23e46cc4'
PLAN=P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REVIEW=P+'D5-I306-I305-documentary-review.json'
PRIOR_SEAL=P+'D5-I306-integrity.json'
PRIOR_FILES={REVIEW,PRIOR_SEAL,P+'D5-I306-I305-source-reconstruction.json',P+'D5-I306-audit.py','docs/design/D5-I306-I305-IPD07-WINDOW-CURRENTNESS-REVOCATION-REVIEW.md'}
CANDIDATE=P+'D5-I307-IPD08-DENIED-ACTIONS-CANDIDATE.json'
CHECK=P+'D5-I307-preparation-check.json'
AUDIT=P+'D5-I307-audit.py'
SEAL=P+'D5-I307-integrity.json'
DOC='docs/design/D5-I307-IPD08-DENIED-ACTIONS.md'
FILES={CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD08_DENIED_ACTIONS_CANDIDATE_PREPARED_NO_GENUINE_REVIEW_GRANT_OR_ACCEPTANCE_NOT_ADMITTED'
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)


CLAUSES=[('X01', 'roles_authority_scope', 'No nomination/enrollment,EA authority or scope adoption;documentary-contact permission not EA01/R06/R08 appointment,intake authority or full A01 acceptance.'), ('X02', 'intake_verification_acceptance', 'No operational intake,context/source/identity/authority verification or acceptance;ack/received/reference/hash/assistant PASS not genuine own review,independence or R08 decision.'), ('X03', 'external_inquiry_fetch_contact', 'No third-party inquiries,lookup/fetch/contact/discovery/private access from this candidate or communication scope;any separate route needs independent exact own faculty,actor,source,channel,purpose,data,cost/access scope,not the missing grant.'), ('X04', 'protocol_crypto_enrollment', 'No protocol codec/JCS/crypto/signing/keygen or enrollment from this scope;local documentary raw hashes/pins are not operational cryptographic/source-authenticity verification or authority.'), ('X05', 'execution_probes_configuration', 'No product/component execution,build/test/discovery/benchmark or platform/clock/CPU/IO/ledger/process/endpoint/replay/crash/restart probes,provision or configuration from documentary scope.'), ('X06', 'quotas_reserves_resource_faculty', 'No quota/reserve changes or resource/service guarantee from communication scope;both Readers/global costs/caps/guards/outputs remain intact,no free inputs/work or capacity/CPU/service900 proof.'), ('X07', 'responses_custody_publication', 'No automatic publication of responses/future evidence;private/personal material needs own custody,content and publication review/faculty,no automatic commit,new Reader input,ledger or intrinsic custody/backend.'), ('X08', 'closed_communication_and_ambiguity', 'Only original exact note/eight whole files and one attempt per explicitly approved unique endpoint in finite list if genuinely authorized;no implicit extra action/retry/followup/forward/recipient/channel/payload/response fetch,ambiguity or permission leak defers/revises affected scope without execution.')]
CONTROL_KEYS=['exact_I289_denied_actions_preserved_not_genuine_acceptance_or_decision', 'negative_clause_not_positive_faculty_or_IPD08_satisfaction', 'no_prior_IPD01_or_IPD09_approval_needed_to_prepare_existing_negative_scope', 'IPD09_joint_exact_genuine_decision_must_incorporate_denials_before_positive_action', 'own_competent_review_not_assistant_PASS_or_actor_independence', 'any_ambiguous_extra_action_or_permission_leak_defers_revises_affected_scope_no_execution_to_resolve', 'no_scope_transfer_or_implicit_later_stage_faculty', 'separately_authorized_external_route_not_created_by_this_candidate_or_missing_grant', 'legitimate_supplied_lead_or_gap_not_requires_DB01_or_IPD_grant', 'own_documentary_checks_and_authorized_Git_publication_not_product_crypto_verification_or_auto_response_publication', 'no_endpoint_actor_source_denial_reason_decision_or_receipt_fabricated', 'no_contact_lookup_fetch_private_access_credentials_provision_configuration_or_quota_change', 'IPD11_trace_rule_before_decision_actual_outcome_only_after_authorized_performed_delivery', 'no_new_gate_lot_RT_or_entry_acceptance_phase', 'changed_actor_source_body_scope_epoch_policy_validity_invalidates_affected_A01_A08_no_transfer_rebind', 'private_future_material_no_auto_commit_or_new_Reader_input', 'no_Reader_global_cost_capacity_CPU_or_service900_proof_or_free_inputs_work']
STEPS=[('P01', 'Carry exact I289 denied-actions requirement,I291 original no-admission/source controls and intended communication-only scope;existing negative material preparation needs no prior IPD01/IPD09 approval,no genuine denial acceptance claimed.'), ('P02', 'Map excluded actions to original scope and own source clauses,retaining unknowns;legitimate supplied lead/gap is distinct from separately authorized external inquiry,no lookup/contact/fetch or manufactured faculty to complete this candidate.'), ('P03', 'Genuine competent own-authority actor/operator/custodian reviews complete scope,exclusions and reasons for implicit later-stage faculty,unknown extra action or scope transfer;same assistant/negative clause/PASS not genuine review or R08 acceptance.'), ('P04', 'Only IPD09 joint exact genuine own decision incorporates denials with all required original bindings and current validity before positive documentary action;no prior grant of itself or actual delivery prerequisite,no automatic dispatch.'), ('P05', 'Ambiguous additional action or permission leak defers/revises affected scope under own authority,no execution to resolve it;changes invalidate affected A01-A08 before progress,no approval transfer/rebind or automatic retry/response publication,actual outcome only after separately authorized performed future delivery.')]
def build_candidate():
    q,r,review=rd(AUTH_REQUEST),rd(RESOLUTION_PLAN),rd(REVIEW)
    return dict(schema='d5.i307-ipd08-denied-actions-candidate.v1',increment='I307',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,candidate_id='IPD08-DENIED-ACTIONS-CANDIDATE-01',status=STATUS,
        unit_source=pin(RESOLUTION_PLAN,'/resolution_units/7'),exact_unit=copy.deepcopy(r['resolution_units'][7]),requirement_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/7'),exact_requirement=copy.deepcopy(q['authorization_binding_requirements'][7]),latest_review=pin(REVIEW),
        input_pins={**rd(P+'D5-I306-I305-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},material_preparation_dependencies=[],
        excluded_action_cards=[dict(id=key,topic=topic,source=pin(AUTH_REQUEST,'/authorization_binding_requirements/7'),proposed_negative_scope=text,actual_own_review=None,actually_accepted_or_incorporated_in_genuine_decision=False) for key,topic,text in CLAUSES],
        original_communication_scope=dict(exact_message_source=pin(AUTH_REQUEST,'/exact_proposed_message'),exact_whole_file_list_source=pin(AUTH_REQUEST,'/exact_proposed_attachments'),original_action_limits=copy.deepcopy(q['proposed_action_limits']),future_decision_boundary=copy.deepcopy(q['future_decision'])),
        genuine_review_template=dict(actual_reviewer_operator_custodian_identity_eligibility_and_own_faculty=None,complete_sources_reviewed=[],exact_scope_exclusions_implicit_faculty_extra_action_transfer_reconciliation_and_reasons=None,review_body_locator_bytes_digest_provenance=None,actual_genuine_review_or_decision_created=False),
        ambiguity_template=dict(actual_ambiguous_extra_action_or_permission_leak=None,affected_source_actor_scope_and_own_review_basis=None,reasoned_deferral_or_revision_under_own_authority=None,actual_reasoned_decision=None,execution_to_resolve_authorized=False),
        actual_records=dict(genuine_scope_reviews=[],reasoned_decisions=[],accepted_denial_incorporations=[],gaps_or_changes=[],attempts=[],outcomes_or_receipts=[]),
        actual_state=dict(original_negative_scope_locally_available=True,actual_actor_faculty_operator_or_custodian=None,actual_genuine_own_review=None,actual_denial_acceptance_or_incorporation_decision=None,actual_extra_action_or_leak_review=None,actual_external_genuine_evidence_inventory=None,actual_IPD08_satisfied=False,actual_I291_unit_performed_or_completed=False,actual_IPD09_grant=False,actual_attempt_count=0,request_sent=False,handoff_sent=False,SD01_active=True),
        conditional_future_steps=[dict(id=key,conditional_action=text,performed=False,actual_result=None) for key,text in STEPS],scope_controls={key:True for key in CONTROL_KEYS},
        preserved_plan={key:copy.deepcopy(r[key]) for key in ['completion_boundary','conditional_outcome_split','order_semantics','preserved_request']},
        first_genuine_input=copy.deepcopy(r['first_genuine_input']),access_controls=copy.deepcopy(r['access_controls']),preserved_request_delivery=copy.deepcopy(r['preserved_request_delivery']),preserved_request_stop_rules=copy.deepcopy(r['preserved_request_stop_rules']),preserved_critical_boundaries=copy.deepcopy(r['preserved_critical_boundaries']),inherited_boundaries=copy.deepcopy(r['inherited_boundaries']),
        current_effect={**review['current_effect'],'IPD08_denied_actions_candidate_documentary_prepared':True},producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),publication=dict(commit_and_push_requested=True,publication_not_genuine_denial_review_scope_acceptance_authority_grant_delivery_or_automatic_response_publication=True))
def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary excluded-action contract'
    assert d['exact_unit']['id']=='IPD08' and d['exact_unit']['material_preparation_dependencies']==[] and d['material_preparation_dependencies']==[]
    assert len(d['input_pins'])==1340 and len(d['excluded_action_cards'])==8 and len(d['scope_controls'])==17
    assert all(row['actual_own_review'] is None and row['actually_accepted_or_incorporated_in_genuine_decision'] is False for row in d['excluded_action_cards'])
    assert all(v==[] for v in d['actual_records'].values()) and len(d['preserved_critical_boundaries'])==18
    assert d['actual_state']['original_negative_scope_locally_available'] is True and d['actual_state']['actual_attempt_count']==0
CASES=[]
def case(name,path,value):CASES.append((name,path,value))
case('wrong_unit',('unit_source','json_pointer'),'/resolution_units/6')
case('source_requirement_satisfied',('exact_requirement','satisfied'),True)
case('denial_requirement_removed',('exact_requirement','requirement'),'INVENTED')
case('prior_grant_dependency_added',('material_preparation_dependencies',),['IPD09'])
for i in range(8):
    case('excluded_action_%d_removed'%i,('excluded_action_cards',i,'proposed_negative_scope'),'INVENTED')
    case('excluded_action_%d_accepted'%i,('excluded_action_cards',i,'actually_accepted_or_incorporated_in_genuine_decision'),True)
case('retry_allowed',('original_communication_scope','original_action_limits','automatic_retry'),True)
case('grant_created_in_original',('original_communication_scope','future_decision_boundary','actual_genuine_grant'),True)
case('future_decision_scope_waived',('original_communication_scope','future_decision_boundary','all_original_scope_material_bindings_and_own_current_validity_required_before_any_positive_decision'),False)
case('reviewer_invented',('genuine_review_template','actual_reviewer_operator_custodian_identity_eligibility_and_own_faculty'),'INVENTED')
case('review_created',('genuine_review_template','actual_genuine_review_or_decision_created'),True)
case('leak_execution_allowed',('ambiguity_template','execution_to_resolve_authorized'),True)
case('leak_reason_invented',('ambiguity_template','reasoned_deferral_or_revision_under_own_authority'),'INVENTED')
case('genuine_denial_acceptance_created',('actual_records','accepted_denial_incorporations'),[{}])
for key in ['actual_actor_faculty_operator_or_custodian','actual_denial_acceptance_or_incorporation_decision','actual_extra_action_or_leak_review','actual_external_genuine_evidence_inventory']:case(key,('actual_state',key),0)
for key in ['actual_IPD08_satisfied','actual_I291_unit_performed_or_completed','actual_IPD09_grant','request_sent','handoff_sent']:case(key,('actual_state',key),True)
case('attempt_made',('actual_state','actual_attempt_count'),1)
for key in CONTROL_KEYS:case(key,('scope_controls',key),False)
case('future_step_performed',('conditional_future_steps',2,'performed'),True)
case('own_review_rule_removed',('conditional_future_steps',2,'conditional_action'),'INVENTED')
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
    return dict(schema='d5.i307-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),checks=[
        'Exact I291 IPD08/I289 denied-actions requirement and latest I306 review retained,no material preparation or prior-grant dependencies invented.',
        'Eight excluded-action cards retain no roles/EA/adoption,intake/verification/acceptance,external inquiry/fetch/contact,protocol crypto,execution/probes/configuration,quota/reserve changes or automatic response publication.',
        'Original communication message/eight-file source pointers,action limits and future-decision boundary retained,no positive faculty from negative clauses.',
        'Local negative scope available distinct from genuine own review/acceptance/incorporation in IPD09;empty templates/lists and five future steps unperformed.',
        'Ambiguous extra action or permission leak defers/revises affected scope under own authority,no execution to resolve;no invented actor/source/denial/reason/decision/event.',
        'Legitimate supplied lead/gap distinct from independent exact external-route authority;no lookup/contact/fetch/private access from this plan or missing grant.',
        'Own local documentary checks and explicitly authorized Git publication distinct from target/protocol verification or automatic publication of replies/private evidence.',
        'IPD11 rule/event split,first genuine input/reentry/full A01/namespace/exclusions/deferred CE12/negative state retained,no new gate/lot/RT/entry phase.',
        '1340 input pins base-verified and1025 published files preserved,template/mutation consistency not independent semantic review or genuine authority acceptance.'],counts=dict(material_dependencies=0,excluded_action_cards=8,scope_controls=17,future_steps=5,empty_actual_lists=6,actual_attempts=0,input_pins=1340,preserved_published_files=1025),rejection_checks=results,current_effect=d['current_effect'],limitations=[
        'Negative scope prepared,not genuinely reviewed/accepted/incorporated into exact own decision;IPD08 pending,SD01 active,no IPD09 grant/delivery.',
        'Same assistant exact-template check and mutations are documentary preparation controls,not competent independent review or genuine denial acceptance.',
        'Global publication exit1/same37 historical findings,zero new configured patterns,not exhaustive/global security PASS.'],runtime_harness='N/A: own documentary JSON/Git/hash checks and mutations plus limited stdlib publication hygiene;no target/product/component boundary.',rollback_files=sorted(FILES),over400_lines_declared=True,overage_reason='One IPD08 exact excluded-action scope candidate with source pins,explicit own-review and ambiguity boundaries,preservation and checks;no PR requested.')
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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published1020'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==1025
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1025']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,material_dependencies=0,excluded_action_cards=8,scope_controls=17,future_steps=5,rejections=len(CASES),input_pins=1340,preserved_published_files=1025,publication=publication_check(),IPD08_satisfied=False,IPD09_grant=False,actual_attempts=0,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
