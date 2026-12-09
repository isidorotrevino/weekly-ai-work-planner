# SPDX-License-Identifier: GPL-3.0-only
"""Fixture transport guards with synthetic inputs; no HTTP or credentials."""
from copy import deepcopy
from types import SimpleNamespace
from pathlib import Path
import unittest
from dev.d5.plane_fixture_probe import Guard, BoundedResponse, ProbeFailure, SOURCE, run
from testing.D5.test_import_reconstruction import identity


def plan():
    return {'target':{'base_url':'https://plane.example.invalid','workspace_slug':'test',
                      'project_id':identity(1),'backlog_state_id':identity(2)},
            'body':{'name':'d5-fixture: I405 synthetic','description_html':'<p>Synthetic only</p>',
                    'state':identity(2),'external_source':SOURCE,'external_id':'i405-synthetic'},
            'excluded_product_external_ids':[identity(9)],'product_dispatch_permitted':False}


class FixtureBoundary(unittest.TestCase):
    def test_unapproved_fixture_exception_is_rejected_before_credentials_or_network(self):
        with self.assertRaises(ProbeFailure):
            run(plan(),{}, {},Path('MUST_NOT_OPEN'))

    def test_only_two_exact_fixture_POSTs_are_allowed(self):
        p=plan();guard=Guard(p)
        guard.authorize('POST',guard.collection,p['body'])
        guard.authorize('POST',guard.collection,deepcopy(p['body']))
        with self.assertRaises(ProbeFailure):guard.authorize('POST',guard.collection,p['body'])
        self.assertEqual(guard.counts['POST'],2)

    def test_wrong_namespace_changed_payload_and_mutating_methods_are_blocked(self):
        for case in ['host','project','payload','PATCH','DELETE']:
            with self.subTest(case=case):
                p=plan();guard=Guard(p);body=deepcopy(p['body']);url=guard.collection;method='POST'
                if case=='host':url=url.replace('plane.example.invalid','other.example.invalid')
                elif case=='project':url=url.replace(identity(1),identity(8))
                elif case=='payload':body['external_source']='product'
                else:method=case
                with self.assertRaises(ProbeFailure):guard.authorize(method,url,body)
                self.assertEqual(guard.counts['POST'],0)

    def test_product_identity_and_extra_payload_fields_are_rejected(self):
        for case in ['product_id','extra_field']:
            p=plan()
            if case=='product_id':p['excluded_product_external_ids'].append(p['body']['external_id'])
            else:p['body']['assignees']=[]
            with self.subTest(case=case):
                with self.assertRaises(ProbeFailure):Guard(p)

    def test_readback_requires_owned_confirmed_identity(self):
        p=plan();guard=Guard(p);url=guard.collection+identity(3)+'/'
        with self.assertRaises(ProbeFailure):guard.authorize('GET',url,None)
        guard.register_created(dict(p['body'],id=identity(3),project=identity(1)))
        guard.authorize('GET',url,None)
        with self.assertRaises(ProbeFailure):guard.register_created(dict(p['body'],id=identity(4),project=identity(8)))

    def test_unrelated_collection_search_is_rejected(self):
        guard=Guard(plan())
        with self.assertRaises(ProbeFailure):guard.authorize('GET',guard.collection+'?search=anything',None)

    def test_unbounded_or_credential_echo_response_is_suppressed(self):
        for data in [b'x'*262145,b'credential-echo']:
            response=SimpleNamespace(read=lambda n, data=data:data[:n])
            with self.subTest(size=len(data)):
                with self.assertRaises(ProbeFailure):BoundedResponse(response,{},'credential-echo').read()

    def test_response_is_journaled_after_bounded_capture(self):
        recorded=[];record={};response=SimpleNamespace(read=lambda n:b'{"ok":true}')
        self.assertEqual(BoundedResponse(response,record,'not-present',recorded.append).read(),b'{"ok":true}')
        self.assertEqual(recorded[0]['response_json'],{'ok':True})


if __name__ == '__main__':unittest.main()
