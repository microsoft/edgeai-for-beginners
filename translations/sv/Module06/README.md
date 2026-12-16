# Kapitel 06: Agentiska system med SLM:er: en omfattande översikt

Det här kapitlet introducerar AI-agenter och små språkmodeller (SLM:er) genom tre lektioner: agentkoncept och en dokumenterad lokal integration, funktionsanrop samt Model Context Protocol (MCP). Exemplen skiljer körbar Python-kod från konceptuella jämförelser, så att du kan kontrollera varje API mot dess aktuella dokumentation.

## [Avsnitt 1: Grunderna i AI-agenter och små språkmodeller](./01.IntroduceAgent.md)

Det första avsnittet introducerar agentkoncept, små modeller och avvägningar vid distribution till kantenheter. Det innehåller ett dokumenterat Python-exempel med Microsoft Agent Framework och Foundry Local. Jämförelser med andra körmiljöer är konceptuella, inte installationsanvisningar eller verifierade API-exempel.

### Viktiga begrepp:
- **Agentkoncept**: Hur modeller, verktyg och applikationer samverkar
- **Grunderna i SLM:er**: Hur storlek och kapacitet hos lokala modeller påverkar enhetens krav
- **Avvägningar vid distribution till kantenheter**: Att tänka på när det gäller modellformat, maskinvara och lokal inferens
- **Dokumenterad integration**: Ett Python-exempel på hur en agent ansluts till Foundry Local

Lektionen beskriver andra metoder med olika körmiljöer på en konceptuell nivå. Den hävdar inte att lokal bearbetning i sig garanterar integritet, säkerhet eller funktion utan internetanslutning.

## [Avsnitt 2: Funktionsanrop i små språkmodeller](./02.FunctionCalling.md)

Det andra avsnittet går på djupet med **förmågan till funktionsanrop**, mekanismen som förvandlar statiska språkmodeller till dynamiska AI-agenter som kan interagera med omvärlden. Den här tekniska genomgången täcker hela arbetsflödet, från avsiktsidentifiering till integrering av svar.

### Centrala implementeringsområden:
- **Systematiskt arbetsflöde**: Detaljerad genomgång av verktygsintegration, funktionsdefinition, avsiktsidentifiering, generering av JSON-utdata och extern körning
- **Foundry Local-integration**: Ett Python-exempel som använder aktuellt SDK och en OpenAI-kompatibel struktur för verktygsanrop
- **Konceptuella mönster**: Exempel på anpassade verktyg, arbetsflöden i flera steg och validering på applikationssidan
- **Produktionsöverväganden**: Strategier för hastighetsbegränsning, revisionsloggning, säkerhetsåtgärder och prestandaoptimering

Lektionen skiljer det körbara Foundry Local-exemplet från konceptuella eller externt driftade integrationer som kräver egen aktuell paket- och tjänstekonfiguration.

## [Avsnitt 3: Model Context Protocol (MCP) integration](./03.IntroduceMCP.md)

Det sista avsnittet introducerar **Model Context Protocol (MCP)**, en öppen standard för att ansluta AI-applikationer till verktyg och data. Exemplen använder det officiella Python-SDK:t `mcp` 2.3.0 och behandlar stdio samt den aktuella transporten Streamable HTTP.

### Viktiga integrationsaspekter:
- **Protokollarkitektur**: Värdar, klienter, servrar samt verktygen, resurserna och prompterna som de tillhandahåller
- **Aktuellt protokollflöde**: Upptäcktsmetadata, tillståndslösa HTTP POST-förfrågningar och svar som är knutna till en förfrågan
- **Transporter**: stdio för lokala underprocesser och Streamable HTTP för nätverksåtkomst; den gamla GET-strömmen är föråldrad
- **Säkerhet**: Validering av Origin, lokal bindning, autentisering, opålitliga verktygsutdata och sandboxning

MCP är oberoende av modellstorlek och leverantör. Att ansluta en server gör inte automatiskt dess verktyg säkra; värdapplikationen måste validera utdata och styra behörigheter.

## Strategiska konsekvenser

Tillsammans bygger dessa tre avsnitt vidare från agentgrunder via funktionsanrop till interoperabilitet med MCP:

- **Modellval** innebär en avvägning mellan uppgiftskvalitet och enhetens begränsningar
- **Applikationsstyrda verktyg** kan utöka en modells kapacitet
- **MCP** tillhandahåller ett gemensamt protokoll för att ansluta klienter och servrar
- **Säkerhetskontroller** är fortfarande applikationens och serverns ansvar

Lektionerna använder en dokumenterad lokal integration där det är möjligt och markerar tydligt overifierade kodmönster som konceptuella. Kontrollera paketversioner, modellens kapacitet och säkerhetsbeteende innan du anpassar exemplen till en applikation.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->