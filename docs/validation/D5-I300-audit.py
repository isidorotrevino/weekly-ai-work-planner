#!/usr/bin/env python3
"""I300 own documentary IPD04 review; no authority/source verification or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '3a20eb5d5d31ee744f7da0a83838013be8bd14d4'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
PLAN_REVIEW = P+'D5-I298-I297-documentary-review.json'
SUBJECT = P+'D5-I299-IPD04-CHANNEL-UNIQUE-ENDPOINTS-CUSTODIAN-CANDIDATE.json'
PRIOR_CHECK = P+'D5-I299-preparation-check.json'
PRIOR_AUDIT = P+'D5-I299-audit.py'
PRIOR_SEAL = P+'D5-I299-integrity.json'
PRIOR_DOC = 'docs/design/D5-I299-IPD04-CHANNEL-UNIQUE-ENDPOINTS-CUSTODIAN.md'
PRIOR_FILES = {SUBJECT,PRIOR_CHECK,PRIOR_AUDIT,PRIOR_SEAL,PRIOR_DOC}
RECON = P+'D5-I300-I299-source-reconstruction.json'
REVIEW = P+'D5-I300-I299-documentary-review.json'
AUDIT = P+'D5-I300-audit.py'
SEAL = P+'D5-I300-integrity.json'
DOC = 'docs/design/D5-I300-I299-IPD04-CHANNEL-ENDPOINT-CUSTODIAN-REVIEW.md'
FILES = {RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD04_CANDIDATE_REVIEW_CHANNEL_UNIQUE_ENDPOINTS_CUSTODY_REQUIRED_CONSTRAINTS_GENUINE_REVIEW_MISSING_NOT_GRANTED_NOT_ADMITTED'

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

CARD_TOPICS = ['existing_proposed_channel_and_documentary_scope','finite_unique_endpoint_recipient_mapping','legitimate_custodian_and_own_use_faculty',
'IPD01_IPD03_dependency_and_contact_scope_match','required_transport_payload_and_service_constraints','channel_contact_validity_currentness_and_revocation',
'complete_sources_integrity_provenance_and_private_custody','genuine_own_scope_channel_mapping_and_constraint_review']
CARD_WORDS = [
(['existing channel identifier/type and policy/use references','exact I289 documentary payload','no channel selected'],['No service/backend/path/provider chosen or provisioned','credential discovery','quota/reserve change','not permission or service guarantee']),
(['Finite proposed exact endpoints','canonical recipient/aliases','duplicates/aliases,identity/equivalence evidence','completeness limits'],['only genuinely established identical endpoints','not string/normalization/address guesses or DNS/network probes','Endpoint not human identity/contact faculty','No route expansion/redirect/extra recipient assumed']),
(['Genuine custodian identity/function','existing channel use/custody authority','complete applicable sources/antecedents/provenance','allowed/denied actions'],['Custodian/name/title/Git/credentials not canonical authority','no custodian assigned','Missing use faculty/custody leaves gap','no contact or credential access']),
(['Genuine IPD01 faculty source/chain/review and IPD03','each proposed endpoint/channel/custodian and exact payload'],['I293/I294 and I297/I298 candidates/same-assistant reviews not genuine','not a gate to supply legitimate context/reference/gap','Final exact recipient/channel/payload approval remains IPD09,no prior-grant cycle']),
(['genuine existing channel policy/contract','note2505 bytes/eight files839704','transport encoding/envelope/attachment expansion,counts/types/sizes','own use/cost/service assumptions','completeness/unknowns'],['Raw842209 documentary bytes','not transport fit','Any required unresolved channel/transport constraint defers delivery','Do not change quota,split/extract/compress payload,add service or probe performance','fresh exact decision']),
(['channel/custody/use/contact validity/currentness/revocation','consistent with IPD01/IPD03','independent provenance and unknowns'],['Host date/hash/new assertion not validity','no invented deadline,polling','network probes or assumed active endpoints','keeps IPD04 pending,not sent']),
(['complete originals/immutable locators','authors/providers/custody','own read/share provenance','all antecedents/references/assumptions/units/scope'],['Raw supplied hash,recomputed integrity,canonical/encoding/signature claims separate','not authenticity/identity/uniqueness/use faculty','No codec/crypto','private evidence auto-publication/new backend/Reader input']),
(['Competent own-authority reviewer','recipient-endpoint-channel-custodian/use/uniqueness/constraint/scope/currentness match','IPD01/IPD03 evidence','not supplied here'],['Same-assistant candidate/PASS not genuine review or R08 acceptance','without reverse W02/future roster/CE10 or blanket R01/R02','IPD09 owns exact approval','no automatic binding satisfaction/channel selection/grant/dispatch or transfer'])]
TEMPLATE_KEYS = {
'endpoint_mapping':'exact_recipient_human_aliases_claim linked_channel_claim linked_custodian_claim supplied_aliases_and_duplicate_claims exact_endpoint_equality_source_or_reason linked_IPD01_IPD03_source_claims known_required_transport_constraints_claim exact_endpoint_claim complete_aliases_and_ambiguities organization_role_claim source_clause_links actual_canonical_identity_or_faculty_verified',
'channel_custody_source':'documentary_reference_id preexisting_record_title_type_and_origin_claim body_or_immutable_locator_availability raw_bytes_or_count_claim supplied_raw_digest_claim own_recomputed_raw_digest canonical_encoding_or_signature_claim author_provider_custody_provenance own_share_or_access_basis antecedent_and_assumption_inventory exact_faculty_competence_scope_clause_links validity_currentness_revocation_claim actual_authenticity_or_authority_verified',
'own_review':'reviewer_canonical_identity_and_own_authority competence_eligibility_and_scope reviewed_complete_sources_and_clauses reasoned_source_faculty_identity_currentness_conclusion gaps_contradictions_dependencies_and_changes review_body_locator_bytes_digest_provenance actual_competent_review_created'}
SCOPE_KEYS = 'coverage_cards_not_new_bindings_or_acceptance_gates unverified_endpoint_claim_not_approved_mapping_or_use_authority genuine_available_complete_sources_and_own_competent_review_required candidate_does_not_create_person_source_authority_appointment_review_or_grant evidence_sufficiency_for_IPD04_not_IPD09_authorization_or_EA_A01_acceptance actual_IPD11_outcome_not_predecision_requirement no_external_search_fetch_contact_private_access_or_operational_verification_authorized raw_integrity_canonical_signature_claims_authenticity_faculty_review_separate no_private_evidence_credentials_transcripts_logs_auto_commit_or_new_backend_Reader_input'.split()
SCOPE_KEYS.append('no_hidden_service_provisioning_credential_access_or_quota_change')
SCOPE_KEYS.extend(['no_endpoint_dedup_normalization_or_identity_inference_without_genuine_source','raw_documentary_bytes_not_transport_fit','unresolved_required_transport_constraints_defer_delivery'])
SCOPE_KEYS.append('genuine_IPD01_IPD03_and_channel_use_scope_match_required_before_final_IPD09_decision')
STEP_WORDS = [
['legitimately supplied','without DB01/IPD approval prerequisite','no search/discovery/credential access/contact/fetch/private lookup/probe'],
['finite proposed recipient-endpoint-channel-custodian mappings','all aliases/duplicates/ambiguities','only source-established identical endpoints','no normalization/string/person inference'],
['genuine IPD01 faculty and IPD03 recipient/contact evidence or preserve their gaps','required channel/transport constraints','raw bytes not fit guarantee,no quota/configuration/probe'],
['genuinely competent own-authority actor','endpoint uniqueness,custody/use/contact faculty,required constraints','complete sources','assistant not substitute'],
['original claims/gaps/conflicts/changes','unresolved required transport constraint means defer delivery','no service/credential/configuration/quota/probe','automatic transfer/active rebind'],
['finite proposed mapping/use authority or exact missing-channel/limit gap','not provisioned channel or approved endpoint list','IPD09 jointly approves exact recipient/channel/payload without prior grant']]

def inspect(d):
    resolution,request=rd(RESOLUTION_PLAN),rd(AUTH_REQUEST)
    assert d['candidate_id']=='IPD04-CHANNEL-UNIQUE-ENDPOINTS-CUSTODIAN-CANDIDATE-01'
    assert d['unit_source']==pin(RESOLUTION_PLAN,'/resolution_units/3') and d['exact_unit']==resolution['resolution_units'][3]
    assert d['requirement_source']==pin(AUTH_REQUEST,'/authorization_binding_requirements/3') and d['exact_requirement']==request['authorization_binding_requirements'][3]
    assert d['latest_review']==pin(PLAN_REVIEW) and d['first_genuine_input']==resolution['first_genuine_input']
    dep=d['issuer_dependency']
    assert dep['source']==pin(RESOLUTION_PLAN,'/resolution_units/0') and dep['exact_requirement']==resolution['resolution_units'][0]
    assert dep['candidate_source']==pin(P+'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json') and dep['documentary_review_source']==pin(P+'D5-I294-I293-documentary-review.json')
    assert dep['actual_genuine_IPD01_faculty_source_or_review'] is None and dep['verified'] is False
    assert dep['candidate_or_same_assistant_review_not_authority_evidence'] is True and dep['no_dependency_approval_needed_to_supply_legitimate_lead_or_prepare_documentary_candidate'] is True
    assert d['exact_unit']['material_preparation_dependencies']==['IPD01','IPD03']
    recipient=d['recipient_dependency']
    assert recipient['source']==pin(RESOLUTION_PLAN,'/resolution_units/2') and recipient['exact_requirement']==resolution['resolution_units'][2]
    assert recipient['candidate_source']==pin(P+'D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY-CANDIDATE.json') and recipient['documentary_review_source']==pin(PLAN_REVIEW)
    assert recipient['actual_genuine_IPD03_human_contact_source_or_review'] is None and recipient['verified'] is False and recipient['candidate_or_same_assistant_review_not_contact_evidence'] is True


    cards=d['evidence_cards'];assert len(cards)==8 and [x['id'] for x in cards]==['C%02d'%i for i in range(1,9)] and [x['topic'] for x in cards]==CARD_TOPICS
    for row,(material,boundary) in zip(cards,CARD_WORDS):
        assert all(word in row['required_information'] for word in material),row['id']
        assert all(word in row['review_boundary'] for word in boundary),row['id']
        assert all(row[key] is None for key in ['actual_material_or_reference','actual_supplier_claim','actual_verified_fact_or_competent_review'])
        assert row['provided'] is False and row['verified'] is False
    templates=d['documentary_templates'];assert set(templates)==set(TEMPLATE_KEYS)
    list_keys={'linked_IPD01_IPD03_source_claims','source_clause_links','exact_faculty_competence_scope_clause_links','reviewed_complete_sources_and_clauses'}
    false_keys={'actual_canonical_identity_or_faculty_verified','actual_authenticity_or_authority_verified','actual_competent_review_created'}
    for group,keys in TEMPLATE_KEYS.items():
        assert set(templates[group])==set(keys.split()),group
        for key,value in templates[group].items():
            if key in list_keys:assert value==[],key
            elif key in false_keys:assert value is False,key
            else:assert value is None,key
    assert d['actual_records']==dict(endpoint_mappings=[],channel_custody_sources=[],competent_reviews=[],gaps_or_changes=[],decisions=[])
    state=d['actual_state'];null_keys='context finite_proposed_endpoint_inventory channel_custody_or_use_sources independent_source_provenance_or_custodian verified_recipient_endpoint_channel_custodian_mapping verified_validity_or_revocation actual_complete_external_source_inventory actual_competent_review actual_approved_unique_endpoint_list actual_transport_or_service_fit_verified selected_channel_endpoint_or_custodian'.split()
    false_state='IPD04_satisfied IPD04_completed I291_unit_performed actual_IPD09_authority_grant request_sent handoff_sent'.split()
    zero_keys='actual_materials_received actual_sources_verified other_IPD_bindings_satisfied'.split()
    assert set(state)==set(null_keys+false_state+zero_keys+['SD01_active'])
    assert all(state[k] is None for k in null_keys) and all(state[k] is False for k in false_state)
    assert all(type(state[k]) is int and state[k]==0 for k in zero_keys) and state['SD01_active'] is True
    steps=d['future_documentary_steps'];assert len(steps)==6 and [x['id'] for x in steps]==['S%02d'%i for i in range(1,7)]
    for row,words in zip(steps,STEP_WORDS):assert row['performed'] is False and row['actual_result'] is None and all(word in row['conditional_action'] for word in words),row['id']
    scope=d['review_scope'];assert set(scope)==set(SCOPE_KEYS) and all(scope[k] is True for k in SCOPE_KEYS)
    delivery=d['exact_proposed_delivery_scope'];assert delivery['source']==pin(AUTH_REQUEST)
    assert delivery['message']==request['exact_proposed_message'] and delivery['files']==request['exact_proposed_attachments'] and delivery['totals']==request['payload_totals']
    assert delivery['known_payload_not_authority_or_transport_capacity_proof'] is True
    preserved=d['preserved_plan'];assert set(preserved)=={'completion_boundary','conditional_outcome_split','order_semantics','preserved_request'}
    for key in preserved:assert preserved[key]==resolution[key],key
    for key in ['access_controls','preserved_request_delivery','preserved_request_stop_rules','preserved_critical_boundaries','inherited_boundaries']:assert d[key]==resolution[key],key
    assert len(d['preserved_critical_boundaries'])==18
    assert d['current_effect']=={**rd(PLAN_REVIEW)['current_effect'],'IPD04_channel_unique_endpoints_custodian_candidate_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_genuine_material_acquisition_identity_faculty_review_grant_dispatch_or_acceptance'] is True
    pointers(d)
    return dict(evidence_cards=8,documentary_template_groups=3,empty_actual_record_lists=5,future_steps=6,all_steps_unperformed=True,
        proposed_unique_endpoint_mapping=None,channel_custody_or_use_source=None,actual_approved_unique_endpoint_list=None,actual_transport_fit=None,selected_channel_or_custodian=None,actual_genuine_IPD01_faculty=None,genuine_competent_review=None,external_complete_inventory=None,
        IPD04_satisfied=False,IPD09_granted=False,request_sent=False,handoff_sent=False,IP01_completed=False)

CRITERIA = ['Exact I291 IPD04 unit/I289 channel requirement and I298 review retained,material dependencies IPD01/IPD03 exact.', 'Eight C01-C08 coverage cards empty/unprovided/unverified,not genuine channel/mapping/constraint evidence or new gates.', 'C01 existing channel identifier/type/policy/use refs for exact I289 scope,availability/access unknown,no channel selected.', 'No provider/service/backend/path/account chosen/provisioned,credential discovery,enrollment/configuration or quota/reserve changes.', 'C02 finite proposed exact endpoint-recipient-alias-channel-custodian mappings retain all source provenance/duplicates/ambiguities/completeness limits.', 'Endpoint equality only genuinely established from sources,no normalization/string/address assumptions,DNS/network probe or person inferred.', 'No route expansion/redirect/extra recipient/approved unique list inferred from empty template or alias equivalence.', 'C03 genuine custodian identity/function/existing use-custody authority/full antecedents/provenance/allowed-denied actions/scope/share-access limits.', 'Custodian/name/title/Git/credential not authority/use permission,operational custody/ledger/durability or appointment.', 'C04 genuine matching IPD01 faculty and IPD03 human/contact sources needed,not I293-I294/I297-I298 documentary PASS.', 'Two dependency blocks preserve exact source/candidate/review refs,genuine material null/verified false,no prior-grant or lead-reporting barrier.', 'C05 existing genuine policy/contract limits required for exact note/eight files,encoding/envelope/attachment expansion,counts/types/sizes/recipient-endpoint/use-cost-service assumptions.', 'Raw842209 bytes/repeated content not transport fit,Reader/global resources/service900 proof or free dedup.', 'Any unresolved required channel/transport constraint defers delivery;unknown optional/nonapplicable facts not invented or assumed sufficient.', 'No quota/payload split-extract-compress/service/probe workaround;changed scope needs fresh fixing/review/decision.', 'C06 genuine channel/custody/use/contact validity/currentness/revocation consistent with IPD01/IPD03,no host date/hash/assertion/deadline/polling/probe/active-endpoint assumption.', 'C07 complete originals/locators/raw claims/author/provider/custody/own read-share/all antecedents/references/assumptions/units/scope/external inventory limits.', 'Raw supplied hash,recomputed integrity,canonical/signature claims separate/null,not authenticity/identity/uniqueness/use-faculty/currentness/acceptance proof.', 'C08 genuine competent own-authority review of finite exact mapping/use/uniqueness/required constraints/scope/currentness/full IPD01-IPD03 sources/reasons,not supplied.', 'Same-assistant candidate/check/review not genuine review or R08 acceptance;IPD09 owns exact joint recipient/channel/payload approval.', 'All14 exclusions/current preparers applicable,no reverse W02/future roster/CE10 or blanket R01/R02 condition.', 'Three descriptive templates exact keys/null/list/false state,including recipient/endpoint/channel/custodian/equality/constraints links,no actual mapping.', 'Five actual lists empty,no real endpoint/source/review/gap/provider reason/decision fabricated.', 'Actual proposed inventory/use source/custodian/verified mapping/validity/review/external inventory/approved endpoints/transport fit/selection unknown-null.', 'Zero received/verified activity not external absence or complete roster;IPD04 incomplete/unsatisfied,I291 unit unperformed,grant/envíos false,SD01 active.', 'Six future steps unperformed/results null,only genuinely supplied mappings inventoried,no service/credential/probe to fill gaps.', 'No exact finite list/unknown contact-use faculty/required unresolved constraint defers action without global authority absence inference.', 'Changes preserve originals/conflicts and invalidate affected A01-A08,no overwrite/automatic supersession/transfer/rebind.', 'Legitimate context/reference/custodian/gap can precede DB01/IPD/request approval;external inquiry needs independent exact own authority/cost.', 'Exact I289 note2505/eight839704-file scope retained,not contact-use authority or transport/resource capacity proof.', 'IPD04 not IPD01/IPD03/IPD09/DB01-DB12/EA/intake/RT01/full A01/RQ02;original reentry/RT02-RT05/criteria/exits/roles retained.', 'IPD11 own trace rule before decision separate from actual later authorized-delivery outcome,no first-grant/prelaunch future-event requirement;IPD12 gap scope retained.', 'No auto-dispatch from candidate/review/material/decision,no automatic retry/followup/forward/extra/fetch or atomicity/durability guarantee.', 'Future private material own custody/content-publication authority,no auto-commit/backend/storage/channel/Reader input or private-body/credential/transcript/log publication.', 'Both Readers/global costs/caps/guards/outputs/quotas/reserves/negative I122-CP07-E06-PJC115-R2-D5/deferred CE12 unchanged.', 'Documentary consistency/mutation PASS not independent competent authority review;publication exit1/same37 historical findings,no new patterns.']

CASES = [
('unit_source_reassigned',('unit_source','json_pointer'),'/resolution_units/0'),
('card_topic_changed',('evidence_cards',1,'topic'),'INVENTED'),('context_boundary_removed',('evidence_cards',0,'review_boundary'),'INVENTED'),
('canonical_human_material_removed',('evidence_cards',1,'required_information'),'INVENTED'),
('antecedents_removed',('evidence_cards',2,'required_information'),'INVENTED'),('retroactive_authority_allowed',('evidence_cards',2,'review_boundary'),'INVENTED'),
('exact_faculty_removed',('evidence_cards',3,'required_information'),'INVENTED'),('faculty_as_grant',('evidence_cards',3,'review_boundary'),'INVENTED'),
('competence_source_removed',('evidence_cards',4,'required_information'),'INVENTED'),('host_time_as_proof',('evidence_cards',5,'review_boundary'),'INVENTED'),
('custody_integrity_removed',('evidence_cards',6,'required_information'),'INVENTED'),('hash_as_authority',('evidence_cards',6,'review_boundary'),'INVENTED'),
('genuine_review_waived',('evidence_cards',7,'required_information'),'INVENTED'),('assistant_as_M08',('evidence_cards',7,'review_boundary'),'INVENTED'),
('material_supplied',('evidence_cards',0,'actual_supplier_claim'),{}),('card_provided',('evidence_cards',0,'provided'),True),
('endpoint_mapping_named',('documentary_templates','endpoint_mapping','exact_endpoint_claim'),'INVENTED'),
('source_body_invented',('documentary_templates','channel_custody_source','body_or_immutable_locator_availability'),'INVENTED'),
('raw_hash_invented',('documentary_templates','channel_custody_source','own_recomputed_raw_digest'),'INVENTED'),
('review_body_invented',('documentary_templates','own_review','review_body_locator_bytes_digest_provenance'),'INVENTED'),
('review_record_created',('actual_records','competent_reviews'),[{}]),('canonical_human_recipient_verified',('actual_state','finite_proposed_endpoint_inventory'),'INVENTED'),
('external_inventory_zero',('actual_state','actual_complete_external_source_inventory'),0),('I291_unit_performed',('actual_state','I291_unit_performed'),True),
('IPD04_satisfied',('actual_state','IPD04_satisfied'),True),('IPD09_granted',('actual_state','actual_IPD09_authority_grant'),True),
('step_completed',('future_documentary_steps',0,'performed'),True),('review_actor_substitution',('future_documentary_steps',3,'conditional_action'),'INVENTED'),
('review_scope_as_gate',('review_scope','coverage_cards_not_new_bindings_or_acceptance_gates'),False),
('external_contact_authorized',('review_scope','no_external_search_fetch_contact_private_access_or_operational_verification_authorized'),False),
('private_auto_publish',('review_scope','no_private_evidence_credentials_transcripts_logs_auto_commit_or_new_backend_Reader_input'),False),
('payload_changed',('exact_proposed_delivery_scope','totals','attachment_raw_bytes'),0),
('IPD11_outcome_created',('preserved_plan','conditional_outcome_split','actual_delivery_outcome'),{}),
('first_input_filled',('first_genuine_input','actual_input_received'),{}),('IPD01_dependency_verified',('issuer_dependency','verified'),True),
('IPD01_candidate_as_authority',('issuer_dependency','candidate_or_same_assistant_review_not_authority_evidence'),False),
('recipient_list_invented',('actual_state','actual_approved_unique_endpoint_list'),['INVENTED']),
('EA_role_gate_added',('review_scope','no_hidden_service_provisioning_credential_access_or_quota_change'),False),
('recipient_dependency_as_verified',('recipient_dependency','verified'),True),
('required_constraints_waived',('review_scope','unresolved_required_transport_constraints_defer_delivery'),False),
('endpoint_equality_invented',('documentary_templates','endpoint_mapping','exact_endpoint_equality_source_or_reason'),'INVENTED'),
('transport_fit_claimed',('actual_state','actual_transport_or_service_fit_verified'),True),
('D5_closed',('current_effect','D5_closed'),True),
('assistant_as_authority',('producer','competent_authority_review'),True)]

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
    assert len(pins)==1305;verify_blobs(pins)
    return dict(schema='d5.i300-source-reconstruction.v1',increment='I300',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,
        subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
        criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],
        current_effect={**d['current_effect'],'IPD04_channel_unique_endpoints_custodian_candidate_documentary_reviewed':True})

def build_review(rec):
    previous=runpy.run_path(str(ROOT/PRIOR_AUDIT))
    assert previous['build_candidate']()==rd(SUBJECT)
    check=previous['build_check']();assert check==rd(PRIOR_CHECK)
    return dict(schema='d5.i300-documentary-review.v1',increment='I300',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,
        subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_EMPTY_CHANNEL_UNIQUE_ENDPOINT_CUSTODIAN_CANDIDATE_NOT_SELECTION_USE_AUTHORITY_OR_TRANSPORT_FIT',findings=[],
        criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1305,preserved_published_files=990,evidence_cards=8,template_groups=3,actual_record_lists=5,future_steps=6,
            inherited_rejections=len(check['rejection_checks']),additional_rejections=len(CASES)),
        inherited_I299_rejections=check['rejection_checks'],additional_I300_rejections=own_rejections(rd(SUBJECT)),
        clarifications=[
            'Exact IPD04 unit/requirement and dependencies IPD01/IPD03 preserved. Eight cards and three templates describe finite proposed mapping/channel/custodian/use/constraint sources,without selecting or provisioning anything.',
            'Endpoint uniqueness requires genuine source-established identical endpoint mappings,not guessed normalization,string/address equivalence,DNS/network probe,person inference,redirect or route expansion. Original aliases/duplicates/ambiguities remain traceable.',
            'Custodian identity/function,availability or credential/account knowledge not own use faculty,legitimate contact,operational custody/ledger or durability. Complete own use-custody source/antecedents/scope review still missing.',
            'Raw note2505 plus eight839704-file documentary bytes842209 count repeated content but not transport encoding/envelope/attachment expansion,count-type-size/channel restrictions or fit. Required unresolved transport constraints defer delivery,no quota/payload split-extract-compress/service/probe workaround.',
            'IPD01/I293-I294 and IPD03/I297-I298 dependency records remain documentary only,genuine sources/reviews null/unverified. Legitimate lead/gap reporting and empty preparation need no prior grant;IPD09 keeps exact joint recipient/channel/payload approval.',
            'Three templates/five actual lists and actual mapping/channel/custody/use/currentness/review/inventory/approved list/fit/selection fields empty-null;zero counts measure work,not external absence. Six future steps unperformed,IPD04 unsatisfied and I291 unit not performed.',
            'Own competent review of exact finite mapping,unique endpoints,custody/use/contact faculty,required constraints/currentness and full sources still missing. Same assistant candidate/check/I300 PASS not genuine review,actor independence or R08 acceptance.',
            'Exact I289 payload/limits and original reentry/full A01/IPD11 conditional split/negative state preserved,no new automatic grant/dispatch/operational input/private publication. I300 separately checks sources/cards/template keys/dependency gaps/constraints/steps/scope;I299 focused check reproduced,not historical audit mains/chains.'],
        method=dict(separate_channel_unique_endpoint_custodian_use_faculty_required_transport_constraint_IPD01_IPD03_checks=True,I299_candidate_and_focused_check_reproduced=True,historical_audit_mains_or_chains_rerun=False),
        current_effect=rec['current_effect'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
        limitations=['No actual channel/endpoint/custodian selected or provisioned,genuine IPD01/IPD03/use faculty/required constraints/currentness/competent review or transport fit;IPD04/I291 unit pending,SD01 active.',
            'No product/component execution,external search/contact/private access,crypto/enrollment/provision/configuration/probes or quota/reserve/active binding/authority/destination change.',
            'All12 IPD/A01-A08/30 gates/E01-E05/PJC115-R2/D5 pending;publication exit1/same37 historical findings,zero new configured patterns,not exhaustive security PASS.'],
        work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I300-audit.py',expected_result=STATUS,
            over400_lines_declared=True,reason='One IPD04 channel/endpoint-uniqueness/custodian/required-constraint review with exact sources,template/dependency/state checks,pins,preservation and mutations;no PR requested.',
            runtime_harness='N/A: own documentary JSON/Git/hash/pointer/text checks and mutations plus limited stdlib publication hygiene,no runtime product/component boundary.'),
        publication=dict(commit_and_push_requested=True,publication_not_channel_selection_contact_use_authority_fit_grant_dispatch_or_acceptance=True))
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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published985'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)}
    assert len(preserved)==990
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published990']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),inherited_rejections=44,additional_rejections=len(CASES),input_pins=1305,preserved_published_files=990,
        publication=publication_check(),findings=[],request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
