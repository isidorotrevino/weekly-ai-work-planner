#!/usr/bin/env python3
"""Post-closure source audit only; no historical auditor or product/component execution."""
import ast
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='a7b6bb8f95d7d5bb9e43884f3df654acca394fdf'
START='9f4232c4def34a38adada050bb5576d26addd128'
DOC='docs/design/D5-I381-POST-CLOSURE-AUDIT.md'
REPORT=P+'D5-I381-documentary-audit.json'
SNAPSHOT=P+'D5-I381-source-reconstruction.json'
AUDIT=P+'D5-I381-audit.py'
SEAL=P+'D5-I381-integrity.json'
FILES={DOC,REPORT,SNAPSHOT,AUDIT,SEAL}
OLD_SEAL=P+'D5-I380-integrity.json'
STATUS='PASS_STATIC_SOURCE_ONLY_I381_NO_CONCRETE_DOCUMENTARY_DEFECT_FOUND_STOP_NO_ADMISSION'

def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
def strict_equal(a,b):
    if type(a) is not type(b):return False
    if isinstance(a,dict):return a.keys()==b.keys() and all(strict_equal(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(strict_equal(x,y) for x,y in zip(a,b))
    return a==b

def pointer(p):
    assert sha(p['path'])==p['sha256']
    value=rd(p['path'])
    for token in p.get('json_pointer','').split('/')[1:]:
        token=token.replace('~1','/').replace('~0','~')
        value=value[int(token)] if isinstance(value,list) else value[token]
    return value

def evaluate():
    seals={i:rd(P+'D5-I%d-integrity.json'%i) for i in range(362,381)}
    unit_files=set();reports=[];criteria=0;mutations=0
    for i in range(363,381):
        old,current=seals[i-1],seals[i]
        old_key=next(k for k in old if k.startswith('preserved_published'))
        key=next(k for k in current if k.startswith('preserved_published'))
        expected={**old[old_key],**old['artifacts'],P+'D5-I%d-integrity.json'%(i-1):sha(P+'D5-I%d-integrity.json'%(i-1))}
        assert strict_equal(current[key],expected)
        assert len(current['artifacts'])==4 and current['source_only'] is True
        these=set(current['artifacts'])|{P+'D5-I%d-integrity.json'%i}
        assert len(these)==5 and not (these&unit_files);unit_files.update(these)
        for path,digest in {**current[key],**current['artifacts']}.items():assert sha(path)==digest,path
        report_path=P+('D5-I%d-preparation-check.json'%i if i%2 else 'D5-I%d-I%d-documentary-review.json'%(i,i-1))
        report=rd(report_path);assert report['findings']==[] and report['status'].startswith('PASS_STATIC_SOURCE_ONLY_')
        assert report['provenance']['actor_independent'] is False
        assert report['provenance']['competent_authority_review'] is False
        assert report['provenance']['separate_R08_acceptance'] is False
        assert report['method']['historical_audits_imported_or_executed'] is False
        assert report['method']['prior_generator_reproduction_claimed'] is False
        assert report['current_effect']==current['current_effect']
        criteria+=len(report['criteria']);mutations+=len(report['rejected_mutations'])
        reports.append(dict(increment=i,report=report_path,sha256=sha(report_path),criteria=len(report['criteria']),rejected_mutations=len(report['rejected_mutations'])))
        code=ast.parse((ROOT/(P+'D5-I%d-audit.py'%i)).read_text())
        imported=set()
        for node in ast.walk(code):
            if isinstance(node,ast.Import):imported.update(x.name for x in node.names)
            if isinstance(node,ast.ImportFrom):imported.add(node.module)
            if isinstance(node,ast.Call):
                assert not (isinstance(node.func,ast.Name) and node.func.id in {'eval','exec','compile','__import__'})
                if isinstance(node.func,ast.Attribute) and isinstance(node.func.value,ast.Name):
                    if node.func.value.id=='runpy':assert 'scripts/check-publication.py' in ast.unparse(node.args[0])
                    if node.func.value.id=='subprocess':
                        assert isinstance(node.args[0],ast.List)
                        command=node.args[0].elts
                        assert isinstance(command[0],ast.Constant) and command[0].value in {'git','python3'}
                        if command[0].value=='python3':assert command[1].value=='scripts/check-publication.py'
        assert imported <= {'copy','hashlib','io','json','pathlib','runpy','subprocess'}
    changed=set(git('diff',START,BASE,'--name-only').splitlines())
    assert changed==unit_files and len(unit_files)==90
    assert not git('diff',START,BASE,'--name-only','--diff-filter=MDRT')
    assert int(git('rev-list','--count',START+'..'+BASE))==18
    handoff=rd(P+'D5-I379-FINAL-DOCUMENTARY-HANDOFF-CANDIDATE.json')
    plan=rd(P+'D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE.json')
    initial=seals[362]['current_effect'];final=seals[380]['current_effect']
    assert all(k in final and strict_equal(v,final[k]) for k,v in initial.items())
    for key in final.keys()-initial.keys():
        assert key.startswith('I') and 'documentary' in key and final[key] is True
    assert final['I363_I380_documentary_cycle_closed'] is True
    assert final['D5_closed'] is False and final['quotas_changed'] is False
    assert handoff['new_acquisition_plan_created'] is False and handoff['no_next_acquisition_cycle_proposed'] is True
    assert handoff['user_handoff']['actual_delivery_authorized_or_sent'] is False
    for i,row in enumerate(handoff['binding_rows']):
        unit='IPD%02d'%(i+1)
        assert row['id']==unit and row['genuinely_satisfied'] is False
        assert row['genuine_evidence_or_review'] is None
        task=pointer(row['task_source']);assert strict_equal(task,plan['acquisition_tasks'][i])
        source=pointer(row['candidate']);review=pointer(row['documentary_review'])
        assert review['subject']==row['candidate'] and review['findings']==[]
        assert source.get('exact_acquisition_task',source.get('exact_action'))['id']==unit
        state=source['actual_state']
        key=next(k for k in ['binding_satisfied',unit+'_satisfied','actual_'+unit+'_satisfied'] if k in state)
        assert state[key] is False
        for key,value in state.items():
            if key in {'actual_attempt_count','actual_attempts','other_IPD_bindings_satisfied'}:
                assert type(value) is int and value==0,(unit,key)
            elif key.endswith(('_satisfied','_completed','_performed','_grant')) or key in {'request_sent','handoff_sent','actual_dispatch'}:
                assert type(value) is bool and value is False,(unit,key)
        if 'evidence_contract' in source:
            contract=source['evidence_contract'];prior=pointer(source['historical_candidate'])
            for key,value in contract.items():assert strict_equal(value,prior[key]),(unit,key)
    assert len(handoff['gate_map'])==len(handoff['gate_collection_map'])==30
    assert [r['id'] for r in handoff['gate_map']]==[r['id'] for r in handoff['gate_collection_map']]
    assert all(r['accepted'] is False for r in handoff['gate_collection_map'])
    assert len(handoff['resource_acceptance'])==5 and len(handoff['resource_criteria'])==20
    assert all(r['accepted'] is False and r['closed'] is False for r in handoff['resource_acceptance'])
    assert all(r['accepted'] is False and r['closes_resource_obligation'] is False for r in handoff['resource_criteria'])
    for key in ['genuine_bindings_satisfied','actual_attempts','prelaunch_accepted','resource_obligations_closed']:
        assert type(handoff['actual_state'][key]) is int and handoff['actual_state'][key]==0
    assert handoff['binding_rows'][4]['known_local_payload_only'] is True
    assert handoff['binding_rows'][10]['actual_postdelivery_event_not_due'] is True
    assert handoff['boundary']['prior_trace_rule_faculty_not_waived'] is True
    return dict(schema='d5.i381-documentary-audit.v1',increment='I381',date='2026-12-07',timezone='Europe/Madrid',base_commit=BASE,
        status=STATUS,findings=[],scope=dict(increments='I363-I380',published_commits=18,files=90,current_binding_pairs=12,gate_rows=30,resource_obligations=5,resource_criteria=20),
        historical_control_results=dict(reported_criteria=criteria,reported_rejected_mutations=mutations,not_reexecuted=True),reports=reports,
        checks=['Consecutive seals and exact artifact bytes','18 commits/90 new documentary files;no historical modification',
            'AST imports and process calls limited to documentary stdlib/Git/publication checker;historical code not executed',
            'Twelve actual unit/task/current-review references and negative states','Strict JSON scalar types in actual flags/counts and historical contract preservation',
            'Original no-admission effect preserved;new effects documentary only','30 gate join and E01-E05/20 criteria remain unaccepted',
            'Known payload and not-yet-due outcome excluded from missing predecision input without trace waiver','Final documentary closure without next acquisition cycle'],
        provenance=dict(same_assistant=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
        stop_disposition='NO_CONCRETE_DOCUMENTARY_DEFECT_FOUND_IN_BOUND_SCOPE_STOP_PER_USER_NO_NEW_CYCLE',
        limitations=['Source documentary audit,not genuine source authenticity/faculty/competence/independence/acceptance or admission proof.',
            'Historical control counts read from sealed records,not rerun;no product/component/crypto/platform/network/clock/service execution.',
            'No claim of global absence of external evidence or authority;genuine inputs unknown/pending.'],
        current_effect={**final,'I381_post_closure_documentary_audited_no_concrete_defect':True})

def publication_check():
    baseline=rd(P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json')['publication_hygiene']['baseline_location_category_findings']
    result=subprocess.run(['python3','scripts/check-publication.py'],cwd=ROOT,text=True,capture_output=True)
    assert result.returncode==1 and [line.strip() for line in result.stdout.splitlines() if line.startswith('  ')]==baseline
    checker=runpy.run_path(str(ROOT/'scripts/check-publication.py'))
    for path in FILES:
        raw=(ROOT/path).read_bytes();assert checker['check_path'](path) is None and len(raw)<=checker['MAX_TEXT_BYTES'] and b'\0' not in raw
        content=raw.decode();assert all(not pattern.search(content) for _,pattern in checker['SECRET_PATTERNS'])
        assert all(checker['PLACEHOLDERS'].search(m.group(1)) for m in checker['CREDENTIAL_ASSIGNMENT'].finditer(content))
    return dict(global_exit=1,unchanged_historical_findings=37,new_file_findings=0,global_PASS=False)

def main():
    result=evaluate();assert strict_equal(result,rd(REPORT))
    snapshot=rd(SNAPSHOT);pins=snapshot['input_pins'];assert len(pins)==1710
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for path,digest in sorted(pins.items()):
        header=stream.readline().decode().split();assert len(header)==3 and header[1]=='blob'
        raw=stream.read(int(header[2]));assert stream.read(1)==b'\n' and hashlib.sha256(raw).hexdigest()==digest==sha(path)
    old=rd(OLD_SEAL);key=next(k for k in old if k.startswith('preserved_published'))
    preserved={**old[key],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)};seal=rd(SEAL)
    assert len(preserved)==1395 and seal['preserved_published1395']==preserved
    assert set(seal['artifacts'])==FILES-{SEAL} and seal['base_commit']==BASE and seal['source_only'] is True
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest
    assert set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines())==FILES
    assert seal['current_effect']==result['current_effect']
    print(json.dumps(dict(status=STATUS,scope=result['scope'],findings=[],stop=True,admitted=False,D5_closed=False,publication=publication_check()),sort_keys=True))
if __name__=='__main__':main()
