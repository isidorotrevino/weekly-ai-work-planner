#!/usr/bin/env python3
"""I330 separate documentary review controls; no historical audit or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='d87fb343e419cb128839c2b6580790b9e9a926ee'
PLAN=P+'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR=P+'D5-I301-IPD05-EXACT-PAYLOAD-CANDIDATE.json'
PRIOR_REVIEW=P+'D5-I302-I301-documentary-review.json'
LATEST=P+'D5-I328-I327-documentary-review.json'
SUBJECT=P+'D5-I329-IPD05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE.json'
OLD_SEAL=P+'D5-I329-integrity.json'
PRIOR_FILES={SUBJECT,OLD_SEAL,P+'D5-I329-audit.py',P+'D5-I329-preparation-check.json','docs/design/D5-I329-IPD05-EXACT-PAYLOAD-EVIDENCE.md'}
RECON=P+'D5-I330-I329-source-reconstruction.json'
REVIEW=P+'D5-I330-I329-documentary-review.json'
AUDIT=P+'D5-I330-audit.py'
SEAL=P+'D5-I330-integrity.json'
DOC='docs/design/D5-I330-I329-IPD05-LOCAL-INTEGRITY-GENUINE-REVIEW.md'
FILES={RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD05_LOCAL_INTEGRITY_GENUINE_REVIEW_BOUNDARY_CHECKED_NO_GENUINE_REVIEW_GRANT_OR_ADMISSION'
SCOPE_KEYS=['plan_only_no_material_contact_delivery_or_decision_performed', 'original_twelve_bindings_groups_and_material_dependencies_not_new_lots_or_gates', 'first_legitimate_context_reference_custodian_or_gap_before_DB01_IPD_or_request_approval', 'record_guide_not_mandatory_lead_intake_checklist_or_new_protocol_acceptance', 'external_inquiry_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty', 'expected_sources_not_received_material_or_contact_permission_no_missing_grant_bootstrap', 'IPD05_local_payload_available_own_content_review_missing_no_new_payload_acquisition', 'IPD09_joint_binding_endpoint_decision_no_prior_self_grant_or_presatisfied_flags', 'IPD11_trace_rule_faculty_scope_predecision_actual_outcome_only_after_authorized_performed_future_delivery', 'IPD12_no_self_approval_future_event_gap_or_global_absence_inference', 'any_actually_required_missing_source_binding_faculty_scope_currentness_constraint_no_grant_no_send_SD01', 'no_genuine_reject_defer_or_positive_decision_fabricated_from_plan_PASS_or_pending_state', 'no_invented_people_channels_calendar_provider_duration_external_count_or_unavailable_response', 'no_auto_dispatch_after_collection_review_decision_annotation_separate_authorized_action_before_dispatch', 'original_attempt_denial_change_uncertainty_no_free_retry_and_all_inherited_boundaries_intact', 'affected_A01_A08_invalidation_before_progress_no_transfer_supersession_rebind', 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_or_Reader_input', 'full_DB01_A01_RT02_RT05_genuine_R06_R08_not_satisfied_by_IPD_contact_permission', 'all14_exclusions_no_W02_acceptance_future_roster_CE10_reverse_gate_or_blanket_R01_R02', 'both_Readers_global_costs_caps_guards_outputs_quotas_reserves_unchanged_no_fit_CPU900_or_free_work', 'CE12_private_deferred_no_final_event_new_entry_prelaunch_condition_claim_not_own_precondition', 'same_assistant_checks_not_genuine_competent_independent_authority_review_or_R08_acceptance', 'no_product_component_crypto_probe_config_or_quota_reserve_change', 'exact_I289_note_and_eight_whole_files_no_extract_extra_or_latest_candidate_review_attachment', 'local_raw_bytes_available_reconciled_not_missing_payload_or_genuine_content_review', 'zero_original_material_dependencies_no_prior_IPD01_IPD04_IPD09_grant_for_local_preparation_or_legitimate_lead', 'no_rewrite_reorder_normalize_dedup_compress_split_transcode_or_new_serializer', 'raw842209_repeated_bytes_not_transport_encoding_envelope_expansion_count_type_fit_Reader_cost_capacity_CPU900_proof', 'complete_required_genuine_own_content_recipient_scope_denial_review_and_joint_IPD09_incorporation_still_missing']
IDS=['HANDOFF_RECORD','HANDOFF_READABLE_GUIDE','IP01_PLAN','CONTEXT_REQUEST','EMPTY_RECEPTION_PACKAGE','PACKET_DOCUMENTARY_REVIEW','PACKET_READABLE_GUIDE','REVIEW_READABLE_GUIDE']
SIZES=[201547,11619,202327,185639,193313,24519,10922,9818]
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)

def inspect(d):
    plan,original,q,prior=rd(PLAN),rd(ORIGINAL),rd(REQUEST),rd(PRIOR)
    assert d['candidate_id']=='IPD319-05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE-01'
    assert d['action_source']==pin(PLAN,'/evidence_actions/4') and d['exact_action']==plan['evidence_actions'][4]
    assert d['original_unit_source']==pin(ORIGINAL,'/resolution_units/4')
    assert d['exact_original_unit']==original['resolution_units'][4]==d['exact_action']['exact_original_unit']==prior['exact_unit']
    assert d['original_request']==pin(REQUEST) and d['historical_candidate']==pin(PRIOR)
    assert d['historical_documentary_review']==pin(PRIOR_REVIEW) and rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    assert d['latest_review']==pin(LATEST) and d['material_preparation_dependencies']==d['exact_action']['original_material_dependencies']==[]
    assert d['exact_message']==q['exact_proposed_message']==prior['exact_message']
    assert d['exact_files']==q['exact_proposed_attachments']==prior['exact_files']
    note=d['exact_message']['exact_requirement'];raw=note['text'].encode('utf-8')
    assert note['encoding']=='UTF-8' and note['newline']=='LF' and '\r' not in note['text'] and note['text'].endswith('\n')
    assert len(raw)==note['bytes']==2505
    assert hashlib.sha256(raw).hexdigest()==note['sha256']=='7f6502906bd9d6bfe158d4fe005057264965caa44dbea9dd03c53859802d602e'
    assert len(d['exact_files'])==8 and [f['id'] for f in d['exact_files']]==IDS and [f['bytes'] for f in d['exact_files']]==SIZES
    for f in d['exact_files']:
        assert len((ROOT/f['path']).read_bytes())==f['bytes'] and sha(f['path'])==f['sha256']
        assert f['whole_document'] is True and f['genuine_external_evidence'] is False and f['actually_attached_or_sent'] is False
    assert sum(SIZES)==839704 and d['payload_totals']==dict(note_bytes=2505,attachment_count=8,attachment_raw_bytes=839704,
      note_plus_files_raw_bytes=842209,repeated_content_counted=True,raw_bytes_not_transport_or_Reader_capacity_or_service_proof=True)
    assert d['local_documentary_reconciliation']==dict(performed=True,local_documentary_only=True,note_bytes_present=True,
      whole_files_present=8,original_bytes_not_modified=True,genuine_authority_or_content_scope_review_performed=False,
      transport_fit_or_service_verified=False,actually_attached_or_sent=False)
    assert d['preserved_payload_controls']==prior['scope_controls'] and len(d['preserved_payload_controls'])==12
    assert all(v is True for v in d['preserved_payload_controls'].values())
    assert d['genuine_content_review_template']==dict(actual_reviewer_identity_eligibility_and_own_authority=None,
      actual_recipient_operator_channel_scope_or_validity=None,exact_message_and_file_sources_reviewed=[],
      own_reasoned_content_attachment_scope_denial_reconciliation=None,body_locator_bytes_digest_provenance=None,
      actual_genuine_review_or_decision_created=False)
    assert d['source_record_guide']==plan['source_record_guide'] and d['source_record_guide']['optional_guide_not_prerequisite_for_legitimate_lead'] is True
    assert d['own_payload_review_guide']==dict(actual_reviewer_identity_eligibility_and_own_faculty=None,
      actual_source_supported_recipients_operator_channel_custodian_scope_validity_and_denials=None,exact_original_sources_reviewed=[],
      actual_reasoned_content_attachment_scope_conclusion=None,gaps_dependencies_changes_and_own_review_body_locator_bytes_digest_provenance=None,
      actual_genuine_review_or_decision_created=False,optional_not_required_to_supply_first_legitimate_lead=True)
    assert d['actual_records']==dict(genuine_content_reviews=[],authority_decisions=[],deliveries=[],receipts=[],context_returns=[])
    assert d['conditional_dispositions']==plan['conditional_dispositions'] and len(d['conditional_dispositions'])==4
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_dispositions'])
    assert d['first_genuine_input']==plan['first_genuine_input']==original['first_genuine_input']
    assert d['access_controls']==plan['access_controls']==original['access_controls']
    assert d['preserved_requirements']==plan['preserved_requirements'] and len(d['preserved_requirements'])==17
    assert d['inherited_plan_state']==plan['actual_state']
    assert d['actual_state']==dict(local_exact_payload_available=True,actual_genuine_content_scope_review=None,
      actual_competent_reviewer_or_faculty=None,actual_approved_recipient_endpoint_or_channel_scope=None,
      actual_transport_fit_or_service_guarantee=None,external_genuine_evidence_inventory=None,IPD05_satisfied=False,
      IPD05_completed=False,I319_genuine_action_performed=False,actual_IPD09_grant=False,actual_attempts=0,
      request_sent=False,handoff_sent=False,IP01_completed=False,IP02_started=False,SD01_active=True)
    assert type(d['actual_state']['actual_attempts']) is int
    assert set(d['scope_controls'])==set(SCOPE_KEYS) and all(d['scope_controls'][k] is True for k in SCOPE_KEYS)
    assert d['current_effect']=={**rd(LATEST)['current_effect'],'I319_IPD05_exact_payload_evidence_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_content_scope_review_authority_contact_permission_or_acceptance'] is True
    text=(ROOT/'docs/design/D5-I329-IPD05-EXACT-PAYLOAD-EVIDENCE.md').read_text()
    for phrase in ['bytes originales disponibles, IPD05 pendiente','Reconciliación documental local performed=true',
      'sin marcar los bytes como material faltante ni pedirlos de nuevo',
      'La acción genuina I319 sigue sin realizar/completar y IPD05_satisfied=false',
      'no se exige IPD01/IPD04/IPD09 previamente concedidos o entrega realizada para conservar/reconciliar bytes',
      'Los bytes locales disponibles no dispensan la review genuina ni completan otros bindings',
      'Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01',
      'sin emisor identificado o prueba final completa','No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text,phrase
    return dict(original_IPD05_actions=1,material_preparation_dependencies=0,note_bytes=2505,whole_files=8,
      file_bytes=839704,note_plus_files_raw_bytes=842209,repetitions_counted=True,local_bytes_available=True,
      local_documentary_reconciliation_performed=True,genuine_content_scope_review_performed=False,
      preserved_payload_controls=12,scope_controls=29,empty_actual_lists=5,conditional_dispositions=4,
      IPD05_satisfied=False,actual_IPD09_grant=False,actual_attempts=0,actual_dispatch=False,D5_closed=False)

CASES=[]
for k in SCOPE_KEYS:CASES.append((k,('scope_controls',k),False))
for k in rd(PRIOR)['scope_controls']:CASES.append((k,('preserved_payload_controls',k),False))
for i in range(8):
    CASES.extend([('file_%d_bytes'%i,('exact_files',i,'bytes'),0),('file_%d_digest'%i,('exact_files',i,'sha256'),'INVENTED'),
                  ('file_%d_extract'%i,('exact_files',i,'whole_document'),False)])
CASES.extend([
 ('wrong_action',('action_source','json_pointer'),'/evidence_actions/3'),
 ('prior_grant_dependency',('material_preparation_dependencies',),['IPD09']),
 ('message_rewritten',('exact_message','exact_requirement','text'),'INVENTED'),
 ('note_digest_changed',('exact_message','exact_requirement','sha256'),'INVENTED'),
 ('attachment_missing',('exact_files',),[]),('raw_total_changed',('payload_totals','note_plus_files_raw_bytes'),0),
 ('repetitions_not_counted',('payload_totals','repeated_content_counted'),False),
 ('local_bytes_missing',('actual_state','local_exact_payload_available'),False),
 ('genuine_review_claimed',('local_documentary_reconciliation','genuine_authority_or_content_scope_review_performed'),True),
 ('fit_claimed',('local_documentary_reconciliation','transport_fit_or_service_verified'),True),
 ('payload_sent',('local_documentary_reconciliation','actually_attached_or_sent'),True),
 ('reviewer_invented',('own_payload_review_guide','actual_reviewer_identity_eligibility_and_own_faculty'),'INVENTED'),
 ('review_created',('own_payload_review_guide','actual_genuine_review_or_decision_created'),True),
 ('guide_mandatory',('own_payload_review_guide','optional_not_required_to_supply_first_legitimate_lead'),False),
 ('genuine_review_record',('actual_records','genuine_content_reviews'),[{}]),
 ('IPD05_satisfied',('actual_state','IPD05_satisfied'),True),
 ('genuine_action_performed',('actual_state','I319_genuine_action_performed'),True),
 ('IPD09_grant',('actual_state','actual_IPD09_grant'),True),('request_sent',('actual_state','request_sent'),True),
 ('external_zero',('actual_state','external_genuine_evidence_inventory'),0),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('inquiry_granted',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)])
CRITERIA=[
 'Exact I319 IPD05 action,I291 unit,I289 request,I301 candidate/I302 subject and latest I328 review pinned.',
 'Original material preparation dependencies empty,no prior IPD01/IPD04/IPD09 grant or delivery required for local material or legitimate lead.',
 'Exact original note source/text/UTF8-LF/2505 bytes/raw SHA256 retained,not protocol JCS/crypto/signature or authority proof.',
 'Eight original whole files ordered by exact ID/path/bytes/digest,no extract,extra attachment,latest candidate/review or payload rewrite.',
 'Every original file bytes/digest separately checked,note2505/files839704/total842209,repeated content counted,no implicit dedup.',
 'Local documentary reconciliation actually performed/present/unmodified,true,distinct from genuine authority/content/scope review,transport fit or sending,false.',
 'Payload locally available not missing/reacquired,not IPD05 satisfaction or genuine I319 action completion.',
 'Twelve original payload controls retained,no reorder/normalization/dedup/compress/split/transcode/new serializer or partial export.',
 'Raw integrity not authenticity/identity/faculty/own content review/acceptance or transport encoding/envelope/expansion/Reader/global cost/capacity/CPU900 proof.',
 'Required unknown scope/channel/transport constraints defer delivery,no service/probe/quota/payload workaround.',
 'Genuine own competent content/attachments versus recipients/operator/channel/custodian/scope/validity/denials review still pending,not supplied by same assistant/hash/PASS.',
 'Historical content-review form and own review guide empty,source guide exact/optional,no reviewer or positive/reject/defer body fabricated.',
 'Five actual review/decision/delivery/receipt/context-return lists empty,four original dispositions unperformed/results null.',
 'First legitimate context/reference/custodian/gap before DB01/IPD/request approval,identified issuer/full final proof,no guide/new gate/lot/RT/protocol/acceptance prerequisite.',
 'Five context fields not genuine DB01/full A01 groups,RT02-RT05/genuine R06/R08 still required,no EA nomination/enrollment/scope adoption/intake/acceptance/RQ02.',
 'Expected source/access descriptions not independent exact own inquiry/contact/fetch/private access authority,missing grant not bootstrap.',
 'Actual reviewer/faculty/content review/approved scope/transport guarantee/external inventory null,available bytes true,IPD05/action/grant/envios false,attempts0/SD01 active.',
 'Unknown external inventory not zero,unavailable response,global absence or infeasibility,no actor/source/scope/calendar fabricated.',
 'IPD09 may bind exact payload/recipients/channel/actions/validity jointly,no prior self grant/satisfied flags or automatic dispatch.',
 'Separate explicitly authorized action before dispatch,one-attempt/uncertainty/denials/change/no free retry boundaries retained.',
 'IPD11 own rule/faculty prior,actual future outcome not-yet-due excluded without waiver or new entry/prelaunch condition.',
 'Seventeen inherited sections/negative state and29 controls retained,all14 exclusions/no backward W02/roster/CE10/blanket R01-R02.',
 'Affected A01-A08 invalidation before progress,no supersession/transfer/rebind;private custody/content-publication authority,no auto commit/Reader input.',
 'Readers/global costs/caps/guards/outputs/quotas/reserves/negative I122-CP07-E06-D5 and CE12 boundary unchanged,no fit/CPU900 proof.',
 'Same assistant documentary controls not genuine actor independence/content authority/sufficiency/R08 acceptance,no historical audit execution or prior generator reproduction.',
 '1455 pins verified against base blobs,1140 published files preserved,publication same37 historical findings/no own new configured patterns.']

def mutations(d):
    results=[]
    for name,path,value in CASES:
        m=copy.deepcopy(d);node=m
        for key in path[:-1]:node=node[key]
        assert path[-1] in node
        node[path[-1]]=value
        try:inspect(m)
        except AssertionError:results.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return results

def verify_pins(pins):
    assert len(pins)==1455
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i330-source-reconstruction.v1',increment='I330',date='2026-12-03',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I319_IPD05_exact_payload_evidence_documentary_reviewed':True})
def build_review(rec):
    return dict(schema='d5.i330-documentary-review.v1',increment='I330',date='2026-12-03',timezone='Europe/Madrid',base_commit=BASE,
      status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),
      verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_EXACT_PAYLOAD_LOCAL_INTEGRITY_NOT_GENUINE_CONTENT_REVIEW_AUTHORITY_GRANT_OR_ACCEPTANCE',findings=[],
      criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1455,preserved_published_files=1140),
      additional_I330_rejections=mutations(rd(SUBJECT)),
      clarifications=['I329 carries original I289 note/eight whole files exactly,2505+839704=842209 raw bytes,counting repeated content.Local bytes available and documentary reconciliation genuinely performed,not missing payload or new external material acquisition.',
        'Local raw bytes/hashes and assistant/PASS do not establish genuine own competent content/attachment versus recipient/operator/channel/scope/validity/denial review,identity/authenticity/faculty/independence or acceptance.IPD05 and genuine I319 action remain pending.',
        'Exact selection not appended with latest candidates/reviews,no rewrite/reorder/normalization/dedup/compress/split/transcode/new serializer.Raw bytes not transport encoding/envelope/expansion/count/type fit,Reader/global cost/capacity/CPU900 proof.Required unknown constraints defer,no service/probe/quota/payload workaround.',
        'Zero original material dependencies,no prior IPD01/IPD04/IPD09 grant or actual delivery required to conserve/reconcile local bytes or report legitimate lead.IPD09 joint exact decision can bind payload and other bindings,not earlier self grant or automatic dispatch.',
        'Review forms/source guide optional and empty,five actual lists empty,four dispositions unperformed.All actual genuine reviewer/faculty/scope/review/decision/transport guarantee/inventory still absent,no assistant reject/defer/positive body.',
        'First legitimate existing context/reference/custodian/gap under own provenance/read-share basis may precede DB01/IPD approval,identified issuer/full final proof.No new entry acceptance gate.Expected source not independent exact inquiry/contact/private access permission.Unknown not zero/unavailable/global absence.',
        'Original full A01/R06/R08 exclusions,attempt/denial/change/trace/future-event split,affected invalidation/private publication,Readers/quotas and CE12 boundaries intact.Separate explicitly authorized action still needed before dispatch.'],
      method=dict(separate_action_unit_request_selection_file_byte_hash_reconciliation_form_phase_and_state_checks=True,historical_audits_imported_or_executed=False,prior_generator_reproduction_claimed=False),
      provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),current_effect=rec['current_effect'],
      limitations=['Documentary review only,no genuine own competent content/scope/authority review,decision,grant,contact or acceptance.All12 IPD/A01-A08/30 gates/E01-E05 pending,PJC115-R2 disabled,D5 open.',
       'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.',
       'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'],
      work_unit=dict(over400_lines_declared=True,no_PR_requested=True,established_documentary_main_chain=True,rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I330-audit.py',expected_result=STATUS,
       runtime_harness='N/A: documentary stdlib JSON/Git/hash/text/memory mutations and limited publication hygiene only;no product/component boundary.'),
      publication=dict(commit_and_push_requested=True,publication_not_genuine_content_review_authority_contact_permission_or_acceptance=True))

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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1135'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1140 and seal['preserved_published1140']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1455,preserved_published_files=1140,
      publication=publication_check(),findings=[],IPD05_satisfied=False,actual_IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
