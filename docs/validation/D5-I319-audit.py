#!/usr/bin/env python3
"""I319 plan preparation controls only; no product, component or historical audit execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '6c32aeaf5052ed4c56324138046e8713712f5d01'
PLAN = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
HANDOFF = P+'D5-I317-IPD01-IPD12-CONSOLIDATED-HANDOFF-CANDIDATE.json'
LATEST = P+'D5-I318-I317-documentary-review.json'
OLD_SEAL = P+'D5-I318-integrity.json'
CANDIDATE = P+'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
CHECK = P+'D5-I319-preparation-check.json'
AUDIT = P+'D5-I319-audit.py'
SEAL = P+'D5-I319-integrity.json'
DOC = 'docs/design/D5-I319-IPD-GENUINE-EVIDENCE-PLAN.md'
FILES = {CANDIDATE,CHECK,AUDIT,SEAL,DOC}
PRIOR_FILES = {LATEST,OLD_SEAL,P+'D5-I318-I317-source-reconstruction.json',P+'D5-I318-audit.py',
               'docs/design/D5-I318-I317-IPD-HANDOFF-REENTRY-REVIEW.md'}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD_GENUINE_EVIDENCE_PLAN_PREPARED_ALL_BINDINGS_PENDING_NO_CONTACT_GRANT_OR_ADMISSION'

# Concrete handling by original binding; these are conditional instructions, not performed steps.
DETAILS = [
 ('Existing authority records/custodian references or exact source gap',
  'Preserve complete supplied antecedents and canonical aliases;map each allowed documentary-contact action to preexisting issuer faculty,scope,currentness/revocation,provenance and custody.Do not assign an issuer from Git/name/title or create retroactive authority.',
  'Does the actual complete preexisting chain establish own competent faculty for exactly this IP01 documentary contact?'),
 ('Existing operator appointment/eligibility and exact allowed actions',
  'Map supplied canonical operator/aliases and appointment/delegation to IPD01 source and documentary-only action limits;keep unverified lead separate from genuinely reviewed mapping.No enrollment or assignment.',
  'Are canonical operator,eligibility,appointment,scope and validity supported by the same genuine authority chain?'),
 ('Existing recipient/context/custody references and legitimate contact basis',
  'Preserve finite supplied human/alias list,context/custody function and contact provenance;show ambiguities rather than infer people from endpoints.No EA01/R06/R08 appointment required to supply a legitimate lead.',
  'Does own review establish each canonical human/alias and exact legitimate contact scope without treating Git/service labels as identity?'),
 ('Existing channel/endpoint/custodian/use-faculty and relevant constraints',
  'Map supplied finite exact endpoints to recipients,channel,custodian and own use faculty;preserve aliases/duplicates unless identity is genuinely established.Record required unknown size/service/access constraints as gaps.No discovery,probes,configuration or capacity inference from raw bytes.',
  'Are finite unique endpoints,recipient correspondence,own use authority and all actually required transport constraints established in the same scope?'),
 ('Already available exact I289 note/eight files;own content/scope review missing',
  'Carry forward original manifest and locally available raw bytes;the pending work is genuine own content/recipient/scope/denial review and incorporation in IPD09.No new file acquisition,extra attachment,export,dedup or compression to claim fit.',
  'Does the competent actor review exactly the original note/eight whole files for intended recipients/scope/denials,without confusing integrity with authority or transport fit?'),
 ('Existing closed action rule and supplied finite IPD03-05 mapping',
  'Bind proposed exact recipient/endpoint/payload mapping to one attempt per unique endpoint,denials and uncertainty limits;no prior endpoint approval or actual delivery required to propose the joint decision.No retry/followup/forward/fetch granted.',
  'Is the proposed finite action closed and consistent with IPD03-05,and does uncertainty require a new exact own decision before any further action?'),
 ('Existing source-supported authorization window/scope/revocation limits',
  'Preserve genuinely supplied validity/currentness/revocation evidence and source limits across issuer/operator/recipients/channel;record unknown/expired/conflicting claims.No invented date/deadline,host-date proof,polling or clock probe.',
  'Does the supplied genuine source establish the applicable interval/scope/currentness/revocation conditions rather than silence or preparation date?'),
 ('Existing exact denied-actions scope for genuine own incorporation',
  'Carry forward negative scope verbatim and ask own competent review to identify permission leaks/ambiguities under the exact proposed communication;no later-stage faculty or acceptance from preparing denials.',
  'Are all I289 denials actually incorporated without nomination,enrollment,EA authority,intake,verification,execution,configuration or quota permissions?'),
 ('Genuine competent exact joint decision when actual required material is sufficient',
  'Genuine own actor reviews complete actually required IPD01-08/10-12 sources/rules in same scope and produces reasoned authorize-exact/reject/defer body with locators/bytes/digests/provenance and exact actors/endpoints/payload/interval/controls.Binding/endpoint approvals may be expressed jointly,no earlier IPD09 grant or satisfied flags.No automatic dispatch.',
  'Does the actual decision actor have preexisting exact faculty and establish genuine material sufficiency,or reasonedly reject/defer under own authority?'),
 ('Existing change/invalidation rule for genuine own review',
  'Preserve originals and a before/after rule covering source/actor/note/file/digest/recipient/channel/endpoint/custodian/operator/issuer/scope/epoch/policy/validity;invalidate affected A01-A08 before progress,fresh own review/decision before changed action.No actual change,transfer,supersession or rebind invented.',
  'Does the reviewed rule prevent changed scope from inheriting prior proof/approval/acceptance and require a new exact decision before action?'),
 ('Predecision own trace-rule/faculty/scope;actual future outcome not yet due',
  'Prepare genuine own review of trace/custody/provenance/uncertainty rule and faculty/scope before positive IPD09.Keep actual outcome/receipt/ID-time/context return null/deferred until separately genuinely authorized and performed future delivery.No future event required for first grant and no waiver of trace rule.',
  'Are predecision trace faculty/rule properly reviewable,with actual later annotation separated and ack not treated as authority/authenticity/acceptance?'),
 ('Known documentary gap inventory;genuine own sufficiency/gap review missing',
  'For each actually required missing/rejected/incompatible binding preserve reason,expected existing material,own source/access scope,dependencies/assumptions/changes and reentry information.No global absence,external zero,conditional approval of blanks or future not-yet-due outcome as predecision gap.No self approval or new entry gate.',
  'Are all actually required predecision bodies/bindings/faculty complete for a positive decision,or is a genuine own reasoned reject/defer still needed?'),
]
SCOPE_KEYS = [
 'plan_only_no_material_contact_delivery_or_decision_performed',
 'original_twelve_bindings_groups_and_material_dependencies_not_new_lots_or_gates',
 'first_legitimate_context_reference_custodian_or_gap_before_DB01_IPD_or_request_approval',
 'record_guide_not_mandatory_lead_intake_checklist_or_new_protocol_acceptance',
 'external_inquiry_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty',
 'expected_sources_not_received_material_or_contact_permission_no_missing_grant_bootstrap',
 'IPD05_local_payload_available_own_content_review_missing_no_new_payload_acquisition',
 'IPD09_joint_binding_endpoint_decision_no_prior_self_grant_or_presatisfied_flags',
 'IPD11_trace_rule_faculty_scope_predecision_actual_outcome_only_after_authorized_performed_future_delivery',
 'IPD12_no_self_approval_future_event_gap_or_global_absence_inference',
 'any_actually_required_missing_source_binding_faculty_scope_currentness_constraint_no_grant_no_send_SD01',
 'no_genuine_reject_defer_or_positive_decision_fabricated_from_plan_PASS_or_pending_state',
 'no_invented_people_channels_calendar_provider_duration_external_count_or_unavailable_response',
 'no_auto_dispatch_after_collection_review_decision_annotation_separate_authorized_action_before_dispatch',
 'original_attempt_denial_change_uncertainty_no_free_retry_and_all_inherited_boundaries_intact',
 'affected_A01_A08_invalidation_before_progress_no_transfer_supersession_rebind',
 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_or_Reader_input',
 'full_DB01_A01_RT02_RT05_genuine_R06_R08_not_satisfied_by_IPD_contact_permission',
 'all14_exclusions_no_W02_acceptance_future_roster_CE10_reverse_gate_or_blanket_R01_R02',
 'both_Readers_global_costs_caps_guards_outputs_quotas_reserves_unchanged_no_fit_CPU900_or_free_work',
 'CE12_private_deferred_no_final_event_new_entry_prelaunch_condition_claim_not_own_precondition',
 'same_assistant_checks_not_genuine_competent_independent_authority_review_or_R08_acceptance',
 'no_product_component_crypto_probe_config_or_quota_reserve_change',
]
RECORD_FIELDS = ['existing_body_or_reference_locator','canonical_subject_aliases_or_known_unknowns',
 'source_issuer_provider_custodian_and_provenance','own_read_supply_custody_access_basis',
 'available_body_bytes_digest_complete_antecedents_or_exact_gap','claimed_allowed_denied_scope_and_validity_revocation',
 'affected_bindings_dependencies_assumptions_changes','actual_own_review_actor_faculty_scope_and_reasons',
 'actual_decision_body_locator_bytes_digest_provenance']

def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)
def input_pins():
    return {**rd(P+'D5-I318-I317-source-reconstruction.json')['input_pins'],**{p:sha(p) for p in PRIOR_FILES}}

def build():
    plan,handoff=rd(PLAN),rd(HANDOFF)
    actions=[]
    for i,(title,handling,question) in enumerate(DETAILS):
        unit=plan['resolution_units'][i]
        actions.append(dict(id=unit['id'],topic=unit['topic'],original_unit_source=pin(PLAN,'/resolution_units/'+str(i)),
          exact_original_unit=unit,handoff_card_source=pin(HANDOFF,'/binding_cards/'+str(i)),
          title=title,responsible_function_only=unit['responsible_function_only'],
          original_material_dependencies=unit['material_preparation_dependencies'],
          material_to_supply_or_rule_to_review=unit['required_genuine_or_existing_material'],
          conditional_handling=handling,genuine_own_review_question=question,
          required_result=unit['expected_result'],original_own_review_rule=unit['own_review_and_decision_rule'],
          original_stop_rule=unit['stop_or_failure_rule'],actual_supplier_or_reviewer=None,
          actual_sources_received=[],actual_own_review=None,actual_reasoned_decision=None,
          performed=False,completed=False,binding_satisfied=False))
    return dict(schema='d5.i319-ipd-genuine-evidence-plan-candidate.v1',increment='I319',date='2026-11-30',timezone='Europe/Madrid',
      base_commit=BASE,plan_id='IPD291-GENUINE-EVIDENCE-PLAN-CANDIDATE-01',status=STATUS,
      original_plan=pin(PLAN),handoff=pin(HANDOFF),latest_review=pin(LATEST),input_pins=input_pins(),
      first_genuine_input=plan['first_genuine_input'],access_controls=plan['access_controls'],
      proposed_material_order=plan['proposed_material_order'],order_semantics=plan['order_semantics'],
      evidence_actions=actions,preserved_requirements=handoff['preserved_requirements'],
      original_payload_sources=handoff['original_payload_sources'],
      source_record_guide=dict(fields=RECORD_FIELDS,actual_record={k:None for k in RECORD_FIELDS},
         actual_record_created=False,actual_material_received=False,actual_verified_or_accepted=False,
         optional_guide_not_prerequisite_for_legitimate_lead=True,
         complete_actually_required_bodies_and_own_review_still_needed_for_positive_decision=True),
      conditional_dispositions=[
       dict(kind='LEGITIMATE_LEAD_OR_EXACT_GAP',rule='Preserve supplied existing context/reference/custodian/gap and own provenance/access basis as unverified;can precede DB01/IPD approval.No lookup/contact/fetch or full-proof prerequisite to propose lead.',actual_result=None,performed=False),
       dict(kind='REQUIRED_SOURCE_OR_FACULTY_MISSING',rule='Keep actual binding pending,no grant/no send,SD01/no admission;only genuine own competent actor can reasonedly defer/reject.No assistant decision or global absence inferred.',actual_result=None,performed=False),
       dict(kind='COMPLETE_ACTUALLY_REQUIRED_PREDECISION_MATERIAL',rule='Only genuine competent own actor may establish sufficiency and issue exact joint IPD09 decision;binding/endpoint approvals joint,no earlier self grant or actual future outcome prerequisite.No automatic dispatch.',actual_result=None,performed=False),
       dict(kind='CHANGED_OR_CONFLICTING_MATERIAL',rule='Preserve originals/unknowns/assumptions/dependencies,identify affected A01-A08 and invalidate before progress;fresh own review/decision before changed action.No proof/approval/acceptance transfer,rebind or automatic retry.',actual_result=None,performed=False)],
      actual_state=dict(coordinator=None,suppliers_or_custodians=None,reviewers_or_decision_authority=None,
         channel_or_endpoints=None,calendar_or_duration=None,external_genuine_body_inventory=None,
         genuine_sources_received=[],genuine_own_reviews=[],genuine_decisions=[],actual_dispatches_or_receipts=[],
         genuine_bindings_satisfied=0,actual_attempts=0,actual_grant=False,request_sent=False,handoff_sent=False,
         IP01_completed=False,IP02_started=False,SD01_active=True),
      scope_controls={k:True for k in SCOPE_KEYS},
      current_effect={**rd(LATEST)['current_effect'],'IPD_genuine_evidence_acquisition_plan_documentary_prepared':True},
      producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
      publication=dict(commit_and_push_requested=True,publication_not_genuine_receipt_review_authority_contact_permission_or_acceptance=True))

def inspect(d):
    # Exact preparation contract plus original source/graph/material checks,not independent semantic review.
    assert d==build(),'preparation contract changed'
    plan,handoff=rd(PLAN),rd(HANDOFF)
    ids=['IPD%02d'%i for i in range(1,13)];seen=set()
    assert [a['id'] for a in d['evidence_actions']]==ids
    assert len(d['proposed_material_order'])==5
    for group in d['proposed_material_order']:
        assert not seen.intersection(group)
        for identity in group:
            assert set(plan['resolution_units'][ids.index(identity)]['material_preparation_dependencies'])<=seen
        seen.update(group)
    assert seen==set(ids)
    for i,a in enumerate(d['evidence_actions']):
        assert a['exact_original_unit']==handoff['binding_cards'][i]['exact_inventory_row']['exact_unit']
        assert a['exact_original_unit']['exact_requirement']==handoff['binding_cards'][i]['exact_inventory_row']['exact_requirement']
        assert not a['performed'] and not a['completed'] and not a['binding_satisfied']
    q=rd(handoff['original_payload_sources']['message']['path'])
    note=q['exact_proposed_message']['exact_requirement'];raw=note['text'].encode('utf-8')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256']
    files=q['exact_proposed_attachments'];assert len(files)==8 and sum(f['bytes'] for f in files)==839704
    for f in files:
        assert len((ROOT/f['path']).read_bytes())==f['bytes'] and sha(f['path'])==f['sha256'] and f['whole_document'] is True
    return dict(original_bindings=12,original_preparation_groups=5,scope_controls=len(SCOPE_KEYS),source_guide_fields=len(RECORD_FIELDS),
      conditional_dispositions=4,original_payload_raw_bytes=842209,actual_material_receipts=0,genuine_bindings_satisfied=0,
      external_genuine_body_count=None,actual_attempts=0,actual_grant=False,actual_dispatch=False,D5_closed=False)

CASES=[]
for i in range(12):
    CASES.extend([('binding_%02d_performed'%i,('evidence_actions',i,'performed'),True),
      ('binding_%02d_satisfied'%i,('evidence_actions',i,'binding_satisfied'),True),
      ('binding_%02d_source_received'%i,('evidence_actions',i,'actual_sources_received'),[{}])])
for key in SCOPE_KEYS:CASES.append((key,('scope_controls',key),False))
CASES.extend([
 ('missing_action',('evidence_actions',),[]),('grant_first_order',('proposed_material_order',),[['IPD09']]),
 ('guide_required_for_lead',('source_record_guide','optional_guide_not_prerequisite_for_legitimate_lead'),False),
 ('guide_received',('source_record_guide','actual_material_received'),True),
 ('guide_accepted',('source_record_guide','actual_verified_or_accepted'),True),
 ('supplier_invented',('actual_state','suppliers_or_custodians'),'INVENTED'),
 ('schedule_invented',('actual_state','calendar_or_duration'),'INVENTED'),
 ('external_count_zero',('actual_state','external_genuine_body_inventory'),0),
 ('grant',('actual_state','actual_grant'),True),('dispatch',('actual_state','handoff_sent'),True),
 ('attempt_consumed',('actual_state','actual_attempts'),1),('IP01_complete',('actual_state','IP01_completed'),True),
 ('disposition_performed',('conditional_dispositions',2,'performed'),True),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('trace_rule_waived',('preserved_requirements','excluded_future_event_fields','required_own_trace_rule_and_authority_not_waived'),False),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('external_inquiry_granted',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)])

def verify_pins(pins):
    assert len(pins)==1400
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
        node[path[-1]]=value
        try:inspect(m)
        except AssertionError:rejected.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return dict(schema='d5.i319-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,
      input_pins=1400,preserved_published_files=1085,rejected_mutations=rejected,
      method='Exact own preparation contract/source/unit/graph/raw-payload checks,no historical auditor import/execution or independent genuine sufficiency/authority review.',
      publication_limit='Global exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.',
      current_effect=d['current_effect'])

def publication_check():
    baseline = rd(P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json')['publication_hygiene']['baseline_location_category_findings']
    result = subprocess.run(['python3','scripts/check-publication.py'],cwd=ROOT,text=True,capture_output=True)
    assert result.returncode == 1 and [s.strip() for s in result.stdout.splitlines() if s.startswith('  ')] == baseline
    checker = runpy.run_path(str(ROOT/'scripts/check-publication.py'))
    for path in FILES:
        raw = (ROOT/path).read_bytes()
        assert checker['check_path'](path) is None and len(raw) <= checker['MAX_TEXT_BYTES'] and b'\0' not in raw
        content = raw.decode()
        assert all(not pattern.search(content) for _,pattern in checker['SECRET_PATTERNS']),path
        assert all(checker['PLACEHOLDERS'].search(m.group(1)) for m in checker['CREDENTIAL_ASSIGNMENT'].finditer(content)),path
    return dict(global_exit=1,unchanged_historical_findings=37,new_file_findings=0,global_PASS=False)

def main():
    d=rd(CANDIDATE);verify_pins(d['input_pins']);assert preparation_check(d)==rd(CHECK)
    old=rd(OLD_SEAL);preserved={**old['preserved_published1080'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1085 and seal['preserved_published1085']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==d['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines())
    assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,checks=inspect(d),rejected_mutations=len(CASES),input_pins=1400,
      preserved_published_files=1085,publication=publication_check()),sort_keys=True))
if __name__=='__main__':main()
