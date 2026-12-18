# Hoofdstuk 06: Agentische systemen met SLM's: een uitgebreid overzicht

In dit hoofdstuk maak je kennis met AI-agenten en kleine taalmodellen (SLM's) aan de hand van drie lessen: agentconcepten en een gedocumenteerde lokale integratie, functieaanroepen en het Model Context Protocol (MCP). De voorbeelden maken onderscheid tussen uitvoerbare Python-code en conceptuele vergelijkingen, zodat je elke API kunt toetsen aan de actuele documentatie.

## [Sectie 1: Fundamenten van AI-agenten en kleine taalmodellen](./01.IntroduceAgent.md)

De eerste sectie introduceert agentconcepten, kleine modellen en de afwegingen rond implementatie aan de edge. De sectie bevat één gedocumenteerd Python-voorbeeld dat Microsoft Agent Framework met Foundry Local gebruikt. Vergelijkingen met andere runtimes zijn conceptueel en geen installatie-instructies of geverifieerde API-voorbeelden.

### Belangrijke behandelde concepten:
- **Agentconcepten**: Hoe modellen, tools en applicaties samenwerken
- **De basis van SLM's**: Hoe de grootte en mogelijkheden van lokale modellen de vereisten voor apparaten beïnvloeden
- **Afwegingen bij implementatie aan de edge**: Aandachtspunten voor modelformaten, hardware en lokale inferentie
- **Gedocumenteerde integratie**: Een Python-voorbeeld voor het verbinden van een agent met Foundry Local

De les beschrijft andere runtimebenaderingen op conceptueel niveau. Er wordt niet beweerd dat alleen lokale verwerking privacy, beveiliging of offline werking garandeert.

## [Sectie 2: Functieaanroepen in kleine taalmodellen](./02.FunctionCalling.md)

De tweede sectie gaat diep in op **mogelijkheden voor functieaanroepen**, het mechanisme dat statische taalmodellen omzet in dynamische AI-agenten die in de praktijk kunnen communiceren. Deze technische verdieping behandelt de volledige workflow, van intentiedetectie tot het integreren van reacties.

### Kerngebieden van de implementatie:
- **Systematische workflow**: Gedetailleerde verkenning van toolintegratie, functiedefinitie, intentiedetectie, JSON-uitvoer en externe uitvoering
- **Integratie met Foundry Local**: Een Python-voorbeeld dat de actuele SDK en de OpenAI-compatibele vorm van aanvragen voor toolaanroepen gebruikt
- **Conceptuele patronen**: Voorbeelden van aangepaste tools, workflows met meerdere stappen en validatie aan de applicatiezijde
- **Aandachtspunten voor productie**: Strategieën voor snelheidsbeperking, auditregistratie, beveiligingsmaatregelen en prestatieoptimalisatie

De les maakt onderscheid tussen het uitvoerbare Foundry Local-voorbeeld en conceptuele of extern gehoste integraties waarvoor een eigen actuele pakket- en serviceconfiguratie nodig is.

## [Sectie 3: Model Context Protocol (MCP) integratie](./03.IntroduceMCP.md)

In de laatste sectie maak je kennis met het **Model Context Protocol (MCP)**, een open standaard voor het verbinden van AI-applicaties met tools en gegevens. De voorbeelden gebruiken de officiële Python-SDK `mcp` 2.3.0 en behandelen stdio en het actuele Streamable HTTP-transport.

### Belangrijkste integratiepunten:
- **Protocolarchitectuur**: Hosts, clients, servers en de tools, resources en prompts die ze beschikbaar stellen
- **Actuele protocolstroom**: Ontdekkingsmetadata, stateless HTTP POST-aanvragen en reacties die aan een aanvraag zijn gekoppeld
- **Transporten**: stdio voor lokale subprocessen en Streamable HTTP voor netwerktoegang; de oude GET-stream is verouderd
- **Beveiliging**: Validatie van de oorsprong, lokale binding, authenticatie, niet-vertrouwde tooluitvoer en sandboxing

MCP is onafhankelijk van de modelgrootte of provider. Een server verbinden maakt de tools ervan niet automatisch veilig; de hostapplicatie moet uitvoer valideren en machtigingen beheren.

## Strategische implicaties

Samen bouwen deze drie secties voort van de basisprincipes van agenten via functieaanroepen naar interoperabiliteit met MCP:

- **Modelkeuze** brengt taakprestaties in evenwicht met de beperkingen van het apparaat
- **Tools die door de applicatie worden beheerd** kunnen de mogelijkheden van een model uitbreiden
- **MCP** biedt een gedeeld protocol om clients en servers met elkaar te verbinden
- **Beveiligingsmaatregelen** blijven de verantwoordelijkheid van de applicatie en de server

De lessen gebruiken waar beschikbaar een gedocumenteerde lokale integratie en markeren niet-geverifieerde codepatronen duidelijk als conceptueel. Controleer pakketversies, modelmogelijkheden en beveiligingsgedrag voordat je voorbeelden aanpast voor een applicatie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->