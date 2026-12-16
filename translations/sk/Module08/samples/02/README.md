# Ukážka 02: Integrácia OpenAI SDK

Ukážka demonštruje pokročilú integráciu s OpenAI Python SDK a podporuje Microsoft Foundry Local aj Azure OpenAI, streamované odpovede a správne spracovanie chýb.

## Prehľad

Táto ukážka predstavuje:
- Jednoduché prepínanie medzi Foundry Local a Azure OpenAI
- Streamované dokončovanie chatu pre lepší používateľský zážitok
- Správne používanie SDK FoundryLocalManager
- Spoľahlivé spracovanie chýb a záložné mechanizmy
- Vzory kódu pripravené na produkčné nasadenie

Cloudová cesta Azure používa všeobecne dostupné rozhranie Microsoft Foundry Models v1 API. Nastavte
koncový bod prostriedku bez cesty; ukážka doplní `/openai/v1/` a nevyžaduje
parameter `api-version` v nastavení.

## Predpoklady

- **Foundry Local**: Nainštalované (SDK načíta vybratý model a môže spustiť voliteľnú službu HTTP)
- **Python**: verzia 3.11–3.13 so spoločnými požiadavkami Module08 a OpenAI SDK
- **Azure OpenAI**: Platný koncový bod a kľúč API (pre cloudové inferencie)

## Inštalácia

1. **Nastavenie prostredia Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Inštalácia závislostí:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Výber lokálneho modelu (voliteľné):** nastavte `MODEL` na alias z katalógu; predvolená hodnota je `qwen3-0.6b`.

Streamovaný príklad upozorní, keď model nevráti žiadny viditeľný text alebo dosiahne limit
výstupu. Úspešná odpoveď HTTP nemusí vždy znamenať, že je odpoveď úplná.
Pri predvolenom modeli Foundry Local Qwen3 pridáva rýchly návod zdokumentovaný
`/no_think` prepínač a používa aspoň 512 výstupných tokenov, aby krátka ukážka mala dostatok priestoru
na zobrazenie textu. Ostatní poskytovatelia a aliasy modelov si zachovávajú svoje existujúce nastavenia.

## Scenáre použitia

### Foundry Local (Predvolené)

**Možnosť 1: Použitie FoundryLocalManager (Odporúčané)**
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

## Architektúra kódu

### Vzor továrne klientov

Ukážka používa vzor továrne na vytváranie vhodných klientov:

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

### Streamované odpovede

Ukážka predvádza streamovanie na generovanie odpovedí v reálnom čase:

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

## Premenné prostredia

### Konfigurácia Foundry Local

| Premenná | Opis | Predvolené | Povinné |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local alebo názov nasadenia Azure | `qwen3-0.6b` | Nie |

### Konfigurácia Azure OpenAI

| Premenná | Opis | Predvolené | Povinné |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Koncový bod prostriedku Azure OpenAI | - | Áno |
| `AZURE_OPENAI_API_KEY` | Kľúč API Azure OpenAI | - | Áno |
| `MODEL` | Názov nasadenia Azure | `your-deployment-name` | Áno |

## Pokročilé funkcie

### Automatické zisťovanie služby

Ukážka automaticky zistí vhodnú službu na základe premenných prostredia:

1. **Režim Azure**: Ak sú nastavené `AZURE_OPENAI_ENDPOINT` a `AZURE_OPENAI_API_KEY` sú nastavené
2. **Foundry Local**: Používa sa predvolene, keď nie sú nakonfigurované poverenia Azure

### Spracovanie chýb

- Zrozumiteľné chybové hlásenia na riešenie problémov
- Zrozumiteľné chybové hlásenia na riešenie problémov
- Správne spracovanie výnimiek pri problémoch so sieťou
- Overenie povinných premenných prostredia

## Aspekty výkonu

### Kompromisy medzi lokálnym a cloudovým riešením

**Výhody Foundry Local:**
- ✅ Bez nákladov na API
- ✅ Ochrana osobných údajov (žiadne údaje neopúšťajú zariadenie)
- ✅ Nízka latencia pri podporovaných modeloch
- ✅ Funguje offline

**Výhody Azure OpenAI:**
- ✅ Prístup k najnovším veľkým modelom
- ✅ Vyššia priepustnosť
- ✅ Bez potreby lokálneho výpočtového výkonu
- ✅ Zmluva SLA na podnikovej úrovni

## Riešenie problémov

### Bežné problémy

1. **Chyba pri importe SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Chyby overovania Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Model nie je dostupný:**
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

## Ďalšie kroky

- **Ukážka 03**: Vyhľadávanie modelov a porovnávanie výkonu
- **Ukážka 04**: Vytvorenie aplikácie RAG v Chainlit
- **Ukážka 05**: Orchestrácia viacerých agentov
- **Ukážka 06**: Smerovanie modelov ako nástrojov

## Referencie

- [Dokumentácia Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Životný cyklus rozhrania Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Referenčná príručka SDK Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dokumentácia OpenAI Python SDK](https://github.com/openai/openai-python)
- [Sprievodca streamovaným dokončovaním](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->