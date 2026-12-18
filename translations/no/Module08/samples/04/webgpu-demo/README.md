# WebGPU + ONNX Runtime-demo

Denne demoen viser hvordan du kjører AI-modeller direkte i nettleseren ved hjelp av WebGPU for maskinvareakselerasjon og ONNX Runtime Web.

## Dette demonstreres

- **Nettleserbasert AI**: Kjør modeller utelukkende i nettleseren
- **WebGPU-akselerasjon**: Maskinvareakselerert inferens når det er tilgjengelig
- **Personvern først**: Ingen data forlater enheten din
- **Ingen installasjon**: Fungerer i alle kompatible nettlesere
- **Sømløs reservefunksjon**: Bruker CPU som reserve hvis WebGPU ikke er tilgjengelig

## Krav

**Nettleserkompatibilitet:**
- Chrome/Edge 113+ med WebGPU aktivert
- Kontroller WebGPU-status: `chrome://gpu`
- Aktiver WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Kjør demoen

### Alternativ 1: Lokal server (Anbefales)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Alternativ 2: VS Code Live Server

1. Installer utvidelsen «Live Server» i VS Code
2. Høyreklikk `index.html` → «Åpne med Live Server»
3. Demoen åpnes automatisk i nettleseren

## Dette får du se

1. **Oppdagelse av WebGPU**: Kontrollerer nettleserkompatibilitet
2. **Innlasting av modell**: Laster ned og initialiserer MNIST-klassifikatoren
3. **Kjøring av inferens**: Kjører prediksjon på eksempeldata
4. **Ytelsesmålinger**: Viser innlastingstid og inferenshastighet
5. **Visning av resultater**: Prediksjonssikkerhet og råutdata

## Forventet ytelse

| Kjøringsmiljø | Modellinnlasting | Inferens | Merknader |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 s | ~10–50 ms | Maskinvareakselerert |
| **CPU (WASM)** | ~2–5 s | ~50–200 ms | Programvarebasert reserve |

## Feilsøking

**WebGPU er ikke tilgjengelig:**
- Oppdater til Chrome/Edge 113+
- Aktiver WebGPU i `chrome://flags`
- Kontroller at GPU-driverne er oppdaterte
- Demoen bruker automatisk CPU som reserve

**Feil ved innlasting:**
- Kontroller at du bruker HTTP (ikke file://)
- Kontroller nettverkstilkoblingen for nedlasting av modellen
- Kontroller at CORS ikke blokkerer ONNX-modellen

**Ytelsesproblemer:**
- WebGPU gir betydelig høyere hastighet enn CPU
- Første kjøring kan være tregere på grunn av nedlasting av modellen
- Ved senere kjøringer brukes nettleserens hurtigbuffer

## Integrasjon med Foundry Local

Denne WebGPU-demoen utfyller Foundry Local ved å vise:

- **Inferens på klientsiden** for maksimalt personvern
- **Frakoblede funksjoner** når internett ikke er tilgjengelig  
- **Kantdistribusjon** for miljøer med begrensede ressurser
- **Hybride arkitekturer** som kombinerer lokal inferens og inferens på serveren

For produksjonsapplikasjoner bør du vurdere å:
- Bruke Foundry Local til inferens på serversiden
- Bruke WebGPU til forhåndsbehandling på klientsiden/etterbehandling
- Implementere intelligent ruting mellom lokal/og ekstern inferens

## Tekniske detaljer

**Modell som brukes:**
- MNIST-sifferklassifikator (ONNX-format)
- Inndata: gråtonebilder på 28x28 piksler
- Utdata: sannsynlighetsfordeling for 10 klasser
- Størrelse: ~500 KB (rask nedlasting)

**ONNX Runtime Web:**
- WebGPU-kjøringsmiljø for GPU-akselerasjon
- WASM-kjøringsmiljø for CPU-reserve
- Automatisk optimalisering og grafoptimalisering

**Nettleser-API-er:**
- WebGPU for maskinvaretilgang
- Web Workers for bakgrunnsbehandling (forbedring i fremtiden)
- WebAssembly for effektiv beregning

## Neste steg

- Prøv med egendefinerte ONNX-modeller
- Implementer opplasting og klassifisering av bilder
- Legg til strømmende inferens for større modeller
- Integrer med kamera/og mikrofoninngang

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->