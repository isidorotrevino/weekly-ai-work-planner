# SPDX-License-Identifier: GPL-3.0-only
"""Private review packets only. No transport, D2 writes or provider admission."""
from copy import deepcopy
import re
from testing.D5.litellm_validation import classify_extraction


def build_review_packet(samples, *, plane_project_verified, plane_read_only):
    """Use independently derived source expectations, never unverified model text.

    Namespaces belong to this observed capture; they are not persistent task IDs.
    A model PASS and a reachable Plane target cannot authorize an external effect.
    """
    if plane_read_only is not True:
        raise ValueError('READ_ONLY_REQUIRED')
    if type(samples) is not list or not 1 <= len(samples) <= 16:
        raise ValueError('INVALID_SAMPLE_COUNT')
    candidates, namespaces = [], set()
    for sample in samples:
        namespace = sample['source_namespace']
        pin = sample['capture_sha256']
        if (type(namespace) is not str or not re.fullmatch(r'[A-Za-z0-9_-]{1,64}', namespace)
                or namespace in namespaces):
            raise ValueError('INVALID_OR_DUPLICATE_NAMESPACE')
        namespaces.add(namespace)
        if type(pin) is not str or not re.fullmatch(r'[a-f0-9]{64}', pin):
            raise ValueError('INVALID_CAPTURE_PIN')
        expected = sample['expected']
        if classify_extraction(sample['record'], expected) != 'PASS':
            raise ValueError('EXTRACTION_NOT_VALIDATED')
        if (type(expected) is not dict or set(expected) != {'requirements', 'quota_tokens'}
                or expected['quota_tokens'] is not None
                or type(expected['requirements']) is not list
                or not 1 <= len(expected['requirements']) <= 100):
            raise ValueError('INVALID_EXPECTED_REQUIREMENTS')
        seen = set()
        for item in expected['requirements']:
            if (type(item) is not dict or set(item) != {'source_id', 'text', 'depends_on'}
                    or type(item['source_id']) is not str
                    or not re.fullmatch(r'[A-Za-z0-9_-]{1,64}', item['source_id'])
                    or item['source_id'] in seen
                    or type(item['text']) is not str or not 1 <= len(item['text']) <= 8192
                    or item['depends_on'] is not None):
                raise ValueError('INVALID_REQUIREMENT_OR_INFERRED_DEPENDENCY')
            seen.add(item['source_id'])
            candidates.append(dict(source_namespace=namespace, capture_sha256=pin,
                                   **deepcopy(item)))
    return {
        'schema': 'd5.i387.private-review-packet.v1',
        'state': 'REVIEW_ONLY_NOT_ADMITTED',
        'candidates': candidates,
        'plane_project_verified': plane_project_verified is True,
        'plane_read_only': True,
        'external_write_permitted': False,
        'D2_write_permitted': False,
        'quota_tokens': None,
        'pending': ['FORMAT_PROFILE_REVIEW', 'CONTENT_AND_D2_REVIEW',
                    'PLANE_WRITE_SCOPE_AND_REMOTE_CAPABILITIES'],
    }
