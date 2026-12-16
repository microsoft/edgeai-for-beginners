# Ukážka WebGPU + ONNX Runtime

Táto ukážka predvádza, ako spúšťať modely AI priamo v prehliadači s hardvérovou akceleráciou pomocou WebGPU a ONNX Runtime Web.

## Čo ukážka predvádza

- **AI v prehliadači**: Spúšťanie modelov výhradne v prehliadači
- **Akcelerácia pomocou WebGPU**: Hardvérovo akcelerovaná inferencia, keď je dostupná
- **Ochrana súkromia na prvom mieste**: Žiadne údaje neopustia vaše zariadenie
- **Bez inštalácie**: Funguje v každom kompatibilnom prehliadači
- **Plynulý prechod na náhradné riešenie**: Ak WebGPU nie je dostupné, použije sa CPU

## Požiadavky

**Kompatibilita s prehliadačmi:**
- Chrome/Edge 113+ so zapnutým WebGPU
- Skontrolujte stav WebGPU: `chrome://gpu`
- Zapnite WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Spustenie ukážky

### Možnosť 1: Lokálny server (Odporúčané)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Možnosť 2: Live Server vo VS Code

1. Nainštalujte rozšírenie „Live Server“ vo VS Code
2. Kliknite pravým tlačidlom `index.html` → „Otvoriť pomocou Live Server“
3. Ukážka sa automaticky otvorí v prehliadači

## Čo uvidíte

1. **Detekcia WebGPU**: Kontrola kompatibility prehliadača
2. **Načítanie modelu**: Stiahnutie a inicializácia klasifikátora MNIST
3. **Vykonanie inferencie**: Spustenie predikcie na vzorových údajoch
4. **Metriky výkonu**: Zobrazenie času načítania a rýchlosti inferencie
5. **Zobrazenie výsledkov**: Miera istoty predikcie a nespracované výstupy

## Očakávaný výkon

| Poskytovateľ vykonávania | Načítanie modelu | Inferencia | Poznámky |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2 – 5 s | ~10 – 50 ms | Hardvérová akcelerácia |
| **CPU (WASM)** | ~2 – 5 s | ~50 – 200 ms | Softvérová náhrada |

## Riešenie problémov

**WebGPU nie je dostupné:**
- Aktualizujte na Chrome/Edge 113+
- Zapnite WebGPU v `chrome://flags`
- Skontrolujte, či sú ovládače grafickej karty aktuálne
- Automaticky sa použije CPU ako náhradné riešenie

**Chyby pri načítaní:**
- Uistite sa, že obsah poskytujete cez HTTP (nie cez file://)
- Skontrolujte sieťové pripojenie na stiahnutie modelu
- Overte, či CORS neblokuje model ONNX

**Problémy s výkonom:**
- WebGPU výrazne zrýchľuje vykonávanie v porovnaní s CPU
- Prvé spustenie môže byť pomalšie, pretože sa sťahuje model
- Pri ďalších spusteniach sa využíva vyrovnávacia pamäť prehliadača

## Integrácia s Foundry Local

Táto ukážka WebGPU dopĺňa Foundry Local a predvádza:

- **Inferenciu na strane klienta** na zaistenie maximálneho súkromia
- **Možnosti práce offline** keď nie je dostupné internetové pripojenie  
- **Nasadenie na okrajových zariadeniach** pre prostredia s obmedzenými zdrojmi
- **Hybridné architektúry** kombinujúce lokálnu inferenciu s inferenciou na serveri

Pri produkčných aplikáciách zvážte:
- Použitie Foundry Local na inferenciu na strane servera
- Použitie WebGPU na predspracovanie na strane klienta/následné spracovanie
- Implementáciu inteligentného smerovania medzi lokálnou/a vzdialenou inferenciou

## Technické podrobnosti

**Použitý model:**
- Klasifikátor číslic MNIST (Formát ONNX)
- Vstup: obrázky v odtieňoch sivej s rozmermi 28 × 28
- Výstup: rozdelenie pravdepodobností do 10 tried
- Veľkosť: ~500 KB (rýchle stiahnutie)

**ONNX Runtime Web:**
- Poskytovateľ vykonávania WebGPU na akceleráciu pomocou GPU
- Poskytovateľ vykonávania WASM ako náhradné riešenie pre CPU
- Automatická optimalizácia a optimalizácia grafu

**Rozhrania API prehliadača:**
- WebGPU na prístup k hardvéru
- Web Workers na spracovanie na pozadí (budúce vylepšenie)
- WebAssembly na efektívne výpočty

## Ďalšie kroky

- Vyskúšajte vlastné modely ONNX
- Implementujte nahrávanie a klasifikáciu skutočných obrázkov
- Pridajte streamovaciu inferenciu pre väčšie modely
- Integrujte kameru/a mikrofón

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->