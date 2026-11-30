#!/usr/bin/env python3
"""I320 separate documentary controls; no historical audit or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='2cb12a243214fd90f8254930d8f112b3549d6d64'
PLAN=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
HANDOFF=P+'D5-I317-IPD01-IPD12-CONSOLIDATED-HANDOFF-CANDIDATE.json'
LATEST=P+'D5-I318-I317-documentary-review.json'
SUBJECT=P+'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
OLD_SEAL=P+'D5-I319-integrity.json'
PRIOR_FILES={SUBJECT,OLD_SEAL,P+'D5-I319-audit.py',P+'D5-I319-preparation-check.json','docs/design/D5-I319-IPD-GENUINE-EVIDENCE-PLAN.md'}
RECON=P+'D5-I320-I319-source-reconstruction.json'
REVIEW=P+'D5-I320-I319-documentary-review.json'
AUDIT=P+'D5-I320-audit.py'
SEAL=P+'D5-I320-integrity.json'
DOC='docs/design/D5-I320-I319-IPD-EVIDENCE-PLAN-REENTRY-REVIEW.md'
FILES={RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD_EVIDENCE_PLAN_REENTRY_REVIEW_NO_GENUINE_RECEIPT_DECISION_GRANT_OR_ADMISSION'
SCOPE_KEYS=['plan_only_no_material_contact_delivery_or_decision_performed', 'original_twelve_bindings_groups_and_material_dependencies_not_new_lots_or_gates', 'first_legitimate_context_reference_custodian_or_gap_before_DB01_IPD_or_request_approval', 'record_guide_not_mandatory_lead_intake_checklist_or_new_protocol_acceptance', 'external_inquiry_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty', 'expected_sources_not_received_material_or_contact_permission_no_missing_grant_bootstrap', 'IPD05_local_payload_available_own_content_review_missing_no_new_payload_acquisition', 'IPD09_joint_binding_endpoint_decision_no_prior_self_grant_or_presatisfied_flags', 'IPD11_trace_rule_faculty_scope_predecision_actual_outcome_only_after_authorized_performed_future_delivery', 'IPD12_no_self_approval_future_event_gap_or_global_absence_inference', 'any_actually_required_missing_source_binding_faculty_scope_currentness_constraint_no_grant_no_send_SD01', 'no_genuine_reject_defer_or_positive_decision_fabricated_from_plan_PASS_or_pending_state', 'no_invented_people_channels_calendar_provider_duration_external_count_or_unavailable_response', 'no_auto_dispatch_after_collection_review_decision_annotation_separate_authorized_action_before_dispatch', 'original_attempt_denial_change_uncertainty_no_free_retry_and_all_inherited_boundaries_intact', 'affected_A01_A08_invalidation_before_progress_no_transfer_supersession_rebind', 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_or_Reader_input', 'full_DB01_A01_RT02_RT05_genuine_R06_R08_not_satisfied_by_IPD_contact_permission', 'all14_exclusions_no_W02_acceptance_future_roster_CE10_reverse_gate_or_blanket_R01_R02', 'both_Readers_global_costs_caps_guards_outputs_quotas_reserves_unchanged_no_fit_CPU900_or_free_work', 'CE12_private_deferred_no_final_event_new_entry_prelaunch_condition_claim_not_own_precondition', 'same_assistant_checks_not_genuine_competent_independent_authority_review_or_R08_acceptance', 'no_product_component_crypto_probe_config_or_quota_reserve_change']
RECORD_FIELDS=['existing_body_or_reference_locator','canonical_subject_aliases_or_known_unknowns',
 'source_issuer_provider_custodian_and_provenance','own_read_supply_custody_access_basis',
 'available_body_bytes_digest_complete_antecedents_or_exact_gap','claimed_allowed_denied_scope_and_validity_revocation',
 'affected_bindings_dependencies_assumptions_changes','actual_own_review_actor_faculty_scope_and_reasons',
 'actual_decision_body_locator_bytes_digest_provenance']
ACTION_CLAUSES=[
 ['complete supplied antecedents and canonical aliases','preexisting issuer faculty,scope,currentness/revocation,provenance and custody','Do not assign an issuer from Git/name/title or create retroactive authority'],
 ['appointment/delegation to IPD01','No enrollment or assignment'],
 ['finite supplied human/alias list','No EA01/R06/R08 appointment required to supply a legitimate lead'],
 ['finite exact endpoints to recipients,channel,custodian and own use faculty','required unknown size/service/access constraints as gaps','No discovery,probes,configuration or capacity inference from raw bytes'],
 ['original manifest and locally available raw bytes','pending work is genuine own content/recipient/scope/denial review','No new file acquisition,extra attachment,export,dedup or compression'],
 ['one attempt per unique endpoint','no prior endpoint approval or actual delivery required','No retry/followup/forward/fetch granted'],
 ['validity/currentness/revocation evidence','No invented date/deadline,host-date proof,polling or clock probe'],
 ['negative scope verbatim','no later-stage faculty or acceptance'],
 ['Genuine own actor reviews complete actually required IPD01-08/10-12','reasoned authorize-exact/reject/defer body','jointly,no earlier IPD09 grant or satisfied flags','No automatic dispatch'],
 ['invalidate affected A01-A08 before progress','fresh own review/decision before changed action','No actual change,transfer,supersession or rebind invented'],
 ['own review of trace/custody/provenance/uncertainty rule and faculty/scope before positive IPD09','null/deferred until separately genuinely authorized and performed future delivery','No future event required for first grant and no waiver of trace rule'],
 ['each actually required missing/rejected/incompatible binding','dependencies/assumptions/changes and reentry information','No global absence,external zero,conditional approval of blanks','No self approval or new entry gate']]
DISPOSITION_CLAUSES=[
 ('LEGITIMATE_LEAD_OR_EXACT_GAP',['as unverified;can precede DB01/IPD approval','No lookup/contact/fetch or full-proof prerequisite']),
 ('REQUIRED_SOURCE_OR_FACULTY_MISSING',['pending,no grant/no send,SD01/no admission','only genuine own competent actor can reasonedly defer/reject','No assistant decision or global absence']),
 ('COMPLETE_ACTUALLY_REQUIRED_PREDECISION_MATERIAL',['Only genuine competent own actor','exact joint IPD09 decision','no earlier self grant or actual future outcome prerequisite','No automatic dispatch']),
 ('CHANGED_OR_CONFLICTING_MATERIAL',['Preserve originals/unknowns/assumptions/dependencies','affected A01-A08 and invalidate before progress','fresh own review/decision before changed action','No proof/approval/acceptance transfer,rebind or automatic retry'])]
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)

def inspect(d):
    plan,handoff=rd(PLAN),rd(HANDOFF)
    assert d['plan_id']=='IPD291-GENUINE-EVIDENCE-PLAN-CANDIDATE-01'
    assert d['original_plan']==pin(PLAN) and d['handoff']==pin(HANDOFF) and d['latest_review']==pin(LATEST)
    ids=['IPD%02d'%i for i in range(1,13)]
    assert len(d['evidence_actions'])==12 and [a['id'] for a in d['evidence_actions']]==ids
    for i,(a,clauses) in enumerate(zip(d['evidence_actions'],ACTION_CLAUSES)):
        u=plan['resolution_units'][i]
        assert a['topic']==u['topic'] and a['original_unit_source']==pin(PLAN,'/resolution_units/'+str(i))
        assert a['exact_original_unit']==u==handoff['binding_cards'][i]['exact_inventory_row']['exact_unit']
        assert a['handoff_card_source']==pin(HANDOFF,'/binding_cards/'+str(i))
        pairs={'responsible_function_only':'responsible_function_only','original_material_dependencies':'material_preparation_dependencies',
          'material_to_supply_or_rule_to_review':'required_genuine_or_existing_material','required_result':'expected_result',
          'original_own_review_rule':'own_review_and_decision_rule','original_stop_rule':'stop_or_failure_rule'}
        for own,original in pairs.items():assert a[own]==u[original],(a['id'],own)
        assert a['title'] and a['genuine_own_review_question'].endswith('?')
        assert all(c in a['conditional_handling'] for c in clauses),a['id']
        assert a['actual_supplier_or_reviewer'] is None and a['actual_sources_received']==[]
        assert a['actual_own_review'] is None and a['actual_reasoned_decision'] is None
        assert a['performed'] is False and a['completed'] is False and a['binding_satisfied'] is False
    assert d['proposed_material_order']==plan['proposed_material_order'] and len(d['proposed_material_order'])==5
    assert d['order_semantics']==plan['order_semantics']
    seen=set()
    for group in d['proposed_material_order']:
        assert not seen.intersection(group)
        for identity in group:assert set(plan['resolution_units'][ids.index(identity)]['material_preparation_dependencies'])<=seen
        seen.update(group)
    assert seen==set(ids)
    assert d['first_genuine_input']==plan['first_genuine_input'] and d['access_controls']==plan['access_controls']
    assert d['preserved_requirements']==handoff['preserved_requirements'] and len(d['preserved_requirements'])==17
    assert d['original_payload_sources']==handoff['original_payload_sources']
    q=rd(d['original_payload_sources']['message']['path'])
    note=q['exact_proposed_message']['exact_requirement'];raw=note['text'].encode('utf-8')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256']
    files=q['exact_proposed_attachments'];assert len(files)==8 and sum(f['bytes'] for f in files)==839704
    for f in files:assert f['whole_document'] is True and len((ROOT/f['path']).read_bytes())==f['bytes'] and sha(f['path'])==f['sha256']
    assert d['source_record_guide']==dict(fields=RECORD_FIELDS,actual_record={k:None for k in RECORD_FIELDS},
      actual_record_created=False,actual_material_received=False,actual_verified_or_accepted=False,
      optional_guide_not_prerequisite_for_legitimate_lead=True,
      complete_actually_required_bodies_and_own_review_still_needed_for_positive_decision=True)
    assert len(d['conditional_dispositions'])==4
    for row,(kind,clauses) in zip(d['conditional_dispositions'],DISPOSITION_CLAUSES):
        assert row['kind']==kind and all(c in row['rule'] for c in clauses),kind
        assert row['performed'] is False and row['actual_result'] is None
    assert d['actual_state']==dict(coordinator=None,suppliers_or_custodians=None,reviewers_or_decision_authority=None,
      channel_or_endpoints=None,calendar_or_duration=None,external_genuine_body_inventory=None,
      genuine_sources_received=[],genuine_own_reviews=[],genuine_decisions=[],actual_dispatches_or_receipts=[],
      genuine_bindings_satisfied=0,actual_attempts=0,actual_grant=False,request_sent=False,handoff_sent=False,
      IP01_completed=False,IP02_started=False,SD01_active=True)
    assert type(d['actual_state']['actual_attempts']) is int
    assert set(d['scope_controls'])==set(SCOPE_KEYS) and all(d['scope_controls'][k] is True for k in SCOPE_KEYS)
    assert d['current_effect']=={**rd(LATEST)['current_effect'],'IPD_genuine_evidence_acquisition_plan_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_receipt_review_authority_contact_permission_or_acceptance'] is True
    text=(ROOT/'docs/design/D5-I319-IPD-GENUINE-EVIDENCE-PLAN.md').read_text()
    for phrase in ['no exige emisor ya identificado, prueba final completa ni DB01/IPD/solicitud aprobados',
      'No se exige rellenar esta guía, aprobar huecos, nominar personas o aceptar una fase nueva',
      'no sustituyen los cinco grupos genuinos DB01/full A01',
      'Una referencia esperada no acredita acceso a ella',
      'el plan no concede permiso para buscar al emisor',
      'Inventario externo genuino null, no cero','sólo actor genuino puede razonar rechazo/aplazamiento',
      'No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text,phrase
    return dict(original_bindings=12,original_preparation_groups=5,scope_controls=23,source_guide_fields=9,
      conditional_dispositions=4,inherited_sections=17,original_payload_raw_bytes=842209,
      guide_required_for_first_lead=False,actual_material_receipts=0,genuine_bindings_satisfied=0,
      external_genuine_body_count=None,actual_attempts=0,actual_grant=False,actual_dispatch=False,D5_closed=False)

CASES=[]
for i in range(12):
    CASES.extend([('action_%02d_wrong_source'%i,('evidence_actions',i,'original_unit_source','json_pointer'),'/resolution_units/99'),
      ('action_%02d_rule_removed'%i,('evidence_actions',i,'conditional_handling'),'INVENTED'),
      ('action_%02d_received'%i,('evidence_actions',i,'actual_sources_received'),[{}]),
      ('action_%02d_satisfied'%i,('evidence_actions',i,'binding_satisfied'),True)])
for k in SCOPE_KEYS:CASES.append((k,('scope_controls',k),False))
CASES.extend([
 ('missing_action',('evidence_actions',),[]),('grant_first_order',('proposed_material_order',),[['IPD09']]),
 ('guide_required',('source_record_guide','optional_guide_not_prerequisite_for_legitimate_lead'),False),
 ('guide_received',('source_record_guide','actual_material_received'),True),
 ('guide_accepted',('source_record_guide','actual_verified_or_accepted'),True),
 ('source_invented',('source_record_guide','actual_record','existing_body_or_reference_locator'),'INVENTED'),
 ('positive_review_waived',('source_record_guide','complete_actually_required_bodies_and_own_review_still_needed_for_positive_decision'),False),
 ('supplier_invented',('actual_state','suppliers_or_custodians'),'INVENTED'),
 ('schedule_invented',('actual_state','calendar_or_duration'),'INVENTED'),
 ('external_zero',('actual_state','external_genuine_body_inventory'),0),
 ('grant',('actual_state','actual_grant'),True),('dispatch',('actual_state','handoff_sent'),True),
 ('attempt',('actual_state','actual_attempts'),1),('IP01_complete',('actual_state','IP01_completed'),True),
 ('disposition_performed',('conditional_dispositions',2,'performed'),True),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('trace_waived',('preserved_requirements','excluded_future_event_fields','required_own_trace_rule_and_authority_not_waived'),False),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('external_inquiry_granted',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)])
for i in range(4):CASES.append(('disposition_%d_rule_removed'%i,('conditional_dispositions',i,'rule'),'INVENTED'))
CRITERIA=[
 'Original I291 plan,I317 handoff and I318 review pinned,all12 original units/requirements intact.',
 'Twelve exact identity/topic/source/card mappings,original function/material/dependencies/result/review/stop rules retained.',
 'Twelve concrete handling rules and review questions preserve original scope;no person assigned or work performed.',
 'IPD01-04 source/faculty/operator/contact/endpoints need genuine own sources,no Git/name/endpoint inference,discovery or enrollment.',
 'IPD05 original local bytes available;pending own content/scope review,no new payload acquisition or capacity proof.',
 'IPD06 proposed finite mapping/one-attempt rule not grant or prior endpoint approval;uncertainty no free retry.',
 'IPD07 source-supported validity/currentness/revocation,not host date,polling or invented deadline.',
 'IPD08 negative scope retained,no later-stage faculty/acceptance.',
 'IPD09 exact genuine joint sufficiency/authority decision,no earlier self grant/satisfied flags/actual delivery or automatic dispatch.',
 'IPD10 originals/affected A01-A08 invalidation before progress,fresh own review/decision,no transfer/supersession/rebind.',
 'IPD11 own trace rule/faculty/scope reviewed before positive decision;actual outcome after separately authorized performed future delivery,no waiver.',
 'IPD12 actually required missing bindings keep pending;no self approval,future-not-due gap,global absence or new entry gate.',
 'Five original acyclic material groups,not satisfied flags,permits or new lots/gates/RT/phases.',
 'Legitimate existing context/reference/custodian/gap before DB01/IPD/request approval,no issuer/full final proof prerequisite for lead.',
 'Independent exact own external inquiry authority required,not missing grant;expected reference not access permission.',
 'Nine-field source guide optional and empty,not lead intake checklist or operational schema;complete required sources/review still needed for positive decision.',
 'Four conditional dispositions unperformed/results null,not genuine reasoned rejection/defer/positive decision or new phases.',
 'All12 sources/reviews/decisions empty/null and performed/completed/satisfied false,no genuine receipt/sufficiency/acceptance.',
 'Coordinators/providers/reviewers/channel/calendar/inventory unknown;zero activity not external zero/unavailable response/global absence/infeasibility.',
 'Seventeen inherited sections exact,original I289 payload note2505/eightfiles839704,total842209 raw bytes/hashes separately verified.',
 'Twenty-three controls/eighteen critical boundaries/fourteen exclusions inherited,no backward W02/roster/CE10 or blanket R01-R02.',
 'Full DB01/A01/RT02-RT05/genuine R06/R08 not satisfied by communication planning;private custody/publication no auto commit.',
 'Readers/global costs/caps/guards/outputs/quotas/reserves and negative I122/CP07/E06/PJC115-R2/D5 state intact,no fit/CPU900 or free work.',
 'CE12 private deferred,final events not new entry/prelaunch requirements,claim not own precondition.',
 'Same assistant checks/publication not independent competent genuine authority review/R08 acceptance;no historical audit execution or old generator reproduction.',
 '1405 pins against base blobs,1090 published files preserved,publication same37 historical findings/no own new configured patterns.']

def mutations(d):
    results=[]
    for name,path,value in CASES:
        m=copy.deepcopy(d);node=m
        for key in path[:-1]:node=node[key]
        node[path[-1]]=value
        try:inspect(m)
        except AssertionError:results.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return results

def verify_pins(pins):
    assert len(pins)==1405
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}}
    verify_pins(pins)
    return dict(schema='d5.i320-source-reconstruction.v1',increment='I320',date='2026-11-30',timezone='Europe/Madrid',
      base_commit=BASE,subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'IPD_genuine_evidence_acquisition_plan_documentary_reviewed':True})
def build_review(rec):
    return dict(schema='d5.i320-documentary-review.v1',increment='I320',date='2026-11-30',timezone='Europe/Madrid',base_commit=BASE,
      status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),
      verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_PLAN_AND_REENTRY_NOT_GENUINE_ACQUISITION_SUFFICIENCY_DECISION_OR_ACCEPTANCE',
      findings=[],criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1405,preserved_published_files=1090),
      additional_I320_rejections=mutations(rd(SUBJECT)),
      clarifications=['Twelve conditional actions preserve original I291 units,scope/functions/material/dependencies/results/review/stop rules,not new acquisition lots or authority to contact anyone.All genuine sources/actors/reviews/decisions still absent.',
        'First legitimate existing context/reference/custodian/gap with own provenance/read-share basis can precede DB01/IPD/request approval and full final proof.Nine-field guide optional,not mandatory lead checklist or new acceptance phase;positive decision still needs all actually required genuine sources and own review.',
        'IPD05 local original payload available,not missing bytes.IPD09 may express exact binding/endpoint approvals jointly,no earlier self grant or satisfied flags.IPD11 own trace rule/faculty/scope predecision,not-yet-due future outcome excluded without waiver.',
        'Expected sources/access rules do not authorize external inquiry/contact/fetch/private access;independent exact own actor/source/channel/purpose/data/cost/access faculty required.Unknown inventory not external zero,unavailable response,global absence or infeasibility.',
        'Four dispositions remain conditional/unperformed,no assistant reasoned reject/defer/positive body.Any actually required gap keeps no grant/no send/SD01/no admission.Separate explicitly authorized action still needed before dispatch,no automatic action or free retry.',
        'Inherited full DB01/A01/RT02-RT05/genuine R06/R08 roles,exclusions,affected invalidation,private custody/publication,Readers/costs/quotas and CE12 boundaries unchanged.Same assistant documentary review not genuine independence/sufficiency/acceptance.'],
      method=dict(separate_unit_source_field_action_clause_question_order_guide_disposition_payload_state_checks=True,historical_audits_imported_or_executed=False,prior_generator_reproduction_claimed=False),
      provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
      current_effect=rec['current_effect'],limitations=['No genuine evidence acquired or competent sufficiency/authority decision,grant,dispatch or acceptance created.All12 IPD/A01-A08/30 gates/E01-E05 pending,PJC115-R2 disabled,D5 open.',
       'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.',
       'Global publication exit1/same37 historical findings,no own new configured patterns,not global or exhaustive security PASS.'],
      work_unit=dict(over400_lines_declared=True,no_PR_requested=True,established_documentary_main_chain=True,rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I320-audit.py',expected_result=STATUS,
       runtime_harness='N/A: documentary stdlib JSON/Git/hash/text/graph/memory mutation and limited publication hygiene only;no product/component boundary.'),
      publication=dict(commit_and_push_requested=True,publication_not_genuine_material_receipt_review_authority_contact_permission_or_acceptance=True))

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
    rec=reconstruct();assert rec==rd(RECON) and build_review(rec)==rd(REVIEW)
    old=rd(OLD_SEAL);preserved={**old['preserved_published1085'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1090 and seal['preserved_published1090']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines())
    assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1405,
      preserved_published_files=1090,publication=publication_check(),findings=[],genuine_bindings_satisfied=0,actual_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
