# SPDX-License-Identifier: GPL-3.0-only
"""Pure helpers for a candidate REQUIREMENT import contract; no transport/SQL."""
import hashlib
from html import escape
import json
import re
import uuid


def _uuid(value):
    if type(value) is not str or str(uuid.UUID(value)) != value or uuid.UUID(value).int == 0:
        raise ValueError('CANONICAL_NONZERO_UUID_REQUIRED')
    return value


def literal_attribute_value(context, name):
    """Validate the entire flat context and select an already canonical name."""
    if (type(context) is not str or type(name) is not str
            or not re.fullmatch(r'[a-z0-9_][a-z0-9_-]{0,63}', name)
            or len(context) > 65536 or '\x00' in context):
        raise ValueError('INVALID_ATTRIBUTE_INPUT')
    declarations = {}
    for line in context.splitlines():
        if not line.strip():
            continue
        if line.startswith('//') and not line.startswith('////'):
            continue
        match = re.fullmatch(r':([a-z0-9_][a-z0-9_-]{0,63}):[ \t]*(.*)', line)
        if (match is None or match[1] in declarations
                or re.search(r'[{}\r\n\x00]', match[2])
                or match[2].rstrip(' \t').endswith('\\')):
            raise ValueError('UNSUPPORTED_ATTRIBUTE_CONTEXT')
        declarations[match[1]] = match[2]
    if name not in declarations or not declarations[name].strip():
        raise ValueError('UNIQUE_LITERAL_ATTRIBUTE_REQUIRED')
    return declarations[name]


def resolve_literal_attribute(text, context, name):
    """Resolve one declaration in a closed flat context, without an interpreter."""
    if type(text) is not str or len(text) > 8192 or '\x00' in text:
        raise ValueError('INVALID_ATTRIBUTE_INPUT')
    value = literal_attribute_value(context, name)
    if '{' + name + '}' not in text:
        raise ValueError('ATTRIBUTE_NOT_REFERENCED')
    resolved = text.replace('{' + name + '}', value)
    if re.search(r'\{[^{}]+\}', resolved):
        raise ValueError('OTHER_ATTRIBUTES_UNRESOLVED')
    return resolved


def requirement_key(document_id, source_id):
    """Source-qualified key independent of capture/revision and source position."""
    _uuid(document_id)
    if type(source_id) is not str or not re.fullmatch(r'[A-Za-z0-9_-]{1,64}', source_id):
        raise ValueError('EXPLICIT_SOURCE_ID_REQUIRED')
    return document_id + ':' + source_id


def plane_mirror(requirement_id, title, source_uri, backlog_state_id, external_namespace):
    """A descriptive work-item mirror, never a D2 task or execution authority.

    The correlation marker is an application convention, not a remote uniqueness
    guarantee. Callers must still prove remote conditions and reconcile UNKNOWN.
    """
    _uuid(requirement_id); _uuid(backlog_state_id)
    if (type(title) is not str or not title or '\x00' in title
            or type(source_uri) is not str or not source_uri
            or type(external_namespace) is not str or not external_namespace):
        raise ValueError('INVALID_MIRROR_INPUT')
    name = '[REQ] ' + title
    if len(name) > 255:
        raise ValueError('TITLE_TOO_LONG_NO_SILENT_TRUNCATION')
    identity = {'provider':'PLANE', 'external_namespace':external_namespace,
                'internal_type':'REQUIREMENT', 'internal_id':requirement_id,
                'external_type':'WORK_ITEM'}
    correlation = hashlib.sha256(json.dumps(identity, sort_keys=True,
                                separators=(',', ':')).encode()).hexdigest()
    body = ('<p>Descriptive D2 requirement mirror; no task execution authorized.</p>'
            '<p>' + escape(title) + '</p><p>Source: ' + escape(source_uri)
            + '</p><p>D2 requirement: ' + requirement_id
            + '</p><p>Correlation: ' + correlation + '</p>')
    return dict(identity, fields_candidate={'name':name, 'description_html':body,
                'state':backlog_state_id, 'external_source':'weekly-ai-work-planner',
                'external_id':requirement_id}, correlation_key=correlation,
                native_correlation_support='DOCUMENTED_NOT_DEPLOYED_VERIFIED',
                remote_deduplication_proven=False, write_permitted=False,
                http_request=None)
