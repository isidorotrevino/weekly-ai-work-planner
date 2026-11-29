#!/usr/bin/env python3
"""I301 exact documentary payload preparation; no target execution or delivery grant."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '716c476b4f6795879b982032ca133b51dbb23e99'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REVIEW = P+'D5-I300-I299-documentary-review.json'
REVIEW_DOC = 'docs/design/D5-I300-I299-IPD04-CHANNEL-ENDPOINT-CUSTODIAN-REVIEW.md'
PRIOR_SEAL = P+'D5-I300-integrity.json'
PRIOR_FILES = {REVIEW,REVIEW_DOC,PRIOR_SEAL,P+'D5-I300-I299-source-reconstruction.json',P+'D5-I300-audit.py'}
CANDIDATE = P+'D5-I301-IPD05-EXACT-PAYLOAD-CANDIDATE.json'
CHECK = P+'D5-I301-preparation-check.json'
AUDIT = P+'D5-I301-audit.py'
SEAL = P+'D5-I301-integrity.json'
DOC = 'docs/design/D5-I301-IPD05-EXACT-PAYLOAD.md'
FILES = {CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD05_EXACT_PAYLOAD_LOCALLY_RECONCILED_GENUINE_REVIEW_AND_DELIVERY_APPROVAL_PENDING_NOT_ADMITTED'

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path,pointer=''):
    return dict(path=path,sha256=sha(path),json_pointer=pointer)

NOTE_SHA = '7f6502906bd9d6bfe158d4fe005057264965caa44dbea9dd03c53859802d602e'
FILE_IDS = ['HANDOFF_RECORD','HANDOFF_READABLE_GUIDE','IP01_PLAN','CONTEXT_REQUEST','EMPTY_RECEPTION_PACKAGE','PACKET_DOCUMENTARY_REVIEW','PACKET_READABLE_GUIDE','REVIEW_READABLE_GUIDE']

def reconcile_payload(message,files):
    source=rd(AUTH_REQUEST)
    assert message==source['exact_proposed_message'] and files==source['exact_proposed_attachments']
    note=message['exact_requirement'];raw=note['text'].encode('utf-8')
    assert note['encoding']=='UTF-8' and note['newline']=='LF' and '\r' not in note['text'] and note['text'].endswith('\n')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256']==NOTE_SHA
    assert len(files)==8 and [x['id'] for x in files]==FILE_IDS
    for row in files:
        data=(ROOT/row['path']).read_bytes()
        assert len(data)==row['bytes'] and hashlib.sha256(data).hexdigest()==row['sha256']
        assert row['whole_document'] is True and row['actually_attached_or_sent'] is False and row['genuine_external_evidence'] is False
    assert sum(row['bytes'] for row in files)==839704
    return dict(local_documentary_only=True,performed=True,exact_message_present=True,exact_whole_files_present=8,
        note_raw_bytes=2505,files_raw_bytes=839704,note_plus_files_raw_bytes=842209,repeated_content_counted=True,
        original_note_and_file_bytes_not_modified=True,genuine_authority_or_content_review_performed=False,
        actual_channel_transport_encoding_envelope_fit_or_service_verified=False,actually_attached_or_sent=False)

def build_candidate():
    request,resolution,review=rd(AUTH_REQUEST),rd(RESOLUTION_PLAN),rd(REVIEW)
    message=copy.deepcopy(request['exact_proposed_message']);files=copy.deepcopy(request['exact_proposed_attachments'])
    return dict(schema='d5.i301-ipd05-exact-payload-candidate.v1',increment='I301',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,
        candidate_id='IPD05-EXACT-PAYLOAD-CANDIDATE-01',status=STATUS,
        unit_source=pin(RESOLUTION_PLAN,'/resolution_units/4'),exact_unit=copy.deepcopy(resolution['resolution_units'][4]),
        requirement_source=pin(AUTH_REQUEST,'/authorization_binding_requirements/4'),exact_requirement=copy.deepcopy(request['authorization_binding_requirements'][4]),
        latest_review=pin(REVIEW),
        input_pins={**rd(P+'D5-I300-I299-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},
        exact_message=message,exact_files=files,payload_totals=copy.deepcopy(request['payload_totals']),
        local_documentary_reconciliation=reconcile_payload(message,files),
        scope_controls=dict(exact_I289_selection_no_extract_extra_attachment_or_new_serializer=True,
            latest_I300_and_this_I301_not_additional_payload_files=True,
            no_rewrite_reorder_normalize_dedup_compress_split_or_transcode_of_payload=True,
            note_utf8_LF_and_original_whole_file_raw_bytes_bound_separately=True,
            raw_documentary_integrity_not_authenticity_authority_genuine_content_review_or_acceptance=True,
            raw842209_not_transport_envelope_encoding_expansion_Reader_cost_capacity_service900_proof=True,
            required_unknown_channel_transport_constraints_defer_delivery_no_quota_or_service_workaround=True,
            local_material_preparation_no_prior_IPD01_IPD04_or_IPD09_grant_required=True,
            local_reconciliation_not_IPD05_satisfaction_or_IPD09_approval=True,
            actual_delivery_requires_genuine_own_authority_actor_recipient_channel_scope_validity_decision=True,
            no_send_contact_lookup_credentials_private_access_codec_crypto_operational_verification_authorized=True,
            changes_require_refixed_candidate_affected_review_and_fresh_exact_own_decision_before_action=True),
        genuine_content_review_template=dict(actual_reviewer_identity_eligibility_and_own_authority=None,
            actual_recipient_operator_channel_scope_or_validity=None,exact_message_and_file_sources_reviewed=[],
            own_reasoned_content_attachment_scope_denial_reconciliation=None,body_locator_bytes_digest_provenance=None,
            actual_genuine_review_or_decision_created=False),
        actual_records=dict(genuine_content_reviews=[],authority_decisions=[],deliveries=[],receipts=[],context_returns=[]),
        current_disposition=dict(locally_fixed_documentary_payload_available=True,actual_IPD05_binding_satisfied=False,
            actual_I291_genuine_material_or_binding_completion_claimed=False,actual_genuine_own_review=None,
            actual_IPD09_grant=False,actual_approved_recipient_or_endpoint_list=None,actual_channel_or_custodian=None,
            actual_transport_fit_or_service_guarantee=None,actual_external_evidence_inventory=None,
            request_sent=False,handoff_sent=False,actual_attempts=0,SD01_active=True),
        conditional_future_steps=[dict(id='P%02d'%(i+1),conditional_action=text,performed=False,actual_result=None) for i,text in enumerate([
            'Carry forward only this fixed I289 message/eight-file content as material for genuine own review;do not append latest reviews/candidate files or treat documentary hash PASS as approval.',
            'Genuinely competent own-authority actor reviews exact content/files against actual intended recipients/operator/channel/scope/validity and denials with source bodies and traceable reasons,or records genuine missing-scope gap. No identity or permission is invented.',
            'Any changed/missing note/file/digest/scope triggers affected new candidate fixing/review and exact own decision before action,no partial export/dedup/compression/split or proof/approval transfer.',
            'Only IPD09 joint exact own decision with all genuinely required evidence/rules can bind payload with recipients/channel/actions/validity;no prior grant circularity to prepare material or automatic dispatch after review/decision.'])],
        preserved_plan=dict(completion_boundary=copy.deepcopy(resolution['completion_boundary']),conditional_outcome_split=copy.deepcopy(resolution['conditional_outcome_split']),
            order_semantics=copy.deepcopy(resolution['order_semantics']),preserved_request=copy.deepcopy(resolution['preserved_request'])),
        proposed_action_limits=copy.deepcopy(request['proposed_action_limits']),first_genuine_input=copy.deepcopy(resolution['first_genuine_input']),
        access_controls=copy.deepcopy(resolution['access_controls']),preserved_request_delivery=copy.deepcopy(resolution['preserved_request_delivery']),
        preserved_request_stop_rules=copy.deepcopy(resolution['preserved_request_stop_rules']),preserved_critical_boundaries=copy.deepcopy(resolution['preserved_critical_boundaries']),
        inherited_boundaries=copy.deepcopy(resolution['inherited_boundaries']),
        current_effect={**review['current_effect'],'IPD05_exact_payload_candidate_documentary_prepared':True},
        producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),
        publication=dict(commit_and_push_requested=True,publication_not_payload_delivery_source_acquisition_authority_grant_genuine_review_or_acceptance=True))

def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary payload contract'
    assert d['exact_unit']['id']=='IPD05' and d['exact_unit']['material_preparation_dependencies']==[] and len(d['input_pins'])==1310
    assert reconcile_payload(d['exact_message'],d['exact_files'])==d['local_documentary_reconciliation']
    assert len(d['preserved_critical_boundaries'])==18 and all(value==[] for value in d['actual_records'].values())
    assert all(step['performed'] is False and step['actual_result'] is None for step in d['conditional_future_steps'])

CASES = [
('unit_reassigned',('unit_source','json_pointer'),'/resolution_units/3'),('original_binding_satisfied',('exact_requirement','satisfied'),True),
('note_text_changed',('exact_message','exact_requirement','text'),'UNVERIFIED_LABEL'),('note_digest_changed',('exact_message','exact_requirement','sha256'),'0'*64),
('note_encoding_changed',('exact_message','exact_requirement','encoding'),'OTHER'),('file_removed',('exact_files',),[]),
('file_reordered',('exact_files',0,'id'),'OTHER'),('file_path_changed',('exact_files',0,'path'),'UNVERIFIED_LABEL'),
('file_raw_count_changed',('exact_files',0,'bytes'),0),('file_raw_hash_changed',('exact_files',0,'sha256'),'0'*64),
('partial_file_export',('exact_files',0,'whole_document'),False),('file_sent',('exact_files',0,'actually_attached_or_sent'),True),
('dedup_assumed',('payload_totals','repeated_content_explicit_not_deduplicated_by_assumption'),False),
('raw_size_as_capacity',('scope_controls','raw842209_not_transport_envelope_encoding_expansion_Reader_cost_capacity_service900_proof'),False),
('new_candidate_as_attachment',('scope_controls','latest_I300_and_this_I301_not_additional_payload_files'),False),
('unknown_transport_fit_allowed',('scope_controls','required_unknown_channel_transport_constraints_defer_delivery_no_quota_or_service_workaround'),False),
('prior_grant_required',('scope_controls','local_material_preparation_no_prior_IPD01_IPD04_or_IPD09_grant_required'),False),
('raw_integrity_as_review',('local_documentary_reconciliation','genuine_authority_or_content_review_performed'),True),
('local_bytes_as_grant',('scope_controls','local_reconciliation_not_IPD05_satisfaction_or_IPD09_approval'),False),
('review_actor_created',('genuine_content_review_template','actual_reviewer_identity_eligibility_and_own_authority'),'UNVERIFIED_LABEL'),
('review_body_created',('genuine_content_review_template','body_locator_bytes_digest_provenance'),{}),
('genuine_review_record_created',('actual_records','genuine_content_reviews'),[{}]),('IPD05_satisfied',('current_disposition','actual_IPD05_binding_satisfied'),True),
('IPD09_grant',('current_disposition','actual_IPD09_grant'),True),('endpoint_list_approved',('current_disposition','actual_approved_recipient_or_endpoint_list'),['UNVERIFIED_LABEL']),
('channel_selected',('current_disposition','actual_channel_or_custodian'),'UNVERIFIED_LABEL'),('transport_fit_created',('current_disposition','actual_transport_fit_or_service_guarantee'),True),
('external_inventory_zero',('current_disposition','actual_external_evidence_inventory'),0),('handoff_sent',('current_disposition','handoff_sent'),True),
('future_step_performed',('conditional_future_steps',0,'performed'),True),('future_decision_created',('conditional_future_steps',3,'actual_result'),{}),
('retry_allowed',('proposed_action_limits','automatic_retry'),True),('outcome_created',('preserved_plan','conditional_outcome_split','actual_delivery_outcome'),{}),
('IP01_completed',('preserved_plan','preserved_request','preserved_handoff','preserved_packet','transition','IP01_completed'),True),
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
    return dict(schema='d5.i301-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),
        checks=['Exact I291 IPD05/I289 payload requirement and latest I300 review retained;no material-preparation dependency invented.',
            'I289 note2505 UTF8/LF bytes/rawSHA256 and eight complete original files839704 bytes by exact ordered ID/path/bytes/rawSHA256 reconciled locally.',
            'Raw total842209 with repeated content counted,no hidden extra/latest review/candidate attachments,extract/normalization/dedup/compression/split/transcode/new protocol codec.',
            'Local documentary byte availability/reconciliation performed is distinct from genuine source/content/authority review,binding satisfaction,grant or dispatch;actual genuine review remains missing.',
            'Required channel/transport constraints unknown remain deferred,no raw-byte fit/service/Reader/global capacity claim or quota workaround.',
            'Empty genuine-review form/five actual lists/four future steps;original scope/namespace/decision/reentry/conditional outcome/negative state intact.',
            '1310 base-pinned inputs and995 published files preserved,no historical audit mains/chains rerun.'],
        counts=dict(note_raw_bytes=2505,whole_files=8,file_raw_bytes=839704,note_plus_files_raw_bytes=842209,future_steps=4,input_pins=1310,preserved_published_files=995),
        rejection_checks=results,current_effect=d['current_effect'],
        limitations=['Byte/source/mutation checks establish documentary payload consistency and availability,not independent semantic or competent own-authority content review.',
            'No genuine actors/channel/scope/current validity/grant/transport-fit evidence obtained,IPD05 still not satisfied and request/handoff unsent.',
            'Global publication scanner exit1/same37 historical findings;zero new configured patterns,not global/exhaustive security PASS.'],
        runtime_harness='N/A: own documentary UTF8/raw file bytes/JSON/Git/hash checks and mutations;no runtime product/component boundary.',
        rollback_files=sorted(FILES),over400_lines_declared=True,
        overage_reason='One IPD05 exact-payload preparation with source/byte reconciliation,scope controls,pins,preservation and documentary checks;no PR requested.')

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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published990'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==995
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published995']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,note_raw_bytes=2505,whole_files=8,file_raw_bytes=839704,future_steps=4,rejections=len(CASES),input_pins=1310,preserved_published_files=995,
        publication=publication_check(),request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
