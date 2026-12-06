#!/usr/bin/env python3
"""I347 documentary acquisition plan only; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'c0ec690a246bd50cc130d2bc630b222a044d8837'
PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
PLAN_REVIEW = P + 'D5-I320-I319-documentary-review.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
HANDOFF = P + 'D5-I345-IPD01-IPD12-CONSOLIDATED-EVIDENCE-HANDOFF-CANDIDATE.json'
LATEST = P + 'D5-I346-I345-documentary-review.json'
INVENTORY = P + 'D5-I343-IPD12-MISSING-BINDINGS-EVIDENCE-CANDIDATE.json'
INVENTORY_REVIEW = P + 'D5-I344-I343-documentary-review.json'
OLD_SEAL = P + 'D5-I346-integrity.json'
CANDIDATE = P + 'D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE.json'
CHECK = P + 'D5-I347-preparation-check.json'
AUDIT = P + 'D5-I347-audit.py'
SEAL = P + 'D5-I347-integrity.json'
DOC = 'docs/design/D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN.md'
FILES = {CANDIDATE, CHECK, AUDIT, SEAL, DOC}
PRIOR_FILES = {LATEST, OLD_SEAL, P + 'D5-I346-I345-source-reconstruction.json',
               P + 'D5-I346-audit.py', 'docs/design/D5-I346-I345-IPD-HANDOFF-REENTRY-REVIEW.md'}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD_GENUINE_EVIDENCE_ACQUISITION_PLAN_PREPARED_ALL12_PENDING_NO_CONTACT_GRANT_OR_ADMISSION'
# Concrete conditional work under the original twelve IDs, not new lots or genuine decisions.
WORK = [
 ('IPD01',
  'Use legitimately supplied existing project/organization context and mandate/delegation/appointment/governance body or reference/custodian function with own reading/share/custody provenance;or preserve exact gap.No issuer lookup/contact or retroactive declaration.',
  'Original complete preexisting chain or legitimate pointer/gap,canonical human/aliases,exact documentary-contact faculty/competence/scope/validity/currentness/revocation and antecedents for own review.'),
 ('IPD02',
  'If legitimate existing appointment/delegation material is supplied,map canonical operator/aliases,accountability,eligibility,documentary-only actions and source validity to IPD01 own faculty;do not appoint/enrol or infer operator from this plan.',
  'Source-linked proposed operator/faculty/eligibility/action mapping and gaps for own competent review,no actual assignment.'),
 ('IPD03',
  'From legitimately supplied existing context/custody sources,map finite proposed canonical recipients/aliases,function and exact contact legitimacy.Preserve identity/contact ambiguities,no stranger inquiry or endpoint-to-human inference.',
  'Finite proposed human/contact-legitimacy mapping with complete source bodies/provenance or exact gaps,no EA role nomination or approved list claimed.'),
 ('IPD04',
  'Relate legitimately supplied existing exact endpoints to proposed recipients,source-established uniqueness/equivalence,channel/custodian/use faculty and all actually required attachment/transport/counting/access/cost constraints.No discovery/probe/provision or quota workaround.',
  'Finite source-supported proposed endpoint/channel/custodian/use/constraints inventory for own review;required unknown constraints stay gaps,no capacity guarantee.'),
 ('IPD05',
  'Retain already available original I289 note/eight whole files and manifest;obtain genuine own content/scope review against actual proposed recipients/operator/channel/custodian/denials/validity.No reacquisition,extra latest attachments or payload transformation.',
  'Own competent content/scope review body with complete exact payload references,actual reasons/faculty/locators/bytes/digests/provenance,or genuine missing-review gap;local raw hashes not that review.'),
 ('IPD06',
  'Prepare finite proposed per-endpoint exact action mapping from IPD03-05 material;review one-attempt/denial/uncertainty scope,source-established endpoint equality and actual required attempt-unit/provider-retry semantics.No earlier endpoint approval/grant or actual delivery required to propose.',
  'Closed proposed action/attempt scope and source-supported constraints for joint IPD09;unknown counting/transport use constraints defer action,maximum not grant,total approved ceiling unknown.'),
 ('IPD07',
  'Preserve genuinely supplied own source window/scope/currentness/revocation clauses and temporal meaning,including unknown/expired/revoked/conflicting limits;reconcile with actors/recipient/channel/payload/action.No host date,TTL/deadline,unlimited-window/silence inference,polling or clock probe.',
  'Source-linked proposed applicable interval/scope/currentness/revocation limits and own review reasons,or missing-validity gap,no actual interval approved.'),
 ('IPD08',
  'Use original available denied-action scope;obtain own competent review of complete exclusions,implicit later-stage faculty,unknown extra action and scope transfer.Preserve ambiguities for own deferral/revision,no execution to resolve them.',
  'Own reasoned exclusion-scope review ready for genuine joint incorporation,or exact gap;negative clauses not positive faculty/acceptance.'),
 ('IPD09',
  'Only genuine preexisting competent own-contact authority reviews actually required complete IPD01-08/10-12 bodies/rules in same scope,faculty and sufficiency,and produces own reasoned authorize-exact/reject/defer body.Approvals/endpoints may be joint,no prior self grant/satisfied flags or future outcome.',
  'Genuine exact own reasoned decision body with sources/faculty/locators/bytes/digests/provenance,actors/endpoints/payload/interval/controls and grounds;plan produces none,no automatic dispatch.'),
 ('IPD10',
  'Review available original change rule with original/proposed before-after provenance and affected A01-A08 dependencies/assumptions/unknowns.If genuine change later supplied,preserve originals,invalidate affected reviews before progress,refix/fresh own review/new exact own decision before changed action.',
  'Own competent change/invalidation/new-decision rule review or gap,no actual changed material/impact/invalidation decision/approval transfer/rebind invented.'),
 ('IPD11',
  'Obtain own competent review of predecision trace-rule/faculty/scope/provenance/custody/access/uncertainty limits.Actual outcome/receipt/ID-time/context return stay deferred until separately genuinely authorized performed future delivery,not first-grant input;trace requirement not waived.',
  'Own predecision trace authority/rule/scope review body or gap;postdelivery actual facts not yet due,no annotation/event/receipt/host time fabricated.'),
 ('IPD12',
  'Reconcile actual required missing/rejected/incompatible bodies/bindings/faculty with twelve documentary rows,reasons,expected material,own access/source scope,dependencies/assumptions/changes and reentry information.Exclude not-yet-due IPD11 event and known local IPD05 bytes from required missing inputs.',
  'Own competent sufficiency/gap review and genuinely reasoned decision if made,or pending inventory;no self approval/generic unknowns grant/external zero/global absence or new entry gate.')
]
EXTRA_CONTROLS = [
 'twelve_original_actions_ids_functions_dependencies_review_stop_rules_preserved_not_new_lots',
 'current_handoff_pairs_and_I343_rows_documentary_baseline_not_genuine_evidence_or_acquisition_performed',
 'first_useful_material_existing_context_authority_reference_custodian_or_gap_not_new_permission_chain',
 'expected_outputs_own_actor_review_reasons_bodies_not_assistant_fabrication_or_PASS_acceptance',
 'IPD05_available_bytes_not_reacquired_IPD11_not_yet_due_event_not_predecision_gap',
 'IPD09_joint_sufficiency_endpoint_binding_decision_no_prior_self_grant_or_dispatch',
 'external_route_stop_without_independent_exact_own_authority_no_new_query_contact_access_permission',
 'optional_source_delivery_review_guide_not_first_lead_full_proof_or_issuer_approval_prerequisite'
]


def rd(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path, pointer=''):
    return dict(path=path, sha256=sha(path), json_pointer=pointer)


def input_pins():
    return {**rd(P + 'D5-I346-I345-source-reconstruction.json')['input_pins'],
            **{p: sha(p) for p in PRIOR_FILES}}


def build():
    plan, handoff = rd(PLAN), rd(HANDOFF)
    tasks = []
    for i, (identity, work, output) in enumerate(WORK):
        action, card = plan['evidence_actions'][i], handoff['binding_cards'][i]
        tasks.append(dict(id=identity, topic=action['topic'],
            action_source=pin(PLAN, '/evidence_actions/' + str(i)), exact_original_action=action,
            handoff_card_source=pin(HANDOFF, '/binding_cards/' + str(i)),
            inventory_row_source=card['inventory_source'], candidate_source=card['candidate_source'],
            documentary_review_source=card['documentary_review_source'],
            responsible_function_only=action['responsible_function_only'],
            original_material_dependencies=action['original_material_dependencies'],
            original_material_requirement=action['material_to_supply_or_rule_to_review'],
            conditional_genuine_work=work, expected_material_or_own_review_output=output,
            genuine_own_review_question=action['genuine_own_review_question'],
            original_own_review_rule=action['original_own_review_rule'], original_stop_rule=action['original_stop_rule'],
            actual_responsible_human=None, actual_sources_received=[], actual_own_review=None,
            actual_reasoned_decision=None, performed=False, completed=False, binding_satisfied=False))
    return dict(
        schema='d5.i347-ipd-genuine-evidence-acquisition-plan-candidate.v1', increment='I347',
        date='2026-12-06', timezone='Europe/Madrid', base_commit=BASE,
        plan_id='IPD319-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE-01', status=STATUS,
        original_plan=pin(PLAN), original_plan_review=pin(PLAN_REVIEW), original_units=pin(ORIGINAL),
        original_request=pin(REQUEST), handoff=pin(HANDOFF), latest_review=pin(LATEST),
        inventory=pin(INVENTORY), inventory_documentary_review=pin(INVENTORY_REVIEW), input_pins=input_pins(),
        first_genuine_input=plan['first_genuine_input'], access_controls=plan['access_controls'],
        first_material_packet=dict(
            immediate_material_target='Existing project/organization context plus preexisting own documentary-contact authority reference/legitimate custodian/gap under own provenance/read-share-custody basis.',
            responsible_function_only=plan['evidence_actions'][0]['responsible_function_only'],
            complete_source_chain_and_own_review_required_for_positive_decision=True,
            identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead=True,
            expected_reference_not_actual_access_or_contact_permission=True,
            external_route_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty=True,
            no_independent_external_faculty_means_stop_that_route_not_global_absence=True,
            actual_supplier_or_custodian=None, actual_material_or_gap_received=None,
            actual_external_inquiry_authorized=False, actual_material_received=False),
        proposed_material_order=plan['proposed_material_order'], order_semantics=plan['order_semantics'],
        acquisition_tasks=tasks, source_record_guide=plan['source_record_guide'],
        optional_output_record_guide=dict(
            actual_original_complete_body_or_reference_with_known_gaps=None,
            actual_source_provider_custodian_provenance_and_own_access_scope=None,
            actual_binding_scope_dependencies_assumptions_changes_and_reasons=None,
            actual_competent_reviewer_faculty_reasons_and_body_locator_bytes_digest_provenance=None,
            actual_genuine_receipt_review_or_decision_created=False,
            optional_not_required_to_supply_first_legitimate_lead=True),
        conditional_dispositions=plan['conditional_dispositions'],
        preserved_requirements=plan['preserved_requirements'], original_payload_sources=plan['original_payload_sources'],
        preserved_plan_controls=plan['scope_controls'], actual_state=plan['actual_state'],
        execution_authorized_by_plan=False,
        scope_controls={**plan['scope_controls'], **{k:True for k in EXTRA_CONTROLS}},
        producer=dict(same_assistant_documentary_preparation_only=True, actor_independent=False,
                      competent_authority_review=False, separate_R08_acceptance=False),
        current_effect={**rd(LATEST)['current_effect'],
                        'IPD_genuine_evidence_acquisition_plan_I347_documentary_prepared':True},
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_acquisition_contact_permission_receipt_review_decision_or_acceptance=True))


def inspect(d):
    # Exact documentary preparation contract, not genuine acquisition, actor review or authority decision.
    assert d == build(), 'preparation contract changed'
    plan, original, handoff = rd(PLAN), rd(ORIGINAL), rd(HANDOFF)
    assert rd(PLAN_REVIEW)['subject'] == pin(PLAN)
    assert rd(LATEST)['subject'] == pin(HANDOFF)
    assert rd(INVENTORY_REVIEW)['subject'] == pin(INVENTORY)
    tasks=d['acquisition_tasks'];assert len(tasks)==12
    for i, task in enumerate(tasks):
        action=plan['evidence_actions'][i];card=handoff['binding_cards'][i]
        assert task['id']=='IPD%02d'%(i+1)==action['id']==card['id']
        assert task['exact_original_action']==action and action['exact_original_unit']==original['resolution_units'][i]
        assert task['responsible_function_only']==action['responsible_function_only']
        assert task['original_material_dependencies']==original['resolution_units'][i]['material_preparation_dependencies']
        assert task['candidate_source']==card['candidate_source'] and task['documentary_review_source']==card['documentary_review_source']
        assert rd(task['documentary_review_source']['path'])['subject']==task['candidate_source']
        assert task['actual_responsible_human'] is None and task['actual_sources_received']==[]
        assert task['actual_own_review'] is None and task['actual_reasoned_decision'] is None
        assert task['performed'] is False and task['completed'] is False and task['binding_satisfied'] is False
    assert tasks[4]['original_material_dependencies']==[]
    assert tasks[8]['original_material_dependencies']==['IPD%02d'%i for i in list(range(1,9))+[10,11,12]]
    assert d['first_genuine_input']==plan['first_genuine_input']==original['first_genuine_input']
    assert d['access_controls']==plan['access_controls']==original['access_controls']
    assert d['first_material_packet']['actual_supplier_or_custodian'] is None
    assert d['first_material_packet']['actual_material_or_gap_received'] is None
    assert d['first_material_packet']['actual_external_inquiry_authorized'] is False
    assert d['first_material_packet']['actual_material_received'] is False
    assert d['proposed_material_order']==plan['proposed_material_order']==original['proposed_material_order']
    assert d['order_semantics']==plan['order_semantics']==original['order_semantics']
    groups=d['proposed_material_order'];flat=[identity for group in groups for identity in group]
    assert len(groups)==5 and len(flat)==len(set(flat))==12
    assert set(flat)=={task['id'] for task in tasks}
    group_index={identity:i for i,group in enumerate(groups) for identity in group}
    for task in tasks:
        assert all(group_index[dep]<group_index[task['id']] for dep in task['original_material_dependencies'])
    assert d['source_record_guide']==plan['source_record_guide']
    assert d['actual_state']==plan['actual_state']
    assert d['execution_authorized_by_plan'] is False
    assert len(d['preserved_plan_controls'])==23 and all(d['preserved_plan_controls'].values())
    assert len(d['preserved_requirements'])==17 and len(d['preserved_requirements']['preserved_critical_boundaries'])==18
    assert d['original_payload_sources']['total_raw_bytes']==842209 and d['original_payload_sources']['new_handoff_automatically_attached'] is False
    assert len(d['conditional_dispositions'])==4 and all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_dispositions'])
    return dict(acquisition_tasks=12, unchanged_original_units=12, material_groups=5,
        scope_controls=len(d['scope_controls']), preserved_plan_controls=23, optional_guide_actual_fields_empty=True,
        unperformed_conditional_dispositions=4, input_pins=1540, preserved_published_files=1225,
        genuine_bindings_satisfied=0, actual_material_received=False, actual_external_inquiry_authorized=False,
        external_genuine_body_inventory=None, actual_attempts=0, actual_grant=False, actual_dispatch=False,D5_closed=False)


CASES=[]
for k in list(rd(PLAN)['scope_controls'])+EXTRA_CONTROLS:
    CASES.append((k,('scope_controls',k),False))
for k in rd(PLAN)['scope_controls']:
    CASES.append((k,('preserved_plan_controls',k),False))
for i in range(12):
    for k,v in [('actual_responsible_human','INVENTED'),('actual_sources_received',[{}]),('actual_own_review',{}),
                ('actual_reasoned_decision',{}),('performed',True),('completed',True),('binding_satisfied',True),
                ('conditional_genuine_work','INVENTED'),('expected_material_or_own_review_output','INVENTED')]:
        CASES.append(('task_%d_%s'%(i,k),('acquisition_tasks',i,k),v))
for k,v in rd(PLAN)['actual_state'].items():
    CASES.append(('state_'+k,('actual_state',k),1 if type(v) is int else not v if type(v) is bool else [{}] if v==[] else 'INVENTED'))
CASES.extend([
 ('first_input_invented',('first_material_packet','actual_material_or_gap_received'),{}),
 ('supplier_invented',('first_material_packet','actual_supplier_or_custodian'),'INVENTED'),
 ('external_inquiry_granted',('first_material_packet','actual_external_inquiry_authorized'),True),
 ('first_material_received',('first_material_packet','actual_material_received'),True),
 ('lead_needs_full_proof',('first_material_packet','identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead'),False),
 ('reference_as_access',('first_material_packet','expected_reference_not_actual_access_or_contact_permission'),False),
 ('external_route_no_own_faculty',('first_material_packet','external_route_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty'),False),
 ('execution_granted',('execution_authorized_by_plan',),True),
 ('guide_mandatory',('optional_output_record_guide','optional_not_required_to_supply_first_legitimate_lead'),False),
 ('guide_as_review',('optional_output_record_guide','actual_genuine_receipt_review_or_decision_created'),True),
 ('IPD09_self_grant_dependency',('acquisition_tasks',8,'original_material_dependencies'),['IPD09']),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('wrong_material_order',('proposed_material_order',),[['IPD09']]),
 ('payload_added',('original_payload_sources','new_handoff_automatically_attached'),True),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('inquiry_permission',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)
])
for i in range(4):
    CASES.append(('disposition_%d_performed'%i,('conditional_dispositions',i,'performed'),True))

def verify_pins(pins):
    assert len(pins)==1540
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
    return dict(schema='d5.i347-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/plan/twelve-acquisition-tasks/original-dependencies/outputs/first-material-route/reentry/phase checks,no historical audit execution or independent genuine scope/authority review.',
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1220'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1225 and seal['preserved_published1225']==preserved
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
