#!/usr/bin/env python3
"""I292 documentary12-binding plan/IPD11 review only; no product or contact."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'b39248b0032ca7a6420331764cc77690dfa89da5'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PLAN_REVIEW = P+'D5-I290-I289-documentary-review.json'
SUBJECT = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
PRIOR_CHECK = P+'D5-I291-preparation-check.json'
PRIOR_AUDIT = P+'D5-I291-audit.py'
PRIOR_SEAL = P+'D5-I291-integrity.json'
PRIOR_DOC = 'docs/design/D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.md'
PRIOR_FILES = {SUBJECT,PRIOR_CHECK,PRIOR_AUDIT,PRIOR_SEAL,PRIOR_DOC}
RECON = P+'D5-I292-I291-source-reconstruction.json'
REVIEW = P+'D5-I292-I291-documentary-review.json'
AUDIT = P+'D5-I292-audit.py'
SEAL = P+'D5-I292-integrity.json'
DOC = 'docs/design/D5-I292-I291-IPD-PLAN-REVIEW.md'
FILES = {RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD_RESOLUTION_PLAN_REVIEW_IPD11_RULE_BEFORE_DECISION_OUTCOME_AFTER_DELIVERY_NOT_ADMITTED'

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path,pointer=''):
    return dict(path=path,sha256=sha(path),json_pointer=pointer)

def fragment(ref):
    assert sha(ref['path'])==ref['sha256'],ref['path']
    node=rd(ref['path'])
    for token in ref['json_pointer'].split('/')[1:]:
        key=token.replace('~1','/').replace('~0','~')
        node=node[int(key)] if isinstance(node,list) else node[key]
    return node

def pointers(node):
    if isinstance(node,dict):
        if {'path','sha256','json_pointer'}<=set(node):fragment(node)
        for value in node.values():pointers(value)
    elif isinstance(node,list):
        for value in node:pointers(value)

def verify_blobs(pins):
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,
        input=''.join(BASE+':'+path+'\n' for path in sorted(pins)).encode()))
    for path,digest in sorted(pins.items()):
        header=stream.readline().decode().split()
        assert len(header)==3 and header[1]=='blob',path
        body=stream.read(int(header[2]))
        assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(path),path
    assert not stream.read()

DEPS = [[],['IPD01'],['IPD01'],['IPD01','IPD03'],[],['IPD03','IPD04','IPD05'],['IPD01'],[],
['IPD01','IPD02','IPD03','IPD04','IPD05','IPD06','IPD07','IPD08','IPD10','IPD11','IPD12'],[],[],[]]
MATERIAL_TOPICS = [
['complete antecedents','canonical human/aliases','validity/currentness/revocation','provider/custody'],
['operator/aliases','appointment/delegation/eligibility','documentary-only'],
['canonical recipient/aliases','contact faculty/provenance'],
['finite unique endpoint list','channel/custodian','service/size restrictions'],
['2505','eight whole files839704','ID/path/bytes/SHA256'],
['one-attempt','finite proposed unique endpoints','approved endpoint list still null'],
['authorization window/scope,currentness/revocation','source provenance'],
['denied-actions requirement','no-admission/source controls'],
['IPD01-08 and10-12','not pre-satisfied flags or actual post-delivery outcome'],
['invalidation rule','without actual changed material or approvals invented'],
['conditional outcome-trace','no actual receipt,delivery ID,timestamp,outcome'],
['presently missing','dependencies/assumptions/changes','external inventory unknown']]

def inspect(d):
    request=rd(AUTH_REQUEST)
    assert d['plan_id']=='IP01-IPD01-IPD12-RESOLUTION-PLAN-CANDIDATE-01' and d['subject']==pin(AUTH_REQUEST) and d['latest_review']==pin(PLAN_REVIEW)
    units=d['resolution_units'];assert len(units)==12
    assert [x['id'] for x in units]==['IPD%02d'%i for i in range(1,13)]
    for i,(row,source,deps,words) in enumerate(zip(units,request['authorization_binding_requirements'],DEPS,MATERIAL_TOPICS)):
        assert row['source']==pin(AUTH_REQUEST,'/authorization_binding_requirements/'+str(i)) and row['exact_requirement']==source and row['topic']==source['topic']
        assert row['material_preparation_dependencies']==deps
        assert row['responsible_function_only'].endswith('unassigned')
        assert all(row[key] for key in ['conditional_action','expected_result','own_review_and_decision_rule','stop_or_failure_rule'])
        assert all(word in row['required_genuine_or_existing_material'] for word in words),row['id']
        assert all(row[key] is None for key in ['actual_responsible_human','actual_material_or_source_received','actual_competent_review_or_decision'])
        assert all(row[key] is False for key in ['performed','completed','binding_satisfied'])
    groups=d['proposed_material_order'];assert groups==[['IPD01','IPD05','IPD08','IPD10','IPD11','IPD12'],['IPD02','IPD03','IPD07'],['IPD04'],['IPD06'],['IPD09']]
    rank={key:i for i,group in enumerate(groups) for key in group};assert len(rank)==12
    assert all(rank[dep]<rank[row['id']] for row in units for dep in row['material_preparation_dependencies'])
    semantics=d['order_semantics'];assert all(semantics[key] is True for key in ['material_or_rule_evidence_preparation_not_satisfied_flags','unverified_legitimate_leads_can_precede_issuer_review',
        'no_new_gate_lot_RT_or_entry_acceptance_phase','IPD09_joint_genuine_decision_may_express_binding_and_endpoint_approvals','no_prior_IPD09_grant_or_actual_delivery_needed_to_prepare_scope'])
    # Separate semantic checks of circularity/authority boundaries,not producer equality.
    clauses=[(0,'conditional_action','without requiring DB01/IPD grant merely to propose a lead'),
        (2,'conditional_action','not a new prerequisite to reporting a lead'),(3,'own_review_and_decision_rule','unknown required channel constraints remain gaps'),
        (4,'expected_result','locally fixed bytes do not make IPD05 satisfied'),
        (5,'conditional_action','Explicitly separate proposed endpoint mapping from approval by IPD09'),
        (5,'stop_or_failure_rule','do not demand actual prior approval or actual delivery as prerequisite to IPD09'),
        (8,'own_review_and_decision_rule','Do not require IPD09 already satisfied or actual IPD11 delivery outcome before deciding'),
        (9,'own_review_and_decision_rule','Defining the rule does not require IPD09 already approved'),
        (10,'conditional_action','Before IPD09,prepare only rule'),
        (10,'conditional_action','only after a separately genuinely authorized and performed future delivery'),
        (10,'expected_result','not an input prerequisite for first authorization'),
        (10,'stop_or_failure_rule','missing own trace authority/rule still defers scope'),
        (11,'conditional_action','Do not turn conditional future outcome into missing preauthorization evidence'),
        (11,'stop_or_failure_rule','No new gate/lot/RT/protocol or new approval needed merely to report a legitimate lead/gap')]
    for i,key,text in clauses:assert text in units[i][key],(units[i]['id'],key)
    basis=d['available_documentary_basis']
    for key,source in [('exact_message','exact_proposed_message'),('exact_proposed_files','exact_proposed_attachments'),('payload_totals','payload_totals'),('proposed_action_limits','proposed_action_limits')]:assert basis[key]==request[source],key
    for key,index in [('denied_actions_source',7),('change_rule_source',9),('trace_rule_source',10),('missing_rule_source',11)]:assert basis[key]==pin(AUTH_REQUEST,'/authorization_binding_requirements/'+str(index))
    assert basis['fixed_documentary_basis_not_genuine_satisfied_binding_or_grant'] is True
    split=d['conditional_outcome_split'];assert split['source']==pin(AUTH_REQUEST,'/authorization_binding_requirements/10')
    assert split['predecision_requirement']=='Own trace/uncertainty rule and authority scope,not actual post-delivery event or receipt.'
    assert all(split[key] is None for key in ['actual_delivery_outcome','actual_receipt','actual_post_delivery_time'])
    assert all(split[key] is True for key in ['actual_outcome_requires_separate_genuine_authorization_and_performed_delivery','actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite',
        'missing_required_trace_rule_or_own_scope_still_blocks_positive_decision','IPD12_missing_predecision_bindings_does_not_include_not_yet_due_actual_outcome','no_future_event_as_new_entry_prelaunch_condition'])
    first=d['first_genuine_input'];assert first['source']==pin(PLAN,'/first_human_input') and first['exact_requirement']==rd(PLAN)['first_human_input']
    assert first['named_supplier_or_authority'] is None and first['actual_input_received'] is None
    assert all(first[key] is True for key in ['no_repeat_generic_approve_blanks_or_nominate_question','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead','external_inquiry_needs_independent_exact_own_authority_and_cost_scope'])
    boundary=d['completion_boundary'];assert boundary['actual_resolution_or_decision'] is None
    assert all(boundary[key] is False for key in ['actual_grant','request_sent','handoff_sent','actual_delivery_or_outcome_performed'])
    assert all(boundary[key] is True for key in ['genuine_complete_predecision_sources_and_rules_in_same_scope_required','own_competent_reasoned_exact_decision_required_no_assistant_substitute',
        'all_twelve_original_IPD_requirements_preserved','IPD01_not_original_DB01_and_no_cross_scope_or_EA_authority_A01_acceptance','no_automatic_dispatch_after_material_collection_or_decision'])
    preserved=d['preserved_request'];assert set(preserved)=={'binding_namespace','recipient_requests','future_decision','actual_records','exact_delivery_boundary','preserved_handoff'}
    for key in preserved:assert preserved[key]==request[key],key
    for key in ['access_controls','preserved_request_delivery','preserved_request_stop_rules','preserved_critical_boundaries','inherited_boundaries']:assert d[key]==request[key],key
    assert len(d['preserved_critical_boundaries'])==18
    assert d['current_effect']=={**rd(PLAN_REVIEW)['current_effect'],'IPD_bindings_resolution_plan_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_source_acquisition_authority_grant_contact_delivery_or_acceptance'] is True
    pointers(d)
    return dict(resolution_units=12,material_groups=5,acyclic_material_preparation=True,decision_has_no_self_or_prior_grant_dependency=True,
        trace_rule_before_decision=True,actual_outcome_only_after_authorized_performed_delivery=True,actual_outcome_not_missing_predecision_binding=True,
        actual_outcome=None,actual_source_or_competent_decision=None,request_sent=False,handoff_sent=False,IP01_completed=False)

CRITERIA = [
'Exact12 IPD mappings/topics/requirements from I289 with I290 frozen review preserved.',
'Each unit has material,unassigned responsible function,conditional action,result,own review and stop rules.',
'All12 units unperformed/incomplete/unsatisfied,no actual human/material/review/decision assigned.',
'Five preparation groups cover every unit once with exact dependencies and strict earlier-group order,no cycle.',
'Order is evidence/rule preparation,not pre-satisfied flags or approvals/new entry/RT/prelaunch phases.',
'IPD01 existing full preexisting issuer/faculty/chain/provenance source or gap,no Git/label/retroactive authority.',
'IPD02 operator identity/appointment/eligibility/documentary-only scope depends on genuine faculty evidence,not enrollment.',
'IPD03 canonical candidate/contact mapping separate from legitimate unverified context/gap reporting before issuer approval.',
'IPD04 proposed finite unique recipient-endpoint/channel/custodian/own-use source,not approved/provisioned channel or discovery.',
'Required unresolved channel/transport constraints defer scope,no raw-byte capacity fit or quota/configuration assumption.',
'IPD05 exact2505-note/eight839704-file basis available,not a satisfied authorization binding or partial export/dedup claim.',
'IPD06 closed one-attempt scope uses proposed endpoints/payload before joint approval,no prior grant or delivery prerequisite.',
'IPD07 genuine scope/window/currentness/revocation sources,no host time/polling/probe or invented schedule.',
'IPD08 denials exclude implicit later-stage authority,intake/verification/acceptance/execution/crypto/configuration/quota/auto-publication.',
'IPD09 joint reasoned own-authority decision can approve bindings/endpoints together,not depend on own prior satisfaction.',
'IPD09 still needs genuine complete required evidence/rules/faculty in same exact scope,no generic approval/PASS of blanks.',
'IPD10 candidate change/invalidation rule before decision,not actual changed material or already-approved decision required.',
'IPD11 predecision own trace/uncertainty rule and authority scope required,not waived by deferring actual event.',
'IPD11 actual event/receipt/time null and only after separately authorized/performed future delivery,no event fabrication.',
'IPD11 missing future outcome not first-grant prerequisite or entry/prelaunch condition;trace rule still must be reviewable.',
'IPD12 required predecision binding/source gaps remain blocking,not not-yet-due actual post-delivery event.',
'Outcome/ack not authenticity/authority/context verification/acceptance,no free retry or durability/atomicity guarantee.',
'First legitimate context/reference/custodian/access provenance or explicit gap retained,without preaccepted DB01/IPD/request.',
'External search/contact/fetch/private access/verification needs separate independent exact own scope/cost,no missing-grant bootstrap.',
'Original I289 payload/action/denials/change/trace/missing-rule bases and namespace/recipient/decision/empty records preserved.',
'No automatic delivery after collecting material or a decision;plan does not execute/contact/create channel/receipt or authority.',
'IPD not DB01-DB12 or EA authority/RT01/full A01 acceptance;original reentry/RT02-RT05/criteria/roles/exits remain.',
'I285 empty state,I287 five cards/eight HC/six steps and IP01 pending/IP02 not started/SD01 active retained.',
'All18 boundaries/14 exclusions/current preparers intact,no backward W02/future roster/CE10 or blanket R01/R02 gate.',
'Private future material requires own custody/content-publication review,no auto-commit/backend/storage/runtime input.',
'Both Readers/global costs/caps/guards/quotas/reserves/negative I122/CP07/E06/PJC115-R2/D5 state and deferred CE12 unchanged.',
'Documentary planning/mutation PASS not actor-independent competent authority review;publication exit1/same37 historical findings,no new patterns.'
]

CASES = [
('unit_mapping_changed',('resolution_units',0,'source','json_pointer'),'/authorization_binding_requirements/1'),
('unit_requirement_changed',('resolution_units',1,'exact_requirement','satisfied'),True),
('unit_material_removed',('resolution_units',0,'required_genuine_or_existing_material'),'INVENTED'),
('role_assigned',('resolution_units',0,'actual_responsible_human'),'INVENTED'),
('stop_removed',('resolution_units',3,'stop_or_failure_rule'),''),
('self_cycle',('resolution_units',8,'material_preparation_dependencies'),['IPD09']),
('outcome_cycle',('resolution_units',10,'material_preparation_dependencies'),['IPD09']),
('group_removed',('proposed_material_order',),[]),
('order_as_satisfied_flags',('order_semantics','material_or_rule_evidence_preparation_not_satisfied_flags'),False),
('prior_grant_needed',('order_semantics','no_prior_IPD09_grant_or_actual_delivery_needed_to_prepare_scope'),False),
('lead_requires_issuer_approval',('resolution_units',2,'conditional_action'),'INVENTED'),
('raw_payload_auto_satisfies',('resolution_units',4,'expected_result'),'INVENTED'),
('IPD06_endpoint_approval_circular',('resolution_units',5,'conditional_action'),'INVENTED'),
('IPD09_prior_satisfaction',('resolution_units',8,'own_review_and_decision_rule'),'INVENTED'),
('IPD10_already_approved',('resolution_units',9,'own_review_and_decision_rule'),'INVENTED'),
('IPD11_predecision_event',('resolution_units',10,'conditional_action'),'INVENTED'),
('IPD11_outcome_prerequisite',('resolution_units',10,'expected_result'),'INVENTED'),
('IPD11_trace_rule_waived',('resolution_units',10,'stop_or_failure_rule'),'INVENTED'),
('IPD12_future_outcome_gap',('resolution_units',11,'conditional_action'),'INVENTED'),
('split_rule_as_receipt',('conditional_outcome_split','predecision_requirement'),'INVENTED'),
('split_outcome_created',('conditional_outcome_split','actual_delivery_outcome'),{}),
('split_receipt_created',('conditional_outcome_split','actual_receipt'),{}),
('split_actual_time_created',('conditional_outcome_split','actual_post_delivery_time'),'INVENTED'),
('event_before_authorized_delivery',('conditional_outcome_split','actual_outcome_requires_separate_genuine_authorization_and_performed_delivery'),False),
('trace_scope_waived',('conditional_outcome_split','missing_required_trace_rule_or_own_scope_still_blocks_positive_decision'),False),
('post_event_as_missing_prior_binding',('conditional_outcome_split','IPD12_missing_predecision_bindings_does_not_include_not_yet_due_actual_outcome'),False),
('payload_changed',('available_documentary_basis','payload_totals','attachment_raw_bytes'),0),
('first_input_received',('first_genuine_input','actual_input_received'),{}),
('external_inquiry_allowed',('first_genuine_input','external_inquiry_needs_independent_exact_own_authority_and_cost_scope'),False),
('actual_decision_created',('completion_boundary','actual_resolution_or_decision'),{}),
('auto_dispatch',('completion_boundary','no_automatic_dispatch_after_material_collection_or_decision'),False),
('grant_created',('completion_boundary','actual_grant'),True),
('endpoint_invented',('preserved_request','recipient_requests',0,'actual_unique_endpoints'),['INVENTED']),
('IP01_completed',('preserved_request','preserved_handoff','preserved_packet','transition','IP01_completed'),True),
('D5_closed',('current_effect','D5_closed'),True),('assistant_as_authority',('producer','competent_authority_review'),True)]

def own_rejections(d):
    results=[]
    for name,path,value in CASES:
        mutant=copy.deepcopy(d);node=mutant
        for key in path[:-1]:node=node[key]
        node[path[-1]]=value
        try:inspect(mutant)
        except AssertionError:results.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return results

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d)
    pins={**d['input_pins'],**{path:sha(path) for path in PRIOR_FILES}}
    assert len(pins)==1265;verify_blobs(pins)
    return dict(schema='d5.i292-source-reconstruction.v1',increment='I292',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,
        subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
        criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],
        current_effect={**d['current_effect'],'IPD_bindings_resolution_plan_documentary_reviewed':True})

def build_review(rec):
    previous=runpy.run_path(str(ROOT/PRIOR_AUDIT))
    assert previous['build_candidate']()==rd(SUBJECT)
    check=previous['build_check']();assert check==rd(PRIOR_CHECK)
    return dict(schema='d5.i292-documentary-review.v1',increment='I292',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,
        subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_ACYCLIC_PREPARATION_IPD11_TRACE_RULE_BEFORE_DECISION_ACTUAL_OUTCOME_AFTER_DELIVERY',findings=[],
        criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1265,preserved_published_files=950,resolution_units=12,material_groups=5,
            pending_original_IPD_bindings=12,inherited_rejections=len(check['rejection_checks']),additional_rejections=len(CASES)),
        inherited_I291_rejections=check['rejection_checks'],additional_I292_rejections=own_rejections(rd(SUBJECT)),
        clarifications=[
            'Twelve units preserve exact original I289 requirements and unassigned functions/material/result/review/stop rules. All real humans/material/reviews/decisions null,units unperformed/incomplete/unsatisfied.',
            'Five groups order source/rule evidence preparation,not granted bindings. Separate strict group/dependency checks exclude cycles;IPD09 may express joint endpoint/binding approval without an earlier approval of itself.',
            'IPD11 predecision trace/uncertainty rule and own authority scope remain necessary. Actual event/receipt/time can only follow a genuinely authorized and performed future delivery,remain null and do not become first-grant or new entry/prelaunch prerequisites.',
            'IPD12 still blocks required missing predecision sources/bindings,without treating a not-yet-due actual outcome as missing prior evidence. This preserves the original conditional I289 requirement,not a waiver of trace or competent own scope.',
            'Existing legitimate context/reference/custodian/gap may be supplied before DB01/IPD/request approval. Candidate identity/access/faculty still unverified;external inquiry needs independent exact own authority/cost and is not performed.',
            'Available note2505/eight839704-file basis and candidate denial/action/change/trace/missing rules are not genuine satisfied bindings or channel/Reader/capacity/service900 proof. No implicit dedup,quota/configuration change or free work.',
            'Original I289 namespace/recipient/decision/empty records and I285/I287 reentry/cards/HC preserved. No grant or auto-dispatch follows collection/decision;no cross-scope DB01/EA authority/A01 acceptance.',
            'I292 separately checks source mappings,material topics,dependency groups,IPD06/IPD09 approval boundaries and IPD11/IPD12 conditional split,not just generator equality. I291 focused preparation check reproduced,not historical audit mains/chains.',
            'Same assistant/chat remains documentary preparer/reviewer,not actor-independent competent authority review or R08 acceptance. No genuine sources/actors/channel/validity/decision/outcome obtained;SD01/no admission remain.'],
        method=dict(separate_source_unit_material_dependency_joint_decision_IPD11_IPD12_checks=True,I291_candidate_and_focused_check_reproduced=True,historical_audit_mains_or_chains_rerun=False),
        current_effect=rec['current_effect'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
        limitations=['No source/context/issuer/operator/recipient/channel/validity/competent decision/grant/receipt/outcome acquired;all12 bindings pending,IP01/DB01 pending,SD01 active.',
            'No product/component execution,external search/contact/private access,crypto/enrollment/provision/configuration/probes or quota/reserve/active binding/authority/destination change.',
            'A01-A08,30 gates,E01-E05,PJC115-R2/D5 open;publication exit1/same37 historical findings,zero new configured patterns,not exhaustive security PASS.'],
        work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I292-audit.py',expected_result=STATUS,
            over400_lines_declared=True,reason='One12-binding resolution-plan review with exact requirements,acyclic preparation,joint decision/conditional outcome boundaries,pins,preservation and mutation checks;no PR requested.',
            runtime_harness='N/A: own documentary JSON/Git/hash/pointer/graph/text checks and mutations plus limited stdlib publication hygiene,no runtime product/component boundary.'),
        publication=dict(commit_and_push_requested=True,publication_not_source_acquisition_contact_authority_grant_delivery_outcome_or_acceptance=True))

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
    rec=reconstruct();assert rec==rd(RECON) and build_review(rec)==rd(REVIEW)
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published945'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)}
    assert len(preserved)==950
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published950']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),inherited_rejections=36,additional_rejections=len(CASES),input_pins=1265,preserved_published_files=950,
        publication=publication_check(),findings=[],request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
