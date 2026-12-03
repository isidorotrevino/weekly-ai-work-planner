#!/usr/bin/env python3
"""I331 action/attempt documentary preparation; no historical audit or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='0d12900f5f59f639c8dd351039b87b8dda6cbb0c'
PLAN=P+'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR=P+'D5-I303-IPD06-ACTION-ATTEMPT-LIMITS-CANDIDATE.json'
PRIOR_REVIEW=P+'D5-I304-I303-documentary-review.json'
LATEST=P+'D5-I330-I329-documentary-review.json'
OLD_SEAL=P+'D5-I330-integrity.json'
CANDIDATE=P+'D5-I331-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json'
CHECK=P+'D5-I331-preparation-check.json'
AUDIT=P+'D5-I331-audit.py'
SEAL=P+'D5-I331-integrity.json'
DOC='docs/design/D5-I331-IPD06-ACTION-ATTEMPT-EVIDENCE.md'
FILES={CANDIDATE,CHECK,AUDIT,SEAL,DOC}
PRIOR_FILES={LATEST,OLD_SEAL,P+'D5-I330-I329-source-reconstruction.json',P+'D5-I330-audit.py','docs/design/D5-I330-I329-IPD05-LOCAL-INTEGRITY-GENUINE-REVIEW.md'}
STATUS='PASS_STATIC_SOURCE_ONLY_I319_IPD06_ACTION_ATTEMPT_SCOPE_PREPARED_NO_ATTEMPT_APPROVAL_GRANT_OR_ADMISSION'
DEPENDENCY_FILES=[
 ('IPD03',2,P+'D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json',P+'D5-I326-I325-documentary-review.json'),
 ('IPD04',3,P+'D5-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json',P+'D5-I328-I327-documentary-review.json'),
 ('IPD05',4,P+'D5-I329-IPD05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE.json',P+'D5-I330-I329-documentary-review.json')]
EXTRA_CONTROLS=[
 'original_IPD03_IPD04_IPD05_material_dependencies_not_satisfied_flags_or_prior_IPD09_grant',
 'proposed_finite_mapping_not_approved_endpoint_list_no_new_prior_approval_or_actual_delivery_gate',
 'one_attempt_per_explicitly_approved_unique_endpoint_not_grant_or_known_total_ceiling',
 'endpoint_identity_and_attempt_unit_provider_transport_retries_require_genuine_own_sources_no_free_hidden_retries',
 'uncertain_partial_failed_expired_stop_further_action_new_exact_own_decision_not_retry_entitlement_or_count_reset',
 'no_attempt_counter_engine_scheduler_implementation_ledger_or_transport_guarantee_created',
 'known_local_payload_bytes_not_genuine_recipient_channel_content_scope_review_or_action_approval',
 'empty_templates_optional_for_first_legitimate_lead_not_new_entry_acceptance_phase']

def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)
def input_pins():return {**rd(P+'D5-I330-I329-source-reconstruction.json')['input_pins'],**{p:sha(p) for p in PRIOR_FILES}}

def payload():
    q=rd(REQUEST);note=q['exact_proposed_message']['exact_requirement'];raw=note['text'].encode('utf-8')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256']
    files=q['exact_proposed_attachments'];assert len(files)==8 and sum(f['bytes'] for f in files)==839704
    for f in files:assert f['whole_document'] is True and len((ROOT/f['path']).read_bytes())==f['bytes'] and sha(f['path'])==f['sha256']
    return q

def build():
    plan,prior,q=rd(PLAN),rd(PRIOR),payload();action=plan['evidence_actions'][5]
    dependencies=[]
    for identity,i,candidate,review in DEPENDENCY_FILES:
        dependencies.append(dict(id=identity,action_source=pin(PLAN,'/evidence_actions/'+str(i)),
          exact_action=plan['evidence_actions'][i],candidate_source=pin(candidate),documentary_review_source=pin(review),
          documentary_basis_not_genuine_review_approval_or_authority=True,
          exact_local_payload_available_only=identity=='IPD05',actual_genuine_scope_review_or_binding_approval=None,binding_satisfied=False))
    return dict(schema='d5.i331-ipd06-action-attempt-evidence-candidate.v1',increment='I331',date='2026-12-03',timezone='Europe/Madrid',base_commit=BASE,
      candidate_id='IPD319-06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE-01',status=STATUS,
      action_source=pin(PLAN,'/evidence_actions/5'),exact_action=action,original_unit_source=action['original_unit_source'],exact_original_unit=action['exact_original_unit'],
      original_request=pin(REQUEST),historical_candidate=pin(PRIOR),historical_documentary_review=pin(PRIOR_REVIEW),latest_review=pin(LATEST),input_pins=input_pins(),
      material_preparation_dependencies=action['original_material_dependencies'],material_dependencies=dependencies,
      exact_message=q['exact_proposed_message'],exact_files=q['exact_proposed_attachments'],payload_totals=prior['payload_totals'],
      original_action_limits=q['proposed_action_limits'],proposed_action_rule=prior['proposed_action_rule'],
      proposed_endpoint_action_template=prior['proposed_endpoint_action_template'],outcome_guidance=prior['outcome_guidance'],
      genuine_scope_review_template=prior['genuine_scope_review_template'],source_record_guide=plan['source_record_guide'],
      counting_scope_template=dict(actual_source_established_endpoint_identity_or_equivalence=None,
        actual_attempt_unit_and_provider_transport_retry_policy=None,actual_required_counting_transport_use_constraints=None,
        actual_genuine_own_review_scope_reasons_body=None,actual_counting_or_retry_scope_verified=False,
        optional_not_required_to_supply_first_legitimate_lead=True),
      actual_records=prior['actual_records'],actual_state={**prior['actual_state'],'actual_IPD06_completed':False,'actual_I319_genuine_action_performed':False},
      conditional_dispositions=plan['conditional_dispositions'],conditional_future_steps=prior['conditional_future_steps'],
      preserved_action_controls=prior['scope_controls'],first_genuine_input=plan['first_genuine_input'],access_controls=plan['access_controls'],
      preserved_requirements=plan['preserved_requirements'],inherited_plan_state=plan['actual_state'],
      scope_controls={**plan['scope_controls'],**{k:True for k in EXTRA_CONTROLS}},
      producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
      current_effect={**rd(LATEST)['current_effect'],'I319_IPD06_action_attempt_evidence_documentary_prepared':True},
      publication=dict(commit_and_push_requested=True,publication_not_genuine_scope_review_endpoint_approval_attempt_grant_contact_permission_or_acceptance=True))

def inspect(d):
    # Exact preparation contract/source/dependency/phase checks,not genuine independent sufficiency review.
    assert d==build(),'preparation contract changed'
    prior,plan,original,q=rd(PRIOR),rd(PLAN),rd(ORIGINAL),rd(REQUEST)
    assert d['material_preparation_dependencies']==['IPD03','IPD04','IPD05']
    assert d['exact_action']==plan['evidence_actions'][5] and d['exact_original_unit']==original['resolution_units'][5]==prior['exact_unit']
    assert rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    for dep,(identity,i,candidate,review) in zip(d['material_dependencies'],DEPENDENCY_FILES):
        assert dep['id']==identity and rd(review)['subject']==pin(candidate)
        assert rd(candidate)['exact_original_unit']==original['resolution_units'][i]
    assert d['exact_message']==prior['exact_message'] and d['exact_files']==prior['exact_files']
    assert d['original_action_limits']==q['proposed_action_limits']==prior['original_action_limits']
    rule=d['proposed_action_rule'];assert rule['max_attempts_per_explicitly_approved_unique_endpoint']==1
    assert rule['actual_unique_endpoint_count'] is None and rule['actual_total_approved_attempt_ceiling'] is None
    assert d['actual_state']['actual_attempt_count']==0 and type(d['actual_state']['actual_attempt_count']) is int
    assert len(d['outcome_guidance'])==8 and all(o['actual_event'] is None and o['actual_decision'] is None and o['action_or_retry_authorized'] is False for o in d['outcome_guidance'])
    assert len(d['actual_records'])==5 and not any(d['actual_records'].values())
    assert len(d['conditional_future_steps'])==5 and all(not s['performed'] and s['actual_result'] is None for s in d['conditional_future_steps'])
    assert len(d['preserved_action_controls'])==10 and all(d['preserved_action_controls'].values())
    assert len(d['preserved_requirements'])==17 and len(d['preserved_requirements']['preserved_critical_boundaries'])==18
    assert d['first_genuine_input']==original['first_genuine_input'] and d['access_controls']==original['access_controls']
    return dict(original_IPD06_actions=1,material_dependencies=3,max_attempts_per_approved_unique_endpoint=1,
      actual_unique_endpoint_count=None,actual_total_approved_attempt_ceiling=None,outcome_cases=8,
      conditional_future_steps=5,conditional_dispositions=4,empty_actual_lists=5,scope_controls=len(d['scope_controls']),preserved_action_controls=10,
      original_payload_raw_bytes=842209,input_pins=1460,preserved_published_files=1145,
      actual_attempt_count=0,actual_IPD06_satisfied=False,actual_IPD09_grant=False,actual_dispatch=False,D5_closed=False)

CASES=[]
for k in list(rd(PLAN)['scope_controls'])+EXTRA_CONTROLS:CASES.append((k,('scope_controls',k),False))
for k in rd(PRIOR)['scope_controls']:CASES.append((k,('preserved_action_controls',k),False))
for i in range(3):
    CASES.extend([('dependency_%d_satisfied'%i,('material_dependencies',i,'binding_satisfied'),True),
      ('dependency_%d_review_invented'%i,('material_dependencies',i,'actual_genuine_scope_review_or_binding_approval'),{} )])
for i in range(8):
    CASES.extend([('outcome_%d_event_invented'%i,('outcome_guidance',i,'actual_event'),{}),
      ('outcome_%d_retry_granted'%i,('outcome_guidance',i,'action_or_retry_authorized'),True)])
CASES.extend([
 ('wrong_action',('action_source','json_pointer'),'/evidence_actions/4'),
 ('dependencies_waived',('material_preparation_dependencies',),[]),
 ('prior_grant_dependency',('material_preparation_dependencies',),['IPD09']),
 ('two_attempts',('proposed_action_rule','max_attempts_per_explicitly_approved_unique_endpoint'),2),
 ('approved_list_invented',('proposed_action_rule','actual_approved_unique_endpoint_list'),[]),
 ('unique_count_zero',('proposed_action_rule','actual_unique_endpoint_count'),0),
 ('total_ceiling_invented',('proposed_action_rule','actual_total_approved_attempt_ceiling'),1),
 ('retries_free',('proposed_action_rule','no_assumption_provider_retries_are_free_outside_the_one_attempt_scope'),False),
 ('grant_first',('proposed_action_rule','no_prior_IPD09_grant_needed_for_documentary_preparation'),False),
 ('new_decision_as_grant',('proposed_action_rule','new_decision_required_not_a_grant_or_automatic_retry_entitlement'),False),
 ('template_endpoint_invented',('proposed_endpoint_action_template','proposed_exact_endpoint_and_channel'),'INVENTED'),
 ('template_approved',('proposed_endpoint_action_template','actual_endpoint_approval'),True),
 ('template_event_invented',('proposed_endpoint_action_template','actual_outcome_or_receipt'),{}),
 ('counting_scope_verified',('counting_scope_template','actual_counting_or_retry_scope_verified'),True),
 ('guide_mandatory',('counting_scope_template','optional_not_required_to_supply_first_legitimate_lead'),False),
 ('attempt_created',('actual_records','attempts'),[{}]),
 ('actual_attempt',('actual_state','actual_attempt_count'),1),
 ('IPD06_satisfied',('actual_state','actual_IPD06_satisfied'),True),
 ('genuine_action_performed',('actual_state','actual_I319_genuine_action_performed'),True),
 ('IPD09_grant',('actual_state','actual_IPD09_grant'),True),
 ('request_sent',('actual_state','request_sent'),True),
 ('payload_changed',('exact_files',),[]),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('inquiry_granted',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)])

def verify_pins(pins):
    assert len(pins)==1460
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def preparation_check(d):
    summary=inspect(d);rejected=[]
    for name,path,value in CASES:
        m=copy.deepcopy(d);node=m
        for k in path[:-1]:node=node[k]
        assert path[-1] in node
        node[path[-1]]=value
        try:inspect(m)
        except AssertionError:rejected.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return dict(schema='d5.i331-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/source/unit/dependency/action/outcome/phase/raw-byte checks,no historical audit execution or independent genuine scope/authority review.',
      publication_limit='Global exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.',current_effect=d['current_effect'])

def publication_check():
    baseline=rd(P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json')['publication_hygiene']['baseline_location_category_findings']
    result=subprocess.run(['python3','scripts/check-publication.py'],cwd=ROOT,text=True,capture_output=True)
    assert result.returncode==1 and [s.strip() for s in result.stdout.splitlines() if s.startswith('  ')]==baseline
    checker=runpy.run_path(str(ROOT/'scripts/check-publication.py'))
    for path in FILES:
        raw=(ROOT/path).read_bytes()
        assert checker['check_path'](path) is None and len(raw)<=checker['MAX_TEXT_BYTES'] and b'\0' not in raw
        content=raw.decode()
        assert all(not pattern.search(content) for _,pattern in checker['SECRET_PATTERNS']),path
        assert all(checker['PLACEHOLDERS'].search(m.group(1)) for m in checker['CREDENTIAL_ASSIGNMENT'].finditer(content)),path
    return dict(global_exit=1,unchanged_historical_findings=37,new_file_findings=0,global_PASS=False)

def main():
    d=rd(CANDIDATE);verify_pins(d['input_pins']);assert preparation_check(d)==rd(CHECK)
    old=rd(OLD_SEAL);preserved={**old['preserved_published1140'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1145 and seal['preserved_published1145']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==d['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,checks=inspect(d),rejected_mutations=len(CASES),publication=publication_check()),sort_keys=True))
if __name__=='__main__':main()
