# Moduuli 08: Käytännön harjoituksia Microsoft Foundry Localilla – täydellinen kehittäjän työkalupakki

## Yleiskatsaus

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) edustaa reunalaskennan tekoälykehityksen seuraavaa sukupolvea. Se tarjoaa kehittäjille tehokkaat työkalut tekoälysovellusten rakentamiseen, käyttöönottoon ja skaalaamiseen paikallisesti sekä saumattomaan integrointiin Azure AI Foundryn kanssa. Tässä moduulissa käsitellään kattavasti Foundry Localia asennuksesta edistyneeseen agenttikehitykseen.

**Keskeiset teknologiat:**
- Microsoft Foundry Local CLI ja SDK
- Azure AI Foundry -integraatio
- Päätelaitteessa suoritettava mallipäättely
- Paikallinen mallien välimuisti ja optimointi
- Agenttipohjaiset arkkitehtuurit

## Oppimistavoitteet

Suorittamalla tämän moduulin opit:

- **Hallitse Foundry Local**: Asentamaan ja määrittämään sen sekä optimoimaan sen Windows 11 -kehitystä varten
- **Ota käyttöön erilaisia malleja**: Suorittamaan phi-, qwen-, deepseek- ja GPT-malleja paikallisesti CLI-komennoilla
- **Rakenna tuotantovalmiita ratkaisuja**: Luomaan tekoälysovelluksia edistyneellä kehotetekniikalla ja dataintegraatiolla
- **Hyödynnä avoimen lähdekoodin ekosysteemiä**: Integroimaan Hugging Face -malleja ja yhteisön kontribuutioita
- **Kehitä tekoälyagentteja**: Rakentamaan älykkäitä agentteja, joissa on maadoitus- ja orkestrointiominaisuudet
- **Toteuta yritystason malleja**: Luomaan modulaarisia ja skaalautuvia tekoälyratkaisuja tuotantokäyttöön

## Istunnon rakenne

### [1: Aloittaminen Foundry Localilla](./01.FoundryLocalSetup.md)
**Painopiste**: Asennus, CLI-määritys, mallien käyttöönotto ja laitteisto-optimointi

**Keskeiset aiheet**: Täydellinen asennus • CLI-komennot • Mallien välimuisti • Laitteistokiihdytys • Usean mallin käyttöönotto

**Esimerkki**: [REST Chat -pika-aloitus](./samples/01/README.md) • [OpenAI SDK -integraatio](./samples/02/README.md) • [Mallien etsiminen ja vertailuanalyysi](./samples/03/README.md)

**Kesto**: 2–3 tuntia | **Taso**: Aloittelija

---

### [2: Rakenna tekoälyratkaisuja Azure AI Foundryn avulla](./02.AzureAIFoundryIntegration.md)
**Painopiste**: Edistynyt kehotetekniikka, dataintegraatio ja pilviyhteydet

**Keskeiset aiheet**: Kehotetekniikka • Dataintegraatio • Azure-työnkulut • Suorituskyvyn optimointi • Valvonta

**Esimerkki**: [Chainlit RAG -sovellus](./samples/04/README.md)

**Kesto**: 2–3 tuntia | **Taso**: Keskitaso

---

### [3: Avoimen lähdekoodin mallit Foundry Localissa](./03.OpenSourceModels.md)
**Painopiste**: Hugging Face -integraatio, BYOM-strategiat ja yhteisön mallit

**Keskeiset aiheet**: HuggingFace-integraatio • Oman mallin tuominen • Model Mondays -katsaukset • Yhteisön kontribuutiot • Mallin valinta

**Esimerkki**: [Moniagenttien orkestrointi](./samples/05/README.md)

**Kesto**: 2–3 tuntia | **Taso**: Keskitaso

---

### [4: Tutustu uusimpiin malleihin](./04.CuttingEdgeModels.md)
**Painopiste**: LLM:t ja SLM:t, EdgeAI-toteutus ja edistyneet demot

**Keskeiset aiheet**: Mallien vertailu • Päätelaitteen ja pilven päättely • Phi + ONNX Runtime • Chainlit RAG -sovellus • WebGPU-optimointi

**Esimerkki**: [Mallit työkaluina -reititin](./samples/06/README.md)

**Kesto**: 3–4 tuntia | **Taso**: Edistynyt

---

### [5: Rakenna tekoälypohjaisia agentteja nopeasti](./05.AIPoweredAgents.md)
**Painopiste**: Agenttiarkkitehtuurit, järjestelmäkehotteet, maadoitus ja orkestrointi

**Keskeiset aiheet**: Agenttien suunnittelumallit • Järjestelmäkehotteiden suunnittelu • Maadoitustekniikat • Moniagenttijärjestelmät • Tuotantokäyttöönotto

**Esimerkki**: [Moniagenttien orkestrointi](./samples/05/README.md) • [Edistynyt moniagenttijärjestelmä](./samples/09/README.md)

**Kesto**: 3–4 tuntia | **Taso**: Edistynyt

---

### [6: Foundry Local – mallit työkaluina](./06.ModelsAsTools.md)
**Painopiste**: Modulaariset tekoälyratkaisut, yritystason skaalautuvuus ja tuotantokäytännöt

**Keskeiset aiheet**: Mallit työkaluina • Käyttöönotto päätelaitteessa • SDK/API-integraatio • Yritysarkkitehtuurit • Skaalausstrategiat

**Esimerkki**: [Mallit työkaluina -reititin](./samples/06/README.md) • [Foundry Tools -kehys](./samples/10/README.md)

**Kesto**: 3–4 tuntia | **Taso**: Asiantuntija

---

### [7: Suoran API-integraation mallit](./samples/07/README.md)
**Painopiste**: Puhdas REST API -integraatio ilman SDK-riippuvuuksia, mikä mahdollistaa parhaan hallinnan

**Keskeiset aiheet**: HTTP-asiakkaan toteutus • Mukautettu todennus • Mallin kunnon valvonta • Virtaavat vastaukset • Tuotantokäytön virheenkäsittely

**Esimerkki**: [Suora API-asiakas](./samples/07/README.md)

**Kesto**: 2–3 tuntia | **Taso**: Keskitaso

---

### [8: Windows 11:n natiivi keskustelusovellus](./samples/08/README.md)
**Painopiste**: Modernien natiivien keskustelusovellusten rakentaminen Foundry Local -integraatiolla

**Keskeiset aiheet**: Electron-kehitys • Fluent Design System • Natiivi Windows-integraatio • Reaaliaikainen virtaus • Keskustelukäyttöliittymän suunnittelu

**Esimerkki**: [Windows 11 -keskustelusovellus](./samples/08/README.md)

**Kesto**: 3–4 tuntia | **Taso**: Edistynyt

---

### [9: Edistynyt moniagenttien orkestrointi](./samples/09/README.md)
**Painopiste**: Kehittynyt agenttien koordinointi, erikoistunut tehtävien delegointi ja yhteistyöhön perustuvat tekoälytyönkulut

**Keskeiset aiheet**: Älykäs agenttien koordinointi • Funktiokutsumallit • Agenttien välinen viestintä • Työnkulkujen orkestrointi • Laadunvarmistusmekanismit

**Esimerkki**: [Edistynyt moniagenttijärjestelmä](./samples/09/README.md)

**Kesto**: 4–5 tuntia | **Taso**: Asiantuntija

---

### [10: Foundry Local työkalukehyksenä](./samples/10/README.md)
**Painopiste**: Työkalupainotteinen arkkitehtuuri Foundry Localin integroimiseen olemassa oleviin sovelluksiin ja kehyksiin

**Keskeiset aiheet**: LangChain-integraatio • Semantic Kernel -funktiot • REST API -kehykset • CLI-työkalut • Jupyter-integraatio • Tuotantokäyttöönoton mallit

**Esimerkki**: [Foundry Tools -kehys](./samples/10/README.md)

**Kesto**: 4–5 tuntia | **Taso**: Asiantuntija

## Edellytykset

Foundry Local määrittää oletusarvoisesti dynaamisen portin. Python-esimerkit, jotka käyttävät v2
SDK:ta, käynnistävät valinnaisen HTTP-palvelun ja lukevat sen URL-osoitteen kohteesta `manager.urls`; ulkoiset
asiakasohjelmat saattavat tarvita portin, jonka ilmoittaa `foundry server status`.

### Järjestelmävaatimukset
- **Käyttöjärjestelmä**: Windows 11 (22H2 tai uudempi)
- **Muisti**: 16 Gt RAM-muistia (Suurempia malleja varten suositellaan 32 Gt:a)
- **Tallennustila**: 50 Gt vapaata tilaa mallien välimuistille
- **Laitteisto**: Suositellaan NPU:lla varustettua laitetta (Copilot+ PC), GPU valinnainen
- **Verkko**: Nopea internetyhteys mallien ensimmäistä latausta varten

### Kehitysympäristö
- Visual Studio Code ja AI Toolkit -laajennus
- Python 3.11–3.13 ja pip (yhteensopiva jaetun Module08-vaatimustiedoston kanssa)
- Git versionhallintaan
- PowerShell tai komentokehote
- Azure CLI (valinnainen pilvi-integraatiota varten)

### Tietopohjan edellytykset
- Tekoälyn perusteiden ymmärtäminen/ML-käsitteet
- Komentorivin käytön perusteet
- Python-ohjelmoinnin perusteet
- REST API -käsitteet
- Kehotteiden ja mallipäättelyn perustuntemus

## Moduulin aikataulu

**Osioiden arvioitu kokonaiskesto**: 28–38 tuntia, kun kaikkien kymmenen osion arvioidut kestot lasketaan yhteen. Useissa osioissa hyödynnetään samoja esimerkkejä, joten summa ei vastaa kaikkien yksilöllisten esimerkkien suorittamiseen tarvittavaa aikaa, jos kukin tehdään vain kerran.

| Istunto | Painopistealue | Esimerkit | Aika | Vaativuus |
|---------|------------|---------|------|------------|
|  1 | Asennus ja perusteet | 01, 02, 03 | 2–3 tuntia | Aloittelija |
|  2 | Tekoälyratkaisut | 04 | 2–3 tuntia | Keskitaso |
|  3 | Avoin lähdekoodi | 05 | 2–3 tuntia | Keskitaso |
|  4 | Edistyneet mallit | 06 | 3–4 tuntia | Edistynyt |
|  5 | Tekoälyagentit | 05, 09 | 3–4 tuntia | Edistynyt |
|  6 | Yritystason työkalut | 06, 10 | 3–4 tuntia | Asiantuntija |
|  7 | Suora API-integraatio | 07 | 2–3 tuntia | Keskitaso |
|  8 | Windows 11 -keskustelusovellus | 08 | 3–4 tuntia | Edistynyt |
|  9 | Edistynyt moniagenttijärjestelmä | 09 | 4–5 tuntia | Asiantuntija |
| 10 | Työkalukehys | 10 | 4–5 tuntia | Asiantuntija |

## Keskeiset resurssit

**Virallinen dokumentaatio:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - Lähdekoodi ja viralliset esimerkit
- [Azure AI Foundry -dokumentaatio](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Kattava asennus- ja käyttöopas
- [Model Mondays -sarja](https://aka.ms/model-mondays) - Viikoittaiset malliesittelyt ja opetusohjelmat

**Yhteisö ja tuki:**
- [Foundry Local -keskustelut](https://github.com/microsoft/Foundry-Local/discussions) - Yhteisön kysymykset ja vastaukset sekä ominaisuuspyynnöt
- [Microsoft AI Developer Community](https://techcommunity.microsoft.com/category/artificialintelligence) - Uusimmat uutiset ja parhaat käytännöt

## Oppimistulokset

Suoritettuasi tämän moduulin osaat:

### Tekninen osaaminen
- **Ota käyttöön ja hallitse**: Foundry Local -asennuksia kehitys- ja tuotantoympäristöissä
- **Integroi malleja**: Työskentele saumattomasti erilaisten malliperheiden kanssa Microsoftilta, Hugging Facelta ja yhteisöltä
- **Rakenna sovelluksia**: Luo tuotantovalmiita tekoälysovelluksia, joissa on edistyneitä ominaisuuksia ja optimointeja
- **Kehitä agentteja**: Toteuta kehittyneitä tekoälyagentteja, joissa on maadoitus, päättely ja työkalujen integrointi

### Strateginen ymmärrys
- **Arkkitehtuurivalinnat**: Tee perusteltuja valintoja paikallisen ja pilvipohjaisen käyttöönoton välillä
- **Suorituskyvyn optimointi**: Optimoi päättelyn suorituskyky eri laitteistokokoonpanoissa
- **Skaalaus yrityskäyttöön**: Suunnittele sovelluksia, jotka skaalautuvat paikallisista prototyypeistä yrityskäyttöönottoihin
- **Tietosuoja ja tietoturva**: Toteuta yksityisyyttä suojaavia tekoälyratkaisuja paikallisella päättelyllä

### Innovointikyvykkyys
- **Nopea prototypointi**: Rakenna ja testaa nopeasti tekoälysovelluskonsepteja kaikkien 10 esimerkkimallin avulla
- **Yhteisöintegraatio**: Hyödynnä avoimen lähdekoodin malleja ja osallistu ekosysteemin kehittämiseen
- **Edistyneet mallit**: Toteuta uusimpia tekoälymalleja, kuten RAG, agentit ja työkalujen integrointi
- **Kehysten hallinta**: Asiantuntijatason integraatio LangChainin, Semantic Kernelin, Chainlitin ja Electronin kanssa
- **Tuotantokäyttöönotto**: Ota käyttöön skaalautuvia tekoälyratkaisuja paikallisista prototyypeistä yritysjärjestelmiin
- **Tulevaisuuteen valmis kehitys**: Rakenna sovelluksia, jotka ovat valmiita uusiin tekoälyteknologioihin ja -malleihin

## Aloittaminen

1. **Ympäristön määritys**: Varmista, että käytössäsi on Windows 11 ja suositeltu laitteisto (katso edellytykset)
2. **Asenna Foundry Local**: Asenna ja määritä se kokonaan istunnon 1 ohjeiden mukaan
3. **Suorita esimerkki 01**: Aloita REST API -integraation perusteista varmistaaksesi määrityksen toimivuuden
4. **Etene esimerkeissä**: Suorita esimerkit 01–10 kattavan osaamisen saavuttamiseksi

## Menestymisen mittarit

Seuraa edistymistäsi kaikissa kymmenessä kattavassa esimerkissä:

### Perustaso (Esimerkit 01–03)
- [ ] Asenna ja määritä Foundry Local onnistuneesti
- [ ] Toteuta REST API -integraatio (Esimerkki 01)
- [ ] Toteuta OpenAI SDK -yhteensopivuus (Esimerkki 02)
- [ ] Etsi malleja ja tee niille vertailuanalyysi (Esimerkki 03)

### Sovellustaso (Esimerkit 04–06)
- [ ] Ota käyttöön ja suorita vähintään neljä eri malliperhettä
- [ ] Rakenna toimiva RAG-keskustelusovellus (Esimerkki 04)
- [ ] Luo moniagenttien orkestrointijärjestelmä (Esimerkki 05)
- [ ] Toteuta älykäs mallien reititys (Esimerkki 06)

### Edistyneen integraation taso (Esimerkit 07–10)
- [ ] Rakenna tuotantovalmis API-asiakas (Esimerkki 07)
- [ ] Kehitä Windows 11:n natiivi keskustelusovellus (Esimerkki 08)
- [ ] Toteuta edistynyt moniagenttijärjestelmä (Esimerkki 09)
- [ ] Luo kattava työkalukehys (Esimerkki 10)

### Osaamisen tunnusmerkit
- [ ] Suorita kaikki 10 esimerkkiä onnistuneesti ilman virheitä
- [ ] Mukauta vähintään kolme esimerkkiä tiettyihin käyttötapauksiin
- [ ] Ota vähintään kaksi esimerkkiä käyttöön tuotantoa vastaavissa ympäristöissä
- [ ] Osallistu esimerkkikoodin parantamiseen tai laajentamiseen
- [ ] Integroi Foundry Local -malleja omiin/ammatillisiin projekteihin

## Pika-aloitusopas – kaikki 10 esimerkkiä

### Ympäristön määritys (Pakollinen kaikille esimerkeille)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### Perustan keskeiset esimerkit (01-06)

**Esimerkki 01: REST Chat -pika-aloitus**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Esimerkki 02: OpenAI SDK -integraatio**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Esimerkki 03: Mallien etsiminen ja vertailuanalyysi**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Esimerkki 04: Chainlit RAG -sovellus**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Esimerkki 05: Moniagenttien orkestrointi**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Esimerkki 06: Mallit työkaluina -reititin**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Edistyneet integraatioesimerkit (07-10)

**Esimerkki 07: Suora API-asiakas**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**Esimerkki 08: Windows 11 -keskustelusovellus**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**Esimerkki 09: Edistynyt moniagenttijärjestelmä**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**Esimerkki 10: Foundry Tools -kehys**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### Yleisten ongelmien vianmääritys

**Foundry Local -yhteysvirheet**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Mallin latausongelmat**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Riippuvuusongelmat**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Yhteenveto

Tämä moduuli edustaa reunatekoälyn kehityksen terävintä kärkeä yhdistämällä Microsoftin yritystason työkalut avoimen lähdekoodin ekosysteemin joustavuuteen ja innovatiivisuuteen. Kun hallitset Foundry Localin kaikkien 10 kattavan esimerkin avulla, olet tekoälysovellusten kehityksen eturintamassa.

**Kattava oppimispolku:**
- **Perusteet** (Esimerkit 01–03): API-integraatio ja mallien hallinta
- **Sovellukset** (Esimerkit 04–06): RAG, agentit ja älykäs reititys 
- **Edistyneet aiheet** (Esimerkit 07–10): tuotantokehykset ja yritystason integraatio

Azure OpenAI -integraatiota varten (Istunto 2), katso tarvittavat ympäristömuuttujat ja API-versioasetukset kunkin esimerkin README-tiedostosta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->