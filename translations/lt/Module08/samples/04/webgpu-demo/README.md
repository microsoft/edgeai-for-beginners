# WebGPU + ONNX Runtime demonstracija

Šioje demonstracijoje rodoma, kaip paleisti DI modelius tiesiogiai naršyklėje, naudojant WebGPU aparatiniam spartinimui ir ONNX Runtime Web.

## Kas demonstruojama

- **DI naršyklėje**: Paleiskite modelius tik naršyklėje
- **WebGPU spartinimas**: Aparatine įranga spartinamas išvedimas, kai tai įmanoma
- **Pirmenybė privatumui**: Jokie duomenys nepalieka jūsų įrenginio
- **Nereikia diegti**: Veikia bet kurioje suderinamoje naršyklėje
- **Sklandus perėjimas prie atsarginio režimo**: Jei WebGPU nepasiekiama, naudojamas procesorius

## Reikalavimai

**Naršyklių suderinamumas:**
- Chrome/Edge 113+ su įjungta WebGPU
- Patikrinkite WebGPU būseną: `chrome://gpu`
- Įjunkite WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Demonstracijos paleidimas

### 1 parinktis: vietinis serveris (Rekomenduojama)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### 2 parinktis: VS Code Live Server

1. Įdiekite VS Code plėtinį „Live Server“
2. Spustelėkite dešiniuoju pelės mygtuku `index.html` → „Open with Live Server“
3. Demonstracija bus automatiškai atidaryta naršyklėje

## Ką matysite

1. **WebGPU aptikimas**: Tikrinamas naršyklės suderinamumas
2. **Modelio įkėlimas**: Atsisiunčiamas ir inicijuojamas MNIST klasifikatorius
3. **Išvedimo vykdymas**: Atliekama pavyzdinių duomenų prognozė
4. **Našumo metrikos**: Rodomas įkėlimo laikas ir išvedimo sparta
5. **Rezultatų rodymas**: Prognozės patikimumas ir neapdoroti išvesties duomenys

## Tikėtinas našumas

| Vykdymo teikėjas | Modelio įkėlimas | Išvedimas | Pastabos |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2-5s | ~10-50ms | Aparatinės įrangos spartinimas |
| **CPU (WASM)** | ~2-5s | ~50-200ms | Programinis atsarginis režimas |

## Trikčių šalinimas

**WebGPU nepasiekiama:**
- Atnaujinkite į Chrome/Edge 113+
- Įjunkite WebGPU skiltyje `chrome://flags`
- Patikrinkite, ar GPU tvarkyklės atnaujintos
- Demonstracija automatiškai pereis prie CPU

**Įkėlimo klaidos:**
- Įsitikinkite, kad turinys teikiamas per HTTP (o ne file://)
- Patikrinkite tinklo ryšį, reikalingą modeliui atsisiųsti
- Patikrinkite, ar CORS neblokuoja ONNX modelio

**Našumo problemos:**
- WebGPU gerokai paspartina vykdymą, palyginti su CPU
- Pirmasis paleidimas gali būti lėtesnis, nes atsisiunčiamas modelis
- Vėlesniems paleidimams naudojama naršyklės talpykla

## Integravimas su Foundry Local

Ši WebGPU demonstracija papildo Foundry Local ir parodo:

- **Išvedimas kliento pusėje** siekiant maksimalaus privatumo
- **Galimybė veikti neprisijungus** kai nėra interneto ryšio  
- **Diegimas periferiniuose įrenginiuose** ribotų išteklių aplinkose
- **Hibridinės architektūros** derinančios vietinį ir serverio išvedimą

Kuriant produkcines programas, apsvarstykite galimybę:
- Naudoti Foundry Local išvedimui serverio pusėje
- Naudoti WebGPU išankstiniam apdorojimui kliento pusėje/ir vėlesniam apdorojimui
- Įgyvendinti išmanų maršrutizavimą tarp vietinio/ir nuotolinio išvedimo

## Techninė informacija

**Naudojamas modelis:**
- MNIST skaitmenų klasifikatorius (ONNX formatas)
- Įvestis: 28x28 pilkų atspalvių vaizdai
- Išvestis: 10 klasių tikimybių pasiskirstymas
- Dydis: ~500KB (greitas atsisiuntimas)

**ONNX Runtime Web:**
- WebGPU vykdymo teikėjas GPU spartinimui
- WASM vykdymo teikėjas atsarginiam vykdymui CPU
- Automatinis optimizavimas ir grafų optimizavimas

**Naršyklės API:**
- WebGPU prieigai prie aparatinės įrangos
- Web Workers foniniam apdorojimui (būsimam patobulinimui)
- WebAssembly efektyviems skaičiavimams

## Tolesni veiksmai

- Išbandykite su pasirinktiniais ONNX modeliais
- Įgyvendinkite tikrą vaizdų įkėlimą ir klasifikavimą
- Pridėkite didesnių modelių srautinį išvedimą
- Integruokite su kamera/ir mikrofono įvestimi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->