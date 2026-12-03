#!/usr/bin/env python3
"""I328 separate documentary review checks; no historical audit or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='199e3dc44ecd0f7cb489ac5a661ed7ccb958e0c1'
PLAN=P+'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
PRIOR=P+'D5-I299-IPD04-CHANNEL-UNIQUE-ENDPOINTS-CUSTODIAN-CANDIDATE.json'
PRIOR_REVIEW=P+'D5-I300-I299-documentary-review.json'
LATEST=P+'D5-I326-I325-documentary-review.json'
SUBJECT=P+'D5-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json'
OLD_SEAL=P+'D5-I327-integrity.json'
PRIOR_FILES={SUBJECT,OLD_SEAL,P+'D5-I327-audit.py',P+'D5-I327-preparation-check.json','docs/design/D5-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE.md'}
RECON=P+'D5-I328-I327-source-reconstruction.json'
REVIEW=P+'D5-I328-I327-documentary-review.json'
AUDIT=P+'D5-I328-audit.py'
SEAL=P+'D5-I328-integrity.json'
DOC='docs/design/D5-I328-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-REENTRY-REVIEW.md'
FILES={RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD04_CHANNEL_ENDPOINT_UNIQUENESS_CUSTODY_CONSTRAINT_REENTRY_REVIEW_NO_GENUINE_GRANT_OR_ADMISSION'
SCOPE_KEYS=['plan_only_no_material_contact_delivery_or_decision_performed', 'original_twelve_bindings_groups_and_material_dependencies_not_new_lots_or_gates', 'first_legitimate_context_reference_custodian_or_gap_before_DB01_IPD_or_request_approval', 'record_guide_not_mandatory_lead_intake_checklist_or_new_protocol_acceptance', 'external_inquiry_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty', 'expected_sources_not_received_material_or_contact_permission_no_missing_grant_bootstrap', 'IPD05_local_payload_available_own_content_review_missing_no_new_payload_acquisition', 'IPD09_joint_binding_endpoint_decision_no_prior_self_grant_or_presatisfied_flags', 'IPD11_trace_rule_faculty_scope_predecision_actual_outcome_only_after_authorized_performed_future_delivery', 'IPD12_no_self_approval_future_event_gap_or_global_absence_inference', 'any_actually_required_missing_source_binding_faculty_scope_currentness_constraint_no_grant_no_send_SD01', 'no_genuine_reject_defer_or_positive_decision_fabricated_from_plan_PASS_or_pending_state', 'no_invented_people_channels_calendar_provider_duration_external_count_or_unavailable_response', 'no_auto_dispatch_after_collection_review_decision_annotation_separate_authorized_action_before_dispatch', 'original_attempt_denial_change_uncertainty_no_free_retry_and_all_inherited_boundaries_intact', 'affected_A01_A08_invalidation_before_progress_no_transfer_supersession_rebind', 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_or_Reader_input', 'full_DB01_A01_RT02_RT05_genuine_R06_R08_not_satisfied_by_IPD_contact_permission', 'all14_exclusions_no_W02_acceptance_future_roster_CE10_reverse_gate_or_blanket_R01_R02', 'both_Readers_global_costs_caps_guards_outputs_quotas_reserves_unchanged_no_fit_CPU900_or_free_work', 'CE12_private_deferred_no_final_event_new_entry_prelaunch_condition_claim_not_own_precondition', 'same_assistant_checks_not_genuine_competent_independent_authority_review_or_R08_acceptance', 'no_product_component_crypto_probe_config_or_quota_reserve_change', 'I319_IPD04_action_exact_IPD01_IPD03_material_dependencies_not_prior_grants_or_new_gate', 'historical_I299_I300_basis_not_superseded_or_genuine_channel_use_authority', 'eight_coverage_cards_and_guides_not_mandatory_full_proof_for_first_legitimate_lead', 'optional_channel_mapping_not_approved_endpoint_roster_intake_or_delivery_permission', 'channel_label_availability_custodian_name_credentials_not_own_use_faculty_or_service_guarantee', 'no_endpoint_dedup_normalization_equivalence_or_person_inferred_from_string_address_account_or_network_probe', 'preserve_supplied_aliases_duplicates_conflicts_and_unknown_external_inventory_not_zero', 'required_unknown_transport_encoding_envelope_expansion_count_type_size_cost_service_limits_defer_delivery', 'raw842209_bytes_not_transport_Reader_global_cost_capacity_CPU900_proof_or_free_dedup', 'no_service_backend_provider_path_selection_provision_credentials_probes_config_or_quota_workaround', 'IPD01_IPD03_documentary_candidates_not_genuine_faculty_contact_or_scope_match_review', 'material_dependencies_not_approval_first_gate_for_legitimate_lead_or_empty_preparation_IPD09_joint_exact_approval']
CHAIN_FIELDS=['existing_channel_identifier_type_and_policy_or_exact_gap', 'finite_exact_recipient_endpoint_custodian_source_mapping', 'supplied_endpoint_aliases_duplicates_and_genuine_identity_equivalence_evidence', 'custodian_identity_function_and_preexisting_own_use_faculty_chain', 'IPD01_IPD03_recipient_contact_channel_use_scope_correspondence', 'required_transport_encoding_envelope_expansion_count_type_size_cost_service_constraints_and_unknowns', 'source_validity_currentness_revocation_and_own_read_share_custody_provenance', 'raw_bytes_supplied_digest_and_separate_authenticity_uniqueness_claims', 'affected_dependencies_assumptions_changes_or_conflicts', 'actual_competent_own_review_uniqueness_use_constraints_scope_reasons_body']
CARD_CLAUSES=[['No service/backend/path/provider chosen or provisioned', 'credential discovery,account enrollment,configuration or quota/reserve change', 'Channel label/account availability not permission or service guarantee'], ['Deduplicate only genuinely established identical endpoints', 'not string/normalization/address guesses or DNS/network probes', 'Endpoint not human identity/contact faculty', 'No route expansion/redirect/extra recipient assumed'], ['Custodian/name/title/Git/credentials not canonical authority or permission', 'no custodian assigned or new authority/operational custody/ledger/durability created', 'no contact or credential access to fill it'], ['not genuine faculty/contact evidence', 'Material dependency is not a gate to supply legitimate context/reference/gap or prepare empty candidate', 'Final exact recipient/channel/payload approval remains IPD09,no prior-grant cycle'], ['Raw842209 documentary bytes and repeated contents not transport fit,Reader/global resource/service900 proof or free dedup', 'Any required unresolved channel/transport constraint defers delivery', 'Do not change quota,split/extract/compress payload,add service or probe performance to make it fit'], ['Host date/hash/new assertion not validity or freshness proof', 'no invented deadline,polling,clock/platform/provider/network probes or assumed active endpoints', 'Unknown required validity/use scope or mismatch keeps IPD04 pending,not sent'], ['Raw supplied hash,recomputed integrity,canonical/encoding/signature claims separate', 'integrity not authenticity/identity/uniqueness/use faculty/currentness/acceptance', 'No codec/crypto/signing/keygen/operational verify or private evidence auto-publication/new backend/Reader input'], ['Same-assistant candidate/PASS not genuine review or R08 acceptance', 'Applicable14 exclusions/current preparers retained', 'IPD09 owns exact approval,no automatic binding satisfaction/channel selection/grant/dispatch or transfer']]
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)

def inspect(d):
    plan,original,prior=rd(PLAN),rd(ORIGINAL),rd(PRIOR)
    assert d['candidate_id']=='IPD319-04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE-01'
    assert d['action_source']==pin(PLAN,'/evidence_actions/3') and d['exact_action']==plan['evidence_actions'][3]
    assert d['original_unit_source']==pin(ORIGINAL,'/resolution_units/3')
    assert d['exact_original_unit']==original['resolution_units'][3]==d['exact_action']['exact_original_unit']==prior['exact_unit']
    assert d['latest_review']==pin(LATEST) and d['historical_candidate']==pin(PRIOR) and d['historical_documentary_review']==pin(PRIOR_REVIEW)
    assert rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    assert d['material_preparation_dependencies']==d['exact_action']['original_material_dependencies']==['IPD01','IPD03']
    assert d['issuer_dependency']==dict(original_action_source=pin(PLAN,'/evidence_actions/0'),
      required_material=plan['evidence_actions'][0]['material_to_supply_or_rule_to_review'],
      documentary_candidate=pin(P+'D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE.json'),
      documentary_review=pin(P+'D5-I322-I321-documentary-review.json'),
      documentary_basis_not_genuine_IPD01_chain_review_or_grant=True,
      actual_genuine_IPD01_chain_or_faculty=None,actual_channel_use_scope_match_review=None,
      IPD01_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation=False)
    dependency=d['issuer_dependency']
    assert rd(dependency['documentary_review']['path'])['subject']==dependency['documentary_candidate']
    assert rd(dependency['documentary_candidate']['path'])['actual_state']['IPD01_satisfied'] is False
    assert d['recipient_dependency']==dict(original_action_source=pin(PLAN,'/evidence_actions/2'),
      required_material=plan['evidence_actions'][2]['material_to_supply_or_rule_to_review'],
      documentary_candidate=pin(P+'D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json'),
      documentary_review=pin(P+'D5-I326-I325-documentary-review.json'),
      documentary_basis_not_genuine_canonical_recipient_contact_review_or_grant=True,
      actual_genuine_recipient_contact_mapping=None,actual_channel_scope_match_review=None,
      IPD03_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation=False)
    recipient=d['recipient_dependency']
    assert rd(recipient['documentary_review']['path'])['subject']==recipient['documentary_candidate']
    assert rd(recipient['documentary_candidate']['path'])['actual_state']['IPD03_satisfied'] is False
    assert len(d['coverage_cards'])==8
    for i,(card,clauses) in enumerate(zip(d['coverage_cards'],CARD_CLAUSES)):
        old=prior['evidence_cards'][i]
        assert card['id']==old['id']=='C%02d'%(i+1) and card['topic']==old['topic']
        assert card['source']==pin(PRIOR,'/evidence_cards/'+str(i)) and card['exact_documentary_coverage']==old
        assert all(c in old['review_boundary'] for c in clauses),card['id']
        assert card['actual_material_received'] is None and card['actual_genuine_own_review'] is None
        assert card['provided'] is False and card['verified'] is False
    assert d['channel_endpoint_inventory']==dict(actual_proposed_exact_endpoints=[],actual_recipient_endpoint_channel_custodian_mappings=[],
      actual_approved_endpoint_list=None,actual_external_endpoint_inventory_or_count=None,actual_genuine_channel_use_constraint_review=None,
      actual_use_or_delivery_granted=False,actual_channel_selected_or_provisioned=False,actual_transport_fit_verified=False,
      actual_required_constraint_inventory=None,no_endpoint_dedup_normalization_or_equivalence_inferred_from_strings=True)
    assert d['source_record_guide']==plan['source_record_guide']
    assert d['source_record_guide']['optional_guide_not_prerequisite_for_legitimate_lead'] is True
    assert len(d['source_record_guide']['actual_record'])==9 and all(v is None for v in d['source_record_guide']['actual_record'].values())
    assert d['channel_endpoint_mapping_guide']==dict(fields=CHAIN_FIELDS,actual_mapping={k:None for k in CHAIN_FIELDS},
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
    assert d['actual_state']==dict(context=None,channel_endpoints_or_custodian=None,channel_use_contact_policy_or_contract_bodies=None,
      source_provider_custodian_or_provenance=None,own_access_basis=None,uniqueness_use_faculty_constraints_scope_or_currentness_verified=None,
      actual_competent_reviewer_or_body=None,external_complete_source_inventory=None,sources_received=[],own_reviews=[],reasoned_decisions=[],gaps_or_changes=[],
      IPD04_satisfied=False,IPD04_completed=False,I319_action_performed=False,other_IPD_bindings_satisfied=0,actual_IPD09_grant=False,
      actual_attempts=0,request_sent=False,handoff_sent=False,IP01_completed=False,IP02_started=False,SD01_active=True)
    assert type(d['actual_state']['actual_attempts']) is int
    assert set(d['scope_controls'])==set(SCOPE_KEYS) and all(d['scope_controls'][k] is True for k in SCOPE_KEYS)
    assert d['current_effect']=={**rd(LATEST)['current_effect'],'I319_IPD04_channel_endpoints_custodian_evidence_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_source_receipt_identity_faculty_review_grant_or_acceptance'] is True
    text=(ROOT/'docs/design/D5-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE.md').read_text()
    for phrase in ['IPD04 conserva exactamente las dependencias materiales IPD01 e IPD03', 'No se exige IPD01/IPD03 ya satisfechos o IPD09 concedido para aportar pista legítima o preparar guías vacías', 'Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01', 'Etiqueta/disponibilidad del canal, identidad o credenciales no son facultad o garantía de servicio', 'no se accede a credenciales, busca directorio/endpoints, consulta DNS/red, sigue redirect o prueba servicios', 'deduplicar sólo endpoints genuinamente establecidos idénticos', 'Lo requerido desconocido permanece como gap', 'Para decisión positiva siguen siendo necesarios todos los cuerpos/antecedentes/cadena/mappings/facultad de uso/unicidad/scope/currentness/restricciones realmente exigidos', 'Inventario externo desconocido no es cero', 'No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text,phrase
    return dict(original_IPD04_actions=1,material_preparation_dependencies=2,coverage_cards=8,
      source_guide_fields=9,optional_channel_mapping_fields=10,conditional_dispositions=4,scope_controls=35,
      inherited_sections=17,original_payload_raw_bytes=842209,actual_material_receipts=0,external_genuine_body_count=None,
      IPD04_satisfied=False,actual_IPD09_grant=False,actual_attempts=0,actual_dispatch=False,D5_closed=False)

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
 ('recipient_dependency_waived',('material_preparation_dependencies',),['IPD01']),
 ('recipient_contact_invented',('recipient_dependency','actual_genuine_recipient_contact_mapping'),{}),
 ('recipient_approval_first',('recipient_dependency','IPD03_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation'),True),
 ('endpoint_invented',('channel_endpoint_inventory','actual_proposed_exact_endpoints'),['INVENTED']),
 ('endpoint_list_approved',('channel_endpoint_inventory','actual_approved_endpoint_list'),[]),
 ('external_endpoints_zero',('channel_endpoint_inventory','actual_external_endpoint_inventory_or_count'),0),
 ('use_granted',('channel_endpoint_inventory','actual_use_or_delivery_granted'),True),
 ('endpoint_inference_allowed',('channel_endpoint_inventory','no_endpoint_dedup_normalization_or_equivalence_inferred_from_strings'),False),
 ('channel_provisioned',('channel_endpoint_inventory','actual_channel_selected_or_provisioned'),True),
 ('transport_fit_invented',('channel_endpoint_inventory','actual_transport_fit_verified'),True),
 ('constraint_inventory_invented',('channel_endpoint_inventory','actual_required_constraint_inventory'),[]),
 ('issuer_chain_invented',('issuer_dependency','actual_genuine_IPD01_chain_or_faculty'),{}),
 ('scope_match_review_invented',('issuer_dependency','actual_channel_use_scope_match_review'),{}),
 ('issuer_approval_first',('issuer_dependency','IPD01_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation'),True),
 ('chain_guide_mandatory',('channel_endpoint_mapping_guide','optional_not_prerequisite_for_first_legitimate_lead'),False),
 ('chain_received',('channel_endpoint_mapping_guide','actual_material_received'),True),
 ('clause_invented',('channel_endpoint_mapping_guide','actual_mapping','IPD01_IPD03_recipient_contact_channel_use_scope_correspondence'),'INVENTED'),
 ('positive_review_waived',('channel_endpoint_mapping_guide','complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision'),False),
 ('source_guide_mandatory',('source_record_guide','optional_guide_not_prerequisite_for_legitimate_lead'),False),
 ('issuer_invented',('actual_state','channel_endpoints_or_custodian'),'INVENTED'),
 ('authority_body_invented',('actual_state','channel_use_contact_policy_or_contract_bodies'),{}),
 ('external_zero',('actual_state','external_complete_source_inventory'),0),
 ('own_review_created',('actual_state','own_reviews'),[{}]),
 ('genuine_defer_invented',('actual_state','reasoned_decisions'),['DEFER']),
 ('IPD04_satisfied',('actual_state','IPD04_satisfied'),True),
 ('I319_action_performed',('actual_state','I319_action_performed'),True),
 ('IPD09_grant',('actual_state','actual_IPD09_grant'),True),
 ('request_sent',('actual_state','request_sent'),True),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('external_inquiry_granted',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)])
CRITERIA=['Exact I319 IPD04 action,I291 unit,I299 basis/I300 review subject and latest I326 review pinned.', 'Original material dependencies exactly IPD01/IPD03,genuine issuer faculty/recipient contact scope match required,no approval-first gate to legitimate lead or empty preparation.', 'Issuer I321/I322 and recipient I325/I326 action/material/candidate/review references match;documentary basis not genuine chains,mappings or scope reviews.', 'Eight ordered C01-C08 source/card/material/boundaries retained,not new bindings/gates or genuine receipts.', 'C01 existing proposed channel/policy scope not service/backend/path/provider selection,credential discovery,enrollment,configuration or quota/reserve change;label availability not permission/service guarantee.', 'C02 finite exact recipient-endpoint mapping preserves aliases/duplicates;dedup only genuinely established identical endpoints,no normalization/address guessing/DNS probe/person inference/route expansion.', 'C03 genuine custodian identity/function/own-use faculty complete sources/antecedents needed,name/title/Git/credentials not permission,new custody/ledger/durability or contact to fill gaps.', 'C04 genuine complete IPD01/IPD03 faculty/contact evidence needed,candidates/PASS not evidence or prior IPD09 grant.', 'C05 raw842209/repeated content not encoding/envelope/expansion/count/type/size/transport-fit/Reader/service900 proof or free dedup;required unknown constraints defer delivery,no payload/quota/service/probe workaround.', 'C06 source-supported use/custody/contact validity/currentness/revocation,not host date/hash/assertion/polling/probe/assumed active endpoint.', 'C07 complete available sources/provenance/custody/raw claims distinct from authenticity/identity/uniqueness/use faculty/acceptance,no crypto/private auto publication/new backend/Reader input.', 'C08 genuine own competent recipient-endpoint-channel-custodian/uniqueness/use/constraint/IPD01-IPD03/scope review not same-assistant PASS/R08 acceptance,final exact approval IPD09.', 'All coverage actual receipts/reviews null,provided/verified false,no source receipt/operational verification.', 'Channel inventory endpoints/mappings empty,approved list/external inventory/review/required constraints null,use/provision/fit false,no dedup/normalization/equivalence inference from strings.', 'Nine-field source guide exact,ten-field channel guide empty and optional,no lead intake checklist/new schema/phase.', 'Complete actually required genuine bodies/chain/mappings/use faculty/uniqueness/scope/currentness/constraints/own review still needed for positive decision,not waived by optional guide.', 'Four exact I319 dispositions unperformed/results null,not assistant genuine reject/defer/positive bodies or new gates.', 'Legitimate context/reference/custodian/gap before DB01/IPD/request approval,identified issuer/full final proof;five context fields not genuine DB01/full A01 groups.', 'Independent exact own inquiry/contact/fetch/private access authority required,expected reference not permission,no missing-grant bootstrap.', 'Actual channel/endpoints/custodian/policy/faculty/constraint/reviewer/inventory null,four lists empty,IPD04/action/grant/envios false,attempts0/SD01 active.', 'Unknown not external zero,unavailable response,global absence or infeasibility,no invented endpoint/provider/custodian/constraint/guarantee/calendar/decision.', 'Seventeen inherited sections/negative state and35 controls intact,no other IPD/DB01/EA/full A01/RQ02 satisfaction or transfer;all14 exclusions,no backward W02/roster/CE10/blanket R01-R02.', 'Original I289 note2505/eightfiles839704,total842209 raw-byte/hash checked,no new attachment/route/transport-capacity proof.', 'Separate explicitly authorized action before dispatch,no automatic action/free retry;IPD09 joint exact recipient/channel/payload approval,IPD11 rule prior/future outcome deferred unchanged.', 'Affected A01-A08 invalidation before progress,no supersession/transfer/rebind;private custody/content-publication authority,no auto commit/Reader input.', 'Readers/global costs/caps/guards/outputs/quotas/reserves/negative I122-CP07-E06-D5 and CE12 boundary unchanged,no fit/CPU900 proof.', 'Same assistant documentary review not genuine actor independence/channel-use authority/constraint sufficiency/R08 acceptance,no historical audit execution or prior generator reproduction.', '1445 pins verified against base blobs,1130 published files preserved,publication same37 historical findings/no own new configured patterns.']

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
    assert len(pins)==1445
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i328-source-reconstruction.v1',increment='I328',date='2026-12-03',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'I319_IPD04_channel_endpoints_custodian_evidence_documentary_reviewed':True})
def build_review(rec):
    return dict(schema='d5.i328-documentary-review.v1',increment='I328',date='2026-12-03',timezone='Europe/Madrid',base_commit=BASE,
      status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),
      verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_CHANNEL_ENDPOINT_CUSTODY_CONSTRAINT_REENTRY_NOT_GENUINE_FACULTY_FIT_GRANT_OR_ACCEPTANCE',findings=[],
      criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1445,preserved_published_files=1130),
      additional_I328_rejections=mutations(rd(SUBJECT)),
      clarifications=['I327 prepares exact I319 IPD04 unit with I299/I300 coverage,not actual channel selection/provisioning,endpoint approval,custodian assignment,use faculty or transport guarantee.', 'IPD01 and IPD03 remain original material dependencies for genuine channel-use/recipient-scope review.I321/I322 and I325/I326 documentary basis only,no genuine chain/mapping/review received.No prior satisfaction/IPD09 grant to propose legitimate lead or prepare empty guides.', 'Dedup only genuinely established identical endpoints,supplied aliases/duplicates/ambiguities preserved.No normalization/string/address guessing,DNS/network probes,person inference,redirect/route expansion or extra recipient assumptions.', 'Raw842209 note-plus-eight-file bytes and repeated content not transport encoding/envelope/expansion/count/type/size/fit,Reader/global costs/service900 proof.Required unknown use/cost/service/transport constraints defer delivery,no quota/service/probe/payload alteration to make fit.', 'Both guides optional and empty,not mandatory lead checklist or new acceptance phase;complete actually required genuine bodies/chains/mappings/custodian/use faculty/uniqueness/currentness/constraints and own review still needed for positive decision.', 'Inventory endpoints/mappings empty,approved list/external count/review/required constraints null,use/provision/fit false.Unknown not zero/unavailable/global absence/infeasibility.No genuine reject/defer/positive body or grant/dispatch.', 'Independent exact own external inquiry/contact/fetch/private access faculty required,expected source not permission.IPD09 joint exact recipient/channel/payload approval need not earlier self grant;separate explicit action before dispatch still required.Original payload/attempt/denial/change/trace/full A01/private custody/Readers/quotas/CE12 boundaries intact.'],
      method=dict(separate_action_unit_source_card_clause_guide_disposition_payload_and_state_checks=True,historical_audits_imported_or_executed=False,prior_generator_reproduction_claimed=False),
      provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),current_effect=rec['current_effect'],
      limitations=['Documentary review only,no genuine source receipt,channel uniqueness/use faculty/constraints/currentness verification,competent decision,grant,contact or acceptance.',
       'All12 IPD/A01-A08/30 gates/E01-E05 pending,PJC115-R2 disabled,D5 open;no product/component execution or quota/reserve changes.',
       'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'],
      work_unit=dict(over400_lines_declared=True,no_PR_requested=True,established_documentary_main_chain=True,rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I328-audit.py',expected_result=STATUS,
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1125'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1130 and seal['preserved_published1130']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1445,preserved_published_files=1130,
      publication=publication_check(),findings=[],IPD04_satisfied=False,actual_IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
