# WebGPU + ONNX Runtime: demonstracija

Ova demonstracija prikazuje kako pokretati modele umjetne inteligencije izravno u pregledniku koristeći WebGPU za hardversko ubrzanje i ONNX Runtime Web.

## Što ova demonstracija prikazuje

- **Umjetna inteligencija u pregledniku**: Pokretanje modela u cijelosti u pregledniku
- **Ubrzanje putem WebGPU-a**: Hardverski ubrzano zaključivanje kada je dostupno
- **Privatnost na prvom mjestu**: Podaci ne napuštaju vaš uređaj
- **Bez instalacije**: Radi u svakom kompatibilnom pregledniku
- **Automatski rezervni način rada**: Prebacuje se na CPU ako WebGPU nije dostupan

## Preduvjeti

**Kompatibilnost preglednika:**
- Chrome/Edge 113+ s omogućenim WebGPU-om
- Provjerite status WebGPU-a: `chrome://gpu`
- Omogućite WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Pokretanje demonstracije

### 1. mogućnost: lokalni poslužitelj (Preporučeno)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### 2. mogućnost: VS Code Live Server

1. Instalirajte proširenje „Live Server” u VS Codeu
2. Kliknite desnom tipkom miša `index.html` → „Otvori pomoću Live Servera”
3. Demonstracija će se automatski otvoriti u pregledniku

## Što ćete vidjeti

1. **Detekcija WebGPU-a**: Provjerava kompatibilnost preglednika
2. **Učitavanje modela**: Preuzima i inicijalizira MNIST klasifikator
3. **Izvršavanje zaključivanja**: Pokreće predviđanje na oglednim podacima
4. **Mjerne vrijednosti performansi**: Prikazuje vrijeme učitavanja i brzinu zaključivanja
5. **Prikaz rezultata**: Pouzdanost predviđanja i neobrađeni rezultati

## Očekivane performanse

| Pružatelj izvršavanja | Učitavanje modela | Zaključivanje | Napomene |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 s | ~10–50 ms | Hardversko ubrzanje |
| **CPU (WASM)** | ~2–5 s | ~50–200 ms | Softverski rezervni način rada |

## Rješavanje problema

**WebGPU nije dostupan:**
- Ažurirajte Chrome/Edge 113+
- Omogućite WebGPU u pregledniku `chrome://flags`
- Provjerite jesu li upravljački programi grafičke kartice ažurni
- Demonstracija će se automatski prebaciti na CPU

**Pogreške pri učitavanju:**
- Provjerite poslužujete li sadržaj putem HTTP-a (a ne putem file://)
- Provjerite mrežnu vezu za preuzimanje modela
- Provjerite blokira li CORS ONNX model

**Problemi s performansama:**
- WebGPU znatno ubrzava rad u usporedbi s CPU-om
- Prvo pokretanje može biti sporije zbog preuzimanja modela
- Pri sljedećim pokretanjima koristi se predmemorija preglednika

## Integracija s Foundry Localom

Ova demonstracija WebGPU-a nadopunjuje Foundry Local prikazujući:

- **Zaključivanje na klijentskoj strani** za maksimalnu privatnost
- **Mogućnosti rada izvan mreže** kada internet nije dostupan  
- **Implementaciju na rubu mreže** za okruženja s ograničenim resursima
- **Hibridne arhitekture** koje kombiniraju lokalno zaključivanje i zaključivanje na poslužitelju

Za aplikacije u produkciji razmotrite sljedeće:
- Koristite Foundry Local za zaključivanje na poslužiteljskoj strani
- Koristite WebGPU za predobradu na klijentskoj strani/naknadnu obradu
- Implementirajte inteligentno usmjeravanje između lokalnog/i udaljenog zaključivanja

## Tehnički detalji

**Korišteni model:**
- MNIST klasifikator znamenki (ONNX format)
- Ulaz: slike u sivim tonovima veličine 28x28
- Izlaz: raspodjela vjerojatnosti za 10 klasa
- Veličina: ~500 KB (brzo preuzimanje)

**ONNX Runtime Web:**
- Pružatelj izvršavanja WebGPU za ubrzanje GPU-om
- Pružatelj izvršavanja WASM za rezervni način rada na CPU-u
- Automatska optimizacija i optimizacija grafa

**API-ji preglednika:**
- WebGPU za pristup hardveru
- Web Workers za obradu u pozadini (buduće poboljšanje)
- WebAssembly za učinkovito računanje

## Sljedeći koraci

- Isprobajte prilagođene ONNX modele
- Implementirajte učitavanje i klasifikaciju stvarnih slika
- Dodajte zaključivanje strujanjem za veće modele
- Integrirajte s kamerom/i unosom s mikrofona

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->