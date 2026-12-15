# Modul 08: Praktični rad s Microsoft Foundry Local – cjelovit alatni komplet za razvojne inženjere

## Pregled

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) predstavlja sljedeću generaciju razvoja rubne umjetne inteligencije te razvojnim inženjerima pruža napredne alate za lokalnu izradu, implementaciju i skaliranje aplikacija umjetne inteligencije uz neometanu integraciju s Azure AI Foundryjem. Ovaj modul pruža sveobuhvatan pregled Foundry Locala, od instalacije do naprednog razvoja agenata.

**Ključne tehnologije:**
- Microsoft Foundry Local CLI i SDK
- Integracija s Azure AI Foundryjem
- Lokalno izvođenje modela na uređaju
- Lokalno predmemoriranje i optimizacija modela
- Arhitekture temeljene na agentima

## Ciljevi učenja

Po završetku ovog modula moći ćete:

- **Ovladati platformom Foundry Local**: Instalirati, konfigurirati i optimizirati okruženje za razvoj u sustavu Windows 11
- **Implementirati različite modele**: Lokalno pokretati modele phi, qwen, deepseek i GPT pomoću CLI naredbi
- **Izrađivati produkcijska rješenja**: Izrađivati aplikacije umjetne inteligencije uz napredno oblikovanje upita i integraciju podataka
- **Iskoristiti ekosustav otvorenog koda**: Integrirati modele Hugging Facea i doprinose zajednice
- **Razvijati agente umjetne inteligencije**: Izrađivati inteligentne agente s mogućnostima utemeljenja i orkestracije
- **Primijeniti obrasce za poduzeća**: Izrađivati modularna, skalabilna rješenja umjetne inteligencije za produkcijsku implementaciju

## Struktura sesija

### [1: Početak rada s Foundry Localom](./01.FoundryLocalSetup.md)
**Fokus**: Instalacija, postavljanje CLI-ja, implementacija modela i optimizacija hardvera

**Ključne teme**: Cjelovita instalacija • CLI naredbe • Predmemoriranje modela • Hardversko ubrzanje • Implementacija više modela

**Primjer**: [Brzi početak za REST chat](./samples/01/README.md) • [Integracija s OpenAI SDK-om](./samples/02/README.md) • [Otkrivanje i testiranje performansi modela](./samples/03/README.md)

**Trajanje**: 2–3 sata | **Razina**: Početna

---

### [2: Izrada rješenja umjetne inteligencije uz Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Fokus**: Napredno oblikovanje upita, integracija podataka i povezivost s oblakom

**Ključne teme**: Oblikovanje upita • Integracija podataka • Tijekovi rada u Azureu • Optimizacija performansi • Nadzor

**Primjer**: [Aplikacija RAG s Chainlitom](./samples/04/README.md)

**Trajanje**: 2–3 sata | **Razina**: Srednja

---

### [3: Modeli otvorenog koda u Foundry Localu](./03.OpenSourceModels.md)
**Fokus**: Integracija s Hugging Faceom, strategije BYOM i modeli zajednice

**Ključne teme**: Integracija s Hugging Faceom • Donesite vlastiti model • Uvidi iz serije Model Mondays • Doprinosi zajednice • Odabir modela

**Primjer**: [Orkestracija više agenata](./samples/05/README.md)

**Trajanje**: 2–3 sata | **Razina**: Srednja

---

### [4: Istraživanje vrhunskih modela](./04.CuttingEdgeModels.md)
**Fokus**: LLM-ovi naspram SLM-ova, implementacija EdgeAI-ja i napredni primjeri

**Ključne teme**: Usporedba modela • Izvođenje na rubu naspram oblaka • Phi + ONNX Runtime • Aplikacija RAG s Chainlitom • Optimizacija WebGPU-a

**Primjer**: [Usmjerivač modela kao alata](./samples/06/README.md)

**Trajanje**: 3–4 sata | **Razina**: Napredna

---

### [5: Brza izrada agenata pokretanih umjetnom inteligencijom](./05.AIPoweredAgents.md)
**Fokus**: Arhitekture agenata, sistemski upiti, utemeljenje i orkestracija

**Ključne teme**: Obrasci dizajna agenata • Oblikovanje sistemskih upita • Tehnike utemeljenja • Sustavi s više agenata • Produkcijska implementacija

**Primjer**: [Orkestracija više agenata](./samples/05/README.md) • [Napredni sustav s više agenata](./samples/09/README.md)

**Trajanje**: 3–4 sata | **Razina**: Napredna

---

### [6: Foundry Local – modeli kao alati](./06.ModelsAsTools.md)
**Fokus**: Modularna rješenja umjetne inteligencije, skaliranje za poduzeća i obrasci za produkciju

**Ključne teme**: Modeli kao alati • Implementacija na uređaju • SDK/Integracija API-ja • Arhitekture za poduzeća • Strategije skaliranja

**Primjer**: [Usmjerivač modela kao alata](./samples/06/README.md) • [Okvir Foundry Tools](./samples/10/README.md)

**Trajanje**: 3–4 sata | **Razina**: Stručna

---

### [7: Obrasci izravne integracije API-ja](./samples/07/README.md)
**Fokus**: Izravna integracija REST API-ja bez ovisnosti o SDK-u radi maksimalne kontrole

**Ključne teme**: Implementacija HTTP klijenta • Prilagođena provjera autentičnosti • Nadzor stanja modela • Odgovori u toku • Obrada pogrešaka u produkciji

**Primjer**: [Izravni API klijent](./samples/07/README.md)

**Trajanje**: 2–3 sata | **Razina**: Srednja

---

### [8: Izvorna aplikacija za chat u sustavu Windows 11](./samples/08/README.md)
**Fokus**: Izrada modernih izvornih aplikacija za chat s integracijom Foundry Locala

**Ključne teme**: Razvoj u Electronu • Fluent Design System • Izvorna integracija sa sustavom Windows • Strujanje u stvarnom vremenu • Dizajn sučelja za chat

**Primjer**: [Aplikacija za chat u sustavu Windows 11](./samples/08/README.md)

**Trajanje**: 3–4 sata | **Razina**: Napredna

---

### [9: Napredna orkestracija više agenata](./samples/09/README.md)
**Fokus**: Napredna koordinacija agenata, delegiranje specijaliziranih zadataka i suradnički tijekovi rada umjetne inteligencije

**Ključne teme**: Inteligentna koordinacija agenata • Obrasci pozivanja funkcija • Komunikacija među agentima • Orkestracija tijekova rada • Mehanizmi osiguranja kvalitete

**Primjer**: [Napredni sustav s više agenata](./samples/09/README.md)

**Trajanje**: 4–5 sati | **Razina**: Stručna

---

### [10: Foundry Local kao okvir alata](./samples/10/README.md)
**Fokus**: Arhitektura usmjerena na alate za integraciju Foundry Locala u postojeće aplikacije i okvire

**Ključne teme**: Integracija s LangChainom • Funkcije Semantic Kernela • Okviri REST API-ja • CLI alati • Integracija s Jupyterom • Obrasci produkcijske implementacije

**Primjer**: [Okvir Foundry Tools](./samples/10/README.md)

**Trajanje**: 4–5 sati | **Razina**: Stručna

## Preduvjeti

Foundry Local prema zadanim postavkama dodjeljuje dinamički priključak. Pythonovi primjeri koji upotrebljavaju v2
SDK pokreću neobaveznu HTTP uslugu i dohvaćaju njezin URL iz `manager.urls`; vanjski
klijenti će možda morati upotrijebiti priključak prikazan u `foundry server status`.

### Zahtjevi sustava
- **Operacijski sustav**: Windows 11 (22H2 ili noviji)
- **Memorija**: 16 GB RAM-a (Za veće modele preporučuje se 32 GB)
- **Prostor za pohranu**: 50 GB slobodnog prostora za predmemoriranje modela
- **Hardver**: Preporučuje se uređaj s omogućenim NPU-om (Copilot+ PC), GPU nije obvezan
- **Mreža**: Brza internetska veza za početno preuzimanje modela

### Razvojno okruženje
- Visual Studio Code s proširenjem AI Toolkit
- Python 3.11–3.13 i pip (kompatibilni sa zajedničkim preduvjetima za Module08)
- Git za upravljanje verzijama
- PowerShell ili naredbeni redak
- Azure CLI (neobavezan za integraciju s oblakom)

### Potrebno predznanje
- Osnovno razumijevanje umjetne inteligencije/i koncepata strojnog učenja
- Poznavanje naredbenog retka
- Osnove programiranja u Pythonu
- Koncepti REST API-ja
- Osnovno poznavanje oblikovanja upita i izvođenja modela

## Vremenski plan modula

**Procijenjeno ukupno trajanje odjeljaka**: 28–38 sati ako se zbroje procjene za svih deset odjeljaka. U nekoliko se odjeljaka ponovno upotrebljavaju isti primjeri, pa ovaj zbroj ne predstavlja vrijeme potrebno za jednokratno dovršavanje svakog jedinstvenog primjera.

| Sesija | Područje fokusa | Primjeri | Vrijeme | Složenost |
|---------|------------|---------|------|------------|
|  1 | Postavljanje i osnove | 01, 02, 03 | 2–3 sata | Početna |
|  2 | Rješenja umjetne inteligencije | 04 | 2–3 sata | Srednja |
|  3 | Otvoreni kod | 05 | 2–3 sata | Srednja |
|  4 | Napredni modeli | 06 | 3–4 sata | Napredna |
|  5 | Agenti umjetne inteligencije | 05, 09 | 3–4 sata | Napredna |
|  6 | Alati za poduzeća | 06, 10 | 3–4 sata | Stručna |
|  7 | Izravna integracija API-ja | 07 | 2–3 sata | Srednja |
|  8 | Aplikacija za chat u sustavu Windows 11 | 08 | 3–4 sata | Napredna |
|  9 | Napredni sustav s više agenata | 09 | 4–5 sati | Stručna |
| 10 | Okvir alata | 10 | 4–5 sati | Stručna |

## Ključni resursi

**Službena dokumentacija:**
- [GitHub za Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) – Izvorni kod i službeni primjeri
- [Dokumentacija za Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) – Cjelovit vodič za postavljanje i upotrebu
- [Serija Model Mondays](https://aka.ms/model-mondays) – Tjedni pregledi modela i vodiči

**Zajednica i podrška:**
- [Rasprave o Foundry Localu](https://github.com/microsoft/Foundry-Local/discussions) – Pitanja i odgovori zajednice te zahtjevi za značajkama
- [Zajednica razvojnih inženjera Microsoft AI-ja](https://techcommunity.microsoft.com/category/artificialintelligence) – Najnovije vijesti i najbolje prakse

## Ishodi učenja

Po završetku ovog modula moći ćete:

### Tehnička stručnost
- **Implementirati i upravljati**: instalacijama Foundry Locala u razvojnim i produkcijskim okruženjima
- **Integrirati modele**: neometano raditi s različitim obiteljima modela iz Microsofta, Hugging Facea i zajednice
- **Izrađivati aplikacije**: stvarati aplikacije umjetne inteligencije spremne za produkciju s naprednim značajkama i optimizacijama
- **Razvijati agente**: implementirati napredne agente umjetne inteligencije s utemeljenjem, zaključivanjem i integracijom alata

### Strateško razumijevanje
- **Arhitekturne odluke**: donositi informirane odluke o lokalnoj implementaciji ili implementaciji u oblaku
- **Optimizacija performansi**: optimizirati performanse izvođenja u različitim hardverskim konfiguracijama
- **Skaliranje za poduzeća**: dizajnirati aplikacije koje se mogu skalirati od lokalnih prototipova do implementacija za poduzeća
- **Privatnost i sigurnost**: implementirati rješenja umjetne inteligencije koja štite privatnost lokalnim izvođenjem

### Sposobnosti za inovacije
- **Brza izrada prototipova**: brzo izrađivati i testirati koncepte aplikacija umjetne inteligencije u svih 10 oglednih obrazaca
- **Integracija sa zajednicom**: iskoristiti modele otvorenog koda i doprinositi ekosustavu
- **Napredni obrasci**: implementirati najsuvremenije obrasce umjetne inteligencije, uključujući RAG, agente i integraciju alata
- **Ovladavanje okvirima**: stručna integracija s LangChainom, Semantic Kernelom, Chainlitom i Electronom
- **Produkcijska implementacija**: implementirati skalabilna rješenja umjetne inteligencije, od lokalnih prototipova do sustava za poduzeća
- **Razvoj spreman za budućnost**: izrađivati aplikacije spremne za nove tehnologije i obrasce umjetne inteligencije

## Početak rada

1. **Postavljanje okruženja**: Provjerite imate li sustav Windows 11 s preporučenim hardverom (pogledajte Preduvjete)
2. **Instalirajte Foundry Local**: Slijedite sesiju 1 za cjelovitu instalaciju i konfiguraciju
3. **Pokrenite primjer 01**: Započnite s osnovnom integracijom REST API-ja kako biste provjerili postavljanje
4. **Napredujte kroz primjere**: Dovršite primjere 01–10 kako biste stekli sveobuhvatno znanje

## Pokazatelji uspjeha

Pratite napredak kroz svih 10 sveobuhvatnih primjera:

### Temeljna razina (Primjeri 01–03)
- [ ] Uspješno instalirajte i konfigurirajte Foundry Local
- [ ] Dovršite integraciju REST API-ja (Primjer 01)
- [ ] Implementirajte kompatibilnost s OpenAI SDK-om (Primjer 02)
- [ ] Provedite otkrivanje i testiranje performansi modela (Primjer 03)

### Razina aplikacija (Primjeri 04–06)
- [ ] Implementirajte i pokrenite najmanje 4 različite obitelji modela
- [ ] Izradite funkcionalnu RAG aplikaciju za chat (Primjer 04)
- [ ] Izradite sustav za orkestraciju više agenata (Primjer 05)
- [ ] Implementirajte inteligentno usmjeravanje modela (Primjer 06)

### Razina napredne integracije (Primjeri 07–10)
- [ ] Izradite API klijent spreman za produkciju (Primjer 07)
- [ ] Razvijte izvornu aplikaciju za chat u sustavu Windows 11 (Primjer 08)
- [ ] Implementirajte napredni sustav s više agenata (Primjer 09)
- [ ] Izradite sveobuhvatan okvir alata (Primjer 10)

### Pokazatelji ovladanosti
- [ ] Uspješno pokrenite svih 10 primjera bez pogrešaka
- [ ] Prilagodite najmanje 3 primjera određenim slučajevima upotrebe
- [ ] Implementirajte 2 ili više primjera u okruženjima nalik produkcijskima
- [ ] Doprinesite poboljšanjima ili proširenjima oglednog koda
- [ ] Integrirajte obrasce Foundry Locala u osobne/i profesionalne projekte

## Vodič za brzi početak – svih 10 primjera

### Postavljanje okruženja (Obvezno za sve primjere)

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

### Osnovni primjeri (01-06)

**Primjer 01: Brzi početak za REST chat**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Primjer 02: Integracija s OpenAI SDK-om**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Primjer 03: Otkrivanje i testiranje performansi modela**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Primjer 04: Aplikacija RAG s Chainlitom**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Primjer 05: Orkestracija više agenata**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Primjer 06: Usmjerivač modela kao alata**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Primjeri napredne integracije (07-10)

**Primjer 07: Izravni API klijent**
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

**Primjer 08: Aplikacija za chat u sustavu Windows 11**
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

**Primjer 09: Napredni sustav s više agenata**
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

**Uzorak 10: Foundry Tools Framework**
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

### Rješavanje uobičajenih problema

**Pogreške povezivanja s Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Problemi s učitavanjem modela**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Problemi s ovisnostima**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Sažetak

Ovaj modul predstavlja sam vrh razvoja rubne umjetne inteligencije, spajajući Microsoftove alate poslovne razine s fleksibilnošću i inovativnošću ekosustava otvorenog koda. Ovladavanjem alatom Foundry Local kroz svih 10 sveobuhvatnih uzoraka bit ćete na čelu razvoja aplikacija umjetne inteligencije.

**Cjelovit put učenja:**
- **Osnove** (Uzorci 01–03): integracija API-ja i upravljanje modelima
- **Aplikacije** (Uzorci 04–06): RAG, agenti i inteligentno usmjeravanje 
- **Napredno** (Uzorci 07–10): produkcijski okviri i integracija u poduzeću

Za integraciju s Azure OpenAI (Sesija 2), pogledajte pojedinačne datoteke README uzoraka za obavezne varijable okruženja i postavke verzije API-ja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->