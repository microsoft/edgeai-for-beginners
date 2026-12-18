# Kapitola 05: SLMOps – komplexní průvodce provozem malých jazykových modelů

## Přehled

SLMOps (Provoz malých jazykových modelů) představuje revoluční přístup k nasazování AI, který klade důraz na efektivitu, nákladovou dostupnost a možnosti výpočtů na okraji sítě. Tento komplexní průvodce pokrývá celý životní cyklus provozu SLM, od základních konceptů až po nasazení připravená pro produkční prostředí.

---

## [Část 1: Úvod do SLMOps](./01.IntroduceSLMOps.md)

**Revoluce v provozu AI na okraji sítě**

Tato úvodní kapitola představuje posun paradigmatu od tradičního provozu rozsáhlé AI k provozu malých jazykových modelů (SLMOps). Zjistíte, jak SLMOps řeší zásadní výzvy spojené s nasazováním AI ve velkém měřítku při zachování nákladové efektivity a souladu s požadavky na ochranu soukromí.

**Co se naučíte:**
- Vznik a význam SLMOps v moderní strategii AI
- Jak SLM překonávají propast mezi výkonem a efektivním využíváním zdrojů
- Základní provozní principy včetně inteligentní správy zdrojů a architektury, která klade ochranu soukromí na první místo
- Výzvy při implementaci v praxi a jejich řešení
- Strategický dopad na podnikání a konkurenční výhody

**Klíčové poznatky:** SLMOps zpřístupňuje nasazování AI širšímu okruhu organizací tím, že umožňuje využívat pokročilé možnosti zpracování jazyka i organizacím s omezenou technickou infrastrukturou, a přináší tak rychlejší vývojové cykly a předvídatelnější provozní náklady.

---

## [Část 2: Destilace modelů – od teorie k praxi](./02.SLMOps-Distillation.md)

**Tvorba efektivních modelů přenosem znalostí**

Destilace modelů je klíčovou technikou pro tvorbu menších a efektivnějších modelů, které si zachovávají výkonnost svých větších protějšků. Tato kapitola nabízí komplexní návod k implementaci pracovních postupů destilace, při nichž se znalosti přenášejí z velkých učitelských modelů do kompaktních žákovských modelů.

**Co se naučíte:**
- Základní koncepty a přínosy destilace modelů
- Dvoustupňový proces destilace: generování syntetických dat a trénování žákovského modelu
- Praktické strategie implementace s využitím nejmodernějších modelů, jako jsou DeepSeek V3 a Phi-4-mini
- Pracovní postupy destilace v Azure ML s praktickými příklady
- Osvědčené postupy pro ladění hyperparametrů a strategie vyhodnocování
- Případové studie z praxe dokládající významné snížení nákladů a zlepšení výkonu

**Klíčové poznatky:** Destilace modelů umožňuje organizacím zkrátit dobu inferování o 85 % a snížit nároky na paměť o 95 % při zachování 92 % přesnosti původního modelu, díky čemuž lze pokročilé možnosti AI prakticky nasadit.

---

## [Část 3: Doladění – přizpůsobení modelů konkrétním úlohám](./03.SLMOps-Finetuing.md)

**Přizpůsobení předtrénovaných modelů vašim specifickým požadavkům**

Doladění mění univerzální modely ve specializovaná řešení přizpůsobená vašim konkrétním případům použití a oborům. Tato kapitola pokrývá vše od základních úprav parametrů až po pokročilé techniky, jako jsou LoRA a QLoRA, které umožňují efektivní přizpůsobení modelů.

**Co se naučíte:**
- Komplexní přehled metod doladění a jejich využití
- Různé typy doladění: úplné doladění, doladění efektivní z hlediska parametrů (PEFT), a přístupy specifické pro jednotlivé úlohy
- Praktická implementace s využitím Microsoft Olive a konkrétních příkladů
- Pokročilé techniky včetně trénování s více adaptéry a optimalizace hyperparametrů
- Osvědčené postupy pro přípravu dat, konfiguraci trénování a správu zdrojů
- Běžné výzvy a osvědčená řešení pro úspěšné projekty doladění

**Klíčové poznatky:** Doladění pomocí nástrojů, jako je Microsoft Olive, umožňuje organizacím efektivně přizpůsobovat předtrénované modely konkrétním potřebám a zároveň optimalizovat jejich výkon a nároky na zdroje, čímž zpřístupňuje nejmodernější AI pro širokou škálu aplikací.

---

## [Část 4: Nasazení – implementace modelů připravených pro produkční prostředí](./04.SLMOps.Deployment.md)

**Nasazení doladěných modelů do produkčního prostředí pomocí Foundry Local**

Závěrečná kapitola se zaměřuje na zásadní fázi nasazení a věnuje se převodu modelů, kvantizaci a konfiguraci pro produkční prostředí. Naučíte se nasazovat doladěné kvantizované modely pomocí Foundry Local pro dosažení optimálního výkonu a využití zdrojů.

**Co se naučíte:**
- Kompletní postup přípravy prostředí a instalace nástrojů
- Techniky převodu a kvantizace modelů pro různé scénáře nasazení
- Konfigurace nasazení ve Foundry Local s optimalizacemi specifickými pro jednotlivé modely
- Metodiky benchmarkování výkonu a ověřování kvality
- Řešení běžných problémů při nasazení a strategie optimalizace
- Osvědčené postupy pro monitorování a údržbu produkčního prostředí

**Klíčové poznatky:** Správná konfigurace nasazení s využitím technik kvantizace může zmenšit model až o 75 % při zachování přijatelné kvality, což umožňuje efektivní nasazení do produkčního prostředí na různých hardwarových konfiguracích.

---

## Začínáme

Tento průvodce vás provede celou cestou SLMOps, od pochopení základních konceptů až po implementaci nasazení připravených pro produkční prostředí. Každá kapitola navazuje na předchozí a přináší jak teoretické znalosti, tak praktické dovednosti potřebné k implementaci.

Ať už jste datový vědec, který chce optimalizovat nasazování modelů, inženýr DevOps implementující provoz AI, nebo technický vedoucí hodnotící SLMOps pro svou organizaci, tento komplexní průvodce vám poskytne znalosti a nástroje potřebné k úspěšné implementaci provozu malých jazykových modelů.

**Jste připraveni začít?** Začněte kapitolou 1, kde se seznámíte se základními principy SLMOps a získáte základy pro pokročilé implementační techniky popsané v následujících kapitolách.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->