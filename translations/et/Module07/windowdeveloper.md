# Windows Edge AI arendusjuhend

## Sissejuhatus

Tere tulemast Windows Edge AI arenduse juurde – põhjalikku juhendisse, mis õpetab looma intelligentseid rakendusi, kasutades seadmes töötava tehisintellekti võimekust Microsofti Windows AI Foundry platvormil. Juhend on mõeldud spetsiaalselt Windowsi arendajatele, kes soovivad lisada oma rakendustesse tipptasemel Edge AI võimalusi ja kasutada samal ajal Windowsi riistvarakiirenduse kõiki võimalusi.

### Windowsi tehisintellekti eelised

Windows AI Foundry on ühtne, töökindel ja turvaline platvorm, mis toetab kogu tehisintellekti arenduse elutsüklit – alates mudeli valimisest ja peenhäälestusest kuni optimeerimise ja juurutamiseni CPU-, GPU-, NPU- ja hübriidpilvearhitektuurides. Platvorm muudab tehisintellekti arenduse kõigile kättesaadavaks, pakkudes järgmist:

- **Riistvara abstraktsioon**: Sujuv juurutamine AMD, Intel, NVIDIA ja Qualcommi kiipidel
- **Seadmesisene intelligentsus**: Privaatsust kaitsev tehisintellekt, mis töötab täielikult kohalikul riistvaral
- **Optimeeritud jõudlus**: Windowsi riistvarakonfiguratsioonide jaoks eeloptimeeritud mudelid
- **Ettevõtetele valmis**: Tootmiskeskkonna tasemel turbe- ja vastavusfunktsioonid

### Windows ML 
Windows Machine Learning (ML) võimaldab C#, C++- ja Pythoni arendajatel käitada ONNX-i tehisintellektimudeleid Windowsi arvutites kohapeal ONNX Runtime'i kaudu, hallates eri riistvara jaoks automaatselt täitmise pakkujaid (CPU-del, GPU-del ja NPU-del). [ONNX Runtime](https://onnxruntime.ai/docs/) saab kasutada PyTorchi, Tensorflow'/Kerase, TFLite'i, scikit-learni ja muude raamistike mudelitega.


![WindowsML Diagramm, mis kujutab ONNX-i mudeli liikumist Windows ML-i kaudu NPU-desse, GPU-desse ja CPU-desse.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML pakub kogu Windowsile ühist ONNX Runtime'i koopiat ning võimalust täitmise pakkujaid dünaamiliselt alla laadida (EP-d).

### Miks valida Edge AI jaoks Windows?

**Universaalne riistvaratugi**
Windows ML optimeerib riistvara automaatselt kogu Windowsi ökosüsteemis, tagades tehisintellektirakenduste optimaalse jõudluse olenemata aluseks oleva kiibi arhitektuurist.

**Integreeritud tehisintellekti käituskeskkond**
Windows ML-i sisseehitatud järeldusmootor kõrvaldab keerukad seadistusnõuded, võimaldades arendajatel keskenduda taristu asemel rakenduse loogikale.

**Copilot+ PC optimeerimine**
Spetsiaalselt järgmise põlvkonna Windowsi seadmetele mõeldud API-d, millel on eraldi närvitöötlusüksused (NPU-d) mis tagavad erakordse jõudluse vati kohta.

**Arendajate ökosüsteem**
Rikkalikud tööriistad, sealhulgas Visual Studio integratsioon, põhjalik dokumentatsioon ja näidisrakendused, mis kiirendavad arendustsükleid.

## Õpieesmärgid

Selle Windows Edge AI arendusjuhendi läbimisel omandad Windowsi platvormil tootmiskõlblike tehisintellektirakenduste loomiseks vajalikud põhioskused.

### Tehnilised põhioskused

**Windows AI Foundry valdamine**
- Mõista Windows AI Foundry platvormi arhitektuuri ja komponente
- Tunne kogu tehisintellekti arenduse elutsüklit Windowsi ökosüsteemis
- Rakenda seadmesiseste tehisintellektirakenduste turbe parimaid tavasid
- Optimeeri rakendusi eri Windowsi riistvarakonfiguratsioonide jaoks

**API-de integreerimise oskus**
- Valda Windowsi tehisintellekti API-sid teksti-, nägemis- ja multimodaalsete rakenduste jaoks
- Integreeri Phi Silica keelemudel teksti genereerimiseks ja arutlemiseks
- Juuruta arvutinägemise võimalused sisseehitatud pilditöötlus-API-de abil
- Kohanda eeltreenitud mudeleid LoRA (Low-Rank Adaptation) tehnikate abil

**Foundry Locali rakendamine**
- Sirvi, hinda ja juuruta avatud lähtekoodiga keelemudeleid Foundry Locali CLI abil
- Mõista mudelite optimeerimist ja kvantimist kohalikuks juurutamiseks
- Rakenda võrguühenduseta tehisintellekti võimalusi, mis töötavad ka ilma internetiühenduseta
- Halda tootmiskeskkonnas mudelite elutsüklit ja uuendusi

**Windows ML-i juurutamine**
- Lisa Windowsi rakendustesse kohandatud ONNX-i mudeleid Windows ML-i abil
- Kasuta CPU-, GPU- ja NPU-arhitektuuride automaatset riistvarakiirendust
- Rakenda reaalajas järeldamist ressursside optimaalse kasutusega
- Kavanda skaleeritavaid tehisintellektirakendusi eri Windowsi seadmekategooriatele

### Rakenduste arendamise oskused

**Platvormideülene Windowsi arendus**
- Loo .NET MAUI abil tehisintellektil põhinevaid rakendusi universaalseks Windowsis juurutamiseks
- Integreeri tehisintellekti võimalused Win32-, UWP- ja progressiivsetesse veebirakendustesse
- Loo kohanduvaid kasutajaliideseid, mis reageerivad tehisintellekti töötlemise olekutele
- Käsitle asünkroonseid tehisintellekti toiminguid kasutajakogemuse häid tavasid järgides

**Jõudluse optimeerimine**
- Profileeri ja optimeeri tehisintellekti järeldamise jõudlust eri riistvarakonfiguratsioonides
- Rakenda suurte keelemudelite jaoks tõhusat mäluhaldust
- Kavanda rakendusi, mis kohanevad sujuvalt saadaoleva riistvara võimalustega
- Rakenda sageli kasutatavate tehisintellekti toimingute jaoks vahemällu salvestamise strateegiaid

**Tootmiskeskkonnaks valmisolek**
- Rakenda põhjalikku veakäsitlust ja varumehhanisme
- Kavanda tehisintellektirakenduste jõudluse telemeetriat ja seiret
- Rakenda kohalike tehisintellektimudelite salvestamise ja käitamise turbe parimaid tavasid
- Kavanda ettevõtte- ja tarbijarakenduste juurutusstrateegiaid

### Äriline ja strateegiline arusaam

**Tehisintellektirakenduste arhitektuur**
- Kavanda hübriidarhitektuure, mis optimeerivad kohaliku ja pilvepõhise tehisintellekti töötlemise vahelist jaotust
- Hinda kompromisse mudeli suuruse, täpsuse ja järeldamise kiiruse vahel
- Kavanda andmevoo arhitektuure, mis tagavad privaatsuse ja võimaldavad samal ajal intelligentset töötlemist
- Rakenda kulutõhusaid tehisintellektilahendusi, mis skaleeruvad vastavalt kasutajate vajadustele

**Turu positsioneerimine**
- Mõista Windowsi omaste tehisintellektirakenduste konkurentsieeliseid
- Tuvasta kasutusjuhud, kus seadmesisene tehisintellekt tagab parema kasutajakogemuse
- Tööta välja tehisintellektiga täiustatud Windowsi rakenduste turuletoomise strateegiad
- Positsioneeri rakendused nii, et need kasutaksid Windowsi ökosüsteemi eeliseid

## Windows App SDK tehisintellekti näited

Windows App SDK sisaldab põhjalikke näiteid, mis demonstreerivad tehisintellekti integreerimist mitmes raamistikus ja juurutusstsenaariumis. Need näited on olulised viited Windowsi tehisintellekti arendusmustrite mõistmiseks.

### Windows AI Foundry näited

| Näidis | Raamistik | Fookusvaldkond | Põhifunktsioonid |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Windows AI API-de integreerimine | Täielik WinUI rakendus, mis demonstreerib Windows AI API-sid, ARM64 optimeerimist ja pakendatud juurutamist |

**Põhitehnoloogiad:**
- Windows AI API-d
- WinUI 3 raamistik
- ARM64 platvormi optimeerimine
- Copilot+ PC ühilduvus
- Pakendatud rakenduse juurutamine

**Eeltingimused:**
- Soovitatav on Windows 11-ga Copilot+ PC
- Visual Studio 2022
- ARM64 järgu konfiguratsioon
- Windows App SDK 1.8.1 või uuem

### Windows ML-i näited

#### C++ näited

| Näidis | Tüüp | Fookusvaldkond | Põhifunktsioonid |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsoolirakendus | Windows ML-i põhialused | EP-de tuvastamine, käsureavalikud, mudeli kompileerimine |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsoolirakendus | Raamistiku juurutamine | Jagatud käituskeskkond, väiksem juurutusmaht |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsoolirakendus | Iseseisev juurutamine | Eraldiseisev juurutamine, käituskeskkonna sõltuvused puuduvad |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Teegi kasutamine | WindowsML jagatud teegis, mäluhaldus |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demonstratsioon | ResNeti õpetus | Mudeli teisendamine, EP kompileerimine, Build 2025 õpetus |

#### C# näited

**Konsoolirakendused**

| Näidis | Tüüp | Fookusvaldkond | Põhifunktsioonid |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Konsoolirakendus | C põhi# integratsioon | Jagatud abifunktsioonide kasutamine, käsurealiides |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demonstratsioon | ResNeti õpetus | Mudeli teisendamine, EP kompileerimine, Build 2025 õpetus |

**Graafilise kasutajaliidesega rakendused**

| Näidis | Raamistik | Fookusvaldkond | Põhifunktsioonid |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Töölaua graafiline kasutajaliides | Piltide klassifitseerimine WPF-liidesega |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Traditsiooniline graafiline kasutajaliides | Piltide klassifitseerimine Windows Formsiga |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Kaasaegne graafiline kasutajaliides | Piltide klassifitseerimine WinUI 3 liidesega |

#### Pythoni näited

| Näidis | Keel | Fookusvaldkond | Põhifunktsioonid |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Piltide klassifitseerimine | WinML-i Pythoni sidumised, piltide pakktöötlus |

### Näidiste eeltingimused

**Süsteeminõuded:**
- Windows 11 arvuti versiooniga 24H2 (järg 26100) või uuem
- Visual Studio 2022 koos C++ ja .NET-i töökoormustega
- Windows App SDK 1.8.1 või uuem
- Python 3.10–3.13 Pythoni näidiste jaoks x64- ja ARM64-seadmetes

**Windows AI Foundry erinõuded:**
- Optimaalse jõudluse tagamiseks on soovitatav Copilot+ PC
- Windows AI näidiste ARM64 järgu konfiguratsioon
- Paketi identiteet on nõutav (pakendamata rakendusi enam ei toetata)

### Näidiste tavapärane töövoog

Enamik Windows ML-i näiteid järgib seda tavapärast mustrit:

1. **Keskkonna lähtestamine** - Loo ONNX Runtime'i keskkond
2. **Täitmise pakkujate registreerimine** - Tuvasta ja registreeri saadaolevad riistvarakiirendid (CPU, GPU, NPU)
3. **Mudeli laadimine** - Laadi ONNX-i mudel ja soovi korral kompileeri see sihtriistvara jaoks
4. **Sisendi eeltöötlemine** - Teisenda pildi/andmed mudeli sisendvormingusse
5. **Järeldamise käivitamine** - Käivita mudel ja hangi ennustused
6. **Tulemuste töötlemine** - Rakenda softmax ja kuva parimad ennustused

### Kasutatavad mudelifailid

| Mudel | Eesmärk | Kaasas | Märkused |
|-------|---------|----------|-------|
| SqueezeNet | Kerge piltide klassifitseerimine | ✅ Kaasas | Eeltreenitud, kohe kasutusvalmis |
| ResNet-50 | Suure täpsusega piltide klassifitseerimine | ❌ Vajab teisendamist | Kasuta [AI Toolkitit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) teisendamiseks |

### Riistvaratugi

Kõik näited tuvastavad saadaoleva riistvara automaatselt ja kasutavad seda:
- **CPU** - Universaalne tugi kõigis Windowsi seadmetes
- **GPU** - Saadaoleva graafikariistvara automaatne tuvastamine ja optimeerimine
- **NPU** - Kasutab toetatud seadmete närvitöötlusüksusi (Copilot+ PC-d)

## Windows AI Foundry platvormi komponendid

### 1. Windows AI API-d

Windows AI API-d pakuvad seadmesiseste mudelite toel kasutusvalmis tehisintellekti võimalusi, mis on optimeeritud tõhususe ja jõudluse jaoks Copilot+ PC seadmetes ning vajavad minimaalset seadistamist.

#### API-de põhikategooriad

**Phi Silica keelemudel**
- Väike, kuid võimas keelemudel teksti genereerimiseks ja arutlemiseks
- Optimeeritud reaalajas järeldamiseks minimaalse energiatarbimisega
- LoRA tehnikate abil saab mudelit kohandatud andmetega peenhäälestada
- Integreerimine Windowsi semantilise otsingu ja teadmiste hankimisega

**Arvutinägemise API-d**
- **Tekstituvastus (OCR)**: Eralda piltidelt teksti suure täpsusega
- **Pildi ülieraldusvõime**: Suurenda pilte kohalike tehisintellektimudelite abil
- **Pildi segmentimine**: Tuvasta ja eralda piltidelt konkreetsed objektid
- **Pildi kirjeldamine**: Loo visuaalse sisu kohta üksikasjalikke tekstikirjeldusi
- **Objektide eemaldamine**: Eemalda tehisintellektil põhineva sisu täitmise abil piltidelt soovimatud objektid

**Multimodaalsed võimalused**
- **Nägemise ja keele integreerimine**: Ühenda teksti ja piltide mõistmine
- **Semantiline otsing**: Võimalda multimeediumisisust loomulikus keeles päringuid teha
- **Teadmiste hankimine**: Loo kohalikel andmetel põhinevaid intelligentseid otsingukogemusi

### 2. Foundry Local

Foundry Local annab arendajatele Windowsi kiipidel kiire juurdepääsu kasutusvalmis avatud lähtekoodiga keelemudelitele ning võimaldab neid sirvida, katsetada, kasutada ja kohalikes rakendustes juurutada.

#### Foundry Locali näidisrakendused

See [Foundry Locali hoidla](https://github.com/microsoft/Foundry-Local/tree/main/samples) pakub põhjalikke näiteid mitmes programmeerimiskeeles ja raamistikus ning demonstreerib eri integratsioonimustreid ja kasutusjuhte.

| Näidis | Keel/Raamistik | Fookusvaldkond | Põhifunktsioonid |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG-i teostus | Semantic Kerneli integratsioon, Qdranti vektorandmebaas, JINA manused, dokumentide sissevõtt, voogedastusega vestlus |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Töölaua vestlusrakendus | Platvormideülene vestlus, kohaliku/ja pilvemudeli vahetamine, OpenAI SDK integratsioon, reaalajas voogedastus |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Põhiintegratsioon | Lihtne SDK kasutamine, mudeli lähtestamine, vestluse põhifunktsioonid |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Põhiintegratsioon | Pythoni SDK kasutamine, voogedastusega vastused, OpenAI-ga ühilduv API |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Süsteemiintegratsioon | Madalatasemeline SDK kasutamine, asünkroonsed toimingud, reqwest HTTP klient |

#### Näidiskategooriad kasutusjuhtude järgi

**RAG (Hankimisega täiendatud genereerimine)**
- **dotNET/rag**: Täielik RAG-i teostus, milles kasutatakse Semantic Kernelit, Qdranti vektorandmebaasi ja JINA manuseid
- **Arhitektuur**: Dokumentide sissevõtt → teksti tükeldamine → vektormanused → sarnasuse otsing → kontekstitundlikud vastused
- **Tehnoloogiad**: Microsoft.SemanticKernel, Qdrant.Client, BERT ONNX-i manused, voogedastusega vestluse lõpetamine

**Töölauarakendused**
- **electron/foundry-chat**: Tootmiskasutuseks valmis vestlusrakendus, milles saab vahetada kohaliku/ja pilvemudeli vahel
- **Funktsioonid**: Mudeli valija, voogedastusega vastused, veakäsitlus, platvormideülene juurutamine
- **Arhitektuur**: Electroni põhiprotsess, IPC-side, turvalised eellaadimisskriptid

**SDK integratsiooni näited**
- **JavaScript (Node.js)**: Mudelitega suhtlemise põhialused ja voogedastusega vastused
- **Python**: OpenAI-ga ühilduva API kasutamine asünkroonse voogedastusega
- **Rust**: Madalatasemeline integratsioon reqwesti ja tokio abil asünkroonsete toimingute jaoks

#### Foundry Locali näidiste eeltingimused

**Süsteeminõuded:**
- Windows 11, kuhu on installitud Foundry Local
- Node.js v16+ JavaScripti jaoks/Electroni näidised
- .NET 8.0+ C näidiste jaoks# näidised
- Python 3.10+ Pythoni näidiste jaoks
- Rust 1.70+ Rusti näidiste jaoks

**Installimine:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Näidispõhine seadistus

**dotNET RAG-i näidis:**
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

**Electroni vestlusnäidis:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScripti/Pythoni/Rusti näidised:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Põhifunktsioonid

**Mudelivalik**
- Ulatuslik eeloptimeeritud avatud lähtekoodiga mudelite kogu
- Mudelid on optimeeritud protsessorite, graafikaprotsessorite ja NPU-de jaoks ning kohe juurutamiseks valmis
- Populaarsete mudeliperekondade, sealhulgas Llama, Mistral, Phi ja valdkonnapõhiste mudelite tugi

**CLI-integratsioon**
- Käsurealiides mudelite haldamiseks ja juurutamiseks
- Automatiseeritud optimeerimis- ja kvantimistöövood
- Integratsioon populaarsete arenduskeskkondade ja CI/CD-konveieritega

**Kohalik juurutamine**
- Täielik võrguühenduseta töö ilma pilvesõltuvusteta
- Kohandatud mudelivormingute ja konfiguratsioonide tugi
- Tõhus mudelite teenindamine automaatse riistvaraoptimeerimisega

### 3. Windows ML

Windows ML on Windowsi keskne AI-platvorm ja integreeritud järelduste käituskeskkond, mis võimaldab arendajatel kohandatud mudeleid tõhusalt juurutada kogu Windowsi laias riistvaraökosüsteemis.

#### Arhitektuuri eelised

**Universaalne riistvaratugi**
- Automaatne optimeerimine AMD, Intel, NVIDIA ja Qualcommi kiipidele
- Protsessori, graafikaprotsessori ja NPU käituse tugi koos sujuva ümberlülitamisega
- Riistvara abstraktsioon, mis välistab platvormipõhise optimeerimistöö

**Mudelipaindlikkus**
- ONNX-i mudelivormingu tugi koos populaarsetest raamistikest automaatse teisendamisega
- Kohandatud mudelite juurutamine tootmiskeskkonna jõudlusega
- Integratsioon olemasolevate Windowsi rakenduste arhitektuuridega

**Ettevõttetaseme integratsioon**
- Ühilduvus Windowsi turbe- ja nõuetele vastavuse raamistikega
- Ettevõttetaseme juurutus- ja haldustööriistade tugi
- Integratsioon Windowsi seadmehaldus- ja seiresüsteemidega

## Arendustöövoog

### 1. etapp: keskkonna seadistamine ja tööriistade konfigureerimine

**Arenduskeskkonna ettevalmistamine**
1. Installige Visual Studio 2022 koos C++ ja .NET-i töökoormustega
2. Installige Windows App SDK 1.8.1 või uuem versioon
3. Konfigureerige Windows AI Foundry CLI tööriistad
4. Seadistage Visual Studio Code'i laiendus AI Toolkit
5. Võtke kasutusele jõudluse profileerimise ja seire tööriistad
6. Veenduge, et Copilot+ PC optimeerimiseks oleks seadistatud ARM64 järk

**Näidisrepositooriumi seadistamine**
1. Kloonige repositoorium [Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Liikuge kausta `Samples/WindowsAIFoundry/cs-winui` Windows AI API näidete jaoks
3. Liikuge kausta `Samples/WindowsML` Windows ML-i põhjalike näidete jaoks
4. Vaadake üle [järgu koostamise nõuded](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) oma sihtplatvormide jaoks

**AI Dev Gallery tutvustus**
- Tutvuge näidisrakenduste ja viiterakendustega
- Katsetage Windows AI API-sid interaktiivsete demonstratsioonidega
- Tutvuge lähtekoodiga, et õppida häid tavasid ja mustreid
- Leidke oma kasutusjuhtumile sobivad näidised

### 2. etapp: mudeli valimine ja integreerimine

**Nõuete analüüs**
- Määratlege AI-võimaluste funktsionaalsed nõuded
- Määrake jõudluspiirangud ja optimeerimise sihid
- Hinnake privaatsus- ja turvanõudeid
- Kavandage juurutusarhitektuur ja skaleerimisstrateegiad

**Mudeli hindamine**
- Kasutage Foundry Localit, et katsetada oma kasutusjuhtumi jaoks avatud lähtekoodiga mudeleid
- Võrrelge Windows AI API-de jõudlust kohandatud mudelite nõuetega
- Hinnake mudeli suuruse, täpsuse ja järelduste kiiruse kompromisse
- Looge valitud mudelitega integratsioonilahenduste prototüüpe

### 3. etapp: rakenduse arendamine

**Põhiintegratsioon**
- Integreerige Windows AI API-d ja rakendage asjakohane veakäsitlus
- Kujundage kasutajaliidesed, mis arvestavad AI-töötluse töövoogudega
- Rakendage mudelite järelduste jaoks vahemällu salvestamise ja optimeerimise strateegiad
- Lisage AI-toimingute jõudluse telemeetria ja seire

**Testimine ja valideerimine**
- Testige rakendusi erineva riistvarakonfiguratsiooniga Windowsi seadmetes
- Valideerige jõudlusnäitajaid eri koormustingimustes
- Rakendage AI-funktsioonide töökindluse automatiseeritud testimine
- Testige AI-täiustatud funktsioonide kasutuskogemust

### 4. etapp: optimeerimine ja juurutamine

**Jõudluse optimeerimine**
- Profileerige rakenduse jõudlust sihtriistvara eri konfiguratsioonides
- Optimeerige mälukasutust ja mudeli laadimise strateegiaid
- Rakendage saadaolevate riistvaravõimaluste põhjal kohanduv käitumine
- Häälestage kasutuskogemus eri jõudlusstsenaariumide jaoks

**Tootmiskeskkonda juurutamine**
- Pakendage rakendused koos vajalike AI-mudelitega
- Rakendage mudelite ja rakenduse loogika värskendusmehhanismid
- Seadistage tootmiskeskkondade seire ja analüütika
- Kavandage ettevõtete ja tarbijate juurutuste kasutuselevõtu strateegiad

## Praktilised rakendusnäited

### Näide 1: intelligentne dokumenditöötlusrakendus

Looge Windowsi rakendus, mis töötleb dokumente mitme AI-võimaluse abil:

**Kasutatavad tehnoloogiad:**
- Phi Silica dokumentide kokkuvõtete koostamiseks ja küsimustele vastamiseks
- OCR API-d skannitud dokumentidest teksti eraldamiseks
- Piltide kirjeldamise API-d diagrammide ja jooniste analüüsimiseks
- Kohandatud ONNX-mudelid dokumentide klassifitseerimiseks

**Rakendusviis:**
- Kujundage modulaarne arhitektuur ühendatavate AI-komponentidega
- Rakendage suurte dokumendipartiide asünkroonne töötlemine
- Lisage pikaajaliste toimingute jaoks edenemisnäidikud ja tühistamise tugi
- Lisage tundlike dokumentide töötlemiseks võrguühenduseta võimalus

### Näide 2: jaemüügi varude haldussüsteem

Looge jaemüügirakenduste jaoks AI-põhine varude haldussüsteem:

**Kasutatavad tehnoloogiad:**
- Piltide segmenteerimine toodete tuvastamiseks
- Kohandatud nägemismudelid kaubamärkide ja kategooriate klassifitseerimiseks
- Foundry Locali abil juurutatavad spetsialiseeritud jaemüügi keelemudelid
- Integratsioon olemasolevate müügikoha- ja laosüsteemidega

**Rakendusviis:**
- Looge kaameraintegreering toodete reaalajas skannimiseks
- Rakendage vöötkoodide ja toodete visuaalse tuvastamise võimalus
- Lisage kohalike keelemudelite abil loomulikus keeles tehtavad laopäringud
- Kujundage skaleeritav arhitektuur mitme kaupluse jaoks

### Näide 3: tervishoiudokumentide koostamise abiline

Arendage privaatsust säilitav tervishoiudokumentide tööriist:

**Kasutatavad tehnoloogiad:**
- Phi Silica meditsiiniliste märkmete koostamiseks ja kliiniliste otsuste toetamiseks
- OCR käsitsi kirjutatud haiguslugude digiteerimiseks
- Kohandatud meditsiinilised keelemudelid, mis juurutatakse Windows ML-i kaudu
- Kohalik vektorhoidla meditsiiniliste teadmiste otsimiseks

**Rakendusviis:**
- Tagage patsiendi privaatsuse huvides täielik võrguühenduseta töö
- Rakendage meditsiiniterminoloogia valideerimine ja soovitamine
- Lisage regulatiivsetele nõuetele vastavuse tagamiseks auditilogimine
- Kujundage integratsioon olemasolevate elektrooniliste haiguslugude süsteemidega

## Jõudluse optimeerimise strateegiad

### Riistvarateadlik arendus

**NPU optimeerimine**
- Kujundage rakendused nii, et need kasutaksid Copilot+ PC-de NPU võimalusi
- Rakendage sujuv üleminek graafikaprotsessorile/ja NPU-ta seadmetes protsessorile
- Optimeerige mudelivorminguid NPU-põhise kiirenduse jaoks
- Jälgige NPU kasutust ja soojusomadusi

**Mäluhaldus**
- Rakendage tõhusad mudeli laadimise ja vahemällu salvestamise strateegiad
- Kasutage suurte mudelite puhul mälukaardistamist käivitusaja lühendamiseks
- Kujundage piiratud ressurssidega seadmete jaoks mälutõhusad rakendused
- Rakendage mälu optimeerimiseks mudelite kvantimine

**Akutõhusus**
- Optimeerige AI-toiminguid, et vähendada energiatarvet
- Rakendage aku olekul põhinevat kohanduvat töötlust
- Kujundage pidevate AI-toimingute jaoks tõhus taustatöötlus
- Kasutage energiakasutuse optimeerimiseks võimsuse profileerimise tööriistu

### Skaleeritavuse kaalutlused

**Mitmelõimeline töötlus**
- Kujundage samaaegse töötluse jaoks lõimekindlad AI-toimingud
- Rakendage saadaolevate tuumade vahel tõhus tööjaotus
- Kasutage async/await-mustreid mitteblokeerivate AI-toimingute jaoks
- Kavandage lõimekogumi optimeerimine eri riistvarakonfiguratsioonidele

**Vahemällu salvestamise strateegiad**
- Rakendage sageli kasutatavate AI-toimingute jaoks nutikas vahemällu salvestamine
- Kujundage mudelite värskendamiseks vahemälu kehtetuks tunnistamise strateegiad
- Kasutage kulukate eeltöötlustoimingute jaoks püsivat vahemälu
- Rakendage mitme kasutaja stsenaariumide jaoks hajutatud vahemällu salvestamine

## Turvalisuse ja privaatsuse head tavad

### Andmekaitse

**Kohalik töötlemine**
- Tagage, et tundlikud andmed ei lahku kunagi kohalikust seadmest
- Rakendage AI-mudelite ja ajutiste andmete turvaline salvestamine
- Kasutage rakenduste liivakastis käitamiseks Windowsi turbefunktsioone
- Krüptige salvestatud mudelid ja vahetulemused

**Mudeli turvalisus**
- Valideerige mudeli terviklus enne laadimist ja käivitamist
- Rakendage mudelite turvalised värskendusmehhanismid
- Kasutage võltsimise vältimiseks allkirjastatud mudeleid
- Rakendage mudelifailidele ja konfiguratsioonile juurdepääsukontrollid

### Nõuetele vastavuse kaalutlused

**Vastavus regulatiivsetele nõuetele**
- Kujundage rakendused nii, et need vastaksid GDPR-i, HIPAA ja muudele regulatiivsetele nõuetele
- Rakendage AI-põhiste otsustusprotsesside auditilogimine
- Tagage AI loodud tulemuste läbipaistvus
- Võimaldage kasutajatel AI andmetöötlust juhtida

**Ettevõttetaseme turvalisus**
- Integreerige Windowsi ettevõttetaseme turbepoliitikatega
- Toetage hallatud juurutamist ettevõtte haldustööriistade kaudu
- Rakendage AI-funktsioonide rollipõhised juurdepääsukontrollid
- Võimaldage AI-funktsioonide haldusjuhtimine

## Tõrkeotsing ja silumine

### Levinud arendusprobleemid

**Järgu konfiguratsiooni probleemid**
- Veenduge, et Windows AI API näidiste jaoks oleks platvormiks valitud ARM64
- Kontrollige Windows App SDK versiooni ühilduvust (vajalik on versioon 1.8.1 või uuem)
- Kontrollige, et paketi identiteet oleks õigesti konfigureeritud (Windows AI API-de jaoks nõutav)
- Veenduge, et järgutööriistad toetaksid sihtraamistiku versiooni

**Mudeli laadimise probleemid**
- Valideerige ONNX-mudeli ühilduvus Windows ML-iga
- Kontrollige mudelifaili terviklust ja vormingunõudeid
- Kontrollige konkreetsete mudelite riistvaravõimekuse nõudeid
- Siluge mälu eraldamisega seotud probleeme mudeli laadimisel
- Veenduge, et riistvarakiirenduseks vajalik täitmispakkuja oleks registreeritud

**Juurutusrežiimi kaalutlused**
- **Isehallatav režiim**: Täielikult toetatud, kuid juurutuspakett on suurem
- **Raamistikust sõltuv režiim**: Väiksem maht, kuid nõuab ühist käituskeskkonda
- **Pakendamata rakendused**: Windows AI API-de puhul enam ei toetata
- Kasutage `dotnet run -p:Platform=ARM64 -p:SelfContained=true` isehallatavaks ARM64 juurutuseks

**Jõudlusprobleemid**
- Profileerige rakenduse jõudlust eri riistvarakonfiguratsioonides
- Tuvastage AI-töötluskonveierite kitsaskohad
- Optimeerige andmete eel- ja järeltöötlustoiminguid
- Rakendage jõudluse seire ja teavitused

**Integratsiooniraskused**
- Siluge API integreerimise probleeme asjakohase veakäsitlusega
- Valideerige sisendandmete vormingud ja eeltöötluse nõuded
- Testige põhjalikult erijuhtumeid ja tõrkeolukordi
- Rakendage tootmiskeskkonna probleemide silumiseks põhjalik logimine

### Silumistööriistad ja -tehnikad

**Visual Studio integratsioon**
- Kasutage mudeli käivitamise analüüsimiseks AI Toolkit silurit
- Profileerige AI-toimingute jõudlust
- Siluge asünkroonseid AI-toiminguid asjakohase erandikäsitlusega
- Kasutage optimeerimiseks mäluprofileerimise tööriistu

**Windows AI Foundry tööriistad**
- Kasutage mudelite testimiseks ja valideerimiseks Foundry Local CLI-d
- Kasutage integratsiooni kontrollimiseks Windows AI API testimistööriistu
- Rakendage AI-toimingute seireks kohandatud logimine
- Looge AI-funktsioonide töökindluse automatiseeritud testid

## Rakenduste tulevikukindlaks muutmine

### Uued tehnoloogiad

**Järgmise põlvkonna riistvara**
- Kujundage rakendused nii, et need kasutaksid tulevasi NPU võimalusi
- Arvestage mudelite suurema suuruse ja keerukusega
- Rakendage areneva riistvaraga kohanduvaid arhitektuure
- Kaaluge tulevase ühilduvuse tagamiseks kvantarvutuseks valmis algoritme

**Täiustatud AI-võimalused**
- Valmistuge multimodaalse AI integreerimiseks rohkemate andmetüüpidega
- Kavandage reaalajas koostööpõhist AI-d mitme seadme vahel
- Kujundage lahendused liitõppe võimalusi silmas pidades
- Kaaluge serva- ja pilvetöötlust ühendavaid hübriidseid tehisintellekti arhitektuure

### Pidev õppimine ja kohanemine

**Mudelite värskendused**
- Rakendage sujuvad mudelite värskendusmehhanismid
- Kujundage rakendused täiustatud mudelivõimalustega kohanema
- Kavandage tagasiühilduvus olemasolevate mudelitega
- Rakendage A/B-testimine mudeli jõudluse hindamiseks

**Funktsioonide areng**
- Kujundage uute AI-võimalustega kohandatavad modulaarsed arhitektuurid
- Kavandage uute Windows AI API-de integreerimine
- Rakendage funktsioonilülitid võimaluste järkjärguliseks kasutuselevõtuks
- Kujundage kasutajaliidesed, mis kohanduvad täiustatud AI-funktsioonidega

## Kokkuvõte

Windowsi serva-AI arendus ühendab võimsad AI-võimalused tugeva, turvalise ja skaleeritava Windowsi platvormiga. Windows AI Foundry ökosüsteemi valdamise abil saavad arendajad luua intelligentseid rakendusi, mis pakuvad erakordset kasutuskogemust ning järgivad samal ajal kõrgeimaid privaatsuse, turvalisuse ja jõudluse standardeid.

Windows AI API-de, Foundry Locali ja Windows ML-i kombinatsioon loob ainulaadse aluse järgmise põlvkonna intelligentsete Windowsi rakenduste loomiseks. AI jätkuva arenguga tagab Windowsi platvorm, et teie rakendused arenevad koos uute tehnoloogiatega, säilitades samal ajal ühilduvuse ja jõudluse Windowsi mitmekesises riistvaraökosüsteemis.

Olenemata sellest, kas loote tarbijarakendusi, ettevõttelahendusi või valdkonnapõhiseid tööriistu, annab Windowsi serva-AI arendus teile võimaluse luua intelligentseid, reageerivaid ja tihedalt integreeritud kasutuskogemusi, mis kasutavad tänapäevaste Windowsi seadmete kogu potentsiaali.

## Lisaressursid

### Dokumentatsioon ja õppematerjalid
- [Windows AI Foundry dokumentatsioon](https://learn.microsoft.com/windows/ai/)
- [Windows AI API-de viide](https://learn.microsoft.com/windows/ai/apis/)
- [Alustage Windows AI API-de abil rakenduse loomist](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Foundry Localiga alustamine](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Windows ML-i ülevaade](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Windows App SDK süsteeminõuded](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Windows App SDK arenduskeskkonna seadistamine](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Näidisrepositooriumid ja kood
- [Windows App SDK Samples – Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples – Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [ONNX Runtime'i järelduste näited](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK Samples repositoorium](https://github.com/microsoft/WindowsAppSDK-Samples)

### Arendustööriistad
- [AI Toolkit Visual Studio Code'i jaoks](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Windows AI näidised](https://learn.microsoft.com/windows/ai/samples/)
- [Mudelite teisendamise tööriistad](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Tehniline tugi
- [Windows ML-i dokumentatsioon](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [ONNX Runtime'i dokumentatsioon](https://onnxruntime.ai/docs/)
- [Windows App SDK dokumentatsioon](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Teata probleemidest – Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Kogukond ja tugi
- [Windowsi arendajate kogukond](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundry ajaveeb](https://blogs.windows.com/windowsdeveloper/)
- [Microsoft Learn AI koolitus](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*See juhend areneb koos kiiresti areneva Windowsi AI ökosüsteemiga. Regulaarsed värskendused tagavad kooskõla platvormi uusimate võimaluste ja arenduse heade tavadega.*

[08. Microsoft Foundry Locali kasutamine – täielik arendaja tööriistakomplekt](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->