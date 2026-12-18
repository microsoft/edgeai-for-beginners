# Modul 08: Praktično delo z Microsoft Foundry Local – celovit komplet orodij za razvijalce

## Pregled

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) predstavlja naslednjo generacijo razvoja umetne inteligence na robu, saj razvijalcem ponuja zmogljiva orodja za lokalno gradnjo, uvajanje in razširjanje aplikacij umetne inteligence ob nemoteni integraciji z Azure AI Foundry. Ta modul celovito obravnava Foundry Local, od namestitve do naprednega razvoja agentov.

**Ključne tehnologije:**
- Microsoft Foundry Local CLI in SDK
- Integracija z Azure AI Foundry
- Sklepanje modelov v napravi
- Lokalno predpomnjenje in optimizacija modelov
- Arhitekture na osnovi agentov

## Cilji učenja

Po zaključku tega modula boste znali:

- **Obvladati Foundry Local**: Namestiti, konfigurirati in optimizirati okolje za razvoj v sistemu Windows 11
- **Uvajati različne modele**: Lokalno izvajati modele phi, qwen, deepseek in GPT z ukazi CLI
- **Graditi produkcijske rešitve**: Ustvarjati aplikacije umetne inteligence z naprednim oblikovanjem pozivov in integracijo podatkov
- **Izkoristiti odprtokodni ekosistem**: Integrirati modele Hugging Face in prispevke skupnosti
- **Razvijati agente umetne inteligence**: Graditi inteligentne agente z zmožnostmi utemeljevanja in orkestracije
- **Uvajati vzorce za podjetja**: Ustvarjati modularne in razširljive rešitve umetne inteligence za produkcijsko uvajanje

## Zgradba srečanj

### [1: Začetek uporabe Foundry Local](./01.FoundryLocalSetup.md)
**Poudarek**: Namestitev, nastavitev CLI, uvajanje modelov in optimizacija strojne opreme

**Ključne teme**: Celotna namestitev • Ukazi CLI • Predpomnjenje modelov • Strojno pospeševanje • Uvajanje več modelov

**Primer**: [Hitri začetek REST Chat](./samples/01/README.md) • [Integracija OpenAI SDK](./samples/02/README.md) • [Odkrivanje in primerjalno testiranje modelov](./samples/03/README.md)

**Trajanje**: 2–3 ure | **Raven**: Začetna

---

### [2: Gradnja rešitev umetne inteligence z Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Poudarek**: Napredno oblikovanje pozivov, integracija podatkov in povezljivost z oblakom

**Ključne teme**: Oblikovanje pozivov • Integracija podatkov • Poteki dela Azure • Optimizacija zmogljivosti • Spremljanje

**Primer**: [Aplikacija RAG v Chainlit](./samples/04/README.md)

**Trajanje**: 2–3 ure | **Raven**: Srednja

---

### [3: Odprtokodni modeli za Foundry Local](./03.OpenSourceModels.md)
**Poudarek**: Integracija s Hugging Face, strategije BYOM in modeli skupnosti

**Ključne teme**: Integracija s HuggingFace • Prinesite svoj model • Uvidi serije Model Mondays • Prispevki skupnosti • Izbira modelov

**Primer**: [Orkestracija več agentov](./samples/05/README.md)

**Trajanje**: 2–3 ure | **Raven**: Srednja

---

### [4: Raziskovanje najsodobnejših modelov](./04.CuttingEdgeModels.md)
**Poudarek**: LLM-ji v primerjavi s SLM-ji, implementacija EdgeAI in napredni prikazi

**Ključne teme**: Primerjava modelov • Sklepanje na robu v primerjavi z oblakom • Phi + ONNX Runtime • Aplikacija RAG v Chainlit • Optimizacija WebGPU

**Primer**: [Usmerjevalnik modelov kot orodij](./samples/06/README.md)

**Trajanje**: 3–4 ure | **Raven**: Napredna

---

### [5: Hitra gradnja agentov z umetno inteligenco](./05.AIPoweredAgents.md)
**Poudarek**: Arhitekture agentov, sistemski pozivi, utemeljevanje in orkestracija

**Ključne teme**: Vzorci načrtovanja agentov • Oblikovanje sistemskih pozivov • Tehnike utemeljevanja • Sistemi z več agenti • Produkcijsko uvajanje

**Primer**: [Orkestracija več agentov](./samples/05/README.md) • [Napredni sistem z več agenti](./samples/09/README.md)

**Trajanje**: 3–4 ure | **Raven**: Napredna

---

### [6: Foundry Local – modeli kot orodja](./06.ModelsAsTools.md)
**Poudarek**: Modularne rešitve umetne inteligence, razširjanje za podjetja in produkcijski vzorci

**Ključne teme**: Modeli kot orodja • Uvajanje v napravi • SDK/Integracija API-ja • Arhitekture za podjetja • Strategije razširjanja

**Primer**: [Usmerjevalnik modelov kot orodij](./samples/06/README.md) • [Okvir Foundry Tools](./samples/10/README.md)

**Trajanje**: 3–4 ure | **Raven**: Strokovna

---

### [7: Vzorci neposredne integracije API-ja](./samples/07/README.md)
**Poudarek**: Neposredna integracija prek REST API-ja brez odvisnosti od SDK-ja za največji nadzor

**Ključne teme**: Implementacija odjemalca HTTP • Prilagojeno preverjanje pristnosti • Spremljanje stanja modela • Pretočni odzivi • Obravnava napak v produkciji

**Primer**: [Neposredni odjemalec API-ja](./samples/07/README.md)

**Trajanje**: 2–3 ure | **Raven**: Srednja

---

### [8: Izvorna aplikacija za klepet v sistemu Windows 11](./samples/08/README.md)
**Poudarek**: Gradnja sodobnih izvornih aplikacij za klepet z integracijo Foundry Local

**Ključne teme**: Razvoj z Electron • Fluent Design System • Izvorna integracija sistema Windows • Pretočno predvajanje v realnem času • Oblikovanje vmesnika za klepet

**Primer**: [Aplikacija za klepet za Windows 11](./samples/08/README.md)

**Trajanje**: 3–4 ure | **Raven**: Napredna

---

### [9: Napredna orkestracija več agentov](./samples/09/README.md)
**Poudarek**: Napredno usklajevanje agentov, dodeljevanje specializiranih nalog in sodelovalni poteki dela umetne inteligence

**Ključne teme**: Inteligentno usklajevanje agentov • Vzorci klicanja funkcij • Komunikacija med agenti • Orkestracija potekov dela • Mehanizmi zagotavljanja kakovosti

**Primer**: [Napredni sistem z več agenti](./samples/09/README.md)

**Trajanje**: 4–5 ur | **Raven**: Strokovna

---

### [10: Foundry Local kot okvir orodij](./samples/10/README.md)
**Poudarek**: Arhitektura, ki daje prednost orodjem, za integracijo Foundry Local v obstoječe aplikacije in ogrodja

**Ključne teme**: Integracija LangChain • Funkcije Semantic Kernel • Ogrodja REST API • Orodja CLI • Integracija Jupyter • Vzorci produkcijskega uvajanja

**Primer**: [Okvir Foundry Tools](./samples/10/README.md)

**Trajanje**: 4–5 ur | **Raven**: Strokovna

## Predpogoji

Foundry Local privzeto dodeli dinamična vrata. Primeri v Pythonu, ki uporabljajo v2
SDK zažene izbirno storitev HTTP in prebere njen URL iz `manager.urls`; zunanji
odjemalci bodo morda potrebovali vrata, prikazana z `foundry server status`.

### Sistemske zahteve
- **Operacijski sistem**: Windows 11 (22H2 ali novejši)
- **Pomnilnik**: 16 GB RAM (Za večje modele je priporočeno 32 GB)
- **Shramba**: 50 GB prostega prostora za predpomnjenje modelov
- **Strojna oprema**: Priporočena je naprava z omogočenim NPU (Copilot+ PC), GPU ni obvezen
- **Omrežje**: Hitra internetna povezava za začetne prenose modelov

### Razvojno okolje
- Visual Studio Code z razširitvijo AI Toolkit
- Python 3.11–3.13 in pip (združljivo z datoteko zahtev za modul 08)
- Git za nadzor različic
- PowerShell ali ukazni poziv
- Azure CLI (izbirno za integracijo z oblakom)

### Predhodno znanje
- Osnovno razumevanje umetne inteligence/konceptov ML
- Poznavanje ukazne vrstice
- Osnove programiranja v Pythonu
- Koncepti REST API
- Osnovno poznavanje pozivov in sklepanja modelov

## Časovnica modula

**Skupna ocena za sklope**: 28–38 ur, če seštejemo ocene vseh desetih sklopov. Več sklopov uporablja iste primere, zato ta vsota ne predstavlja časa, potrebnega za enkratno izvedbo vsakega edinstvenega primera.

| Srečanje | Področje poudarka | Primeri | Čas | Zahtevnost |
|---------|------------|---------|------|------------|
|  1 | Namestitev in osnove | 01, 02, 03 | 2–3 ure | Začetna |
|  2 | Rešitve umetne inteligence | 04 | 2–3 ure | Srednja |
|  3 | Odprta koda | 05 | 2–3 ure | Srednja |
|  4 | Napredni modeli | 06 | 3–4 ure | Napredna |
|  5 | Agenti umetne inteligence | 05, 09 | 3–4 ure | Napredna |
|  6 | Orodja za podjetja | 06, 10 | 3–4 ure | Strokovna |
|  7 | Neposredna integracija API-ja | 07 | 2–3 ure | Srednja |
|  8 | Aplikacija za klepet v sistemu Windows 11 | 08 | 3–4 ure | Napredna |
|  9 | Napredna orkestracija več agentov | 09 | 4–5 ur | Strokovna |
| 10 | Okvir orodij | 10 | 4–5 ur | Strokovna |

## Ključni viri

**Uradna dokumentacija:**
- [Microsoft Foundry Local na GitHubu](https://github.com/microsoft/Foundry-Local) - Izvorna koda in uradni primeri
- [Dokumentacija Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Celoten vodnik za nastavitev in uporabo
- [Serija Model Mondays](https://aka.ms/model-mondays) - Tedenski pregledi modelov in vadnice

**Skupnost in podpora:**
- [Razprave o Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - Vprašanja in odgovori skupnosti ter predlogi funkcij
- [Skupnost razvijalcev Microsoft AI](https://techcommunity.microsoft.com/category/artificialintelligence) - Najnovejše novice in najboljše prakse

## Učni izidi

Po zaključku tega modula boste usposobljeni za:

### Tehnično znanje
- **Uvajanje in upravljanje**: namestitev Foundry Local v razvojnih in produkcijskih okoljih
- **Integracijo modelov**: Nemoteno delo z različnimi družinami modelov Microsofta, Hugging Face in skupnosti
- **Gradnjo aplikacij**: Ustvarjanje aplikacij umetne inteligence, pripravljenih za produkcijo, z naprednimi funkcijami in optimizacijami
- **Razvoj agentov**: Implementacijo naprednih agentov umetne inteligence z utemeljevanjem, sklepanjem in integracijo orodij

### Strateško razumevanje
- **Arhitekturne odločitve**: Sprejemanje premišljenih odločitev med lokalnim uvajanjem in uvajanjem v oblak
- **Optimizacija zmogljivosti**: Optimizacija zmogljivosti sklepanja v različnih konfiguracijah strojne opreme
- **Razširjanje za podjetja**: Načrtovanje aplikacij, ki jih je mogoče razširiti od lokalnih prototipov do uvajanj v podjetjih
- **Zasebnost in varnost**: Implementacija rešitev umetne inteligence, ki varujejo zasebnost z lokalnim sklepanjem

### Zmogljivosti za inovacije
- **Hitro prototipiranje**: Hitra gradnja in preizkušanje zamisli za aplikacije umetne inteligence v vseh 10 vzorčnih primerih
- **Vključevanje v skupnost**: Izkoriščanje odprtokodnih modelov in prispevanje v ekosistem
- **Napredni vzorci**: Implementacija najsodobnejših vzorcev umetne inteligence, vključno z RAG, agenti in integracijo orodij
- **Obvladovanje ogrodij**: Strokovna integracija z LangChain, Semantic Kernel, Chainlit in Electron
- **Produkcijsko uvajanje**: Uvajanje razširljivih rešitev umetne inteligence od lokalnih prototipov do sistemov za podjetja
- **Razvoj, pripravljen na prihodnost**: Gradnja aplikacij, pripravljenih na nastajajoče tehnologije in vzorce umetne inteligence

## Začetek

1. **Nastavitev okolja**: Prepričajte se, da uporabljate Windows 11 s priporočeno strojno opremo (glejte Predpogoji)
2. **Namestitev Foundry Local**: Sledite 1. srečanju za celotno namestitev in konfiguracijo
3. **Zagon primera 01**: Začnite z osnovno integracijo REST API-ja, da preverite nastavitev
4. **Nadaljujte s primeri**: Izvedite primere 01–10 za celovito obvladovanje

## Merila uspeha

Spremljajte svoj napredek pri vseh 10 celovitih primerih:

### Osnovna raven (Primeri 01–03)
- [ ] Uspešno namestite in konfigurirajte Foundry Local
- [ ] Dokončajte integracijo REST API-ja (Primer 01)
- [ ] Implementirajte združljivost z OpenAI SDK (Primer 02)
- [ ] Izvedite odkrivanje in primerjalno testiranje modelov (Primer 03)

### Raven aplikacij (Primeri 04–06)
- [ ] Uvedite in zaženite vsaj 4 različne družine modelov
- [ ] Zgradite delujočo aplikacijo za klepet RAG (Primer 04)
- [ ] Ustvarite sistem za orkestracijo več agentov (Primer 05)
- [ ] Implementirajte inteligentno usmerjanje modelov (Primer 06)

### Raven napredne integracije (Primeri 07–10)
- [ ] Zgradite odjemalca API-ja, pripravljenega za produkcijo (Primer 07)
- [ ] Razvijte izvorno aplikacijo za klepet v sistemu Windows 11 (Primer 08)
- [ ] Implementirajte napredni sistem z več agenti (Primer 09)
- [ ] Ustvarite celovit okvir orodij (Primer 10)

### Kazalniki obvladovanja
- [ ] Uspešno zaženite vseh 10 primerov brez napak
- [ ] Prilagodite vsaj 3 primere za specifične primere uporabe
- [ ] Uvedite 2 ali več primerov v okoljih, podobnih produkcijskim
- [ ] Prispevajte izboljšave ali razširitve vzorčne kode
- [ ] Vključite vzorce Foundry Local v svoje osebne/in profesionalne projekte

## Vodnik za hiter začetek – vseh 10 primerov

### Nastavitev okolja (Potrebno za vse primere)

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

### Osnovni primeri (01-06)

**Primer 01: Hitri začetek REST Chat**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Primer 02: Integracija OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Primer 03: Odkrivanje in primerjalno testiranje modelov**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Primer 04: Aplikacija RAG v Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Primer 05: Orkestracija več agentov**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Primer 06: Usmerjevalnik modelov kot orodij**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Primeri napredne integracije (07-10)

**Primer 07: Neposredni odjemalec API-ja**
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

**Primer 08: Aplikacija za klepet za Windows 11**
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

**Primer 09: Napredni sistem z več agenti**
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

**Vzorec 10: ogrodje Foundry Tools**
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

### Odpravljanje pogostih težav

**Napake pri povezovanju s Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Težave pri nalaganju modelov**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Težave z odvisnostmi**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Povzetek

Ta modul predstavlja vrhunec razvoja umetne inteligence na robu, saj združuje Microsoftova orodja za podjetja z odprtostjo in inovativnostjo odprtokodnega ekosistema. Z obvladovanjem okolja Foundry Local v vseh 10 obsežnih vzorcih boste v ospredju razvoja aplikacij umetne inteligence.

**Celovita učna pot:**
- **Osnove** (Vzorci 01–03): integracija API-jev in upravljanje modelov
- **Aplikacije** (Vzorci 04–06): RAG, agenti in inteligentno usmerjanje 
- **Napredno** (Vzorci 07–10): produkcijska ogrodja in integracija v podjetja

Za integracijo z Azure OpenAI (Seja 2), glejte datoteke README posameznih vzorcev, kjer so navedene zahtevane spremenljivke okolja in nastavitve različice API-ja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->