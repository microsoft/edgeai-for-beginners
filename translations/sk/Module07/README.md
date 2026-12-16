# Kapitola 07: Ukážky EdgeAI

Edge AI predstavuje spojenie umelej inteligencie a edge computingu a umožňuje inteligentné spracovanie priamo v zariadeniach bez závislosti od cloudového pripojenia. V tejto kapitole sa venujeme piatim rôznym implementáciám EdgeAI na rôznych platformách a v rôznych frameworkoch a ukazujeme všestrannosť a výkon spúšťania modelov AI na okraji siete.

## 1. EdgeAI v zariadení NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano predstavuje prelom v dostupnom edge computingu s AI. V kompaktnom vyhotovení s veľkosťou kreditnej karty poskytuje výkon AI až 67 TOPS. Táto výkonná platforma pre edge AI sprístupňuje vývoj generatívnej AI nadšencom, študentom aj profesionálnym vývojárom.

### Kľúčové vlastnosti
- Poskytuje výkon AI až 67 TOPS, čo je 1,7-násobok výkonu predchádzajúcej generácie
- 1024 jadier CUDA a až 32 jadier Tensor na spracovanie AI
- 64-bitový procesor Arm Cortex-A78AE v8.2 so 6 jadrami a maximálnou frekvenciou 1,5 GHz
- Cena je iba $249, vďaka čomu získavajú vývojári, študenti a tvorcovia najdostupnejšiu a cenovo najvýhodnejšiu platformu

### Aplikácie
Jetson Orin Nano vyniká pri spúšťaní moderných generatívnych modelov AI vrátane vision transformerov, veľkých jazykových modelov a modelov prepojujúcich obraz a jazyk. Je navrhnutý špeciálne na prípady použitia generatívnej AI a teraz na ňom môžete spúšťať viacero LLM aj v zariadení, ktoré sa zmestí do dlane. Medzi obľúbené prípady použitia patria robotika využívajúca AI, inteligentné drony, inteligentné kamery a autonómne edge zariadenia.

**Ďalšie informácie**: [Superpočítač NVIDIA Jetson Orin Nano: ďalšia veľká vec v EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI v mobilných aplikáciách s .NET MAUI a ONNX Runtime GenAI

Toto riešenie ukazuje, ako integrovať generatívnu AI a veľké jazykové modely (LLM) do multiplatformových mobilných aplikácií pomocou .NET MAUI (Multi-platform App UI) a ONNX Runtime GenAI. Tento prístup umožňuje vývojárom v prostredí .NET vytvárať sofistikované mobilné aplikácie využívajúce AI, ktoré fungujú natívne v zariadeniach so systémami Android a iOS.

### Kľúčové vlastnosti
- Využíva framework .NET MAUI, ktorý poskytuje jedinú kódovú základňu pre aplikácie pre Android aj iOS
- Integrácia s ONNX Runtime GenAI umožňuje spúšťať generatívne modely AI priamo v mobilných zariadeniach
- Podporuje rôzne hardvérové akcelerátory prispôsobené mobilným zariadeniam vrátane CPU, GPU a špecializovaných mobilných procesorov AI
- Optimalizácie špecifické pre platformu, ako sú CoreML pre iOS a NNAPI pre Android, prostredníctvom ONNX Runtime
- Implementuje celý cyklus generatívnej AI vrátane predspracovania a následného spracovania, inferencie, spracovania logits, vyhľadávania a vzorkovania a správy vyrovnávacej pamäte KV

### Výhody pri vývoji
Prístup .NET MAUI umožňuje vývojárom využiť ich existujúce znalosti jazyka C# a .NET pri tvorbe multiplatformových aplikácií s AI. Framework ONNX Runtime GenAI podporuje viacero architektúr modelov vrátane Llama, Mistral, Phi, Gemma a mnohých ďalších. Optimalizované jadrá ARM64 zrýchľujú násobenie kvantizovaných matíc INT4, čím zabezpečujú efektívny výkon na mobilnom hardvéri a zároveň zachovávajú známe vývojárske prostredie .NET.

### Prípady použitia
Toto riešenie je ideálne pre vývojárov, ktorí chcú pomocou technológií .NET vytvárať mobilné aplikácie využívajúce AI, napríklad inteligentné chatboty, aplikácie na rozpoznávanie obrázkov, nástroje na preklad jazykov a personalizované odporúčacie systémy. Tieto aplikácie fungujú celé priamo v zariadení, čím zvyšujú ochranu súkromia a umožňujú prácu bez pripojenia k sieti.

**Ďalšie informácie**: [Ukážka .NET MAUI ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI v Azure s nástrojom Small Language Models Engine

Riešenie EdgeAI od Microsoftu založené na Azure sa zameriava na efektívne nasadzovanie malých jazykových modelov (SLM) v hybridných cloudových a edge prostrediach. Tento prístup prepája služby AI v cloudovom meradle s požiadavkami na nasadzovanie na okraji siete.

### Výhody architektúry
- Bezproblémová integrácia so službami Azure AI
- Spúšťajte SLM/LLM a multimodálne modely priamo v zariadení aj v cloude pomocou ONNX Runtime
- Optimalizované na nasadenie v podnikovom meradle
- Podpora priebežných aktualizácií a správy modelov

### Prípady použitia
Implementácia Azure EdgeAI vyniká v situáciách, ktoré vyžadujú nasadenie AI na podnikovej úrovni s možnosťou správy v cloude. Patrí sem inteligentné spracovanie dokumentov, analytika v reálnom čase a hybridné pracovné postupy AI využívajúce cloudové aj edge výpočtové zdroje.

**Ďalšie informácie**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI so systémom Windows ML](./windowdeveloper.md)

Windows ML je špičkové prostredie Microsoftu optimalizované na výkonnú inferenciu modelov priamo v zariadení a zjednodušené nasadzovanie. Slúži ako základ Windows AI Foundry. Táto platforma umožňuje vývojárom vytvárať aplikácie pre Windows využívajúce AI a naplno využívať rozličný hardvér počítačov.

### Možnosti platformy
- Funguje na všetkých počítačoch so systémom Windows 11 a verziou 24H2 (zostavením 26100) alebo novším
- Funguje na všetkom hardvéri počítačov x64 a ARM64, a to aj na počítačoch bez NPU alebo GPU
- Vývojári môžu používať vlastné modely a efektívne ich nasadzovať v ekosystéme hardvérových partnerov vrátane spoločností AMD, Intel, NVIDIA a Qualcomm, naprieč CPU, GPU a NPU
- Vďaka využívaniu infraštruktúrnych rozhraní API už vývojári nemusia vytvárať viacero zostavení aplikácie pre rôzne čipy

### Výhody pre vývojárov
Windows ML abstrahuje hardvér a poskytovateľov vykonávania, takže sa môžete sústrediť na písanie kódu. Windows ML sa navyše automaticky aktualizuje a podporuje najnovšie NPU, GPU a CPU hneď po ich uvedení. Platforma poskytuje jednotný framework na vývoj AI v rozmanitom hardvérovom ekosystéme Windows.

**Ďalšie informácie**: 
- [Prehľad Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Príručka vývoja EdgeAI pre Windows](./windowdeveloper.md) – Komplexná príručka vývoja Edge AI pre Windows

## [5. EdgeAI s aplikáciami Foundry Local](./foundrylocal.md)

Foundry Local umožňuje vývojárom pre Windows a Mac vytvárať aplikácie s generovaním rozšíreným o vyhľadávanie (RAG) pomocou lokálnych zdrojov v .NET. Spája lokálne jazykové modely so sémantickým vyhľadávaním. Tento prístup poskytuje riešenia AI zamerané na ochranu súkromia, ktoré fungujú výhradne v lokálnej infraštruktúre.

### Technická architektúra
- Spája jazykový model Phi, lokálne vektory na vkladanie a Semantic Kernel, čím vytvára scenár RAG
- Používa vektory na vkladanie ako (polia) hodnôt s pohyblivou desatinnou čiarkou, ktoré vyjadrujú obsah a jeho sémantický význam
- Semantic Kernel funguje ako hlavný orchestrátor, ktorý integruje Phi a Smart Components a vytvára plynulý proces RAG
- Podporuje lokálne vektorové databázy vrátane SQLite a Qdrant

### Výhody implementácie
RAG, teda generovanie rozšírené o vyhľadávanie, je len odborný spôsob, ako povedať „vyhľadajte niekoľko informácií a vložte ich do výzvy“. Táto lokálna implementácia zabezpečuje ochranu údajov a zároveň poskytuje inteligentné odpovede založené na vlastných znalostných databázach. Tento prístup je mimoriadne užitočný v podnikových situáciách, ktoré vyžadujú suverenitu nad údajmi a možnosť fungovať bez pripojenia k sieti.

**Ďalšie informácie**: 
- [Foundry Local](./foundrylocal.md)
- [Ukážky RAG pre Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local poskytuje server REST kompatibilný s OpenAI a využívajúci ONNX Runtime na lokálne spúšťanie modelov v systéme Windows. Nižšie nájdete stručný a overený súhrn; úplné informácie nájdete v oficiálnej dokumentácii.

- Začíname: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architektúra: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referenčná príručka CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Úplná príručka pre Windows v tomto repozitári: [foundrylocal.md](./foundrylocal.md)

Inštalácia alebo aktualizácia v systéme Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Preskúmajte kategórie CLI:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Spustite model a zistite dynamický koncový bod:
```cmd
foundry run qwen3-0.6b
foundry server status
```

V príklade Windows Foundry Local v2.5.0 `qwen3-0.6b` je alias CLI. Dostupnosť modelov a variantov môže závisieť od cieľového zariadenia; pozrite si [príručku Foundry Local](./foundrylocal.md) kde nájdete podrobnosti o katalógu.

Rýchla kontrola REST na vypísanie modelov (nahraďte PORT hodnotou zo stavu):
```cmd
curl -s http://localhost:PORT/v1/models
```

Tipy:
- Integrácia s SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Použitie vlastného modelu (zostavenie): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Zdroje pre vývoj EdgeAI vo Windows

Pre vývojárov, ktorí sa zameriavajú konkrétne na platformu Windows, sme vytvorili komplexnú príručku pokrývajúcu celý ekosystém EdgeAI pre Windows. Nájdete v nej podrobné informácie o Windows AI Foundry vrátane rozhraní API, nástrojov a osvedčených postupov vývoja EdgeAI pre Windows.

### Platforma Windows AI Foundry
Platforma Windows AI Foundry poskytuje komplexnú sadu nástrojov a rozhraní API navrhnutých špeciálne na vývoj Edge AI v zariadeniach so systémom Windows. Zahŕňa špecializovanú podporu hardvéru s akceleráciou NPU, integráciu s Windows ML a optimalizačné postupy špecifické pre platformu.

**Komplexná príručka**: [Príručka vývoja EdgeAI pre Windows](./windowdeveloper.md)

Táto príručka sa venuje týmto témam:
- prehľad platformy Windows AI Foundry a jej súčastí
- rozhranie Phi Silica API na efektívnu inferenciu na hardvéri NPU
- rozhrania API počítačového videnia na spracovanie obrázkov a OCR
- integrácia a optimalizácia prostredia Windows ML
- CLI Foundry Local na lokálny vývoj a testovanie
- stratégie optimalizácie hardvéru pre zariadenia so systémom Windows
- praktické príklady implementácie a osvedčené postupy

### [AI Toolkit na vývoj Edge AI](./aitoolkit.md)
Vývojárom používajúcim Visual Studio Code poskytuje rozšírenie AI Toolkit komplexné vývojové prostredie navrhnuté špeciálne na tvorbu, testovanie a nasadzovanie aplikácií Edge AI. Táto súprava nástrojov zjednodušuje celý pracovný postup vývoja Edge AI v prostredí VS Code.

**Príručka vývoja**: [AI Toolkit na vývoj Edge AI](./aitoolkit.md)

Príručka k AI Toolkit sa venuje týmto témam:
- vyhľadávanie a výber modelov na nasadenie na okraji siete
- pracovné postupy lokálneho testovania a optimalizácie
- integrácia ONNX a Ollama pre edge modely
- techniky konverzie a kvantizácie modelov
- vývoj agentov pre edge scenáre
- vyhodnocovanie a monitorovanie výkonu
- príprava nasadenia a osvedčené postupy

## Záver

Týchto päť implementácií EdgeAI dokazuje vyspelosť a rozmanitosť riešení edge AI, ktoré sú dnes k dispozícii. Od hardvérovo akcelerovaných edge zariadení, ako je Jetson Orin Nano, až po softvérové frameworky, ako sú ONNX Runtime GenAI a Windows ML, majú vývojári bezprecedentný výber možností na nasadzovanie inteligentných aplikácií na okraji siete. 

Všetky tieto platformy spája sprístupňovanie možností AI, vďaka ktorému je pokročilé strojové učenie dostupné vývojárom s rôznou úrovňou zručností a pre rozličné prípady použitia. Či už vytvárate mobilné aplikácie, desktopový softvér alebo vstavané systémy, tieto riešenia EdgeAI poskytujú základ pre ďalšiu generáciu inteligentných aplikácií, ktoré efektívne a bezpečne fungujú na okraji siete.

Každá platforma ponúka jedinečné výhody: Jetson Orin Nano na hardvérovo akcelerovaný edge computing, ONNX Runtime GenAI na multiplatformový vývoj mobilných aplikácií, Azure EdgeAI na podnikovú integráciu cloudu a okraja siete, Windows ML na natívne aplikácie pre Windows a Foundry Local na implementácie RAG zamerané na ochranu súkromia. Spoločne tvoria komplexný ekosystém na vývoj EdgeAI.

[Ďalej: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->