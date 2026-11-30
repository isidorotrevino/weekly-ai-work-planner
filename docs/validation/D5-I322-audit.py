#!/usr/bin/env python3
"""I322 separate documentary review checks; no historical audit or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='ba32f9f1feb76aa7faae9e036018ccaea098f5e8'
PLAN=P+'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
PRIOR=P+'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json'
PRIOR_REVIEW=P+'D5-I294-I293-documentary-review.json'
LATEST=P+'D5-I320-I319-documentary-review.json'
SUBJECT=P+'D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE.json'
OLD_SEAL=P+'D5-I321-integrity.json'
PRIOR_FILES={SUBJECT,OLD_SEAL,P+'D5-I321-audit.py',P+'D5-I321-preparation-check.json','docs/design/D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE.md'}
RECON=P+'D5-I322-I321-source-reconstruction.json'
REVIEW=P+'D5-I322-I321-documentary-review.json'
AUDIT=P+'D5-I322-audit.py'
SEAL=P+'D5-I322-integrity.json'
DOC='docs/design/D5-I322-I321-IPD01-AUTHORITY-REENTRY-REVIEW.md'
FILES={RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD01_ISSUER_PREEXISTING_AUTHORITY_REENTRY_REVIEW_NO_GENUINE_RECEIPT_GRANT_OR_ADMISSION'
SCOPE_KEYS=['plan_only_no_material_contact_delivery_or_decision_performed', 'original_twelve_bindings_groups_and_material_dependencies_not_new_lots_or_gates', 'first_legitimate_context_reference_custodian_or_gap_before_DB01_IPD_or_request_approval', 'record_guide_not_mandatory_lead_intake_checklist_or_new_protocol_acceptance', 'external_inquiry_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty', 'expected_sources_not_received_material_or_contact_permission_no_missing_grant_bootstrap', 'IPD05_local_payload_available_own_content_review_missing_no_new_payload_acquisition', 'IPD09_joint_binding_endpoint_decision_no_prior_self_grant_or_presatisfied_flags', 'IPD11_trace_rule_faculty_scope_predecision_actual_outcome_only_after_authorized_performed_future_delivery', 'IPD12_no_self_approval_future_event_gap_or_global_absence_inference', 'any_actually_required_missing_source_binding_faculty_scope_currentness_constraint_no_grant_no_send_SD01', 'no_genuine_reject_defer_or_positive_decision_fabricated_from_plan_PASS_or_pending_state', 'no_invented_people_channels_calendar_provider_duration_external_count_or_unavailable_response', 'no_auto_dispatch_after_collection_review_decision_annotation_separate_authorized_action_before_dispatch', 'original_attempt_denial_change_uncertainty_no_free_retry_and_all_inherited_boundaries_intact', 'affected_A01_A08_invalidation_before_progress_no_transfer_supersession_rebind', 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_or_Reader_input', 'full_DB01_A01_RT02_RT05_genuine_R06_R08_not_satisfied_by_IPD_contact_permission', 'all14_exclusions_no_W02_acceptance_future_roster_CE10_reverse_gate_or_blanket_R01_R02', 'both_Readers_global_costs_caps_guards_outputs_quotas_reserves_unchanged_no_fit_CPU900_or_free_work', 'CE12_private_deferred_no_final_event_new_entry_prelaunch_condition_claim_not_own_precondition', 'same_assistant_checks_not_genuine_competent_independent_authority_review_or_R08_acceptance', 'no_product_component_crypto_probe_config_or_quota_reserve_change', 'I319_IPD01_action_exact_zero_material_dependencies_not_new_binding_or_gate', 'historical_I293_I294_basis_not_superseded_or_genuine_authority', 'eight_coverage_cards_not_mandatory_full_proof_for_first_legitimate_lead', 'optional_chain_clause_mapping_not_authority_body_receipt_or_source_verification', 'issuer_faculty_evidence_not_exercise_of_IPD09_grant_or_EA_A01_acceptance']
CHAIN_FIELDS=['existing_body_reference_and_complete_antecedents_or_exact_gap','canonical_human_aliases_and_ambiguities_claim',
 'exact_source_clause_locator_and_original_claim','preexisting_faculty_chain_link_and_documentary_contact_action',
 'competence_appointment_allowed_denied_scope_and_limits','source_validity_currentness_revocation_claim_and_unknowns',
 'provider_custodian_provenance_and_own_read_supply_access_basis','raw_bytes_supplied_digest_and_separate_authenticity_claims',
 'affected_dependencies_assumptions_changes_or_conflicts','actual_competent_own_review_source_faculty_scope_reasons_body']
CARD_CLAUSES=[
 ['Unverified legitimate lead/gap can be supplied before DB01/IPD01/request approval','no external query/contact/private access'],
 ['Git account/license/NOTICE/title/label/user/assistant claim alone cannot identify/appoint issuer','no actor nomination,enrollment or EA role assignment'],
 ['No self-authorization','New governance,if needed,is separate prospective work,not retrospective proof','Missing body/antecedent remains a gap'],
 ['Proof of faculty is not exercise of grant','IPD02-12 and IPD09 exact joint decision stay pending','no cross-scope'],
 ['Do not infer competence/independence from strings/keys/title or same-assistant PASS','Retain14 exclusions/current preparers','no backward W02 acceptance/future full roster/CE10 or blanket R01/R02'],
 ['Host date/document hash/newly written assertion not validity proof','no invented deadline,clock/platform/provider probe,polling'],
 ['supplied raw digest versus any later authorized recomputation versus canonical/encoding/signature claims distinct','raw integrity not authenticity/authority/currentness/independence/acceptance','no private evidence auto-publish'],
 ['Same assistant candidate/check is not this review or R08 acceptance','not automatic IPD01 satisfaction,IPD09 grant or dispatch','invalidates affected A01-A08,no automatic transfer']]
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)

def inspect(d):
    plan,original,prior=rd(PLAN),rd(ORIGINAL),rd(PRIOR)
    assert d['candidate_id']=='IPD319-01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE-01'
    assert d['action_source']==pin(PLAN,'/evidence_actions/0') and d['exact_action']==plan['evidence_actions'][0]
    assert d['original_unit_source']==pin(ORIGINAL,'/resolution_units/0')
    assert d['exact_original_unit']==original['resolution_units'][0]==d['exact_action']['exact_original_unit']==prior['exact_unit']
    assert d['latest_review']==pin(LATEST) and d['historical_candidate']==pin(PRIOR) and d['historical_documentary_review']==pin(PRIOR_REVIEW)
    assert rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    assert d['material_preparation_dependencies']==d['exact_action']['original_material_dependencies']==[]
    assert len(d['coverage_cards'])==8
    for i,(card,clauses) in enumerate(zip(d['coverage_cards'],CARD_CLAUSES)):
        old=prior['evidence_cards'][i]
        assert card['id']==old['id']=='M%02d'%(i+1) and card['topic']==old['topic']
        assert card['source']==pin(PRIOR,'/evidence_cards/'+str(i)) and card['exact_documentary_coverage']==old
        assert all(c in old['review_boundary'] for c in clauses),card['id']
        assert card['actual_material_received'] is None and card['actual_genuine_own_review'] is None
        assert card['provided'] is False and card['verified'] is False
    assert d['source_record_guide']==plan['source_record_guide']
    assert d['source_record_guide']['optional_guide_not_prerequisite_for_legitimate_lead'] is True
    assert len(d['source_record_guide']['actual_record'])==9 and all(v is None for v in d['source_record_guide']['actual_record'].values())
    assert d['chain_clause_mapping_guide']==dict(fields=CHAIN_FIELDS,actual_mapping={k:None for k in CHAIN_FIELDS},
      actual_record_created=False,actual_material_received=False,actual_verified_or_accepted=False,
      optional_not_prerequisite_for_first_legitimate_lead=True,
      complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision=True)
    assert d['conditional_dispositions']==plan['conditional_dispositions'] and len(d['conditional_dispositions'])==4
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_dispositions'])
    assert d['first_genuine_input']==plan['first_genuine_input']==original['first_genuine_input']
    assert d['access_controls']==plan['access_controls']==original['access_controls']
    assert d['preserved_requirements']==plan['preserved_requirements'] and len(d['preserved_requirements'])==17
    assert d['original_payload_sources']==plan['original_payload_sources'] and d['inherited_plan_state']==plan['actual_state']
    q=rd(d['original_payload_sources']['message']['path']);note=q['exact_proposed_message']['exact_requirement'];raw=note['text'].encode('utf-8')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256']
    files=q['exact_proposed_attachments'];assert len(files)==8 and sum(f['bytes'] for f in files)==839704
    for f in files:assert f['whole_document'] is True and len((ROOT/f['path']).read_bytes())==f['bytes'] and sha(f['path'])==f['sha256']
    assert d['actual_state']==dict(context=None,canonical_human_issuer_or_aliases=None,preexisting_authority_body_or_chain=None,
      source_provider_custodian_or_provenance=None,own_access_basis=None,competence_faculty_scope_or_currentness_verified=None,
      actual_competent_reviewer_or_body=None,external_complete_source_inventory=None,sources_received=[],own_reviews=[],reasoned_decisions=[],gaps_or_changes=[],
      IPD01_satisfied=False,IPD01_completed=False,I319_action_performed=False,other_IPD_bindings_satisfied=0,actual_IPD09_grant=False,
      actual_attempts=0,request_sent=False,handoff_sent=False,IP01_completed=False,IP02_started=False,SD01_active=True)
    assert type(d['actual_state']['actual_attempts']) is int
    assert set(d['scope_controls'])==set(SCOPE_KEYS) and all(d['scope_controls'][k] is True for k in SCOPE_KEYS)
    assert d['current_effect']=={**rd(LATEST)['current_effect'],'I319_IPD01_issuer_authority_evidence_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_source_receipt_identity_faculty_review_grant_or_acceptance'] is True
    text=(ROOT/'docs/design/D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE.md').read_text()
    for phrase in ['no es necesario reunir esa prueba final completa, identificar ya al emisor o tener DB01/IPD/solicitud aprobados',
      'La guía no es obligatoria para ello','no sustituyen los cinco grupos genuinos DB01/full A01',
      'no equivale a fuente recibida o facultad para consultarla','Esta candidata no busca al emisor ni contacta desconocidos',
      'fuente/cadena propia completa realmente requerida sigue siendo necesaria para una decisión positiva',
      'Inventariar facultad no la concede ni satisface automáticamente IPD01',
      'Inventario externo desconocido no es cero','sin sobrescritura, supersession, aprobación genuina o sustitución de sus artefactos']:
        assert phrase in text,phrase
    return dict(original_IPD01_actions=1,material_preparation_dependencies=0,coverage_cards=8,
      source_guide_fields=9,optional_chain_mapping_fields=10,conditional_dispositions=4,scope_controls=28,
      inherited_sections=17,original_payload_raw_bytes=842209,actual_material_receipts=0,external_genuine_body_count=None,
      IPD01_satisfied=False,actual_IPD09_grant=False,actual_attempts=0,actual_dispatch=False,D5_closed=False)

CASES=[]
for i in range(8):
    CASES.extend([('card_%d_wrong_pointer'%i,('coverage_cards',i,'source','json_pointer'),'/evidence_cards/99'),
      ('card_%d_received'%i,('coverage_cards',i,'actual_material_received'),{}),
      ('card_%d_verified'%i,('coverage_cards',i,'verified'),True),
      ('card_%d_boundary_removed'%i,('coverage_cards',i,'exact_documentary_coverage','review_boundary'),'INVENTED')])
for k in SCOPE_KEYS:CASES.append((k,('scope_controls',k),False))
CASES.extend([
 ('wrong_action',('action_source','json_pointer'),'/evidence_actions/1'),
 ('prior_grant_dependency',('material_preparation_dependencies',),['IPD09']),
 ('chain_guide_mandatory',('chain_clause_mapping_guide','optional_not_prerequisite_for_first_legitimate_lead'),False),
 ('chain_received',('chain_clause_mapping_guide','actual_material_received'),True),
 ('clause_invented',('chain_clause_mapping_guide','actual_mapping','exact_source_clause_locator_and_original_claim'),'INVENTED'),
 ('positive_review_waived',('chain_clause_mapping_guide','complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision'),False),
 ('source_guide_mandatory',('source_record_guide','optional_guide_not_prerequisite_for_legitimate_lead'),False),
 ('issuer_invented',('actual_state','canonical_human_issuer_or_aliases'),'INVENTED'),
 ('authority_body_invented',('actual_state','preexisting_authority_body_or_chain'),{}),
 ('external_zero',('actual_state','external_complete_source_inventory'),0),
 ('own_review_created',('actual_state','own_reviews'),[{}]),
 ('genuine_defer_invented',('actual_state','reasoned_decisions'),['DEFER']),
 ('IPD01_satisfied',('actual_state','IPD01_satisfied'),True),
 ('I319_action_performed',('actual_state','I319_action_performed'),True),
 ('IPD09_grant',('actual_state','actual_IPD09_grant'),True),
 ('request_sent',('actual_state','request_sent'),True),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('external_inquiry_granted',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)])
CRITERIA=[
 'Exact I319 IPD01 action,I291 unit,I293 basis/I294 subject and latest I320 review pinned,zero original material dependencies.',
 'Eight ordered coverage cards/source pointers retain exact historical material/review boundaries;not supersession or genuine approval.',
 'M01 legitimate existing context/reference/custodian/gap before DB01/IPD/request approval,no complete final proof or issuer-first requirement for lead.',
 'M02 canonical human/aliases not Git/service/title/label/assistant identification or appointment,no nomination/enrollment.',
 'M03 complete preexisting bodies/antecedents/chain required for positive decision,new governance prospective not retroactive proof.',
 'M04 exact documentary-contact faculty clauses/scope not exercise of IPD09 grant,other bindings/EA/A01 still pending.',
 'M05 source-supported competence/appointment and own reviewer faculty,not strings/keys/PASS;all14 exclusions no backward W02/roster/CE10 or blanket R01-R02.',
 'M06 genuine validity/currentness/revocation,not host date/hash/new assertion,deadline,polling or probe.',
 'M07 source availability/provenance/custody/raw claims distinct from authenticity/authority/acceptance,no crypto or auto publication.',
 'M08 genuine own competent reasoned review not assistant check/R08 acceptance or automatic satisfaction/grant/dispatch.',
 'All coverage receipt/review fields null,provided/verified false,no material received or evidence verified.',
 'Nine-field I319 source guide exact and empty;ten-field chain clause guide optional and empty,not lead checklist/receipt/intake schema.',
 'Complete actually required bodies/chain and own review still needed for positive decision,no guide waiver of sufficiency.',
 'Four exact I319 dispositions unperformed/results null,not genuine reject/defer/positive decision or new gates.',
 'Independent exact own external inquiry/contact/private access authority required,expected reference not permission,no missing-grant bootstrap.',
 'Five context fields not five genuine DB01/full A01 groups;unidentified conversational note not canonical human/authority proof.',
 'Actual context/issuer/chain/provider/custody/access/competence/reviewer/inventory null,four actual lists empty,no sources/reviews/decisions.',
 'IPD01/action/IPD09/envios false,attempts0/SD01 active,external inventory unknown not zero/unavailable/global absence/infeasibility.',
 'Seventeen inherited sections/original plan negative state and28 controls preserved;no other IPD/DB01/A01/RQ02 completion or faculty transfer.',
 'Original I289 note2505/eightfiles839704,total842209 independently raw-byte/hash checked,no extra attachments/new route/capacity proof.',
 'Separate explicit authorized action before dispatch,no automatic action/free retry;IPD11 rule prior/future outcome deferred unchanged.',
 'Affected A01-A08 invalidation before progress,no supersession/transfer/rebind;private future custody/content-publication faculty,no auto commit/Reader input.',
 'Readers/global costs/caps/guards/outputs/quotas/reserves/negative I122-CP07-E06-D5 and CE12 deferred boundary unchanged,no fit/CPU900 proof.',
 'Same assistant documentary review not genuine actor independence/authority sufficiency/R08 acceptance;no historical audit execution or prior generator reproduction.',
 '1415 pins verified against base blobs,1100 published files preserved,publication same37 historical findings/no own new configured patterns.']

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
    assert len(pins)==1415
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i322-source-reconstruction.v1',increment='I322',date='2026-11-30',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I319_IPD01_issuer_authority_evidence_documentary_reviewed':True})
def build_review(rec):
    return dict(schema='d5.i322-documentary-review.v1',increment='I322',date='2026-11-30',timezone='Europe/Madrid',base_commit=BASE,
      status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),
      verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_ISSUER_AUTHORITY_REENTRY_NOT_GENUINE_SOURCE_RECEIPT_REVIEW_GRANT_OR_ACCEPTANCE',findings=[],
      criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1415,preserved_published_files=1100),
      additional_I322_rejections=mutations(rd(SUBJECT)),
      clarifications=['I321 prepares exact I319 IPD01 action and I291 unit with historical I293/I294 coverage,not supersession,new authority body,canonical issuer or receipt.Eight coverage cards retain original source/material/review boundary.',
        'First legitimate existing context/reference/custodian/gap with own provenance/read-share basis may precede DB01/IPD/request approval,identified issuer or full final proof.Both guides optional,not intake checklist,new gate/lot/RT/protocol or entry acceptance phase.',
        'Positive decision still needs all actually required complete preexisting bodies/antecedents/chain,canonical identity,own faculty,competence,scope,currentness/revocation,provenance/custody and genuine own competent review.Optional guide does not waive sufficiency.',
        'Expected reference/access description not independent exact own inquiry/contact/fetch/private access faculty.Missing grant not its own acquisition authority;unidentified not nonexistent,unknown external inventory not zero/unavailable response/global absence.',
        'Faculty evidence not exercise of IPD09 grant or satisfaction of other bindings/EA/full A01.All actual actor/source/review/decision/inventory fields null/empty,IPD01 pending,SD01 active,no contact/dispatch.No assistant genuine reasoned reject/defer/positive body.',
        'Original payload/attempt/denial/change/trace/future-event split,full DB01/A01/R06/R08 exclusions,affected invalidation/private custody/publication,Readers/costs/quotas and CE12 deferred boundary intact.'],
      method=dict(separate_action_unit_source_card_clause_guide_disposition_payload_and_state_checks=True,historical_audits_imported_or_executed=False,prior_generator_reproduction_claimed=False),
      provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),current_effect=rec['current_effect'],
      limitations=['Documentary review only,no genuine source receipt,canonical issuer/faculty/competence/currentness verification,competent decision,grant,contact or acceptance.',
       'All12 IPD/A01-A08/30 gates/E01-E05 pending,PJC115-R2 disabled,D5 open;no product/component execution or quota/reserve changes.',
       'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'],
      work_unit=dict(over400_lines_declared=True,no_PR_requested=True,established_documentary_main_chain=True,rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I322-audit.py',expected_result=STATUS,
       runtime_harness='N/A: documentary stdlib JSON/Git/hash/text/memory mutations and limited publication hygiene only;no product/component boundary.'),
      publication=dict(commit_and_push_requested=True,publication_not_genuine_identity_authority_source_review_contact_permission_or_acceptance=True))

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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1095'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1100 and seal['preserved_published1100']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1415,preserved_published_files=1100,
      publication=publication_check(),findings=[],IPD01_satisfied=False,actual_IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
