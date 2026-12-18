# WebGPU + ONNX Runtime-demo

Deze demo laat zien hoe je AI-modellen rechtstreeks in de browser uitvoert met WebGPU voor hardwareversnelling en ONNX Runtime Web.

## Wat deze demo laat zien

- **AI in de browser**: Voer modellen volledig in de browser uit
- **WebGPU-versnelling**: Hardwareversnelde inferentie indien beschikbaar
- **Privacy voorop**: Er verlaat geen data je apparaat
- **Geen installatie**: Werkt in elke compatibele browser
- **Terugvaloptie**: Schakelt over op de CPU als WebGPU niet beschikbaar is

## Vereisten

**Browsercompatibiliteit:**
- Chrome/Edge 113+ met WebGPU ingeschakeld
- WebGPU-status controleren: `chrome://gpu`
- WebGPU inschakelen: `chrome://flags/#enable-unsafe-webgpu`

## De demo uitvoeren

### Optie 1: Lokale server (Aanbevolen)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Optie 2: VS Code Live Server

1. Installeer de extensie "Live Server" in VS Code
2. Klik met de rechtermuisknop op `index.html` → "Openen met Live Server"
3. De demo wordt automatisch in de browser geopend

## Wat je te zien krijgt

1. **WebGPU-detectie**: Controleert de browsercompatibiliteit
2. **Model laden**: Downloadt en initialiseert de MNIST-classifier
3. **Inferentie uitvoeren**: Voert een voorspelling uit op voorbeeldgegevens
4. **Prestatiestatistieken**: Toont de laadtijd en inferentiesnelheid
5. **Resultaten weergeven**: Voorspellingszekerheid en ruwe uitvoer

## Verwachte prestaties

| Uitvoeringsprovider | Model laden | Inferentie | Opmerkingen |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2-5 s | ~10-50 ms | Hardwareversneld |
| **CPU (WASM)** | ~2-5 s | ~50-200 ms | Terugval op software |

## Problemen oplossen

**WebGPU niet beschikbaar:**
- Werk Chrome bij naar/Edge 113+
- Schakel WebGPU in via `chrome://flags`
- Controleer of de GPU-stuurprogramma's up-to-date zijn
- De demo schakelt automatisch over op de CPU

**Laadproblemen:**
- Zorg ervoor dat je de demo via HTTP serveert (niet via file://)
- Controleer de netwerkverbinding voor het downloaden van het model
- Controleer of CORS het ONNX-model niet blokkeert

**Prestatieproblemen:**
- WebGPU biedt aanzienlijke snelheidswinst ten opzichte van de CPU
- De eerste uitvoering kan trager zijn doordat het model wordt gedownload
- Bij volgende uitvoeringen wordt de browsercache gebruikt

## Integratie met Foundry Local

Deze WebGPU-demo vormt een aanvulling op Foundry Local en laat het volgende zien:

- **Inferentie aan de clientzijde** voor maximale privacy
- **Offline mogelijkheden** wanneer er geen internet beschikbaar is  
- **Implementatie aan de rand** voor omgevingen met beperkte middelen
- **Hybride architecturen** die lokale en serverinferentie combineren

Overweeg voor productieapplicaties het volgende:
- Gebruik Foundry Local voor inferentie aan de serverzijde
- Gebruik WebGPU voor voorbewerking aan de clientzijde/nabewerking
- Implementeer intelligente routering tussen lokale/externe inferentie

## Technische details

**Gebruikt model:**
- MNIST-cijferclassifier (ONNX-indeling)
- Invoer: grijswaardenafbeeldingen van 28x28 pixels
- Uitvoer: kansverdeling over 10 klassen
- Grootte: ~500 KB (snel te downloaden)

**ONNX Runtime Web:**
- WebGPU-uitvoeringsprovider voor GPU-versnelling
- WASM-uitvoeringsprovider als terugvaloptie voor de CPU
- Automatische optimalisatie en optimalisatie van de rekengrafiek

**Browser-API's:**
- WebGPU voor toegang tot hardware
- Web Workers voor achtergrondverwerking (toekomstige verbetering)
- WebAssembly voor efficiënte berekeningen

## Volgende stappen

- Probeer aangepaste ONNX-modellen uit
- Implementeer het uploaden en classificeren van echte afbeeldingen
- Voeg streaminginferentie toe voor grotere modellen
- Integreer met camera-/en microfooningang

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->