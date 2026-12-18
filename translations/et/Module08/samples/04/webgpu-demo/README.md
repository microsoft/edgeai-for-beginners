# WebGPU + ONNX Runtime'i demo

See demo näitab, kuidas käitada tehisintellekti mudeleid otse brauseris, kasutades riistvarakiirenduseks WebGPU-d ja ONNX Runtime Webi.

## Mida see demo näitab

- **Brauseripõhine tehisintellekt**: Käivita mudeleid täielikult brauseris
- **WebGPU kiirendus**: Võimaluse korral riistvarakiirendusega järeldamine
- **Privaatsus esikohal**: Andmed ei lahku sinu seadmest
- **Paigaldamine pole vajalik**: Töötab kõigis ühilduvates brauserites
- **Sujuv varulahendus**: Kui WebGPU pole saadaval, kasutatakse protsessorit

## Nõuded

**Brauserite ühilduvus:**
- Chrome/Edge 113+ WebGPU toega
- Kontrolli WebGPU olekut: `chrome://gpu`
- Luba WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Demo käivitamine

### 1. võimalus: kohalik server (Soovitatav)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### 2. võimalus: VS Code Live Server

1. Paigalda VS Code'is laiendus "Live Server"
2. Paremklõpsa `index.html` → "Open with Live Server"
3. Demo avaneb brauseris automaatselt

## Mida näed

1. **WebGPU tuvastamine**: Kontrollib brauseri ühilduvust
2. **Mudeli laadimine**: Laadib alla ja lähtestab MNIST-i klassifikaatori
3. **Järeldamise käivitamine**: Teeb näidisandmete põhjal ennustuse
4. **Jõudlusnäitajad**: Näitab laadimisaega ja järeldamise kiirust
5. **Tulemuste kuvamine**: Ennustuse usaldusväärsus ja töötlemata väljundid

## Eeldatav jõudlus

| Täitmispakkuja | Mudeli laadimine | Järeldamine | Märkused |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 s | ~10–50 ms | Riistvarakiirendusega |
| **Protsessor (WASM)** | ~2–5 s | ~50–200 ms | Tarkvaraline varulahendus |

## Tõrkeotsing

**WebGPU pole saadaval:**
- Uuenda Chrome'i/Edge 113+
- Luba WebGPU rakenduses `chrome://flags`
- Kontrolli, kas graafikakaardi draiverid on ajakohased
- Demo kasutab automaatselt protsessorit varulahendusena

**Laadimistõrked:**
- Veendu, et kasutad HTTP kaudu serverit (mitte file://)
- Kontrolli mudeli allalaadimiseks võrguühendust
- Veendu, et CORS ei blokeeri ONNX-mudelit

**Jõudlusprobleemid:**
- WebGPU kiirendab tööd protsessoriga võrreldes märkimisväärselt
- Esimene käivitus võib mudeli allalaadimise tõttu aeglasem olla
- Järgmistel käivitustel kasutatakse brauseri vahemälu

## Lõimimine Foundry Localiga

See WebGPU demo täiendab Foundry Localit, näidates järgmist:

- **Kliendipoolne järeldamine** maksimaalse privaatsuse tagamiseks
- **Võrguühenduseta võimalused** kui internet pole saadaval  
- **Servas juurutamine** piiratud ressurssidega keskkondades
- **Hübriidarhitektuurid** kohalikku ja serveripoolset järeldamist ühendades

Tootmisrakenduste puhul kaalu järgmist:
- Kasuta serveripoolseks järeldamiseks Foundry Localit
- Kasuta kliendipoolseks eeltöötluseks WebGPU-d/järeltöötluseks
- Rakenda nutikat marsruutimist kohaliku ja/kaugjäreldamise vahel

## Tehnilised üksikasjad

**Kasutatav mudel:**
- MNIST-i numbrite klassifikaator (ONNX-vorming)
- Sisend: 28x28 halltoonipilti
- Väljund: 10 klassi tõenäosusjaotus
- Suurus: ~500 KB (kiire allalaadimine)

**ONNX Runtime Web:**
- WebGPU täitmispakkuja GPU-kiirenduseks
- WASM-i täitmispakkuja protsessori varulahendusena
- Automaatne optimeerimine ja arvutusgraafi optimeerimine

**Brauseri API-d:**
- WebGPU riistvarale juurdepääsuks
- Web Workers taustal töötlemiseks (tulevane täiustus)
- WebAssembly tõhusaks arvutamiseks

## Järgmised sammud

- Proovi kohandatud ONNX-mudeleid
- Lisa piltide üleslaadimine ja klassifitseerimine
- Lisa suuremate mudelite jaoks voogjäreldamine
- Lõimi kaamera/ja mikrofoni sisend

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->