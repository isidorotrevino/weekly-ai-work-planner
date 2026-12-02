#!/usr/bin/env python3
"""I327 IPD04 documentary preparation only; no historical audit or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='2cda5cd27bba5b980ebe5df26abc489b70d7957d'
PLAN=P+'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
ORIGINAL=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
PRIOR=P+'D5-I299-IPD04-CHANNEL-UNIQUE-ENDPOINTS-CUSTODIAN-CANDIDATE.json'
PRIOR_REVIEW=P+'D5-I300-I299-documentary-review.json'
LATEST=P+'D5-I326-I325-documentary-review.json'
OLD_SEAL=P+'D5-I326-integrity.json'
CANDIDATE=P+'D5-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json'
CHECK=P+'D5-I327-preparation-check.json'
AUDIT=P+'D5-I327-audit.py'
SEAL=P+'D5-I327-integrity.json'
DOC='docs/design/D5-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE.md'
FILES={CANDIDATE,CHECK,AUDIT,SEAL,DOC}
PRIOR_FILES={LATEST,OLD_SEAL,P+'D5-I326-I325-source-reconstruction.json',P+'D5-I326-audit.py','docs/design/D5-I326-I325-IPD03-RECIPIENTS-CONTACT-REENTRY-REVIEW.md'}
STATUS='PASS_STATIC_SOURCE_ONLY_I319_IPD04_CHANNEL_ENDPOINTS_CUSTODIAN_EVIDENCE_PREPARED_NO_GENUINE_SOURCE_REVIEW_GRANT_OR_ADMISSION'
CHAIN_FIELDS=['existing_channel_identifier_type_and_policy_or_exact_gap',
 'finite_exact_recipient_endpoint_custodian_source_mapping',
 'supplied_endpoint_aliases_duplicates_and_genuine_identity_equivalence_evidence',
 'custodian_identity_function_and_preexisting_own_use_faculty_chain',
 'IPD01_IPD03_recipient_contact_channel_use_scope_correspondence',
 'required_transport_encoding_envelope_expansion_count_type_size_cost_service_constraints_and_unknowns',
 'source_validity_currentness_revocation_and_own_read_share_custody_provenance',
 'raw_bytes_supplied_digest_and_separate_authenticity_uniqueness_claims',
 'affected_dependencies_assumptions_changes_or_conflicts',
 'actual_competent_own_review_uniqueness_use_constraints_scope_reasons_body']
EXTRA_CONTROLS=[
 'I319_IPD04_action_exact_IPD01_IPD03_material_dependencies_not_prior_grants_or_new_gate',
 'historical_I299_I300_basis_not_superseded_or_genuine_channel_use_authority',
 'eight_coverage_cards_and_guides_not_mandatory_full_proof_for_first_legitimate_lead',
 'optional_channel_mapping_not_approved_endpoint_roster_intake_or_delivery_permission',
 'channel_label_availability_custodian_name_credentials_not_own_use_faculty_or_service_guarantee',
 'no_endpoint_dedup_normalization_equivalence_or_person_inferred_from_string_address_account_or_network_probe',
 'preserve_supplied_aliases_duplicates_conflicts_and_unknown_external_inventory_not_zero',
 'required_unknown_transport_encoding_envelope_expansion_count_type_size_cost_service_limits_defer_delivery',
 'raw842209_bytes_not_transport_Reader_global_cost_capacity_CPU900_proof_or_free_dedup',
 'no_service_backend_provider_path_selection_provision_credentials_probes_config_or_quota_workaround',
 'IPD01_IPD03_documentary_candidates_not_genuine_faculty_contact_or_scope_match_review',
 'material_dependencies_not_approval_first_gate_for_legitimate_lead_or_empty_preparation_IPD09_joint_exact_approval']

def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)
def input_pins():return {**rd(P+'D5-I326-I325-source-reconstruction.json')['input_pins'],**{p:sha(p) for p in PRIOR_FILES}}

def build():
    plan,prior=rd(PLAN),rd(PRIOR)
    action=plan['evidence_actions'][3]
    return dict(schema='d5.i327-ipd04-channel-endpoints-custodian-evidence-candidate.v1',increment='I327',date='2026-12-02',timezone='Europe/Madrid',
      base_commit=BASE,candidate_id='IPD319-04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE-01',status=STATUS,
      action_source=pin(PLAN,'/evidence_actions/3'),exact_action=action,
      original_unit_source=action['original_unit_source'],exact_original_unit=action['exact_original_unit'],
      latest_review=pin(LATEST),historical_candidate=pin(PRIOR),historical_documentary_review=pin(PRIOR_REVIEW),input_pins=input_pins(),
      material_preparation_dependencies=action['original_material_dependencies'],
      recipient_dependency=dict(original_action_source=pin(PLAN,'/evidence_actions/2'),
        required_material=plan['evidence_actions'][2]['material_to_supply_or_rule_to_review'],
        documentary_candidate=pin(P+'D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json'),
        documentary_review=pin(P+'D5-I326-I325-documentary-review.json'),
        documentary_basis_not_genuine_canonical_recipient_contact_review_or_grant=True,
        actual_genuine_recipient_contact_mapping=None,actual_channel_scope_match_review=None,
        IPD03_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation=False),
      issuer_dependency=dict(original_action_source=pin(PLAN,'/evidence_actions/0'),
        required_material=plan['evidence_actions'][0]['material_to_supply_or_rule_to_review'],
        documentary_candidate=pin(P+'D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE.json'),
        documentary_review=pin(P+'D5-I322-I321-documentary-review.json'),
        documentary_basis_not_genuine_IPD01_chain_review_or_grant=True,
        actual_genuine_IPD01_chain_or_faculty=None,actual_channel_use_scope_match_review=None,
        IPD01_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation=False),
      coverage_cards=[dict(id=c['id'],topic=c['topic'],source=pin(PRIOR,'/evidence_cards/'+str(i)),
          exact_documentary_coverage=c,actual_material_received=None,actual_genuine_own_review=None,provided=False,verified=False)
          for i,c in enumerate(prior['evidence_cards'])],
      source_record_guide=plan['source_record_guide'],
      channel_endpoint_inventory=dict(actual_proposed_exact_endpoints=[],actual_recipient_endpoint_channel_custodian_mappings=[],
        actual_approved_endpoint_list=None,actual_external_endpoint_inventory_or_count=None,
        actual_genuine_channel_use_constraint_review=None,actual_use_or_delivery_granted=False,actual_channel_selected_or_provisioned=False,
        actual_transport_fit_verified=False,actual_required_constraint_inventory=None,
        no_endpoint_dedup_normalization_or_equivalence_inferred_from_strings=True),
      channel_endpoint_mapping_guide=dict(fields=CHAIN_FIELDS,actual_mapping={k:None for k in CHAIN_FIELDS},
        actual_record_created=False,actual_material_received=False,actual_verified_or_accepted=False,
        optional_not_prerequisite_for_first_legitimate_lead=True,
        complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision=True),
      conditional_dispositions=plan['conditional_dispositions'],
      first_genuine_input=plan['first_genuine_input'],access_controls=plan['access_controls'],
      preserved_requirements=plan['preserved_requirements'],original_payload_sources=plan['original_payload_sources'],
      inherited_plan_state=plan['actual_state'],
      actual_state=dict(context=None,channel_endpoints_or_custodian=None,channel_use_contact_policy_or_contract_bodies=None,
        source_provider_custodian_or_provenance=None,own_access_basis=None,uniqueness_use_faculty_constraints_scope_or_currentness_verified=None,
        actual_competent_reviewer_or_body=None,external_complete_source_inventory=None,
        sources_received=[],own_reviews=[],reasoned_decisions=[],gaps_or_changes=[],
        IPD04_satisfied=False,IPD04_completed=False,I319_action_performed=False,
        other_IPD_bindings_satisfied=0,actual_IPD09_grant=False,actual_attempts=0,
        request_sent=False,handoff_sent=False,IP01_completed=False,IP02_started=False,SD01_active=True),
      scope_controls={**plan['scope_controls'],**{k:True for k in EXTRA_CONTROLS}},
      producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
      current_effect={**rd(LATEST)['current_effect'],'I319_IPD04_channel_endpoints_custodian_evidence_documentary_prepared':True},
      publication=dict(commit_and_push_requested=True,publication_not_genuine_source_receipt_identity_faculty_review_grant_or_acceptance=True))

def inspect(d):
    # Exact preparation contract and original source/phase checks; not genuine independent sufficiency review.
    assert d==build(),'preparation contract changed'
    plan,original,prior=rd(PLAN),rd(ORIGINAL),rd(PRIOR)
    assert d['exact_action']['id']=='IPD04' and d['material_preparation_dependencies']==['IPD01','IPD03']
    assert d['exact_original_unit']==original['resolution_units'][3]==prior['exact_unit']
    assert rd(PRIOR_REVIEW)['subject']==pin(PRIOR)
    dependency=d['issuer_dependency']
    assert rd(dependency['documentary_review']['path'])['subject']==dependency['documentary_candidate']
    assert rd(dependency['documentary_candidate']['path'])['actual_state']['IPD01_satisfied'] is False
    assert d['exact_action']['original_material_dependencies']==['IPD01','IPD03']
    dep=d['recipient_dependency']
    assert rd(dep['documentary_review']['path'])['subject']==dep['documentary_candidate']
    assert rd(dep['documentary_candidate']['path'])['actual_state']['IPD03_satisfied'] is False
    assert len(d['coverage_cards'])==8 and [c['id'] for c in d['coverage_cards']]==['C%02d'%i for i in range(1,9)]
    assert d['first_genuine_input']==original['first_genuine_input'] and d['access_controls']==original['access_controls']
    assert d['source_record_guide']['optional_guide_not_prerequisite_for_legitimate_lead'] is True
    assert d['channel_endpoint_mapping_guide']['optional_not_prerequisite_for_first_legitimate_lead'] is True
    assert len(d['preserved_requirements'])==17 and len(d['preserved_requirements']['preserved_critical_boundaries'])==18
    q=rd(d['original_payload_sources']['message']['path'])
    note=q['exact_proposed_message']['exact_requirement'];raw=note['text'].encode('utf-8')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256']
    files=q['exact_proposed_attachments'];assert len(files)==8 and sum(f['bytes'] for f in files)==839704
    for f in files:assert f['whole_document'] is True and len((ROOT/f['path']).read_bytes())==f['bytes'] and sha(f['path'])==f['sha256']
    return dict(original_IPD04_actions=1,material_preparation_dependencies=2,coverage_cards=8,
      source_guide_fields=9,optional_channel_mapping_fields=10,conditional_dispositions=4,scope_controls=len(d['scope_controls']),
      input_pins=1440,preserved_published_files=1125,original_payload_raw_bytes=842209,
      actual_material_receipts=0,external_genuine_body_count=None,IPD04_satisfied=False,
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
 ('recipient_dependency_waived',('material_preparation_dependencies',),['IPD01']),
 ('recipient_mapping_invented',('recipient_dependency','actual_genuine_recipient_contact_mapping'),{}),
 ('recipient_approval_first',('recipient_dependency','IPD03_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation'),True),
 ('channel_provisioned',('channel_endpoint_inventory','actual_channel_selected_or_provisioned'),True),
 ('transport_fit_invented',('channel_endpoint_inventory','actual_transport_fit_verified'),True),
 ('endpoint_invented',('channel_endpoint_inventory','actual_proposed_exact_endpoints'),['INVENTED']),
 ('endpoint_roster_approved',('channel_endpoint_inventory','actual_approved_endpoint_list'),[]),
 ('external_endpoints_zero',('channel_endpoint_inventory','actual_external_endpoint_inventory_or_count'),0),
 ('use_granted',('channel_endpoint_inventory','actual_use_or_delivery_granted'),True),
 ('endpoint_equivalence_inferred',('channel_endpoint_inventory','no_endpoint_dedup_normalization_or_equivalence_inferred_from_strings'),False),
 ('issuer_chain_invented',('issuer_dependency','actual_genuine_IPD01_chain_or_faculty'),{}),
 ('issuer_scope_review_invented',('issuer_dependency','actual_channel_use_scope_match_review'),{}),
 ('issuer_approval_first',('issuer_dependency','IPD01_already_satisfied_or_IPD09_granted_required_for_lead_or_empty_preparation'),True),
 ('guide_required',('channel_endpoint_mapping_guide','optional_not_prerequisite_for_first_legitimate_lead'),False),
 ('guide_received',('channel_endpoint_mapping_guide','actual_material_received'),True),
 ('source_clause_invented',('channel_endpoint_mapping_guide','actual_mapping','IPD01_IPD03_recipient_contact_channel_use_scope_correspondence'),'INVENTED'),
 ('positive_review_waived',('channel_endpoint_mapping_guide','complete_actually_required_bodies_chain_and_own_review_still_required_for_positive_decision'),False),
 ('channel_endpoints_invented',('actual_state','channel_endpoints_or_custodian'),'INVENTED'),
 ('authority_body_invented',('actual_state','channel_use_contact_policy_or_contract_bodies'),{}),
 ('external_count_zero',('actual_state','external_complete_source_inventory'),0),
 ('genuine_review_created',('actual_state','own_reviews'),[{}]),
 ('genuine_defer_created',('actual_state','reasoned_decisions'),['DEFER']),
 ('IPD04_satisfied',('actual_state','IPD04_satisfied'),True),
 ('I319_action_performed',('actual_state','I319_action_performed'),True),
 ('IPD09_grant',('actual_state','actual_IPD09_grant'),True),
 ('request_sent',('actual_state','request_sent'),True),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('external_inquiry_granted',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)])

def verify_pins(pins):
    assert len(pins)==1440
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
    return dict(schema='d5.i327-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/source/unit/coverage/phase/raw-payload checks;no historical audit execution,semantic independent review or genuine channel uniqueness/use faculty/constraint sufficiency decision.',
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1120'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1125 and seal['preserved_published1125']==preserved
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
