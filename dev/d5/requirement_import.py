# SPDX-License-Identifier: GPL-3.0-only
"""Prepare private first-import plans; pure functions, no files or transport."""
import base64
import hashlib
import json
from testing.D5.import_reconstruction import canonical, validate_candidate


def prepare(candidate_bytes, basis_bytes, basis_pin, captures, target, attribute_name, *, project_settings):
    validate_candidate(candidate_bytes, basis_bytes, basis_pin, captures, target, attribute_name)
    if (type(project_settings) is not dict or set(project_settings) != {'priority', 'deferral_allowed'}
            or project_settings['priority'] not in {'P0','P1','P2','P3','P4'}
            or type(project_settings['deferral_allowed']) is not bool):
        raise ValueError('EXPLICIT_PROJECT_SETTINGS_REQUIRED')
    packet = json.loads(candidate_bytes); m = packet['manifest']; ledger = m['identity_ledger']
    project = {k: ledger['project'][k] for k in ('id','code','name','workflow_type')}
    project.update(status=ledger['project']['status_candidate'], **project_settings)
    if project['status'] != 'PAUSED' or project['workflow_type'] != 'DRIVE_PLANE':
        raise ValueError('PAUSED_DRIVE_PLANE_PROJECT_REQUIRED')
    sources = []
    for label, item in m['source_documents_and_revisions_candidate'].items():
        sources.append({'label':label, 'document_id':ledger['documents'][label],
                        'revision_id':ledger['revisions'][label], 'source_uri':item['source_uri_candidate'],
                        'sha256':item['capture_sha256'], 'content_ref':item['content_ref_candidate'],
                        'capture_grade':item['capture_grade'],
                        'bytes_base64':base64.b64encode(captures[label]).decode('ascii')})
    # The first-import storage model deliberately rejects deduplicated capture IDs.
    if len({s['sha256'] for s in sources}) != 3:
        raise ValueError('DISTINCT_CAPTURE_PINS_REQUIRED')
    requirements = []
    for entry in m['entries']:
        d = entry['d2_candidate']
        requirements.append({'entry_ref':entry['entry_ref'], 'id':d['id_candidate'],
                             'key':d['requirement_key_candidate'], 'title':d['title_candidate'],
                             'description':d['description_candidate'], 'status':d['status_candidate'],
                             'links':d['source_links_candidate'], 'plane_candidate':entry['plane_candidate']})
    return {'schema':'d5.reviewed-first-import.v1', 'state':'PREPARED_NOT_ADMITTED',
            'candidate_sha256':packet['manifest_sha256'], 'proposal_id':ledger['proposal_id'],
            'project':project, 'sources':sources, 'requirements':requirements,
            'scope':{'first_import_only':True,'exact_captures_only':True,
                     'experimental_profiles_globally_adopted':False,
                     'source_B_full_original_proven':False,'Plane_dispatch_permitted':False,
                     'operations_permitted':False,'provider_quota_changes':False}}


def plan_digest(plan):
    return hashlib.sha256(canonical(plan)).hexdigest()


def psql_literal(value):
    return "'" + value.replace('\\', '\\\\').replace("'", "\\'") + "'"


def transaction(plan, *, approved_digest, sql_template):
    """The caller supplies out-of-band review; this function grants no authority.

    Reconstruct again immediately before any future apply. SQL is for this dedicated
    development target only, and must never be treated as an arbitrary DB adapter.
    """
    if approved_digest != plan_digest(plan):
        raise ValueError('EXACT_REVIEWED_PLAN_REQUIRED')
    return ('\\set plan ' + psql_literal(canonical(plan).decode('utf-8')) + '\n'
            + '\\set approved_plan_sha256 ' + psql_literal(approved_digest) + '\n' + sql_template)
