# Kapittel 06: Agentiske systemer med SLM-er: En omfattende oversikt

Dette kapittelet introduserer AI-agenter og små språkmodeller (SLM-er) gjennom tre leksjoner: agentkonsepter og en dokumentert lokal integrasjon, funksjonskall og Model Context Protocol (MCP). Eksemplene skiller mellom kjørbar Python-kode og konseptuelle sammenligninger, slik at du kan kontrollere hvert API mot den gjeldende dokumentasjonen.

## [Del 1: Grunnleggende om AI-agenter og små språkmodeller](./01.IntroduceAgent.md)

Den første delen introduserer agentkonsepter, små modeller og avveininger ved utrulling på kantenheter. Den inneholder ett dokumentert Python-eksempel som bruker Microsoft Agent Framework med Foundry Local. Sammenligninger med andre kjøremiljøer er konseptuelle, ikke installasjonsinstruksjoner eller verifiserte API-eksempler.

### Sentrale begreper som dekkes:
- **Agentkonsepter**: Hvordan modeller, verktøy og applikasjoner fungerer sammen
- **Grunnleggende om SLM-er**: Hvordan lokal modellstørrelse og -kapasitet påvirker enhetskravene
- **Avveininger ved utrulling på kantenheter**: Hensyn knyttet til modellformater, maskinvare og lokal inferens
- **Dokumentert integrasjon**: Et Python-eksempel på tilkobling av en agent til Foundry Local

Leksjonen beskriver andre tilnærminger til kjøremiljøer på et konseptuelt nivå. Den hevder ikke at lokal behandling alene sikrer personvern, sikkerhet eller frakoblet drift.

## [Del 2: Funksjonskall i små språkmodeller](./02.FunctionCalling.md)

Den andre delen går i dybden på **funksjonskallfunksjoner**, mekanismen som gjør statiske språkmodeller om til dynamiske AI-agenter som kan samhandle med den virkelige verden. Denne tekniske fordypningen dekker hele arbeidsflyten, fra intensjonsgjenkjenning til integrering av svar.

### Sentrale implementeringsområder:
- **Systematisk arbeidsflyt**: Detaljert gjennomgang av verktøyintegrasjon, funksjonsdefinisjon, intensjonsgjenkjenning, generering av JSON-utdata og ekstern kjøring
- **Foundry Local-integrasjon**: Et Python-eksempel som bruker gjeldende SDK og en OpenAI-kompatibel forespørselsstruktur for verktøykall
- **Konseptuelle mønstre**: Eksempler på egendefinerte verktøy, arbeidsflyter med flere trinn og validering på applikasjonssiden
- **Hensyn ved produksjonssetting**: Strategier for hastighetsbegrensning, revisjonslogging, sikkerhetstiltak og ytelsesoptimalisering

Leksjonen skiller det kjørbare Foundry Local-eksemplet fra konseptuelle eller eksternt driftede integrasjoner som krever egne, oppdaterte pakker og tjenesteoppsett.

## [Del 3: Integrasjon med Model Context Protocol (MCP) integrasjon](./03.IntroduceMCP.md)

Den siste delen introduserer **Model Context Protocol (MCP)**, en åpen standard for tilkobling av AI-applikasjoner til verktøy og data. Eksemplene bruker det offisielle Python-SDK-et `mcp` 2.3.0 og dekker stdio og den gjeldende Streamable HTTP-transporten.

### Høydepunkter ved integrasjonen:
- **Protokollarkitektur**: Verter, klienter, servere og verktøyene, ressursene og ledetekstene de tilbyr
- **Gjeldende protokollflyt**: Oppdagelsesmetadata, tilstandsløse HTTP POST-forespørsler og forespørselsspesifikke svar
- **Transporter**: stdio for lokale underprosesser og Streamable HTTP for nettverkstilgang; den gamle GET-strømmen er foreldet
- **Sikkerhet**: Validering av Origin, lokal binding, autentisering, upålitelige verktøyutdata og sandkasseisolering

MCP er uavhengig av modellstørrelse og leverandør. Tilkobling av en server gjør ikke verktøyene automatisk trygge; vertsapplikasjonen må validere utdata og kontrollere tillatelser.

## Strategiske implikasjoner

Samlet bygger disse tre delene videre fra grunnleggende agentkunnskap, via funksjonskall, til samhandling gjennom MCP:

- **Modellvalg** veier oppgavekvalitet mot enhetsbegrensninger
- **Applikasjonsstyrte verktøy** kan utvide modellens funksjoner
- **MCP** tilbyr en felles protokoll for tilkobling av klienter og servere
- **Sikkerhetskontroller** er fortsatt applikasjonens og serverens ansvar

Leksjonene bruker en dokumentert lokal integrasjon der dette er tilgjengelig, og merker tydelig kodemønstre som ikke er verifisert, som konseptuelle. Bekreft pakkeversjoner, modellfunksjoner og sikkerhetsatferd før du tilpasser eksemplene til en applikasjon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->