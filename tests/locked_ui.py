# Re-pinned 2026-11-14: explain the confirmed HD Pro build hold; no layout/navigation change.
"""Public UI pins; previous checkpoints are historical anchors."""
from pathlib import Path
import hashlib
ROOT=Path(__file__).resolve().parents[1]/"runtime/www"
LOCKED={'index.html': '2609b400176363ecb046f916f9f53f697ad9c661b22b944624ebc46f1b2b37a4', 'app.css': 'db83e4162990ef0ae083b0acee94835e7888e8ccfe49635701b372ce635f305c', 'app.js': 'c8be9fd9748e7db0b9c091c1ff900bce1efb83ac9c5a4ee4a80541327595ea66', 'i18n.js': '1b3aaad843e58e42a5b9a0dd1d923ff2ef3af0f45831b9c0670500285bed8604', 'assets/ascent_skull.png': 'd79322bd44bc6c22780daf17301018ec3f61eb31b6a0151d1e900ba159161d02', 'domains/rc_source.js': 'e8750a0fffa654a0fb74584df8d796a87ed5a43dbebd92affa812ae839473e65', 'domains/widget_catalog.js': '5d5ffa30d5ea70b090209dda6972ad946c5ff39627025c2a34c09dddb3b25fa0', 'assets/nedoinzhener.jpg': 'e5d8d36006ea6bdfbd96aac46f3c0616eb0329e30f7858d581129e48b987185b'}
PREVIOUS_PINS=[('app.js', 'fd31edbd931d8d3f1cbfacdd0e11345f4333573150c4bf8e092734af65e555a7'), ('app.js', '14227f02aa9a9d6cf7996c28b7df2618cde781e98f23f07222aebf0bc75076ec'), ('app.js', '8ae80611b5e445efc6b8663282c17c9f5bd0fd2adeeea2ac244adc05f6f823d6'), ('app.js', '09fe0c7de8f7674afaaa37d08ccf87088be5af5e9a443706cda590eb6cfdc1f3'), ('app.js', '5eff89c78d1f49007e7b9fcf107a7558399c72d2e7aaef5af81fed689bafcf1f'), ('app.js', '23e4ee04b105e0bfffa843178a1f5029860457e13b837c73bf85431f9f21dc47'), ('app.js', 'befe0bf9ae518b50f78380f42ac412a726664266a817d6613ce0a235e793cb4a'), ('app.js', 'c338f99c85d8014a46de9237e75f6f252694d41b83a6b12479fe81ad89861e1d'), ('app.js', '04950a9c0d4e5909160be4f719c2321e1bff1854474668d8a388598640b6c7ab'), ('app.js', 'c542fb4b3d49bb1e46915dfdb62b779d54099725c76aa8efafb3e1229af8bdca'), ('app.js', 'c156a7539b5b52eac96ca4a779f029bcd3eec640431ee0038f1a1eafff05541c'), ('domains/picker_status.js', 'e1b55dc66d4f20508b88ad7434ce15acee7bd362805b8a3c884e36f8ff0204a1'), ('app.js', '98d0d5ab7905113af236714cb015b6097e25ad7589fa121b904327c9493d4ee7'), ('domains/picker_status.js', '635fcf5e5504163e47d9f4b5596478cda3e64ff0309df3ccac9f2b2365eb8a51'), ('app.js', 'a11f9f413c9395cd18042bb651187925e7e3cd669f99ec2e4acf630a2bf8530e'), ('app.js', '292936911b11bccdc40ba8d4cc9522018a5173c988ed3cfb1691760d5d94c5ab'), ('app.js', '2c10a3694c80fd601552d491d97d0a7ef54fceb608417661340f6d95704cd910'), ('domains/picker_status.js', '0fafae046c753b070fbd8b8a424f4a27b7958101bfff7d736825381d22999701'), ('app.js', 'e840f388de351fbd38f3447fc5c7ae8fc13338e619c96a3cd549276ce1007f0c'), ('domains/rc_source.js', '139901b70a622ccf15ffcda86ada6b7e2caab1dbb0d018947777969f00f90895'), ('domains/rc_source.js', '38762643fd7eb917f017bb7dd340c6828c93de87e35b26e0ec42b6eac2df536a'), ('domains/rc_source.js', '55b69cadfe344a46e0a3845d28ca9157e244a3f88af9e6e14bdb63ebf883fa7b'), ('app.js', '6dc6d8f72d48b2f19381fff4d35aedb8267b875abb492e54109298d96c7621df'), ('domains/rc_source.js', 'f5ad4abb9d6e9a18f7ddfc3978db85e69987daddc596393725d62bff749c9bcd'), ('index.html', '03e9b5b25e081e83eff3b3f4320d67a6bc320f93d2b5a78d732df57fa6e94dac'), ('app.css', '4e52e478f094ca052fe708056294bfd37c7079242c4986b1b75bf27b2f71a0d3'), ('app.js', '047e1eeca00f4e3d36255ebce38e42cbc9dc0cb9dbc305bcfb7a85be63a894dd'), ('app.js', 'd83a2057c43361e062bcece2d0924e35263f39d6939928cef1c42a0dea2eb838'), ('app.js', '5b607d28dba901e7970008557f2d29ead83afdb5f047a34ca5c009bd95972283'), ('app.js', '6af7afc37c95fe4459ca764d977fef1de8580ab44064983e8a717e07ab397b0b'), ('app.js', '56f699671270ee2caa3afd3fb3eff01e0740c8eeb7eb6d9c7fc95b3e3ff4d922'), ('app.js', 'a9ffe92c3e5ae814ff4893f009cc0c61cb76c573f211823b77125b45ced408b9'), ('app.js', '6f56c377ac334c7a4c9754046d7566ecec53617f3d6fca99f175533007bc4063'), ('app.js', 'a07cdad2f1567d2c3baf9e4de598fd99eaac8f9b015d1607ea095e37bf7ceb68'), ('app.js', '77bdc29eafdec9be4da8cca6a035bd8a20a7ba55e04b1a9856a3a276e9555229'), ('app.js', '0f1152cda132bc54f76448192bb0491992d292db06f305b3decbe48c54a15f0c'), ('app.js', 'e4881b5dfeedb388035f665c6b091a11281645eaa80e43e80fa7b2b2f474be53'), ('app.js', '2b4cfb0a150abbc9005da65c73799da6022c07392bcbdc285a801ee5c33a98db'), ('app.js', '2e3b0b00f2a5e4b05d5b870cc84d2e10126e4489510eef6b0a1721aef9cc2ae6'), ('app.js', 'f26ee43692f53e4392015c0a27ee539a5ada6d10359036fc64f3df499f582ccd'), ('app.js', '7aadab1bff6d3ee802655cf21fee9757c6650e50159795940c0754d4b53782f6'), ('app.js', 'd2615a6d4e4c6e8c2cb1f379e65d4e76aab34886e0b2cf2785986115adb38d49'), ('app.js', '16d1be555b12d720d21d2a752fbe22e7ea47544a7f6b027cabb0e4e3defdf211'), ('app.js', 'c6e59996cffe18870d81be8e08eb8c48d9c842637f475c3cb1a6e44faa9a9c46'), ('app.js', 'b967c3c63f07b27cc3dbe86f3d0e5ca6818af4359114a9574954cda28c4aba3a'), ('app.js', 'e20ad99f0e4bef17480bf7e14348206d99d41afd5dab238028af7569c2089ae5'), ('app.js', '9eaa486f9a29b4c0429333c05734e47426e82f28db872da31cd80c43a3c75233'), ('app.js', 'f502bfcc372c412f69441e480a0621149198dc1d9b951ef8cac7b8149fdb7391'), ('index.html', 'b55a1398455cbda67a8e04b8dd663c211c7d77e3ea781f099c5e0ba71ebd6fd9'), ('app.css', 'f679954119a759241c2fcf9c76955f13c55f2fb0216490d73f8e562d8b9be386'), ('app.js', 'e1620ec21aa52e3b65c10ddf5888a530224c93981dbdc74acb42e0103831ea94'), ('app.js', '2b9bd9fc4c6e7523e6e7705c2a8f914f0c59cef10c045baf9440c4fc350ba2bf'), ('app.js', '159a7ed82c22e34415b45250957e6e19d375ae4061854f8f954bb4dad6fd3124'), ('app.js', 'e97011c6b847924e2ed66a198030c4058a001f30ac8cd50c260590b71809314d'), ('app.js', '7071921855770e9384d18c37431f3db20a060b55836528fb2f8b92d0bbf44f61'), ('app.js', '0f3963bbcabc6e9197dbfb55d0f4a72537687da2cfbb934feb95ae00c7102597'), ('index.html', 'cf389bb114d9c13f1c1324566d26fb1ef7cae6057bcfde4909d158c72a38cf61'), ('app.css', '87bd3afd7bda6df05be8d8079704555331ff6877d3a9172edd2a162b29ca31fd'), ('app.js', '2a4a34ebfba4702af4a53f7f7e1540457bab895a327c5c227a400778199e5b2d'), ('app.js', '103eab22190b600f7aa214910fe77e0c9e0600a6af9d6395c49ff6aa2639f492'), ('app.js', '8bc18e0b848600c83d26bcc79cf8507ee2c008945372926b8b152f6470a4e7ab'), ('app.js', 'b390aacf3d0340d941e3605bba94afdfb35b47feba34dcc25cddaa8fae7644d5'), ('index.html', 'a28c1a61004d5d8ae22813ea26236c0aa6ab267698d4e19d74e344c419093e13'), ('app.css', 'ebbb114b17ebb97c410c6cc8af81cd330705bd056054cf9ad53e62fca078720f'), ('app.js', '7df3b040aa5d9341ca63ac52fbf143d7e5994dc72a1f5f300608fefda8006c63'), ('app.js', '39a39d81206eaca506cc4443e4af4a03396a7987b06c473860959585b1a98f34'), ('app.js', '32e7d4aef6cc41a51eb28c95734041e38d694d9086c2ba66ced1bd9142774d9a'), ('app.js', '84c72f4fc4ceacc609b7696d0c83c68b7a28bf8d1a9e2608668248285f6a47e3'), ('app.js', '46335af61d76ebd8e57fa9a9779af018a47551904e9d5d292de3d53863d070a8'), ('app.js', 'b26c0e1279b994d9ce13421abd9d651198c8f999b617050eaf5b15a287162035'), ('app.js', '621c46f39da87353fc8ba502d8748821fa8c3327a838355d8a8dfe346f4d444c'), ('app.js', 'c1d4f9e3bd9a9efb8fb53a40b040aa3a4178e6de52a9f245e76e70360aa7ed57'), ('app.js', '944b39c31c2b3ead4badbff9ea64b364fdc2f27bfc500bc8cc4ba3a055270109'), ('app.js', '9275ef7f20f88ed96d9aee0aab0034924a86e4bc94625282a3970be3e71e7c30'), ('app.js', '2715ab39fe7dcd75209ed94d1df32b396d2e540fde58816db54e80ff92d0b95a'), ('app.js', 'b91a26f4922301835b7771440b32b5391746fb0511acdbc97a23ba91381c974e'), ('app.js', '110aca8e55c63dad35c723c36578c8574319fe9f03b0bf7cb0e1728e70ebbf06'), ('app.js', 'c2d3eb66b34c5d11e4ad7956e09bf448596dbdeda9c9b6c8bdcb993e9f016482'), ('app.js', '94ab11f3ed27d74afc1f0f25a5eb73d8dd082d7dbf95119a1d3c9291402a5c2d'), ('app.js', '0246a8e0c485cb6e58c4cb45c23d45ca8ea1cb73f4d0a8aa79aa3640f6ae3bab'), ('app.js', 'fba7bd7ef732c1268e7c4a66e215a5b9ee86252ea3c68bd7ed7087ba89b904a7'), ('app.js', 'ebc236413343fb027d7de7441b940e288e6c3d9e47ce42a5245c77cc27836bae'), ('app.js', 'bb41cac98a6074785ea1a0f11e5bf828164400e88b65ab5774bcbf63a31a28ac'), ('index.html', '3a68573ab204b1815e4f4d18478d870576a95933893dbe89772fffeab583e48a'), ('index.html', 'f2ea10b04d4b10e31b806d92972825b0eba89e3065aa167c1cfd5c567f7c71b4'), ('app.js', '9c25a5e3281a18f5304e9d8b9189d7aeb760d4b31e210fc1e4ec330f1060c5ab'), ('app.js', 'f71ec909c75e3116e015539e29f3a0e737acd82b308b74004e5ad41a3f404d6d'), ('app.js', '4b7ce62b3c96135a3c0a085c76257c8473d649eace9ee14ecd016034b1de3053'), ('app.css', '809a639cc24b555dca5d69877ac2ef5a60ae92384971a3b6b762cec9ab3e7664'), ('app.js', 'f843316bdc05db4599db2271352b1ae20a0ede99346589af6fbdeea46d5fa8a3'), ('app.css', '8b9824475a24a2945cf88ed1ca78efdbb08121b6b36df69ba98adcb50e0f8776'), ('app.js', '373af296fc21c252be61e15d066df262575cea0860f1e9e377ce7c53e7d4160b'), ('app.js', '162b36ec43f6f60b6c27285dfdb9123c563100ae4e9d1bfaf831bbe71f7ea70c'), ('index.html', '21c5bb57dee3cb95012171939e3b239b579aec92b6b381755da69782117a9d43'), ('app.js', '10fd50864e84f83a8450b49b91fa84654eb5bf51d39ebbc218c5e3a6736a2bed'), ('app.js', '0e9de9c8fd77b280e54073ccafbb771cba9b115aae2b12de88a7cc70e7d8a02d'), ('app.js', '9dff304a8bd6a91140962f6e709926ec1f18e8c3002bfcfa76c172171ef16446'), ('index.html', 'fc7547652ac1456534f081a9ca9552074add7efc0623127abca996af81347788'), ('app.css', 'f4efcba67190b7f5b87ffe66392c94905b40522fee8b28f5966a41913ede032f'), ('app.js', '1d823244479cb9d3e605f3e0c3133f72f85086fc0fba5b26d54ac549b4194ede'), ('index.html', 'f8a79aaf812a21d7e7c0b5f27a6a31e136bae4a299301930edc4167b80f55934'), ('app.js', 'df022a414f7d154c2d732050bbedb854a3e26c0923cdf9b0946b306c4c60c84b'), ('app.js', '01f8a05584e44439e015192765c6f160009a31c5f050bcf37a9d508dfe10a1ba'), ('app.js', '73c5db83f1a35906e3451c840c9a3c4abd3ee932918cef26e3662bbe2baf40d9'), ('app.js', '28443ecf0f3589c58cb8983fc33b3096b201b4d24af5ce3fc3a92f61a4a0ca37'), ('index.html', '6027030c291bbd54ce28950409507dab17ebcafec51cde76c8bc18c6a6ed3485'), ('index.html', 'f8a79aaf812a21d7e7c0b5f27a6a31e136bae4a299301930edc4167b80f55934'), ('app.js', '850526b9d16af1ebf18e77134d9d5bd57ecb99e2a5ab0ab6221955a4f2483e15'), ('app.js', 'd34962ddb8492af135bd1d0be6745ca4611346e3a6de782eb13fab0be1d4fd87'), ('app.js', 'bead74c09da23adef4927592a41367476dd5eb4b506fd2dc2341036ba92e0362'), ('app.js', '21ca71538b0aca4492db4bc67a850acce9cf531427f995a768da434753800a16'), ('app.js', '1e13be9c8e7c016f9bf5f17117d473fb35e67334104043e10755c89fa2243ab5'), ('index.html', 'b6612ca3fd555d0b5527870a18699df5f8133505b23bd0595b6431c635b9f95e'), ('app.css', 'f4efcba67190b7f5b87ffe66392c94905b40522fee8b28f5966a41913ede032f'), ('app.js', '003a8178e151d29d4e0433c1fd9daa073999abf53a7669fdfe412fa3f57fa159'), ('index.html', '8f02b5d98f7ce52e492f5aaf7bdbdb3871417734be5ab2d7bc0a206230e2acb1'), ('app.css', 'b4d9d7c096cec46a8983dd53241c8fdb34feda876b40cfebf51c5446f6c3637d'), ('app.js', '1c03f88fa279a5fc18280809a29406fd6ffead2ea3ca1e180efed66d94348a7d'), ('index.html', '676ad485790bfd48208a896ad04f444a9233a8b23f0303411267890621c6a121'), ('app.js', 'ba19f8b86434784c1c5ed2885e2a7a98be0becf67ec926c98e1af60b15340b6c'), ('app.js', 'e3b81b44f67add0e889175dc61a83c934e24bb4f9bc04f8900460c989bdd8a66'), ('app.js', '0536d2eb82a5e072e5a84c7da37c94bd95c340174f33dea4886f90411d3f6c95'), ('app.js', '8893ffde59616ee55c16963224fbbc225ac698a3e60dec016598f3e11f814ec6'), ('index.html', '62d7cefe525bf9a16a1199cf523dfe9444a7b9e3b423cadae888456dd13202cc'), ('app.js', '8b027fbfef8568094d049d2f541955a891fcf0f3cfb1fbe686da9be0d2a1219e'), ('app.js', 'e989da4244ab917f9c80aff3699412f8a0b840968d48d3b765f9f9f5fabb9f51'), ('app.js', '77db09f04fb2e2407494fd3de9b543e09261b6c3ffbe0c49797917599dccf547'), ('app.js', '66141f25dc2e34c618b2616e53cea76c75f19054b1cd7b72b5e5de2a86e57115'), ('app.js', 'b20b4a699cf3a4e58789f174b03bb076ab8c1e608192f65a186b91c36823ddb4'), ('app.js', '7dc73aa36631f499646c6a5b5135d193ec927082f3e01a66a6e689bf92259066'), ('index.html', 'dc7a11112cdb3603803100fc38de947c90cc0634d0b50aaf04027e17cda654c7'), ('app.js', '806d4f149c4c77fd58e15c4e7ad59c7e3c8ef4a180cc8b6161a1acc173793e0d'), ('index.html', 'd394fda5f170301576c17aaa89faca72e2585feaf945ed4d41b64f3af6d79944'), ('app.css', 'f3007db8a525351d47ecc718a03a988105bf834e19e7ad9aa782e65c627f4ea2'), ('index.html', '656e44fd07cf32ba2125cc2c350502ceb33f2fe37fa71e6a7c4f262b1bfb8d9d'), ('app.css', '988d25a62973cabf75d87a31bcc572163fb153eb0fa18c18f420e72abcdcc7f9'), ('app.js', 'd2d3b13900036c5f4185469e943b9150cca672492371f56d924b19d735f247b6'), ('app.js', '329ff86e5430a49a037ee6dc925b0da5e17edccd96cf524f9d402603935db466'), ('app.js', '51adc80e5015252bf494f7398c78ed1d9b806fecd52c7bc6e040da05b5b3bc8a'), ('app.js', 'e28b6a0737a64db9b7c9a9c2aa0347d2cb09a57403f0a8e5f6ba2efd7cf8ee31'), ('app.js', '998d5ba99b88c2eb2e3afc1cd4db4172bfaae81b371e06a590ef3250abdc7e97'), ('app.js', 'de01a1775e067b5dd4ae9cb7c5b366cde6fa87f8580f4a27b13d0cc96a19ce33'), ('app.js', '816557735fca4d27fa82f0d995cce6000911f5c06dcbdbbb3abccdb50d5f28a8'), ('app.js', '2a8f1953ea068e4f5e38d93d72daae9eb194c47842908d11ba14d96cf94c280b'), ('app.js', '1600a506e317de2b23e47fe3c469a1cd28482dff13d98287729418a5f5d9ad2a'), ('app.js', '4c9cb3acf5b1f2f3686a3073f66db5487c858e9e8cbe0c1b08e7ccc6dfe57eb2'), ('app.js', '834ee951fbdb9a4feecce82cbbde090be50c8a1bd848e7517162f55ab02a1999'), ('app.js', 'c018432eb629fb636570c9502374705a9d6a84c02629f69043521fe246b5143b'), ('index.html', '1842efce818c8f4e30c54d813fc9299169884a7b671f21fa25023ffbfbe0e2d3'), ('app.js', '4b7f1e427dc0b8e5903b14d0aca8bd9070e5a4b09c899d017982ab77e4b7e58d'), ('app.css', 'bb4385e7f138d91ac8dea3cd58c931f260f29b7ec7b470a49fe03b7c7734672a'), ('domains/widget_lifecycle.js', '62aac055777c24f5f97b36a53e623f417f590ded1c45a7b36049899cb6cdffba'), ('domains/picker_status.js', '0421dec7b3a4a5acccb8e642a95c262434dcb50daaec49dc06d2af6f2ecccd76'), ('index.html', '0ac3ee0d18b85bec73a378ad10099fed95235acb2f864b81ce7d669501b8050e'), ('app.css', '818bfaad22f893a66a5f3fffcb37b220cc39c683fa61893f44692661a10cd5ad'), ('app.js', '65d0285f5b67b6e19a83ef31cc43b47779172127b10996285978c5b11e625c2c'), ('i18n.js', '9354380feb29a789e8544b0ca6140b19f5259ade9cc74a7fcf1abe6286f6ca27'), ('assets/ascent_skull.png', 'd79322bd44bc6c22780daf17301018ec3f61eb31b6a0151d1e900ba159161d02'), ('domains/rc_source.js', 'b76cd0f67c608f80c87a7759a62e0389641e66b8f7aad59a463aefb4d33043b4')]
PREVIOUS_PINS.append(('index.html', 'd13a63f5bee259be56a8a2ee634d30438612492eb703b124d87e279172611bfc'))
PREVIOUS_PINS.append(('index.html', 'c938500711241554118956989ce14ee0e99c7249033665342a07489c27d71afd'))
PREVIOUS_PINS.append(('app.css', 'd67baecf420e06af883d416212fa6453b2d2746f78e93d8b1af2b5a7de293aaf'))
PREVIOUS_PINS.append(('app.css', 'c4494cd8d0fc795a8f0aca03f8201c6b5afe78d8a26ad9cdedd0b5010c56acca'))
PREVIOUS_PINS.append(('app.js', '652c4caed262ee982f232ba58e155941ef17a5785c403e3c14adecaa931535a0'))
PREVIOUS_PINS.append(('i18n.js', '9354380feb29a789e8544b0ca6140b19f5259ade9cc74a7fcf1abe6286f6ca27'))
PREVIOUS_PINS.append(('domains/widget_catalog.js', '9c160abc65cc0a2a3b2dcd60cac85d41069389931cbd17573a54364044cdf7d7'))
# Russian-only UI, channel button and the double-escaped notice fix.

PREVIOUS_PINS.append(('app.css', 'ff6d22ae8cedf17ffc4afb46102872288c6c3938f5b62b57ba8ff9a541a4b2f4'))
PREVIOUS_PINS.append(('app.js', '6c8bb9308f2d80f7e25b74d5f5292a10fbb7741baa9d320ea5787425a3e4e2a5'))
PREVIOUS_PINS.append(('assets/nedoinzhener.jpg', '5014b65094efc8fb870f93e22c7e84e58c6fef085353f2a055e8a4c9d5ff444e'))
def digest(name):return hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
def assert_locked(check):
 for name,want in LOCKED.items():check(digest(name),want,"Public UI differs: "+name)

# Diagnostics lifecycle and host-only background image preparation, 0.43.55.
PREVIOUS_PINS.append(('app.js','4082d8debf322331a31db5ccb9e5a15a6296aea542b4d469e605f54441316f3b'))

PREVIOUS_PINS.append(('app.js','1c07faa2bd69fcd1d35977b63acff6a9e3d814acff748a66cc470b0cc0abadec'))

PREVIOUS_PINS.append(('domains/rc_source.js','b76cd0f67c608f80c87a7759a62e0389641e66b8f7aad59a463aefb4d33043b4'))

# 2026-11-15: operator-authorized Service Mode local preparation in Settings.
# New rendered scope/escaping tests and authenticated HTTP refusal tests accompany
# this intentional extension. No primary navigation, CSS or receiver operation changes.
PREVIOUS_PINS.append(('app.js','eae2ca88ba2e6b694949d2b9ffbe797baa67102518f3de41ba1ad4ab4a198f72'))

# Receiver fingerprint/readiness Settings extension with scoped HTTP/render tests.
PREVIOUS_PINS.append(('app.js','79b0a64bcd8b60dd141f41a60a535672834f1994a210837d2c5151a922178a77'))

# 2026-11-17: operator-approved local catalog workflow and normal Widget Manager.
# Text-only DOM, scoped host routes, navigation and late-result tests accompany it.
PREVIOUS_PINS.append(('index.html', '1c2cfc6d24ca6d8f5aa0a00334a3004f1df18a6416d7bc17a2a692da19072df2'))
PREVIOUS_PINS.append(('app.js', '5a8f9a4d0a281f427b95952425bfbd2164cddb35adaa2090451849a5e7b2e351'))

# 2026-11-18: receiver client-key compatibility in Settings; Widget Manager retained.
PREVIOUS_PINS.append(('app.js', '387490b1edb933e56227d9f65326bd42c399bc95727bbb2e5c8530e115299456'))

PREVIOUS_PINS.append(('app.js', '85d15b081e9a6d5714e7860d754d87c571578f77dd40ca7bef2ff231355d0c83'))

# 2026-11-27: honest Service Mode activation reporting. The failure panel now reads
# modification_state (modified / unknown / untouched) instead of a boolean, so it no
# longer tells the operator "the key was installed, retry is safe" when the outcome is
# only unknown. Backend-driven text in the existing .notice.warn; no CSS, navigation,
# markup or receiver-operation change. Required by the codex review of receiver-change
# reporting (finding 3).
PREVIOUS_PINS.append(('app.js', 'a85d051e6be779b16894e6b21f8c78fbc610e290ea909c612f56602c3b9793eb'))

# 2026-11-27 (refinement): only an explicit 'untouched' now renders "not modified";
# an absent/unrecognised modification_state renders uncertainty copy instead of
# asserting the receiver was unchanged, and the ambiguous message no longer claims a
# privileged session was reached. Failure-panel text only. (codex round-3 finding 2.)
PREVIOUS_PINS.append(('app.js', 'ac2672d2238b525e893b89dae4e11f66e11001afa9a5b375663aecf2ed5e0f8c'))
PREVIOUS_PINS.append(('index.html', '10ed51af4a5e2d687acbe6fc1b6c8780f17a42a4e6ccf8a8ee7e0841823e4f5f'))
PREVIOUS_PINS.append(('app.js', '2c97ab396550320d8d91abc700f4918751d0c6967b351973568c26192f402674'))
PREVIOUS_PINS.append(('app.js', 'f9309ae334f41e5dfea3d3df2d90da7630b2af3f7b712a06c851801f0ff006cc'))
# 2026-11-29: Service Mode success/failure status is now colour-coded — "Set up and
# verified" / "Already set up (verified)" render green (val 'good'), "Did not complete"
# red (val 'bad'), matching the app's convention that a success reads green. app.js only.
PREVIOUS_PINS.append(('app.js', '59e666b1a303cb7d6219b611d36a5f3f66d953f560da0f610201ce8ddc0e9d1e'))
# 2026-11-29: refresh the stale index.html pin to its as-committed digest (owner-authorized
# pre-existing-pin refresh). Commit 891cc0b intentionally changed index.html (MAX reconnect +
# VRX-only Widget Layout) without updating this pin; no new UI change here.
PREVIOUS_PINS.append(('index.html', 'eb42efa6bec92852f37331f3de962125743c16ca67c17389e95ac0a2783a144d'))
# 2026-11-29: Settings -> Advanced gains a SERVICE MODE KEY control (Portable Access Key
# default vs Windows-protected). app.js only; reuses .setting-row/.segmented, no CSS change.
# Pin is the merge of this change with the concurrent typography update.
PREVIOUS_PINS.append(('app.js', '729345e369001dc670f2555c8dc65439b4e567efbcbee7148aac684fd854238f'))

# 2026-11-29: port Codex's Service Mode enrollment status (loadServiceEnrollment + the
# Enrollment ACTIVE/INACTIVE row + read-only /api/service-mode/local/status?view=enrollment
# handler) from the private AC+ branch onto the shared main baseline, alongside portable keys.
PREVIOUS_PINS.append(('app.js', '553b7304a3e8eea12dc2f79f092c61c948efb4b59293678f162e511245f33c1a'))

# Widget Manager actions require the current receiver boot.
PREVIOUS_PINS.append(('domains/widget_catalog.js', 'f39d9a7b5211f4a5306bc95db3be94124a6962c4abf917ddf92fab75fde88ee5'))

# Receiver lifecycle actions come from the current boot's host contract.
PREVIOUS_PINS.append(('domains/widget_catalog.js', '1516e73f724eaed018a76d64cfb250b01eddb84990d56cc5627be0c157020fd8'))

# Direct import action for import-only widget rows.
PREVIOUS_PINS.append(('domains/widget_catalog.js', '9fa8b9923548d3758e84180542ede17a91a367a6ad211f1c5c54a728b991cb32'))

# Distinguish Tracker desktop operation from receiver lifecycle.
PREVIOUS_PINS.append(('domains/widget_catalog.js', 'f0811cc0f7f9dcb73afdf223f3c92d0190a6c49a285d186cbf60ff96663c1dd3'))

# Tracker opens inside the Widgets section.
PREVIOUS_PINS.append(('domains/widget_catalog.js', '036fa35cf1c942123eef99fe5a46234a0ea0c2d389a45c0aac94a22fb01244ec'))

PREVIOUS_PINS.append(('domains/widget_catalog.js', '6dddb66ff54b2c92c3224af849ce5b99269fb065fb78ebce4670c8b9285d530e'))

PREVIOUS_PINS.append(('app.js', '68f9b4478431553d95f2e72f361dd5e544b6cb40ceff9e6a5bec7302bad840ae'))

# Restore USB aircraft enrollment under Manage Fleet.
PREVIOUS_PINS.append(('app.js', '0735fc98d54e0c2bdbae1b694518d33b3271a2e60f3b5a430bffc49c33e453ee'))

# Show the existing-key verification path for Classic.
PREVIOUS_PINS.append(('app.js', '3857a470386bed753dc237ade251bd8061336431b83771a8dead0fa7db36ba98'))

PREVIOUS_PINS.append(("domains/widget_catalog.js", "6aeac513d33bc2ae959f36a6c0c7cffeb949889f314b1f86072617aece438969"))  # consolidate/widgets-max: identity-match verify fix

# Widget layout recovery and independent receiver-bound apply.
PREVIOUS_PINS.append(("app.js", "984855a005f7c922d988ec693c1661f3c3263409ffbc8bb01266c491551af389"))

# Preserve prior widget recovery candidate UI digest.
PREVIOUS_PINS.append(("app.js", "d34231d60a86c4f9920e38edaa8752737f89e23b3ec6c2afc0b98b17bd0e5da4"))

PREVIOUS_PINS.append(("domains/widget_catalog.js", "6de760615345ab4a7c889e31be4da7407e9a168376130845b136933b1a20ba80"))

# Preserve the pre-recovery Service Mode UI digest.
PREVIOUS_PINS.append(("app.js", "0814d6889a0d107b2895fc85e6171c84a991cdc39bd09a98df925eff8b86f09e"))

PREVIOUS_PINS.append(("app.js", "f450dc5e5f14e08946d346bc77ce54872bcd1da6860bf41bce8d2367fe91df17"))

# Preserve the host UI digest before the reviewed Tracker setting bridge.
PREVIOUS_PINS.append(("app.js", "cf4090c7bb69b2b07ccf571d6de7dda6e0d095862d44c1865cdcd094b162ad0b"))
PREVIOUS_PINS.append(("app.js", "f04b54b45c6589adb8f101587006354e930139c3e13fcc9fbad9b5c30b611092"))
PREVIOUS_PINS.append(("domains/widget_catalog.js", "c4f1a8ea91eaec6ed716a31a6a1e5e4204244790e2b36a24047c19311f102798"))
