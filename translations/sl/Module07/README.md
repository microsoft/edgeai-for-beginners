# Poglavje 07: Vzorci EdgeAI

Umetna inteligenca na robu predstavlja združitev umetne inteligence in robnega računalništva ter omogoča inteligentno obdelavo neposredno v napravah, ne da bi bila za to potrebna povezava z oblakom. To poglavje obravnava pet različnih izvedb EdgeAI na različnih platformah in ogrodjih ter prikazuje vsestranskost in zmogljivost izvajanja modelov umetne inteligence na robu.

## 1. EdgeAI v napravi NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano pomeni prelomnico na področju dostopnega robnega računalništva z umetno inteligenco. V kompaktni obliki velikosti kreditne kartice zagotavlja do 67 TOPS zmogljivosti umetne inteligence. Ta zmogljiva platforma za robno umetno inteligenco demokratizira razvoj generativne umetne inteligence za ljubitelje, študente in profesionalne razvijalce.

### Ključne funkcije
- Zagotavlja do 67 TOPS zmogljivosti umetne inteligence – 1,7-krat več kot predhodnik
- 1024 jeder CUDA in do 32 jeder Tensor za obdelavo umetne inteligence
- 6-jedrni 64-bitni procesor Arm Cortex-A78AE v8.2 z največjo frekvenco 1,5 GHz
- S ceno le $249 razvijalcem, študentom in ustvarjalcem ponuja cenovno najdostopnejšo platformo

### Uporaba
Jetson Orin Nano je odličen za izvajanje sodobnih generativnih modelov umetne inteligence, vključno z vizijskimi transformatorji, velikimi jezikovnimi modeli in vizijsko-jezikovnimi modeli. Zasnovan je posebej za primere uporabe generativne umetne inteligence; zdaj lahko v napravi, ki jo držite na dlani, izvajate več LLM-jev. Priljubljeni primeri uporabe vključujejo robotiko z umetno inteligenco, pametne drone, inteligentne kamere in avtonomne robne naprave.

**Več informacij**: [NVIDIA-jev superračunalnik Jetson Orin Nano: naslednja velika novost na področju EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI v mobilnih aplikacijah z ogrodjem .NET MAUI in ONNX Runtime GenAI

Ta rešitev prikazuje, kako integrirati generativno umetno inteligenco in velike jezikovne modele (LLM-je) v večplatformske mobilne aplikacije z uporabo ogrodja .NET MAUI (večplatformski uporabniški vmesnik) in ONNX Runtime GenAI. Ta pristop razvijalcem .NET omogoča izdelavo naprednih mobilnih aplikacij z umetno inteligenco, ki se izvorno izvajajo v napravah Android in iOS.

### Ključne funkcije
- Temelji na ogrodju .NET MAUI, ki zagotavlja enotno kodno zbirko za aplikacije Android in iOS
- Integracija z ONNX Runtime GenAI omogoča neposredno izvajanje generativnih modelov umetne inteligence v mobilnih napravah
- Podpira različne strojne pospeševalnike, prilagojene mobilnim napravam, vključno s procesorjem, grafičnim procesorjem in namenskimi mobilnimi procesorji za umetno inteligenco
- Optimizacije za posamezne platforme, kot sta CoreML za iOS in NNAPI za Android, prek ONNX Runtime
- Izvaja celoten cikel generativne umetne inteligence, vključno s predhodno in naknadno obdelavo, sklepanjem, obdelavo logitov, iskanjem in vzorčenjem ter upravljanjem predpomnilnika KV

### Prednosti razvoja
Pristop .NET MAUI razvijalcem omogoča uporabo obstoječega znanja jezika C# in .NET pri izdelavi večplatformskih aplikacij z umetno inteligenco. Ogrodje ONNX Runtime GenAI podpira več arhitektur modelov, vključno z modeli Llama, Mistral, Phi, Gemma in številnimi drugimi. Optimizirana jedra ARM64 pospešujejo množenje kvantiziranih matrik INT4, kar zagotavlja učinkovito delovanje na mobilni strojni opremi, obenem pa ohranja razvijalcem poznano izkušnjo razvoja z .NET.

### Primeri uporabe
Ta rešitev je idealna za razvijalce, ki želijo z uporabo tehnologij .NET izdelovati mobilne aplikacije z umetno inteligenco, kot so inteligentni klepetalni roboti, aplikacije za prepoznavanje slik, orodja za prevajanje in prilagojeni sistemi priporočil, ki se za večjo zasebnost in delovanje brez povezave v celoti izvajajo v napravi.

**Več informacij**: [Primer .NET MAUI ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI v Azure z mehanizmom za majhne jezikovne modele

Microsoftova rešitev EdgeAI, ki temelji na Azure, se osredotoča na učinkovito uvajanje majhnih jezikovnih modelov (SLM-jev) v hibridnih okoljih oblaka in roba. Ta pristop premošča vrzel med storitvami umetne inteligence v obsegu oblaka in zahtevami uvajanja na robu.

### Prednosti arhitekture
- Nemotena integracija s storitvami Azure AI
- Izvajanje SLM-jev/LLM-jev in večmodalnih modelov v napravi in oblaku z ONNX Runtime
- Optimizirano za uvajanje v obsegu podjetij
- Podpora za neprekinjeno posodabljanje in upravljanje modelov

### Primeri uporabe
Izvedba EdgeAI v Azure je odlična za scenarije, ki zahtevajo uvedbo umetne inteligence na ravni podjetja in zmogljivosti upravljanja v oblaku. Sem spadajo inteligentna obdelava dokumentov, analitika v realnem času in hibridni poteki dela umetne inteligence, ki izkoriščajo vire oblaka in robnega računalništva.

**Več informacij**: [Mehanizem Azure EdgeAI SLM](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI z Windows ML](./windowdeveloper.md)

Windows ML je Microsoftovo najsodobnejše izvajalno okolje, optimizirano za zmogljivo sklepanje z modeli v napravi in poenostavljeno uvajanje, ter predstavlja temelj platforme Windows AI Foundry. Razvijalcem omogoča ustvarjanje aplikacij za Windows z umetno inteligenco, ki izkoristijo celoten nabor strojne opreme osebnega računalnika.

### Zmogljivosti platforme
- Deluje v vseh osebnih računalnikih z operacijskim sistemom Windows 11 različice 24H2 (graditev 26100) ali novejšo
- Deluje na vsej strojni opremi osebnih računalnikov x64 in ARM64, tudi v računalnikih brez NPU-jev ali grafičnih procesorjev
- Razvijalcem omogoča uporabo lastnih modelov in njihovo učinkovito uvajanje v ekosistemu partnerjev, ki razvijajo čipe, vključno z AMD, Intel, NVIDIA in Qualcomm, za procesorje, grafične procesorje in NPU-je
- Z uporabo infrastrukturnih API-jev razvijalcem ni več treba ustvarjati več različic aplikacije za različne čipe

### Prednosti za razvijalce
Windows ML abstrahira strojno opremo in ponudnike izvajanja, zato se lahko osredotočite na pisanje kode. Poleg tega se Windows ML samodejno posodablja in podpira najnovejše NPU-je, grafične procesorje in procesorje takoj, ko so na voljo. Platforma zagotavlja enotno ogrodje za razvoj umetne inteligence v raznolikem ekosistemu strojne opreme Windows.

**Več informacij**: 
- [Pregled Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Priročnik za razvoj EdgeAI v sistemu Windows](./windowdeveloper.md) - Izčrpen priročnik za razvoj Edge AI v sistemu Windows

## [5. EdgeAI z aplikacijami Foundry Local](./foundrylocal.md)

Foundry Local razvijalcem za Windows in Mac omogoča izdelavo aplikacij za generiranje z dopolnjevanjem pridobljenih podatkov (RAG) z uporabo lokalnih virov v .NET, pri čemer združuje lokalne jezikovne modele in zmožnosti semantičnega iskanja. Ta pristop zagotavlja rešitve umetne inteligence, osredotočene na zasebnost, ki delujejo v celoti na lokalni infrastrukturi.

### Tehnična arhitektura
- Združuje jezikovni model Phi, lokalne vdelave in Semantic Kernel za vzpostavitev scenarija RAG
- Uporablja vdelave kot vektorske (polja) vrednosti s plavajočo vejico, ki predstavljajo vsebino in njen semantični pomen
- Semantic Kernel deluje kot glavni orkestrator, ki združuje Phi in Smart Components za ustvarjanje nemotenega cevovoda RAG
- Podpira lokalne vektorske zbirke podatkov, vključno s SQLite in Qdrant

### Prednosti izvedbe
RAG oziroma generiranje z dopolnjevanjem pridobljenih podatkov je samo zapleten izraz za »poišči nekaj podatkov in jih vstavi v poziv«. Ta lokalna izvedba zagotavlja zasebnost podatkov, hkrati pa podaja inteligentne odgovore, oprte na zbirke znanja po meri. Ta pristop je še posebej koristen v podjetjih, ki potrebujejo suverenost podatkov in možnost delovanja brez povezave.

**Več informacij**: 
- [Foundry Local](./foundrylocal.md)
- [Vzorci RAG za Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local zagotavlja strežnik REST, združljiv z OpenAI, ki ga poganja ONNX Runtime in omogoča lokalno izvajanje modelov v sistemu Windows. Spodaj je kratek, preverjen povzetek; za vse podrobnosti si oglejte uradno dokumentacijo.

- Začnite: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arhitektura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referenca CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Celoten priročnik za Windows v tem repozitoriju: [foundrylocal.md](./foundrylocal.md)

Namestitev ali nadgradnja v sistemu Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Raziščite kategorije CLI:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Zaženite model in poiščite dinamično končno točko:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Za primer Windows Foundry Local v2.5.0 velja, `qwen3-0.6b` je vzdevek CLI. Razpoložljivost modelov in različic je lahko odvisna od ciljne naprave; za podrobnosti o katalogu glejte [priročnik Foundry Local](./foundrylocal.md) .

Hiter preizkus REST za prikaz modelov (zamenjajte PORT z vrednostjo iz statusa):
```cmd
curl -s http://localhost:PORT/v1/models
```

Nasveti:
- Integracija SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Uporaba lastnega modela (prevajanje): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Viri za razvoj EdgeAI v sistemu Windows

Za razvijalce, ki se osredotočajo na platformo Windows, smo pripravili izčrpen priročnik, ki obravnava celoten ekosistem EdgeAI v sistemu Windows. Vir vsebuje podrobne informacije o platformi Windows AI Foundry, vključno z API-ji, orodji in najboljšimi praksami za razvoj EdgeAI v sistemu Windows.

### Platforma Windows AI Foundry
Platforma Windows AI Foundry ponuja obsežen nabor orodij in API-jev, zasnovanih posebej za razvoj Edge AI v napravah Windows. Vključuje namensko podporo za strojno opremo s pospeševanjem NPU, integracijo z Windows ML in optimizacijske tehnike, prilagojene platformi.

**Izčrpen priročnik**: [Priročnik za razvoj EdgeAI v sistemu Windows](./windowdeveloper.md)

Ta priročnik obravnava:
- pregled platforme Windows AI Foundry in njenih komponent
- API Phi Silica za učinkovito sklepanje na strojni opremi NPU
- API-je za računalniški vid za obdelavo slik in OCR
- integracijo in optimizacijo izvajalnega okolja Windows ML
- CLI Foundry Local za lokalni razvoj in preizkušanje
- strategije za optimizacijo strojne opreme v napravah Windows
- praktične primere izvedbe in najboljše prakse

### [AI Toolkit za razvoj Edge AI](./aitoolkit.md)
Razširitev AI Toolkit za razvijalce, ki uporabljajo Visual Studio Code, ponuja obsežno razvojno okolje, zasnovano posebej za izdelavo, preizkušanje in uvajanje aplikacij Edge AI. To orodje poenostavlja celoten razvojni potek dela Edge AI v okolju VS Code.

**Priročnik za razvoj**: [AI Toolkit za razvoj Edge AI](./aitoolkit.md)

Priročnik za AI Toolkit obravnava:
- iskanje in izbiro modelov za uvajanje na robu
- poteke dela za lokalno preizkušanje in optimizacijo
- integracijo ONNX in Ollama za robne modele
- tehnike pretvorbe in kvantizacije modelov
- razvoj agentov za robne scenarije
- vrednotenje in spremljanje zmogljivosti
- pripravo uvajanja in najboljše prakse

## Sklep

Teh pet izvedb EdgeAI dokazuje zrelost in raznolikost rešitev robne umetne inteligence, ki so danes na voljo. Razvijalci imajo na voljo doslej nevidene možnosti za uvajanje inteligentnih aplikacij na robu – od strojno pospešenih robnih naprav, kot je Jetson Orin Nano, do programskih ogrodij, kot sta ONNX Runtime GenAI in Windows ML. 

Vsem tem platformam je skupna demokratizacija zmogljivosti umetne inteligence, zaradi katere je napredno strojno učenje dostopno razvijalcem z različnimi ravnmi znanja in za različne primere uporabe. Ne glede na to, ali izdelujete mobilne aplikacije, namizno programsko opremo ali vgrajene sisteme, te rešitve EdgeAI zagotavljajo temelje za naslednjo generacijo inteligentnih aplikacij, ki učinkovito in zasebno delujejo na robu.

Vsaka platforma ponuja edinstvene prednosti: Jetson Orin Nano za strojno pospešeno robno računalništvo, ONNX Runtime GenAI za večplatformski razvoj mobilnih aplikacij, Azure EdgeAI za integracijo oblaka in roba v podjetjih, Windows ML za izvorne aplikacije Windows ter Foundry Local za izvedbe RAG, osredotočene na zasebnost. Skupaj predstavljajo celovit ekosistem za razvoj EdgeAI.

[Naslednji: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->