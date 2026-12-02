#!/usr/bin/env python3
"""I326 separate documentary review checks; no historical audit or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='042aa53fdebd96ab1251be0314d1467e20a24607'
PLAN=P+'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
PRIOR=P+'D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY-CANDIDATE.json'
PRIOR_REVIEW=P+'D5-I298-I297-documentary-review.json'
LATEST=P+'D5-I324-I323-documentary-review.json'
SUBJECT=P+'D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json'
OLD_SEAL=P+'D5-I325-integrity.json'
PRIOR_FILES={SUBJECT,OLD_SEAL,P+'D5-I325-audit.py',P+'D5-I325-preparation-check.json','docs/design/D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE.md'}
RECON=P+'D5-I326-I325-source-reconstruction.json'
REVIEW=P+'D5-I326-I325-documentary-review.json'
AUDIT=P+'D5-I326-audit.py'
SEAL=P+'D5-I326-integrity.json'
DOC='docs/design/D5-I326-I325-IPD03-RECIPIENTS-CONTACT-REENTRY-REVIEW.md'
FILES={RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD03_CANONICAL_RECIPIENTS_CONTACT_REENTRY_REVIEW_NO_GENUINE_RECEIPT_GRANT_OR_ADMISSION'
SCOPE_KEYS=['plan_only_no_material_contact_delivery_or_decision_performed', 'original_twelve_bindings_groups_and_material_dependencies_not_new_lots_or_gates', 'first_legitimate_context_reference_custodian_or_gap_before_DB01_IPD_or_request_approval', 'record_guide_not_mandatory_lead_intake_checklist_or_new_protocol_acceptance', 'external_inquiry_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty', 'expected_sources_not_received_material_or_contact_permission_no_missing_grant_bootstrap', 'IPD05_local_payload_available_own_content_review_missing_no_new_payload_acquisition', 'IPD09_joint_binding_endpoint_decision_no_prior_self_grant_or_presatisfied_flags', 'IPD11_trace_rule_faculty_scope_predecision_actual_outcome_only_after_authorized_performed_future_delivery', 'IPD12_no_self_approval_future_event_gap_or_global_absence_inference', 'any_actually_required_missing_source_binding_faculty_scope_currentness_constraint_no_grant_no_send_SD01', 'no_genuine_reject_defer_or_positive_decision_fabricated_from_plan_PASS_or_pending_state', 'no_invented_people_channels_calendar_provider_duration_external_count_or_unavailable_response', 'no_auto_dispatch_after_collection_review_decision_annotation_separate_authorized_action_before_dispatch', 'original_attempt_denial_change_uncertainty_no_free_retry_and_all_inherited_boundaries_intact', 'affected_A01_A08_invalidation_before_progress_no_transfer_supersession_rebind', 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_or_Reader_input', 'full_DB01_A01_RT02_RT05_genuine_R06_R08_not_satisfied_by_IPD_contact_permission', 'all14_exclusions_no_W02_acceptance_future_roster_CE10_reverse_gate_or_blanket_R01_R02', 'both_Readers_global_costs_caps_guards_outputs_quotas_reserves_unchanged_no_fit_CPU900_or_free_work', 'CE12_private_deferred_no_final_event_new_entry_prelaunch_condition_claim_not_own_precondition', 'same_assistant_checks_not_genuine_competent_independent_authority_review_or_R08_acceptance', 'no_product_component_crypto_probe_config_or_quota_reserve_change', 'I319_IPD03_action_exact_IPD01_material_dependency_not_prior_grant_or_new_gate', 'historical_I297_I298_basis_not_superseded_or_genuine_contact_authority', 'eight_coverage_cards_and_guides_not_mandatory_full_proof_for_first_legitimate_lead', 'optional_recipient_mapping_not_approved_roster_intake_or_contact_permission', 'human_identity_or_record_availability_not_contact_faculty_or_private_access', 'no_EA01_R06_R08_nomination_enrollment_or_role_prerequisite_to_supply_lead', 'no_person_or_alias_merge_unique_human_count_or_distinctness_inferred_from_string_account_endpoint', 'IPD04_owns_channel_endpoint_custodian_evidence_IPD09_joint_recipients_channel_payload_approval', 'IPD01_documentary_candidates_not_genuine_contact_chain_or_scope_match_review', 'IPD01_material_dependency_not_approval_first_gate_for_legitimate_lead_or_empty_preparation']
CHAIN_FIELDS=['supplied_candidate_human_aliases_and_ambiguities_claim', 'existing_project_context_knowledge_or_record_custody_function', 'existing_contact_authority_body_and_complete_antecedents_or_exact_gap', 'exact_clause_locator_and_IPD01_contact_faculty_scope_match', 'finite_recipient_source_function_scope_mapping_and_unresolved_duplicates', 'source_validity_currentness_revocation_claim_and_limits', 'provider_custodian_provenance_and_own_read_supply_access_basis', 'raw_bytes_supplied_digest_and_separate_authenticity_claims', 'affected_dependencies_assumptions_changes_or_conflicts', 'actual_competent_own_review_identity_contact_scope_reasons_body']
CARD_CLAUSES=[['Account/Git/string/key/title or endpoint alone not canonical human identity or contact legitimacy', 'Do not infer person or merge aliases from equal strings/accounts,nominate/enroll or assign EA01/R06/R08'], ['A context/custody function is not EA01/R06/R08 appointment or evidence acceptance', 'may precede DB01/IPD01/request approval', 'do not require final authority roles to report a lead'], ['not genuine IPD01 faculty', 'Recipient identity or record availability does not authorize contact or private access', 'No external lookup/contact/fetch to fill missing identities or legitimacy'], ['IPD04 owns finite channel/endpoints/custodian evidence', 'IPD09 approves exact recipients jointly with channel/payload', 'No prior IPD09 grant needed to prepare candidate mapping'], ['Empty received-candidate list is not external absence or complete approved roster', 'No predictive names/digests/unique-human counts,dedup by string or blanket distinct-person rule', 'keep original claims and gaps without automatic supersession'], ['Host time/hash/new assertion not currentness proof', 'no invented deadline,polling/probe or automatic freshness', 'Unknown required validity/contact scope or mismatch keeps IPD03 pending,not sent'], ['Raw supplied hash,recomputed integrity and canonical/encoding/signature claims separate', 'integrity not authenticity/canonical human/contact faculty/currentness/acceptance', 'No crypto/codec/signing/keygen/operational verification,private evidence auto-publication or backend/runtime input'], ['Same-assistant candidate/PASS not genuine identity/contact review or R08 acceptance', 'Applicable14 exclusions/current preparers preserved', 'Final exact approval belongs to IPD09;no automatic satisfaction/grant/contact or transfer']]
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)

def inspect(d):
    plan,original,prior=rd(PLAN),rd(ORIGINAL),rd(PRIOR)
    assert d['candidate_id']=='IPD319-03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE-01'
    assert d['action_source']==pin(PLAN,'/evidence_actions/2') and d['exact_action']==plan['evidence_actions'][2]
    assert d['original_unit_source']==pin(ORIGINAL,'/resolution_units/2')
    assert d['exact_original_unit']==original['resolution_units'][2]==d['exact_action']['exact_original_unit']==prior['exact_unit']
    assert d['latest_review']==pin(LATEST) and d['historical_candidate']==pin(PRIOR) and d['historical_documentary_review']==pin(PRIOR_REVIEW)
    assert rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    assert d['material_preparation_dependencies']==d['exact_action']['original_material_dependencies']==['IPD01']
    assert d['issuer_dependency']==dict(original_action_source=pin(PLAN,'/evidence_actions/0'),
      required_material=plan['evidence_actions'][0]['material_to_supply_or_rule_to_review'],
      documentary_candidate=pin(P+'D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE.json'),
      documentary_review=pin(P+'D5-I322-I321-documentary-review.json'),
      documentary_basis_not_genuine_IPD01_chain_review_or_grant=True,
      actual_genuine_IPD01_chain_or_faculty=None,actual_recipient_contact_scope_match_review=None,
      IPD01_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation=False)
    dependency=d['issuer_dependency']
    assert rd(dependency['documentary_review']['path'])['subject']==dependency['documentary_candidate']
    assert rd(dependency['documentary_candidate']['path'])['actual_state']['IPD01_satisfied'] is False
    assert len(d['coverage_cards'])==8
    for i,(card,clauses) in enumerate(zip(d['coverage_cards'],CARD_CLAUSES)):
        old=prior['evidence_cards'][i]
        assert card['id']==old['id']=='R%02d'%(i+1) and card['topic']==old['topic']
        assert card['source']==pin(PRIOR,'/evidence_cards/'+str(i)) and card['exact_documentary_coverage']==old
        assert all(c in old['review_boundary'] for c in clauses),card['id']
        assert card['actual_material_received'] is None and card['actual_genuine_own_review'] is None
        assert card['provided'] is False and card['verified'] is False
    assert d['recipient_contact_inventory']==dict(actual_candidate_humans_or_aliases=[],actual_source_function_contact_mappings=[],
      actual_approved_recipient_list=None,actual_external_candidate_inventory_or_count=None,actual_genuine_contact_review=None,
      actual_contact_granted=False,no_alias_merge_or_unique_human_inference_from_strings_accounts_or_endpoints=True)
    assert d['source_record_guide']==plan['source_record_guide']
    assert d['source_record_guide']['optional_guide_not_prerequisite_for_legitimate_lead'] is True
    assert len(d['source_record_guide']['actual_record'])==9 and all(v is None for v in d['source_record_guide']['actual_record'].values())
    assert d['recipient_contact_mapping_guide']==dict(fields=CHAIN_FIELDS,actual_mapping={k:None for k in CHAIN_FIELDS},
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
    assert d['actual_state']==dict(context=None,canonical_human_recipients_or_aliases=None,context_custody_and_contact_authority_bodies=None,
      source_provider_custodian_or_provenance=None,own_access_basis=None,identity_function_contact_faculty_scope_or_currentness_verified=None,
      actual_competent_reviewer_or_body=None,external_complete_source_inventory=None,sources_received=[],own_reviews=[],reasoned_decisions=[],gaps_or_changes=[],
      IPD03_satisfied=False,IPD03_completed=False,I319_action_performed=False,other_IPD_bindings_satisfied=0,actual_IPD09_grant=False,
      actual_attempts=0,request_sent=False,handoff_sent=False,IP01_completed=False,IP02_started=False,SD01_active=True)
    assert type(d['actual_state']['actual_attempts']) is int
    assert set(d['scope_controls'])==set(SCOPE_KEYS) and all(d['scope_controls'][k] is True for k in SCOPE_KEYS)
    assert d['current_effect']=={**rd(LATEST)['current_effect'],'I319_IPD03_recipients_contact_evidence_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_source_receipt_identity_faculty_review_grant_or_acceptance'] is True
    text=(ROOT/'docs/design/D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE.md').read_text()
    for phrase in ['IPD03 conserva exactamente una dependencia material original: IPD01', 'No se exige IPD01 ya satisfecho o IPD09 concedido para proponer pista legítima o preparar guías vacías', 'No requiere appointment EA01/R06/R08 para aportar pista', 'los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01', 'Identidad, disponibilidad de registros o descripción de acceso no concede contacto o acceso privado', 'Esta candidata no busca destinatarios, directorios o endpoints ni contacta desconocidos', 'R01–R08 son IDs locales de cobertura, no appointments de roles o nuevos bindings/gates', 'No se infiere persona, alias, número humano único o identidad de endpoint por strings/cuentas coincidentes', 'Inventario externo desconocido no es cero', 'No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text,phrase
    return dict(original_IPD03_actions=1,material_preparation_dependencies=1,coverage_cards=8,
      source_guide_fields=9,optional_recipient_mapping_fields=10,conditional_dispositions=4,scope_controls=33,
      inherited_sections=17,original_payload_raw_bytes=842209,actual_material_receipts=0,external_genuine_body_count=None,
      IPD03_satisfied=False,actual_IPD09_grant=False,actual_attempts=0,actual_dispatch=False,D5_closed=False)

CASES=[]
for i in range(8):
    CASES.extend([('card_%d_wrong_pointer'%i,('coverage_cards',i,'source','json_pointer'),'/evidence_cards/99'),
      ('card_%d_received'%i,('coverage_cards',i,'actual_material_received'),{}),
      ('card_%d_verified'%i,('coverage_cards',i,'verified'),True),
      ('card_%d_boundary_removed'%i,('coverage_cards',i,'exact_documentary_coverage','review_boundary'),'INVENTED')])
for k in SCOPE_KEYS:CASES.append((k,('scope_controls',k),False))
CASES.extend([
 ('wrong_action',('action_source','json_pointer'),'/evidence_actions/0'),
 ('prior_grant_dependency',('material_preparation_dependencies',),['IPD09']),
 ('issuer_dependency_removed',('material_preparation_dependencies',),[]),
 ('candidate_invented',('recipient_contact_inventory','actual_candidate_humans_or_aliases'),['INVENTED']),
 ('roster_approved',('recipient_contact_inventory','actual_approved_recipient_list'),[]),
 ('external_candidates_zero',('recipient_contact_inventory','actual_external_candidate_inventory_or_count'),0),
 ('contact_granted',('recipient_contact_inventory','actual_contact_granted'),True),
 ('alias_inference_allowed',('recipient_contact_inventory','no_alias_merge_or_unique_human_inference_from_strings_accounts_or_endpoints'),False),
 ('issuer_chain_invented',('issuer_dependency','actual_genuine_IPD01_chain_or_faculty'),{}),
 ('scope_match_review_invented',('issuer_dependency','actual_recipient_contact_scope_match_review'),{}),
 ('issuer_approval_first',('issuer_dependency','IPD01_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation'),True),
 ('chain_guide_mandatory',('recipient_contact_mapping_guide','optional_not_prerequisite_for_first_legitimate_lead'),False),
 ('chain_received',('recipient_contact_mapping_guide','actual_material_received'),True),
 ('clause_invented',('recipient_contact_mapping_guide','actual_mapping','exact_clause_locator_and_IPD01_contact_faculty_scope_match'),'INVENTED'),
 ('positive_review_waived',('recipient_contact_mapping_guide','complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision'),False),
 ('source_guide_mandatory',('source_record_guide','optional_guide_not_prerequisite_for_legitimate_lead'),False),
 ('issuer_invented',('actual_state','canonical_human_recipients_or_aliases'),'INVENTED'),
 ('authority_body_invented',('actual_state','context_custody_and_contact_authority_bodies'),{}),
 ('external_zero',('actual_state','external_complete_source_inventory'),0),
 ('own_review_created',('actual_state','own_reviews'),[{}]),
 ('genuine_defer_invented',('actual_state','reasoned_decisions'),['DEFER']),
 ('IPD03_satisfied',('actual_state','IPD03_satisfied'),True),
 ('I319_action_performed',('actual_state','I319_action_performed'),True),
 ('IPD09_grant',('actual_state','actual_IPD09_grant'),True),
 ('request_sent',('actual_state','request_sent'),True),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('external_inquiry_granted',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)])
CRITERIA=['Exact I319 IPD03 action,I291 unit,I297 basis/I298 review subject and latest I324 review pinned.', 'Original material dependency exactly IPD01,genuine contact faculty/scope match required,no approval-first gate to legitimate lead or empty preparation.', 'Issuer dependency action/material/I321 candidate/I322 subject exact;documentary basis not genuine IPD01 chain or reviewed contact match.', 'Eight ordered R01-R08 source/card/material/boundaries retained,coverage labels not reviewer roles,appointments,new bindings or acceptance gates.', 'R01 finite canonical-human/complete-alias claims/ambiguities not account/Git/key/title/endpoint inference or person/alias merge from equal strings.', 'R02 legitimate context knowledge/record custody source needed,not EA01/R06/R08 appointment/acceptance or prerequisite for lead.', 'R03 identity/record availability not contact faculty/private access;genuine own complete IPD01 chain/scope review still required,no lookup/contact/fetch.', 'R04 IPD04 owns channel/endpoints/custodian evidence,IPD09 joint exact recipients/channel/payload approval,no prior grant to propose mapping.', 'R05 received-candidate emptiness not external absence/complete approved roster,no predictive names/digests/unique-human counts/dedup/blanket distinctness.', 'R06 source-supported identity/function/contact scope currentness/revocation,not host time/hash/assertion/polling/probe or assumed freshness.', 'R07 complete available sources/provenance/custody/raw claims distinct from authenticity/human/contact faculty/acceptance,no crypto/private auto publication.', 'R08 genuine own competent finite mapping/IPD01/scope/currentness review not same-assistant PASS/R08 acceptance;all14 exclusions,no backward W02/roster/CE10 or blanket R01-R02.', 'All coverage actual receipts/reviews null,provided/verified false,no source receipt/identity verification.', 'Recipient inventory actual candidates/mappings empty,approved list/external inventory/review null,contact grant false,no alias inference.', 'Nine-field source guide exact,ten-field recipient/contact guide empty and optional,no lead intake checklist or new schema/phase.', 'Complete actually required genuine bodies/chain/identity/function/faculty/scope/currentness/review still needed for positive decision,not waived by optional guide.', 'Four exact I319 dispositions unperformed/results null,not assistant genuine reject/defer/positive bodies or new gates.', 'Legitimate existing context/reference/custodian/gap before DB01/IPD/request approval,identified issuer/full final proof,no EA-role prerequisite;five context fields not genuine DB01/full A01.', 'Independent exact own inquiry/contact/fetch/private access authority required,expected reference not permission,no missing-grant bootstrap.', 'Actual humans/aliases/context-custody-contact bodies/reviewer/currentness/inventory null,four lists empty,IPD03/action/grant/envios false,attempts0/SD01 active.', 'Unknown not external zero,unavailable response,global absence or infeasibility,no invented person/source/calendar/decision.', 'Seventeen inherited sections/negative state and33 controls intact,no other IPD/DB01/EA/full A01/RQ02 satisfaction or transfer.', 'Original I289 note2505/eightfiles839704,total842209 raw-byte/hash checked,no new attachment/route/transport-capacity proof.', 'Separate explicitly authorized action before dispatch,no automatic action/free retry;IPD11 rule prior/future outcome deferred unchanged.', 'Affected A01-A08 invalidation before progress,no supersession/transfer/rebind;private custody/content-publication authority,no auto commit/Reader input.', 'Readers/global costs/caps/guards/outputs/quotas/reserves/negative I122-CP07-E06-D5 and CE12 boundary unchanged,no fit/CPU900 proof.', 'Same assistant documentary review not genuine actor independence/contact legitimacy/authority sufficiency/R08 acceptance,no historical audit execution or prior generator reproduction.', '1435 pins verified against base blobs,1120 published files preserved,publication same37 historical findings/no own new configured patterns.']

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
    assert len(pins)==1435
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i326-source-reconstruction.v1',increment='I326',date='2026-12-02',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I319_IPD03_recipients_contact_evidence_documentary_reviewed':True})
def build_review(rec):
    return dict(schema='d5.i326-documentary-review.v1',increment='I326',date='2026-12-02',timezone='Europe/Madrid',base_commit=BASE,
      status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),
      verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_CANONICAL_RECIPIENTS_CONTACT_REENTRY_NOT_GENUINE_IDENTITY_REVIEW_PERMISSION_OR_ACCEPTANCE',findings=[],
      criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1435,preserved_published_files=1120),
      additional_I326_rejections=mutations(rd(SUBJECT)),
      clarifications=['I325 prepares exact I319 IPD03 unit with I297/I298 coverage,not canonical recipient identification,approved roster,contact permission or genuine source review.Coverage R01-R08 labels not role appointments.', 'IPD01 remains exact material dependency for genuine contact scope review.I321/I322 documentary basis only,no genuine chain or scope match received.No prior IPD01 satisfaction/IPD09 grant to propose legitimate lead or prepare empty guides.', 'Canonical human/aliases,context knowledge or record custody,and own contact faculty are separate.Identity/source availability/endpoint/account/string does not authorize contact/private access or establish person identity/alias merge/unique-human count.', 'No EA01/R06/R08 nomination/enrollment or role prerequisite for legitimate context/gap,backward W02/roster/CE10 or blanket R01-R02.All14 exclusions/current preparers preserved.', 'Both guides optional and empty,not mandatory lead checklist or new acceptance phase;complete actually required genuine bodies/chain/identity/function/faculty/currentness and own review still needed for positive decision.', 'Actual candidates/mappings empty,approved list/external inventory/review null,contact false;unknown not zero/unavailable/global absence/infeasibility.No genuine reject/defer/positive body or grant/dispatch.', 'IPD04 channel/endpoints/custodian evidence separate,IPD09 may approve exact recipients/channel/payload jointly without prior self grant.Separate explicit authorized action before dispatch still required.Original payload/attempt/denial/change/trace/full A01/private custody/Readers/quotas/CE12 boundaries intact.'],
      method=dict(separate_action_unit_source_card_clause_guide_disposition_payload_and_state_checks=True,historical_audits_imported_or_executed=False,prior_generator_reproduction_claimed=False),
      provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),current_effect=rec['current_effect'],
      limitations=['Documentary review only,no genuine source receipt,canonical recipient/contact faculty/currentness verification,competent decision,grant,contact or acceptance.',
       'All12 IPD/A01-A08/30 gates/E01-E05 pending,PJC115-R2 disabled,D5 open;no product/component execution or quota/reserve changes.',
       'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'],
      work_unit=dict(over400_lines_declared=True,no_PR_requested=True,established_documentary_main_chain=True,rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I326-audit.py',expected_result=STATUS,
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1115'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1120 and seal['preserved_published1120']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1435,preserved_published_files=1120,
      publication=publication_check(),findings=[],IPD03_satisfied=False,actual_IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
