# Kapitola 04: Převod formátů modelů a kvantizace – přehled kapitoly

Nástup EdgeAI učinil z převodu formátů modelů a kvantizace nezbytné technologie pro nasazování pokročilých funkcí strojového učení na zařízeních s omezenými prostředky. Tato obsáhlá kapitola nabízí kompletního průvodce porozuměním modelům pro nasazení na okrajových zařízeních, jejich implementací a optimalizací.

## 📚 Struktura kapitoly a studijní plán

Kapitola je rozdělena do sedmi navazujících částí, z nichž každá staví na předchozí a společně poskytují komplexní přehled optimalizace modelů pro edge computing:

---

## [Část 1: Základy převodu formátů modelů a kvantizace](./01.Introduce.md)

### 🎯 Přehled
Tato úvodní část představuje teoretický rámec optimalizace modelů v prostředích edge computingu. Zabývá se rozsahem kvantizace od přesnosti 1 bit až po 8 bitů a klíčovými strategiemi převodu formátů.

**Klíčová témata:**
- Rámec klasifikace přesnosti (ultranízká, nízká a střední přesnost)
- Výhody a případy použití formátů GGUF a ONNX
- Přínosy kvantizace pro provozní efektivitu a flexibilitu nasazení
- Výkonnostní benchmarky a srovnání paměťových nároků

**Výsledky vzdělávání:**
- Porozumět rozsahům a klasifikacím kvantizace
- Rozpoznat vhodné techniky převodu formátů
- Osvojit si pokročilé strategie optimalizace pro nasazení na okrajových zařízeních

---

## [Část 2: Průvodce implementací Llama.cpp](./02.Llamacpp.md)

### 🎯 Přehled
Komplexní návod k implementaci Llama.cpp, výkonného frameworku v jazyce C++, který umožňuje efektivní inferenci velkých jazykových modelů s minimálními nároky na nastavení napříč různými hardwarovými konfiguracemi.

**Klíčová témata:**
- Instalace v prostředích Windows, macOS a Linux
- Převod do formátu GGUF a různé úrovně kvantizace (Q2_K až Q8_0)
- Hardwarová akcelerace pomocí CUDA, Metal, OpenCL a Vulkan
- Integrace s Pythonem a strategie nasazení v produkčním prostředí

**Výsledky vzdělávání:**
- Zvládnout instalaci napříč platformami a sestavení ze zdrojového kódu
- Implementovat techniky kvantizace a optimalizace modelů
- Nasazovat modely v režimu serveru s integrací REST API

---

## [Část 3: Sada nástrojů Microsoft Olive pro optimalizaci](./03.MicrosoftOlive.md)

### 🎯 Přehled
Představení Microsoft Olive, sady nástrojů pro optimalizaci modelů zohledňující hardware, která obsahuje více než 40 vestavěných optimalizačních komponent a je určena pro nasazení modelů na podnikové úrovni na různých hardwarových platformách.

**Klíčová témata:**
- Funkce automatické optimalizace s dynamickou i statickou kvantizací
- Optimalizace zohledňující hardware pro nasazení na CPU, GPU a NPU
- Podpora oblíbených modelů (Llama, Phi, Qwen, Gemma) ihned po instalaci
- Podniková integrace s Azure ML a produkčními pracovními postupy

**Výsledky vzdělávání:**
- Využívat automatizovanou optimalizaci pro různé architektury modelů
- Implementovat strategie nasazení napříč platformami
- Vytvářet optimalizační procesy připravené pro podnikové nasazení

---

## [Část 4: Sada nástrojů OpenVINO pro optimalizaci](./04.openvino.md)

### 🎯 Přehled
Komplexní představení sady nástrojů Intel OpenVINO, platformy s otevřeným zdrojovým kódem pro nasazování výkonných řešení AI v cloudu, místním prostředí i na okrajových zařízeních, s pokročilými možnostmi rámce Neural Network Compression Framework (NNCF) pro pokročilou kompresi neuronových sítí.

**Klíčová témata:**
- Nasazení napříč platformami s hardwarovou akcelerací (CPU, GPU, VPU, akcelerátory AI)
- Rámec Neural Network Compression Framework (NNCF) pro pokročilou kvantizaci a prořezávání
- OpenVINO GenAI pro optimalizaci a nasazení velkých jazykových modelů
- Možnosti modelového serveru na podnikové úrovni a škálovatelné strategie nasazení

**Výsledky vzdělávání:**
- Zvládnout pracovní postupy převodu a optimalizace modelů v OpenVINO
- Implementovat pokročilé techniky kvantizace pomocí NNCF
- Nasazovat optimalizované modely na různém hardwaru pomocí Model Server

---

## [Část 5: Podrobný průvodce frameworkem Apple MLX](./05.AppleMLX.md)

### 🎯 Přehled
Komplexní přehled frameworku Apple MLX, přelomového frameworku navrženého speciálně pro efektivní strojové učení na čipech Apple Silicon, se zaměřením na možnosti práce s velkými jazykovými modely a jejich lokální nasazení.

**Klíčová témata:**
- Výhody architektury jednotné paměti a Metal Performance Shaders
- Podpora modelů LLaMA, Mistral, Phi-3, Qwen a Code Llama
- Doladění LoRA pro efektivní přizpůsobení modelů
- Integrace s Hugging Face a podpora kvantizace (4bitová a 8bitová)

**Výsledky vzdělávání:**
- Zvládnout optimalizaci pro Apple Silicon při nasazování LLM
- Implementovat techniky dolaďování a přizpůsobení modelů
- Vytvářet podnikové aplikace AI s rozšířenými funkcemi ochrany soukromí

---

## [Část 6: Syntéza pracovních postupů vývoje Edge AI](./06.workflow-synthesis.md)

### 🎯 Přehled
Komplexní syntéza všech optimalizačních frameworků do jednotných pracovních postupů, rozhodovacích matic a osvědčených postupů pro produkční nasazení Edge AI na různých platformách a pro různé případy použití, včetně mobilních, desktopových a cloudových prostředí.

**Klíčová témata:**
- Architektura jednotného pracovního postupu propojující více optimalizačních frameworků
- Rozhodovací stromy pro výběr frameworku a analýza kompromisů ve výkonu
- Ověření připravenosti pro produkční prostředí a komplexní strategie nasazení
- Strategie přípravy na budoucnost pro nově vznikající hardware a architektury modelů

**Výsledky vzdělávání:**
- Zvládnout systematický výběr frameworku na základě požadavků a omezení
- Implementovat produkční procesy Edge AI s komplexním monitorováním
- Navrhovat přizpůsobivé pracovní postupy, které se vyvíjejí spolu s novými technologiemi a požadavky

---

## [Část 7: Sada nástrojů Qualcomm QNN pro optimalizaci](./07.QualcommQNN.md)

### 🎯 Přehled
Komplexní představení Qualcomm QNN (Qualcomm Neural Network), jednotného frameworku pro inferenci AI, který využívá heterogenní výpočetní architekturu Qualcommu včetně NPU Hexagon, GPU Adreno a CPU Kryo a zajišťuje maximální výkon i energetickou účinnost na mobilních zařízeních a zařízeních edge.

**Klíčová témata:**
- Heterogenní výpočty s jednotným přístupem k NPU, GPU a CPU
- Optimalizace zohledňující hardware pro platformy Snapdragon s inteligentním rozdělováním úloh
- Pokročilé techniky kvantizace (INT8, INT16, smíšená přesnost) pro nasazení na mobilních zařízeních
- Energeticky úsporná inference optimalizovaná pro zařízení napájená z baterie a aplikace v reálném čase

**Výsledky vzdělávání:**
- Zvládnout hardwarovou akceleraci Qualcommu pro nasazení AI v mobilních zařízeních
- Implementovat strategie energeticky úsporné optimalizace pro edge computing
- Nasazovat modely připravené pro produkční prostředí v celém ekosystému Qualcommu s optimálním výkonem

---

## 🎯 Výsledky vzdělávání v této kapitole

Po dokončení této obsáhlé kapitoly čtenáři dosáhnou těchto výsledků:

### **Technická odbornost**
- Hluboké porozumění rozsahům kvantizace a jejich praktickému využití
- Praktické zkušenosti s několika optimalizačními frameworky
- Dovednosti potřebné k produkčnímu nasazení v prostředích edge computingu

### **Strategické porozumění**
- Schopnost vybírat optimalizace s ohledem na hardware
- Informované rozhodování o kompromisech ve výkonu
- Strategie nasazení a monitorování připravené pro podnikové prostředí

### **Výkonnostní benchmarky**

| Framework | Kvantizace | Využití paměti | Zvýšení rychlosti | Případ použití |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4 GB | 2–3× | Nasazení napříč platformami |
| Olive | INT4 | snížení o 60–75 % | 2–6× | Podnikové pracovní postupy |
| OpenVINO | INT8/INT4 | snížení o 50–75 % | 2–5× | Optimalizace hardwaru Intel |
| QNN | INT8/INT4 | snížení o 50–80 % | 5–15× | Mobilní zařízení Qualcomm/edge |
| MLX | 4bitová | ~4 GB | 2–4× | Optimalizace pro Apple Silicon |

## 🚀 Další kroky a pokročilé aplikace

- [Volitelné cvičení: Spuštění kvantizovaných jazykových modelů na NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Spusťte kvantizovaný model GGUF na CPU ARM64 pomocí llama.cpp a vyzkoušejte také
  samostatný benchmark ONNX s nastavením CPU a poskytovatele Neutron.

Tato kapitola poskytuje úplné základy pro:
- Vývoj vlastních modelů pro konkrétní oblasti
- Výzkum optimalizace edge AI
- Vývoj komerčních aplikací AI
- Rozsáhlá podniková nasazení edge AI

Poznatky z těchto sedmi částí představují komplexní sadu nástrojů pro orientaci v rychle se vyvíjející oblasti optimalizace a nasazování modelů edge AI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->