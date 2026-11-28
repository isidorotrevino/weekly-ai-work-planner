#!/usr/bin/env python3
"""I289 documentary authorization request preparation only; no actual grant/send."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '449c0870e3d6d0ea3274c0567eba27fbdf0865cb'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
REQUEST = P+'D5-I283-IP01-CONTEXT-AUTHORITY-REFERENCES-REQUEST.json'
PACKET = P+'D5-I285-IP01-CONTEXT-REFERENCES-RECEPTION-PACKAGE.json'
HANDOFF = P+'D5-I287-IP01-RECEPTION-PACKAGE-HANDOFF.json'
HANDOFF_DOC = 'docs/design/D5-I287-IP01-RECEPTION-PACKAGE-HANDOFF.md'
REVIEW = P+'D5-I288-I287-documentary-review.json'
REVIEW_DOC = 'docs/design/D5-I288-I287-IP01-HANDOFF-REVIEW.md'
PRIOR_SEAL = P+'D5-I288-integrity.json'
PRIOR_FILES = {REVIEW,REVIEW_DOC,PRIOR_SEAL,P+'D5-I288-I287-source-reconstruction.json',P+'D5-I288-audit.py'}
CANDIDATE = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
CHECK = P+'D5-I289-preparation-check.json'
AUDIT = P+'D5-I289-audit.py'
SEAL = P+'D5-I289-integrity.json'
DOC = 'docs/design/D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.md'
FILES = {CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IP01_HANDOFF_DELIVERY_AUTHORIZATION_REQUEST_PREPARED_EXACT_PAYLOAD_AUTHORITY_MISSING_NOT_GRANTED_NOT_SENT_NOT_ADMITTED'
COVER = """Solicitud local candidata de autorización de entrega del handoff IP01/I287, sin enviar ni conceder permiso.

Destinatario sólo por función: autoridad humana preexistente con facultad propia para autorizar este contacto documental exacto; sin persona designada. No se presume que el usuario, asistente, maintainer o un rol EA01/R06/R08 tenga esa facultad por su etiqueta.

Se propone únicamente la nota exacta de I287 y ocho archivos documentales completos fijados por ID/path/bytes/SHA256. Emisor/fuente de autoridad, operador, destinatarios canónicos, canal/endpoints/custodio, vigencia y decisión genuina faltan. No se pide aprobar huecos ni un permiso genérico: cualquier decisión positiva futura deberá vincularlos realmente y cubrir el alcance exacto antes de actuar.

Esta propuesta de comunicación IP01 es distinta de la entrega RQ01/RT01 de I277 y no satisface ni modifica DB01–DB12, nomina actores o concede autoridad EA01/R06/R08. Su preparación/publicación no envía esta solicitud ni el handoff, autoriza consultas, recibe contexto, crea recibo o acepta evidencia. Puede aportarse contexto/referencia legítimos o carencia antes de aceptar DB01; pedir permiso para una entrega externa no crea un prerrequisito nuevo para comunicar esa pista. Si falta un binding/cuerpo, mantener aplazado/no concedido/no enviado y SD01/no admisión.
"""

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path,pointer=''):
    return dict(path=path,sha256=sha(path),json_pointer=pointer)

BINDING_SPECS = [
('issuer','Humano/emisor y cuerpo de autoridad/delegación preexistente genuina,competencia/ámbito/vigencia y facultad propia de autorizar esta entrega documental IP01;sin inferencia por Git/asistente/usuario/etiqueta ni autoridad retroactiva.'),
('operator','Operador accountable identificado y elegible bajo esa facultad,limitado a esta comunicación documental;sin actor asignado o facultad operacional nueva.'),
('recipients','Destinatarios humanos canónicos/aliases y legitimidad de contacto en función de conocimiento legítimo del contexto/custodia de registros;sin nombrarlos EA01/R06/R08 ni exigir esos roles para aportar una pista.'),
('channel','Canal/endpoints únicos finitos exactos,custodio,provenance y facultad de uso;sin discovery/contacto/fetch para completarlos aquí.'),
('payload','Nota exacta I287 UTF8/LF de2505 bytes/digest y ocho archivos completos seleccionados por ID/path/bytes/rawSHA256;sin extractos,contenido o adjuntos adicionales;serialización documental no JCS/firma.'),
('action','Una tentativa de entrega documental por endpoint único explícitamente aprobado en lista finita,sin reintentos/followups/reenvío automático ni otros destinatarios/canales/payloads;incertidumbre/parcial/fallo/expiración exige decisión nueva exacta antes de actuar.'),
('validity','Ventana/scope,currentness/revocación y límites propios genuinos,sin plazo inventado ni fecha host como prueba.'),
('denied_actions','Sin nominación/enrollment/autoridad EA/adopción scope,intake operacional/verificación/aceptación,consultas/fetch/contacto a terceros,codec/crypto/firma/keygen,producto/componentes/probes/configuración/cuotas/reservas o publicación automática de respuestas.'),
('own_decision','Cuerpo genuino razonado de autorizar sólo alcance exacto plenamente vinculado,rechazar o aplazar,con fuente/autoridad/locators/bytes/digest/provenance;sin booleano/PASS/aprobación genérica como sustituto.'),
('change_control','Cambiar nota/archivo/digest/destinatario/canal/endpoint/custodio/operador/emisor/scope/validez invalida afectados y exige decisión propia nueva antes de actuar,sin transferencia automática de pruebas/aprobaciones/aceptaciones o rebind.'),
('outcome_trace','Sólo tras entrega futura realmente autorizada/realizada,anotar outcome real bajo autoridad propia;acuse/transporte no prueba autoridad/autenticidad/recibo operacional/contexto verificado/aceptación;sin outcome inventado ni replay/retry gratis.'),
('missing_bindings','Cualquier binding/cuerpo/autoridad desconocido mantiene no concedido/no enviado,SD01/no admisión;sin aprobar huecos,inventar persona/canal/calendario o inferir ausencia global;no nuevo gate/lote/RT de entrada o requisito previo para aportar pista legítima.')]

def build_candidate():
    plan,handoff,review=rd(PLAN),rd(HANDOFF),rd(REVIEW)
    selected=[dict(id='HANDOFF_RECORD',path=HANDOFF),dict(id='HANDOFF_READABLE_GUIDE',path=HANDOFF_DOC)]
    selected += [dict(id=x['id'],path=x['path']) for x in handoff['manifest']]
    attachments=[dict(id=x['id'],path=x['path'],sha256=sha(x['path']),bytes=len((ROOT/x['path']).read_bytes()),
        whole_document=True,genuine_external_evidence=False,actually_attached_or_sent=False) for x in selected]
    return dict(schema='d5.i289-ip01-handoff-delivery-authorization-request.v1',increment='I289',date='2026-11-28',timezone='Europe/Madrid',base_commit=BASE,
        authorization_request_id='IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST-CANDIDATE-01',status=STATUS,
        handoff_source=pin(HANDOFF),latest_review=pin(REVIEW),delivery_boundary_source=pin(HANDOFF,'/delivery'),exact_delivery_boundary=handoff['delivery'],
        input_pins={**rd(P+'D5-I288-I287-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},
        cover=dict(text=COVER,recipient_function_only='Preexisting human authority with own faculty for exact IP01 documentary contact; unassigned',
            actual_recipient_or_issuer=None,request_sent=False,authority_granted=False),
        exact_proposed_message=dict(source=pin(HANDOFF,'/note'),exact_requirement=copy.deepcopy(handoff['note'])),
        exact_proposed_attachments=attachments,
        payload_totals=dict(note_bytes=handoff['note']['bytes'],attachment_count=len(attachments),attachment_raw_bytes=sum(x['bytes'] for x in attachments),
            raw_documentary_count_not_transport_envelope_Reader_capacity_or_service_proof=True,
            repeated_content_explicit_not_deduplicated_by_assumption=True,no_extract_no_protocol_codec_no_predictive_external_digest=True,
            complete_I287_record_and_guide_plus_six_manifest_documents=True,
            latest_I288_review_is_pinned_basis_not_an_additional_proposed_attachment=True),
        authorization_binding_requirements=[dict(id='IPD%02d'%(i+1),topic=topic,requirement=text,
            actual_binding_or_preexisting_authority_or_reasoned_decision=None,disposition='MISSING_NOT_REVIEWED_NOT_GRANTED',satisfied=False)
            for i,(topic,text) in enumerate(BINDING_SPECS)],
        binding_namespace=dict(local_scope='Proposed IP01 handoff documentary delivery only',
            IPD_not_original_I277_DB01_DB12_or_new_prelaunch_lot_RT=True,
            original_DB01_DB12_unchanged_unsatisfied_and_no_automatic_cross_scope_grant=True,
            independently_legitimate_context_or_gap_can_be_supplied_before_DB01_accepted=True),
        recipient_requests=[dict(function_only=handoff['intended_function_only'],actual_human_aliases_or_contact_authority=None,
            actual_unique_endpoints=None,appointed_EA01_R06_R08=False)],
        proposed_action_limits=dict(only_exact_message_and_eight_files=True,max_attempts_per_explicitly_approved_unique_endpoint=1,
            actual_approved_unique_endpoint_list=None,automatic_retry=False,automatic_followup=False,automatic_forward=False,
            additional_recipient_channel_payload_or_response_fetch=False,
            uncertain_partial_failed_or_expired_needs_separate_new_exact_decision=True,
            no_atomicity_durability_or_transport_guarantee=True,actual_attempts=0),
        future_decision=dict(options=['AUTHORIZE_EXACT_FULLY_BOUND_DOCUMENTARY_DELIVERY','REJECT_WITH_TRACEABLE_REASON','DEFER_MISSING_BINDINGS'],
            actual_authority_body_or_decision=None,actual_genuine_grant=False,request_sent=False,handoff_sent=False,
            all_original_scope_material_bindings_and_own_current_validity_required_before_any_positive_decision=True,
            generic_chat_reply_or_assistant_PASS_not_authorization_for_unknown_bindings=True,
            permission_to_deliver_not_context_verification_authority_EA_or_A01_acceptance=True),
        actual_records=dict(authority_sources=[],decisions=[],deliveries=[],receipts=[],context_returns=[]),
        preserved_handoff=dict(first_return=copy.deepcopy(handoff['first_return']),preserved_packet=copy.deepcopy(handoff['preserved_packet']),
            reentry=copy.deepcopy(handoff['reentry']),future_conditions=copy.deepcopy(handoff['future_conditions'])),
        access_controls=copy.deepcopy(plan['route_controls']),preserved_request_delivery=copy.deepcopy(handoff['preserved_request_delivery']),
        preserved_request_stop_rules=copy.deepcopy(handoff['preserved_request_stop_rules']),preserved_critical_boundaries=copy.deepcopy(plan['critical_boundaries']),
        inherited_boundaries=copy.deepcopy(plan['inherited_boundaries']),
        current_effect={**review['current_effect'],'IP01_handoff_delivery_authorization_request_documentary_prepared':True},
        producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),
        publication=dict(commit_and_push_requested=True,publication_not_request_delivery_handoff_dispatch_contact_authority_receipt_or_acceptance=True))

def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary preparation contract'
    assert len(d['exact_proposed_attachments'])==8 and len(d['authorization_binding_requirements'])==12 and len(d['input_pins'])==1250
    assert d['cover']['text'] in (ROOT/DOC).read_text() and d['exact_proposed_message']['exact_requirement']['text'] in (ROOT/DOC).read_text()
    assert all(row['actual_binding_or_preexisting_authority_or_reasoned_decision'] is None and row['satisfied'] is False for row in d['authorization_binding_requirements'])
    assert all(x==[] for x in d['actual_records'].values())

CASES = [
('cover_sent',('cover','request_sent'),True),('cover_recipient_assigned',('cover','actual_recipient_or_issuer'),'UNVERIFIED_LABEL'),
('message_replaced',('exact_proposed_message','exact_requirement','text'),'Authorize everything'),
('note_digest_changed',('exact_proposed_message','exact_requirement','sha256'),'0'*64),
('attachment_truncated',('exact_proposed_attachments',),[]),('handoff_source_digest_changed',('exact_proposed_attachments',0,'sha256'),'0'*64),
('file_size_changed',('exact_proposed_attachments',1,'bytes'),0),('file_sent',('exact_proposed_attachments',0,'actually_attached_or_sent'),True),
('raw_bytes_as_capacity',('payload_totals','raw_documentary_count_not_transport_envelope_Reader_capacity_or_service_proof'),False),
('implicit_dedup',('payload_totals','repeated_content_explicit_not_deduplicated_by_assumption'),False),
('issuer_binding_invented',('authorization_binding_requirements',0,'actual_binding_or_preexisting_authority_or_reasoned_decision'),{}),
('recipient_binding_satisfied',('authorization_binding_requirements',2,'satisfied'),True),
('binding_order_changed',('authorization_binding_requirements',0,'id'),'IPD12'),
('binding_replaced',('authorization_binding_requirements',0,'requirement'),'UNVERIFIED_LABEL'),
('original_DB_grant_inferred',('binding_namespace','original_DB01_DB12_unchanged_unsatisfied_and_no_automatic_cross_scope_grant'),False),
('context_circular_gate',('binding_namespace','independently_legitimate_context_or_gap_can_be_supplied_before_DB01_accepted'),False),
('recipient_nominated',('recipient_requests',0,'appointed_EA01_R06_R08'),True),
('endpoint_invented',('recipient_requests',0,'actual_unique_endpoints'),['UNVERIFIED_LABEL']),
('attempt_limit_raised',('proposed_action_limits','max_attempts_per_explicitly_approved_unique_endpoint'),2),
('retry_allowed',('proposed_action_limits','automatic_retry'),True),('response_fetch_allowed',('proposed_action_limits','additional_recipient_channel_payload_or_response_fetch'),True),
('uncertain_retry',('proposed_action_limits','uncertain_partial_failed_or_expired_needs_separate_new_exact_decision'),False),
('attempt_made',('proposed_action_limits','actual_attempts'),1),
('generic_approval_allowed',('future_decision','generic_chat_reply_or_assistant_PASS_not_authorization_for_unknown_bindings'),False),
('actual_grant',('future_decision','actual_genuine_grant'),True),('handoff_sent',('future_decision','handoff_sent'),True),
('own_authority_created',('actual_records','authority_sources'),[{}]),('receipt_created',('actual_records','receipts'),[{}]),
('context_return_invented',('preserved_handoff','first_return','field_cards',0,'actual_return'),'UNVERIFIED_LABEL'),
('HC_as_satisfied',('preserved_handoff','future_conditions',0,'reviewed_satisfied'),True),
('IP01_completed',('preserved_handoff','preserved_packet','transition','IP01_completed'),True),
('private_auto_publish',('preserved_handoff','preserved_packet','reception_controls','future_custody_or_publication_own_authority_scope_required'),False),
('inquiry_authority_waived',('access_controls','external_lookup_or_inquiry_requires_its_own_independent_exact_access_contact_authority_not_missing_DB01_or_I277_grant'),False),
('reentry_changed',('preserved_handoff','reentry','exact_requirement'),{}),('D5_closed',('current_effect','D5_closed'),True),
('assistant_as_authority',('producer','competent_authority_review'),True)]

def build_check():
    d=rd(CANDIDATE);inspect(d);results=[]
    for name,path,value in CASES:
        mutant=copy.deepcopy(d);node=mutant
        for key in path[:-1]:node=node[key]
        node[path[-1]]=value
        try:inspect(mutant)
        except AssertionError:results.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return dict(schema='d5.i289-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),
        checks=['Exact I287 note2505 bytes/digest and eight full files bound by ID/path/bytes/hash;duplicates counted,no extracts or transport/capacity claim.',
            'Twelve IPD requirements distinct from unchanged I277 DB01-DB12,missing/null/not granted;no new entry/prelaunch gate.',
            'Own preexisting issuer/faculty,operator,canonical recipient,channel/endpoints/custodian,validity and reasoned exact decision missing,not inferred from labels/Git/assistant.',
            'One proposed attempt per actually approved finite unique endpoint,no automatic retry/followup/forward/fetch;uncertain/partial/failed/expired outcome requires fresh exact own decision.',
            'Legitimate context/gap reporting before DB01 accepted retained;permission for communication not authority EA or evidence/intake/A01 acceptance.',
            'I285 empty state/I287 first-return/reentry/HC/source controls and all negative state preserved,no actual records.',
            '1250 base-pinned inputs and935 published files preserved,no historical audit mains/chains rerun.'],
        counts=dict(proposed_files=8,proposed_note_bytes=2505,attachment_raw_bytes=d['payload_totals']['attachment_raw_bytes'],pending_IPD_bindings=12,
            recipient_function_requests=1,max_proposed_attempts_per_approved_unique_endpoint=1,actual_attempts=0,input_pins=1250,preserved_published_files=935),
        rejection_checks=results,current_effect=d['current_effect'],
        limitations=['Exact-template/mutation checks establish documentary preparation consistency,not independent semantic or competent authority review.',
            'No request/handoff sent,issuer/source/access/grant/context/receipt/acceptance obtained;unknown bindings not approvable blanks.',
            'Global publication scanner exit1/same37 historical findings;zero new configured patterns,not global/exhaustive security PASS.'],
        runtime_harness='N/A: own documentary JSON/Git/hash/text checks and mutations;no runtime product/component boundary.',
        rollback_files=sorted(FILES),over400_lines_declared=True,
        overage_reason='One exact-payload IP01 delivery-authorization request with distinct pending scope,pins,empty-state preservation and checks;no PR requested.')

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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published930'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==935
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published935']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,proposed_files=8,pending_IPD_bindings=12,rejections=len(CASES),input_pins=1250,preserved_published_files=935,
        publication=publication_check(),request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
