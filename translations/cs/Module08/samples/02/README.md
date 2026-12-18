# Ukázka 02: Integrace OpenAI SDK

Ukázka předvádí pokročilou integraci s OpenAI Python SDK, podporuje Microsoft Foundry Local i Azure OpenAI, streamované odpovědi a správné zpracování chyb.

## Přehled

Tato ukázka předvádí:
- Snadné přepínání mezi Foundry Local a Azure OpenAI
- Streamované dokončování chatu pro lepší uživatelský zážitek
- Správné použití SDK FoundryLocalManager
- Robustní zpracování chyb a záložní mechanismy
- Vzory kódu připravené pro produkční nasazení

Cloudová cesta Azure používá rozhraní Microsoft Foundry Models v1 API ve verzi GA. Nastavte
koncový bod prostředku bez cesty; ukázková aplikace připojí `/openai/v1/` a nevyžaduje
parametr `api-version` nastavení.

## Požadavky

- **Foundry Local**: Nainstalováno (SDK načte vybraný model a může spustit volitelnou službu HTTP)
- **Python**: verze 3.11–3.13 se sdílenými požadavky Module08 a OpenAI SDK
- **Azure OpenAI**: Platný koncový bod a klíč API (pro cloudové odvozování)

## Instalace

1. **Nastavení prostředí Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Instalace závislostí:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Výběr místního modelu (volitelné):** nastavte `MODEL` na alias z katalogu; výchozí hodnota je `qwen3-0.6b`.

Příklad streamování zobrazí upozornění, pokud model nevrátí žádný viditelný text nebo dosáhne limitu
výstupu. Úspěšná odpověď HTTP nemusí vždy znamenat, že je odpověď dokončená.
U výchozího modelu Foundry Local Qwen3 přidá rychlý start zdokumentovaný
`/no_think` přepínač a použije alespoň 512 výstupních tokenů, aby krátká ukázka měla dostatek prostoru
pro zobrazení textu. Ostatní poskytovatelé a aliasy modelů zachovávají stávající nastavení.

## Scénáře použití

### Foundry Local (Výchozí)

**Možnost 1: Použití FoundryLocalManager (Doporučeno)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Architektura kódu

### Vzor továrny klientů

Ukázka používá vzor továrny k vytvoření vhodných klientů:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Streamované odpovědi

Ukázka předvádí streamování pro generování odpovědí v reálném čase:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Proměnné prostředí

### Konfigurace Foundry Local

| Proměnná | Popis | Výchozí hodnota | Povinné |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local nebo název nasazení Azure | `qwen3-0.6b` | Ne |

### Konfigurace Azure OpenAI

| Proměnná | Popis | Výchozí hodnota | Povinné |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Koncový bod prostředku Azure OpenAI | - | Ano |
| `AZURE_OPENAI_API_KEY` | Klíč Azure OpenAI API | - | Ano |
| `MODEL` | Název nasazení Azure | `your-deployment-name` | Ano |

## Pokročilé funkce

### Automatické zjišťování služby

Ukázka automaticky rozpozná vhodnou službu podle proměnných prostředí:

1. **Režim Azure**: Pokud jsou nastaveny `AZURE_OPENAI_ENDPOINT` a `AZURE_OPENAI_API_KEY` jsou nastaveny
2. **Foundry Local**: Použije se ve výchozím nastavení, pokud nejsou nakonfigurovány přihlašovací údaje Azure

### Zpracování chyb

- Srozumitelné chybové zprávy pro řešení problémů
- Srozumitelné chybové zprávy pro řešení problémů
- Správné zpracování výjimek při problémech se sítí
- Ověření povinných proměnných prostředí

## Aspekty výkonu

### Kompromisy mezi místním a cloudovým řešením

**Výhody Foundry Local:**
- ✅ Žádné náklady na API
- ✅ Ochrana soukromí dat (ze zařízení neodcházejí žádná data)
- ✅ Nízká latence u podporovaných modelů
- ✅ Funguje offline

**Výhody Azure OpenAI:**
- ✅ Přístup k nejnovějším velkým modelům
- ✅ Vyšší propustnost
- ✅ Bez požadavků na místní výpočetní výkon
- ✅ SLA podnikové úrovně

## Řešení problémů

### Běžné problémy

1. **Chyba importu SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Chyby ověřování Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Model není dostupný:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Kontroly stavu

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Další kroky

- **Ukázka 03**: Zjišťování a porovnávání modelů
- **Ukázka 04**: Vytvoření aplikace RAG v Chainlit
- **Ukázka 05**: Orchestrace více agentů
- **Ukázka 06**: Směrování modelů jako nástrojů

## Odkazy

- [Dokumentace Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Životní cyklus rozhraní Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Referenční příručka SDK Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dokumentace OpenAI Python SDK](https://github.com/openai/openai-python)
- [Průvodce streamovaným dokončováním](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->