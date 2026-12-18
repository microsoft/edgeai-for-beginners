# Modul 08-eksempler: Veiledning for lokal utvikling med Foundry

## Oversikt

Denne omfattende samlingen demonstrerer både **Foundry Local SDK** og **skallkommandoer** som tilnærminger for å bygge produksjonsklare AI-applikasjoner. Hvert eksempel viser ulike aspekter ved utvikling av kantbasert AI, fra enkel REST-integrasjon til avanserte systemer med flere agenter.

Python-eksemplene bruker Foundry Local Python SDK 2.5.0. De initialiserer
`FoundryLocalManager`, laster ned eksplisitt/laster inn en katalogmodell, starter den
valgfrie HTTP-tjenesten og bruker `manager.urls[0]` til OpenAI-kompatible forespørsler.
Eksterne klienter kan bruke endepunktet som rapporteres av `foundry server status`.

## Utviklingstilnærming: SDK kontra skallkommandoer

### Bruk Foundry Local SDK når du:

- **Trenger programmatisk kontroll**: trenger full kontroll over agentens livssyklus, evaluerings- eller distribusjonsarbeidsflyter
- **Trenger egendefinerte verktøy**: bygger automatisering rundt Foundry Local (CI/CD-integrasjon, orkestrering av flere agenter)
- **Trenger detaljert tilgang**: krever detaljerte agentmetadata, versjonsstyring eller kontroll over evalueringskjøreren
- **Trenger Python-integrasjon**: jobber i Python-tunge miljøer eller bygger inn Foundry-logikk i større applikasjoner
- **Jobber med virksomhetsarbeidsflyter**: implementerer modulære arbeidsflyter og reproduserbare evalueringspipeliner i tråd med Microsofts referansearkitekturer

### Bruk skallkommandoer når du:

- **Trenger rask testing**: utfører rask lokal testing, starter agenter manuelt eller verifiserer oppsettet
- **Ønsker en enkel CLI**: trenger enkle CLI-operasjoner for å starte/og stoppe agenter, kontrollere logger eller utføre grunnleggende evalueringer
- **Trenger lettvektsautomatisering**: skripter enkel automatisering uten krav om full SDK-integrasjon
- **Jobber med rask iterasjon**: feilsøker og utvikler, særlig i begrensede miljøer eller distribusjoner på ressursgruppenivå
- **Jobber med oppsett og validering**: konfigurerer miljøet innledningsvis og utfører raske verifiseringsoppgaver

## Beste praksis og anbefalt arbeidsflyt

Basert på prinsipper for administrasjon av agentens livssyklus, sporing av avhengigheter og reproduserbarhet med minste privilegium:

### Fase 1: Grunnlag og oppsett
1. **Start med skallkommandoer** for innledende oppsett og rask validering
2. **Bekreft miljøet** ved hjelp av CLI-verktøy og enkel modelldistribusjon
3. **Test tilkoblingen** med enkle REST-kall og helsesjekker

### Fase 2: Utvikling og integrasjon
1. **Gå over til SDK** for skalerbare og sporbare arbeidsflyter
2. **Implementer programmatisk kontroll** for komplekse samhandlinger mellom agenter
3. **Bygg egendefinerte verktøy** for maler som er klare for fellesskapet, og integrasjon med Azure OpenAI

### Fase 3: Produksjon og skalering
1. **Hybrid tilnærming** med CLI for drift og SDK for applikasjonslogikk
2. **Virksomhetsintegrasjon** med overvåking, logging og distribusjonspipeliner
3. **Bidrag til fellesskapet** gjennom gjenbrukbare maler og beste praksis

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->