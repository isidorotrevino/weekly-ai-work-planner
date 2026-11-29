#!/usr/bin/env python3
"""I295 own IPD02 documentary candidate only; no genuine authority/grant/contact."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '252e5d148a70a483b29d9e3387abaafbe085d4d7'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REVIEW = P+'D5-I294-I293-documentary-review.json'
REVIEW_DOC = 'docs/design/D5-I294-I293-IPD01-ISSUER-AUTHORITY-REVIEW.md'
PRIOR_SEAL = P+'D5-I294-integrity.json'
PRIOR_FILES = {REVIEW,REVIEW_DOC,PRIOR_SEAL,P+'D5-I294-I293-source-reconstruction.json',P+'D5-I294-audit.py'}
CANDIDATE = P+'D5-I295-IPD02-ACCOUNTABLE-ELIGIBLE-OPERATOR-CANDIDATE.json'
CHECK = P+'D5-I295-preparation-check.json'
AUDIT = P+'D5-I295-audit.py'
SEAL = P+'D5-I295-integrity.json'
DOC = 'docs/design/D5-I295-IPD02-ACCOUNTABLE-ELIGIBLE-OPERATOR.md'
FILES = {CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD02_OPERATOR_CANDIDATE_PREPARED_GENUINE_IDENTITY_ELIGIBILITY_FACULTY_REVIEW_MISSING_NOT_GRANTED_NOT_ADMITTED'

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path,pointer=''):
    return dict(path=path,sha256=sha(path),json_pointer=pointer)

MATERIAL = [
('O01','canonical_operator_identity_and_aliases',
 'Genuinely supported canonical operator/aliases,identity type/accountability mapping,organization/role claims,source links and ambiguity/missing-identity distinctions;no actor assigned here.',
 'Account/Git/string/key/title alone is not canonical identity,competence or faculty. Do not enroll,appoint or assume operator necessarily distinct from issuer/recipient or impose blanket R01/R02 separation.'),
('O02','issuer_faculty_dependency_and_scope_match',
 'Complete genuine own-faculty IPD01 source/chain,review and limits establishing issuer authority to authorize this exact IP01 contact and contemplated documentary operator scope;or dependency gap.',
 'I293 IPD01 candidate and I294 same-assistant documentary review are not genuine faculty evidence. Material-preparation dependency IPD01 is not a gate to report legitimate context/lead/gap or prepare empty templates;no circular prior IPD09 grant.'),
('O03','existing_operator_appointment_or_delegation',
 'Genuinely existing operator appointment/delegation/mandate bodies,all applicable antecedents,appointing faculty,accountable duties and limits,linked to canonical operator and genuine IPD01 own authority,with source/provenance/custody.',
 'Appointment evidence is not created by assistant/candidate/name or Git permission;no operational actor registry,enrollment,new appointment or retroactive declaration. Missing authority/delegation/chain remains gap.'),
('O04','eligibility_competence_and_applicable_exclusions',
 'Genuine evidence of operator eligibility/competence/appointment for documentary communication,applicable restrictions/conflicts and scope-specific preparers/exclusions with source and reasons.',
 'Retain14 exclusions/current preparers where applicable,not a new categorical prohibition. No competence/independence from keys/strings/PASS,backward W02 acceptance/future full roster/CE10 or blanket R01/R02 requirement;not R06/R08 appointment.'),
('O05','documentary_only_exact_action_and_denials',
 'Source-linked permitted operator actions and explicit denied actions for exact I289 note2505 bytes/eight files839704 and contemplated finite recipient/channel/endpoints,one proposed attempt per approved unique endpoint;no actual approved list available.',
 'No grant or dispatch from operator evidence. No automatic retry/followup/forward/extra recipient/channel/payload/fetch;uncertain/partial/failed/expired outcome needs new exact own decision. No EA/scope adoption/intake/verification/acceptance/product/crypto/probes/configuration/quota/reserve authority.'),
('O06','operator_delegation_validity_and_revocation',
 'Source-supported operator/delegation validity/currentness/revocation intervals and scope consistent with issuer and communication sources,with independent provenance and unknowns.',
 'Host date/hash/new assertion not currentness proof;no deadline invention,polling/clock/platform/provider probe or assumed freshness. Unknown required validity or mismatch with IPD01 keeps scope pending.'),
('O07','available_sources_integrity_provenance_and_custody',
 'Available complete originals/immutable locators,raw bytes/count/supplied digest claims,authors/providers/custody,own share/read provenance,all chain references/assumptions/units/scope and unknown inventory.',
 'Raw claim,recomputed hash and canonical/encoding/signature claims distinct;integrity not identity/authenticity/faculty/currentness/eligibility/acceptance. No crypto/codec/sign/keygen/operational verification or private evidence auto-publication/backend/runtime input here.'),
('O08','genuine_own_scope_operator_review',
 'Competent eligible reviewer under own authority with canonical operator,complete appointment/delegation/IPD01 sources,identity/eligibility/faculty/scope/currentness match,traceable reasons/gaps/conflicts and review provenance;not supplied here.',
 'Same-assistant candidate/check is not genuine review,R08 acceptance or IPD01 proof. Final exact approval belongs to IPD09;no automatic IPD02 satisfaction,appointment,enrollment,grant or dispatch;changed material invalidates affected A01-A08,no automatic transfer.')]

STEPS = [
('S01','If existing operator/context/source reference or exact gap is legitimately supplied,retain unverified identity/role claims,original provenance/share/read limits;no DB01/IPD01/request already approved prerequisite to report a lead,no search/contact/fetch/private access.'),
('S02','Inventory genuinely supplied canonical operator/aliases and full existing appointment/delegation/antecedents;link genuine IPD01 faculty and explicitly retain its missing state if no real source/review exists. I293/I294 do not supply genuine authority.'),
('S03','Map clauses to eligibility/competence/accountable duties,documentary-only allowed/denied actions and validity/currentness consistent with IPD01/I289;proposed endpoints/one-attempt scope do not become approved or executed.'),
('S04','Only competent eligible own-authority actor can give reasoned review of identity/eligibility/faculty/scope/currentness match from complete genuine sources;preserve applicable14 exclusions/current preparers,no backward W02/CE10 or blanket R01/R02. Assistant/PASS not substitute.'),
('S05','Keep original claims/gaps/conflicts/changes and affected A01-A08 invalidations. Unknown operator/eligibility/delegation/scope or mismatch means no assigned actor/grant;no overwrite/automatic transfer/active rebind or external action to fill gaps.'),
('S06','Only genuine sufficient candidate operator/source/scope evidence may enter I291 material preparation;IPD01 dependency and IPD09 final exact own decision remain distinct. Candidate/review does not mark IPD02 satisfied,enroll or dispatch,accept A01 or resolve original DB01.')]

def build_candidate():
    plan,request,resolution,review=rd(PLAN),rd(AUTH_REQUEST),rd(RESOLUTION_PLAN),rd(REVIEW)
    unit=resolution['resolution_units'][1]
    return dict(schema='d5.i295-ipd02-operator-candidate.v1',increment='I295',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,
        candidate_id='IPD02-ACCOUNTABLE-ELIGIBLE-OPERATOR-CANDIDATE-01',status=STATUS,
        unit_source=pin(RESOLUTION_PLAN,'/resolution_units/1'),exact_unit=copy.deepcopy(unit),
        requirement_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/1'),exact_requirement=copy.deepcopy(request['authorization_binding_requirements'][1]),latest_review=pin(REVIEW),
        input_pins={**rd(P+'D5-I294-I293-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},
        first_genuine_input=copy.deepcopy(resolution['first_genuine_input']),
        issuer_dependency=dict(source=pin(RESOLUTION_PLAN,'/resolution_units/0'),exact_requirement=copy.deepcopy(resolution['resolution_units'][0]),
            candidate_source=pin(P+'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json'),documentary_review_source=pin(REVIEW),
            actual_genuine_IPD01_faculty_source_or_review=None,verified=False,
            candidate_or_same_assistant_review_not_authority_evidence=True,
            no_dependency_approval_needed_to_supply_legitimate_lead_or_prepare_documentary_candidate=True),
        evidence_cards=[dict(id=key,topic=topic,required_information=material,review_boundary=boundary,
            actual_material_or_reference=None,actual_supplier_claim=None,actual_verified_fact_or_competent_review=None,provided=False,verified=False)
            for key,topic,material,boundary in MATERIAL],
        documentary_templates=dict(
            operator_claim=dict(canonical_operator_claim=None,complete_aliases_and_ambiguities=None,organization_role_claim=None,
                source_clause_links=[],actual_canonical_identity_or_faculty_verified=False),
            appointment_source=dict(documentary_reference_id=None,preexisting_record_title_type_and_origin_claim=None,body_or_immutable_locator_availability=None,
                raw_bytes_or_count_claim=None,supplied_raw_digest_claim=None,own_recomputed_raw_digest=None,canonical_encoding_or_signature_claim=None,
                author_provider_custody_provenance=None,own_share_or_access_basis=None,antecedent_and_assumption_inventory=None,
                exact_faculty_competence_scope_clause_links=[],validity_currentness_revocation_claim=None,actual_authenticity_or_authority_verified=False),
            own_review=dict(reviewer_canonical_identity_and_own_authority=None,competence_eligibility_and_scope=None,
                reviewed_complete_sources_and_clauses=[],reasoned_source_faculty_identity_currentness_conclusion=None,
                gaps_contradictions_dependencies_and_changes=None,review_body_locator_bytes_digest_provenance=None,actual_competent_review_created=False)),
        actual_records=dict(operator_claims=[],appointment_sources=[],competent_reviews=[],gaps_or_changes=[],decisions=[]),
        actual_state=dict(context=None,canonical_operator_or_aliases=None,appointment_or_delegation_bodies=None,
            independent_source_provenance_or_custodian=None,verified_operator_eligibility_or_faculty=None,verified_validity_or_revocation=None,
            actual_complete_external_source_inventory=None,actual_materials_received=0,actual_sources_verified=0,actual_competent_review=None,
            IPD02_satisfied=False,IPD02_completed=False,I291_unit_performed=False,other_IPD_bindings_satisfied=0,
            actual_IPD09_authority_grant=False,request_sent=False,handoff_sent=False,SD01_active=True),
        future_documentary_steps=[dict(id=key,conditional_action=action,performed=False,actual_result=None) for key,action in STEPS],
        review_scope=dict(coverage_cards_not_new_bindings_or_acceptance_gates=True,
            unverified_lead_not_canonical_operator_or_authority=True,genuine_available_complete_sources_and_own_competent_review_required=True,
            genuine_IPD01_faculty_and_operator_scope_match_required_before_final_IPD09_decision=True,
            candidate_does_not_create_person_source_authority_appointment_review_or_grant=True,
            evidence_sufficiency_for_IPD02_not_IPD09_authorization_or_EA_A01_acceptance=True,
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
        current_effect={**review['current_effect'],'IPD02_accountable_eligible_operator_candidate_documentary_prepared':True},
        producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),
        publication=dict(commit_and_push_requested=True,publication_not_genuine_material_acquisition_identity_faculty_review_grant_dispatch_or_acceptance=True))

def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary preparation contract'
    assert len(d['evidence_cards'])==8 and len(d['future_documentary_steps'])==6 and len(d['input_pins'])==1280
    assert d['exact_unit']['id']=='IPD02' and d['exact_unit']['material_preparation_dependencies']==['IPD01']
    assert all(x['actual_material_or_reference'] is None and x['verified'] is False for x in d['evidence_cards'])
    assert all(v==[] for v in d['actual_records'].values()) and len(d['preserved_critical_boundaries'])==18
    assert d['actual_state']['actual_complete_external_source_inventory'] is None
    assert d['issuer_dependency']['verified'] is False and d['issuer_dependency']['actual_genuine_IPD01_faculty_source_or_review'] is None

CASES = [
('unit_reassigned',('unit_source','json_pointer'),'/resolution_units/0'),('source_requirement_satisfied',('exact_requirement','satisfied'),True),
('context_received',('actual_state','context'),'UNVERIFIED_LABEL'),('operator_named',('actual_state','canonical_operator_or_aliases'),'UNVERIFIED_LABEL'),
('chain_invented',('actual_state','appointment_or_delegation_bodies'),{}),('faculty_verified',('actual_state','verified_operator_eligibility_or_faculty'),{}),
('currentness_invented',('actual_state','verified_validity_or_revocation'),{}),('external_inventory_as_zero',('actual_state','actual_complete_external_source_inventory'),0),
('review_created',('actual_state','actual_competent_review'),{}),('IPD02_completed',('actual_state','IPD02_completed'),True),
('IPD02_satisfied',('actual_state','IPD02_satisfied'),True),('joint_grant_created',('actual_state','actual_IPD09_authority_grant'),True),
('card_removed',('evidence_cards',),[]),('source_card_provided',('evidence_cards',2,'provided'),True),('source_card_claim_invented',('evidence_cards',2,'actual_supplier_claim'),{}),
('card_verified',('evidence_cards',7,'actual_verified_fact_or_competent_review'),{}),('alias_claim_invented',('documentary_templates','operator_claim','complete_aliases_and_ambiguities'),'UNVERIFIED_LABEL'),
('raw_digest_invented',('documentary_templates','appointment_source','supplied_raw_digest_claim'),'UNVERIFIED_LABEL'),
('source_verified',('documentary_templates','appointment_source','actual_authenticity_or_authority_verified'),True),
('review_actor_invented',('documentary_templates','own_review','reviewer_canonical_identity_and_own_authority'),'UNVERIFIED_LABEL'),
('real_source_instantiated',('actual_records','appointment_sources'),[{}]),('real_review_instantiated',('actual_records','competent_reviews'),[{}]),
('step_performed',('future_documentary_steps',0,'performed'),True),('step_result_invented',('future_documentary_steps',5,'actual_result'),{}),
('new_gate_created',('review_scope','coverage_cards_not_new_bindings_or_acceptance_gates'),False),
('lead_as_authority',('review_scope','unverified_lead_not_canonical_operator_or_authority'),False),
('review_requirement_waived',('review_scope','genuine_available_complete_sources_and_own_competent_review_required'),False),
('IPD02_as_grant',('review_scope','evidence_sufficiency_for_IPD02_not_IPD09_authorization_or_EA_A01_acceptance'),False),
('future_outcome_as_precondition',('review_scope','actual_IPD11_outcome_not_predecision_requirement'),False),
('external_inquiry_authorized',('review_scope','no_external_search_fetch_contact_private_access_or_operational_verification_authorized'),False),
('auto_private_publish',('review_scope','no_private_evidence_credentials_transcripts_logs_auto_commit_or_new_backend_Reader_input'),False),
('payload_changed',('exact_proposed_delivery_scope','totals','attachment_raw_bytes'),0),
('first_input_filled',('first_genuine_input','actual_input_received'),{}),
('outcome_invented',('preserved_plan','conditional_outcome_split','actual_delivery_outcome'),{}),
('IPD01_dependency_as_verified',('issuer_dependency','verified'),True),
('genuine_dependency_source_invented',('issuer_dependency','actual_genuine_IPD01_faculty_source_or_review'),{}),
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
    return dict(schema='d5.i295-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),
        checks=['Exact I291 IPD02 unit/I289 operator requirement and latest I294 review retained;no change to existing requirements or states.',
            'Eight documentary evidence cards cover operator identity,IPD01 faculty,existing appointment,eligibility,exact action,validity,source integrity/custody and genuine review;all actual claims/material/verification empty.',
            'Three non-instantiated templates/five actual empty-record lists/unknown external inventory and six unperformed steps,no genuine identity/source/review/grant created.',
            'Legitimate existing lead/gap before DB01/IPD/request approval allowed;external inquiry needs independent exact own authority/cost and is not authorized here.',
            'IPD02 evidence sufficiency not IPD09 grant/EA authority/full A01 acceptance;IPD11 own trace rule separate from deferred actual outcome.',
            'Exact I289 message2505/eight files839704 bytes retained as documentary scope only,no transport/capacity proof or quota change.',
            '1280 base-pinned inputs and965 published files preserved,no historical audit mains/chains rerun.'],
        counts=dict(evidence_cards=8,documentary_template_groups=3,actual_record_lists=5,future_documentary_steps=6,input_pins=1280,preserved_published_files=965),
        rejection_checks=results,current_effect=d['current_effect'],
        limitations=['Exact-template/mutation checks establish documentary preparation consistency,not independent semantic or competent authority review.',
            'Genuine canonical operator,existing appointment/delegation/eligibility and matching IPD01 faculty/currentness/provenance/own competent review remain missing;candidate does not perform I291 unit or satisfy IPD02.',
            'Global publication scanner exit1/same37 historical findings;zero new configured patterns,not global/exhaustive security PASS.'],
        runtime_harness='N/A: own documentary JSON/Git/hash checks and mutations;no runtime product/component boundary.',
        rollback_files=sorted(FILES),over400_lines_declared=True,
        overage_reason='One IPD02 accountable eligible operator candidate with exact source unit,coverage cards,empty templates,scope preservation,pins and checks;no PR requested.')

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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published960'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==965
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published965']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,evidence_cards=8,template_groups=3,future_steps=6,rejections=len(CASES),input_pins=1280,preserved_published_files=965,
        publication=publication_check(),request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
