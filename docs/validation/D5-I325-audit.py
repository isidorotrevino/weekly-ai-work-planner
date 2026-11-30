#!/usr/bin/env python3
"""I325 IPD03 documentary preparation only; no historical audit or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='24efc6a600234b8a0f58d3f9dcbb63177dee3e51'
PLAN=P+'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
PRIOR=P+'D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY-CANDIDATE.json'
PRIOR_REVIEW=P+'D5-I298-I297-documentary-review.json'
LATEST=P+'D5-I324-I323-documentary-review.json'
OLD_SEAL=P+'D5-I324-integrity.json'
CANDIDATE=P+'D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json'
CHECK=P+'D5-I325-preparation-check.json'
AUDIT=P+'D5-I325-audit.py'
SEAL=P+'D5-I325-integrity.json'
DOC='docs/design/D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE.md'
FILES={CANDIDATE,CHECK,AUDIT,SEAL,DOC}
PRIOR_FILES={LATEST,OLD_SEAL,P+'D5-I324-I323-source-reconstruction.json',P+'D5-I324-audit.py','docs/design/D5-I324-I323-IPD02-OPERATOR-ELIGIBILITY-REENTRY-REVIEW.md'}
STATUS='PASS_STATIC_SOURCE_ONLY_I319_IPD03_RECIPIENTS_CONTACT_EVIDENCE_PREPARED_NO_GENUINE_SOURCE_REVIEW_GRANT_OR_ADMISSION'
CHAIN_FIELDS=['supplied_candidate_human_aliases_and_ambiguities_claim',
 'existing_project_context_knowledge_or_record_custody_function',
 'existing_contact_authority_body_and_complete_antecedents_or_exact_gap',
 'exact_clause_locator_and_IPD01_contact_faculty_scope_match',
 'finite_recipient_source_function_scope_mapping_and_unresolved_duplicates',
 'source_validity_currentness_revocation_claim_and_limits',
 'provider_custodian_provenance_and_own_read_supply_access_basis',
 'raw_bytes_supplied_digest_and_separate_authenticity_claims',
 'affected_dependencies_assumptions_changes_or_conflicts',
 'actual_competent_own_review_identity_contact_scope_reasons_body']
EXTRA_CONTROLS=[
 'I319_IPD03_action_exact_IPD01_material_dependency_not_prior_grant_or_new_gate',
 'historical_I297_I298_basis_not_superseded_or_genuine_contact_authority',
 'eight_coverage_cards_and_guides_not_mandatory_full_proof_for_first_legitimate_lead',
 'optional_recipient_mapping_not_approved_roster_intake_or_contact_permission',
 'human_identity_or_record_availability_not_contact_faculty_or_private_access',
 'no_EA01_R06_R08_nomination_enrollment_or_role_prerequisite_to_supply_lead',
 'no_person_or_alias_merge_unique_human_count_or_distinctness_inferred_from_string_account_endpoint',
 'IPD04_owns_channel_endpoint_custodian_evidence_IPD09_joint_recipients_channel_payload_approval',
 'IPD01_documentary_candidates_not_genuine_contact_chain_or_scope_match_review',
 'IPD01_material_dependency_not_approval_first_gate_for_legitimate_lead_or_empty_preparation']

def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)
def input_pins():return {**rd(P+'D5-I324-I323-source-reconstruction.json')['input_pins'],**{p:sha(p) for p in PRIOR_FILES}}

def build():
    plan,prior=rd(PLAN),rd(PRIOR)
    action=plan['evidence_actions'][2]
    return dict(schema='d5.i325-ipd03-recipients-contact-evidence-candidate.v1',increment='I325',date='2026-11-30',timezone='Europe/Madrid',
      base_commit=BASE,candidate_id='IPD319-03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE-01',status=STATUS,
      action_source=pin(PLAN,'/evidence_actions/2'),exact_action=action,
      original_unit_source=action['original_unit_source'],exact_original_unit=action['exact_original_unit'],
      latest_review=pin(LATEST),historical_candidate=pin(PRIOR),historical_documentary_review=pin(PRIOR_REVIEW),input_pins=input_pins(),
      material_preparation_dependencies=action['original_material_dependencies'],
      issuer_dependency=dict(original_action_source=pin(PLAN,'/evidence_actions/0'),
        required_material=plan['evidence_actions'][0]['material_to_supply_or_rule_to_review'],
        documentary_candidate=pin(P+'D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE.json'),
        documentary_review=pin(P+'D5-I322-I321-documentary-review.json'),
        documentary_basis_not_genuine_IPD01_chain_review_or_grant=True,
        actual_genuine_IPD01_chain_or_faculty=None,actual_recipient_contact_scope_match_review=None,
        IPD01_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation=False),
      coverage_cards=[dict(id=c['id'],topic=c['topic'],source=pin(PRIOR,'/evidence_cards/'+str(i)),
          exact_documentary_coverage=c,actual_material_received=None,actual_genuine_own_review=None,provided=False,verified=False)
          for i,c in enumerate(prior['evidence_cards'])],
      source_record_guide=plan['source_record_guide'],
      recipient_contact_inventory=dict(actual_candidate_humans_or_aliases=[],actual_source_function_contact_mappings=[],
        actual_approved_recipient_list=None,actual_external_candidate_inventory_or_count=None,
        actual_genuine_contact_review=None,actual_contact_granted=False,
        no_alias_merge_or_unique_human_inference_from_strings_accounts_or_endpoints=True),
      recipient_contact_mapping_guide=dict(fields=CHAIN_FIELDS,actual_mapping={k:None for k in CHAIN_FIELDS},
        actual_record_created=False,actual_material_received=False,actual_verified_or_accepted=False,
        optional_not_prerequisite_for_first_legitimate_lead=True,
        complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision=True),
      conditional_dispositions=plan['conditional_dispositions'],
      first_genuine_input=plan['first_genuine_input'],access_controls=plan['access_controls'],
      preserved_requirements=plan['preserved_requirements'],original_payload_sources=plan['original_payload_sources'],
      inherited_plan_state=plan['actual_state'],
      actual_state=dict(context=None,canonical_human_recipients_or_aliases=None,context_custody_and_contact_authority_bodies=None,
        source_provider_custodian_or_provenance=None,own_access_basis=None,identity_function_contact_faculty_scope_or_currentness_verified=None,
        actual_competent_reviewer_or_body=None,external_complete_source_inventory=None,
        sources_received=[],own_reviews=[],reasoned_decisions=[],gaps_or_changes=[],
        IPD03_satisfied=False,IPD03_completed=False,I319_action_performed=False,
        other_IPD_bindings_satisfied=0,actual_IPD09_grant=False,actual_attempts=0,
        request_sent=False,handoff_sent=False,IP01_completed=False,IP02_started=False,SD01_active=True),
      scope_controls={**plan['scope_controls'],**{k:True for k in EXTRA_CONTROLS}},
      producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
      current_effect={**rd(LATEST)['current_effect'],'I319_IPD03_recipients_contact_evidence_documentary_prepared':True},
      publication=dict(commit_and_push_requested=True,publication_not_genuine_source_receipt_identity_faculty_review_grant_or_acceptance=True))

def inspect(d):
    # Exact preparation contract and original source/phase checks; not genuine independent sufficiency review.
    assert d==build(),'preparation contract changed'
    plan,original,prior=rd(PLAN),rd(ORIGINAL),rd(PRIOR)
    assert d['exact_action']['id']=='IPD03' and d['material_preparation_dependencies']==['IPD01']
    assert d['exact_original_unit']==original['resolution_units'][2]==prior['exact_unit']
    assert rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    dependency=d['issuer_dependency']
    assert rd(dependency['documentary_review']['path'])['subject']==dependency['documentary_candidate']
    assert rd(dependency['documentary_candidate']['path'])['actual_state']['IPD01_satisfied'] is False
    assert d['exact_action']['original_material_dependencies']==['IPD01']
    assert len(d['coverage_cards'])==8 and [c['id'] for c in d['coverage_cards']]==['R%02d'%i for i in range(1,9)]
    assert d['first_genuine_input']==original['first_genuine_input'] and d['access_controls']==original['access_controls']
    assert d['source_record_guide']['optional_guide_not_prerequisite_for_legitimate_lead'] is True
    assert d['recipient_contact_mapping_guide']['optional_not_prerequisite_for_first_legitimate_lead'] is True
    assert len(d['preserved_requirements'])==17 and len(d['preserved_requirements']['preserved_critical_boundaries'])==18
    q=rd(d['original_payload_sources']['message']['path'])
    note=q['exact_proposed_message']['exact_requirement'];raw=note['text'].encode('utf-8')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256']
    files=q['exact_proposed_attachments'];assert len(files)==8 and sum(f['bytes'] for f in files)==839704
    for f in files:assert f['whole_document'] is True and len((ROOT/f['path']).read_bytes())==f['bytes'] and sha(f['path'])==f['sha256']
    return dict(original_IPD03_actions=1,material_preparation_dependencies=1,coverage_cards=8,
      source_guide_fields=9,optional_recipient_mapping_fields=10,conditional_dispositions=4,scope_controls=len(d['scope_controls']),
      input_pins=1430,preserved_published_files=1115,original_payload_raw_bytes=842209,
      actual_material_receipts=0,external_genuine_body_count=None,IPD03_satisfied=False,
      actual_IPD09_grant=False,actual_attempts=0,actual_dispatch=False,D5_closed=False)

CASES=[]
for i in range(8):
    CASES.extend([('coverage_%d_received'%i,('coverage_cards',i,'actual_material_received'),{}),
      ('coverage_%d_verified'%i,('coverage_cards',i,'verified'),True),
      ('coverage_%d_scope_removed'%i,('coverage_cards',i,'exact_documentary_coverage','review_boundary'),'INVENTED')])
for k in list(rd(PLAN)['scope_controls'])+EXTRA_CONTROLS:CASES.append((k,('scope_controls',k),False))
CASES.extend([
 ('wrong_action',('action_source','json_pointer'),'/evidence_actions/0'),
 ('prior_grant_dependency',('material_preparation_dependencies',),['IPD09']),
 ('issuer_dependency_removed',('material_preparation_dependencies',),[]),
 ('candidate_person_invented',('recipient_contact_inventory','actual_candidate_humans_or_aliases'),['INVENTED']),
 ('recipient_roster_approved',('recipient_contact_inventory','actual_approved_recipient_list'),[]),
 ('external_candidates_zero',('recipient_contact_inventory','actual_external_candidate_inventory_or_count'),0),
 ('contact_granted',('recipient_contact_inventory','actual_contact_granted'),True),
 ('alias_inference_allowed',('recipient_contact_inventory','no_alias_merge_or_unique_human_inference_from_strings_accounts_or_endpoints'),False),
 ('issuer_chain_invented',('issuer_dependency','actual_genuine_IPD01_chain_or_faculty'),{}),
 ('issuer_scope_review_invented',('issuer_dependency','actual_recipient_contact_scope_match_review'),{}),
 ('issuer_approval_first',('issuer_dependency','IPD01_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation'),True),
 ('guide_required',('recipient_contact_mapping_guide','optional_not_prerequisite_for_first_legitimate_lead'),False),
 ('guide_received',('recipient_contact_mapping_guide','actual_material_received'),True),
 ('source_clause_invented',('recipient_contact_mapping_guide','actual_mapping','exact_clause_locator_and_IPD01_contact_faculty_scope_match'),'INVENTED'),
 ('positive_review_waived',('recipient_contact_mapping_guide','complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision'),False),
 ('recipients_invented',('actual_state','canonical_human_recipients_or_aliases'),'INVENTED'),
 ('authority_body_invented',('actual_state','context_custody_and_contact_authority_bodies'),{}),
 ('external_count_zero',('actual_state','external_complete_source_inventory'),0),
 ('genuine_review_created',('actual_state','own_reviews'),[{}]),
 ('genuine_defer_created',('actual_state','reasoned_decisions'),['DEFER']),
 ('IPD03_satisfied',('actual_state','IPD03_satisfied'),True),
 ('I319_action_performed',('actual_state','I319_action_performed'),True),
 ('IPD09_grant',('actual_state','actual_IPD09_grant'),True),
 ('request_sent',('actual_state','request_sent'),True),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('external_inquiry_granted',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)])

def verify_pins(pins):
    assert len(pins)==1430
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
    return dict(schema='d5.i325-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/source/unit/coverage/phase/raw-payload checks;no historical audit execution,semantic independent review or genuine recipient identity/contact faculty/sufficiency decision.',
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1110'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1115 and seal['preserved_published1115']==preserved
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
