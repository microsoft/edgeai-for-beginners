# Kapitola 04: Konverzia formátov modelov a kvantizácia – prehľad kapitoly

Nástup EdgeAI spôsobil, že konverzia formátov modelov a kvantizácia sa stali nevyhnutnými technológiami na nasadzovanie pokročilých možností strojového učenia v zariadeniach s obmedzenými zdrojmi. Táto komplexná kapitola ponúka úplného sprievodcu porozumením modelom určeným na nasadenie na okrajových zariadeniach, ich implementáciou a optimalizáciou.

## 📚 Štruktúra kapitoly a postup učenia

Kapitola je rozdelená na sedem nadväzujúcich častí, z ktorých každá stavia na predchádzajúcej a spoločne vytvárajú komplexný prehľad optimalizácie modelov pre okrajové výpočty:

---

## [Časť 1: Základy konverzie formátov modelov a kvantizácie](./01.Introduce.md)

### 🎯 Prehľad
Táto úvodná časť predstavuje teoretický rámec optimalizácie modelov v prostrediach okrajových výpočtov. Zaoberá sa rozsahom kvantizácie od 1-bitovej do 8-bitovej presnosti a kľúčovými stratégiami konverzie formátov.

**Kľúčové témy:**
- Rámec klasifikácie presnosti (ultra nízka, nízka, stredná presnosť)
- Výhody formátov GGUF a ONNX a ich prípady použitia
- Výhody kvantizácie z hľadiska prevádzkovej efektívnosti a flexibility nasadenia
- Výkonnostné porovnania a porovnanie pamäťovej náročnosti

**Výsledky učenia:**
- Porozumieť rozsahom a klasifikáciám kvantizácie
- Určiť vhodné techniky konverzie formátov
- Osvojiť si pokročilé stratégie optimalizácie pre nasadenie na okrajových zariadeniach

---

## [Časť 2: Sprievodca implementáciou Llama.cpp](./02.Llamacpp.md)

### 🎯 Prehľad
Komplexný návod na implementáciu Llama.cpp, výkonného frameworku v jazyku C++, ktorý umožňuje efektívne odvodzovanie pomocou veľkých jazykových modelov s minimálnym nastavovaním v rôznych hardvérových konfiguráciách.

**Kľúčové témy:**
- Inštalácia v systémoch Windows, macOS a Linux
- Konverzia formátu GGUF a rôzne úrovne kvantizácie (Q2_K až Q8_0)
- Hardvérová akcelerácia pomocou CUDA, Metal, OpenCL a Vulkan
- Integrácia s Pythonom a stratégie nasadenia do produkčného prostredia

**Výsledky učenia:**
- Zvládnuť inštaláciu na rôznych platformách a zostavenie zo zdrojového kódu
- Implementovať techniky kvantizácie a optimalizácie modelov
- Nasadiť modely v režime servera s integráciou REST API

---

## [Časť 3: Sada nástrojov na optimalizáciu Microsoft Olive](./03.MicrosoftOlive.md)

### 🎯 Prehľad
Predstavenie nástroja Microsoft Olive, súpravy nástrojov na optimalizáciu zohľadňujúcu hardvér s viac než 40 vstavanými optimalizačnými komponentmi, určenej na nasadzovanie modelov na podnikovej úrovni na rôznych hardvérových platformách.

**Kľúčové témy:**
- Funkcie automatickej optimalizácie s dynamickou a statickou kvantizáciou
- Inteligentná optimalizácia zohľadňujúca hardvér pri nasadení na CPU, GPU a NPU
- Podpora obľúbených modelov (Llama, Phi, Qwen, Gemma) priamo po inštalácii
- Podniková integrácia s Azure ML a produkčnými pracovnými postupmi

**Výsledky učenia:**
- Využívať automatizovanú optimalizáciu pre rôzne architektúry modelov
- Implementovať stratégie nasadenia naprieč platformami
- Zaviesť optimalizačné procesy pripravené na podnikové použitie

---

## [Časť 4: Súprava nástrojov na optimalizáciu OpenVINO](./04.openvino.md)

### 🎯 Prehľad
Komplexné predstavenie súpravy nástrojov OpenVINO od spoločnosti Intel, open source platformy na nasadzovanie výkonných riešení umelej inteligencie v cloude, lokálnych dátových centrách aj na okrajových zariadeniach, s pokročilým frameworkom na kompresiu neurónových sietí (NNCF) .

**Kľúčové témy:**
- Nasadenie naprieč platformami s hardvérovou akceleráciou (CPU, GPU, VPU, akcelerátory AI)
- Framework na kompresiu neurónových sietí (NNCF) na pokročilú kvantizáciu a prerezávanie
- OpenVINO GenAI na optimalizáciu a nasadzovanie veľkých jazykových modelov
- Možnosti servera modelov na podnikovej úrovni a škálovateľné stratégie nasadenia

**Výsledky učenia:**
- Zvládnuť pracovné postupy konverzie a optimalizácie modelov v OpenVINO
- Implementovať pokročilé techniky kvantizácie pomocou NNCF
- Nasadzovať optimalizované modely na rôznych hardvérových platformách pomocou Model Server

---

## [Časť 5: Podrobný pohľad na framework Apple MLX](./05.AppleMLX.md)

### 🎯 Prehľad
Komplexné predstavenie Apple MLX, prelomového frameworku navrhnutého špeciálne na efektívne strojové učenie na čipoch Apple Silicon, so zameraním na možnosti veľkých jazykových modelov a lokálne nasadenie.

**Kľúčové témy:**
- Výhody architektúry zjednotenej pamäte a Metal Performance Shaders
- Podpora modelov LLaMA, Mistral, Phi-3, Qwen a Code Llama
- Doladenie LoRA na efektívne prispôsobenie modelov
- Integrácia s Hugging Face a podpora kvantizácie (4-bitová a 8-bitová)

**Výsledky učenia:**
- Zvládnuť optimalizáciu pre Apple Silicon pri nasadzovaní LLM
- Implementovať techniky dolaďovania a prispôsobovania modelov
- Vytvárať podnikové aplikácie AI s rozšírenými funkciami ochrany súkromia

---

## [Časť 6: Syntéza pracovných postupov vývoja Edge AI](./06.workflow-synthesis.md)

### 🎯 Prehľad
Komplexná syntéza všetkých optimalizačných frameworkov do jednotných pracovných postupov, rozhodovacích matíc a osvedčených postupov na produkčné nasadzovanie Edge AI na rôznych platformách a v rôznych prípadoch použitia vrátane mobilných, desktopových a cloudových prostredí.

**Kľúčové témy:**
- Architektúra jednotného pracovného postupu, ktorá integruje viacero optimalizačných frameworkov
- Rozhodovacie stromy na výber frameworku a analýza kompromisov vo výkone
- Overovanie pripravenosti na produkčné nasadenie a komplexné stratégie nasadzovania
- Stratégie pripravenosti na budúcnosť pre vznikajúci hardvér a architektúry modelov

**Výsledky učenia:**
- Zvládnuť systematický výber frameworku na základe požiadaviek a obmedzení
- Implementovať produkčné procesy Edge AI s komplexným monitorovaním
- Navrhovať prispôsobiteľné pracovné postupy, ktoré sa vyvíjajú spolu s novými technológiami a požiadavkami

---

## [Časť 7: Súprava nástrojov na optimalizáciu Qualcomm QNN](./07.QualcommQNN.md)

### 🎯 Prehľad
Komplexné predstavenie Qualcomm QNN (Qualcomm Neural Network), jednotného frameworku na odvodzovanie pomocou AI, ktorý využíva heterogénnu výpočtovú architektúru spoločnosti Qualcomm vrátane NPU Hexagon, GPU Adreno a CPU Kryo, aby zabezpečil maximálny výkon a energetickú efektívnosť v mobilných zariadeniach a zariadeniach na okraji siete.

**Kľúčové témy:**
- Heterogénne výpočty so zjednoteným prístupom k NPU, GPU a CPU
- Hardvérovo orientovaná optimalizácia pre platformy Snapdragon s inteligentným rozdeľovaním pracovnej záťaže
- Pokročilé techniky kvantizácie (INT8, INT16, zmiešaná presnosť) pre nasadenie v mobilných zariadeniach
- Energeticky úsporné odvodzovanie optimalizované pre zariadenia napájané batériou a aplikácie v reálnom čase

**Výsledky učenia:**
- Zvládnuť hardvérovú akceleráciu Qualcomm pri nasadzovaní AI v mobilných zariadeniach
- Implementovať stratégie energeticky úspornej optimalizácie pre okrajové výpočty
- Nasadzovať produkčne pripravené modely v ekosystéme Qualcomm s optimálnym výkonom

---

## 🎯 Výsledky učenia v kapitole

Po dokončení tejto komplexnej kapitoly čitatelia dosiahnu tieto výsledky:

### **Technické znalosti**
- Hlboké porozumenie rozsahom kvantizácie a ich praktickým využitiam
- Praktické skúsenosti s viacerými optimalizačnými frameworkmi
- Zručnosti potrebné na produkčné nasadenie v prostrediach okrajových výpočtov

### **Strategické porozumenie**
- Schopnosť vyberať optimalizácie zohľadňujúce hardvér
- Informované rozhodovanie o kompromisoch vo výkone
- Stratégie nasadzovania a monitorovania pripravené na podnikové použitie

### **Výkonnostné porovnania**

| Framework | Kvantizácia | Využitie pamäte | Zvýšenie rýchlosti | Prípad použitia |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4 GB | 2–3× | Nasadenie naprieč platformami |
| Olive | INT4 | zníženie o 60–75 % | 2–6× | Podnikové pracovné postupy |
| OpenVINO | INT8/INT4 | zníženie o 50–75 % | 2–5× | Optimalizácia hardvéru Intel |
| QNN | INT8/INT4 | zníženie o 50–80 % | 5–15× | Mobilné zariadenia Qualcomm/na okraji siete |
| MLX | 4-bitová | ~4 GB | 2–4× | Optimalizácia pre Apple Silicon |

## 🚀 Ďalšie kroky a pokročilé aplikácie

- [Voliteľné laboratórne cvičenie: Spúšťanie kvantizovaných jazykových modelov na zariadení NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Spustite kvantizovaný model GGUF na procesore ARM64 pomocou llama.cpp a vyskúšajte samostatné porovnávacie testovanie ONNX
  s nastaveniami poskytovateľa CPU a Neutron.

Táto kapitola poskytuje úplné základy pre:
- Vývoj vlastných modelov pre konkrétne oblasti
- Výskum optimalizácie okrajovej AI
- Vývoj komerčných aplikácií AI
- Rozsiahle podnikové nasadenia okrajovej AI

Poznatky z týchto siedmich častí poskytujú komplexnú súpravu nástrojov na orientáciu v rýchlo sa vyvíjajúcej oblasti optimalizácie a nasadzovania modelov okrajovej AI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->