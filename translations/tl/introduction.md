# Panimula sa Edge AI para sa mga Baguhan

![Panimula sa Edge AI](../../translated_images/tl/cover.eb18d1b9605d754b.webp)

Maligayang paglalakbay mo sa **Edge Artificial Intelligence** — isang rebolusyonaryong pamamaraan na direktang nagdadala ng kapangyarihan ng AI sa lugar kung saan nalilikha ang data at kailangang gumawa ng mga desisyon. Ilalatag ng panimulang ito ang pundasyon sa pag-unawa kung bakit kinakatawan ng Edge AI ang kinabukasan ng matalinong computing at kung paano mo mapagkakadalubhasaan ang pagpapatupad nito.

## Ano ang Edge AI?

Kinakatawan ng Edge AI ang malaking pagbabago mula sa tradisyonal na cloud-based na pagproseso ng AI tungo sa **lokal na intelligence sa mismong device**. Sa halip na magpadala ng data sa malalayong server, direktang nagpoproseso ng impormasyon ang Edge AI sa mga edge device—mga smartphone, IoT sensor, kagamitang pang-industriya, autonomous na sasakyan, at naka-embed na sistema.

### Ang Paradigma ng Edge AI

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Kapag lokal na nagsasagawa ng inference ang isang application sa halip na tumawag sa cloud service, naiiwasan nito ang pabalik-balik na biyahe sa network:
- **Mas mababang latency** kapag lokal na available ang modelo at kinakailangang data; nakadepende ang aktuwal na oras ng pagtugon sa device at workload
- **Mas malaking kontrol sa data** dahil lokal itong mapoproseso ng application sa halip na ipadala sa cloud service
- **Paggana nang offline** kapag hindi nangangailangan ng koneksyon sa network ang application, modelo, at mga dependency nito
- **Mas kaunting paglilipat ng data** at posibleng mas mababang paggamit ng cloud computing, na dapat timbangin laban sa mga gastos sa lokal na hardware, enerhiya, at maintenance

## Bakit Mahalaga Ngayon ang Edge AI

### Ang Perpektong Pagsasanib ng mga Inobasyon

Nagsanib ang tatlong teknolohikal na trend kaya hindi lamang naging posible ang Edge AI, kundi naging mahalaga rin ito:

1. **Rebolusyon sa Hardware**: Mga makabagong chipset (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) ay naglalaman na ngayon ng AI acceleration sa maliliit at matipid sa enerhiyang pakete
2. **Pag-optimize ng Modelo**: Mga Small Language Model (SLM) ay makababawas sa mga kinakailangan sa deployment, ngunit nakadepende ang kalidad at paggamit ng mga resource sa modelo, gawain, hardware, at paraan ng pag-optimize
3. **Pangangailangan sa Tunay na Mundo**: Nangangailangan ang mga industriya ng AI na mabilis, pribado, at maaasahan—mga katangiang hindi maibibigay ng mga cloud solution

### Mahahalagang Salik sa Negosyo

**Pagkapribado at Pagsunod sa mga Kinakailangan**
- Pangangalagang pangkalusugan: Protektahan ang impormasyon ng pasyente at sundin ang mga kinakailangang naaangkop sa organisasyon at deployment
- Pananalapi: Ilapat ang mga kinakailangan sa pamamahala at lokasyon ng data sa pagproseso ng transaksyon
- Manufacturing: Protektahan ang datos ng operasyon at pagmamay-ari laban sa hindi awtorisadong pag-access

**Mga Kinakailangan sa Performance**
- Mga autonomous na sasakyan: Mga desisyong mahalaga sa buhay sa loob ng ilang millisecond
- Industrial automation: Real-time na kontrol sa kalidad at pagsubaybay sa kaligtasan
- Gaming at AR/VR: Nangangailangan ng mga nakaka-engganyong karanasan ang latency na hindi napapansin

**Kahusayan sa Ekonomiya**
- Telekomunikasyon: Lokal na pagproseso ng milyun-milyong pagbasa mula sa mga IoT sensor
- Retail: Analytics sa tindahan nang walang napakalaking gastos sa bandwidth
- Mga smart city: Ipinamahaging intelligence sa libu-libong device

## Mga Industriyang Binabago ng Edge AI

### 🏭 **Manufacturing at Industry 4.0**
- **Predictive Maintenance**: Hinuhulaan ng mga AI model sa kagamitang pang-industriya ang mga pagkasira bago pa mangyari ang mga ito
- **Kontrol sa Kalidad**: Real-time na pagtukoy ng depekto sa mga linya ng produksyon
- **Pagsubaybay sa Kaligtasan**: Agarang pagtukoy at pagtugon sa mga panganib
- **Supply Chain**: Matalinong pamamahala ng imbentaryo sa bawat node

**Halimbawa ng paggamit**: Maaaring suriin ng lokal na modelo ang data mula sa mga sensor ng kagamitan at tumulong na matukoy ang mga kondisyong dapat siyasatin ng maintenance team.

### 🏥 **Pangangalagang Pangkalusugan at mga Medical Device**
- **Diagnostic Imaging**: Pagsusuri ng X-ray at MRI gamit ang AI sa lugar ng pangangalaga
- **Pagsubaybay sa Pasyente**: Patuloy na pagtatasa ng kalusugan sa pamamagitan ng mga naisusuot na device
- **Tulong sa Operasyon**: Real-time na gabay habang isinasagawa ang mga pamamaraan
- **Pagtuklas ng Gamot**: Lokal na pagproseso ng mga molecular simulation

**Halimbawa ng paggamit**: Maaaring magpatakbo ng modelo ang isang imaging workflow malapit sa device upang makatulong na bigyang-priyoridad ang mga larawang susuriin ng mga klinisyan. Nangangailangan ang anumang klinikal na paggamit ng naaangkop na pagpapatibay at pangangasiwa.

### 🚗 **Mga Autonomous na Sistema at Transportasyon**
- **Mga Sasakyang Kusang Nagmamaneho**: Paggawa ng mga desisyon para sa nabigasyon at kaligtasan sa loob ng ilang saglit
- **Pamamahala ng Trapiko**: Matalinong pagkontrol sa mga interseksyon at daloy ng trapiko
- **Operasyon ng Fleet**: Real-time na pag-optimize ng ruta at pagsubaybay sa kalagayan ng sasakyan
- **Logistics**: Mga autonomous na robot sa bodega at sistema ng paghahatid

**Halimbawa ng paggamit**: Maaaring lokal na iproseso ng sasakyan ang data ng sensor upang suportahan ang nabigasyon at mga feature na pantulong sa pagmamaneho. Nangangailangan ng mahigpit na pagpapatibay ang mga sistemang kritikal sa kaligtasan.

### 🏙️ **Mga Smart City at Imprastraktura**
- **Kaligtasan ng Publiko**: Real-time na pagtukoy ng banta at pagtugon sa emerhensiya
- **Pamamahala ng Enerhiya**: Pag-optimize ng smart grid at pagsasama ng renewable energy
- **Pagsubaybay sa Kapaligiran**: Pagsubaybay sa kalidad ng hangin, polusyon sa ingay, at klima
- **Pagpaplano ng Lungsod**: Pagsusuri sa daloy ng trapiko at pag-optimize ng imprastraktura

**Halimbawa ng paggamit**: Maaaring lokal na iproseso ng sistema ng trapiko ang data mula sa camera o sensor at ibahagi lamang ang impormasyong kailangan para sa pamamahala ng trapiko.

### 📱 **Teknolohiya para sa Mamimili at Mobile**
- **AI sa Smartphone**: Pinahusay na potograpiya, voice assistant, at personalization
- **Mga Smart Home**: Matalinong automation at mga sistema ng seguridad
- **Mga Naisusuot na Device**: Pagsubaybay sa kalusugan at pag-optimize ng fitness
- **Gaming**: Real-time na pagpapahusay ng graphics at pag-optimize ng gameplay

**Halimbawa ng paggamit**: Maaaring magpatakbo nang lokal ang mga telepono at PC ng mga modelo ng larawan at wika para sa mga feature gaya ng pagpapahusay ng larawan o pagsasalin.

## Small Language Model: Ang Puwersa sa Likod ng Edge AI

### Ano ang mga Small Language Model (SLM)?

Ang mga Small Language Model (SLM) ay mga language model na idinisenyo o inangkop upang gumamit ng mas kaunting resource kaysa sa maraming malalaking language model. Nagkakaiba-iba ang laki at kakayahan ng mga ito depende sa modelo:

- **Phi-4**: Isang kasapi ng pamilya ng modelong may 14B parameter na idinisenyo para sa pangangatwiran at mga gawain sa wika
- **Gemma 3**: Pamilya ng modelo ng Google na may iba-ibang laki at kakayahan sa bawat variant
- **Mistral**: Isang pamilya ng mga language model; tingnan ang lisensya at mga kinakailangan sa deployment ng napiling modelo
- **Qwen**: Isang pamilya ng multilingual na modelo na nagkakaiba ang mga kakayahan at lisensya ayon sa bersyon

### Mga Kalamangan ng SLM

| Kakayahan | Large Language Model | Small Language Model |
|------------|----------------------|----------------------|
| **Laki** | Madalas malaki, ngunit nag-iiba-iba ayon sa modelo | Madalas mas maliit, ngunit nag-iiba-iba ayon sa modelo |
| **Memorya** | Nakadepende sa modelo, konteksto, at setup ng serving | Nakadepende sa modelo, quantization, konteksto, at runtime |
| **Bilis ng inference** | Sukatin ito para sa modelo at workload | Sukatin ito sa target na device at workload |
| **Deployment** | Karaniwang naka-host sa mga server | Maaaring patakbuhin sa mga PC, telepono, o naka-embed na device na nakatutugon sa mga kinakailangan nito |
| **Gastos** | Maaaring kabilang dito ang patuloy na gastos sa hosting at paggamit | Naiiwasan ang ilan sa mga gastos sa cloud inference, ngunit gumagamit pa rin ng lokal na hardware at enerhiya |
| **Pagkapribado** | Nakadepende sa serbisyo at configuration ang paghawak sa data | Maaaring manatili sa device ang data kapag lokal itong pinoproseso at naaayon dito ang configuration ng application |

### Pagsusuri sa Aktuwal na Performance

Kayang magsagawa ng mga kapaki-pakinabang na gawain ng mga SLM sa hardware na may limitadong kakayahan, ngunit walang iisang sukatan ng performance na naaangkop sa lahat ng modelo at gawain. Ihambing ang mga opsyon gamit ang mga prompt na kumakatawan sa aktuwal na paggamit at sukatin ang latency, kalidad, at paggamit ng resource sa hardware na balak mong paggamitan.

Depende sa modelo at runtime, maaaring suportahan ng mga SLM application ang pakikipag-usap, tulong sa code, pagsasalin, at pagbubuod ng dokumento.

## Mga Layunin sa Pagkatuto

Kapag natapos mo ang kursong EdgeAI for Beginners na ito, magagawa mong:

### 🎯 **Pangunahing Kaalaman**
- Unawain ang mga teknikal at pangnegosyong salik sa likod ng paggamit ng Edge AI
- Ihambing ang mga arkitektura ng edge AI at cloud AI at ang mga angkop na gamit ng mga ito
- Tukuyin ang mga katangian at kakayahan ng iba-ibang pamilya ng SLM
- Suriin ang mga kinakailangan sa hardware para sa deployment ng edge AI

### 🛠️ **Mga Teknikal na Kasanayan**
- Mag-deploy ng mga SLM sa iba-ibang platform (Windows, mobile, naka-embed, hybrid na cloud-edge)
- I-optimize ang mga modelo para sa mga limitasyon ng edge gamit ang quantization, pruning, at compression
- Magpatupad ng mga Edge AI application na handa para sa produksyon, kasama ang pagsubaybay at pagpapalawak
- Bumuo ng mga multi-agent system at framework na tumatawag ng function para sa masalimuot na workflow

### 🏗️ **Praktikal na Pagpapatupad**
- Gumawa ng mga chat application na may lokal na pagpapalit ng modelo at pamamahala ng pag-uusap
- Bumuo ng mga RAG (Retrieval-Augmented Generation) system na may lokal na pagproseso ng dokumento
- Bumuo ng mga model router na matalinong pumipili sa mga espesyalisadong AI model
- Magdisenyo ng mga API framework na may streaming, pagsubaybay sa kalusugan, at paghawak ng error

### 🚀 **Deployment sa Produksyon**
- Magpatatag ng mga SLMOps pipeline para sa pag-bersyon, pagsubok, at deployment ng modelo
- Magpatupad ng pinakamahuhusay na kasanayan sa seguridad para sa mga edge AI application
- Magdisenyo ng mga arkitekturang nasusukat na nagbabalanse sa pagproseso sa edge at cloud
- Gumawa ng mga estratehiya sa pagsubaybay at maintenance para sa mga edge AI system sa produksyon

## Mga Kinalabasan ng Pagkatuto

Pagkatapos makumpleto ang kurso, magkakaroon ka ng kakayahang:

### **Kadalubhasaan sa Teknikal**
✅ **Mag-deploy ng mga Edge AI solution na handa para sa produksyon** sa mga Windows, mobile, at naka-embed na platform  
✅ **Suriin ang pag-optimize ng modelo para sa mga limitasyon ng edge**, kabilang ang mga epekto nito sa laki, latency, at kalidad ng gawain
✅ **Bumuo ng mga matalinong agent system** na gumagamit ng pagtawag ng function at orkestrasyon ng maraming modelo  
✅ **Gumawa ng mga arkitekturang hybrid ng edge at cloud na nasusukat** para sa mga enterprise application

### **Mga Aplikasyon sa Industriya**
✅ **Magdisenyo ng mga solusyon para sa manufacturing** para sa predictive maintenance at kontrol sa kalidad  
✅ **Bumuo ng mga application para sa pangangalagang pangkalusugan** na sumusunod sa mga kinakailangan sa pagkapribado sa pagproseso ng data ng pasyente  
✅ **Bumuo ng mga sistema para sa sasakyan** para sa real-time na pagpapasya at kaligtasan  
✅ **Gumawa ng imprastraktura para sa smart city** para sa pagsubaybay sa trapiko, kaligtasan, at kapaligiran

### **Pagsulong sa Karera**
✅ **Arkitekto ng EdgeAI Solutions**: Magdisenyo ng mga komprehensibong estratehiya sa edge AI  
✅ **ML Engineer (Espesyalisasyon sa Edge)**: Mag-optimize at mag-deploy ng mga modelo para sa mga edge environment  
✅ **IoT AI Developer**: Gumawa ng matatalinong IoT system na may lokal na pagproseso  
✅ **Mobile AI Developer**: Bumuo ng mga mobile application na pinapagana ng AI at gumagamit ng lokal na inference

## Istruktura ng Kurso

Sinusunod ng kursong ito ang isang **sunod-sunod na paraan ng pagpapaunlad ng kadalubhasaan**:

### **Yugto 1: Mga Pundasyon** (Mga Module 01-02)
Buuin ang konseptuwal na pag-unawa at tuklasin ang mga pamilya ng modelo

### **Yugto 2: Pagpapatupad** (Mga Module 03-04) 
Pag-aralan nang mabuti ang mga pamamaraan ng deployment at pag-optimize

### **Yugto 3: Produksyon** (Mga Module 05-06)
Pag-aralan ang SLMOps at mga advanced na agent framework

### **Yugto 4: Espesyalisasyon** (Mga Module 07-08)
Pagpapatupad ayon sa partikular na platform at mga komprehensibong halimbawa

## Mga Sukatan ng Tagumpay

Subaybayan ang iyong progreso gamit ang mga kongkretong kinalabasang ito:

- **Mga Proyektong Ilalagay sa Portfolio**: Kumpletuhin at idokumento ang isa o higit pang halimbawang application
- **Mga Benchmark ng Performance**: Sukatin ang latency ng modelo at paggamit ng resource sa napili mong edge device
- **Mga Target na Deployment**: Mga application na tumatakbo sa Windows, mobile, at naka-embed na platform
- **Kahandaan para sa Enterprise**: Mga solusyong may mga framework para sa pagsubaybay, pagpapalawak, at seguridad

## Pagsisimula

Handa ka na bang baguhin ang iyong pag-unawa sa deployment ng AI? Magsisimula ang iyong paglalakbay sa **[Module 01: Mga Pangunahing Kaalaman sa EdgeAI](./Module01/README.md)**, kung saan tuklasin mo ang mga teknikal na pundasyong nagbibigay-daan sa Edge AI at susuriin ang mga case study sa tunay na mundo mula sa mga nangungunang kumpanya sa industriya.

**Susunod na Hakbang**: [📚 Module 01 - Mga Pangunahing Kaalaman sa EdgeAI →](./Module01/README.md)

---

**Lokal, agaran, at pribado ang kinabukasan ng AI. Pag-aralan nang mabuti ang Edge AI upang makabuo ng susunod na henerasyon ng mga matatalinong application.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->