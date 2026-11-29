#!/usr/bin/env python3
"""I298 own documentary IPD03 review; no authority/source verification or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '2d3e0e965229f98a125c4bb430da8b03049fe549'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
PLAN_REVIEW = P+'D5-I296-I295-documentary-review.json'
SUBJECT = P+'D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY-CANDIDATE.json'
PRIOR_CHECK = P+'D5-I297-preparation-check.json'
PRIOR_AUDIT = P+'D5-I297-audit.py'
PRIOR_SEAL = P+'D5-I297-integrity.json'
PRIOR_DOC = 'docs/design/D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY.md'
PRIOR_FILES = {SUBJECT,PRIOR_CHECK,PRIOR_AUDIT,PRIOR_SEAL,PRIOR_DOC}
RECON = P+'D5-I298-I297-source-reconstruction.json'
REVIEW = P+'D5-I298-I297-documentary-review.json'
AUDIT = P+'D5-I298-audit.py'
SEAL = P+'D5-I298-integrity.json'
DOC = 'docs/design/D5-I298-I297-IPD03-RECIPIENT-CONTACT-REVIEW.md'
FILES = {RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD03_CANDIDATE_REVIEW_CANONICAL_HUMANS_CONTACT_LEGITIMACY_IPD01_FACULTY_GENUINE_REVIEW_MISSING_NOT_GRANTED_NOT_ADMITTED'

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

CARD_TOPICS = ['canonical_human_recipients_and_complete_aliases','legitimate_context_knowledge_or_record_custody_function',
'own_contact_legitimacy_and_IPD01_faculty','exact_recipient_scope_channel_payload_boundary','finite_inventory_ambiguities_and_mapping_trace',
'contact_scope_validity_currentness_and_revocation','available_sources_integrity_provenance_and_custody','genuine_own_scope_human_contact_mapping_review']
CARD_WORDS = [
(['finite candidate human-recipient/complete-aliases','ambiguities,service-account distinctions','no recipient identified'],['not canonical human identity or contact legitimacy','Do not infer person or merge aliases','assign EA01/R06/R08']),
(['legitimate project/organization-context knowledge or custody','for each candidate','scope,origin and uncertainties'],['not EA01/R06/R08 appointment or evidence acceptance','may precede DB01/IPD01/request approval','do not require final authority roles']),
(['Genuine own contact-authority source/chain','exact IP01 communication to each candidate','IPD01 faculty limits','explicit contact/faculty gap'],['I293 candidate/I294 documentary review are not genuine IPD01 faculty','identity or record availability does not authorize contact','No external lookup/contact/fetch']),
(['Finite proposed candidate-human/function/legitimate-contact scope mapping','I289 note2505 bytes/eight files839704','no approved recipient list or endpoint supplied'],['IPD04 owns finite channel/endpoints/custodian evidence','IPD09 approves exact recipients jointly with channel/payload','No prior IPD09 grant']),
(['Finite inventory of genuinely supplied candidate/source links','unresolved identity/function/contact ambiguities','actual external inventory unknown'],['not external absence or complete approved roster','No predictive names/digests/unique-human counts','dedup by string','keep original claims and gaps']),
(['identity/function/contact-authority validity/currentness/revocation','consistent with IPD01','independent provenance and unknowns'],['Host time/hash/new assertion not currentness proof','no invented deadline,polling/probe','keeps IPD03 pending,not sent']),
(['complete originals/immutable locators','authors/providers/custody','own share/read provenance','all antecedents/references/assumptions/units/scope'],['Raw supplied hash,recomputed integrity and canonical/encoding/signature claims separate','not authenticity/canonical human/contact faculty','No crypto/codec','private evidence auto-publication or backend/runtime input']),
(['Genuine competent own-authority review','candidate-human/aliases/function/contact-source mappings','complete applicable bodies,IPD01 faculty match','not supplied here'],['Same-assistant candidate/PASS not genuine identity/contact review or R08 acceptance','without W02 accepted/future roster/CE10 or blanket R01/R02','Final exact approval belongs to IPD09','no automatic satisfaction/grant/contact or transfer'])]
TEMPLATE_KEYS = {
'recipient_claim':'canonical_recipient_claim complete_aliases_and_ambiguities organization_role_claim source_clause_links actual_canonical_identity_or_faculty_verified',
'contact_authority_source':'documentary_reference_id preexisting_record_title_type_and_origin_claim body_or_immutable_locator_availability raw_bytes_or_count_claim supplied_raw_digest_claim own_recomputed_raw_digest canonical_encoding_or_signature_claim author_provider_custody_provenance own_share_or_access_basis antecedent_and_assumption_inventory exact_faculty_competence_scope_clause_links validity_currentness_revocation_claim actual_authenticity_or_authority_verified',
'own_review':'reviewer_canonical_identity_and_own_authority competence_eligibility_and_scope reviewed_complete_sources_and_clauses reasoned_source_faculty_identity_currentness_conclusion gaps_contradictions_dependencies_and_changes review_body_locator_bytes_digest_provenance actual_competent_review_created'}
SCOPE_KEYS = 'coverage_cards_not_new_bindings_or_acceptance_gates unverified_lead_not_canonical_human_recipient_or_authority genuine_available_complete_sources_and_own_competent_review_required candidate_does_not_create_person_source_authority_appointment_review_or_grant evidence_sufficiency_for_IPD03_not_IPD09_authorization_or_EA_A01_acceptance actual_IPD11_outcome_not_predecision_requirement no_external_search_fetch_contact_private_access_or_operational_verification_authorized raw_integrity_canonical_signature_claims_authenticity_faculty_review_separate no_private_evidence_credentials_transcripts_logs_auto_commit_or_new_backend_Reader_input'.split()
SCOPE_KEYS.append('no_EA01_R06_R08_nomination_or_role_prerequisite_to_supply_legitimate_context')
SCOPE_KEYS.append('genuine_IPD01_faculty_and_recipient_contact_scope_match_required_before_final_IPD09_decision')
STEP_WORDS = [
['legitimately supplied','without DB01/IPD01/request already approved prerequisite','no external search/lookup/contact/fetch/private access'],
['finite candidate-human/aliases/function/source claims','do not collapse aliases/people by string','do not nominate EA01/R06/R08'],
['genuine existing context/custody evidence and own contact-faculty clauses','retain missing genuine IPD01 source/review','availability/identity not contact permission'],
['competent own-authority actor','canonical human/aliases,function,contact legitimacy','full sources and IPD01','Assistant/PASS not substitute'],
['original claims/ambiguities/conflicts/gaps/changes','Ambiguous alias,service account or unknown legitimate contact scope','no lookup/contact','automatic merge/transfer/active rebind'],
['finite candidate recipient/function/legitimate-contact mappings or explicit gap','not approved recipients yet','IPD04 channel/endpoints and IPD09 joint exact recipient/channel/payload approval stay separate']]

def inspect(d):
    resolution,request=rd(RESOLUTION_PLAN),rd(AUTH_REQUEST)
    assert d['candidate_id']=='IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY-CANDIDATE-01'
    assert d['unit_source']==pin(RESOLUTION_PLAN,'/resolution_units/2') and d['exact_unit']==resolution['resolution_units'][2]
    assert d['requirement_source']==pin(AUTH_REQUEST,'/authorization_binding_requirements/2') and d['exact_requirement']==request['authorization_binding_requirements'][2]
    assert d['latest_review']==pin(PLAN_REVIEW) and d['first_genuine_input']==resolution['first_genuine_input']
    dep=d['issuer_dependency']
    assert dep['source']==pin(RESOLUTION_PLAN,'/resolution_units/0') and dep['exact_requirement']==resolution['resolution_units'][0]
    assert dep['candidate_source']==pin(P+'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json') and dep['documentary_review_source']==pin(P+'D5-I294-I293-documentary-review.json')
    assert dep['actual_genuine_IPD01_faculty_source_or_review'] is None and dep['verified'] is False
    assert dep['candidate_or_same_assistant_review_not_authority_evidence'] is True and dep['no_dependency_approval_needed_to_supply_legitimate_lead_or_prepare_documentary_candidate'] is True
    assert d['exact_unit']['material_preparation_dependencies']==['IPD01']

    cards=d['evidence_cards'];assert len(cards)==8 and [x['id'] for x in cards]==['R%02d'%i for i in range(1,9)] and [x['topic'] for x in cards]==CARD_TOPICS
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
    assert d['actual_records']==dict(recipient_claims=[],contact_authority_sources=[],competent_reviews=[],gaps_or_changes=[],decisions=[])
    state=d['actual_state'];null_keys='context canonical_human_recipients_or_aliases contact_authority_bodies_or_context_sources independent_source_provenance_or_custodian verified_recipient_identity_or_contact_faculty verified_validity_or_revocation actual_complete_external_source_inventory actual_competent_review actual_approved_recipients_or_endpoints'.split()
    false_state='IPD03_satisfied IPD03_completed I291_unit_performed actual_IPD09_authority_grant request_sent handoff_sent'.split()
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
    assert d['current_effect']=={**rd(PLAN_REVIEW)['current_effect'],'IPD03_canonical_recipients_contact_legitimacy_candidate_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_genuine_material_acquisition_identity_faculty_review_grant_dispatch_or_acceptance'] is True
    pointers(d)
    return dict(evidence_cards=8,documentary_template_groups=3,empty_actual_record_lists=5,future_steps=6,all_steps_unperformed=True,
        canonical_human_recipients=None,contact_authority_or_context_sources=None,actual_approved_recipient_endpoint_list=None,actual_genuine_IPD01_faculty=None,genuine_competent_review=None,external_complete_inventory=None,
        IPD03_satisfied=False,IPD09_granted=False,request_sent=False,handoff_sent=False,IP01_completed=False)

CRITERIA = ['Exact I291 IPD03 unit/I289 recipients requirement and I296 continuity review retained,with dependency IPD01 only.', 'Eight local R01-R08 coverage cards empty/unprovided/unverified,not protocol roles,genuine records or new acceptance gates.', 'R01 canonical human/complete aliases/source claims separated from account/Git/key/string/title/endpoint,no person inferred or merge by string.', 'R02 existing legitimate context knowledge or record-custody function with scope/origin/unknowns,not EA01/R06/R08 appointment/acceptance.', 'Legitimate context/reference/gap may precede DB01/IPD/request approval,no final authority role prerequisite.', 'R03 genuine own contact-faculty source/chain/provenance/clauses for each exact candidate communication and IPD01 match,or explicit gap.', 'I293/I294 candidate/PASS not genuine IPD01 faculty;I296 operator review not contact authority or new IPD02 approved prerequisite.', 'Identity/availability not contact/private access permission,no lookup/contact/fetch to fill missing identities or legitimacy.', 'R04 finite proposed recipient/function/contact scope with exact I289 note/eight files and restrictions,not approved list/endpoints.', 'IPD04 retains channel/endpoints/custodian evidence and IPD09 joint exact recipient/channel/payload approval,no prior grant cycle.', 'R05 inventory covers only actually supplied candidate/source links,aliases/conflicts/gaps/completeness limits,external total unknown.', 'Empty candidate list not global absence/complete roster,no predictive names/digests/unique-human counts or categorical distinct-person rule.', 'R06 genuine identity/function/contact validity/currentness/revocation consistent with IPD01 scope,no host time/hash/new assertion/polling/probe/deadline.', 'R07 available complete originals/locators/raw claims/author/provider/custody/own access/all antecedents/references/assumptions/units/scope.', 'Raw supplied hash,recomputed integrity,canonical/signature claims separate/null,not identity/authenticity/contact faculty/currentness/acceptance proof.', 'R08 genuine competent own-authority review of finite human/aliases/function/contact mappings and complete applicable IPD01 sources/reasons required,not supplied.', 'Same assistant candidate/check/review not genuine identity/contact review,R08 acceptance or IPD01 proof;final approval remains IPD09.', 'All14 exclusions/current preparers applicable without backward W02/future roster/CE10 or blanket R01/R02,new role or final-roster requirement.', 'Three documentary templates exact/null/list/false state,no canonical recipient/contact source/reviewer instantiated.', 'Five actual lists empty,no real human/source/review/provider reason/gap/decision fabricated.', 'Actual human/aliases/context/contact bodies/faculty/currentness/provenance/review/inventory/approved recipients-endpoints unknown/null;zero activity not external absence.', 'IPD03 incomplete/unsatisfied,I291 unit unperformed,other bindings satisfied0,grant/envíos false and SD01 active.', 'Six future steps unperformed/results null,only genuine supplied claims inventoried,no operational verification or nomination.', 'Ambiguous alias/service account/unknown contact scope keeps binding pending,no lookup/contact/merge/transfer to complete it.', 'Changed source/actor/body/scope/epoch/policy/validity invalidates affected A01-A08,no overwrite/supersession/approval transfer/rebind.', 'First legitimate context/reference/custodian/access-provenance or exact gap retained before approval,external inquiry independent exact own authority/cost.', 'Issuer dependency exact I291 IPD01/I293/I294 refs,actual genuine source/review null/unverified;not preaccepted grant barrier to preparation.', 'Exact I289 note2505/eight839704-file raw842209 scope preserved,not contact authority/transport/Reader/capacity/service900 proof or quota change.', 'IPD03 not IPD01/IPD04/IPD09 grant/DB01-DB12/EA/intake/RT01/full A01/RQ02;original reentry/RT02-RT05/criteria/exits/roles retained.', 'IPD11 own trace rule before decision separate from actual later authorized-delivery outcome,no prior-grant/prelaunch event prerequisite;IPD12 gap scope retained.', 'No automatic contact/dispatch from candidate/review/material/decision,no free retry/followup/forward/extra/fetch or atomicity/durability guarantee.', 'Future private material own custody/content/publication authority,no auto-commit/backend/storage/channel/Reader input or private-body/credential/transcript/log publication.', 'Both Readers/global costs/caps/guards/outputs/quotas/reserves/negative I122-CP07-E06-PJC115-R2-D5 and deferred CE12 boundaries unchanged.', 'Documentary consistency/mutation PASS not independent competent authority review;global publication exit1/same37 historical findings,no new patterns.']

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
('recipient_claim_named',('documentary_templates','recipient_claim','canonical_recipient_claim'),'INVENTED'),
('source_body_invented',('documentary_templates','contact_authority_source','body_or_immutable_locator_availability'),'INVENTED'),
('raw_hash_invented',('documentary_templates','contact_authority_source','own_recomputed_raw_digest'),'INVENTED'),
('review_body_invented',('documentary_templates','own_review','review_body_locator_bytes_digest_provenance'),'INVENTED'),
('review_record_created',('actual_records','competent_reviews'),[{}]),('canonical_human_recipient_verified',('actual_state','canonical_human_recipients_or_aliases'),'INVENTED'),
('external_inventory_zero',('actual_state','actual_complete_external_source_inventory'),0),('I291_unit_performed',('actual_state','I291_unit_performed'),True),
('IPD03_satisfied',('actual_state','IPD03_satisfied'),True),('IPD09_granted',('actual_state','actual_IPD09_authority_grant'),True),
('step_completed',('future_documentary_steps',0,'performed'),True),('review_actor_substitution',('future_documentary_steps',3,'conditional_action'),'INVENTED'),
('review_scope_as_gate',('review_scope','coverage_cards_not_new_bindings_or_acceptance_gates'),False),
('external_contact_authorized',('review_scope','no_external_search_fetch_contact_private_access_or_operational_verification_authorized'),False),
('private_auto_publish',('review_scope','no_private_evidence_credentials_transcripts_logs_auto_commit_or_new_backend_Reader_input'),False),
('payload_changed',('exact_proposed_delivery_scope','totals','attachment_raw_bytes'),0),
('IPD11_outcome_created',('preserved_plan','conditional_outcome_split','actual_delivery_outcome'),{}),
('first_input_filled',('first_genuine_input','actual_input_received'),{}),('IPD01_dependency_verified',('issuer_dependency','verified'),True),
('IPD01_candidate_as_authority',('issuer_dependency','candidate_or_same_assistant_review_not_authority_evidence'),False),
('recipient_list_invented',('actual_state','actual_approved_recipients_or_endpoints'),['INVENTED']),
('EA_role_gate_added',('review_scope','no_EA01_R06_R08_nomination_or_role_prerequisite_to_supply_legitimate_context'),False),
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
    assert len(pins)==1295;verify_blobs(pins)
    return dict(schema='d5.i298-source-reconstruction.v1',increment='I298',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,
        subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
        criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],
        current_effect={**d['current_effect'],'IPD03_canonical_recipients_contact_legitimacy_candidate_documentary_reviewed':True})

def build_review(rec):
    previous=runpy.run_path(str(ROOT/PRIOR_AUDIT))
    assert previous['build_candidate']()==rd(SUBJECT)
    check=previous['build_check']();assert check==rd(PRIOR_CHECK)
    return dict(schema='d5.i298-documentary-review.v1',increment='I298',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,
        subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_EMPTY_HUMAN_RECIPIENT_CONTACT_MAPPING_CANDIDATE_NOT_APPROVAL_OR_CONTACT_PERMISSION',findings=[],
        criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1295,preserved_published_files=980,evidence_cards=8,template_groups=3,actual_record_lists=5,future_steps=6,
            inherited_rejections=len(check['rejection_checks']),additional_rejections=len(CASES)),
        inherited_I297_rejections=check['rejection_checks'],additional_I298_rejections=own_rejections(rd(SUBJECT)),
        clarifications=[
            'Exact IPD03 unit/requirement and sole material dependency IPD01 preserved. Eight local coverage cards R01-R08 do not assign protocol roles or people;no canonical humans,aliases,function/contact sources or approved endpoint list supplied.',
            'Canonical human identity,legitimate context/custody function and own faculty to contact are separate source-supported facts. Account/Git/endpoint/title/string not identity or permission;equal aliases cannot silently merge people or prove unique-human count.',
            'Legitimate context/reference/gap can be supplied before DB01/IPD/request approval without final authority roles. I293/I294 documentary IPD01 basis and I296 operator review do not supply genuine faculty or add an IPD02 approved prerequisite.',
            'IPD04 owns finite channel/endpoints/custodian evidence;IPD09 approves exact recipients jointly with channel/payload. Candidate mapping does not require prior IPD09 grant or lookup/contact of proposed people and does not create recipient approval.',
            'Three templates/five lists and all actual humans/contact bodies/faculty/currentness/review/inventory/approved recipients remain empty/null;zero received activity not external absence or complete roster. Six steps unperformed,IPD03 unsatisfied and I291 unit not performed.',
            'Own competent review of complete applicable identity/function/contact/IPD01 sources,scope/currentness and reasons still missing. Same assistant candidate/check/I298 PASS not genuine review,actor independence or R08 acceptance.',
            'Exact I289 scope/limits,original I291 joint decision/IPD11 conditional split/reentry/full A01/negative state preserved,no auto-contact/grant/dispatch/private publication/backend/runtime input. External inquiry still independent exact own authority/cost.',
            'I298 separately checks exact source mappings,card material/contact boundaries,template keys/state,IPD01 gap,step topics and scope. I297 focused candidate/check reproduced,not historical audit mains/chains. Documentary publication does not receive evidence or close D5.'],
        method=dict(separate_canonical_human_function_contact_legitimacy_IPD01_dependency_IPD04_IPD09_scope_checks=True,I297_candidate_and_focused_check_reproduced=True,historical_audit_mains_or_chains_rerun=False),
        current_effect=rec['current_effect'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
        limitations=['No genuine canonical recipients/context-custody function/contact faculty/currentness/IPD01 source/competent review;IPD03/I291 unit pending,SD01 active.',
            'No product/component execution,external search/contact/private access,crypto/enrollment/provision/configuration/probes or quota/reserve/active binding/authority/destination change.',
            'All12 IPD/A01-A08/30 gates/E01-E05/PJC115-R2/D5 pending;publication exit1/same37 historical findings,zero new configured patterns,not exhaustive security PASS.'],
        work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I298-audit.py',expected_result=STATUS,
            over400_lines_declared=True,reason='One IPD03 canonical-recipient/contact-legitimacy review with exact sources,coverage/template/dependency checks,pins,preservation and mutations;no PR requested.',
            runtime_harness='N/A: own documentary JSON/Git/hash/pointer/text checks and mutations plus limited stdlib publication hygiene,no runtime product/component boundary.'),
        publication=dict(commit_and_push_requested=True,publication_not_genuine_identity_contact_legitimacy_review_grant_dispatch_or_acceptance=True))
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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published975'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)}
    assert len(preserved)==980
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published980']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),inherited_rejections=40,additional_rejections=len(CASES),input_pins=1295,preserved_published_files=980,
        publication=publication_check(),findings=[],request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
