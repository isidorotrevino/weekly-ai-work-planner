#!/usr/bin/env python3
"""Separate I318 documentary review controls; never execute historical audits or components."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = 'bb1d1d6d2f414b6176afc784bf2553765b86870d'
PLAN = P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
INVENTORY = P+'D5-I315-IPD12-MISSING-BINDINGS-CANDIDATE.json'
LATEST = P+'D5-I316-I315-documentary-review.json'
SUBJECT = P+'D5-I317-IPD01-IPD12-CONSOLIDATED-HANDOFF-CANDIDATE.json'
OLD_SEAL = P+'D5-I317-integrity.json'
PRIOR_FILES = {SUBJECT, OLD_SEAL, P+'D5-I317-preparation-check.json', P+'D5-I317-audit.py',
               'docs/design/D5-I317-IPD01-IPD12-CONSOLIDATED-HANDOFF.md'}
RECON = P+'D5-I318-I317-source-reconstruction.json'
REVIEW = P+'D5-I318-I317-documentary-review.json'
AUDIT = P+'D5-I318-audit.py'
SEAL = P+'D5-I318-integrity.json'
DOC = 'docs/design/D5-I318-I317-IPD-HANDOFF-REENTRY-REVIEW.md'
FILES = {RECON, REVIEW, AUDIT, SEAL, DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_IPD_HANDOFF_REENTRY_REVIEW_NO_GENUINE_RECEIPT_GRANT_DISPATCH_OR_ADMISSION'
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
INHERIT = ['exact_phase_split', 'original_action_limits', 'original_future_decision', 'binding_namespace',
           'own_gap_review_template', 'legitimate_reentry_information_template', 'excluded_future_event_fields',
           'actual_records', 'actual_state', 'conditional_future_steps', 'preserved_plan', 'first_genuine_input',
           'access_controls', 'preserved_request_delivery', 'preserved_request_stop_rules',
           'preserved_critical_boundaries', 'inherited_boundaries']

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path, pointer=''):
    return dict(path=path, sha256=sha(path), json_pointer=pointer)

def inspect(d):
    plan, q, inv = rd(PLAN), rd(REQUEST), rd(INVENTORY)
    assert d['candidate_id'] == 'IPD291-CONSOLIDATED-HANDOFF-CANDIDATE-01'
    assert d['plan_source'] == pin(PLAN) and d['original_request_source'] == pin(REQUEST)
    assert d['inventory_source'] == pin(INVENTORY) and d['latest_review'] == pin(LATEST)
    ids = ['IPD%02d'%i for i in range(1,13)]
    assert len(d['binding_cards']) == 12 and [row['id'] for row in d['binding_cards']] == ids
    for i, card in enumerate(d['binding_cards']):
        row = inv['documentary_gap_inventory'][i]
        assert card['topic'] == plan['resolution_units'][i]['topic']
        assert card['inventory_source'] == pin(INVENTORY, '/documentary_gap_inventory/'+str(i))
        assert card['exact_inventory_row'] == row
        assert row['unit_source'] == pin(PLAN, '/resolution_units/'+str(i))
        assert row['exact_unit'] == plan['resolution_units'][i]
        assert row['requirement_source'] == pin(REQUEST, '/authorization_binding_requirements/'+str(i))
        assert row['exact_requirement'] == q['authorization_binding_requirements'][i]
        assert row['expected_existing_material'] == row['exact_unit']['required_genuine_or_existing_material']
        assert row['own_access_and_source_scope_rule'] == plan['access_controls']
        assert row['affected_material_dependencies'] == row['exact_unit']['material_preparation_dependencies']
        assert row['documentary_missing_reason'] and row['binding_satisfied'] is False
        if i < 11:
            source = row['candidate_source']
            review = pin(P+'D5-I%d-I%d-documentary-review.json'%(294+2*i,293+2*i))
            assert source['path'].startswith(P+'D5-I%d-'%(293+2*i))
        else:
            source, review = pin(INVENTORY), pin(LATEST)
            assert row['candidate_source'] is None and row['documentary_review_source'] is None
        assert card['candidate_source'] == source == pin(source['path'])
        assert card['documentary_review_source'] == review
        assert rd(source['path'])['exact_unit'] == plan['resolution_units'][i]
        assert rd(review['path'])['subject'] == source
        assert card['actual_genuine_receipts'] == [] and card['actual_own_review'] is None
        assert card['actual_reasoned_decision'] is None and card['binding_satisfied'] is False
    order = [['IPD01','IPD05','IPD08','IPD10','IPD11','IPD12'],['IPD02','IPD03','IPD07'],['IPD04'],['IPD06'],['IPD09']]
    assert d['proposed_material_order'] == plan['proposed_material_order'] == order
    assert d['order_semantics'] == plan['order_semantics'] and all(d['order_semantics'].values())
    seen = set()
    for group in order:
        for identity in group:
            assert set(plan['resolution_units'][ids.index(identity)]['material_preparation_dependencies']) <= seen
        seen.update(group)
    assert seen == set(ids)
    preserved = d['preserved_requirements']
    assert set(preserved) == set(INHERIT)
    for key in INHERIT:
        assert preserved[key] == inv[key], key
    assert preserved['first_genuine_input'] == plan['first_genuine_input']
    assert preserved['access_controls'] == plan['access_controls']
    assert preserved['exact_phase_split'] == plan['conditional_outcome_split']
    assert len(preserved['preserved_critical_boundaries']) == 18
    assert len(preserved['actual_records']) == 6 and not any(preserved['actual_records'].values())
    assert len(preserved['conditional_future_steps']) == 5
    assert all(not s['performed'] and s['actual_result'] is None for s in preserved['conditional_future_steps'])
    note = d['handoff_note']; raw = note['text'].encode('utf-8')
    assert note['encoding'] == 'UTF-8' and note['line_endings'] == 'LF' and note['normalization'] == 'NONE'
    assert note['text'].endswith('\n') and '\r' not in note['text']
    assert note['bytes'] == len(raw) and note['sha256'] == hashlib.sha256(raw).hexdigest()
    assert note['local_review_only'] is True and note['not_I289_message_or_attachment'] is True and note['actual_sent'] is False
    clauses = ['Para revisión local', 'Los doce siguen pendientes', 'contexto/referencia preexistentes o función de custodio/gap legítimos',
               'provenance y base propia de lectura/suministro/custodia', 'puede preceder DB01/IPD aprobados',
               'No contacto, consulta externa, fetch, entrega o nueva aceptación de entrada',
               'IPD09 puede decidir bindings/endpoints conjuntamente sin grant propio anterior',
               'IPD11 exige regla/facultad/scope previos, no outcome/recibo futuro aún no debido',
               'Todo faltante realmente requerido conserva no concedido/no enviado, SD01 y no admisión',
               'no modifica ni añade adjuntos al payload I289 y no autoriza dispatch']
    assert all(c in note['text'] for c in clauses)
    assert d['original_payload_sources'] == dict(message=pin(REQUEST,'/exact_proposed_message'),
        attachments=pin(REQUEST,'/exact_proposed_attachments'),note_bytes=2505,whole_files=8,file_bytes=839704,
        total_raw_bytes=842209,original_payload_unchanged=True,new_handoff_automatically_attached=False)
    original_note = q['exact_proposed_message']['exact_requirement']; raw = original_note['text'].encode('utf-8')
    assert len(raw) == original_note['bytes'] == 2505 and hashlib.sha256(raw).hexdigest() == original_note['sha256']
    attachments = q['exact_proposed_attachments']
    assert len(attachments) == 8 and sum(row['bytes'] for row in attachments) == 839704
    for row in attachments:
        assert row['whole_document'] is True and len((ROOT/row['path']).read_bytes()) == row['bytes'] and sha(row['path']) == row['sha256']
    assert d['handoff_delivery'] == dict(actual_sender=None,actual_operator=None,actual_recipients=None,
        actual_channel_or_endpoints=None,actual_custodian=None,actual_own_authority=None,actual_validity=None,
        actual_decision=None,actual_dispatch_or_receipt=None,authorized=False,sent=False,attempts=0)
    assert type(d['handoff_delivery']['attempts']) is int
    assert d['reentry_disposition'] == dict(actual_legitimate_input=None,actual_source_provenance_or_own_access_basis=None,
        actual_material_received=False,actual_verified_or_accepted=False,actual_external_genuine_body_inventory=None,
        actual_competent_sufficiency_or_gap_review=None,actual_reasoned_decision=None,new_entry_gate_created=False)
    assert set(d['scope_controls']) == set(CONTROL_KEYS) and all(d['scope_controls'][k] is True for k in CONTROL_KEYS)
    assert d['current_effect'] == {**rd(LATEST)['current_effect'],'IPD01_IPD12_consolidated_documentary_handoff_prepared':True}
    assert d['producer'] == dict(same_assistant_documentary_preparation_only=True,actor_independent=False,
                                competent_authority_review=False,separate_R08_acceptance=False)
    assert d['publication']['commit_and_push_requested'] is True
    assert d['publication']['publication_not_authority_contact_permission_material_receipt_or_acceptance'] is True
    doc = (ROOT/'docs/design/D5-I317-IPD01-IPD12-CONSOLIDATED-HANDOFF.md').read_text()
    for clause in ['No se añade checklist obligatorio', 'Inventario externo genuino desconocido/null, no cero',
                   'reglas de acceso son descripciones, no fuentes recibidas ni facultad para consultarlas',
                   'sin identificar ya al emisor o reunir toda la prueba final',
                   'no reemplazan los cinco grupos genuinos DB01/full A01',
                   'Acción explícita separada genuinamente autorizada antes de dispatch',
                   'No es PASS global ni escáner exhaustivo de secretos']:
        assert clause in doc, clause
    return dict(binding_cards=12,source_unit_requirement_matches=12,documentary_candidate_review_pairs=12,
                material_groups=5,scope_controls=23,preserved_boundaries=18,unperformed_steps=5,
                empty_actual_lists=6,original_payload_raw_bytes=842209,IPD05_local_bytes_available=True,
                future_outcome_required_predecision=False,own_trace_rule_still_required=True,
                external_genuine_body_count=None,actual_attempts=0,actual_grant=False,actual_dispatch=False,
                genuine_bindings_satisfied=0,new_entry_gates=0,D5_closed=False)

CASES = []
for i in range(12):
    CASES.extend([('card_%02d_source_wrong'%i,('binding_cards',i,'inventory_source','json_pointer'),'/documentary_gap_inventory/99'),
                  ('card_%02d_candidate_wrong'%i,('binding_cards',i,'candidate_source'),{}),
                  ('card_%02d_received'%i,('binding_cards',i,'actual_genuine_receipts'),[{}]),
                  ('card_%02d_satisfied'%i,('binding_cards',i,'binding_satisfied'),True)])
for key in CONTROL_KEYS:
    CASES.append((key,('scope_controls',key),False))
CASES.extend([
    ('missing_card',('binding_cards',),[]),
    ('grant_first_order',('proposed_material_order',),[['IPD09']]),
    ('note_sent',('handoff_note','actual_sent'),True),
    ('note_as_payload',('handoff_note','not_I289_message_or_attachment'),False),
    ('payload_changed',('original_payload_sources','total_raw_bytes'),0),
    ('extra_attachment',('original_payload_sources','new_handoff_automatically_attached'),True),
    ('sender_invented',('handoff_delivery','actual_sender'),'INVENTED'),
    ('authority_invented',('handoff_delivery','actual_own_authority'),{}),
    ('grant',('handoff_delivery','authorized'),True),
    ('dispatch',('handoff_delivery','sent'),True),
    ('attempt_consumed',('handoff_delivery','attempts'),1),
    ('entry_accepted',('reentry_disposition','actual_verified_or_accepted'),True),
    ('external_count_zero',('reentry_disposition','actual_external_genuine_body_inventory'),0),
    ('new_entry_gate',('reentry_disposition','new_entry_gate_created'),True),
    ('genuine_defer_invented',('reentry_disposition','actual_reasoned_decision'),'DEFER'),
    ('IPD05_local_bytes_missing',('binding_cards',4,'exact_inventory_row','local_exact_payload_bytes_available_only'),False),
    ('IPD11_future_event_as_gap',('binding_cards',10,'exact_inventory_row','not_yet_due_actual_outcome_excluded_from_predecision_gap'),False),
    ('trace_rule_waived',('preserved_requirements','excluded_future_event_fields','required_own_trace_rule_and_authority_not_waived'),False),
    ('future_outcome_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
    ('lead_needs_prior_grant',('preserved_requirements','first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
    ('external_inquiry_granted',('preserved_requirements','access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
    ('step_performed',('preserved_requirements','conditional_future_steps',0,'performed'),True),
    ('genuine_receipt',('preserved_requirements','actual_records','genuine_material_receipts'),[{}]),
    ('D5_closed',('current_effect','D5_closed'),True),
    ('quota_changed',('current_effect','quotas_changed'),True),
    ('assistant_as_authority',('producer','competent_authority_review'),True),
])
CRITERIA = [
    'Exact I291 plan,I289 request,I315 inventory and I316 review pinned;no historical mutation.',
    'Twelve ordered original IPD identities/topics/source pointers/requirements/units retained.',
    'Each exact I315 row preserves expected material,own access scope,dependencies,reasons and unknowns.',
    'Twelve candidate/review pairs resolve to matching unit and subject;not authority approvals.',
    'IPD12 links historical I315/I316 without I317 self approval/cycle or approval-before-lead.',
    'All twelve card receipts empty,reviews/decisions null,satisfied false.',
    'Five original acyclic preparation groups retained,not satisfied flags,new phases or prior self grant.',
    'IPD09 joint binding/finite-endpoint decision possible with genuine own complete sufficient sources;no prior IPD09 grant.',
    'First legitimate context/reference/custodian/gap can precede DB01/IPD/request approval,no generic blank approval or nomination.',
    'Five context fields do not replace genuine DB01/full A01 groups or RT02-RT05 and competent R06/R08 decisions.',
    'Independent exact own external inquiry authority required;source/access descriptions not contact/fetch/private access permission.',
    'Unknown external genuine inventory not zero,unavailable response,global absence or proven infeasibility.',
    'Local note byte/hash/encoding/LF consistent,clauses preserve pending/no grant/reentry/trace boundaries.',
    'Handoff note/index not I289 payload revision,extra attachment,new route or sent request.',
    'Original I289 note2505/eight whole files839704,total842209 independently raw-byte/hash checked,repetitions counted.',
    'IPD05 local bytes available,own genuine content/scope review/incorporation missing;no transport/Reader/capacity proof.',
    'IPD11 own trace rule/faculty/scope still required before positive decision;not-yet-due outcome/receipt/ID-time excluded.',
    'Missing actually required binding/source/faculty/currentness/scope/constraint keeps no grant/no send/SD01/no admission.',
    'IPD12 inventory not own genuine sufficiency review,reject/defer body,blank conditional approval or first-input gate.',
    'Seventeen inherited sections exact,including empty forms,six actual lists,state and five unperformed future steps.',
    'Local delivery actors/faculty/validity/decision/event null,authorized/sent false,attempts integer0.',
    'Reentry fields null,received/verified/accepted false,external inventory unknown,no new entry gate.',
    'Twenty-three controls/eighteen critical boundaries and inherited fourteen exclusions unchanged.',
    'Separate explicitly authorized action before dispatch,no auto delivery after collection/review/decision/annotation.',
    'Original one-attempt/denials/uncertainty/change/no free retry and no intrinsic ledger/transport guarantees retained.',
    'Affected A01-A08 invalidation before progress,no transfer/supersession/rebind;private material own custody/content-publication faculty.',
    'Full A01/RT02-RT05/genuine roles intact,no EA nomination/enrollment/scope adoption/intake/acceptance/RQ02 from handoff.',
    'Readers/global costs/caps/guards/outputs/quotas/reserves and negative I122/CP07/E06/PJC115-R2/D5 state unchanged.',
    'CE12 private deferred,final events not new entry/prelaunch conditions,claim not own prerequisite.',
    'Same assistant documentary review not genuine actor independence/authority sufficiency decision/R08 acceptance.',
    'Own separate source/row/phase/note/state checks and memory mutations,no historical audit imported/executed or generator reproduction claimed.',
    '1395 input pins verified against frozen base blobs,1080 published files preserved,publication same37 historical findings/no own new configured patterns.',
]

def mutations(d):
    rejected = []
    for name,path,value in CASES:
        m = copy.deepcopy(d); node = m
        for key in path[:-1]:
            node = node[key]
        node[path[-1]] = value
        try:
            inspect(m)
        except AssertionError:
            rejected.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:
            raise AssertionError(name)
    return rejected

def verify_pins(pins):
    assert len(pins) == 1395
    request = ''.join(BASE+':'+path+'\n' for path in sorted(pins)).encode()
    stream = io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=request))
    for path,digest in sorted(pins.items()):
        header = stream.readline().decode().split()
        assert len(header) == 3 and header[1] == 'blob',path
        body = stream.read(int(header[2]))
        assert stream.read(1) == b'\n' and hashlib.sha256(body).hexdigest() == digest == sha(path),path
    assert not stream.read()

def reconstruct():
    d = rd(SUBJECT); summary = inspect(d)
    pins = {**d['input_pins'],**{path:sha(path) for path in PRIOR_FILES}}
    verify_pins(pins)
    return dict(schema='d5.i318-source-reconstruction.v1',increment='I318',date='2026-11-30',timezone='Europe/Madrid',
                base_commit=BASE,subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
                criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
                current_effect={**d['current_effect'],'IPD01_IPD12_consolidated_documentary_handoff_reviewed':True})

def build_review(rec):
    return dict(schema='d5.i318-documentary-review.v1',increment='I318',date='2026-11-30',timezone='Europe/Madrid',
        base_commit=BASE,status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),
        verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_HANDOFF_AND_REENTRY_NOT_GENUINE_RECEIPT_SUFFICIENCY_DECISION_GRANT_OR_ACCEPTANCE',
        findings=[],criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1395,preserved_published_files=1080),
        additional_I318_rejections=mutations(rd(SUBJECT)),
        clarifications=['Index and local note consolidate12 historical candidate/review pairs,not delivery route,updated I289 payload,source receipt,complete external inventory or genuine own competent review.',
                        'Original five material groups not flags already satisfied.IPD09 may decide exact bindings/endpoints jointly,no earlier self grant.IPD11 own trace rule/faculty/scope predecision,actual future outcome not yet due excluded without waiver.',
                        'Legitimate existing context/reference/custodian/gap with own provenance/read-share basis may precede DB01/IPD/request approval,no new phase or generic approve-blanks question.Expected access/source rules not actual independent exact inquiry/contact faculty.',
                        'IPD05 bytes locally available,not missing payload;own genuine content/scope review/incorporation absent.Unknown external inventory not zero,unavailable response,global absence or verified infeasibility.',
                        'All twelve bindings pending,material actors/authority/reviews/decisions null/empty,attempts0,SD01 active,no grant/dispatch.Genuine required sufficiency/authority decisions still needed,no assistant substitute or automatic action.',
                        'Full DB01/A01/RT02-RT05,genuine roles,change invalidation,private custody/publication,Readers/costs/quotas and final deferred CE12 boundary intact.PASS/publication does not advance genuine admission.'],
        method=dict(separate_row_source_unit_requirement_review_subject_order_note_payload_phase_form_and_state_checks=True,
                    historical_audits_imported_or_executed=False,prior_generator_reproduction_claimed=False),
        provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
        current_effect=rec['current_effect'],
        limitations=['Documentary review only,no genuine evidence,sufficiency review,reasoned authority decision,grant,contact,dispatch,acceptance or admission.',
                     'All12 IPD/A01-A08/30 gates/E01-E05 pending,PJC115-R2 disabled,D5 open;no product/component execution or quota/reserve changes.',
                     'Publication global exit1/same37 historical findings,no own new configured patterns,not global or exhaustive security PASS.'],
        work_unit=dict(over400_lines_declared=True,no_PR_requested=True,established_documentary_main_chain=True,
                       rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I318-audit.py',expected_result=STATUS,
                       runtime_harness='N/A: own documentary stdlib JSON/Git/raw hashes/text/graph/memory mutations and limited publication hygiene only;no component/runtime boundary.'),
        publication=dict(commit_and_push_requested=True,publication_not_genuine_authority_material_receipt_contact_permission_or_acceptance=True))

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
    rec = reconstruct()
    assert rec == rd(RECON) and build_review(rec) == rd(REVIEW)
    old = rd(OLD_SEAL)
    preserved = {**old['preserved_published1075'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal = rd(SEAL)
    assert len(preserved) == 1080 and seal['preserved_published1080'] == preserved
    assert seal['base_commit'] == BASE and seal['source_only'] is True and seal['current_effect'] == rec['current_effect']
    assert set(seal['artifacts']) == FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():
            assert sha(path) == digest,path
    def git(*args):
        return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed = set(git('diff',BASE,'--name-only').splitlines()) | set(git('ls-files','--others','--exclude-standard').splitlines())
    assert changed == FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD') != BASE:
        assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1395,
                          preserved_published_files=1080,publication=publication_check(),findings=[],actual_grant=False,
                          actual_dispatch=False,IPD_bindings_satisfied=0,D5_closed=False),sort_keys=True))

if __name__ == '__main__':
    main()
