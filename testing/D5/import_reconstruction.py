# SPDX-License-Identifier: GPL-3.0-only
"""Reconstruct the I393 candidate-03 revision; never SQL, HTTP or admission."""
from copy import deepcopy
import hashlib
import json
import re
from urllib.parse import urlsplit
from testing.D5.import_contract import _uuid, requirement_key, resolve_literal_attribute, literal_attribute_value, plane_mirror
from testing.D5.source_locator import SCHEMA, encode_locator, decode_locator
from testing.D5.source_profile_review import review_asciidoc, review_html

MAX_BYTES = 2 * 1024 * 1024


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':'), allow_nan=False).encode('utf-8')


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result: raise ValueError('DUPLICATE_JSON_KEY')
        result[key] = value
    return result


def _reject_constant(_):
    raise ValueError('INVALID_JSON_CONSTANT')


def envelope(manifest):
    return {'manifest': manifest,
            'manifest_sha256': hashlib.sha256(canonical(manifest)).hexdigest()}


def _load(raw):
    if type(raw) is not bytes or len(raw) > MAX_BYTES:
        raise ValueError('ENVELOPE_LIMIT')
    try:
        obj = json.loads(raw, object_pairs_hook=_unique, parse_constant=_reject_constant)
        if (type(obj) is not dict or set(obj) != {'manifest', 'manifest_sha256'}
                or type(obj['manifest']) is not dict
                or obj['manifest_sha256'] != envelope(obj['manifest'])['manifest_sha256']):
            raise ValueError('ENVELOPE_DIGEST_MISMATCH')
        return obj['manifest']
    except (ValueError, TypeError, RecursionError, UnicodeError) as error:
        raise ValueError('INVALID_ENVELOPE') from error


def reconstruct_candidate(basis_bytes, trusted_basis_sha256, captures, target, attribute_name):
    """Inputs/pin must come from the independent I389 review bundle, not candidate.

    This is a materializer for this six-entry revision, not a general importer.
    Existing catalogue/remote/approval requirements remain unresolved.
    """
    if type(basis_bytes) is not bytes or hashlib.sha256(basis_bytes).hexdigest() != trusted_basis_sha256:
        raise ValueError('TRUSTED_BASIS_PIN_MISMATCH')
    basis = _load(basis_bytes)
    if (basis.get('schema') != 'd5.i389.requirement-import-contract.candidate.v1'
            or basis.get('write_permitted') is not False
            or basis.get('D2_catalog_checked') is not False
            or basis.get('Plane_read_only') is not True
            or basis.get('PJC115_R2_enabled') is not False or basis.get('D5_closed') is not False
            or basis.get('sql_command') is not None or basis.get('http_request') is not None):
        raise ValueError('UNSUPPORTED_OR_ADMITTED_BASIS')
    if type(captures) is not dict or set(captures) != {'A', 'B', 'ATTRIBUTE_CONTEXT'}:
        raise ValueError('CAPTURE_SET_MISMATCH')
    for label, blob in captures.items():
        if type(blob) is not bytes or len(blob) > MAX_BYTES:
            raise ValueError('CAPTURE_LIMIT')
        source = basis['source_documents_and_revisions_candidate'][label]
        if hashlib.sha256(blob).hexdigest() != source['capture_sha256']:
            raise ValueError('CAPTURE_PIN_MISMATCH')
        if source['content_ref_candidate'] != 'urn:d5:i389:capture:sha256:' + source['capture_sha256']:
            raise ValueError('CONTENT_REFERENCE_MISMATCH')
    if (type(target) is not dict or set(target) != {
            'base_url', 'workspace_slug', 'project_id', 'backlog_state_id', 'read_only'}
            or target['read_only'] is not True):
        raise ValueError('INVALID_TARGET')
    url = urlsplit(target['base_url'])
    if (url.scheme != 'https' or not url.hostname or url.username or url.password or url.query or url.fragment
            or re.fullmatch(r'[A-Za-z0-9_-]+', target['workspace_slug']) is None):
        raise ValueError('INVALID_TARGET_NAMESPACE')
    _uuid(target['project_id']); _uuid(target['backlog_state_id'])
    namespace = json.dumps({k: target[k].rstrip('/') if k == 'base_url' else target[k]
                            for k in ('base_url', 'workspace_slug', 'project_id')},
                           sort_keys=True, separators=(',', ':'))
    ledger = basis['identity_ledger']
    identities = [ledger['proposal_id'], ledger['project']['id'], *ledger['documents'].values(),
                  *ledger['revisions'].values(), *ledger['requirements'].values()]
    for identity in identities: _uuid(identity)
    if len(set(identities)) != len(identities) or ledger['project']['id'] == target['project_id']:
        raise ValueError('IDENTITY_COLLISION')
    entries = basis['entries']
    refs = ['A:1', 'A:2', 'A:3', 'B:1', 'B:2', 'B:3']
    if [x['entry_ref'] for x in entries] != refs or set(ledger['requirements']) != set(refs):
        raise ValueError('ENTRY_SET_MISMATCH')
    selected = {'A': [], 'B': []}
    for old in entries:
        label = old['entry_ref'][0]
        key = old['d2_candidate']['requirement_key_candidate']
        prefix = ledger['documents'][label] + ':'
        if not key.startswith(prefix): raise ValueError('SOURCE_IDENTITY_MISMATCH')
        selected[label].append(key[len(prefix):])
        mirror = old['plane_candidate']
        if (mirror['external_namespace'] != namespace
                or mirror['fields_candidate']['state'] != target['backlog_state_id']):
            raise ValueError('TARGET_REBIND_REQUIRES_NEW_BASIS')
    context = captures['ATTRIBUTE_CONTEXT'].decode('utf-8', errors='strict')
    literal_attribute_value(context, attribute_name)
    rows = {'A': review_asciidoc(captures['A'].decode('utf-8'), selected['A']),
            'B': review_html(captures['B'].decode('utf-8'), selected['B'])}
    expected = deepcopy(basis)
    for index, old in enumerate(entries):
        ref = old['entry_ref']; label = ref[0]; row = rows[label][index % 3]
        literal = row['text']; normalized = literal
        if '{' + attribute_name + '}' in literal:
            normalized = resolve_literal_attribute(literal, context, attribute_name)
        if re.search(r'\{[^{}]+\}', normalized): raise ValueError('UNRESOLVED_SOURCE_ATTRIBUTE')
        source = basis['source_documents_and_revisions_candidate'][label]
        def link(source_label, space, position):
            item = basis['source_documents_and_revisions_candidate'][source_label]
            return {'document_id': ledger['documents'][source_label],
                    'revision_id': ledger['revisions'][source_label], 'project_id': ledger['project']['id'],
                    'source_locator': encode_locator(item['capture_sha256'], space, position)}
        links = [link(label, 'OBSERVED_ORIGINAL_UTF8_LINES' if label == 'A'
                      else 'OBSERVED_HTML_TABLE_FRAGMENT_ROWS', row['locator'])]
        if normalized != literal:
            links.append(link('ATTRIBUTE_CONTEXT', 'OBSERVED_ATTRIBUTE_FILE', {'attribute_name': attribute_name}))
        req_id = ledger['requirements'][ref]
        d2 = {'id_candidate': req_id, 'project_id_candidate': ledger['project']['id'],
              'requirement_key_candidate': requirement_key(ledger['documents'][label], row['source_id']),
              'title_candidate': normalized,
              'description_candidate': 'Source-qualified requirement; review only, no execution authority.',
              'status_candidate': 'DRAFT', 'source_links_candidate': links,
              'expected_absence_verified': False, 'expected_row_version': None}
        expected['entries'][index] = {'entry_ref': ref, 'source_literal': literal,
            'context_normalized_title': normalized, 'source_basis': deepcopy(source), 'd2_candidate': d2,
            'plane_candidate': plane_mirror(req_id, normalized, source['source_uri_candidate'],
                                            target['backlog_state_id'], namespace),
            'merge_with_other_source': False}
    expected['schema'] = 'd5.i393.requirement-import-contract.candidate-03.v1'
    expected['status'] = 'CONCRETE_CANDIDATE_03_NOT_ADMITTED'
    expected['revision_basis_i389_file_sha256'] = trusted_basis_sha256
    expected['revision_supersedes'] = 'I391_CANDIDATE_02_REVIEWED_IN_I392'
    expected['attribute_resolution']['context_sha256'] = hashlib.sha256(captures['ATTRIBUTE_CONTEXT']).hexdigest()
    expected['attribute_resolution']['normalized_A1_matches_observed_B1'] = (
        expected['entries'][0]['context_normalized_title'] == expected['entries'][3]['context_normalized_title'])
    expected['profile_contract'] = {'locator_schema': SCHEMA, 'locator_storage_type': 'CANONICAL_JSON_TEXT',
        'attribute_context': 'UNIQUE_FLAT_LOWERCASE_LITERAL_DECLARATIONS_NO_CONTINUATIONS',
        'attribute_name_policy': 'LOWERCASE_ASCII_CANONICAL_NO_IMPLICIT_CASE_FOLDING',
        'attribute_value_policy': 'NO_TERMINAL_BACKSLASH_AFTER_HORIZONTAL_WHITESPACE_REMOVAL',
        'attribute_name': attribute_name, 'asciidoc_and_html': 'EXPERIMENTAL_TABLE_REVIEW_NOT_ADMITTED'}
    expected['semantic_validation'] = {'rule': 'RECONSTRUCT_AND_COMPARE_ENTIRE_MANIFEST',
        'inputs': ['INDEPENDENT_I389_BASIS_BYTES_AND_PIN', 'THREE_CAPTURE_BLOBS',
                   'INDEPENDENT_OBSERVED_TARGET_AND_BACKLOG', 'ATTRIBUTE_NAME'],
        'required_before': ['REVIEW', 'ANY_FUTURE_APPLY'], 'candidate_supplied_proof_flags_trusted': False}
    expected['mandatory_preflight'] += ['RECONSTRUCT_AND_COMPARE_ENTIRE_MANIFEST_BEFORE_REVIEW_AND_APPLY',
                                        'VERIFY_CANONICAL_TEXT_LOCATORS_AND_CLOSED_ATTRIBUTE_CONTEXT',
                                        'VERIFY_CANONICAL_ATTRIBUTE_NAMES_AND_NO_VALUE_CONTINUATIONS']
    expected['import_semantics']['source_locator_encoding'] = SCHEMA + ':CANONICAL_JSON_TEXT'
    return expected


def validate_candidate(candidate_bytes, basis_bytes, trusted_basis_sha256, captures, target, attribute_name):
    actual = _load(candidate_bytes)
    expected = reconstruct_candidate(basis_bytes, trusted_basis_sha256, captures, target, attribute_name)
    if canonical(actual) != canonical(expected):
        raise ValueError('SEMANTIC_RECONSTRUCTION_MISMATCH')
    for entry in actual['entries']:
        for link in entry['d2_candidate']['source_links_candidate']:
            decode_locator(link['source_locator'])
    return {'status': 'RECONSTRUCTED_NOT_ADMITTED', 'entries': 6, 'write_permitted': False}
