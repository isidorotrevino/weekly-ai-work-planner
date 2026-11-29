#!/usr/bin/env python3
"""I294 own documentary IPD01 review; no authority/source verification or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'ef8f8e4027eb09a313d4c217359dad214065b752'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
PLAN_REVIEW = P+'D5-I292-I291-documentary-review.json'
SUBJECT = P+'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json'
PRIOR_CHECK = P+'D5-I293-preparation-check.json'
PRIOR_AUDIT = P+'D5-I293-audit.py'
PRIOR_SEAL = P+'D5-I293-integrity.json'
PRIOR_DOC = 'docs/design/D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY.md'
PRIOR_FILES = {SUBJECT,PRIOR_CHECK,PRIOR_AUDIT,PRIOR_SEAL,PRIOR_DOC}
RECON = P+'D5-I294-I293-source-reconstruction.json'
REVIEW = P+'D5-I294-I293-documentary-review.json'
AUDIT = P+'D5-I294-audit.py'
SEAL = P+'D5-I294-integrity.json'
DOC = 'docs/design/D5-I294-I293-IPD01-ISSUER-AUTHORITY-REVIEW.md'
FILES = {RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD01_CANDIDATE_REVIEW_ISSUER_SOURCE_GENUINE_REVIEW_MISSING_NOT_GRANTED_NOT_ADMITTED'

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

CARD_TOPICS = ['project_context_and_legitimate_supply','canonical_human_issuer_and_aliases','preexisting_authority_body_and_complete_chain',
'exact_documentary_contact_faculty_clauses','competence_and_appointment_scope','validity_currentness_and_revocation',
'source_availability_integrity_and_custody','genuine_own_scope_reasoned_review']
CARD_WORDS = [
(['context and logical scope','legitimate custodian','own permission'],['before DB01/IPD01/request approval','availability does not prove','no external query']),
(['canonical human issuer','complete aliases/ambiguities','distinguish service/repository account'],['cannot identify/appoint issuer','no actor nomination']),
(['full preexisting','every applicable antecedent','completeness/unknown dependencies'],['No self-authorization','not retrospective proof','Missing body/antecedent remains a gap']),
(['Exact clauses/sections','allowed/denied actions','exact I289 message/eight files','without assigning'],['Proof of faculty is not exercise of grant','IPD02-12 and IPD09','no cross-scope I277 DB01-DB12 grant']),
(['competence,appointment/delegation','allowed/denied faculties','own-scope review'],['same-assistant PASS','Retain14 exclusions/current preparers where applicable','no backward W02']),
(['validity intervals,currentness/revocation','independent provenance','known unknowns'],['Host date/document hash/newly written assertion not validity proof','no invented deadline','required currentness defers']),
(['complete originals/immutable locators','author/provider/custodian','all references/assumptions/units/scope','unknown inventory remains null'],['supplied raw digest','canonical/encoding/signature claims distinct','No codec/crypto','no private evidence auto-publish']),
(['Competent eligible own-authority reviewer','exact bodies/clauses/scope reviewed','missing dependencies','not supplied here'],['Same assistant candidate/check is not this review or R08 acceptance','not automatic IPD01 satisfaction,IPD09 grant or dispatch','no automatic transfer'])]
TEMPLATE_KEYS = {
'issuer_claim':'canonical_human_claim complete_aliases_and_ambiguities organization_role_claim source_clause_links actual_canonical_identity_or_faculty_verified',
'authority_source':'documentary_reference_id preexisting_record_title_type_and_origin_claim body_or_immutable_locator_availability raw_bytes_or_count_claim supplied_raw_digest_claim own_recomputed_raw_digest canonical_encoding_or_signature_claim author_provider_custody_provenance own_share_or_access_basis antecedent_and_assumption_inventory exact_faculty_competence_scope_clause_links validity_currentness_revocation_claim actual_authenticity_or_authority_verified',
'own_review':'reviewer_canonical_identity_and_own_authority competence_eligibility_and_scope reviewed_complete_sources_and_clauses reasoned_source_faculty_identity_currentness_conclusion gaps_contradictions_dependencies_and_changes review_body_locator_bytes_digest_provenance actual_competent_review_created'}
SCOPE_KEYS = 'coverage_cards_not_new_bindings_or_acceptance_gates unverified_lead_not_canonical_issuer_or_authority genuine_available_complete_sources_and_own_competent_review_required candidate_does_not_create_person_source_authority_appointment_review_or_grant evidence_sufficiency_for_IPD01_not_IPD09_authorization_or_EA_A01_acceptance actual_IPD11_outcome_not_predecision_requirement no_external_search_fetch_contact_private_access_or_operational_verification_authorized raw_integrity_canonical_signature_claims_authenticity_faculty_review_separate no_private_evidence_credentials_transcripts_logs_auto_commit_or_new_backend_Reader_input'.split()
STEP_WORDS = [
['legitimately supplied','without requiring DB01/IPD01/request approval','do not send/search/fetch/contact'],
['only genuinely supplied full authority bodies/antecedents','no predictive evidence digest or exhaustive-inventory claim'],
['Map supplied clauses to M01-M07','no grant,role assignment,crypto or operational verification'],
['genuinely competent own-scope actor with authority','reasoned supported/rejected/deferred','assistant/check cannot substitute'],
['gaps/originals/conflicts/changes','no overwriting,automatic supersession','IPD01 missing and external route stopped'],
['genuinely sufficient issuer/faculty evidence','Do not set binding satisfied or grant from candidate/review alone','no automatic dispatch']]

def inspect(d):
    resolution,request=rd(RESOLUTION_PLAN),rd(AUTH_REQUEST)
    assert d['candidate_id']=='IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE-01'
    assert d['unit_source']==pin(RESOLUTION_PLAN,'/resolution_units/0') and d['exact_unit']==resolution['resolution_units'][0]
    assert d['requirement_source']==pin(AUTH_REQUEST,'/authorization_binding_requirements/0') and d['exact_requirement']==request['authorization_binding_requirements'][0]
    assert d['latest_review']==pin(PLAN_REVIEW) and d['first_genuine_input']==resolution['first_genuine_input']
    cards=d['evidence_cards'];assert len(cards)==8 and [x['id'] for x in cards]==['M%02d'%i for i in range(1,9)] and [x['topic'] for x in cards]==CARD_TOPICS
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
    assert d['actual_records']==dict(issuer_claims=[],authority_sources=[],competent_reviews=[],gaps_or_changes=[],decisions=[])
    state=d['actual_state'];null_keys='context canonical_human_issuer_or_aliases authority_body_or_antecedents independent_source_provenance_or_custodian verified_competence_or_faculty verified_validity_or_revocation actual_complete_external_source_inventory actual_competent_review'.split()
    false_state='IPD01_satisfied IPD01_completed I291_unit_performed actual_IPD09_authority_grant request_sent handoff_sent'.split()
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
    assert d['current_effect']=={**rd(PLAN_REVIEW)['current_effect'],'IPD01_issuer_preexisting_authority_candidate_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_genuine_material_acquisition_identity_faculty_review_grant_dispatch_or_acceptance'] is True
    pointers(d)
    return dict(evidence_cards=8,documentary_template_groups=3,empty_actual_record_lists=5,future_steps=6,all_steps_unperformed=True,
        canonical_issuer=None,preexisting_authority_body_or_chain=None,genuine_competent_review=None,external_complete_inventory=None,
        IPD01_satisfied=False,IPD09_granted=False,request_sent=False,handoff_sent=False,IP01_completed=False)

CRITERIA = [
'Exact I291 IPD01 unit and I289 original issuer requirement preserved with I292 frozen review.',
'First legitimate context/reference/custodian/access-provenance or gap retained without preaccepted DB01/IPD/request prerequisite.',
'Eight M01-M08 cards have exact ordered topics and coverage,all material/claims/verified review null,provided/verified false.',
'M01 legitimate existing context/supply basis,not availability as access/truth or external query grant.',
'M02 canonical human/complete aliases/source links distinguished from service/Git/license/title/label/assistant/user claims,no nomination.',
'M03 complete preexisting authority bodies/all antecedents/chain provenance and scope required;missing body remains gap.',
'M03 no self-authorization/request pin/new declaration/future W02-bundle-root sole anticipatory authority or retrospective governance proof.',
'M04 exact own faculty clauses/actions/scope/limits cover I289 note/eight files/contemplated actors/channel,without assigning them.',
'Proof of faculty not exercise of grant,IPD02-12/IPD09 remain pending,no cross-scope I277 DB01-DB12/EA authority/A01 acceptance.',
'M05 competence/appointment/delegation and review own-scope sources required,strings/keys/title/PASS not competence/independence.',
'M06 source-supported validity/currentness/revocation and independent provenance,unknown required currentness defers,no host date/deadline/polling/probe proof.',
'M07 complete originals/locators/bytes/digest claims/author/provider/custody/access/all references-assumptions-units-scope/completeness,inventory unknown.',
'M07 supplied raw hash,recomputation and canonical/signature claims separated,no integrity-as-authenticity/authority or codec/crypto/signing verification.',
'M08 genuine competent eligible own-authority reviewer,exact bodies/clauses/scope/reasons/gaps/provenance required,not supplied here.',
'Same-assistant candidate/check/PASS not M08 genuine review or R08 acceptance,no automatic binding/grant/dispatch from review description.',
'Three documentary templates have exact field groups with null/list/false values,no canonical issuer/source/reviewer instantiated.',
'Five actual lists empty,no real issuer/source/review/gap/provider reason/decision fabricated.',
'Actual human/context/body/chain/faculty/validity/provenance/review/inventory unknown,null;zero received/verified counts not external source absence.',
'IPD01 not satisfied/completed,I291 unit not performed,other IPD satisfied0,grant/envíos false,SD01 active.',
'Six conditional future steps unperformed/results null,original claims/unknowns retained,no predictive evidence hash/exhaustive inventory claim.',
'Only genuinely supplied material mapped to clauses,M01-M07;no grant/actor assignment/operational verification.',
'Genuine own-scope actor reviews complete material with reasoned support/reject/defer,no assistant substitute or acceptance inferred from absence of rejection.',
'Changed source/actor/body/scope/epoch/policy/validity invalidates affected A01-A08,no overwrite/automatic supersession/transfer/rebind.',
'Legitimate lead/gap may precede issuer/DB01 approval;unknown source/faculty/currentness stops external route without global absence inference.',
'External inquiry/contact/fetch/private access/verification needs independent exact own scope/cost,not performed or authorized here.',
'Exact I289 note2505/eight839704-file raw842209 basis retained,not source authority,transport/Reader/capacity/service900 proof or quota change.',
'IPD01 not DB01 or joint IPD09 grant,EA nomination/intake/acceptance/full A01/RQ02;original RT02-RT05/criteria/exits/roles retained.',
'IPD11 own trace rule before decision,actual outcome only after authorized performed delivery,not prior-grant/prelaunch evidence;IPD12 missing bindings scope retained.',
'All18 critical boundaries/14 exclusions/current preparers preserved,no backward W02/future roster/CE10 or blanket R01/R02 condition.',
'Future private material needs own custody/content/publication scope,no auto-commit/backend/storage/Reader input or private body/credentials/transcript/log publication.',
'Both Readers/global costs/caps/guards/outputs/quotas/reserves/negative I122-CP07-E06-PJC115-R2-D5 and deferred CE12/final-route boundaries unchanged.',
'Documentary consistency/mutation PASS not independent competent review/authority;global publication exit1/same37 historical findings,no new patterns.'
]

CASES = [
('unit_source_reassigned',('unit_source','json_pointer'),'/resolution_units/1'),
('card_topic_changed',('evidence_cards',1,'topic'),'INVENTED'),('context_boundary_removed',('evidence_cards',0,'review_boundary'),'INVENTED'),
('canonical_human_material_removed',('evidence_cards',1,'required_information'),'INVENTED'),
('antecedents_removed',('evidence_cards',2,'required_information'),'INVENTED'),('retroactive_authority_allowed',('evidence_cards',2,'review_boundary'),'INVENTED'),
('exact_faculty_removed',('evidence_cards',3,'required_information'),'INVENTED'),('faculty_as_grant',('evidence_cards',3,'review_boundary'),'INVENTED'),
('competence_source_removed',('evidence_cards',4,'required_information'),'INVENTED'),('host_time_as_proof',('evidence_cards',5,'review_boundary'),'INVENTED'),
('custody_integrity_removed',('evidence_cards',6,'required_information'),'INVENTED'),('hash_as_authority',('evidence_cards',6,'review_boundary'),'INVENTED'),
('genuine_review_waived',('evidence_cards',7,'required_information'),'INVENTED'),('assistant_as_M08',('evidence_cards',7,'review_boundary'),'INVENTED'),
('material_supplied',('evidence_cards',0,'actual_supplier_claim'),{}),('card_provided',('evidence_cards',0,'provided'),True),
('issuer_claim_named',('documentary_templates','issuer_claim','canonical_human_claim'),'INVENTED'),
('source_body_invented',('documentary_templates','authority_source','body_or_immutable_locator_availability'),'INVENTED'),
('raw_hash_invented',('documentary_templates','authority_source','own_recomputed_raw_digest'),'INVENTED'),
('review_body_invented',('documentary_templates','own_review','review_body_locator_bytes_digest_provenance'),'INVENTED'),
('review_record_created',('actual_records','competent_reviews'),[{}]),('canonical_issuer_verified',('actual_state','canonical_human_issuer_or_aliases'),'INVENTED'),
('external_inventory_zero',('actual_state','actual_complete_external_source_inventory'),0),('I291_unit_performed',('actual_state','I291_unit_performed'),True),
('IPD01_satisfied',('actual_state','IPD01_satisfied'),True),('IPD09_granted',('actual_state','actual_IPD09_authority_grant'),True),
('step_completed',('future_documentary_steps',0,'performed'),True),('review_actor_substitution',('future_documentary_steps',3,'conditional_action'),'INVENTED'),
('review_scope_as_gate',('review_scope','coverage_cards_not_new_bindings_or_acceptance_gates'),False),
('external_contact_authorized',('review_scope','no_external_search_fetch_contact_private_access_or_operational_verification_authorized'),False),
('private_auto_publish',('review_scope','no_private_evidence_credentials_transcripts_logs_auto_commit_or_new_backend_Reader_input'),False),
('payload_changed',('exact_proposed_delivery_scope','totals','attachment_raw_bytes'),0),
('IPD11_outcome_created',('preserved_plan','conditional_outcome_split','actual_delivery_outcome'),{}),
('first_input_filled',('first_genuine_input','actual_input_received'),{}),('D5_closed',('current_effect','D5_closed'),True),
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
    assert len(pins)==1275;verify_blobs(pins)
    return dict(schema='d5.i294-source-reconstruction.v1',increment='I294',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,
        subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
        criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],
        current_effect={**d['current_effect'],'IPD01_issuer_preexisting_authority_candidate_documentary_reviewed':True})

def build_review(rec):
    previous=runpy.run_path(str(ROOT/PRIOR_AUDIT))
    assert previous['build_candidate']()==rd(SUBJECT)
    check=previous['build_check']();assert check==rd(PRIOR_CHECK)
    return dict(schema='d5.i294-documentary-review.v1',increment='I294',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,
        subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_EMPTY_IPD01_CANDIDATE_NOT_GENUINE_ISSUER_SOURCE_REVIEW_OR_GRANT',findings=[],
        criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1275,preserved_published_files=960,evidence_cards=8,template_groups=3,actual_record_lists=5,future_steps=6,
            inherited_rejections=len(check['rejection_checks']),additional_rejections=len(CASES)),
        inherited_I293_rejections=check['rejection_checks'],additional_I294_rejections=own_rejections(rd(SUBJECT)),
        clarifications=[
            'Exact I291 IPD01 unit/I289 issuer requirement retained. Eight cards cover genuine material and own review but are empty descriptions,not actual source/identity/authority or extra acceptance gates.',
            'M02 human/aliases cannot be inferred from account/title/license/label. M03 preserves full preexisting bodies/every applicable antecedent and independent provenance,without new declaration/retrospective authority or future W02/bundle/root as sole anticipatory base.',
            'M04 maps faculty for exact IP01 communication without exercising it or assigning actors/channel;IPD02-12 and IPD09 remain pending,no cross-scope DB01-DB12/EA authority/full A01 acceptance.',
            'M08 calls for genuinely competent own-authority scope reviewer,complete source/clauses and reasons. Same assistant candidate/check or I294 PASS is not this review,actor independence or R08 acceptance.',
            'Supplied raw hash,recomputed raw integrity and canonical/signature claims distinct,null and unverified. No availability/digest/host time as authenticity,currentness,faculty or acceptance proof.',
            'Three templates,five actual lists,all actual human/body/faculty/currentness/review/inventory values remain empty/null;counts zero measure performed work,not external absence. Six future steps unperformed and I291 unit not performed/IPD01 unsatisfied.',
            'Legitimate context/reference/gap can be proposed before DB01/IPD/request approval;no new proof-before-lead circularity. External inquiry/access/contact/verification still requires independent exact own authority/cost and is not authorized/performed.',
            'I289 payload/limits,original I291 joint decision/IPD11 conditional outcome split and full A01/reentry/negative state preserved,no automatic grant/dispatch/private-publication/backend/runtime input.',
            'I294 separately checks source mappings,card material/boundaries,template keys/emptiness,actual state,step topics and scope. I293 focused candidate/check reproduced,not historical audit mains/chains;no genuine acquisition/review from documentary publication.'],
        method=dict(separate_source_card_body_chain_faculty_competent_review_template_state_scope_checks=True,I293_candidate_and_focused_check_reproduced=True,historical_audit_mains_or_chains_rerun=False),
        current_effect=rec['current_effect'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
        limitations=['Canonical human issuer,complete preexisting authority chain,own faculty/currentness/provenance and competent review genuinely missing;IPD01/I291 unit not completed,SD01 active.',
            'No product/component execution,external search/contact/private access,crypto/enrollment/provision/configuration/probes or quota/reserve/active binding/authority/destination change.',
            'All12 IPD/A01-A08/30 gates/E01-E05/PJC115-R2/D5 pending;publication exit1/same37 historical findings,zero new configured patterns,not exhaustive security PASS.'],
        work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I294-audit.py',expected_result=STATUS,
            over400_lines_declared=True,reason='One IPD01 issuer/preexisting-source/genuine-review candidate audit with exact sources,coverage/template/state checks,pins,preservation and mutations;no PR requested.',
            runtime_harness='N/A: own documentary JSON/Git/hash/pointer/text checks and mutations plus limited stdlib publication hygiene,no runtime product/component boundary.'),
        publication=dict(commit_and_push_requested=True,publication_not_genuine_issuer_source_review_authority_grant_dispatch_or_acceptance=True))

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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published955'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)}
    assert len(preserved)==960
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published960']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),inherited_rejections=36,additional_rejections=len(CASES),input_pins=1275,preserved_published_files=960,
        publication=publication_check(),findings=[],request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
