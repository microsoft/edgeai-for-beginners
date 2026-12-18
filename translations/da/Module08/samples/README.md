# Modul 08-eksempler: Vejledning til lokal udvikling med Foundry

## Oversigt

Denne omfattende samling demonstrerer både **Foundry Local SDK** og **shellkommandoer** til udvikling af produktionsklare AI-applikationer. Hvert eksempel viser forskellige aspekter af edge-AI-udvikling, fra grundlæggende REST-integration til avancerede systemer med flere agenter.

Python-eksemplerne bruger Foundry Local Python SDK 2.5.0. De initialiserer
`FoundryLocalManager`, downloader udtrykkeligt/en katalogmodel, starter den
valgfrie HTTP-tjeneste og bruger `manager.urls[0]` til OpenAI-kompatible forespørgsler.
Eksterne klienter kan bruge det slutpunkt, der rapporteres af `foundry server status`.

## Udviklingstilgang: SDK vs. shellkommandoer

### Brug Foundry Local SDK, når:

- **Programmatisk kontrol**: du har brug for fuld kontrol over agentens livscyklus, evaluering eller implementeringsarbejdsgange
- **Tilpassede værktøjer**: du bygger automatisering omkring Foundry Local (CI/-/CD-integration eller orkestrering af flere agenter)
- **Finkornet adgang**: der kræves detaljerede agentmetadata, versionsstyring eller kontrol over evalueringskørsler
- **Python-integration**: du arbejder i Python-tunge miljøer eller indlejrer Foundry-logik i større applikationer
- **Virksomhedsarbejdsgange**: du implementerer modulære arbejdsgange og reproducerbare evalueringspipelines, der følger Microsofts referencearkitekturer

### Brug shellkommandoer, når:

- **Hurtig test**: du udfører hurtige lokale tests, starter agenter manuelt eller kontrollerer opsætningen
- **Enkel CLI**: du har brug for enkle CLI-handlinger til at starte/og stoppe agenter, kontrollere logfiler eller udføre grundlæggende evalueringer
- **Letvægtsautomatisering**: du laver scripts til enkel automatisering uden behov for fuld SDK-integration
- **Hurtig iteration**: du arbejder med fejlretning og udviklingscyklusser, især i begrænsede miljøer eller implementeringer på ressourcegruppeniveau
- **Opsætning og validering**: indledende konfiguration af miljøet og hurtige verifikationsopgaver

## Bedste praksis og anbefalet arbejdsgang

Baseret på principper for håndtering af agenters livscyklus, sporing af afhængigheder og reproducerbarhed med mindst mulige privilegier:

### Fase 1: Grundlag og opsætning
1. **Begynd med shellkommandoer** til indledende opsætning og hurtig validering
2. **Kontrollér miljøet** med CLI-værktøjer og grundlæggende modelimplementering
3. **Test forbindelsen** med enkle REST-kald og tilstandskontroller

### Fase 2: Udvikling og integration
1. **Skift til SDK'et** for skalerbare og sporbare arbejdsgange
2. **Implementér programmatisk kontrol** til komplekse agentinteraktioner
3. **Byg tilpassede værktøjer** til skabeloner, der er klar til fællesskabet, og Azure OpenAI-integration

### Fase 3: Produktion og skalering
1. **Hybrid tilgang** med CLI til drift og SDK til applikationslogik
2. **Virksomhedsintegration** med overvågning, logning og implementeringspipelines
3. **Bidrag til fællesskabet** gennem genanvendelige skabeloner og bedste praksis

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->