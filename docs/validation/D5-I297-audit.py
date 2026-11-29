#!/usr/bin/env python3
"""I297 own IPD03 documentary candidate only; no genuine authority/grant/contact."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'cb6f949bb5d852afe9531621ce4e9ffc9cef4735'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REVIEW = P+'D5-I296-I295-documentary-review.json'
REVIEW_DOC = 'docs/design/D5-I296-I295-IPD02-OPERATOR-ELIGIBILITY-REVIEW.md'
PRIOR_SEAL = P+'D5-I296-integrity.json'
PRIOR_FILES = {REVIEW,REVIEW_DOC,PRIOR_SEAL,P+'D5-I296-I295-source-reconstruction.json',P+'D5-I296-audit.py'}
CANDIDATE = P+'D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY-CANDIDATE.json'
CHECK = P+'D5-I297-preparation-check.json'
AUDIT = P+'D5-I297-audit.py'
SEAL = P+'D5-I297-integrity.json'
DOC = 'docs/design/D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY.md'
FILES = {CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD03_RECIPIENT_CANDIDATE_PREPARED_GENUINE_HUMAN_CONTACT_FACULTY_REVIEW_MISSING_NOT_GRANTED_NOT_ADMITTED'

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path,pointer=''):
    return dict(path=path,sha256=sha(path),json_pointer=pointer)

MATERIAL = [
('R01','canonical_human_recipients_and_complete_aliases',
 'Genuinely supplied finite candidate human-recipient/complete-aliases mappings with canonical identity claims,ambiguities,service-account distinctions and source links;no recipient identified here.',
 'Account/Git/string/key/title or endpoint alone not canonical human identity or contact legitimacy. Do not infer person or merge aliases from equal strings/accounts,nominate/enroll or assign EA01/R06/R08.'),
('R02','legitimate_context_knowledge_or_record_custody_function',
 'Existing source-supported legitimate project/organization-context knowledge or custody of existing relevant records for each candidate,with logical scope,origin and uncertainties.',
 'A context/custody function is not EA01/R06/R08 appointment or evidence acceptance. Legitimately supplied context/reference/gap may precede DB01/IPD01/request approval;do not require final authority roles to report a lead.'),
('R03','own_contact_legitimacy_and_IPD01_faculty',
 'Genuine own contact-authority source/chain and provenance for the contemplated exact IP01 communication to each candidate,with IPD01 faculty limits and supporting clauses,or explicit contact/faculty gap.',
 'I293 candidate/I294 documentary review are not genuine IPD01 faculty. Recipient identity or record availability does not authorize contact or private access. No external lookup/contact/fetch to fill missing identities or legitimacy.'),
('R04','exact_recipient_scope_channel_payload_boundary',
 'Finite proposed candidate-human/function/legitimate-contact scope mapping to exact I289 note2505 bytes/eight files839704,allowed/denied communication actions and known restrictions;no approved recipient list or endpoint supplied.',
 'IPD04 owns finite channel/endpoints/custodian evidence;IPD09 approves exact recipients jointly with channel/payload. No prior IPD09 grant needed to prepare candidate mapping,no recipient approval or dispatch from this file.'),
('R05','finite_inventory_ambiguities_and_mapping_trace',
 'Finite inventory of genuinely supplied candidate/source links,complete aliases and unresolved identity/function/contact ambiguities,conflicting claims,missing references and completeness limits;actual external inventory unknown.',
 'Empty received-candidate list is not external absence or complete approved roster. No predictive names/digests/unique-human counts,dedup by string or blanket distinct-person rule;keep original claims and gaps without automatic supersession.'),
('R06','contact_scope_validity_currentness_and_revocation',
 'Source-supported applicable identity/function/contact-authority validity/currentness/revocation and scope restrictions consistent with IPD01 and contemplated communication,with independent provenance and unknowns.',
 'Host time/hash/new assertion not currentness proof;no invented deadline,polling/probe or automatic freshness. Unknown required validity/contact scope or mismatch keeps IPD03 pending,not sent.'),
('R07','available_sources_integrity_provenance_and_custody',
 'Available complete originals/immutable locators,raw byte/count/supplied digest claims,authors/providers/custody,own share/read provenance,all antecedents/references/assumptions/units/scope and inventory limits.',
 'Raw supplied hash,recomputed integrity and canonical/encoding/signature claims separate;integrity not authenticity/canonical human/contact faculty/currentness/acceptance. No crypto/codec/signing/keygen/operational verification,private evidence auto-publication or backend/runtime input here.'),
('R08','genuine_own_scope_human_contact_mapping_review',
 'Genuine competent own-authority review of finite candidate-human/aliases/function/contact-source mappings with complete applicable bodies,IPD01 faculty match,scope/currentness and reasons/gaps/conflicts/provenance;not supplied here.',
 'Same-assistant candidate/PASS not genuine identity/contact review or R08 acceptance. Applicable14 exclusions/current preparers preserved without W02 accepted/future roster/CE10 or blanket R01/R02 condition. Final exact approval belongs to IPD09;no automatic satisfaction/grant/contact or transfer.')]

STEPS = [
('S01','If existing context/custodian/reference/candidate claim or precise gap is legitimately supplied,retain original provenance/share/read limits and unverified claims without DB01/IPD01/request already approved prerequisite;no external search/lookup/contact/fetch/private access.'),
('S02','Inventory only genuinely supplied finite candidate-human/aliases/function/source claims;distinguish canonical identity from accounts and do not collapse aliases/people by string. Preserve unknown inventory and all gaps;do not nominate EA01/R06/R08.'),
('S03','Map genuine existing context/custody evidence and own contact-faculty clauses to contemplated exact IP01 recipients/scope;retain missing genuine IPD01 source/review. I293/I294 not authority proof,availability/identity not contact permission.'),
('S04','Only competent own-authority actor can reasonedly review canonical human/aliases,function,contact legitimacy,scope/currentness/provenance against full sources and IPD01;preserve applicable14 exclusions/current preparers without backward W02/CE10 or blanket R01/R02. Assistant/PASS not substitute.'),
('S05','Preserve original claims/ambiguities/conflicts/gaps/changes and affected A01-A08 invalidations. Ambiguous alias,service account or unknown legitimate contact scope keeps binding pending,no lookup/contact to fill it or automatic merge/transfer/active rebind.'),
('S06','Only genuinely sufficient finite candidate recipient/function/legitimate-contact mappings or explicit gap enter I291 material preparation;not approved recipients yet. IPD04 channel/endpoints and IPD09 joint exact recipient/channel/payload approval stay separate,no automatic contact/dispatch/EA appointment/A01 acceptance.')]

def build_candidate():
    plan,request,resolution,review=rd(PLAN),rd(AUTH_REQUEST),rd(RESOLUTION_PLAN),rd(REVIEW)
    unit=resolution['resolution_units'][2]
    return dict(schema='d5.i297-ipd03-recipient-contact-candidate.v1',increment='I297',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,
        candidate_id='IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY-CANDIDATE-01',status=STATUS,
        unit_source=pin(RESOLUTION_PLAN,'/resolution_units/2'),exact_unit=copy.deepcopy(unit),
        requirement_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/2'),exact_requirement=copy.deepcopy(request['authorization_binding_requirements'][2]),latest_review=pin(REVIEW),
        input_pins={**rd(P+'D5-I296-I295-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},
        first_genuine_input=copy.deepcopy(resolution['first_genuine_input']),
        issuer_dependency=dict(source=pin(RESOLUTION_PLAN,'/resolution_units/0'),exact_requirement=copy.deepcopy(resolution['resolution_units'][0]),
            candidate_source=pin(P+'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json'),documentary_review_source=pin(P+'D5-I294-I293-documentary-review.json'),
            actual_genuine_IPD01_faculty_source_or_review=None,verified=False,
            candidate_or_same_assistant_review_not_authority_evidence=True,
            no_dependency_approval_needed_to_supply_legitimate_lead_or_prepare_documentary_candidate=True),
        evidence_cards=[dict(id=key,topic=topic,required_information=material,review_boundary=boundary,
            actual_material_or_reference=None,actual_supplier_claim=None,actual_verified_fact_or_competent_review=None,provided=False,verified=False)
            for key,topic,material,boundary in MATERIAL],
        documentary_templates=dict(
            recipient_claim=dict(canonical_recipient_claim=None,complete_aliases_and_ambiguities=None,organization_role_claim=None,
                source_clause_links=[],actual_canonical_identity_or_faculty_verified=False),
            contact_authority_source=dict(documentary_reference_id=None,preexisting_record_title_type_and_origin_claim=None,body_or_immutable_locator_availability=None,
                raw_bytes_or_count_claim=None,supplied_raw_digest_claim=None,own_recomputed_raw_digest=None,canonical_encoding_or_signature_claim=None,
                author_provider_custody_provenance=None,own_share_or_access_basis=None,antecedent_and_assumption_inventory=None,
                exact_faculty_competence_scope_clause_links=[],validity_currentness_revocation_claim=None,actual_authenticity_or_authority_verified=False),
            own_review=dict(reviewer_canonical_identity_and_own_authority=None,competence_eligibility_and_scope=None,
                reviewed_complete_sources_and_clauses=[],reasoned_source_faculty_identity_currentness_conclusion=None,
                gaps_contradictions_dependencies_and_changes=None,review_body_locator_bytes_digest_provenance=None,actual_competent_review_created=False)),
        actual_records=dict(recipient_claims=[],contact_authority_sources=[],competent_reviews=[],gaps_or_changes=[],decisions=[]),
        actual_state=dict(context=None,canonical_human_recipients_or_aliases=None,contact_authority_bodies_or_context_sources=None,
            independent_source_provenance_or_custodian=None,verified_recipient_identity_or_contact_faculty=None,verified_validity_or_revocation=None,
            actual_complete_external_source_inventory=None,actual_approved_recipients_or_endpoints=None,actual_materials_received=0,actual_sources_verified=0,actual_competent_review=None,
            IPD03_satisfied=False,IPD03_completed=False,I291_unit_performed=False,other_IPD_bindings_satisfied=0,
            actual_IPD09_authority_grant=False,request_sent=False,handoff_sent=False,SD01_active=True),
        future_documentary_steps=[dict(id=key,conditional_action=action,performed=False,actual_result=None) for key,action in STEPS],
        review_scope=dict(coverage_cards_not_new_bindings_or_acceptance_gates=True,
            no_EA01_R06_R08_nomination_or_role_prerequisite_to_supply_legitimate_context=True,
            unverified_lead_not_canonical_human_recipient_or_authority=True,genuine_available_complete_sources_and_own_competent_review_required=True,
            genuine_IPD01_faculty_and_recipient_contact_scope_match_required_before_final_IPD09_decision=True,
            candidate_does_not_create_person_source_authority_appointment_review_or_grant=True,
            evidence_sufficiency_for_IPD03_not_IPD09_authorization_or_EA_A01_acceptance=True,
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
        current_effect={**review['current_effect'],'IPD03_canonical_recipients_contact_legitimacy_candidate_documentary_prepared':True},
        producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),
        publication=dict(commit_and_push_requested=True,publication_not_genuine_material_acquisition_identity_faculty_review_grant_dispatch_or_acceptance=True))

def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary preparation contract'
    assert len(d['evidence_cards'])==8 and len(d['future_documentary_steps'])==6 and len(d['input_pins'])==1290
    assert d['exact_unit']['id']=='IPD03' and d['exact_unit']['material_preparation_dependencies']==['IPD01']
    assert all(x['actual_material_or_reference'] is None and x['verified'] is False for x in d['evidence_cards'])
    assert all(v==[] for v in d['actual_records'].values()) and len(d['preserved_critical_boundaries'])==18
    assert d['actual_state']['actual_complete_external_source_inventory'] is None
    assert d['issuer_dependency']['verified'] is False and d['issuer_dependency']['actual_genuine_IPD01_faculty_source_or_review'] is None

CASES = [
('unit_reassigned',('unit_source','json_pointer'),'/resolution_units/0'),('source_requirement_satisfied',('exact_requirement','satisfied'),True),
('context_received',('actual_state','context'),'UNVERIFIED_LABEL'),('recipient_named',('actual_state','canonical_human_recipients_or_aliases'),'UNVERIFIED_LABEL'),
('chain_invented',('actual_state','contact_authority_bodies_or_context_sources'),{}),('faculty_verified',('actual_state','verified_recipient_identity_or_contact_faculty'),{}),
('currentness_invented',('actual_state','verified_validity_or_revocation'),{}),('external_inventory_as_zero',('actual_state','actual_complete_external_source_inventory'),0),
('review_created',('actual_state','actual_competent_review'),{}),('IPD03_completed',('actual_state','IPD03_completed'),True),
('IPD03_satisfied',('actual_state','IPD03_satisfied'),True),('joint_grant_created',('actual_state','actual_IPD09_authority_grant'),True),
('card_removed',('evidence_cards',),[]),('source_card_provided',('evidence_cards',2,'provided'),True),('source_card_claim_invented',('evidence_cards',2,'actual_supplier_claim'),{}),
('card_verified',('evidence_cards',7,'actual_verified_fact_or_competent_review'),{}),('alias_claim_invented',('documentary_templates','recipient_claim','complete_aliases_and_ambiguities'),'UNVERIFIED_LABEL'),
('raw_digest_invented',('documentary_templates','contact_authority_source','supplied_raw_digest_claim'),'UNVERIFIED_LABEL'),
('source_verified',('documentary_templates','contact_authority_source','actual_authenticity_or_authority_verified'),True),
('review_actor_invented',('documentary_templates','own_review','reviewer_canonical_identity_and_own_authority'),'UNVERIFIED_LABEL'),
('real_source_instantiated',('actual_records','contact_authority_sources'),[{}]),('real_review_instantiated',('actual_records','competent_reviews'),[{}]),
('step_performed',('future_documentary_steps',0,'performed'),True),('step_result_invented',('future_documentary_steps',5,'actual_result'),{}),
('new_gate_created',('review_scope','coverage_cards_not_new_bindings_or_acceptance_gates'),False),
('lead_as_authority',('review_scope','unverified_lead_not_canonical_human_recipient_or_authority'),False),
('review_requirement_waived',('review_scope','genuine_available_complete_sources_and_own_competent_review_required'),False),
('IPD03_as_grant',('review_scope','evidence_sufficiency_for_IPD03_not_IPD09_authorization_or_EA_A01_acceptance'),False),
('future_outcome_as_precondition',('review_scope','actual_IPD11_outcome_not_predecision_requirement'),False),
('external_inquiry_authorized',('review_scope','no_external_search_fetch_contact_private_access_or_operational_verification_authorized'),False),
('auto_private_publish',('review_scope','no_private_evidence_credentials_transcripts_logs_auto_commit_or_new_backend_Reader_input'),False),
('payload_changed',('exact_proposed_delivery_scope','totals','attachment_raw_bytes'),0),
('first_input_filled',('first_genuine_input','actual_input_received'),{}),
('outcome_invented',('preserved_plan','conditional_outcome_split','actual_delivery_outcome'),{}),
('IPD01_dependency_as_verified',('issuer_dependency','verified'),True),
('genuine_dependency_source_invented',('issuer_dependency','actual_genuine_IPD01_faculty_source_or_review'),{}),
('approved_recipient_list_invented',('actual_state','actual_approved_recipients_or_endpoints'),['UNVERIFIED_LABEL']),
('EA_role_prerequisite_added',('review_scope','no_EA01_R06_R08_nomination_or_role_prerequisite_to_supply_legitimate_context'),False),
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
    return dict(schema='d5.i297-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),
        checks=['Exact I291 IPD03 unit/I289 recipients requirement and latest I296 review retained;no change to existing requirements or states.',
            'Eight documentary evidence cards cover canonical human recipients,context-custody function,contact legitimacy,IPD01 faculty,finite mappings,validity,provenance and genuine review;all actual claims/material/verification empty.',
            'Three non-instantiated templates/five actual empty-record lists/unknown external inventory and six unperformed steps,no genuine identity/source/review/grant created.',
            'Legitimate existing lead/gap before DB01/IPD/request approval allowed;external inquiry needs independent exact own authority/cost and is not authorized here.',
            'IPD03 evidence sufficiency not IPD09 grant/EA authority/full A01 acceptance;IPD11 own trace rule separate from deferred actual outcome.',
            'Exact I289 message2505/eight files839704 bytes retained as documentary scope only,no transport/capacity proof or quota change.',
            '1290 base-pinned inputs and975 published files preserved,no historical audit mains/chains rerun.'],
        counts=dict(evidence_cards=8,documentary_template_groups=3,actual_record_lists=5,future_documentary_steps=6,input_pins=1290,preserved_published_files=975),
        rejection_checks=results,current_effect=d['current_effect'],
        limitations=['Exact-template/mutation checks establish documentary preparation consistency,not independent semantic or competent authority review.',
            'Genuine canonical human recipients/context-custody function/contact legitimacy and matching IPD01 faculty/currentness/provenance/own review remain missing;candidate does not perform I291 unit or satisfy IPD03.',
            'Global publication scanner exit1/same37 historical findings;zero new configured patterns,not global/exhaustive security PASS.'],
        runtime_harness='N/A: own documentary JSON/Git/hash checks and mutations;no runtime product/component boundary.',
        rollback_files=sorted(FILES),over400_lines_declared=True,
        overage_reason='One IPD03 canonical human recipient/contact-legitimacy candidate with exact source unit,coverage cards,empty templates,scope preservation,pins and checks;no PR requested.')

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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published970'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==975
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published975']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,evidence_cards=8,template_groups=3,future_steps=6,rejections=len(CASES),input_pins=1290,preserved_published_files=975,
        publication=publication_check(),request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
