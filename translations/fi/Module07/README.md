# Luku 07: EdgeAI-esimerkit

Edge AI tarkoittaa tekoälyn ja reunalaskennan yhdistymistä, mikä mahdollistaa älykkään käsittelyn suoraan laitteissa ilman pilviyhteyttä. Tässä luvussa esitellään viisi erilaista EdgeAI-toteutusta eri alustoilla ja ohjelmistokehyksillä sekä näytetään reunalla suoritettavien tekoälymallien monipuolisuus ja tehokkuus.

## 1. EdgeAI NVIDIA Jetson Orin Nanossa

NVIDIA Jetson Orin Nano on merkittävä läpimurto helposti saatavilla olevassa reunalaskennassa: se tarjoaa jopa 67 TOPS:n tekoälytehon luottokortin kokoisessa kompaktissa muodossa. Tämä tehokas edge AI -alusta tuo generatiivisen tekoälyn kehityksen kaikkien ulottuville – harrastajille, opiskelijoille ja ammattikehittäjille.

### Tärkeimmät ominaisuudet
- Tarjoaa jopa 67 TOPS:n tekoälytehon – 1,7-kertaisen parannuksen edeltäjäänsä verrattuna
- 1024 CUDA-ydintä ja jopa 32 Tensor-ydintä tekoälyn käsittelyyn
- 6-ytiminen Arm Cortex-A78AE v8.2 64-bittinen suoritin, jonka enimmäistaajuus on 1,5 GHz
- Hinta on vain $249, mikä tarjoaa kehittäjille, opiskelijoille ja tekijöille edullisimman ja helpoimmin saatavilla olevan alustan

### Sovellukset
Jetson Orin Nano soveltuu erinomaisesti nykyaikaisten generatiivisten tekoälymallien, kuten vision transformer -mallien, suurten kielimallien ja näkö-kielimallien suorittamiseen. Se on suunniteltu erityisesti GenAI-käyttötapauksiin, ja nyt useita LLM-malleja voi suorittaa kämmenlaitteella. Suosittuja käyttökohteita ovat tekoälypohjainen robotiikka, älydroonit, älykkäät kamerat ja autonomiset reunalaitteet.

**Lue lisää**: [NVIDIA Jetson Orin Nano SuperComputer: EdgeAI:n seuraava suuri edistysaskel](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI mobiilisovelluksissa .NET MAUIlla ja ONNX Runtime GenAIlla

Tämä ratkaisu havainnollistaa generatiivisen tekoälyn ja suurten kielimallien integrointia (LLM-mallit) monialustaisiin mobiilisovelluksiin .NET MAUIn (Multi-platform App UI -käyttöliittymän) ja ONNX Runtime GenAIn avulla. Tällä lähestymistavalla .NET-kehittäjät voivat rakentaa kehittyneitä tekoälypohjaisia mobiilisovelluksia, jotka toimivat natiivisti Android- ja iOS-laitteissa.

### Tärkeimmät ominaisuudet
- Perustuu .NET MAUI -ohjelmistokehykseen, joka tarjoaa yhden koodikannan sekä Android- että iOS-sovelluksille
- ONNX Runtime GenAI -integrointi mahdollistaa generatiivisten tekoälymallien suorittamisen suoraan mobiililaitteissa
- Tukee mobiililaitteille sovitettuja erilaisia laitteistokiihdyttimiä, kuten suoritinta, grafiikkasuoritinta ja erikoistuneita mobiililaitteiden tekoälyprosessoreita
- Alustakohtaiset optimoinnit, kuten iOS:n CoreML ja Androidin NNAPI, ONNX Runtimen kautta
- Toteuttaa generatiivisen tekoälyn koko käsittelyketjun, mukaan lukien esikäsittelyn ja jälkikäsittelyn, päättelyn, logits-käsittelyn, haun ja näytteenoton sekä KV-välimuistin hallinnan

### Kehityksen edut
.NET MAUI -lähestymistavan ansiosta kehittäjät voivat hyödyntää aiempaa C# - ja .NET-osaamistaan rakentaessaan monialustaisia tekoälysovelluksia. ONNX Runtime GenAI -ohjelmistokehys tukee useita mallirakenteita, kuten Llamaa, Mistralia, Phiä ja Gemmaa sekä monia muita. Optimoidut ARM64-ytimet nopeuttavat INT4-kvantisointiin perustuvaa matriisikertolaskua ja takaavat tehokkaan suorituskyvyn mobiililaitteissa säilyttäen samalla tutun .NET-kehityskokemuksen.

### Käyttötapaukset
Tämä ratkaisu sopii kehittäjille, jotka haluavat rakentaa .NET-teknologioita hyödyntäviä tekoälypohjaisia mobiilisovelluksia, kuten älykkäitä chatbotteja, kuvantunnistussovelluksia, käännöstyökaluja ja yksilöllisiä suosittelujärjestelmiä. Ne toimivat kokonaan laitteessa, mikä parantaa tietosuojaa ja mahdollistaa käytön ilman verkkoyhteyttä.

**Lue lisää**: [.NET MAUI ONNX Runtime GenAI -esimerkki](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI Azuren Small Language Models Enginellä

Microsoftin Azure-pohjainen EdgeAI-ratkaisu keskittyy pienten kielimallien käyttöönottoon (SLM-mallit) tehokkaasti pilven ja reunan yhdistävissä hybridipohjaisissa ympäristöissä. Tämä lähestymistapa kuroa umpeen pilvipohjaisten tekoälypalvelujen ja reunakäyttöönoton vaatimusten välistä kuilua.

### Arkkitehtuurin edut
- Saumaton integrointi Azure AI -palveluihin
- Suorita SLM-/ja LLM-malleja sekä multimodaalisia malleja laitteessa ja pilvessä ONNX Runtimen avulla
- Optimoitu yritystason käyttöönottoon
- Tuki jatkuville mallipäivityksille ja hallinnalle

### Käyttötapaukset
Azure EdgeAI -toteutus soveltuu erinomaisesti tilanteisiin, joissa tarvitaan yritystason tekoälyn käyttöönottoa ja pilvipohjaista hallintaa. Tällaisia käyttötapauksia ovat älykäs asiakirjojen käsittely, reaaliaikainen analytiikka ja hybridit tekoälyn työnkulut, joissa hyödynnetään sekä pilvi- että reunalaskennan resursseja.

**Lue lisää**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI Windows ML:llä](./windowdeveloper.md)

Windows ML on Microsoftin huippuluokan suorituskykyiseen laitteessa tapahtuvaan mallipäättelyyn ja yksinkertaistettuun käyttöönottoon optimoitu suoritusympäristö, joka toimii Windows AI Foundryn perustana. Tämän alustan avulla kehittäjät voivat luoda tekoälypohjaisia Windows-sovelluksia, jotka hyödyntävät tietokoneen koko laitteistovalikoimaa.

### Alustan ominaisuudet
- Toimii kaikissa Windows 11 -tietokoneissa, joissa on versio 24H2 (koontiversio 26100) tai uudempi
- Toimii kaikissa x64- ja ARM64-tietokonelaitteissa, myös tietokoneissa, joissa ei ole NPU:ta tai GPU:ta
- Kehittäjät voivat käyttää omia mallejaan ja ottaa ne tehokkaasti käyttöön koko piikumppanien ekosysteemissä, johon kuuluvat AMD, Intel, NVIDIA ja Qualcomm, ja joka kattaa suorittimet, grafiikkasuorittimet ja NPU:t
- Infrastruktuurin ohjelmointirajapintojen ansiosta kehittäjien ei enää tarvitse luoda sovelluksestaan useita koontiversioita eri piirien kohdentamista varten

### Kehittäjien edut
Windows ML abstrahoi laitteiston ja suorituspalveluntarjoajat, joten voit keskittyä koodin kirjoittamiseen. Lisäksi Windows ML päivittyy automaattisesti tukemaan uusimpia NPU:ita, GPU:ita ja suorittimia heti niiden tullessa saataville. Alusta tarjoaa yhtenäisen tekoälyn kehitysympäristön Windows-laitteiden monimuotoisessa ekosysteemissä.

**Lue lisää**: 
- [Windows ML:n yleiskatsaus](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Windows EdgeAI -kehitysopas](./windowdeveloper.md) - Kattava opas Windowsin Edge AI -kehitykseen

## [5. EdgeAI Foundry Local -sovelluksilla](./foundrylocal.md)

Foundry Localin avulla Windows- ja Mac-kehittäjät voivat rakentaa hakuavusteisen generoinnin (RAG) sovelluksia hyödyntämällä paikallisia resursseja .NETissä. Siinä yhdistyvät paikalliset kielimallit ja semanttisen haun ominaisuudet. Tämä lähestymistapa tarjoaa tietosuojaa painottavia tekoälyratkaisuja, jotka toimivat kokonaan paikallisessa infrastruktuurissa.

### Tekninen arkkitehtuuri
- Yhdistää Phi-kielimallin, paikalliset upotukset ja Semantic Kernelin RAG-käyttötapauksen toteuttamiseksi
- Käyttää upotuksia vektoreina (taulukot) liukulukuarvoja, jotka kuvaavat sisältöä ja sen semanttista merkitystä
- Semantic Kernel toimii pääorkestroijana ja yhdistää Phin ja Smart Componentsin saumattomaksi RAG-käsittelyputkeksi
- Tuki paikallisille vektoritietokannoille, kuten SQLitelle ja Qdrantille

### Toteutuksen edut
RAG eli hakuavusteinen generointi on vain hienompi tapa sanoa: ”etsi jotakin tietoa ja lisää se kehotteeseen”. Tämä paikallinen toteutus varmistaa tietosuojan ja tuottaa samalla älykkäitä vastauksia, jotka perustuvat mukautettuihin tietokantoihin. Lähestymistapa on erityisen arvokas yrityskäytössä, jossa edellytetään tietojen hallintaa omassa ympäristössä ja mahdollisuutta toimia ilman verkkoyhteyttä.

**Lue lisää**: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Localin RAG-esimerkit](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local tarjoaa ONNX Runtimen käyttämän OpenAI-yhteensopivan REST-palvelimen mallien paikalliseen suorittamiseen Windowsissa. Alla on lyhyt, tarkistettu yhteenveto; katso kaikki yksityiskohdat virallisista ohjeista.

- Aloitus: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arkkitehtuuri: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Komentorivityökalun viite: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Koko Windows-opas tässä repositoriossa: [foundrylocal.md](./foundrylocal.md)

Asennus tai päivitys Windowsissa (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Tutustu komentorivityökalun luokkiin:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Suorita malli ja selvitä dynaaminen päätepiste:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Windows Foundry Localin version 2.5.0 esimerkissä `qwen3-0.6b` on komentorivityökalun alias. Mallien ja muunnelmien saatavuus voi riippua kohdelaitteesta; katso [Foundry Local -oppaasta](./foundrylocal.md) luettelon tiedot.

Nopea REST-tarkistus mallien luettelemiseksi (korvaa PORT tilan tulosteella):
```cmd
curl -s http://localhost:PORT/v1/models
```

Vinkkejä:
- SDK-integrointi: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Käytä omaa malliasi (koonti): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Windowsin EdgeAI-kehitysresurssit

Erityisesti Windows-alustalle sovelluskehitystä tekeville olemme luoneet kattavan oppaan, joka käsittelee koko Windows EdgeAI -ekosysteemiä. Resurssi sisältää yksityiskohtaista tietoa Windows AI Foundrysta, mukaan lukien ohjelmointirajapinnat, työkalut ja parhaat käytännöt EdgeAI-kehitykseen Windowsissa.

### Windows AI Foundry -alusta
Windows AI Foundry -alusta tarjoaa kattavan työkalujen ja ohjelmointirajapintojen valikoiman, joka on suunniteltu erityisesti Edge AI -kehitykseen Windows-laitteissa. Se sisältää erityisen tuen NPU-kiihdytteisille laitteille, Windows ML -integroinnin ja alustakohtaiset optimointitekniikat.

**Kattava opas**: [Windows EdgeAI -kehitysopas](./windowdeveloper.md)

Tämä opas käsittelee seuraavia aiheita:
- Windows AI Foundry -alustan yleiskatsaus ja osat
- Phi Silica -ohjelmointirajapinta tehokkaaseen päättelyyn NPU-laitteistolla
- Konenäön ohjelmointirajapinnat kuvankäsittelyyn ja OCR-tekstintunnistukseen
- Windows ML -suoritusympäristön integrointi ja optimointi
- Foundry Local CLI paikalliseen kehitykseen ja testaukseen
- Windows-laitteiden laitteisto-optimoinnin strategiat
- Käytännön toteutusesimerkit ja parhaat käytännöt

### [AI Toolkit Edge AI -kehitykseen](./aitoolkit.md)
Visual Studio Codea käyttäville kehittäjille AI Toolkit -laajennus tarjoaa kattavan kehitysympäristön, joka on suunniteltu erityisesti Edge AI -sovellusten rakentamiseen, testaamiseen ja käyttöönottoon. Tämä työkalupakki sujuvoittaa koko Edge AI -kehitystyönkulkua VS Codessa.

**Kehitysopas**: [AI Toolkit Edge AI -kehitykseen](./aitoolkit.md)

AI Toolkit -opas käsittelee seuraavia aiheita:
- Mallien etsiminen ja valinta reunakäyttöönottoa varten
- Paikallisen testauksen ja optimoinnin työnkulut
- ONNX- ja Ollama-integrointi reunamalleille
- Mallien muuntamis- ja kvantisointitekniikat
- Agenttien kehittäminen reunakäyttöön
- Suorituskyvyn arviointi ja seuranta
- Käyttöönoton valmistelu ja parhaat käytännöt

## Yhteenveto

Nämä viisi EdgeAI-toteutusta osoittavat, kuinka kypsiä ja monipuolisia reunalaskennan tekoälyratkaisut ovat nykyään. Jetson Orin Nanon kaltaisista laitteistokiihdytteisistä reunalaitteista ohjelmistokehyksiin, kuten ONNX Runtime GenAI ja Windows ML, kehittäjillä on ennennäkemättömän paljon vaihtoehtoja älykkäiden sovellusten käyttöönottoon reunalla. 

Kaikkia näitä alustoja yhdistää tekoälyominaisuuksien tuominen kaikkien ulottuville. Näin kehittynyt koneoppiminen on eritasoisten kehittäjien saatavilla erilaisiin käyttötapauksiin. Rakennatpa sitten mobiilisovelluksia, työpöytäohjelmistoja tai sulautettuja järjestelmiä, nämä EdgeAI-ratkaisut tarjoavat perustan seuraavan sukupolven älykkäille sovelluksille, jotka toimivat tehokkaasti ja yksityisyyttä kunnioittaen reunalla.

Kukin alusta tarjoaa omat etunsa: Jetson Orin Nano laitteistokiihdytteiseen reunalaskentaan, ONNX Runtime GenAI monialustaiseen mobiilikehitykseen, Azure EdgeAI yrityskäyttöön tarkoitettuun pilven ja reunan integrointiin, Windows ML natiivien Windows-sovellusten kehitykseen ja Foundry Local tietosuojaa painottaviin RAG-toteutuksiin. Yhdessä ne muodostavat kattavan EdgeAI-kehitysekosysteemin.

[Seuraavaksi: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->