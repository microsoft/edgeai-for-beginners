# Kapittel 04: Konvertering av modellformater og kvantisering – kapitteloversikt

Fremveksten av EdgeAI har gjort konvertering av modellformater og kvantisering til viktige teknologier for å distribuere avanserte maskinlæringsfunksjoner på enheter med begrensede ressurser. Dette omfattende kapittelet gir en komplett veiledning i hvordan modeller forstås, implementeres og optimaliseres for distribusjon i randmiljøer.

## 📚 Kapittelstruktur og læringsløp

Kapittelet er organisert i sju trinnvise deler. Hver del bygger på den forrige og gir en helhetlig forståelse av modelloptimalisering for randprosessering:

---

## [Del 1: Grunnleggende om konvertering av modellformater og kvantisering](./01.Introduce.md)

### 🎯 Oversikt
Denne grunnleggende delen etablerer det teoretiske rammeverket for modelloptimalisering i randmiljøer. Den dekker kvantiseringsnivåer fra 1-bits til 8-bits presisjon og sentrale strategier for formatkonvertering.

**Hovedtemaer:**
- Rammeverk for klassifisering av presisjon (ekstremt lav, lav og middels presisjon)
- Fordeler og bruksområder for GGUF- og ONNX-formatene
- Fordeler med kvantisering for driftseffektivitet og fleksibilitet ved distribusjon
- Ytelsessammenligninger og sammenligninger av minnebruk

**Læringsutbytte:**
- Forstå kvantiseringsnivåer og klassifiseringer
- Identifisere egnede teknikker for formatkonvertering
- Lære avanserte optimaliseringsstrategier for distribusjon i randmiljøer

---

## [Del 2: Veiledning i implementering av Llama.cpp](./02.Llamacpp.md)

### 🎯 Oversikt
En omfattende veiledning i implementering av Llama.cpp, et kraftig C++-rammeverk som muliggjør effektiv inferens med store språkmodeller, med minimalt oppsett på tvers av ulike maskinvarekonfigurasjoner.

**Hovedtemaer:**
- Installasjon på Windows-, macOS- og Linux-plattformer
- Konvertering til GGUF-format og ulike kvantiseringsnivåer (Q2_K til Q8_0)
- Maskinvareakselerasjon med CUDA, Metal, OpenCL og Vulkan
- Python-integrasjon og strategier for produksjonsdistribusjon

**Læringsutbytte:**
- Beherske installasjon på tvers av plattformer og bygging fra kildekode
- Implementere teknikker for modellkvantisering og -optimalisering
- Distribuere modeller i servermodus med REST API-integrasjon

---

## [Del 3: Microsoft Olive-optimaliseringspakken](./03.MicrosoftOlive.md)

### 🎯 Oversikt
Utforskning av Microsoft Olive, et maskinvarebevisst verktøysett for modelloptimalisering med over 40 innebygde optimaliseringskomponenter, utviklet for distribusjon av modeller i bedriftsklassen på ulike maskinvareplattformer.

**Hovedtemaer:**
- Funksjoner for automatisk optimalisering med dynamisk og statisk kvantisering
- Maskinvarebevisst intelligens for distribusjon på CPU, GPU og NPU
- Støtte for populære modeller (Llama, Phi, Qwen, Gemma) ferdig konfigurert
- Bedriftsintegrasjon med Azure ML og produksjonsarbeidsflyter

**Læringsutbytte:**
- Utnytte automatisert optimalisering for ulike modellarkitekturer
- Implementere strategier for distribusjon på tvers av plattformer
- Etablere optimaliseringspipelines klare for bedriftsbruk

---

## [Del 4: Optimaliseringspakken OpenVINO Toolkit](./04.openvino.md)

### 🎯 Oversikt
Omfattende utforskning av Intels OpenVINO-verktøysett, en åpen kildekode-plattform for distribusjon av AI-løsninger med høy ytelse i skyen, lokalt og i randmiljøer, med avansert komprimering av nevrale nettverk (NNCF) funksjoner.

**Hovedtemaer:**
- Distribusjon på tvers av plattformer med maskinvareakselerasjon (CPU, GPU, VPU, AI-akseleratorer)
- Rammeverk for komprimering av nevrale nettverk (NNCF) for avansert kvantisering og beskjæring
- OpenVINO GenAI for optimalisering og distribusjon av store språkmodeller
- Modellserverfunksjoner i bedriftsklassen og skalerbare distribusjonsstrategier

**Læringsutbytte:**
- Beherske arbeidsflyter for konvertering og optimalisering av OpenVINO-modeller
- Implementere avanserte kvantiseringsteknikker med NNCF
- Distribuere optimaliserte modeller på ulike maskinvareplattformer med Model Server

---

## [Del 5: Fordypning i Apple MLX-rammeverket](./05.AppleMLX.md)

### 🎯 Oversikt
Omfattende gjennomgang av Apple MLX, et banebrytende rammeverk utviklet spesielt for effektiv maskinlæring på Apple Silicon, med vekt på funksjoner for store språkmodeller og lokal distribusjon.

**Hovedtemaer:**
- Fordeler med enhetlig minnearkitektur og Metal Performance Shaders
- Støtte for modellene LLaMA, Mistral, Phi-3, Qwen og Code Llama
- LoRA-finjustering for effektiv tilpasning av modeller
- Hugging Face-integrasjon og støtte for kvantisering (4-biters og 8-biters)

**Læringsutbytte:**
- Beherske optimalisering for Apple Silicon ved distribusjon av LLM-er
- Implementere teknikker for finjustering og tilpasning av modeller
- Bygge AI-applikasjoner for bedrifter med forbedrede personvernfunksjoner

---

## [Del 6: Sammenstilling av arbeidsflyter for utvikling av Edge AI](./06.workflow-synthesis.md)

### 🎯 Oversikt
En omfattende sammenstilling av alle optimaliseringsrammeverk til enhetlige arbeidsflyter, beslutningsmatriser og beste praksis for produksjonsklar distribusjon av Edge AI på ulike plattformer og for forskjellige bruksområder, inkludert mobil, datamaskin og sky.

**Hovedtemaer:**
- Enhetlig arbeidsflytarkitektur som integrerer flere optimaliseringsrammeverk
- Beslutningstrær for valg av rammeverk og analyse av ytelsesavveininger
- Validering av produksjonsberedskap og omfattende distribusjonsstrategier
- Strategier for fremtidssikring for ny maskinvare og nye modellarkitekturer

**Læringsutbytte:**
- Beherske systematisk valg av rammeverk basert på krav og begrensninger
- Implementere Edge AI-pipelines i produksjonsklassen med omfattende overvåking
- Utforme tilpasningsdyktige arbeidsflyter som utvikler seg i takt med ny teknologi og nye krav

---

## [Del 7: Qualcomm QNN-optimaliseringspakken](./07.QualcommQNN.md)

### 🎯 Oversikt
Omfattende utforskning av Qualcomm QNN (Qualcomm Neural Network), et enhetlig rammeverk for AI-inferens utviklet for å utnytte Qualcomms heterogene dataarkitektur, inkludert Hexagon NPU, Adreno GPU og Kryo CPU, for maksimal ytelse og energieffektivitet på mobile enheter og rand-enheter.

**Hovedtemaer:**
- Heterogen databehandling med enhetlig tilgang til NPU, GPU og CPU
- Maskinvarebevisst optimalisering for Snapdragon-plattformer med intelligent arbeidsfordeling
- Avanserte kvantiseringsteknikker (INT8, INT16, blandet presisjon) for mobil distribusjon
- Strømeffektiv inferens optimalisert for batteridrevne enheter og sanntidsapplikasjoner

**Læringsutbytte:**
- Beherske maskinvareakselerasjon fra Qualcomm for distribusjon av AI på mobile enheter
- Implementere strategier for strømeffektiv optimalisering innen randprosessering
- Distribuere produksjonsklare modeller på tvers av Qualcomms økosystem med optimal ytelse

---

## 🎯 Læringsutbytte for kapittelet

Når leserne har fullført dette omfattende kapittelet, vil de oppnå følgende:

### **Teknisk kompetanse**
- Dyp forståelse av kvantiseringsnivåer og praktiske bruksområder
- Praktisk erfaring med flere optimaliseringsrammeverk
- Ferdigheter i produksjonsdistribusjon for randmiljøer

### **Strategisk forståelse**
- Evne til å velge maskinvarebevisst optimalisering
- Velbegrunnede beslutninger om ytelsesavveininger
- Strategier for distribusjon og overvåking tilpasset bedriftsbruk

### **Ytelsesmålinger**

| Rammeverk | Kvantisering | Minnebruk | Ytelsesforbedring | Bruksområde |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4 GB | 2–3x | Distribusjon på tvers av plattformer |
| Olive | INT4 | 60–75 % reduksjon | 2–6x | Arbeidsflyter for bedrifter |
| OpenVINO | INT8/INT4 | 50–75 % reduksjon | 2–5x | Optimalisering for Intel-maskinvare |
| QNN | INT8/INT4 | 50–80 % reduksjon | 5–15x | Qualcomm-mobil/rand |
| MLX | 4-bits | ~4 GB | 2–4x | Optimalisering for Apple Silicon |

## 🚀 Neste steg og avanserte bruksområder

- [Valgfri lab: Kjør kvantiserte språkmodeller på NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Kjør en kvantisert GGUF-modell på ARM64-CPU-en med llama.cpp, og prøv en
  separat ONNX-benchmark med innstillingene for CPU og Neutron-leverandøren.

Dette kapittelet gir et solid grunnlag for:
- Utvikling av tilpassede modeller for bestemte fagområder
- Forskning på optimalisering av kant-AI
- Utvikling av kommersielle AI-applikasjoner
- Storskala distribusjon av kant-AI i bedrifter

Kunnskapen fra disse sju delene gir et omfattende verktøysett for å navigere i det raskt skiftende landskapet for optimalisering og distribusjon av kant-AI-modeller.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->