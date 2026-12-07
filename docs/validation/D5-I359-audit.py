#!/usr/bin/env python3
"""I359 action/attempt documentary preparation; no historical audit or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='b59a05ce1423105bf4bbc3380b9897f4e6bd5c37'
PLAN=P+'D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE.json'
ORIGINAL_PLAN=P+'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR=P+'D5-I331-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json'
PRIOR_REVIEW=P+'D5-I332-I331-documentary-review.json'
LATEST=P+'D5-I358-I357-documentary-review.json'
OLD_SEAL=P+'D5-I358-integrity.json'
CANDIDATE=P+'D5-I359-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json'
CHECK=P+'D5-I359-preparation-check.json'
AUDIT=P+'D5-I359-audit.py'
SEAL=P+'D5-I359-integrity.json'
DOC='docs/design/D5-I359-IPD06-ACTION-ATTEMPT-EVIDENCE.md'
FILES={CANDIDATE,CHECK,AUDIT,SEAL,DOC}
PRIOR_FILES={LATEST,OLD_SEAL,P+'D5-I358-I357-source-reconstruction.json',P+'D5-I358-audit.py','docs/design/D5-I358-I357-IPD05-LOCAL-INTEGRITY-GENUINE-REVIEW.md'}
STATUS='PASS_STATIC_SOURCE_ONLY_I347_IPD06_ACTION_ATTEMPT_SCOPE_PREPARED_NO_ATTEMPT_APPROVAL_GRANT_OR_ADMISSION'
DEPENDENCY_FILES=[
 ('IPD03',2,P+'D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json',P+'D5-I326-I325-documentary-review.json'),
 ('IPD04',3,P+'D5-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json',P+'D5-I328-I327-documentary-review.json'),
 ('IPD05',4,P+'D5-I329-IPD05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE.json',P+'D5-I330-I329-documentary-review.json')]
CURRENT_DEPENDENCY_FILES=[
 ('IPD03',2,P+'D5-I353-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json',P+'D5-I354-I353-documentary-review.json'),
 ('IPD04',3,P+'D5-I355-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json',P+'D5-I356-I355-documentary-review.json'),
 ('IPD05',4,P+'D5-I357-IPD05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE.json',P+'D5-I358-I357-documentary-review.json')]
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
def input_pins():return {**rd(P+'D5-I358-I357-source-reconstruction.json')['input_pins'],**{p:sha(p) for p in PRIOR_FILES}}

def pointers(node):
    if isinstance(node,dict):
        if {'path','sha256','json_pointer'} <= node.keys():
            assert sha(node['path'])==node['sha256']
            value=rd(node['path'])
            for token in node['json_pointer'].split('/')[1:]:
                token=token.replace('~1','/').replace('~0','~')
                value=value[int(token)] if isinstance(value,list) else value[token]
        for value in node.values():pointers(value)
    elif isinstance(node,list):
        for value in node:pointers(value)


def payload():
    q=rd(REQUEST);note=q['exact_proposed_message']['exact_requirement'];raw=note['text'].encode('utf-8')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256']
    files=q['exact_proposed_attachments'];assert len(files)==8 and sum(f['bytes'] for f in files)==839704
    for f in files:assert f['whole_document'] is True and len((ROOT/f['path']).read_bytes())==f['bytes'] and sha(f['path'])==f['sha256']
    return q

def build():
    plan,prior,q=rd(PLAN),rd(PRIOR),payload();task=plan['acquisition_tasks'][5];action=task['exact_original_action']
    dependencies=[]
    for dep,(identity,i,candidate,review) in zip(prior['material_dependencies'],CURRENT_DEPENDENCY_FILES):
        dependencies.append({**dep,'current_task_source':pin(PLAN,'/acquisition_tasks/'+str(i)),
            'current_candidate_source':pin(candidate),'current_documentary_review_source':pin(review)})
    return dict(schema='d5.i359-ipd06-action-attempt-evidence-candidate.v1',increment='I359',date='2026-12-07',timezone='Europe/Madrid',base_commit=BASE,
      candidate_id='IPD347-06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE-01',status=STATUS,
      task_source=pin(PLAN,'/acquisition_tasks/5'),exact_acquisition_task=task,
      conditional_genuine_work=task['conditional_genuine_work'],
      expected_material_or_own_review_output=task['expected_material_or_own_review_output'],
      action_source=task['action_source'],exact_action=action,original_unit_source=action['original_unit_source'],exact_original_unit=action['exact_original_unit'],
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
      actual_records=prior['actual_records'],actual_state={**prior['actual_state'],'actual_IPD06_completed':False,'actual_I319_genuine_action_performed':False,
        'actual_I347_task_performed':False,'actual_I347_task_completed':False,'actual_genuine_material_received':False},
      conditional_dispositions=plan['conditional_dispositions'],conditional_future_steps=prior['conditional_future_steps'],
      preserved_action_controls=prior['preserved_action_controls'],
      preserved_evidence_controls=prior['scope_controls'],
      first_material_packet=plan['first_material_packet'],execution_authorized_by_candidate=False,first_genuine_input=plan['first_genuine_input'],access_controls=plan['access_controls'],
      preserved_requirements=plan['preserved_requirements'],inherited_plan_state=plan['actual_state'],
      scope_controls={**plan['scope_controls'],**{k:True for k in EXTRA_CONTROLS}},
      producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
      current_effect={**rd(LATEST)['current_effect'],'I347_IPD06_action_attempt_evidence_documentary_prepared':True},
      publication=dict(commit_and_push_requested=True,publication_not_genuine_scope_review_endpoint_approval_attempt_grant_contact_permission_or_acceptance=True))

def inspect(d):
    # Exact preparation contract/source/dependency/phase checks,not genuine independent sufficiency review.
    assert d==build(),'preparation contract changed'
    prior,plan,original,q=rd(PRIOR),rd(PLAN),rd(ORIGINAL),rd(REQUEST)
    task=plan['acquisition_tasks'][5]
    assert d['task_source']==pin(PLAN,'/acquisition_tasks/5') and d['exact_acquisition_task']==task
    assert d['material_preparation_dependencies']==task['original_material_dependencies']==['IPD03','IPD04','IPD05']
    assert d['exact_action']==task['exact_original_action']==rd(ORIGINAL_PLAN)['evidence_actions'][5]==prior['exact_action']
    assert d['exact_original_unit']==original['resolution_units'][5]==prior['exact_original_unit']
    assert d['exact_original_unit']['exact_requirement']==q['authorization_binding_requirements'][5]
    assert d['conditional_genuine_work']==task['conditional_genuine_work']
    assert d['expected_material_or_own_review_output']==task['expected_material_or_own_review_output']
    assert rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    assert rd(LATEST)['subject']==pin(P+'D5-I357-IPD05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE.json')
    assert len(d['material_dependencies'])==3
    for dep,old,(identity,i,candidate,review) in zip(d['material_dependencies'],prior['material_dependencies'],CURRENT_DEPENDENCY_FILES):
        assert dep['id']==identity and rd(review)['subject']==pin(candidate)
        assert rd(candidate)['exact_original_unit']==original['resolution_units'][i]
        assert dep=={**old,'current_task_source':pin(PLAN,'/acquisition_tasks/'+str(i)),
            'current_candidate_source':pin(candidate),'current_documentary_review_source':pin(review)}
        assert dep['actual_genuine_scope_review_or_binding_approval'] is None and dep['binding_satisfied'] is False
        assert dep['exact_local_payload_available_only'] is (identity=='IPD05')
    assert d['preserved_evidence_controls']==prior['scope_controls'] and len(d['preserved_evidence_controls'])==31
    assert all(v is True for v in d['preserved_evidence_controls'].values())
    assert d['first_material_packet']==plan['first_material_packet']
    assert d['execution_authorized_by_candidate'] is False
    state=d['actual_state']
    assert state['actual_I347_task_performed'] is False and state['actual_I347_task_completed'] is False
    assert state['actual_genuine_material_received'] is False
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
      conditional_future_steps=5,conditional_dispositions=4,empty_actual_lists=5,scope_controls=len(d['scope_controls']),preserved_action_controls=10,preserved_evidence_controls=31,
      actual_I347_task_performed=False,actual_genuine_material_received=False,
      original_payload_raw_bytes=842209,input_pins=1600,preserved_published_files=1285,
      actual_attempt_count=0,actual_IPD06_satisfied=False,actual_IPD09_grant=False,actual_dispatch=False,D5_closed=False)

CASES=[]
for k in list(rd(PLAN)['scope_controls'])+EXTRA_CONTROLS:CASES.append((k,('scope_controls',k),False))
for k in rd(PRIOR)['preserved_action_controls']:CASES.append((k,('preserved_action_controls',k),False))
for k in rd(PRIOR)['scope_controls']:CASES.append((k,('preserved_evidence_controls',k),False))
for i in range(3):
    CASES.extend([('dependency_%d_satisfied'%i,('material_dependencies',i,'binding_satisfied'),True),
      ('dependency_%d_review_invented'%i,('material_dependencies',i,'actual_genuine_scope_review_or_binding_approval'),{} )])
for i in range(8):
    CASES.extend([('outcome_%d_event_invented'%i,('outcome_guidance',i,'actual_event'),{}),
      ('outcome_%d_retry_granted'%i,('outcome_guidance',i,'action_or_retry_authorized'),True)])
for i in range(3):
    CASES.append(('dependency_%d_task_wrong'%i,('material_dependencies',i,'current_task_source','json_pointer'),'/acquisition_tasks/5'))
for i in range(8):
    CASES.append(('outcome_%d_decision_invented'%i,('outcome_guidance',i,'actual_decision'),{}))
for key,value in rd(PRIOR)['actual_state'].items():
    CASES.append(('state_'+key,('actual_state',key),
                  1 if type(value) is int else not value if type(value) is bool else 'INVENTED'))
for key in rd(PRIOR)['actual_records']:
    CASES.append(('records_'+key,('actual_records',key),[{}]))
for key,value in rd(PRIOR)['proposed_action_rule'].items():
    CASES.append(('action_rule_'+key,('proposed_action_rule',key),
                 2 if type(value) is int else not value if type(value) is bool else 'INVENTED'))
CASES.extend([
 ('wrong_task',('task_source','json_pointer'),'/acquisition_tasks/4'),
 ('I347_work_performed',('actual_state','actual_I347_task_performed'),True),
 ('I347_work_completed',('actual_state','actual_I347_task_completed'),True),
 ('genuine_material_received',('actual_state','actual_genuine_material_received'),True),
 ('execution_granted',('execution_authorized_by_candidate',),True),
 ('first_lead_needs_full_proof',('first_material_packet','identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead'),False),
 ('external_inquiry_granted',('first_material_packet','actual_external_inquiry_authorized'),True)
])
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
    assert len(pins)==1600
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
    return dict(schema='d5.i359-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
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
    d=rd(CANDIDATE);pointers(d);verify_pins(d['input_pins']);assert preparation_check(d)==rd(CHECK)
    old=rd(OLD_SEAL);preserved={**old['preserved_published1280'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1285 and seal['preserved_published1285']==preserved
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
