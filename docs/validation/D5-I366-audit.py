#!/usr/bin/env python3
"""Own documentary source checks only. No historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT=Path(__file__).resolve().parents[2]
CFG={'increment': 366,
 'prep': 365,
 'unit': 'IPD09',
 'index': 8,
 'mode': 'review',
 'base': '5b33f134062b48f21f7e94908969324fec5ac5c1',
 'subject_base': '6b4cc5fc9cfd86ff7878f1d7f1ba97c9a0c601fd',
 'plan': 'docs/validation/D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE.json',
 'original_plan': 'docs/validation/D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json',
 'original_units': 'docs/validation/D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json',
 'request': 'docs/validation/D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json',
 'prior': 'docs/validation/D5-I337-IPD09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE.json',
 'prior_review': 'docs/validation/D5-I338-I337-documentary-review.json',
 'latest_review': 'docs/validation/D5-I364-I363-documentary-review.json',
 'dependencies': [{'id': 'IPD01',
                   'index': 0,
                   'candidate': 'docs/validation/D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE-CANDIDATE.json',
                   'review': 'docs/validation/D5-I350-I349-documentary-review.json'},
                  {'id': 'IPD02',
                   'index': 1,
                   'candidate': 'docs/validation/D5-I351-IPD02-OPERATOR-AUTHORITY-EVIDENCE-CANDIDATE.json',
                   'review': 'docs/validation/D5-I352-I351-documentary-review.json'},
                  {'id': 'IPD03',
                   'index': 2,
                   'candidate': 'docs/validation/D5-I353-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json',
                   'review': 'docs/validation/D5-I354-I353-documentary-review.json'},
                  {'id': 'IPD04',
                   'index': 3,
                   'candidate': 'docs/validation/D5-I355-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json',
                   'review': 'docs/validation/D5-I356-I355-documentary-review.json'},
                  {'id': 'IPD05',
                   'index': 4,
                   'candidate': 'docs/validation/D5-I357-IPD05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE.json',
                   'review': 'docs/validation/D5-I358-I357-documentary-review.json'},
                  {'id': 'IPD06',
                   'index': 5,
                   'candidate': 'docs/validation/D5-I359-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json',
                   'review': 'docs/validation/D5-I360-I359-documentary-review.json'},
                  {'id': 'IPD07',
                   'index': 6,
                   'candidate': 'docs/validation/D5-I361-IPD07-VALIDITY-EVIDENCE-CANDIDATE.json',
                   'review': 'docs/validation/D5-I362-I361-documentary-review.json'},
                  {'id': 'IPD08',
                   'index': 7,
                   'candidate': 'docs/validation/D5-I363-IPD08-DENIALS-EVIDENCE-CANDIDATE.json',
                   'review': 'docs/validation/D5-I364-I363-documentary-review.json'},
                  {'id': 'IPD10',
                   'index': 9,
                   'candidate': 'docs/validation/D5-I339-IPD10-CHANGE-CONTROL-EVIDENCE-CANDIDATE.json',
                   'review': 'docs/validation/D5-I340-I339-documentary-review.json'},
                  {'id': 'IPD11',
                   'index': 10,
                   'candidate': 'docs/validation/D5-I341-IPD11-OUTCOME-TRACE-EVIDENCE-CANDIDATE.json',
                   'review': 'docs/validation/D5-I342-I341-documentary-review.json'},
                  {'id': 'IPD12',
                   'index': 11,
                   'candidate': 'docs/validation/D5-I343-IPD12-MISSING-BINDINGS-EVIDENCE-CANDIDATE.json',
                   'review': 'docs/validation/D5-I344-I343-documentary-review.json'}],
 'context': [],
 'clauses': ['Preexisting canonical',
             'Complete exact source bodies',
             'joint exact approval allowed',
             'Original exact I289',
             'no host/Git date',
             'One attempt',
             'not first-grant input',
             'not boolean/PASS/generic approval',
             'No action follows automatically'],
 'subject': 'docs/validation/D5-I365-IPD09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE.json',
 'subject_doc': 'docs/design/D5-I365-IPD09-EXACT-JOINT-DECISION-EVIDENCE.md',
 'report': 'docs/validation/D5-I366-I365-documentary-review.json',
 'reconstruction': 'docs/validation/D5-I366-I365-source-reconstruction.json',
 'seal': 'docs/validation/D5-I366-integrity.json',
 'old_seal': 'docs/validation/D5-I365-integrity.json',
 'files': ['docs/design/D5-I366-I365-IPD09-EXACT-JOINT-DECISION-REVIEW.md',
           'docs/validation/D5-I366-I365-documentary-review.json',
           'docs/validation/D5-I366-I365-source-reconstruction.json',
           'docs/validation/D5-I366-audit.py',
           'docs/validation/D5-I366-integrity.json'],
 'pin_count': 1635,
 'preserved_count': 1320,
 'status': 'PASS_STATIC_SOURCE_ONLY_I366_IPD09_DOCUMENTARY_REVIEW_NO_GENUINE_REVIEW_GRANT_OR_ADMISSION',
 'criteria': ['Exact I347 task and original I319 action/I291 unit/I289 requirement preserved.',
              'Original material dependencies only;current exact pairs and historical dependency contract '
              'distinct from genuine authority or satisfied flags.',
              'Every retained normative historical contract field checked separately against its frozen '
              'source;layout change is documentary only,not supersession or approval transfer.',
              'Once dependencias IPD01–IPD08/IPD10–IPD12 materiales, sin flags previamente satisfechos o '
              'grant anterior de sí mismo para decidir conjuntamente. Las tareas aún no preparadas en esta '
              'tanda mantienen sus bases históricas expresas; no hay referencias futuras.',
              'Nueve fichas B01–B09 y cuerpo de decisión vacíos; authorize-exact/reject/defer son opciones '
              'originales, ninguna seleccionada. No se fabrica actor, suficiencia, facultad, cuerpo o '
              'razones.',
              'Positiva requiere todo material realmente exigible del mismo scope y facultad propia genuina; '
              'rechazo/defer genuinos también exigen actor/facultad/cuerpo/razones, sin fabricar evidencia '
              'positiva. Decisión no implica dispatch automático.',
              'All actual source/review/decision/event fields and records preserve source negative state;no '
              'actor or authority invented.',
              'Own actual genuine material/work/review/decision/satisfaction/dispatch absent;attempts '
              'integer0,SD01 active.',
              'First legitimate context/reference/custodian/gap under own provenance/read-share-custody '
              'basis before DB01/IPD approval,identified issuer or full proof;no new intake/gate.',
              'Positive decision still requires actually required complete source bodies and competent own '
              'review;genuine reject/defer requires actual actor/faculty/body/reasons.',
              'Expected source not contact/fetch/private-access permission;independent exact own '
              'actor/source/channel/purpose/data/cost/access faculty needed.',
              'IPD09 genuine joint decision can bind material/endpoints without prior self-grant or future '
              'outcome;separate explicit genuinely authorized action before dispatch.',
              'One-attempt maximum not grant/known aggregate ceiling;uncertain/partial/failed/expired '
              'further action needs new decision,no free retry/reset/nondelivery presumption.',
              'IPD11 own trace rule/faculty before positive decision;actual outcome only after authorized '
              'performed future delivery,not predecision gap;no waiver.',
              'Original payload available842209 bytes,not reacquisition/extra latest attachments or '
              'fit/Reader/CPU900 proof.',
              '17 inherited sections/18 critical boundaries/14 exclusions,full DB01/A01/RT02-05/R06-R08 and '
              'affected A01-A08 invalidation retained.',
              'Private custody/content-publication own faculty;no auto commit or operational '
              'Reader/backend/ledger from documentary work.',
              'Both Readers/global costs/caps/guards/quotas/reserves and CE12 protected receipt boundary '
              'intact;no product/component/crypto/probe/config work.',
              'Same assistant documentary checks not independent actor,genuine competent authority review or '
              'R08 acceptance.',
              '1635 pins against frozen Git blobs/local hashes;1320 published files preserved;global same37 '
              'historical warnings,no new configured patterns.']}
FILES=set(CFG['files'])
BASE=CFG['base']

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path,pointer=''):
    return dict(path=path,sha256=sha(path),json_pointer=pointer)

def pointers(node):
    if isinstance(node,dict):
        if {'path','sha256','json_pointer'} <= node.keys():
            assert sha(node['path'])==node['sha256']
            if node['json_pointer']:
                value=rd(node['path'])
                for token in node['json_pointer'].split('/')[1:]:
                    token=token.replace('~1','/').replace('~0','~')
                    value=value[int(token)] if isinstance(value,list) else value[token]
        for value in node.values():pointers(value)
    elif isinstance(node,list):
        for value in node:pointers(value)

OMIT={'schema','increment','date','timezone','base_commit','candidate_id','status','action_source',
      'exact_action','original_unit_source','exact_original_unit','original_request','historical_candidate',
      'historical_documentary_review','latest_review','input_pins','material_preparation_dependencies',
      'producer','current_effect','publication','material_dependencies'}

def contract(source):
    return {k:v for k,v in rd(source).items() if k not in OMIT}

def validate_specific(c):
    unit=CFG['unit']
    if unit=='IPD08':
        cards=c['excluded_action_cards'];assert len(cards)==8
        for i,row in enumerate(cards,1):
            assert row['id']=='X%02d'%i and row['actual_own_review'] is None
            assert row['actually_accepted_or_incorporated_in_genuine_decision'] is False
        for row,clause in zip(cards,CFG['clauses']):assert clause in row['proposed_negative_scope']
        assert c['ambiguity_template']['execution_to_resolve_authorized'] is False
        assert c['actual_state']['original_negative_scope_locally_available'] is True
    elif unit=='IPD09':
        cards=c['exact_decision_binding_cards'];assert len(cards)==9
        for i,row in enumerate(cards,1):
            assert row['id']=='B%02d'%i and row['actual_genuine_binding_or_review'] is None
            assert row['complete_or_approved'] is False
            assert CFG['clauses'][i-1] in row['required_source_and_reasoned_binding']
        dispatch=c['separate_dispatch_boundary']
        assert dispatch['no_automatic_action_after_material_collection_review_or_decision'] is True
        assert dispatch['separate_explicit_genuinely_authorized_action_needed_before_dispatch'] is True
        assert dispatch['actual_dispatch_authorization_or_instruction'] is None
        assert c['actual_state']['actual_genuine_grant'] is False
        assert c['actual_state']['actual_selected_option'] is None
    elif unit=='IPD10':
        cards=c['affected_review_cards'];assert len(cards)==8
        for i,row in enumerate(cards,1):
            assert row['id']=='A%02d'%i and row['actual_affectedness_and_reason'] is None
            assert row['actual_review_or_dependency_invalidation'] is None
            assert row['affectedness_assessed'] is False and row['accepted_or_reapproved'] is False
        assert c['before_after_change_template']['actual_change_applied'] is False
        assert c['actual_state']['active_rebind_performed'] is False
        assert c['actual_state']['actual_changed_material_or_before_after_trace'] is None
    elif unit=='IPD11':
        cards=c['predecision_trace_rule_cards'];assert len(cards)==6
        for i,row in enumerate(cards,1):
            assert row['id']=='R%02d'%i and row['actual_own_authority_or_review'] is None
            assert row['genuinely_bound_or_approved'] is False
            assert CFG['clauses'][i-1] in row['proposed_rule']
        assert c['deferred_actual_outcome_template']['actual_genuine_delivery_performed'] is False
        assert c['deferred_actual_outcome_template']['actual_outcome_annotation_performed'] is False
    elif unit=='IPD12':
        cards=c['documentary_gap_inventory'];assert len(cards)==12
        for i,row in enumerate(cards,1):
            assert row['id']=='IPD%02d'%i and row['binding_satisfied'] is False
            assert row['actual_own_sufficiency_or_gap_review'] is None
            assert row['actual_genuine_reasoned_decision'] is None
        assert cards[4]['local_exact_payload_bytes_available_only'] is True
        assert cards[10]['not_yet_due_actual_outcome_excluded_from_predecision_gap'] is True
        assert c['actual_state']['actual_external_genuine_body_count'] is None
    for key in ['exact_phase_split','trace_phase_split']:
        if key in c:
            split=c[key]
            assert split['actual_outcome_requires_separate_genuine_authorization_and_performed_delivery'] is True
            assert split['actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite'] is True
            assert split['missing_required_trace_rule_or_own_scope_still_blocks_positive_decision'] is True
            assert split['IPD12_missing_predecision_bindings_does_not_include_not_yet_due_actual_outcome'] is True
            assert split['actual_delivery_outcome'] is None and split['actual_receipt'] is None
    if 'excluded_future_event_fields' in c:
        assert c['excluded_future_event_fields']['not_yet_due_event_missing_is_not_predecision_gap'] is True
        assert c['excluded_future_event_fields']['required_own_trace_rule_and_authority_not_waived'] is True
    assert c['actual_state']['actual_attempt_count']==0
    assert type(c['actual_state']['actual_attempt_count']) is int
    assert c['actual_state']['actual_'+unit+'_satisfied'] is False
    assert c['actual_state']['actual_'+unit+'_completed'] is False
    assert c['actual_state']['actual_I319_genuine_action_performed'] is False
    assert all(v==[] for v in c['actual_records'].values())
    assert all(s['performed'] is False and s['actual_result'] is None for s in c['conditional_future_steps'])
    assert all(s['performed'] is False and s['actual_result'] is None for s in c['conditional_dispositions'])

def inspect(d):
    plan=rd(CFG['plan']);task=plan['acquisition_tasks'][CFG['index']]
    prior=rd(CFG['prior']);unit=CFG['unit'];i=CFG['index']
    assert d['schema']=='d5.i%d-evidence-candidate.v1'%CFG['prep']
    assert d['increment']=='I%d'%CFG['prep'] and d['date']=='2026-12-07'
    assert d['timezone']=='Europe/Madrid' and d['base_commit']==CFG['subject_base']
    assert d['task_source']==pin(CFG['plan'],'/acquisition_tasks/'+str(i))
    assert d['exact_acquisition_task']==task and task['id']==unit
    assert task['exact_original_action']==rd(CFG['original_plan'])['evidence_actions'][i]
    assert task['exact_original_action']['exact_original_unit']==rd(CFG['original_units'])['resolution_units'][i]
    assert task['exact_original_action']['exact_original_unit']['exact_requirement']==rd(CFG['request'])['authorization_binding_requirements'][i]
    assert d['historical_candidate']==pin(CFG['prior'])
    assert d['historical_documentary_review']==pin(CFG['prior_review'])
    assert rd(CFG['prior_review'])['subject']==pin(CFG['prior'])
    assert d['material_preparation_dependencies']==task['original_material_dependencies']
    assert [x['id'] for x in d['material_dependencies']]==task['original_material_dependencies']
    assert d['historical_dependency_contract']==prior['material_dependencies']
    for dep,expected in zip(d['material_dependencies'],CFG['dependencies']):
        assert dep['id']==expected['id']
        assert dep['task_source']==pin(CFG['plan'],'/acquisition_tasks/'+str(expected['index']))
        assert dep['candidate_source']==pin(expected['candidate'])
        assert dep['documentary_review_source']==pin(expected['review'])
        assert rd(expected['review'])['subject']==pin(expected['candidate'])
        assert dep['genuine_approval_or_review'] is None and dep['binding_satisfied'] is False
        assert dep['local_payload_available_only'] is (expected['id']=='IPD05')
    expected_contract=contract(CFG['prior'])
    assert set(d['evidence_contract'])==set(expected_contract)
    for key,value in expected_contract.items():assert d['evidence_contract'][key]==value,key
    validate_specific(d['evidence_contract'])
    assert d['source_record_guide']==plan['source_record_guide']
    assert d['first_material_packet']==plan['first_material_packet']
    packet=d['first_material_packet']
    assert packet['actual_external_inquiry_authorized'] is False and packet['actual_material_received'] is False
    assert packet['identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead'] is True
    assert packet['complete_source_chain_and_own_review_required_for_positive_decision'] is True
    assert d['preserved_requirements']==plan['preserved_requirements']
    assert len(d['preserved_requirements'])==17 and len(d['preserved_requirements']['preserved_critical_boundaries'])==18
    assert d['first_genuine_input']==plan['first_genuine_input']
    assert d['access_controls']==plan['access_controls']
    assert d['original_payload_sources']==plan['original_payload_sources']
    assert d['original_payload_sources']['total_raw_bytes']==842209
    assert d['actual_state']==dict(genuine_material_received=False,genuine_task_performed=False,
        genuine_task_completed=False,genuine_own_review=None,genuine_reasoned_decision=None,
        binding_satisfied=False,actual_attempts=0,actual_dispatch=False,SD01_active=True)
    assert type(d['actual_state']['actual_attempts']) is int
    assert d['execution_authorized_by_candidate'] is False
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,
        competent_authority_review=False,separate_R08_acceptance=False)
    assert d['scope_controls']==plan['scope_controls']
    assert all(v is True for v in d['scope_controls'].values())
    assert d['current_context']==[pin(f) for f in CFG['context']]
    assert d['latest_review']==pin(CFG['latest_review'])
    assert d['current_effect']=={**rd(CFG['latest_review'])['current_effect'],
        'I%d_%s_documentary_prepared'%(CFG['prep'],unit):True}
    for marker in ['No admisión mantenida','no es review genuina','Sin ejecutar producto ni componentes']:
        assert marker in (ROOT/CFG['subject_doc']).read_text(),marker
    return dict(unit=unit,material_dependencies=len(d['material_dependencies']),
        contract_fields=len(expected_contract),scope_controls=len(d['scope_controls']),
        genuine_material_received=False,genuine_task_performed=False,binding_satisfied=False,
        actual_attempts=0,actual_dispatch=False,D5_closed=False)

def cases(d):
    result=[]
    def add(name,path,value):result.append((name,path,value))
    for key,value in d['actual_state'].items():
        add('state_'+key,('actual_state',key),1 if type(value) is int else not value if type(value) is bool else 'INVENTED')
    for key in d['scope_controls']:add(key,('scope_controls',key),False)
    c=d['evidence_contract']
    for key,value in c['actual_state'].items():
        add('contract_state_'+key,('evidence_contract','actual_state',key),1 if type(value) is int else not value if type(value) is bool else 'INVENTED')
    for key,value in c.items():
        if key.startswith('preserved_') and isinstance(value,dict) and all(type(v) is bool for v in value.values()):
            for k in value:add(key+'_'+k,('evidence_contract',key,k),False)
        if key=='scope_controls':
            for k in value:add('historical_'+k,('evidence_contract',key,k),False)
        if isinstance(value,dict) and ('template' in key or 'guide' in key):
            for k,v in value.items():
                if v is None or v==[] or type(v) is bool:
                    add(key+'_'+k,('evidence_contract',key,k),not v if type(v) is bool else [{}] if v==[] else 'INVENTED')
        if isinstance(value,list) and ('cards' in key or 'inventory' in key):
            for j,row in enumerate(value):
                for k,v in row.items():
                    if v is None or type(v) is bool:
                        add(key+'_%d_'%j+k,('evidence_contract',key,j,k),not v if type(v) is bool else 'INVENTED')
                for k in ['proposed_negative_scope','required_source_and_reasoned_binding','proposed_rule','documentary_missing_reason']:
                    if k in row:add(key+'_%d_clause'%j,('evidence_contract',key,j,k),'INVENTED')
    for j in range(len(d['material_dependencies'])):
        add('dependency_%d_satisfied'%j,('material_dependencies',j,'binding_satisfied'),True)
        add('dependency_%d_review'%j,('material_dependencies',j,'genuine_approval_or_review'),{})
    add('task_wrong',('task_source','json_pointer'),'/acquisition_tasks/99')
    add('execution',('execution_authorized_by_candidate',),True)
    add('own_competent_review',('producer','competent_authority_review'),True)
    add('first_lead_requires_approval',('first_material_packet','identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead'),False)
    add('packet_review_waived',('first_material_packet','complete_source_chain_and_own_review_required_for_positive_decision'),False)
    add('external_inquiry',('first_material_packet','actual_external_inquiry_authorized'),True)
    add('closed_D5',('current_effect','D5_closed'),True)
    add('quotas_changed',('current_effect','quotas_changed'),True)
    return result

def mutations(d):
    rejected=[]
    for name,path,value in cases(d):
        changed=copy.deepcopy(d);node=changed
        for key in path[:-1]:node=node[key]
        node[path[-1]]=value
        try:inspect(changed)
        except AssertionError:rejected.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return rejected

def verify_pins(pins):
    assert len(pins)==CFG['pin_count']
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,
        input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for path,digest in sorted(pins.items()):
        header=stream.readline().decode().split();assert len(header)==3 and header[1]=='blob',path
        body=stream.read(int(header[2]));assert stream.read(1)==b'\n'
        assert hashlib.sha256(body).hexdigest()==digest==sha(path),path
    assert not stream.read()

def report():
    d=rd(CFG['subject']);summary=inspect(d);pointers(d)
    effect={**d['current_effect']}
    if CFG['mode']=='review':effect['I%d_%s_documentary_reviewed'%(CFG['increment'],CFG['unit'])]=True
    return dict(schema='d5.i%d-documentary-%s.v1'%(CFG['increment'],CFG['mode']),
        increment='I%d'%CFG['increment'],date='2026-12-07',timezone='Europe/Madrid',base_commit=BASE,
        status=CFG['status'],subject=pin(CFG['subject']),source_checks=summary,
        criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CFG['criteria'])],
        rejected_mutations=mutations(d),findings=[],
        method=dict(task_original_action_unit_requirement_contract_field_clause_state_pointer_and_text_checks=True,
            historical_audits_imported_or_executed=False,prior_generator_reproduction_claimed=False),
        provenance=dict(same_assistant=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
        current_effect=effect,publication_limit='Global exit1/same37 historical findings,no own new configured patterns,not global or exhaustive security PASS.',
        work_unit=dict(over400_lines_declared=True,rollback_files=sorted(FILES),runtime_harness='N/A: own documentary stdlib JSON/Git/hash/pointer/text/memory controls only;no product/component boundary.'))

def publication_check():
    baseline=rd('docs/validation/D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json')['publication_hygiene']['baseline_location_category_findings']
    run=subprocess.run(['python3','scripts/check-publication.py'],cwd=ROOT,text=True,capture_output=True)
    assert run.returncode==1 and [line.strip() for line in run.stdout.splitlines() if line.startswith('  ')]==baseline
    checker=runpy.run_path(str(ROOT/'scripts/check-publication.py'))
    for path in FILES:
        raw=(ROOT/path).read_bytes();assert checker['check_path'](path) is None
        assert len(raw)<=checker['MAX_TEXT_BYTES'] and b'\0' not in raw
        content=raw.decode()
        assert all(not pattern.search(content) for _,pattern in checker['SECRET_PATTERNS']),path
        assert all(checker['PLACEHOLDERS'].search(m.group(1)) for m in checker['CREDENTIAL_ASSIGNMENT'].finditer(content)),path
    return dict(global_exit=1,unchanged_historical_findings=37,new_file_findings=0,global_PASS=False)

def main():
    assert report()==rd(CFG['report'])
    pins=rd(CFG['subject'])['input_pins'] if CFG['mode']=='preparation' else rd(CFG['reconstruction'])['input_pins']
    verify_pins(pins)
    old=rd(CFG['old_seal']);key=next(k for k in old if k.startswith('preserved_published'))
    preserved={**old[key],**old['artifacts'],CFG['old_seal']:sha(CFG['old_seal'])}
    seal=rd(CFG['seal']);assert len(preserved)==CFG['preserved_count']
    assert seal['preserved_published%d'%CFG['preserved_count']]==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True
    assert seal['current_effect']==rd(CFG['report'])['current_effect']
    assert set(seal['artifacts'])==FILES-{CFG['seal']}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines())
    assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(increment=CFG['increment'],status=CFG['status'],criteria=len(CFG['criteria']),
        rejected_mutations=len(cases(rd(CFG['subject']))),input_pins=CFG['pin_count'],preserved=CFG['preserved_count'],
        findings=[],genuine_evidence_received=False,admitted=False,D5_closed=False,publication=publication_check()),sort_keys=True))
if __name__=='__main__':main()
