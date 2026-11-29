#!/usr/bin/env python3
"""I302 exact-payload documentary review; no target execution/crypto or delivery grant."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '22ef85809a9d61b41014ad36875cff64a7c7eabb'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
AUTH_REQUEST = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
RESOLUTION_PLAN = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
PLAN_REVIEW = P+'D5-I300-I299-documentary-review.json'
SUBJECT = P+'D5-I301-IPD05-EXACT-PAYLOAD-CANDIDATE.json'
PRIOR_CHECK = P+'D5-I301-preparation-check.json'
PRIOR_AUDIT = P+'D5-I301-audit.py'
PRIOR_SEAL = P+'D5-I301-integrity.json'
PRIOR_DOC = 'docs/design/D5-I301-IPD05-EXACT-PAYLOAD.md'
PRIOR_FILES = {SUBJECT,PRIOR_CHECK,PRIOR_AUDIT,PRIOR_SEAL,PRIOR_DOC}
RECON = P+'D5-I302-I301-source-reconstruction.json'
REVIEW = P+'D5-I302-I301-documentary-review.json'
AUDIT = P+'D5-I302-audit.py'
SEAL = P+'D5-I302-integrity.json'
DOC = 'docs/design/D5-I302-I301-IPD05-PAYLOAD-INTEGRITY-AUTHORIZATION-REVIEW.md'
FILES = {RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD05_PAYLOAD_REVIEW_EXACT_BYTES_NOT_GENUINE_CONTENT_AUTHORITY_OR_DELIVERY_APPROVAL_NOT_ADMITTED'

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

FILE_IDS = ['HANDOFF_RECORD','HANDOFF_READABLE_GUIDE','IP01_PLAN','CONTEXT_REQUEST','EMPTY_RECEPTION_PACKAGE','PACKET_DOCUMENTARY_REVIEW','PACKET_READABLE_GUIDE','REVIEW_READABLE_GUIDE']
NOTE_SHA = '7f6502906bd9d6bfe158d4fe005057264965caa44dbea9dd03c53859802d602e'
CONTROL_KEYS = 'exact_I289_selection_no_extract_extra_attachment_or_new_serializer latest_I300_and_this_I301_not_additional_payload_files no_rewrite_reorder_normalize_dedup_compress_split_or_transcode_of_payload note_utf8_LF_and_original_whole_file_raw_bytes_bound_separately raw_documentary_integrity_not_authenticity_authority_genuine_content_review_or_acceptance raw842209_not_transport_envelope_encoding_expansion_Reader_cost_capacity_service900_proof required_unknown_channel_transport_constraints_defer_delivery_no_quota_or_service_workaround local_material_preparation_no_prior_IPD01_IPD04_or_IPD09_grant_required local_reconciliation_not_IPD05_satisfaction_or_IPD09_approval actual_delivery_requires_genuine_own_authority_actor_recipient_channel_scope_validity_decision no_send_contact_lookup_credentials_private_access_codec_crypto_operational_verification_authorized changes_require_refixed_candidate_affected_review_and_fresh_exact_own_decision_before_action'.split()
STEP_WORDS = [
['fixed I289 message/eight-file content','do not append latest reviews/candidate files','hash PASS as approval'],
['Genuinely competent own-authority actor','actual intended recipients/operator/channel/scope/validity and denials','source bodies and traceable reasons','No identity or permission is invented'],
['changed/missing note/file/digest/scope','new candidate fixing/review and exact own decision before action','no partial export/dedup/compression/split or proof/approval transfer'],
['Only IPD09 joint exact own decision','genuinely required evidence/rules','no prior grant circularity','or automatic dispatch after review/decision']]

def inspect(d):
    request,resolution=rd(AUTH_REQUEST),rd(RESOLUTION_PLAN)
    assert d['candidate_id']=='IPD05-EXACT-PAYLOAD-CANDIDATE-01'
    assert d['unit_source']==pin(RESOLUTION_PLAN,'/resolution_units/4') and d['exact_unit']==resolution['resolution_units'][4]
    assert d['exact_unit']['material_preparation_dependencies']==[]
    assert d['requirement_source']==pin(AUTH_REQUEST,'/authorization_binding_requirements/4') and d['exact_requirement']==request['authorization_binding_requirements'][4]
    assert d['latest_review']==pin(PLAN_REVIEW)
    message=d['exact_message'];assert message==request['exact_proposed_message'] and fragment(message['source'])==message['exact_requirement']
    note=message['exact_requirement'];raw=note['text'].encode('utf-8')
    assert note['encoding']=='UTF-8' and note['newline']=='LF' and '\r' not in note['text'] and note['text'].endswith('\n')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256']==NOTE_SHA
    assert note['ordinary_documentary_note_not_protocol_codec_or_I277_payload'] is True and note['text'] in (ROOT/PRIOR_DOC).read_text()
    files=d['exact_files'];assert files==request['exact_proposed_attachments'] and len(files)==8 and [x['id'] for x in files]==FILE_IDS
    for row in files:
        body=(ROOT/row['path']).read_bytes()
        assert type(row['bytes']) is int and len(body)==row['bytes'] and hashlib.sha256(body).hexdigest()==row['sha256'],row['id']
        assert row['whole_document'] is True and row['actually_attached_or_sent'] is False and row['genuine_external_evidence'] is False
    assert sum(x['bytes'] for x in files)==839704
    assert d['payload_totals']==request['payload_totals'] and d['payload_totals']['attachment_raw_bytes']==839704
    local=d['local_documentary_reconciliation']
    assert local==dict(local_documentary_only=True,performed=True,exact_message_present=True,exact_whole_files_present=8,
        note_raw_bytes=2505,files_raw_bytes=839704,note_plus_files_raw_bytes=842209,repeated_content_counted=True,
        original_note_and_file_bytes_not_modified=True,genuine_authority_or_content_review_performed=False,
        actual_channel_transport_encoding_envelope_fit_or_service_verified=False,actually_attached_or_sent=False)
    controls=d['scope_controls'];assert set(controls)==set(CONTROL_KEYS) and all(controls[k] is True for k in CONTROL_KEYS)
    template=d['genuine_content_review_template'];assert template==dict(actual_reviewer_identity_eligibility_and_own_authority=None,
        actual_recipient_operator_channel_scope_or_validity=None,exact_message_and_file_sources_reviewed=[],
        own_reasoned_content_attachment_scope_denial_reconciliation=None,body_locator_bytes_digest_provenance=None,actual_genuine_review_or_decision_created=False)
    assert d['actual_records']==dict(genuine_content_reviews=[],authority_decisions=[],deliveries=[],receipts=[],context_returns=[])
    disposition=d['current_disposition'];assert disposition['locally_fixed_documentary_payload_available'] is True and disposition['SD01_active'] is True
    assert all(disposition[k] is False for k in ['actual_IPD05_binding_satisfied','actual_I291_genuine_material_or_binding_completion_claimed','actual_IPD09_grant','request_sent','handoff_sent'])
    assert all(disposition[k] is None for k in ['actual_genuine_own_review','actual_approved_recipient_or_endpoint_list','actual_channel_or_custodian','actual_transport_fit_or_service_guarantee','actual_external_evidence_inventory'])
    assert type(disposition['actual_attempts']) is int and disposition['actual_attempts']==0
    steps=d['conditional_future_steps'];assert len(steps)==4 and [x['id'] for x in steps]==['P%02d'%i for i in range(1,5)]
    for row,words in zip(steps,STEP_WORDS):assert row['performed'] is False and row['actual_result'] is None and all(word in row['conditional_action'] for word in words),row['id']
    preserved=d['preserved_plan'];assert set(preserved)=={'completion_boundary','conditional_outcome_split','order_semantics','preserved_request'}
    for key in preserved:assert preserved[key]==resolution[key],key
    assert d['proposed_action_limits']==request['proposed_action_limits'] and d['first_genuine_input']==resolution['first_genuine_input']
    for key in ['access_controls','preserved_request_delivery','preserved_request_stop_rules','preserved_critical_boundaries','inherited_boundaries']:assert d[key]==resolution[key],key
    assert len(d['preserved_critical_boundaries'])==18
    assert d['current_effect']=={**rd(PLAN_REVIEW)['current_effect'],'IPD05_exact_payload_candidate_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_payload_delivery_source_acquisition_authority_grant_genuine_review_or_acceptance'] is True
    pointers(d)
    return dict(note_raw_bytes=2505,note_raw_sha256=NOTE_SHA,whole_files=8,file_raw_bytes=839704,note_plus_files_raw_bytes=842209,
        local_documentary_reconciliation_performed=True,original_whole_file_bytes_verified=True,genuine_authority_or_content_review=False,
        IPD05_satisfied=False,IPD09_granted=False,actual_transport_fit=None,actual_approved_recipients_or_channel=None,
        actual_attempts=0,request_sent=False,handoff_sent=False,IP01_completed=False)

CRITERIA = [
'Exact I291 IPD05 unit/I289 original payload requirement and I300 review preserved,no material-preparation dependency invented.',
'Message matches exact I289 selected I287 note with pinned path/hash/pointer,not a newly drafted communication.',
'Note exactly2505 UTF8/LF bytes/rawSHA256 matches readable I301 text,without newline/Unicode normalization or altered encoding.',
'Eight ordered original complete file IDs/paths/counts/rawSHA256 match I289,not summaries/exports or extra attachments.',
'Each original file raw bytes available unchanged with full-file digest/count,not reserialized JSON or protocol codec/JCS/signature.',
'Selected files839704 plus note2505 equals raw842209 with repeated content counted,no implicit dedup/compression/split/transcode.',
'Latest reviews/candidates including I300/I301/I302 remain work basis,not ninth/tenth/hidden payload files.',
'Local documentary availability/reconciliation genuinely performed is distinct from four unperformed future review/action steps.',
'Local performed state does not claim genuine authority/content review,transport fit or actual attachment/send.',
'Known exact8-file selection distinct from unknown external genuine-evidence inventory,zero activity not external absence.',
'Raw integrity not authenticity/identity/authority/currentness/independence/competent content review/acceptance.',
'Raw842209 not transport envelope/encoding/expansion/count/type/size fit or Reader/global cost/capacity/service900 proof.',
'Required unknown channel/transport constraints continue to defer delivery,no quota/service/payload workaround.',
'Local material preparation needs no prior IPD01/IPD04/IPD09 approval,not a circular grant prerequisite.',
'IPD05 locally fixed bytes do not satisfy original binding or complete genuine I291 evidence/decision work.',
'Actual delivery needs genuine own faculty/operator/recipient/channel/scope/validity and exact decision,no generic approval of blanks.',
'Twelve scope controls preserve exact selection/no changes/contact/lookup/private access/codec/crypto/operational verify permission.',
'Genuine content review form actor/authority/eligibility/scope/reasons/body/provenance null,sources reviewed empty and created false.',
'Five actual review/decision/delivery/receipt/context lists empty,no genuine review/person/source/decision/provider reason invented.',
'Disposition known documentary availability/SD01 true,IPD05 completion/grant/envíos false,actual attempts0 and scope/fit/review unknown.',
'Four future steps preserve exact content,competent own review,change refixing/fresh decision and IPD09 joint exact approval.',
'Own review of content against actual recipients/operator/channel/scope/validity/denials still missing,same assistant/PASS not substitute.',
'Changed/missing note/file/digest/actor/source/scope/epoch/policy/validity invalidates affected A01-A08,no partial export/proof-approval transfer/rebind.',
'No automatic dispatch after material/review/decision,no send/contact/fetch/lookup/credential/private-source access from publication.',
'Original I289 namespace/action limits/decisions/empty records and I285/I287 reentry/cards/HC preserved.',
'IPD05 not other IPD/DB01-DB12/EA nomination/intake/RT01/full A01/RQ02;RT02-RT05/criteria/deliverables/exits/genuine roles remain.',
'IPD11 own trace rule before decision and actual outcome only after authorized performed delivery,no first-grant/prelaunch event prerequisite;IPD12 gap scope retained.',
'One attempt per approved unique endpoint only,no automatic retry/followup/forward/extra/fetch;uncertain/partial/failed/expired needs new exact decision,no atomicity/durability guarantee.',
'All18 boundaries/14 exclusions/current preparers preserved,no backward W02/future roster/CE10/blanket R01-R02/new entry gate.',
'Future private material own custody/content-publication authority,no auto-commit/backend/storage/Reader input/private-body/credential/transcript/log publication.',
'Both Readers/global costs/caps/guards/outputs/quotas/reserves/negative I122-CP07-E06-PJC115-R2-D5/deferred CE12 unchanged.',
'Documentary byte/mutation PASS not independent competent review/authority;global publication exit1/same37 historical findings,no new patterns.'
]

CASES = [
('unit_reassigned',('unit_source','json_pointer'),'/resolution_units/3'),('original_requirement_accepted',('exact_requirement','satisfied'),True),
('note_changed',('exact_message','exact_requirement','text'),'INVENTED'),('note_digest_changed',('exact_message','exact_requirement','sha256'),'0'*64),
('file_id_changed',('exact_files',0,'id'),'OTHER'),('file_path_changed',('exact_files',0,'path'),'INVENTED'),
('file_partial',('exact_files',0,'whole_document'),False),('file_size_changed',('exact_files',0,'bytes'),0),('file_sent',('exact_files',0,'actually_attached_or_sent'),True),
('implicit_dedup',('payload_totals','repeated_content_explicit_not_deduplicated_by_assumption'),False),
('local_as_genuine_review',('local_documentary_reconciliation','genuine_authority_or_content_review_performed'),True),
('local_as_transport_fit',('local_documentary_reconciliation','actual_channel_transport_encoding_envelope_fit_or_service_verified'),True),
('local_send_claim',('local_documentary_reconciliation','actually_attached_or_sent'),True),
('latest_candidate_as_attachment',('scope_controls','latest_I300_and_this_I301_not_additional_payload_files'),False),
('raw_bytes_as_authority',('scope_controls','raw_documentary_integrity_not_authenticity_authority_genuine_content_review_or_acceptance'),False),
('unknown_transport_allowed',('scope_controls','required_unknown_channel_transport_constraints_defer_delivery_no_quota_or_service_workaround'),False),
('prior_grant_needed',('scope_controls','local_material_preparation_no_prior_IPD01_IPD04_or_IPD09_grant_required'),False),
('review_actor_invented',('genuine_content_review_template','actual_reviewer_identity_eligibility_and_own_authority'),'INVENTED'),
('review_reason_invented',('genuine_content_review_template','own_reasoned_content_attachment_scope_denial_reconciliation'),'INVENTED'),
('review_created',('genuine_content_review_template','actual_genuine_review_or_decision_created'),True),
('decision_instantiated',('actual_records','authority_decisions'),[{}]),
('IPD05_satisfied',('current_disposition','actual_IPD05_binding_satisfied'),True),
('I291_material_completion_claimed',('current_disposition','actual_I291_genuine_material_or_binding_completion_claimed'),True),
('grant_created',('current_disposition','actual_IPD09_grant'),True),('endpoint_approved',('current_disposition','actual_approved_recipient_or_endpoint_list'),['INVENTED']),
('transport_fit_invented',('current_disposition','actual_transport_fit_or_service_guarantee'),True),
('attempt_made',('current_disposition','actual_attempts'),1),('future_review_performed',('conditional_future_steps',1,'performed'),True),
('review_scope_clause_removed',('conditional_future_steps',1,'conditional_action'),'INVENTED'),
('change_rule_removed',('conditional_future_steps',2,'conditional_action'),'INVENTED'),
('auto_dispatch_clause_removed',('conditional_future_steps',3,'conditional_action'),'INVENTED'),
('retry_allowed',('proposed_action_limits','automatic_retry'),True),
('post_outcome_invented',('preserved_plan','conditional_outcome_split','actual_delivery_outcome'),{}),
('IP01_completed',('preserved_plan','preserved_request','preserved_handoff','preserved_packet','transition','IP01_completed'),True),
('D5_closed',('current_effect','D5_closed'),True),('assistant_as_authority',('producer','competent_authority_review'),True)]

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
    assert len(pins)==1315;verify_blobs(pins)
    return dict(schema='d5.i302-source-reconstruction.v1',increment='I302',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,
        subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
        criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],
        current_effect={**d['current_effect'],'IPD05_exact_payload_candidate_documentary_reviewed':True})

def build_review(rec):
    previous=runpy.run_path(str(ROOT/PRIOR_AUDIT))
    assert previous['build_candidate']()==rd(SUBJECT)
    check=previous['build_check']();assert check==rd(PRIOR_CHECK)
    return dict(schema='d5.i302-documentary-review.v1',increment='I302',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,
        subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_EXACT_LOCAL_PAYLOAD_INTEGRITY_NOT_GENUINE_CONTENT_REVIEW_AUTHORITY_OR_DELIVERY_APPROVAL',findings=[],
        criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1315,preserved_published_files=1000,note_raw_bytes=2505,whole_files=8,file_raw_bytes=839704,note_plus_files_raw_bytes=842209,
            inherited_rejections=len(check['rejection_checks']),additional_rejections=len(CASES)),
        inherited_I301_rejections=check['rejection_checks'],additional_I302_rejections=own_rejections(rd(SUBJECT)),
        clarifications=[
            'Exact I291 IPD05 unit/I289 payload requirement preserved. I301 legitimately records already performed local documentary byte reconciliation while genuine authority/content review,binding completion/grant and four future steps remain unperformed.',
            'Note2505 UTF8/LF bytes matches I289 selected I287 note;all8 ordered whole original files839704 bytes match IDs/paths/raw hashes/counts and base blobs. No source rewrite/normalization/export/new serializer/codec or extra latest review/candidate attachment.',
            'Raw total842209 counts repeated content. Known selected-file inventory8 is distinct from unknown external genuine-evidence inventory and does not prove transport envelope/encoding/expansion,Reader/global cost/capacity/service900 or contact faculty.',
            'Local raw integrity does not authenticate identity/authority/currentness/independence or replace competent own review of exact content against actual recipients/operator/channel/scope/validity/denials. Same assistant/check/I302 PASS not genuine review or R08 acceptance.',
            'Available bytes do not satisfy IPD05 or IPD09. Preparation has no prior-grant dependency;future decision still needs all genuine actors/sources/rules/validity and exact scope. Required unresolved channel constraints defer delivery,no quota/service/payload workaround.',
            'Genuine review form/five actual lists and actor/channel/fit/review fields remain null/empty,grant/envíos false and attempts0. No automatic dispatch follows material/review/decision;changed payload/scope requires refixing/affected fresh review/own exact decision.',
            'Original I289 namespace/action/denials/reentry/full A01 and I291 IPD11 rule-before-decision/event-after-delivery split preserved,no additional prelaunch conditions or cross-scope grants. Negative state/CE12/private publication boundaries unchanged.',
            'I302 separately checks source mappings,message/file raw bytes/identities,local reconciliation scope,controls,review form/disposition and future-step clauses. I301 focused preparation check reproduced,not historical audit mains/chains.'],
        method=dict(separate_exact_payload_raw_integrity_local_vs_genuine_review_authorization_checks=True,I301_candidate_and_focused_check_reproduced=True,historical_audit_mains_or_chains_rerun=False),
        current_effect=rec['current_effect'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
        limitations=['Payload local bytes fixed/available,not genuine authority/content review or delivery approval;IPD05/I291 genuine material completion not claimed,SD01 active.',
            'No product/component execution,external search/contact/private access,crypto/enrollment/provision/configuration/probes or quota/reserve/active binding/authority/destination change.',
            'All12 IPD/A01-A08/30 gates/E01-E05/PJC115-R2/D5 pending;publication exit1/same37 historical findings,zero new configured patterns,not exhaustive security PASS.'],
        work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I302-audit.py',expected_result=STATUS,
            over400_lines_declared=True,reason='One IPD05 exact-payload/integrity/authorization review with actual byte checks,source pins,local-vs-genuine-state checks,preservation and mutations;no PR requested.',
            runtime_harness='N/A: own documentary UTF8/raw bytes/JSON/Git/hash/pointer/text checks and mutations plus limited stdlib publication hygiene,no runtime product/component boundary.'),
        publication=dict(commit_and_push_requested=True,publication_not_payload_delivery_genuine_content_review_authority_grant_or_acceptance=True))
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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published995'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)}
    assert len(preserved)==1000
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1000']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),inherited_rejections=36,additional_rejections=len(CASES),input_pins=1315,preserved_published_files=1000,
        publication=publication_check(),findings=[],request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
