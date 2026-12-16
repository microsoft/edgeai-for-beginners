# WebGPU + ONNX Runtime -esittely

Tässä esittelyssä näytetään, miten tekoälymalleja voidaan käyttää suoraan selaimessa WebGPU-laitteistokiihdytyksen ja ONNX Runtime Webin avulla.

## Mitä esittelyssä näytetään

- **Selainpohjainen tekoäly**: Suorita mallit kokonaan selaimessa
- **WebGPU-kiihdytys**: Laitteistokiihdytetty päättely, kun se on käytettävissä
- **Yksityisyys etusijalla**: Tietoja ei lähetetä laitteesi ulkopuolelle
- **Ei asennusta**: Toimii kaikissa yhteensopivissa selaimissa
- **Joustava vararatkaisu**: Siirtyy käyttämään suoritinta, jos WebGPU ei ole käytettävissä

## Vaatimukset

**Selainyhteensopivuus:**
- Chrome/Edge 113+ ja WebGPU käytössä
- Tarkista WebGPU-tila: `chrome://gpu`
- Ota WebGPU käyttöön: `chrome://flags/#enable-unsafe-webgpu`

## Esittelyn suorittaminen

### Vaihtoehto 1: paikallinen palvelin (Suositeltu)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Vaihtoehto 2: VS Coden Live Server

1. Asenna VS Codeen Live Server -laajennus
2. Napsauta hiiren oikealla painikkeella `index.html` → ”Avaa Live Serverillä”
3. Esittely avautuu automaattisesti selaimessa

## Mitä näet

1. **WebGPU-tunnistus**: Tarkistaa selaimen yhteensopivuuden
2. **Mallin lataaminen**: Lataa ja alustaa MNIST-luokittimen
3. **Päättelyn suorittaminen**: Suorittaa ennusteen esimerkkidatalla
4. **Suorituskykymittarit**: Näyttää latausajan ja päättelynopeuden
5. **Tulosten näyttäminen**: Ennusteen varmuus ja raakamuotoiset tulokset

## Odotettu suorituskyky

| Suorituksen tarjoaja | Mallin lataus | Päättely | Huomautukset |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 s | ~10–50 ms | Laitteistokiihdytetty |
| **Suoritin (WASM)** | ~2–5 s | ~50–200 ms | Ohjelmistopohjainen vararatkaisu |

## Vianmääritys

**WebGPU ei ole käytettävissä:**
- Päivitä Chromeen/Edge 113+
- Ota WebGPU käyttöön kohdassa `chrome://flags`
- Tarkista, että näytönohjaimen ajurit ovat ajan tasalla
- Esittely siirtyy automaattisesti käyttämään suoritinta

**Latausvirheet:**
- Varmista, että tarjoat sivua HTTP:n kautta (ei file:-protokollan kautta//)
- Tarkista verkkoyhteys mallin lataamista varten
- Varmista, ettei CORS estä ONNX-mallin lataamista

**Suorituskykyongelmat:**
- WebGPU nopeuttaa suoritusta merkittävästi suorittimeen verrattuna
- Ensimmäinen suoritus voi olla hitaampi mallin lataamisen vuoksi
- Seuraavilla kerroilla käytetään selaimen välimuistia

## Integrointi Foundry Localin kanssa

Tämä WebGPU-esittely täydentää Foundry Localia näyttämällä:

- **Päättely asiakkaan puolella** parhaan yksityisyyden takaamiseksi
- **Offline-ominaisuudet** kun internetyhteyttä ei ole käytettävissä  
- **Reunalaskennan käyttöönotto** resursseiltaan rajallisissa ympäristöissä
- **Hybriditoteutukset** yhdistävät paikallisen ja palvelimella tapahtuvan päättelyn

Tuotantosovelluksissa kannattaa harkita seuraavaa:
- Käytä Foundry Localia palvelinpuolen päättelyyn
- Käytä WebGPU:ta asiakaspuolen esikäsittelyyn/jälkikäsittelyyn
- Toteuta älykäs reititys paikallisen ja/etäpäättelyn välillä

## Tekniset tiedot

**Käytetty malli:**
- MNIST-numeroluokitin (ONNX-muoto)
- Syöte: 28 × 28 pikselin harmaasävykuvat
- Tuloste: 10 luokan todennäköisyysjakauma
- Koko: ~500 kt (nopea lataus)

**ONNX Runtime Web:**
- WebGPU-suorituksen tarjoaja GPU-kiihdytystä varten
- WASM-suorituksen tarjoaja suoritinvararatkaisua varten
- Automaattinen optimointi ja laskentakaavion optimointi

**Selainrajapinnat:**
- WebGPU laitteiston käyttöön
- Web Workers taustakäsittelyyn (tuleva parannus)
- WebAssembly tehokkaaseen laskentaan

## Seuraavat vaiheet

- Kokeile omia ONNX-malleja
- Toteuta kuvien lataus ja luokittelu
- Lisää suoratoistopäättely suuremmille malleille
- Integroi kamera/ja mikrofonin syöte

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->