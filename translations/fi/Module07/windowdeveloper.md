# Windowsin Edge AI -kehitysopas

## Johdanto

Tervetuloa tutustumaan Windowsin Edge AI -kehitykseen. Tämä kattava opas auttaa sinua rakentamaan älykkäitä sovelluksia, jotka hyödyntävät laitteessa suoritettavan tekoälyn tehoa Microsoftin Windows AI Foundry -alustalla. Opas on suunniteltu erityisesti Windows-kehittäjille, jotka haluavat integroida sovelluksiinsa edistyneitä Edge AI -ominaisuuksia ja hyödyntää Windows-laitteiston kiihdytysominaisuuksia monipuolisesti.

### Windowsin tekoälyn edut

Windows AI Foundry on yhtenäinen, luotettava ja turvallinen alusta, joka tukee tekoälykehityksen koko elinkaarta mallin valinnasta ja hienosäädöstä optimointiin ja käyttöönottoon CPU-, GPU-, NPU- ja hybridipilviarkkitehtuureissa. Alusta tuo tekoälykehityksen laajemman käyttäjäkunnan ulottuville tarjoamalla seuraavat ominaisuudet:

- **Laitteistoabstraktio**: Sujuva käyttöönotto AMD:n, Intelin, NVIDIAn ja Qualcommin piireillä
- **Laitteessa suoritettava tekoäly**: Yksityisyyttä suojaava tekoäly, joka toimii kokonaan paikallisella laitteistolla
- **Optimoitu suorituskyky**: Windows-laitteistokokoonpanoille valmiiksi optimoidut mallit
- **Valmis yrityskäyttöön**: Tuotantokäyttöön soveltuvat tietoturva- ja vaatimustenmukaisuusominaisuudet

### Windows ML 
Windows Machine Learning (ML) mahdollistaa C#, C++- ja Python-kehittäjille ONNX-tekoälymallien paikallisen suorittamisen Windows-tietokoneilla ONNX Runtimen avulla ja hallitsee automaattisesti eri laitteistojen suorituspalveluita (CPU:t, GPU:t ja NPU:t). [ONNX Runtimea](https://onnxruntime.ai/docs/) voidaan käyttää PyTorchin, Tensorflown/Kerasin, TLFliten, scikit-learnin ja muiden kehysten mallien kanssa.


![WindowsML: kaavio, jossa ONNX-malli kulkee Windows ML:n kautta NPU:ille, GPU:ille ja CPU:ille.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML tarjoaa yhteisen, koko Windowsin käytettävissä olevan ONNX Runtime -kopion sekä mahdollisuuden ladata suorituspalveluita dynaamisesti (EP:t).

### Miksi valita Windows Edge AI -kehitykseen?

**Kattava laitteistotuki**
Windows ML optimoi laitteiston käytön automaattisesti koko Windows-ekosysteemissä ja varmistaa, että tekoälysovellukset toimivat mahdollisimman tehokkaasti taustalla olevasta piiriarkkitehtuurista riippumatta.

**Integroitu tekoälyn suoritusaikaympäristö**
Sisäänrakennettu Windows ML -päättelymoottori poistaa monimutkaisten määritysten tarpeen, jolloin kehittäjät voivat keskittyä infrastruktuurin sijaan sovelluslogiikkaan.

**Copilot+ PC -optimointi**
Erityisesti seuraavan sukupolven Windows-laitteille suunnitellut rajapinnat hyödyntävät erillisiä neuroverkkoprosessoreita (NPU:t) ja tarjoavat erinomaisen suorituskyvyn suhteessa virrankulutukseen.

**Kehittäjäekosysteemi**
Monipuoliset työkalut, kuten Visual Studio -integraatio, kattava dokumentaatio ja kehitystyötä nopeuttavat esimerkkisovellukset.

## Oppimistavoitteet

Kun käyt läpi tämän Windowsin Edge AI -kehitysoppaan, hallitset keskeiset taidot tuotantovalmiiden tekoälysovellusten rakentamiseen Windows-alustalle.

### Tekniset ydinosaamisalueet

**Windows AI Foundryn hallinta**
- Ymmärrä Windows AI Foundry -alustan arkkitehtuuri ja komponentit
- Hallitse tekoälykehityksen koko elinkaari Windows-ekosysteemissä
- Toteuta laitteessa suoritettavissa tekoälysovelluksissa tietoturvan parhaat käytännöt
- Optimoi sovellukset erilaisille Windows-laitteistokokoonpanoille

**Rajapintaintegraatioiden osaaminen**
- Hallitse Windows AI -rajapinnat teksti-, kuva- ja multimodaalisille sovelluksille
- Toteuta Phi Silica -kielimallin integraatio tekstin tuottamista ja päättelyä varten
- Ota käyttöön konenäköominaisuuksia sisäänrakennettujen kuvankäsittelyrajapintojen avulla
- Mukauta esikoulutettuja malleja LoRA (Low-Rank Adaptation) -tekniikoilla

**Foundry Localin toteutus**
- Selaa, arvioi ja ota käyttöön avoimen lähdekoodin kielimalleja Foundry Local CLI:n avulla
- Ymmärrä mallien optimointi ja kvantisointi paikallista käyttöönottoa varten
- Toteuta tekoälyominaisuuksia, jotka toimivat ilman internetyhteyttä
- Hallitse mallien elinkaarta ja päivityksiä tuotantoympäristöissä

**Windows ML:n käyttöönotto**
- Tuo omia ONNX-malleja Windows-sovelluksiin Windows ML:n avulla
- Hyödynnä automaattista laitteistokiihdytystä CPU-, GPU- ja NPU-arkkitehtuureissa
- Toteuta reaaliaikainen päättely resursseja optimaalisesti hyödyntäen
- Suunnittele skaalautuvia tekoälysovelluksia erilaisille Windows-laiteluokille

### Sovelluskehitystaidot

**Monialustainen Windows-kehitys**
- Rakenna tekoälyä hyödyntäviä sovelluksia .NET MAUIlla laajaa Windows-käyttöönottoa varten
- Integroi tekoälyominaisuuksia Win32-, UWP- ja progressiivisiin verkkosovelluksiin
- Toteuta mukautuvia käyttöliittymiä, jotka reagoivat tekoälykäsittelyn tilaan
- Käsittele asynkronisia tekoälytoimintoja hyviä käyttökokemuskäytäntöjä noudattaen

**Suorituskyvyn optimointi**
- Profiloi ja optimoi tekoälypäättelyn suorituskykyä eri laitteistokokoonpanoissa
- Toteuta tehokas muistinhallinta suurille kielimalleille
- Suunnittele sovellukset mukautumaan käytettävissä olevan laitteiston rajoituksiin hallitusti
- Hyödynnä välimuististrategioita usein käytetyissä tekoälytoiminnoissa

**Tuotantovalmius**
- Toteuta kattava virheenkäsittely ja varamekanismit
- Suunnittele tekoälysovellusten suorituskyvyn telemetria ja seuranta
- Sovella tietoturvan parhaita käytäntöjä tekoälymallien paikallisessa tallennuksessa ja suorituksessa
- Suunnittele yritys- ja kuluttajasovellusten käyttöönottostrategiat

### Liiketoiminnallinen ja strateginen ymmärrys

**Tekoälysovellusten arkkitehtuuri**
- Suunnittele hybridiarkkitehtuureja, jotka tasapainottavat paikallista ja pilvessä tapahtuvaa tekoälykäsittelyä
- Arvioi mallin koon, tarkkuuden ja päättelynopeuden välisiä kompromisseja
- Suunnittele tiedonkulun arkkitehtuureja, jotka suojaavat yksityisyyttä ja mahdollistavat älykkäät toiminnot
- Toteuta kustannustehokkaita tekoälyratkaisuja, jotka skaalautuvat käyttäjien tarpeiden mukaan

**Markkina-asemointi**
- Ymmärrä natiivien Windows-tekoälysovellusten kilpailuedut
- Tunnista käyttötapaukset, joissa laitteessa suoritettava tekoäly tarjoaa paremman käyttökokemuksen
- Kehitä tekoälyllä tehostettujen Windows-sovellusten markkinoilletulostrategioita
- Asemoi sovellukset hyödyntämään Windows-ekosysteemin etuja

## Windows App SDK:n tekoälyesimerkit

Windows App SDK tarjoaa kattavia esimerkkejä tekoälyn integroinnista useisiin kehyksiin ja käyttöönottoskenaarioihin. Esimerkit ovat tärkeitä lähteitä Windowsin tekoälykehityksen toimintamallien ymmärtämiseen.

### Windows AI Foundry -esimerkit

| Esimerkki | Kehys | Painopiste | Keskeiset ominaisuudet |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Windows AI -rajapintojen integrointi | Täydellinen WinUI-sovellus, joka esittelee Windows AI -rajapintoja, ARM64-optimointia ja paketoitua käyttöönottoa |

**Keskeiset teknologiat:**
- Windows AI -rajapinnat
- WinUI 3 -kehys
- ARM64-alustan optimointi
- Copilot+ PC -yhteensopivuus
- Paketoidun sovelluksen käyttöönotto

**Edellytykset:**
- Windows 11; Copilot+ PC on suositeltava
- Visual Studio 2022
- ARM64-koontikokoonpano
- Windows App SDK 1.8.1 tai uudempi

### Windows ML -esimerkit

#### C++-esimerkit

| Esimerkki | Tyyppi | Painopiste | Keskeiset ominaisuudet |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolisovellus | Windows ML:n perusteet | EP:iden tunnistus, komentorivivalinnat, mallin kääntäminen |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolisovellus | Kehykseen perustuva käyttöönotto | Jaettu suoritusaikaympäristö, pienempi käyttöönottokoko |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolisovellus | Itsenäinen käyttöönotto | Itsenäinen käyttöönotto ilman suoritusaikaympäristön riippuvuuksia |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Kirjaston käyttö | WindowsML jaetussa kirjastossa, muistinhallinta |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demo | ResNet-opas | Mallin muuntaminen, EP:n kääntäminen, Build 2025 -opas |

#### C# -esimerkit

**Konsolisovellukset**

| Esimerkki | Tyyppi | Painopiste | Keskeiset ominaisuudet |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Konsolisovellus | C# -perusintegraatio | Jaetun apukoodin käyttö, komentorivikäyttöliittymä |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demo | ResNet-opas | Mallin muuntaminen, EP:n kääntäminen, Build 2025 -opas |

**Graafiset sovellukset**

| Esimerkki | Kehys | Painopiste | Keskeiset ominaisuudet |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Työpöydän graafinen käyttöliittymä | Kuvien luokittelu WPF-käyttöliittymällä |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Perinteinen graafinen käyttöliittymä | Kuvien luokittelu Windows Formsilla |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Moderni graafinen käyttöliittymä | Kuvien luokittelu WinUI 3 -käyttöliittymällä |

#### Python-esimerkit

| Esimerkki | Kieli | Painopiste | Keskeiset ominaisuudet |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Kuvien luokittelu | WinML:n Python-sidokset, kuvien eräkäsittely |

### Esimerkkien edellytykset

**Järjestelmävaatimukset:**
- Windows 11 -tietokone, jossa on versio 24H2 (koontiversio 26100) tai uudempi
- Visual Studio 2022, jossa on C++- ja .NET-työkuormat
- Windows App SDK 1.8.1 tai uudempi
- Python 3.10–3.13 Python-esimerkkejä varten x64- ja ARM64-laitteissa

**Windows AI Foundry -kohtaiset vaatimukset:**
- Copilot+ PC:tä suositellaan parhaan suorituskyvyn saavuttamiseksi
- ARM64-koontikokoonpano Windows AI -esimerkkejä varten
- Paketin identiteetti vaaditaan (paketoimattomia sovelluksia ei enää tueta)

### Esimerkkien yleinen työnkulku

Useimmat Windows ML -esimerkit noudattavat tätä vakiomallia:

1. **Alusta ympäristö** - Luo ONNX Runtime -ympäristö
2. **Rekisteröi suorituspalvelut** - Tunnista ja rekisteröi käytettävissä olevat laitteistokiihdyttimet (CPU, GPU, NPU)
3. **Lataa malli** - Lataa ONNX-malli ja käännä se tarvittaessa kohdelaitteistolle
4. **Esikäsittele syöte** - Muunna kuvat/data mallin syötemuotoon
5. **Suorita päättely** - Suorita malli ja hae ennusteet
6. **Käsittele tulokset** - Sovella softmax-funktiota ja näytä parhaat ennusteet

### Käytetyt mallitiedostot

| Malli | Käyttötarkoitus | Sisältyy | Huomautukset |
|-------|---------|----------|-------|
| SqueezeNet | Kevyt kuvien luokittelu | ✅ Sisältyy | Esikoulutettu, käyttövalmis |
| ResNet-50 | Erittäin tarkka kuvien luokittelu | ❌ Vaatii muuntamisen | Käytä [AI Toolkitia](https://code.visualstudio.com/docs/intelligentapps/modelconversion) muuntamiseen |

### Laitteistotuki

Kaikki esimerkit tunnistavat ja hyödyntävät käytettävissä olevan laitteiston automaattisesti:
- **CPU** - Yleinen tuki kaikissa Windows-laitteissa
- **GPU** - Käytettävissä olevan grafiikkalaitteiston automaattinen tunnistus ja optimointi
- **NPU** - Hyödyntää neuroverkkoprosessoreita tuetuissa laitteissa (Copilot+ PC:t)

## Windows AI Foundry -alustan komponentit

### 1. Windows AI -rajapinnat

Windows AI -rajapinnat tarjoavat käyttövalmiita tekoälyominaisuuksia, jotka perustuvat laitteessa suoritettaviin malleihin. Ne on optimoitu Copilot+ PC -laitteiden tehokkuutta ja suorituskykyä varten, ja ne vaativat vain vähän määrityksiä.

#### Keskeiset rajapintaluokat

**Phi Silica -kielimalli**
- Pieni mutta tehokas kielimalli tekstin tuottamiseen ja päättelyyn
- Optimoitu reaaliaikaiseen päättelyyn mahdollisimman pienellä virrankulutuksella
- Tuki mukautetulle hienosäädölle LoRA-tekniikoilla
- Integrointi Windowsin semanttiseen hakuun ja tiedonhakuun

**Konenäkörajapinnat**
- **Tekstintunnistus (OCR)**: Poimi tekstiä kuvista erittäin tarkasti
- **Kuvien superresoluutio**: Suurenna kuvia paikallisten tekoälymallien avulla
- **Kuvien segmentointi**: Tunnista ja erota tiettyjä kohteita kuvista
- **Kuvien kuvailu**: Luo yksityiskohtaisia tekstikuvauksia visuaalisesta sisällöstä
- **Kohteiden poisto**: Poista ei-toivottuja kohteita kuvista tekoälypohjaisella kuvan täydentämisellä

**Multimodaaliset ominaisuudet**
- **Kuvan ja kielen integrointi**: Yhdistä tekstin ja kuvien ymmärtäminen
- **Semanttinen haku**: Mahdollista luonnollisen kielen kyselyt multimediasisällöstä
- **Tiedonhaku**: Rakenna älykkäitä hakukokemuksia paikallisen datan avulla

### 2. Foundry Local

Foundry Local tarjoaa kehittäjille nopean pääsyn käyttövalmiisiin avoimen lähdekoodin kielimalleihin Windows-laitteistolla sekä mahdollisuuden selata, testata ja käyttää malleja ja ottaa niitä käyttöön paikallisissa sovelluksissa.

#### Foundry Local -esimerkkisovellukset

Seuraava [Foundry Local -tietovarasto](https://github.com/microsoft/Foundry-Local/tree/main/samples) sisältää kattavia esimerkkejä useille ohjelmointikielille ja kehyksille sekä esittelee erilaisia integraatiomalleja ja käyttötapauksia.

| Esimerkki | Kieli/Kehys | Painopiste | Keskeiset ominaisuudet |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG-toteutus | Semantic Kernel -integraatio, Qdrant-vektorivarasto, JINA-upotukset, dokumenttien sisäänotto, suoratoistava keskustelu |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Työpöydän keskustelusovellus | Monialustainen keskustelu, paikallisen/pilvimallin vaihto, OpenAI SDK -integraatio, reaaliaikainen suoratoisto |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Perusintegraatio | SDK:n yksinkertainen käyttö, mallin alustus, keskustelun perustoiminnot |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Perusintegraatio | Python SDK:n käyttö, suoratoistettavat vastaukset, OpenAI-yhteensopiva rajapinta |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Järjestelmäintegraatio | SDK:n matalan tason käyttö, asynkroniset toiminnot, reqwest-HTTP-asiakas |

#### Esimerkkiluokat käyttötapauksittain

**RAG (Retrieval-Augmented Generation)**
- **dotNET/rag**: Täydellinen RAG-toteutus, jossa käytetään Semantic Kerneliä, Qdrant-vektoritietokantaa ja JINA-upotuksia
- **Arkkitehtuuri**: Dokumenttien sisäänotto → Tekstin paloittelu → Vektoriupotukset → Samankaltaisuushaku → Kontekstitietoiset vastaukset
- **Teknologiat**: Microsoft.SemanticKernel, Qdrant.Client, BERT ONNX -upotukset, suoratoistavat keskusteluvastaukset

**Työpöytäsovellukset**
- **electron/foundry-chat**: Tuotantovalmis keskustelusovellus, jossa voi vaihtaa paikallisen/pilvimallin välillä
- **Ominaisuudet**: Mallinvalitsin, suoratoistettavat vastaukset, virheenkäsittely, monialustainen käyttöönotto
- **Arkkitehtuuri**: Electronin pääprosessi, IPC-viestintä, turvalliset esilatausskriptit

**SDK-integraatioesimerkit**
- **JavaScript (Node.js)**: Perustason vuorovaikutus mallin kanssa ja suoratoistettavat vastaukset
- **Python**: OpenAI-yhteensopivan rajapinnan käyttö asynkronisella suoratoistolla
- **Rust**: Matalan tason integraatio, jossa käytetään reqwestiä ja tokiota asynkronisiin toimintoihin

#### Foundry Local -esimerkkien edellytykset

**Järjestelmävaatimukset:**
- Windows 11, johon on asennettu Foundry Local
- Node.js v16+ JavaScriptia varten/Electron-esimerkit
- .NET 8.0+ C-esimerkkejä varten# esimerkit
- Python 3.10+ Python-esimerkkejä varten
- Rust 1.70+ Rust-esimerkkejä varten

**Asennus:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Esimerkkikohtainen määritys

**dotNET RAG -esimerkki:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Electron-keskusteluesimerkki:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Rust-esimerkit:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Tärkeimmät ominaisuudet

**Malliluettelo**
- Kattava kokoelma valmiiksi optimoituja avoimen lähdekoodin malleja
- Suorittimille, grafiikkasuorittimille ja NPU-yksiköille optimoidut mallit välitöntä käyttöönottoa varten
- Tuki suosituille malliperheille, kuten Llamalle, Mistralille ja Phille, sekä erikoistuneille toimialamalleille

**CLI-integrointi**
- Komentorivikäyttöliittymä mallien hallintaan ja käyttöönottoon
- Automatisoidut optimointi- ja kvantisointityönkulut
- Integrointi suosittuihin kehitysympäristöihin ja CI/CD-putket

**Paikallinen käyttöönotto**
- Täysin offline-toiminta ilman pilvipalveluriippuvuuksia
- Tuki mukautetuille mallimuodoille ja -määrityksille
- Tehokas mallien tarjoilu ja automaattinen laitteisto-optimointi

### 3. Windows ML

Windows ML toimii Windowsin keskeisenä tekoälyalustana ja integroituna päättelyajoympäristönä. Sen avulla kehittäjät voivat ottaa mukautettuja malleja tehokkaasti käyttöön Windows-laitteiden laajassa ekosysteemissä.

#### Arkkitehtuurin edut

**Yleinen laitteistotuki**
- Automaattinen optimointi AMD:n, Intelin, NVIDIAn ja Qualcommin piireille
- Suorittimen, grafiikkasuorittimen ja NPU:n suoritus sekä saumaton siirtyminen niiden välillä
- Laitteiston abstraktiokerros, joka poistaa alustakohtaisen optimointityön tarpeen

**Mallien joustavuus**
- ONNX-mallimuodon tuki ja automaattinen muunnos suosituista viitekehyksistä
- Mukautettujen mallien käyttöönotto tuotantotason suorituskyvyllä
- Integrointi olemassa oleviin Windows-sovellusarkkitehtuureihin

**Yritystason integrointi**
- Yhteensopivuus Windowsin tietoturva- ja vaatimustenmukaisuuskehysten kanssa
- Tuki yritysten käyttöönotto- ja hallintatyökaluille
- Integrointi Windows-laitteiden hallinta- ja valvontajärjestelmiin

## Kehityksen työnkulku

### Vaihe 1: Ympäristön määritys ja työkalujen asetukset

**Kehitysympäristön valmistelu**
1. Asenna Visual Studio 2022 ja C++- sekä .NET-työkuormat
2. Asenna Windows App SDK 1.8.1 tai uudempi
3. Määritä Windows AI Foundry CLI -työkalut
4. Asenna AI Toolkit -laajennus Visual Studio Codeen
5. Ota käyttöön suorituskyvyn profilointi- ja valvontatyökalut
6. Varmista ARM64-koontimääritys Copilot+ PC -optimointia varten

**Esimerkkivaraston määritys**
1. Kloonaa [Windows App SDK -esimerkkivarasto](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Siirry kohteeseen `Samples/WindowsAIFoundry/cs-winui` Windows AI API -esimerkkejä varten
3. Siirry kohteeseen `Samples/WindowsML` kattavia Windows ML -esimerkkejä varten
4. Tutustu [koontivaatimuksiin](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) kohdealustoillesi

**AI Dev Galleryyn tutustuminen**
- Tutustu esimerkkisovelluksiin ja viitetoteutuksiin
- Testaa Windows AI -rajapintoja vuorovaikutteisilla esittelyillä
- Tutustu lähdekoodin parhaisiin käytäntöihin ja malleihin
- Etsi käyttötapaukseesi sopivia esimerkkejä

### Vaihe 2: Mallin valinta ja integrointi

**Vaatimusten analysointi**
- Määrittele tekoälyominaisuuksien toiminnalliset vaatimukset
- Määritä suorituskyvyn rajoitteet ja optimointitavoitteet
- Arvioi tietosuoja- ja tietoturvavaatimukset
- Suunnittele käyttöönottoratkaisu ja skaalautumisstrategiat

**Mallien arviointi**
- Testaa avoimen lähdekoodin malleja käyttötapaukseesi Foundry Localin avulla
- Vertaa Windows AI -rajapintojen suorituskykyä mukautettujen mallien vaatimuksiin
- Arvioi mallin koon, tarkkuuden ja päättelynopeuden välisiä kompromisseja
- Prototyyppaa integrointitapoja valituilla malleilla

### Vaihe 3: Sovelluskehitys

**Ydinintegrointi**
- Toteuta Windows AI -rajapinnan integrointi ja asianmukainen virheenkäsittely
- Suunnittele käyttöliittymät, jotka tukevat tekoälyn käsittelytyönkulkuja
- Toteuta mallipäättelyn välimuisti- ja optimointistrategiat
- Lisää telemetria ja valvonta tekoälytoimintojen suorituskyvylle

**Testaus ja validointi**
- Testaa sovelluksia erilaisilla Windows-laitteistokokoonpanoilla
- Vahvista suorituskykymittarit erilaisissa kuormitusolosuhteissa
- Toteuta automatisoitu testaus tekoälytoimintojen luotettavuuden varmistamiseksi
- Testaa tekoälyä hyödyntävien ominaisuuksien käyttökokemusta

### Vaihe 4: Optimointi ja käyttöönotto

**Suorituskyvyn optimointi**
- Profiloi sovelluksen suorituskykyä eri kohdelaitteistokokoonpanoissa
- Optimoi muistinkäyttö ja mallien latausstrategiat
- Toteuta mukautuva toiminta käytettävissä olevien laitteistoresurssien mukaan
- Hienosäädä käyttökokemusta eri suorituskykytilanteisiin

**Tuotantokäyttöönotto**
- Paketoi sovellukset asianmukaisten tekoälymalliriippuvuuksien kanssa
- Toteuta mallien ja sovelluslogiikan päivitysmekanismit
- Määritä tuotantoympäristöjen valvonta ja analytiikka
- Suunnittele käyttöönoton vaiheistus yritys- ja kuluttajaympäristöihin

## Käytännön toteutusesimerkkejä

### Esimerkki 1: Älykäs asiakirjojen käsittelysovellus

Rakenna Windows-sovellus, joka käsittelee asiakirjoja useilla tekoälyominaisuuksilla:

**Käytetyt tekniikat:**
- Phi Silica asiakirjojen tiivistämiseen ja kysymyksiin vastaamiseen
- OCR-rajapinnat tekstin poimimiseen skannatuista asiakirjoista
- Kuvien kuvailurajapinnat kaavioiden ja piirrosten analysointiin
- Mukautetut ONNX-mallit asiakirjojen luokitteluun

**Toteutustapa:**
- Suunnittele modulaarinen arkkitehtuuri, jossa tekoälykomponentteja voi liittää tarpeen mukaan
- Toteuta asynkroninen käsittely suurille asiakirjaerille
- Lisää edistymisilmaisimet ja peruutustuki pitkäkestoisille toiminnoille
- Sisällytä offline-toiminta arkaluonteisten asiakirjojen käsittelyyn

### Esimerkki 2: Vähittäiskaupan varastonhallintajärjestelmä

Luo tekoälypohjainen varastojärjestelmä vähittäiskaupan sovelluksiin:

**Käytetyt tekniikat:**
- Kuvien segmentointi tuotteiden tunnistamiseen
- Mukautetut näkömallit tuotemerkkien ja luokkien luokitteluun
- Erikoistuneiden vähittäiskaupan kielimallien käyttöönotto Foundry Localilla
- Integrointi olemassa oleviin kassapiste- ja varastojärjestelmiin

**Toteutustapa:**
- Toteuta kameraintegrointi tuotteiden reaaliaikaista skannausta varten
- Toteuta viivakoodien ja tuotteiden visuaalinen tunnistus
- Lisää luonnollisen kielen varastokyselyt paikallisia kielimalleja käyttäen
- Suunnittele skaalautuva arkkitehtuuri useiden myymälöiden käyttöönottoon

### Esimerkki 3: Terveydenhuollon dokumentointiavustaja

Kehitä yksityisyyttä suojaava terveydenhuollon dokumentointityökalu:

**Käytetyt tekniikat:**
- Phi Silica lääketieteellisten muistiinpanojen luomiseen ja kliinisen päätöksenteon tueksi
- OCR käsinkirjoitettujen potilastietojen digitointiin
- Windows ML:n kautta käyttöönotetut mukautetut lääketieteen kielimallit
- Paikallinen vektorivarasto lääketieteellisen tiedon hakuun

**Toteutustapa:**
- Varmista täydellinen offline-toiminta potilaiden yksityisyyden suojaamiseksi
- Toteuta lääketieteellisen terminologian tarkistus ja ehdotukset
- Lisää tarkastusloki säädösten noudattamista varten
- Suunnittele integrointi olemassa oleviin sähköisiin potilastietojärjestelmiin

## Suorituskyvyn optimointistrategiat

### Laitteiston huomioiva kehitys

**NPU-optimointi**
- Suunnittele sovellukset hyödyntämään Copilot+ PC -laitteiden NPU-ominaisuuksia
- Toteuta sujuva siirtyminen grafiikkasuorittimen käyttöön/tai suorittimen käyttöön laitteissa, joissa ei ole NPU:ta
- Optimoi mallimuodot NPU-kohtaista kiihdytystä varten
- Valvo NPU:n käyttöastetta ja lämpöominaisuuksia

**Muistinhallinta**
- Toteuta tehokkaat mallien lataus- ja välimuististrategiat
- Käytä suurissa malleissa muistikuvausta käynnistysajan lyhentämiseksi
- Suunnittele muistinkäytöltään säästeliäitä sovelluksia rajallisten resurssien laitteille
- Toteuta mallien kvantisointi muistinkäytön optimoimiseksi

**Akunkesto**
- Optimoi tekoälytoiminnot minimoimaan virrankulutus
- Toteuta mukautuva käsittely akun tilan mukaan
- Suunnittele tehokas taustakäsittely jatkuville tekoälytoiminnoille
- Optimoi energiankulutus virrankulutuksen profilointityökaluilla

### Skaalautuvuuden huomioiminen

**Monisäikeisyys**
- Suunnittele säieturvalliset tekoälytoiminnot samanaikaiseen käsittelyyn
- Toteuta käytettävissä olevien ydinten tehokas työnjako
- Käytä async/await-malleja estämättömiin tekoälytoimintoihin
- Suunnittele säiepoolin optimointi eri laitteistokokoonpanoille

**Välimuististrategiat**
- Toteuta älykäs välimuisti usein käytetyille tekoälytoiminnoille
- Suunnittele välimuistin mitätöintistrategiat mallipäivityksiä varten
- Käytä pysyvää välimuistia paljon aikaa vieville esikäsittelytoiminnoille
- Toteuta hajautettu välimuisti usean käyttäjän tilanteisiin

## Tietoturvan ja yksityisyyden parhaat käytännöt

### Tietosuoja

**Paikallinen käsittely**
- Varmista, ettei arkaluonteinen tieto koskaan poistu paikalliselta laitteelta
- Toteuta tekoälymallien ja väliaikaisten tietojen suojattu tallennus
- Käytä Windowsin suojausominaisuuksia sovellusten eristämiseen
- Salaa tallennetut mallit ja käsittelyn välitulokset

**Mallien tietoturva**
- Tarkista mallin eheys ennen lataamista ja suorittamista
- Toteuta suojatut mallien päivitysmekanismit
- Käytä allekirjoitettuja malleja peukaloinnin estämiseksi
- Määritä mallien ja määritystiedostojen käyttöoikeudet

### Vaatimustenmukaisuuden huomioiminen

**Sääntelyn noudattaminen**
- Suunnittele sovellukset täyttämään GDPR:n, HIPAA:n ja muiden säädösten vaatimukset
- Toteuta tarkastusloki tekoälyn päätöksentekoprosesseille
- Tarjoa läpinäkyvyysominaisuuksia tekoälyn tuottamille tuloksille
- Anna käyttäjälle mahdollisuus hallita tekoälyn tietojenkäsittelyä

**Yritystason tietoturva**
- Integroi Windowsin yritystason tietoturvakäytäntöihin
- Tue hallittua käyttöönottoa yritysten hallintatyökaluilla
- Toteuta tekoälyominaisuuksien roolipohjaiset käyttöoikeudet
- Tarjoa tekoälytoimintojen hallintatyökalut järjestelmänvalvojille

## Vianmääritys ja virheenkorjaus

### Yleiset kehityshaasteet

**Koontimääritysten ongelmat**
- Varmista Windows AI API -esimerkkien ARM64-alustamääritys
- Tarkista Windows App SDK -version yhteensopivuus (Vaaditaan versio 1.8.1 tai uudempi)
- Tarkista, että paketin identiteetti on määritetty oikein (vaaditaan Windows AI -rajapinnoille)
- Varmista, että koontityökalut tukevat kohdekehysversiota

**Mallin latausongelmat**
- Vahvista ONNX-mallin yhteensopivuus Windows ML:n kanssa
- Tarkista mallitiedoston eheys ja muotovaatimukset
- Varmista mallikohtaiset laitteistovaatimukset
- Selvitä mallin lataamisen aikana ilmenevät muistinvarausongelmat
- Varmista laitteistokiihdytyksen suorituspalveluntarjoajan rekisteröinti

**Käyttöönottotilan huomioiminen**
- **Itsenäinen tila**: Täysin tuettu, mutta kasvattaa käyttöönoton kokoa
- **Jaettuun kehykseen perustuva tila**: Pienempi koko, mutta edellyttää jaettua ajonaikaista ympäristöä
- **Pakkaamattomat sovellukset**: Ei enää tuettu Windows AI -rajapinnoille
- Käytä `dotnet run -p:Platform=ARM64 -p:SelfContained=true` itsenäiseen ARM64-käyttöönottoon

**Suorituskykyongelmat**
- Profiloi sovelluksen suorituskykyä eri laitteistokokoonpanoissa
- Tunnista tekoälyn käsittelyputkien pullonkaulat
- Optimoi tietojen esikäsittely- ja jälkikäsittelytoiminnot
- Toteuta suorituskyvyn valvonta ja hälytykset

**Integrointivaikeudet**
- Selvitä rajapintojen integrointiongelmat asianmukaisella virheenkäsittelyllä
- Vahvista syötetietojen muodot ja esikäsittelyvaatimukset
- Testaa poikkeustapaukset ja virhetilanteet huolellisesti
- Toteuta kattava lokitus tuotannon ongelmien selvittämiseen

### Virheenkorjaustyökalut ja -tekniikat

**Visual Studio -integrointi**
- Analysoi mallin suorittamista AI Toolkitin virheenkorjaustyökalulla
- Profiloi tekoälytoimintojen suorituskykyä
- Korjaa asynkronisten tekoälytoimintojen virheitä asianmukaisella poikkeustenkäsittelyllä
- Optimoi muistinkäyttöä profilointityökaluilla

**Windows AI Foundry -työkalut**
- Hyödynnä Foundry Local CLI:tä mallien testaamiseen ja validointiin
- Varmista integrointi Windows AI API -testaustyökaluilla
- Toteuta mukautettu lokitus tekoälytoimintojen valvontaan
- Luo automatisoituja testejä tekoälytoimintojen luotettavuuden varmistamiseksi

## Sovellusten valmistelu tulevaisuutta varten

### Uudet teknologiat

**Seuraavan sukupolven laitteisto**
- Suunnittele sovellukset hyödyntämään tulevia NPU-ominaisuuksia
- Varaudu mallien kasvavaan kokoon ja monimutkaisuuteen
- Toteuta mukautuvat arkkitehtuurit kehittyvälle laitteistolle
- Huomioi kvanttivalmiit algoritmit tulevan yhteensopivuuden varmistamiseksi

**Edistyneet tekoälyominaisuudet**
- Valmistaudu multimodaalisen tekoälyn integrointiin yhä useampien tietotyyppien kanssa
- Suunnittele reaaliaikainen, useiden laitteiden välinen yhteistyö tekoälyn avulla
- Suunnittele hajautetun oppimisen ominaisuuksia
- Huomioi reunalaskennan ja pilven yhdistävät älyarkkitehtuurit

### Jatkuva oppiminen ja mukautuminen

**Mallipäivitykset**
- Toteuta saumattomat mallien päivitysmekanismit
- Suunnittele sovellukset mukautumaan mallien parantuviin ominaisuuksiin
- Varaudu yhteensopivuuteen vanhempien mallien kanssa
- Toteuta A/B-testaus mallien suorituskyvyn arviointiin

**Ominaisuuksien kehitys**
- Suunnittele modulaariset arkkitehtuurit, jotka mahdollistavat uusien tekoälyominaisuuksien lisäämisen
- Suunnittele uusien Windows AI -rajapintojen integrointi
- Toteuta ominaisuusliput toimintojen vaiheittaista käyttöönottoa varten
- Suunnittele käyttöliittymät mukautumaan tekoälyominaisuuksien parannuksiin

## Yhteenveto

Windowsin reunalaskennan tekoälykehitys yhdistää tehokkaat tekoälyominaisuudet vankkaan, turvalliseen ja skaalautuvaan Windows-alustaan. Hallitsemalla Windows AI Foundry -ekosysteemin kehittäjät voivat luoda älykkäitä sovelluksia, jotka tarjoavat erinomaisen käyttökokemuksen ja täyttävät samalla tiukimmat yksityisyyden, tietoturvan ja suorituskyvyn vaatimukset.

Windows AI -rajapintojen, Foundry Localin ja Windows ML:n yhdistelmä tarjoaa ainutlaatuisen perustan seuraavan sukupolven älykkäiden Windows-sovellusten rakentamiseen. Tekoälyn kehittyessä Windows-alusta varmistaa, että sovelluksesi pysyvät mukana uusissa teknologioissa ja säilyttävät samalla yhteensopivuuden sekä suorituskyvyn Windows-laitteiden monimuotoisessa ekosysteemissä.

Rakennatpa kuluttajasovelluksia, yritysratkaisuja tai erikoistuneita toimialatyökaluja, Windowsin reunalaskennan tekoälykehitys auttaa luomaan älykkäitä, responsiivisia ja tiiviisti integroituja käyttökokemuksia, jotka hyödyntävät nykyaikaisten Windows-laitteiden koko potentiaalia.

## Lisäresurssit

### Ohjeet ja oppimateriaalit
- [Windows AI Foundryn ohjeet](https://learn.microsoft.com/windows/ai/)
- [Windows AI -rajapintojen viiteopas](https://learn.microsoft.com/windows/ai/apis/)
- [Aloita sovelluksen rakentaminen Windows AI -rajapinnoilla](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Aloitusopas: Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Windows ML:n yleiskatsaus](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Windows App SDK:n järjestelmävaatimukset](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Windows App SDK:n kehitysympäristön määritys](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Esimerkkivarastot ja koodi
- [Windows App SDK -esimerkit – Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK -esimerkit – Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [ONNX Runtime -päättelyesimerkit](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK -esimerkkivarasto](https://github.com/microsoft/WindowsAppSDK-Samples)

### Kehitystyökalut
- [AI Toolkit Visual Studio Codeen](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Windows AI -esimerkit](https://learn.microsoft.com/windows/ai/samples/)
- [Mallien muunnostyökalut](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Tekninen tuki
- [Windows ML:n ohjeet](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [ONNX Runtime -ohjeet](https://onnxruntime.ai/docs/)
- [Windows App SDK:n ohjeet](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Ilmoita ongelmasta – Windows App SDK -esimerkit](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Yhteisö ja tuki
- [Windows-kehittäjäyhteisö](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundry -blogi](https://blogs.windows.com/windowsdeveloper/)
- [Microsoft Learnin tekoälykoulutus](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Tämä opas kehittyy nopeasti edistyvän Windowsin tekoälyekosysteemin mukana. Säännölliset päivitykset varmistavat, että sisältö vastaa alustan uusimpia ominaisuuksia ja kehityksen parhaita käytäntöjä.*

[08. Käytännön opas Microsoft Foundry Localin käyttöön – kattava kehittäjän työkalupakki](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->