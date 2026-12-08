# SPDX-License-Identifier: GPL-3.0-only
"""Offline verdicts for bounded synthetic provider probes; never dispatch work."""
import json


def _unique_object(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError('duplicate JSON key')
        value[key] = item
    return value


def _reject_constant(_):
    raise ValueError('nonstandard JSON constant')


def classify_extraction(record, expected):
    """Keep unknown transport outcomes separate from failed or valid responses.

    expected is the independently authored synthetic fixture, never model output.
    PASS is scoped to that fixture and cannot admit a provider or activate tasks.
    """
    if record.get('outcome') in (
        'DISPATCH_STARTED_OUTCOME_UNKNOWN',
        'TRANSPORT_ERROR_EXECUTION_AND_USAGE_UNKNOWN',
        'RESPONSE_CAP_EXCEEDED_OUTCOME_UNKNOWN',
    ):
        return 'UNKNOWN'
    if (record.get('outcome') != 'HTTP_JSON_RESPONSE'
            or record.get('http_status') != 200
            or record.get('returned_model_matches_requested') is not True
            or record.get('finish_reason') != 'stop'):
        return 'FAIL'
    content = record.get('synthetic_response_content')
    if not isinstance(content, str) or not content.strip():
        return 'FAIL'
    try:
        value = json.loads(content, object_pairs_hook=_unique_object,
                           parse_constant=_reject_constant)
    except (ValueError, TypeError):
        return 'FAIL'
    # Compare canonical JSON to preserve distinctions such as false vs 0.
    return 'PASS' if json.dumps(value, sort_keys=True) == json.dumps(
        expected, sort_keys=True) else 'FAIL'
