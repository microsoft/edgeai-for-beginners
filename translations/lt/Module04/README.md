# 04 skyrius. Modelių formatų konvertavimas ir kvantavimas – skyriaus apžvalga

Atsiradus EdgeAI, modelių formatų konvertavimas ir kvantavimas tapo esminėmis technologijomis, leidžiančiomis diegti pažangias mašininio mokymosi galimybes įrenginiuose, kurių ištekliai riboti. Šiame išsamiame skyriuje pateikiamas išsamus vadovas, kaip suprasti, įgyvendinti ir optimizuoti modelius, skirtus diegti kraštiniuose įrenginiuose.

## 📚 Skyriaus struktūra ir mokymosi kelias

Šį skyrių sudaro septynios nuoseklios dalys. Kiekviena jų remiasi ankstesne ir padeda visapusiškai suprasti, kaip optimizuoti modelius kraštiniam skaičiavimui:

---

## [1 dalis. Modelių formatų konvertavimo ir kvantavimo pagrindai](./01.Introduce.md)

### 🎯 Apžvalga
Šioje pagrindinėje dalyje pristatomas teorinis modelių optimizavimo kraštinio skaičiavimo aplinkose pagrindas: aptariamos kvantavimo ribos nuo 1 iki 8 bitų tikslumo ir pagrindinės formatų konvertavimo strategijos.

**Pagrindinės temos:**
- Tikslumo klasifikavimo sistema (itin mažas, mažas ir vidutinis tikslumas)
- GGUF ir ONNX formatų pranašumai ir panaudojimo atvejai
- Kvantavimo nauda veiklos efektyvumui ir diegimo lankstumui
- Našumo etaloniniai rezultatai ir atminties sąnaudų palyginimai

**Mokymosi rezultatai:**
- Suprasti kvantavimo ribas ir klasifikacijas
- Nustatyti tinkamus formatų konvertavimo metodus
- Išmokti pažangių optimizavimo strategijų, skirtų diegti kraštiniuose įrenginiuose

---

## [2 dalis. Llama.cpp įgyvendinimo vadovas](./02.Llamacpp.md)

### 🎯 Apžvalga
Išsami pamoka, kaip įgyvendinti Llama.cpp – galingą C++ karkasą, leidžiantį efektyviai atlikti didelių kalbos modelių išvadas įvairiose aparatinės įrangos konfigūracijose ir reikalaujantį minimalaus parengimo.

**Pagrindinės temos:**
- Diegimas Windows, macOS ir Linux platformose
- GGUF formato konvertavimas ir įvairūs kvantavimo lygiai (Q2_K iki Q8_0)
- Aparatinės įrangos spartinimas naudojant CUDA, Metal, OpenCL ir Vulkan
- Integravimas su Python ir strategijos, kaip paruošti naudoti gamybinėje aplinkoje

**Mokymosi rezultatai:**
- Įvaldyti diegimą įvairiose platformose ir kompiliavimą iš pradinio kodo
- Įgyvendinti modelių kvantavimo ir optimizavimo metodus
- Diegti modelius serverio režimu ir integruoti REST API

---

## [3 dalis. Microsoft Olive optimizavimo įrankių rinkinys](./03.MicrosoftOlive.md)

### 🎯 Apžvalga
Pristatomas Microsoft Olive – į aparatinę įrangą orientuotas modelių optimizavimo įrankių rinkinys su daugiau nei 40 integruotų optimizavimo komponentų, skirtas įmonės lygio modeliams diegti įvairiose aparatinės įrangos platformose.

**Pagrindinės temos:**
- Automatinio optimizavimo funkcijos, taikant dinaminį ir statinį kvantavimą
- Aparatinę įrangą atsižvelgianti CPU, GPU ir NPU diegimo optimizacija
- Populiarių modelių palaikymas (Llama, Phi, Qwen, Gemma) iš karto
- Integravimas įmonės aplinkoje su Azure ML ir gamybiniais procesais

**Mokymosi rezultatai:**
- Pritaikyti automatinį įvairių modelių architektūrų optimizavimą
- Įgyvendinti įvairioms platformoms skirtas diegimo strategijas
- Sukurti įmonės poreikiams paruoštus optimizavimo procesus

---

## [4 dalis. OpenVINO įrankių rinkinio optimizavimo galimybės](./04.openvino.md)

### 🎯 Apžvalga
Išsamiai nagrinėjamas Intel OpenVINO įrankių rinkinys – atvirojo kodo platforma, skirta našiems DI sprendimams diegti debesijos, vietinėse ir kraštinio skaičiavimo aplinkose, turinti pažangią neuroninių tinklų glaudinimo sistemą (NNCF) galimybes.

**Pagrindinės temos:**
- Diegimas įvairiose platformose, naudojant aparatinės įrangos spartinimą (CPU, GPU, VPU, DI spartintuvai)
- Neuroninių tinklų glaudinimo sistema (NNCF) pažangiam kvantavimui ir retinimui
- OpenVINO GenAI, skirtas didelių kalbos modelių optimizavimui ir diegimui
- Įmonės lygio modelių serverio galimybės ir keičiamo mastelio diegimo strategijos

**Mokymosi rezultatai:**
- Įvaldyti OpenVINO modelių konvertavimo ir optimizavimo procesus
- Įgyvendinti pažangius kvantavimo metodus naudojant NNCF
- Diegti optimizuotus modelius įvairiose aparatinės įrangos platformose naudojant Model Server

---

## [5 dalis. Išsami Apple MLX karkaso apžvalga](./05.AppleMLX.md)

### 🎯 Apžvalga
Išsamiai aptariamas Apple MLX – novatoriškas karkasas, specialiai sukurtas efektyviam mašininiam mokymuisi Apple Silicon įrenginiuose, daugiausia dėmesio skiriant didelių kalbos modelių galimybėms ir vietiniam diegimui.

**Pagrindinės temos:**
- Bendros atminties architektūros pranašumai ir Metal Performance Shaders
- LLaMA, Mistral, Phi-3, Qwen ir Code Llama modelių palaikymas
- LoRA koregavimas, skirtas efektyviai pritaikyti modelius
- Integravimas su Hugging Face ir kvantavimo palaikymas (4 ir 8 bitų)

**Mokymosi rezultatai:**
- Įvaldyti Apple Silicon optimizavimą, skirtą dideliems kalbos modeliams diegti
- Įgyvendinti koregavimo ir modelių pritaikymo metodus
- Kurti įmonėms skirtas DI programas su sustiprintomis privatumo funkcijomis

---

## [6 dalis. Kraštinio DI kūrimo darbo eigos sintezė](./06.workflow-synthesis.md)

### 🎯 Apžvalga
Išsami visų optimizavimo karkasų sintezė, apimanti bendras darbo eigas, sprendimų matricas ir geriausią praktiką, skirtą paruošti kraštinio DI sprendimus naudoti gamybinėje aplinkoje įvairiose platformose ir panaudojimo atvejais, įskaitant mobiliuosius, stalinius ir debesijos sprendimus.

**Pagrindinės temos:**
- Bendros darbo eigos architektūra, integruojanti kelis optimizavimo karkasus
- Karkaso pasirinkimo sprendimų medžiai ir našumo kompromisų analizė
- Parengties gamybinei aplinkai patvirtinimas ir išsamios diegimo strategijos
- Ateičiai pritaikytos strategijos, skirtos naujai aparatinės įrangos ir modelių architektūroms

**Mokymosi rezultatai:**
- Įvaldyti sistemingą karkasų pasirinkimą pagal reikalavimus ir apribojimus
- Įgyvendinti gamybinio lygio kraštinio DI procesus su visapuse stebėsena
- Kurti pritaikomas darbo eigas, kurios kinta atsirandant naujoms technologijoms ir reikalavimams

---

## [7 dalis. Qualcomm QNN optimizavimo įrankių rinkinys](./07.QualcommQNN.md)

### 🎯 Apžvalga
Išsamiai nagrinėjamas Qualcomm QNN (Qualcomm neuroninių tinklų)– bendra DI išvadų vykdymo sistema, sukurta išnaudoti heterogeninę Qualcomm skaičiavimo architektūrą, įskaitant Hexagon NPU, Adreno GPU ir Kryo CPU, kad mobilieji ir kraštiniai įrenginiai veiktų kuo našiau ir efektyviau vartotų energiją.

**Pagrindinės temos:**
- Heterogeninis skaičiavimas su bendra prieiga prie NPU, GPU ir CPU
- Snapdragon platformoms pritaikytas aparatinės įrangos optimizavimas ir išmanus užduočių paskirstymas
- Pažangūs kvantavimo metodai (INT8, INT16, mišrus tikslumas) diegimui mobiliuosiuose įrenginiuose
- Energiją taupantis išvadų vykdymas, optimizuotas baterijomis maitinamiems įrenginiams ir realiojo laiko programoms

**Mokymosi rezultatai:**
- Įvaldyti Qualcomm aparatinės įrangos spartinimą, skirtą DI diegti mobiliuosiuose įrenginiuose
- Įgyvendinti energiją taupančias kraštinio skaičiavimo optimizavimo strategijas
- Diegti gamybinei aplinkai paruoštus modelius visoje Qualcomm ekosistemoje ir užtikrinti optimalų našumą

---

## 🎯 Skyriaus mokymosi rezultatai

Baigę šį išsamų skyrių, skaitytojai gebės:

### **Techninė kompetencija**
- Puikiai suprasti kvantavimo ribas ir praktinį jų taikymą
- Praktiškai išbandyti kelis optimizavimo karkasus
- Įgyti įgūdžių, reikalingų diegti sprendimus kraštinio skaičiavimo aplinkose

### **Strateginis supratimas**
- Gebėti pasirinkti aparatinę įrangą atitinkantį optimizavimo metodą
- Priimti informacija pagrįstus sprendimus dėl našumo kompromisų
- Įgyvendinti įmonės poreikiams paruoštas diegimo ir stebėsenos strategijas

### **Našumo etaloniniai rezultatai**

| Karkasas | Kvantavimas | Atminties sąnaudos | Spartos pagerėjimas | Panaudojimo atvejis |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4 GB | 2–3 kartus | Diegimas įvairiose platformose |
| Olive | INT4 | sumažėjimas 60–75 % | 2–6 kartus | Įmonės darbo eigos |
| OpenVINO | INT8/INT4 | sumažėjimas 50–75 % | 2–5 kartus | Intel aparatinės įrangos optimizavimas |
| QNN | INT8/INT4 | sumažėjimas 50–80 % | 5–15 kartų | Qualcomm mobilieji įrenginiai/kraštiniai įrenginiai |
| MLX | 4 bitų | ~4 GB | 2–4 kartus | Apple Silicon optimizavimas |

## 🚀 Tolesni žingsniai ir pažangios taikymo sritys

- [Pasirenkama praktinė užduotis: paleiskite kvantuotus kalbos modelius NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Paleiskite kvantuotą GGUF modelį ARM64 procesoriuje naudodami llama.cpp ir išbandykite
  atskirą ONNX etaloninį testą su CPU ir Neutron teikėjo nustatymais.

Šiame skyriuje pateikiami išsamūs pagrindai, reikalingi:
- Kurti konkrečioms sritims pritaikytus modelius
- Tyrinėti kraštinio DI optimizavimą
- Kurti komercines DI programas
- Diegti kraštinį DI įmonėse dideliu mastu

Šių septynių dalių žinios suteikia išsamų įrankių rinkinį, padedantį orientuotis sparčiai kintančioje kraštinio DI modelių optimizavimo ir diegimo srityje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->