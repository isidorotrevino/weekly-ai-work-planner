# SPDX-License-Identifier: GPL-3.0-only
"""Pure review of a blocked handoff; no SQL, HTTP, dispatch or admission."""
import json
import re
from urllib.parse import urlsplit
from dev.d5.import_audit import check, require
from dev.d5.requirement_import import plan_digest
from testing.D5.import_contract import _uuid, plane_mirror
from testing.D5.import_reconstruction import canonical

PACKET_KEYS = {'schema', 'state', 'D2_plan_sha256', 'D2_receipt', 'projection_intents',
               'transport_request', 'allowed_client_attempts', 'Plane_dispatch_permitted',
               'admitted', 'D5_closed'}


def review(packet, plan, approval, snapshot, target):
    """Use a trusted approval and independently supplied observed target.

    This checks the inert packet against committed state and reconstructs mirror
    fields from D2 titles/source identities. Neither packet proof flags nor hashes
    grant authority or prove deployed remote capabilities.
    """
    require(approval.get('plan_sha256') == plan_digest(plan)
            and approval.get('scope') == 'ONLY_THIS_D2_DRAFT_LOT'
            and approval.get('Plane_dispatch_permitted') is False
            and approval.get('admission_granted') is False, 'HANDOFF_APPROVAL_SCOPE')
    check(plan, snapshot)
    require(type(packet) is dict and set(packet) == PACKET_KEYS, 'HANDOFF_PACKET_SHAPE')
    require(packet['schema'] == 'd5.i401.blocked-plane-handoff.v1'
            and packet['state'] == 'REVIEW_ONLY_NOT_DISPATCHABLE', 'HANDOFF_PACKET_SCOPE')
    require(packet['transport_request'] is None
            and type(packet['allowed_client_attempts']) is int and packet['allowed_client_attempts'] == 0
            and all(packet[k] is False for k in ('Plane_dispatch_permitted', 'admitted', 'D5_closed')), 'HANDOFF_BLOCK')
    require(packet['D2_plan_sha256'] == plan_digest(plan)
            and canonical(packet['D2_receipt']) == canonical(snapshot['receipt']), 'HANDOFF_RECEIPT')
    intents = packet['projection_intents']
    require(type(intents) is list and len(intents) == 6, 'HANDOFF_COUNT')
    # Compare as multisets: row ordering is not transport meaning; duplicates are.
    require(sorted(canonical(x) for x in intents) == sorted(canonical(x) for x in snapshot['intents']), 'HANDOFF_PERSISTED_INTENTS')
    require(set(target) == {'base_url', 'workspace_slug', 'project_id', 'backlog_state_id', 'read_only'}
            and target['read_only'] is True, 'HANDOFF_TARGET_SCOPE')
    url = urlsplit(target['base_url'])
    require(url.scheme == 'https' and bool(url.hostname) and not url.username and not url.password
            and not url.query and not url.fragment
            and re.fullmatch(r'[A-Za-z0-9_-]+', target['workspace_slug']) is not None, 'HANDOFF_TARGET_FORMAT')
    _uuid(target['project_id']); _uuid(target['backlog_state_id'])
    namespace = json.dumps({k:target[k].rstrip('/') if k == 'base_url' else target[k]
                            for k in ('base_url','workspace_slug','project_id')},
                           sort_keys=True, separators=(',', ':'))
    correlations = set()
    external_ids = set()
    for intent in intents:
        row = next(r for r in snapshot['requirements'] if r['id'] == intent['requirement_id'])
        documents = [d for d in snapshot['documents'] if row['requirement_key'].startswith(d['id'] + ':')]
        require(len(documents) == 1, 'HANDOFF_PRIMARY_SOURCE')
        expected = plane_mirror(row['id'], row['title'], documents[0]['source_uri'],
                                target['backlog_state_id'], namespace)
        require(canonical(intent['payload']) == canonical(expected), 'HANDOFF_MIRROR_RECONSTRUCTION')
        correlations.add(expected['correlation_key'])
        external_ids.add(expected['fields_candidate']['external_id'])
    require(len(correlations) == len(external_ids) == 6, 'HANDOFF_LOCAL_CORRELATION_COLLISION')
    return {'status':'HANDOFF_CONSISTENT_NOT_DISPATCHABLE', 'intents_reviewed':6,
            'committed_receipt_and_values_match':True, 'mirrors_reconstructed_from_D2':6,
            'distinct_local_correlations':6, 'target_matches_independent_input':True,
            'allowed_Plane_client_attempts':0, 'Plane_dispatch_permitted':False,
            'remote_uniqueness_or_conditional_write_guarantee_proven':False,
            'D5_closed':False}
