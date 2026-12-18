# Voorbeelden van module 08: handleiding voor lokale ontwikkeling met Foundry

## Overzicht

Deze uitgebreide verzameling demonstreert zowel de **Foundry Local SDK** als de aanpak met **shellopdrachten** voor het bouwen van productieklare AI-toepassingen. Elk voorbeeld toont verschillende aspecten van edge-AI-ontwikkeling, van eenvoudige REST-integratie tot geavanceerde systemen met meerdere agents.

De Python-voorbeelden gebruiken Foundry Local Python SDK 2.5.0. Ze initialiseren
`FoundryLocalManager`, downloaden expliciet/een catalogusmodel, starten de
optionele HTTP-service en gebruiken `manager.urls[0]` voor OpenAI-compatibele aanvragen.
Externe clients kunnen het eindpunt gebruiken dat wordt gerapporteerd door `foundry server status`.

## Ontwikkelaanpak: SDK versus shellopdrachten

### Gebruik de Foundry Local SDK wanneer:

- **Programmatische controle**: je volledige controle nodig hebt over de levenscyclus van agents, evaluatie of implementatieworkflows
- **Aangepaste tooling**: automatisering rond Foundry Local bouwt (CI/CD-integratie, orkestratie van meerdere agents)
- **Gedetailleerde toegang**: gedetailleerde agentmetadata, versiebeheer of controle over de evaluatierunner vereist
- **Python-integratie**: werkt in Python-intensieve omgevingen of Foundry-logica in bredere toepassingen integreert
- **Workflows voor ondernemingen**: modulaire workflows en reproduceerbare evaluatiepijplijnen implementeert die aansluiten op de referentiearchitecturen van Microsoft

### Gebruik shellopdrachten wanneer:

- **Snel testen**: snel lokaal test, agents handmatig start of de configuratie controleert
- **Eenvoudige CLI**: eenvoudige CLI-bewerkingen nodig hebt om agents te starten/te stoppen, logboeken te controleren of eenvoudige evaluaties uit te voeren
- **Lichtgewicht automatisering**: eenvoudige automatisering scriptt zonder volledige SDK-integratie
- **Snelle iteratie**: debugt en ontwikkelt, vooral in beperkte omgevingen of implementaties op resourcegroepniveau
- **Configuratie en validatie**: de omgeving voor het eerst configureert en snel wilt controleren

## Best practices en aanbevolen workflow

Gebaseerd op principes voor levenscyclusbeheer van agents, het bijhouden van afhankelijkheden en reproduceerbaarheid met minimale bevoegdheden:

### Fase 1: Fundament en configuratie
1. **Begin met shellopdrachten** voor de eerste configuratie en snelle validatie
2. **Controleer de omgeving** met CLI-hulpmiddelen en een eenvoudige modelimplementatie
3. **Test de connectiviteit** met eenvoudige REST-aanroepen en statuscontroles

### Fase 2: Ontwikkeling en integratie
1. **Stap over op de SDK** voor schaalbare, traceerbare workflows
2. **Implementeer programmatische controle** voor complexe interacties tussen agents
3. **Bouw aangepaste hulpmiddelen** voor sjablonen die klaar zijn voor de community en integratie met Azure OpenAI

### Fase 3: Productie en schaal
1. **Hybride aanpak** waarbij CLI wordt gebruikt voor operations en de SDK voor toepassingslogica
2. **Integratie voor ondernemingen** met bewaking, logboekregistratie en implementatiepijplijnen
3. **Bijdragen aan de community** met herbruikbare sjablonen en best practices

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->