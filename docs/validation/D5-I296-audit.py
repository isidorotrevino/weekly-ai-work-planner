#!/usr/bin/env python3
"""I296 own documentary IPD02 review; no authority/source verification or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'a6664134ff66be438c30f9fd86b99e1f5834cd10'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
PLAN_REVIEW = P+'D5-I294-I293-documentary-review.json'
SUBJECT = P+'D5-I295-IPD02-ACCOUNTABLE-ELIGIBLE-OPERATOR-CANDIDATE.json'
PRIOR_CHECK = P+'D5-I295-preparation-check.json'
PRIOR_AUDIT = P+'D5-I295-audit.py'
PRIOR_SEAL = P+'D5-I295-integrity.json'
PRIOR_DOC = 'docs/design/D5-I295-IPD02-ACCOUNTABLE-ELIGIBLE-OPERATOR.md'
PRIOR_FILES = {SUBJECT,PRIOR_CHECK,PRIOR_AUDIT,PRIOR_SEAL,PRIOR_DOC}
RECON = P+'D5-I296-I295-source-reconstruction.json'
REVIEW = P+'D5-I296-I295-documentary-review.json'
AUDIT = P+'D5-I296-audit.py'
SEAL = P+'D5-I296-integrity.json'
DOC = 'docs/design/D5-I296-I295-IPD02-OPERATOR-ELIGIBILITY-REVIEW.md'
FILES = {RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD02_CANDIDATE_REVIEW_OPERATOR_ELIGIBILITY_IPD01_FACULTY_GENUINE_REVIEW_MISSING_NOT_GRANTED_NOT_ADMITTED'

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

CARD_TOPICS = ['canonical_operator_identity_and_aliases','issuer_faculty_dependency_and_scope_match','existing_operator_appointment_or_delegation',
'eligibility_competence_and_applicable_exclusions','documentary_only_exact_action_and_denials','operator_delegation_validity_and_revocation',
'available_sources_integrity_provenance_and_custody','genuine_own_scope_operator_review']
CARD_WORDS = [
(['canonical operator/aliases','identity type/accountability mapping','no actor assigned'],['not canonical identity,competence or faculty','Do not enroll,appoint','impose blanket R01/R02 separation']),
(['genuine own-faculty IPD01 source/chain,review','this exact IP01 contact','or dependency gap'],['I293 IPD01 candidate and I294 same-assistant documentary review are not genuine faculty evidence','not a gate to report legitimate context/lead/gap','no circular prior IPD09 grant']),
(['existing operator appointment/delegation/mandate bodies','all applicable antecedents','accountable duties and limits','genuine IPD01 own authority'],['not created by assistant/candidate/name or Git permission','no operational actor registry,enrollment,new appointment or retroactive declaration','Missing authority/delegation/chain remains gap']),
(['operator eligibility/competence/appointment','documentary communication','restrictions/conflicts','source and reasons'],['Retain14 exclusions/current preparers where applicable','not a new categorical prohibition','not R06/R08 appointment']),
(['permitted operator actions and explicit denied actions','I289 note2505 bytes/eight files839704','one proposed attempt','no actual approved list'],['No grant or dispatch','No automatic retry/followup/forward','new exact own decision','No EA/scope adoption/intake/verification/acceptance']),
(['operator/delegation validity/currentness/revocation','consistent with issuer','independent provenance and unknowns'],['Host date/hash/new assertion not currentness proof','no deadline invention','mismatch with IPD01 keeps scope pending']),
(['complete originals/immutable locators','authors/providers/custody','all chain references/assumptions/units/scope','unknown inventory'],['Raw claim,recomputed hash and canonical/encoding/signature claims distinct','integrity not identity/authenticity/faculty','No crypto/codec','private evidence auto-publication/backend/runtime input']),
(['Competent eligible reviewer under own authority','complete appointment/delegation/IPD01 sources','identity/eligibility/faculty/scope/currentness match','not supplied here'],['not genuine review,R08 acceptance or IPD01 proof','Final exact approval belongs to IPD09','no automatic IPD02 satisfaction','no automatic transfer'])]
TEMPLATE_KEYS = {
'operator_claim':'canonical_operator_claim complete_aliases_and_ambiguities organization_role_claim source_clause_links actual_canonical_identity_or_faculty_verified',
'appointment_source':'documentary_reference_id preexisting_record_title_type_and_origin_claim body_or_immutable_locator_availability raw_bytes_or_count_claim supplied_raw_digest_claim own_recomputed_raw_digest canonical_encoding_or_signature_claim author_provider_custody_provenance own_share_or_access_basis antecedent_and_assumption_inventory exact_faculty_competence_scope_clause_links validity_currentness_revocation_claim actual_authenticity_or_authority_verified',
'own_review':'reviewer_canonical_identity_and_own_authority competence_eligibility_and_scope reviewed_complete_sources_and_clauses reasoned_source_faculty_identity_currentness_conclusion gaps_contradictions_dependencies_and_changes review_body_locator_bytes_digest_provenance actual_competent_review_created'}
SCOPE_KEYS = 'coverage_cards_not_new_bindings_or_acceptance_gates unverified_lead_not_canonical_operator_or_authority genuine_available_complete_sources_and_own_competent_review_required candidate_does_not_create_person_source_authority_appointment_review_or_grant evidence_sufficiency_for_IPD02_not_IPD09_authorization_or_EA_A01_acceptance actual_IPD11_outcome_not_predecision_requirement no_external_search_fetch_contact_private_access_or_operational_verification_authorized raw_integrity_canonical_signature_claims_authenticity_faculty_review_separate no_private_evidence_credentials_transcripts_logs_auto_commit_or_new_backend_Reader_input'.split()
SCOPE_KEYS.append('genuine_IPD01_faculty_and_operator_scope_match_required_before_final_IPD09_decision')
STEP_WORDS = [
['legitimately supplied','no DB01/IPD01/request already approved prerequisite','no search/contact/fetch/private access'],
['full existing appointment/delegation/antecedents','retain its missing state','I293/I294 do not supply genuine authority'],
['eligibility/competence/accountable duties','consistent with IPD01/I289','do not become approved or executed'],
['competent eligible own-authority actor','identity/eligibility/faculty/scope/currentness match','Assistant/PASS not substitute'],
['original claims/gaps/conflicts/changes','no assigned actor/grant','no overwrite/automatic transfer/active rebind'],
['IPD01 dependency and IPD09 final exact own decision remain distinct','does not mark IPD02 satisfied,enroll or dispatch']]

def inspect(d):
    resolution,request=rd(RESOLUTION_PLAN),rd(AUTH_REQUEST)
    assert d['candidate_id']=='IPD02-ACCOUNTABLE-ELIGIBLE-OPERATOR-CANDIDATE-01'
    assert d['unit_source']==pin(RESOLUTION_PLAN,'/resolution_units/1') and d['exact_unit']==resolution['resolution_units'][1]
    assert d['requirement_source']==pin(AUTH_REQUEST,'/authorization_binding_requirements/1') and d['exact_requirement']==request['authorization_binding_requirements'][1]
    assert d['latest_review']==pin(PLAN_REVIEW) and d['first_genuine_input']==resolution['first_genuine_input']
    dep=d['issuer_dependency']
    assert dep['source']==pin(RESOLUTION_PLAN,'/resolution_units/0') and dep['exact_requirement']==resolution['resolution_units'][0]
    assert dep['candidate_source']==pin(P+'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json') and dep['documentary_review_source']==pin(PLAN_REVIEW)
    assert dep['actual_genuine_IPD01_faculty_source_or_review'] is None and dep['verified'] is False
    assert dep['candidate_or_same_assistant_review_not_authority_evidence'] is True and dep['no_dependency_approval_needed_to_supply_legitimate_lead_or_prepare_documentary_candidate'] is True
    assert d['exact_unit']['material_preparation_dependencies']==['IPD01']

    cards=d['evidence_cards'];assert len(cards)==8 and [x['id'] for x in cards]==['O%02d'%i for i in range(1,9)] and [x['topic'] for x in cards]==CARD_TOPICS
    for row,(material,boundary) in zip(cards,CARD_WORDS):
        assert all(word in row['required_information'] for word in material),row['id']
        assert all(word in row['review_boundary'] for word in boundary),row['id']
        assert all(row[key] is None for key in ['actual_material_or_reference','actual_supplier_claim','actual_verified_fact_or_competent_review'])
        assert row['provided'] is False and row['verified'] is False
    templates=d['documentary_templates'];assert set(templates)==set(TEMPLATE_KEYS)
    list_keys={'source_clause_links','exact_faculty_competence_scope_clause_links','reviewed_complete_sources_and_clauses'}
    false_keys={'actual_canonical_identity_or_faculty_verified','actual_authenticity_or_authority_verified','actual_competent_review_created'}
    for group,keys in TEMPLATE_KEYS.items():
        assert set(templates[group])==set(keys.split()),group
        for key,value in templates[group].items():
            if key in list_keys:assert value==[],key
            elif key in false_keys:assert value is False,key
            else:assert value is None,key
    assert d['actual_records']==dict(operator_claims=[],appointment_sources=[],competent_reviews=[],gaps_or_changes=[],decisions=[])
    state=d['actual_state'];null_keys='context canonical_operator_or_aliases appointment_or_delegation_bodies independent_source_provenance_or_custodian verified_operator_eligibility_or_faculty verified_validity_or_revocation actual_complete_external_source_inventory actual_competent_review'.split()
    false_state='IPD02_satisfied IPD02_completed I291_unit_performed actual_IPD09_authority_grant request_sent handoff_sent'.split()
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
    assert d['current_effect']=={**rd(PLAN_REVIEW)['current_effect'],'IPD02_accountable_eligible_operator_candidate_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_genuine_material_acquisition_identity_faculty_review_grant_dispatch_or_acceptance'] is True
    pointers(d)
    return dict(evidence_cards=8,documentary_template_groups=3,empty_actual_record_lists=5,future_steps=6,all_steps_unperformed=True,
        canonical_operator=None,existing_appointment_or_delegation=None,actual_genuine_IPD01_faculty=None,genuine_competent_review=None,external_complete_inventory=None,
        IPD02_satisfied=False,IPD09_granted=False,request_sent=False,handoff_sent=False,IP01_completed=False)

CRITERIA = ['Exact I291 IPD02 unit/I289 operator requirement and I294 review retained,with dependency IPD01.', 'Eight O01-O08 ordered coverage cards empty/unprovided/unverified,not genuine identity/eligibility evidence or new gates.', 'O01 supported canonical operator/aliases/identity type/accountability mapping distinguished from account/Git/key/string/title.', 'No operator assigned/enrolled/appointed or new categorical actor type/distinct-from-issuer/recipient rule imposed.', 'O02 genuine complete IPD01 faculty source/chain/review/scope match required;I293/I294 candidate/PASS not authority proof.', 'Issuer dependency exact source/candidate/review refs,actual genuine faculty null/verified false.', 'IPD01 dependency not a barrier to report legitimate context/lead/gap or prepare empty candidate,no prior IPD09 cycle.', 'O03 existing appointment/delegation/all applicable antecedents/appointing faculty/accountable duties/limits/provenance required.', 'No assistant/Git/name/new declaration as appointment,operational actor registry/enrollment/retroactive authority.', 'O04 competence/eligibility/appointment source/reasons with applicable conflicts/preparers/exclusions,not generic role label.', 'All14 exclusions/current preparers where applicable,not new categorical prohibition/backward W02/future roster/CE10/blanket R01-R02 or R06-R08 appointment.', 'O05 documentary-only exact I289 note/eight-file scope,allowed/denied actions and one proposed attempt,not actual approved endpoints.', 'No operator evidence grant/dispatch,automatic retry/followup/forward/extra/fetch or EA/intake/verification/acceptance/product/crypto/configuration/quota authority.', 'O06 genuine delegation validity/currentness/revocation consistent with IPD01 scope,no host time/hash/new assertion/probe or invented deadline.', 'O07 complete originals/locators/raw claims/author/provider/custody/own access/all references/assumptions/units/scope,external inventory unknown.', 'Raw supplied hash,recomputed integrity,canonical/signature claims separate,null;no authenticity/identity/faculty/eligibility/acceptance proof from digest.', 'O08 competent eligible own-authority reviewer,complete appointment/IPD01 sources,identity/eligibility/faculty/scope/currentness match and reasons required,not supplied.', 'Same assistant candidate/check/review not O08 review,R08 acceptance or IPD01 proof;final exact approval belongs to IPD09.', 'Three documentary template groups retain exact fields/null/list/false state,not actual operator/source/reviewer records.', 'Five actual lists empty,no real identity/appointment/review/gap/provider reason/decision fabricated.', 'Actual operator/body/eligibility/faculty/validity/provenance/review/inventory null,zero activity not external absence.', 'IPD02 incomplete/unsatisfied,I291 unit unperformed,other bindings satisfied0,grant/envíos false and SD01 active.', 'Six future steps unperformed/results null,only supplied material inventoried,no enrollment or operational verification.', 'Genuine own review of scope/eligibility/currentness coherence distinct from candidate and IPD09 approval,no generic PASS substitution.', 'Unknown operator/eligibility/delegation/scope/mismatch leaves no assigned actor/grant;gaps not global authority absence.', 'Changed source/actor/body/scope/epoch/policy/validity invalidates affected A01-A08,no overwrite/automatic transfer/supersession/rebind.', 'First legitimate context/reference/custodian/access provenance or gap retained before DB01/IPD approval,external inquiry independent exact own authority/cost.', 'Exact I289 note2505/eight839704-file raw842209 scope preserved,not eligibility/authority/transport/Reader/capacity/service900 proof or quota change.', 'IPD02 not IPD01 faculty/IPD09 grant/DB01-DB12/EA/intake/RT01/full A01/RQ02;original reentry/RT02-RT05/criteria/exits/genuine roles preserved.', 'IPD11 predecision trace authority/rule separate from deferred post-delivery outcome,no future-event first-grant gate;IPD12 missing-scope preserved.', 'No private evidence auto-commit/backend/storage/path/channel/Reader input or credentials/private-body/transcript/log publication.', 'Both Readers/global costs/caps/guards/outputs/quotas/reserves/negative I122-CP07-E06-PJC115-R2-D5 and deferred CE12 boundaries unchanged.', 'Documentary consistency/mutation PASS not independent competent authority review;global publication exit1/same37 historical findings,no new patterns.']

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
('operator_claim_named',('documentary_templates','operator_claim','canonical_operator_claim'),'INVENTED'),
('source_body_invented',('documentary_templates','appointment_source','body_or_immutable_locator_availability'),'INVENTED'),
('raw_hash_invented',('documentary_templates','appointment_source','own_recomputed_raw_digest'),'INVENTED'),
('review_body_invented',('documentary_templates','own_review','review_body_locator_bytes_digest_provenance'),'INVENTED'),
('review_record_created',('actual_records','competent_reviews'),[{}]),('canonical_operator_verified',('actual_state','canonical_operator_or_aliases'),'INVENTED'),
('external_inventory_zero',('actual_state','actual_complete_external_source_inventory'),0),('I291_unit_performed',('actual_state','I291_unit_performed'),True),
('IPD02_satisfied',('actual_state','IPD02_satisfied'),True),('IPD09_granted',('actual_state','actual_IPD09_authority_grant'),True),
('step_completed',('future_documentary_steps',0,'performed'),True),('review_actor_substitution',('future_documentary_steps',3,'conditional_action'),'INVENTED'),
('review_scope_as_gate',('review_scope','coverage_cards_not_new_bindings_or_acceptance_gates'),False),
('external_contact_authorized',('review_scope','no_external_search_fetch_contact_private_access_or_operational_verification_authorized'),False),
('private_auto_publish',('review_scope','no_private_evidence_credentials_transcripts_logs_auto_commit_or_new_backend_Reader_input'),False),
('payload_changed',('exact_proposed_delivery_scope','totals','attachment_raw_bytes'),0),
('IPD11_outcome_created',('preserved_plan','conditional_outcome_split','actual_delivery_outcome'),{}),
('first_input_filled',('first_genuine_input','actual_input_received'),{}),('IPD01_dependency_verified',('issuer_dependency','verified'),True),
('IPD01_candidate_as_authority',('issuer_dependency','candidate_or_same_assistant_review_not_authority_evidence'),False),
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
    assert len(pins)==1285;verify_blobs(pins)
    return dict(schema='d5.i296-source-reconstruction.v1',increment='I296',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,
        subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
        criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],
        current_effect={**d['current_effect'],'IPD02_accountable_eligible_operator_candidate_documentary_reviewed':True})

def build_review(rec):
    previous=runpy.run_path(str(ROOT/PRIOR_AUDIT))
    assert previous['build_candidate']()==rd(SUBJECT)
    check=previous['build_check']();assert check==rd(PRIOR_CHECK)
    return dict(schema='d5.i296-documentary-review.v1',increment='I296',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,
        subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_EMPTY_OPERATOR_ELIGIBILITY_CANDIDATE_IPD01_FACULTY_NOT_VERIFIED',findings=[],
        criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1285,preserved_published_files=970,evidence_cards=8,template_groups=3,actual_record_lists=5,future_steps=6,
            inherited_rejections=len(check['rejection_checks']),additional_rejections=len(CASES)),
        inherited_I295_rejections=check['rejection_checks'],additional_I296_rejections=own_rejections(rd(SUBJECT)),
        clarifications=[
            'Exact IPD02 requirement/unit and dependency IPD01 preserved. Eight cards describe operator identity/accountability,faculty match,existing appointment,eligibility,scope,validity,source custody and own review,without assigning/enrolling actor.',
            'Issuer dependency fixes I291 IPD01 and I293/I294 source references but actual genuine faculty source/review remains null/unverified. Documentary PASS/candidate is not appointing faculty or operator eligibility proof.',
            'Own material preparation can precede approval;legitimate context/reference/gap reporting does not require DB01/IPD01/request already approved. Real scope/eligibility decision still needs genuine matching IPD01 faculty and final exact IPD09 decision,without prior-grant cycle.',
            'Canonical operator/aliases/accountability type must come from genuine sources. No categorical distinct-person/operator type rule or EA/R06/R08 appointment added;14 exclusions/current preparers apply where appropriate without reverse W02/CE10/roster or blanket R01/R02 rule.',
            'Existing full appointment/delegation/antecedents and genuine competence/currentness/provenance needed;account/Git/title/hash/host date/new assertion cannot supply identity,faculty or eligibility. Supplied raw/recomputed/canonical/signature claims separate.',
            'Three forms/five actual lists/actual identity-body-faculty-review-inventory values remain empty/null;zero counts measure performed work,not external absence. Six future steps unperformed,IPD02 unsatisfied and I291 unit not performed.',
            'Documentary-only I289 payload/action/denials preserved,no approved endpoint list,grant,dispatch,verification/intake/acceptance or operational faculty from operator evidence. Original IPD11 rule/event split and reentry/full A01/no-admission state unchanged.',
            'I296 separately checks exact source mappings,dependency evidence gap,card material/boundaries,template keys/state,steps and scope. I295 focused candidate/check reproduced,not historical audit mains/chains. Same assistant/chat is not genuine independent competent review or R08 acceptance.'],
        method=dict(separate_operator_identity_appointment_eligibility_IPD01_dependency_source_scope_checks=True,I295_candidate_and_focused_check_reproduced=True,historical_audit_mains_or_chains_rerun=False),
        current_effect=rec['current_effect'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
        limitations=['No genuine canonical operator,appointment/eligibility,IPD01 faculty/currentness/provenance or own competent review;IPD02/I291 unit not completed,SD01 active.',
            'No product/component execution,external search/contact/private access,crypto/enrollment/provision/configuration/probes or quota/reserve/active binding/authority/destination change.',
            'All12 IPD/A01-A08/30 gates/E01-E05/PJC115-R2/D5 pending;publication exit1/same37 historical findings,zero new configured patterns,not exhaustive security PASS.'],
        work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I296-audit.py',expected_result=STATUS,
            over400_lines_declared=True,reason='One IPD02 operator/eligibility/IPD01-faculty review with exact sources,coverage/template/dependency checks,pins,preservation and mutations;no PR requested.',
            runtime_harness='N/A: own documentary JSON/Git/hash/pointer/text checks and mutations plus limited stdlib publication hygiene,no runtime product/component boundary.'),
        publication=dict(commit_and_push_requested=True,publication_not_genuine_operator_appointment_eligibility_faculty_review_grant_dispatch_or_acceptance=True))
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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published965'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)}
    assert len(preserved)==970
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published970']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),inherited_rejections=38,additional_rejections=len(CASES),input_pins=1285,preserved_published_files=970,
        publication=publication_check(),findings=[],request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
