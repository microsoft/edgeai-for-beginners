# Ukázka WebGPU + ONNX Runtime

Tato ukázka předvádí, jak spouštět modely AI přímo v prohlížeči s hardwarovou akcelerací pomocí WebGPU a ONNX Runtime Web.

## Co tato ukázka předvádí

- **AI v prohlížeči**: Spouštění modelů přímo v prohlížeči
- **Akcelerace WebGPU**: Hardwarově akcelerované vyhodnocování, je-li dostupné
- **Důraz na soukromí**: Žádná data neopouštějí vaše zařízení
- **Bez instalace**: Funguje v každém kompatibilním prohlížeči
- **Plynulé přepnutí**: Pokud není WebGPU dostupné, použije se CPU

## Požadavky

**Kompatibilita s prohlížeči:**
- Chrome/Edge 113+ se zapnutým WebGPU
- Zkontrolovat stav WebGPU: `chrome://gpu`
- Povolit WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Spuštění ukázky

### Možnost 1: Lokální server (Doporučeno)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Možnost 2: Live Server ve VS Code

1. Nainstalujte rozšíření „Live Server“ ve VS Code
2. Klikněte pravým tlačítkem `index.html` → „Otevřít pomocí Live Server“
3. Ukázka se automaticky otevře v prohlížeči

## Co uvidíte

1. **Detekce WebGPU**: Kontrola kompatibility prohlížeče
2. **Načtení modelu**: Stažení a inicializace klasifikátoru MNIST
3. **Provedení vyhodnocení**: Provede predikci na ukázkových datech
4. **Metriky výkonu**: Zobrazení doby načítání a rychlosti vyhodnocování
5. **Zobrazení výsledků**: Míra jistoty predikce a nezpracované výstupy

## Očekávaný výkon

| Poskytovatel výpočtů | Načtení modelu | Vyhodnocení | Poznámky |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 s | ~10–50 ms | Hardwarová akcelerace |
| **CPU (WASM)** | ~2–5 s | ~50–200 ms | Softwarové náhradní řešení |

## Řešení problémů

**WebGPU není dostupné:**
- Aktualizujte Chrome/Edge 113+
- Povolte WebGPU v `chrome://flags`
- Zkontrolujte, zda jsou ovladače GPU aktuální
- Ukázka automaticky přejde na CPU

**Chyby při načítání:**
- Ujistěte se, že stránku poskytujete přes HTTP (nikoli přes file://)
- Zkontrolujte síťové připojení pro stažení modelu
- Ověřte, že CORS neblokuje model ONNX

**Problémy s výkonem:**
- WebGPU výrazně zrychluje výpočty oproti CPU
- První spuštění může být pomalejší kvůli stahování modelu
- Při dalších spuštěních se využije mezipaměť prohlížeče

## Integrace s Foundry Local

Tato ukázka WebGPU doplňuje Foundry Local a předvádí:

- **Vyhodnocování na straně klienta** pro maximální soukromí
- **Možnost práce offline** když není k dispozici internet  
- **Nasazení na okraji sítě** pro prostředí s omezenými prostředky
- **Hybridní architektury** kombinující místní a serverové vyhodnocování

U produkčních aplikací zvažte:
- Použijte Foundry Local pro serverové vyhodnocování
- Použijte WebGPU pro předzpracování na straně klienta/následné zpracování
- Implementujte inteligentní směrování mezi místním/a vzdáleným vyhodnocováním

## Technické podrobnosti

**Použitý model:**
- Klasifikátor číslic MNIST (Formát ONNX)
- Vstup: obrázky ve stupních šedi o rozměrech 28 × 28
- Výstup: rozdělení pravděpodobnosti do 10 tříd
- Velikost: ~500 kB (rychlé stažení)

**ONNX Runtime Web:**
- Poskytovatel výpočtů WebGPU pro akceleraci GPU
- Poskytovatel výpočtů WASM jako náhradní řešení pro CPU
- Automatická optimalizace a optimalizace grafu

**Rozhraní API prohlížeče:**
- WebGPU pro přístup k hardwaru
- Web Workers pro zpracování na pozadí (budoucí vylepšení)
- WebAssembly pro efektivní výpočty

## Další kroky

- Vyzkoušejte vlastní modely ONNX
- Implementujte nahrávání a klasifikaci skutečných obrázků
- Přidejte průběžné vyhodnocování pro větší modely
- Integrujte kameru/vstup z mikrofonu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->