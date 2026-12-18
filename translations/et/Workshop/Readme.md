# EdgeAI algajatele – töötuba

> **Praktiline õpperada tootmisvalmis Edge AI rakenduste loomiseks**
>
> Õpi Microsoft Foundry Locali abil kohalikku tehisintellekti juurutama – esimesest vestluse lõpetamisest kuni mitme agendi orkestreerimiseni kuue järk-järgulise sessiooni jooksul.

---

## 🎯 Sissejuhatus

Tere tulemast **EdgeAI algajatele töötuppa** – praktiline juhend intelligentsete rakenduste loomiseks, mis töötavad täielikult kohalikul riistvaral. See töötuba muudab teoreetilised Edge AI kontseptsioonid päriselus rakendatavateks oskusteks järk-järgult keerukamate harjutuste kaudu, kasutades Microsoft Foundry Locali ja väikeseid keelemudeleid (SLM-id).

### Miks see töötuba?

**Edge AI revolutsioon on käes**

Organisatsioonid üle maailma liiguvad pilvest sõltuvalt tehisintellektilt servandmetöötlusele kolmel olulisel põhjusel:

1. **Privaatsus ja nõuetele vastavus** – töötle tundlikke andmeid kohapeal, neid pilve edastamata (HIPAA, GDPR, finantsvaldkonna eeskirjad)
2. **Jõudlus** – kõrvalda võrguviivitus (50–500 ms kohapeal vs. 500–2000 ms edasi-tagasi pilvega)
3. **Kulude kontroll** – kaota tokenipõhised API kulud ja skaleeri pilvekuludeta

**Kuid Edge AI on teistsugune**

Tehisintellekti kohapeal käitamine nõuab uusi oskusi:
- Mudelite valimine ja optimeerimine piiratud ressursside jaoks
- Kohalike teenuste haldamine ja riistvaraline kiirendus
- Väiksemate mudelite viipade koostamine
- Servaseadmete tootmiskeskkonda juurutamise mustrid

**See töötuba annab need oskused**

Kuue keskendunud sessiooni jooksul liigud lihtsast kohalikust vestlusrakendusest mudelite võrdlemise, otsingu ja mitme agendi mustriteni. Vali valikulised harjutused vastavalt oma seadistusele ja kasutada olevale ajale.

---

## 📚 Õpieesmärgid

Töötoa läbimisel oskad:

### Põhipädevused
1. **Kohalike tehisintellektiteenuste juurutamine ja haldamine**
   - Microsoft Foundry Locali installida ja konfigureerida
   - Servas juurutamiseks sobivaid mudeleid valida
   - Hallata mudeli elutsüklit (allalaadimine, laadimine, vahemällu salvestamine)
   - Jälgida ressursikasutust ja optimeerida jõudlust

2. **Tehisintellektil põhinevate rakenduste loomine**
   - Rakendada kohapeal OpenAI-ga ühilduvaid vestluse lõpetamisi
   - Koostada tõhusaid viipasid väikestele keelemudelitele
   - Kasutuskogemuse parandamiseks käsitleda voogvastuseid
   - Integreerida kohalikke mudeleid olemasolevatesse rakendustesse

3. **RAG-i (otsingupõhise täiendatud genereerimise) süsteemide loomine**
   - Luua semantilist otsingut manustuste abil
   - Siduda LLM-i vastused valdkonnapõhiste teadmistega
   - Hinnata RAG-i kvaliteeti valdkonna standardmõõdikutega
   - Skaleerida prototüübist tootmiskeskkonnani

4. **Mudeli jõudluse optimeerimine**
   - Võrrelda oma kasutusjuhuks mitut mudelit
   - Mõõta latentsust, läbilaskevõimet ja esimese tokeni aega
   - Valida kiiruse põhjal optimaalsed mudelid/kvaliteedi kompromissid
   - Võrrelda SLM-ide ja LLM-ide kompromisse tegelikes olukordades

5. **Mitme agendi süsteemide orkestreerimine**
   - Kavandada eri ülesannete jaoks spetsialiseeritud agente
   - Rakendada agentide mälu ja konteksti haldamist
   - Koordineerida agente keerukates töövoogudes
   - Suunata päringuid arukalt mitme mudeli vahel

6. **Tootmisvalmis lahenduste juurutamine**
   - Rakendada veakäsitlust ja korduskatsete loogikat
   - Jälgida tokenite kasutust ja süsteemiressursse
   - Luua skaleeritavaid arhitektuure mustriga mudel-tööriistana
   - Planeerida servast hübriidlahenduseni migreerimist (serv + pilv)

---

## 🎓 Õpitulemused

### Mida sa lood

Töötoa lõpuks oled loonud:

| Sessioon | Tulemus | Näidatavad oskused |
|---------|-------------|---------------------|
| **1** | Vestlusrakendus voogvastustega | Teenuse seadistamine, lihtsad lõpetamised, voogedastuse kasutuskogemus |
| **2** | RAG-süsteem koos hindamisega | Manustused, semantiline otsing, kvaliteedimõõdikud |
| **3** | Mitme mudeli võrdluskomplekt | Jõudluse mõõtmine, mudelite võrdlemine |
| **4** | SLM-i ja LLM-i võrdleja | Kompromisside analüüs, optimeerimisstrateegiad |
| **5** | Mitme agendi orkestreerija | Agentide kavandamine, mälu haldamine, koordineerimine |
| **6** | Arukas suunamissüsteem | Kavatsuse tuvastamine, mudeli valimine, skaleeritavus |

### Pädevuste maatriks

| Oskuste tase | Sessioonid 1–2 | Sessioonid 3–4 | Sessioonid 5–6 |
|-------------|-------------|-------------|-------------|
| **Algaja** | ✅ Seadistamine ja alused | ⚠️ Keeruline | ❌ Liiga edasijõudnutele |
| **Kesktase** | ✅ Kiire kordamine | ✅ Põhiõpe | ⚠️ Lisaväljakutsed |
| **Edasijõudnu** | ✅ Läbid hõlpsalt | ✅ Viimistlemine | ✅ Tootmiskeskkonna mustrid |

### Karjääriks vajalikud oskused

**Pärast seda töötuba oled valmis:**

✅ **Looge privaatsust esikohale seadvaid rakendusi**
- tervishoiurakendused, mis töötlevad kaitstud terviseandmeid/isikut tuvastavad andmed kohapeal
- Nõuetele vastavad finantsteenused
- Andmesuveräänsuse nõuetega valitsussüsteemid

✅ **Optimeerige servakeskkondade jaoks**
- Piiratud ressurssidega IoT-seadmed
- Võrguühenduseta töötavad mobiilirakendused
- Väikese latentsusega reaalajasüsteemid

✅ **Kavandage intelligentseid arhitektuure**
- Mitme agendiga süsteemid keerukate töövoogude jaoks
- Hübriidsed serva- ja pilvejuurutused
- Kulude järgi optimeeritud tehisintellekti taristu

✅ **Juhtige Edge AI algatusi**
- Hinnake Edge AI sobivust projektidele
- Valige sobivad mudelid ja raamistikud
- Kavandage skaleeritavaid kohalikke tehisintellektilahendusi

---

## 🗺️ Töötoa ülesehitus

### Sessioonide ülevaade (6 sessiooni × 30 minutit = 3 tundi)

| Sessioon | Teema | Fookus | Kestus |
|---------|-------|-------|----------|
| **1** | Foundry Localiga alustamine | Installimine, valideerimine, esimesed lõpetamised | 30 min |
| **2** | Tehisintellektilahenduste loomine RAG-iga | Viipade koostamine, manustused, hindamine | 30 min |
| **3** | Avatud lähtekoodiga mudelid | Mudelite avastamine, võrdlemine, valimine | 30 min |
| **4** | Tipptasemel mudelid | SLM vs. LLM, optimeerimine, raamistikud | 30 min |
| **5** | Tehisintellektil põhinevad agendid | Agentide kavandamine, orkestreerimine, mälu | 30 min |
| **6** | Mudelid tööriistadena | Suunamine, aheldamine, skaleerimisstrateegiad | 30 min |

---

## 🚀 Kiirkäivitus

### Eeltingimused

**Süsteeminõuded:**
- **Operatsioonisüsteem**: Windows 10/11, macOS 11+ või Linux (Ubuntu 20.04+)
- **RAM**: Vähemalt 8 GB, soovitatavalt 16 GB või rohkem
- **Salvestusruum**: Mudelite jaoks vähemalt 10 GB vaba ruumi
- **CPU**: Kaasaegne protsessor AVX2 toega
- **GPU** (valikuline): CUDA-ga ühilduv või kiirenduseks mõeldud Qualcommi NPU

**Tarkvaranõuded:**
- **Python 3.11+** ([Allalaadimine](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Paigaldusjuhend](#1-install-foundry-local))
- **Git** ([Allalaadimine](https://git-scm.com/downloads))
- **Visual Studio Code** (soovitatav) ([Allalaadimine](https://code.visualstudio.com/))

### Seadistamine kolme sammuga

#### 1. Foundry Locali installimine

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Paigalduse kontrollimine:**
```bash
foundry --version
foundry server status
```

**Käivita selle näite jaoks Foundry Local kindlal pordil**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Kontrolli, kas see töötab:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Saadaolevate mudelite leidmine**
Et näha, millised mudelid on sinu Foundry Locali eksemplaris saadaval, saad pärida mudelite lõpp-punkti:

```bash
# cmd/bash/powershell
foundry model list
```

Veebipõhise lõpp-punkti kasutamine 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Repositooriumi kloonimine ja sõltuvuste installimine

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

#### 3. Esimese näite käivitamine

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Edu!** Ekraanil peaks ilmuma voogvastus Edge AI kohta.

---

## 📦 Töötoa materjalid

### Pythoni näited

Järk-järgulised praktilised näited iga kontseptsiooni tutvustamiseks:

| Sessioon | Näide | Kirjeldus | Käivitusaeg |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Lihtne vestlus ja voogedastus | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG manustustega | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | RAG-i kvaliteedi hindamine | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Mitme mudeli võrdlus | ~2–3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | SLM-i ja LLM-i võrdlus | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Mitme agendiga süsteem | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Kavatsuspõhine suunamine | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Mitmeastmeline konveier | ~60 s |

### Jupyteri märkmikud

Interaktiivne uurimine selgituste ja visualiseeringutega:

| Sessioon | Märkmik | Kirjeldus | Raskusaste |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Vestluse alused ja voogedastus | ⭐ Algaja |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | RAG-süsteemi loomine | ⭐⭐ Kesktase |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | RAG-i kvaliteedi hindamine | ⭐⭐ Kesktase |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Mudelite võrdlemine | ⭐⭐ Kesktase |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Mudelite võrdlus | ⭐⭐ Kesktase |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Agentide orkestreerimine | ⭐⭐⭐ Edasijõudnu |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Kavatsuspõhine suunamine | ⭐⭐⭐ Edasijõudnu |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Konveieri orkestreerimine | ⭐⭐⭐ Edasijõudnu |

### Dokumentatsioon

Põhjalikud juhendid ja viited:

| Dokument | Kirjeldus | Kasutusaeg |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Kiirjuhend seadistamiseks | Kui alustad nullist |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Käskude ja API spikker | Kui vajad kiiret vastust |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK mustrid ja näited | Koodi kirjutamisel |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Keskkonnamuutujate juhend | Näidete konfigureerimisel |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Levinud probleemid ja lahendused | Probleemide silumisel |

---

## 🎓 Soovitused õpperaja valimiseks

### Algajatele (3–4 tundi)
1. ✅ Sessioon 1: alustamine (keskendu seadistamisele ja lihtsale vestlusele)
2. ✅ Sessioon 2: RAG-i alused (jäta hindamine esialgu vahele)
3. ✅ Sessioon 3: lihtne võrdlemine (ainult 2 mudelit)
4. ⏭️ Jäta sessioonid 4–6 praegu vahele
5. 🔄 Naase sessioonide 4–6 juurde pärast esimese rakenduse loomist

### Kesktaseme arendajatele (3 tundi)
1. ⚡ Sessioon 1: kiire seadistuse kontroll
2. ✅ Sessioon 2: täielik RAG-konveier koos hindamisega
3. ✅ Sessioon 3: täielik võrdluskomplekt
4. ✅ Sessioon 4: mudelite optimeerimine
5. ✅ Sessioonid 5–6: keskendu arhitektuurimustritele

### Edasijõudnud praktikutele (2–3 tundi)
1. ⚡ Sessioonid 1–3: kiire kordamine ja kontrollimine
2. ✅ Sessioon 4: optimeerimise süvavaatlus
3. ✅ Sessioon 5: mitme agendiga arhitektuur
4. ✅ Sessioon 6: tootmiskeskkonna mustrid ja skaleerimine
5. 🚀 Laienda: loo kohandatud suunamisloogika ja hübriidjuurutused

---

## Töötoa sessioonide komplekt (Keskendunud 30-minutilised laborid)

Kui järgid kuue sessiooniga lühendatud töötoa vormi, kasuta neid spetsiaalseid juhendeid (igaüks neist vastab ühele ülaltoodud laiemate moodulite dokumendile ja täiendab seda):

| Töötoa sessioon | Juhend | Põhifookus |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Installimine, valideerimine, phi ja GPT-OSS-20B käivitamine, kiirendus |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Viipade koostamine, RAG-i mustrid, CSV ja dokumentidega maandamine, migreerimine |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face'i integratsioon, võrdlemine, mudelite valimine |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM vs. LLM, WebGPU, Chainlit RAG, ONNX-kiirendus |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Agentide rollid, mälu, tööriistad, orkestreerimine |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Suunamine, aheldamine, Azure'i skaleerimise teekond |

Iga seansifail sisaldab kokkuvõtet, õpieesmärke, 30-minutilise demo töövoogu, alustajaprojekti, valideerimise kontroll-loendit, tõrkeotsingut ja viiteid ametlikule Foundry Local Python SDK-le.

### Näidisskriptid

Töötoa sõltuvuste installimine (Windows):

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

Kui käitate Foundry Locali teenust muus (Windowsi) arvutis või virtuaalmasinas kui macOS-is, eksportige lõpp-punkt:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Seanss | Skript(id) | Kirjeldus |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Teenuse käivitamine ja voogedastusega vestlus |
| 2 | `samples/session02/rag_pipeline.py` | Minimaalne RAG (mälus olevad embeddingud) |
|   | `samples/session02/rag_eval_ragas.py` | RAG-i hindamine ragas-mõõdikutega |
| 3 | `samples/session03/benchmark_oss_models.py` | Mitme mudeli latentsuse ja läbilaskevõime võrdlus |
| 4 | `samples/session04/model_compare.py` | SLM-i ja LLM-i võrdlus (latentsus ja näidisväljund) |
| 5 | `samples/session05/agents_orchestrator.py` | Kahe agendi uurimisest toimetamiseni ulatuv töövoog |
| 6 | `samples/session06/models_router.py` | Kavatsuspõhise marsruutimise demo |
|   | `samples/session06/models_pipeline.py` | Mitmeastmeline plaan/käivitamine/täiustamise ahel |

### Keskkonnamuutujad (Kõigi näidete jaoks ühised)

| Muutuja | Eesmärk | Näide |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Vaikimisi ühe mudeli alias lihtsate näidete jaoks | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Selgesõnaline SLM võrreldes suurema mudeliga | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Komadega eraldatud aliaste loend võrdlustestimiseks | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Võrdluskorduste arv mudeli kohta | `3` |
| `BENCH_PROMPT` | Võrdluses kasutatav prompt | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers-i embeddingumudel | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | RAG-toru päringu ülekirjutamine | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Agentide töövoo päringu ülekirjutamine | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Uurimisagendi mudeli alias | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Toimetajaagendi mudeli alias (võivad erineda) | `gpt-oss-20b` |
| `SHOW_USAGE` | Kui `1`, prindib iga vastuse kohta tokenikasutuse | `1` |
| `RETRY_ON_FAIL` | Kui `1`, proovib ajutiste vestlusvigade korral ühe korra uuesti | `1` |
| `RETRY_BACKOFF` | Sekundite arv enne uuesti proovimist | `1.0` |

Kui muutujat pole määratud, kasutavad skriptid mõistlikke vaikeväärtusi. Ühe mudeliga demode puhul on tavaliselt vaja ainult `FOUNDRY_LOCAL_ALIAS`.

### Abimoodul

Kõik näited kasutavad nüüd ühist abifunktsiooni `samples/workshop_utils.py` mis pakub:

* Vahemällu salvestatud `FoundryLocalManager` + OpenAI kliendi loomine
* `chat_once()` abifunktsioon koos valikulise uuesti proovimise ja kasutuse kuvamisega
* Lihtne tokenikasutuse aruandlus (lülitage sisse `SHOW_USAGE=1`)

See vähendab dubleerimist ja toob esile kohalike mudelite tõhusa orkestreerimise parimad tavad.

## Valikulised täiustused (Seansside lõikes)

| Teema | Täiustus | Seansid | Keskkonnamuutuja / Lüliti |
|-------|-------------|----------|--------------|
| Determinism | Fikseeritud temperatuur ja stabiilsed promptikomplektid | 1–6 | Määra `temperature=0`, `top_p=1` |
| Tokenikasutuse nähtavus | Järjepidev kulu/tõhususe õpetamine | 1–6 | `SHOW_USAGE=1` |
| Esimese tokeni voogedastus | Tajutava latentsuse mõõdik | 1,3,4,6 | `BENCH_STREAM=1` (võrdlusuuring) |
| Uuesti proovimise vastupidavus | Talub ajutist külmkäivitust | Kõik | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Mitme mudeliga agendid | Rollide mitmekesine spetsialiseerumine | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Adaptiivne marsruutimine | Kavatsuse ja kulu heuristikad | 6 | Laienda marsruutijat eskaleerimisloogikaga |
| Vektormälu | Pikaajaline semantiline meenutamine | 2,5,6 | Integreeri FAISS/Chroma embeddinguindeks |
| Jälje eksportimine | Auditeerimine ja hindamine | 2,5,6 | Lisa iga etapi kohta JSON-ridu |
| Kvaliteedikriteeriumid | Kvalitatiivne jälgimine | 3–6 | Teisesed hindamispromptid |
| Suitsutestid | Kiire töötoa-eelne valideerimine | Kõik | `python Workshop/tests/smoke.py` |

### Deterministlik kiirkäivitus

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Oodake korduvate identsete sisendite korral stabiilset tokenite arvu.

### RAG-i hindamine (Seanss 2)

Kasutage `rag_eval_ragas.py` vastuse asjakohasuse, usaldusväärsuse ja konteksti täpsuse arvutamiseks väikesel sünteetilisel andmestikul:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Laiendage, lisades suurema küsimuste, kontekstide ja kuldstandardvastuste JSONL-faili ning teisendades selle seejärel Hugging Face'i `Dataset`.

## CLI-käskude täpsuse lisa

Töötuba kasutab teadlikult ainult praegu dokumenteeritud / stabiilseid Foundry Local CLI käske.

### Viidatud stabiilsed käsud

| Kategooria | Käsk | Eesmärk |
|----------|---------|---------|
| Põhikäsk | `foundry --version` | Kuva installitud versioon |
| Teenus | `foundry server start` | Käivita kohalik teenus (kui seda ei käivitata automaatselt) |
| Teenus | `foundry server status` | Kuva teenuse olek |
| Mudelid | `foundry model list` | Loetle kataloogi / saadaolevad mudelid |
| Mudelid | `foundry model download <alias>` | Laadi mudeli kaalud vahemällu alla |
| Mudelid | `foundry run <alias>` | Käivita mudel; CLI laadib selle vajaduse korral alla |
| Mudelid | `foundry model unload <alias>` | Eemalda mudel mälust |
| Mudelid | `foundry complete <model> "<prompt>"` | Saada ühekordne prompt |
| Teenus | `foundry server stop` | Peata Foundry Locali server |
| Vahemälu | `foundry cache remove <alias>` | Eemalda vahemällu salvestatud mudel |
| Vahemälu | `foundry cache list` | Loetle vahemällu salvestatud (allalaaditud) mudelid |

### Ühekordse prompti muster

Aegunud `model chat` alamkäsu asemel kasuta:

```powershell
foundry complete <alias> "Your question here"
```

See käivitab ühe prompti/ja vastuse tsükli ning väljub seejärel.

### Eemaldatud / Välditavad mustrid

| Aegunud / Dokumenteerimata | Asendus / Juhised |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Kasuta lihtsat `foundry model list` |
| `foundry model list --cached` | Kasuta `foundry cache list` |
| `foundry model stats <model>` | Kasuta võrdluse Pythoni skripti ja operatsioonisüsteemi tööriistu (Tegumihaldur / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Võrdlusuuringud ja telemeetria

- Latentsus, p95, tokenid/sekundis: `samples/session03/benchmark_oss_models.py`
- Esimese tokeni latentsus (voogedastus): määra `BENCH_STREAM=1`
- Ressursikasutus: operatsioonisüsteemi jälgimisvahendid (Tegumihaldur, Activity Monitor, `nvidia-smi`).

Kui uued CLI telemeetriakäsud upstreamis stabiliseeruvad, saab need minimaalsete muudatustega lisada seansside Markdown-failidesse.

### Automaatne lint-kontroll

Automaatne linter takistab aegunud CLI-mustrite tagasitulekut Markdown-failide piiritletud koodiplokkidesse:

Skript: `Workshop/scripts/lint_markdown_cli.py`

Aegunud mustrid on koodiplokkides keelatud.

Soovitatavad asendused:
| Aegunud | Asendus |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Võrdlusskript + süsteemitööriistad |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Käivita kohalikult:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHubi toiming: `.github/workflows/markdown-cli-lint.yml` käivitatakse iga push'i ja PR-i korral.

Valikuline pre-commit hook:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## CLI → SDK kiire üleminekutabel

| Ülesanne | CLI üherealine käsk | SDK (Python) vaste | Märkused |
|------|---------------|-------------------------|-------|
| Käivita mudel üks kord (prompt) | `foundry complete qwen3-0.6b "Hello"` | Initsialiseeri `FoundryLocalManager` koos `Configuration`, kasuta `manager.catalog.get_model("qwen3-0.6b")`, laadi alla/laadi see, kutsu välja `manager.start_web_service()`, seejärel kasuta `manager.urls[0] + "/v1"` | SDK 2.5.0 singleton ja valikuline veebiteenuse muster |
| Laadi alla (vahemälu) mudel | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Lahenda mudel SDK kataloogist |
| Loetle kataloogi | `foundry model list` | `# use manager for each alias or maintain known list` | CLI koondab; SDK puhul luuakse praegu iga aliase jaoks eraldi eksemplar |
| Loetle vahemällu salvestatud mudelid | `foundry cache list` | Kasuta allalaaditud mudelite kontrollimiseks Foundry Local CLI-d | SDK 2.5.0 haldab mudeleid kataloogi kaudu |
| Hangi lõpp-punkti URL | (kaudne) | `manager.urls[0] + "/v1"` | Vajalik on valikulise veebiteenuse seadistamine |
| Soojenda mudel | `foundry run <alias>` seejärel esimene prompt | `chat_once(alias, messages=[...])` (utiliit) | Utiliidid soojendavad mudeli algse külmkäivituse latentsuse |
| Mõõda latentsust | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (või uus eksportimisskript) | Ühtsete mõõdikute saamiseks eelista skripti |
| Peata / eemalda mudel mälust | `foundry model unload <alias>` | (Pole saadaval – taaskäivita teenuse / protsess) | Töötoa töövoos pole see tavaliselt vajalik |
| Hangi tokenikasutus | (vaata väljundit) | `resp.usage.total_tokens` | Saadaval, kui taustsüsteem tagastab usage-objekti |

## Võrdlustulemuste eksport Markdowni

Kasuta skripti `Workshop/scripts/export_benchmark_markdown.py` uue võrdluse käivitamiseks (sama loogika nagu `samples/session03/benchmark_oss_models.py`) ning GitHubisõbraliku Markdown-tabeli ja töötlemata JSON-i väljastamiseks.

### Näide

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Loodud failid:
| Fail | Sisu |
|------|----------|
| `benchmark_report.md` | Markdown-tabel + tõlgendamisvihjed |
| `benchmark_report.json` | Töötlemata mõõdikute massiiv (erinevuste võrdlemiseks / trendide jälgimiseks) |

Määra `BENCH_STREAM=1` keskkonnas, et kaasata esimese tokeni latentsus, kui see on toetatud.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->