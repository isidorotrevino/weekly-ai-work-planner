#!/usr/bin/env python3
"""I324 separate documentary review checks; no historical audit or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='024e1d83775dd6496e663e2db717be5faed67160'
PLAN=P+'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
PRIOR=P+'D5-I295-IPD02-ACCOUNTABLE-ELIGIBLE-OPERATOR-CANDIDATE.json'
PRIOR_REVIEW=P+'D5-I296-I295-documentary-review.json'
LATEST=P+'D5-I322-I321-documentary-review.json'
SUBJECT=P+'D5-I323-IPD02-OPERATOR-AUTHORITY-EVIDENCE-CANDIDATE.json'
OLD_SEAL=P+'D5-I323-integrity.json'
PRIOR_FILES={SUBJECT,OLD_SEAL,P+'D5-I323-audit.py',P+'D5-I323-preparation-check.json','docs/design/D5-I323-IPD02-OPERATOR-AUTHORITY-EVIDENCE.md'}
RECON=P+'D5-I324-I323-source-reconstruction.json'
REVIEW=P+'D5-I324-I323-documentary-review.json'
AUDIT=P+'D5-I324-audit.py'
SEAL=P+'D5-I324-integrity.json'
DOC='docs/design/D5-I324-I323-IPD02-OPERATOR-ELIGIBILITY-REENTRY-REVIEW.md'
FILES={RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD02_OPERATOR_ELIGIBILITY_ISSUER_FACULTY_REENTRY_REVIEW_NO_GENUINE_RECEIPT_GRANT_OR_ADMISSION'
SCOPE_KEYS=['plan_only_no_material_contact_delivery_or_decision_performed', 'original_twelve_bindings_groups_and_material_dependencies_not_new_lots_or_gates', 'first_legitimate_context_reference_custodian_or_gap_before_DB01_IPD_or_request_approval', 'record_guide_not_mandatory_lead_intake_checklist_or_new_protocol_acceptance', 'external_inquiry_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty', 'expected_sources_not_received_material_or_contact_permission_no_missing_grant_bootstrap', 'IPD05_local_payload_available_own_content_review_missing_no_new_payload_acquisition', 'IPD09_joint_binding_endpoint_decision_no_prior_self_grant_or_presatisfied_flags', 'IPD11_trace_rule_faculty_scope_predecision_actual_outcome_only_after_authorized_performed_future_delivery', 'IPD12_no_self_approval_future_event_gap_or_global_absence_inference', 'any_actually_required_missing_source_binding_faculty_scope_currentness_constraint_no_grant_no_send_SD01', 'no_genuine_reject_defer_or_positive_decision_fabricated_from_plan_PASS_or_pending_state', 'no_invented_people_channels_calendar_provider_duration_external_count_or_unavailable_response', 'no_auto_dispatch_after_collection_review_decision_annotation_separate_authorized_action_before_dispatch', 'original_attempt_denial_change_uncertainty_no_free_retry_and_all_inherited_boundaries_intact', 'affected_A01_A08_invalidation_before_progress_no_transfer_supersession_rebind', 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_or_Reader_input', 'full_DB01_A01_RT02_RT05_genuine_R06_R08_not_satisfied_by_IPD_contact_permission', 'all14_exclusions_no_W02_acceptance_future_roster_CE10_reverse_gate_or_blanket_R01_R02', 'both_Readers_global_costs_caps_guards_outputs_quotas_reserves_unchanged_no_fit_CPU900_or_free_work', 'CE12_private_deferred_no_final_event_new_entry_prelaunch_condition_claim_not_own_precondition', 'same_assistant_checks_not_genuine_competent_independent_authority_review_or_R08_acceptance', 'no_product_component_crypto_probe_config_or_quota_reserve_change', 'I319_IPD02_action_exact_IPD01_material_dependency_not_prior_grant_not_new_binding_or_gate', 'historical_I295_I296_basis_not_superseded_or_genuine_authority', 'eight_coverage_cards_not_mandatory_full_proof_for_first_legitimate_lead', 'optional_operator_clause_mapping_not_appointment_or_source_verification', 'operator_faculty_evidence_not_exercise_of_IPD09_grant_or_EA_A01_acceptance', 'IPD01_documentary_candidates_not_genuine_appointing_chain_or_scope_match_review', 'IPD01_material_dependency_not_approval_first_gate_for_legitimate_lead_or_empty_preparation', 'no_assumed_operator_distinct_from_issuer_recipient_or_blanket_R01_R02']
CHAIN_FIELDS=['existing_appointment_delegation_body_antecedents_or_exact_gap', 'canonical_operator_aliases_and_accountability_claim', 'exact_source_clause_locator_and_original_claim', 'IPD01_appointing_faculty_chain_and_operator_action_scope_match', 'eligibility_competence_appointment_allowed_denied_scope_and_limits', 'source_validity_currentness_revocation_claim_and_unknowns', 'provider_custodian_provenance_and_own_read_supply_access_basis', 'raw_bytes_supplied_digest_and_separate_authenticity_claims', 'affected_dependencies_assumptions_changes_or_conflicts', 'actual_competent_own_review_source_faculty_scope_reasons_body']
CARD_CLAUSES=[['Account/Git/string/key/title alone is not canonical identity,competence or faculty', 'Do not enroll,appoint or assume operator necessarily distinct from issuer/recipient or impose blanket R01/R02 separation'], ['not genuine faculty evidence', 'Material-preparation dependency IPD01 is not a gate to report legitimate context/lead/gap or prepare empty templates', 'no circular prior IPD09 grant'], ['Appointment evidence is not created by assistant/candidate/name or Git permission', 'no operational actor registry,enrollment,new appointment or retroactive declaration'], ['Retain14 exclusions/current preparers where applicable,not a new categorical prohibition', 'No competence/independence from keys/strings/PASS', 'not R06/R08 appointment'], ['No grant or dispatch from operator evidence', 'No automatic retry/followup/forward/extra recipient/channel/payload/fetch', 'No EA/scope adoption/intake/verification/acceptance/product/crypto/probes/configuration/quota/reserve authority'], ['Host date/hash/new assertion not currentness proof', 'Unknown required validity or mismatch with IPD01 keeps scope pending'], ['Raw claim,recomputed hash and canonical/encoding/signature claims distinct', 'integrity not identity/authenticity/faculty/currentness/eligibility/acceptance', 'No crypto/codec/sign/keygen/operational verification or private evidence auto-publication/backend/runtime input'], ['Same-assistant candidate/check is not genuine review,R08 acceptance or IPD01 proof', 'Final exact approval belongs to IPD09', 'changed material invalidates affected A01-A08,no automatic transfer']]
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)

def inspect(d):
    plan,original,prior=rd(PLAN),rd(ORIGINAL),rd(PRIOR)
    assert d['candidate_id']=='IPD319-02-OPERATOR-AUTHORITY-EVIDENCE-CANDIDATE-01'
    assert d['action_source']==pin(PLAN,'/evidence_actions/1') and d['exact_action']==plan['evidence_actions'][1]
    assert d['original_unit_source']==pin(ORIGINAL,'/resolution_units/1')
    assert d['exact_original_unit']==original['resolution_units'][1]==d['exact_action']['exact_original_unit']==prior['exact_unit']
    assert d['latest_review']==pin(LATEST) and d['historical_candidate']==pin(PRIOR) and d['historical_documentary_review']==pin(PRIOR_REVIEW)
    assert rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    assert d['material_preparation_dependencies']==d['exact_action']['original_material_dependencies']==['IPD01']
    assert d['issuer_dependency']==dict(original_action_source=pin(PLAN,'/evidence_actions/0'),
      required_material=plan['evidence_actions'][0]['material_to_supply_or_rule_to_review'],
      documentary_candidate=pin(P+'D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE.json'),
      documentary_review=pin(P+'D5-I322-I321-documentary-review.json'),
      documentary_basis_not_genuine_IPD01_chain_review_or_grant=True,
      actual_genuine_IPD01_chain_or_faculty=None,actual_operator_scope_match_review=None,
      IPD01_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation=False)
    dependency=d['issuer_dependency']
    assert rd(dependency['documentary_review']['path'])['subject']==dependency['documentary_candidate']
    assert rd(dependency['documentary_candidate']['path'])['actual_state']['IPD01_satisfied'] is False
    assert len(d['coverage_cards'])==8
    for i,(card,clauses) in enumerate(zip(d['coverage_cards'],CARD_CLAUSES)):
        old=prior['evidence_cards'][i]
        assert card['id']==old['id']=='O%02d'%(i+1) and card['topic']==old['topic']
        assert card['source']==pin(PRIOR,'/evidence_cards/'+str(i)) and card['exact_documentary_coverage']==old
        assert all(c in old['review_boundary'] for c in clauses),card['id']
        assert card['actual_material_received'] is None and card['actual_genuine_own_review'] is None
        assert card['provided'] is False and card['verified'] is False
    assert d['source_record_guide']==plan['source_record_guide']
    assert d['source_record_guide']['optional_guide_not_prerequisite_for_legitimate_lead'] is True
    assert len(d['source_record_guide']['actual_record'])==9 and all(v is None for v in d['source_record_guide']['actual_record'].values())
    assert d['operator_faculty_mapping_guide']==dict(fields=CHAIN_FIELDS,actual_mapping={k:None for k in CHAIN_FIELDS},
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
    assert d['actual_state']==dict(context=None,canonical_operator_or_aliases=None,appointment_or_delegation_body_or_antecedents=None,
      source_provider_custodian_or_provenance=None,own_access_basis=None,eligibility_competence_faculty_scope_or_currentness_verified=None,
      actual_competent_reviewer_or_body=None,external_complete_source_inventory=None,sources_received=[],own_reviews=[],reasoned_decisions=[],gaps_or_changes=[],
      IPD02_satisfied=False,IPD02_completed=False,I319_action_performed=False,other_IPD_bindings_satisfied=0,actual_IPD09_grant=False,
      actual_attempts=0,request_sent=False,handoff_sent=False,IP01_completed=False,IP02_started=False,SD01_active=True)
    assert type(d['actual_state']['actual_attempts']) is int
    assert set(d['scope_controls'])==set(SCOPE_KEYS) and all(d['scope_controls'][k] is True for k in SCOPE_KEYS)
    assert d['current_effect']=={**rd(LATEST)['current_effect'],'I319_IPD02_operator_authority_evidence_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_source_receipt_identity_faculty_review_grant_or_acceptance'] is True
    text=(ROOT/'docs/design/D5-I323-IPD02-OPERATOR-AUTHORITY-EVIDENCE.md').read_text()
    for phrase in ['IPD02 conserva exactamente una dependencia material original: IPD01', 'no exige IPD01 ya satisfecho o IPD09 concedido para proponer una pista legítima o preparar guías vacías', 'Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01', 'Esta candidata no busca operadores ni contacta desconocidos', 'No se infiere una obligación general de separación entre operador, emisor y destinatario', 'Las guías no son formularios obligatorios para aportar pista', 'Para decisión positiva siguen siendo necesarios todos los cuerpos/antecedentes/cadena/identidad/elegibilidad/facultad/scope/currentness realmente exigidos', 'Inventario externo desconocido no es cero', 'No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text,phrase
    return dict(original_IPD02_actions=1,material_preparation_dependencies=1,coverage_cards=8,
      source_guide_fields=9,optional_operator_mapping_fields=10,conditional_dispositions=4,scope_controls=31,
      inherited_sections=17,original_payload_raw_bytes=842209,actual_material_receipts=0,external_genuine_body_count=None,
      IPD02_satisfied=False,actual_IPD09_grant=False,actual_attempts=0,actual_dispatch=False,D5_closed=False)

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
 ('issuer_chain_invented',('issuer_dependency','actual_genuine_IPD01_chain_or_faculty'),{}),
 ('scope_match_review_invented',('issuer_dependency','actual_operator_scope_match_review'),{}),
 ('issuer_approval_first',('issuer_dependency','IPD01_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation'),True),
 ('chain_guide_mandatory',('operator_faculty_mapping_guide','optional_not_prerequisite_for_first_legitimate_lead'),False),
 ('chain_received',('operator_faculty_mapping_guide','actual_material_received'),True),
 ('clause_invented',('operator_faculty_mapping_guide','actual_mapping','exact_source_clause_locator_and_original_claim'),'INVENTED'),
 ('positive_review_waived',('operator_faculty_mapping_guide','complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision'),False),
 ('source_guide_mandatory',('source_record_guide','optional_guide_not_prerequisite_for_legitimate_lead'),False),
 ('issuer_invented',('actual_state','canonical_operator_or_aliases'),'INVENTED'),
 ('authority_body_invented',('actual_state','appointment_or_delegation_body_or_antecedents'),{}),
 ('external_zero',('actual_state','external_complete_source_inventory'),0),
 ('own_review_created',('actual_state','own_reviews'),[{}]),
 ('genuine_defer_invented',('actual_state','reasoned_decisions'),['DEFER']),
 ('IPD02_satisfied',('actual_state','IPD02_satisfied'),True),
 ('I319_action_performed',('actual_state','I319_action_performed'),True),
 ('IPD09_grant',('actual_state','actual_IPD09_grant'),True),
 ('request_sent',('actual_state','request_sent'),True),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('external_inquiry_granted',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)])
CRITERIA=['Exact I319 IPD02 action,I291 unit,I295 basis/I296 review subject and latest I322 review pinned.', 'Original material dependency exactly IPD01,genuine appointing faculty/scope match needed,no approval-first gate to legitimate lead or empty preparation.', 'Issuer-dependency action/material/I321 candidate/I322 review exact and consistent;documentary basis not genuine IPD01 chain or reviewed match.', 'Eight ordered O01-O08 coverage cards preserve exact source/material/boundaries,not supersession,new bindings or genuine receipts.', 'O01 canonical operator/aliases/accountability not account/Git/key/title identification or appointment;no assumed operator distinct from issuer/recipient or blanket separation.', 'O02 genuine complete IPD01 faculty/chain/review required for operator scope;historical candidates/PASS not evidence or circular IPD09 grant.', 'O03 existing appointment/delegation/antecedents/appointing faculty,not new registry/enrollment/retroactive authority.', 'O04 genuine eligibility/competence/restrictions/conflicts,all14 exclusions/current preparers where applicable,not categorical new ban or R06/R08 appointment.', 'O05 exact documentary-only actions/denials/finite proposed endpoints/one attempt,no grant,automatic retry or later operational faculty.', 'O06 genuine source-supported validity/currentness/revocation consistent with IPD01,not host date/hash/assertion/polling/probe.', 'O07 source completeness/provenance/custody/raw claims distinct from authenticity/faculty/eligibility/acceptance,no crypto or private auto publication.', 'O08 own competent operator/IPD01 identity/eligibility/faculty/scope review not same-assistant review/R08 acceptance;final approval IPD09.', 'All coverage actual receipts/reviews null,provided/verified false,no evidence received/verified.', 'Nine-field source guide exact,ten-field operator faculty guide empty and optional,no intake checklist or complete-proof prerequisite for first legitimate lead.', 'Complete actually required bodies/chain/eligibility/own review still needed for positive decision;optional guide not sufficiency waiver.', 'Four exact I319 conditional dispositions unperformed/results null,not assistant reasoned reject/defer/positive decisions or new phases.', 'Legitimate existing context/reference/custodian/gap may precede DB01/IPD/request approval,identified issuer/full final proof;five context fields not genuine DB01/full A01 groups.', 'Independent exact own external inquiry authority required,expected reference not permission,missing grant not its own bootstrap.', 'Actual operator/appointment/eligibility/scope/currentness/reviewer/inventory null,four actual lists empty,IPD02/action/grant/envios false,attempts0/SD01 active.', 'Unknown not external zero,unavailable response,global absence or infeasibility;no fictitious actor/source/decision/calendar.', 'Seventeen inherited sections/negative state and31 controls retained,no other IPD/DB01/EA/full A01/RQ02 satisfaction,backward W02/roster/CE10 or blanket R01-R02.', 'Original I289 note2505/eightfiles839704,total842209 raw-byte/hash checked,no new attachment/route/transport-capacity proof.', 'Separate explicit authorized action before dispatch,no automatic action/free retry;IPD11 rule prior/future outcome deferred unchanged.', 'Affected A01-A08 invalidation before progress,no supersession/transfer/rebind;private material own custody/content-publication faculty,no auto commit/Reader input.', 'Readers/global costs/caps/guards/outputs/quotas/reserves/negative I122-CP07-E06-D5 and CE12 boundary unchanged,no fit/CPU900 proof.', 'Same assistant documentary controls not genuine actor independence/authority sufficiency/R08 acceptance;no historical audit execution or prior generator reproduction.', '1425 pins verified against base blobs,1110 published files preserved,publication same37 historical findings/no own new configured patterns.']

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
    assert len(pins)==1425
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i324-source-reconstruction.v1',increment='I324',date='2026-11-30',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I319_IPD02_operator_authority_evidence_documentary_reviewed':True})
def build_review(rec):
    return dict(schema='d5.i324-documentary-review.v1',increment='I324',date='2026-11-30',timezone='Europe/Madrid',base_commit=BASE,
      status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),
      verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_OPERATOR_ELIGIBILITY_IPD01_FACULTY_REENTRY_NOT_GENUINE_SOURCE_REVIEW_GRANT_OR_ACCEPTANCE',findings=[],
      criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1425,preserved_published_files=1110),
      additional_I324_rejections=mutations(rd(SUBJECT)),
      clarifications=['I323 prepares original I319 IPD02 unit with I295/I296 coverage,not actual operator assignment,eligibility verification,appointment or genuine faculty evidence.', 'IPD01 remains exact material-preparation dependency for genuine operator scope review.I321/I322 are documentary basis only,no genuine chain or scope match received.No prior IPD01 satisfaction/IPD09 grant to report legitimate lead or prepare empty guides.', 'Operator need not be presumed distinct from issuer/recipient.All14 exclusions/current preparers apply in their own scope,no categorical new ban,backward W02/roster/CE10,blanket R01-R02 or R06/R08 appointment.', 'Nine-field source guide and ten-field operator/faculty guide optional and empty;first legitimate existing context/reference/custodian/gap may precede DB01/IPD approval and full final proof.Positive decision still requires actually necessary genuine complete bodies/chain/identity/eligibility/faculty/currentness/own review.', 'Expected source/access rule not permission for inquiry/contact/fetch/private access;independent exact own authority required.Unknown inventory not zero,unavailable response,global absence or infeasibility.', 'All actual actor/source/review/decision fields null/empty,IPD02 pending,no genuine reasoned reject/defer/positive body or grant/dispatch.IPD09 joint decision not circular prior grant,separate explicit authorized action before dispatch still required.', 'Original payload/attempt/denial/change/trace/future event split,full DB01/A01/genuine R06/R08,private custody/publication,Readers/costs/quotas and CE12 deferred boundary unchanged.'],
      method=dict(separate_action_unit_source_card_clause_guide_disposition_payload_and_state_checks=True,historical_audits_imported_or_executed=False,prior_generator_reproduction_claimed=False),
      provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),current_effect=rec['current_effect'],
      limitations=['Documentary review only,no genuine source receipt,canonical operator/eligibility/faculty/currentness verification,competent decision,grant,contact or acceptance.',
       'All12 IPD/A01-A08/30 gates/E01-E05 pending,PJC115-R2 disabled,D5 open;no product/component execution or quota/reserve changes.',
       'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'],
      work_unit=dict(over400_lines_declared=True,no_PR_requested=True,established_documentary_main_chain=True,rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I324-audit.py',expected_result=STATUS,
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1105'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1110 and seal['preserved_published1110']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1425,preserved_published_files=1110,
      publication=publication_check(),findings=[],IPD02_satisfied=False,actual_IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
