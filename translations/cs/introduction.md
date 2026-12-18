# Úvod do Edge AI pro začátečníky

![Úvod do Edge AI](../../translated_images/cs/cover.eb18d1b9605d754b.webp)

Vítejte na cestě k **umělé inteligenci na okraji sítě** – revolučnímu přístupu, který přináší výkon AI přímo tam, kde vznikají data a kde je třeba přijímat rozhodnutí. Tento úvod vám poskytne základy pro pochopení toho, proč Edge AI představuje budoucnost inteligentních výpočtů a jak zvládnout její implementaci.

## Co je Edge AI?

Edge AI představuje zásadní odklon od tradičního zpracování AI v cloudu směrem k **lokální inteligenci přímo v zařízení**. Místo odesílání dat na vzdálené servery zpracovává Edge AI informace přímo v koncových zařízeních – chytrých telefonech, senzorech IoT, průmyslových zařízeních, autonomních vozidlech a vestavěných systémech.

### Paradigma Edge AI

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Když aplikace provádí inferenci lokálně namísto volání cloudové služby, může se vyhnout síťovému zpoždění způsobenému cestou tam a zpět:
- **Nižší latence** pokud jsou model a potřebná data dostupné lokálně; skutečná doba odezvy závisí na zařízení a pracovní zátěži
- **Větší kontrola nad daty** protože je aplikace může zpracovávat lokálně, místo aby je odesílala do cloudové služby
- **Provoz bez připojení** pokud aplikace, model a jeho závislosti nevyžadují síťové připojení
- **Menší objem přenášených dat** a potenciálně nižší využití cloudových výpočtů, vyvážené náklady na místní hardware, energii a údržbu

## Proč je Edge AI důležitá právě teď

### Dokonalá souhra inovací

Spojení tří technologických trendů způsobilo, že Edge AI je nejen možná, ale i nezbytná:

1. **Revoluce hardwaru**: Moderní čipové sady (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) nyní do kompaktních a energeticky úsporných zařízení začleňují akceleraci AI
2. **Optimalizace modelů**: Malé jazykové modely (SLM) mohou snížit nároky na nasazení, ale kvalita a spotřeba zdrojů závisí na modelu, úloze, hardwaru a způsobu optimalizace
3. **Poptávka v reálném světě**: Odvětví potřebují okamžitou, soukromou a spolehlivou AI, kterou cloudová řešení nedokážou poskytnout

### Klíčové obchodní faktory

**Ochrana soukromí a soulad s předpisy**
- Zdravotnictví: Chraňte informace o pacientech a dodržujte požadavky platné pro danou organizaci a nasazení
- Finance: Uplatňujte požadavky na správu a umístění dat při zpracování transakcí
- Výroba: Chraňte provozní a důvěrná data před neoprávněným přístupem

**Požadavky na výkon**
- Autonomní vozidla: Rozhodování během milisekund, na němž závisí životy
- Průmyslová automatizace: Kontrola kvality a bezpečnostní dohled v reálném čase
- Hry a AR/VR: Pohlcující zážitky vyžadují nulovou vnímatelnou latenci

**Ekonomická efektivita**
- Telekomunikace: Lokální zpracování milionů odečtů ze senzorů IoT
- Maloobchod: Analýza v prodejnách bez enormních nákladů na přenos dat
- Chytrá města: Distribuovaná inteligence napříč tisíci zařízeními

## Odvětví proměněná Edge AI

### 🏭 **Výroba a Průmysl 4.0**
- **Prediktivní údržba**: Modely AI v průmyslových zařízeních předpovídají poruchy dříve, než nastanou
- **Kontrola kvality**: Detekce vad na výrobních linkách v reálném čase
- **Bezpečnostní dohled**: Okamžitá detekce nebezpečí a reakce na ně
- **Dodavatelský řetězec**: Inteligentní správa zásob v každém uzlu

**Příklad použití**: Lokální model může analyzovat data ze senzorů zařízení a pomáhat odhalovat stavy, které by měl prověřit tým údržby.

### 🏥 **Zdravotnictví a zdravotnická zařízení**
- **Diagnostické zobrazování**: Analýza rentgenových a MRI snímků pomocí AI přímo v místě péče
- **Monitorování pacientů**: Průběžné hodnocení zdravotního stavu prostřednictvím nositelných zařízení
- **Asistence při operacích**: Vedení v reálném čase během zákroků
- **Objevování léčiv**: Lokální zpracování molekulárních simulací

**Příklad použití**: Zobrazovací proces může spouštět model v blízkosti zařízení a pomáhat upřednostňovat snímky ke klinickému posouzení. Každé klinické použití vyžaduje náležitou validaci a dohled.

### 🚗 **Autonomní systémy a doprava**
- **Samořídicí vozidla**: Rozhodování ve zlomku sekundy pro navigaci a bezpečnost
- **Řízení dopravy**: Inteligentní řízení křižovatek a plynulosti provozu
- **Provoz vozového parku**: Optimalizace tras a sledování stavu vozidel v reálném čase
- **Logistika**: Autonomní skladové roboty a doručovací systémy

**Příklad použití**: Vozidlo může lokálně zpracovávat data ze senzorů a podporovat tak navigaci a asistenční funkce pro řidiče. Bezpečnostně kritické systémy vyžadují důkladnou validaci.

### 🏙️ **Chytrá města a infrastruktura**
- **Veřejná bezpečnost**: Detekce hrozeb a zásah v nouzových situacích v reálném čase
- **Hospodaření s energií**: Optimalizace chytrých sítí a integrace obnovitelné energie
- **Monitorování životního prostředí**: Sledování kvality ovzduší, hlukového znečištění a klimatu
- **Městské plánování**: Analýza plynulosti dopravy a optimalizace infrastruktury

**Příklad použití**: Dopravní systém může lokálně zpracovávat data z kamer nebo senzorů a sdílet pouze informace potřebné k řízení dopravy.

### 📱 **Spotřební technologie a mobilní zařízení**
- **AI v chytrých telefonech**: Vylepšené fotografování, hlasoví asistenti a personalizace
- **Chytrá domácnost**: Inteligentní automatizace a bezpečnostní systémy
- **Nositelná zařízení**: Sledování zdraví a optimalizace kondice
- **Hry**: Vylepšování grafiky a optimalizace hraní v reálném čase

**Příklad použití**: Telefony a počítače mohou lokálně spouštět obrazové a jazykové modely pro funkce, jako je vylepšení obrázků nebo překlad.

## Malé jazykové modely: motor Edge AI

### Co jsou malé jazykové modely (SLM)?

Malé jazykové modely (SLM) jsou jazykové modely navržené nebo upravené tak, aby využívaly méně zdrojů než mnohé velké jazykové modely. Jejich velikost a schopnosti se liší podle modelu:

- **Phi-4**: Člen modelové řady se 14 miliardami parametrů, určený pro úlohy uvažování a práce s jazykem
- **Gemma 3**: Modelová řada společnosti Google, jejíž varianty se liší velikostí i schopnostmi
- **Mistral**: Řada jazykových modelů; ověřte si licenci a požadavky na nasazení vybraného modelu
- **Qwen**: Vícejazyčná modelová řada, jejíž schopnosti a licence se liší podle verze

### Výhody SLM

| Vlastnost | Velké jazykové modely | Malé jazykové modely |
|------------|----------------------|----------------------|
| **Velikost** | Často velké, ale liší se podle modelu | Často menší, ale liší se podle modelu |
| **Paměť** | Závisí na modelu, kontextu a konfiguraci obsluhy | Závisí na modelu, kvantizaci, kontextu a běhovém prostředí |
| **Rychlost inference** | Změřte ji pro daný model a pracovní zátěž | Změřte ji na cílovém zařízení a při dané pracovní zátěži |
| **Nasazení** | Obvykle se hostují na serverech | Mohou běžet na počítačích, telefonech nebo vestavěných zařízeních, která splňují jejich požadavky |
| **Náklady** | Mohou zahrnovat průběžné náklady na hosting a používání | Odstraňují některé náklady na cloudovou inferenci, ale stále spotřebovávají místní hardware a energii |
| **Ochrana soukromí** | Způsob nakládání s daty závisí na službě a konfiguraci | Lokální zpracování může uchovávat data v zařízení, pokud je tak aplikace nakonfigurována |

### Ověřte si skutečný výkon

SLM mohou vykonávat užitečné úlohy i na hardwaru s omezenými zdroji, ale neexistuje jediný údaj o výkonu platný pro všechny modely a úlohy. Porovnejte kandidáty na reprezentativních zadáních a změřte latenci, kvalitu a spotřebu zdrojů na hardwaru, na kterém plánujete nasazení.

V závislosti na modelu a běhovém prostředí mohou aplikace SLM podporovat konverzaci, asistenci při programování, překlad a sumarizaci dokumentů.

## Cíle výuky

Po absolvování kurzu EdgeAI pro začátečníky budete umět:

### 🎯 **Základní znalosti**
- Porozumět technickým a obchodním faktorům, které stojí za zaváděním Edge AI
- Porovnat architektury AI na okraji sítě a v cloudu a jejich vhodné případy použití
- Rozpoznat vlastnosti a schopnosti různých řad SLM
- Analyzovat hardwarové požadavky na nasazení Edge AI

### 🛠️ **Technické dovednosti**
- Nasazovat SLM na různých platformách (Windows, mobilní zařízení, vestavěné systémy, hybridní prostředí cloud–edge)
- Optimalizovat modely s ohledem na omezení okrajových zařízení pomocí kvantizace, prořezávání a komprese
- Implementovat aplikace Edge AI připravené pro produkční provoz, včetně monitorování a škálování
- Vytvářet systémy s více agenty a rámce pro volání funkcí pro komplexní pracovní postupy

### 🏗️ **Praktická implementace**
- Vytvářet chatovací aplikace s lokálním přepínáním modelů a správou konverzací
- Vyvíjet systémy RAG (generování rozšířené o vyhledávání) s lokálním zpracováním dokumentů
- Vytvářet směrovače modelů, které inteligentně vybírají mezi specializovanými modely AI
- Navrhovat rámce API se streamováním, monitorováním stavu a ošetřením chyb

### 🚀 **Nasazení do produkčního prostředí**
- Zavádět procesy SLMOps pro verzování, testování a nasazování modelů
- Uplatňovat osvědčené bezpečnostní postupy pro aplikace Edge AI
- Navrhovat škálovatelné architektury vyvažující zpracování na okraji sítě a v cloudu
- Vytvářet strategie monitorování a údržby systémů Edge AI v produkčním prostředí

## Výsledky učení

Po absolvování kurzu budete připraveni:

### **Technická odbornost**
✅ **Nasazovat řešení Edge AI připravená pro produkční provoz** na platformách Windows, mobilních a vestavěných platformách  
✅ **Vyhodnocovat optimalizaci modelů s ohledem na omezení okrajových zařízení**, včetně jejího vlivu na velikost, latenci a kvalitu plnění úloh
✅ **Vytvářet inteligentní agentní systémy** s voláním funkcí a orchestrací více modelů  
✅ **Vytvářet škálovatelné hybridní architektury edge–cloud** pro podnikové aplikace

### **Využití v průmyslu**
✅ **Navrhovat řešení pro výrobu** pro prediktivní údržbu a kontrolu kvality  
✅ **Vyvíjet aplikace pro zdravotnictví** se zpracováním údajů o pacientech v souladu s požadavky na ochranu soukromí  
✅ **Vytvářet automobilové systémy** pro rozhodování v reálném čase a bezpečnost  
✅ **Vytvářet infrastrukturu chytrých měst** pro monitorování dopravy, bezpečnosti a životního prostředí

### **Kariérní růst**
✅ **Architekt řešení Edge AI**: Navrhovat komplexní strategie Edge AI  
✅ **Inženýr strojového učení (specializace na edge zařízení)**: Optimalizovat a nasazovat modely pro prostředí edge  
✅ **Vývojář AI pro IoT**: Vytvářet inteligentní systémy IoT s lokálním zpracováním  
✅ **Vývojář mobilní AI**: Vytvářet mobilní aplikace s AI a lokální inferencí

## Struktura kurzu

Tento kurz využívá **postupný přístup k dosažení odbornosti**:

### **Fáze 1: Základy** (Moduly 01–02)
Vybudujte si koncepční základy a seznamte se s modelovými řadami

### **Fáze 2: Implementace** (Moduly 03–04) 
Osvojte si techniky nasazování a optimalizace

### **Fáze 3: Produkční provoz** (Moduly 05–06)
Seznamte se se SLMOps a pokročilými rámci pro agenty

### **Fáze 4: Specializace** (Moduly 07–08)
Implementace pro konkrétní platformy a komplexní ukázky

## Kritéria úspěchu

Sledujte svůj pokrok pomocí těchto konkrétních výsledků:

- **Projekty do portfolia**: Dokončete a zdokumentujte jednu nebo více ukázkových aplikací
- **Výkonnostní benchmarky**: Změřte latenci modelu a spotřebu zdrojů na zvoleném zařízení edge
- **Cílové platformy**: Aplikace spuštěné na platformách Windows, mobilních a vestavěných
- **Připravenost pro podnikové nasazení**: Řešení s monitorováním, škálováním a bezpečnostními rámci

## Začínáme

Jste připraveni změnit své chápání nasazování AI? Vaše cesta začíná modulem **[Modul 01: Základy EdgeAI](./Module01/README.md)**, kde prozkoumáte technické základy, díky nimž je Edge AI možná, a seznámíte se s případovými studiemi z praxe od předních společností v oboru.

**Další krok**: [📚 Modul 01 – Základy EdgeAI →](./Module01/README.md)

---

**Budoucnost AI je lokální, okamžitá a soukromá. Osvojte si Edge AI a vytvářejte novou generaci inteligentních aplikací.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->