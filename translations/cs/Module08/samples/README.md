# Ukázky modulu 08: Průvodce vývojem Foundry Local

## Přehled

Tato ucelená kolekce ukazuje jak **Foundry Local SDK** tak **Shell Command** přístupy k vytváření aplikací AI připravených pro produkční nasazení. Každá ukázka představuje různé aspekty vývoje edge AI, od základní integrace REST až po pokročilé systémy s více agenty.

Příklady v Pythonu používají Foundry Local Python SDK 2.5.0. Inicializují
`FoundryLocalManager`, explicitně stáhnou/a načtou model z katalogu, spustí
volitelnou službu HTTP a použijí `manager.urls[0]` pro požadavky kompatibilní s OpenAI.
Externí klienti mohou použít koncový bod uvedený v `foundry server status`.

## Přístup k vývoji: SDK vs. příkazy shellu

### Použijte Foundry Local SDK, když:

- **Programové řízení**: potřebujete plnou kontrolu nad životním cyklem agenta, vyhodnocováním nebo pracovními postupy nasazení
- **Vlastní nástroje**: vytváříte automatizaci pro Foundry Local (CI//CD, orchestraci více agentů)
- **Podrobný přístup**: potřebujete podrobná metadata agenta, správu verzí nebo řízení spouštěče vyhodnocování
- **Integrace s Pythonem**: pracujete v prostředích zaměřených na Python nebo začleňujete logiku Foundry do širších aplikací
- **Podnikové pracovní postupy**: implementujete modulární pracovní postupy a reprodukovatelné kanály vyhodnocování v souladu s referenčními architekturami Microsoft

### Použijte příkazy shellu, když:

- **Rychlé testování**: provádíte rychlé lokální testování, ručně spouštíte agenty nebo ověřujete nastavení
- **Jednoduchost CLI**: potřebujete přímočaré operace CLI ke spuštění/a zastavení agentů, kontrole protokolů nebo základnímu vyhodnocování
- **Lehká automatizace**: skriptujete jednoduchou automatizaci bez požadavků na úplnou integraci SDK
- **Rychlé iterace**: ladíte a vyvíjíte, zejména v omezených prostředích nebo při nasazení na úrovni skupiny prostředků
- **Nastavení a ověření**: počáteční konfigurace prostředí a rychlé ověřovací úlohy

## Osvědčené postupy a doporučený pracovní postup

Na základě správy životního cyklu agentů, sledování závislostí a zásad reprodukovatelnosti s minimálními oprávněními:

### Fáze 1: Základy a nastavení
1. **Začněte příkazy shellu** pro počáteční nastavení a rychlé ověření
2. **Ověřte prostředí** pomocí nástrojů CLI a základního nasazení modelu
3. **Otestujte připojení** pomocí jednoduchých volání REST a kontrol stavu

### Fáze 2: Vývoj a integrace
1. **Přejděte na SDK** pro škálovatelné a trasovatelné pracovní postupy
2. **Implementujte programové řízení** pro složité interakce s agenty
3. **Vytvářejte vlastní nástroje** pro šablony připravené pro komunitu a integraci s Azure OpenAI

### Fáze 3: Produkční nasazení a škálování
1. **Hybridní přístup** kombinující CLI pro provoz a SDK pro aplikační logiku
2. **Podniková integrace** s monitorováním, protokolováním a kanály nasazení
3. **Příspěvky komunitě** prostřednictvím opakovaně použitelných šablon a osvědčených postupů

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->