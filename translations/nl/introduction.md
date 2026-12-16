# Inleiding tot Edge AI voor beginners

![Inleiding tot Edge AI](../../translated_images/nl/cover.eb18d1b9605d754b.webp)

Welkom bij je kennismaking met **Edge Artificial Intelligence** – een revolutionaire aanpak die de kracht van AI rechtstreeks brengt naar de plek waar gegevens worden gemaakt en beslissingen moeten worden genomen. Deze inleiding legt de basis om te begrijpen waarom Edge AI de toekomst van intelligent computergebruik vertegenwoordigt en hoe je de implementatie ervan onder de knie krijgt.

## Wat is Edge AI?

Edge AI betekent een fundamentele verschuiving van traditionele AI-verwerking in de cloud naar **lokale intelligentie op het apparaat**. In plaats van gegevens naar servers op afstand te sturen, verwerkt Edge AI informatie rechtstreeks op edge-apparaten: smartphones, IoT-sensoren, industriële apparatuur, autonome voertuigen en embedded systemen.

### Het Edge AI-paradigma

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Wanneer een toepassing lokaal inferentie uitvoert in plaats van een clouddienst aan te roepen, kan die de heen-en-terugreis over het netwerk vermijden:
- **Lagere latentie** wanneer het model en de benodigde gegevens lokaal beschikbaar zijn; de werkelijke reactietijd is afhankelijk van het apparaat en de werklast
- **Meer controle over gegevens** omdat een toepassing deze lokaal kan verwerken in plaats van ze naar een clouddienst te sturen
- **Offline werken** wanneer de toepassing, het model en de afhankelijkheden ervan geen netwerkverbinding vereisen
- **Minder gegevensoverdracht** en mogelijk minder gebruik van cloudcomputing, afgezet tegen de kosten van lokale hardware, energie en onderhoud

## Waarom Edge AI nu belangrijk is

### De perfecte storm van innovatie

Drie technologische trends zijn samengekomen en maken Edge AI niet alleen mogelijk, maar ook essentieel:

1. **Hardwarerevolutie**: Moderne chipsets (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) pakken nu AI-versnelling in compacte, energiezuinige modules
2. **Modeloptimalisatie**: Kleine taalmodellen (SLM's) kunnen de implementatievereisten verlagen, maar de kwaliteit en het gebruik van middelen zijn afhankelijk van het model, de taak, de hardware en de optimalisatiemethode
3. **Vraag vanuit de praktijk**: Sectoren hebben behoefte aan onmiddellijke, private en betrouwbare AI die cloudoplossingen niet kunnen bieden

### Cruciale zakelijke drijfveren

**Privacy en naleving**
- Gezondheidszorg: bescherm patiëntgegevens en voldoe aan de vereisten die gelden voor de organisatie en implementatie
- Financiën: pas vereisten voor gegevensbeheer en gegevensresidentie toe op transactieverwerking
- Productie: bescherm operationele en bedrijfseigen gegevens tegen onbevoegde toegang

**Prestatievereisten**
- Autonome voertuigen: beslissingen die binnen milliseconden van levensbelang zijn
- Industriële automatisering: realtime kwaliteitscontrole en veiligheidsbewaking
- Gaming en AR/VR: meeslepende ervaringen vereisen nul waarneembare latentie

**Kostenefficiëntie**
- Telecommunicatie: miljoenen IoT-sensormetingen lokaal verwerken
- Detailhandel: analyses in de winkel zonder enorme bandbreedtekosten
- Slimme steden: gedistribueerde intelligentie op duizenden apparaten

## Sectoren die door Edge AI veranderen

### 🏭 **Productie en Industrie 4.0**
- **Voorspellend onderhoud**: AI-modellen op industriële apparatuur voorspellen storingen voordat ze optreden
- **Kwaliteitscontrole**: Realtime detectie van defecten op productielijnen
- **Veiligheidsbewaking**: Onmiddellijke detectie van gevaren en reactie daarop
- **Toeleveringsketen**: Intelligent voorraadbeheer op elk knooppunt

**Praktijkvoorbeeld**: Een lokaal model kan sensorgegevens van apparatuur analyseren en helpen situaties te signaleren die een onderhoudsteam moet onderzoeken.

### 🏥 **Gezondheidszorg en medische apparatuur**
- **Diagnostische beeldvorming**: AI-gestuurde analyse van röntgen- en MRI-beelden op de zorglocatie
- **Patiëntbewaking**: Continue beoordeling van de gezondheid via draagbare apparaten
- **Chirurgische ondersteuning**: Realtime begeleiding tijdens ingrepen
- **Geneesmiddelenonderzoek**: Lokale verwerking van moleculaire simulaties

**Praktijkvoorbeeld**: Een beeldvormingsworkflow kan een model in de buurt van het apparaat uitvoeren om beelden te helpen prioriteren voor klinische beoordeling. Elk klinisch gebruik vereist passende validatie en toezicht.

### 🚗 **Autonome systemen en transport**
- **Zelfrijdende voertuigen**: Besluitvorming in een fractie van een seconde voor navigatie en veiligheid
- **Verkeersbeheer**: Intelligente regeling van kruispunten en verkeersstromen
- **Wagenparkbeheer**: Realtime routeoptimalisatie en bewaking van de voertuigconditie
- **Logistiek**: Autonome magazijnrobots en bezorgsystemen

**Praktijkvoorbeeld**: Een voertuig kan sensorgegevens lokaal verwerken ter ondersteuning van navigatie- en rijhulpfuncties. Veiligheidskritische systemen vereisen grondige validatie.

### 🏙️ **Slimme steden en infrastructuur**
- **Openbare veiligheid**: Realtime dreigingsdetectie en noodhulp
- **Energiebeheer**: Optimalisatie van slimme elektriciteitsnetten en integratie van hernieuwbare energie
- **Milieubewaking**: Luchtkwaliteit, geluidsoverlast en klimaatmonitoring
- **Stadsplanning**: Analyse van verkeersstromen en optimalisatie van infrastructuur

**Praktijkvoorbeeld**: Een verkeerssysteem kan camera- of sensorgegevens lokaal verwerken en alleen de informatie delen die nodig is voor verkeersbeheer.

### 📱 **Consumententechnologie en mobiel**
- **AI op smartphones**: Verbeterde fotografie, spraakassistenten en personalisatie
- **Slimme woningen**: Intelligente automatiserings- en beveiligingssystemen
- **Draagbare apparaten**: Gezondheidsbewaking en fitnessoptimalisatie
- **Gaming**: Realtime verbetering van graphics en optimalisatie van gameplay

**Praktijkvoorbeeld**: Telefoons en pc's kunnen beeld- en taalmodellen lokaal uitvoeren voor functies zoals beeldverbetering of vertaling.

## Kleine taalmodellen: de motor van Edge AI

### Wat zijn kleine taalmodellen (SLM's)?

Kleine taalmodellen (SLM's) zijn taalmodellen die zijn ontworpen of aangepast om minder middelen te gebruiken dan veel grote taalmodellen. De grootte en mogelijkheden verschillen per model:

- **Phi-4**: Een model uit een familie met 14B parameters, ontworpen voor redeneer- en taaltaken
- **Gemma 3**: De modelfamilie van Google, met verschillende groottes en mogelijkheden per variant
- **Mistral**: Een familie van taalmodellen; controleer de licentie en implementatievereisten van het geselecteerde model
- **Qwen**: Een meertalige modelfamilie waarvan de mogelijkheden en licenties per versie verschillen

### De voordelen van SLM's

| Eigenschap | Grote taalmodellen | Kleine taalmodellen |
|------------|----------------------|----------------------|
| **Grootte** | Vaak groot, maar afhankelijk van het model | Vaak kleiner, maar afhankelijk van het model |
| **Geheugen** | Afhankelijk van het model, de context en de configuratie van de serving | Afhankelijk van het model, de kwantisering, de context en de runtime |
| **Inferentiesnelheid** | Meet dit voor het model en de werklast | Meet dit op het doelapparaat en voor de werklast |
| **Implementatie** | Doorgaans gehost op servers | Kan draaien op pc's, telefoons of embedded apparaten die aan de vereisten voldoen |
| **Kosten** | Kan doorlopende hosting- en gebruikskosten omvatten | Vermijdt sommige kosten voor inferentie in de cloud, maar gebruikt nog steeds lokale hardware en energie |
| **Privacy** | De omgang met gegevens is afhankelijk van de dienst en configuratie | Lokale verwerking kan gegevens op het apparaat houden als de toepassing daarvoor is geconfigureerd |

### Een realistische blik op prestaties

SLM's kunnen nuttig werk verrichten op hardware met beperkte middelen, maar er is geen prestatiecijfer dat voor alle modellen en taken geldt. Vergelijk kandidaten met representatieve prompts en meet de latentie, kwaliteit en het gebruik van middelen op de hardware waarop je wilt implementeren.

Afhankelijk van het model en de runtime kunnen SLM-toepassingen conversatie, hulp bij programmeren, vertaling en documentsamenvattingen ondersteunen.

## Leerdoelen

Na afronding van deze cursus Edge AI voor beginners kun je:

### 🎯 **Basiskennis**
- De technische en zakelijke drijfveren achter de invoering van Edge AI begrijpen
- Edge- en cloud-AI-architecturen en de geschikte gebruikssituaties ervoor vergelijken
- De kenmerken en mogelijkheden van verschillende SLM-families herkennen
- De hardwarevereisten voor de implementatie van edge AI analyseren

### 🛠️ **Technische vaardigheden**
- SLM's implementeren op uiteenlopende platforms (Windows, mobiel, embedded, hybride cloud-edge)
- Modellen optimaliseren voor edge-beperkingen met kwantisering, pruning en compressie
- Productieklare Edge AI-toepassingen met bewaking en schaalbaarheid implementeren
- Multi-agentsystemen en frameworks voor functieaanroepen bouwen voor complexe workflows

### 🏗️ **Praktische implementatie**
- Chattoepassingen maken met lokale modelwisseling en gespreksbeheer
- RAG ontwikkelen (Retrieval-Augmented Generation) systemen met lokale documentverwerking
- Modelrouters bouwen die op intelligente wijze kiezen tussen gespecialiseerde AI-modellen
- API-frameworks ontwerpen met streaming, statusbewaking en foutafhandeling

### 🚀 **Implementatie in productie**
- SLMOps-pipelines opzetten voor modelversiebeheer, testen en implementatie
- Best practices voor beveiliging van edge-AI-toepassingen implementeren
- Schaalbare architecturen ontwerpen die edge- en cloudverwerking in balans brengen
- Bewakings- en onderhoudsstrategieën opstellen voor edge-AI-systemen in productie

## Leerresultaten

Na afloop van de cursus kun je:

### **Technische beheersing**
✅ **Productieklare Edge AI-oplossingen implementeren** op Windows-, mobiele en embedded platforms  
✅ **Modeloptimalisaties voor edge-beperkingen beoordelen**, waaronder de effecten op omvang, latentie en taakuitvoering
✅ **Intelligente agentsystemen bouwen** met functieaanroepen en orkestratie van meerdere modellen  
✅ **Schaalbare hybride edge-cloudarchitecturen maken** voor bedrijfstoepassingen

### **Toepassingen in de sector**
✅ **Productieoplossingen ontwerpen** voor voorspellend onderhoud en kwaliteitscontrole  
✅ **Zorgtoepassingen ontwikkelen** met privacyconforme verwerking van patiëntgegevens  
✅ **Systemen voor de auto-industrie bouwen** voor realtime besluitvorming en veiligheid  
✅ **Infrastructuur voor slimme steden creëren** voor verkeers-, veiligheids- en milieubewaking

### **Loopbaanontwikkeling**
✅ **EdgeAI-oplossingsarchitect**: Uitgebreide Edge AI-strategieën ontwerpen  
✅ **ML-engineer (Specialisatie in Edge)**: Modellen optimaliseren en implementeren voor edge-omgevingen  
✅ **IoT AI-ontwikkelaar**: Intelligente IoT-systemen met lokale verwerking creëren  
✅ **Mobiele AI-ontwikkelaar**: AI-gestuurde mobiele toepassingen met lokale inferentie bouwen

## Cursusopbouw

Deze cursus volgt een **stapsgewijze aanpak om expertise op te bouwen**:

### **Fase 1: Basis** (Modules 01-02)
Bouw conceptueel begrip op en verken modelfamilies

### **Fase 2: Implementatie** (Modules 03-04) 
Beheers implementatie- en optimalisatietechnieken

### **Fase 3: Productie** (Modules 05-06)
Leer over SLMOps en geavanceerde agentframeworks

### **Fase 4: Specialisatie** (Modules 07-08)
Platformspecifieke implementatie en uitgebreide voorbeelden

## Succescriteria

Houd je voortgang bij met deze concrete resultaten:

- **Portfolio-projecten**: Voltooi en documenteer een of meer voorbeeldtoepassingen
- **Prestatiebenchmarks**: Meet de model-latentie en het gebruik van middelen op het edge-apparaat van je keuze
- **Doelplatforms**: Toepassingen die draaien op Windows-, mobiele en embedded platforms
- **Klaar voor ondernemingen**: Oplossingen met kaders voor bewaking, schaalbaarheid en beveiliging

## Aan de slag

Klaar om je inzicht in de implementatie van AI te transformeren? Je begint je reis met **[Module 01: Basisbeginselen van EdgeAI](./Module01/README.md)**, waarin je de technische grondslagen onderzoekt die Edge AI mogelijk maken en praktijkvoorbeelden van toonaangevende bedrijven bestudeert.

**Volgende stap**: [📚 Module 01 - Basisbeginselen van EdgeAI →](./Module01/README.md)

---

**De toekomst van AI is lokaal, onmiddellijk en privé. Beheers Edge AI om de volgende generatie intelligente toepassingen te bouwen.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->