#!/usr/bin/env python3
"""Own documentary source checks only. No historical auditor or component execution."""
import copy
import hashlib
import io
import json
from pathlib import Path
import runpy
import subprocess

ROOT=Path(__file__).resolve().parents[2]
CFG={'increment': 380,
 'prep': 379,
 'unit': 'FINAL-DOCUMENTARY-HANDOFF',
 'kind': 'FINAL-DOCUMENTARY-HANDOFF',
 'mode': 'review',
 'base': '1609d8504d2d9a10f5750e1d9628f211f266e885',
 'subject_base': 'd95ec025adbe80502161cd643be4d1e26435e76c',
 'plan': 'docs/validation/D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE.json',
 'handoff': 'docs/validation/D5-I345-IPD01-IPD12-CONSOLIDATED-EVIDENCE-HANDOFF-CANDIDATE.json',
 'plan223': 'docs/validation/D5-I223-PRELAUNCH-RESOURCE-CLOSURE-PLAN.json',
 'plan251': 'docs/validation/D5-I251-GENUINE-EVIDENCE-ACQUISITION-PLAN.json',
 'binding_pairs': [('docs/validation/D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE-CANDIDATE.json',
                    'docs/validation/D5-I350-I349-documentary-review.json'),
                   ('docs/validation/D5-I351-IPD02-OPERATOR-AUTHORITY-EVIDENCE-CANDIDATE.json',
                    'docs/validation/D5-I352-I351-documentary-review.json'),
                   ('docs/validation/D5-I353-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json',
                    'docs/validation/D5-I354-I353-documentary-review.json'),
                   ('docs/validation/D5-I355-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json',
                    'docs/validation/D5-I356-I355-documentary-review.json'),
                   ('docs/validation/D5-I357-IPD05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE.json',
                    'docs/validation/D5-I358-I357-documentary-review.json'),
                   ('docs/validation/D5-I359-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json',
                    'docs/validation/D5-I360-I359-documentary-review.json'),
                   ('docs/validation/D5-I361-IPD07-VALIDITY-EVIDENCE-CANDIDATE.json',
                    'docs/validation/D5-I362-I361-documentary-review.json'),
                   ('docs/validation/D5-I363-IPD08-DENIALS-EVIDENCE-CANDIDATE.json',
                    'docs/validation/D5-I364-I363-documentary-review.json'),
                   ('docs/validation/D5-I365-IPD09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE.json',
                    'docs/validation/D5-I366-I365-documentary-review.json'),
                   ('docs/validation/D5-I367-IPD10-CHANGE-CONTROL-EVIDENCE-CANDIDATE.json',
                    'docs/validation/D5-I368-I367-documentary-review.json'),
                   ('docs/validation/D5-I369-IPD11-OUTCOME-TRACE-EVIDENCE-CANDIDATE.json',
                    'docs/validation/D5-I370-I369-documentary-review.json'),
                   ('docs/validation/D5-I371-IPD12-MISSING-BINDINGS-EVIDENCE-CANDIDATE.json',
                    'docs/validation/D5-I372-I371-documentary-review.json')],
 'sources': ['docs/validation/D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN-CANDIDATE.json',
             'docs/validation/D5-I345-IPD01-IPD12-CONSOLIDATED-EVIDENCE-HANDOFF-CANDIDATE.json',
             'docs/validation/D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE-CANDIDATE.json',
             'docs/validation/D5-I350-I349-documentary-review.json',
             'docs/validation/D5-I351-IPD02-OPERATOR-AUTHORITY-EVIDENCE-CANDIDATE.json',
             'docs/validation/D5-I352-I351-documentary-review.json',
             'docs/validation/D5-I353-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json',
             'docs/validation/D5-I354-I353-documentary-review.json',
             'docs/validation/D5-I355-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json',
             'docs/validation/D5-I356-I355-documentary-review.json',
             'docs/validation/D5-I357-IPD05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE.json',
             'docs/validation/D5-I358-I357-documentary-review.json',
             'docs/validation/D5-I359-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json',
             'docs/validation/D5-I360-I359-documentary-review.json',
             'docs/validation/D5-I361-IPD07-VALIDITY-EVIDENCE-CANDIDATE.json',
             'docs/validation/D5-I362-I361-documentary-review.json',
             'docs/validation/D5-I363-IPD08-DENIALS-EVIDENCE-CANDIDATE.json',
             'docs/validation/D5-I364-I363-documentary-review.json',
             'docs/validation/D5-I365-IPD09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE.json',
             'docs/validation/D5-I366-I365-documentary-review.json',
             'docs/validation/D5-I367-IPD10-CHANGE-CONTROL-EVIDENCE-CANDIDATE.json',
             'docs/validation/D5-I368-I367-documentary-review.json',
             'docs/validation/D5-I369-IPD11-OUTCOME-TRACE-EVIDENCE-CANDIDATE.json',
             'docs/validation/D5-I370-I369-documentary-review.json',
             'docs/validation/D5-I371-IPD12-MISSING-BINDINGS-EVIDENCE-CANDIDATE.json',
             'docs/validation/D5-I372-I371-documentary-review.json',
             'docs/validation/D5-I223-PRELAUNCH-RESOURCE-CLOSURE-PLAN.json',
             'docs/validation/D5-I251-GENUINE-EVIDENCE-ACQUISITION-PLAN.json',
             'docs/design/D5-I373-IPD-CONSOLIDATED-HANDOFF.md',
             'docs/validation/D5-I373-IPD-CONSOLIDATED-HANDOFF-CANDIDATE.json',
             'docs/validation/D5-I373-audit.py',
             'docs/validation/D5-I373-preparation-check.json',
             'docs/validation/D5-I373-integrity.json',
             'docs/design/D5-I374-I373-IPD-CONSOLIDATED-HANDOFF-REVIEW.md',
             'docs/validation/D5-I374-I373-documentary-review.json',
             'docs/validation/D5-I374-I373-source-reconstruction.json',
             'docs/validation/D5-I374-audit.py',
             'docs/validation/D5-I374-integrity.json',
             'docs/design/D5-I375-GENUINE-EVIDENCE-GAP-MAP.md',
             'docs/validation/D5-I375-GENUINE-EVIDENCE-GAP-MAP-CANDIDATE.json',
             'docs/validation/D5-I375-audit.py',
             'docs/validation/D5-I375-preparation-check.json',
             'docs/validation/D5-I375-integrity.json',
             'docs/design/D5-I376-I375-GENUINE-EVIDENCE-GAP-MAP-REVIEW.md',
             'docs/validation/D5-I376-I375-documentary-review.json',
             'docs/validation/D5-I376-I375-source-reconstruction.json',
             'docs/validation/D5-I376-audit.py',
             'docs/validation/D5-I376-integrity.json',
             'docs/design/D5-I377-DOCUMENTARY-CLOSURE-PACKAGE.md',
             'docs/validation/D5-I377-DOCUMENTARY-CLOSURE-PACKAGE-CANDIDATE.json',
             'docs/validation/D5-I377-audit.py',
             'docs/validation/D5-I377-preparation-check.json',
             'docs/validation/D5-I377-integrity.json',
             'docs/design/D5-I378-I377-DOCUMENTARY-CLOSURE-PACKAGE-REVIEW.md',
             'docs/validation/D5-I378-I377-documentary-review.json',
             'docs/validation/D5-I378-I377-source-reconstruction.json',
             'docs/validation/D5-I378-audit.py',
             'docs/validation/D5-I378-integrity.json'],
 'manifest': {'docs/design/D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE.md': '5361bf9eb1fdefda38f4fdee90503ba00ab25176ff8933dd677e66609c55897e',
              'docs/validation/D5-I349-IPD01-ISSUER-PREEXISTING-AUTHORITY-EVIDENCE-CANDIDATE.json': 'b236aeb8cc66266c2afecbfe3a013ff60628e5ee33ef0866ca348022b4cd3e45',
              'docs/validation/D5-I349-audit.py': '569b4f974d567b60ad93f37c9d2f484df1082c242873b00fda6f9e711d275701',
              'docs/validation/D5-I349-preparation-check.json': 'd44be6c70d1029e7e37467ad1abc7cb16d140f818fa28f6dc5cd640da3ee3d66',
              'docs/validation/D5-I349-integrity.json': 'e44d1d136c0497523983558ee6335ea562a15983445d586ff18bc680f171f507',
              'docs/design/D5-I350-I349-IPD01-ISSUER-AUTHORITY-REENTRY-REVIEW.md': '435377302ab5d73cdf93923091339e7aaf7d74dc52feba6eaee90080c5e81cdf',
              'docs/validation/D5-I350-I349-documentary-review.json': '5503c69a7e4d95ab6c6ae7a43565257715d5fa0657c0376ae2f7496e2c7121aa',
              'docs/validation/D5-I350-I349-source-reconstruction.json': '32f288a5ee10104ed8101931835c0852e91a7c85a472c73590b3e02d2da0ea20',
              'docs/validation/D5-I350-audit.py': 'b4476e4c643f67fc0d36fa4270b0a2b51046bdefe80b8dcf2711cb60c5ef46bd',
              'docs/validation/D5-I350-integrity.json': '71d1d7a62c6a02936acc4bcb4f7c7f9f3a63aa942b485766d2a40eef94f755b8',
              'docs/design/D5-I351-IPD02-OPERATOR-AUTHORITY-EVIDENCE.md': '7c79b1301a5999c3759bb61fbb73bbc8d65da16e2903747f14c88c1053f73558',
              'docs/validation/D5-I351-IPD02-OPERATOR-AUTHORITY-EVIDENCE-CANDIDATE.json': '411a860d4b812e6623a77e1292ab7c045c2cea9f6fd79c72052cda4d84cfb3b7',
              'docs/validation/D5-I351-audit.py': '31ff6202300d46a3282358d75aad16f62214f6e62384114527bf292f04f68ab7',
              'docs/validation/D5-I351-preparation-check.json': 'b6abda065ded0960a10e4e42d0f4b394730e50a29c836adbd8915d786e9a42ca',
              'docs/validation/D5-I351-integrity.json': 'e7e42eb5c5f333c3fb837133297cb60ffd216fbf2ed4dc8fee84fd17781c5ff7',
              'docs/design/D5-I352-I351-IPD02-OPERATOR-ELIGIBILITY-REENTRY-REVIEW.md': '8e1cb8da7d2d8975da956be609fd02296cbc2ce3d1aeff1933971aaddc64409b',
              'docs/validation/D5-I352-I351-documentary-review.json': 'b0f57863fcf2157b1d9252dfb3780a56c46c0acca82cb219ac878f05f70dfed3',
              'docs/validation/D5-I352-I351-source-reconstruction.json': 'c706f6e10a9210b225e6c47c9960c6ef1b03446054ff6ea1778c893928fd562f',
              'docs/validation/D5-I352-audit.py': 'f92abb010c462d0746a277aab1ef30682832d3c6348a40e75d8f7d771dc02c71',
              'docs/validation/D5-I352-integrity.json': '6b794eaec74559e64a152068adce363773a002bc466c5b0673d9de9fc6477d20',
              'docs/design/D5-I353-IPD03-RECIPIENTS-CONTACT-EVIDENCE.md': '6046cd0e84375e95b5352fcc3f32cb3e75be86b1af5040e7856f8567c0b18c68',
              'docs/validation/D5-I353-IPD03-RECIPIENTS-CONTACT-EVIDENCE-CANDIDATE.json': 'beeafef8636063746f6eed487c3b24f8455b7937d56e3bf94b96336f825a38d2',
              'docs/validation/D5-I353-audit.py': 'c6a405099ca03e14c968674ff58f3b36f64d65a343b6202eb42660396167a2d7',
              'docs/validation/D5-I353-preparation-check.json': '3722c3faf6d2174327c96e520fca1ed3a8c2d4cbcfe5a3adec4c0bcafc5c41c0',
              'docs/validation/D5-I353-integrity.json': '2590790693b0d823f968d6e243df8b6be1305bfc3ec656fd6adbdb748bc6c721',
              'docs/design/D5-I354-I353-IPD03-RECIPIENTS-CONTACT-REENTRY-REVIEW.md': 'b86b01e3fdd4ea1cba6305fdf4256f966189dda7fb50a52553911cef631dc7c1',
              'docs/validation/D5-I354-I353-documentary-review.json': '2135d68ce575955670b53b01ffd36e1c9c5002c1f3b657ef0a89990a749fcbf5',
              'docs/validation/D5-I354-I353-source-reconstruction.json': '7ae099cd1ae7131b993e7da4147d76b44479f2e95453ee92b8a8c9d928ac7822',
              'docs/validation/D5-I354-audit.py': 'bf8e8466d522b355dc6391a4ce4975462ac108949083a0b06beede099bd7bee4',
              'docs/validation/D5-I354-integrity.json': 'cdbd829f08fc2a45f4e14b31831f2f4a67319f87ae9cdb0204855103d548958b',
              'docs/design/D5-I355-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE.md': '14866d617b46be73eec15b602cc6e5d5ac86c78667d3fff983dbd6289ab0e16f',
              'docs/validation/D5-I355-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE-CANDIDATE.json': '17743758c6dedc4fff415b4ed750723b340930db9545487cea775e2b8059d8a2',
              'docs/validation/D5-I355-audit.py': '42c1b89de87b54652bd082201742e248413ca73ae0ef98b538ecb2c85a2081ad',
              'docs/validation/D5-I355-preparation-check.json': 'a79d73ac35d99a4ff9439bd3f95ebf6a45a289527bc368c4ab9b55df7a246c8c',
              'docs/validation/D5-I355-integrity.json': '221e287efb72241d3c05ea70d4bdc76f34bd86405f35a455649cdb0c7d7af098',
              'docs/design/D5-I356-I355-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-REENTRY-REVIEW.md': 'c12b70415cd133b448d11a675d4033c7c5b9d516d02cdc9acfe4df47d5138f60',
              'docs/validation/D5-I356-I355-documentary-review.json': 'e9292bfc185b073ed495ab997b41814b65038cc183cb32db47aade0b92736960',
              'docs/validation/D5-I356-I355-source-reconstruction.json': 'd975590dc2700405094ce15f265786d456e187c5fa83dd05393264aeec250572',
              'docs/validation/D5-I356-audit.py': '65c32a2d942395307328b891e2b6cf118ea2a63e9b785b5ec19e779aa0ace1d7',
              'docs/validation/D5-I356-integrity.json': '11c3facbbfb6685bd336fd9f71eab30f39340dcb8ef99b7befb7497f70321ac5',
              'docs/design/D5-I357-IPD05-EXACT-PAYLOAD-EVIDENCE.md': '69102566fd307443a503eb91f7327ec2e21a35d60daeb775e32fa4af0007b528',
              'docs/validation/D5-I357-IPD05-EXACT-PAYLOAD-EVIDENCE-CANDIDATE.json': '280beb11fc4839f4495da5d5b8774fc58d9fe0358c9ac3328a68ab97c669f57a',
              'docs/validation/D5-I357-audit.py': '5d245c1275ea357914786774dbee5cf52a2df26442d4b86be266e03788c7dc02',
              'docs/validation/D5-I357-preparation-check.json': '5aed0dd59023ad2985a72035a7ff8ebc24aeaa5e06a023ba8633e0cc7c608663',
              'docs/validation/D5-I357-integrity.json': '5fe476b91c4bc1aa5d13210e83057b2f63a4faada4cdbe65c2ff9b0c5a5b57e1',
              'docs/design/D5-I358-I357-IPD05-LOCAL-INTEGRITY-GENUINE-REVIEW.md': 'a687f4fa38e66276a23f839f584f554da07bffd49cf481c842a511531b4adf76',
              'docs/validation/D5-I358-I357-documentary-review.json': 'aecd74bd92894886f367752470b0f81dcbb4b0fd07f4fcf2819336b9fad35741',
              'docs/validation/D5-I358-I357-source-reconstruction.json': '5b00916948e4d8429b4a95c2abf77e30ecec8e4c1937143404ebca047deb6ff3',
              'docs/validation/D5-I358-audit.py': 'd3f1acd7611d79d7a5a7a15bf9ce6547f15c08f8fcacf4652bfafe08ce87ca7b',
              'docs/validation/D5-I358-integrity.json': '01706081d0c951c37f04aaf728303cc0494715185f366b23237abd05b96f2709',
              'docs/design/D5-I359-IPD06-ACTION-ATTEMPT-EVIDENCE.md': 'f9318180c66c22eb644dbb14c1ff0102ec0c7b3698438f3656a853ea6db163a6',
              'docs/validation/D5-I359-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json': 'ffc8039a4822e144e95f018fe8d324d8168718fd684e3d686bc0ed9001043702',
              'docs/validation/D5-I359-audit.py': '76422ce65af96b5af93bd8f4d344bd93de4233228d535f1381e9e3b9f5449a85',
              'docs/validation/D5-I359-preparation-check.json': '17ea50b94846d6891877d9a164c5ef8be619a70c6487d417fb1e510e73a7774d',
              'docs/validation/D5-I359-integrity.json': '8649a5ac3e425c9eddf2f631fa0ad4624d7202af2fd9ede790f357f7e0a4e8c0',
              'docs/design/D5-I360-I359-IPD06-ACTION-ATTEMPT-REENTRY-REVIEW.md': 'b7be536fef54293165d40f9a0e1a6287ff3f23c32339c64b3a138268b46971a6',
              'docs/validation/D5-I360-I359-documentary-review.json': '0a75f5f6f52207e519eedbac1b822dc98ec25e683923f74ec08ae4522e50d886',
              'docs/validation/D5-I360-I359-source-reconstruction.json': '91ec4cbfcf0ecc43f3e3865fc5ba543728f81237b4f774858be8c689ad2b801f',
              'docs/validation/D5-I360-audit.py': '73b852a2f45d369cffac0e50d07f4d51b82260f72059e0afb0dfc94c35ae4839',
              'docs/validation/D5-I360-integrity.json': '5f689058623e665abb7683ef7abaca333b1635699f1921b5360c8b006329ed44',
              'docs/design/D5-I361-IPD07-VALIDITY-EVIDENCE.md': '839431fcf08a5c4af656e018b6a8ea2cb48c4868b163f96382da0e90ee1212ae',
              'docs/validation/D5-I361-IPD07-VALIDITY-EVIDENCE-CANDIDATE.json': '6eb70ef4a97d01b8ba915c630d03f0d35876d23486c575b7f420a6f91f7c95e7',
              'docs/validation/D5-I361-audit.py': '76ac0e2cef7b12bb3a2e09f4dce637b48e6d62fbab7e573e9aa837adf6d64d08',
              'docs/validation/D5-I361-preparation-check.json': '6edccd5c0bb7c7a13d8e85ec4ec17df2d897313179719a427e2db71cbb404b53',
              'docs/validation/D5-I361-integrity.json': '3e32bcbef4dc5f2b1662ce7696fe4a4304fe8de92748a13e422635432d77b046',
              'docs/design/D5-I362-I361-IPD07-WINDOW-CURRENTNESS-REVOCATION-REENTRY-REVIEW.md': '1faaa7dfd53d9208612c94a834460a2177a4e4833260180e8cd185c7a51643b8',
              'docs/validation/D5-I362-I361-documentary-review.json': '550293c0cfa7d5694752d70b379b0cbb0f3fdb70f3eb37d31f4dd99748506575',
              'docs/validation/D5-I362-I361-source-reconstruction.json': '7e58f0ae3ee09fdfbf55a16bbcdd7c46439975d69821e723ad138f565fef3bf5',
              'docs/validation/D5-I362-audit.py': 'f6d5186b067ffa3ffdea7583fe76a145309e6c7b9c8dc260ed2c518f2920cfb7',
              'docs/validation/D5-I362-integrity.json': '97560c0e93bfc0910f064224c1ae10b3cd125ca145bf3e3f1f04c246224396e8',
              'docs/design/D5-I363-IPD08-DENIALS-EVIDENCE.md': '3e9d113a6e941d931dd23e561a09031fa3d78e403f73a971caaad35b1080bfed',
              'docs/validation/D5-I363-IPD08-DENIALS-EVIDENCE-CANDIDATE.json': '54ea868ac470b2b01f932e90aa5118119886253ef22eb02073bbae9195e07e33',
              'docs/validation/D5-I363-audit.py': '9df3b0fe319f6fe97937809a6ff40be325ba65aea2633782b91932a707001d99',
              'docs/validation/D5-I363-preparation-check.json': '3ccfdba622d9838f2a7a233d8427daee2859689f9ee9b983cbdd637ad462d72a',
              'docs/validation/D5-I363-integrity.json': '9362fa8d6df4af699219f08bc57be8cc4ad7c7e3b496700be333eabd444437a2',
              'docs/design/D5-I364-I363-IPD08-DENIALS-REVIEW.md': 'b1619b4cd3810f56599315a9976c828ba464e60564c96cc91a89d476b2110014',
              'docs/validation/D5-I364-I363-documentary-review.json': 'ae16d4e319762281e7e97ca4452f14162cdc71e871c9cca158ed2c2f80177a17',
              'docs/validation/D5-I364-I363-source-reconstruction.json': '26fb00b0f1f59838b2ee9acbc44ee6b640957cab9cd3ff21f3157ebe2209fe23',
              'docs/validation/D5-I364-audit.py': '04aa4dab58e720098631aae5df1692d7a68bfd7bbccfc7abdfdaea82bd021c07',
              'docs/validation/D5-I364-integrity.json': 'f07a24a78d0746939c17319c4b3ad9b18df6d4f33778440aa0b8856dc92dfad1',
              'docs/design/D5-I365-IPD09-EXACT-JOINT-DECISION-EVIDENCE.md': 'd88ee240c29c37e846f494ff15f2524e460a87531c9e74ad2adbdacf05c3f4a5',
              'docs/validation/D5-I365-IPD09-EXACT-JOINT-DECISION-EVIDENCE-CANDIDATE.json': '4804fe0f7f295818687dc2a4a3f257198f5ddc5b746210992aa53353743d3018',
              'docs/validation/D5-I365-audit.py': '1533808988c15c21f2c35f1cc7d55231dd97bcb73956c5e652381d7fd12d4781',
              'docs/validation/D5-I365-preparation-check.json': 'f0cf2a0c87a1459139b1553581d02784ea6f2c34a4138bde225597a0970be016',
              'docs/validation/D5-I365-integrity.json': '93645897f0d7a7aaf19a3c71c517d7761544be13c7085666a55d5659d16e89ed',
              'docs/design/D5-I366-I365-IPD09-EXACT-JOINT-DECISION-REVIEW.md': '015ed26d5f0b28e484c54b72489e739920ed731c7af968e51099e824ef434ab6',
              'docs/validation/D5-I366-I365-documentary-review.json': '9f37092c292891294cc35a6aac07f300e7470ea3038abb9ef1de9d975710d3c6',
              'docs/validation/D5-I366-I365-source-reconstruction.json': '0994dd57a6c07ee48a5b1534c277283b778cbec1f87a28a38068122405800c35',
              'docs/validation/D5-I366-audit.py': 'bf63037680e4bc9477e52920b58867381d51915c855e0a5bb85d35efa074f2b6',
              'docs/validation/D5-I366-integrity.json': 'df2b187875699cc5b9c6f89386a20647137ca48357d246cd4c0d9538ba3512bb',
              'docs/design/D5-I367-IPD10-CHANGE-CONTROL-EVIDENCE.md': 'd62bcc96d81bb80ace6c341ca94eb24718edef840475357b6a86fa3aed0e0a12',
              'docs/validation/D5-I367-IPD10-CHANGE-CONTROL-EVIDENCE-CANDIDATE.json': '740db3c832561ecf668c90a8b8f815c319a78d6fff319104c837fc7fdd2bc684',
              'docs/validation/D5-I367-audit.py': '2da49bca8846653e50a761b1d6f8cb935a177df0bf11f9fdb471d6fc8f2ae1ca',
              'docs/validation/D5-I367-preparation-check.json': '5b96e84d22736c22f9d2f8b9eb6f7fe910a83c6e0f63602c10a1abaa7466e214',
              'docs/validation/D5-I367-integrity.json': 'b0bd0d5e5d3620fb90c05b6d7a3a1c065d5c1328c8cdd7fbe3512bf27716df48',
              'docs/design/D5-I368-I367-IPD10-CHANGE-CONTROL-REVIEW.md': 'a01d71f544e89411a06885b476627dc4eefd55d65c064a51b592f51f5b7ca318',
              'docs/validation/D5-I368-I367-documentary-review.json': 'a99fd425b073f6bec80d981bd510fe2c8a867de7f5b2206755e7bccdade6b772',
              'docs/validation/D5-I368-I367-source-reconstruction.json': 'ec05b6b784ff19c78eafd326f2620c831d8a71f64cc5d35da450fa4028f3e26a',
              'docs/validation/D5-I368-audit.py': '477dbc25da8cf230fe538abf2dac9147faec381a1de30f02957298bd6409179e',
              'docs/validation/D5-I368-integrity.json': '0e32d08bb839bf30e7ac22cd5a2718b272e141ce1e119dd459c529d6039a27bd',
              'docs/design/D5-I369-IPD11-OUTCOME-TRACE-EVIDENCE.md': 'b8888d7ade0100da47e383b5eb5a0f6d6fad539e431fa86d089065e1588ce6f7',
              'docs/validation/D5-I369-IPD11-OUTCOME-TRACE-EVIDENCE-CANDIDATE.json': '40c0f23249cf652d3af457986bf74c951ac9f5986a2d270727d18c605e9d229a',
              'docs/validation/D5-I369-audit.py': '53772374913392aa74860f4ae24b6da16f8bce42407524967e5fc47aec5de764',
              'docs/validation/D5-I369-preparation-check.json': 'ae9fda742353753725017c55b090e80bab9101159a87f5413a96df0addc56e85',
              'docs/validation/D5-I369-integrity.json': '5f68c6fd1c243ac7a30516cd297938a6b20964d5baf06362b10b0e7b637e4d19',
              'docs/design/D5-I370-I369-IPD11-OUTCOME-TRACE-REVIEW.md': '899a59f772a45d36841e3e04115399e631bb2169a9a7c32435004e6f47aa356e',
              'docs/validation/D5-I370-I369-documentary-review.json': 'c48b97087b50d3f266b8e116ad56048b5021285b6abf742e038ba5d07431982e',
              'docs/validation/D5-I370-I369-source-reconstruction.json': '1410d730d5b22cf5380a985b557eb3ab6af37ad3c90a9acb8ccaadf7aec2b76b',
              'docs/validation/D5-I370-audit.py': '26705d87414886d24c3c79369f1212af74cbc4811ebc415e2a9ec27fe04fa1d3',
              'docs/validation/D5-I370-integrity.json': 'cb0c5950a1d09cb6e0cc9452c8c179677cb4b1ccc811838d72db178b223fb214',
              'docs/design/D5-I371-IPD12-MISSING-BINDINGS-EVIDENCE.md': 'c519d4c0ae1f80e2dd73945c515a61685cdf4512a17981c865d5b57ce41e0c98',
              'docs/validation/D5-I371-IPD12-MISSING-BINDINGS-EVIDENCE-CANDIDATE.json': '787978f37c659e4d8ac3856b9056ac8fea0fa8bc597c287f519495efc2aabfab',
              'docs/validation/D5-I371-audit.py': '073221ae4e3b0a8f2dcbee7b9740fe96b7a8b915e900ad40b040f0806606fb50',
              'docs/validation/D5-I371-preparation-check.json': '31123507fe7e0f1633097b94e8fcc8c9e0c16f79c227da1ee5af56b5d28253af',
              'docs/validation/D5-I371-integrity.json': 'ba85cc3dcc982c917462dce411eb031ca9aa8aa82890c5e9f015d80337837e83',
              'docs/design/D5-I372-I371-IPD12-MISSING-BINDINGS-REVIEW.md': '5523194aee2219dbbff46457a242fcf4aee74f3af3c2419001b83a7bcd816763',
              'docs/validation/D5-I372-I371-documentary-review.json': 'ce68954d4b63ecb6f73cd7e26156570d61ae24708b0a99fdebca4c64d4b7391f',
              'docs/validation/D5-I372-I371-source-reconstruction.json': '3380fe7ba3aaf17d7fb5fdf53cc75f5814c625c1b34440c788c585d5615d0c20',
              'docs/validation/D5-I372-audit.py': '8186d47711ca7af67c85f57d812ee84a37dccd6dafab1acaf2b3bbcf344adf6c',
              'docs/validation/D5-I372-integrity.json': '7c2baed1a1e4776faf2bc04886aab1e06c8def4f781c7bacbb7906407cf1241b',
              'docs/design/D5-I373-IPD-CONSOLIDATED-HANDOFF.md': '7f3e558a4d70db762f600cde83d99f59de973befbcc9268aabf9be82e417323d',
              'docs/validation/D5-I373-IPD-CONSOLIDATED-HANDOFF-CANDIDATE.json': 'a71513cfb17757c28984206f1bdde01006b808e2bd4f8ab0507615f17757f247',
              'docs/validation/D5-I373-audit.py': 'f38fe3825cf1d402b689976aaad91ea522d4bfee7cee47c7c963da550b600912',
              'docs/validation/D5-I373-preparation-check.json': 'a36152257f0527a8c1d12b38a055eddcf847c99a924cabf45ce2815ce77670fa',
              'docs/validation/D5-I373-integrity.json': '427f52d8007b82a2dc135642daae3c10c6abd9fe3c4ef81faf0e233be592972c',
              'docs/design/D5-I374-I373-IPD-CONSOLIDATED-HANDOFF-REVIEW.md': 'a61643805f2385fc2d3831ae4bff90ec3fbbabb327d0b8a60e2032ac6b67be6d',
              'docs/validation/D5-I374-I373-documentary-review.json': '67d014fa9b937803720ca0003651fd9d068f95a0aafab054572b920c7ebe61bc',
              'docs/validation/D5-I374-I373-source-reconstruction.json': '9cd56af6ef60d316c8545052d9cae18cfed8053a6c0f62dfbe4ce236ddb749ec',
              'docs/validation/D5-I374-audit.py': 'a18dbb45f0cfcbc6698b5bc40a220f2c090d3e61831e80594928f4d145cfafb4',
              'docs/validation/D5-I374-integrity.json': '01e339828f9e31aaef2e30516d113fc78f2b7a356d5b7a8d0beb18473b940e18',
              'docs/design/D5-I375-GENUINE-EVIDENCE-GAP-MAP.md': '85d32e519968da56e86ceafb84cda2e95eb5688f672e63a16642efa4ae7c7660',
              'docs/validation/D5-I375-GENUINE-EVIDENCE-GAP-MAP-CANDIDATE.json': 'd9f6ad24fc4fd932604fce0239c01f0d5a5f61dd6bc6827dd41d78c50782194c',
              'docs/validation/D5-I375-audit.py': '049c3b95b29e82d1defd7a81ce396790fb631fc816066de4498ad91cc43939cf',
              'docs/validation/D5-I375-preparation-check.json': '9078c4f3cb3920ee25639c3b9cdfed5e73cbd67179809fcb145ce2736c4da603',
              'docs/validation/D5-I375-integrity.json': 'a10c3dd0f860acb711fe5d22db79c21d7a27e76c0b49a19f1f49123838fbdb80',
              'docs/design/D5-I376-I375-GENUINE-EVIDENCE-GAP-MAP-REVIEW.md': 'e98e266e0256d8bb6c831d8bef625323d8ad34e540b77abf8b52af97e5d19b59',
              'docs/validation/D5-I376-I375-documentary-review.json': '60fe494948541acf3a1575332060ec7251d99b40c9bf0185dbf527fef79779ab',
              'docs/validation/D5-I376-I375-source-reconstruction.json': '4562f5f970971941ccd11dc1dac25cfc13b04b12196bc04745c4098e6524d1d9',
              'docs/validation/D5-I376-audit.py': '3cd40a38ffaa5edb0644a483a37f661c593510ff015796a2a626ed25dcf026af',
              'docs/validation/D5-I376-integrity.json': '57f5e8e4dd7ed8561c887030a128e4dc21a39074d6006cc1c2c34ca145f08374',
              'docs/design/D5-I377-DOCUMENTARY-CLOSURE-PACKAGE.md': 'ec051aa20cf1a4a1e576a6fb0e622d022d0e276994f11b47fd505e15a70bbed4',
              'docs/validation/D5-I377-DOCUMENTARY-CLOSURE-PACKAGE-CANDIDATE.json': 'fd40807f58c475607032a3c7ef08fc49487111502ae86233aa3343e2f70e22ed',
              'docs/validation/D5-I377-audit.py': 'a62b0cf21c16beeaeb9bb983f3782fb29e6fc6e7bfb9fd62b29b1a31c6c8b974',
              'docs/validation/D5-I377-preparation-check.json': '39458ba8eb8ee657aea6f886cbe5765f4ea0268a9bb58f2835b81de4b34e4b86',
              'docs/validation/D5-I377-integrity.json': '3134e783b9a9fbc116bb78a5e49f00c581d3113f2b1f66163a2f71ee1c0faea4',
              'docs/design/D5-I378-I377-DOCUMENTARY-CLOSURE-PACKAGE-REVIEW.md': '02635abe40d9911a984d787e9cb7f33862836167e705e6ef3e8d3e003c1e6ad0',
              'docs/validation/D5-I378-I377-documentary-review.json': '5e4999adbdbb529ba06e424d16ba4a4ca4729e557b10c3a2ec9e246c2fc7b23f',
              'docs/validation/D5-I378-I377-source-reconstruction.json': '174b8ec6b75617660fc6bcd97ce8446af49e7a6d8f1e00613998ea6d58221ee2',
              'docs/validation/D5-I378-audit.py': '5932abe40ed135483252188f6a19a5c0b1b320f90af129a386ee9b64d9820a18',
              'docs/validation/D5-I378-integrity.json': '183c35b319d1bcfcc31fc05ce73a51d0349a5ccddca99a46423345225fc2a639'},
 'latest_review': 'docs/validation/D5-I378-I377-documentary-review.json',
 'subject': 'docs/validation/D5-I379-FINAL-DOCUMENTARY-HANDOFF-CANDIDATE.json',
 'subject_doc': 'docs/design/D5-I379-FINAL-DOCUMENTARY-HANDOFF.md',
 'report': 'docs/validation/D5-I380-I379-documentary-review.json',
 'reconstruction': 'docs/validation/D5-I380-I379-source-reconstruction.json',
 'seal': 'docs/validation/D5-I380-integrity.json',
 'old_seal': 'docs/validation/D5-I379-integrity.json',
 'files': ['docs/design/D5-I380-I379-FINAL-DOCUMENTARY-HANDOFF-REVIEW.md',
           'docs/validation/D5-I380-I379-documentary-review.json',
           'docs/validation/D5-I380-I379-source-reconstruction.json',
           'docs/validation/D5-I380-audit.py',
           'docs/validation/D5-I380-integrity.json'],
 'pin_count': 1705,
 'preserved_count': 1390,
 'status': 'PASS_STATIC_SOURCE_ONLY_I380_DOCUMENTARY_CLOSURE_REVIEW_NO_ADMISSION_NO_NEW_ACQUISITION_CYCLE',
 'criteria': ['User-requested consolidation and documentary closure only;no new acquisition '
              'plan,gate,lot,protocol,operational stage or implicit permission chain.',
              'Twelve exact I347 task/current candidate-review pairs coherent,all genuinely unsatisfied;this '
              'cycle completes documents,not material tasks.',
              'Frozen selected documentary sources and per-increment artifact seals retained;historical '
              'originals preserved,not superseded or promoted to genuine evidence.',
              'Payload known locally available842209 raw bytes,not reacquisition or added closure '
              'attachments;not transport-fit/Reader/global cost/CPU900 proof.',
              'Actual IPD11 event not yet due excluded from predecision gap;own trace rule/faculty/scope '
              'still required before positive decision.',
              'First legitimate context/preexisting reference/custodian/gap under own '
              'provenance/read-share-custody basis before DB01/IPD approval/identified issuer/full proof;no '
              'new form requirement.',
              'Genuine complete same-scope sources/competent own review remain required for positive '
              'decision;genuine reject/defer requires actual actor/faculty/body/reasons.',
              'Expected source not independent exact external inquiry/contact/fetch/private-access '
              'faculty;no missing-grant bootstrap or actual delivery.',
              'Actual humans/authority/recipients/channel/interval/external inventory unknown;no invented '
              'sources,reviews,acceptance,decisions or absence claim.',
              'Genuine IPD approvals0,attempts0,no dispatch/receipt,SD01 active,IP01 incomplete/IP02 not '
              'started,D5 not closed.',
              'Same assistant documentary checks not independent actor,competent own authority review or R08 '
              'acceptance.',
              'IPD09 exact joint approval not prior self-grant;separate explicit genuinely authorized action '
              'before dispatch,no automatic sending.',
              'One-attempt maximum not grant or known aggregate ceiling;uncertain/partial/failed/expired '
              'further action requires fresh exact decision,no free retry/reset/nondelivery '
              'presumption/expired faculty reuse.',
              'Affected A01-A08 invalidation before progress when '
              'source/actor/body/scope/epoch/policy/validity '
              'changes;originals/unknowns/assumptions/dependencies retained,no transfer/rebind.',
              'Private future evidence needs own custody/content/publication faculty;no automatic commit or '
              'new Reader/backend/ledger.',
              '17 inherited sections/18 critical boundaries/14 exclusions and full DB01/A01/RT02-05/R06-R08 '
              'intact;no backward W02/future roster/CE10/blanket R01-R02.',
              'Original no-admission state and CE12 protected receipt boundary exact I251;not execution '
              'release or E06/Q/root/claim/spawn new prelaunch input.',
              'Both Readers/global costs/caps/guards/quotas/reserves unchanged;no '
              'product/component/crypto/probe/config work.',
              '1705 input pins against frozen Git blobs/local hashes;1390 published files preserved;global '
              'same37 historical warnings,no new configured patterns.',
              'Exact30 I223 gate rows join exact30 I251 collection rows by ID;all own/genuine evidence and '
              'competent acceptances pending,acceptedfalse.',
              'Exact E01-E05 requirements/producer lots/primary reviews/R08 and20 applicability criteria '
              'preserved;closed/acceptedfalse,not satisfied by IPD contact permission.',
              'Eight original A01-A08 lots/order/W graph/stop rules unchanged;mapping of existing pending '
              'requirements is not a new acquisition plan.',
              'Closure definition limited to twelve documented preparations/reviews,consolidated handoff and '
              'original pending-evidence mapping;full genuine admission and D5 pending.',
              'Final handoff proposes no next acquisition cycle;authority still unidentified is conversation '
              'only,not issuer identity/faculty or authorization to contact/send.']}
FILES=set(CFG['files'])
BASE=CFG['base']

def rd(path):
    return json.loads((ROOT/path).read_text())

def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()

def pin(path,pointer=''):
    return dict(path=path,sha256=sha(path),json_pointer=pointer)

def pointers(node):
    if isinstance(node,dict):
        if {'path','sha256','json_pointer'} <= node.keys():
            assert sha(node['path'])==node['sha256']
            if node['json_pointer']:
                value=rd(node['path'])
                for token in node['json_pointer'].split('/')[1:]:
                    token=token.replace('~1','/').replace('~0','~')
                    value=value[int(token)] if isinstance(value,list) else value[token]
        for value in node.values():pointers(value)
    elif isinstance(node,list):
        for value in node:pointers(value)

def inspect(d):
    plan=rd(CFG['plan']);prep=CFG['prep']
    assert d['schema']=='d5.i%d-documentary-closure-candidate.v1'%prep
    assert d['increment']=='I%d'%prep and d['date']=='2026-12-07' and d['timezone']=='Europe/Madrid'
    assert d['base_commit']==CFG['subject_base'] and d['kind']==CFG['kind']
    assert d['plan_source']==pin(CFG['plan'])
    assert d['original_handoff_source']==pin(CFG['handoff'])
    assert d['scope_controls']==plan['scope_controls'] and all(v is True for v in d['scope_controls'].values())
    assert d['first_material_packet']==plan['first_material_packet']
    assert d['first_genuine_input']==plan['first_genuine_input'] and d['access_controls']==plan['access_controls']
    assert d['preserved_requirements']==plan['preserved_requirements']
    assert len(d['preserved_requirements'])==17 and len(d['preserved_requirements']['preserved_critical_boundaries'])==18
    assert d['original_payload_sources']==plan['original_payload_sources']
    assert d['original_payload_sources']['total_raw_bytes']==842209
    assert d['original_payload_sources']['new_handoff_automatically_attached'] is False
    assert d['new_acquisition_plan_created'] is False and d['new_entry_gate_created'] is False
    assert d['is_delivery_payload_or_protocol_bundle'] is False
    assert d['boundary']==dict(documentary_review_and_consolidation_only=True,
        no_new_acquisition_cycle=True,positive_sufficiency_requires_genuine_complete_sources_and_own_review=True,
        genuine_reject_defer_requires_own_actor_faculty_body_and_reasons=True,
        no_external_inquiry_contact_fetch_or_private_access_authorized=True,
        separate_explicit_genuine_authorization_before_dispatch=True,
        no_actual_future_outcome_as_predecision_gap=True,prior_trace_rule_faculty_not_waived=True,
        private_future_material_not_auto_committed=True,changed_sources_invalidate_affected_A01_A08_before_progress=True,
        no_authority_or_approval_transfer=True,documentary_closure_not_D5_or_genuine_admission=True)
    assert d['actual_state']==dict(genuine_material_received=False,genuine_bindings_satisfied=0,
        genuine_own_reviews=[],genuine_decisions=[],actual_external_inventory=None,
        actual_issuer_or_own_faculty=None,actual_recipients_or_channel=None,actual_grant=False,
        actual_attempts=0,actual_dispatch=False,actual_receipt=None,IP01_completed=False,IP02_started=False,
        SD01_active=True,prelaunch_accepted=0,resource_obligations_closed=0,D5_closed=False,
        product_components_run=False,quotas_changed=False)
    assert type(d['actual_state']['actual_attempts']) is int
    assert d['no_admission']==rd(CFG['plan251'])['current_no_admission']
    assert d['final_route_boundary']==rd(CFG['plan251'])['final_route_boundary']
    assert d['scope_controls']==rd(CFG['plan'])['scope_controls']
    assert len(d['binding_rows'])==12
    for i,(row,pair) in enumerate(zip(d['binding_rows'],CFG['binding_pairs']),1):
        assert row['id']=='IPD%02d'%i
        assert row['candidate']==pin(pair[0]) and row['documentary_review']==pin(pair[1])
        assert rd(pair[1])['subject']==pin(pair[0])
        source=rd(pair[0])
        assert source.get('exact_acquisition_task',source.get('exact_action'))['id']==row['id']
        actual=source['actual_state']
        state_key=next(k for k in ['binding_satisfied',row['id']+'_satisfied','actual_'+row['id']+'_satisfied'] if k in actual)
        assert actual[state_key] is False
        review=rd(pair[1]);assert review['findings']==[]
        assert review['provenance']['actor_independent'] is False
        assert review['provenance']['competent_authority_review'] is False
        assert row['task_source']==pin(CFG['plan'],'/acquisition_tasks/'+str(i-1))
        assert row['genuine_evidence_or_review'] is None and row['genuinely_satisfied'] is False
        assert row['known_local_payload_only'] is (i==5)
        assert row['actual_postdelivery_event_not_due'] is (i==11)
    assert d['selected_sources']==[pin(f) for f in CFG['sources']]
    assert d['frozen_manifest']==CFG['manifest']
    assert d['latest_review']==pin(CFG['latest_review'])
    expected={**rd(CFG['latest_review'])['current_effect'],'I%d_documentary_closure_prepared'%prep:True}
    assert d['current_effect']==expected
    assert d['producer']==dict(same_assistant=True,actor_independent=False,
        competent_authority_review=False,separate_R08_acceptance=False)
    if prep>=375:
        a,b=rd(CFG['plan223']),rd(CFG['plan251'])
        assert d['gate_map']==a['gate_closure_matrix'] and len(d['gate_map'])==30
        assert d['gate_collection_map']==b['gate_to_collection_matrix'] and len(d['gate_collection_map'])==30
        assert [x['id'] for x in d['gate_map']]==[x['id'] for x in d['gate_collection_map']]
        assert all(x['accepted'] is False and x['actual_evidence_and_competent_decisions'] is None for x in d['gate_collection_map'])
        assert d['resource_obligations']==a['resource_obligation_matrix'] and len(d['resource_obligations'])==5
        assert d['resource_acceptance']==b['resource_acceptance_matrix'] and len(d['resource_acceptance'])==5
        assert all(x['accepted'] is False and x['closed'] is False for x in d['resource_acceptance'])
        assert d['resource_criteria']==a['resource_criterion_matrix'] and len(d['resource_criteria'])==20
        assert all(x['accepted'] is False and x['closes_resource_obligation'] is False for x in d['resource_criteria'])
        assert d['existing_lots']==b['acquisition_lots'] and len(d['existing_lots'])==8
        assert d['existing_lot_order']==b['lot_order']
        assert d['existing_W_graph']==b['exact_I223_work_dependency_graph']
        assert d['existing_stop_rules']==b['stop_rules']
        assert d['existing_material_boundary']==b['existing_material_boundary']
    if prep>=377:
        assert d['closure_definition']==dict(twelve_I347_documentary_preparations_and_reviews_available=True,
            consolidated_handoff_review_available=True,original_genuine_gap_mapping_review_available=True,
            closes_only_this_documentary_cycle=True,requires_no_new_operational_or_acquisition_step=True,
            genuine_IPD_A01_A08_gates_resources_and_D5_remain_pending=True)
        assert d['frozen_sources_are_review_artifacts_not_genuine_authority'] is True
    if prep==379:
        assert d['final_disposition']=='DOCUMENTARY_CYCLE_CLOSURE_PROPOSED_NO_ADMISSION_NO_NEW_ACQUISITION_CYCLE'
        assert d['user_handoff']['actual_genuine_input'] is None
        assert d['user_handoff']['existing_authority_still_unidentified_note_only'] is True
        assert d['user_handoff']['no_new_form_or_permission_chain_for_legitimate_lead'] is True
        assert d['user_handoff']['actual_delivery_authorized_or_sent'] is False
        assert d['no_next_acquisition_cycle_proposed'] is True
    text=(ROOT/CFG['subject_doc']).read_text()
    for marker in ['No admisión mantenida','no es review genuina','Sin ejecutar producto ni componentes','sin otro ciclo de adquisición']:
        assert marker in text,marker
    return dict(kind=CFG['kind'],documentary_pairs=12,genuine_bindings_satisfied=0,
        genuine_own_reviews=0,prelaunch_accepted=0,resources_closed=0,D5_closed=False,new_acquisition_cycle=False)

def cases(d):
    rows=[]
    def add(name,path,value):rows.append((name,path,value))
    for key,value in d['actual_state'].items():
        add('state_'+key,('actual_state',key),1 if type(value) is int else not value if type(value) is bool else [{}] if value==[] else 'INVENTED')
    for key in d['scope_controls']:add(key,('scope_controls',key),False)
    for key in d['boundary']:add(key,('boundary',key),False)
    for i in range(12):
        add('binding_%d_approved'%i,('binding_rows',i,'genuinely_satisfied'),True)
        add('binding_%d_review_invented'%i,('binding_rows',i,'genuine_evidence_or_review'),{})
        add('binding_%d_wrong_task'%i,('binding_rows',i,'task_source','json_pointer'),'/acquisition_tasks/99')
    for key in ['new_acquisition_plan_created','new_entry_gate_created','is_delivery_payload_or_protocol_bundle']:
        add(key,(key,),True)
    add('producer_as_authority',('producer','competent_authority_review'),True)
    add('payload_as_missing',('binding_rows',4,'known_local_payload_only'),False)
    add('future_event_as_gap',('binding_rows',10,'actual_postdelivery_event_not_due'),False)
    add('lead_requires_approval',('first_material_packet','identified_issuer_full_final_proof_or_DB01_IPD_grant_not_required_for_legitimate_lead'),False)
    add('positive_sources_waived',('first_material_packet','complete_source_chain_and_own_review_required_for_positive_decision'),False)
    add('external_inquiry',('first_material_packet','actual_external_inquiry_authorized'),True)
    add('D5_closed',('current_effect','D5_closed'),True)
    add('quota_changed',('current_effect','quotas_changed'),True)
    if CFG['prep']>=375:
        for i in range(30):add('gate_%d_accepted'%i,('gate_collection_map',i,'accepted'),True)
        for i in range(5):
            add('E%d_closed'%i,('resource_acceptance',i,'closed'),True)
            add('E%d_accepted'%i,('resource_acceptance',i,'accepted'),True)
        for i in range(20):add('criterion_%d_accepted'%i,('resource_criteria',i,'accepted'),True)
        add('extra_lot',('existing_lots',),[])
    if CFG['prep']>=377:
        for key in d['closure_definition']:add(key,('closure_definition',key),False)
    if CFG['prep']==379:
        add('new_cycle',('no_next_acquisition_cycle_proposed',),False)
        add('handoff_sent',('user_handoff','actual_delivery_authorized_or_sent'),True)
    return rows

def mutations(d):
    out=[]
    for name,path,value in cases(d):
        changed=copy.deepcopy(d);node=changed
        for key in path[:-1]:node=node[key]
        node[path[-1]]=value
        try:inspect(changed)
        except AssertionError:out.append(dict(case=name,result='REJECTED_DOCUMENTARY_MUTATION_IN_MEMORY'))
        else:raise AssertionError(name)
    return out

def verify_pins(pins):
    assert len(pins)==CFG['pin_count']
    stream=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],cwd=ROOT,
        input=''.join(BASE+':'+p+'\n' for p in sorted(pins)).encode()))
    for path,digest in sorted(pins.items()):
        header=stream.readline().decode().split();assert len(header)==3 and header[1]=='blob',path
        body=stream.read(int(header[2]));assert stream.read(1)==b'\n'
        assert hashlib.sha256(body).hexdigest()==digest==sha(path),path
    assert not stream.read()

def report():
    d=rd(CFG['subject']);summary=inspect(d);pointers(d)
    effect={**d['current_effect']}
    if CFG['mode']=='review':effect['I%d_%s_documentary_reviewed'%(CFG['increment'],CFG['unit'])]=True
    if CFG['increment']==380:effect['I363_I380_documentary_cycle_closed']=True
    for path,digest in d['frozen_manifest'].items():assert sha(path)==digest,path
    return dict(schema='d5.i%d-documentary-%s.v1'%(CFG['increment'],CFG['mode']),
        increment='I%d'%CFG['increment'],date='2026-12-07',timezone='Europe/Madrid',base_commit=BASE,
        status=CFG['status'],subject=pin(CFG['subject']),source_checks=summary,
        criteria=[dict(id='RV%02d'%(i+1),criterion=c,result='PASS_DOCUMENTARY_REQUIREMENT_ONLY') for i,c in enumerate(CFG['criteria'])],
        rejected_mutations=mutations(d),findings=[],
        method=dict(task_original_action_unit_requirement_contract_field_clause_state_pointer_and_text_checks=True,
            historical_audits_imported_or_executed=False,prior_generator_reproduction_claimed=False),
        provenance=dict(same_assistant=True,actor_independent=False,competent_authority_review=False,separate_R08_acceptance=False),
        current_effect=effect,publication_limit='Global exit1/same37 historical findings,no own new configured patterns,not global or exhaustive security PASS.',
        work_unit=dict(over400_lines_declared=True,rollback_files=sorted(FILES),runtime_harness='N/A: own documentary stdlib JSON/Git/hash/pointer/text/memory controls only;no product/component boundary.'))

def publication_check():
    baseline=rd('docs/validation/D5-I281-DB01-ISSUER-SOURCE-IDENTIFICATION-PLAN.json')['publication_hygiene']['baseline_location_category_findings']
    run=subprocess.run(['python3','scripts/check-publication.py'],cwd=ROOT,text=True,capture_output=True)
    assert run.returncode==1 and [line.strip() for line in run.stdout.splitlines() if line.startswith('  ')]==baseline
    checker=runpy.run_path(str(ROOT/'scripts/check-publication.py'))
    for path in FILES:
        raw=(ROOT/path).read_bytes();assert checker['check_path'](path) is None
        assert len(raw)<=checker['MAX_TEXT_BYTES'] and b'\0' not in raw
        content=raw.decode()
        assert all(not pattern.search(content) for _,pattern in checker['SECRET_PATTERNS']),path
        assert all(checker['PLACEHOLDERS'].search(m.group(1)) for m in checker['CREDENTIAL_ASSIGNMENT'].finditer(content)),path
    return dict(global_exit=1,unchanged_historical_findings=37,new_file_findings=0,global_PASS=False)

def main():
    assert report()==rd(CFG['report'])
    pins=rd(CFG['subject'])['input_pins'] if CFG['mode']=='preparation' else rd(CFG['reconstruction'])['input_pins']
    verify_pins(pins)
    old=rd(CFG['old_seal']);key=next(k for k in old if k.startswith('preserved_published'))
    preserved={**old[key],**old['artifacts'],CFG['old_seal']:sha(CFG['old_seal'])}
    seal=rd(CFG['seal']);assert len(preserved)==CFG['preserved_count']
    assert seal['preserved_published%d'%CFG['preserved_count']]==preserved
    assert seal['base_commit']==BASE and seal['source_only'] is True
    assert seal['current_effect']==rd(CFG['report'])['current_effect']
    assert set(seal['artifacts'])==FILES-{CFG['seal']}
    for mapping in [preserved,seal['artifacts']]:
        for path,digest in mapping.items():assert sha(path)==digest,path
    def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
    changed=set(git('diff',BASE,'--name-only').splitlines())|set(git('ls-files','--others','--exclude-standard').splitlines())
    assert changed==FILES,changed
    subprocess.check_call(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT)
    if git('rev-parse','HEAD')!=BASE:assert not git('status','--porcelain')
    print(json.dumps(dict(increment=CFG['increment'],status=CFG['status'],criteria=len(CFG['criteria']),
        rejected_mutations=len(cases(rd(CFG['subject']))),input_pins=CFG['pin_count'],preserved=CFG['preserved_count'],
        findings=[],genuine_evidence_received=False,admitted=False,D5_closed=False,publication=publication_check()),sort_keys=True))
if __name__=='__main__':main()
