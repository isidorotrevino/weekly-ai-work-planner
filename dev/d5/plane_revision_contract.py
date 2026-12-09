# SPDX-License-Identifier: GPL-3.0-only
"""PCC407-02 offline token core, not a Plane adapter or dispatch permission.

The future server must supply a consistent aggregate snapshot and increment its
revision for every relevant write. This module cannot enforce either property.
The result is an application token, deliberately not an HTTP ETag.
"""
from datetime import date
import hashlib
import json
from uuid import UUID

FIELDS = frozenset({'name', 'description_html', 'state', 'priority', 'parent',
                    'type', 'start_date', 'target_date', 'labels', 'assignees',
                    'archived', 'deleted'})
CONTRACT = 'PCC407-SERVER-TX-02'


def identifier(value):
    if not isinstance(value, str) or str(UUID(value)) != value:
        raise ValueError('canonical UUID required')
    return value


def canonical(value):
    """Strict UTF-8 JSON with literal Unicode; preserve all array/text order."""
    def valid(item):
        if item is None or type(item) in (str, bool, int):
            return
        if type(item) is list:
            for child in item:
                valid(child)
            return
        if type(item) is dict and all(type(k) is str for k in item):
            for child in item.values():
                valid(child)
            return
        raise ValueError('unsupported canonical JSON type')
    valid(value)
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':'), allow_nan=False).encode('utf-8')


def parse_request_json(raw):
    """Reject duplicate keys at every depth, including rejected domain payloads."""
    if type(raw) is bytes:
        raw = raw.decode('utf-8', errors='strict')
    if type(raw) is not str:
        raise ValueError('UTF-8 request text required')
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('duplicate JSON key')
            result[key] = value
        return result

    def forbidden(_):
        raise ValueError('floats and nonfinite numbers are excluded')

    value = json.loads(raw, object_pairs_hook=pairs, parse_float=forbidden,
                       parse_constant=forbidden)
    canonical(value)
    return value


def projection(workspace, project, remote_id, revision, fields):
    if type(revision) is not int or not 1 <= revision <= 9223372036854775807:
        raise ValueError('positive non-wrapping BIGINT revision required')
    if type(fields) is not dict or set(fields) != FIELDS:
        raise ValueError('exact snapshot field schema required')
    result = dict(fields)
    for key in ('name', 'description_html'):
        if type(result[key]) is not str:
            raise ValueError('literal text required')
    identifier(result['state'])
    for key in ('parent', 'type'):
        if result[key] is not None:
            identifier(result[key])
    if result['priority'] not in ('none', 'urgent', 'high', 'medium', 'low'):
        raise ValueError('unknown priority')
    for key in ('start_date', 'target_date'):
        value = result[key]
        if value is not None:
            if type(value) is not str or date.fromisoformat(value).isoformat() != value:
                raise ValueError('ISO calendar date or null required')
    for key in ('labels', 'assignees'):
        values = result[key]
        if type(values) is not list:
            raise ValueError('relation ID list required')
        checked = [identifier(item) for item in values]
        if len(set(checked)) != len(checked):
            raise ValueError('duplicate relation identity')
        result[key] = sorted(checked)
    for key in ('archived', 'deleted'):
        if type(result[key]) is not bool:
            raise ValueError('explicit lifecycle boolean required')
    return {'contract': CONTRACT, 'workspace': identifier(workspace),
            'project': identifier(project), 'remote_id': identifier(remote_id),
            'revision': revision, 'fields': result}


def token(workspace, project, remote_id, revision, fields):
    value = projection(workspace, project, remote_id, revision, fields)
    return 'pcc407-02.' + hashlib.sha256(canonical(value)).hexdigest()
