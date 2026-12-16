# EdgeAI aloittelijoille – työpaja

> **Käytännönläheinen oppimispolku tuotantovalmiiden Edge AI -sovellusten rakentamiseen**
>
> Ota paikallinen tekoälyn käyttöönotto haltuun Microsoft Foundry Localin avulla – ensimmäisestä chat completionista monen agentin orkestrointiin kuudessa etenevässä osiossa.

---

## 🎯 Johdanto

Tervetuloa **EdgeAI aloittelijoille -työpajaan** – käytännönläheiseen oppaaseen, jonka avulla rakennat älykkäitä sovelluksia, jotka toimivat kokonaan paikallisella laitteistolla. Työpaja muuttaa teoreettiset Edge AI -käsitteet käytännön taidoiksi asteittain haastavampien harjoitusten avulla. Harjoituksissa käytetään Microsoft Foundry Localia ja pieniä kielimalleja (SLM:t).

### Miksi tämä työpaja?

**Edge AI -vallankumous on täällä**

Organisaatiot kaikkialla siirtyvät pilvestä riippuvaisesta tekoälystä reunalaskentaan kolmesta tärkeästä syystä:

1. **Tietosuoja ja vaatimustenmukaisuus** – käsittele arkaluonteisia tietoja paikallisesti lähettämättä niitä pilveen (HIPAA, GDPR, finanssialan säädökset)
2. **Suorituskyky** – poista verkkoviive (50–500 ms paikallisesti vs. 500–2000 ms pilvipalvelun edestakaisessa tiedonsiirrossa)
3. **Kustannusten hallinta** – poista tokenikohtaiset API-kustannukset ja skaalaa ilman pilvipalvelukuluja

**Edge AI toimii kuitenkin eri tavalla**

Tekoälyn suorittaminen omissa tiloissa edellyttää uusia taitoja:
- Mallien valinta ja optimointi resurssirajoitteita varten
- Paikallisten palvelujen hallinta ja laitteistokiihdytys
- Kehotesuunnittelu pienemmille malleille
- Tuotantokäyttöönoton käytännöt reunalaitteille

**Tämä työpaja tarjoaa nämä taidot**

Kuuden tiiviin osuuden aikana etenet paikallisen chat-esimerkin perusteista mallien vertailuun, tiedonhakuun ja monen agentin käytäntöihin. Voit valita valinnaiset harjoitukset laitteistosi ja käytettävissä olevan ajan mukaan.

---

## 📚 Oppimistavoitteet

Työpajan suoritettuasi osaat:

### Keskeiset osaamisalueet
1. **Ottaa paikallisia tekoälypalveluja käyttöön ja hallita niitä**
   - Asentaa ja määrittää Microsoft Foundry Localin
   - Valita reunakäyttöön sopivia malleja
   - Hallita mallin elinkaarta (ladata, ottaa käyttöön, tallentaa välimuistiin)
   - Seurata resurssien käyttöä ja optimoida suorituskykyä

2. **Rakentaa tekoälypohjaisia sovelluksia**
   - Toteuttaa paikallisesti OpenAI-yhteensopivia chat completion -kutsuja
   - Suunnitella tehokkaita kehotteita pienille kielimalleille
   - Käsitellä suoratoistovastauksia käyttökokemuksen parantamiseksi
   - Integroida paikallisia malleja olemassa oleviin sovelluksiin

3. **Luoda RAG- (Retrieval Augmented Generation) järjestelmiä**
   - Rakentaa semanttista hakua upotusten avulla
   - Perustaa LLM-vastaukset alakohtaiseen tietämykseen
   - Arvioida RAG-järjestelmän laatua alan vakiomittareilla
   - Skaalata prototyypistä tuotantoon

4. **Optimoida mallien suorituskykyä**
   - Vertailla useita malleja käyttötapaustasi varten
   - Mittaa viivettä, läpimenoa ja ensimmäisen tokenin saapumisaikaa
   - Valitse sopivimmat mallit nopeuden/ja laadun välisten kompromissien perusteella
   - Vertaa SLM- ja LLM-mallien kompromisseja todellisissa tilanteissa

5. **Orkestroida usean agentin järjestelmiä**
   - Suunnitella eri tehtäviin erikoistuneita agentteja
   - Toteuttaa agenttien muistia ja kontekstinhallintaa
   - Koordinoida agentteja monimutkaisissa työnkuluissa
   - Reitittää pyynnöt älykkäästi useiden mallien välillä

6. **Ottaa käyttöön tuotantovalmiita ratkaisuja**
   - Toteuttaa virheenkäsittelyä ja uudelleenyrityslogiikkaa
   - Seurata tokenien käyttöä ja järjestelmäresursseja
   - Rakentaa skaalautuvia arkkitehtuureja mallit työkaluina -mallilla
   - Suunnitella siirtymäpolkuja reunalaskennasta hybridiin (reuna + pilvi)

---

## 🎓 Oppimistulokset

### Mitä rakennat

Työpajan päätteeksi olet toteuttanut seuraavat:

| Osio | Tuotos | Osoitetut taidot |
|---------|-------------|---------------------|
| **1** | Suoratoistoa tukeva chat-sovellus | Palvelun määritys, peruscompletionit, suoratoiston käyttökokemus |
| **2** | RAG-järjestelmä arviointeineen | Upotukset, semanttinen haku, laatumittarit |
| **3** | Usean mallin vertailutyökalusto | Suorituskyvyn mittaus, mallien vertailu |
| **4** | SLM- ja LLM-vertailija | Kompromissien analysointi, optimointistrategiat |
| **5** | Monen agentin orkestroija | Agenttien suunnittelu, muistinhallinta, koordinointi |
| **6** | Älykäs reititysjärjestelmä | Tarkoituksen tunnistus, mallin valinta, skaalautuvuus |

### Osaamismatriisi

| Taitotaso | Osio 1–2 | Osio 3–4 | Osio 5–6 |
|-------------|-------------|-------------|-------------|
| **Aloittelija** | ✅ Asennus ja perusteet | ⚠️ Haastavaa | ❌ Liian edistynyttä |
| **Keskitaso** | ✅ Nopea kertaus | ✅ Keskeinen oppisisältö | ⚠️ Lisähaastetta |
| **Edistynyt** | ✅ Sujuu nopeasti | ✅ Syventäminen | ✅ Tuotantokäytännöt |

### Työelämässä tarvittavat taidot

**Tämän työpajan jälkeen olet valmis:**

✅ **Rakentamaan yksityisyyden ensisijaiseksi asettavia sovelluksia**
- Terveydenhuollon sovellukset, jotka käsittelevät suojattuja terveystietoja/henkilökohtaisia tunnistetietoja paikallisesti
- Finanssipalvelut, joihin liittyy vaatimustenmukaisuusvaatimuksia
- Järjestelmät viranomaiskäyttöön, kun tarvitaan tietojen hallintaa omalla lainkäyttöalueella

✅ **Optimoimaan reunaympäristöjä varten**
- Rajallisin resurssein toimivat IoT-laitteet
- Ensisijaisesti offline-tilassa toimivat mobiilisovellukset
- Pienen viiveen reaaliaikaiset järjestelmät

✅ **Suunnittelemaan älykkäitä arkkitehtuureja**
- Monen agentin järjestelmät monimutkaisiin työnkulkuihin
- Reuna- ja pilvipalvelut yhdistävät käyttöönotot
- Kustannusoptimoitu tekoälyinfrastruktuuri

✅ **Johtamaan Edge AI -hankkeita**
- Arvioimaan Edge AI:n soveltuvuutta hankkeisiin
- Valitsemaan sopivia malleja ja kehyksiä
- Suunnittelemaan skaalautuvia paikallisia tekoälyratkaisuja

---

## 🗺️ Työpajan rakenne

### Osioiden yleiskatsaus (6 osiota × 30 minuuttia = 3 tuntia)

| Osio | Aihe | Painopiste | Kesto |
|---------|-------|-------|----------|
| **1** | Aloittaminen Foundry Localin kanssa | Asennus, toiminnan tarkistus, ensimmäiset completionit | 30 min |
| **2** | Tekoälyratkaisujen rakentaminen RAGin avulla | Kehotesuunnittelu, upotukset, arviointi | 30 min |
| **3** | Avoimen lähdekoodin mallit | Mallien löytäminen, vertailu, valinta | 30 min |
| **4** | Huippumallit | SLM vs. LLM, optimointi, kehykset | 30 min |
| **5** | Tekoälypohjaiset agentit | Agenttien suunnittelu, orkestrointi, muisti | 30 min |
| **6** | Mallit työkaluina | Reititys, ketjutus, skaalausstrategiat | 30 min |

---

## 🚀 Pika-aloitus

### Edellytykset

**Järjestelmävaatimukset:**
- **Käyttöjärjestelmä**: Windows 10/11, macOS 11+ tai Linux (Ubuntu 20.04+)
- **RAM-muisti**: Vähintään 8 Gt, suositus 16 Gt tai enemmän
- **Tallennustila**: Malleja varten vähintään 10 Gt vapaata tilaa
- **Suoritin**: Nykyaikainen suoritin, jossa on AVX2-tuki
- **Näytönohjain** (valinnainen): CUDA-yhteensopiva näytönohjain tai Qualcomm NPU kiihdytystä varten

**Ohjelmistovaatimukset:**
- **Python 3.11+** ([Lataa](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Asennusopas](#1-install-foundry-local))
- **Git** ([Lataa](https://git-scm.com/downloads))
- **Visual Studio Code** (suositeltu) ([Lataa](https://code.visualstudio.com/))

### Asennus kolmessa vaiheessa

#### 1. Asenna Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Varmista asennus:**
```bash
foundry --version
foundry server status
```

**Käynnistä tätä esimerkkiä varten Foundry Local määrittämällä portti erikseen**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Varmista, että se toimii:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Käytettävissä olevien mallien etsiminen**
Voit tarkistaa, mitkä mallit ovat käytettävissä Foundry Local -instanssissasi, kysymällä mallien päätepistettä:

```bash
# cmd/bash/powershell
foundry model list
```

Verkkopäätepisteen käyttäminen 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Kloonaa repositorio ja asenna riippuvuudet

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Suorita ensimmäinen esimerkkisi

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Onnistui!** Näet suoratoistovastauksen, joka käsittelee Edge AI:tä.

---

## 📦 Työpajan materiaalit

### Python-esimerkit

Asteittain eteneviä käytännön esimerkkejä, jotka havainnollistavat jokaista käsitettä:

| Osio | Esimerkki | Kuvaus | Suoritusaika |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Perus- ja suoratoistokeskustelu | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG ja upotukset | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | RAG-laadun arviointi | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Usean mallin vertailu | ~2–3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | SLM- ja LLM-vertailu | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Monen agentin järjestelmä | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Tarkoitukseen perustuva reititys | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Monivaiheinen putki | ~60 s |

### Jupyter-muistikirjat

Vuorovaikutteista tutkimista selitysten ja visualisointien avulla:

| Osio | Muistikirja | Kuvaus | Vaikeustaso |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Chatin perusteet ja suoratoisto | ⭐ Aloittelija |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | RAG-järjestelmän rakentaminen | ⭐⭐ Keskitaso |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | RAG-laadun arviointi | ⭐⭐ Keskitaso |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Mallien vertailu | ⭐⭐ Keskitaso |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Mallien vertailu | ⭐⭐ Keskitaso |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Agenttien orkestrointi | ⭐⭐⭐ Edistynyt |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Tarkoituksen mukainen reititys | ⭐⭐⭐ Edistynyt |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Putken orkestrointi | ⭐⭐⭐ Edistynyt |

### Dokumentaatio

Kattavat oppaat ja hakuteokset:

| Dokumentti | Kuvaus | Käyttötilanne |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Nopeutettu asennusopas | Aloitat alusta |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Komentojen ja API:n pikaopas | Tarvitset nopeita vastauksia |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK:n käytännöt ja esimerkit | Kirjoitat koodia |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Ympäristömuuttujien opas | Määrität esimerkkejä |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Yleiset ongelmat ja niiden ratkaisut | Vianmääritys |

---

## 🎓 Suosituksia oppimispoluksi

### Aloittelijoille (3–4 tuntia)
1. ✅ Osio 1: Aloittaminen (keskity asennukseen ja perus-chat-toimintoihin)
2. ✅ Osio 2: RAG-perusteet (ohita aluksi arviointi)
3. ✅ Osio 3: Yksinkertainen vertailu (vain 2 mallia)
4. ⏭️ Jätä osiot 4–6 toistaiseksi väliin
5. 🔄 Palaa osioihin 4–6, kun olet rakentanut ensimmäisen sovelluksesi

### Keskitason kehittäjille (3 tuntia)
1. ⚡ Osio 1: Asennuksen nopea tarkistus
2. ✅ Osio 2: Täydellinen RAG-putki arviointeineen
3. ✅ Osio 3: Täysi vertailutyökalusto
4. ✅ Osio 4: Mallien optimointi
5. ✅ Osiot 5–6: Keskity arkkitehtuurikäytäntöihin

### Edistyneille ammattilaisille (2–3 tuntia)
1. ⚡ Osiot 1–3: Nopea kertaus ja tarkistus
2. ✅ Osio 4: Optimoinnin syväsukellus
3. ✅ Osio 5: Monen agentin arkkitehtuuri
4. ✅ Osio 6: Tuotantokäytännöt ja skaalaus
5. 🚀 Laajenna: Rakenna mukautettua reitityslogiikkaa ja hybridiympäristöjä

---

## Työpajan osiopaketti (Tiiviit 30 minuutin harjoitukset)

Jos noudatat tiivistettyä kuuden osion työpajamuotoa, käytä näitä erillisiä oppaita (kukin niistä vastaa yllä kuvattuja laajempia moduulidokumentteja ja täydentää niitä):

| Työpajan osio | Opas | Keskeinen painopiste |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Asenna, varmista toiminta, suorita phi ja GPT-OSS-20B, kiihdytys |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Kehotesuunnittelu, RAG-käytännöt, CSV- ja dokumenttipohjainen tietoperusta, migraatio |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face -integrointi, vertailu, mallin valinta |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM vs. LLM, WebGPU, Chainlit RAG, ONNX-kiihdytys |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Agenttien roolit, muisti, työkalut, orkestrointi |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Reititys, ketjutus, skaalauspolku Azureen |

Jokainen istuntotiedosto sisältää tiivistelmän, oppimistavoitteet, 30 minuutin demokulun, aloitusprojektin, validoinnin tarkistuslistan, vianmäärityksen ja viittaukset viralliseen Foundry Local Python SDK:hon.

### Esimerkkiskriptit

Asenna työpajan riippuvuudet (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Jos käytät Foundry Local -palvelua eri (Windows) koneella tai virtuaalikoneella kuin macOS:ssä, vie päätepiste ympäristömuuttujaksi:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Istunto | Skripti(t) | Kuvaus |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Palvelun käynnistys ja suoratoistokeskustelu |
| 2 | `samples/session02/rag_pipeline.py` | Minimaalinen RAG (muistinsisäiset upotukset) |
|   | `samples/session02/rag_eval_ragas.py` | RAG-arviointi ragas-mittareilla |
| 3 | `samples/session03/benchmark_oss_models.py` | Usean mallin viiveen ja läpimenon vertailu |
| 4 | `samples/session04/model_compare.py` | SLM:n ja LLM:n vertailu (viive ja esimerkkituloste) |
| 5 | `samples/session05/agents_orchestrator.py` | Kahden agentin tutkimus → toimituksellinen työnkulku |
| 6 | `samples/session06/models_router.py` | Tarkoitukseen perustuvan reitityksen demo |
|   | `samples/session06/models_pipeline.py` | Monivaiheinen suunnitelma/suorita/tarkenna-ketju |

### Ympäristömuuttujat (Kaikille esimerkeille yhteiset)

| Muuttuja | Käyttötarkoitus | Esimerkki |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Oletusarvoinen yksittäisen mallin alias perusesimerkeissä | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | SLM:n ja suuremman mallin eksplisiittinen valinta vertailua varten | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Pilkuilla eroteltu aliasluettelo vertailtavista malleista | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Vertailun toistokerrat mallia kohden | `3` |
| `BENCH_PROMPT` | Vertailussa käytettävä kehote | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers-upotusmalli | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | RAG-työnkulun testikyselyn ohitusarvo | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Agenttien työnkulun kyselyn ohitusarvo | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Tutkimusagentin mallialias | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Toimittaja-agentin mallialias (voi olla eri) | `gpt-oss-20b` |
| `SHOW_USAGE` | Kun `1`, tulostaa kunkin täydennyksen tunnisteiden käytön | `1` |
| `RETRY_ON_FAIL` | Kun `1`, yrittää uudelleen kerran tilapäisten keskusteluvirheiden yhteydessä | `1` |
| `RETRY_BACKOFF` | Sekunteina ilmaistu odotusaika ennen uutta yritystä | `1.0` |

Jos muuttujaa ei ole asetettu, skriptit käyttävät järkeviä oletusarvoja. Yhden mallin demoissa yleensä tarvitset vain `FOUNDRY_LOCAL_ALIAS`.

### Aputyökalumoduuli

Kaikissa esimerkeissä käytetään nyt yhteistä apufunktiota `samples/workshop_utils.py` joka tarjoaa:

* Välimuistiin tallennettu `FoundryLocalManager` + OpenAI-asiakkaan luonti
* `chat_once()` apufunktio valinnaisella uudelleenyrityksellä ja käytön tulostuksella
* Yksinkertainen tunnisteiden käytön raportointi (ota käyttöön komennolla `SHOW_USAGE=1`)

Tämä vähentää päällekkäisyyttä ja tuo esiin paikallisten mallien tehokkaan orkestroinnin parhaat käytännöt.

## Valinnaiset parannukset (Istuntojen väliset)

| Teema | Parannus | Istunnot | Ympäristömuuttujan / valitsin |
|-------|-------------|----------|--------------|
| Determinismi | Kiinteä lämpötila ja vakaat kehotesarjat | 1–6 | Aseta `temperature=0`, `top_p=1` |
| Tunnisteiden käytön näkyvyys | Yhdenmukainen kustannus/tehokkuuden opetus | 1–6 | `SHOW_USAGE=1` |
| Suoratoistona ensimmäinen tunniste | Koettu viivemittari | 1,3,4,6 | `BENCH_STREAM=1` (vertailu) |
| Uudelleenyritysten sietokyky | Kestää tilapäisen kylmäkäynnistyksen | Kaikki | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Monimalliset agentit | Erikoistuminen erilaisiin rooleihin | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Mukautuva reititys | Tarkoitus- ja kustannusheuristiikat | 6 | Laajenna reititintä eskalointilogiikalla |
| Vektorimuisti | Pitkäaikainen semanttinen muistaminen | 2,5,6 | Integroi FAISS/Chroma-upotusindeksi |
| Jälkien vienti | Auditointi ja arviointi | 2,5,6 | Lisää JSON-rivejä jokaisessa vaiheessa |
| Laatuarviointiperusteet | Laadullinen seuranta | 3–6 | Toissijaiset pisteytyskehotteet |
| Pikatestit | Nopea validointi ennen työpajaa | Kaikki | `python Workshop/tests/smoke.py` |

### Deterministinen pika-aloitus

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Samanlaisilla toistetuilla syötteillä tunnistemäärien pitäisi pysyä vakaina.

### RAG-arviointi (Istunto 2)

Käytä `rag_eval_ragas.py` vastausten relevanssin, uskollisuuden ja kontekstin täsmällisyyden laskemiseen pienellä synteettisellä aineistolla:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Laajenna antamalla suurempi JSONL-tiedosto, joka sisältää kysymyksiä, konteksteja ja oikeita vastauksia, ja muunna se sitten Hugging Face `Dataset`.

## CLI-komentojen tarkkuuden liite

Työpajassa käytetään tarkoituksella vain tällä hetkellä dokumentoituja / vakaita Foundry Local CLI -komentoja.

### Viitatut vakaat komennot

| Luokka | Komento | Käyttötarkoitus |
|----------|---------|---------|
| Ydin | `foundry --version` | Näytä asennettu versio |
| Palvelu | `foundry server start` | Käynnistä paikallinen palvelu (jos sitä ei käynnistetä automaattisesti) |
| Palvelu | `foundry server status` | Näytä palvelun tila |
| Mallit | `foundry model list` | Luettele luettelo / saatavilla olevat mallit |
| Mallit | `foundry model download <alias>` | Lataa mallin painot välimuistiin |
| Mallit | `foundry run <alias>` | Suorita malli; CLI lataa sen tarvittaessa |
| Mallit | `foundry model unload <alias>` | Poista malli muistista |
| Mallit | `foundry complete <model> "<prompt>"` | Lähetä kertaluonteinen kehote |
| Palvelu | `foundry server stop` | Pysäytä Foundry Local -palvelin |
| Välimuisti | `foundry cache remove <alias>` | Poista välimuistissa oleva malli |
| Välimuisti | `foundry cache list` | Luettele välimuistiin tallennetut (ladatut) mallit |

### Kertakehotteen malli

Vanhentuneen alikomennon sijaan `model chat` käytä:

```powershell
foundry complete <alias> "Your question here"
```

Tämä suorittaa yhden kehotteen/vastausjakson ja poistuu sitten.

### Poistetut / Vältettävät mallit

| Vanhentunut / Dokumentoimaton | Korvaava / Ohje |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Käytä tavallista `foundry model list` |
| `foundry model list --cached` | Käytä `foundry cache list` |
| `foundry model stats <model>` | Käytä vertailun Python-skriptiä ja käyttöjärjestelmän työkaluja (Tehtävienhallinta / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Vertailu ja telemetria

- Viive, p95, tunnisteet/sek: `samples/session03/benchmark_oss_models.py`
- Ensimmäisen tunnisteen viive (suoratoisto): aseta `BENCH_STREAM=1`
- Resurssien käyttö: käyttöjärjestelmän valvontatyökalut (Tehtävienhallinta, Activity Monitor, `nvidia-smi`).

Kun CLI:n telemetriakomennoista tulee vakaita upstream-projektissa, ne voidaan lisätä istuntojen Markdown-tiedostoihin vähäisin muutoksin.

### Automaattinen lint-tarkistin

Automaattinen lint-työkalu estää vanhentuneiden CLI-mallien palautumisen Markdown-tiedostojen koodilohkoihin:

Skripti: `Workshop/scripts/lint_markdown_cli.py`

Vanhentuneet mallit estetään koodilohkojen sisällä.

Suositellut korvaavat vaihtoehdot:
| Vanhentunut | Korvaava |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Vertailuskripti + järjestelmätyökalut |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Suorita paikallisesti:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub-toiminto: `.github/workflows/markdown-cli-lint.yml` suoritetaan jokaisessa pushissa ja pull requestissa.

Valinnainen esisitoumuskoukku:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Nopea CLI → SDK -siirtymätaulukko

| Tehtävä | CLI:n yhden rivin komento | SDK (Python) Vastine | Huomautukset |
|------|---------------|-------------------------|-------|
| Suorita malli kerran (kehote) | `foundry complete qwen3-0.6b "Hello"` | Alusta `FoundryLocalManager` komennolla `Configuration`, käytä `manager.catalog.get_model("qwen3-0.6b")`, lataa/se, kutsu `manager.start_web_service()`ja käytä sitten `manager.urls[0] + "/v1"` | SDK 2.5.0:n singleton ja valinnainen verkkopalvelumalli |
| Lataa (välimuistiin) malli | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Hae malli SDK:n luettelosta |
| Luettele luettelo | `foundry model list` | `# use manager for each alias or maintain known list` | CLI kokoaa yhteen; SDK alustaa tällä hetkellä kunkin aliaksen erikseen |
| Luettele välimuistissa olevat mallit | `foundry cache list` | Tarkastele ladattuja malleja Foundry Local CLI:llä | SDK 2.5.0 hallitsee malleja luettelon kautta |
| Hae päätepisteen URL-osoite | (epäsuora) | `manager.urls[0] + "/v1"` | Edellyttää valinnaisen verkkopalvelun määrittämistä |
| Lämmitä malli | `foundry run <alias>` ja sitten ensimmäinen kehote | `chat_once(alias, messages=[...])` (apuohjelma) | Apuohjelmat hoitavat alkuvaiheen kylmäkäynnistysviiveen lämmityksen |
| Mittaa viive | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (tai uusi vientiskripti) | Suosi skriptiä yhdenmukaisten mittaustulosten saamiseksi |
| Pysäytä / poista malli muistista | `foundry model unload <alias>` | (Ei käytettävissä – käynnistä palvelu uudelleen / prosessi) | Ei yleensä tarvita työpajan työnkulussa |
| Nouda tunnisteiden käyttö | (tarkastele tulostetta) | `resp.usage.total_tokens` | Käytettävissä, jos taustajärjestelmä palauttaa käyttöobjektin |

## Vertailutulosten vienti Markdown-muotoon

Käytä skriptiä `Workshop/scripts/export_benchmark_markdown.py` uuden vertailun suorittamiseen (sama logiikka kuin komennossa `samples/session03/benchmark_oss_models.py`) ja GitHubiin sopivan Markdown-taulukon sekä raakamuotoisen JSON-tiedoston tuottamiseen.

### Esimerkki

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Luodut tiedostot:
| Tiedosto | Sisältö |
|------|----------|
| `benchmark_report.md` | Markdown-taulukko ja tulkintavinkit |
| `benchmark_report.json` | Raakamittarien taulukko (vertailua varten / trendien seurantaa varten) |

Aseta `BENCH_STREAM=1` ympäristömuuttujaksi, jotta ensimmäisen tunnisteen viive sisällytetään, jos sitä tuetaan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->