# Kapitola 07: Ukázky EdgeAI

Edge AI představuje propojení umělé inteligence s edge computingem a umožňuje inteligentní zpracování přímo v zařízeních bez závislosti na připojení ke cloudu. Tato kapitola představuje pět různých implementací EdgeAI napříč platformami a frameworky a ukazuje všestrannost i možnosti spouštění modelů AI na okraji sítě.

## 1. EdgeAI na NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano představuje průlom v dostupném edge AI computingu. V kompaktním provedení o velikosti kreditní karty nabízí výkon AI až 67 TOPS. Tato výkonná platforma edge AI zpřístupňuje vývoj generativní AI kutilům, studentům i profesionálním vývojářům.

### Klíčové funkce
- Nabízí výkon AI až 67 TOPS, což je 1,7× více než u předchůdce
- 1024 jader CUDA a až 32 jader Tensor pro zpracování AI
- 64bitový šestijádrový procesor Arm Cortex-A78AE v8.2 s maximální frekvencí 1,5 GHz
- Cena činí pouhých $249, což vývojářům, studentům a tvůrcům poskytuje nejdostupnější a nejpřístupnější platformu

### Aplikace
Jetson Orin Nano vyniká při spouštění moderních modelů generativní AI, včetně vision transformerů, velkých jazykových modelů a modelů pro vidění a jazyk. Je navržen speciálně pro případy použití GenAI a nyní můžete na zařízení do dlaně spouštět několik LLM. Mezi oblíbené případy použití patří robotika s podporou AI, chytré drony, inteligentní kamery a autonomní edge zařízení.

**Další informace**: [Superpočítač NVIDIA Jetson Orin Nano: další velká věc v EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI v mobilních aplikacích s .NET MAUI a ONNX Runtime GenAI

Toto řešení ukazuje, jak integrovat generativní AI a velké jazykové modely (LLM) do multiplatformních mobilních aplikací pomocí .NET MAUI (uživatelského rozhraní pro více platforem) a ONNX Runtime GenAI. Tento přístup umožňuje vývojářům .NET vytvářet sofistikované mobilní aplikace s podporou AI, které běží nativně na zařízeních Android a iOS.

### Klíčové funkce
- Vychází z frameworku .NET MAUI, který poskytuje jedinou kódovou základnu pro aplikace Android i iOS
- Integrace ONNX Runtime GenAI umožňuje spouštět modely generativní AI přímo v mobilních zařízeních
- Podporuje různé hardwarové akcelerátory přizpůsobené mobilním zařízením, včetně CPU, GPU a specializovaných mobilních procesorů AI
- Optimalizace specifické pro danou platformu, například CoreML pro iOS a NNAPI pro Android prostřednictvím ONNX Runtime
- Implementuje celý cyklus generativní AI včetně předzpracování a následného zpracování, inferencí, zpracování logits, vyhledávání a vzorkování i správy mezipaměti KV

### Výhody vývoje
Přístup .NET MAUI umožňuje vývojářům využít jejich stávající znalosti jazyka C# a .NET při vytváření multiplatformních aplikací AI. Framework ONNX Runtime GenAI podporuje mnoho architektur modelů, včetně Llama, Mistral, Phi, Gemma a dalších. Optimalizovaná jádra ARM64 zrychlují násobení kvantizovaných matic INT4, čímž zajišťují efektivní výkon na mobilním hardwaru a zároveň zachovávají známé vývojové prostředí .NET.

### Případy použití
Toto řešení je ideální pro vývojáře, kteří chtějí pomocí technologií .NET vytvářet mobilní aplikace s podporou AI, například inteligentní chatboty, aplikace pro rozpoznávání obrázků, nástroje pro překlad jazyků a personalizované doporučovací systémy. Tyto aplikace běží celé v zařízení, což zvyšuje ochranu soukromí a umožňuje provoz bez připojení.

**Další informace**: [Ukázka .NET MAUI ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI v Azure s modulem malých jazykových modelů

Řešení EdgeAI od Microsoftu založené na Azure se zaměřuje na efektivní nasazování malých jazykových modelů (SLM) v hybridních prostředích cloudu a okrajových zařízení. Tento přístup překonává rozdíl mezi cloudovými službami AI a požadavky na nasazení na okraji sítě.

### Výhody architektury
- Bezproblémová integrace se službami Azure AI
- Spouštění SLM/LLM a multimodálních modelů v zařízení i cloudu pomocí ONNX Runtime
- Optimalizováno pro nasazení v podnikovém měřítku
- Podpora průběžných aktualizací a správy modelů

### Případy použití
Implementace Azure EdgeAI vyniká ve scénářích vyžadujících nasazení AI na podnikové úrovni s možnostmi správy v cloudu. Patří sem inteligentní zpracování dokumentů, analytika v reálném čase a hybridní pracovní postupy AI využívající zdroje cloudu i edge computingu.

**Další informace**: [Modul Azure EdgeAI SLM](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI s Windows ML](./windowdeveloper.md)

Windows ML je špičkový runtime od Microsoftu optimalizovaný pro výkonné odvozování modelů přímo v zařízení a zjednodušené nasazování. Zároveň tvoří základ Windows AI Foundry. Tato platforma umožňuje vývojářům vytvářet aplikace Windows s podporou AI, které využívají celý rozsah hardwaru počítače.

### Možnosti platformy
- Funguje na všech počítačích s Windows 11 a verzí 24H2 (build 26100) nebo novější
- Funguje na všech počítačích s hardwarem x64 a ARM64, včetně počítačů bez NPU nebo GPU
- Umožňuje vývojářům používat vlastní modely a efektivně je nasazovat napříč ekosystémem hardwarových partnerů, včetně AMD, Intel, NVIDIA a Qualcomm, pro CPU, GPU a NPU
- Díky infrastrukturním rozhraním API už vývojáři nemusí vytvářet několik sestavení aplikace pro různé typy čipů

### Výhody pro vývojáře
Windows ML abstrahuje hardware a poskytovatele provádění, takže se můžete soustředit na psaní kódu. Windows ML se navíc automaticky aktualizuje, aby podporoval nejnovější NPU, GPU a CPU, jakmile jsou uvedeny na trh. Platforma poskytuje jednotný framework pro vývoj AI napříč rozmanitým hardwarovým ekosystémem Windows.

**Další informace**: 
- [Přehled Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Průvodce vývojem Windows EdgeAI](./windowdeveloper.md) - Komplexní průvodce vývojem Windows Edge AI

## [5. EdgeAI s aplikacemi Foundry Local](./foundrylocal.md)

Foundry Local umožňuje vývojářům pro Windows a Mac vytvářet aplikace generování s rozšířeným vyhledáváním (RAG) s využitím místních zdrojů v .NET. Kombinuje místní jazykové modely se sémantickým vyhledáváním a poskytuje řešení AI zaměřená na ochranu soukromí, která fungují výhradně v místní infrastruktuře.

### Technická architektura
- Kombinuje jazykový model Phi, místní vektory a Semantic Kernel a vytváří tak scénář RAG
- Používá vektory (pole) hodnot s plovoucí desetinnou čárkou, které reprezentují obsah a jeho sémantický význam
- Semantic Kernel slouží jako hlavní orchestrátor a integruje Phi a Smart Components do bezproblémového procesu RAG
- Podpora místních vektorových databází, včetně SQLite a Qdrant

### Výhody implementace
RAG neboli generování s rozšířeným vyhledáváním je jen učený způsob, jak říct „něco vyhledej a vlož to do promptu“. Tato místní implementace zajišťuje ochranu dat a zároveň poskytuje inteligentní odpovědi opřené o vlastní znalostní báze. Tento přístup je obzvláště přínosný v podnikovém prostředí, kde je důležitá suverenita dat a možnost provozu bez připojení.

**Další informace**: 
- [Foundry Local](./foundrylocal.md)
- [Ukázky RAG s Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local poskytuje server REST kompatibilní s OpenAI, který využívá ONNX Runtime ke spouštění modelů místně ve Windows. Níže najdete stručné ověřené shrnutí; úplné podrobnosti najdete v oficiální dokumentaci.

- Začínáme: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architektura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referenční příručka CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Úplný průvodce Windows v tomto úložišti: [foundrylocal.md](./foundrylocal.md)

Instalace nebo aktualizace ve Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Prozkoumání kategorií CLI:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Spusťte model a zjistěte dynamický koncový bod:
```cmd
foundry run qwen3-0.6b
foundry server status
```

V ukázce Windows Foundry Local v2.5.0 `qwen3-0.6b` je alias CLI. Dostupnost modelů a variant může záviset na cílovém zařízení; podrobnosti najdete v [průvodci Foundry Local](./foundrylocal.md) včetně informací o katalogu.

Rychlá kontrola REST pro výpis modelů (nahraďte PORT hodnotou ze stavu):
```cmd
curl -s http://localhost:PORT/v1/models
```

Tipy:
- Integrace SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Použití vlastního modelu (kompilace): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Zdroje pro vývoj Windows EdgeAI

Pro vývojáře zaměřující se konkrétně na platformu Windows jsme připravili komplexního průvodce celým ekosystémem Windows EdgeAI. Tento zdroj obsahuje podrobné informace o Windows AI Foundry, včetně rozhraní API, nástrojů a osvědčených postupů pro vývoj EdgeAI ve Windows.

### Platforma Windows AI Foundry
Platforma Windows AI Foundry nabízí ucelenou sadu nástrojů a rozhraní API navržených speciálně pro vývoj Edge AI na zařízeních Windows. Zahrnuje specializovanou podporu hardwaru s akcelerací NPU, integraci Windows ML a optimalizační techniky specifické pro danou platformu.

**Komplexní průvodce**: [Průvodce vývojem Windows EdgeAI](./windowdeveloper.md)

Průvodce se věnuje těmto tématům:
- Přehled platformy Windows AI Foundry a jejích součástí
- Rozhraní API Phi Silica pro efektivní inferenci na hardwaru NPU
- Rozhraní API pro počítačové vidění a zpracování obrázků a OCR
- Integrace a optimalizace runtime Windows ML
- CLI Foundry Local pro místní vývoj a testování
- Strategie optimalizace hardwaru pro zařízení Windows
- Praktické příklady implementace a osvědčené postupy

### [AI Toolkit pro vývoj Edge AI](./aitoolkit.md)
Vývojářům používajícím Visual Studio Code poskytuje rozšíření AI Toolkit komplexní vývojové prostředí navržené speciálně pro vytváření, testování a nasazování aplikací Edge AI. Tato sada nástrojů zjednodušuje celý pracovní postup vývoje Edge AI v prostředí VS Code.

**Průvodce vývojem**: [AI Toolkit pro vývoj Edge AI](./aitoolkit.md)

Průvodce AI Toolkit se věnuje těmto tématům:
- Vyhledávání a výběr modelů pro nasazení na okraji sítě
- Postupy místního testování a optimalizace
- Integrace ONNX a Ollama pro edge modely
- Techniky konverze a kvantizace modelů
- Vývoj agentů pro edge scénáře
- Vyhodnocování a monitorování výkonu
- Příprava nasazení a osvědčené postupy

## Závěr

Těchto pět implementací EdgeAI ukazuje vyspělost a rozmanitost dnešních řešení edge AI. Vývojáři mají nebývalý výběr možností nasazování inteligentních aplikací na okraji sítě: od hardwarově akcelerovaných edge zařízení, jako je Jetson Orin Nano, až po softwarové frameworky, jako jsou ONNX Runtime GenAI a Windows ML. 

Všechny tyto platformy zpřístupňují možnosti AI širšímu okruhu uživatelů a umožňují vývojářům s různou úrovní dovedností a pro různé případy použití využívat sofistikované strojové učení. Ať už vytváříte mobilní aplikace, desktopový software nebo vestavěné systémy, tato řešení EdgeAI poskytují základ pro další generaci inteligentních aplikací, které fungují na okraji sítě efektivně a s ohledem na soukromí.

Každá platforma nabízí jedinečné výhody: Jetson Orin Nano pro hardwarově akcelerovaný edge computing, ONNX Runtime GenAI pro multiplatformní vývoj mobilních aplikací, Azure EdgeAI pro podnikovou integraci cloudu a okrajových zařízení, Windows ML pro nativní aplikace Windows a Foundry Local pro implementace RAG zaměřené na ochranu soukromí. Společně tvoří komplexní ekosystém pro vývoj EdgeAI.

[Další: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->