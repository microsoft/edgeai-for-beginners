# Sura ya 04: Ubadilishaji wa Umbizo la Modeli na Uquantishaji - Muhtasari wa Sura

Kuibuka kwa EdgeAI kumefanya ubadilishaji wa umbizo la modeli na uquantishaji kuwa teknolojia muhimu kwa ajili ya kusambaza uwezo wa hali ya juu wa ujifunzaji wa mashine kwenye vifaa vyenye rasilimali chache. Sura hii ya kina inatoa mwongozo kamili wa kuelewa, kutekeleza na kuboresha modeli kwa ajili ya usambazaji kwenye vifaa vya pembezoni.

## 📚 Muundo wa Sura na Mwelekeo wa Kujifunza

Sura hii imepangwa katika sehemu saba zinazoendelea hatua kwa hatua, kila moja ikijengwa juu ya iliyotangulia ili kuunda uelewa wa kina wa uboreshaji wa modeli kwa kompyuta za pembezoni:

---

## [Sehemu ya 1: Misingi ya Ubadilishaji wa Umbizo la Modeli na Uquantishaji](./01.Introduce.md)

### 🎯 Muhtasari
Sehemu hii ya msingi inaweka mfumo wa kinadharia wa uboreshaji wa modeli katika mazingira ya kompyuta za pembezoni, ikijumuisha viwango vya usahihi vya uquantishaji kuanzia biti 1 hadi biti 8 na mikakati muhimu ya ubadilishaji wa umbizo.

**Mada Muhimu:**
- Mfumo wa uainishaji wa usahihi (usahihi wa chini sana, wa chini na wa kati)
- Faida na matumizi ya umbizo la GGUF na ONNX
- Manufaa ya uquantishaji kwa ufanisi wa utendaji na unyumbufu wa usambazaji
- Vigezo vya utendaji na ulinganisho wa ukubwa wa matumizi ya kumbukumbu

**Matokeo ya Kujifunza:**
- Elewa viwango na uainishaji wa uquantishaji
- Tambua mbinu zinazofaa za ubadilishaji wa umbizo
- Jifunze mikakati ya hali ya juu ya uboreshaji kwa usambazaji kwenye vifaa vya pembezoni

---

## [Sehemu ya 2: Mwongozo wa Utekelezaji wa Llama.cpp](./02.Llamacpp.md)

### 🎯 Muhtasari
Mafunzo ya kina ya kutekeleza Llama.cpp, mfumo madhubuti wa C++ unaowezesha uendeshaji bora wa modeli kubwa za lugha kwa usanidi mdogo kwenye usanidi mbalimbali wa maunzi.

**Mada Muhimu:**
- Usakinishaji kwenye mifumo ya Windows, macOS na Linux
- Ubadilishaji wa umbizo la GGUF na viwango mbalimbali vya uquantishaji (Q2_K hadi Q8_0)
- Uongezaji kasi wa maunzi kwa kutumia CUDA, Metal, OpenCL na Vulkan
- Ujumuishaji wa Python na mikakati ya usambazaji katika mazingira ya uzalishaji

**Matokeo ya Kujifunza:**
- Bobea katika usakinishaji wa mifumo mbalimbali na ujenzi kutoka kwenye msimbo chanzo
- Tekeleza mbinu za uquantishaji na uboreshaji wa modeli
- Sambaza modeli katika hali ya seva kwa ujumuishaji wa REST API

---

## [Sehemu ya 3: Kifurushi cha Uboreshaji cha Microsoft Olive](./03.MicrosoftOlive.md)

### 🎯 Muhtasari
Uchunguzi wa Microsoft Olive, kifaa cha uboreshaji wa modeli kinachozingatia maunzi chenye vipengele zaidi ya 40 vya uboreshaji vilivyojengewa ndani, kilichoundwa kwa ajili ya usambazaji wa modeli za kiwango cha biashara kwenye majukwaa mbalimbali ya maunzi.

**Mada Muhimu:**
- Vipengele vya uboreshaji otomatiki vyenye uquantishaji unaobadilika na tuli
- Uwezo wa kuzingatia maunzi kwa usambazaji kwenye CPU, GPU na NPU
- Usaidizi wa modeli maarufu (Llama, Phi, Qwen, Gemma) tayari kutumika
- Ujumuishaji wa biashara na Azure ML pamoja na mtiririko wa kazi wa uzalishaji

**Matokeo ya Kujifunza:**
- Tumia uboreshaji otomatiki kwa usanifu mbalimbali wa modeli
- Tekeleza mikakati ya usambazaji kwenye majukwaa mbalimbali
- Weka misingi ya mifumo ya uboreshaji iliyo tayari kwa matumizi ya biashara

---

## [Sehemu ya 4: Kifurushi cha Uboreshaji cha OpenVINO](./04.openvino.md)

### 🎯 Muhtasari
Uchunguzi wa kina wa kifurushi cha OpenVINO cha Intel, jukwaa huria la kusambaza suluhisho za AI zenye utendaji wa juu katika mazingira ya wingu, ndani ya majengo na kwenye vifaa vya pembezoni, kikiwa na Neural Network Compression Framework ya hali ya juu (NNCF) uwezo.

**Mada Muhimu:**
- Usambazaji kwenye majukwaa mbalimbali kwa uongezaji kasi wa maunzi (CPU, GPU, VPU, vichapuzi vya AI)
- Neural Network Compression Framework (NNCF) kwa uquantishaji na upunguzaji wa viunganishi wa hali ya juu
- OpenVINO GenAI kwa uboreshaji na usambazaji wa modeli kubwa za lugha
- Uwezo wa seva ya modeli ya kiwango cha biashara na mikakati ya usambazaji inayoweza kupanuliwa

**Matokeo ya Kujifunza:**
- Bobea katika mtiririko wa kazi wa ubadilishaji na uboreshaji wa modeli za OpenVINO
- Tekeleza mbinu za hali ya juu za uquantishaji kwa kutumia NNCF
- Sambaza modeli zilizoboreshwa kwenye majukwaa mbalimbali ya maunzi kwa kutumia Model Server

---

## [Sehemu ya 5: Uchambuzi wa Kina wa Mfumo wa Apple MLX](./05.AppleMLX.md)

### 🎯 Muhtasari
Uchambuzi wa kina wa Apple MLX, mfumo bunifu ulioundwa mahususi kwa ajili ya ujifunzaji bora wa mashine kwenye Apple Silicon, ukisisitiza uwezo wa modeli kubwa za lugha na usambazaji wa ndani.

**Mada Muhimu:**
- Manufaa ya usanifu wa kumbukumbu iliyounganishwa na Metal Performance Shaders
- Usaidizi wa modeli za LLaMA, Mistral, Phi-3, Qwen na Code Llama
- Urekebishaji wa LoRA kwa ajili ya kubinafsisha modeli kwa ufanisi
- Ujumuishaji wa Hugging Face na usaidizi wa uquantishaji (biti 4 na biti 8)

**Matokeo ya Kujifunza:**
- Bobea katika uboreshaji wa Apple Silicon kwa usambazaji wa LLM
- Tekeleza mbinu za urekebishaji na ubinafsishaji wa modeli
- Jenga programu za AI za biashara zenye vipengele bora vya faragha

---

## [Sehemu ya 6: Muhtasari wa Mtiririko wa Kazi wa Uendelezaji wa Edge AI](./06.workflow-synthesis.md)

### 🎯 Muhtasari
Muhtasari wa kina unaounganisha mifumo yote ya uboreshaji katika mitiririko ya kazi iliyounganishwa, matriki za maamuzi na mbinu bora za usambazaji wa Edge AI zilizo tayari kwa uzalishaji kwenye majukwaa na matumizi mbalimbali, yakiwemo mazingira ya simu, kompyuta za mezani na wingu.

**Mada Muhimu:**
- Usanifu wa mtiririko wa kazi uliounganishwa unaojumuisha mifumo mbalimbali ya uboreshaji
- Miti ya maamuzi ya kuchagua mfumo na uchanganuzi wa mabadilishano ya utendaji
- Uthibitishaji wa utayari wa uzalishaji na mikakati ya kina ya usambazaji
- Mikakati ya kujiandaa kwa maunzi na usanifu wa modeli zinazoibuka

**Matokeo ya Kujifunza:**
- Bobea katika kuchagua mfumo kwa utaratibu kulingana na mahitaji na vikwazo
- Tekeleza mifumo ya Edge AI ya kiwango cha uzalishaji yenye ufuatiliaji wa kina
- Buni mitiririko ya kazi inayoweza kubadilika kadiri teknolojia na mahitaji mapya yanavyoibuka

---

## [Sehemu ya 7: Kifurushi cha Uboreshaji cha Qualcomm QNN](./07.QualcommQNN.md)

### 🎯 Muhtasari
Uchunguzi wa kina wa Qualcomm QNN (Qualcomm Neural Network), mfumo wa pamoja wa uendeshaji wa uelekezaji wa AI ulioundwa kutumia usanifu wa kompyuta mseto wa Qualcomm, ikijumuisha Hexagon NPU, Adreno GPU na Kryo CPU, ili kupata utendaji wa juu na ufanisi wa nishati kwenye vifaa vya simu na vya pembezoni.

**Mada Muhimu:**
- Kompyuta mseto yenye ufikiaji wa pamoja wa NPU, GPU na CPU
- Uboreshaji unaozingatia maunzi kwa majukwaa ya Snapdragon, wenye usambazaji mahiri wa mzigo wa kazi
- Mbinu za hali ya juu za uquantishaji (INT8, INT16, usahihi mseto) kwa usambazaji wa vifaa vya simu
- Uendeshaji wa uelekezaji unaotumia nishati kwa ufanisi, ulioboreshwa kwa vifaa vinavyotumia betri na programu za wakati halisi

**Matokeo ya Kujifunza:**
- Bobea katika uongezaji kasi wa maunzi ya Qualcomm kwa usambazaji wa AI kwenye vifaa vya simu
- Tekeleza mikakati ya uboreshaji inayotumia nishati kwa ufanisi katika kompyuta za pembezoni
- Sambaza modeli zilizo tayari kwa uzalishaji katika mfumo ikolojia wa Qualcomm kwa utendaji bora

---

## 🎯 Matokeo ya Kujifunza ya Sura

Baada ya kukamilisha sura hii ya kina, wasomaji watapata:

### **Umahiri wa Kiufundi**
- Uelewa wa kina wa viwango vya uquantishaji na matumizi yake kwa vitendo
- Uzoefu wa vitendo wa kutumia mifumo mbalimbali ya uboreshaji
- Ujuzi wa usambazaji katika mazingira ya uzalishaji wa kompyuta za pembezoni

### **Uelewa wa Kimkakati**
- Uwezo wa kuchagua uboreshaji unaozingatia maunzi
- Uwezo wa kufanya maamuzi yenye taarifa kuhusu mabadilishano ya utendaji
- Mikakati ya usambazaji na ufuatiliaji iliyo tayari kwa biashara

### **Vigezo vya Utendaji**

| Mfumo | Uquantishaji | Matumizi ya Kumbukumbu | Uboreshaji wa Kasi | Matumizi |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4GB | mara 2-3 | Usambazaji kwenye majukwaa mbalimbali |
| Olive | INT4 | upungufu wa 60-75% | mara 2-6 | Mitiririko ya kazi ya biashara |
| OpenVINO | INT8/INT4 | upungufu wa 50-75% | mara 2-5 | Uboreshaji wa maunzi ya Intel |
| QNN | INT8/INT4 | upungufu wa 50-80% | mara 5-15 | Vifaa vya simu vya Qualcomm/pembezoni |
| MLX | biti 4 | ~4GB | mara 2-4 | Uboreshaji wa Apple Silicon |

## 🚀 Hatua Zinazofuata na Matumizi ya Hali ya Juu

- [Zoezi la hiari: Endesha modeli za lugha zenye uquantishaji kwenye NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Endesha modeli ya GGUF yenye uquantishaji kwenye CPU ya ARM64 kwa kutumia llama.cpp, kisha ujaribu
  kigezo tofauti cha ONNX kwa mipangilio ya CPU na mtoa huduma wa Neutron.

Sura hii inatoa msingi kamili wa:
- Uendelezaji wa modeli maalum kwa nyanja mahususi
- Utafiti wa uboreshaji wa edge AI
- Uendelezaji wa programu za AI za kibiashara
- Usambazaji wa Edge AI wa biashara kwa kiwango kikubwa

Maarifa kutoka sehemu hizi saba yanatoa kifurushi cha zana za kina cha kukabiliana na mazingira ya uboreshaji na usambazaji wa modeli za edge AI yanayobadilika kwa kasi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->