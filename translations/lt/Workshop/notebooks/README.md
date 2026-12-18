# Dirbtuvių užrašinės

> **Interaktyvios Jupyter užrašinės praktiniam Edge AI mokymuisi**
>
> Nuoseklios savarankiško mokymosi pamokos: nuo pagrindinių pokalbių užbaigimų iki pažangių kelių agentų sistemų, naudojant Microsoft Foundry Local ir mažus kalbos modelius.

---

## 📖 Įvadas

Sveiki atvykę į **EdgeAI for Beginners dirbtuvių užrašinių** rinkinį. Šios interaktyvios Jupyter užrašinės suteikia praktinio mokymosi patirtį, kurioje realiuoju laiku rašysite, vykdysite ir išbandysite Edge AI kodą.

### Kodėl Jupyter užrašinės?

Skirtingai nei įprastos mokomosios medžiagos, šios užrašinės suteikia:

- **Interaktyvų mokymąsi**: Vykdykite kodo langelius ir iškart matykite rezultatus
- **Eksperimentavimą**: Keiskite parametrus ir stebėkite pokyčius realiuoju laiku
- **Dokumentaciją**: Eilutiniai paaiškinimai ir Markdown langeliai padeda suprasti sąvokas
- **Atkuriamumą**: Visiškai veikiantys pavyzdžiai, kuriais galite remtis ir kuriuos galite naudoti pakartotinai
- **Vizualizaciją**: Peržiūrėkite našumo metrikas, įterpinius ir rezultatus tiesiog užrašinėje

### Kuo šios užrašinės ypatingos?

Kiekviena užrašinė parengta laikantis **produkcinės aplinkos geriausios praktikos**:

✅ **Išsamus klaidų apdorojimas** – Tinkamas veikimas esant sutrikimams ir informatyvūs klaidų pranešimai  
✅ **Tipų užuominos ir dokumentacija** – Aiškios funkcijų signatūros ir dokumentacijos eilutės  
✅ **Našumo stebėjimas** – Žetonų naudojimo sekimas ir delsos matavimai  
✅ **Modulinis dizainas** – Daugkartinio naudojimo šablonai, kuriuos galite pritaikyti savo projektams  
✅ **Nuosekliai didėjantis sudėtingumas** – Sistemingai remiamasi ankstesnių užsiėmimų medžiaga

---

## 🎯 Mokymosi tikslai

### Pagrindiniai įgūdžiai, kuriuos įgysite

Dirbdami su šiomis užrašinėmis, puikiai įvaldysite:

1. **Vietinių DI paslaugų valdymą**
   - Konfigūruoti ir valdyti Microsoft Foundry Local paslaugas
   - Parinkti ir įkelti jūsų aparatinei įrangai tinkamus modelius
   - Stebėti išteklių naudojimą ir optimizuoti našumą
   - Tvarkyti paslaugų aptikimą ir būsenos tikrinimą

2. **DI programų kūrimą**
   - Vietoje įgyvendinti su OpenAI suderinamus pokalbių užbaigimus
   - Kurti srautines sąsajas, kad naudotojo patirtis būtų geresnė
   - Kurti veiksmingas užklausas mažiems kalbos modeliams
   - Integruoti vietinius modelius į programas

3. **Paieška papildytą generavimą (RAG)**
   - Kurti semantinę paiešką naudojant vektorinius įterpinius
   - Pagrįsti LLM atsakymus konkrečios srities dokumentais
   - Vertinti RAG kokybę pagal RAGAS metrikas
   - Plėsti sprendimą nuo prototipo iki produkcinės aplinkos

4. **Našumo optimizavimą**
   - Sistemingai lyginti kelių modelių našumą
   - Matuoti delsą, pralaidumą ir pirmojo žetono laiką
   - Lyginti mažus kalbos modelius su dideliais kalbos modeliais
   - Parinkti optimalius modelius pagal našumo ir/kokybės kompromisus

5. **Kelių agentų orkestravimą**
   - Kurti skirtingoms užduotims pritaikytus agentus
   - Įgyvendinti agentų atminties ir konteksto valdymą
   - Koordinuoti kelis agentus sudėtingose darbo eigose
   - Kurti agentų bendradarbiavimo koordinatoriaus šablonus

6. **Išmanųjį modelių parinkimą**
   - Įgyvendinti ketinimų atpažinimą ir šablonų sutapatinimą
   - Automatiškai nukreipti užklausas tinkamiems modeliams
   - Kurti kelių etapų konvejerius (planavimas → vykdymas → tobulinimas)
   - Kurti plečiamas modelių kaip įrankių architektūras

---

## 🎓 Mokymosi rezultatai

### Ką sukursite

| Užrašinė | Rezultatas | Demonstruojami įgūdžiai | Sudėtingumas |
|----------|-------------|---------------------|------------|
| **1 užsiėmimas** | Pokalbių programa su srautiniu perdavimu | Paslaugos sąranka, pagrindiniai užbaigimai, srautinio perdavimo UX | ⭐ Pradedantiesiems |
| **2 užsiėmimas (RAG)** | RAG konvejeris su vertinimu | Įterpiniai, semantinė paieška, kokybės metrikos | ⭐⭐ Vidutinis |
| **2 užsiėmimas (Vertinimas)** | RAG kokybės vertinimo įrankis | RAGAS metrikos, sisteminis vertinimas | ⭐⭐ Vidutinis |
| **3 užsiėmimas** | Kelių modelių našumo palyginimas | Našumo matavimas, modelių palyginimas | ⭐⭐ Vidutinis |
| **4 užsiėmimas** | SLM ir LLM palyginimo įrankis | Kompromisų analizė, optimizavimo strategijos | ⭐⭐⭐ Pažengusiems |
| **5 užsiėmimas** | Kelių agentų orkestratorius | Agentų kūrimas, atmintis, koordinavimas | ⭐⭐⭐ Pažengusiems |
| **6 užsiėmimas (Maršrutizatorius)** | Išmanioji maršrutizavimo sistema | Ketinimų atpažinimas, modelių parinkimas | ⭐⭐⭐ Pažengusiems |
| **6 užsiėmimas (Konvejeris)** | Kelių etapų konvejeris | Planavimas/vykdymas/tobulinimo darbo eigos | ⭐⭐⭐ Pažengusiems |

### Kompetencijų ugdymo eiga

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Dirbtuvių tvarkaraštis

### 🚀 Pusės dienos dirbtuvės (3,5 valandos)

**Puikiai tinka: komandos mokymams, hakatonams, konferencijų dirbtuvėms**

| Laikas | Trukmė | Užsiėmimas | Temos | Veiklos |
|------|----------|---------|--------|------------|
| **0:00** | 30 min. | Sąranka ir įvadas | Aplinkos sąranka, Foundry Local diegimas | Įdiekite priklausomybes, patikrinkite sąranką |
| **0:30** | 30 min. | 1 užsiėmimas | Pagrindiniai pokalbių užbaigimai, srautinis perdavimas | Paleiskite užrašinę, keiskite užklausas |
| **1:00** | 45 min. | 2 užsiėmimas | RAG konvejeris, įterpiniai, vertinimas | Sukurkite RAG sistemą, išbandykite užklausas |
| **1:45** | 15 min. | Pertrauka | ☕ Kava ir klausimai | — |
| **2:00** | 30 min. | 3 užsiėmimas | Kelių modelių našumo palyginimas | Palyginkite 3 ar daugiau modelių |
| **2:30** | 30 min. | 4 užsiėmimas | SLM ir LLM kompromisai | Išanalizuokite našumą/kokybė |
| **3:00** | 30 min. | 5–6 užsiėmimai | Kelių agentų sistemos ir maršrutizavimas | Susipažinkite su pažangiais šablonais |

**Rezultatas**: Dalyviai išsineša 6 veikiančias Edge AI programas ir produkcinei aplinkai paruoštus kodo šablonus.

---

### 🎓 Visos dienos dirbtuvės (6 valandos)

**Puikiai tinka: išsamiems mokymams, intensyviems kursams, universitetų kursams**

| Laikas | Trukmė | Užsiėmimas | Temos | Veiklos |
|------|----------|---------|--------|------------|
| **0:00** | 45 min. | Sąranka ir teorija | Aplinkos sąranka, Edge AI pagrindai | Įdiekite, patikrinkite, aptarkite naudojimo atvejus |
| **0:45** | 45 min. | 1 užsiėmimas | Išsami pažintis su pokalbių užbaigimais | Įgyvendinkite paprastus ir srautinius pokalbius |
| **1:30** | 30 min. | Pertrauka | ☕ Kava ir bendravimas | — |
| **2:00** | 60 min. | 2 užsiėmimas (Abu) | RAG konvejeris ir RAGAS vertinimas | Sukurkite visą RAG sistemą |
| **3:00** | 30 min. | Praktinė laboratorija 1 | Jūsų sričiai pritaikytas RAG | Pritaikykite savo dokumentams |
| **3:30** | 30 min. | Pietūs | 🍽️ | — |
| **4:00** | 45 min. | 3 užsiėmimas | Našumo palyginimo metodika | Sistemingas modelių palyginimas |
| **4:45** | 45 min. | 4 užsiėmimas | Optimizavimo strategijos | SLM ir LLM analizė |
| **5:30** | 60 min. | 5–6 užsiėmimai | Pažangus orkestravimas | Kelių agentų sistemos, maršrutizavimas |
| **6:30** | 30 min. | Praktinė laboratorija 2 | Sukurkite individualią agentų sistemą | Sukurkite savo orkestratorių |

**Rezultatas**: Išsamus Edge AI šablonų supratimas ir 2 individualūs projektai.

---

### 📚 Savarankiškas mokymasis (2 savaitės)

**Puikiai tinka: besimokantiems individualiai, internetiniams kursams, savarankiškoms studijoms**

#### 1 savaitė: pagrindai (6 valandos)

| Diena | Tema | Trukmė | Užrašinės | Namų darbai |
|-----|-------|----------|-----------|----------|
| **Pr** | Sąranka ir pagrindai | 1,5 val. | 1 užsiėmimas | Keiskite užklausas, išbandykite srautinį perdavimą |
| **Tr** | RAG pagrindai | 2 val. | 2 užsiėmimas (abu) | Pridėkite savo dokumentus |
| **Pn** | Našumo palyginimas | 1,5 val. | 3 užsiėmimas | Palyginkite papildomus modelius |
| **Št** | Apžvalga ir praktika | 1 val. | Visa 1 savaitė | Atlikite pratimus, šalinkite klaidas |

#### 2 savaitė: pažangios temos (5 valandos)

| Diena | Tema | Trukmė | Užrašinės | Namų darbai |
|-----|-------|----------|-----------|----------|
| **Pr** | Optimizavimas | 1,5 val. | 4 užsiėmimas | Užfiksuokite kompromisus |
| **Tr** | Kelių agentų sistemos | 2 val. | 5 užsiėmimas | Sukurkite individualius agentus |
| **Pn** | Išmanusis maršrutizavimas | 1,5 val. | 6 užsiėmimas (abu) | Sukurkite maršrutizavimo logiką |
| **Št** | Baigiamasis projektas | 2 val. | Integravimas | Sujunkite kelis šablonus |

**Rezultatas**: Edge AI šablonų įvaldymas ir projektas darbų aplankui.

---

## 📔 Užrašinių aprašymai

### 📘 1 užsiėmimas: pokalbių pradmenys
**Failas**: `session01_chat_bootstrap.ipynb`  
**Trukmė**: 20–30 minučių  
**Būtinos žinios**: Nėra  
**Sudėtingumas**: ⭐ Pradedantiesiems

**Ko išmoksite**:
- Įdiegti ir konfigūruoti Foundry Local Python SDK
- Naudoti `FoundryLocalManager` automatiniam paslaugos aptikimui
- Įgyvendinti pagrindinius pokalbių užbaigimus naudojant su OpenAI suderinamą API
- Kurti srautinius atsakymus, kad naudotojo patirtis būtų geresnė
- Tinkamai apdoroti klaidas ir paslaugos nepasiekiamumą

**Pagrindinės sąvokos**: Paslaugų valdymas, pokalbių užbaigimai, srautinis perdavimas, klaidų apdorojimas

**Ką sukursite**: Interaktyvią pokalbių programą su srautinio perdavimo palaikymu

---

### 📗 2 užsiėmimas: RAG konvejeris
**Failas**: `session02_rag_pipeline.ipynb`  
**Trukmė**: 30–45 minutės  
**Būtinos žinios**: 1 užsiėmimas  
**Sudėtingumas**: ⭐⭐ Vidutinis

**Ko išmoksite**:
- Įgyvendinti paieška papildytą generavimą (RAG) šabloną
- Kurti vektorinius įterpinius naudojant sentence-transformers
- Kurti semantinę paiešką pagal kosinusinį panašumą
- Pagrįsti LLM atsakymus srities dokumentais
- Apdoroti pasirenkamas priklausomybes naudojant importų apsaugas

**Pagrindinės sąvokos**: RAG architektūra, įterpiniai, semantinė paieška, vektorių panašumas

**Ką sukursite**: Dokumentais pagrįstą klausimų ir atsakymų sistemą

---

### 📗 2 užsiėmimas: RAG vertinimas naudojant RAGAS
**Failas**: `session02_rag_eval_ragas.ipynb`  
**Trukmė**: 30–45 minutės  
**Būtinos žinios**: 2 užsiėmimas: RAG konvejeris  
**Sudėtingumas**: ⭐⭐ Vidutinis

**Ko išmoksite**:
- Vertinti RAG kokybę pagal pramonėje taikomas standartines metrikas
- Matuoti konteksto aktualumą, atsakymo aktualumą ir pagrįstumą
- Naudoti RAGAS sisteminiam vertinimui
- Nustatyti ir spręsti RAG kokybės problemas
- Kurti savo sričiai skirtus vertinimo duomenų rinkinius

**Pagrindinės sąvokos**: RAG vertinimas, RAGAS metrikos, kokybės matavimas, sisteminis testavimas

**Ką sukursite**: RAG kokybės vertinimo sistemą

---

### 📙 3 užsiėmimas: atvirojo kodo modelių našumo palyginimas
**Failas**: `session03_benchmark_oss_models.ipynb`  
**Trukmė**: 30–45 minutės  
**Būtinos žinios**: 1 užsiėmimas  
**Sudėtingumas**: ⭐⭐ Vidutinis

**Ko išmoksite**:
- Sistemingai lyginti kelių modelių našumą
- Matuoti delsą, pralaidumą ir pirmojo žetono laiką
- Tinkamai valdyti modelių gedimus ir užtikrinti sklandų veikimą
- Lyginti skirtingų modelių šeimų našumą
- Vizualizuoti ir analizuoti našumo palyginimo rezultatus

**Pagrindinės sąvokos**: Našumo palyginimas, delsos matavimas, modelių palyginimas, statistinė analizė

**Ką sukursite**: Kelių modelių našumo palyginimo rinkinį

---

### 📙 4 užsiėmimas: modelių palyginimas (SLM ir LLM)
**Failas**: `session04_model_compare.ipynb`  
**Trukmė**: 30–45 minutės  
**Būtinos žinios**: 1 ir 3 užsiėmimai  
**Sudėtingumas**: ⭐⭐⭐ Pažengusiems

**Ko išmoksite**:
- Lyginti mažus kalbos modelius su dideliais kalbos modeliais
- Analizuoti našumo ir kokybės kompromisus
- Matuoti tinkamumo naudoti kraštiniuose įrenginiuose metrikas
- Parinkti optimalius modelius atsižvelgiant į diegimo apribojimus
- Dokumentuoti modelių parinkimo kriterijus

**Pagrindinės sąvokos**: Modelių parinkimas, kompromisų analizė, optimizavimo strategijos, diegimo planavimas

**Ką sukursite**: SLM ir LLM palyginimo sistemą

---

### 📕 5 užsiėmimas: kelių agentų orkestratorius
**Failas**: `session05_agents_orchestrator.ipynb`  
**Trukmė**: 45–60 minučių  
**Būtinos žinios**: 1–2 užsiėmimai  
**Sudėtingumas**: ⭐⭐⭐ Pažengusiems

**Ko išmoksite**:
- Kurti skirtingoms užduotims pritaikytus agentus
- Įgyvendinti agentų atminties ir konteksto valdymą
- Kurti agentų bendradarbiavimo koordinatoriaus šablonus
- Valdyti agentų ryšį ir užduočių perdavimą
- Stebėti kelių agentų sistemos našumą

**Pagrindinės sąvokos**: Agentų architektūra, koordinatoriaus šablonai, atminties valdymas, agentų orkestravimas

**Ką sukursite**: Kelių agentų sistemą su koordinatoriumi ir specializuotais agentais

---

### 📕 6 užsiėmimas: modelių maršrutizatorius
**Failas**: `session06_models_router.ipynb`  
**Trukmė**: 30–45 minutės  
**Būtinos žinios**: 1 ir 3 užsiėmimai  
**Sudėtingumas**: ⭐⭐⭐ Pažengusiems

**Ko išmoksite**:
- Įgyvendinti ketinimų atpažinimą ir šablonų sutapatinimą
- Kurti raktažodžiais pagrįstą modelių maršrutizavimą
- Automatiškai nukreipti užklausas tinkamiems modeliams
- Konfigūruoti kelių modelių registrus
- Stebėti maršrutizavimo sprendimus ir našumą

**Pagrindinės sąvokos**: Ketinimų atpažinimas, modelių maršrutizavimas, šablonų sutapatinimas, išmanusis parinkimas

**Ką sukursite**: Išmaniąją modelių maršrutizavimo sistemą

---

### 📕 6 užsiėmimas: kelių etapų konvejeris
**Failas**: `session06_models_pipeline.ipynb`  
**Trukmė**: 30–45 minutės  
**Būtinos žinios**: 1 užsiėmimas, 6 užsiėmimas: maršrutizatorius  
**Sudėtingumas**: ⭐⭐⭐ Pažengusiems

**Ko išmoksite**:
- Kurti kelių etapų DI konvejerius (planavimas → vykdymas → tobulinimas)
- Integruoti maršrutizatorių išmaniajam modelio parinkimui
- Įgyvendinti konvejerio klaidų apdorojimą ir atkūrimą
- Stebėti konvejerio našumą ir etapus
- Kurti plečiamas modelių kaip įrankių architektūras

**Pagrindinės sąvokos**: Konvejerio architektūra, kelių etapų apdorojimas, klaidų atkūrimas, plečiamumo šablonai

**Ką sukursite**: Išmanųjį kelių etapų konvejerį su maršrutizavimu

---

## 🚀 Pradžia

### Būtinos žinios

**Sistemos reikalavimai**:
- **OS**: Windows 10/11, macOS 11+ arba Linux (Ubuntu 20.04+)
- **RAM**: mažiausiai 8 GB, rekomenduojama 16 GB ar daugiau
- **Saugykla**: modeliams reikia bent 10 GB laisvos vietos
- **Aparatinė įranga**: CPU su AVX2; GPU (CUDA, Qualcomm NPU) neprivaloma

**Programinės įrangos reikalavimai**:
- **Python 3.11+** su pip
- **Jupyter Notebook** arba **VS Code** su Jupyter plėtiniu
- **Microsoft Foundry Local** įdiegta ir sukonfigūruota
- **Git** (saugyklai klonuoti)

### Diegimo veiksmai

#### 1. Įdiekite Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Diegimo patikra**:
```bash
foundry --version
```

#### 2. Paruoškite Python aplinką

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Paleiskite Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Paleiskite Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Greita patikra

Paleiskite tai Python langelyje, kad patikrintumėte sąranką:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Tikėtinas rezultatas**: Vietinio modelio atsakymas su pasisveikinimu.

---

## 📝 Praktiniai patarimai dirbtuvių vedėjams

### Dėstytojams

**Prieš dirbtuves**:
- ✅ Išsiųskite diegimo instrukcijas prieš savaitę
- ✅ Išbandykite visus bloknotus tikslinėje aparatinėje įrangoje
- ✅ Parenkite dažniausių problemų sprendimo vadovą
- ✅ Paruoškite atsarginius modelius (phi-3.5-mini, jei phi-4-mini neveikia)
- ✅ Sukurkite bendrą pokalbių kanalą klausimams

**Dirbtuvių metu**:
- ✅ Pradėkite nuo greito aplinkos patikrinimo (5 minutės)
- ✅ Iškart pasidalykite problemų sprendimo ištekliais
- ✅ Skatinkite eksperimentuoti ir atlikti pakeitimus
- ✅ Strategiškai suplanuokite pertraukas (po kas 2 užsiėmimų)
- ✅ Pasirūpinkite, kad padėjėjai galėtų padėti individualiai

**Po dirbtuvių**:
- ✅ Pasidalykite visais veikiančiais bloknotais ir sprendimais
- ✅ Pateikite nuorodas į papildomus išteklius
- ✅ Sukurkite tobulinimui skirtą grįžtamojo ryšio apklausą
- ✅ Surenkite konsultacijų valandas tolesniems klausimams

### Besimokantiesiems

**Mokykitės kuo efektyviau**:
- ✅ Užbaikite sąranką prieš prasidedant dirbtuvėms
- ✅ Patys paleiskite kiekvieną kodo langelį (ne tik skaitykite)
- ✅ Eksperimentuokite su parametrais ir užklausomis
- ✅ Užsirašykite įžvalgas ir svarbias smulkmenas
- ✅ Jei užstrigote, užduokite klausimų (tikėtina, kad kitiems kyla tas pats klausimas)

**Dažnos klaidos, kurių reikėtų vengti**:
- ❌ Praleisti langelių vykdymo tvarką (vykdykite paeiliui)
- ❌ Atidžiai neperskaityti klaidų pranešimų
- ❌ Skubėti ir nesistengti suprasti
- ❌ Ignoruoti Markdown paaiškinimus
- ❌ Neišsaugoti pakeistų bloknotų

**Derinimo patarimai**:
1. **Paslauga neveikia**: Patikrinkite `foundry server status`
2. **Importavimo klaidos**: Patikrinkite, ar aktyvinta virtualioji aplinka
3. **Modelis nerastas**: Paleiskite `foundry model list` kad būtų pateiktas įkeltų modelių sąrašas
4. **Lėtas veikimas**: Patikrinkite RAM naudojimą, uždarykite kitas programas
5. **Netikėti rezultatai**: Paleiskite branduolį iš naujo ir vykdykite visus langelius nuo pradžių

---

## 🔗 Papildomi ištekliai

### Dirbtuvių medžiaga

- **[Pagrindinis dirbtuvių vadovas](../Readme.md)** – apžvalga, mokymosi tikslai, karjeros galimybės
- **[Python pavyzdžiai](../../../../Workshop/samples)** – kiekvieno užsiėmimo atitinkami Python scenarijai
- **[Užsiėmimų vadovai](../../../../Workshop)** – išsamūs Markdown vadovai (Session01-06)
- **[Scenarijai](../../../../Workshop/scripts)** – tikrinimo ir testavimo priemonės
- **[Problemų sprendimas](./TROUBLESHOOTING.md)** – dažnos problemos ir jų sprendimai
- **[Greita pradžia](./quickstart.md)** – trumpas pradžios vadovas

### Dokumentacija

- **[Foundry Local dokumentai](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** – oficiali Microsoft dokumentacija
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** – OpenAI SDK nuoroda
- **[Sentence Transformers](https://www.sbert.net/)** – įterpinių modelių dokumentacija
- **[RAGAS Framework](https://docs.ragas.io/)** – RAG vertinimo metrikos

### Bendruomenė

- **[GitHub diskusijos](https://github.com/microsoft/edgeai-for-beginners/discussions)** – užduokite klausimų, dalykitės projektais
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** – bendruomenės pagalba realiuoju laiku
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** – techniniai klausimai ir atsakymai

---

## 🎯 Rekomendacijos dėl mokymosi kelio

### Pradedančiųjų programa (Pradėkite čia)

1. **1 užsiėmimas** – pokalbio parengimas
2. **2 užsiėmimas** – RAG konvejeris
3. **3 užsiėmimas** – modelių palyginimas pagal etalonus

**Trukmė**: ~2 valandos | **Dėmesys**: pagrindiniai šablonai

---

### Pažengusiųjų programa

1. Užbaikite pradedančiųjų programą
2. **2 užsiėmimas** – RAG vertinimas
3. **4 užsiėmimas** – modelių palyginimas

**Trukmė**: ~4 valandos | **Dėmesys**: kokybė ir optimizavimas

---

### Ekspertų programa (Visos dirbtuvės)

1. Užbaikite pažengusiųjų programą
2. **5 užsiėmimas** – kelių agentų orkestratorius
3. **6 užsiėmimas** – modelių maršrutizatorius
4. **6 užsiėmimas** – kelių etapų konvejeris

**Trukmė**: ~6 valandos | **Dėmesys**: produkcinės sistemos šablonai

---

### Individualaus projekto programa

1. Užbaikite pradedančiųjų programą (1–3 užsiėmimai)
2. Pasirinkite VIENĄ pažengusiųjų užsiėmimą pagal savo tikslą:
   - **RAG programėlės kūrimas?** → 2 užsiėmimo vertinimas
   - **Našumo optimizavimas?** → 4 užsiėmimo palyginimas
   - **Sudėtingos darbo eigos?** → 5 užsiėmimo orkestratorius
   - **Masteliuojama architektūra?** → 6 užsiėmimo maršrutizatorius + konvejeris

**Trukmė**: ~3 valandos | **Dėmesys**: konkrečiam projektui reikalingi įgūdžiai

---

## 📊 Sėkmės rodikliai

Stebėkite pažangą pagal šiuos etapus:

- [ ] **Sąranka baigta** – Foundry Local veikia, įdiegtos visos priklausomybės
- [ ] **Pirmasis pokalbis** – baigtas 1 užsiėmimas, veikia srautinis pokalbis
- [ ] **Sukurta RAG sistema** – baigtas 2 užsiėmimas, veikia dokumentų klausimų ir atsakymų sistema
- [ ] **Modeliai išbandyti pagal etalonus** – baigtas 3 užsiėmimas, surinkti našumo duomenys
- [ ] **Išanalizuoti kompromisai** – baigtas 4 užsiėmimas, užfiksuoti modelio pasirinkimo kriterijai
- [ ] **Agentai orkestruoti** – baigtas 5 užsiėmimas, veikia kelių agentų sistema
- [ ] **Įdiegtas maršrutizavimas** – baigtas 6 užsiėmimas, veikia išmanusis modelio parinkimas
- [ ] **Individualus projektas** – pritaikyti dirbtuvių šablonai savo atvejui

---

## 🤝 Prisidėjimas

Pastebėjote problemą arba turite pasiūlymą? Kviečiame prisidėti!

- **Pranešti apie problemas**: [GitHub problemos](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Siūlyti patobulinimus**: [GitHub diskusijos](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Siųsti PR**: Vadovaukitės [Prisidėjimo gairės](../../AGENTS.md)

---

## 📄 Licencija

Šios dirbtuvės yra dalis saugyklos [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) ir platinamos pagal [MIT licenciją](../../../../LICENSE).

---

**Pasiruošę kurti paruoštas naudoti Edge AI programas?**  
**Pradėkite nuo [1 užsiėmimas: pokalbio parengimas](./session01_chat_bootstrap.ipynb) →**

---

*Paskutinį kartą atnaujinta: 2025 m. spalio 8 d. | Dirbtuvių versija: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->