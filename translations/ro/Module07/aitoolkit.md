# Setul de instrumente AI pentru Visual Studio Code – Ghid de dezvoltare Edge AI

## Introducere

Bun venit la ghidul cuprinzător pentru utilizarea setului de instrumente AI pentru Visual Studio Code în dezvoltarea Edge AI. Pe măsură ce inteligența artificială trece de la procesarea centralizată în cloud la dispozitivele edge distribuite, dezvoltatorii au nevoie de instrumente puternice și integrate, capabile să gestioneze provocările specifice implementării edge — de la constrângerile de resurse la cerințele de funcționare offline.

Setul de instrumente AI pentru Visual Studio Code face legătura dintre acestea, oferind un mediu complet de dezvoltare, conceput special pentru crearea, testarea și optimizarea aplicațiilor AI care rulează eficient pe dispozitive edge. Indiferent dacă dezvoltați pentru senzori IoT, dispozitive mobile, sisteme încorporate sau servere edge, acest set de instrumente simplifică întregul flux de lucru pentru dezvoltare în mediul familiar VS Code.

Acest ghid vă va prezenta conceptele esențiale, instrumentele și cele mai bune practici pentru folosirea setului de instrumente AI în proiectele Edge AI, de la selectarea inițială a modelului până la implementarea în producție.

## Prezentare generală

Setul de instrumente AI pentru Visual Studio Code este o extensie puternică ce simplifică dezvoltarea agenților și crearea aplicațiilor AI. Setul oferă funcționalități complete pentru explorarea, evaluarea și implementarea modelelor AI de la furnizori precum Microsoft Foundry Models, Anthropic, OpenAI și Google, acceptând totodată rularea locală a modelelor cu ONNX și Ollama.

Ceea ce diferențiază setul de instrumente AI este abordarea sa cuprinzătoare asupra întregului ciclu de dezvoltare AI. Spre deosebire de instrumentele tradiționale de dezvoltare AI, care se concentrează pe aspecte individuale, setul de instrumente AI oferă un mediu integrat care acoperă descoperirea modelelor, experimentarea, dezvoltarea agenților, evaluarea și implementarea — toate în mediul familiar VS Code.

Platforma este concepută special pentru prototipare rapidă și implementare în producție, cu funcții precum generarea de prompturi, elemente de pornire rapidă, integrări MCP fără probleme (Model Context Protocol) și funcționalități extinse de evaluare. Pentru dezvoltarea Edge AI, aceasta înseamnă că puteți dezvolta, testa și optimiza eficient aplicații AI pentru scenarii de implementare edge, păstrând întregul flux de lucru pentru dezvoltare în VS Code.

## Obiective de învățare

La sfârșitul acestui ghid, veți putea să:

### Competențe de bază
- **Instalați și configurați** setul de instrumente AI pentru Visual Studio Code pentru fluxurile de lucru de dezvoltare Edge AI
- **Navigați și utilizați** interfața setului de instrumente AI, inclusiv Catalogul de modele, Playground și Agent Builder
- **Selectați și evaluați** modele AI potrivite pentru implementarea edge, în funcție de performanță și de constrângerile de resurse
- **Convertiți și optimizați** modele folosind formatul ONNX și tehnici de cuantizare pentru dispozitive edge

### Competențe de dezvoltare Edge AI
- **Proiectați și implementați** aplicații Edge AI folosind mediul de dezvoltare integrat
- **Efectuați testarea modelelor** în condiții similare celor edge, folosind inferența locală și monitorizarea resurselor
- **Creați și personalizați** agenți AI optimizați pentru scenarii de implementare edge
- **Evaluați performanța modelelor** folosind indicatori relevanți pentru edge computing (latență, utilizare a memoriei, acuratețe)

### Optimizare și implementare
- **Aplicați cuantizarea și reducerea parametrilor** pentru a reduce dimensiunea modelelor, menținând o performanță acceptabilă
- **Optimizați modelele** pentru platforme hardware edge specifice, inclusiv accelerarea CPU, GPU și NPU
- **Implementați cele mai bune practici** pentru dezvoltarea Edge AI, inclusiv gestionarea resurselor și strategiile de rezervă
- **Pregătiți modelele și aplicațiile** pentru implementarea în producție pe dispozitive edge

### Concepte avansate Edge AI
- **Integrați-vă cu cadrele Edge AI** inclusiv ONNX Runtime, Windows ML și TensorFlow Lite
- **Implementați arhitecturi cu mai multe modele** și scenarii de învățare federată pentru medii edge
- **Depanați problemele Edge AI obișnuite** inclusiv constrângerile de memorie, viteza inferenței și compatibilitatea hardware
- **Proiectați strategii de monitorizare și înregistrare în jurnal** pentru aplicații Edge AI în producție

### Aplicare practică
- **Creați soluții Edge AI complete** de la selectarea modelului până la implementare
- **Demonstrați competențe** în fluxurile de lucru specifice dezvoltării edge și în tehnicile de optimizare
- **Aplicați conceptele învățate** la cazuri de utilizare Edge AI din lumea reală, inclusiv aplicații IoT, mobile și încorporate
- **Evaluați și comparați** diferite strategii de implementare Edge AI și compromisurile aferente

## Caracteristici esențiale pentru dezvoltarea Edge AI

### 1. Catalogul și descoperirea modelelor
- **Asistență pentru mai mulți furnizori**: Răsfoiți și accesați modele AI de la Microsoft Foundry Models, Anthropic, OpenAI, Google și alți furnizori
- **Integrarea modelelor locale**: Descoperirea simplificată a modelelor ONNX și Ollama pentru implementarea edge
- **Microsoft Foundry Models**: Conectați-vă la modelele implementate folosind un punct final de proiect Foundry și o cheie API sau autentificarea Microsoft Entra
- **Compararea modelelor**: Comparați modelele alăturat pentru a găsi echilibrul optim pentru constrângerile dispozitivelor edge

### 2. Playground interactiv
- **Mediu de testare interactiv**: Experimentați rapid cu funcționalitățile modelelor într-un mediu controlat
- **Asistență multimodală**: Testați cu imagini, text și alte intrări tipice scenariilor edge
- **Experimentare în timp real**: Feedback imediat cu privire la răspunsurile și performanța modelelor
- **Optimizarea parametrilor**: Reglați fin parametrii modelului în funcție de cerințele implementării edge

### 3. Generator de (agenți) Prompturi
- **Generare în limbaj natural**: Generați prompturi inițiale folosind descrieri în limbaj natural
- **Rafinare iterativă**: Îmbunătățiți prompturile pe baza răspunsurilor și a performanței modelului
- **Descompunerea sarcinilor**: Descompuneți sarcini complexe folosind concatenarea prompturilor și rezultate structurate
- **Asistență pentru variabile**: Folosiți variabile în prompturi pentru comportamentul dinamic al agenților
- **Generarea codului pentru producție**: Generați cod gata de producție pentru dezvoltarea rapidă a aplicațiilor

### 4. Rulare în lot și evaluare
- **Testarea mai multor modele**: Executați simultan mai multe prompturi pe modelele selectate
- **Testare eficientă la scară largă**: Testați eficient diverse intrări și configurații
- **Cazuri de testare personalizate**: Rulați agenți cu cazuri de testare pentru a le valida funcționalitatea
- **Compararea performanței**: Comparați rezultatele pentru diferite modele și configurații

### 5. Evaluarea modelelor cu seturi de date
- **Indicatori standard**: Testați modelele AI folosind evaluatoare integrate (scor F1, relevanță, similitudine, coerență)
- **Evaluatoare personalizate**: Creați propriii indicatori de evaluare pentru anumite cazuri de utilizare
- **Integrarea seturilor de date**: Testați modelele folosind seturi de date cuprinzătoare
- **Măsurarea performanței**: Cuantificați performanța modelelor pentru a lua decizii de implementare edge

### 6. Funcționalități de ajustare fină
- **Personalizarea modelelor**: Personalizați modelele pentru anumite cazuri de utilizare și domenii
- **Adaptare specializată**: Adaptați modelele la domenii și cerințe specializate
- **Optimizare edge**: Ajustați fin modelele special pentru constrângerile implementării edge
- **Antrenare specifică domeniului**: Creați modele adaptate anumitor cazuri de utilizare edge

### 7. Integrarea instrumentelor MCP
- **Conectivitate cu instrumente externe**: Conectați agenții la instrumente externe prin servere Model Context Protocol
- **Acțiuni din lumea reală**: Permiteți agenților să interogheze baze de date, să acceseze API-uri sau să execute logică personalizată
- **Servere MCP existente**: Folosiți instrumente prin protocoalele (stdio) sau HTTP (server-sent event) existente
- **Dezvoltare MCP personalizată**: Creați și generați structura unor servere MCP noi, cu testare în Agent Builder

### 8. Dezvoltarea și testarea agenților
- **Asistență pentru apelarea funcțiilor**: Permiteți agenților să invoce dinamic funcții externe
- **Testarea integrării în timp real**: Testați integrările prin rulări în timp real și utilizarea instrumentelor
- **Gestionarea versiunilor agenților**: Controlul versiunilor pentru agenți, cu funcții de comparare a rezultatelor evaluării
- **Depanare și urmărire**: Funcționalități de urmărire locală și depanare pentru dezvoltarea agenților

## Fluxul de lucru pentru dezvoltarea Edge AI

### Etapa 1: Descoperirea și selectarea modelelor
1. **Explorați catalogul de modele**: Folosiți catalogul de modele pentru a găsi modele potrivite implementării edge
2. **Comparați performanța**: Evaluați modelele în funcție de dimensiune, acuratețe și viteza inferenței
3. **Testați local**: Folosiți modele Ollama sau ONNX pentru a testa local înainte de implementarea edge
4. **Evaluați cerințele de resurse**: Determinați necesarul de memorie și de putere de calcul pentru dispozitivele edge vizate

### Etapa 2: Optimizarea modelelor
1. **Convertiți în ONNX**: Convertiți modelele selectate în format ONNX pentru compatibilitate edge
2. **Aplicați cuantizarea**: Reduceți dimensiunea modelelor prin cuantizare INT8 sau INT4
3. **Optimizare hardware**: Optimizați pentru hardware-ul edge vizat (ARM, x86, acceleratoare specializate)
4. **Validarea performanței**: Validați dacă modelele optimizate mențin o acuratețe acceptabilă

### Etapa 3: Dezvoltarea aplicațiilor
1. **Proiectarea agenților**: Folosiți Agent Builder pentru a crea agenți AI optimizați pentru edge
2. **Ingineria prompturilor**: Dezvoltați prompturi care funcționează eficient cu modele edge mai mici
3. **Testarea integrării**: Testați agenții în condiții edge simulate
4. **Generarea codului**: Generați cod de producție optimizat pentru implementarea edge

### Etapa 4: Evaluare și testare
1. **Evaluarea în lot**: Testați mai multe configurații pentru a găsi setările edge optime
2. **Profilarea performanței**: Analizați viteza inferenței, utilizarea memoriei și acuratețea
3. **Simulare edge**: Testați în condiții similare mediului vizat pentru implementarea edge
4. **Testare la solicitare intensă**: Evaluați performanța în diverse condiții de încărcare

### Etapa 5: Pregătirea implementării
1. **Optimizare finală**: Aplicați optimizările finale pe baza rezultatelor testării
2. **Pregătirea pachetului pentru implementare**: Împachetați modelele și codul pentru implementarea edge
3. **Documentație**: Documentați cerințele și configurația implementării
4. **Configurarea monitorizării**: Pregătiți monitorizarea și înregistrarea în jurnal pentru implementarea edge

## Publicul-țintă pentru dezvoltarea Edge AI

### Dezvoltatori Edge AI
- Dezvoltatori de aplicații care construiesc dispozitive edge cu funcții AI și soluții IoT
- Dezvoltatori de sisteme încorporate care integrează funcționalități AI în dispozitive cu resurse limitate
- Dezvoltatori de aplicații mobile care creează aplicații AI ce rulează pe smartphone-uri și tablete

### Ingineri Edge AI
- Ingineri AI care optimizează modelele pentru implementarea edge și gestionează fluxurile de inferență
- Ingineri DevOps care implementează și gestionează modele AI în infrastructuri edge distribuite
- Ingineri de performanță care optimizează sarcinile de lucru AI pentru constrângerile hardware edge

### Cercetători și cadre didactice
- Cercetători AI care dezvoltă modele și algoritmi eficienți pentru edge computing
- Cadre didactice care predau concepte Edge AI și demonstrează tehnici de optimizare
- Studenți care învață despre provocările și soluțiile implementării Edge AI

## Cazuri de utilizare Edge AI

### Dispozitive IoT inteligente
- **Recunoașterea imaginilor în timp real**: Implementați modele de viziune computerizată pe camere și senzori IoT
- **Procesarea vocii**: Implementați recunoașterea vorbirii și procesarea limbajului natural pe difuzoare inteligente
- **Mentenanță predictivă**: Rulați modele de detectare a anomaliilor pe dispozitive edge industriale
- **Monitorizarea mediului**: Implementați modele de analiză a datelor senzorilor pentru aplicații de mediu

### Aplicații mobile și încorporate
- **Traducere pe dispozitiv**: Implementați modele de traducere lingvistică ce funcționează offline
- **Realitate augmentată**: Implementați recunoașterea și urmărirea obiectelor în timp real pentru aplicații AR
- **Monitorizarea sănătății**: Rulați modele de analiză a sănătății pe dispozitive portabile și echipamente medicale
- **Sisteme autonome**: Implementați modele de luare a deciziilor pentru drone, roboți și vehicule

### Infrastructură edge computing
- **Centre de date edge**: Implementați modele AI în centre de date edge pentru aplicații cu latență redusă
- **Integrare CDN**: Integrați capabilități de procesare AI în rețelele de distribuire a conținutului
- **Edge 5G**: Valorificați edge computing 5G pentru aplicații bazate pe AI
- **Fog computing**: Implementați procesarea AI în medii fog computing

## Instalare și configurare

### Instalarea extensiei
Instalați extensia AI Toolkit direct din Visual Studio Code Marketplace:

**ID-ul extensiei**: `ms-windows-ai-studio.windows-ai-studio`

**Metode de instalare**:
1. **Visual Studio Code Marketplace**: Căutați „AI Toolkit” în vizualizarea Extensions
2. **Linie de comandă**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Instalare directă**: Descărcați din [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Cerințe preliminare pentru dezvoltarea Edge AI
- **Visual Studio Code**: Se recomandă cea mai recentă versiune
- **Mediu Python**: Python 3.8+ cu bibliotecile AI necesare
- **ONNX Runtime** (Opțional): pentru inferența modelelor ONNX
- **Ollama** (Opțional): pentru servirea locală a modelelor
- **Instrumente de accelerare hardware**: CUDA, OpenVINO sau acceleratoare specifice platformei

### Configurarea inițială
1. **Activarea extensiei**: Deschideți VS Code și verificați dacă AI Toolkit apare în bara de activități
2. **Configurarea furnizorilor de modele**: Configurați accesul la Microsoft Foundry Models, OpenAI, Anthropic sau alți furnizori de modele
3. **Mediu local**: Configurați mediul Python și instalați pachetele necesare
4. **Accelerare hardware**: Configurați accelerarea GPU/și NPU, dacă este disponibilă
5. **Integrarea MCP**: Configurați serverele Model Context Protocol, dacă este necesar

### Listă de verificare pentru prima configurare
- [ ] Extensia AI Toolkit este instalată și activată
- [ ] Catalogul de modele este accesibil, iar modelele pot fi descoperite
- [ ] Playground funcționează pentru testarea modelelor
- [ ] Agent Builder este accesibil pentru dezvoltarea prompturilor
- [ ] Mediul de dezvoltare locală este configurat
- [ ] Accelerarea hardware (dacă este disponibilă) este configurată corespunzător

## Primii pași cu AI Toolkit

### Ghid de pornire rapidă

Microsoft Foundry Models este calea recomandată pentru utilizarea modelelor cloud în acest ghid. GitHub Models a fost retras la 30 iulie 2026, prin urmare playground-ul, catalogul și API-ul său de inferență nu mai sunt disponibile. Folosiți în schimb punctul final al proiectului Foundry și o cheie API sau autentificarea Microsoft Entra.

1. **Instalare**: Urmați [ghidul de instalare](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) pentru a configura AI Toolkit pe dispozitivul dvs.
2. **Descoperirea modelelor**: Din vizualizarea arborescentă a extensiei, selectați **CATALOG > Models** pentru a explora modelele disponibile
3. **Conectarea la Foundry**: În vizualizarea Chat, selectați **Manage Language Models**, alegeți **Add Models** > **Azure**, și introduceți punctul final al proiectului Foundry și cheia API, conform descrierii din ghidul de migrare.
4. **Testare în Playground**: Din orice card de model, selectați **Try in Playground** pentru a începe să experimentați cu funcționalitățile modelului

Punctul final al proiectului Foundry și punctul final al resursei compatibile cu OpenAI sunt URL-uri diferite. Un punct final de proiect are forma `https://<resource>.services.ai.azure.com/api/projects/<project>` și este utilizat cu SDK-ul proiectului Foundry. În schimb, SDK-ul OpenAI se conectează la `https://<resource>.openai.azure.com/openai/v1/`.

De exemplu, SDK-ul proiectului Foundry poate folosi autentificarea Microsoft Entra:

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()
```

Pentru aplicațiile care utilizează direct SDK-ul OpenAI, setați `model` la numele implementării. Setați `AZURE_INFERENCE_CREDENTIAL` la cheia API Foundry sau utilizați în schimb un furnizor de tokenuri Microsoft Entra.

**Politica de verificare a implementărilor:** Această verificare necesită o perioadă de funcționare de cel puțin opt luni începând cu 12 decembrie 2026. Implementați numai o versiune GA exactă a unui model Microsoft Foundry/versiune/ofertă/regiune atunci când dovezile oficiale privind ciclul de viață arată că acesta nu va fi retras înainte de 12 august 2027. Consultați în timp real [calendarul de retragere a modelelor Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) și [disponibilitatea în regiuni](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). O dată de retragere ulterioară termenului-limită nu dovedește că data de depreciere va fi mai târzie. Dacă sursele nu confirmă perioada de funcționare necesară, lăsați implementarea ca substituent și nu declarați că respectă cerințele.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://<resource>.openai.azure.com/openai/v1/",
    api_key=os.environ["AZURE_INFERENCE_CREDENTIAL"],
)

response = client.chat.completions.create(
    model="<deployment-name>",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

Astfel, se păstrează fluxul de lucru familiar al SDK-ului OpenAI: punctul final al resursei identifică resursa Foundry, variabila de mediu furnizează cheia, iar `model` numește implementarea. Pentru detalii despre migrare, consultați [Migrarea de la GitHub Models la Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Primii pași cu SDK-ul Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)și [Migrarea la SDK-ul OpenAI](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Dezvoltarea IA edge pas cu pas

#### Pasul 1: Explorarea și selectarea modelelor
1. Deschideți vizualizarea AI Toolkit din bara de activități VS Code
2. Răsfoiți Catalogul de modele pentru a găsi modele potrivite implementării edge
3. Filtrați după furnizor (Microsoft Foundry Models, ONNX, Ollama) în funcție de cerințele edge
4. Utilizați **Testați în Playground** pentru a testa imediat capabilitățile modelelor

#### Pasul 2: Dezvoltarea agenților
1. Utilizați **Prompt Agent Builder (Agent) Builder** pentru a crea agenți IA optimizați pentru edge
2. Generați prompturi inițiale folosind descrieri în limbaj natural
3. Iterați și rafinați prompturile pe baza răspunsurilor modelului
4. Integrați instrumente MCP pentru a îmbunătăți capabilitățile agenților

#### Pasul 3: Testare și evaluare
1. Utilizați **Executare în bloc** pentru a testa mai multe prompturi pe modelele selectate
2. Rulați agenți cu cazuri de testare pentru a le valida funcționalitatea
3. Evaluați acuratețea și performanța folosind valori integrate sau personalizate
4. Comparați diferite modele și configurații

#### Pasul 4: Ajustare fină și optimizare
1. Personalizați modelele pentru cazuri de utilizare edge specifice
2. Aplicați ajustarea fină specifică domeniului
3. Optimizați pentru constrângerile implementării edge
4. Creați versiuni și comparați diferite configurații ale agenților

#### Pasul 5: Pregătirea implementării
1. Generați cod pregătit pentru producție folosind Agent Builder
2. Configurați conexiunile la serverele MCP pentru utilizarea în producție
3. Pregătiți pachetele de implementare pentru dispozitive edge
4. Configurați valorile de monitorizare și evaluare

## Exemple pentru AI Toolkit 

Încercați exemplele noastre
Exemplele din [AI Toolkit](https://github.com/Azure-Samples/AI_Toolkit_Samples) sunt concepute pentru a-i ajuta pe dezvoltatori și cercetători să exploreze și să implementeze eficient soluții IA. 

Exemplele noastre includ:

Cod exemplificativ: exemple predefinite care demonstrează funcționalitățile IA, cum ar fi antrenarea, implementarea sau integrarea modelelor în aplicații.
Documentație: ghiduri și tutoriale care îi ajută pe utilizatori să înțeleagă caracteristicile AI Toolkit și modul de utilizare a acestora.
Cerințe preliminare

- Visual Studio Code
- AI Toolkit pentru Visual Studio Code
- Punctul final al proiectului Microsoft Foundry
- Cheie API Foundry sau autentificare Microsoft Entra
- Foundry Local

## Cele mai bune practici pentru dezvoltarea IA edge

### Selectarea modelului
- **Constrângeri privind dimensiunea**: Alegeți modele care se încadrează în limitele de memorie ale dispozitivelor-țintă
- **Viteza inferenței**: Prioritizați modelele cu timpi rapizi de inferență pentru aplicațiile în timp real
- **Compromisuri privind acuratețea**: Echilibrați acuratețea modelului cu constrângerile de resurse
- **Compatibilitatea formatelor**: Preferați formatele ONNX sau optimizate hardware pentru implementarea edge

### Tehnici de optimizare
- **Cuantizare**: Utilizați cuantizarea INT8 sau INT4 pentru a reduce dimensiunea modelului și a-i îmbunătăți viteza
- **Eliminarea parametrilor inutili**: Eliminați parametrii inutili ai modelului pentru a reduce cerințele de calcul
- **Distilarea cunoștințelor**: Creați modele mai mici care păstrează performanța celor mai mari
- **Accelerarea hardware**: Profitați de NPU-uri, GPU-uri sau acceleratoare specializate atunci când sunt disponibile

### Fluxul de lucru pentru dezvoltare
- **Testare iterativă**: Testați frecvent în condiții similare celor edge pe parcursul dezvoltării
- **Monitorizarea performanței**: Monitorizați continuu utilizarea resurselor și viteza inferenței
- **Controlul versiunilor**: Urmăriți versiunile modelelor și setările de optimizare
- **Documentație**: Documentați toate deciziile de optimizare și compromisurile privind performanța

### Considerații privind implementarea
- **Monitorizarea resurselor**: Monitorizați memoria, utilizarea procesorului și consumul de energie în producție
- **Strategii de rezervă**: Implementați mecanisme de rezervă pentru cazurile de eșec ale modelului
- **Mecanisme de actualizare**: Planificați actualizările modelelor și gestionarea versiunilor
- **Securitate**: Implementați măsuri de securitate adecvate pentru aplicațiile IA edge

## Integrarea cu cadrele de lucru IA edge

### ONNX Runtime
- **Implementare multiplatformă**: Implementați modele ONNX pe diverse platforme edge
- **Optimizare hardware**: Profitați de optimizările ONNX Runtime specifice hardware-ului
- **Suport pentru dispozitive mobile**: Utilizați ONNX Runtime Mobile pentru aplicații de smartphone și tabletă
- **Integrare IoT**: Implementați pe dispozitive IoT folosind distribuțiile ONNX Runtime compacte

### Windows ML
- **Dispozitive Windows**: Optimizați pentru dispozitive edge și PC-uri bazate pe Windows
- **Accelerare NPU**: Profitați de unitățile de procesare neuronală de pe dispozitivele Windows
- **DirectML**: Utilizați DirectML pentru accelerarea GPU pe platformele Windows
- **Integrare UWP**: Integrați cu aplicațiile Universal Windows Platform

### TensorFlow Lite
- **Optimizare pentru dispozitive mobile**: Implementați modele TensorFlow Lite pe dispozitive mobile și încorporate
- **Delegați hardware**: Utilizați delegați hardware specializați pentru accelerare
- **Microcontrolere**: Implementați pe microcontrolere folosind TensorFlow Lite Micro
- **Suport multiplatformă**: Implementați pe Android, iOS și sisteme Linux încorporate

### Azure IoT Edge
- **Hibrid cloud-edge**: Combinați antrenarea în cloud cu inferența edge
- **Implementarea modulelor**: Implementați modele IA ca module IoT Edge
- **Gestionarea dispozitivelor**: Gestionați de la distanță dispozitivele edge și actualizările modelelor
- **Telemetrie**: Colectați date despre performanță și valori ale modelelor din implementările edge

## Scenarii IA edge avansate

### Implementarea mai multor modele
- **Ansambluri de modele**: Implementați mai multe modele pentru o acuratețe mai bună sau redundanță
- **Testare/A/B**: Testați simultan modele diferite pe dispozitive edge
- **Selectare dinamică**: Alegeți modelele în funcție de condițiile actuale ale dispozitivului
- **Partajarea resurselor**: Optimizați utilizarea resurselor între mai multe modele implementate

### Învățare federată
- **Antrenare distribuită**: Antrenați modele pe mai multe dispozitive edge
- **Protejarea confidențialității**: Păstrați datele de antrenare local, partajând în același timp îmbunătățirile modelului
- **Învățare colaborativă**: Permiteți dispozitivelor să învețe din experiențele colective
- **Coordonare edge-cloud**: Coordonați învățarea între dispozitivele edge și infrastructura cloud

### Procesare în timp real
- **Procesarea fluxurilor**: Procesați fluxuri continue de date pe dispozitive edge
- **Inferență cu latență redusă**: Optimizați pentru o latență minimă a inferenței
- **Procesare în loturi**: Procesați eficient loturi de date pe dispozitive edge
- **Procesare adaptivă**: Ajustați procesarea în funcție de capacitățile actuale ale dispozitivului

## Depanarea dezvoltării IA edge

### Probleme frecvente
- **Constrângeri de memorie**: Modelul este prea mare pentru memoria dispozitivului-țintă
- **Viteza inferenței**: Inferența modelului este prea lentă pentru cerințele în timp real
- **Degradarea acurateței**: Optimizarea reduce acuratețea modelului într-o măsură inacceptabilă
- **Compatibilitate hardware**: Modelul nu este compatibil cu hardware-ul-țintă

### Strategii de depanare
- **Analiza performanței**: Utilizați funcțiile de urmărire din AI Toolkit pentru a identifica blocajele
- **Monitorizarea resurselor**: Monitorizați utilizarea memoriei și a procesorului în timpul dezvoltării
- **Testare incrementală**: Testați optimizările incremental pentru a izola problemele
- **Simulare hardware**: Utilizați instrumente de dezvoltare pentru a simula hardware-ul-țintă

### Soluții de optimizare
- **Cuantizare suplimentară**: Aplicați tehnici de cuantizare mai agresive
- **Arhitectura modelului**: Luați în considerare arhitecturi de modele diferite, optimizate pentru edge
- **Optimizarea preprocesării**: Optimizați preprocesarea datelor pentru constrângerile edge
- **Optimizarea inferenței**: Utilizați optimizări ale inferenței specifice hardware-ului

## Resurse și pașii următori

### Documentație oficială
- [Documentația pentru dezvoltatori AI Toolkit](https://aka.ms/AIToolkit/doc)
- [Ghid de instalare și configurare](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [Documentația VS Code Intelligent Apps](https://code.visualstudio.com/docs/intelligentapps)
- [Migrarea de la GitHub Models la Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Puncte finale Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Calendarul de retragere a modelelor Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Migrarea de la Azure AI Inference SDK la OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Primii pași cu SDK-ul Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Model Context Protocol (MCP) Documentație](https://modelcontextprotocol.io/)

### Comunitate și asistență
- [Depozitul GitHub AI Toolkit](https://github.com/microsoft/vscode-ai-toolkit)
- [Probleme și solicitări de funcționalități pe GitHub](https://aka.ms/AIToolkit/feedback)
- [Comunitatea Azure AI Foundry de pe Discord](https://aka.ms/azureaifoundry/discord)
- [Marketplace-ul de extensii VS Code](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Resurse tehnice
- [Documentația ONNX Runtime](https://onnxruntime.ai/)
- [Documentația Ollama](https://ollama.ai/)
- [Documentația Windows ML](https://docs.microsoft.com/en-us/windows/ai/)
- [Documentația Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Parcursuri de învățare
- [Curs introductiv despre IA edge](../Module01/README.md)
- [Ghid pentru modele lingvistice mici](../Module02/README.md)
- [Strategii de implementare edge](../Module03/README.md)
- [Dezvoltarea IA edge pentru Windows](./windowdeveloper.md)

### Resurse suplimentare
- **Statistici ale depozitului**: peste 1,8 mii de stele, peste 150 de fork-uri, peste 18 colaboratori
- **Licență**: Licență MIT
- **Securitate**: Se aplică politicile de securitate Microsoft
- **Telemetrie**: Respectă setările de telemetrie VS Code

## Concluzie

AI Toolkit pentru Visual Studio Code este o platformă cuprinzătoare pentru dezvoltarea modernă a IA, oferind capabilități simplificate de dezvoltare a agenților, deosebit de valoroase pentru aplicațiile IA edge. Cu un catalog de modele care acceptă furnizori precum Microsoft Foundry Models, Anthropic, OpenAI și Google, alături de execuția locală prin ONNX și Ollama, setul de instrumente oferă flexibilitatea necesară pentru diverse scenarii de implementare edge.

Punctul forte al setului de instrumente constă în abordarea sa integrată: de la descoperirea și experimentarea cu modele în Playground până la dezvoltarea avansată a agenților cu Prompt Builder, capabilitățile complete de evaluare și integrarea fără probleme a instrumentelor MCP. Pentru dezvoltatorii de IA edge, aceasta înseamnă prototiparea și testarea rapidă a agenților IA înainte de implementarea edge, cu posibilitatea de a itera rapid și de a optimiza pentru medii cu resurse limitate.

Printre avantajele cheie pentru dezvoltarea IA edge se numără:
- **Experimentare rapidă**: Testați rapid modelele și agenții înainte de a decide implementarea edge
- **Flexibilitate cu mai mulți furnizori**: Accesați modele din diverse surse pentru a găsi soluțiile edge optime
- **Dezvoltare locală**: Testați cu ONNX și Ollama pentru dezvoltare offline, cu protejarea confidențialității
- **Pregătire pentru producție**: Generați cod pregătit pentru producție și integrați-vă cu instrumente externe prin MCP
- **Evaluare cuprinzătoare**: Utilizați valori integrate și personalizate pentru a valida performanța IA edge

Pe măsură ce IA se orientează tot mai mult către scenarii de implementare edge, AI Toolkit pentru VS Code oferă mediul de dezvoltare și fluxul de lucru necesare pentru a crea, testa și optimiza aplicații inteligente destinate mediilor cu resurse limitate. Fie că dezvoltați soluții IoT, aplicații IA mobile sau sisteme de inteligență încorporate, setul cuprinzător de funcționalități și fluxul de lucru integrat al acestui set de instrumente susțin întregul ciclu de viață al dezvoltării IA edge.

Datorită dezvoltării continue și comunității active (peste 1,8 mii de stele pe GitHub), AI Toolkit rămâne în avangarda instrumentelor de dezvoltare IA și evoluează continuu pentru a răspunde nevoilor dezvoltatorilor IA moderni care creează soluții pentru scenarii de implementare edge.

[Următorul: Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->