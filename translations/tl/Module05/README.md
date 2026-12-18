# Kabanata 05 : SLMOps - Komprehensibong Gabay sa Operasyon ng Maliliit na Modelo ng Wika

## Pangkalahatang-ideya

SLMOps (Operasyon ng Maliliit na Modelo ng Wika) ay kumakatawan sa isang rebolusyonaryong pamamaraan ng pag-de-deploy ng AI na inuuna ang kahusayan, pagiging matipid, at mga kakayahan sa edge computing. Sinasaklaw ng komprehensibong gabay na ito ang buong siklo ng buhay ng mga operasyon ng SLM, mula sa pag-unawa sa mga pangunahing konsepto hanggang sa pagpapatupad ng mga deployment na handa para sa produksyon.

---

## [Seksyon 1: Panimula sa SLMOps](./01.IntroduceSLMOps.md)

**Pagbabago sa mga Operasyon ng AI sa Edge**

Ipinapakilala sa pundasyong kabanatang ito ang malaking pagbabago mula sa tradisyonal na malakihang operasyon ng AI tungo sa mga Operasyon ng Maliliit na Modelo ng Wika (SLMOps). Malalaman mo kung paano tinutugunan ng SLMOps ang mahahalagang hamon ng pag-de-deploy ng AI sa malawakang saklaw habang pinananatili ang kahusayan sa gastos at pagsunod sa mga kinakailangan sa privacy.

**Ang Matututuhan Mo:**
- Ang paglitaw at kahalagahan ng SLMOps sa makabagong estratehiya sa AI
- Kung paano tinutulay ng mga SLM ang agwat sa pagitan ng pagganap at kahusayan sa paggamit ng mga mapagkukunan
- Mga pangunahing prinsipyo sa pagpapatakbo, kabilang ang matalinong pamamahala ng mga mapagkukunan at arkitekturang inuuna ang privacy
- Mga hamon sa aktuwal na pagpapatupad at mga solusyon sa mga ito
- Estratehikong epekto sa negosyo at mga kalamangan sa kompetisyon

**Pangunahing Punto:** Pinapalawak ng SLMOps ang akses sa pag-de-deploy ng AI sa pamamagitan ng pagbibigay-daan sa mga organisasyong may limitadong teknikal na imprastraktura na magamit ang mga advanced na kakayahan sa pagproseso ng wika, kaya napapabilis ang mga siklo ng pagbuo at nagiging mas mahuhulaan ang mga gastos sa pagpapatakbo.

---

## [Seksyon 2: Distilasyon ng Modelo - Mula Teorya Hanggang Praktika](./02.SLMOps-Distillation.md)

**Paglikha ng Mahuhusay na Modelo sa Pamamagitan ng Paglilipat ng Kaalaman**

Ang distilasyon ng modelo ang pangunahing pamamaraan sa paglikha ng mas maliliit at mas mahusay na modelo na napapanatili ang pagganap ng mas malalaking katumbas ng mga ito. Nagbibigay ang kabanatang ito ng komprehensibong gabay sa pagpapatupad ng mga daloy ng trabaho sa distilasyon na naglilipat ng kaalaman mula sa malalaking modelong guro tungo sa mas maliliit na modelong mag-aaral.

**Ang Matututuhan Mo:**
- Ang mga pangunahing konsepto at pakinabang ng distilasyon ng modelo
- Dalawang-yugtong proseso ng distilasyon: pagbuo ng sintetikong datos at pagsasanay ng modelong mag-aaral
- Mga praktikal na estratehiya sa pagpapatupad gamit ang mga makabagong modelo gaya ng DeepSeek V3 at Phi-4-mini
- Mga daloy ng trabaho sa distilasyon sa Azure ML, kasama ang mga praktikal na halimbawa
- Mga pinakamainam na gawi sa pag-aayos ng mga hyperparameter at mga estratehiya sa pagsusuri
- Mga pag-aaral ng kaso sa totoong buhay na nagpapakita ng malaking pagbuti sa gastos at pagganap

**Pangunahing Punto:** Nagbibigay-daan ang distilasyon ng modelo sa mga organisasyon na mapababa nang 85% ang oras ng inference at nang 95% ang mga kinakailangan sa memorya habang napapanatili ang 92% ng orihinal na katumpakan ng modelo, kaya nagiging praktikal na maide-deploy ang mga advanced na kakayahan ng AI.

---

## [Seksyon 3: Fine-Tuning - Pag-aangkop ng mga Modelo para sa mga Tiyak na Gawain](./03.SLMOps-Finetuing.md)

**Pag-aangkop ng mga Paunang Sinanay na Modelo sa Iyong Natatanging mga Kinakailangan**

Ginagawang mga espesyalisadong solusyon ng fine-tuning ang mga modelong para sa pangkalahatang gamit, ayon sa iyong mga partikular na gamit at larangan. Sinasaklaw ng kabanatang ito ang lahat mula sa mga pangunahing pagsasaayos ng parameter hanggang sa mga advanced na pamamaraan gaya ng LoRA at QLoRA para sa mahusay na pag-aangkop ng modelo.

**Ang Matututuhan Mo:**
- Komprehensibong pangkalahatang-ideya ng mga pamamaraan ng fine-tuning at mga gamit ng mga ito
- Iba't ibang uri ng fine-tuning: ganap na fine-tuning, fine-tuning na mahusay sa paggamit ng parameter (PEFT), at mga pamamaraang partikular sa gawain
- Praktikal na pagpapatupad gamit ang Microsoft Olive at mga halimbawang magagamit sa aktuwal
- Mga advanced na pamamaraan, kabilang ang pagsasanay gamit ang maraming adapter at pag-optimize ng mga hyperparameter
- Mga pinakamainam na gawi sa paghahanda ng datos, pagsasaayos ng pagsasanay, at pamamahala ng mga mapagkukunan
- Mga karaniwang hamon at subok nang solusyon para sa matagumpay na mga proyekto ng fine-tuning

**Pangunahing Punto:** Sa pamamagitan ng fine-tuning gamit ang mga tool gaya ng Microsoft Olive, mahusay na naiaangkop ng mga organisasyon ang mga paunang sinanay na modelo sa mga partikular na pangangailangan habang ino-optimize ang pagganap at paggamit ng mga mapagkukunan, kaya nagiging abot-kaya ang makabagong AI para sa iba't ibang aplikasyon.

---

## [Seksyon 4: Deployment - Pagpapatupad ng Modelong Handa para sa Produksyon](./04.SLMOps.Deployment.md)

**Pagdadala ng mga Na-fine-tune na Modelo sa Produksyon gamit ang Foundry Local**

Nakatuon ang huling kabanata sa mahalagang yugto ng deployment at sinasaklaw nito ang pag-convert ng modelo, quantization, at pagsasaayos para sa produksyon. Matututuhan mo kung paano mag-deploy ng mga na-fine-tune at na-quantize na modelo gamit ang Foundry Local para sa pinakamainam na pagganap at paggamit ng mga mapagkukunan.

**Ang Matututuhan Mo:**
- Kumpletong mga pamamaraan sa pagsasaayos ng kapaligiran at pag-install ng mga tool
- Mga pamamaraan ng pag-convert at quantization ng modelo para sa iba't ibang sitwasyon ng deployment
- Pagsasaayos ng deployment sa Foundry Local na may mga pag-optimize para sa partikular na modelo
- Mga pamamaraan sa pagsukat ng pagganap at pagpapatunay ng kalidad
- Pag-troubleshoot ng mga karaniwang problema sa deployment at mga estratehiya sa pag-optimize
- Mga pinakamainam na gawi sa pagsubaybay at pagpapanatili sa produksyon

**Pangunahing Punto:** Sa pamamagitan ng wastong pagsasaayos ng deployment gamit ang mga pamamaraan ng quantization, maaaring mapaliit nang hanggang 75% ang laki habang napapanatili ang katanggap-tanggap na kalidad ng modelo, kaya nagiging mahusay ang mga deployment sa produksyon sa iba't ibang konpigurasyon ng hardware.

---

## Pagsisimula

Idinisenyo ang gabay na ito upang samahan ka sa buong paglalakbay sa SLMOps, mula sa pag-unawa sa mga pangunahing konsepto hanggang sa pagpapatupad ng mga deployment na handa para sa produksyon. Nakabatay ang bawat kabanata sa nauna rito at nagbibigay ng parehong teoretikal na pag-unawa at praktikal na kasanayan sa pagpapatupad.

Isa ka mang data scientist na naghahangad na i-optimize ang deployment ng modelo, DevOps engineer na nagpapatupad ng mga operasyon ng AI, o teknikal na pinuno na sinusuri ang SLMOps para sa iyong organisasyon, ibinibigay ng komprehensibong gabay na ito ang kaalaman at mga tool na kailangan upang matagumpay na maipatupad ang mga Operasyon ng Maliliit na Modelo ng Wika.

**Handa ka na bang magsimula?** Magsimula sa Kabanata 1 upang maunawaan ang mga pangunahing prinsipyo ng SLMOps at maitatag ang pundasyon mo para sa mga advanced na pamamaraan ng pagpapatupad na tatalakayin sa mga susunod na kabanata.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->