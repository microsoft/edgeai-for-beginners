# Kapitola 02: Základy malých jazykových modelů 

Tato obsáhlá úvodní kapitola nabízí zásadní přehled malých jazykových modelů (SLM), věnuje se teoretickým principům, praktickým strategiím implementace a řešením připraveným k nasazení v produkčním prostředí. Kapitola vytváří nezbytný znalostní základ pro porozumění moderním efektivním architekturám AI a jejich strategickému nasazování v různých výpočetních prostředích.

## Struktura kapitoly a rámec postupného osvojování znalostí

### **[Část 1: Základy modelové rodiny Microsoft Phi](./01.PhiFamily.md)**
Úvodní část představuje průlomovou modelovou rodinu Phi od Microsoftu a ukazuje, jak kompaktní a efektivní modely dosahují pozoruhodného výkonu při výrazně nižších výpočetních nárocích. Tato základní část se věnuje:

- **Vývoji filozofie návrhu**: Podrobnému přehledu vývoje rodiny Phi od Microsoftu, od Phi-1 po Phi-4, se zdůrazněním převratné metodiky trénování na „učebnicově kvalitních“ datech a škálování v době inference
- **Architektuře zaměřené na efektivitu**: Podrobné analýze optimalizace efektivity parametrů, možností multimodální integrace a optimalizací pro konkrétní hardware napříč procesory CPU, GPU a zařízeními na okraji sítě
- **Specializovaným schopnostem**: Podrobnému přehledu variant modelů Phi a samostatnému představení Phi Silica a podporovaného rozhraní Windows API

Tato část objasňuje základní princip, že efektivita modelu může jít ruku v ruce s jeho schopnostmi díky inovativním metodám trénování a optimalizaci architektury.

### **[Část 2: Základy rodiny Qwen](./02.QwenFamily.md)**
Druhá část představuje modelovou rodinu Qwen od společnosti Alibaba a její dostupné váhy. Před použitím nebo dalším šířením konkrétní varianty modelu si prostudujte její licenci. Mezi hlavní témata patří:

- **Přehled modelové rodiny**: Představení vybraných generací Qwen a jejich zdokumentovaných schopností
- **Pokročilá architektura uvažování**: Podrobný přehled inovativních funkcí „režimu uvažování“ v Qwen3, implementací směsi expertů a specializovaných variant pro programování (Qwen-Coder) a matematiku (Qwen-Math)
- **Škálovatelné možnosti nasazení**: Podrobný rozbor rozsahů velikosti od 0,5B do 235B parametrů, který umožňuje scénáře nasazení od mobilních zařízení až po podnikové clustery

Tato část klade důraz na výběr modelu, možnosti nasazení a důležitost kontroly karty modelu a licence každé varianty.

### **[Část 3: Základy rodiny Gemma](./03.GemmaFamily.md)**
Třetí část představuje modely Gemma s otevřenými vahami od Googlu, které jsou dostupné na základě podmínek Google Gemma Terms. Tato část se věnuje:

- **Inovacím založeným na výzkumu**: Podrobnému přehledu architektur Gemma 3 a Gemma 3n, které přinášejí průlomové vkládání na úrovni vrstev (PLE) a strategie optimalizace pro mobilní zařízení
- **Špičkovým multimodálním schopnostem**: Podrobnému rozboru integrace obrazu a jazyka, možností zpracování zvuku a funkcí volání nástrojů, které umožňují komplexní využití AI
- **Modelům zaměřeným na mobilní zařízení**: Přehledu variant Gemma 3n a připomenutí, že je třeba ověřit požadavky na paměť pro konkrétní běhové prostředí

Tato část ukazuje, jak lze nejmodernější výzkum převést do praktických a dostupných řešení AI, která umožňují vznik nových kategorií aplikací.

### **[Část 4: Základy rodiny BitNet](./04.BitNETFamily.md)**
Čtvrtá část představuje převratný přístup Microsoftu ke kvantizaci na 1 bit, který představuje špičku mimořádně efektivního nasazování AI. Tato pokročilá část se věnuje:

- **Převratné kvantizaci**: Podrobnému rozboru kvantizace na 1,58 bitu s ternárními váhami {-1, 0, +1}, která dosahuje zrychlení 1,37× až 6,17× a snižuje spotřebu energie o 55–82 %
- **Optimalizovanému rámci pro inferenci**: Podrobnému přehledu implementace bitnet.cpp z [https://github.com/microsoft/BitNet](https://github.com/microsoft/BitNet), specializovaných jader a multiplatformních optimalizací, které přinášejí dosud nevídané zvýšení efektivity
- **Udržitelné vedoucí pozici v oblasti AI**: Podrobné analýze přínosů pro životní prostředí, možností demokratizovaného nasazení a nových aplikačních scénářů, které umožňuje mimořádná efektivita

Tato část ukazuje, jak mohou převratné techniky kvantizace výrazně zvýšit efektivitu AI při zachování konkurenceschopného výkonu.

### **[Část 5: Základy modelu Microsoft Mu](./05.mumodel.md)**
Pátá část představuje průlomový model Mu od Microsoftu, navržený speciálně pro nasazení přímo v zařízeních s Windows. Tato specializovaná část se věnuje:

- **Architektuře navržené primárně pro zařízení**: Podrobnému přehledu specializovaného modelu od Microsoftu, který je zabudován do zařízení s Windows 11
- **Integraci do systému**: Podrobné analýze hluboké integrace s Windows 11, která ukazuje, jak může AI díky nativní implementaci rozšířit funkčnost systému
- **Návrhu chránícímu soukromí**: Podrobnému přehledu provozu bez připojení, místního zpracování a architektury upřednostňující ochranu soukromí, díky níž zůstávají uživatelská data v zařízení

Tato část představuje Phi Silica pro vývoj ve Windows. Dostupnost a hardwarová akcelerace závisejí na podporované verzi Windows a zařízení; před výběrem cílového prostředí pro nasazení si prostudujte oficiální dokumentaci.

### **[Část 6: Základy Phi Silica](./06.phisilica.md)**
Závěrečná část představuje Phi Silica od Microsoftu, model pro použití přímo v zařízení, který je na podporovaných zařízeních dostupný prostřednictvím rozhraní Windows AI API. Tato část se věnuje:

- **Podpoře zařízení**: Postupu, jak ověřit aktuální požadavky na Windows a hardware
- **Výkonu**: Důvodům, proč naměřené hodnoty závisejí na zařízení, úloze a tom, zda inference využívá NPU, nebo GPU
- **Integraci pro vývojáře**: Odkazům na podporované rozhraní Windows AI API a jeho aktuální příklady

Tato část odkazuje na aktuální dokumentaci Windows a nepředpokládá pevně danou rychlost, hodnotu spotřeby energie ani sadu funkcí API.

## Komplexní výsledky učení

Po absolvování této základní kapitoly čtenáři získají odborné znalosti v těchto oblastech:

1. **Porozumění architekturám**: Hluboké porozumění různým filozofiím návrhu SLM a jejich důsledkům pro scénáře nasazení
2. **Vyvážení výkonu a efektivity**: Schopnost strategicky rozhodovat o výběru vhodných architektur modelů na základě výpočetních omezení a požadavků na výkon
3. **Flexibilita nasazení**: Porovnávání schopností modelů, hardwarových požadavků a licenčních podmínek napříč rodinami Phi, Qwen, Gemma, BitNet a μModel
4. **Perspektiva připravená na budoucnost**: Poznatky o vznikajících trendech v efektivních architekturách AI a jejich důsledcích pro strategie nasazení příští generace

## Zaměření na praktickou implementaci

Kapitola si po celou dobu zachovává silné praktické zaměření a zahrnuje:

- **Kompletní ukázky kódu**: Ukázky implementace připravené pro produkční prostředí pro každou modelovou rodinu, včetně postupů dolaďování, optimalizačních strategií a konfigurací nasazení
- **Komplexní srovnávací testy**: Podrobné porovnání výkonu různých architektur modelů včetně metrik efektivity, hodnocení schopností a optimalizace pro konkrétní případy použití
- **Zabezpečení v podnikovém prostředí**: Bezpečnostní implementace na produkční úrovni, strategie monitorování a osvědčené postupy pro spolehlivé nasazení
- **Integrace s rámci**: Praktické pokyny k integraci s oblíbenými rámci, včetně Hugging Face Transformers, vLLM, ONNX Runtime a specializovaných optimalizačních nástrojů

## Strategický plán dalšího vývoje technologií

Závěr kapitoly přináší výhledovou analýzu těchto témat:

- **Vývoj architektur**: Vznikající trendy v návrhu a optimalizaci efektivních modelů
- **Integrace hardwaru**: Pokroky ve specializovaných akcelerátorech AI a jejich vliv na strategie nasazení
- **Rozvoj ekosystému**: Snahy o standardizaci a zlepšování interoperability mezi různými modelovými rodinami
- **Přijetí v podnicích**: Strategické aspekty plánování nasazení AI v organizacích

## Scénáře použití v reálném světě

Každá část podrobně rozebírá praktické aplikace:

- **Mobilní zařízení a výpočetní prostředí na okraji sítě**: Optimalizované strategie nasazení v prostředích s omezenými zdroji
- **Podnikové aplikace**: Škálovatelná řešení pro business intelligence, automatizaci a zákaznické služby
- **Vzdělávací technologie**: Dostupná AI pro personalizované učení a tvorbu obsahu
- **Globální nasazení**: Vícejazyčné a mezikulturní aplikace AI

## Standardy technické vyspělosti

Kapitola klade důraz na implementaci připravenou pro produkční prostředí prostřednictvím:

- **Zvládnutí optimalizace**: Pokročilých technik kvantizace, optimalizace inference a správy prostředků
- **Monitorování výkonu**: Komplexního sběru metrik, výstražných systémů a analytiky výkonu
- **Implementace zabezpečení**: Bezpečnostních opatření na podnikové úrovni, ochrany soukromí a rámců zajišťujících soulad s předpisy
- **Plánování škálovatelnosti**: Strategií horizontálního i vertikálního škálování s ohledem na rostoucí výpočetní nároky

Tato základní kapitola je nezbytným předpokladem pro pokročilé strategie nasazení SLM a poskytuje teoretické znalosti i praktické schopnosti potřebné k úspěšné implementaci. Komplexní výklad zajišťuje, že čtenáři budou dobře připraveni činit informovaná rozhodnutí o architektuře a implementovat robustní a efektivní řešení AI, která splňují konkrétní požadavky jejich organizace a zároveň jim umožní připravit se na budoucí technologický vývoj.

Kapitola propojuje špičkový výzkum AI s praktickou realitou jejího nasazení a zdůrazňuje, že moderní architektury SLM mohou nabídnout výjimečný výkon a zároveň zůstat provozně efektivní, nákladově úsporné a šetrné k životnímu prostředí.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->