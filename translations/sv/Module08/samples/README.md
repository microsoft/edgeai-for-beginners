# Modul 08-exempel: utvecklingsguide för Foundry Local

## Översikt

Denna omfattande samling visar både **Foundry Local SDK** och **skalkommandon** som metoder för att bygga produktionsklara AI-applikationer. Varje exempel visar olika aspekter av utveckling av edge-AI, från grundläggande REST-integration till avancerade system med flera agenter.

Python-exemplen använder Foundry Local Python SDK 2.5.0. De initierar
`FoundryLocalManager`, laddar uttryckligen ned/en katalogmodell, startar den
valfria HTTP-tjänsten och använder `manager.urls[0]` för OpenAI-kompatibla förfrågningar.
Externa klienter kan använda slutpunkten som rapporteras av `foundry server status`.

## Utvecklingsmetod: SDK eller skalkommandon

### Använd Foundry Local SDK när:

- **Programmatisk kontroll**: Du behöver full kontroll över agentens livscykel, utvärdering eller distributionsarbetsflöden
- **Anpassade verktyg**: Du bygger automatisering kring Foundry Local (CI/CD-integration och orkestrering av flera agenter)
- **Finkornig åtkomst**: Du behöver detaljerade agentmetadata, versionshantering eller kontroll över utvärderingsköraren
- **Python-integration**: Du arbetar i Python-tunga miljöer eller bäddar in Foundry-logik i större applikationer
- **Arbetsflöden för företag**: Du implementerar modulära arbetsflöden och reproducerbara utvärderingspipelines i linje med Microsofts referensarkitekturer

### Använd skalkommandon när:

- **Snabb testning**: Du utför snabba lokala tester, startar agenter manuellt eller verifierar konfigurationen
- **Enkelt CLI**: Du behöver enkla CLI-åtgärder för att starta/och stoppa agenter, kontrollera loggar eller utföra grundläggande utvärderingar
- **Lättviktig automatisering**: Du skriptar enkel automatisering utan krav på fullständig SDK-integration
- **Snabb iteration**: Felsöknings- och utvecklingscykler, särskilt i begränsade miljöer eller vid distributioner på resursgruppsnivå
- **Konfiguration och validering**: Inledande miljökonfiguration och snabba verifieringsuppgifter

## Bästa praxis och rekommenderat arbetsflöde

Baserat på principer för hantering av agenters livscykel, beroendespårning och reproducerbarhet med minsta möjliga behörighet:

### Fas 1: Grund och konfiguration
1. **Börja med skalkommandon** för den inledande konfigurationen och snabb validering
2. **Verifiera miljön** med CLI-verktyg och grundläggande modelldistribution
3. **Testa anslutningen** med enkla REST-anrop och hälsokontroller

### Fas 2: Utveckling och integration
1. **Gå över till SDK** för skalbara och spårbara arbetsflöden
2. **Implementera programmatisk kontroll** för komplexa agentinteraktioner
3. **Bygg anpassade verktyg** för mallar redo för communityn och Azure OpenAI-integration

### Fas 3: Produktion och skalning
1. **Hybridmetod** med CLI för drift och SDK för applikationslogik
2. **Företagsintegration** med övervakning, loggning och distributionspipelines
3. **Bidrag till communityn** genom återanvändbara mallar och bästa praxis

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->