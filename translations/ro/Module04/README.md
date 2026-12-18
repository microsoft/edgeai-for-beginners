# Capitolul 04: Conversia formatelor și cuantizarea modelelor – Prezentarea capitolului

Apariția EdgeAI a făcut din conversia formatelor modelelor și cuantizare tehnologii esențiale pentru implementarea unor capabilități avansate de învățare automată pe dispozitive cu resurse limitate. Acest capitol cuprinzător oferă un ghid complet pentru înțelegerea, implementarea și optimizarea modelelor în scenarii de implementare la marginea rețelei.

## 📚 Structura capitolului și parcursul de învățare

Acest capitol este organizat în șapte secțiuni progresive, fiecare bazându-se pe cea anterioară pentru a oferi o înțelegere cuprinzătoare a optimizării modelelor pentru calculul la marginea rețelei:

---

## [Secțiunea 1: Bazele conversiei formatelor și cuantizării modelelor](./01.Introduce.md)

### 🎯 Prezentare generală
Această secțiune fundamentală stabilește cadrul teoretic pentru optimizarea modelelor în mediile de calcul la marginea rețelei, prezentând nivelurile de precizie pentru cuantizare, de la 1 bit la 8 biți, și principalele strategii de conversie a formatelor.

**Subiecte principale:**
- Cadrul de clasificare a preciziei (precizie ultra-redusă, redusă și medie)
- Avantajele formatelor GGUF și ONNX și cazurile lor de utilizare
- Beneficiile cuantizării pentru eficiența operațională și flexibilitatea implementării
- Teste comparative de performanță și comparații ale amprentei de memorie

**Obiective de învățare:**
- Înțelegerea limitelor și clasificărilor cuantizării
- Identificarea tehnicilor adecvate de conversie a formatelor
- Învățarea strategiilor avansate de optimizare pentru implementarea la marginea rețelei

---

## [Secțiunea 2: Ghid de implementare Llama.cpp](./02.Llamacpp.md)

### 🎯 Prezentare generală
Un tutorial cuprinzător pentru implementarea Llama.cpp, un cadru C++ puternic care permite inferența eficientă a modelelor lingvistice mari, cu configurare minimă pentru diverse configurații hardware.

**Subiecte principale:**
- Instalarea pe platformele Windows, macOS și Linux
- Conversia în formatul GGUF și diverse niveluri de cuantizare (Q2_K până la Q8_0)
- Accelerare hardware cu CUDA, Metal, OpenCL și Vulkan
- Integrarea cu Python și strategii de implementare în producție

**Obiective de învățare:**
- Stăpânirea instalării multiplatformă și a compilării din codul sursă
- Implementarea tehnicilor de cuantizare și optimizare a modelelor
- Implementarea modelelor în modul server cu integrare REST API

---

## [Secțiunea 3: Suita de optimizare Microsoft Olive](./03.MicrosoftOlive.md)

### 🎯 Prezentare generală
Explorarea Microsoft Olive, un set de instrumente de optimizare a modelelor, conștient de hardware, cu peste 40 de componente de optimizare integrate, conceput pentru implementarea modelelor la nivel de întreprindere pe diverse platforme hardware.

**Subiecte principale:**
- Funcții de optimizare automată cu cuantizare dinamică și statică
- Inteligență conștientă de hardware pentru implementarea pe CPU, GPU și NPU
- Compatibilitate cu modele populare (Llama, Phi, Qwen, Gemma) gata de utilizare
- Integrare pentru întreprinderi cu Azure ML și fluxuri de lucru de producție

**Obiective de învățare:**
- Valorificarea optimizării automate pentru diverse arhitecturi de modele
- Implementarea strategiilor de implementare multiplatformă
- Crearea unor fluxuri de optimizare pregătite pentru întreprinderi

---

## [Secțiunea 4: Suita de optimizare OpenVINO Toolkit](./04.openvino.md)

### 🎯 Prezentare generală
Explorare cuprinzătoare a toolkitului OpenVINO de la Intel, o platformă cu sursă deschisă pentru implementarea de soluții AI performante în medii cloud, locale și edge, cu funcționalități avansate oferite de Neural Network Compression Framework (NNCF) capabilități.

**Subiecte principale:**
- Implementare multiplatformă cu accelerare hardware (CPU, GPU, VPU, acceleratoare AI)
- Neural Network Compression Framework (NNCF) pentru cuantizare și eliminarea parametrilor avansate
- OpenVINO GenAI pentru optimizarea și implementarea modelelor lingvistice mari
- Capabilități de server de modele la nivel de întreprindere și strategii de implementare scalabile

**Obiective de învățare:**
- Stăpânirea fluxurilor de conversie și optimizare a modelelor OpenVINO
- Implementarea tehnicilor avansate de cuantizare cu NNCF
- Implementarea modelelor optimizate pe diverse platforme hardware cu Model Server

---

## [Secțiunea 5: Explorare aprofundată a cadrului Apple MLX](./05.AppleMLX.md)

### 🎯 Prezentare generală
Prezentare cuprinzătoare a Apple MLX, un cadru revoluționar conceput special pentru învățarea automată eficientă pe Apple Silicon, cu accent pe capabilitățile modelelor lingvistice mari și implementarea locală.

**Subiecte principale:**
- Avantajele arhitecturii de memorie unificată și Metal Performance Shaders
- Compatibilitate cu modelele LLaMA, Mistral, Phi-3, Qwen și Code Llama
- Ajustare fină LoRA pentru personalizarea eficientă a modelelor
- Integrare cu Hugging Face și suport pentru cuantizare (pe 4 și 8 biți)

**Obiective de învățare:**
- Stăpânirea optimizării pentru Apple Silicon în vederea implementării LLM-urilor
- Implementarea tehnicilor de ajustare fină și personalizare a modelelor
- Crearea de aplicații AI pentru întreprinderi cu funcții îmbunătățite de protecție a confidențialității

---

## [Secțiunea 6: Sinteza fluxului de lucru pentru dezvoltarea Edge AI](./06.workflow-synthesis.md)

### 🎯 Prezentare generală
Sinteză cuprinzătoare a tuturor cadrelor de optimizare în fluxuri de lucru unificate, matrici decizionale și bune practici pentru implementarea Edge AI pregătită pentru producție, pe diverse platforme și în diverse cazuri de utilizare, inclusiv în medii mobile, desktop și cloud.

**Subiecte principale:**
- Arhitectură unificată a fluxului de lucru, care integrează mai multe cadre de optimizare
- Arbori decizionali pentru alegerea cadrului și analiza compromisurilor de performanță
- Validarea pregătirii pentru producție și strategii cuprinzătoare de implementare
- Strategii de adaptare la viitor pentru hardware și arhitecturi de modele emergente

**Obiective de învățare:**
- Stăpânirea alegerii sistematice a cadrului în funcție de cerințe și constrângeri
- Implementarea fluxurilor Edge AI de nivel producție, cu monitorizare cuprinzătoare
- Proiectarea unor fluxuri de lucru adaptabile, care evoluează odată cu tehnologiile și cerințele emergente

---

## [Secțiunea 7: Suita de optimizare Qualcomm QNN](./07.QualcommQNN.md)

### 🎯 Prezentare generală
Explorare cuprinzătoare a Qualcomm QNN (Qualcomm Neural Network), un cadru unificat de inferență AI, conceput pentru a valorifica arhitectura de calcul eterogenă Qualcomm, inclusiv NPU-ul Hexagon, GPU-ul Adreno și CPU-ul Kryo, pentru performanță maximă și eficiență energetică pe dispozitive mobile și edge.

**Subiecte principale:**
- Calcul eterogen, cu acces unificat la NPU, GPU și CPU
- Optimizare conștientă de hardware pentru platformele Snapdragon, cu distribuire inteligentă a sarcinilor de lucru
- Tehnici avansate de cuantizare (INT8, INT16, precizie mixtă) pentru implementarea pe dispozitive mobile
- Inferență eficientă energetic, optimizată pentru dispozitive alimentate cu baterii și aplicații în timp real

**Obiective de învățare:**
- Stăpânirea accelerării hardware Qualcomm pentru implementarea AI pe dispozitive mobile
- Implementarea strategiilor de optimizare eficiente energetic pentru calculul la marginea rețelei
- Implementarea modelelor pregătite pentru producție în întregul ecosistem Qualcomm, cu performanță optimă

---

## 🎯 Obiectivele de învățare ale capitolului

După parcurgerea acestui capitol cuprinzător, cititorii vor dobândi:

### **Competențe tehnice**
- Înțelegere aprofundată a limitelor cuantizării și a aplicațiilor practice
- Experiență practică cu mai multe cadre de optimizare
- Competențe de implementare în producție pentru mediile de calcul la marginea rețelei

### **Înțelegere strategică**
- Capacitatea de a selecta optimizări în funcție de hardware
- Luarea unor decizii informate privind compromisurile de performanță
- Strategii de implementare și monitorizare pregătite pentru întreprinderi

### **Teste comparative de performanță**

| Cadru | Cuantizare | Utilizarea memoriei | Creșterea vitezei | Caz de utilizare |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4 GB | 2–3x | Implementare multiplatformă |
| Olive | INT4 | reducere de 60–75% | 2–6x | Fluxuri de lucru pentru întreprinderi |
| OpenVINO | INT8/INT4 | reducere de 50–75% | 2–5x | Optimizare pentru hardware Intel |
| QNN | INT8/INT4 | reducere de 50–80% | 5–15x | Dispozitive mobile Qualcomm/edge |
| MLX | 4 biți | ~4 GB | 2–4x | Optimizare pentru Apple Silicon |

## 🚀 Pașii următori și aplicații avansate

- [Laborator opțional: Rulați modele lingvistice cuantizate pe NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Rulați un model GGUF cuantizat pe CPU-ul ARM64 cu llama.cpp și încercați un
  test comparativ ONNX separat, cu setările CPU și Neutron provider.

Acest capitol oferă o bază completă pentru:
- Dezvoltarea de modele personalizate pentru domenii specifice
- Cercetarea în domeniul optimizării Edge AI
- Dezvoltarea de aplicații AI comerciale
- Implementări Edge AI la scară largă pentru întreprinderi

Cunoștințele din aceste șapte secțiuni oferă un set cuprinzător de instrumente pentru a naviga peisajul în rapidă evoluție al optimizării și implementării modelelor Edge AI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->