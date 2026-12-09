# SPDX-License-Identifier: GPL-3.0-only
"""Classify a literal response transformation; never rewrite import payloads.

This is diagnostic evidence, not a sanitizer or semantic HTML comparator.
Only byte-for-byte strings or one exact, attribute-free outer div qualify.
"""


def classify(submitted, observed):
    if not isinstance(submitted, str) or not isinstance(observed, str):
        return 'UNVERIFIED'
    if not submitted:
        return 'UNVERIFIED'
    if observed == submitted:
        return 'EXACT'
    if observed == '<div>' + submitted + '</div>':
        return 'SINGLE_LITERAL_DIV_WRAPPER'
    return 'UNVERIFIED'
