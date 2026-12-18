# Peatükk 03: väikeste keelemudelite juurutamine (SLM-id)

Selles põhjalikus peatükis käsitletakse väikeste keelemudelite täielikku elutsüklit (SLM-ide) juurutamisel, hõlmates teoreetilisi aluseid, praktilisi rakendusstrateegiaid ja tootmiskeskkonnaks valmis konteinerlahendusi. Peatükk koosneb kolmest järjestikust osast, mis viivad lugeja põhikontseptsioonidest keerukate juurutusstsenaariumideni.

## Peatüki ülesehitus ja õpiteekond

### **[1. osa: SLM-ide edasijõudnud õppimine – alused ja optimeerimine](./01.SLMAdvancedLearning.md)**
Esimeses osas luuakse teoreetiline alus väikeste keelemudelite ja nende strateegilise tähtsuse mõistmiseks servtehisintellekti juurutamisel. Selles osas käsitletakse järgmist:

- **Parameetrite klassifitseerimise raamistik**: SLM-ide kategooriate üksikasjalik käsitlus alates mikro-SLM-idest (100M–1,4B parameetrit) kuni keskmise suurusega SLM-ideni (14B–30B parameetrit), keskendudes konkreetselt mudelitele Phi-4-mini-3.8B, Qwen3 seeria ja Google Gemma3 ning analüüsides iga mudeliklassi riistvaranõudeid ja mälumahtu
- **Täiustatud optimeerimistehnikad**: Põhjalik ülevaade kvantimismeetoditest Llama.cpp, Microsoft Olive’i ja Apple MLX-i raamistike abil, sealhulgas tipptasemel BitNETi 1-bitine kvantimine koos praktiliste koodinäidetega, mis tutvustavad kvantimisprotsesse ja võrdlustulemusi
- **Mudelihanke strateegiad**: Hugging Face’i ökosüsteemi ja Azure AI Foundry mudelikataloogi põhjalik analüüs ettevõtetele mõeldud SLM-ide juurutamiseks koos koodinäidetega mudelite programmiliseks allalaadimiseks, valideerimiseks ja vormingu teisendamiseks
- **Arendaja API-d**: Koodinäited Pythonis, C++-is ja C-s# näitavad, kuidas mudeleid laadida, järeldusi teha ja neid integreerida populaarsete raamistikega, nagu PyTorch, TensorFlow ja ONNX Runtime

See sissejuhatav osa rõhutab töö tõhususe, juurutamise paindlikkuse ja kulutõhususe tasakaalu, mis muudab SLM-id servandmetöötluse jaoks ideaalseks. Lisaks tuuakse praktilisi koodinäiteid, mida arendajad saavad oma projektides otse rakendada.

### **[2. osa: juurutamine kohalikus keskkonnas – privaatsus esikohal](./02.DeployingSLMinLocalEnv.md)**
Teises osas liigutakse teoorialt praktilise rakendamise juurde, keskendudes kohaliku juurutamise strateegiatele, mis seavad esikohale andmesuveräänsuse ja tööalase sõltumatuse. Peamised teemad on järgmised:

- **Universaalne Ollama platvorm**: Platvormideülese juurutamise põhjalik käsitlus, keskendudes arendajasõbralikele töövoogudele, mudeli elutsükli haldamisele ja Modelfiles-failide kaudu kohandamisele, sealhulgas täielikud REST API integratsiooni näited ja CLI automatiseerimisskriptid
- **Microsoft Foundry Local**: Ettevõtetele mõeldud juurutuslahendused ONNX-il põhineva optimeerimise, Windows ML-i integratsiooni ja põhjalike turbefunktsioonidega, koos C# ja Pythoni koodinäidetega natiivsete rakendustega integreerimiseks
- **Võrdlev analüüs**: Raamistike üksikasjalik võrdlus, mis hõlmab tehnilist arhitektuuri, jõudlusnäitajaid ja kasutusjuhtude optimeerimise juhiseid, samuti võrdluskood järelduskiiruse ja mälukasutuse hindamiseks eri riistvaral
- **API integratsioon**: Näidisrakendused, mis näitavad, kuidas luua kohalikke SLM-juurutusi kasutades veebiteenuseid, vestlusrakendusi ja andmetöötluse töövooge, koos koodinäidetega Node.js-i, Python Flaski/FastAPI ja ASP.NET Core’i jaoks
- **Testimisraamistikud**: Mudelile kvaliteedi tagamiseks kasutatavad automatiseeritud testimismeetodid, sealhulgas SLM-i rakenduste ühik- ja integratsioonitestide näited

Selles osas antakse praktilisi juhiseid organisatsioonidele, kes soovivad rakendada privaatsust säilitavaid tehisintellekti lahendusi, säilitades samal ajal täieliku kontrolli juurutuskeskkonna üle. Kaasas on kasutusvalmis koodinäited, mida arendajad saavad oma vajadustele kohandada.

### **[3. osa: pilve juurutamine konteinerites – tootmiskeskkonna lahendused](./03.DeployingSLMinCloud.md)**
Viimases osas jõutakse täiustatud konteinerpõhiste juurutusstrateegiateni, mille peamine juhtumiuuring on Microsofti Phi-4-mini-instruct. Selles osas käsitletakse järgmist:

- **vLLM-i juurutamine**: Suure jõudlusega järelduste optimeerimine OpenAI-ga ühilduvate API-de, täiustatud GPU-kiirenduse ja tootmiskeskkonna nõuetele vastava konfiguratsiooniga, sealhulgas täielikud Dockerfile’id, Kubernetes’i manifestid ja jõudluse häälestamise parameetrid
- **Ollama konteinerite orkestreerimine**: Lihtsustatud juurutustöövood Docker Compose’i, mudeli optimeeritud variantide ja veebiliidese integratsiooniga, koos CI//CD-konveieri näidetega automatiseeritud juurutamiseks ja testimiseks
- **ONNX Runtime’i teostus**: Servseadmete jaoks optimeeritud juurutamine põhjaliku mudelite teisendamise, kvantimisstrateegiate ja platvormidevahelise ühilduvusega, sealhulgas üksikasjalikud koodinäited mudelite optimeerimiseks ja juurutamiseks
- **Seire ja jälgitavus**: Prometheuse/ja Grafana armatuurlaudade juurutamine kohandatud mõõdikutega SLM-i jõudluse jälgimiseks, sealhulgas häireseadistused ja logide koondamine
- **Koormuse tasakaalustamine ja skaleerimine**: Praktilised näited horisontaalse ja vertikaalse skaleerimise strateegiatest koos automaatse skaleerimise seadistustega, mis põhinevad CPU/ja GPU kasutusel ning päringumustritel
- **Turbe tugevdamine**: Konteinerite turbe parimad tavad, sealhulgas õiguste piiramine, võrgupoliitikad ning API-võtmete ja mudelite juurdepääsumandaatide saladuste haldamine

Iga juurutusviisi juures esitatakse täielikud konfiguratsiooninäited, testimisprotseduurid, tootmiskeskkonnaks valmisoleku kontrollnimekirjad ja taristu koodina mallid, mida arendajad saavad oma juurutustöövoogudes otse kasutada.

## Peamised õpitulemused

Peatüki läbimise järel oskavad lugejad järgmist:

1. **Mudelite strateegiline valimine**: Parameetripiiride mõistmine ja sobivate SLM-ide valimine ressursipiirangute ning jõudlusnõuete põhjal
2. **Optimeerimise valdamine**: Täiustatud kvantimistehnikate rakendamine eri raamistikes, et saavutada jõudluse ja tõhususe optimaalne tasakaal
3. **Juurutamise paindlikkus**: Valik kohalike, privaatsusele keskenduvate lahenduste ja skaleeritavate konteinerjuurutuste vahel vastavalt organisatsiooni vajadustele
4. **Tootmiskeskkonnaks valmisolek**: Seire-, turbe- ja skaleerimissüsteemide seadistamine ettevõtte tasemel SLM-ide juurutamiseks

## Praktiline fookus ja tegelikud rakendused

Peatükk on läbivalt tugevalt praktilise suunitlusega ning sisaldab järgmist:

- **Praktilised näited**: Täielikud konfiguratsioonifailid, API-de testimise protseduurid ja juurutusskriptid
- **Jõudluse võrdlusanalüüs**: Järelduskiiruse, mälukasutuse ja ressursinõuete üksikasjalikud võrdlused
- **Turvakaalutlused**: Ettevõtte tasemel turbetavad, vastavusraamistikud ja andmekaitsestrateegiad
- **Parimad tavad**: Tootmiskeskkonnas end tõestanud juhised seireks, skaleerimiseks ja hoolduseks

## Tulevikku vaatav käsitlus

Peatüki lõpus vaadeldakse tulevikku suunatud suundumusi, sealhulgas järgmisi:

- Täiustatud mudeliarhitektuurid parema tõhususega
- Tihedam riistvaraline integratsioon spetsiaalsete tehisintellekti kiirenditega
- Ökosüsteemi areng standardiseerimise ja koostalitlusvõime suunas
- Ettevõtete kasutuselevõtu suundumused, mida kujundavad privaatsus- ja vastavusnõuded

See põhjalik lähenemisviis tagab, et lugejad oskavad toime tulla nii praeguste SLM-ide juurutamise väljakutsetega kui ka tulevaste tehnoloogiliste arengutega ning teha teadlikke otsuseid, mis vastavad nende organisatsiooni konkreetsetele vajadustele ja piirangutele.

Peatükk on nii praktiline juhend koheseks rakendamiseks kui ka strateegiline abimaterjal tehisintellekti juurutamise pikaajaliseks kavandamiseks. See rõhutab võimekuse, tõhususe ja tööalase tipptaseme kriitilist tasakaalu, mis iseloomustab edukat SLM-ide juurutamist.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->