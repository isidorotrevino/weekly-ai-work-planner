#!/usr/bin/env python3
"""Independent documentary checks of I315; no historical audit or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='24c9d77a1baac2a730cba3400d9c0ad42f010b86'
SUBJECT=P+'D5-I315-IPD12-MISSING-BINDINGS-CANDIDATE.json'
OLD_SEAL=P+'D5-I315-integrity.json'
PRIOR_FILES={SUBJECT,OLD_SEAL,P+'D5-I315-preparation-check.json',P+'D5-I315-audit.py','docs/design/D5-I315-IPD12-MISSING-BINDINGS.md'}
REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PLAN=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
LATEST=P+'D5-I314-I313-documentary-review.json'
RECON=P+'D5-I316-I315-source-reconstruction.json'
REVIEW=P+'D5-I316-I315-documentary-review.json'
AUDIT=P+'D5-I316-audit.py'
SEAL=P+'D5-I316-integrity.json'
DOC='docs/design/D5-I316-I315-IPD12-GAP-INVENTORY-REENTRY-REVIEW.md'
FILES={RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD12_GAP_INVENTORY_REENTRY_REVIEW_NO_GENUINE_RECEIPT_DECISION_OR_ADMISSION'
def rd(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def pin(path,pointer=''):return dict(path=path,sha256=sha(path),json_pointer=pointer)
def pointers(node):
    if isinstance(node,dict):
        if {'path','sha256','json_pointer'}<=node.keys():
            assert sha(node['path'])==node['sha256']
            value=rd(node['path'])
            for token in node['json_pointer'].split('/')[1:]:
                token=token.replace('~1','/').replace('~0','~')
                value=value[int(token)] if isinstance(value,list) else value[token]
        for value in node.values():pointers(value)
    elif isinstance(node,list):
        for value in node:pointers(value)






CONTROL_KEYS=['exact_twelve_original_IPD_requirements_and_I291_IPD12_unit_preserved', 'zero_material_preparation_dependencies_no_prior_IPD09_IPD12_or_DB01_grant_for_legitimate_lead', 'finite_twelve_row_documentary_inventory_not_external_genuine_evidence_count_or_new_protocol', 'known_local_IPD05_bytes_available_not_missing_payload_or_genuine_review_approval_capacity', 'IPD11_only_required_predecision_trace_rule_authority_scope_missing_not_not_yet_due_outcome', 'no_future_outcome_receipt_ID_time_as_first_grant_dependency_or_entry_prelaunch_condition', 'IPD09_joint_own_decision_can_bind_endpoints_material_no_prior_self_grant_or_presatisfied_flags', 'any_actually_required_unknown_binding_body_faculty_currentness_scope_constraint_no_grant_no_send_SD01', 'no_generic_or_conditional_approval_of_unknown_people_channel_scope_calendar', 'no_fabricated_actor_source_custodian_endpoint_calendar_reason_genuine_review_receipt_or_decision', 'unknown_not_zero_unavailable_response_global_absence_or_verified_infeasibility', 'expected_material_and_own_access_scope_rules_not_actual_access_contact_permission', 'external_route_requires_independent_exact_own_authority_not_missing_grant_no_lookup_contact_fetch_private_access', 'pending_gap_inventory_not_actual_genuine_reject_defer_decision_or_material_receipt', 'own_review_of_required_sources_complete_or_positive_decision_deferred_rejected_no_assistant_substitute', 'changes_preserve_originals_dependencies_assumptions_affected_A01_A08_invalidation_no_transfer_rebind', 'no_new_gate_lot_RT_protocol_or_entry_acceptance_phase_or_approval_to_report_legitimate_gap', 'no_automatic_dispatch_after_inventory_review_decision_or_annotation_separate_authorized_action_needed', 'private_future_material_own_custody_content_publication_faculty_no_auto_commit_Reader_input', 'no_product_components_crypto_probes_provision_configuration_or_quota_reserve_changes', 'own_documentary_check_not_genuine_source_review_actor_independence_or_R08_acceptance', 'no_Reader_global_cost_capacity_CPU_service900_proof_or_free_inputs_work']
REASON_CLAUSES=[['Canonical issuer and complete preexisting own exact contact faculty/chain,currentness and genuine competent review not supplied','unidentified not proven nonexistent authority'],['Accountable eligible operator and own appointment/faculty mapping not supplied','candidate form/review not genuine assignment or IPD01 approval'],['Canonical recipients/aliases/legitimate context-or-record-custody contact source not supplied','no EA01/R06/R08 appointment prerequisite for legitimate lead'],['Actual finite exact unique endpoint/channel/custodian/use faculty and required constraints not supplied','no discovery/contact/fetch'],['Exact note/eight whole-file raw bytes locally fixed and reconciled in I301/I302','not missing local payload bytes','Genuine own content/scope review and joint incorporation still missing','no transport/Reader/capacity proof'],['Closed action rule exists','genuine source-supported finite endpoint mapping,own competent scope review and joint approval missing','one attempt rule not grant'],['Genuine own window/scope/currentness/revocation and limits/review not supplied','host date or silence not validity/nonrevocation proof'],['Negative scope exists','genuine own review/incorporation of denials missing','negative clause not acceptance or later-stage faculty'],['Genuine preexisting competent actor/material sufficiency/reasoned exact decision body not supplied','not a requirement for earlier IPD09 grant or presatisfied flags before joint first decision'],['Change/invalidation/fresh-decision rule exists','own competent scope review/incorporation missing','no actual change/impact/rebind or prior approval invented'],['Predecision own trace/uncertainty rule/faculty/scope review not supplied','actual future delivery outcome/receipt/time not yet due and excluded from predecision missing evidence','trace requirement not waived'],['Original missing-binding rule exists','genuine own complete predecision sufficiency/gap review/incorporation not supplied','this inventory not IPD12 satisfaction or earlier approval prerequisite for legitimate lead/joint decision']]
STEP_CLAUSES=[['all twelve original requirements and source-linked documentary bases','known local payload availability and missing genuine authority/review/decision distinctions','Inventory known rows not external genuine body count or global absence','no prior grant needed to prepare/report legitimate lead'],['existing context/reference/custodian/gap is legitimately supplied under own access/provenance basis','original sources/unknowns/reasons per binding','expected material and affected dependencies/assumptions/changes','no fabricated person/channel/calendar/body or lookup/contact/fetch/private access'],['Genuine own competent review checks all actually required predecision bodies/bindings/faculty/currentness/scope/channel constraints and reasons','IPD09 may approve exact bindings/endpoints jointly,no earlier self grant','IPD11 trace rule/authority still required','not-yet-due actual outcome excluded from missing inputs'],['If actual required material remains missing,keep not granted/not sent,SD01/no admission','only genuine own actor can reasonedly defer/reject','inventory/assistant PASS not that decision or generic approval of blanks','Reentry information list not new acceptance phase or permission to ask strangers'],['Preserve changes/assumptions/dependencies and originals','invalidating affected A01-A08 before progress','fresh own review/new exact decision','no proof/approval/acceptance transfer or rebind','No automatic dispatch/retry/followup/forward/fetch/response publication','separate authorized action before delivery','actual outcome only after separately authorized performed future delivery']]
def inspect(d):
    q,r=rd(REQUEST),rd(PLAN)
    assert d['candidate_id']=='IPD12-MISSING-BINDINGS-CANDIDATE-01'
    assert d['unit_source']==pin(PLAN,'/resolution_units/11') and d['exact_unit']==r['resolution_units'][11]
    assert d['exact_unit']['material_preparation_dependencies']==[] and d['material_preparation_dependencies']==[]
    assert d['requirement_source']==pin(REQUEST,'/authorization_binding_requirements/11') and d['exact_requirement']==q['authorization_binding_requirements'][11]
    assert d['latest_review']==pin(LATEST) and len(d['documentary_gap_inventory'])==12
    for i,(row,clauses) in enumerate(zip(d['documentary_gap_inventory'],REASON_CLAUSES)):
        unit=r['resolution_units'][i]
        assert row['id']==unit['id']=='IPD%02d'%(i+1) and row['topic']==unit['topic']
        assert row['unit_source']==pin(PLAN,'/resolution_units/'+str(i)) and row['exact_unit']==unit
        assert row['requirement_source']==pin(REQUEST,'/authorization_binding_requirements/'+str(i)) and row['exact_requirement']==q['authorization_binding_requirements'][i]
        if i<11:
            candidate=row['candidate_source'];review=row['documentary_review_source'];assert candidate['json_pointer']==review['json_pointer']==''
            assert candidate['path'].startswith(P+'D5-I%d-'%(293+2*i)) and candidate==pin(candidate['path'])
            assert rd(candidate['path'])['exact_unit']==unit and rd(candidate['path'])['candidate_id'].startswith(row['id']+'-')
            assert review==pin(P+'D5-I%d-I%d-documentary-review.json'%(294+2*i,293+2*i)) and rd(review['path'])['subject']==candidate
            assert row['documentary_basis']=='PRIOR_CANDIDATE_AND_DOCUMENTARY_REVIEW_NOT_GENUINE_APPROVAL'
        else:
            assert row['candidate_source'] is None and row['documentary_review_source'] is None and row['documentary_basis']=='ORIGINAL_IPD12_RULE_NOT_SELF_APPROVAL_PREREQUISITE'
        assert all(clause in row['documentary_missing_reason'] for clause in clauses),row['id']
        assert row['expected_existing_material']==unit['required_genuine_or_existing_material'] and row['own_access_and_source_scope_rule']==r['access_controls']
        assert row['affected_material_dependencies']==unit['material_preparation_dependencies']
        assert all(clause in row['assumptions_changes_and_affected_reviews_rule'] for clause in ['Preserve unknowns/dependencies/changes/original claims','affected A01-A08 review invalidation before progress','no automatic proof/approval/acceptance transfer or rebind'])
        assert row['local_exact_payload_bytes_available_only'] is (i==4) and row['not_yet_due_actual_outcome_excluded_from_predecision_gap'] is (i==10)
        assert row['actual_genuine_material_received'] is None and row['actual_own_sufficiency_or_gap_review'] is None and row['actual_genuine_reasoned_decision'] is None and row['binding_satisfied'] is False
    note=q['exact_proposed_message']['exact_requirement'];raw=note['text'].encode('utf-8')
    assert len(raw)==note['bytes']==2505 and hashlib.sha256(raw).hexdigest()==note['sha256']
    files=q['exact_proposed_attachments'];assert len(files)==8 and sum(row['bytes'] for row in files)==839704
    for row in files:assert len((ROOT/row['path']).read_bytes())==row['bytes'] and sha(row['path'])==row['sha256'] and row['whole_document'] is True
    assert d['exact_phase_split']==r['conditional_outcome_split'] and d['original_action_limits']==q['proposed_action_limits'] and d['original_future_decision']==q['future_decision'] and d['binding_namespace']==q['binding_namespace']
    assert d['own_gap_review_template']==dict(actual_source_provider_custodian_or_competent_decision_actor_identity_eligibility_and_own_faculty=None,complete_sources_reviewed=[],actual_required_predecision_binding_sufficiency_gaps_reasons_dependencies_assumptions_changes_and_reentry_scope=None,actual_reasoned_review_decision_body_locator_bytes_digest_provenance=None,actual_genuine_review_or_decision_created=False)
    assert d['legitimate_reentry_information_template']==dict(actual_legitimately_supplied_context_reference_custodian_or_exact_gap=None,actual_existing_source_body_pointer_and_provenance=None,actual_own_reading_supply_custody_basis=None,actual_scope_currentness_or_known_missing_details=None,actual_affected_dependency_assumption_or_change=None,actual_material_received=False,actual_verified_or_accepted=False)
    assert d['excluded_future_event_fields']==dict(actual_future_delivery_outcome=None,actual_future_receipt=None,actual_future_delivery_ID_or_time=None,actual_future_context_return=None,not_yet_due_event_missing_is_not_predecision_gap=True,required_own_trace_rule_and_authority_not_waived=True)
    assert d['actual_records']==dict(genuine_material_receipts=[],competent_sufficiency_or_gap_reviews=[],reasoned_authority_decisions=[],legitimate_context_or_gap_returns=[],actual_changes_or_reentry_dispositions=[],dispatches_outcomes_or_receipts=[])
    assert d['actual_state']==dict(original_missing_rule_and_documentary_bases_locally_available=True,actual_source_provider_custodian_or_actor_faculty=None,actual_complete_genuine_material_inventory=None,actual_own_sufficiency_or_gap_review=None,actual_genuine_reject_defer_or_positive_decision=None,actual_external_genuine_body_count=None,actual_IPD12_satisfied=False,actual_I291_unit_performed_or_completed=False,actual_IPD09_grant=False,actual_material_received=False,actual_attempt_count=0,request_sent=False,handoff_sent=False,SD01_active=True)
    assert type(d['actual_state']['actual_attempt_count']) is int and len(d['conditional_future_steps'])==5
    for i,(row,clauses) in enumerate(zip(d['conditional_future_steps'],STEP_CLAUSES),1):
        assert row['id']=='P%02d'%i and row['performed'] is False and row['actual_result'] is None and all(clause in row['conditional_action'] for clause in clauses),row['id']
    assert set(d['scope_controls'])==set(CONTROL_KEYS) and all(d['scope_controls'][key] is True for key in CONTROL_KEYS)
    assert set(d['preserved_plan'])=={'completion_boundary','conditional_outcome_split','order_semantics','preserved_request'}
    for key,value in d['preserved_plan'].items():assert value==r[key],key
    for key in ['first_genuine_input','access_controls','preserved_request_delivery','preserved_request_stop_rules','preserved_critical_boundaries','inherited_boundaries']:assert d[key]==r[key],key
    assert len(d['preserved_critical_boundaries'])==18 and d['current_effect']=={**rd(LATEST)['current_effect'],'IPD12_missing_bindings_inventory_candidate_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_genuine_material_receipt_sufficiency_review_decision_grant_or_acceptance'] is True
    doc=(ROOT/'docs/design/D5-I315-IPD12-MISSING-BINDINGS.md').read_text()
    for phrase in ['Son doce bindings locales conocidos, no doce cuerpos genuinos externos','Material esperado y reglas de acceso son descripciones','no fuentes recibidas o permisos de consulta','no sustituyen los grupos genuinos DB01/full A01','No recibido tampoco es una declaración UNKNOWN/NOT_AVAILABLE','sin afirmar realizado/completado el trabajo material genuino I291']:
        assert phrase in doc,phrase
    pointers(d)
    return dict(material_dependencies=0,documentary_gap_rows=12,prior_documentary_candidate_review_pairs=11,scope_controls=22,unperformed_future_steps=5,empty_actual_lists=6,local_payload_bytes_available=True,note_bytes=2505,whole_files=8,file_bytes=839704,external_genuine_body_count=None,actual_material_receipt=None,actual_own_review=None,actual_decision=None,future_outcome_required_predecision=False,own_trace_rule_still_required=True,IPD12_satisfied=False,IPD09_grant=False,actual_attempts=0,request_sent=False,IP01_completed=False,D5_closed=False)
CASES=[]
def case(name,path,value):CASES.append((name,path,value))
case('wrong_unit',('unit_source','json_pointer'),'/resolution_units/10')
case('requirement_satisfied',('exact_requirement','satisfied'),True)
case('prior_grant_dependency',('material_preparation_dependencies',),['IPD09'])
case('inventory_removed',('documentary_gap_inventory',),[])
for i in range(12):
    case('binding_%d_reason_removed'%i,('documentary_gap_inventory',i,'documentary_missing_reason'),'INVENTED')
    case('binding_%d_satisfied'%i,('documentary_gap_inventory',i,'binding_satisfied'),True)
    case('binding_%d_material_received'%i,('documentary_gap_inventory',i,'actual_genuine_material_received'),{})
case('expected_material_changed',('documentary_gap_inventory',0,'expected_existing_material'),'INVENTED')
case('payload_marked_missing',('documentary_gap_inventory',4,'local_exact_payload_bytes_available_only'),False)
case('future_outcome_as_gap',('documentary_gap_inventory',10,'not_yet_due_actual_outcome_excluded_from_predecision_gap'),False)
case('IPD12_self_approval',('documentary_gap_inventory',11,'candidate_source'),{})
case('access_scope_invented',('documentary_gap_inventory',0,'own_access_and_source_scope_rule','no_contact_fetch_discovery_service_or_private_source_read_authorized_by_plan'),False)
case('original_dependencies_changed',('documentary_gap_inventory',8,'affected_material_dependencies'),['IPD09'])
case('review_actor_invented',('own_gap_review_template','actual_source_provider_custodian_or_competent_decision_actor_identity_eligibility_and_own_faculty'),'INVENTED')
case('genuine_review_created',('own_gap_review_template','actual_genuine_review_or_decision_created'),True)
case('reentry_material_received',('legitimate_reentry_information_template','actual_material_received'),True)
case('reentry_accepted',('legitimate_reentry_information_template','actual_verified_or_accepted'),True)
case('future_receipt_invented',('excluded_future_event_fields','actual_future_receipt'),{})
case('future_event_required',('excluded_future_event_fields','not_yet_due_event_missing_is_not_predecision_gap'),False)
case('trace_waived',('excluded_future_event_fields','required_own_trace_rule_and_authority_not_waived'),False)
case('actual_material_record',('actual_records','genuine_material_receipts'),[{}])
for key in ['actual_IPD12_satisfied','actual_I291_unit_performed_or_completed','actual_IPD09_grant','actual_material_received','request_sent','handoff_sent']:case(key,('actual_state',key),True)
case('external_body_count_zero',('actual_state','actual_external_genuine_body_count'),0)
case('genuine_defer_invented',('actual_state','actual_genuine_reject_defer_or_positive_decision'),'DEFER')
case('attempt_made',('actual_state','actual_attempt_count'),1)
for key in CONTROL_KEYS:case(key,('scope_controls',key),False)
for i in range(5):case('future_step_%d_rule_removed'%i,('conditional_future_steps',i,'conditional_action'),'INVENTED')
case('future_step_performed',('conditional_future_steps',2,'performed'),True)
case('phase_event_first_grant_condition',('exact_phase_split','actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite'),False)
case('retry_allowed',('original_action_limits','automatic_retry'),True)
case('IP01_completed',('preserved_plan','preserved_request','preserved_handoff','preserved_packet','transition','IP01_completed'),True)
case('D5_closed',('current_effect','D5_closed'),True)
case('assistant_as_authority',('producer','competent_authority_review'),True)
def reject(d):
    results=[]
    for name,path,value in CASES:
        m=copy.deepcopy(d);node=m
        for key in path[:-1]:node=node[key]
        node[path[-1]]=value
        try:inspect(m)
        except AssertionError:results.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return results
CRITERIA=['Exact I291 IPD12 unit/I289 missing-binding requirement retained verbatim,not satisfied;latest I314 review pinned.', 'Zero material-preparation dependencies,no prior IPD09/IPD12/DB01 grant or actual delivery required to prepare inventory/report legitimate lead.', 'Finite inventory exactly12 ordered original IPD rows,not external genuine-body count,new gate/lot/RT/protocol or acceptance phase.', 'Each exact I291 unit/I289 requirement/source pointer,expected original material,own access controls and original affected dependencies preserved.', 'Eleven prior candidate/review pairs resolve with matching unit and subject;documentary candidates/reviews not genuine source review/approval.', 'IPD12 row uses original rule,no self hash/approval prerequisite or current candidate treated as previously approved.', 'Each row has reason and original expected existing material/own access scope/dependencies/assumptions/changes and affected-review rule,no acquired source/contact faculty from description.', 'IPD01 canonical issuer/complete preexisting exact faculty/currentness/own review missing,unidentified not nonexistent/global absence.', 'IPD02 accountable eligible operator/appointment/faculty missing,form not genuine assignment or IPD01 approval.', 'IPD03 canonical recipients/aliases/contact legitimacy missing,no EA01/R06/R08 appointment prerequisite for legitimate lead.', 'IPD04 finite exact endpoints/channel/custodian/use faculty/required constraints missing,no discovery/contact/fetch to fill them.', 'IPD05 local exact note/eight files available/reconciled,not missing bytes;own genuine content/scope review/incorporation still missing,no transport/Reader/capacity proof.', 'IPD06 closed rule exists but genuine finite mapping/own review/joint approval missing,one-attempt rule not grant.', 'IPD07 genuine window/scope/currentness/revocation/limits/review missing,no host-date/silence validity proof.', 'IPD08 negative rule exists but genuine own review/incorporation missing,not acceptance/later-stage faculty.', 'IPD09 genuine preexisting competent actor/material sufficiency/reasoned body missing,not earlier self grant/presatisfied flag prerequisite for joint first decision.', 'IPD10 change rule exists but own review/incorporation missing,no actual change/impact/rebind/prior approval invented.', 'IPD11 predecision trace-rule/faculty/scope review missing,not-yet-due future outcome/receipt/time excluded and own trace not waived.', 'IPD12 inventory not self-satisfaction or approval-before-lead/joint-decision condition;own genuine sufficiency/gap review/incorporation missing.', 'All12 actual genuine material/review/decision null,binding satisfied false,no received authority or reasoned reject/defer decision fabricated.', 'Exact I291 phase split and4 excluded future fields retained,null;no future event first-grant/dependency/entry condition or required trace waiver.', 'Own gap-review form actor/eligibility/faculty/sufficiency/gaps/reasons/body/provenance null,sources empty,decision created false.', 'Reentry form context/reference/custodian/gap/source/provenance/own read-share-custody basis/scope/currentness/dependency-change null,material received/verified/accepted false.', 'First genuine input/reentry preserved,legitimate existing lead or explicit gap may precede DB01/IPD/request approval;no repeat generic approval of blanks or nomination.', 'Expected material/access rules not external acquisition authority;separate inquiry needs independent exact actor/source/channel/purpose/data/cost/access faculty,not missing grant.', 'Unknown not zero,unavailable response,global absence or verified infeasibility,no invented person/channel/calendar/source/reason/receipt.', 'Any actually required missing binding/body/faculty/currentness/scope/constraint keeps no grant/no send/SD01;genuine own competent review/decision still needed,no generic conditional approval.', 'IPD09 may express binding/endpoints approvals jointly,no prior self grant or presatisfied flags;documentary pending inventory not genuine reject/defer body.', 'Six actual receipt/review/decision/context-gap-return/change-reentry/dispatch-outcome lists empty,no evidence accepted or material-receipt instance.', 'Actual actor/faculty/complete genuine inventory/review/decision/external body count null,known local bases true not sufficiency;IPD12/I291/IPD09 grant/received/envíos false,attempts0/SD01 true.', 'Five future steps unperformed preserve original material distinctions,legitimate supply,own sufficiency review,no grant from missing sources and changed affected invalidation.', 'All22 controls/18 boundaries/14 exclusions/current preparers retained,no backward W02/future roster/CE10/blanket R01-R02 or new entry condition.', 'No automatic dispatch after inventory/review/decision/annotation,separate explicit action before dispatch;original attempt/denial/change/trace rules and no free retry retained.', 'Original request/namespace/full A01/RT02-RT05/criteria/genuine roles intact,no EA nomination/enrollment/adoption/intake/verification/acceptance/RQ02 from inventory.', 'Future private material own custody/content-publication faculty,no auto-commit/new Reader input/ledger;Readers/costs/caps/guards/outputs/quotas/reserves/negative I122-CP07-E06-D5/deferred CE12 intact.', 'Own separate row/source/field/clause/state/raw-payload checks not historical audit execution,prior generator reproduction or genuine independent sufficiency/authority review/R08 acceptance.', '1385 input pins verified against frozen base blobs,1070 published files preserved,publication same37 historical findings/no own new configured patterns.']
def verify_blobs(pins):
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+path+'\n' for path in sorted(pins)).encode()))
    for path,digest in sorted(pins.items()):
        header=stream.readline().decode().split();assert len(header)==3 and header[1]=='blob',path
        body=stream.read(int(header[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(path),path
    assert not stream.read()






def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{path:sha(path) for path in PRIOR_FILES}}
    assert len(pins)==1385;verify_blobs(pins)
    return dict(schema='d5.i316-source-reconstruction.v1',increment='I316',date='2026-11-30',timezone='Europe/Madrid',base_commit=BASE,subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],current_effect={**d['current_effect'],'IPD12_missing_bindings_inventory_candidate_documentary_reviewed':True})
def build_review(rec):
    return dict(schema='d5.i316-documentary-review.v1',increment='I316',date='2026-11-30',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_MISSING_BINDING_INVENTORY_AND_REENTRY_NOT_GENUINE_RECEIPT_REVIEW_OR_DECISION',findings=[],criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1385,preserved_published_files=1070,additional_rejections=len(CASES)),additional_I316_rejections=reject(rd(SUBJECT)),method=dict(separate_source_row_basis_reason_access_dependency_payload_phase_form_state_and_step_checks=True,historical_audits_imported_or_executed=False,prior_template_reproduction_not_claimed=True),clarifications=['I315 prepares a finite12-row documentary gap inventory,not external genuine evidence inventory or source receipt.All exact I289 requirements/I291 units,expected existing material/access rules/dependencies/assumptions/change boundaries preserved;all bindings remain pending.', 'IPD05 local note/eight-file bytes are available and reconciled,not missing payload;genuine own content/scope review and joint incorporation still missing.Raw availability not authenticity/authority/transport/Reader/capacity sufficiency.IPD11 missing predecision trace-rule/faculty review excludes outcome not yet due,without waiving rule.', 'IPD09 can express exact binding/finite endpoint approvals jointly,no earlier self grant/presatisfied flags.IPD12 row refers original rule,not self approval prerequisite;inventory/gaps/no-admission state not genuine reasoned reject/defer decision or grant.', 'Legitimate existing context/reference/custodian/gap may be supplied before DB01/IPD/request approval.No new approval merely to report lead/gap,nomination or acceptance phase.The original first-input/reentry groups/full A01 requirements are not replaced by empty descriptive fields.', 'Expected source and own access descriptions do not confer inquiry/contact/fetch/private access authority.Separate route requires independent exact own actor/source/channel/purpose/data/cost/access scope,not missing grant.Unknown not external zero,unavailable response,global absence or proven infeasibility.', 'Two empty forms,four null future-event fields,six empty actual lists and five unperformed steps preserve no genuine receipt/review/decision/verified context/source count.Same assistant/PASS not own competent independent review or R08 acceptance.', 'Any actually required missing binding/body/faculty/currentness/scope/channel constraint maintains not granted/not sent/SD01/no admission,no conditional generic blank approval.Only genuine own review/decision may establish sufficiency or reasoned defer/reject,no invented humans/channels/calendars/reasons.', 'I316 separately checks all exact row/source mappings,documentary candidate/review subjects,reason clauses,expected material/access/dependencies,payload bytes,phase split/forms/state and future steps.No historical audit imported/executed,no generator reproduction or genuine sufficiency review claimed;original reentry/full A01/separate dispatch/negative D5 state intact.'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),current_effect=rec['current_effect'],limitations=['No genuine complete source inventory/material receipt/own sufficiency review/authority decision obtained,IPD12/all12 IPD pending,SD01 active,no grant/dispatch.', 'Same-assistant documentary review/mutations not genuine independent competent review,acceptance or admission;A01-A08/30 gates/E01-E05 pending,PJC115-R2 disabled,D5 open.', 'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.Publication global exit1/same37 historical findings,zero new configured patterns,not exhaustive/global security PASS.'],work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I316-audit.py',expected_result=STATUS,over400_lines_declared=True,reason='One IPD12 missing-binding inventory/reentry review with exact row/source/basis/reason/access/dependency/phase/state controls,criteria,pins,preservation and mutations;no PR requested.',runtime_harness='N/A: own documentary JSON/Git/raw hashes/pointers/text/mutations and limited stdlib publication hygiene;no product/component,sufficiency engine or delivery boundary.'),publication=dict(commit_and_push_requested=True,publication_not_genuine_receipt_sufficiency_review_authority_decision_grant_or_acceptance=True))
def publication_check():
    baseline=rd(P+'D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json')['publication_hygiene']['baseline_location_category_findings']
    result=subprocess.run(['python3','scripts/check-publication.py'],cwd=ROOT,text=True,capture_output=True)
    assert result.returncode==1 and [s.strip() for s in result.stdout.splitlines() if s.startswith('  ')]==baseline
    checker=runpy.run_path(str(ROOT/'scripts/check-publication.py'))
    for path in FILES:
        raw=(ROOT/path).read_bytes();assert checker['check_path'](path) is None and len(raw)<=checker['MAX_TEXT_BYTES'] and b'\0' not in raw
        content=raw.decode();assert all(not pattern.search(content) for _,pattern in checker['SECRET_PATTERNS']),path
        assert all(checker['PLACEHOLDERS'].search(m.group(1)) for m in checker['CREDENTIAL_ASSIGNMENT'].finditer(content)),path
    return dict(global_exit=1,unchanged_historical_findings=37,new_file_findings=0,global_PASS=False)
def main():
    rec=reconstruct();assert rec==rd(RECON) and build_review(rec)==rd(REVIEW)
    old=rd(OLD_SEAL);preserved={**old['preserved_published1065'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)};assert len(preserved)==1070
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1070']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1385,preserved_published_files=1070,publication=publication_check(),findings=[],actual_attempts=0,IPD12_satisfied=False,IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
