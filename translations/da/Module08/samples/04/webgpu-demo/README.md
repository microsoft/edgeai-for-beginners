# WebGPU + ONNX Runtime-demo

Denne demo viser, hvordan du kører AI-modeller direkte i browseren ved hjælp af WebGPU til hardwareacceleration og ONNX Runtime Web.

## Dette demonstreres

- **Browserbaseret AI**: Kør modeller udelukkende i browseren
- **WebGPU-acceleration**: Hardwareaccelereret inferens, når det er tilgængeligt
- **Privatliv i fokus**: Ingen data forlader din enhed
- **Ingen installation**: Fungerer i alle kompatible browsere
- **Problemfri reservefunktion**: Skifter til CPU, hvis WebGPU ikke er tilgængeligt

## Krav

**Browserkompatibilitet:**
- Chrome/Edge 113+ med WebGPU aktiveret
- Kontrollér WebGPU-status: `chrome://gpu`
- Aktivér WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Kør demoen

### Mulighed 1: Lokal server (Anbefalet)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Mulighed 2: VS Code Live Server

1. Installér udvidelsen "Live Server" i VS Code
2. Højreklik `index.html` → "Åbn med Live Server"
3. Demoen åbnes automatisk i browseren

## Det kan du forvente

1. **Registrering af WebGPU**: Kontrollerer browserkompatibiliteten
2. **Indlæsning af model**: Downloader og initialiserer MNIST-klassifikatoren
3. **Kørsel af inferens**: Kører forudsigelse på eksempeldata
4. **Ydelsesmålinger**: Viser indlæsningstid og inferenshastighed
5. **Visning af resultater**: Forudsigelsens sikkerhed og rå output

## Forventet ydeevne

| Kørselsmiljø | Indlæsning af model | Inferens | Bemærkninger |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2-5 sek. | ~10-50 ms | Hardwareaccelereret |
| **CPU (WASM)** | ~2-5 sek. | ~50-200 ms | Softwarebaseret reservefunktion |

## Fejlfinding

**WebGPU er ikke tilgængeligt:**
- Opdatér til Chrome/Edge 113+
- Aktivér WebGPU i `chrome://flags`
- Kontrollér, at GPU-driverne er opdaterede
- Demoen skifter automatisk til CPU

**Indlæsningsfejl:**
- Sørg for, at du kører via HTTP (ikke file://)
- Kontrollér netværksforbindelsen for download af modellen
- Kontrollér, at CORS ikke blokerer ONNX-modellen

**Ydelsesproblemer:**
- WebGPU giver en betydelig hastighedsforbedring i forhold til CPU
- Første kørsel kan være langsommere på grund af download af modellen
- Efterfølgende kørsler bruger browserens cache

## Integration med Foundry Local

Denne WebGPU-demo supplerer Foundry Local ved at vise:

- **Inferens på klientsiden** for maksimal beskyttelse af privatlivet
- **Offlinefunktioner** når internetforbindelsen ikke er tilgængelig  
- **Edge-implementering** til miljøer med begrænsede ressourcer
- **Hybride arkitekturer** der kombinerer lokal inferens og inferens på serveren

Overvej følgende til produktionsapplikationer:
- Brug Foundry Local til inferens på serversiden
- Brug WebGPU til forbehandling på klientsiden/efterbehandling
- Implementér intelligent dirigering mellem lokal/og ekstern inferens

## Tekniske detaljer

**Anvendt model:**
- MNIST-cifferklassifikator (ONNX-format)
- Input: 28x28 gråtonebilleder
- Output: sandsynlighedsfordeling med 10 klasser
- Størrelse: ~500 KB (hurtig download)

**ONNX Runtime Web:**
- WebGPU-kørselsmiljø til GPU-acceleration
- WASM-kørselsmiljø til reservefunktion med CPU
- Automatisk optimering og grafoptimering

**Browser-API'er:**
- WebGPU til hardwareadgang
- Web Workers til behandling i baggrunden (fremtidig forbedring)
- WebAssembly til effektiv beregning

## Næste trin

- Prøv med brugerdefinerede ONNX-modeller
- Implementér upload og klassificering af rigtige billeder
- Tilføj streaminginferens til større modeller
- Integrér med kamera/mikrofoninput

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->