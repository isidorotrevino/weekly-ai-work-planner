#!/usr/bin/env python3
"""I293 own IPD01 documentary candidate only; no genuine authority/grant/contact."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '33d5bfd42a0edec74e59cdf7f711651ea5f5d1ba'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REVIEW = P+'D5-I292-I291-documentary-review.json'
REVIEW_DOC = 'docs/design/D5-I292-I291-IPD-PLAN-REVIEW.md'
PRIOR_SEAL = P+'D5-I292-integrity.json'
PRIOR_FILES = {REVIEW,REVIEW_DOC,PRIOR_SEAL,P+'D5-I292-I291-source-reconstruction.json',P+'D5-I292-audit.py'}
CANDIDATE = P+'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json'
CHECK = P+'D5-I293-preparation-check.json'
AUDIT = P+'D5-I293-audit.py'
SEAL = P+'D5-I293-integrity.json'
DOC = 'docs/design/D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY.md'
FILES = {CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD01_ISSUER_AUTHORITY_CANDIDATE_PREPARED_GENUINE_HUMAN_SOURCE_REVIEW_MISSING_NOT_GRANTED_NOT_ADMITTED'

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path,pointer=''):
    return dict(path=path,sha256=sha(path),json_pointer=pointer)

MATERIAL = [
('M01','project_context_and_legitimate_supply',
 'Existing project/organization context and logical scope;existing authority/mandate/appointment/delegation reference or legitimate custodian function;known origin and own permission to share/read,or explicit unknown/unavailable gap.',
 'Unverified legitimate lead/gap can be supplied before DB01/IPD01/request approval;availability does not prove lawful access or source truth;no external query/contact/private access from this candidate.'),
('M02','canonical_human_issuer_and_aliases',
 'Genuinely supported canonical human issuer,complete aliases/ambiguities,organization/role claims and source links;distinguish service/repository account from a human.',
 'Git account/license/NOTICE/title/label/user/assistant claim alone cannot identify/appoint issuer or prove own contact faculty;no actor nomination,enrollment or EA role assignment.'),
('M03','preexisting_authority_body_and_complete_chain',
 'Available full preexisting mandate/delegation/appointment authority bodies and every applicable antecedent;issuing/holding faculty,scope and chain links with provenance/completeness/unknown dependencies.',
 'No self-authorization by this request,source pin,assistant,new declaration or future W02/bundle/root as sole anticipatory base. New governance,if needed,is separate prospective work,not retrospective proof. Missing body/antecedent remains a gap.'),
('M04','exact_documentary_contact_faculty_clauses',
 'Exact clauses/sections linking issuer to own faculty to authorize proposed IP01 documentary communication,allowed/denied actions,logical scope and limits;coverage of exact I289 message/eight files and contemplated actor/recipient/channel scope without assigning them.',
 'Proof of faculty is not exercise of grant;IPD02-12 and IPD09 exact joint decision stay pending. Repository access is not documentary-contact authority;no cross-scope I277 DB01-DB12 grant,EA authority,intake or A01 acceptance.'),
('M05','competence_and_appointment_scope',
 'Genuine source-supported competence,appointment/delegation,role scope and allowed/denied faculties for issuer and competent own-scope review,with applicable source references and ambiguities.',
 'Do not infer competence/independence from strings/keys/title or same-assistant PASS. Retain14 exclusions/current preparers where applicable,no backward W02 acceptance/future full roster/CE10 or blanket R01/R02 prerequisite.'),
('M06','validity_currentness_and_revocation',
 'Source-supported validity intervals,currentness/revocation conditions/status and logical scope limits for issuer/chain/faculty,with independent provenance and known unknowns.',
 'Host date/document hash/newly written assertion not validity proof;no invented deadline,clock/platform/provider probe,polling or automatic freshness assumption. Expired/mismatched/unknown required currentness defers.'),
('M07','source_availability_integrity_and_custody',
 'Available complete originals/immutable locators,raw bytes/count and supplied digest claims,author/provider/custodian,own share/access provenance,all references/assumptions/units/scope and completeness inventory;unknown inventory remains null.',
 'Keep supplied raw digest versus any later authorized recomputation versus canonical/encoding/signature claims distinct;raw integrity not authenticity/authority/currentness/independence/acceptance. No codec/crypto/signing/keygen or operational verification here;no private evidence auto-publish.'),
('M08','genuine_own_scope_reasoned_review',
 'Competent eligible own-authority reviewer/identity/faculty and exact bodies/clauses/scope reviewed,reasons supporting or rejecting issuer/faculty/currentness/source sufficiency,missing dependencies and own provenance;not supplied here.',
 'Same assistant candidate/check is not this review or R08 acceptance. Descriptive support/reject/defer reasons are not automatic IPD01 satisfaction,IPD09 grant or dispatch;changed source/actor/body/scope/epoch/policy/validity invalidates affected A01-A08,no automatic transfer.')]

STEPS = [
('S01','If existing context/reference or exact gap is legitimately supplied,retain origin/share/access limits and unverified claims without requiring DB01/IPD01/request approval;do not send/search/fetch/contact to obtain it.'),
('S02','Inventory only genuinely supplied full authority bodies/antecedents and canonical-human/alias claims with source/provenance,availability and unknowns;no predictive evidence digest or exhaustive-inventory claim.'),
('S03','Map supplied clauses to M01-M07 and exact documentary-contact faculty/scope,distinguishing identity/competence/currentness/provenance from raw integrity;no grant,role assignment,crypto or operational verification.'),
('S04','Only a genuinely competent own-scope actor with authority may review available complete material and give reasoned supported/rejected/deferred distinctions. Preserve14 exclusions/current preparers without reverse W02/CE10 gates;assistant/check cannot substitute.'),
('S05','Preserve gaps/originals/conflicts/changes and affected A01-A08 invalidations;no overwriting,automatic supersession,proof/approval transfer or active rebind. Unknown required source/faculty/currentness keeps IPD01 missing and external route stopped.'),
('S06','Only genuinely sufficient issuer/faculty evidence can be considered for material preparation in I291. Do not set binding satisfied or grant from candidate/review alone;IPD02-12/IPD09,original DB01/A01 and all independent decision scopes remain pending,no automatic dispatch.')]

def build_candidate():
    plan,request,resolution,review=rd(PLAN),rd(AUTH_REQUEST),rd(RESOLUTION_PLAN),rd(REVIEW)
    unit=resolution['resolution_units'][0]
    return dict(schema='d5.i293-ipd01-issuer-authority-candidate.v1',increment='I293',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,
        candidate_id='IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE-01',status=STATUS,
        unit_source=pin(RESOLUTION_PLAN,'/resolution_units/0'),exact_unit=copy.deepcopy(unit),
        requirement_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/0'),exact_requirement=copy.deepcopy(request['authorization_binding_requirements'][0]),latest_review=pin(REVIEW),
        input_pins={**rd(P+'D5-I292-I291-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},
        first_genuine_input=copy.deepcopy(resolution['first_genuine_input']),
        evidence_cards=[dict(id=key,topic=topic,required_information=material,review_boundary=boundary,
            actual_material_or_reference=None,actual_supplier_claim=None,actual_verified_fact_or_competent_review=None,provided=False,verified=False)
            for key,topic,material,boundary in MATERIAL],
        documentary_templates=dict(
            issuer_claim=dict(canonical_human_claim=None,complete_aliases_and_ambiguities=None,organization_role_claim=None,
                source_clause_links=[],actual_canonical_identity_or_faculty_verified=False),
            authority_source=dict(documentary_reference_id=None,preexisting_record_title_type_and_origin_claim=None,body_or_immutable_locator_availability=None,
                raw_bytes_or_count_claim=None,supplied_raw_digest_claim=None,own_recomputed_raw_digest=None,canonical_encoding_or_signature_claim=None,
                author_provider_custody_provenance=None,own_share_or_access_basis=None,antecedent_and_assumption_inventory=None,
                exact_faculty_competence_scope_clause_links=[],validity_currentness_revocation_claim=None,actual_authenticity_or_authority_verified=False),
            own_review=dict(reviewer_canonical_identity_and_own_authority=None,competence_eligibility_and_scope=None,
                reviewed_complete_sources_and_clauses=[],reasoned_source_faculty_identity_currentness_conclusion=None,
                gaps_contradictions_dependencies_and_changes=None,review_body_locator_bytes_digest_provenance=None,actual_competent_review_created=False)),
        actual_records=dict(issuer_claims=[],authority_sources=[],competent_reviews=[],gaps_or_changes=[],decisions=[]),
        actual_state=dict(context=None,canonical_human_issuer_or_aliases=None,authority_body_or_antecedents=None,
            independent_source_provenance_or_custodian=None,verified_competence_or_faculty=None,verified_validity_or_revocation=None,
            actual_complete_external_source_inventory=None,actual_materials_received=0,actual_sources_verified=0,actual_competent_review=None,
            IPD01_satisfied=False,IPD01_completed=False,I291_unit_performed=False,other_IPD_bindings_satisfied=0,
            actual_IPD09_authority_grant=False,request_sent=False,handoff_sent=False,SD01_active=True),
        future_documentary_steps=[dict(id=key,conditional_action=action,performed=False,actual_result=None) for key,action in STEPS],
        review_scope=dict(coverage_cards_not_new_bindings_or_acceptance_gates=True,
            unverified_lead_not_canonical_issuer_or_authority=True,genuine_available_complete_sources_and_own_competent_review_required=True,
            candidate_does_not_create_person_source_authority_appointment_review_or_grant=True,
            evidence_sufficiency_for_IPD01_not_IPD09_authorization_or_EA_A01_acceptance=True,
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
        current_effect={**review['current_effect'],'IPD01_issuer_preexisting_authority_candidate_documentary_prepared':True},
        producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),
        publication=dict(commit_and_push_requested=True,publication_not_genuine_material_acquisition_identity_faculty_review_grant_dispatch_or_acceptance=True))

def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary preparation contract'
    assert len(d['evidence_cards'])==8 and len(d['future_documentary_steps'])==6 and len(d['input_pins'])==1270
    assert d['exact_unit']['id']=='IPD01' and d['exact_unit']['material_preparation_dependencies']==[]
    assert all(x['actual_material_or_reference'] is None and x['verified'] is False for x in d['evidence_cards'])
    assert all(v==[] for v in d['actual_records'].values()) and len(d['preserved_critical_boundaries'])==18
    assert d['actual_state']['actual_complete_external_source_inventory'] is None

CASES = [
('unit_reassigned',('unit_source','json_pointer'),'/resolution_units/1'),('source_requirement_satisfied',('exact_requirement','satisfied'),True),
('context_received',('actual_state','context'),'UNVERIFIED_LABEL'),('issuer_named',('actual_state','canonical_human_issuer_or_aliases'),'UNVERIFIED_LABEL'),
('chain_invented',('actual_state','authority_body_or_antecedents'),{}),('faculty_verified',('actual_state','verified_competence_or_faculty'),{}),
('currentness_invented',('actual_state','verified_validity_or_revocation'),{}),('external_inventory_as_zero',('actual_state','actual_complete_external_source_inventory'),0),
('review_created',('actual_state','actual_competent_review'),{}),('IPD01_completed',('actual_state','IPD01_completed'),True),
('IPD01_satisfied',('actual_state','IPD01_satisfied'),True),('joint_grant_created',('actual_state','actual_IPD09_authority_grant'),True),
('card_removed',('evidence_cards',),[]),('source_card_provided',('evidence_cards',2,'provided'),True),('source_card_claim_invented',('evidence_cards',2,'actual_supplier_claim'),{}),
('card_verified',('evidence_cards',7,'actual_verified_fact_or_competent_review'),{}),('alias_claim_invented',('documentary_templates','issuer_claim','complete_aliases_and_ambiguities'),'UNVERIFIED_LABEL'),
('raw_digest_invented',('documentary_templates','authority_source','supplied_raw_digest_claim'),'UNVERIFIED_LABEL'),
('source_verified',('documentary_templates','authority_source','actual_authenticity_or_authority_verified'),True),
('review_actor_invented',('documentary_templates','own_review','reviewer_canonical_identity_and_own_authority'),'UNVERIFIED_LABEL'),
('real_source_instantiated',('actual_records','authority_sources'),[{}]),('real_review_instantiated',('actual_records','competent_reviews'),[{}]),
('step_performed',('future_documentary_steps',0,'performed'),True),('step_result_invented',('future_documentary_steps',5,'actual_result'),{}),
('new_gate_created',('review_scope','coverage_cards_not_new_bindings_or_acceptance_gates'),False),
('lead_as_authority',('review_scope','unverified_lead_not_canonical_issuer_or_authority'),False),
('review_requirement_waived',('review_scope','genuine_available_complete_sources_and_own_competent_review_required'),False),
('IPD01_as_grant',('review_scope','evidence_sufficiency_for_IPD01_not_IPD09_authorization_or_EA_A01_acceptance'),False),
('future_outcome_as_precondition',('review_scope','actual_IPD11_outcome_not_predecision_requirement'),False),
('external_inquiry_authorized',('review_scope','no_external_search_fetch_contact_private_access_or_operational_verification_authorized'),False),
('auto_private_publish',('review_scope','no_private_evidence_credentials_transcripts_logs_auto_commit_or_new_backend_Reader_input'),False),
('payload_changed',('exact_proposed_delivery_scope','totals','attachment_raw_bytes'),0),
('first_input_filled',('first_genuine_input','actual_input_received'),{}),
('outcome_invented',('preserved_plan','conditional_outcome_split','actual_delivery_outcome'),{}),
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
    return dict(schema='d5.i293-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),
        checks=['Exact I291 IPD01 unit/I289 issuer requirement and latest I292 review retained;no change to existing requirements or states.',
            'Eight documentary evidence cards cover context,human,chain,exact faculty,competence,validity,source integrity/custody and genuine review;all actual claims/material/verification empty.',
            'Three non-instantiated templates/five actual empty-record lists/unknown external inventory and six unperformed steps,no genuine identity/source/review/grant created.',
            'Legitimate existing lead/gap before DB01/IPD/request approval allowed;external inquiry needs independent exact own authority/cost and is not authorized here.',
            'IPD01 evidence sufficiency not IPD09 grant/EA authority/full A01 acceptance;IPD11 own trace rule separate from deferred actual outcome.',
            'Exact I289 message2505/eight files839704 bytes retained as documentary scope only,no transport/capacity proof or quota change.',
            '1270 base-pinned inputs and955 published files preserved,no historical audit mains/chains rerun.'],
        counts=dict(evidence_cards=8,documentary_template_groups=3,actual_record_lists=5,future_documentary_steps=6,input_pins=1270,preserved_published_files=955),
        rejection_checks=results,current_effect=d['current_effect'],
        limitations=['Exact-template/mutation checks establish documentary preparation consistency,not independent semantic or competent authority review.',
            'Genuine canonical issuer,full preexisting authority chain,faculties/currentness/provenance and own competent review remain missing;candidate does not perform I291 unit or satisfy IPD01.',
            'Global publication scanner exit1/same37 historical findings;zero new configured patterns,not global/exhaustive security PASS.'],
        runtime_harness='N/A: own documentary JSON/Git/hash checks and mutations;no runtime product/component boundary.',
        rollback_files=sorted(FILES),over400_lines_declared=True,
        overage_reason='One IPD01 issuer/preexisting-authority candidate with exact source unit,coverage cards,empty templates,scope preservation,pins and checks;no PR requested.')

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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published950'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==955
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published955']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,evidence_cards=8,template_groups=3,future_steps=6,rejections=len(CASES),input_pins=1270,preserved_published_files=955,
        publication=publication_check(),request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
