#!/usr/bin/env python3
"""I286 documentary IP01 reception-package review; no target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'a468437bf16b57e18b2af285cf52cd216cb11e7c'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
REQUEST = P+'D5-I283-IP01-CONTEXT-AUTHORITY-REFERENCES-REQUEST.json'
PLAN_REVIEW = P+'D5-I284-I283-documentary-review.json'
SUBJECT = P+'D5-I285-IP01-CONTEXT-REFERENCES-RECEPTION-PACKAGE.json'
PRIOR_CHECK = P+'D5-I285-preparation-check.json'
PRIOR_AUDIT = P+'D5-I285-audit.py'
PRIOR_SEAL = P+'D5-I285-integrity.json'
PRIOR_DOC = 'docs/design/D5-I285-IP01-CONTEXT-REFERENCES-RECEPTION-PACKAGE.md'
PRIOR_FILES = {SUBJECT,PRIOR_CHECK,PRIOR_AUDIT,PRIOR_SEAL,PRIOR_DOC}
RECON = P+'D5-I286-I285-source-reconstruction.json'
REVIEW = P+'D5-I286-I285-documentary-review.json'
AUDIT = P+'D5-I286-audit.py'
SEAL = P+'D5-I286-integrity.json'
DOC = 'docs/design/D5-I286-I285-IP01-RECEPTION-PACKAGE-REVIEW.md'
FILES = {RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IP01_EMPTY_RECEPTION_PACKAGE_REVIEW_CONTEXT_REFERENCES_NOT_AUTHORITY_NOT_ADMITTED'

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

TEMPLATE_KEYS = {
'contribution': 'documentary_local_id request_field_ids provider_claimed_identity_or_role actual_canonical_provider_verified provider_own_provenance_or_supply_basis_claim supplied_at_claim_and_time_provenance receiver_or_custodian legitimate_share_scope_claim original_claim_or_reference_locator original_material_availability',
'reference': 'documentary_local_id linked_field_ids linked_contribution_ids existing_record_title_or_type_claim existing_locator_or_custodian_function_claim availability_or_access_limit_claim author_provider_custody_provenance_claim complete_body_and_antecedent_inventory provider_raw_byte_count_claim provider_raw_digest_claim own_raw_byte_count_or_digest_recomputed canonical_encoding_or_signature_claim actual_crypto_or_authenticity_verified asserted_faculty_clause_actions_scope_claim validity_currentness_revocation_claim unknowns_conflicting_claims_and_dependencies own_access_or_further_inquiry_basis_claim',
'gap_or_change': 'documentary_local_id affected_field_reference_or_claim provider_missing_unknown_or_unavailable_reason prior_and_new_claims_separately contradiction_or_supersession_claim affected_A01_A08_or_review_dependencies separate_work_authority_cost_scope_needed actual_competent_disposition'}
CONTROL_KEYS = 'document_templates_only_not_live_intake_or_receipt legitimately_supplied_existing_lead_or_gap_can_be_proposed_before_DB01_accepted no_need_to_identify_or_accept_issuer_before_supplying_unverified_context provider_claim_separate_from_verified_fact reference_ids_are_documentary_not_runtime_bindings raw_integrity_not_authenticity_authority_currentness_independence_or_acceptance raw_claim_recomputed_hash_canonical_encoding_signature_claims_separate no_crypto_codec_signing_keygen_operational_verification_authorized no_private_body_credentials_or_personal_evidence_auto_publish future_custody_or_publication_own_authority_scope_required no_backend_storage_path_channel_endpoint_service_or_Reader_input_selected unknown_inventory_not_zero_and_no_fit_or_capacity_claim no_overwrite_original_claims_or_automatic_supersession_acceptance'.split()
STEP_TOPICS = [
['legitimate existing context/reference or explicit gap','without requiring DB01 already accepted','do not contact/fetch'],
['original supplier claims/references','distinct from verified facts','no claim of authentic receipt'],
['without dereferencing private/external sources','separate independent exact own authority and cost scope'],
['missing/unknown/unavailable/conflicting/changed','do not overwrite or infer global absence','invalidate affected A01-A08','no automatic transfer'],
['existing IP01 expected context/reference/provenance result or exact gap','does not complete IP01 or start IP02 automatically'],
['five DB01 genuine reentry groups','competent review separate','no DB01/DB02-DB12 grant,RT01/A01 acceptance,RQ02 or D5 release']]

def inspect(d):
    plan,request=rd(PLAN),rd(REQUEST)
    assert d['package_id']=='DB01-IP01-CONTEXT-REFERENCES-RECEPTION-CANDIDATE-01'
    assert d['request_source']==pin(REQUEST) and d['latest_review']==pin(PLAN_REVIEW)
    for ref,key,pointer in [('IP01_source','exact_IP01','/identification_steps/0'),('first_input_source','exact_first_input','/first_human_input'),('reentry_source','exact_reentry','/required_reentry_material')]:
        assert d[ref]==pin(PLAN,pointer) and d[key]==fragment(d[ref]),key
    identity=d['request_text_identity'];assert identity['source']==pin(REQUEST,'/draft') and identity['exact_requirement']==request['draft']
    text=identity['exact_requirement']['text'];assert len(text.encode())==2551 and hashlib.sha256(text.encode()).hexdigest()==identity['exact_requirement']['sha256']
    fields=d['field_templates'];assert len(fields)==5
    for row,source in zip(fields,request['response_fields']):
        assert all(row[key]==source[key] for key in ['id','source_minimal_field','prompt'])
        assert all(row[key] is None for key in ['selected_response_option','provider_claimed_value','provider_claimed_reason_or_unknown'])
        assert row['supplied_reference_ids']==[] and row['source_or_access_verified'] is False and row['actual_context_received'] is False
    assert d['response_options']==request['response_options']==['REFERENCE_AVAILABLE','UNKNOWN','NOT_AVAILABLE']
    assert d['unreceived_is_not_provider_UNKNOWN_or_NOT_AVAILABLE'] is True
    templates=d['record_templates'];assert set(templates)==set(TEMPLATE_KEYS)
    list_keys={'request_field_ids','linked_field_ids','linked_contribution_ids'}
    false_keys={'actual_canonical_provider_verified','actual_crypto_or_authenticity_verified'}
    for group,keys in TEMPLATE_KEYS.items():
        assert set(templates[group])==set(keys.split()),group
        for key,value in templates[group].items():
            if key in list_keys:assert value==[],key
            elif key in false_keys:assert value is False,key
            else:assert value is None,key
    assert d['actual_records']==dict(contributions=[],references=[],gaps_or_changes=[],reviews_or_decisions=[])
    inv=d['inventory'];assert set(inv)=={'actual_contributions_received','actual_references_received','actual_genuine_sources_verified','external_complete_reference_or_body_inventory','canonical_issuer_or_authority_source','actual_context_response'}
    for key,value in inv.items():
        if key in ['actual_contributions_received','actual_references_received','actual_genuine_sources_verified']:assert type(value) is int and value==0,key
        else:assert value is None,key
    controls=d['reception_controls'];assert set(controls)==set(CONTROL_KEYS) and all(controls[k] is True for k in CONTROL_KEYS)
    assert d['access_controls']==plan['route_controls']
    steps=d['future_steps'];assert len(steps)==6 and [x['id'] for x in steps]==['RP%02d'%i for i in range(1,7)]
    for row,words in zip(steps,STEP_TOPICS):
        assert row['performed'] is False and all(word in row['action'] for word in words),row['id']
    transition=d['transition']
    assert transition['package_prepared'] is True and transition['SD01_active'] is True and transition['no_new_acceptance_lot_RT_or_prelaunch_condition'] is True
    assert all(transition[k] is False for k in ['actual_receiving_or_processing_performed','IP01_performed','IP01_completed','IP02_started','DB01_satisfied','request_sent','actual_contact_or_response_fetch','actual_receipt_created'])
    assert transition['actual_competent_review'] is None and transition['actual_intake_or_delivery_permission'] is None
    assert d['preserved_delivery']==request['delivery'] and d['preserved_request_stop_rules']==request['stop_rules']
    assert d['preserved_critical_boundaries']==plan['critical_boundaries'] and len(d['preserved_critical_boundaries'])==18
    assert d['inherited_boundaries']==plan['inherited_boundaries']
    assert d['current_effect']=={**rd(PLAN_REVIEW)['current_effect'],'IP01_empty_context_reference_reception_package_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_reception_contact_source_acquisition_authority_grant_or_acceptance'] is True
    pointers(d)
    return dict(fields=5,record_template_groups=3,actual_record_lists=4,actual_records=0,future_steps=6,reentry_groups=5,
        unreceived_not_unknown_response=True,provider_claim_not_verified_fact=True,raw_hash_not_authority=True,
        legitimate_existing_leads_before_DB01_accepted=True,external_inquiry_separate_own_authority=True,
        external_inventory=None,actual_context=None,actual_genuine_issuer_or_source=None,request_sent=False,IP01_completed=False)

CRITERIA = [
'Exact IP01/first-input/reentry I281 and I283 request with I284 review retained.',
'Five fields preserve IDs,mappings and prompts,with null values/reasons/selections,no invented response or reference.',
'Unreceived differs from genuinely declared UNKNOWN/NOT_AVAILABLE;available/unknown/unavailable options retained.',
'F01/F02 request context or preexisting record/custodian function without organization/person/appointment invented.',
'F03/F04/F05 retain access/provenance,possible documentary-contact faculty clauses and known gaps/currentness/inquiry basis.',
'Existing legitimately supplied lead or gap may be proposed before DB01 accepted,no canonical issuer/full proof entry prerequisite.',
'Three forms are descriptive null/empty templates,not instances of evidence/identity/authority/receipt.',
'Contribution fields retain provider claim,own supply provenance,time provenance,custodian,share scope and originals without verified provider.',
'Reference fields retain availability/access limits,author/provider/custody,body/antecedents,clauses/scope/currentness/revocation/dependencies.',
'Raw byte/digest claims,recomputed values and canonical/signature claims remain separate/null;no positive verification from hashes.',
'Gap/change form retains original/new claims,contradictions,affected reviews,own work/authority/cost scope without competent disposition invented.',
'Four actual-record lists empty,zero received/verified counts measure performed work,external complete inventory unknown not zero.',
'Provider assertions and document IDs not verified facts,canonical identity,active bindings or authority decisions.',
'No live intake,receipt,operational custody/ledger/persistence,backend/storage/path/channel/endpoint/service/Reader input selected.',
'Future private material needs own custody/publication authority and content review,no automatic Git publication/credentials/private bodies.',
'External lookup/contact/private access needs separate independent exact own authority/cost scope,no borrowing missing DB01/I277 grant.',
'Six conditional RP steps unperformed;context annotation does not execute inquiry or establish authentic receipt.',
'Original claims preserved,missing/unknown/unavailable/conflicting states not overwritten or global absence inference.',
'Changes invalidate affected A01-A08 before progress,no automatic proof/approval/acceptance transfer or supersession.',
'Future IP01 material-result/gap assessment distinct from DB01 proof;packet completes neither IP01 nor IP02 automatically.',
'Five context fields distinct from five genuine DB01 reentry groups;complete authentic bodies/identity/faculty/currentness/review deferred.',
'SD01 active;no context received,issuer/source verified,authority/receipt/competent review created;IP01/DB01 pending.',
'I283 sender/recipient/channel/deadline/decision remain null,not sent/not authorized,no attempts/attachments or follow-up/fetch route.',
'I277 exact payload/extract/six files/single-attempt limits unchanged;no new grant/delivery route.',
'DB01 alone not DB02-DB12,EA authority,RT01/full A01 acceptance or RQ02;original RT02-RT05/criteria/exits/roles preserved.',
'All18 critical boundaries/inherited state and14 exclusions/preparers retained,no backward W02/future roster/CE10 or blanket R01/R02 gate.',
'No new lot/RT/acceptance/prelaunch condition from templates/context reception or final E06/Q/root/claim/spawn/receipt events.',
'Both Readers/global work/caps/guards/outputs/quotas/reserves intact,no free inputs or capacity/service/900 fit claim.',
'CE12 private deferred;claim not own precondition,no free retry;I122 NOT_ADMITTED/CP07 false/E06 NOT_RUN/PJC115-R2 disabled/D5 open.',
'Own consistency/mutation PASS/publication not actor-independent genuine review or authority;global publication exit1/same37 baseline,no new patterns.'
]

CASES = [
('IP01_reassigned',('IP01_source','json_pointer'),'/identification_steps/1'),
('field_mapping_changed',('field_templates',0,'source_minimal_field'),'INVENTED'),
('unknown_preselected',('field_templates',0,'selected_response_option'),'UNKNOWN'),
('response_received',('field_templates',0,'actual_context_received'),True),
('unreceived_as_unknown',('unreceived_is_not_provider_UNKNOWN_or_NOT_AVAILABLE',),False),
('contribution_provenance_removed',('record_templates','contribution'),{}),
('provider_canonical',('record_templates','contribution','actual_canonical_provider_verified'),True),
('reference_claim_invented',('record_templates','reference','asserted_faculty_clause_actions_scope_claim'),'INVENTED'),
('raw_digest_invented',('record_templates','reference','provider_raw_digest_claim'),'INVENTED'),
('raw_hash_recomputed',('record_templates','reference','own_raw_byte_count_or_digest_recomputed'),'INVENTED'),
('signature_verified',('record_templates','reference','actual_crypto_or_authenticity_verified'),True),
('gap_competent_disposition',('record_templates','gap_or_change','actual_competent_disposition'),{}),
('actual_review_created',('actual_records','reviews_or_decisions'),[{}]),
('external_inventory_zero',('inventory','external_complete_reference_or_body_inventory'),0),
('need_issuer_before_context',('reception_controls','no_need_to_identify_or_accept_issuer_before_supplying_unverified_context'),False),
('hash_as_authority',('reception_controls','raw_integrity_not_authenticity_authority_currentness_independence_or_acceptance'),False),
('private_auto_publish',('reception_controls','future_custody_or_publication_own_authority_scope_required'),False),
('runtime_input_added',('reception_controls','no_backend_storage_path_channel_endpoint_service_or_Reader_input_selected'),False),
('inquiry_base_waived',('access_controls','no_independent_access_or_inquiry_basis_means_stop_external_route_and_seek_locally_supplied_existing_reference'),False),
('step_as_performed',('future_steps',0,'performed'),True),
('cost_authority_removed',('future_steps',2,'action'),'INVENTED'),
('changes_overwritten',('future_steps',3,'action'),'INVENTED'),
('IP01_auto_complete',('future_steps',4,'action'),'INVENTED'),
('live_processing_performed',('transition','actual_receiving_or_processing_performed'),True),
('receipt_created',('transition','actual_receipt_created'),True),
('IP02_started',('transition','IP02_started'),True),
('DB01_satisfied',('transition','DB01_satisfied'),True),
('delivery_granted',('preserved_delivery','authorized'),True),
('boundary_removed',('preserved_critical_boundaries',),{}),
('D5_closed',('current_effect','D5_closed'),True)]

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
    assert len(pins)==1235;verify_blobs(pins)
    return dict(schema='d5.i286-source-reconstruction.v1',increment='I286',date='2026-11-28',timezone='Europe/Madrid',base_commit=BASE,
        subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
        criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],
        current_effect={**d['current_effect'],'IP01_empty_context_reference_reception_package_documentary_reviewed':True})

def build_review(rec):
    previous=runpy.run_path(str(ROOT/PRIOR_AUDIT))
    assert previous['build_candidate']()==rd(SUBJECT)
    check=previous['build_check']();assert check==rd(PRIOR_CHECK)
    return dict(schema='d5.i286-documentary-review.v1',increment='I286',date='2026-11-28',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,
        subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_EMPTY_CONTEXT_REFERENCE_TEMPLATES_NOT_GENUINE_RECEPTION_AUTHORITY_OR_ACCEPTANCE',findings=[],
        criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1235,preserved_published_files=920,fields=5,record_template_groups=3,actual_record_lists=4,actual_records=0,future_steps=6,reentry_groups=5,critical_boundaries=18,
            inherited_rejections=len(check['rejection_checks']),additional_rejections=len(CASES)),
        inherited_I285_rejections=check['rejection_checks'],additional_I286_rejections=own_rejections(rd(SUBJECT)),
        clarifications=[
            'No response is selected or received. Null unreceived is not a provider UNKNOWN/NOT_AVAILABLE assertion;zero documentary processing counts do not make the external body inventory known/zero.',
            'Five context fields preserve IP01/I283 mappings. Legitimately supplied reference/context/gap can be proposed without DB01 already accepted;this does not establish provider identity,own access faculty or genuine reentry sufficiency.',
            'Three templates describe claims/provenance/reference/change links,not actual records or an operational intake/receipt. Four actual lists remain empty;no provider/custodian/time/source/digest/review invented.',
            'Raw claims,recomputed integrity and canonical/signature claims stay distinct and null. A hash cannot replace authentic complete bodies/antecedents,faculty,currentness,scope,independence or competent own review.',
            'Six steps only describe conditional future annotation and scoped IP01 material-result/gap assessment. They do not demand DB01 full proof to report context and do not automatically complete IP01,start IP02 or satisfy DB01.',
            'External inquiry remains separately authorized under own independent exact scope/cost. No contact/fetch/private access,channel/backend/storage/runtime input selected or automatic private evidence publication.',
            'Originals/conflicts/changes preserved;affected A01-A08 need fresh review before progress,no automatic supersession/transfer/active rebind. I277/I283 delivery limits and original DB01/full A01 requirements unchanged.',
            'I286 checks mappings,template key groups and emptiness,claim distinctions,step topics,transitions and sources separately from producer equality;I285 focused preparation check reproduced,not historical audit mains/chains.',
            'Same assistant/chat remains preparer/reviewer,not actor independence,genuine competent authority review or R08 acceptance. Documentary PASS and publication do not create evidence or close D5.'],
        method=dict(separate_source_mapping_template_claim_step_transition_checks=True,I285_candidate_and_focused_check_reproduced=True,historical_audit_mains_or_chains_rerun=False),
        current_effect=rec['current_effect'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
        limitations=['No genuine context/reference/issuer/authority body/access/contact permission/review acquired;IP01/DB01 pending and SD01 active.',
            'No product/component execution,external search/contact/private access,crypto/enrollment/provision/configuration/probes or quota/reserve/active binding/authority/destination change.',
            'A01-A08,30 gates,E01-E05,PJC115-R2/D5 remain open;global publication still exit1/same37 historical findings,zero new configured patterns,not exhaustive security PASS.'],
        work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I286-audit.py',expected_result=STATUS,
            over400_lines_declared=True,reason='One empty IP01 reception-package review with source reconstruction,pins,negative state,mutation checks and preservation;no PR requested.',
            runtime_harness='N/A: own documentary JSON/Git/hash/pointer/text checks and mutations plus limited stdlib publication hygiene,no runtime product/component boundary.'),
        publication=dict(commit_and_push_requested=True,publication_not_reception_contact_authority_dispatch_genuine_evidence_acceptance_or_D5_closure=True))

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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published915'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)}
    assert len(preserved)==920
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published920']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),inherited_rejections=30,additional_rejections=len(CASES),input_pins=1235,preserved_published_files=920,
        publication=publication_check(),findings=[],request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
