#!/usr/bin/env python3
"""I348 separate documentary acquisition-plan review; no historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[2]
P = 'docs/validation/'
BASE = '2c9fe7b6b9caebc3731b7091818763a319de7294'
PLAN = P + 'D5-I319-IPD-GENUINE-EVIDENCE-PLAN-CANDIDATE.json'
PLAN_REVIEW = P + 'D5-I320-I319-documentary-review.json'
ORIGINAL = P + 'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
REQUEST = P + 'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
HANDOFF = P + 'D5-I345-IPD01-IPD12-CONSOLIDATED-EVIDENCE-HANDOFF-CANDIDATE.json'
LATEST = P + 'D5-I346-I345-documentary-review.json'
INVENTORY = P + 'D5-I343-IPD12-MISSING-BINDINGS-EVIDENCE-CANDIDATE.json'
INVENTORY_REVIEW = P + 'D5-I344-I343-documentary-review.json'
SUBJECT = P + 'D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE.json'
OLD_SEAL = P + 'D5-I347-integrity.json'
PRIOR_FILES = {SUBJECT, OLD_SEAL, P + 'D5-I347-audit.py', P + 'D5-I347-preparation-check.json',
               'docs/design/D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN.md'}
RECON = P + 'D5-I348-I347-source-reconstruction.json'
REVIEW = P + 'D5-I348-I347-documentary-review.json'
AUDIT = P + 'D5-I348-audit.py'
SEAL = P + 'D5-I348-integrity.json'
DOC = 'docs/design/D5-I348-I347-GENUINE-EVIDENCE-ACQUISITION-REENTRY-REVIEW.md'
FILES = {RECON, REVIEW, AUDIT, SEAL, DOC}
STATUS = 'PASS_STATIC_SOURCE_ONLY_GENUINE_EVIDENCE_ACQUISITION_PLAN_REENTRY_REVIEW_ALL12_PENDING_NO_CONTACT_GRANT_OR_ADMISSION'
# Review clauses chosen by material/faculty/phase boundaries, not reproduction of I347 build().
TASK_CLAUSES = [
 ('IPD01', ['legitimately supplied existing project/organization context', 'reference/custodian function with own reading/share/custody provenance', 'No issuer lookup/contact or retroactive declaration'],
           ['complete preexisting chain or legitimate pointer/gap', 'exact documentary-contact faculty/competence/scope/validity/currentness/revocation']),
 ('IPD02', ['existing appointment/delegation material', 'eligibility,documentary-only actions', 'IPD01 own faculty', 'do not appoint/enrol or infer operator'],
           ['proposed operator/faculty/eligibility/action mapping and gaps', 'no actual assignment']),
 ('IPD03', ['legitimately supplied existing context/custody sources', 'canonical recipients/aliases', 'no stranger inquiry or endpoint-to-human inference'],
           ['Finite proposed human/contact-legitimacy mapping', 'no EA role nomination or approved list']),
 ('IPD04', ['source-established uniqueness/equivalence', 'channel/custodian/use faculty', 'attachment/transport/counting/access/cost constraints', 'No discovery/probe/provision or quota workaround'],
           ['proposed endpoint/channel/custodian/use/constraints inventory', 'required unknown constraints stay gaps,no capacity guarantee']),
 ('IPD05', ['already available original I289 note/eight whole files', 'genuine own content/scope review', 'No reacquisition,extra latest attachments or payload transformation'],
           ['competent content/scope review body', 'actual reasons/faculty/locators/bytes/digests/provenance', 'local raw hashes not that review']),
 ('IPD06', ['finite proposed per-endpoint exact action mapping from IPD03-05', 'source-established endpoint equality', 'attempt-unit/provider-retry semantics', 'No earlier endpoint approval/grant or actual delivery required to propose'],
           ['scope and source-supported constraints for joint IPD09', 'maximum not grant,total approved ceiling unknown']),
 ('IPD07', ['own source window/scope/currentness/revocation clauses and temporal meaning', 'unknown/expired/revoked/conflicting limits', 'No host date,TTL/deadline,unlimited-window/silence inference,polling or clock probe'],
           ['applicable interval/scope/currentness/revocation limits', 'missing-validity gap,no actual interval approved']),
 ('IPD08', ['original available denied-action scope', 'implicit later-stage faculty,unknown extra action and scope transfer', 'no execution to resolve them'],
           ['exclusion-scope review ready for genuine joint incorporation,or exact gap', 'negative clauses not positive faculty/acceptance']),
 ('IPD09', ['genuine preexisting competent own-contact authority', 'actually required complete IPD01-08/10-12 bodies/rules in same scope', 'own reasoned authorize-exact/reject/defer body', 'no prior self grant/satisfied flags or future outcome'],
           ['Genuine exact own reasoned decision body', 'actors/endpoints/payload/interval/controls and grounds', 'plan produces none,no automatic dispatch']),
 ('IPD10', ['original/proposed before-after provenance', 'affected A01-A08 dependencies/assumptions/unknowns', 'invalidate affected reviews before progress', 'new exact own decision before changed action'],
           ['change/invalidation/new-decision rule review or gap', 'no actual changed material/impact/invalidation decision/approval transfer/rebind invented']),
 ('IPD11', ['own competent review of predecision trace-rule/faculty/scope', 'deferred until separately genuinely authorized performed future delivery,not first-grant input', 'trace requirement not waived'],
           ['predecision trace authority/rule/scope review body or gap', 'postdelivery actual facts not yet due,no annotation/event/receipt/host time fabricated']),
 ('IPD12', ['actual required missing/rejected/incompatible bodies/bindings/faculty', 'expected material,own access/source scope,dependencies/assumptions/changes and reentry information', 'Exclude not-yet-due IPD11 event and known local IPD05 bytes'],
           ['competent sufficiency/gap review and genuinely reasoned decision if made,or pending inventory', 'no self approval/generic unknowns grant/external zero/global absence or new entry gate'])
]
EXTRA_CONTROLS = ['twelve_original_actions_ids_functions_dependencies_review_stop_rules_preserved_not_new_lots',
 'current_handoff_pairs_and_I343_rows_documentary_baseline_not_genuine_evidence_or_acquisition_performed',
 'first_useful_material_existing_context_authority_reference_custodian_or_gap_not_new_permission_chain',
 'expected_outputs_own_actor_review_reasons_bodies_not_assistant_fabrication_or_PASS_acceptance',
 'IPD05_available_bytes_not_reacquired_IPD11_not_yet_due_event_not_predecision_gap',
 'IPD09_joint_sufficiency_endpoint_binding_decision_no_prior_self_grant_or_dispatch',
 'external_route_stop_without_independent_exact_own_authority_no_new_query_contact_access_permission',
 'optional_source_delivery_review_guide_not_first_lead_full_proof_or_issuer_approval_prerequisite']

def rd(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path, pointer=''):
    return dict(path=path, sha256=sha(path), json_pointer=pointer)


def pointers(node):
    if isinstance(node, dict):
        if {'path', 'sha256', 'json_pointer'} <= node.keys():
            assert sha(node['path']) == node['sha256']
            value = rd(node['path'])
            for token in node['json_pointer'].split('/')[1:]:
                token = token.replace('~1', '/').replace('~0', '~')
                value = value[int(token)] if isinstance(value, list) else value[token]
        for value in node.values():
            pointers(value)
    elif isinstance(node, list):
        for value in node:
            pointers(value)


def inspect(d):
    plan, original, handoff, inventory = rd(PLAN), rd(ORIGINAL), rd(HANDOFF), rd(INVENTORY)
    assert d['plan_id'] == 'IPD319-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE-01'
    assert d['original_plan'] == pin(PLAN) and d['original_plan_review'] == pin(PLAN_REVIEW)
    assert rd(PLAN_REVIEW)['subject'] == pin(PLAN)
    assert d['original_units'] == pin(ORIGINAL) and d['original_request'] == pin(REQUEST)
    assert d['handoff'] == pin(HANDOFF) and d['latest_review'] == pin(LATEST)
    assert rd(LATEST)['subject'] == pin(HANDOFF)
    assert d['inventory'] == pin(INVENTORY) and d['inventory_documentary_review'] == pin(INVENTORY_REVIEW)
    assert rd(INVENTORY_REVIEW)['subject'] == pin(INVENTORY)
    tasks=d['acquisition_tasks'];assert len(tasks)==12
    assert [t['id'] for t in tasks]==['IPD%02d'%i for i in range(1,13)]
    for i,(task,(identity,work_clauses,output_clauses)) in enumerate(zip(tasks,TASK_CLAUSES)):
        action=plan['evidence_actions'][i];card=handoff['binding_cards'][i]
        assert task['id']==identity==action['id']==card['id'] and task['topic']==action['topic']
        assert task['action_source']==pin(PLAN,'/evidence_actions/'+str(i))
        assert task['exact_original_action']==action and action['exact_original_unit']==original['resolution_units'][i]
        assert task['handoff_card_source']==pin(HANDOFF,'/binding_cards/'+str(i))
        assert task['inventory_row_source']==card['inventory_source']
        assert card['exact_inventory_row']==inventory['documentary_gap_inventory'][i]
        assert task['candidate_source']==card['candidate_source'] and task['documentary_review_source']==card['documentary_review_source']
        assert rd(task['documentary_review_source']['path'])['subject']==task['candidate_source']
        assert task['responsible_function_only']==action['responsible_function_only']
        assert task['original_material_dependencies']==action['original_material_dependencies']==original['resolution_units'][i]['material_preparation_dependencies']
        assert task['original_material_requirement']==action['material_to_supply_or_rule_to_review']
        assert task['genuine_own_review_question']==action['genuine_own_review_question']
        assert task['original_own_review_rule']==action['original_own_review_rule']
        assert task['original_stop_rule']==action['original_stop_rule']
        assert all(c in task['conditional_genuine_work'] for c in work_clauses),identity
        assert all(c in task['expected_material_or_own_review_output'] for c in output_clauses),identity
        assert task['actual_responsible_human'] is None and task['actual_sources_received']==[]
        assert task['actual_own_review'] is None and task['actual_reasoned_decision'] is None
        assert task['performed'] is False and task['completed'] is False and task['binding_satisfied'] is False
    assert d['first_genuine_input']==plan['first_genuine_input']==original['first_genuine_input']
    assert d['access_controls']==plan['access_controls']==original['access_controls']
    packet=d['first_material_packet']
    assert packet==dict(
        immediate_material_target='Existing project/organization context plus preexisting own documentary-contact authority reference/legitimate custodian/gap under own provenance/read-share-custody basis.',
        responsible_function_only=plan['evidence_actions'][0]['responsible_function_only'],
        complete_source_chain_and_own_review_required_for_positive_decision=True,
        identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead=True,
        expected_reference_not_actual_access_or_contact_permission=True,
        external_route_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty=True,
        no_independent_external_faculty_means_stop_that_route_not_global_absence=True,
        actual_supplier_or_custodian=None,actual_material_or_gap_received=None,
        actual_external_inquiry_authorized=False,actual_material_received=False)
    assert d['proposed_material_order']==plan['proposed_material_order']==original['proposed_material_order']
    assert d['order_semantics']==plan['order_semantics']==original['order_semantics']
    groups=d['proposed_material_order'];flat=[identity for group in groups for identity in group]
    assert len(groups)==5 and len(flat)==len(set(flat))==12 and set(flat)=={t['id'] for t in tasks}
    group_index={identity:i for i,group in enumerate(groups) for identity in group}
    for task in tasks:
        assert all(group_index[dep]<group_index[task['id']] for dep in task['original_material_dependencies'])
    assert tasks[8]['original_material_dependencies']==['IPD%02d'%i for i in list(range(1,9))+[10,11,12]]
    assert d['source_record_guide']==plan['source_record_guide']
    assert d['optional_output_record_guide']==dict(
        actual_original_complete_body_or_reference_with_known_gaps=None,
        actual_source_provider_custodian_provenance_and_own_access_scope=None,
        actual_binding_scope_dependencies_assumptions_changes_and_reasons=None,
        actual_competent_reviewer_faculty_reasons_and_body_locator_bytes_digest_provenance=None,
        actual_genuine_receipt_review_or_decision_created=False,
        optional_not_required_to_supply_first_legitimate_lead=True)
    assert d['conditional_dispositions']==plan['conditional_dispositions']
    assert len(d['conditional_dispositions'])==4
    assert all(row['performed'] is False and row['actual_result'] is None for row in d['conditional_dispositions'])
    # Missing-material disposition remains possible for a genuine actor without positive sufficiency.
    assert d['conditional_dispositions'][1]['kind']=='REQUIRED_SOURCE_OR_FACULTY_MISSING'
    assert 'only genuine own competent actor can reasonedly defer/reject' in d['conditional_dispositions'][1]['rule']
    assert d['preserved_requirements']==plan['preserved_requirements']
    assert len(d['preserved_requirements'])==17 and len(d['preserved_requirements']['preserved_critical_boundaries'])==18
    assert d['original_payload_sources']==plan['original_payload_sources']
    assert d['original_payload_sources']['total_raw_bytes']==842209
    assert d['original_payload_sources']['new_handoff_automatically_attached'] is False
    assert d['preserved_plan_controls']==plan['scope_controls'] and len(d['preserved_plan_controls'])==23
    assert all(v is True for v in d['preserved_plan_controls'].values())
    assert d['actual_state']==plan['actual_state']
    assert d['actual_state']['external_genuine_body_inventory'] is None
    assert type(d['actual_state']['genuine_bindings_satisfied']) is int and d['actual_state']['genuine_bindings_satisfied']==0
    assert type(d['actual_state']['actual_attempts']) is int and d['actual_state']['actual_attempts']==0
    assert d['execution_authorized_by_plan'] is False
    expected_controls=set(plan['scope_controls'])|set(EXTRA_CONTROLS)
    assert set(d['scope_controls'])==expected_controls and all(d['scope_controls'][k] is True for k in expected_controls)
    assert d['current_effect']=={**rd(LATEST)['current_effect'],'IPD_genuine_evidence_acquisition_plan_I347_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,
        competent_authority_review=False,separate_R08_acceptance=False)
    assert d['publication']['publication_not_genuine_acquisition_contact_permission_receipt_review_decision_or_acceptance'] is True
    text=(ROOT/'docs/design/D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN.md').read_text()
    for phrase in ['doce bindings pendientes', 'No se obtiene evidencia genuina',
        'No exige emisor ya identificado, DB01/IPD/solicitud aprobados o prueba final completa',
        'Sin esa base se detiene esa ruta', 'no demuestra ausencia global de fuentes o inviabilidad',
        'no se nombran humanos', 'Sólo actor genuino bajo facultad propia puede establecer suficiencia o razonar rechazo/aplazamiento',
        'IPD11 resultado futuro aún no debido no es un faltante previo IPD12',
        'Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01',
        'Lista de información para reentrada no es permiso para preguntar a terceros',
        'No es PASS global ni escáner exhaustivo de secretos']:
        assert phrase in text,phrase
    pointers(d)
    return dict(acquisition_tasks=12,unchanged_original_units=12,material_groups=5,
        scope_controls=31,preserved_plan_controls=23,optional_guide_actual_fields_empty=True,
        unperformed_conditional_dispositions=4,genuine_bindings_satisfied=0,
        actual_material_received=False,actual_external_inquiry_authorized=False,
        external_genuine_body_inventory=None,actual_attempts=0,actual_grant=False,actual_dispatch=False,D5_closed=False)


CASES=[]
for k in list(rd(PLAN)['scope_controls'])+EXTRA_CONTROLS:
    CASES.append((k,('scope_controls',k),False))
for k in rd(PLAN)['scope_controls']:
    CASES.append((k,('preserved_plan_controls',k),False))
for i in range(12):
    for k,v in [('actual_responsible_human','INVENTED'),('actual_sources_received',[{}]),('actual_own_review',{}),
                ('actual_reasoned_decision',{}),('performed',True),('completed',True),('binding_satisfied',True),
                ('conditional_genuine_work','INVENTED'),('expected_material_or_own_review_output','INVENTED')]:
        CASES.append(('task_%d_%s'%(i,k),('acquisition_tasks',i,k),v))
for k,v in rd(PLAN)['actual_state'].items():
    CASES.append(('state_'+k,('actual_state',k),1 if type(v) is int else not v if type(v) is bool else [{}] if v==[] else 'INVENTED'))
CASES.extend([
 ('first_input_invented',('first_material_packet','actual_material_or_gap_received'),{}),
 ('supplier_invented',('first_material_packet','actual_supplier_or_custodian'),'INVENTED'),
 ('external_inquiry_granted',('first_material_packet','actual_external_inquiry_authorized'),True),
 ('first_material_received',('first_material_packet','actual_material_received'),True),
 ('lead_needs_full_proof',('first_material_packet','identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead'),False),
 ('reference_as_access',('first_material_packet','expected_reference_not_actual_access_or_contact_permission'),False),
 ('external_route_no_own_faculty',('first_material_packet','external_route_requires_independent_exact_own_actor_source_channel_purpose_data_cost_access_faculty'),False),
 ('execution_granted',('execution_authorized_by_plan',),True),
 ('guide_mandatory',('optional_output_record_guide','optional_not_required_to_supply_first_legitimate_lead'),False),
 ('guide_as_review',('optional_output_record_guide','actual_genuine_receipt_review_or_decision_created'),True),
 ('IPD09_self_grant_dependency',('acquisition_tasks',8,'original_material_dependencies'),['IPD09']),
 ('future_event_required',('preserved_requirements','excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False),
 ('wrong_material_order',('proposed_material_order',),[['IPD09']]),
 ('payload_added',('original_payload_sources','new_handoff_automatically_attached'),True),
 ('lead_needs_grant',('first_genuine_input','no_DB01_or_IPD01_or_request_approval_required_to_supply_legitimate_existing_lead'),False),
 ('inquiry_permission',('access_controls','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False),
 ('D5_closed',('current_effect','D5_closed'),True),('quota_changed',('current_effect','quotas_changed'),True),
 ('assistant_as_authority',('producer','competent_authority_review'),True)
])
for i in range(4):
    CASES.append(('disposition_%d_performed'%i,('conditional_dispositions',i,'performed'),True))

for i in range(12):
    CASES.append(('task_%d_wrong_source'%i,('acquisition_tasks',i,'action_source','json_pointer'),'/evidence_actions/12'))
    CASES.append(('task_%d_review_rule_removed'%i,('acquisition_tasks',i,'original_own_review_rule'),'INVENTED'))
CASES.extend([
 ('external_stop_as_absence',('first_material_packet','no_independent_external_faculty_means_stop_that_route_not_global_absence'),False),
 ('positive_chain_requirement_waived',('first_material_packet','complete_source_chain_and_own_review_required_for_positive_decision'),False),
 ('review_body_invented',('optional_output_record_guide','actual_competent_reviewer_faculty_reasons_and_body_locator_bytes_digest_provenance'),{})
])

CRITERIA = ['I319/I320 original plan/review,I291/I289 units/request,I345/I346 handoff/review,I343/I344 '
 'inventory/review fixed and coherent.',
 'Twelve original IPD01-IPD12 '
 'IDs/topics/actions/units/requirements/functions/material-dependencies/questions/review-stop '
 'rules preserved,no new lots.',
 'Each task current candidate/review and handoff-card/inventory-row pointers match documentary '
 'baseline,not genuine evidence or approval.',
 'IPD01 existing legitimate context/preexisting own authority chain or pointer/custodian/gap under '
 'own provenance/read-share-custody basis,no issuer inquiry/retroactive declaration.',
 'IPD02 existing appointment/delegation/eligibility and documentary actions mapped to IPD01 '
 'faculty,no nomination/enrollment/assignment.',
 'IPD03 legitimate finite proposed canonical recipients/aliases/contact-legitimacy '
 'mapping,preserve ambiguity,no stranger inquiry/endpoint-to-human inference or EA role '
 'prerequisite.',
 'IPD04 exact endpoints/source-established equality/channel/custodian/use/required '
 'attachment-transport-counting-access-cost constraints,unknown required constraints gap,no '
 'discovery/provision/quota workaround.',
 'IPD05 original note/eight whole files already available,genuine own content/scope review and '
 'incorporation missing,no bytes reacquisition/new attachments/transformation or hash-as-review.',
 'IPD06 finite proposed mapping/source-established endpoint equality/attempt-unit/provider-retry '
 'semantics,no prior endpoint approval/grant/delivery needed to propose,maximum not grant/known '
 'total ceiling.',
 'IPD07 source-supported window/scope/currentness/revocation/temporal '
 'meaning,unknown-expired-revoked-conflicting limits preserved,no host date/TTL/deadline/unlimited '
 'validity/silence inference/polling/clock probe.',
 'IPD08 own review of original denials/implicit faculty/extra unknown action/scope '
 'transfer,ambiguity own deferral/revision,no execution to resolve or positive faculty from '
 'negative clause.',
 'IPD09 only genuine preexisting competent own-contact actor establishes actual same-scope '
 'sufficiency/faculty/reasons and exact authorize-reject-defer body,no prior self grant/satisfied '
 'flags/outcome or automatic dispatch.',
 'IPD10 original-proposed before-after trace/affected A01-A08/dependencies preserved,invalidate '
 'affected reviews before progress,refix/fresh own review/new exact decision,no fabricated '
 'change/impact/rebind.',
 'IPD11 own trace-rule/faculty/scope/provenance/custody/access/uncertainty review prior,actual '
 'outcome only after authorized performed future delivery,not first-grant input,no trace waiver.',
 'IPD12 reconcile actual required '
 'gaps/material/access/dependencies/assumptions/changes/reentry,exclude known IPD05 '
 'bytes/not-yet-due IPD11 event,no self approval/global absence/zero/newgate.',
 'All expected outputs source-linked material/own competent review/reasons/body or gap,not '
 'assistant receipt/authority/decision from description or PASS.',
 'Twelve human '
 'assignmentsnull/sourcesempty/reviews-decisionsnull/performed-completed-satisfiedfalse,no '
 'acquisition actually performed.',
 'First material packet existing context/authority reference/custodian/gap,not new generic '
 'approve-blanks or nomination request.',
 'Positive decision still requires complete actually required chain/material/own review;legitimate '
 'first lead not prior issuer identification/full final proof/DB01-IPD grant.',
 'Reference expected not actual access/contact permission,external route needs independent exact '
 'own actor/source/channel/purpose/data/cost/access faculty.',
 'Without independent external faculty stop that route,not global authority/source '
 'absence,infeasibility or new entry gate.',
 'First supplier/materialnull,external inquiry/materialreceivedfalse,no '
 'actor/channel/calendar/duration/provider invented.',
 'Original five groups/semantics acyclic,each twelve IDs covered once,all material dependencies '
 'earlier groups,not satisfied flags/prior grants.',
 'IPD09 material dependencies exactly IPD01-08/10-12,not itself/actual delivery/outcome/receipt or '
 'preapproved endpoints.',
 'Missing-material original disposition permits only genuine own actor reasoned reject/defer '
 'without completing positive sufficiency,no assistant rejection fabricated.',
 'I319 source guide exact,own output guide fieldsnull/createdfalse/optional,no intake schema/new '
 'gate/lot/RT/entry acceptance phase.',
 'Four original I319 dispositions exact,unperformed/resultsnull,not new stages or genuine '
 'sufficiency/authority decisions.',
 'First legitimate context/reference/custodian/gap before DB01/IPD/request approval,identified '
 'issuer/full final proof,no required new permission chain.',
 'Five context fields not five DB01 genuine groups/full A01,unidentified conversational note not '
 'canonical faculty proof.',
 'Plan executionauthorizedfalse,no product/component/crypto/probe/config/quota/reserve work or '
 'external access granted.',
 'Actual '
 'coordinator/suppliers/reviewers/authority/channel/calendar/duration/externalinventorynull,sources/reviews/decisions/dispatchesempty,satisfied-attempts '
 'integer0/grant-envíos-IP01-IP02false/SD01active.',
 '31 own controls/23 original plan controls true,same assistant preparation/check/publication not '
 'competent independent authority review or R08.',
 'Original I289 note2505/eightwholefiles839704,total842209 repetitions preserved,plan not new '
 'message/attachment/protocolcodec or payload/capacity change.',
 'Separate explicitly authorized positive action before dispatch,not automatic from '
 'collection/inventory/review/decision/annotation.',
 'Original attempt maximum not grant/list/known total,no hidden free '
 'retry/followup/forward/extra/fetch or service/atomicity guarantee.',
 'Uncertain/partial/failed/expired further action needs new exact own decision,not '
 'retry/reset/nondelivery presumption/extension/expired-authority reuse;ack not '
 'authority/authenticity/intake/contextverification/acceptance.',
 'Affected A01-A08 invalidation before progress when '
 'sources/actors/bodies/payload/recipients/channel/endpoints/custodian/scope/epoch/policy/validity '
 'changes,originals/unknowns/dependencies preserved,no transfer/rebind.',
 'Full DB01/A01/RT02-RT05/criteria/outputs/genuine R06R08 intact,no EA '
 'nomination/enrollment/adoption/intake/acceptance/RQ02 from contact or plan.',
 '17 inherited sections/18 critical boundaries/14 exclusions intact,no backward W02/future '
 'roster/CE10/blanket R01-R02.',
 'Raw hash/claims not '
 'authenticity/identity/faculty/currentness/competence/independence/sufficiency/acceptance or '
 'legitimate source access.',
 'Private future custody/content-publication own faculty,no auto commit/private evidence or new '
 'Reader/backend/ledger.',
 'Readers/global '
 'costs/freshness/identity/crypto/IO/copies/ledger/receipt/dualoutputs/cleanup/caps/guards/quotas/reserves '
 'unchanged,no free work or transport-fit/capacity/CPU900 proof.',
 'I122/CP07/E06/PJC115-R2/D5 negative state and CE12 protected receipt boundary intact,no '
 'E06/Q/root/claim/spawn new entry gate.',
 'Separate documentary task/source/clause/dependency/route/output/state/text checks,not prior '
 'generator reproduction/historical audit execution/genuine acquisition/review.',
 '1545 pins against frozen base blobs,1230 published files preserved,global same37 historical '
 'findings/no own new configured patterns.']

def mutations(d):
    results=[]
    for name,path,value in CASES:
        m=copy.deepcopy(d);node=m
        for key in path[:-1]:node=node[key]
        assert path[-1] in node
        node[path[-1]]=value
        try:inspect(m)
        except AssertionError:results.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return results

def verify_pins(pins):
    assert len(pins)==1545
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for p,digest in sorted(pins.items()):
        h=stream.readline().decode().split();assert len(h)==3 and h[1]=='blob',p
        body=stream.read(int(h[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(p),p
    assert not stream.read()

def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{p:sha(p) for p in PRIOR_FILES}};verify_pins(pins)
    return dict(schema='d5.i348-source-reconstruction.v1',increment='I348',date='2026-12-07',timezone='Europe/Madrid',base_commit=BASE,
      subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,
      criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CRITERIA)],
      current_effect={**d['current_effect'],'IPD_genuine_evidence_acquisition_plan_I347_documentary_reviewed':True})
def build_review(rec):
    return dict(
        schema='d5.i348-documentary-review.v1', increment='I348', date='2026-12-07',
        timezone='Europe/Madrid', base_commit=BASE, status=STATUS,
        subject=pin(SUBJECT), reconstruction=pin(RECON),
        verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_GENUINE_EVIDENCE_ACQUISITION_PLAN_REENTRY_NOT_GENUINE_RECEIPT_REVIEW_GRANT_OR_ACCEPTANCE',
        findings=[], criteria=rec['criteria'],
        counts=dict(review_criteria=len(CRITERIA), additional_rejections=len(CASES),
                    input_pins=1545, preserved_published_files=1230),
        additional_I348_rejections=mutations(rd(SUBJECT)),
        clarifications=[
            'Twelve original tasks/actions/IDs/functions/material dependencies/review-stop rules preserved.Current handoff/inventory pairs documentary only,no genuine acquisition/assignment/review/decision from plan.',
            'First material route legitimate existing context/preexisting own authority reference/custodian/gap with own provenance/read-share basis,may precede issuer identification/full final proof/DB01-IPD grant.No new permission chain or inquiry faculty from reference.',
            'External inquiry/contact/fetch/private access needs independent exact own actor/source/channel/purpose/data/cost/access faculty.Without it stop that route,not global absence.Zero received data not external zero or unavailable response.',
            'Five original material groups acyclic/cover12,not approval sequence.IPD09 genuine joint binding/endpoint decision allowed without prior self grant/satisfied flags/outcome.Positive sufficiency needed for authorize;original missing-source disposition permits genuine own reasoned reject/defer without fabricating positive evidence.',
            'IPD05 bytes already available,own content/scope review missing,no reacquisition/fit proof.IPD11 only predecision rule/faculty/scope required,actual future outcome not first-grant input/IPD12 gap,no trace waiver.IPD12 no self approval or unknowns grant.',
            'Optional guides empty,four dispositions unperformed,all twelve actual humans/material/reviews/decisionsnull-or-empty/performedfalse.No automatic dispatch from plan/material/review/decision/annotation.',
            'Original attempt/denial/change/separate dispatch and full DB01/A01/R06/R08/exclusions/invalidation/private publication/Readers/CE12 boundaries intact.Same assistant documentary review not actor independence,genuine sufficiency/authority or acceptance.All12 IPD and D5 pending.'
        ],
        method=dict(separate_task_source_clause_dependency_route_output_state_and_text_checks=True,
                    historical_audits_imported_or_executed=False, prior_generator_reproduction_claimed=False),
        provenance=dict(same_assistant_chat_as_preparation=True, actor_independent=False,
                        competent_authority_review=False, separate_R08_acceptance=False),
        current_effect=rec['current_effect'],
        limitations=[
            'Documentary review only,no genuine acquisition/own competent review/authority decision/acceptance,grant/contact/dispatch/attempt/event created.',
            'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.',
            'Global publication exit1/same37 historical findings,no own new configured patterns,not global/exhaustive security PASS.'
        ],
        work_unit=dict(over400_lines_declared=True, no_PR_requested=True,
                       established_documentary_main_chain=True, rollback_files=sorted(FILES),
                       verification_command='python3 docs/validation/D5-I348-audit.py',
                       expected_result=STATUS,
                       runtime_harness='N/A: documentary stdlib JSON/Git/hash/text/graph/memory mutations and limited publication hygiene only;no product/component boundary.'),
        publication=dict(commit_and_push_requested=True,
            publication_not_genuine_acquisition_contact_permission_receipt_review_decision_or_acceptance=True))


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
    rec=reconstruct();assert rec==rd(RECON) and build_review(rec)==rd(REVIEW)
    old=rd(OLD_SEAL);preserved={**old['preserved_published1225'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)}
    seal=rd(SEAL);assert len(preserved)==1230 and seal['preserved_published1230']==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    assert set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for p,digest in mapping.items():assert sha(p)==digest,p
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1545,preserved_published_files=1230,
      publication=publication_check(),findings=[],genuine_bindings_satisfied=0,actual_material_received=False,external_genuine_body_inventory=None,actual_external_inquiry_authorized=False,execution_authorized_by_plan=False,actual_attempts=0,actual_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
