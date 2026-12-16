# Kapitel 06: Agentiske systemer med SLM'er: En omfattende oversigt

Dette kapitel introducerer AI-agenter og små sprogmodeller (SLM'er) gennem tre lektioner: agentbegreber og en dokumenteret lokal integration, funktionskald og Model Context Protocol (MCP). Eksemplerne skelner mellem eksekverbar Python-kode og konceptuelle sammenligninger, så du kan kontrollere hver API i den aktuelle dokumentation.

## [Afsnit 1: Grundlag for AI-agenter og små sprogmodeller](./01.IntroduceAgent.md)

Det første afsnit introducerer agentbegreber, små modeller og afvejninger ved edge-implementering. Det indeholder ét dokumenteret Python-eksempel, der bruger Microsoft Agent Framework med Foundry Local. Sammenligninger med andre runtime-miljøer er konceptuelle og ikke installationsvejledninger eller verificerede API-eksempler.

### Centrale begreber:
- **Agentbegreber**: Hvordan modeller, værktøjer og applikationer arbejder sammen
- **Grundlæggende om SLM'er**: Hvordan størrelsen og kapaciteten af lokale modeller påvirker enhedskravene
- **Afvejninger ved edge-implementering**: Overvejelser om model-formater, hardware og lokal inferens
- **Dokumenteret integration**: Et Python-eksempel på at forbinde en agent med Foundry Local

Lektion beskriver andre tilgange til runtime-miljøer på et konceptuelt niveau. Den hævder ikke, at lokal behandling i sig selv sikrer privatliv, sikkerhed eller offline-drift.

## [Afsnit 2: Funktionskald i små sprogmodeller](./02.FunctionCalling.md)

Det andet afsnit går i dybden med **funktioner til funktionskald**, mekanismen, der omdanner statiske sprogmodeller til dynamiske AI-agenter, som kan interagere med den virkelige verden. Denne tekniske gennemgang dækker hele arbejdsgangen fra hensigtsgenkendelse til integration af svar.

### Centrale implementeringsområder:
- **Systematisk arbejdsgang**: Detaljeret gennemgang af værktøjsintegration, funktionsdefinition, hensigtsgenkendelse, generering af JSON-output og ekstern eksekvering
- **Foundry Local-integration**: Et Python-eksempel, der bruger det aktuelle SDK og en OpenAI-kompatibel anmodningsstruktur for værktøjskald
- **Konceptuelle mønstre**: Eksempler på tilpassede værktøjer, arbejdsgange i flere trin og validering på applikationssiden
- **Produktionshensyn**: Strategier for hastighedsbegrænsning, revisionslogning, sikkerhedsforanstaltninger og optimering af ydeevne

Lektionen skelner mellem det eksekverbare Foundry Local-eksempel og konceptuelle eller eksternt hostede integrationer, der kræver deres egen aktuelle pakke- og tjenesteopsætning.

## [Afsnit 3: Model Context Protocol (MCP) integration](./03.IntroduceMCP.md)

Det sidste afsnit introducerer **Model Context Protocol (MCP)**, en åben standard til at forbinde AI-applikationer med værktøjer og data. Eksemplerne bruger det officielle Python-SDK `mcp` 2.3.0 og dækker stdio samt den aktuelle Streamable HTTP-transport.

### Centrale integrationspunkter:
- **Protokolarkitektur**: Værter, klienter, servere samt de værktøjer, ressourcer og prompts, de stiller til rådighed
- **Aktuelt protokolflow**: Opdagelsesmetadata, tilstandsløse HTTP POST-anmodninger og anmodningsafgrænsede svar
- **Transporter**: stdio til lokale underprocesser og Streamable HTTP til netværksadgang; den gamle GET-strøm er forældet
- **Sikkerhed**: Validering af origin, lokal binding, autentificering, output fra ikke-betroede værktøjer og sandboxing

MCP er uafhængig af modelstørrelse og udbyder. At oprette forbindelse til en server gør ikke automatisk dens værktøjer sikre; værtsapplikationen skal validere output og styre tilladelser.

## Strategiske implikationer

Tilsammen opbygger disse tre afsnit forståelsen fra grundlæggende agentbegreber over funktionskald til interoperabilitet med MCP:

- **Valg af model** afvejer opgavekvalitet mod enhedens begrænsninger
- **Applikationsstyrede værktøjer** kan udvide en models kapacitet
- **MCP** tilbyder en fælles protokol til at forbinde klienter og servere
- **Sikkerhedskontroller** er fortsat applikationens og serverens ansvar

Lektionerne bruger en dokumenteret lokal integration, hvor det er muligt, og markerer tydeligt ikke-verificerede kodemønstre som konceptuelle. Bekræft pakkeversioner, modelkapacitet og sikkerhedsadfærd, før du tilpasser eksempler til en applikation.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->