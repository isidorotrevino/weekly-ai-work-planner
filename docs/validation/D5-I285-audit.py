#!/usr/bin/env python3
"""I285 own empty documentary reception package, no product or external action."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '3426210a70735ca29aa770fa6f8b0c6779cb28f2'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
REQUEST = P+'D5-I283-IP01-CONTEXT-AUTHORITY-REFERENCES-REQUEST.json'
REVIEW = P+'D5-I284-I283-documentary-review.json'
PRIOR_SEAL = P+'D5-I284-integrity.json'
PRIOR_FILES = {REVIEW,PRIOR_SEAL,P+'D5-I284-I283-source-reconstruction.json',P+'D5-I284-audit.py','docs/design/D5-I284-I283-IP01-REQUEST-REVIEW.md'}
CANDIDATE = P+'D5-I285-IP01-CONTEXT-REFERENCES-RECEPTION-PACKAGE.json'
CHECK = P+'D5-I285-preparation-check.json'
AUDIT = P+'D5-I285-audit.py'
SEAL = P+'D5-I285-integrity.json'
DOC = 'docs/design/D5-I285-IP01-CONTEXT-REFERENCES-RECEPTION-PACKAGE.md'
FILES = {CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IP01_EMPTY_CONTEXT_REFERENCE_RECEPTION_PACKAGE_PREPARED_NOT_RECEIVED_NOT_ADMITTED'

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path,pointer=''):
    return dict(path=path,sha256=sha(path),json_pointer=pointer)

def build_candidate():
    request,plan,review=rd(REQUEST),rd(PLAN),rd(REVIEW)
    fields=[]
    for row in request['response_fields']:
        fields.append(dict(id=row['id'],source_minimal_field=row['source_minimal_field'],prompt=row['prompt'],
            selected_response_option=None,provider_claimed_value=None,provider_claimed_reason_or_unknown=None,
            supplied_reference_ids=[],source_or_access_verified=False,actual_context_received=False))
    return dict(schema='d5.i285-ip01-context-reference-reception-package.v1',increment='I285',date='2026-11-28',timezone='Europe/Madrid',base_commit=BASE,
        package_id='DB01-IP01-CONTEXT-REFERENCES-RECEPTION-CANDIDATE-01',status=STATUS,
        request_source=pin(REQUEST),latest_review=pin(REVIEW),IP01_source=pin(PLAN,'/identification_steps/0'),exact_IP01=plan['identification_steps'][0],
        first_input_source=pin(PLAN,'/first_human_input'),exact_first_input=plan['first_human_input'],
        reentry_source=pin(PLAN,'/required_reentry_material'),exact_reentry=plan['required_reentry_material'],
        input_pins={**rd(P+'D5-I284-I283-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},
        request_text_identity=dict(source=pin(REQUEST,'/draft'),exact_requirement=request['draft']),
        field_templates=fields,response_options=request['response_options'],
        unreceived_is_not_provider_UNKNOWN_or_NOT_AVAILABLE=True,
        record_templates=dict(
            contribution=dict(documentary_local_id=None,request_field_ids=[],provider_claimed_identity_or_role=None,
                actual_canonical_provider_verified=False,provider_own_provenance_or_supply_basis_claim=None,
                supplied_at_claim_and_time_provenance=None,receiver_or_custodian=None,legitimate_share_scope_claim=None,
                original_claim_or_reference_locator=None,original_material_availability=None),
            reference=dict(documentary_local_id=None,linked_field_ids=[],linked_contribution_ids=[],existing_record_title_or_type_claim=None,
                existing_locator_or_custodian_function_claim=None,availability_or_access_limit_claim=None,
                author_provider_custody_provenance_claim=None,complete_body_and_antecedent_inventory=None,
                provider_raw_byte_count_claim=None,provider_raw_digest_claim=None,own_raw_byte_count_or_digest_recomputed=None,
                canonical_encoding_or_signature_claim=None,actual_crypto_or_authenticity_verified=False,
                asserted_faculty_clause_actions_scope_claim=None,validity_currentness_revocation_claim=None,
                unknowns_conflicting_claims_and_dependencies=None,own_access_or_further_inquiry_basis_claim=None),
            gap_or_change=dict(documentary_local_id=None,affected_field_reference_or_claim=None,provider_missing_unknown_or_unavailable_reason=None,
                prior_and_new_claims_separately=None,contradiction_or_supersession_claim=None,affected_A01_A08_or_review_dependencies=None,
                separate_work_authority_cost_scope_needed=None,actual_competent_disposition=None)),
        actual_records=dict(contributions=[],references=[],gaps_or_changes=[],reviews_or_decisions=[]),
        inventory=dict(actual_contributions_received=0,actual_references_received=0,actual_genuine_sources_verified=0,
            external_complete_reference_or_body_inventory=None,canonical_issuer_or_authority_source=None,actual_context_response=None),
        reception_controls=dict(
            document_templates_only_not_live_intake_or_receipt=True,
            legitimately_supplied_existing_lead_or_gap_can_be_proposed_before_DB01_accepted=True,
            no_need_to_identify_or_accept_issuer_before_supplying_unverified_context=True,
            provider_claim_separate_from_verified_fact=True,reference_ids_are_documentary_not_runtime_bindings=True,
            raw_integrity_not_authenticity_authority_currentness_independence_or_acceptance=True,
            raw_claim_recomputed_hash_canonical_encoding_signature_claims_separate=True,
            no_crypto_codec_signing_keygen_operational_verification_authorized=True,
            no_private_body_credentials_or_personal_evidence_auto_publish=True,
            future_custody_or_publication_own_authority_scope_required=True,
            no_backend_storage_path_channel_endpoint_service_or_Reader_input_selected=True,
            unknown_inventory_not_zero_and_no_fit_or_capacity_claim=True,
            no_overwrite_original_claims_or_automatic_supersession_acceptance=True),
        access_controls=copy.deepcopy(plan['route_controls']),
        future_steps=[dict(id='RP%02d'%(i+1),action=action,performed=False) for i,action in enumerate([
            'If legitimate existing context/reference or explicit gap is supplied,annotate its own provenance/share/access limits without requiring DB01 already accepted; do not contact/fetch or invent missing material.',
            'Keep original supplier claims/references and field links distinct from verified facts; no claim of authentic receipt,canonical identity or authority from a documentary annotation.',
            'Record supplied availability/locators/custodian/clauses/antecedents and unknowns without dereferencing private/external sources; any further inquiry or verification requires separate independent exact own authority and cost scope.',
            'Keep missing/unknown/unavailable/conflicting/changed claims with their original provenance; do not overwrite or infer global absence. Changes invalidate affected A01-A08 reviews before progress,no automatic transfer.',
            'Assess only whether the existing IP01 expected context/reference/provenance result or exact gap is genuinely available under own scope; this packet does not complete IP01 or start IP02 automatically.',
            'Keep all five DB01 genuine reentry groups and later competent review separate; no DB01/DB02-DB12 grant,RT01/A01 acceptance,RQ02 or D5 release from context reception.'])],
        transition=dict(package_prepared=True,actual_receiving_or_processing_performed=False,IP01_performed=False,IP01_completed=False,IP02_started=False,
            DB01_satisfied=False,SD01_active=True,actual_competent_review=None,actual_intake_or_delivery_permission=None,
            request_sent=False,actual_contact_or_response_fetch=False,actual_receipt_created=False,
            no_new_acceptance_lot_RT_or_prelaunch_condition=True),
        preserved_delivery=copy.deepcopy(request['delivery']),preserved_request_stop_rules=copy.deepcopy(request['stop_rules']),
        preserved_critical_boundaries=copy.deepcopy(plan['critical_boundaries']),inherited_boundaries=copy.deepcopy(plan['inherited_boundaries']),
        current_effect={**review['current_effect'],'IP01_empty_context_reference_reception_package_documentary_prepared':True},
        producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),
        publication=dict(commit_and_push_requested=True,publication_not_reception_contact_source_acquisition_authority_grant_or_acceptance=True))

def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary preparation contract'
    assert len(d['field_templates'])==5 and len(d['future_steps'])==6 and len(d['preserved_critical_boundaries'])==18
    assert len(d['input_pins'])==1230 and len(d['exact_reentry']['exact_requirement']['required_information'])==5
    assert all(v==[] for v in d['actual_records'].values())
    assert all(row['selected_response_option'] is None for row in d['field_templates'])
    assert all(row['performed'] is False for row in d['future_steps'])

CASES = [
('field_removed',('field_templates',),[]),('provider_value_filled',('field_templates',0,'provider_claimed_value'),'UNVERIFIED_LABEL'),
('unknown_preselected',('field_templates',0,'selected_response_option'),'UNKNOWN'),('reference_invented',('field_templates',1,'supplied_reference_ids'),['UNVERIFIED_LABEL']),
('access_verified',('field_templates',2,'source_or_access_verified'),True),('canonical_provider_verified',('record_templates','contribution','actual_canonical_provider_verified'),True),
('source_body_invented',('record_templates','reference','complete_body_and_antecedent_inventory'),[]),('hash_as_verified',('record_templates','reference','actual_crypto_or_authenticity_verified'),True),
('contribution_instantiated',('actual_records','contributions'),[{}]),('reference_instantiated',('actual_records','references'),[{}]),
('review_instantiated',('actual_records','reviews_or_decisions'),[{}]),('gap_invented',('actual_records','gaps_or_changes'),[{}]),
('external_inventory_as_zero',('inventory','external_complete_reference_or_body_inventory'),0),('issuer_invented',('inventory','canonical_issuer_or_authority_source'),'UNVERIFIED_LABEL'),
('circular_DB01_gate',('reception_controls','legitimately_supplied_existing_lead_or_gap_can_be_proposed_before_DB01_accepted'),False),
('claims_as_facts',('reception_controls','provider_claim_separate_from_verified_fact'),False),('digest_as_authority',('reception_controls','raw_integrity_not_authenticity_authority_currentness_independence_or_acceptance'),False),
('private_data_auto_publish',('reception_controls','no_private_body_credentials_or_personal_evidence_auto_publish'),False),
('backend_selected',('reception_controls','no_backend_storage_path_channel_endpoint_service_or_Reader_input_selected'),False),
('originals_overwritten',('reception_controls','no_overwrite_original_claims_or_automatic_supersession_acceptance'),False),
('inquiry_without_authority',('access_controls','external_lookup_or_inquiry_requires_its_own_independent_exact_access_contact_authority_not_missing_DB01_or_I277_grant'),False),
('step_performed',('future_steps',0,'performed'),True),('IP01_completed',('transition','IP01_completed'),True),
('IP02_started',('transition','IP02_started'),True),('DB01_satisfied',('transition','DB01_satisfied'),True),
('receipt_created',('transition','actual_receipt_created'),True),('request_sent',('preserved_delivery','sent'),True),
('reentry_removed',('exact_reentry',),{}),('D5_closed',('current_effect','D5_closed'),True),
('assistant_as_authority',('producer','competent_authority_review'),True)]

def build_check():
    d=rd(CANDIDATE);inspect(d);results=[]
    for name,path,value in CASES:
        mutant=copy.deepcopy(d);node=mutant
        for key in path[:-1]:node=node[key]
        node[path[-1]]=value
        try:inspect(mutant)
        except AssertionError:results.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return dict(schema='d5.i285-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),
        checks=['Exact IP01/first-input/reentry and I283 request/delivery/stop rules retained with latest I284 review.',
            'Five unfilled field templates,three non-instantiated record descriptions,four empty actual-record lists and six unperformed future steps.',
            'No response option preselected;no response/reference/canonical human/body/digest/own review fabricated;external inventory unknown.',
            'Legitimate supplied context/gap allowed before DB01 accepted;separate external inquiry own-authority route unchanged.',
            'Claims/raw integrity/canonical/signature/authenticity/authority/acceptance distinct,no operative verification here.',
            'No automatic publication/private body/storage/backend/new Reader input/receipt/live intake or contact permission.',
            'IP01/IP02/DB01/SD01/current negative state preserved,no new lot/RT/prelaunch acceptance condition.',
            '1230 base-pinned inputs and915 published files preserved,no historical audit mains/chains rerun.'],
        counts=dict(fields=5,record_template_groups=3,actual_record_lists=4,future_steps=6,reentry_groups=5,critical_boundaries=18,input_pins=1230,preserved_published_files=915),
        rejection_checks=results,current_effect=d['current_effect'],
        limitations=['Exact-template comparison and mutations check preparation consistency,not an independent semantic or competent authority review.',
            'No genuine response/material obtained,issuer identified,source verified,receipt/authority/acceptance created;no context processing performed.',
            'Publication checker remains exit1/same37 historical findings;zero new configured patterns,not global or exhaustive security PASS.'],
        runtime_harness='N/A: own documentary JSON/Git/hash/text checks and mutations;no runtime product/component boundary.',
        rollback_files=sorted(FILES),over400_lines_declared=True,
        overage_reason='Single empty IP01 reception-package work unit with exact sources,pins,negative state,preservation and documentary checks;no PR requested.')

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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published910'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==915
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published915']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,fields=5,record_templates=3,actual_records=0,future_steps=6,rejections=len(CASES),input_pins=1230,preserved_published_files=915,
        publication=publication_check(),request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
