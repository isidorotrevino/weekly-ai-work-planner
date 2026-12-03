#!/usr/bin/env python3
"""I329 exact-payload documentary controls; no historical audit or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='bcca4779b05ce9657039d337fb872a0e7ddfaec8'
PLAN=P+'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR=P+'D5-I301-IPD05-EXACT-PAYLOAD-CANDIDATE.json'
PRIOR_REVIEW=P+'D5-I302-I301-documentary-review.json'
LATEST=P+'D5-I328-I327-documentary-review.json'
OLD_SEAL=P+'D5-I328-integrity.json'
CANDIDATE=P+'D5-I329-IPD05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE.json'
CHECK=P+'D5-I329-preparation-check.json'
AUDIT=P+'D5-I329-audit.py'
SEAL=P+'D5-I329-integrity.json'
DOC='docs/design/D5-I329-IPD05-EXACT-PAYLOAD-EVIDENCE.md'
FILES={CANDIDATE,CHECK,AUDIT,SEAL,DOC}
PRIOR_FILES={LATEST,OLD_SEAL,P+'D5-I328-I327-source-reconstruction.json',P+'D5-I328-audit.py','docs/design/D5-I328-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-REENTRY-REVIEW.md'}
STATUS='PASS_STATIC_SOURCE_ONLY_I319_IPD05_EXACT_PAYLOAD_PREPARED_LOCAL_BYTES_AVAILABLE_GENUINE_CONTENT_REVIEW_PENDING_NOT_ADMITTED'
EXTRA_CONTROLS=[
 'exact_I289_note_and_eight_whole_files_no_extract_extra_or_latest_candidate_review_attachment',
 'local_raw_bytes_available_reconciled_not_missing_payload_or_genuine_content_review',
 'zero_original_material_dependencies_no_prior_IPD01_IPD04_IPD09_grant_for_local_preparation_or_legitimate_lead',
 'no_rewrite_reorder_normalize_dedup_compress_split_transcode_or_new_serializer',
 'raw842209_repeated_bytes_not_transport_encoding_envelope_expansion_count_type_fit_Reader_cost_capacity_CPU900_proof',
 'complete_required_genuine_own_content_recipient_scope_denial_review_and_joint_IPD09_incorporation_still_missing']

def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)
def input_pins():return {**rd(P+'D5-I328-I327-source-reconstruction.json')['input_pins'],**{p:sha(p) for p in PRIOR_FILES}}

def payload():
    q=rd(REQUEST);note=q['exact_proposed_message']['exact_requirement'];raw=note['text'].encode('utf-8')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256']
    assert note['encoding']=='UTF-8' and note['newline']=='LF' and '\r' not in note['text'] and note['text'].endswith('\n')
    files=q['exact_proposed_attachments'];assert len(files)==8 and sum(f['bytes'] for f in files)==839704
    for f in files:
        assert f['whole_document'] is True and f['genuine_external_evidence'] is False and f['actually_attached_or_sent'] is False
        assert len((ROOT/f['path']).read_bytes())==f['bytes'] and sha(f['path'])==f['sha256']
    return q

def build():
    plan,prior,q=rd(PLAN),rd(PRIOR),payload();action=plan['evidence_actions'][4]
    return dict(schema='d5.i329-ipd05-exact-payload-evidence-candidate.v1',increment='I329',date='2026-12-03',timezone='Europe/Madrid',
      base_commit=BASE,candidate_id='IPD319-05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE-01',status=STATUS,
      action_source=pin(PLAN,'/evidence_actions/4'),exact_action=action,
      original_unit_source=action['original_unit_source'],exact_original_unit=action['exact_original_unit'],
      original_request=pin(REQUEST),historical_candidate=pin(PRIOR),historical_documentary_review=pin(PRIOR_REVIEW),latest_review=pin(LATEST),
      input_pins=input_pins(),material_preparation_dependencies=action['original_material_dependencies'],
      exact_message=q['exact_proposed_message'],exact_files=q['exact_proposed_attachments'],
      payload_totals=dict(note_bytes=2505,attachment_count=8,attachment_raw_bytes=839704,note_plus_files_raw_bytes=842209,
        repeated_content_counted=True,raw_bytes_not_transport_or_Reader_capacity_or_service_proof=True),
      local_documentary_reconciliation=dict(performed=True,local_documentary_only=True,
        note_bytes_present=True,whole_files_present=8,original_bytes_not_modified=True,
        genuine_authority_or_content_scope_review_performed=False,transport_fit_or_service_verified=False,actually_attached_or_sent=False),
      preserved_payload_controls=prior['scope_controls'],
      genuine_content_review_template=prior['genuine_content_review_template'],
      source_record_guide=plan['source_record_guide'],
      own_payload_review_guide=dict(actual_reviewer_identity_eligibility_and_own_faculty=None,
        actual_source_supported_recipients_operator_channel_custodian_scope_validity_and_denials=None,
        exact_original_sources_reviewed=[],actual_reasoned_content_attachment_scope_conclusion=None,
        gaps_dependencies_changes_and_own_review_body_locator_bytes_digest_provenance=None,
        actual_genuine_review_or_decision_created=False,optional_not_required_to_supply_first_legitimate_lead=True),
      actual_records=prior['actual_records'],conditional_dispositions=plan['conditional_dispositions'],
      first_genuine_input=plan['first_genuine_input'],access_controls=plan['access_controls'],
      preserved_requirements=plan['preserved_requirements'],inherited_plan_state=plan['actual_state'],
      actual_state=dict(local_exact_payload_available=True,actual_genuine_content_scope_review=None,
        actual_competent_reviewer_or_faculty=None,actual_approved_recipient_endpoint_or_channel_scope=None,
        actual_transport_fit_or_service_guarantee=None,external_genuine_evidence_inventory=None,
        IPD05_satisfied=False,IPD05_completed=False,I319_genuine_action_performed=False,actual_IPD09_grant=False,
        actual_attempts=0,request_sent=False,handoff_sent=False,IP01_completed=False,IP02_started=False,SD01_active=True),
      scope_controls={**plan['scope_controls'],**{k:True for k in EXTRA_CONTROLS}},
      producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
      current_effect={**rd(LATEST)['current_effect'],'I319_IPD05_exact_payload_evidence_documentary_prepared':True},
      publication=dict(commit_and_push_requested=True,publication_not_genuine_content_scope_review_authority_contact_permission_or_acceptance=True))

def inspect(d):
    # Exact documentary preparation contract,not genuine source/content/authority sufficiency review.
    assert d==build(),'preparation contract changed'
    prior,plan,original=rd(PRIOR),rd(PLAN),rd(ORIGINAL)
    assert d['material_preparation_dependencies']==[] and d['exact_action']==plan['evidence_actions'][4]
    assert d['exact_original_unit']==original['resolution_units'][4]==prior['exact_unit']
    assert rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    assert d['exact_message']==prior['exact_message'] and d['exact_files']==prior['exact_files']
    assert len(d['preserved_payload_controls'])==12 and all(d['preserved_payload_controls'].values())
    assert len(d['actual_records'])==5 and not any(d['actual_records'].values())
    assert len(d['preserved_requirements'])==17 and len(d['preserved_requirements']['preserved_critical_boundaries'])==18
    assert d['first_genuine_input']==original['first_genuine_input'] and d['access_controls']==original['access_controls']
    return dict(original_IPD05_actions=1,material_preparation_dependencies=0,note_bytes=2505,whole_files=8,
      file_bytes=839704,note_plus_files_raw_bytes=842209,local_bytes_available=True,
      local_documentary_reconciliation_performed=True,genuine_content_scope_review_performed=False,
      preserved_payload_controls=12,scope_controls=len(d['scope_controls']),empty_actual_lists=5,
      conditional_dispositions=4,input_pins=1450,preserved_published_files=1135,IPD05_satisfied=False,
      actual_IPD09_grant=False,actual_attempts=0,actual_dispatch=False,D5_closed=False)

CASES=[]
for k in list(rd(PLAN)['scope_controls'])+EXTRA_CONTROLS:CASES.append((k,('scope_controls',k),False))
for k in rd(PRIOR)['scope_controls']:CASES.append((k,('preserved_payload_controls',k),False))
CASES.extend([
 ('wrong_action',('action_source','json_pointer'),'/evidence_actions/3'),
 ('prior_grant_dependency',('material_preparation_dependencies',),['IPD09']),
 ('message_rewritten',('exact_message','exact_requirement','text'),'INVENTED'),
 ('note_digest_changed',('exact_message','exact_requirement','sha256'),'INVENTED'),
 ('attachment_missing',('exact_files',),[]),
 ('attachment_extract',('exact_files',0,'whole_document'),False),
 ('attachment_claimed_sent',('exact_files',0,'actually_attached_or_sent'),True),
 ('raw_total_changed',('payload_totals','note_plus_files_raw_bytes'),0),
 ('repetitions_not_counted',('payload_totals','repeated_content_counted'),False),
 ('local_bytes_marked_missing',('actual_state','local_exact_payload_available'),False),
 ('genuine_review_claimed',('local_documentary_reconciliation','genuine_authority_or_content_scope_review_performed'),True),
 ('fit_claimed',('local_documentary_reconciliation','transport_fit_or_service_verified'),True),
 ('payload_sent',('local_documentary_reconciliation','actually_attached_or_sent'),True),
 ('reviewer_invented',('own_payload_review_guide','actual_reviewer_identity_eligibility_and_own_faculty'),'INVENTED'),
 ('review_created',('own_payload_review_guide','actual_genuine_review_or_decision_created'),True),
 ('guide_mandatory',('own_payload_review_guide','optional_not_required_to_supply_first_legitimate_lead'),False),
 ('genuine_content_review_record',('actual_records','genuine_content_reviews'),[{}]),
 ('IPD05_satisfied',('actual_state','IPD05_satisfied'),True),
 ('genuine_action_performed',('actual_state','I319_genuine_action_performed'),True),
 ('IPD09_grant',('actual_state','actual_IPD09_grant'),True),
 ('request_sent',('actual_state','request_sent'),True),
 ('external_inventory_zero',('actual_state','external_genuine_evidence_inventory'),0),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('external_inquiry_granted',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)])

def verify_pins(pins):
    assert len(pins)==1450
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def preparation_check(d):
    summary=inspect(d);rejected=[]
    for name,path,value in CASES:
        m=copy.deepcopy(d);node=m
        for k in path[:-1]:node=node[k]
        assert path[-1] in node
        node[path[-1]]=value
        try:inspect(m)
        except AssertionError:rejected.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return dict(schema='d5.i329-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/source/unit/selection/raw-byte/hash/phase/state controls,no historical audit execution or independent genuine content-scope/authority review.',
      publication_limit='Global exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.',current_effect=d['current_effect'])

def publication_check():
    baseline=rd(P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json')['publication_hygiene']['baseline_location_category_findings']
    result=subprocess.run(['python3','scripts/check-publication.py'],cwd=ROOT,text=True,capture_output=True)
    assert result.returncode==1 and [s.strip() for s in result.stdout.splitlines() if s.startswith('  ')]==baseline
    checker=runpy.run_path(str(ROOT/'scripts/check-publication.py'))
    for path in FILES:
        raw=(ROOT/path).read_bytes()
        assert checker['check_path'](path) is None and len(raw)<=checker['MAX_TEXT_BYTES'] and b'\0' not in raw
        content=raw.decode()
        assert all(not pattern.search(content) for _,pattern in checker['SECRET_PATTERNS']),path
        assert all(checker['PLACEHOLDERS'].search(m.group(1)) for m in checker['CREDENTIAL_ASSIGNMENT'].finditer(content)),path
    return dict(global_exit=1,unchanged_historical_findings=37,new_file_findings=0,global_PASS=False)

def main():
    d=rd(CANDIDATE);verify_pins(d['input_pins']);assert preparation_check(d)==rd(CHECK)
    old=rd(OLD_SEAL);preserved={**old['preserved_published1130'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1135 and seal['preserved_published1135']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==d['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,checks=inspect(d),rejected_mutations=len(CASES),publication=publication_check()),sort_keys=True))
if __name__=='__main__':main()
