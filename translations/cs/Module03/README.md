# Kapitola 03: Nasazování malých jazykových modelů (SLM)

Tato obsáhlá kapitola se zabývá celým životním cyklem malých jazykových modelů (SLM) — od teoretických základů přes praktické strategie implementace až po kontejnerizovaná řešení připravená pro produkční prostředí. Kapitola je rozdělena do tří navazujících částí, které čtenáře provedou od základních pojmů až po pokročilé scénáře nasazení.

## Struktura kapitoly a cesta za poznáním

### **[Část 1: Pokročilé vzdělávání v oblasti SLM – základy a optimalizace](./01.SLMAdvancedLearning.md)**
Úvodní část představuje teoretické základy potřebné k pochopení malých jazykových modelů a jejich strategického významu při nasazování edge AI. Zabývá se těmito tématy:

- **Rámec klasifikace podle počtu parametrů**: Podrobný přehled kategorií SLM od mikro SLM (100M–1,4B parametrů) až po středně velké SLM (14B–30B parametrů), se zvláštním zaměřením na modely jako Phi-4-mini-3.8B, řadu Qwen3 a Google Gemma3, včetně požadavků na hardware a analýzy paměťové náročnosti pro každou kategorii modelů
- **Pokročilé optimalizační techniky**: Komplexní přehled metod kvantizace s využitím frameworků Llama.cpp, Microsoft Olive a Apple MLX, včetně nejmodernější 1bitové kvantizace BitNET a praktických ukázek kódu představujících kvantizační postupy a výsledky benchmarků
- **Strategie získávání modelů**: Podrobná analýza ekosystému Hugging Face a katalogu modelů Azure AI Foundry pro nasazování SLM na podnikové úrovni, včetně ukázek kódu pro programové stahování modelů, jejich ověřování a převod formátů
- **Vývojářská API**: Ukázky kódu v Pythonu, C++ a C# předvádějící načítání modelů, provádění inference a integraci s oblíbenými frameworky, jako jsou PyTorch, TensorFlow a ONNX Runtime

Tato úvodní část zdůrazňuje rovnováhu mezi provozní efektivitou, flexibilitou nasazení a nákladovou efektivitou, díky níž jsou SLM ideální pro edge computing. Obsahuje také praktické ukázky kódu, které mohou vývojáři přímo použít ve svých projektech.

### **[Část 2: Nasazení v lokálním prostředí – řešení s důrazem na soukromí](./02.DeployingSLMinLocalEnv.md)**
Druhá část přechází od teorie k praktické implementaci a zaměřuje se na strategie lokálního nasazení, které upřednostňují suverenitu dat a provozní nezávislost. Mezi hlavní témata patří:

- **Univerzální platforma Ollama**: Komplexní přehled nasazení napříč platformami se zaměřením na vývojářsky přívětivé postupy, správu životního cyklu modelů a přizpůsobení prostřednictvím souborů Modelfile, včetně kompletních ukázek integrace REST API a skriptů pro automatizaci pomocí CLI
- **Microsoft Foundry Local**: Řešení pro nasazení na podnikové úrovni s optimalizací založenou na ONNX, integrací Windows ML a komplexními bezpečnostními funkcemi, včetně ukázek kódu v C# a Pythonu pro integraci s nativními aplikacemi
- **Srovnávací analýza**: Podrobné srovnání frameworků zahrnující technickou architekturu, charakteristiky výkonu a doporučení pro optimalizaci podle případů použití, včetně kódu pro benchmarky vyhodnocujícího rychlost inference a využití paměti na různém hardwaru
- **Integrace API**: Ukázkové aplikace předvádějící tvorbu webových služeb, chatovacích aplikací a datových procesů s využitím lokálně nasazených SLM, včetně ukázek kódu v Node.js, Python Flask/FastAPI a ASP.NET Core
- **Testovací frameworky**: Automatizované postupy testování pro zajištění kvality modelů, včetně ukázek jednotkových a integračních testů implementací SLM

Tato část nabízí praktické pokyny organizacím, které chtějí zavádět řešení AI chránící soukromí a zároveň si zachovat plnou kontrolu nad prostředím nasazení. Obsahuje také připravené ukázky kódu, které mohou vývojáři přizpůsobit svým konkrétním požadavkům.

### **[Část 3: Kontejnerizované nasazení v cloudu – řešení pro produkční provoz ve velkém měřítku](./03.DeployingSLMinCloud.md)**
Závěrečná část představuje pokročilé strategie kontejnerizovaného nasazení a jako hlavní případovou studii využívá model Microsoft Phi-4-mini-instruct. Zabývá se těmito tématy:

- **Nasazení vLLM**: Optimalizace vysoce výkonné inference s API kompatibilními s OpenAI, pokročilou akcelerací GPU a konfigurací pro produkční prostředí, včetně kompletních souborů Dockerfile, manifestů Kubernetes a parametrů ladění výkonu
- **Orchestrace kontejnerů Ollama**: Zjednodušené postupy nasazení pomocí Docker Compose, varianty optimalizace modelů a integrace webového uživatelského rozhraní, včetně ukázek kanálu CI/CD pro automatizované nasazování a testování
- **Implementace ONNX Runtime**: Nasazení optimalizované pro edge prostředí s komplexním převodem modelů, strategiemi kvantizace a kompatibilitou napříč platformami, včetně podrobných ukázek kódu pro optimalizaci a nasazení modelů
- **Monitorování a pozorovatelnost**: Implementace Prometheus/a dashboardů Grafana s vlastními metrikami pro monitorování výkonu SLM, včetně konfigurace upozornění a agregace protokolů
- **Vyvažování zátěže a škálování**: Praktické ukázky strategií horizontálního a vertikálního škálování s konfiguracemi automatického škálování založenými na využití CPU/a GPU a na vzorcích požadavků
- **Posílení zabezpečení**: Doporučené postupy pro zabezpečení kontejnerů, včetně omezení oprávnění, síťových zásad a správy tajných údajů pro klíče API a přístupové údaje k modelům

Každý způsob nasazení je představen pomocí kompletních příkladů konfigurace, testovacích postupů, kontrolních seznamů připravenosti na produkční provoz a šablon infrastruktury jako kódu, které mohou vývojáři přímo začlenit do svých postupů nasazování.

## Klíčové výsledky vzdělávání

Po absolvování této kapitoly budou čtenáři ovládat:

1. **Strategický výběr modelů**: Porozumění hranicím počtu parametrů a výběr vhodných SLM podle omezení zdrojů a požadavků na výkon
2. **Zvládnutí optimalizace**: Implementaci pokročilých kvantizačních technik napříč různými frameworky s cílem dosáhnout optimální rovnováhy mezi výkonem a efektivitou
3. **Flexibilní nasazování**: Volbu mezi lokálními řešeními zaměřenými na ochranu soukromí a škálovatelným kontejnerizovaným nasazením podle potřeb organizace
4. **Připravenost na produkční provoz**: Konfiguraci systémů monitorování, zabezpečení a škálování pro nasazení SLM na podnikové úrovni

## Praktické zaměření a reálné využití

Kapitola si po celou dobu zachovává výrazné praktické zaměření a nabízí:

- **Praktické ukázky**: Kompletní konfigurační soubory, postupy testování API a skripty pro nasazení
- **Benchmarky výkonu**: Podrobná srovnání rychlosti inference, využití paměti a požadavků na zdroje
- **Bezpečnostní hlediska**: Bezpečnostní postupy na podnikové úrovni, rámce pro zajištění souladu s předpisy a strategie ochrany dat
- **Doporučené postupy**: Ověřené pokyny pro produkční prostředí týkající se monitorování, škálování a údržby

## Pohled do budoucna

Závěr kapitoly přináší výhledové poznatky o nových trendech, mezi které patří:

- Pokročilé architektury modelů s lepším poměrem efektivity
- Užší integrace hardwaru se specializovanými akcelerátory AI
- Vývoj ekosystému směrem ke standardizaci a interoperabilitě
- Vzorce zavádění v podnicích, které jsou poháněny požadavky na ochranu soukromí a soulad s předpisy

Tento komplexní přístup zajistí, že čtenáři budou dobře připraveni zvládat současné výzvy spojené s nasazováním SLM i budoucí technologický vývoj a budou moci činit informovaná rozhodnutí odpovídající konkrétním požadavkům a omezením jejich organizace.

Kapitola slouží jako praktický průvodce pro okamžitou implementaci i jako strategický zdroj pro dlouhodobé plánování nasazení AI. Zdůrazňuje zásadní rovnováhu mezi schopnostmi, efektivitou a provozní dokonalostí, která je klíčová pro úspěšné nasazení SLM.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->