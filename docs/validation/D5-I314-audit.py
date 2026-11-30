#!/usr/bin/env python3
"""Independent documentary checks of I313; no historical audit or target execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess
ROOT=Path(__file__).resolve().parents[2]
P='docs/validation/'
BASE='05cf548c34c453d4437db5c051004efe2b4d5e92'
SUBJECT=P+'D5-I313-IPD11-OUTCOME-TRACE-CANDIDATE.json'
OLD_SEAL=P+'D5-I313-integrity.json'
PRIOR_FILES={SUBJECT,OLD_SEAL,P+'D5-I313-preparation-check.json',P+'D5-I313-audit.py','docs/design/D5-I313-IPD11-OUTCOME-TRACE.md'}
REQUEST=P+'D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json'
PLAN=P+'D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json'
LATEST=P+'D5-I312-I311-documentary-review.json'
RECON=P+'D5-I314-I313-source-reconstruction.json'
REVIEW=P+'D5-I314-I313-documentary-review.json'
AUDIT=P+'D5-I314-audit.py'
SEAL=P+'D5-I314-integrity.json'
DOC='docs/design/D5-I314-I313-IPD11-PREDECISION-DEFERRED-OUTCOME-REVIEW.md'
FILES={RECON,REVIEW,AUDIT,SEAL,DOC}
STATUS='PASS_STATIC_SOURCE_ONLY_IPD11_PREDECISION_DEFERRED_OUTCOME_REVIEW_NO_EVENT_GRANT_OR_ADMISSION'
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





CONTROL_KEYS=['exact_I289_IPD11_requirement_and_I291_predecision_postdelivery_split_preserved', 'no_prior_IPD09_grant_actual_delivery_outcome_receipt_or_time_needed_to_prepare_rule', 'own_trace_uncertainty_rule_authority_scope_still_required_before_positive_decision', 'actual_outcome_only_after_separately_genuinely_authorized_and_performed_future_delivery', 'IPD12_does_not_require_not_yet_due_outcome_or_waive_required_trace_rule', 'no_fake_outcome_delivery_ID_timestamp_receipt_context_return_or_claim_of_material_received', 'ack_transport_not_authority_authenticity_operational_receipt_intake_context_verification_or_acceptance', 'no_free_replay_retry_count_reset_presumed_success_nondelivery_followup_forward_or_response_fetch', 'uncertain_partial_failed_expired_requires_new_exact_own_decision_before_further_action_not_granted', 'no_delivery_engine_provider_service_clock_probe_backend_ledger_intrinsic_custody_or_guarantee', 'only_own_authority_legitimately_supplied_sources_original_claims_and_provenance_no_automatic_lookup', 'no_automatic_dispatch_after_material_review_decision_or_annotation_separate_authorized_action_needed', 'no_new_gate_lot_RT_entry_acceptance_phase_or_future_event_prelaunch_condition', 'changed_actor_source_body_scope_epoch_policy_validity_invalidates_affected_A01_A08_no_transfer_rebind', 'legitimate_supplied_context_lead_gap_before_DB01_IPD_grant_external_route_independent_exact_own_authority', 'private_future_outcomes_responses_own_custody_content_publication_faculty_no_auto_commit_Reader_input', 'no_contact_fetch_private_credentials_provision_configuration_probes_product_or_quota_reserve_changes', 'own_documentary_hash_or_check_not_genuine_source_review_actor_independence_or_R08_acceptance', 'no_Reader_global_cost_capacity_CPU_service900_proof_or_free_inputs_work', 'no_EA_nomination_enrollment_scope_adoption_intake_verification_acceptance_full_A01_or_RQ02_from_trace']
CARD_CHECKS=[('own_authority_custody',['Own exact documentary outcome annotation faculty','legitimate custodian/operator,source provenance and custody/content/access scope required','no actor/storage/backend/ledger/intrinsic custody created or independent faculty inferred from transport']),('same_exact_scope',['original exact message/eight files,actor/operator/recipient/unique endpoint/channel/custodian/action/validity and genuine decision/separate dispatch scope','only actual later authorized and performed delivery can support actual outcome','no earlier approval or future event needed to prepare rule']),('factual_sources_provenance',['Only genuinely supplied actual delivery/outcome source bodies or references with own access/custody basis','locators/bytes/digests/claims/provenance and source-supported time/ID if available','unknown stays unknown,no fabricated event/receipt/host timestamp or automatic provider lookup']),('uncertainty_limits',['uncertain/partial/failed/expired or conflicting facts as such under own scope','no presumed success/non-delivery,free replay/retry,count reset or automatic followup/forward/fetch','New exact own decision required before further action,not granted by this rule']),('fact_not_authority_acceptance',['Ack/transport/factual annotation/raw integrity not authority,authenticity,operational receipt,intake,verified context or acceptance','Declared/raw/canonical/signature claims and genuine source faculty/review remain separate','no atomicity/durability/transport/ledger guarantee']),('predecision_review_split',['Own competent review of trace/uncertainty scope and faculty required before positive IPD09 decision','actual outcome/receipt/time only after separately genuinely authorized and performed delivery','not prerequisite for first grant/material dependency/entry-prelaunch','IPD12 does not waive trace rule or demand not-yet-due event'])]
OUTCOME_CHECKS=[('KNOWN_COMPLETED_FUTURE_AUTHORIZED_DELIVERY',['Only actual supported fact under own authority after separately authorized performed delivery','ack not authority/authenticity/operational receipt/context verification/acceptance','no automatic next action']),('UNCERTAIN',['Preserve uncertainty and unknowns','no presumed success or non-delivery/count reset','new exact own decision before further action','not free retry/replay or authority from uncertainty']),('PARTIAL',['Preserve actual partial fact/unknowns','no automatic fragment completion,resend remaining files or substitute endpoint','new exact own decision/affected scope refixing before further action']),('FAILED',['Preserve actual failure/unknowns without presumed unused entitlement','new exact own decision before further attempt','no free retry/replay/followup/fetch']),('EXPIRED',['No reuse/extension/retry of expired authority','genuine current validity and new exact own decision before further action','source time not invented from host date']),('CHANGED_OR_CONFLICTING_EVIDENCE_SCOPE',['Preserve originals,conflicts and gaps with provenance','no overwriting/supersession/approval transfer/dedup by assumption or active rebind','invalidate affected A01-A08 before progress','own review/new exact decision before changed action'])]
STEP_CHECKS=[['exact I289/I291 conditional outcome-trace requirement,denials and predecision/postdelivery split','no actual delivery ID,timestamp,outcome,receipt or context return','no prior IPD09 grant required to prepare'],['own source/provenance/custody/access and uncertainty limits','competent trace-scope review before positive IPD09 decision','legitimate lead/gap may precede DB01/IPD approval','no source/custodian invented or external lookup/contact/fetch'],['Genuine competent own-authority review must establish trace rule/faculty/scope','IPD09 can jointly bind exact required material','actual future outcome is not first-grant or preparation/prelaunch prerequisite','missing own rule/authority still keeps pending'],['Only after a separately genuinely authorized and actually performed future delivery','actual supported outcome could be annotated under own authority','original source/provenance/custody/unknowns','this plan performs none','no event/ID/time/receipt invented or service/clock/ledger guarantee'],['actual uncertainty/partial/failure/expiry/conflicts','changed affected A01-A08 invalidation before progress','new exact own decision before further action','no free replay/retry/count reset/automatic dispatch/followup/forward/fetch or response publication','ack not authority/authenticity/intake/verified context/acceptance']]
def inspect(d):
    q,r=rd(REQUEST),rd(PLAN)
    assert d['candidate_id']=='IPD11-OUTCOME-TRACE-CANDIDATE-01'
    assert d['unit_source']==pin(PLAN,'/resolution_units/10') and d['exact_unit']==r['resolution_units'][10]
    assert d['exact_unit']['material_preparation_dependencies']==[] and d['material_preparation_dependencies']==[]
    assert d['requirement_source']==pin(REQUEST,'/authorization_binding_requirements/10') and d['exact_requirement']==q['authorization_binding_requirements'][10]
    assert d['latest_review']==pin(LATEST) and d['exact_phase_split']==r['conditional_outcome_split']
    assert len(d['predecision_trace_rule_cards'])==6
    for i,(row,(topic,clauses)) in enumerate(zip(d['predecision_trace_rule_cards'],CARD_CHECKS),1):
        assert row['id']=='R%02d'%i and row['topic']==topic and all(clause in row['proposed_rule'] for clause in clauses),row['id']
        assert row['actual_own_authority_or_review'] is None and row['genuinely_bound_or_approved'] is False
    assert d['original_boundary_sources']==dict(exact_message=pin(REQUEST,'/exact_proposed_message'),exact_eight_whole_files=pin(REQUEST,'/exact_proposed_attachments'),action_limits=q['proposed_action_limits'],future_decision=q['future_decision'],binding_namespace=q['binding_namespace'],IPD09_candidate=pin(P+'D5-I309-IPD09-EXACT-JOINT-DECISION-CANDIDATE.json'),IPD09_documentary_review=pin(P+'D5-I310-I309-documentary-review.json'),IPD10_candidate=pin(P+'D5-I311-IPD10-CHANGE-CONTROL-CANDIDATE.json'),IPD10_documentary_review=pin(LATEST))
    assert d['own_trace_review_template']==dict(actual_custodian_operator_reviewer_identity_eligibility_and_own_faculty=None,complete_sources_reviewed=[],actual_annotation_scope_provenance_custody_access_uncertainty_limits_and_reasons=None,actual_review_body_locator_bytes_digest_provenance=None,actual_genuine_review_or_decision_created=False)
    template=d['deferred_actual_outcome_template']
    assert set(template)==set('actual_genuine_decision_and_separate_authorized_dispatch_source actual_performed_delivery_source_and_exact_scope actual_operator_recipient_unique_endpoint_channel_custodian_and_own_annotation_faculty actual_source_body_locator_bytes_digest_claims_and_provenance actual_source_supported_delivery_ID_or_time actual_outcome_and_uncertainty_or_conflicting_facts actual_ack_or_receipt_source_if_genuinely_available actual_custody_access_and_publication_scope actual_genuine_delivery_performed actual_outcome_annotation_performed'.split())
    assert template['actual_genuine_delivery_performed'] is False and template['actual_outcome_annotation_performed'] is False
    assert all(v is None for k,v in template.items() if k not in {'actual_genuine_delivery_performed','actual_outcome_annotation_performed'})
    assert len(d['conditional_outcome_guidance'])==6
    for i,(row,(condition,clauses)) in enumerate(zip(d['conditional_outcome_guidance'],OUTCOME_CHECKS),1):
        assert row['id']=='O%02d'%i and row['condition']==condition and all(clause in row['conditional_rule'] for clause in clauses),row['id']
        assert row['actual_event'] is None and row['actual_decision'] is None and row['actual_record_created'] is False and row['further_action_or_retry_granted'] is False
    assert d['actual_records']==dict(genuine_trace_authority_sources=[],competent_own_trace_reviews=[],genuine_delivery_authorizations=[],performed_deliveries=[],actual_outcomes_receipts_or_context_returns=[],uncertainty_gaps_changes_or_fresh_decisions=[])
    assert d['actual_state']==dict(original_trace_rule_locally_available=True,actual_custodian_operator_or_own_faculty=None,actual_competent_trace_scope_review=None,actual_delivery_or_outcome_source=None,actual_delivery_ID_or_time=None,actual_outcome_or_receipt=None,actual_external_genuine_event_inventory=None,actual_IPD11_satisfied=False,actual_I291_unit_performed_or_completed=False,actual_IPD09_grant=False,actual_delivery_performed=False,actual_outcome_annotation_performed=False,actual_attempt_count=0,request_sent=False,handoff_sent=False,SD01_active=True)
    assert type(d['actual_state']['actual_attempt_count']) is int and len(d['conditional_future_steps'])==5
    for i,(row,clauses) in enumerate(zip(d['conditional_future_steps'],STEP_CHECKS),1):
        assert row['id']=='P%02d'%i and row['performed'] is False and row['actual_result'] is None and all(clause in row['conditional_action'] for clause in clauses),row['id']
    assert set(d['scope_controls'])==set(CONTROL_KEYS) and all(d['scope_controls'][key] is True for key in CONTROL_KEYS)
    assert set(d['preserved_plan'])=={'completion_boundary','conditional_outcome_split','order_semantics','preserved_request'}
    for key,value in d['preserved_plan'].items():assert value==r[key],key
    for key in ['first_genuine_input','access_controls','preserved_request_delivery','preserved_request_stop_rules','preserved_critical_boundaries','inherited_boundaries']:assert d[key]==r[key],key
    assert len(d['preserved_critical_boundaries'])==18 and d['current_effect']=={**rd(LATEST)['current_effect'],'IPD11_outcome_trace_rule_candidate_documentary_prepared':True}
    assert d['producer']==dict(same_assistant_documentary_preparation_only=True,actor_independent=False,competent_authority_review=False)
    assert d['publication']['publication_not_genuine_trace_review_authority_grant_delivery_annotation_receipt_or_acceptance'] is True
    doc=(ROOT/'docs/design/D5-I313-IPD11-OUTCOME-TRACE.md').read_text()
    for phrase in ['no timestamp de entrega/outcome o prueba de vigencia','No se fabrica entrega para rellenar el formulario','hoy la review/facultad propias siguen sin aportarse','Fuente faltante o restricción exigida sin resolver no se da por satisfecha por tener una plantilla','No instancia de evento, schema de protocolo, backend, recibo/ledger o garantía de almacenamiento/entrega']:
        assert phrase in doc,phrase
    pointers(d)
    return dict(material_dependencies=0,predecision_trace_cards=6,conditional_outcomes=6,scope_controls=20,unperformed_future_steps=5,empty_actual_lists=6,actual_trace_review=None,actual_delivery_source=None,actual_ID_or_time=None,actual_outcome_or_receipt=None,delivery_performed=False,annotation_performed=False,IPD11_satisfied=False,IPD09_grant=False,actual_attempts=0,request_sent=False,IP01_completed=False,D5_closed=False)
CASES=[]
def case(name,path,value):CASES.append((name,path,value))
case('wrong_unit',('unit_source','json_pointer'),'/resolution_units/9')
case('requirement_satisfied',('exact_requirement','satisfied'),True)
case('prior_IPD09_grant_dependency',('material_preparation_dependencies',),['IPD09'])
case('event_first_grant_precondition',('exact_phase_split','actual_outcome_is_not_predecision_evidence_or_first_grant_prerequisite'),False)
case('trace_authority_waived',('exact_phase_split','missing_required_trace_rule_or_own_scope_still_blocks_positive_decision'),False)
case('outcome_in_split',('exact_phase_split','actual_delivery_outcome'),{})
case('receipt_in_split',('exact_phase_split','actual_receipt'),{})
case('time_in_split',('exact_phase_split','actual_post_delivery_time'),'2026-11-30')
for i in range(6):
    case('trace_rule_%d_removed'%i,('predecision_trace_rule_cards',i,'proposed_rule'),'INVENTED')
    case('trace_rule_%d_approved'%i,('predecision_trace_rule_cards',i,'genuinely_bound_or_approved'),True)
    case('trace_rule_%d_review_created'%i,('predecision_trace_rule_cards',i,'actual_own_authority_or_review'),{})
case('actor_invented',('own_trace_review_template','actual_custodian_operator_reviewer_identity_eligibility_and_own_faculty'),'INVENTED')
case('review_created',('own_trace_review_template','actual_genuine_review_or_decision_created'),True)
case('outcome_invented',('deferred_actual_outcome_template','actual_outcome_and_uncertainty_or_conflicting_facts'),'SUCCESS')
case('host_date_as_ID_time',('deferred_actual_outcome_template','actual_source_supported_delivery_ID_or_time'),'2026-11-30')
case('delivery_performed',('deferred_actual_outcome_template','actual_genuine_delivery_performed'),True)
case('annotation_performed',('deferred_actual_outcome_template','actual_outcome_annotation_performed'),True)
for i in range(6):
    case('outcome_%d_rule_removed'%i,('conditional_outcome_guidance',i,'conditional_rule'),'INVENTED')
    case('outcome_%d_event_invented'%i,('conditional_outcome_guidance',i,'actual_event'),{})
    case('outcome_%d_retry_granted'%i,('conditional_outcome_guidance',i,'further_action_or_retry_granted'),True)
case('actual_outcome_record',('actual_records','actual_outcomes_receipts_or_context_returns'),[{}])
for key in ['actual_IPD11_satisfied','actual_I291_unit_performed_or_completed','actual_IPD09_grant','actual_delivery_performed','actual_outcome_annotation_performed','request_sent','handoff_sent']:case(key,('actual_state',key),True)
case('external_inventory_zero',('actual_state','actual_external_genuine_event_inventory'),0)
case('attempt_made',('actual_state','actual_attempt_count'),1)
for key in CONTROL_KEYS:case(key,('scope_controls',key),False)
for i in range(5):case('future_step_%d_boundary_removed'%i,('conditional_future_steps',i,'conditional_action'),'INVENTED')
case('future_step_performed',('conditional_future_steps',3,'performed'),True)
case('retry_original_allowed',('original_boundary_sources','action_limits','automatic_retry'),True)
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
CRITERIA=['Exact I291 IPD11 unit and I289 conditional outcome requirement retained verbatim,not satisfied;latest I312 review pinned.', 'Zero material-preparation dependencies,no prior IPD09 grant/actual delivery/event/receipt/time required to prepare rule.', 'Exact I291 phase split retained:own trace/uncertainty rule and authority/scope predecision,actual outcome only after separately authorized performed future delivery.', 'Absence of future outcome not by itself first-grant/material-dependency/entry-prelaunch blocker if trace properly bound;missing own rule/faculty still defers positive decision.', 'IPD12 does not require outcome not yet due or waive required trace/authority/bindings,no new gate/lot/RT/acceptance phase.', 'Six predecision cards unapproved,actual own faculty/review null;candidate not competent own review or annotation permission.', 'R01 exact annotation faculty/custodian/operator/provenance/custody/content/access scope required,no actor/storage/backend/ledger/intrinsic custody or independent faculty inferred from transport.', 'R02 same exact note/files/actor/operator/recipient/unique endpoint/channel/custodian/action/validity/decision/separate dispatch scope retained.', 'R03 genuine actual source bodies/references with own access/custody/provenance/source-supported ID/time if available,unknown stays unknown,no host timestamp/provider lookup or fabricated event.', 'R04 uncertain/partial/failed/expired/conflict facts remain as such,no presumed success/non-delivery,free replay/retry/count reset/automatic followup/forward/fetch.', 'R05 ack/transport/annotation/raw integrity not authority/authenticity/operational receipt/intake/verified context/acceptance,no atomicity/durability/transport/ledger guarantee.', 'R06 own competent trace-scope/faculty review before positive IPD09 distinct from postdelivery factual annotation and absent future-event prerequisite.', 'Original I289 exact note/eight-file sources/action/future-decision/namespace and IPD09/IPD10 candidate-review pins retained,no retroactive source replacement/approval or extra attachment.', 'Own trace-review form actor/operator/custodian/eligibility/faculty/scope/reasons/body/provenance null,sources empty,review created false.', 'Deferred actual-outcome form decision/separate action/performed delivery/exact scope/faculty/source/ID-time/outcome-uncertainty/receipt/custody-publication fields null,delivery/annotation false.', 'Actual ID/time only if source-supported and available,metadata date not delivery time or proof,unknown required constraint remains unresolved.', 'All6 guidance rows conditional,event/decision null,record created/further action-grant false,not fictitious success/failure/receipt/rejection.', 'Completed future-authorized-delivery guidance only supported own-scope fact after actual delivery,no automatic next action or ack-as-acceptance.', 'Uncertain guidance no success/non-delivery/count reset inference;new exact own decision required before further action,not granted.', 'Partial guidance no automatic fragment completion/resend remaining files/substitute endpoint;new exact decision/affected scope refixing before action.', 'Failed guidance no presumed unused entitlement/free replay/retry/followup/fetch;new exact decision before further attempt.', 'Expired guidance no reuse/extension/retry of expired faculty;genuine current validity/new exact own decision before action,no host date as event time.', 'Changed/conflicting scope/evidence preserves originals/conflicts/gaps/provenance,no overwrite/supersession/transfer/assumed dedup/rebind;affected A01-A08 invalidation/new review-decision before progress.', 'Six actual source/review/authorization/delivery/outcome/gap-change-decision lists empty,no event/provider source/receipt/context return fabricated.', 'Actual custodian/operator/faculty/review/source/ID-time/outcome-receipt/inventory null,rule locally available true not genuine sufficiency or acceptance.', 'IPD11/I291 genuine completion/IPD09 grant/delivery/annotation/envíos false,attempts0/SD01 true;zero activity not external inventory zero or UNKNOWN response.', 'Five future steps unperformed preserve rule,own faculty/review requirement,joint binding,only conditional postdelivery annotation and uncertainty/no-auto-action.', 'All20 controls/18 boundaries/14 exclusions/current preparers retained,no backward W02/future roster/CE10/blanket R01-R02/new entry conditions.', 'No automatic dispatch after collection/review/decision/annotation,separate explicit genuinely authorized action still needed,no retry/free work or operational backend created.', 'Legitimate supplied context/lead/gap before DB01/IPD grant allowed,external route needs independent exact own faculty/access scope,not missing grant.', 'Original reentry/full A01/RT02-RT05/criteria/genuine roles intact,no EA nomination/enrollment/adoption/intake/verification/acceptance/RQ02 from trace or ack.', 'Future private outcomes/replies own custody/content-publication faculty,no auto-commit/new Reader input/ledger or sensitive evidence publication.', 'Both Readers/costs/caps/guards/outputs/quotas/reserves unchanged,no raw-integrity resource/transport/capacity/CPU/service900 proof;negative I122/CP07/E06/PJC115-R2/D5/deferred CE12 intact.', 'Own separate source/field/clause/state checks not historical audit execution,prior generator reproduction,genuine independent review/authority/annotation or R08 acceptance.', '1375 input pins verified against frozen base blobs,1060 published files preserved,publication same37 global historical findings/no own new configured patterns.']
def verify_blobs(pins):
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,input=''.join(BASE+':'+path+'\n' for path in sorted(pins)).encode()))
    for path,digest in sorted(pins.items()):
        header=stream.readline().decode().split();assert len(header)==3 and header[1]=='blob',path
        body=stream.read(int(header[2]));assert stream.read(1)==b'\n' and hashlib.sha256(body).hexdigest()==digest==sha(path),path
    assert not stream.read()





def reconstruct():
    d=rd(SUBJECT);summary=inspect(d);pins={**d['input_pins'],**{path:sha(path) for path in PRIOR_FILES}}
    assert len(pins)==1375;verify_blobs(pins)
    return dict(schema='d5.i314-source-reconstruction.v1',increment='I314',date='2026-11-30',timezone='Europe/Madrid',base_commit=BASE,subject=pin(SUBJECT),input_pins=pins,separate_documentary_checks=summary,criteria=[dict(id='RV%02d'%(i+1),criterion=t,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,t in enumerate(CRITERIA)],current_effect={**d['current_effect'],'IPD11_outcome_trace_rule_candidate_documentary_reviewed':True})
def build_review(rec):
    return dict(schema='d5.i314-documentary-review.v1',increment='I314',date='2026-11-30',timezone='Europe/Madrid',base_commit=BASE,status=STATUS,subject=pin(SUBJECT),reconstruction=pin(RECON),verdict='NO_NEW_DOCUMENTARY_DEFECT_FOUND_PREDECISION_TRACE_RULE_AND_DEFERRED_OUTCOME_NOT_GENUINE_REVIEW_OR_EVENT',findings=[],criteria=rec['criteria'],counts=dict(review_criteria=len(CRITERIA),input_pins=1375,preserved_published_files=1060,additional_rejections=len(CASES)),additional_I314_rejections=reject(rd(SUBJECT)),method=dict(separate_source_unit_phase_split_trace_outcome_form_state_and_step_clause_checks=True,historical_audits_imported_or_executed=False,prior_template_reproduction_not_claimed=True),clarifications=['I313 prepares a predecision own trace/uncertainty rule,not genuine faculty/review or actual outcome annotation.The exact I291 split preserves no actual event/receipt/time before first grant while required own trace rule/faculty/scope still blocks positive decision if missing.', 'Zero material-preparation dependencies,no prior IPD09 grant,actual delivery or future outcome required to prepare rule.IPD12 does not add an event not yet due to predecision missing evidence or waive the trace/authority requirement.', 'Six trace cards retain own authority/custody/access/provenance,same exact communication scope,factual source limits,uncertainty,ack-not-authority/acceptance and own review separation.No custodian,backend,ledger,provider service,clock probe or custody guarantee created.', 'Only after separately genuinely authorized and performed future delivery could actual supported facts be annotated under own authority.Source-supported ID/time if available remains unknown here;host/document date not event time,unknown required source/constraint not satisfied by template.', 'Six hypothetical outcome rows record no actual event/decision/receipt and grant no further action.Uncertain/partial/failed/expired/conflicting facts not presumed success/non-delivery,unused entitlement,count reset,free replay/retry or automatic followup/forward/fetch;new exact own decision required,not granted.', 'Ack/transport/raw integrity/factual annotation not authority/authenticity/operational receipt/intake/verified context/acceptance.Claims and raw/canonical/signature evidence remain distinct from genuine faculty/currentness/review.No automatic private response publication.', 'Two empty forms,six actual lists,five unperformed future steps preserve no genuine review/decision/delivery/ID/time/outcome/receipt/context return.Same assistant/PASS not own competent independent review or R08 acceptance;original IPD09/IPD10 source cards not retroactively replaced.', 'I314 separately checks exact unit/phase/source pointers,trace/outcome/step clauses,forms and unknown state.No historical audit imported/executed,no prior generator reproduction or genuine annotation claimed.Original reentry/full A01,separate dispatch action,negative D5 state/deferred CE12 intact.'],provenance=dict(same_assistant_chat_as_preparation=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),current_effect=rec['current_effect'],limitations=['No genuine own trace faculty/competent review/delivery/outcome/receipt obtained or annotated,IPD11 pending,SD01 active,no grant/dispatch.', 'Same-assistant documentary review/mutations not genuine independent competent review,acceptance or admission;all12 IPD/A01-A08/30 gates/E01-E05 pending,PJC115-R2 disabled,D5 open.', 'No product/component execution,external inquiry/private access,crypto/probes/configuration or quota/reserve changes.Publication global exit1/same37 historical findings,zero new configured patterns,not exhaustive/global security PASS.'],work_unit=dict(rollback_files=sorted(FILES),verification_command='python3 docs/validation/D5-I314-audit.py',expected_result=STATUS,over400_lines_declared=True,reason='One IPD11 predecision-rule/deferred-outcome review with exact-source/phase/trace/outcome/form/state/step controls,criteria,pins,preservation and mutations;no PR requested.',runtime_harness='N/A: own documentary JSON/Git/raw hashes/pointers/text/mutations and limited stdlib publication hygiene;no product/component,trace backend or delivery boundary.'),publication=dict(commit_and_push_requested=True,publication_not_genuine_trace_review_authority_grant_delivery_annotation_receipt_or_acceptance=True))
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
    old=rd(OLD_SEAL);preserved={**old['preserved_published1055'],**old['artifacts'],OLD_SEAL:sha(OLD_SEAL)};assert len(preserved)==1060
    seal=rd(SEAL);assert seal['base_commit']==BASE and seal['preserved_published1060']==preserved and set(seal['artifacts'])==FILES-{SEAL}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    assert seal['source_only'] is True and seal['current_effect']==rec['current_effect']
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines());assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(status=STATUS,criteria=len(CRITERIA),additional_rejections=len(CASES),input_pins=1375,preserved_published_files=1060,publication=publication_check(),findings=[],actual_attempts=0,IPD11_satisfied=False,IPD09_grant=False,D5_closed=False),sort_keys=True))
if __name__=='__main__':main()
