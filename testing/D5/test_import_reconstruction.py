# SPDX-License-Identifier: GPL-3.0-only
"""Synthetic independent-input tests; no private samples, filesystem or network."""
from copy import deepcopy
import hashlib
from html import escape
import json
import unittest
import uuid
from testing.D5.import_contract import plane_mirror, requirement_key
from testing.D5.import_reconstruction import canonical, envelope, reconstruct_candidate, validate_candidate
from testing.D5.source_locator import decode_locator


def identity(number):
    return str(uuid.UUID(int=number, version=4))


def fixture():
    target = {'base_url':'https://plane.example.invalid/', 'workspace_slug':'test',
              'project_id':identity(30), 'backlog_state_id':identity(31), 'read_only':True}
    namespace = json.dumps({k:target[k].rstrip('/') if k == 'base_url' else target[k]
                            for k in ['base_url','workspace_slug','project_id']},
                           sort_keys=True, separators=(',', ':'))
    refs = ['A:1','A:2','A:3','B:1','B:2','B:3']
    ledger = {'proposal_id':identity(1), 'project':{'id':identity(2), 'status_candidate':'PAUSED'},
              'documents':dict(zip(['A','B','ATTRIBUTE_CONTEXT'],map(identity,[3,4,5]))),
              'revisions':dict(zip(['A','B','ATTRIBUTE_CONTEXT'],map(identity,[6,7,8]))),
              'requirements':{ref:identity(n) for n,ref in enumerate(refs,10)}}
    literals = ['Hello {party}.', 'Keep separate.', 'Preserve unknown.']
    rendered = ['Hello Example.', *literals[1:]]
    captures = {'A': ('|===\n| Ref | Driver\n' + ''.join(
        '| R'+str(i)+' | '+text+'\n' for i,text in enumerate(literals,1))+'|===\n').encode(),
        'B': ('<table><tr><th>Ref</th><th>Driver</th></tr>'+''.join(
            '<tr><td>R'+str(i)+'</td><td>'+escape(text)+'</td></tr>'
            for i,text in enumerate(rendered,1))+'</table>').encode(),
        'ATTRIBUTE_CONTEXT': b'// literal context\n:party: Example\n'}
    sources = {}
    for label, blob in captures.items():
        pin = hashlib.sha256(blob).hexdigest()
        sources[label] = {'document_id_candidate':ledger['documents'][label],
            'revision_id_candidate':ledger['revisions'][label], 'capture_sha256':pin,
            'source_uri_candidate':'gdrive:file:synthetic-'+label,
            'content_ref_candidate':'urn:d5:i389:capture:sha256:'+pin,
            'private_capture_file':'NEVER_OPEN_THIS_PATH'}
    entries = []
    for index,ref in enumerate(refs):
        label = ref[0]; n = index % 3; title = rendered[n]
        entries.append({'entry_ref':ref,
            'source_literal':literals[n] if label == 'A' else title,
            'context_normalized_title':title, 'source_basis':deepcopy(sources[label]),
            'd2_candidate':{'requirement_key_candidate':requirement_key(ledger['documents'][label], 'R'+str(n+1))},
            'plane_candidate':plane_mirror(ledger['requirements'][ref], title,
                sources[label]['source_uri_candidate'], target['backlog_state_id'], namespace),
            'merge_with_other_source':False})
    basis = {'schema':'d5.i389.requirement-import-contract.candidate.v1',
        'identity_ledger':ledger, 'entries':entries, 'source_documents_and_revisions_candidate':sources,
        'attribute_resolution':{}, 'import_semantics':{'schema_and_handler_implemented':False},
        'mandatory_preflight':['CATALOG_AND_REMOTE_PROOFS_PENDING'], 'write_permitted':False,
        'D2_catalog_checked':False, 'Plane_read_only':True, 'PJC115_R2_enabled':False,
        'D5_closed':False, 'sql_command':None, 'http_request':None}
    raw = canonical(envelope(basis))
    return raw, hashlib.sha256(raw).hexdigest(), captures, target, 'party'


class ReconstructionBoundary(unittest.TestCase):
    def setUp(self):
        self.inputs = fixture()
        self.expected = reconstruct_candidate(*self.inputs)

    def validate(self, candidate):
        return validate_candidate(canonical(envelope(candidate)), *self.inputs)

    def test_candidate_reconstructs_seven_text_locators_without_admission(self):
        result = self.validate(self.expected)
        self.assertEqual(result, {'status':'RECONSTRUCTED_NOT_ADMITTED','entries':6,'write_permitted':False})
        links = [link for x in self.expected['entries'] for link in x['d2_candidate']['source_links_candidate']]
        self.assertEqual(len(links), 7)
        for link in links: decode_locator(link['source_locator'])
        old = json.loads(self.inputs[0])['manifest']
        self.assertEqual(self.expected['identity_ledger'], old['identity_ledger'])
        self.assertEqual(reconstruct_candidate(*self.inputs), self.expected)

    def test_resealed_single_field_mutations_are_rejected(self):
        changes = [(['entries',0,'source_literal'],'Changed'),
                   (['entries',0,'d2_candidate','title_candidate'],'Changed'),
                   (['entries',0,'plane_candidate','fields_candidate','description_html'],'Changed'),
                   (['entries',0,'plane_candidate','fields_candidate','external_id'],identity(90)),
                   (['entries',0,'plane_candidate','fields_candidate','state'],identity(91)),
                   (['identity_ledger','project','status_candidate'],'ACTIVE'),
                   (['mandatory_preflight'],[]), (['write_permitted'],True), (['entries'],None),
                   (['profile_contract','attribute_context'],'TRUST_CANDIDATE')]
        for path,value in changes:
            with self.subTest(path=path):
                candidate = deepcopy(self.expected); node = candidate
                for key in path[:-1]: node = node[key]
                node[path[-1]] = value
                with self.assertRaises(ValueError): self.validate(candidate)

    def test_consistently_forged_title_and_plane_fields_still_fail_source_reconstruction(self):
        candidate = deepcopy(self.expected); entry = candidate['entries'][0]
        entry['context_normalized_title'] = entry['d2_candidate']['title_candidate'] = 'Consistent forgery'
        old = entry['plane_candidate']
        entry['plane_candidate'] = plane_mirror(old['internal_id'], 'Consistent forgery',
            entry['source_basis']['source_uri_candidate'], old['fields_candidate']['state'], old['external_namespace'])
        with self.assertRaises(ValueError): self.validate(candidate)

    def test_changed_capture_or_independent_target_is_rejected(self):
        for mode in ['capture','state','namespace']:
            with self.subTest(mode=mode):
                args = list(deepcopy(self.inputs))
                if mode == 'capture': args[2]['A'] += b'changed'
                elif mode == 'state': args[3]['backlog_state_id'] = identity(80)
                else: args[3]['workspace_slug'] = 'another-target'
                with self.assertRaises(ValueError): reconstruct_candidate(*args)

    def test_resealed_basis_cannot_replace_independent_basis_pin(self):
        args = list(self.inputs); changed = json.loads(args[0])['manifest']
        changed['identity_ledger']['project']['status_candidate'] = 'ACTIVE'
        args[0] = canonical(envelope(changed))
        with self.assertRaises(ValueError): reconstruct_candidate(*args)

    def test_noncanonical_or_object_locators_cannot_pass_even_resealed(self):
        for mode in ['object','whitespace']:
            with self.subTest(mode=mode):
                candidate = deepcopy(self.expected)
                link = candidate['entries'][0]['d2_candidate']['source_links_candidate'][0]
                link['source_locator'] = json.loads(link['source_locator']) if mode == 'object' else link['source_locator']+'\n'
                with self.assertRaises(ValueError): self.validate(candidate)

    def test_four_review_context_cases_fail_even_if_new_context_is_independently_pinned(self):
        cases = [':party: Example\n:party!:\n', ':party: Example\n:!party:\n',
                 '////\n:party: Example\n////\n', 'ifdef::absent[]\n:party: Example\nendif::[]\n']
        for context in cases:
            with self.subTest(context=context):
                args = list(deepcopy(self.inputs)); args[2]['ATTRIBUTE_CONTEXT'] = context.encode()
                basis = json.loads(args[0])['manifest']; pin = hashlib.sha256(context.encode()).hexdigest()
                source = basis['source_documents_and_revisions_candidate']['ATTRIBUTE_CONTEXT']
                source['capture_sha256'] = pin; source['content_ref_candidate'] = 'urn:d5:i389:capture:sha256:'+pin
                args[0] = canonical(envelope(basis)); args[1] = hashlib.sha256(args[0]).hexdigest()
                with self.assertRaises(ValueError): reconstruct_candidate(*args)

    def test_duplicate_envelope_keys_or_bad_digest_are_rejected(self):
        raw = canonical(envelope(self.expected))
        for value in [raw[:-1]+b',"manifest_sha256":"duplicate"}',
                      canonical({'manifest':self.expected,'manifest_sha256':'0'*64})]:
            with self.subTest(value=value[-80:]):
                with self.assertRaises(ValueError): validate_candidate(value, *self.inputs)

    def test_i392_residual_contexts_fail_with_independently_repinned_inputs(self):
        from pathlib import Path
        path = Path(__file__).resolve().parents[2] / 'docs/validation/D5-I392-candidate-02-review.json'
        cases = json.loads(path.read_text())['residual_context_characterization']
        self.assertEqual(len(cases), 3)
        for case in cases:
            with self.subTest(case=case['id']):
                args = list(deepcopy(self.inputs)); blob = case['context'].encode()
                args[2]['ATTRIBUTE_CONTEXT'] = blob
                basis = json.loads(args[0])['manifest']; pin = hashlib.sha256(blob).hexdigest()
                source = basis['source_documents_and_revisions_candidate']['ATTRIBUTE_CONTEXT']
                source['capture_sha256'] = pin
                source['content_ref_candidate'] = 'urn:d5:i389:capture:sha256:' + pin
                args[0] = canonical(envelope(basis)); args[1] = hashlib.sha256(args[0]).hexdigest()
                with self.assertRaises(ValueError): reconstruct_candidate(*args)

    def test_candidate_02_schema_is_not_implicitly_accepted_as_revision_03(self):
        self.assertEqual(self.expected['schema'], 'd5.i393.requirement-import-contract.candidate-03.v1')
        candidate = deepcopy(self.expected)
        candidate['schema'] = 'd5.i391.requirement-import-contract.candidate-02.v1'
        candidate['status'] = 'CONCRETE_CANDIDATE_02_NOT_ADMITTED'
        with self.assertRaises(ValueError): self.validate(candidate)

    def test_context_is_checked_even_when_no_selected_row_references_it(self):
        from pathlib import Path
        path = Path(__file__).resolve().parents[2] / 'docs/validation/D5-I392-candidate-02-review.json'
        for case in json.loads(path.read_text())['residual_context_characterization']:
            with self.subTest(case=case['id']):
                args = list(deepcopy(self.inputs))
                args[2]['A'] = args[2]['A'].replace(b'{party}', b'Example')
                args[2]['ATTRIBUTE_CONTEXT'] = case['context'].encode()
                basis = json.loads(args[0])['manifest']
                for label in ['A', 'ATTRIBUTE_CONTEXT']:
                    source = basis['source_documents_and_revisions_candidate'][label]
                    pin = hashlib.sha256(args[2][label]).hexdigest()
                    source['capture_sha256'] = pin
                    source['content_ref_candidate'] = 'urn:d5:i389:capture:sha256:' + pin
                args[0] = canonical(envelope(basis)); args[1] = hashlib.sha256(args[0]).hexdigest()
                with self.assertRaises(ValueError): reconstruct_candidate(*args)
