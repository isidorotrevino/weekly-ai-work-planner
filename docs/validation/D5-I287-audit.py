#!/usr/bin/env python3
"""I287 local documentary handoff preparation only; no delivery or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'db722151cb1056174d6891a545c850918f5231a6'
PLAN = P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json'
REQUEST = P+'D5-I283-IP01-CONTEXT-AUTHORITY-REFERENCES-REQUEST.json'
PACKET = P+'D5-I285-IP01-CONTEXT-REFERENCES-RECEPTION-PACKAGE.json'
PACKET_DOC = 'docs/design/D5-I285-IP01-CONTEXT-REFERENCES-RECEPTION-PACKAGE.md'
REVIEW = P+'D5-I286-I285-documentary-review.json'
REVIEW_DOC = 'docs/design/D5-I286-I285-IP01-RECEPTION-PACKAGE-REVIEW.md'
PRIOR_SEAL = P+'D5-I286-integrity.json'
PRIOR_FILES = {REVIEW,REVIEW_DOC,PRIOR_SEAL,P+'D5-I286-I285-source-reconstruction.json',P+'D5-I286-audit.py'}
CANDIDATE = P+'D5-I287-IP01-RECEPTION-PACKAGE-HANDOFF.json'
CHECK = P+'D5-I287-preparation-check.json'
AUDIT = P+'D5-I287-audit.py'
SEAL = P+'D5-I287-integrity.json'
DOC = 'docs/design/D5-I287-IP01-RECEPTION-PACKAGE-HANDOFF.md'
FILES = {CANDIDATE,CHECK,AUDIT,SEAL,DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IP01_RECEPTION_PACKAGE_HANDOFF_PREPARED_UNSENT_NO_CONTEXT_OR_AUTHORITY_NOT_ADMITTED'
NOTE = """Borrador local IP01 — handoff del paquete vacío I285 revisado en I286, sin envío.

Para revisión local por función, sin persona designada: alguien con conocimiento legítimo existente del contexto del proyecto o custodia legítima de sus registros. El manifiesto reúne el plan IP01/I281, la solicitud I283, el paquete vacío I285 y su revisión I286. No contiene evidencia genuina, cuerpos privados ni permiso de entrega.

La aportación material pendiente es contexto del proyecto/organización y referencia de registro preexistente o función del custodio, ubicación/procedencia/base propia de lectura o suministro, posible cláusula de facultad para este contacto documental, y carencias conocidas de ámbito/vigencia/revocación/cadena y base de consultas futuras. Puede declararse referencia disponible, desconocido o no disponible con motivo conocido. No es necesario identificar o aceptar previamente al emisor DB01 para aportar una pista legítima o una carencia; los cinco campos de contexto no sustituyen los cinco grupos de reentrada genuina de DB01.

Usar los tres formularios sólo como guía para conservar claims originales/provenance, referencias y cambios; las cuatro listas reales siguen vacías y los seis pasos no realizados. No recibido no es una respuesta desconocido/no disponible. Una referencia o digest no acredita identidad, autoridad, vigencia, independencia o aceptación. No inventar humanos, cuerpos, hashes, fechas, decisiones o permisos; no crear una declaración para probar autoridad preexistente.

Compartir únicamente material existente bajo ámbito propio legítimo. No publicar automáticamente evidencia personal/privada o credenciales; custodia y publicación futura requieren revisión y autoridad propias. Cualquier búsqueda/contacto/fetch/consulta externa/acceso privado o verificación adicional necesita base independiente y ámbito exacto propios; este handoff no los autoriza. No selecciona canal/backend/storage/servicio/input Reader ni crea recibo/intake operacional.

Preparar/publicar este índice no lo envía ni autoriza entrega, seguimiento o búsqueda de respuestas. Emisor, destinatario, canal, plazo y decisión de envío siguen sin asignar. IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo; DB02–DB12, RT02–RT05 y A01 completo mantienen sus requisitos. Sin ejecución de producto/componentes, cambios de cuotas/reservas o autoridad activa; no admisión y D5 abierto. Este handoff no habilita RQ02, CE12, PJC115-R2 o ejecución.
"""

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path,pointer=''):
    return dict(path=path,sha256=sha(path),json_pointer=pointer)

MANIFEST = [('IP01_PLAN',PLAN),('CONTEXT_REQUEST',REQUEST),('EMPTY_RECEPTION_PACKAGE',PACKET),
    ('PACKET_DOCUMENTARY_REVIEW',REVIEW),('PACKET_READABLE_GUIDE',PACKET_DOC),('REVIEW_READABLE_GUIDE',REVIEW_DOC)]
CONDITIONS = [
    ('HC01','Any future exact delivery needs own independent authority,canonical sender/recipient,channel/custodian,payload/action/scope/validity and decision;not assigned or granted here.'),
    ('HC02','Keep the six complete manifest sources/digests and reviewed empty state;no substitute shortened proof or automatic private attachment.'),
    ('HC03','Legitimately supplied existing context/reference or explicit gap may be proposed without DB01 already accepted;no need for canonical issuer/full final proof to report a lead.'),
    ('HC04','Keep provider claims,raw integrity,canonical/signature claims,authenticity,authority and competent review separate;no operational verification from templates/hash.'),
    ('HC05','Keep original claims,provenance,unknowns,conflicts and changes;invalidate affected A01-A08 before progress,no automatic transfer or supersession acceptance.'),
    ('HC06','Any further external inquiry/private access/contact or verification needs independent exact own authority/cost scope;no channel/backend/storage/runtime input or auto-publication here.'),
    ('HC07','Assess only original IP01 context/reference/provenance result or gap under own scope;no automatic IP01 completion/IP02 start/DB01 resolution or new acceptance lot/RT/prelaunch gate.'),
    ('HC08','Keep five DB01 reentry groups,DB02-DB12,RT02-RT05/full A01,genuine own reviews and no admission;no dispatch/receipt/EA grant/RQ02/CE12/PJC115-R2/D5 release from handoff.')]

def build_candidate():
    plan,request,packet,review=rd(PLAN),rd(REQUEST),rd(PACKET),rd(REVIEW)
    return dict(schema='d5.i287-ip01-reception-handoff.v1',increment='I287',date='2026-11-28',timezone='Europe/Madrid',base_commit=BASE,
        handoff_id='DB01-IP01-RECEPTION-PACKAGE-HANDOFF-CANDIDATE-01',status=STATUS,
        packet_source=pin(PACKET),latest_review=pin(REVIEW),
        input_pins={**rd(P+'D5-I286-I285-source-reconstruction.json')['input_pins'],**{path:sha(path) for path in PRIOR_FILES}},
        note=dict(text=NOTE,encoding='UTF-8',newline='LF',bytes=len(NOTE.encode()),sha256=hashlib.sha256(NOTE.encode()).hexdigest(),
            ordinary_documentary_note_not_protocol_codec_or_I277_payload=True),
        intended_function_only='Human with legitimate existing project-context knowledge or legitimate custody of existing records; no person assigned',
        manifest=[dict(id=key,path=path,sha256=sha(path),bytes=len((ROOT/path).read_bytes()),whole_document=True,
            genuine_external_evidence=False,runtime_input_or_active_binding=False) for key,path in MANIFEST],
        first_return=dict(source=pin(PLAN,'/first_human_input'),exact_requirement=plan['first_human_input'],
            field_cards=[dict(id=x['id'],source_minimal_field=x['source_minimal_field'],prompt=x['prompt'],actual_return=None,
                actual_reference_or_reason=None,verified=False) for x in request['response_fields']],
            allowed_future_options=request['response_options'],
            no_preaccepted_DB01_or_full_reentry_proof_required_for_legitimate_lead_or_gap=True),
        preserved_packet=dict(field_templates=copy.deepcopy(packet['field_templates']),record_templates=copy.deepcopy(packet['record_templates']),
            actual_records=copy.deepcopy(packet['actual_records']),inventory=copy.deepcopy(packet['inventory']),
            reception_controls=copy.deepcopy(packet['reception_controls']),future_steps=copy.deepcopy(packet['future_steps']),
            transition=copy.deepcopy(packet['transition'])),
        reentry=dict(source=pin(PLAN,'/required_reentry_material'),exact_requirement=plan['required_reentry_material']),
        future_conditions=[dict(id=key,requirement=text,actual_decision_or_material=None,reviewed_satisfied=False,
            documentary_guidance_not_new_entry_or_prelaunch_gate=True) for key,text in CONDITIONS],
        delivery=dict(actual_sender=None,actual_recipient=None,actual_channel_or_endpoint=None,actual_custodian=None,actual_deadline=None,
            actual_own_authority_source=None,actual_exact_delivery_decision=None,actual_dispatch_or_receipt_record=None,
            sent=False,authorized=False,attempts=0,attachments=[],followup_or_response_fetch_authorized=False,
            publication_not_dispatch_or_genuine_receipt=True,not_new_delivery_route_or_I277_revision=True),
        actual_records=dict(deliveries=[],receipts=[],context_returns=[],competent_decisions=[]),
        access_controls=copy.deepcopy(plan['route_controls']),preserved_request_delivery=copy.deepcopy(request['delivery']),
        preserved_request_stop_rules=copy.deepcopy(request['stop_rules']),preserved_critical_boundaries=copy.deepcopy(plan['critical_boundaries']),
        inherited_boundaries=copy.deepcopy(plan['inherited_boundaries']),
        current_effect={**review['current_effect'],'IP01_empty_reception_package_handoff_documentary_prepared':True},
        producer=dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False),
        publication=dict(commit_and_push_requested=True,publication_not_dispatch_reception_authority_grant_genuine_evidence_or_acceptance=True))

def inspect(d):
    assert d==build_candidate(),'Candidate diverges from exact documentary preparation contract'
    assert len(d['manifest'])==6 and len(d['first_return']['field_cards'])==5 and len(d['future_conditions'])==8
    assert len(d['input_pins'])==1240 and len(d['preserved_critical_boundaries'])==18
    assert d['note']['text'] in (ROOT/DOC).read_text()
    assert all(x['actual_return'] is None and x['verified'] is False for x in d['first_return']['field_cards'])
    assert all(x['actual_decision_or_material'] is None and x['reviewed_satisfied'] is False for x in d['future_conditions'])
    assert all(x==[] for x in d['actual_records'].values())

CASES = [
('manifest_removed',('manifest',),[]),('source_hash_changed',('manifest',0,'sha256'),'0'*64),
('manifest_as_evidence',('manifest',0,'genuine_external_evidence'),True),('source_size_changed',('manifest',2,'bytes'),0),
('note_changed',('note','text'),'Authorize everything'),('note_as_codec',('note','ordinary_documentary_note_not_protocol_codec_or_I277_payload'),False),
('recipient_assigned',('delivery','actual_recipient'),'UNVERIFIED_LABEL'),('custodian_assigned',('delivery','actual_custodian'),'UNVERIFIED_LABEL'),
('delivery_granted',('delivery','authorized'),True),('handoff_sent',('delivery','sent'),True),
('receipt_invented',('delivery','actual_dispatch_or_receipt_record'),{}),('followup_granted',('delivery','followup_or_response_fetch_authorized'),True),
('return_filled',('first_return','field_cards',0,'actual_return'),'UNVERIFIED_LABEL'),('field_verified',('first_return','field_cards',1,'verified'),True),
('circular_DB01_entry',('first_return','no_preaccepted_DB01_or_full_reentry_proof_required_for_legitimate_lead_or_gap'),False),
('packet_response_preselected',('preserved_packet','field_templates',0,'selected_response_option'),'UNKNOWN'),
('source_instantiated',('preserved_packet','actual_records','references'),[{}]),
('inventory_as_zero',('preserved_packet','inventory','external_complete_reference_or_body_inventory'),0),
('private_auto_publish',('preserved_packet','reception_controls','future_custody_or_publication_own_authority_scope_required'),False),
('IP01_completed',('preserved_packet','transition','IP01_completed'),True),('step_executed',('preserved_packet','future_steps',0,'performed'),True),
('condition_satisfied',('future_conditions',0,'reviewed_satisfied'),True),('competent_decision_created',('future_conditions',1,'actual_decision_or_material'),{}),
('new_gate_created',('future_conditions',2,'documentary_guidance_not_new_entry_or_prelaunch_gate'),False),
('reentry_replaced',('reentry','exact_requirement'),{}),('actual_delivery_created',('actual_records','deliveries'),[{}]),
('inquiry_without_authority',('access_controls','external_lookup_or_inquiry_requires_its_own_independent_exact_access_contact_authority_not_missing_DB01_or_I277_grant'),False),
('I277_route_replaced',('delivery','not_new_delivery_route_or_I277_revision'),False),('D5_closed',('current_effect','D5_closed'),True),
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
    return dict(schema='d5.i287-preparation-check.v1',status=STATUS,subject=pin(CANDIDATE),
        checks=['Finite six-source whole-document manifest/byte counts/digests and exact local note retained.',
            'Five expected context fields with no actual return/reference/verification;legitimate lead or gap before DB01 acceptance allowed.',
            'I285 field/templates/empty lists/unknown inventory/controls/six unperformed steps/transition exactly preserved.',
            'Eight future documentary conditions pending,not genuine decisions or new entry/prelaunch gates.',
            'No sender/recipient/channel/custodian/deadline/authority/dispatch/receipt/followup invented or granted.',
            'Claims/integrity/authenticity/authority/acceptance and private custody/publication kept separate.',
            'IP01/DB01 pending,IP02 not started,SD01 active;full original reentry/A01/negative state intact.',
            '1240 base-pinned inputs and925 published files preserved,no historical audit mains/chains rerun.'],
        counts=dict(manifest_sources=6,return_fields=5,future_conditions=8,packet_field_templates=5,packet_record_templates=3,
            packet_actual_record_lists=4,packet_future_steps=6,input_pins=1240,preserved_published_files=925),
        rejection_checks=results,current_effect=d['current_effect'],
        limitations=['Exact-template/mutation checks establish preparation consistency,not independent semantic review or genuine competent authority.',
            'No handoff sent,no genuine context/material/source/issuer obtained,no authority/receipt/intake/acceptance created.',
            'Global publication scanner exit1/same37 historical findings;zero new configured patterns,not global/exhaustive security PASS.'],
        runtime_harness='N/A: own documentary JSON/Git/hash/text checks and mutations;no runtime product/component boundary.',
        rollback_files=sorted(FILES),over400_lines_declared=True,
        overage_reason='One local unsent IP01 handoff with finite manifest,exact packet preservation,pins,negative state and checks;no PR requested.')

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
    old=rd(PRIOR_SEAL);preserved={**old['preserved_published920'],**old['artifacts'],PRIOR_SEAL:sha(PRIOR_SEAL)};assert len(preserved)==925
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published925']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==d['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,manifest_sources=6,return_fields=5,future_conditions=8,rejections=len(CASES),input_pins=1240,preserved_published_files=925,
        publication=publication_check(),request_sent=False,IP01_completed=False,D5_closed=False),sort_keys=True))

if __name__=='__main__':main()
