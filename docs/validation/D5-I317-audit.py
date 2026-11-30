#!/usr/bin/env python3
"""I317 documentary preparation checks only; no historical audit or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'e7162230ac1b4c9f414f9e2d4ea3f24e70a83a60'
PLAN = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
INVENTORY = P + 'D5-I315-IPD12-MISSING-BINDINGS-CANDIDATE.json'
LATEST = P + 'D5-I316-I315-documentary-review.json'
OLD_SEAL = P + 'D5-I316-integrity.json'
CANDIDATE = P + 'D5-I317-IPD01-IPD12-CONSOLIDATED-HANDOFF-CANDIDATE.json'
CHECK = P + 'D5-I317-preparation-check.json'
AUDIT = P + 'D5-I317-audit.py'
SEAL = P + 'D5-I317-integrity.json'
DOC = 'docs/design/D5-I317-IPD01-IPD12-CONSOLIDATED-HANDOFF.md'
FILES = {CANDIDATE, CHECK, AUDIT, SEAL, DOC}
PRIOR_FILES = {LATEST, OLD_SEAL, P+'D5-I316-I315-source-reconstruction.json',
               P+'D5-I316-audit.py', 'docs/design/D5-I316-I315-IPD12-GAP-INVENTORY-REENTRY-REVIEW.md'}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD01_IPD12_HANDOFF_PREPARED_GENUINE_BINDINGS_PENDING_NO_GRANT_DISPATCH_OR_ADMISSION'
NOTE = ('Para revisión local: índice consolidado de los doce bindings IPD01–IPD12 de I291, '
        'con candidatas y revisiones documentales, requisitos y faltantes originales. '
        'Los doce siguen pendientes: no evidencia recibida, revisión competente, decisión o permiso. '
        'Primera aportación útil: contexto/referencia preexistentes o función de custodio/gap legítimos, '
        'con provenance y base propia de lectura/suministro/custodia; puede preceder DB01/IPD aprobados. '
        'No contacto, consulta externa, fetch, entrega o nueva aceptación de entrada. '
        'IPD09 puede decidir bindings/endpoints conjuntamente sin grant propio anterior. '
        'IPD11 exige regla/facultad/scope previos, no outcome/recibo futuro aún no debido. '
        'Todo faltante realmente requerido conserva no concedido/no enviado, SD01 y no admisión. '
        'Este índice no modifica ni añade adjuntos al payload I289 y no autoriza dispatch.\n')
CONTROL_KEYS = [
    'local_index_not_delivery_route_or_revision_of_I289_payload',
    'all12_pending_not_complete_genuine_inventory_or_sufficiency_review',
    'no_new_gate_lot_RT_protocol_or_entry_acceptance_phase',
    'legitimate_existing_lead_or_gap_before_DB01_IPD_or_request_approval',
    'external_inquiry_needs_independent_exact_own_authority_not_missing_grant',
    'expected_material_and_access_rules_not_received_sources_or_permissions',
    'IPD05_local_bytes_available_not_missing_payload_or_genuine_approval_capacity',
    'IPD09_joint_binding_endpoint_decision_no_prior_self_grant_or_satisfied_flags',
    'IPD11_own_trace_rule_faculty_scope_required_predecision',
    'not_yet_due_outcome_receipt_ID_time_not_predecision_gap_or_dependency',
    'IPD12_inventory_not_self_approval_or_genuine_reasoned_reject_defer',
    'any_actually_required_missing_binding_source_faculty_scope_currentness_keeps_SD01',
    'unknown_not_external_zero_unavailable_response_global_absence_or_infeasibility',
    'no_auto_dispatch_after_collection_review_decision_or_annotation_separate_authorized_action',
    'original_single_attempt_denials_change_uncertainty_no_free_retry_preserved',
    'changed_sources_scope_actor_epoch_policy_validity_invalidate_affected_A01_A08_no_transfer',
    'private_future_material_own_custody_content_publication_faculty_no_auto_commit',
    'full_A01_RT02_RT05_genuine_R06_R08_not_satisfied_by_IPD_or_contact_permission',
    'all14_exclusions_no_backward_W02_roster_CE10_or_blanket_R01_R02',
    'both_Readers_costs_caps_guards_outputs_quotas_reserves_unchanged_no_capacity_CPU900_proof',
    'CE12_private_deferred_no_final_events_as_new_prelaunch_or_claim_self_condition',
    'same_assistant_checks_publication_not_genuine_authority_independence_or_acceptance',
    'no_product_component_execution_crypto_probes_config_or_quota_reserve_change',
]
INHERIT = ['exact_phase_split', 'original_action_limits', 'original_future_decision',
           'binding_namespace', 'own_gap_review_template', 'legitimate_reentry_information_template',
           'excluded_future_event_fields', 'actual_records', 'actual_state', 'conditional_future_steps',
           'preserved_plan', 'first_genuine_input', 'access_controls', 'preserved_request_delivery',
           'preserved_request_stop_rules', 'preserved_critical_boundaries', 'inherited_boundaries']

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path, pointer=''):
    return dict(path=path, sha256=sha(path), json_pointer=pointer)

def input_pins():
    return {**rd(P+'D5-I316-I315-source-reconstruction.json')['input_pins'],
            **{path:sha(path) for path in PRIOR_FILES}}

def build():
    plan, inv = rd(PLAN), rd(INVENTORY)
    cards = []
    for i, row in enumerate(inv['documentary_gap_inventory']):
        candidate = row['candidate_source'] if i < 11 else pin(INVENTORY)
        review = row['documentary_review_source'] if i < 11 else pin(LATEST)
        cards.append(dict(id=row['id'], topic=row['topic'],
                          inventory_source=pin(INVENTORY, '/documentary_gap_inventory/'+str(i)),
                          exact_inventory_row=row, candidate_source=candidate, documentary_review_source=review,
                          actual_genuine_receipts=[], actual_own_review=None, actual_reasoned_decision=None,
                          binding_satisfied=False))
    raw = NOTE.encode('utf-8')
    return dict(schema='d5.i317-ipd-consolidated-handoff-candidate.v1', increment='I317',
        date='2026-11-30', timezone='Europe/Madrid', base_commit=BASE,
        candidate_id='IPD291-CONSOLIDATED-HANDOFF-CANDIDATE-01', status=STATUS,
        plan_source=pin(PLAN), original_request_source=pin(REQUEST), inventory_source=pin(INVENTORY),
        latest_review=pin(LATEST), input_pins=input_pins(),
        handoff_note=dict(text=NOTE, encoding='UTF-8', line_endings='LF', normalization='NONE',
                          bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(), local_review_only=True,
                          not_I289_message_or_attachment=True, actual_sent=False),
        binding_cards=cards, proposed_material_order=plan['proposed_material_order'],
        order_semantics=plan['order_semantics'],
        preserved_requirements={key:inv[key] for key in INHERIT},
        original_payload_sources=dict(message=pin(REQUEST, '/exact_proposed_message'),
                                      attachments=pin(REQUEST, '/exact_proposed_attachments'),
                                      note_bytes=2505, whole_files=8, file_bytes=839704, total_raw_bytes=842209,
                                      original_payload_unchanged=True, new_handoff_automatically_attached=False),
        handoff_delivery=dict(actual_sender=None, actual_operator=None, actual_recipients=None,
                             actual_channel_or_endpoints=None, actual_custodian=None, actual_own_authority=None,
                             actual_validity=None, actual_decision=None, actual_dispatch_or_receipt=None,
                             authorized=False, sent=False, attempts=0),
        reentry_disposition=dict(actual_legitimate_input=None, actual_source_provenance_or_own_access_basis=None,
                                actual_material_received=False, actual_verified_or_accepted=False,
                                actual_external_genuine_body_inventory=None,
                                actual_competent_sufficiency_or_gap_review=None,
                                actual_reasoned_decision=None, new_entry_gate_created=False),
        scope_controls={key:True for key in CONTROL_KEYS},
        current_effect={**rd(LATEST)['current_effect'], 'IPD01_IPD12_consolidated_documentary_handoff_prepared':True},
        producer=dict(same_assistant_documentary_preparation_only=True, actor_independent=False,
                      competent_authority_review=False, separate_R08_acceptance=False),
        publication=dict(commit_and_push_requested=True,
                         publication_not_authority_contact_permission_material_receipt_or_acceptance=True))

def inspect(d):
    # Exact preparation contract, not independent semantic or genuine authority review.
    assert d == build(), 'preparation contract changed'
    plan, q = rd(PLAN), rd(REQUEST)
    ids = ['IPD%02d'%i for i in range(1,13)]
    assert [row['id'] for row in d['binding_cards']] == ids
    seen = set()
    for group in d['proposed_material_order']:
        assert not seen.intersection(group)
        for identity in group:
            unit = plan['resolution_units'][ids.index(identity)]
            assert set(unit['material_preparation_dependencies']) <= seen
        seen.update(group)
    assert seen == set(ids) and len(d['proposed_material_order']) == 5
    for i, card in enumerate(d['binding_cards']):
        row = card['exact_inventory_row']
        assert row['exact_unit'] == plan['resolution_units'][i]
        assert row['exact_requirement'] == q['authorization_binding_requirements'][i]
        assert rd(card['candidate_source']['path'])['exact_unit'] == row['exact_unit']
        assert rd(card['documentary_review_source']['path'])['subject'] == card['candidate_source']
        assert card['actual_genuine_receipts'] == [] and card['actual_own_review'] is None
        assert card['actual_reasoned_decision'] is None and card['binding_satisfied'] is False
    note = q['exact_proposed_message']['exact_requirement']
    raw = note['text'].encode('utf-8')
    assert len(raw) == note['bytes'] == 2505 and hashlib.sha256(raw).hexdigest() == note['sha256']
    attachments = q['exact_proposed_attachments']
    assert len(attachments) == 8 and sum(row['bytes'] for row in attachments) == 839704
    for row in attachments:
        assert len((ROOT/row['path']).read_bytes()) == row['bytes'] and sha(row['path']) == row['sha256']
    return dict(binding_cards=12, original_material_groups=5, documentary_candidate_review_pairs=12,
                scope_controls=len(CONTROL_KEYS), original_payload_raw_bytes=842209,
                genuine_bindings_satisfied=0, new_entry_gates=0, actual_attempts=0,
                external_genuine_body_count=None, actual_grant=False, actual_dispatch=False, D5_closed=False)

CASES = []
for i in range(12):
    CASES.extend([('binding_%02d_satisfied'%i, ('binding_cards',i,'binding_satisfied'), True),
                  ('binding_%02d_received'%i, ('binding_cards',i,'actual_genuine_receipts'), [{}])])
for key in CONTROL_KEYS:
    CASES.append((key, ('scope_controls',key), False))
CASES.extend([
    ('inventory_incomplete', ('binding_cards',), []),
    ('order_broken', ('proposed_material_order',), [['IPD09']]),
    ('note_sent', ('handoff_note','actual_sent'), True),
    ('payload_extra_attachment', ('original_payload_sources','new_handoff_automatically_attached'), True),
    ('sender_invented', ('handoff_delivery','actual_sender'), 'INVENTED'),
    ('delivery_granted', ('handoff_delivery','authorized'), True),
    ('dispatch_created', ('handoff_delivery','sent'), True),
    ('attempt_consumed', ('handoff_delivery','attempts'), 1),
    ('reentry_accepted', ('reentry_disposition','actual_verified_or_accepted'), True),
    ('external_body_count_zero', ('reentry_disposition','actual_external_genuine_body_inventory'), 0),
    ('new_entry_gate', ('reentry_disposition','new_entry_gate_created'), True),
    ('genuine_decision_invented', ('reentry_disposition','actual_reasoned_decision'), 'DEFER'),
    ('future_outcome_required', ('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'), False),
    ('trace_rule_waived', ('preserved_requirements','excluded_future_event_fields','required_own_trace_rule_and_authority_not_waived'), False),
    ('D5_closed', ('current_effect','D5_closed'), True),
    ('quota_changed', ('current_effect','quotas_changed'), True),
    ('assistant_as_authority', ('producer','competent_authority_review'), True),
])

def verify_pins(pins):
    assert len(pins) == 1390
    request = ''.join(BASE+':'+path+'\n' for path in sorted(pins)).encode()
    stream = io.BytesIO(subprocess.check_output(['git','cat-file','--batch'], cwd=ROOT, input=request))
    for path, digest in sorted(pins.items()):
        header = stream.readline().decode().split()
        assert len(header) == 3 and header[1] == 'blob', path
        body = stream.read(int(header[2]))
        assert stream.read(1) == b'\n' and hashlib.sha256(body).hexdigest() == digest == sha(path), path
    assert not stream.read()

def preparation_check(d):
    summary = inspect(d)
    rejected = []
    for name, path, value in CASES:
        mutant = copy.deepcopy(d)
        node = mutant
        for key in path[:-1]:
            node = node[key]
        node[path[-1]] = value
        try:
            inspect(mutant)
        except AssertionError:
            rejected.append(dict(case=name, result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:
            raise AssertionError(name)
    return dict(schema='d5.i317-preparation-check.v1', status=STATUS, candidate=pin(CANDIDATE),
                checks=summary, input_pins=1390, preserved_published_files=1075,
                rejected_mutations=rejected,
                method='Exact preparation contract/source/unit/review-subject/order/raw-payload checks,not independent semantic or genuine competent review.No historical audit imported or executed.',
                publication_limit='Global scanner exit1/same37 historical findings,no own new configured patterns;not global or exhaustive security PASS.',
                current_effect=d['current_effect'])

def publication_check():
    baseline = rd(P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json')['publication_hygiene']['baseline_location_category_findings']
    result = subprocess.run(['python3','scripts/check-publication.py'], cwd=ROOT, text=True, capture_output=True)
    assert result.returncode == 1 and [s.strip() for s in result.stdout.splitlines() if s.startswith('  ')] == baseline
    checker = runpy.run_path(str(ROOT/'scripts/check-publication.py'))
    for path in FILES:
        raw = (ROOT/path).read_bytes()
        assert checker['check_path'](path) is None and len(raw) <= checker['MAX_TEXT_BYTES'] and b'\0' not in raw
        content = raw.decode()
        assert all(not pattern.search(content) for _,pattern in checker['SECRET_PATTERNS']), path
        assert all(checker['PLACEHOLDERS'].search(m.group(1)) for m in checker['CREDENTIAL_ASSIGNMENT'].finditer(content)), path
    return dict(global_exit=1, unchanged_historical_findings=37, new_file_findings=0, global_PASS=False)

def main():
    d = rd(CANDIDATE)
    verify_pins(d['input_pins'])
    assert preparation_check(d) == rd(CHECK)
    old = rd(OLD_SEAL)
    preserved = {**old['preserved_published1070'], **old['artifacts'], OLD_SEAL:sha(OLD_SEAL)}
    seal = rd(SEAL)
    assert len(preserved) == 1075 and seal['preserved_published1075'] == preserved
    assert seal['base_commit'] == BASE and seal['source_only'] is True
    assert set(seal['artifacts']) == FILES-{SEAL} and seal['current_effect'] == d['current_effect']
    for mapping in [preserved, seal['artifacts']]:
        for path,digest in mapping.items():
            assert sha(path) == digest, path
    def git(*args):
        return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed = set(git('diff',BASE,'--name-only').splitlines()) | set(git('ls-files','--others','--exclude-standard').splitlines())
    assert changed == FILES, changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD') != BASE:
        assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS, checks=inspect(d), rejected_mutations=len(CASES),
                          input_pins=1390, preserved_published_files=1075, publication=publication_check()),sort_keys=True))

if __name__ == '__main__':
    main()
