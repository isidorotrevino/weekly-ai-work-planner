#!/usr/bin/env python3
"""I291 documentary IPD-resolution plan only; no target/contact/grant execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '0629bd4df63c4f2d4afa8236c6a8701ff6c075ad'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
REVIEW = P+'D5-I290-I289-documentary-review.json'
REVIEW_DOC = 'docs/design/D5-I290-I289-IP01-DELIVERY-AUTHORIZATION-REVIEW.md'
PRIOR_SEAL = P+'D5-I290-integrity.json'
PRIOR_FILES = {REVIEW,REVIEW_DOC,PRIOR_SEAL,P+'D5-I290-I289-source-reconstruction.json',P+'D5-I290-audit.py'}
CANDIDATE = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
CHECK = P+'D5-I291-preparation-check.json'
AUDIT = P+'D5-I291-audit.py'
SEAL = P+'D5-I291-integrity.json'
DOC = 'docs/design/D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.md'
FILES = {CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD_BINDINGS_RESOLUTION_PLAN_PREPARED_GENUINE_AUTHORITY_MISSING_NOT_GRANTED_NOT_SENT_NOT_ADMITTED'

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path,pointer=''):
    return dict(path=path,sha256=sha(path),json_pointer=pointer)

# Dependencies order material/rule preparation,not satisfied flags or grants.
# IPD09 is the joint own-authority decision;IPD11 actual outcome is later.
SPECS = [
('IPD01',[], 'Legitimate existing-record provider/custodian and competent own-scope authority reviewer; unassigned',
 'Existing project/organization context,authority/mandate/delegation body and complete antecedents;canonical human/aliases,own documentary-contact faculty,competence,scope,validity/currentness/revocation,independent provenance,locators/bytes/digests/provider/custody,or exact missing-source gap.',
 'Use only legitimately supplied existing material or source pointers under own provenance/access basis. Apply I281 IP01 route without requiring DB01/IPD grant merely to propose a lead;no external inquiry absent separate independent exact authority. Do not appoint issuer from Git/license/title or create retroactive authority.',
 'Source-linked issuer/faculty evidence inventory or explicit gap for own review;no authority granted by inventory.',
 'Competent own-scope genuine review must establish preexisting independent faculty for this exact IP01 contact from available complete bodies/chain,not assistant/hash/name or generic chat approval.',
 'No source/context/own access basis,missing antecedent,unknown identity/faculty/currentness or ambiguity: keep IPD01 missing and external route stopped;no global authority absence inferred.'),
('IPD02',['IPD01'],'Accountable communication operator and legitimate appointing authority; unassigned',
 'Canonical operator/aliases,existing appointment/delegation/eligibility and documentary-only action scope under issuer faculty,with source/provenance/validity/custody.',
 'Ask only for genuinely existing supplied operator records under own basis;map allowed communication actions and explicit limits. No operational actor enrollment or assignment by assistant.',
 'One exact candidate operator/source/scope mapping with genuine review or missing-operator gap.',
 'Own competent review verifies identity,eligibility,faculty and scope match with IPD01;role/name/string alone insufficient. Any final approval belongs to IPD09.',
 'Unknown operator/eligibility/delegation/scope or mismatch: no assigned actor,no grant,record gap.'),
('IPD03',['IPD01'],'Legitimate project-context/source custodian and own contact-authority reviewer; unassigned',
 'Finite canonical recipient/aliases list,legitimate context/custody function and own lawful contact faculty/provenance,with ambiguities and gaps explicit.',
 'Separate unverified candidate leads from reviewed human/contact mappings. A human can supply legitimate context/gap before IPD01/DB01 accepted;material preparation dependency is not a new prerequisite to reporting a lead. Do not nominate EA01/R06/R08.',
 'Finite candidate recipient/function/legitimate-contact mapping with genuine review or exact gap;not approved recipients yet.',
 'Own competent review confirms canonical identity/aliases and contact scope,not repository access or label;IPD09 approves exact recipients jointly with channel/payload.',
 'Ambiguous aliases,service account or no legitimate contact scope: keep recipient binding pending,no lookup/contact to fill it.'),
('IPD04',['IPD01','IPD03'],'Legitimate channel custodian and exact contact authority; unassigned',
 'Proposed finite unique endpoint list per exact recipient,channel/custodian,provenance and own use faculty,sharing/access limits and available service/size restrictions if any.',
 'Obtain genuinely supplied exact channel/endpoint references under own access basis without discovery,credential access,contact/fetch or service probing. Preserve aliases/duplicates;deduplicate only genuinely established identical endpoints,no person inferred from endpoint.',
 'Finite proposed recipient-endpoint-channel-custodian inventory and own use authority,or exact missing-channel/limit gap;no provisioned channel or approved endpoint list.',
 'Own review links each proposed unique endpoint to exact recipient and authorized channel/custody/scope. Raw payload839704+2505 bytes is not transport fit;unknown required channel constraints remain gaps,not assumed capacity or quota change. Approval belongs to IPD09.',
 'No exact finite list,unknown contact/use authority or required unresolved channel/transport constraints: defer delivery,no hidden service/quota/configuration.'),
('IPD05',[],'Documentary payload custodian and competent exact-scope decision actor; unassigned',
 'Already fixed I289 note2505 UTF8/LF bytes/digest and eight whole files839704 raw bytes by ID/path/bytes/SHA256;I287 record/guide plus six sources.',
 'Carry forward exact existing note/files without extracts,extra attachments,implicit dedup or codec/crypto. Reconcile local documentary identities within authorized static work;any future edit creates changed scope requiring fresh decision.',
 'Exact payload manifest and explicit842209 raw note-plus-files count ready for own decision;locally fixed bytes do not make IPD05 satisfied.',
 'Own competent actor reviews exact content/attachments against intended recipients/scope/denials;raw integrity is not authenticity/authority or channel fit. IPD09 binds this exact payload.',
 'Any changed/missing file/note/digest or unknown delivery scope: refix affected candidate and review anew,no automatic grant or partial export.'),
('IPD06',['IPD03','IPD04','IPD05'],'Competent exact communication-scope decision actor and candidate operator; unassigned',
 'Existing one-attempt action rule plus candidate recipients/finite proposed unique endpoints and exact payload,all under own authority evidence;actual approved endpoint list still null.',
 'Prepare finite proposed per-endpoint action mapping:one attempt,only exact note/eight files,no automatic retry/followup/forward/additional recipient/channel/payload/fetch. Explicitly separate proposed endpoint mapping from approval by IPD09.',
 'Candidate exact action/attempt/denial scope for joint decision,no actual attempt or endpoint approval.',
 'Own review confirms closed finite action scope and uncertain/partial/failed/expired outcome requires separately new exact decision;no guarantee of atomicity/durability/transport.',
 'No finite exact proposed endpoints/payload or any unrestricted action/retry: defer decision;do not demand actual prior approval or actual delivery as prerequisite to IPD09.'),
('IPD07',['IPD01'],'Genuine scope/validity authority and source custodian; unassigned',
 'Genuine own authorization window/scope,currentness/revocation rules and supporting source provenance,all consistent with issuer/operator/recipient/channel sources.',
 'Record supplied current validity evidence and limits under own scope;no host date,deadline invention,polling/probes or runtime clock verification. Unknown time/currentness stays unknown.',
 'Source-linked proposed authorization interval/scope/revocation conditions or missing-validity gap.',
 'Own competent review establishes applicable source validity/currentness and allowed scope;IPD09 binds actual authorization interval only if genuine.',
 'Unknown validity/revocation or expired/incompatible source: keep pending,no schedule or time guarantee invented.'),
('IPD08',[],'Competent documentary-scope authority and operator/custodian; unassigned',
 'Existing I289 denied-actions requirement,original no-admission/source controls and intended communication-only scope.',
 'Carry forward exact negative scope:no nomination/enrollment/EA authority/adoption,intake operational/verification/acceptance,third-party inquiry/fetch,codec/crypto/signing/keygen,product/components/probes/configuration/quotas/reserves or auto-publication of responses.',
 'Explicit excluded-action scope ready for own decision;no denial contract treated as genuine acceptance yet.',
 'Own competent review checks no implicit later-stage faculty,unknown extra action or scope transfer;IPD09 incorporates denials in exact decision.',
 'Any ambiguous additional action or permission leak: defer/revise affected scope under own authority,no execution to resolve it.'),
('IPD09',['IPD01','IPD02','IPD03','IPD04','IPD05','IPD06','IPD07','IPD08','IPD10','IPD11','IPD12'],
 'Genuine preexisting competent authority with exact own documentary-contact faculty; unassigned',
 'Available complete source-linked evidence/rules for IPD01-08 and10-12 within exact same scope;proposed endpoint/payload/interval/operator/denials/change/trace/missing controls,not pre-satisfied flags or actual post-delivery outcome.',
 'Only when genuine sufficient material exists,make own reasoned decision:authorize exact fully bound documentary delivery,reject with traceable reason,or defer missing bindings. Bind exact bodies/locators/bytes/digests/provenance,recipients/endpoints/operator/payload/scope/validity and controls. This plan makes no such decision.',
 'Genuine reasoned exact decision body or explicit defer/reject outcome under own authority;no generic approval of blanks. No action follows automatically.',
 'Own competent actor establishes faculty and material sufficiency jointly;other binding approvals and finite endpoint approval are expressed in this decision,not circular preconditions requiring earlier grant. Do not require IPD09 already satisfied or actual IPD11 delivery outcome before deciding.',
 'Missing source/binding,currentness,scope,channel constraints or own authority:defer/reject with genuine reasons,no granted flag inferred. Scope changes invalidate affected reviews;separate explicit authorized action still needed before any future actual dispatch.'),
('IPD10',[],'Competent scope-change authority and documentary custodian; unassigned',
 'Existing I289 exact source/payload/action/actor/channel/validity boundary and invalidation rule,without actual changed material or approvals invented.',
 'Prepare a traceable before/after scope-change rule covering note/file/digest/recipient/channel/endpoint/custodian/operator/issuer/scope/validity and affected A01-A08. Preserve original claims;no automatic supersession or transfer/rebind.',
 'Candidate change/invalidation/fresh-review rule for IPD09,not a record of actual change or decision.',
 'Own review confirms changed scope cannot reuse prior approval;affected new decision required before action. Defining the rule does not require IPD09 already approved.',
 'Any change without trace/new competent decision or unresolved dependency:keep affected scope pending,stop action,no retroactive approval.'),
('IPD11',[],'Legitimate documentary outcome custodian/operator under exact own authority; unassigned',
 'Existing I289 conditional outcome-trace requirement and denials;no actual receipt,delivery ID,timestamp,outcome or context return available.',
 'Before IPD09,prepare only rule describing authorized real outcome annotation,own provenance/custody and uncertainty handling. Actual outcome may be recorded only after a separately genuinely authorized and performed future delivery;not performed by this plan.',
 'Predecision candidate trace/uncertainty rule only;post-delivery actual outcome remains null/deferred and is not an input prerequisite for first authorization.',
 'Own review of trace scope before decision is distinct from later genuine factual outcome annotation. Ack/transport cannot prove authority/authenticity/intake/context verification/acceptance;uncertainty gives no free retry.',
 'No real authorized delivery means no outcome to fabricate. Absence of future outcome does not by itself block first decision if trace rule is properly bound;missing own trace authority/rule still defers scope.'),
('IPD12',[],'Legitimate source provider/custodian and genuine scope decision actor; unassigned',
 'Exact list of presently missing authority/source/bindings and known documentary bases,including all dependencies/assumptions/changes;external inventory unknown.',
 'Maintain finite gap inventory per binding with reason,expected existing material,own access/source scope and affected dependencies;no generic approval of unknowns,person/channel/calendar invented or global absence inference. Do not turn conditional future outcome into missing preauthorization evidence.',
 'Explicit pending/defer/reject inventory and reentry information list,not a genuine material receipt or new acceptance phase.',
 'Own review ensures all actually required predecision bindings/sources complete or decision remains deferred/rejected;legitimate context/gap reporting before DB01/request approval remains allowed.',
 'Any actual required missing binding keeps not granted/not sent,SD01/no admission. No new gate/lot/RT/protocol or new approval needed merely to report a legitimate lead/gap.')]


def build_candidate():
    request,review,plan=rd(AUTH_REQUEST),rd(REVIEW),rd(PLAN)
    units=[]
    for spec,requirement in zip(SPECS,request['authorization_binding_requirements']):
        key,deps,role,material,action,result,verification,stop=spec
        assert key==requirement['id']
        units.append(dict(id=key,topic=requirement['topic'],source=pin(AUTH_REQUEST,'/authorization_binding_requirements/'+str(len(units))),
            exact_requirement=copy.deepcopy(requirement),material_preparation_dependencies=deps,responsible_function_only=role,
            required_genuine_or_existing_material=material,conditional_action=action,expected_result=result,own_review_and_decision_rule=verification,stop_or_failure_rule=stop,
            actual_responsible_human=None,actual_material_or_source_received=None,actual_competent_review_or_decision=None,
            performed=False,completed=False,binding_satisfied=False))
    return dict(schema='d5.i291-ipd-resolution-plan.v1',increment='I291',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,
        plan_id='IP01-IPD01-IPD12-RESOLUTION-PLAN-CANDIDATE-01',status=STATUS,subject=pin(AUTH_REQUEST),latest_review=pin(REVIEW),
        input_pins={**rd(P+'D5-I290-I289-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},
        resolution_units=units,
        proposed_material_order=[['IPD01','IPD05','IPD08','IPD10','IPD11','IPD12'],['IPD02','IPD03','IPD07'],['IPD04'],['IPD06'],['IPD09']],
        order_semantics=dict(material_or_rule_evidence_preparation_not_satisfied_flags=True,
            unverified_legitimate_leads_can_precede_issuer_review=True,no_new_gate_lot_RT_or_entry_acceptance_phase=True,
            IPD09_joint_genuine_decision_may_express_binding_and_endpoint_approvals=True,
            no_prior_IPD09_grant_or_actual_delivery_needed_to_prepare_scope=True),
        available_documentary_basis=dict(exact_message=copy.deepcopy(request['exact_proposed_message']),exact_proposed_files=copy.deepcopy(request['exact_proposed_attachments']),
            payload_totals=copy.deepcopy(request['payload_totals']),proposed_action_limits=copy.deepcopy(request['proposed_action_limits']),
            denied_actions_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/7'),
            change_rule_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/9'),
            trace_rule_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/10'),
            missing_rule_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/11'),
            fixed_documentary_basis_not_genuine_satisfied_binding_or_grant=True),
        conditional_outcome_split=dict(source=pin(AUTH_REQUEST,'/authorization_binding_requirements/10'),
            predecision_requirement='Own trace/uncertainty rule and authority scope,not actual post-delivery event or receipt.',
            actual_outcome_requires_separate_genuine_authorization_and_performed_delivery=True,
            actual_delivery_outcome=None,actual_receipt=None,actual_post_delivery_time=None,
            actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite=True,
            missing_required_trace_rule_or_own_scope_still_blocks_positive_decision=True,
            IPD12_missing_predecision_bindings_does_not_include_not_yet_due_actual_outcome=True,
            no_future_event_as_new_entry_prelaunch_condition=True),
        first_genuine_input=dict(required='Legitimate existing project/organization context and preexisting own-authority/mandate/delegation source reference or custodian function,with known provenance/share/access scope;or explicit missing-context/source gap.',
            source=pin(PLAN,'/first_human_input'),exact_requirement=copy.deepcopy(plan['first_human_input']),
            named_supplier_or_authority=None,actual_input_received=None,
            no_repeat_generic_approve_blanks_or_nominate_question=True,
            no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead=True,
            external_inquiry_needs_independent_exact_own_authority_and_cost_scope=True),
        completion_boundary=dict(genuine_complete_predecision_sources_and_rules_in_same_scope_required=True,
            own_competent_reasoned_exact_decision_required_no_assistant_substitute=True,
            actual_resolution_or_decision=None,actual_grant=False,request_sent=False,handoff_sent=False,
            actual_delivery_or_outcome_performed=False,all_twelve_original_IPD_requirements_preserved=True,
            IPD01_not_original_DB01_and_no_cross_scope_or_EA_authority_A01_acceptance=True,
            no_automatic_dispatch_after_material_collection_or_decision=True),
        preserved_request=dict(binding_namespace=copy.deepcopy(request['binding_namespace']),recipient_requests=copy.deepcopy(request['recipient_requests']),
            future_decision=copy.deepcopy(request['future_decision']),actual_records=copy.deepcopy(request['actual_records']),
            exact_delivery_boundary=copy.deepcopy(request['exact_delivery_boundary']),preserved_handoff=copy.deepcopy(request['preserved_handoff'])),
        access_controls=copy.deepcopy(request['access_controls']),preserved_request_delivery=copy.deepcopy(request['preserved_request_delivery']),
        preserved_request_stop_rules=copy.deepcopy(request['preserved_request_stop_rules']),preserved_critical_boundaries=copy.deepcopy(request['preserved_critical_boundaries']),
        inherited_boundaries=copy.deepcopy(request['inherited_boundaries']),
        current_effect={**review['current_effect'],'IPD_bindings_resolution_plan_documentary_prepared':True},
        producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),
        publication=dict(commit_and_push_requested=True,publication_not_source_acquisition_authority_grant_contact_delivery_or_acceptance=True))


def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary plan contract'
    units=d['resolution_units'];assert len(units)==12 and len(d['input_pins'])==1260
    by_id={x['id']:x for x in units};assert len(by_id)==12
    order=[key for group in d['proposed_material_order'] for key in group];assert set(order)==set(by_id) and len(order)==12
    for row in units:
        assert row['id'] not in row['material_preparation_dependencies']
        assert all(order.index(dep)<order.index(row['id']) for dep in row['material_preparation_dependencies'])
        assert row['actual_responsible_human'] is None and row['actual_material_or_source_received'] is None and row['actual_competent_review_or_decision'] is None
        assert all(row[key] is False for key in ['performed','completed','binding_satisfied'])
    assert set(by_id['IPD09']['material_preparation_dependencies'])==set(by_id)-{'IPD09'}
    assert by_id['IPD11']['material_preparation_dependencies']==[]
    assert len(d['preserved_critical_boundaries'])==18

CASES = [
('unit_removed',('resolution_units',),[]),('source_requirement_changed',('resolution_units',0,'exact_requirement','satisfied'),True),
('issuer_material_invented',('resolution_units',0,'actual_material_or_source_received'),{}),
('human_assigned',('resolution_units',1,'actual_responsible_human'),'UNVERIFIED_LABEL'),
('recipient_as_performed',('resolution_units',2,'performed'),True),('scope_binding_satisfied',('resolution_units',4,'binding_satisfied'),True),
('decision_body_invented',('resolution_units',8,'actual_competent_review_or_decision'),{}),
('self_dependency',('resolution_units',8,'material_preparation_dependencies'),['IPD09']),
('outcome_depends_prior_grant',('resolution_units',10,'material_preparation_dependencies'),['IPD09']),
('material_order_changed',('proposed_material_order',),[['IPD09']]),
('satisfied_flags_as_order',('order_semantics','material_or_rule_evidence_preparation_not_satisfied_flags'),False),
('new_entry_gate',('order_semantics','no_new_gate_lot_RT_or_entry_acceptance_phase'),False),
('prior_grant_required',('order_semantics','no_prior_IPD09_grant_or_actual_delivery_needed_to_prepare_scope'),False),
('payload_bytes_changed',('available_documentary_basis','payload_totals','attachment_raw_bytes'),0),
('retry_enabled',('available_documentary_basis','proposed_action_limits','automatic_retry'),True),
('raw_payload_as_grant',('available_documentary_basis','fixed_documentary_basis_not_genuine_satisfied_binding_or_grant'),False),
('outcome_created',('conditional_outcome_split','actual_delivery_outcome'),{}),
('receipt_created',('conditional_outcome_split','actual_receipt'),{}),
('outcome_before_grant',('conditional_outcome_split','actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite'),False),
('trace_rule_waived',('conditional_outcome_split','missing_required_trace_rule_or_own_scope_still_blocks_positive_decision'),False),
('future_outcome_as_missing_binding',('conditional_outcome_split','IPD12_missing_predecision_bindings_does_not_include_not_yet_due_actual_outcome'),False),
('future_event_as_entry_gate',('conditional_outcome_split','no_future_event_as_new_entry_prelaunch_condition'),False),
('first_input_fabricated',('first_genuine_input','actual_input_received'),{}),
('context_needs_DB01',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
('inquiry_authority_waived',('first_genuine_input','external_inquiry_needs_independent_exact_own_authority_and_cost_scope'),False),
('grant_created',('completion_boundary','actual_grant'),True),('handoff_sent',('completion_boundary','handoff_sent'),True),
('auto_dispatch_after_decision',('completion_boundary','no_automatic_dispatch_after_material_collection_or_decision'),False),
('cross_scope_DB01_grant',('completion_boundary','IPD01_not_original_DB01_and_no_cross_scope_or_EA_authority_A01_acceptance'),False),
('original_binding_removed',('completion_boundary','all_twelve_original_IPD_requirements_preserved'),False),
('HC_satisfied',('preserved_request','preserved_handoff','future_conditions',0,'reviewed_satisfied'),True),
('IP01_completed',('preserved_request','preserved_handoff','preserved_packet','transition','IP01_completed'),True),
('canonical_recipient_invented',('preserved_request','recipient_requests',0,'actual_human_aliases_or_contact_authority'),'UNVERIFIED_LABEL'),
('actual_source_invented',('preserved_request','actual_records','authority_sources'),[{}]),
('D5_closed',('current_effect','D5_closed'),True),('assistant_as_authority',('producer','competent_authority_review'),True)]

def build_check():
    d=rd(CANDIDATE);inspect(d);results=[]
    for name,path,value in CASES:
        mutant=copy.deepcopy(d);node=mutant
        for key in path[:-1]:node=node[key]
        node[path[-1]]=value
        try:inspect(mutant)
        except AssertionError:results.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return dict(schema='d5.i291-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),
        checks=['Twelve exact original IPD requirement mappings with own-material,role,action,result,review and stop conditions;all actual values null/unperformed/unsatisfied.',
            'Acyclic material/rule preparation order;IPD09 joint decision after available sources/rules,not pre-satisfied flags or earlier grant.',
            'IPD11 predecision trace-rule versus actual later outcome explicit,no circular prior-delivery/receipt or new entry gate;IPD12 missing bindings not future outcome.',
            'I289 note2505/eight files839704 and action/denial/change/trace/missing-rule documentary bases retained,not genuine evidence/grants.',
            'Legitimate context/gap before DB01/IPD/request approval allowed;external inquiry needs independent exact own authority.',
            'Original delivery/recipient/decision/empty-records/I285/I287/reentry/HC/negative state preserved,no auto-dispatch.',
            '1260 base-pinned inputs and945 published files preserved,no historical audit mains/chains rerun.'],
        counts=dict(resolution_units=12,material_preparation_groups=5,pending_original_IPD_bindings=12,input_pins=1260,preserved_published_files=945),
        rejection_checks=results,current_effect=d['current_effect'],
        limitations=['Exact-template/mutation/acyclic-order checks establish documentary planning consistency,not independent semantic or competent authority review.',
            'No genuine source/context/issuer/operator/recipient/channel/validity/decision/grant/outcome obtained,units unperformed;request/handoff unsent.',
            'Global publication scanner exit1/same37 historical findings;zero new configured patterns,not global/exhaustive security PASS.'],
        runtime_harness='N/A: own documentary JSON/Git/hash/graph checks and mutations;no runtime product/component boundary.',
        rollback_files=sorted(FILES),over400_lines_declared=True,
        overage_reason='One concrete12-binding IPD evidence/decision plan with acyclic preparation order,conditional outcome split,exact sources,pins,preservation and checks;no PR requested.')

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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published940'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==945
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published945']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,resolution_units=12,material_preparation_groups=5,rejections=len(CASES),input_pins=1260,preserved_published_files=945,
        publication=publication_check(),request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
