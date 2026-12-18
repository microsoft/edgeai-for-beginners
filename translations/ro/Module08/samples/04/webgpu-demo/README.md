# Demonstrație WebGPU + ONNX Runtime

Această demonstrație arată cum să rulați modele AI direct în browser, folosind WebGPU pentru accelerarea hardware și ONNX Runtime Web.

## Ce demonstrează

- **AI în browser**: Rulați modelele integral în browser
- **Accelerare WebGPU**: Inferență accelerată hardware, atunci când este disponibilă
- **Confidențialitate înainte de toate**: Nicio dată nu părăsește dispozitivul
- **Fără instalare**: Funcționează în orice browser compatibil
- **Fallback fără probleme**: Folosește CPU-ul dacă WebGPU nu este disponibil

## Cerințe

**Compatibilitatea browserelor:**
- Chrome/Edge 113+ cu WebGPU activat
- Verificați starea WebGPU: `chrome://gpu`
- Activați WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Rularea demonstrației

### Opțiunea 1: Server local (Recomandat)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Opțiunea 2: VS Code Live Server

1. Instalați extensia „Live Server” în VS Code
2. Faceți clic dreapta `index.html` → „Deschideți cu Live Server”
3. Demonstrația se deschide automat în browser

## Ce veți vedea

1. **Detectarea WebGPU**: Verifică compatibilitatea browserului
2. **Încărcarea modelului**: Descarcă și inițializează clasificatorul MNIST
3. **Executarea inferenței**: Rulează o predicție pe date eșantion
4. **Indicatori de performanță**: Afișează timpul de încărcare și viteza inferenței
5. **Afișarea rezultatelor**: Încrederea predicției și rezultatele brute

## Performanță estimată

| Furnizor de execuție | Încărcarea modelului | Inferență | Note |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2-5 s | ~10-50 ms | Accelerare hardware |
| **CPU (WASM)** | ~2-5 s | ~50-200 ms | Fallback software |

## Depanare

**WebGPU nu este disponibil:**
- Actualizați Chrome/Edge 113+
- Activați WebGPU în `chrome://flags`
- Verificați dacă driverele GPU sunt actualizate
- Demonstrația va folosi automat CPU-ul ca fallback

**Erori la încărcare:**
- Asigurați-vă că serviți pagina prin HTTP (nu prin file://)
- Verificați conexiunea la rețea pentru descărcarea modelului
- Verificați dacă CORS nu blochează modelul ONNX

**Probleme de performanță:**
- WebGPU oferă o accelerare semnificativă față de CPU
- Prima rulare poate fi mai lentă din cauza descărcării modelului
- Rulările ulterioare folosesc memoria cache a browserului

## Integrarea cu Foundry Local

Această demonstrație WebGPU completează Foundry Local, arătând:

- **Inferență pe partea clientului** pentru confidențialitate maximă
- **Capacități offline** când internetul nu este disponibil  
- **Implementare la marginea rețelei** pentru medii cu resurse limitate
- **Arhitecturi hibride** care combină inferența locală și cea pe server

Pentru aplicațiile de producție, luați în considerare:
- Folosiți Foundry Local pentru inferența pe partea serverului
- Folosiți WebGPU pentru preprocesarea pe partea clientului/postprocesarea
- Implementați rutarea inteligentă între inferența locală/și cea la distanță

## Detalii tehnice

**Model utilizat:**
- Clasificator de cifre MNIST (format ONNX)
- Intrare: imagini în tonuri de gri de 28x28
- Ieșire: distribuție de probabilitate cu 10 clase
- Dimensiune: ~500 KB (descărcare rapidă)

**ONNX Runtime Web:**
- Furnizor de execuție WebGPU pentru accelerarea GPU
- Furnizor de execuție WASM pentru fallback pe CPU
- Optimizare automată și optimizarea grafului

**API-uri pentru browser:**
- WebGPU pentru acces hardware
- Web Workers pentru procesare în fundal (îmbunătățire viitoare)
- WebAssembly pentru calcul eficient

## Pașii următori

- Încercați cu modele ONNX personalizate
- Implementați încărcarea și clasificarea reală a imaginilor
- Adăugați inferența în flux pentru modele mai mari
- Integrați cu camera/și microfonul

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->