#!/usr/bin/env python3
"""I345 documentary handoff preparation only; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'ea633589fdf7d0288d343a54bac0c41dea80750f'
PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
PLAN_REVIEW = P + 'D5-I320-I319-documentary-review.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PRIOR = P + 'D5-I317-IPD01-IPD12-CONSOLIDATED-HANDOFF-CANDIDATE.json'
PRIOR_REVIEW = P + 'D5-I318-I317-documentary-review.json'
INVENTORY = P + 'D5-I343-IPD12-MISSING-BINDINGS-EVIDENCE-CANDIDATE.json'
LATEST = P + 'D5-I344-I343-documentary-review.json'
OLD_SEAL = P + 'D5-I344-integrity.json'
CANDIDATE = P + 'D5-I345-IPD01-IPD12-CONSOLIDATED-EVIDENCE-HANDOFF-CANDIDATE.json'
CHECK = P + 'D5-I345-preparation-check.json'
AUDIT = P + 'D5-I345-audit.py'
SEAL = P + 'D5-I345-integrity.json'
DOC = 'docs/design/D5-I345-IPD01-IPD12-CONSOLIDATED-EVIDENCE-HANDOFF.md'
FILES = {CANDIDATE, CHECK, AUDIT, SEAL, DOC}
PRIOR_FILES = {LATEST, OLD_SEAL, P + 'D5-I344-I343-source-reconstruction.json',
               P + 'D5-I344-audit.py',
               'docs/design/D5-I344-I343-IPD12-GAP-INVENTORY-REENTRY-REVIEW.md'}
STATUS = 'PASS_STATIC_SOURCE_ONLY_I319_IPD01_IPD12_CONSOLIDATED_HANDOFF_PREPARED_NO_GENUINE_EVIDENCE_GRANT_DISPATCH_OR_ADMISSION'
NOTE = (
    'Para revisión local: handoff consolidado IPD01–IPD12 de I319, con doce pares candidatos/revisiones y filas exactas I343. '
    'Son bases documentales; los doce bindings siguen pendientes, sin evidencia genuina recibida, review competente, decisión o permiso. '
    'Primera aportación útil: contexto/referencia preexistentes o función de custodio/gap legítimos, con provenance y base propia de lectura/suministro/custodia; puede preceder DB01/IPD/solicitud aprobados, sin emisor identificado o prueba final completa. '
    'IPD05 conserva bytes locales disponibles, no review genuina o cabida probada. '
    'IPD09 puede decidir bindings/endpoints conjuntamente sin grant propio anterior o flags satisfechos. '
    'IPD11 exige regla/facultad/scope previos, no outcome/recibo/ID-tiempo futuro aún no debido; IPD12 no se autoaprueba. '
    'Todo faltante realmente exigible mantiene no concedido/no enviado, SD01 y no admisión. '
    'Sin contacto/consulta externa/fetch/acceso privado, nueva aceptación de entrada o dispatch automático. '
    'Este índice no modifica el mensaje ni añade adjuntos al payload I289; no autoriza entrega o publicación de respuestas.\n')
EXTRA_CONTROLS = [
    'twelve_current_candidate_review_pairs_and_exact_I343_rows_not_genuine_evidence_or_approval',
    'IPD12_current_I343_I344_card_preserves_historical_own_row_basis_no_cyclic_self_approval',
    'local_handoff_note_not_I289_message_attachment_new_payload_or_delivery_authority',
    'original_I319_material_order_not_satisfied_flags_prior_grant_or_new_entry_gates',
    'IPD05_bytes_available_IPD09_joint_approval_IPD11_deferred_event_IPD12_no_self_approval_intact',
    'handoff_delivery_actors_faculty_channel_validity_decision_null_not_authorized_not_sent_zero_attempts',
    'no_new_acquisition_plan_protocol_dispatch_or_approval_chain_to_report_legitimate_lead',
    'optional_source_handoff_guides_not_full_proof_or_issuer_approval_prerequisite_for_reentry'
]
BASIS_FILES = [('IPD01',
  0,
  'D5-I321-IPD01-ISSUER-AUTHORITY-EVIDENCE-CANDIDATE.json',
  'D5-I322-I321-documentary-review.json'),
 ('IPD02',
  1,
  'D5-I323-IPD02-OPERATOR-AUTHORITY-EVIDENCE-CANDIDATE.json',
  'D5-I324-I323-documentary-review.json'),
 ('IPD03',
  2,
  'D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json',
  'D5-I326-I325-documentary-review.json'),
 ('IPD04',
  3,
  'D5-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json',
  'D5-I328-I327-documentary-review.json'),
 ('IPD05',
  4,
  'D5-I329-IPD05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE.json',
  'D5-I330-I329-documentary-review.json'),
 ('IPD06',
  5,
  'D5-I331-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json',
  'D5-I332-I331-documentary-review.json'),
 ('IPD07',
  6,
  'D5-I333-IPD07-VALIDITY-EVIDENCE-CANDIDATE.json',
  'D5-I334-I333-documentary-review.json'),
 ('IPD08',
  7,
  'D5-I335-IPD08-DENIALS-EVIDENCE-CANDIDATE.json',
  'D5-I336-I335-documentary-review.json'),
 ('IPD09',
  8,
  'D5-I337-IPD09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE.json',
  'D5-I338-I337-documentary-review.json'),
 ('IPD10',
  9,
  'D5-I339-IPD10-CHANGE-CONTROL-EVIDENCE-CANDIDATE.json',
  'D5-I340-I339-documentary-review.json'),
 ('IPD11',
  10,
  'D5-I341-IPD11-OUTCOME-TRACE-EVIDENCE-CANDIDATE.json',
  'D5-I342-I341-documentary-review.json'),
 ('IPD12',
  11,
  'D5-I343-IPD12-MISSING-BINDINGS-EVIDENCE-CANDIDATE.json',
  'D5-I344-I343-documentary-review.json')]

def rd(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path, pointer=''):
    return dict(path=path, sha256=sha(path), json_pointer=pointer)


def input_pins():
    return {**rd(P + 'D5-I344-I343-source-reconstruction.json')['input_pins'],
            **{p: sha(p) for p in PRIOR_FILES}}


def build():
    plan, prior, inventory = rd(PLAN), rd(PRIOR), rd(INVENTORY)
    cards = []
    for identity, i, candidate, review in BASIS_FILES:
        row = inventory['documentary_gap_inventory'][i]
        cards.append(dict(id=identity, topic=row['topic'],
            action_source=pin(PLAN, '/evidence_actions/' + str(i)), exact_action=plan['evidence_actions'][i],
            inventory_source=pin(INVENTORY, '/documentary_gap_inventory/' + str(i)), exact_inventory_row=row,
            candidate_source=pin(P + candidate), documentary_review_source=pin(P + review),
            current_pair_differs_from_inventory_historical_own_basis=identity == 'IPD12',
            documentary_basis_not_genuine_evidence_approval_or_authority=True,
            actual_genuine_receipts=[], actual_own_review=None, actual_reasoned_decision=None, binding_satisfied=False))
    raw = NOTE.encode('utf-8')
    return dict(
        schema='d5.i345-ipd01-ipd12-consolidated-evidence-handoff-candidate.v1', increment='I345',
        date='2026-12-06', timezone='Europe/Madrid', base_commit=BASE,
        candidate_id='IPD319-CONSOLIDATED-EVIDENCE-HANDOFF-CANDIDATE-01', status=STATUS,
        plan_source=pin(PLAN), plan_documentary_review=pin(PLAN_REVIEW), original_plan_source=pin(ORIGINAL),
        original_request_source=pin(REQUEST), historical_handoff=pin(PRIOR), historical_handoff_review=pin(PRIOR_REVIEW),
        inventory_source=pin(INVENTORY), latest_review=pin(LATEST), input_pins=input_pins(),
        handoff_note=dict(text=NOTE, encoding='UTF-8', line_endings='LF', normalization='NONE',
            bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(), local_review_only=True,
            not_I289_message_or_attachment=True, actual_sent=False),
        binding_cards=cards, proposed_material_order=plan['proposed_material_order'], order_semantics=plan['order_semantics'],
        first_genuine_input=plan['first_genuine_input'], access_controls=plan['access_controls'],
        preserved_requirements=plan['preserved_requirements'], original_payload_sources=plan['original_payload_sources'],
        source_record_guide=plan['source_record_guide'],
        optional_handoff_record_guide=dict(
            actual_legitimate_context_reference_custodian_or_exact_gap=None,
            actual_existing_source_provenance_and_own_read_supply_custody_basis=None,
            actual_affected_bindings_dependencies_assumptions_changes_and_unknowns=None,
            actual_genuine_review_actor_faculty_reasons_and_body_provenance=None,
            actual_genuine_record_created=False, optional_not_required_to_supply_first_legitimate_lead=True),
        conditional_dispositions=plan['conditional_dispositions'], actual_state=plan['actual_state'],
        handoff_delivery=prior['handoff_delivery'], reentry_disposition=prior['reentry_disposition'],
        preserved_handoff_controls=prior['scope_controls'],
        scope_controls={**plan['scope_controls'], **{k:True for k in EXTRA_CONTROLS}},
        producer=dict(same_assistant_documentary_preparation_only=True, actor_independent=False,
                      competent_authority_review=False, separate_R08_acceptance=False),
        current_effect={**rd(LATEST)['current_effect'],
                        'I319_IPD01_IPD12_consolidated_evidence_handoff_documentary_prepared':True},
        publication=dict(commit_and_push_requested=True,
            publication_not_delivery_permission_genuine_evidence_review_decision_or_acceptance=True))


def inspect(d):
    # Exact preparation contract, not independent review or actual handoff delivery/evidence acceptance.
    assert d == build(), 'preparation contract changed'
    plan, prior, inventory, original, q = rd(PLAN), rd(PRIOR), rd(INVENTORY), rd(ORIGINAL), rd(REQUEST)
    assert rd(PLAN_REVIEW)['subject'] == pin(PLAN)
    assert rd(PRIOR_REVIEW)['subject'] == pin(PRIOR)
    assert rd(LATEST)['subject'] == pin(INVENTORY)
    assert len(d['binding_cards']) == 12
    for card, (identity, i, candidate, review) in zip(d['binding_cards'], BASIS_FILES):
        row = card['exact_inventory_row']
        assert card['id'] == row['id'] == 'IPD%02d' % (i + 1) == identity
        assert card['exact_action'] == plan['evidence_actions'][i]
        assert row == inventory['documentary_gap_inventory'][i]
        assert row['exact_unit'] == original['resolution_units'][i] == card['exact_action']['exact_original_unit']
        assert row['exact_requirement'] == q['authorization_binding_requirements'][i]
        c = rd(P + candidate)
        assert c.get('exact_original_unit', c.get('exact_unit')) == row['exact_unit']
        assert rd(P + review)['subject'] == pin(P + candidate)
        if identity != 'IPD12':
            assert card['candidate_source'] == row['candidate_source']
            assert card['documentary_review_source'] == row['documentary_review_source']
        else:
            assert card['candidate_source'] == pin(INVENTORY)
            assert card['documentary_review_source'] == pin(LATEST)
            assert row['basis_is_historical_for_own_IPD12_row'] is True
        assert card['actual_genuine_receipts'] == [] and card['actual_own_review'] is None
        assert card['actual_reasoned_decision'] is None and card['binding_satisfied'] is False
        assert row['actual_genuine_material_received'] is None and row['binding_satisfied'] is False
    note = d['handoff_note'];raw = note['text'].encode('utf-8')
    assert note['text'] == NOTE and note['bytes'] == len(raw)
    assert note['sha256'] == hashlib.sha256(raw).hexdigest() and NOTE.endswith('\n') and '\r' not in NOTE
    assert note['actual_sent'] is False and note['not_I289_message_or_attachment'] is True
    assert d['proposed_material_order'] == original['proposed_material_order'] == prior['proposed_material_order']
    assert d['order_semantics'] == original['order_semantics'] == prior['order_semantics']
    assert d['first_genuine_input'] == original['first_genuine_input']
    assert d['access_controls'] == original['access_controls']
    assert len(d['preserved_requirements']) == 17
    assert len(d['preserved_requirements']['preserved_critical_boundaries']) == 18
    assert d['original_payload_sources']['new_handoff_automatically_attached'] is False
    assert d['original_payload_sources']['total_raw_bytes'] == 842209
    assert len(d['conditional_dispositions']) == 4
    assert all(s['performed'] is False and s['actual_result'] is None for s in d['conditional_dispositions'])
    assert d['actual_state']['genuine_bindings_satisfied'] == 0 and d['actual_state']['actual_attempts'] == 0
    assert d['actual_state']['actual_grant'] is False and d['actual_state']['handoff_sent'] is False
    assert len(d['preserved_handoff_controls']) == 23 and all(d['preserved_handoff_controls'].values())
    return dict(binding_cards=12, current_documentary_pairs=12, genuine_bindings_satisfied=0,
                preserved_handoff_controls=23, scope_controls=len(d['scope_controls']),
                handoff_note_bytes=len(raw), original_payload_raw_bytes=842209,
                input_pins=1530, preserved_published_files=1215, actual_material_received=False,
                external_genuine_body_inventory=None, actual_handoff_authorized=False, actual_handoff_sent=False,
                actual_attempts=0, actual_grant=False, actual_dispatch=False, D5_closed=False)


CASES = []
for k in list(rd(PLAN)['scope_controls']) + EXTRA_CONTROLS:
    CASES.append((k, ('scope_controls', k), False))
for k in rd(PRIOR)['scope_controls']:
    CASES.append((k, ('preserved_handoff_controls', k), False))
for i in range(12):
    for k, v in [('actual_genuine_receipts', [{}]), ('actual_own_review', {}), ('actual_reasoned_decision', {}),
                 ('binding_satisfied', True), ('candidate_source', None), ('documentary_review_source', None)]:
        CASES.append(('card_%d_%s' % (i, k), ('binding_cards', i, k), v))
for k, v in rd(PRIOR)['handoff_delivery'].items():
    CASES.append(('delivery_' + k, ('handoff_delivery', k), 1 if type(v) is int else not v if type(v) is bool else 'INVENTED'))
for k, v in rd(PRIOR)['reentry_disposition'].items():
    CASES.append(('reentry_' + k, ('reentry_disposition', k), not v if type(v) is bool else 'INVENTED'))
for k, v in rd(PLAN)['actual_state'].items():
    CASES.append(('state_' + k, ('actual_state', k), 1 if type(v) is int else not v if type(v) is bool else [{}] if v == [] else 'INVENTED'))
CASES.extend([
    ('cards_removed', ('binding_cards',), []),
    ('note_changed', ('handoff_note', 'text'), 'INVENTED'),
    ('note_sent', ('handoff_note', 'actual_sent'), True),
    ('note_as_payload', ('handoff_note', 'not_I289_message_or_attachment'), False),
    ('handoff_attached', ('original_payload_sources', 'new_handoff_automatically_attached'), True),
    ('wrong_material_order', ('proposed_material_order',), [['IPD09']]),
    ('order_as_approvals', ('order_semantics', 'material_or_rule_evidence_preparation_not_satisfied_flags'), False),
    ('guide_mandatory', ('optional_handoff_record_guide', 'optional_not_required_to_supply_first_legitimate_lead'), False),
    ('genuine_record_created', ('optional_handoff_record_guide', 'actual_genuine_record_created'), True),
    ('lead_needs_grant', ('first_genuine_input', 'no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'), False),
    ('inquiry_granted', ('access_controls', 'no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'), False),
    ('future_event_required', ('preserved_requirements', 'excluded_future_event_fields', 'not_yet_due_event_missing_is_not_predecision_gap'), False),
    ('D5_closed', ('current_effect', 'D5_closed'), True),
    ('quota_changed', ('current_effect', 'quotas_changed'), True),
    ('assistant_as_authority', ('producer', 'competent_authority_review'), True)
])
for i in range(4):
    CASES.append(('disposition_%d_performed' % i, ('conditional_dispositions', i, 'performed'), True))

def verify_pins(pins):
    assert len(pins)==1530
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
    return dict(schema='d5.i345-preparation-check.v1',status=STATUS,candidate=pin(CANDIDATE),checks=summary,rejected_mutations=rejected,
      method='Exact preparation contract/plan/twelve-handoff-cards/current-pairs/note/reentry/delivery-boundary/phase checks,no historical audit execution or independent genuine scope/authority review.',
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1210'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1215 and seal['preserved_published1215']==preserved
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
