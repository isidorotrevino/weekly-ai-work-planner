#!/usr/bin/env python3
"""I321 IPD01 documentary preparation only; no historical audit or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='4f11270c8d33ce47d76992b139e1063524e1a8b0'
PLAN=P+'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
PRIOR=P+'D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY-CANDIDATE.json'
PRIOR_REVIEW=P+'D5-I294-I293-documentary-review.json'
LATEST=P+'D5-I320-I319-documentary-review.json'
OLD_SEAL=P+'D5-I320-integrity.json'
CANDIDATE=P+'D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE.json'
CHECK=P+'D5-I321-preparation-check.json'
AUDIT=P+'D5-I321-audit.py'
SEAL=P+'D5-I321-integrity.json'
DOC='docs/design/D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE.md'
FILES={CANDIDATE,CHECK,AUDIT,SEAL,DOC}
PRIOR_FILES={LATEST,OLD_SEAL,P+'D5-I320-I319-source-reconstruction.json',P+'D5-I320-audit.py','docs/design/D5-I320-I319-IPD-EVIDENCE-PLAN-REENTRY-REVIEW.md'}
STATUS='PASS_STATIC_SOURCE_ONLY_I319_IPD01_ISSUER_AUTHORITY_EVIDENCE_PREPARED_NO_GENUINE_SOURCE_REVIEW_GRANT_OR_ADMISSION'
CHAIN_FIELDS=['existing_body_reference_and_complete_antecedents_or_exact_gap',
 'canonical_human_aliases_and_ambiguities_claim','exact_source_clause_locator_and_original_claim',
 'preexisting_faculty_chain_link_and_documentary_contact_action',
 'competence_appointment_allowed_denied_scope_and_limits',
 'source_validity_currentness_revocation_claim_and_unknowns',
 'provider_custodian_provenance_and_own_read_supply_access_basis',
 'raw_bytes_supplied_digest_and_separate_authenticity_claims',
 'affected_dependencies_assumptions_changes_or_conflicts',
 'actual_competent_own_review_source_faculty_scope_reasons_body']
EXTRA_CONTROLS=[
 'I319_IPD01_action_exact_zero_material_dependencies_not_new_binding_or_gate',
 'historical_I293_I294_basis_not_superseded_or_genuine_authority',
 'eight_coverage_cards_not_mandatory_full_proof_for_first_legitimate_lead',
 'optional_chain_clause_mapping_not_authority_body_receipt_or_source_verification',
 'issuer_faculty_evidence_not_exercise_of_IPD09_grant_or_EA_A01_acceptance']

def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)
def input_pins():return {**rd(P+'D5-I320-I319-source-reconstruction.json')['input_pins'],**{p:sha(p) for p in PRIOR_FILES}}

def build():
    plan,prior=rd(PLAN),rd(PRIOR)
    action=plan['evidence_actions'][0]
    return dict(schema='d5.i321-ipd01-issuer-authority-evidence-candidate.v1',increment='I321',date='2026-11-30',timezone='Europe/Madrid',
      base_commit=BASE,candidate_id='IPD319-01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE-01',status=STATUS,
      action_source=pin(PLAN,'/evidence_actions/0'),exact_action=action,
      original_unit_source=action['original_unit_source'],exact_original_unit=action['exact_original_unit'],
      latest_review=pin(LATEST),historical_candidate=pin(PRIOR),historical_documentary_review=pin(PRIOR_REVIEW),input_pins=input_pins(),
      material_preparation_dependencies=action['original_material_dependencies'],
      coverage_cards=[dict(id=c['id'],topic=c['topic'],source=pin(PRIOR,'/evidence_cards/'+str(i)),
          exact_documentary_coverage=c,actual_material_received=None,actual_genuine_own_review=None,provided=False,verified=False)
          for i,c in enumerate(prior['evidence_cards'])],
      source_record_guide=plan['source_record_guide'],
      chain_clause_mapping_guide=dict(fields=CHAIN_FIELDS,actual_mapping={k:None for k in CHAIN_FIELDS},
        actual_record_created=False,actual_material_received=False,actual_verified_or_accepted=False,
        optional_not_prerequisite_for_first_legitimate_lead=True,
        complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision=True),
      conditional_dispositions=plan['conditional_dispositions'],
      first_genuine_input=plan['first_genuine_input'],access_controls=plan['access_controls'],
      preserved_requirements=plan['preserved_requirements'],original_payload_sources=plan['original_payload_sources'],
      inherited_plan_state=plan['actual_state'],
      actual_state=dict(context=None,canonical_human_issuer_or_aliases=None,preexisting_authority_body_or_chain=None,
        source_provider_custodian_or_provenance=None,own_access_basis=None,competence_faculty_scope_or_currentness_verified=None,
        actual_competent_reviewer_or_body=None,external_complete_source_inventory=None,
        sources_received=[],own_reviews=[],reasoned_decisions=[],gaps_or_changes=[],
        IPD01_satisfied=False,IPD01_completed=False,I319_action_performed=False,
        other_IPD_bindings_satisfied=0,actual_IPD09_grant=False,actual_attempts=0,
        request_sent=False,handoff_sent=False,IP01_completed=False,IP02_started=False,SD01_active=True),
      scope_controls={**plan['scope_controls'],**{k:True for k in EXTRA_CONTROLS}},
      producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
      current_effect={**rd(LATEST)['current_effect'],'I319_IPD01_issuer_authority_evidence_documentary_prepared':True},
      publication=dict(commit_and_push_requested=True,publication_not_genuine_source_receipt_identity_faculty_review_grant_or_acceptance=True))

def inspect(d):
    # Exact preparation contract and original source/phase checks; not genuine independent sufficiency review.
    assert d==build(),'preparation contract changed'
    plan,original,prior=rd(PLAN),rd(ORIGINAL),rd(PRIOR)
    assert d['exact_action']['id']=='IPD01' and d['material_preparation_dependencies']==[]
    assert d['exact_original_unit']==original['resolution_units'][0]==prior['exact_unit']
    assert rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    assert len(d['coverage_cards'])==8 and [c['id'] for c in d['coverage_cards']]==['M%02d'%i for i in range(1,9)]
    assert d['first_genuine_input']==original['first_genuine_input'] and d['access_controls']==original['access_controls']
    assert d['source_record_guide']['optional_guide_not_prerequisite_for_legitimate_lead'] is True
    assert d['chain_clause_mapping_guide']['optional_not_prerequisite_for_first_legitimate_lead'] is True
    assert len(d['preserved_requirements'])==17 and len(d['preserved_requirements']['preserved_critical_boundaries'])==18
    q=rd(d['original_payload_sources']['message']['path'])
    note=q['exact_proposed_message']['exact_requirement'];raw=note['text'].encode('utf-8')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256']
    files=q['exact_proposed_attachments'];assert len(files)==8 and sum(f['bytes'] for f in files)==839704
    for f in files:assert f['whole_document'] is True and len((ROOT/f['path']).read_bytes())==f['bytes'] and sha(f['path'])==f['sha256']
    return dict(original_IPD01_actions=1,material_preparation_dependencies=0,coverage_cards=8,
      source_guide_fields=9,optional_chain_mapping_fields=10,conditional_dispositions=4,scope_controls=len(d['scope_controls']),
      input_pins=1410,preserved_published_files=1095,original_payload_raw_bytes=842209,
      actual_material_receipts=0,external_genuine_body_count=None,IPD01_satisfied=False,
      actual_IPD09_grant=False,actual_attempts=0,actual_dispatch=False,D5_closed=False)

CASES=[]
for i in range(8):
    CASES.extend([('coverage_%d_received'%i,('coverage_cards',i,'actual_material_received'),{}),
      ('coverage_%d_verified'%i,('coverage_cards',i,'verified'),True),
      ('coverage_%d_scope_removed'%i,('coverage_cards',i,'exact_documentary_coverage','review_boundary'),'INVENTED')])
for k in list(rd(PLAN)['scope_controls'])+EXTRA_CONTROLS:CASES.append((k,('scope_controls',k),False))
CASES.extend([
 ('wrong_action',('action_source','json_pointer'),'/evidence_actions/1'),
 ('prior_grant_dependency',('material_preparation_dependencies',),['IPD09']),
 ('guide_required',('chain_clause_mapping_guide','optional_not_prerequisite_for_first_legitimate_lead'),False),
 ('guide_received',('chain_clause_mapping_guide','actual_material_received'),True),
 ('source_clause_invented',('chain_clause_mapping_guide','actual_mapping','exact_source_clause_locator_and_original_claim'),'INVENTED'),
 ('positive_review_waived',('chain_clause_mapping_guide','complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision'),False),
 ('issuer_invented',('actual_state','canonical_human_issuer_or_aliases'),'INVENTED'),
 ('authority_body_invented',('actual_state','preexisting_authority_body_or_chain'),{}),
 ('external_count_zero',('actual_state','external_complete_source_inventory'),0),
 ('genuine_review_created',('actual_state','own_reviews'),[{}]),
 ('genuine_defer_created',('actual_state','reasoned_decisions'),['DEFER']),
 ('IPD01_satisfied',('actual_state','IPD01_satisfied'),True),
 ('I319_action_performed',('actual_state','I319_action_performed'),True),
 ('IPD09_grant',('actual_state','actual_IPD09_grant'),True),
 ('request_sent',('actual_state','request_sent'),True),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('external_inquiry_granted',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)])

def verify_pins(pins):
    assert len(pins)==1410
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
        node[path[-1]]=value
        try:inspect(m)
        except AssertionError:rejected.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return dict(schema='d5.i321-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/source/unit/coverage/phase/raw-payload checks;no historical audit execution,semantic independent review or genuine issuer/faculty/sufficiency decision.',
      publication_limit='Global exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.',current_effect=d['current_effect'])

def publication_check():
    baseline = rd(P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json')['publication_hygiene']['baseline_location_category_findings']
    result = subprocess.run(['python3','scripts/check-publication.py'],cwd=ROOT,text=True,capture_output=True)
    assert result.returncode == 1 and [s.strip() for s in result.stdout.splitlines() if s.startswith('  ')] == baseline
    checker = runpy.run_path(str(ROOT/'scripts/check-publication.py'))
    for path in FILES:
        raw = (ROOT/path).read_bytes()
        assert checker['check_path'](path) is None and len(raw) <= checker['MAX_TEXT_BYTES'] and b'\0' not in raw
        content = raw.decode()
        assert all(not pattern.search(content) for _,pattern in checker['SECRET_PATTERNS']),path
        assert all(checker['PLACEHOLDERS'].search(m.group(1)) for m in checker['CREDENTIAL_ASSIGNMENT'].finditer(content)),path
    return dict(global_exit=1,unchanged_historical_findings=37,new_file_findings=0,global_PASS=False)

def main():
    d=rd(CANDIDATE);verify_pins(d['input_pins']);assert preparation_check(d)==rd(CHECK)
    old=rd(OLD_SEAL);preserved={**old['preserved_published1090'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1095 and seal['preserved_published1095']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==d['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines())
    assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,checks=inspect(d),rejected_mutations=len(CASES),publication=publication_check()),sort_keys=True))
if __name__=='__main__':main()
