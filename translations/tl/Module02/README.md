# Kabanata 02: Mga Saligan ng Small Language Model 

Nagbibigay ang komprehensibong kabanatang ito ng mahalagang pagtalakay sa mga saligan ng Small Language Models (SLM), na sumasaklaw sa mga teoretikal na prinsipyo, praktikal na estratehiya sa pagpapatupad, at mga solusyon sa deployment na handa para sa produksyon. Itinatatag ng kabanata ang mahalagang batayang kaalaman para maunawaan ang mga makabagong episyenteng arkitektura ng AI at ang estratehikong deployment ng mga ito sa iba't ibang kapaligirang pangkompyutasyon.

## Arkitektura ng Kabanata at Balangkas ng Paunti-unting Pagkatuto

### **[Seksyon 1: Mga Saligan ng Pamilya ng Modelong Microsoft Phi](./01.PhiFamily.md)**
Ipinakikilala sa pambungad na seksyon ang makabagong pamilya ng modelong Phi ng Microsoft, at ipinakikita kung paano nakakamit ng maliliit at episyenteng modelo ang kahanga-hangang pagganap habang mas kaunti nang malaki ang kinakailangang kapangyarihan sa pagkompyut. Sinasaklaw ng seksiyong ito ang mga sumusunod:

- **Ebolusyon ng Pilosopiya sa Disenyo**: Komprehensibong pagtalakay sa pagbuo ng pamilya ng Phi ng Microsoft mula Phi-1 hanggang Phi-4, na nagbibigay-diin sa rebolusyonaryong pamamaraan ng pagsasanay na gumagamit ng “kalidad na parang aklat-aralin” at sa pagpapalawak sa oras ng inference
- **Arkitekturang Inuuna ang Kahusayan**: Detalyadong pagsusuri sa pag-optimize ng kahusayan ng mga parameter, mga kakayahan sa integrasyong multimodal, at mga pag-optimize para sa partikular na hardware sa CPU, GPU, at mga edge device
- **Mga Espesyalisadong Kakayahan**: Masusing pagtalakay sa mga baryante ng modelong Phi, pati na rin sa hiwalay na pagpapakilala sa Phi Silica at sa Windows API na sinusuportahan nito

Itinatatag ng seksiyong ito ang pangunahing prinsipyong maaaring magsabay ang kahusayan at kakayahan ng modelo sa pamamagitan ng mga makabagong pamamaraan ng pagsasanay at pag-optimize ng arkitektura.

### **[Seksyon 2: Mga Saligan ng Pamilya ng Qwen](./02.QwenFamily.md)**
Ipinakikilala sa ikalawang seksyon ang pamilya ng modelong Qwen ng Alibaba at ang iba't ibang timbang na makukuha rito. Suriin ang lisensiya ng partikular na baryante ng modelo bago ito gamitin o muling ipamahagi. Kabilang sa mga pangunahing paksang tinatalakay ang:

- **Pangkalahatang-ideya ng Pamilya ng Modelo**: Pagpapakilala sa mga piling henerasyon ng Qwen at sa mga dokumentadong kakayahan ng mga ito
- **Arkitektura para sa Masulong na Pangangatwiran**: Detalyadong pagtalakay sa mga makabagong kakayahan ng Qwen3 na “thinking mode,” mga implementasyong mixture-of-experts, at mga espesyalisadong baryante para sa pagko-code (Qwen-Coder) at matematika (Qwen-Math)
- **Mga Opsyon sa Nasusukat na Deployment**: Masusing pagsusuri sa mga saklaw ng parameter mula 0.5B hanggang 235B, na nagbibigay-daan sa mga deployment mula sa mga mobile device hanggang sa mga kumpol ng server ng negosyo

Binibigyang-diin ng seksiyong ito ang pagpili ng modelo, mga opsyon sa deployment, at kahalagahan ng pagsuri sa model card at lisensiya ng bawat baryante.

### **[Seksyon 3: Mga Saligan ng Pamilya ng Gemma](./03.GemmaFamily.md)**
Ipinakikilala sa ikatlong seksyon ang mga modelong Gemma ng Google na may bukas na timbang, na makukuha sa ilalim ng Mga Tuntunin ng Gemma ng Google. Sinasaklaw ng seksiyong ito ang:

- **Inobasyong Hinimok ng Pananaliksik**: Komprehensibong pagtalakay sa mga arkitektura ng Gemma 3 at Gemma 3n, na nagtatampok ng pambihirang Per-Layer Embeddings (PLE) na teknolohiya at mga estratehiya sa pag-optimize na inuuna ang mga mobile device
- **Kahusayan sa Multimodal**: Detalyadong pagtalakay sa integrasyon ng vision-language, mga kakayahan sa pagproseso ng audio, at mga feature ng pagtawag sa function na nagbibigay-daan sa komprehensibong mga karanasan sa AI
- **Mga Modelong Nakatuon sa Mobile**: Pangkalahatang-ideya ng mga baryante ng Gemma 3n at paalala na suriin ang mga kinakailangan sa memory na partikular sa runtime

Ipinakikita ng seksiyong ito kung paano maisasalin ang makabagong pananaliksik tungo sa praktikal at madaling maabot na mga solusyon sa AI na nagbibigay-daan sa mga bagong uri ng aplikasyon.

### **[Seksyon 4: Mga Saligan ng Pamilya ng BitNET](./04.BitNETFamily.md)**
Inilalahad sa ikaapat na seksyon ang rebolusyonaryong pamamaraan ng Microsoft sa 1-bit quantization, na kumakatawan sa pinakahangganan ng napakahusay na deployment ng AI. Sinasaklaw ng masulong na seksiyong ito ang:

- **Rebolusyonaryong Quantization**: Komprehensibong pagtalakay sa 1.58-bit quantization na gumagamit ng mga ternary weight {-1, 0, +1}, na nagkakamit ng 1.37x hanggang 6.17x na pagpapabilis at 55-82% na pagbawas sa enerhiya
- **Na-optimize na Balangkas ng Inference**: Detalyadong pagtalakay sa implementasyon ng bitnet.cpp mula sa [https://github.com/microsoft/BitNet](https://github.com/microsoft/BitNet), mga espesyalisadong kernel, at mga pag-optimize para sa iba't ibang platform na naghahatid ng walang-katulad na pagtaas sa kahusayan
- **Pamumuno sa Napapanatiling AI**: Masusing pagsusuri sa mga benepisyong pangkapaligiran, mga kakayahan sa pagpapalawak ng access sa deployment, at mga bagong sitwasyon ng paggamit na nagiging posible dahil sa napakataas na kahusayan

Ipinakikita ng seksiyong ito kung paano lubhang mapahuhusay ng mga rebolusyonaryong pamamaraan ng quantization ang kahusayan ng AI habang napapanatili ang mapagkumpitensyang pagganap.

### **[Seksyon 5: Mga Saligan ng Modelong Microsoft Mu](./05.mumodel.md)**
Sinusuri sa ikalimang seksyon ang makabagong modelong Mu ng Microsoft, na sadyang idinisenyo para sa deployment sa mga Windows device. Sinasaklaw ng espesyalisadong seksiyong ito ang:

- **Arkitekturang Inuuna ang Device**: Komprehensibong pagtalakay sa espesyalisadong modelong nasa device ng Microsoft na nakapaloob sa mga Windows 11 device
- **Integrasyon sa Sistema**: Detalyadong pagsusuri sa malalim na integrasyon sa Windows 11, na nagpapakita kung paano mapahuhusay ng AI ang paggana ng sistema sa pamamagitan ng likas na implementasyon
- **Disenyong Nangangalaga sa Pagkapribado**: Masusing pagtalakay sa operasyon nang walang internet, lokal na pagproseso, at arkitekturang inuuna ang pagkapribado na nagpapanatili ng datos ng user sa device

Ipinakikilala ng seksiyong ito ang Phi Silica para sa pagbuo ng mga aplikasyon sa Windows. Nakadepende ang availability at pagpapabilis sa sinusuportahang bersyon ng Windows at device; sumangguni sa opisyal na dokumentasyon bago pumili ng target na deployment.

### **[Seksyon 6: Mga Saligan ng Phi Silica](./06.phisilica.md)**
Ipinakikilala sa pangwakas na seksyon ang Phi Silica ng Microsoft, isang modelong nasa device na makukuha sa pamamagitan ng Windows AI API sa mga sinusuportahang device. Sinasaklaw ng seksiyong ito ang:

- **Suporta sa Device**: Paraan ng pagsuri sa kasalukuyang mga kinakailangan sa Windows at hardware
- **Pagganap**: Kung bakit nakadepende ang mga sukat sa device, workload, at kung NPU o GPU ang ginagamit sa inference
- **Integrasyon para sa Developer**: Mga link sa sinusuportahang Windows AI API at sa kasalukuyang mga halimbawa nito

Itinuturo ng seksiyong ito ang mambabasa sa kasalukuyang dokumentasyon ng Windows sa halip na magpalagay ng nakapirming bilis, konsumo ng kuryente, o saklaw ng API.

## Komprehensibong Mga Kinalabasan ng Pagkatuto

Sa pagtatapos ng kabanatang ito tungkol sa mga saligan, magiging bihasa ang mga mambabasa sa:

1. **Pag-unawa sa Arkitektura**: Malalim na pag-unawa sa iba't ibang pilosopiya sa pagdidisenyo ng SLM at sa mga implikasyon ng mga ito para sa iba't ibang sitwasyon ng deployment
2. **Pagbabalanse sa Pagganap at Kahusayan**: Kakayahang gumawa ng estratehikong pasiya sa pagpili ng angkop na arkitektura ng modelo batay sa mga limitasyon sa pagkompyut at mga kinakailangan sa pagganap
3. **Kakayahang Umangkop sa Deployment**: Paghahambing sa mga kakayahan ng modelo, kinakailangan sa hardware, at mga tuntunin ng lisensiya sa mga pamilya ng Phi, Qwen, Gemma, BitNet, at μModel
4. **Pananaw na Handa sa Hinaharap**: Mga kaalaman tungkol sa umuusbong na mga kalakaran sa mahusay na arkitektura ng AI at sa mga implikasyon ng mga ito para sa mga estratehiya ng deployment sa susunod na henerasyon

## Pokus sa Praktikal na Pagpapatupad

Laging binibigyang-diin sa kabanata ang praktikal na aplikasyon, at kabilang dito ang:

- **Mga Kumpletong Halimbawa ng Code**: Mga halimbawa ng implementasyong handa para sa produksyon sa bawat pamilya ng modelo, kabilang ang mga pamamaraan ng fine-tuning, mga estratehiya sa pag-optimize, at mga konfigurasyon ng deployment
- **Komprehensibong Pagba-benchmark**: Detalyadong paghahambing ng pagganap ng iba't ibang arkitektura ng modelo, kabilang ang mga panukat ng kahusayan, pagtatasa ng kakayahan, at pag-optimize para sa mga sitwasyon ng paggamit
- **Seguridad para sa Negosyo**: Mga implementasyon ng seguridad na pangproduksiyon, mga estratehiya sa pagsubaybay, at pinakamahuhusay na kagawian para sa maaasahang deployment
- **Integrasyon sa mga Framework**: Praktikal na gabay sa integrasyon sa mga sikat na framework, kabilang ang Hugging Face Transformers, vLLM, ONNX Runtime, at mga espesyalisadong tool sa pag-optimize

## Estratehikong Roadmap ng Teknolohiya

Nagtatapos ang kabanata sa pagsusuring nakatuon sa hinaharap tungkol sa:

- **Ebolusyon ng Arkitektura**: Umuusbong na mga kalakaran sa mahusay na disenyo at pag-optimize ng modelo
- **Integrasyon sa Hardware**: Mga pagsulong sa mga espesyalisadong AI accelerator at ang epekto ng mga ito sa mga estratehiya ng deployment
- **Pag-unlad ng Ekosistema**: Mga pagsisikap sa estandardisasyon at mga pagpapahusay sa interoperability ng iba't ibang pamilya ng modelo
- **Pag-aangkop ng Negosyo**: Mga estratehikong konsiderasyon sa pagpaplano ng deployment ng AI ng organisasyon

## Mga Sitwasyon ng Paggamit sa Tunay na Mundo

Komprehensibong tinatalakay sa bawat seksyon ang mga praktikal na aplikasyon:

- **Mobile at Edge Computing**: Mga na-optimize na estratehiya sa deployment para sa mga kapaligirang limitado ang mapagkukunan
- **Mga Aplikasyon sa Negosyo**: Mga nasusukat na solusyon para sa business intelligence, automation, at serbisyo sa customer
- **Teknolohiyang Pang-edukasyon**: Madaling maabot na AI para sa personalized na pagkatuto at pagbuo ng nilalaman
- **Deployment sa Buong Mundo**: Mga aplikasyon ng AI na maraming wika at angkop sa iba't ibang kultura

## Mga Pamantayan sa Kahusayan sa Teknikal na Aspeto

Binibigyang-diin ng kabanata ang implementasyong handa para sa produksyon sa pamamagitan ng:

- **Kahusayan sa Pag-optimize**: Mga masulong na pamamaraan ng quantization, pag-optimize ng inference, at pamamahala ng mga mapagkukunan
- **Pagsubaybay sa Pagganap**: Komprehensibong pangangalap ng mga sukatan, mga sistema ng alerto, at pagsusuri ng pagganap
- **Pagpapatupad ng Seguridad**: Mga hakbang sa seguridad na pangnegosyo, proteksiyon sa pagkapribado, at mga balangkas para sa pagsunod sa mga regulasyon
- **Pagpaplano para sa Scalability**: Mga estratehiya sa horizontal at vertical scaling para matugunan ang lumalaking pangangailangan sa pagkompyut

Nagsisilbing mahalagang paunang kinakailangan ang kabanatang ito tungkol sa mga saligan para sa masulong na mga estratehiya sa deployment ng SLM. Itinatatag nito kapwa ang teoretikal na pag-unawa at ang mga praktikal na kakayahang kailangan para sa matagumpay na implementasyon. Tinitiyak ng komprehensibong pagtalakay na magagamit ng mga mambabasa ang sapat na kaalaman upang makagawa ng matalinong mga pasiya sa arkitektura at makapagpatupad ng matatag at episyenteng mga solusyon sa AI na tumutugon sa mga partikular na pangangailangan ng kanilang organisasyon, habang naghahanda rin sa mga teknolohikal na pag-unlad sa hinaharap.

Pinag-uugnay ng kabanata ang makabagong pananaliksik sa AI at ang mga realidad ng praktikal na deployment. Binibigyang-diin nito na makapaghahatid ng pambihirang pagganap ang mga makabagong arkitektura ng SLM habang nananatiling episyente sa operasyon, matipid, at napapanatili sa kapaligiran.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->