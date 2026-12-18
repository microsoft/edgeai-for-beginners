# Capitolul 07: Exemple EdgeAI

Edge AI reprezintă convergența dintre inteligența artificială și edge computing, permițând procesarea inteligentă direct pe dispozitive, fără a depinde de conectivitatea la cloud. Acest capitol explorează cinci implementări EdgeAI distincte, bazate pe platforme și cadre diferite, evidențiind versatilitatea și puterea rulării modelelor AI la marginea rețelei.

## 1. EdgeAI pe NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano reprezintă un progres major în domeniul calculului Edge AI accesibil, oferind o performanță AI de până la 67 TOPS într-un format compact, de mărimea unui card de credit. Această puternică platformă Edge AI democratizează dezvoltarea AI generative pentru pasionați, studenți și dezvoltatori profesioniști deopotrivă.

### Caracteristici cheie
- Oferă o performanță AI de până la 67 TOPS — o îmbunătățire de 1,7 ori față de predecesorul său
- 1024 de nuclee CUDA și până la 32 de nuclee Tensor pentru procesare AI
- CPU Arm Cortex-A78AE v8.2 pe 64 de biți, cu 6 nuclee și frecvență maximă de 1,5 GHz
- La prețul de doar $249, oferă dezvoltatorilor, studenților și creatorilor cea mai accesibilă platformă

### Aplicații
Jetson Orin Nano excelează la rularea modelelor moderne de AI generativă, inclusiv transformatoare pentru viziune, modele lingvistice mari și modele de limbaj-viziune. Este concepută special pentru cazuri de utilizare GenAI, iar acum poți rula mai multe LLM-uri pe un dispozitiv de buzunar. Printre utilizările populare se numără robotica bazată pe AI, dronele inteligente, camerele inteligente și dispozitivele edge autonome.

**Află mai multe**: [Supercomputerul Jetson Orin Nano de la NVIDIA: următorul mare pas în EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI în aplicații mobile cu .NET MAUI și ONNX Runtime GenAI

Această soluție demonstrează cum se integrează AI generativă și modelele lingvistice mari (LLM-uri) în aplicații mobile multiplatformă folosind .NET MAUI (Interfață de utilizator pentru aplicații multiplatformă) și ONNX Runtime GenAI. Această abordare le permite dezvoltatorilor .NET să creeze aplicații mobile sofisticate bazate pe AI, care rulează nativ pe dispozitive Android și iOS.

### Caracteristici cheie
- Construită pe cadrul .NET MAUI, oferind o singură bază de cod pentru aplicații Android și iOS
- Integrarea ONNX Runtime GenAI permite rularea modelelor de AI generativă direct pe dispozitive mobile
- Acceptă diverși acceleratori hardware adaptați dispozitivelor mobile, inclusiv CPU, GPU și procesoare mobile specializate pentru AI
- Optimizări specifice platformei, precum CoreML pentru iOS și NNAPI pentru Android, prin intermediul ONNX Runtime
- Implementează întregul ciclu de AI generativă, inclusiv preprocesarea și postprocesarea, inferența, procesarea logits, căutarea și eșantionarea, precum și gestionarea memoriei cache KV

### Avantaje pentru dezvoltare
Abordarea .NET MAUI le permite dezvoltatorilor să valorifice competențele existente în C# și .NET în timp ce creează aplicații AI multiplatformă. Cadrul ONNX Runtime GenAI acceptă mai multe arhitecturi de modele, inclusiv Llama, Mistral, Phi, Gemma și multe altele. Nucleele ARM64 optimizate accelerează înmulțirea matricilor cuantizate INT4, asigurând performanțe eficiente pe hardware mobil și păstrând, totodată, experiența familiară de dezvoltare .NET.

### Cazuri de utilizare
Această soluție este ideală pentru dezvoltatorii care doresc să creeze aplicații mobile bazate pe AI cu ajutorul tehnologiilor .NET, inclusiv chatboturi inteligente, aplicații de recunoaștere a imaginilor, instrumente de traducere și sisteme de recomandare personalizate, care rulează integral pe dispozitiv pentru un plus de confidențialitate și funcționare offline.

**Află mai multe**: [Exemplu .NET MAUI cu ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI în Azure cu motorul pentru modele lingvistice mici

Soluția EdgeAI bazată pe Azure de la Microsoft se concentrează pe implementarea eficientă a modelelor lingvistice mici (SLM-uri) în medii hibride cloud-edge. Această abordare reduce distanța dintre serviciile AI la scară cloud și cerințele implementării edge.

### Avantajele arhitecturii
- Integrare fără probleme cu serviciile Azure AI
- Rulați SLM-uri/LLM-uri și modele multimodale pe dispozitiv și în cloud cu ONNX Runtime
- Optimizată pentru implementări la scară enterprise
- Asistență pentru actualizarea și gestionarea continuă a modelelor

### Cazuri de utilizare
Implementarea Azure EdgeAI excelează în scenarii care necesită implementarea AI la nivel enterprise, cu capabilități de gestionare în cloud. Printre acestea se numără procesarea inteligentă a documentelor, analiza în timp real și fluxurile de lucru AI hibride care folosesc atât resurse de calcul cloud, cât și edge.

**Află mai multe**: [Motorul Azure EdgeAI SLM](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI cu Windows ML](./windowdeveloper.md)

Windows ML este un runtime de ultimă generație de la Microsoft, optimizat pentru inferența performantă a modelelor direct pe dispozitiv și simplificarea implementării, fiind totodată fundamentul Windows AI Foundry. Această platformă le permite dezvoltatorilor să creeze aplicații Windows bazate pe AI, care valorifică întregul potențial al hardware-ului PC-urilor.

### Capabilitățile platformei
- Funcționează pe toate PC-urile cu Windows 11 care rulează versiunea 24H2 (build 26100) sau o versiune ulterioară
- Funcționează pe toate echipamentele PC x64 și ARM64, inclusiv pe PC-uri fără NPU sau GPU
- Le permite dezvoltatorilor să folosească propriile modele și să le implementeze eficient în întregul ecosistem al partenerilor producători de cipuri, inclusiv AMD, Intel, NVIDIA și Qualcomm, acoperind CPU, GPU și NPU
- Datorită API-urilor de infrastructură, dezvoltatorii nu mai trebuie să creeze mai multe versiuni ale aplicației pentru a o adapta diferitelor tipuri de cipuri

### Avantaje pentru dezvoltatori
Windows ML abstractizează hardware-ul și furnizorii de execuție, astfel încât să te poți concentra pe scrierea codului. În plus, Windows ML se actualizează automat pentru a accepta cele mai recente NPU-uri, GPU-uri și CPU-uri, pe măsură ce sunt lansate. Platforma oferă un cadru unificat pentru dezvoltarea AI în diversul ecosistem hardware Windows.

**Află mai multe**: 
- [Prezentare generală Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Ghid de dezvoltare EdgeAI pentru Windows](./windowdeveloper.md) - Ghid cuprinzător pentru dezvoltarea Windows Edge AI

## [5. EdgeAI cu aplicații Foundry Local](./foundrylocal.md)

Foundry Local le permite dezvoltatorilor Windows și Mac să creeze aplicații de generare augmentată prin regăsire (RAG) folosind resurse locale în .NET și combinând modelele lingvistice locale cu capabilități de căutare semantică. Această abordare oferă soluții AI axate pe confidențialitate, care funcționează integral pe infrastructura locală.

### Arhitectura tehnică
- Combină modelul lingvistic Phi, încorporările locale și Semantic Kernel pentru a crea un scenariu RAG
- Folosește încorporările ca vectori (tablouri) de valori în virgulă mobilă care reprezintă conținutul și semnificația sa semantică
- Semantic Kernel acționează ca orchestrator principal, integrând Phi și Smart Components pentru a crea un flux RAG unitar
- Asistență pentru baze de date vectoriale locale, inclusiv SQLite și Qdrant

### Avantajele implementării
RAG, sau generarea augmentată prin regăsire, este doar un mod sofisticat de a spune „caută niște informații și adaugă-le în prompt”. Această implementare locală asigură confidențialitatea datelor și oferă răspunsuri inteligente, fundamentate pe baze de cunoștințe personalizate. Abordarea este deosebit de valoroasă în scenariile enterprise care necesită suveranitatea datelor și capacitatea de a funcționa offline.

**Află mai multe**: 
- [Foundry Local](./foundrylocal.md)
- [Exemple RAG pentru Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Foundry Local pentru Windows

Microsoft Foundry Local oferă un server REST compatibil cu OpenAI, bazat pe ONNX Runtime, pentru rularea locală a modelelor în Windows. Mai jos găsești un rezumat rapid și verificat; consultă documentația oficială pentru detalii complete.

- Începe aici: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arhitectură: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referință CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Ghidul complet pentru Windows din acest depozit: [foundrylocal.md](./foundrylocal.md)

Instalare sau actualizare în Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Explorează categoriile CLI:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Rulează un model și descoperă endpoint-ul dinamic:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Pentru exemplul Windows Foundry Local v2.5.0, `qwen3-0.6b` este aliasul CLI. Disponibilitatea modelelor și variantelor poate depinde de dispozitivul țintă; consultă [ghidul Foundry Local](./foundrylocal.md) pentru detalii despre catalog.

Verificare REST rapidă pentru listarea modelelor (înlocuiește PORT cu valoarea din status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Sfaturi:
- Integrarea SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Folosește propriul model (compilează): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Resurse pentru dezvoltarea Windows EdgeAI

Pentru dezvoltatorii care vizează în mod special platforma Windows, am creat un ghid cuprinzător care prezintă întregul ecosistem Windows EdgeAI. Această resursă oferă informații detaliate despre Windows AI Foundry, inclusiv API-uri, instrumente și bune practici pentru dezvoltarea EdgeAI în Windows.

### Platforma Windows AI Foundry
Platforma Windows AI Foundry oferă o suită completă de instrumente și API-uri, concepute special pentru dezvoltarea Edge AI pe dispozitive Windows. Aceasta include asistență specializată pentru hardware accelerat de NPU, integrare cu Windows ML și tehnici de optimizare specifice platformei.

**Ghid cuprinzător**: [Ghid de dezvoltare EdgeAI pentru Windows](./windowdeveloper.md)

Acest ghid prezintă:
- Prezentare generală a platformei Windows AI Foundry și a componentelor sale
- API-ul Phi Silica pentru inferență eficientă pe hardware NPU
- API-uri de viziune computerizată pentru procesarea imaginilor și OCR
- Integrarea și optimizarea runtime-ului Windows ML
- CLI-ul Foundry Local pentru dezvoltare și testare locală
- Strategii de optimizare hardware pentru dispozitive Windows
- Exemple practice de implementare și bune practici

### [AI Toolkit pentru dezvoltarea Edge AI](./aitoolkit.md)
Pentru dezvoltatorii care folosesc Visual Studio Code, extensia AI Toolkit oferă un mediu complet de dezvoltare, conceput special pentru crearea, testarea și implementarea aplicațiilor Edge AI. Acest set de instrumente simplifică întregul flux de lucru pentru dezvoltarea Edge AI în VS Code.

**Ghid de dezvoltare**: [AI Toolkit pentru dezvoltarea Edge AI](./aitoolkit.md)

Ghidul AI Toolkit prezintă:
- Descoperirea și selectarea modelelor pentru implementarea edge
- Fluxuri de lucru pentru testarea și optimizarea locală
- Integrarea ONNX și Ollama pentru modele edge
- Tehnici de conversie și cuantizare a modelelor
- Dezvoltarea agenților pentru scenarii edge
- Evaluarea și monitorizarea performanței
- Pregătirea implementării și bune practici

## Concluzie

Aceste cinci implementări EdgeAI demonstrează maturitatea și diversitatea soluțiilor Edge AI disponibile în prezent. De la dispozitive edge cu accelerare hardware, precum Jetson Orin Nano, până la cadre software precum ONNX Runtime GenAI și Windows ML, dezvoltatorii au la dispoziție opțiuni fără precedent pentru implementarea aplicațiilor inteligente la marginea rețelei. 

Firul comun al tuturor acestor platforme este democratizarea capabilităților AI, făcând învățarea automată sofisticată accesibilă dezvoltatorilor cu diferite niveluri de experiență și pentru diverse cazuri de utilizare. Fie că dezvoltă aplicații mobile, software pentru desktop sau sisteme încorporate, aceste soluții EdgeAI oferă fundația pentru următoarea generație de aplicații inteligente, care funcționează eficient și în mod privat la marginea rețelei.

Fiecare platformă oferă avantaje unice: Jetson Orin Nano pentru calcul edge accelerat hardware, ONNX Runtime GenAI pentru dezvoltare mobilă multiplatformă, Azure EdgeAI pentru integrarea enterprise cloud-edge, Windows ML pentru aplicații native Windows și Foundry Local pentru implementări RAG axate pe confidențialitate. Împreună, acestea formează un ecosistem complet pentru dezvoltarea EdgeAI.

[Următorul: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->