#!/usr/bin/env python3
"""I299 own IPD04 documentary candidate only; no genuine authority/grant/contact."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '3f0697d1df3d1825944d48efcc40edce6dd381cd'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REVIEW = P+'D5-I298-I297-documentary-review.json'
REVIEW_DOC = 'docs/design/D5-I298-I297-IPD03-RECIPIENT-CONTACT-REVIEW.md'
PRIOR_SEAL = P+'D5-I298-integrity.json'
PRIOR_FILES = {REVIEW,REVIEW_DOC,PRIOR_SEAL,P+'D5-I298-I297-source-reconstruction.json',P+'D5-I298-audit.py'}
CANDIDATE = P+'D5-I299-IPD04-CHANNEL-UNIQUE-ENDPOINTS-CUSTODIAN-CANDIDATE.json'
CHECK = P+'D5-I299-preparation-check.json'
AUDIT = P+'D5-I299-audit.py'
SEAL = P+'D5-I299-integrity.json'
DOC = 'docs/design/D5-I299-IPD04-CHANNEL-UNIQUE-ENDPOINTS-CUSTODIAN.md'
FILES = {CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD04_CHANNEL_ENDPOINT_CUSTODIAN_CANDIDATE_PREPARED_GENUINE_MAPPING_USE_FACULTY_CONSTRAINTS_REVIEW_MISSING_NOT_GRANTED_NOT_ADMITTED'

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path,pointer=''):
    return dict(path=path,sha256=sha(path),json_pointer=pointer)

MATERIAL = [
('C01','existing_proposed_channel_and_documentary_scope',
 'Genuinely supplied existing channel identifier/type and policy/use references applicable to exact I289 documentary payload and intended recipient scope,with availability/access restrictions and unknowns;no channel selected here.',
 'No service/backend/path/provider chosen or provisioned,credential discovery,account enrollment,configuration or quota/reserve change. Channel label/account availability not permission or service guarantee.'),
('C02','finite_unique_endpoint_recipient_mapping',
 'Finite proposed exact endpoints per genuinely supported canonical recipient/aliases and channel,custodian and source provenance;all supplied duplicates/aliases,identity/equivalence evidence,ambiguities and completeness limits retained.',
 'Deduplicate only genuinely established identical endpoints,not string/normalization/address guesses or DNS/network probes. Endpoint not human identity/contact faculty;no person inferred or approved unique list from empty template. No route expansion/redirect/extra recipient assumed.'),
('C03','legitimate_custodian_and_own_use_faculty',
 'Genuine custodian identity/function,existing channel use/custody authority and complete applicable sources/antecedents/provenance,allowed/denied actions,logical scope,sharing/access limits and unknowns.',
 'Custodian/name/title/Git/credentials not canonical authority or permission;no custodian assigned or new authority/operational custody/ledger/durability created. Missing use faculty/custody leaves gap,no contact or credential access to fill it.'),
('C04','IPD01_IPD03_dependency_and_contact_scope_match',
 'Genuine IPD01 faculty source/chain/review and IPD03 canonical-recipient/function/contact legitimacy mapping with applicable limits,linked consistently to each proposed endpoint/channel/custodian and exact payload.',
 'I293/I294 and I297/I298 candidates/same-assistant reviews not genuine faculty/contact evidence. Material dependency is not a gate to supply legitimate context/reference/gap or prepare empty candidate. Final exact recipient/channel/payload approval remains IPD09,no prior-grant cycle.'),
('C05','required_transport_payload_and_service_constraints',
 'Available genuine existing channel policy/contract references for required limits:whole I289 note2505 bytes/eight files839704,actual transport encoding/envelope/attachment expansion,counts/types/sizes,recipient/endpoint restrictions,own use/cost/service assumptions and completeness/unknowns.',
 'Raw842209 documentary bytes and repeated contents not transport fit,Reader/global resource/service900 proof or free dedup. Any required unresolved channel/transport constraint defers delivery. Do not change quota,split/extract/compress payload,add service or probe performance to make it fit;changed scope needs fresh exact decision.'),
('C06','channel_contact_validity_currentness_and_revocation',
 'Source-supported applicable channel/custody/use/contact validity/currentness/revocation and scope consistent with IPD01/IPD03 and proposed delivery,with independent provenance and unknowns.',
 'Host date/hash/new assertion not validity or freshness proof;no invented deadline,polling,clock/platform/provider/network probes or assumed active endpoints. Unknown required validity/use scope or mismatch keeps IPD04 pending,not sent.'),
('C07','complete_sources_integrity_provenance_and_private_custody',
 'Available complete originals/immutable locators,raw byte/count/supplied digest claims,authors/providers/custody,own read/share provenance,all antecedents/references/assumptions/units/scope and external inventory limits.',
 'Raw supplied hash,recomputed integrity,canonical/encoding/signature claims separate;integrity not authenticity/identity/uniqueness/use faculty/currentness/acceptance. No codec/crypto/signing/keygen/operational verify or private evidence auto-publication/new backend/Reader input.'),
('C08','genuine_own_scope_channel_mapping_and_constraint_review',
 'Competent own-authority reviewer with complete sources and reasoned recipient-endpoint-channel-custodian/use/uniqueness/constraint/scope/currentness match,IPD01/IPD03 evidence,gaps/conflicts and provenance;not supplied here.',
 'Same-assistant candidate/PASS not genuine review or R08 acceptance. Applicable14 exclusions/current preparers retained without reverse W02/future roster/CE10 or blanket R01/R02. IPD09 owns exact approval,no automatic binding satisfaction/channel selection/grant/dispatch or transfer.')]

STEPS = [
('S01','If genuinely existing channel/endpoint/custodian/context references or precise gap are legitimately supplied,retain original claims/provenance/read-share limits without DB01/IPD approval prerequisite to report a lead;no search/discovery/credential access/contact/fetch/private lookup/probe.'),
('S02','Inventory only genuinely supplied finite proposed recipient-endpoint-channel-custodian mappings with all aliases/duplicates/ambiguities. Deduplicate only source-established identical endpoints,no normalization/string/person inference or approved endpoint list created.'),
('S03','Link actual genuine IPD01 faculty and IPD03 recipient/contact evidence or preserve their gaps. Map complete existing own use/custody policy clauses and required channel/transport constraints to exact I289 payload/scope;raw bytes not fit guarantee,no quota/configuration/probe.'),
('S04','Only genuinely competent own-authority actor can review finite exact mapping,canonical recipient,endpoint uniqueness,custody/use/contact faculty,required constraints,currentness/scope and reasons with complete sources. Applicable14 exclusions/preparers retained,no reverse W02/CE10/roster or blanket R01/R02;assistant not substitute.'),
('S05','Keep original claims/gaps/conflicts/changes and affected A01-A08 invalidations. No exact finite list,unknown contact/use authority or unresolved required transport constraint means defer delivery;no service/credential/configuration/quota/probe to fill it or automatic transfer/active rebind.'),
('S06','Only genuine sufficient finite proposed mapping/use authority or exact missing-channel/limit gap enters I291 material preparation;not provisioned channel or approved endpoint list. IPD09 jointly approves exact recipient/channel/payload without prior grant,no automatic dispatch/intake/verification/A01 acceptance.')]

def build_candidate():
    plan,request,resolution,review=rd(PLAN),rd(AUTH_REQUEST),rd(RESOLUTION_PLAN),rd(REVIEW)
    unit=resolution['resolution_units'][3]
    return dict(schema='d5.i299-ipd04-channel-endpoint-custodian-candidate.v1',increment='I299',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,
        candidate_id='IPD04-CHANNEL-UNIQUE-ENDPOINTS-CUSTODIAN-CANDIDATE-01',status=STATUS,
        unit_source=pin(RESOLUTION_PLAN,'/resolution_units/3'),exact_unit=copy.deepcopy(unit),
        requirement_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/3'),exact_requirement=copy.deepcopy(request['authorization_binding_requirements'][3]),latest_review=pin(REVIEW),
        input_pins={**rd(P+'D5-I298-I297-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},
        first_genuine_input=copy.deepcopy(resolution['first_genuine_input']),
        recipient_dependency=dict(source=pin(RESOLUTION_PLAN,'/resolution_units/2'),exact_requirement=copy.deepcopy(resolution['resolution_units'][2]),
            candidate_source=pin(P+'D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY-CANDIDATE.json'),documentary_review_source=pin(REVIEW),
            actual_genuine_IPD03_human_contact_source_or_review=None,verified=False,candidate_or_same_assistant_review_not_contact_evidence=True),
        issuer_dependency=dict(source=pin(RESOLUTION_PLAN,'/resolution_units/0'),exact_requirement=copy.deepcopy(resolution['resolution_units'][0]),
            candidate_source=pin(P+'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json'),documentary_review_source=pin(P+'D5-I294-I293-documentary-review.json'),
            actual_genuine_IPD01_faculty_source_or_review=None,verified=False,
            candidate_or_same_assistant_review_not_authority_evidence=True,
            no_dependency_approval_needed_to_supply_legitimate_lead_or_prepare_documentary_candidate=True),
        evidence_cards=[dict(id=key,topic=topic,required_information=material,review_boundary=boundary,
            actual_material_or_reference=None,actual_supplier_claim=None,actual_verified_fact_or_competent_review=None,provided=False,verified=False)
            for key,topic,material,boundary in MATERIAL],
        documentary_templates=dict(
            endpoint_mapping=dict(exact_endpoint_claim=None,exact_recipient_human_aliases_claim=None,linked_channel_claim=None,linked_custodian_claim=None,
                supplied_aliases_and_duplicate_claims=None,exact_endpoint_equality_source_or_reason=None,linked_IPD01_IPD03_source_claims=[],known_required_transport_constraints_claim=None,complete_aliases_and_ambiguities=None,organization_role_claim=None,
                source_clause_links=[],actual_canonical_identity_or_faculty_verified=False),
            channel_custody_source=dict(documentary_reference_id=None,preexisting_record_title_type_and_origin_claim=None,body_or_immutable_locator_availability=None,
                raw_bytes_or_count_claim=None,supplied_raw_digest_claim=None,own_recomputed_raw_digest=None,canonical_encoding_or_signature_claim=None,
                author_provider_custody_provenance=None,own_share_or_access_basis=None,antecedent_and_assumption_inventory=None,
                exact_faculty_competence_scope_clause_links=[],validity_currentness_revocation_claim=None,actual_authenticity_or_authority_verified=False),
            own_review=dict(reviewer_canonical_identity_and_own_authority=None,competence_eligibility_and_scope=None,
                reviewed_complete_sources_and_clauses=[],reasoned_source_faculty_identity_currentness_conclusion=None,
                gaps_contradictions_dependencies_and_changes=None,review_body_locator_bytes_digest_provenance=None,actual_competent_review_created=False)),
        actual_records=dict(endpoint_mappings=[],channel_custody_sources=[],competent_reviews=[],gaps_or_changes=[],decisions=[]),
        actual_state=dict(context=None,finite_proposed_endpoint_inventory=None,channel_custody_or_use_sources=None,
            independent_source_provenance_or_custodian=None,verified_recipient_endpoint_channel_custodian_mapping=None,verified_validity_or_revocation=None,
            actual_complete_external_source_inventory=None,actual_approved_unique_endpoint_list=None,actual_transport_or_service_fit_verified=None,selected_channel_endpoint_or_custodian=None,actual_materials_received=0,actual_sources_verified=0,actual_competent_review=None,
            IPD04_satisfied=False,IPD04_completed=False,I291_unit_performed=False,other_IPD_bindings_satisfied=0,
            actual_IPD09_authority_grant=False,request_sent=False,handoff_sent=False,SD01_active=True),
        future_documentary_steps=[dict(id=key,conditional_action=action,performed=False,actual_result=None) for key,action in STEPS],
        review_scope=dict(coverage_cards_not_new_bindings_or_acceptance_gates=True,
            no_endpoint_dedup_normalization_or_identity_inference_without_genuine_source=True,
            raw_documentary_bytes_not_transport_fit=True,unresolved_required_transport_constraints_defer_delivery=True,
            no_hidden_service_provisioning_credential_access_or_quota_change=True,
            unverified_endpoint_claim_not_approved_mapping_or_use_authority=True,genuine_available_complete_sources_and_own_competent_review_required=True,
            genuine_IPD01_IPD03_and_channel_use_scope_match_required_before_final_IPD09_decision=True,
            candidate_does_not_create_person_source_authority_appointment_review_or_grant=True,
            evidence_sufficiency_for_IPD04_not_IPD09_authorization_or_EA_A01_acceptance=True,
            actual_IPD11_outcome_not_predecision_requirement=True,
            no_external_search_fetch_contact_private_access_or_operational_verification_authorized=True,
            raw_integrity_canonical_signature_claims_authenticity_faculty_review_separate=True,
            no_private_evidence_credentials_transcripts_logs_auto_commit_or_new_backend_Reader_input=True),
        exact_proposed_delivery_scope=dict(source=pin(AUTH_REQUEST),message=copy.deepcopy(request['exact_proposed_message']),files=copy.deepcopy(request['exact_proposed_attachments']),
            totals=copy.deepcopy(request['payload_totals']),known_payload_not_authority_or_transport_capacity_proof=True),
        preserved_plan=dict(completion_boundary=copy.deepcopy(resolution['completion_boundary']),conditional_outcome_split=copy.deepcopy(resolution['conditional_outcome_split']),
            order_semantics=copy.deepcopy(resolution['order_semantics']),preserved_request=copy.deepcopy(resolution['preserved_request'])),
        access_controls=copy.deepcopy(resolution['access_controls']),preserved_request_delivery=copy.deepcopy(resolution['preserved_request_delivery']),
        preserved_request_stop_rules=copy.deepcopy(resolution['preserved_request_stop_rules']),preserved_critical_boundaries=copy.deepcopy(resolution['preserved_critical_boundaries']),
        inherited_boundaries=copy.deepcopy(resolution['inherited_boundaries']),
        current_effect={**review['current_effect'],'IPD04_channel_unique_endpoints_custodian_candidate_documentary_prepared':True},
        producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),
        publication=dict(commit_and_push_requested=True,publication_not_genuine_material_acquisition_identity_faculty_review_grant_dispatch_or_acceptance=True))

def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary preparation contract'
    assert len(d['evidence_cards'])==8 and len(d['future_documentary_steps'])==6 and len(d['input_pins'])==1300
    assert d['exact_unit']['id']=='IPD04' and d['exact_unit']['material_preparation_dependencies']==['IPD01','IPD03']
    assert all(x['actual_material_or_reference'] is None and x['verified'] is False for x in d['evidence_cards'])
    assert all(v==[] for v in d['actual_records'].values()) and len(d['preserved_critical_boundaries'])==18
    assert d['actual_state']['actual_complete_external_source_inventory'] is None
    assert d['issuer_dependency']['verified'] is False and d['issuer_dependency']['actual_genuine_IPD01_faculty_source_or_review'] is None
    assert d['recipient_dependency']['verified'] is False and d['recipient_dependency']['actual_genuine_IPD03_human_contact_source_or_review'] is None

CASES = [
('unit_reassigned',('unit_source','json_pointer'),'/resolution_units/0'),('source_requirement_satisfied',('exact_requirement','satisfied'),True),
('context_received',('actual_state','context'),'UNVERIFIED_LABEL'),('endpoint_inventory_invented',('actual_state','finite_proposed_endpoint_inventory'),'UNVERIFIED_LABEL'),
('chain_invented',('actual_state','channel_custody_or_use_sources'),{}),('faculty_verified',('actual_state','verified_recipient_endpoint_channel_custodian_mapping'),{}),
('currentness_invented',('actual_state','verified_validity_or_revocation'),{}),('external_inventory_as_zero',('actual_state','actual_complete_external_source_inventory'),0),
('review_created',('actual_state','actual_competent_review'),{}),('IPD04_completed',('actual_state','IPD04_completed'),True),
('IPD04_satisfied',('actual_state','IPD04_satisfied'),True),('joint_grant_created',('actual_state','actual_IPD09_authority_grant'),True),
('card_removed',('evidence_cards',),[]),('source_card_provided',('evidence_cards',2,'provided'),True),('source_card_claim_invented',('evidence_cards',2,'actual_supplier_claim'),{}),
('card_verified',('evidence_cards',7,'actual_verified_fact_or_competent_review'),{}),('alias_claim_invented',('documentary_templates','endpoint_mapping','complete_aliases_and_ambiguities'),'UNVERIFIED_LABEL'),
('raw_digest_invented',('documentary_templates','channel_custody_source','supplied_raw_digest_claim'),'UNVERIFIED_LABEL'),
('source_verified',('documentary_templates','channel_custody_source','actual_authenticity_or_authority_verified'),True),
('review_actor_invented',('documentary_templates','own_review','reviewer_canonical_identity_and_own_authority'),'UNVERIFIED_LABEL'),
('real_source_instantiated',('actual_records','channel_custody_sources'),[{}]),('real_review_instantiated',('actual_records','competent_reviews'),[{}]),
('step_performed',('future_documentary_steps',0,'performed'),True),('step_result_invented',('future_documentary_steps',5,'actual_result'),{}),
('new_gate_created',('review_scope','coverage_cards_not_new_bindings_or_acceptance_gates'),False),
('lead_as_authority',('review_scope','unverified_endpoint_claim_not_approved_mapping_or_use_authority'),False),
('review_requirement_waived',('review_scope','genuine_available_complete_sources_and_own_competent_review_required'),False),
('IPD04_as_grant',('review_scope','evidence_sufficiency_for_IPD04_not_IPD09_authorization_or_EA_A01_acceptance'),False),
('future_outcome_as_precondition',('review_scope','actual_IPD11_outcome_not_predecision_requirement'),False),
('external_inquiry_authorized',('review_scope','no_external_search_fetch_contact_private_access_or_operational_verification_authorized'),False),
('auto_private_publish',('review_scope','no_private_evidence_credentials_transcripts_logs_auto_commit_or_new_backend_Reader_input'),False),
('payload_changed',('exact_proposed_delivery_scope','totals','attachment_raw_bytes'),0),
('first_input_filled',('first_genuine_input','actual_input_received'),{}),
('outcome_invented',('preserved_plan','conditional_outcome_split','actual_delivery_outcome'),{}),
('IPD01_dependency_as_verified',('issuer_dependency','verified'),True),
('genuine_dependency_source_invented',('issuer_dependency','actual_genuine_IPD01_faculty_source_or_review'),{}),
('approved_recipient_list_invented',('actual_state','actual_approved_unique_endpoint_list'),['UNVERIFIED_LABEL']),
('service_provisioning_allowed',('review_scope','no_hidden_service_provisioning_credential_access_or_quota_change'),False),
('IPD03_dependency_verified',('recipient_dependency','verified'),True),
('transport_fit_invented',('actual_state','actual_transport_or_service_fit_verified'),True),
('endpoint_dedup_without_source',('review_scope','no_endpoint_dedup_normalization_or_identity_inference_without_genuine_source'),False),
('hidden_service_selected',('actual_state','selected_channel_endpoint_or_custodian'),'UNVERIFIED_LABEL'),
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
    return dict(schema='d5.i299-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),
        checks=['Exact I291 IPD04 unit/I289 channel requirement and latest I298 review retained;no change to existing requirements or states.',
            'Eight documentary evidence cards cover channel,unique endpoint-recipient mappings,custodian,use authority,IPD01/IPD03 dependencies,required transport constraints,validity,source custody and review;all actual claims/material/verification empty.',
            'Three non-instantiated templates/five actual empty-record lists/unknown external inventory and six unperformed steps,no genuine identity/source/review/grant created.',
            'Legitimate existing lead/gap before DB01/IPD/request approval allowed;external inquiry needs independent exact own authority/cost and is not authorized here.',
            'IPD04 evidence sufficiency not IPD09 grant/EA authority/full A01 acceptance;IPD11 own trace rule separate from deferred actual outcome.',
            'Exact I289 message2505/eight files839704 bytes retained as documentary scope only,no transport/capacity proof or quota change.',
            '1300 base-pinned inputs and985 published files preserved,no historical audit mains/chains rerun.'],
        counts=dict(evidence_cards=8,documentary_template_groups=3,actual_record_lists=5,future_documentary_steps=6,input_pins=1300,preserved_published_files=985),
        rejection_checks=results,current_effect=d['current_effect'],
        limitations=['Exact-template/mutation checks establish documentary preparation consistency,not independent semantic or competent authority review.',
            'Genuine channel/finite unique endpoint-recipient-custodian mapping,use faculty,IPD01/IPD03 evidence,required transport constraints/currentness/own review remain missing;candidate does not perform I291 unit or satisfy IPD04.',
            'Global publication scanner exit1/same37 historical findings;zero new configured patterns,not global/exhaustive security PASS.'],
        runtime_harness='N/A: own documentary JSON/Git/hash checks and mutations;no runtime product/component boundary.',
        rollback_files=sorted(FILES),over400_lines_declared=True,
        overage_reason='One IPD04 channel/unique-endpoint/custodian candidate with exact source unit,coverage cards,empty templates,scope preservation,pins and checks;no PR requested.')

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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published980'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==985
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published985']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,evidence_cards=8,template_groups=3,future_steps=6,rejections=len(CASES),input_pins=1300,preserved_published_files=985,
        publication=publication_check(),request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
