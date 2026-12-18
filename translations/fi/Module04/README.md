# Luku 04: Mallimuodon muuntaminen ja kvantisointi – luvun yleiskatsaus

EdgeAI:n yleistyminen on tehnyt mallimuotojen muuntamisesta ja kvantisoinnista keskeisiä tekniikoita kehittyneiden koneoppimisominaisuuksien käyttöönotossa rajallisin resurssein varustetuissa laitteissa. Tässä kattavassa luvussa opit ymmärtämään, toteuttamaan ja optimoimaan malleja reunalaitteissa tapahtuvaa käyttöönottoa varten.

## 📚 Luvun rakenne ja oppimispolku

Luku jakautuu seitsemään etenevään osioon, joista kukin rakentuu edellisen pohjalle ja auttaa muodostamaan kattavan käsityksen reunalaskennan mallien optimoinnista:

---

## [Osio 1: Mallimuotojen muuntamisen ja kvantisoinnin perusteet](./01.Introduce.md)

### 🎯 Yleiskatsaus
Tässä perusosiossa luodaan teoreettinen viitekehys mallien optimoinnille reunalaskentaympäristöissä. Osiossa käsitellään kvantisoinnin tarkkuusrajoja 1 bitistä 8 bitin tarkkuuteen sekä keskeisiä muotomuunnosstrategioita.

**Keskeiset aiheet:**
- Tarkkuuden luokittelukehys (erittäin matala, matala ja keskitasoinen tarkkuus)
- GGUF- ja ONNX-muotojen edut ja käyttötapaukset
- Kvantisoinnin hyödyt toiminnan tehokkuudelle ja käyttöönoton joustavuudelle
- Suorituskyvyn vertailuarvot ja muistinkulutuksen vertailut

**Oppimistavoitteet:**
- Ymmärtää kvantisoinnin tarkkuusrajat ja luokitukset
- Tunnistaa sopivat muotomuunnostekniikat
- Oppia edistyneitä optimointistrategioita reunalaitteisiin käyttöönottoa varten

---

## [Osio 2: Llama.cpp:n käyttöönotto-opas](./02.Llamacpp.md)

### 🎯 Yleiskatsaus
Kattava opas Llama.cpp:n käyttöönottoon. Tämä tehokas C++-kehys mahdollistaa suurten kielimallien tehokkaan päättelyn vähäisellä valmistelulla erilaisissa laitteistokokoonpanoissa.

**Keskeiset aiheet:**
- Asennus Windows-, macOS- ja Linux-alustoille
- GGUF-muodon muuntaminen ja erilaiset kvantisointitasot (Q2_K – Q8_0)
- Laitteistokiihdytys CUDAlla, Metalilla, OpenCL:llä ja Vulkanilla
- Python-integrointi ja tuotantokäyttöönoton strategiat

**Oppimistavoitteet:**
- Hallitsee alustojen välisen asennuksen ja lähdekoodista rakentamisen
- Toteuttaa mallien kvantisointi- ja optimointitekniikoita
- Ottaa malleja käyttöön palvelintilassa REST API -integraation avulla

---

## [Osio 3: Microsoft Olive -optimointipaketti](./03.MicrosoftOlive.md)

### 🎯 Yleiskatsaus
Katsaus Microsoft Oliveen: laitteistotietoinen mallien optimointityökalupakki, jossa on yli 40 sisäänrakennettua optimointikomponenttia ja joka on suunniteltu yritystason mallien käyttöönottoon erilaisilla laitteistoalustoilla.

**Keskeiset aiheet:**
- Automaattiset optimointiominaisuudet dynaamisella ja staattisella kvantisoinnilla
- Laitteistotietoinen älykkyys käyttöönottoon CPU:lla, GPU:lla ja NPU:lla
- Suosittujen mallien tuki (Llama, Phi, Qwen ja Gemma) suoraan käyttövalmiina
- Yritystason integraatio Azure ML:n ja tuotantotyönkulkujen kanssa

**Oppimistavoitteet:**
- Hyödyntää automaattista optimointia erilaisille mallirakenteille
- Toteuttaa alustojen välisiä käyttöönottostrategioita
- Rakentaa yrityskäyttöön valmiita optimointiputkia

---

## [Osio 4: OpenVINO-työkalupaketin optimointiominaisuudet](./04.openvino.md)

### 🎯 Yleiskatsaus
Kattava katsaus Intelin OpenVINO-työkalupakkiin, avoimen lähdekoodin alustaan suorituskykyisten tekoälyratkaisujen käyttöönottoon pilvi-, paikallis- ja reunaympäristöissä edistyneen Neural Network Compression Frameworkin (NNCF) ominaisuuksilla.

**Keskeiset aiheet:**
- Alustojen välinen käyttöönotto laitteistokiihdytyksellä (CPU, GPU, VPU ja tekoälykiihdyttimet)
- Neural Network Compression Framework (NNCF) edistyneeseen kvantisointiin ja karsintaan
- OpenVINO GenAI suurten kielimallien optimointiin ja käyttöönottoon
- Yritystason mallipalvelinominaisuudet ja skaalautuvat käyttöönottostrategiat

**Oppimistavoitteet:**
- Hallita OpenVINO-mallien muunnos- ja optimointityönkulut
- Toteuttaa edistyneitä kvantisointitekniikoita NNCF:n avulla
- Ottaa optimoituja malleja käyttöön erilaisilla laitteistoalustoilla Model Serverin avulla

---

## [Osio 5: Apple MLX -kehykseen syventyminen](./05.AppleMLX.md)

### 🎯 Yleiskatsaus
Kattava katsaus Apple MLX:ään, uraauurtavaan kehykseen, joka on suunniteltu erityisesti tehokkaaseen koneoppimiseen Apple Siliconilla. Painopisteenä ovat suurten kielimallien ominaisuudet ja paikallinen käyttöönotto.

**Keskeiset aiheet:**
- Yhtenäisen muistiarkkitehtuurin edut ja Metal Performance Shaders
- Tuki LLaMA-, Mistral-, Phi-3-, Qwen- ja Code Llama -malleille
- LoRA-hienosäätö mallien tehokkaaseen mukauttamiseen
- Hugging Face -integraatio ja kvantisointituki (4 ja 8 bittiä)

**Oppimistavoitteet:**
- Hallita Apple Siliconin optimointi suurten kielimallien käyttöönottoon
- Toteuttaa hienosäätö- ja mallien mukautustekniikoita
- Rakentaa yritystason tekoälysovelluksia, joissa on parannetut tietosuojaominaisuudet

---

## [Osio 6: Reunatekoälyn kehitystyönkulun synteesi](./06.workflow-synthesis.md)

### 🎯 Yleiskatsaus
Kaikkien optimointikehysten kattava yhdistäminen yhtenäisiksi työnkuluiksi, päätösmatriiseiksi ja parhaiksi käytännöiksi. Tavoitteena on tuotantokäyttövalmis reunatekoälyn käyttöönotto erilaisilla alustoilla ja monissa käyttötapauksissa, kuten mobiili-, työpöytä- ja pilviympäristöissä.

**Keskeiset aiheet:**
- Yhtenäinen työnkulkuarkkitehtuuri, joka yhdistää useita optimointikehyksiä
- Kehyksen valinnan päätöspuut ja suorituskyvyn kompromissien analyysi
- Tuotantovalmiuden validointi ja kattavat käyttöönottostrategiat
- Tulevaisuuden vaatimuksiin varautuminen uusia laitteistoja ja mallirakenteita varten

**Oppimistavoitteet:**
- Hallita järjestelmällinen kehyksen valinta vaatimusten ja rajoitteiden perusteella
- Toteuttaa tuotantotason reunatekoälyputkia kattavalla valvonnalla
- Suunnitella mukautuvia työnkulkuja, jotka kehittyvät uusien teknologioiden ja vaatimusten mukana

---

## [Osio 7: Qualcomm QNN -optimointipaketti](./07.QualcommQNN.md)

### 🎯 Yleiskatsaus
Kattava katsaus Qualcomm QNN:ään (Qualcomm Neural Network), yhtenäiseen tekoälyn päättelykehykseen, joka hyödyntää Qualcommin heterogeenistä laskenta-arkkitehtuuria, mukaan lukien Hexagon NPU, Adreno GPU ja Kryo CPU, parhaan suorituskyvyn ja energiatehokkuuden saavuttamiseksi mobiili- ja reunalaitteissa.

**Keskeiset aiheet:**
- Heterogeeninen laskenta, jossa NPU:hun, GPU:hun ja CPU:hun pääsee yhtenäisesti
- Snapdragon-alustojen laitteistotietoinen optimointi älykkäällä työkuormien jakelulla
- Edistyneet kvantisointitekniikat (INT8, INT16 ja sekatarkkuus) mobiilikäyttöön
- Virrankulutukseltaan tehokas päättely akkukäyttöisille laitteille ja reaaliaikaisiin sovelluksiin

**Oppimistavoitteet:**
- Hallita Qualcommin laitteistokiihdytys mobiilitekoälyn käyttöönotossa
- Toteuttaa reunalaskentaan energiatehokkaita optimointistrategioita
- Ottaa tuotantokäyttöön valmiita malleja koko Qualcommin ekosysteemissä optimaalisella suorituskyvyllä

---

## 🎯 Luvun oppimistavoitteet

Tämän kattavan luvun suoritettuaan lukija saavuttaa seuraavat valmiudet:

### **Tekninen osaaminen**
- Syvällinen ymmärrys kvantisoinnin tarkkuusrajoista ja käytännön sovelluksista
- Käytännön kokemus useista optimointikehyksistä
- Tuotantokäyttöönoton taidot reunalaskentaympäristöissä

### **Strateginen ymmärrys**
- Kyky valita laitteistotietoisia optimointimenetelmiä
- Perusteltu päätöksenteko suorituskyvyn kompromisseista
- Yrityskäyttöön sopivat käyttöönotto- ja valvontastrategiat

### **Suorituskyvyn vertailuarvot**

| Kehys | Kvantisointi | Muistinkulutus | Nopeuden parannus | Käyttötapaus |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~~4 Gt | 2–3x | Alustojen välinen käyttöönotto |
| Olive | INT4 | 60–75 %:n vähennys | 2–6x | Yritystyönkulut |
| OpenVINO | INT8/INT4 | 50–75 %:n vähennys | 2–5x | Intel-laitteiston optimointi |
| QNN | INT8/INT4 | 50–80 %:n vähennys | 5–15x | Qualcomm-mobiililaitteet/reunalaitteet |
| MLX | 4-bittinen | ~~4 Gt | 2–4x | Apple Siliconin optimointi |

## 🚀 Seuraavat vaiheet ja edistyneet sovellukset

- [Valinnainen harjoitus: Suorita kvantisoituja kielimalleja NXP FRDM-i.MX95 -laitteella](./examples/frdm-imx95/README.md)
  Suorita kvantisoitu GGUF-malli ARM64-suorittimella llama.cpp:n avulla ja kokeile
  erillistä ONNX-vertailutestiä CPU- ja Neutron-palveluntarjoajan asetuksilla.

Tämä luku tarjoaa kattavan perustan seuraaville:
- Mukautettujen mallien kehittäminen tiettyjä toimialoja varten
- Reunatekoälyn optimoinnin tutkimus
- Kaupallisten tekoälysovellusten kehittäminen
- Laajamittaiset yritysten reunatekoälyn käyttöönotot

Näiden seitsemän osion tarjoama tietämys muodostaa kattavan työkalupakin nopeasti kehittyvässä reunatekoälyn mallien optimoinnin ja käyttöönoton ympäristössä.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->