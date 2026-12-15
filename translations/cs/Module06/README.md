# Kapitola 06: Agentní systémy SLM: komplexní přehled

Tato kapitola představuje AI agenty a malé jazykové modely (SLMs) ve třech lekcích: koncepty agentů a zdokumentovanou lokální integraci, volání funkcí a protokol Model Context Protocol (MCP). Příklady rozlišují spustitelný kód v Pythonu od koncepčních srovnání, abyste mohli každé API ověřit podle jeho aktuální dokumentace.

## [Část 1: Základy AI agentů a malých jazykových modelů](./01.IntroduceAgent.md)

První část představuje koncepty agentů, malé modely a kompromisy spojené s nasazením na okrajových zařízeních. Obsahuje jeden zdokumentovaný příklad v Pythonu, který využívá Microsoft Agent Framework s Foundry Local. Srovnání s jinými běhovými prostředími jsou koncepční, nejde o pokyny k instalaci ani o ověřené ukázky API.

### Probírané klíčové pojmy:
- **Koncepty agentů**: Jak modely, nástroje a aplikace spolupracují
- **Základy SLM**: Jak velikost a schopnosti lokálního modelu ovlivňují požadavky na zařízení
- **Kompromisy při nasazení na okrajových zařízeních**: Aspekty formátů modelů, hardwaru a lokální inference
- **Zdokumentovaná integrace**: Příklad v Pythonu pro připojení agenta k Foundry Local

Lekce popisuje další přístupy k běhovým prostředím na koncepční úrovni. Netvrdí, že samotné lokální zpracování zaručuje soukromí, bezpečnost ani provoz offline.

## [Část 2: Volání funkcí v malých jazykových modelech](./02.FunctionCalling.md)

Druhá část se podrobně zabývá **možnostmi volání funkcí**, mechanismem, který mění statické jazykové modely na dynamické AI agenty schopné interakce s reálným světem. Tento podrobný technický rozbor pokrývá celý pracovní postup od detekce záměru až po začlenění odpovědi.

### Klíčové oblasti implementace:
- **Systematický pracovní postup**: Podrobný rozbor integrace nástrojů, definice funkcí, detekce záměru, generování výstupu JSON a externího spouštění
- **Integrace s Foundry Local**: Příklad v Pythonu využívající aktuální SDK a formát požadavku na volání nástrojů kompatibilní s OpenAI
- **Koncepční vzory**: Příklady vlastních nástrojů, vícekrokových pracovních postupů a ověřování na straně aplikace
- **Aspekty produkčního nasazení**: Omezování četnosti požadavků, auditní protokolování, bezpečnostní opatření a strategie optimalizace výkonu

Lekce rozlišuje mezi spustitelným příkladem s Foundry Local a koncepčními integracemi nebo integracemi hostovanými externě, které vyžadují vlastní aktuální nastavení balíčků a služeb.

## [Část 3: Model Context Protocol (MCP) Integrace](./03.IntroduceMCP.md)

Závěrečná část představuje **Model Context Protocol (MCP)**, otevřený standard pro propojování aplikací AI s nástroji a daty. Příklady využívají oficiální SDK pro Python `mcp` 2.3.0 a představují přenosy stdio a aktuální Streamable HTTP.

### Hlavní prvky integrace:
- **Architektura protokolu**: Hostitelé, klienti, servery a nástroje, zdroje a výzvy, které zpřístupňují
- **Aktuální tok protokolu**: Metadata pro zjišťování, bezstavové požadavky HTTP POST a odpovědi vázané na konkrétní požadavek
- **Přenosy**: stdio pro místní podprocesy a Streamable HTTP pro síťový přístup; starší stream GET je zastaralý
- **Zabezpečení**: Ověřování původu, vazba na místní rozhraní, ověřování, nedůvěryhodné výstupy nástrojů a sandboxing

MCP je nezávislý na velikosti modelu i poskytovateli. Připojení serveru samo o sobě nezaručuje bezpečnost jeho nástrojů; hostitelská aplikace musí ověřovat výstupy a řídit oprávnění.

## Strategické důsledky

Tyto tři části společně navazují od základů agentů přes volání funkcí až po interoperabilitu MCP:

- **Volba modelu** vyvažuje kvalitu řešení úlohy s omezeními zařízení
- **Nástroje řízené aplikací** mohou rozšířit schopnosti modelu
- **MCP** poskytuje společný protokol pro propojování klientů a serverů
- **Bezpečnostní opatření** zůstávají odpovědností aplikace a serveru

Lekce využívají zdokumentovanou lokální integraci, pokud je k dispozici, a jasně označují neověřené vzory kódu jako koncepční. Před úpravou příkladů pro použití v aplikaci ověřte verze balíčků, schopnosti modelu a bezpečnostní chování.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->