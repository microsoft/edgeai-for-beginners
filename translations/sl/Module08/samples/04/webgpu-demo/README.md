# Predstavitev WebGPU + ONNX Runtime

Ta predstavitev prikazuje, kako zagnati modele umetne inteligence neposredno v brskalniku z uporabo WebGPU za strojno pospeševanje in ONNX Runtime Web.

## Kaj prikazuje ta predstavitev

- **Umetna inteligenca v brskalniku**: Modele zaženite v celoti v brskalniku
- **Pospeševanje WebGPU**: Strojno pospešeno sklepanje, kadar je na voljo
- **Zasebnost na prvem mestu**: Nobeni podatki ne zapustijo vaše naprave
- **Brez namestitve**: Deluje v vseh združljivih brskalnikih
- **Prilagodljiv prehod**: Če WebGPU ni na voljo, se uporabi procesor

## Zahteve

**Združljivost brskalnikov:**
- Chrome/Edge 113+ z omogočenim WebGPU
- Preverite stanje WebGPU: `chrome://gpu`
- Omogočite WebGPU v `chrome://flags/#enable-unsafe-webgpu`

## Zagon predstavitve

### Možnost 1: Lokalni strežnik (Priporočeno)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Možnost 2: VS Code Live Server

1. V VS Code namestite razširitev »Live Server«
2. Z desno tipko miške kliknite `index.html` → »Odpri z Live Server«
3. Predstavitev se samodejno odpre v brskalniku

## Kaj boste videli

1. **Zaznavanje WebGPU**: Preveri združljivost brskalnika
2. **Nalaganje modela**: Prenese in inicializira klasifikator MNIST
3. **Izvajanje sklepanja**: Izvede napoved na vzorčnih podatkih
4. **Meritve zmogljivosti**: Prikaže čas nalaganja in hitrost sklepanja
5. **Prikaz rezultatov**: Zanesljivost napovedi in neobdelani izhodi

## Pričakovana zmogljivost

| Izvajalnik | Nalaganje modela | Sklepanje | Opombe |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 s | ~10–50 ms | Strojno pospešeno |
| **Procesor (WASM)** | ~2–5 s | ~50–200 ms | Programska rezervna možnost |

## Odpravljanje težav

**WebGPU ni na voljo:**
- Posodobite brskalnik Chrome/Edge 113+
- Omogočite WebGPU v `chrome://flags`
- Preverite, ali so gonilniki grafične kartice posodobljeni
- Predstavitev bo samodejno preklopila na procesor

**Napake pri nalaganju:**
- Prepričajte se, da vsebino strežete prek HTTP (ne prek file://)
- Preverite omrežno povezavo za prenos modela
- Preverite, ali CORS blokira model ONNX

**Težave z zmogljivostjo:**
- WebGPU znatno pospeši izvajanje v primerjavi s procesorjem
- Prvi zagon je lahko počasnejši zaradi prenosa modela
- Pri naslednjih zagonih se uporabi predpomnilnik brskalnika

## Integracija s Foundry Local

Ta predstavitev WebGPU dopolnjuje Foundry Local s prikazom:

- **sklepanja na strani odjemalca** za najvišjo raven zasebnosti
- **možnosti delovanja brez povezave** ko internet ni na voljo  
- **uvajanja na robu omrežja** za okolja z omejenimi viri
- **hibridnih arhitektur** ki združujejo lokalno in strežniško sklepanje

Za produkcijske aplikacije razmislite o naslednjem:
- Uporabite Foundry Local za strežniško sklepanje
- Uporabite WebGPU za predobdelavo na strani odjemalca/naknadno obdelavo
- Izvedite inteligentno usmerjanje med lokalnim/in oddaljenim sklepanjem

## Tehnične podrobnosti

**Uporabljeni model:**
- Klasifikator števk MNIST (format ONNX)
- Vhod: sivinske slike velikosti 28 × 28
- Izhod: porazdelitev verjetnosti za 10 razredov
- Velikost: ~500 KB (hiter prenos)

**ONNX Runtime Web:**
- Izvajalnik WebGPU za pospeševanje z grafičnim procesorjem
- Izvajalnik WASM kot rezervna možnost za procesor
- Samodejna optimizacija in optimizacija grafa

**API-ji brskalnika:**
- WebGPU za dostop do strojne opreme
- Spletni delavci za obdelavo v ozadju (prihodnja izboljšava)
- WebAssembly za učinkovito računanje

## Naslednji koraki

- Preizkusite lastne modele ONNX
- Izvedite nalaganje in klasifikacijo resničnih slik
- Dodajte pretočno sklepanje za večje modele
- Integrirajte vhod s kamere/in mikrofona

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->