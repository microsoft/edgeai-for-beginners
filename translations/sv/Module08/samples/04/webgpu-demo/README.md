# WebGPU + ONNX Runtime-demo

Den här demon visar hur du kör AI-modeller direkt i webbläsaren med maskinvaruacceleration via WebGPU och ONNX Runtime Web.

## Det här demonstrerar

- **Webbläsarbaserad AI**: Kör modeller helt och hållet i webbläsaren
- **WebGPU-acceleration**: Maskinvaruaccelererad inferens när det är möjligt
- **Integritet i första hand**: Ingen data lämnar din enhet
- **Ingen installation**: Fungerar i alla kompatibla webbläsare
- **Smidig reservlösning**: Växlar till CPU om WebGPU inte är tillgängligt

## Krav

**Webbläsarkompatibilitet:**
- Chrome/Edge 113+ med WebGPU aktiverat
- Kontrollera WebGPU-status: `chrome://gpu`
- Aktivera WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Köra demon

### Alternativ 1: Lokal server (Rekommenderas)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Alternativ 2: VS Code Live Server

1. Installera tillägget "Live Server" i VS Code
2. Högerklicka på `index.html` → "Open with Live Server"
3. Demon öppnas automatiskt i webbläsaren

## Det här visas

1. **WebGPU-detektering**: Kontrollerar webbläsarkompatibilitet
2. **Modellinläsning**: Laddar ned och initierar MNIST-klassificeraren
3. **Inferenskörning**: Kör en prediktion på exempeldata
4. **Prestandamått**: Visar inläsningstid och inferenshastighet
5. **Resultatvisning**: Prediktionens konfidens och råa utdata

## Förväntad prestanda

| Körningsmiljö | Modellinläsning | Inferens | Anmärkningar |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 s | ~10–50 ms | Maskinvaruaccelererad |
| **CPU (WASM)** | ~2–5 s | ~50–200 ms | Programvarubaserad reservlösning |

## Felsökning

**WebGPU är inte tillgängligt:**
- Uppdatera till Chrome/Edge 113+
- Aktivera WebGPU i `chrome://flags`
- Kontrollera att grafikdrivrutinerna är aktuella
- Demon växlar automatiskt till CPU

**Inläsningsfel:**
- Se till att du använder en HTTP-server (inte file://)
- Kontrollera nätverksanslutningen för nedladdning av modellen
- Kontrollera att CORS inte blockerar ONNX-modellen

**Prestandaproblem:**
- WebGPU ger en betydande hastighetsökning jämfört med CPU
- Den första körningen kan vara långsammare på grund av nedladdningen av modellen
- Efterföljande körningar använder webbläsarens cache

## Integrering med Foundry Local

Den här WebGPU-demon kompletterar Foundry Local genom att visa:

- **Inferens på klientsidan** för maximal integritet
- **Offlinemöjligheter** när internet inte är tillgängligt  
- **Distribution vid nätverkskanten** för miljöer med begränsade resurser
- **Hybridarkitekturer** som kombinerar lokal inferens och inferens på servern

För produktionsapplikationer bör du överväga att:
- Använda Foundry Local för inferens på serversidan
- Använda WebGPU för förbehandling på klientsidan/efterbehandling
- Implementera intelligent dirigering mellan lokal/och fjärrbaserad inferens

## Tekniska detaljer

**Använd modell:**
- MNIST-sifferklassificerare (ONNX-format)
- Indata: gråskalebilder på 28 × 28
- Utdata: sannolikhetsfördelning över 10 klasser
- Storlek: ~500 KB (snabb nedladdning)

**ONNX Runtime Web:**
- WebGPU-körningsmiljö för GPU-acceleration
- WASM-körningsmiljö för reservlösning med CPU
- Automatisk optimering och grafoptimering

**Webbläsar-API:er:**
- WebGPU för åtkomst till maskinvara
- Web Workers för bakgrundsbearbetning (framtida förbättring)
- WebAssembly för effektiv beräkning

## Nästa steg

- Prova med anpassade ONNX-modeller
- Implementera uppladdning och klassificering av riktiga bilder
- Lägg till strömmande inferens för större modeller
- Integrera med kamera/mikrofonindata

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->