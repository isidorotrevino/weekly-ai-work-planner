#!/usr/bin/env python3
"""I290 own documentary delivery-authorization review; no grant/send/target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '8027e17e77d56deaa9ab80e96c461c8ea67a29ca'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
REQUEST = P+'D5-I283-IP01-CONTEXT-AUTHORITY-REFERENCES-REQUEST.json'
PACKET = P+'D5-I285-IP01-CONTEXT-REFERENCES-RECEPTION-PACKAGE.json'
HANDOFF = P+'D5-I287-IP01-RECEPTION-PACKAGE-HANDOFF.json'
HANDOFF_DOC = 'docs/design/D5-I287-IP01-RECEPTION-PACKAGE-HANDOFF.md'
PLAN_REVIEW = P+'D5-I288-I287-documentary-review.json'
SUBJECT = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR_CHECK = P+'D5-I289-preparation-check.json'
PRIOR_AUDIT = P+'D5-I289-audit.py'
PRIOR_SEAL = P+'D5-I289-integrity.json'
PRIOR_DOC = 'docs/design/D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.md'
PRIOR_FILES = {SUBJECT,PRIOR_CHECK,PRIOR_AUDIT,PRIOR_SEAL,PRIOR_DOC}
RECON = P+'D5-I290-I289-source-reconstruction.json'
REVIEW = P+'D5-I290-I289-documentary-review.json'
AUDIT = P+'D5-I290-audit.py'
SEAL = P+'D5-I290-integrity.json'
DOC = 'docs/design/D5-I290-I289-IP01-DELIVERY-AUTHORIZATION-REVIEW.md'
FILES = {RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IP01_DELIVERY_AUTHORIZATION_REVIEW_EXACT_PAYLOAD_IPD_BINDINGS_PENDING_NOT_GRANTED_NOT_SENT_NOT_ADMITTED'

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

BINDING_TOPICS = ['issuer','operator','recipients','channel','payload','action','validity','denied_actions','own_decision','change_control','outcome_trace','missing_bindings']
REQUIREMENT_TOPICS = [
['preexistente genuina','competencia/ámbito/vigencia','facultad propia','sin inferencia por Git/asistente/usuario/etiqueta ni autoridad retroactiva'],
['Operador accountable','limitado a esta comunicación documental','sin actor asignado'],
['humanos canónicos/aliases','legitimidad de contacto','sin nombrarlos EA01/R06/R08 ni exigir esos roles para aportar una pista'],
['endpoints únicos finitos exactos,custodio','facultad de uso','sin discovery/contacto/fetch'],
['2505 bytes/digest','ocho archivos completos','ID/path/bytes/rawSHA256','sin extractos','no JCS/firma'],
['Una tentativa','endpoint único explícitamente aprobado en lista finita','sin reintentos/followups/reenvío automático','incertidumbre/parcial/fallo/expiración exige decisión nueva exacta'],
['Ventana/scope,currentness/revocación','sin plazo inventado ni fecha host como prueba'],
['Sin nominación/enrollment/autoridad EA','intake operacional/verificación/aceptación','consultas/fetch/contacto a terceros','cuotas/reservas','publicación automática'],
['Cuerpo genuino razonado','alcance exacto plenamente vinculado','fuente/autoridad/locators/bytes/digest/provenance','sin booleano/PASS/aprobación genérica'],
['Cambiar nota/archivo/digest/destinatario/canal/endpoint/custodio/operador/emisor/scope/validez','decisión propia nueva','sin transferencia automática'],
['entrega futura realmente autorizada/realizada','outcome real','acuse/transporte no prueba','sin outcome inventado ni replay/retry gratis'],
['Cualquier binding/cuerpo/autoridad desconocido','no concedido/no enviado','sin aprobar huecos','no nuevo gate/lote/RT de entrada o requisito previo para aportar pista legítima']]

def inspect(d):
    handoff,plan=rd(HANDOFF),rd(PLAN)
    assert d['authorization_request_id']=='IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST-CANDIDATE-01'
    assert d['handoff_source']==pin(HANDOFF) and d['latest_review']==pin(PLAN_REVIEW)
    assert d['delivery_boundary_source']==pin(HANDOFF,'/delivery') and d['exact_delivery_boundary']==handoff['delivery']
    cover=d['cover'];assert cover['recipient_function_only']=='Preexisting human authority with own faculty for exact IP01 documentary contact; unassigned'
    assert cover['actual_recipient_or_issuer'] is None and cover['request_sent'] is False and cover['authority_granted'] is False
    assert cover['text'] in (ROOT/PRIOR_DOC).read_text()
    assert all(x in cover['text'] for x in ['sin enviar ni conceder permiso','No se presume que el usuario, asistente, maintainer o un rol EA01/R06/R08 tenga esa facultad por su etiqueta.',
        'No se pide aprobar huecos ni un permiso genérico','no satisface ni modifica DB01–DB12','no crea un prerrequisito nuevo para comunicar esa pista'])
    message=d['exact_proposed_message'];assert message['source']==pin(HANDOFF,'/note') and message['exact_requirement']==handoff['note']
    note=message['exact_requirement'];text=note['text'];assert len(text.encode())==note['bytes']==2505
    assert hashlib.sha256(text.encode()).hexdigest()==note['sha256']=='7f6502906bd9d6bfe158d4fe005057264965caa44dbea9dd03c53859802d602e'
    assert note['encoding']=='UTF-8' and note['newline']=='LF' and '\r' not in text and text.endswith('\n')
    assert note['ordinary_documentary_note_not_protocol_codec_or_I277_payload'] is True and text in (ROOT/PRIOR_DOC).read_text()
    selected=[('HANDOFF_RECORD',HANDOFF),('HANDOFF_READABLE_GUIDE',HANDOFF_DOC)]+[(x['id'],x['path']) for x in handoff['manifest']]
    files=d['exact_proposed_attachments'];assert len(files)==8
    for row,(key,path) in zip(files,selected):
        assert row['id']==key and row['path']==path and row['sha256']==sha(path) and type(row['bytes']) is int and row['bytes']==len((ROOT/path).read_bytes())
        assert row['whole_document'] is True and row['genuine_external_evidence'] is False and row['actually_attached_or_sent'] is False
    totals=d['payload_totals'];assert totals['note_bytes']==2505 and totals['attachment_count']==8 and totals['attachment_raw_bytes']==sum(x['bytes'] for x in files)==839704
    assert all(totals[k] is True for k in ['raw_documentary_count_not_transport_envelope_Reader_capacity_or_service_proof','repeated_content_explicit_not_deduplicated_by_assumption',
        'no_extract_no_protocol_codec_no_predictive_external_digest','complete_I287_record_and_guide_plus_six_manifest_documents','latest_I288_review_is_pinned_basis_not_an_additional_proposed_attachment'])
    bindings=d['authorization_binding_requirements'];assert len(bindings)==12
    assert [x['id'] for x in bindings]==['IPD%02d'%i for i in range(1,13)] and [x['topic'] for x in bindings]==BINDING_TOPICS
    for row,words in zip(bindings,REQUIREMENT_TOPICS):
        assert all(word in row['requirement'] for word in words),row['id']
        assert row['actual_binding_or_preexisting_authority_or_reasoned_decision'] is None and row['disposition']=='MISSING_NOT_REVIEWED_NOT_GRANTED' and row['satisfied'] is False
    namespace=d['binding_namespace'];assert namespace['local_scope']=='Proposed IP01 handoff documentary delivery only'
    assert all(namespace[k] is True for k in ['IPD_not_original_I277_DB01_DB12_or_new_prelaunch_lot_RT','original_DB01_DB12_unchanged_unsatisfied_and_no_automatic_cross_scope_grant','independently_legitimate_context_or_gap_can_be_supplied_before_DB01_accepted'])
    assert len(d['recipient_requests'])==1
    recipient=d['recipient_requests'][0];assert recipient['function_only']==handoff['intended_function_only'] and recipient['actual_human_aliases_or_contact_authority'] is None
    assert recipient['actual_unique_endpoints'] is None and recipient['appointed_EA01_R06_R08'] is False
    action=d['proposed_action_limits'];assert action['only_exact_message_and_eight_files'] is True
    assert type(action['max_attempts_per_explicitly_approved_unique_endpoint']) is int and action['max_attempts_per_explicitly_approved_unique_endpoint']==1 and action['actual_approved_unique_endpoint_list'] is None
    assert all(action[k] is False for k in ['automatic_retry','automatic_followup','automatic_forward','additional_recipient_channel_payload_or_response_fetch'])
    assert action['uncertain_partial_failed_or_expired_needs_separate_new_exact_decision'] is True and action['no_atomicity_durability_or_transport_guarantee'] is True
    assert type(action['actual_attempts']) is int and action['actual_attempts']==0
    decision=d['future_decision'];assert decision['options']==['AUTHORIZE_EXACT_FULLY_BOUND_DOCUMENTARY_DELIVERY','REJECT_WITH_TRACEABLE_REASON','DEFER_MISSING_BINDINGS']
    assert decision['actual_authority_body_or_decision'] is None and all(decision[k] is False for k in ['actual_genuine_grant','request_sent','handoff_sent'])
    assert all(decision[k] is True for k in ['all_original_scope_material_bindings_and_own_current_validity_required_before_any_positive_decision','generic_chat_reply_or_assistant_PASS_not_authorization_for_unknown_bindings','permission_to_deliver_not_context_verification_authority_EA_or_A01_acceptance'])
    assert d['actual_records']==dict(authority_sources=[],decisions=[],deliveries=[],receipts=[],context_returns=[])
    preserved=d['preserved_handoff'];assert set(preserved)=={'first_return','preserved_packet','reentry','future_conditions'}
    for key in preserved:assert preserved[key]==handoff[key],key
    assert d['access_controls']==plan['route_controls'] and d['preserved_request_delivery']==handoff['preserved_request_delivery'] and d['preserved_request_stop_rules']==handoff['preserved_request_stop_rules']
    assert d['preserved_critical_boundaries']==plan['critical_boundaries'] and len(d['preserved_critical_boundaries'])==18 and d['inherited_boundaries']==plan['inherited_boundaries']
    assert d['current_effect']=={**rd(PLAN_REVIEW)['current_effect'],'IP01_handoff_delivery_authorization_request_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_request_delivery_handoff_dispatch_contact_authority_receipt_or_acceptance'] is True
    pointers(d)
    return dict(proposed_files=8,note_bytes=2505,attachment_raw_bytes=839704,raw_note_plus_files_bytes=842209,pending_IPD_bindings=12,
        namespace_not_original_DB_or_new_prelaunch_gate=True,legitimate_context_before_DB01_accepted=True,max_proposed_attempts_per_approved_unique_endpoint=1,
        actual_approved_endpoint_list=None,actual_authority_or_decision=None,actual_attempts=0,request_sent=False,handoff_sent=False,IP01_completed=False)

CRITERIA = [
'Exact I287 handoff/delivery boundary and I288 review preserved against original IP01/I281.',
'Cover addresses preexisting own-faculty authority by function only,no actual recipient/issuer or sent/granted state.',
'Unknown issuer/operator/people/channel/validity/decision not approvable blanks or generic permission.',
'Exact I287 note2505 UTF8/LF bytes/digest preserved and matches readable payload,not protocol codec/JCS/signature.',
'Eight complete files bound in order by ID/path/bytes/rawSHA256,I287 record/guide plus six whole manifest documents.',
'I288 is fixed review basis,not undeclared ninth attachment;no extracts/content changes/extra files.',
'839704 raw file bytes plus2505 note count repeated content explicitly,no assumed dedup or transport/Reader/service/capacity guarantee.',
'IPD01-IPD12 are local proposed IP01 communication bindings,not original I277 DB01-DB12 or new entry/RT/prelaunch conditions.',
'All12 actual bindings/authority/decisions null,dispositions missing/not reviewed/not granted and satisfied false.',
'IPD01 genuine preexisting own-faculty human issuer/delegation/competence/scope/validity,no Git/label/assistant/user inference or retroactive authority.',
'IPD02 accountable eligible operator limited to documentary communication,not operational role assignment.',
'IPD03 canonical recipients/aliases/contact legitimacy for context/custody function,not EA01/R06/R08 nomination or prerequisite to report a lead.',
'IPD04 finite unique exact approved endpoints/channel/custodian/provenance/own use faculty,no discovery/contact/fetch to fill gaps.',
'IPD05 available fixed payload bytes do not satisfy genuine authorization binding or approve unknown actors/channel.',
'IPD06 one attempt per approved unique endpoint,no automatic retries/followups/forward/extra recipients/payload/channel/fetch.',
'IPD07 genuine scope/window/currentness/revocation remain missing,no invented deadline or host date as proof.',
'IPD08 denied nomination/enrollment/EA authority/scope adoption/intake/verification/acceptance/product/crypto/probes/configuration/quotas/auto-publication.',
'IPD09 own reasoned exact fully bound decision/body/provenance needed,no generic chat reply/PASS/boolean substitute.',
'IPD10 changes invalidate affected scope and require new own decision before action,no automatic transfer or rebind.',
'IPD11 actual authorized future outcome only,acknowledgment not authority/authenticity/intake/context verification/acceptance.',
'IPD12 missing binding/body leaves not granted/not sent/SD01,no global absence inference or circular context prerequisite.',
'Approved endpoint list null,actual attempts0,uncertain/partial/failed/expired outcome requires separately new exact decision,no atomicity/durability guarantee.',
'Three future decision options descriptive,no actual authority/decision/grant/request/handoff sent;five actual-record lists empty.',
'Legitimate existing context/reference/gap allowed before DB01 accepted or request approved,own supply provenance retained.',
'Permission for communication distinct from authority EA/adoption scope/intake/verification/RT01/full A01 acceptance/RQ02 enablement.',
'I287 first-return/I285 empty packet/reentry/eight pending HC preserved exactly,IP01/DB01 pending,IP02 not started and SD01 active.',
'Five contextual fields distinct from five DB01 genuine reentry groups;RT02-RT05/original A01 criteria/deliverables/exits/genuine R06-R08 decisions remain.',
'All18 critical boundaries/14 exclusions/current preparers retained,no backward W02/future roster/CE10 or blanket R01/R02 requirement.',
'Existing legitimate material and independently authorized external inquiry separated,no contact/private access/new backend/storage/runtime input/automatic evidence publication.',
'Both Readers/global costs/caps/guards/outputs/quotas/reserves intact,no free inputs/work or capacity/service900 fit claim.',
'CE12 private deferred/final events not new entry/prelaunch gates,claim not own precondition/no free retry;I122/CP07/E06/PJC115-R2/D5 negative state preserved.',
'Documentary consistency/mutation PASS not genuine independent competent authority review;global publication exit1/same37 historical findings,no new patterns.'
]

CASES = [
('handoff_source_reassigned',('handoff_source','json_pointer'),'/delivery'),('cover_authority_inferred',('cover','authority_granted'),True),
('message_codec_claim',('exact_proposed_message','exact_requirement','ordinary_documentary_note_not_protocol_codec_or_I277_payload'),False),
('file_order_changed',('exact_proposed_attachments',0,'id'),'OTHER'),('file_truncated',('exact_proposed_attachments',0,'whole_document'),False),
('additional_file_claim',('payload_totals','attachment_count'),9),('dedup_assumed',('payload_totals','repeated_content_explicit_not_deduplicated_by_assumption'),False),
('binding_namespace_as_DB',('binding_namespace','IPD_not_original_I277_DB01_DB12_or_new_prelaunch_lot_RT'),False),
('issuer_requirement_removed',('authorization_binding_requirements',0,'requirement'),'INVENTED'),
('operator_requirement_removed',('authorization_binding_requirements',1,'requirement'),'INVENTED'),
('recipient_requirement_removed',('authorization_binding_requirements',2,'requirement'),'INVENTED'),
('channel_requirement_removed',('authorization_binding_requirements',3,'requirement'),'INVENTED'),
('payload_binding_auto_satisfied',('authorization_binding_requirements',4,'satisfied'),True),
('action_requirement_removed',('authorization_binding_requirements',5,'requirement'),'INVENTED'),
('validity_requirement_removed',('authorization_binding_requirements',6,'requirement'),'INVENTED'),
('denials_requirement_removed',('authorization_binding_requirements',7,'requirement'),'INVENTED'),
('own_decision_requirement_removed',('authorization_binding_requirements',8,'requirement'),'INVENTED'),
('change_control_removed',('authorization_binding_requirements',9,'requirement'),'INVENTED'),
('outcome_requirement_removed',('authorization_binding_requirements',10,'requirement'),'INVENTED'),
('missing_binding_stop_removed',('authorization_binding_requirements',11,'requirement'),'INVENTED'),
('IPD_disposition_accepted',('authorization_binding_requirements',0,'disposition'),'ACCEPTED'),
('IPD_actual_source_invented',('authorization_binding_requirements',0,'actual_binding_or_preexisting_authority_or_reasoned_decision'),{}),
('canonical_recipient_invented',('recipient_requests',0,'actual_human_aliases_or_contact_authority'),'INVENTED'),
('approved_endpoints_invented',('proposed_action_limits','actual_approved_unique_endpoint_list'),['INVENTED']),
('max_attempts_raised',('proposed_action_limits','max_attempts_per_explicitly_approved_unique_endpoint'),2),
('forward_enabled',('proposed_action_limits','automatic_forward'),True),('uncertain_retry_enabled',('proposed_action_limits','uncertain_partial_failed_or_expired_needs_separate_new_exact_decision'),False),
('generic_reply_grant',('future_decision','generic_chat_reply_or_assistant_PASS_not_authorization_for_unknown_bindings'),False),
('delivery_as_EA_acceptance',('future_decision','permission_to_deliver_not_context_verification_authority_EA_or_A01_acceptance'),False),
('own_decision_invented',('future_decision','actual_authority_body_or_decision'),{}),
('actual_delivery_invented',('actual_records','deliveries'),[{}]),('context_circular_gate',('binding_namespace','independently_legitimate_context_or_gap_can_be_supplied_before_DB01_accepted'),False),
('HC_approved',('preserved_handoff','future_conditions',0,'reviewed_satisfied'),True),
('packet_context_received',('preserved_handoff','preserved_packet','field_templates',0,'actual_context_received'),True),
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
    assert len(pins)==1255;verify_blobs(pins)
    return dict(schema='d5.i290-source-reconstruction.v1',increment='I290',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,
        subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
        criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],
        current_effect={**d['current_effect'],'IP01_handoff_delivery_authorization_request_documentary_reviewed':True})

def build_review(rec):
    previous=runpy.run_path(str(ROOT/PRIOR_AUDIT))
    assert previous['build_candidate']()==rd(SUBJECT)
    check=previous['build_check']();assert check==rd(PRIOR_CHECK)
    return dict(schema='d5.i290-documentary-review.v1',increment='I290',date='2026-11-29',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,
        subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_EXACT_PAYLOAD_IPD_REQUIREMENTS_NOT_GENUINE_AUTHORITY_OR_DELIVERY_GRANT',findings=[],
        criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1255,preserved_published_files=940,proposed_files=8,note_bytes=2505,attachment_raw_bytes=839704,
            pending_IPD_bindings=12,max_proposed_attempts_per_approved_unique_endpoint=1,actual_attempts=0,inherited_rejections=len(check['rejection_checks']),additional_rejections=len(CASES)),
        inherited_I289_rejections=check['rejection_checks'],additional_I290_rejections=own_rejections(rd(SUBJECT)),
        clarifications=[
            'Exact I287 note2505 bytes plus eight whole files839704 bytes are fixed,including full I287 record/guide and six source documents. Duplicated contents counted,no implicit dedup/extract/ninth file. Raw total842209 is not envelope,channel/Reader capacity,cost,service or900 fit proof.',
            'IPD01-IPD12 are pending requirements for this proposed IP01 communication,not original I277 DB01-DB12 or a new entry/prelaunch approval phase. All actual sources/bindings/decisions null,satisfied false,including IPD05 despite locally known bytes.',
            'Preexisting independent exact issuer/faculty,accountable operator,canonical contact recipients,channel/endpoints/custodian,scope/validity/currentness and reasoned decision still missing. Names/Git/labels/user/assistant/generic approval cannot fill them.',
            'One attempt per actually approved finite unique endpoint is only proposed;no endpoint list or attempts exist. No automatic retry/followup/forward/fetch/additional payload;uncertain/partial/failed/expired result needs new exact own decision and does not imply atomicity/durability.',
            'Communication permission cannot grant canonical EA authority,nominate/enroll/adopt scope,authorize verification/intake or accept RT01/full A01. Legitimately supplied context/reference/gap can still be proposed before DB01/request approval without circular full-proof requirement.',
            'Original context fields,reentry,I285 empty state,six future steps,eight pending HC and all original full A01 requirements preserved. No genuine issuer/source/context/authority/receipt/review obtained,SD01 active.',
            'Existing legitimate supply and further external inquiry remain distinct. No contact/fetch/private access/crypto/probes/backend/storage/Reader input or private-material automatic publication from request/publication.',
            'I290 separately checks cover/manifest/message identities,twelve binding topics/missing state,namespace,action and decision boundaries,original sources and negative state;I289 focused preparation check reproduced,not historical audit mains/chains.',
            'Same assistant/chat remains documentary preparer/reviewer,not actor-independent competent authority review or R08 acceptance. Publication/global scanner limitations remain explicit.'],
        method=dict(separate_source_payload_binding_namespace_action_decision_checks=True,I289_candidate_and_focused_check_reproduced=True,historical_audit_mains_or_chains_rerun=False),
        current_effect=rec['current_effect'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
        limitations=['No request/handoff sent,genuine issuer/source/contact authority/decision/context/body/receipt or acceptance created;IP01/DB01 pending,SD01 active.',
            'No product/component execution,external search/contact/private access,crypto/enrollment/provision/configuration/probes or quota/reserve/active binding/authority/destination change.',
            'A01-A08,30 gates,E01-E05,PJC115-R2/D5 open;publication exit1/same37 historical findings,zero new configured patterns,not exhaustive security PASS.'],
        work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I290-audit.py',expected_result=STATUS,
            over400_lines_declared=True,reason='One IP01 delivery-authorization request review with exact payload,12 binding topics,source pins,negative state,mutation checks and preservation;no PR requested.',
            runtime_harness='N/A: own documentary JSON/Git/hash/pointer/text checks and mutations plus limited stdlib publication hygiene,no runtime product/component boundary.'),
        publication=dict(commit_and_push_requested=True,publication_not_request_delivery_handoff_dispatch_contact_authority_genuine_evidence_or_acceptance=True))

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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published935'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)}
    assert len(preserved)==940
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published940']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),inherited_rejections=36,additional_rejections=len(CASES),input_pins=1255,preserved_published_files=940,
        publication=publication_check(),findings=[],request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
