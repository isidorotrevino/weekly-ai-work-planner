#!/usr/bin/env python3
"""I288 own documentary IP01 handoff review only; no delivery/target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '3244fad0bc01ae8f44a72d9bcc998f6d71c1d990'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
REQUEST = P+'D5-I283-IP01-CONTEXT-AUTHORITY-REFERENCES-REQUEST.json'
PACKET = P+'D5-I285-IP01-CONTEXT-REFERENCES-RECEPTION-PACKAGE.json'
PLAN_REVIEW = P+'D5-I286-I285-documentary-review.json'
SUBJECT = P+'D5-I287-IP01-RECEPTION-PACKAGE-HANDOFF.json'
PRIOR_CHECK = P+'D5-I287-preparation-check.json'
PRIOR_AUDIT = P+'D5-I287-audit.py'
PRIOR_SEAL = P+'D5-I287-integrity.json'
PRIOR_DOC = 'docs/design/D5-I287-IP01-RECEPTION-PACKAGE-HANDOFF.md'
PRIOR_FILES = {SUBJECT,PRIOR_CHECK,PRIOR_AUDIT,PRIOR_SEAL,PRIOR_DOC}
RECON = P+'D5-I288-I287-source-reconstruction.json'
REVIEW = P+'D5-I288-I287-documentary-review.json'
AUDIT = P+'D5-I288-audit.py'
SEAL = P+'D5-I288-integrity.json'
DOC = 'docs/design/D5-I288-I287-IP01-HANDOFF-REVIEW.md'
FILES = {RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IP01_HANDOFF_REVIEW_DELIVERY_CONTEXT_NOT_AUTHORITY_UNSENT_NOT_ADMITTED'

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

MANIFEST = [('IP01_PLAN',PLAN),('CONTEXT_REQUEST',REQUEST),('EMPTY_RECEPTION_PACKAGE',PACKET),
('PACKET_DOCUMENTARY_REVIEW',PLAN_REVIEW),('PACKET_READABLE_GUIDE','docs/design/D5-I285-IP01-CONTEXT-REFERENCES-RECEPTION-PACKAGE.md'),
('REVIEW_READABLE_GUIDE','docs/design/D5-I286-I285-IP01-RECEPTION-PACKAGE-REVIEW.md')]
CONDITION_TOPICS = [
['own independent authority','canonical sender/recipient','channel/custodian,payload/action/scope/validity and decision','not assigned or granted here'],
['six complete manifest sources/digests','reviewed empty state','no substitute shortened proof or automatic private attachment'],
['context/reference or explicit gap','without DB01 already accepted','no need for canonical issuer/full final proof'],
['provider claims,raw integrity,canonical/signature claims,authenticity,authority and competent review separate','no operational verification'],
['original claims,provenance,unknowns,conflicts and changes','invalidate affected A01-A08','no automatic transfer or supersession acceptance'],
['independent exact own authority/cost scope','no channel/backend/storage/runtime input or auto-publication'],
['original IP01 context/reference/provenance result or gap','no automatic IP01 completion/IP02 start/DB01 resolution or new acceptance lot/RT/prelaunch gate'],
['five DB01 reentry groups,DB02-DB12,RT02-RT05/full A01','no dispatch/receipt/EA grant/RQ02/CE12/PJC115-R2/D5 release']]

def inspect(d):
    plan,request,packet=rd(PLAN),rd(REQUEST),rd(PACKET)
    assert d['handoff_id']=='DB01-IP01-RECEPTION-PACKAGE-HANDOFF-CANDIDATE-01'
    assert d['packet_source']==pin(PACKET) and d['latest_review']==pin(PLAN_REVIEW)
    assert d['intended_function_only']=='Human with legitimate existing project-context knowledge or legitimate custody of existing records; no person assigned'
    manifest=d['manifest'];assert len(manifest)==6
    for row,(key,path) in zip(manifest,MANIFEST):
        assert row['id']==key and row['path']==path and row['sha256']==sha(path)
        assert type(row['bytes']) is int and row['bytes']==len((ROOT/path).read_bytes())
        assert row['whole_document'] is True and row['genuine_external_evidence'] is False and row['runtime_input_or_active_binding'] is False
    note=d['note'];text=note['text'];data=text.encode('utf-8')
    assert note['encoding']=='UTF-8' and note['newline']=='LF' and '\r' not in text and text.endswith('\n')
    assert len(data)==note['bytes']==2505 and note['sha256']==hashlib.sha256(data).hexdigest()=='7f6502906bd9d6bfe158d4fe005057264965caa44dbea9dd03c53859802d602e'
    assert note['ordinary_documentary_note_not_protocol_codec_or_I277_payload'] is True and text in (ROOT/PRIOR_DOC).read_text()
    assert all(clause in text for clause in [
        'sin persona designada','No contiene evidencia genuina, cuerpos privados ni permiso de entrega.',
        'referencia disponible, desconocido o no disponible con motivo conocido',
        'No es necesario identificar o aceptar previamente al emisor DB01 para aportar una pista legítima o una carencia',
        'los cinco campos de contexto no sustituyen los cinco grupos de reentrada genuina de DB01.',
        'las cuatro listas reales siguen vacías y los seis pasos no realizados.',
        'No recibido no es una respuesta desconocido/no disponible.',
        'Una referencia o digest no acredita identidad, autoridad, vigencia, independencia o aceptación.',
        'No publicar automáticamente evidencia personal/privada o credenciales',
        'base independiente y ámbito exacto propios; este handoff no los autoriza.',
        'Preparar/publicar este índice no lo envía ni autoriza entrega, seguimiento o búsqueda de respuestas.',
        'IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo'])
    first=d['first_return'];assert first['source']==pin(PLAN,'/first_human_input') and first['exact_requirement']==plan['first_human_input']
    fields=first['field_cards'];assert len(fields)==5
    for row,source in zip(fields,request['response_fields']):
        assert all(row[k]==source[k] for k in ['id','source_minimal_field','prompt'])
        assert row['actual_return'] is None and row['actual_reference_or_reason'] is None and row['verified'] is False
    assert first['allowed_future_options']==request['response_options'] and first['no_preaccepted_DB01_or_full_reentry_proof_required_for_legitimate_lead_or_gap'] is True
    sections=['field_templates','record_templates','actual_records','inventory','reception_controls','future_steps','transition']
    assert set(d['preserved_packet'])==set(sections)
    for key in sections:assert d['preserved_packet'][key]==packet[key],key
    reentry=d['reentry'];assert reentry['source']==pin(PLAN,'/required_reentry_material') and reentry['exact_requirement']==plan['required_reentry_material']
    conditions=d['future_conditions'];assert len(conditions)==8 and [x['id'] for x in conditions]==['HC%02d'%i for i in range(1,9)]
    for row,words in zip(conditions,CONDITION_TOPICS):
        assert all(word in row['requirement'] for word in words),row['id']
        assert row['actual_decision_or_material'] is None and row['reviewed_satisfied'] is False and row['documentary_guidance_not_new_entry_or_prelaunch_gate'] is True
    delivery=d['delivery'];assert all(delivery[k] is None for k in ['actual_sender','actual_recipient','actual_channel_or_endpoint','actual_custodian','actual_deadline','actual_own_authority_source','actual_exact_delivery_decision','actual_dispatch_or_receipt_record'])
    assert all(delivery[k] is False for k in ['sent','authorized','followup_or_response_fetch_authorized'])
    assert type(delivery['attempts']) is int and delivery['attempts']==0 and delivery['attachments']==[]
    assert delivery['publication_not_dispatch_or_genuine_receipt'] is True and delivery['not_new_delivery_route_or_I277_revision'] is True
    assert d['actual_records']==dict(deliveries=[],receipts=[],context_returns=[],competent_decisions=[])
    assert d['access_controls']==plan['route_controls'] and d['preserved_request_delivery']==request['delivery'] and d['preserved_request_stop_rules']==request['stop_rules']
    assert d['preserved_critical_boundaries']==plan['critical_boundaries'] and len(d['preserved_critical_boundaries'])==18
    assert d['inherited_boundaries']==plan['inherited_boundaries']
    assert d['current_effect']=={**rd(PLAN_REVIEW)['current_effect'],'IP01_empty_reception_package_handoff_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_dispatch_reception_authority_grant_genuine_evidence_or_acceptance'] is True
    pointers(d)
    return dict(manifest_sources=6,manifest_whole_document_bytes=sum(x['bytes'] for x in manifest),note_bytes=len(data),note_sha256=note['sha256'],
        return_fields=5,pending_documentary_conditions=8,packet_preserved_sections=len(sections),actual_delivery_context_or_review_records=0,
        legitimate_context_lead_not_DB01_proof=True,delivery_and_context_own_authority_distinct=True,
        actual_sender_recipient_channel_or_decision=None,request_sent=False,IP01_completed=False)

CRITERIA = [
'Exact I285 package and latest I286 review retained,with original IP01/I281 and I283 request.',
'Six-source finite whole-document manifest preserves exact paths/bytes/SHA256,not a partial export or shortened proof.',
'Manifest references are documentary,not genuine authority bodies/runtime inputs/active bindings or dispatched attachments.',
'Manifest626538 bytes and note2505 bytes are raw documentary counts,not channel/Reader/global cost/capacity/service/900 fit guarantees.',
'Exact2505-byte UTF8/LF note and digest match readable draft;ordinary text not codec/JCS/signature/I277 payload.',
'Intended function is legitimate existing context knowledge or record custody,without person/EA01/R06/R08 designation.',
'Five return cards preserve I283 minimal field mappings/prompts,without actual return/reference/reason/verification.',
'Available/unknown/unavailable response options retained;unreceived distinct from a genuine declared gap.',
'Legitimately supplied existing context/reference/gap allowed before DB01 accepted,no full-proof/canonical-issuer prerequisite.',
'Five contextual fields remain distinct from five genuine DB01 reentry groups,not authority/evidence acceptance.',
'All seven I285 sections preserved exactly:fields/templates/actual records/inventory/controls/steps/transition.',
'Three forms descriptive,four packet actual lists empty,six steps unperformed,external inventory unknown not zero.',
'IP01/DB01 pending,IP02 not started,SD01 active;no reception processing or genuine source acquired.',
'Eight HC remain pending with no actual material/decision or satisfied flag,no new entry/prelaunch gate.',
'HC01 future exact delivery needs own independent authority and finite actual bindings;does not authorize delivery or block context reporting.',
'HC02 six sources/empty state no substitute proof or automatic private attachment.',
'HC03 supplied lead/gap before DB01 and HC07 limited IP01 result/gap,no auto-completion or new acceptance lot/RT.',
'HC04 claims/raw integrity/canonical/signature/authenticity/authority/competent review separated,no operational verification.',
'HC05 originals/conflicts/changes preserved with affected A01-A08 invalidation,no automatic transfer/supersession acceptance.',
'HC06 external inquiry/private access/contact/verification needs separate independent own authority/cost scope,no new backend/channel/storage/runtime input.',
'HC08 five reentry groups/DB02-DB12/RT02-RT05/full A01 preserved,no receipt/EA grant/RQ02/CE12/PJC115-R2/D5 release.',
'No sender/recipient/channel/endpoint/custodian/deadline/source/decision/dispatch-receipt record assigned.',
'No sending/authorization/attempts/attachments/followup/fetch or automatic dispatch from publication;four own actual lists empty.',
'I277 message/extract/six sources/limits and I283 request delivery/stop rules unchanged,no new delivery route.',
'Private future material requires own custody and content/publication review,no auto-commit;no credentials/private bodies/transcripts/logs published.',
'Availability/Git/license/title/hash/new declaration not canonical identity/faculty/authenticity/currentness/independence/acceptance.',
'All18 boundaries/14 exclusions/current preparers retained,no backward W02/future roster/CE10 or blanket R01/R02 condition.',
'Both Readers/global costs/caps/guards/outputs/quotas/reserves intact,no hidden/free work or capacity claim.',
'CE12 private deferred/final events not new prelaunch gates,claim not own precondition/no free retry;negative I122/CP07/E06/PJC115-R2/D5 state preserved.',
'Documentary consistency/mutation PASS not genuine independent competent review/authority;publication exit1/same37 historical findings,no new patterns.'
]

CASES = [
('manifest_truncated',('manifest',),[]),('manifest_as_runtime_input',('manifest',0,'runtime_input_or_active_binding'),True),
('manifest_partial_document',('manifest',0,'whole_document'),False),('source_bytes_changed',('manifest',1,'bytes'),0),
('note_as_codec',('note','ordinary_documentary_note_not_protocol_codec_or_I277_payload'),False),('note_digest_changed',('note','sha256'),'0'*64),
('context_function_as_EA_assignment',('intended_function_only',),'EA01_ASSIGNED'),('return_filled',('first_return','field_cards',0,'actual_return'),'INVENTED'),
('field_mapping_changed',('first_return','field_cards',1,'source_minimal_field'),'INVENTED'),('circular_DB01_gate',('first_return','no_preaccepted_DB01_or_full_reentry_proof_required_for_legitimate_lead_or_gap'),False),
('packet_context_processed',('preserved_packet','transition','actual_receiving_or_processing_performed'),True),
('external_inventory_zero',('preserved_packet','inventory','external_complete_reference_or_body_inventory'),0),
('packet_source_invented',('preserved_packet','actual_records','references'),[{}]),('reentry_replaced',('reentry','exact_requirement'),{}),
('HC_order_changed',('future_conditions',0,'id'),'HC08'),('HC_satisfied',('future_conditions',0,'reviewed_satisfied'),True),
('HC_material_invented',('future_conditions',1,'actual_decision_or_material'),{}),('HC_new_gate',('future_conditions',2,'documentary_guidance_not_new_entry_or_prelaunch_gate'),False),
('HC_authority_scope_removed',('future_conditions',0,'requirement'),'INVENTED'),('HC_change_invalidation_removed',('future_conditions',4,'requirement'),'INVENTED'),
('sender_assigned',('delivery','actual_sender'),'INVENTED'),('exact_grant_invented',('delivery','actual_exact_delivery_decision'),{}),
('followup_allowed',('delivery','followup_or_response_fetch_authorized'),True),('publication_as_receipt',('delivery','publication_not_dispatch_or_genuine_receipt'),False),
('delivery_attempted',('delivery','attempts'),1),('own_context_return_invented',('actual_records','context_returns'),[{}]),
('no_inquiry_basis_stop_waived',('access_controls','no_independent_access_or_inquiry_basis_means_stop_external_route_and_seek_locally_supplied_existing_reference'),False),
('I277_changed',('preserved_request_delivery','authorized'),True),('D5_closed',('current_effect','D5_closed'),True),
('same_assistant_as_authority',('producer','competent_authority_review'),True)]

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
    assert len(pins)==1245;verify_blobs(pins)
    return dict(schema='d5.i288-source-reconstruction.v1',increment='I288',date='2026-11-28',timezone='Europe/Madrid',base_commit=BASE,
        subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
        criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],
        current_effect={**d['current_effect'],'IP01_empty_reception_package_handoff_documentary_reviewed':True})

def build_review(rec):
    previous=runpy.run_path(str(ROOT/PRIOR_AUDIT))
    assert previous['build_candidate']()==rd(SUBJECT)
    check=previous['build_check']();assert check==rd(PRIOR_CHECK)
    return dict(schema='d5.i288-documentary-review.v1',increment='I288',date='2026-11-28',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,
        subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_LOCAL_HANDOFF_NOT_DELIVERY_CONTEXT_OR_AUTHORITY_ACCEPTANCE',findings=[],
        criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1245,preserved_published_files=930,manifest_sources=6,manifest_whole_document_bytes=626538,note_bytes=2505,
            return_fields=5,pending_documentary_conditions=8,preserved_packet_sections=7,inherited_rejections=len(check['rejection_checks']),additional_rejections=len(CASES)),
        inherited_I287_rejections=check['rejection_checks'],additional_I288_rejections=own_rejections(rd(SUBJECT)),
        clarifications=[
            'Manifest six full source documents/digests/byte counts and exact2505-byte note are local documentary bindings,not attachments actually sent,runtime inputs,external authority proof or transport/Reader capacity guarantees.',
            'Intended recipient remains a descriptive unassigned context-knowledge/custody function,not canonical human or EA01/R06/R08 nomination. All actual delivery fields unknown/null,sent/authorized false,no attempts/followup/fetch.',
            'Five expected return cards are empty and preserve I281/I283 prompts. Legitimate existing context/reference or gap can be proposed before DB01 accepted without full reentry proof;HC01 delivery authority is not a new context-reporting prerequisite.',
            'Eight HC are future guidance pending genuine material/own decisions,not satisfied approvals or new entry/prelaunch conditions. HC07 does not auto-complete IP01/start IP02;HC08 preserves full DB01/A01 requirements.',
            'Seven I285 packet sections retained exactly,including null field selections,three forms,four actual empty lists,unknown inventory,six unperformed steps and SD01. Unreceived is not UNKNOWN/NOT_AVAILABLE or global absence.',
            'Context/reference/bytes/hash/claim/new declaration not genuine authority,authenticity,currentness or competent review. Raw integrity/canonical/signature claims and authority/acceptance remain separate.',
            'Existing legitimate supply and separately scoped own-authority external inquiry remain distinct;no contact/private access/backend/storage/channel/runtime input/automatic evidence publication or operational receipt created.',
            'I277/I283 delivery boundaries,changed-material invalidations and original full A01/DB01 reentry kept,no automatic transfer or new grant/lot/acceptance route.',
            'I288 separately checks source/manifest identity,note clauses,field mappings,packet sections,HC topics and delivery transitions;reproduces I287 focused preparation check,not historical audit mains/chains. Same assistant/chat is not independent competent authority review.'],
        method=dict(separate_source_manifest_note_context_condition_delivery_checks=True,I287_candidate_and_focused_check_reproduced=True,historical_audit_mains_or_chains_rerun=False),
        current_effect=rec['current_effect'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
        limitations=['No handoff sent,genuine context/reference/issuer/authority body/access/contact permission/review acquired;IP01/DB01 pending,SD01 active.',
            'No product/component execution,external search/contact/private access,crypto/enrollment/provision/configuration/probes or quota/reserve/active binding/authority/destination change.',
            'A01-A08,30 gates,E01-E05,PJC115-R2/D5 open;publication exit1/same37 historical findings,zero new configured patterns,not exhaustive security PASS.'],
        work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I288-audit.py',expected_result=STATUS,
            over400_lines_declared=True,reason='One unsent local IP01 handoff review with source reconstruction,pins,negative state,mutation checks and preservation;no PR requested.',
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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published925'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)}
    assert len(preserved)==930
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published930']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),inherited_rejections=30,additional_rejections=len(CASES),input_pins=1245,preserved_published_files=930,
        publication=publication_check(),findings=[],request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
