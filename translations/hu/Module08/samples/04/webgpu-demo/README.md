# WebGPU + ONNX Runtime-bemutató

Ez a bemutató megmutatja, hogyan futtathatók AI-modellek közvetlenül a böngészőben a hardveres gyorsítást biztosító WebGPU és az ONNX Runtime Web használatával.

## Mit mutat be

- **Böngészőalapú AI**: Modellek futtatása teljes egészében a böngészőben
- **WebGPU-gyorsítás**: Hardveresen gyorsított következtetés-végrehajtás, ha rendelkezésre áll
- **Adatvédelem az első**: Az adatok nem hagyják el az eszközödet
- **Telepítés nélkül**: Bármely kompatibilis böngészőben működik
- **Zökkenőmentes visszaállás**: WebGPU hiányában visszaáll CPU-használatra

## Követelmények

**Böngésző-kompatibilitás:**
- Chrome/Edge 113+ engedélyezett WebGPU-val
- A WebGPU állapotának ellenőrzése: `chrome://gpu`
- A WebGPU engedélyezése: `chrome://flags/#enable-unsafe-webgpu`

## A bemutató futtatása

### 1. lehetőség: helyi szerver (Ajánlott)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### 2. lehetőség: VS Code Live Server

1. Telepítsd a „Live Server” bővítményt a VS Code-ban
2. Kattints a jobb gombbal `index.html` → „Megnyitás Live Serverrel”
3. A bemutató automatikusan megnyílik a böngészőben

## Amit látni fogsz

1. **WebGPU észlelése**: Ellenőrzi a böngésző kompatibilitását
2. **Modell betöltése**: Letölti és inicializálja az MNIST-osztályozót
3. **Következtetés-végrehajtás**: Előrejelzést készít a mintadatokon
4. **Teljesítménymutatók**: Megjeleníti a betöltési időt és a következtetés-végrehajtás sebességét
5. **Eredmények megjelenítése**: Az előrejelzés megbízhatósága és a nyers kimenetek

## Várható teljesítmény

| Végrehajtási szolgáltató | Modell betöltése | Következtetés-végrehajtás | Megjegyzések |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 mp | ~10–50 ms | Hardveres gyorsítás |
| **CPU (WASM)** | ~2–5 mp | ~50–200 ms | Szoftveres tartalékmegoldás |

## Hibaelhárítás

**A WebGPU nem érhető el:**
- Frissíts Chrome-ra/Edge 113 vagy újabb verzióra
- Engedélyezd a WebGPU-t itt: `chrome://flags`
- Ellenőrizd, hogy naprakészek-e a GPU-illesztőprogramok
- A bemutató automatikusan CPU-ra vált

**Betöltési hibák:**
- Győződj meg róla, hogy HTTP-n keresztül szolgálod ki (ne file: protokollon keresztül//)
- Ellenőrizd a hálózati kapcsolatot a modell letöltéséhez
- Ellenőrizd, hogy a CORS nem blokkolja-e az ONNX-modellt

**Teljesítményproblémák:**
- A WebGPU jelentős gyorsulást biztosít a CPU-hoz képest
- Az első futtatás lassabb lehet a modell letöltése miatt
- A későbbi futtatások a böngésző gyorsítótárát használják

## Integráció a Foundry Locallal

Ez a WebGPU-bemutató a Foundry Local képességeit egészíti ki az alábbiak bemutatásával:

- **Kliensoldali következtetés-végrehajtás** a maximális adatvédelemért
- **Offline működés** amikor nincs internetkapcsolat  
- **Peremhálózati telepítés** korlátozott erőforrású környezetekhez
- **Hibrid architektúrák** a helyi és a szerveroldali következtetés-végrehajtás kombinálásával

Éles alkalmazások esetén érdemes megfontolni a következőket:
- Használd a Foundry Local szolgáltatást szerveroldali következtetés-végrehajtásra
- Használd a WebGPU-t kliensoldali előfeldolgozásra/és utófeldolgozásra
- Valósíts meg intelligens útválasztást a helyi/és távoli következtetés-végrehajtás között

## Műszaki részletek

**Használt modell:**
- MNIST számjegyosztályozó (ONNX-formátum)
- Bemenet: 28×28-as szürkeárnyalatos képek
- Kimenet: 10 osztályra vonatkozó valószínűségi eloszlás
- Méret: ~500 KB (gyors letöltés)

**ONNX Runtime Web:**
- WebGPU végrehajtási szolgáltató a GPU-gyorsításhoz
- WASM végrehajtási szolgáltató a CPU-s tartalékmegoldáshoz
- Automatikus optimalizálás és gráfoptimalizálás

**Böngésző-API-k:**
- WebGPU a hardver eléréséhez
- Web Workers a háttérfeldolgozáshoz (jövőbeli fejlesztés)
- WebAssembly a hatékony számításokhoz

## Következő lépések

- Próbáld ki egyéni ONNX-modellekkel
- Valósíts meg képfeltöltést és -osztályozást
- Adj hozzá folyamatos következtetés-végrehajtást nagyobb modellekhez
- Integrálj kamerát/és mikrofonbemenetet

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->