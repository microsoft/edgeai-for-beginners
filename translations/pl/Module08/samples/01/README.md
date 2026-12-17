# Przykład 01: szybki czat z użyciem OpenAI SDK

Prosty przykład czatu pokazujący, jak używać OpenAI SDK z Microsoft Foundry Local do lokalnego wnioskowania AI.

## Przegląd

Ten przykład pokazuje, jak:
- używać OpenAI Python SDK z Foundry Local
- obsługiwać zarówno Azure OpenAI, jak i lokalne konfiguracje Foundry
- wdrażać właściwą obsługę błędów i strategie awaryjne
- używać FoundryLocalManager do zarządzania usługą

## Wymagania wstępne

- **Foundry Local**: Zainstalowane i dostępne w PATH
- **Python**: 3.11–3.13 (współdzielone wymagania Module08)
- **Model**: Alias modelu dostępny w Foundry Local (domyślnie: `qwen3-0.6b`)

## Instalacja

1. **Skonfiguruj środowisko Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Zainstaluj zależności:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Wybierz model (opcjonalnie):** ustaw `MODEL` na alias z katalogu Foundry Local. SDK pobierze i załaduje model.

## Użycie

### Foundry Local (Domyślne)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Ścieżka chmurowa korzysta z ogólnie dostępnego interfejsu API Microsoft Foundry Models v1 pod adresem
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; ustawienie wersji interfejsu API z datą nie jest potrzebne.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Funkcje kodu

### Integracja z FoundryLocalManager

Przykład korzysta z oficjalnego SDK Foundry Local, aby właściwie zarządzać usługą:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Obsługa błędów

Przykład zgłasza błędy ładowania modelu i żądań. Azure OpenAI pozostaje dostępne, gdy skonfigurowano jego punkt końcowy i klucz.

## Zmienne środowiskowe

| Zmienna | Opis | Wartość domyślna | Wymagane |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local lub nazwa wdrożenia Azure | `qwen3-0.6b` | Nie |
| `AZURE_OPENAI_ENDPOINT` | Punkt końcowy zasobu Azure OpenAI, bez `/openai/v1/` | - | W przypadku Azure |
| `AZURE_OPENAI_API_KEY` | Klucz API Azure OpenAI | - | W przypadku Azure |

## Rozwiązywanie problemów

### Typowe problemy

1. **Błąd importu SDK:** zainstaluj przypięte wymagania Module08.

2. **Odmowa połączenia:**
   - Upewnij się, że wybrany alias z katalogu jest dostępny, a środowisko uruchomieniowe lokalne jest zainstalowane.

3. **Nie znaleziono modelu:**
   - Wyświetl listę dostępnych modeli: `foundry model ls`
   - Sprawdź alias za pomocą `manager.catalog.list_models()` i ponów próbę pobrania.

### Weryfikacja

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Materiały referencyjne

- [Dokumentacja Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [GitHub Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Dokumentacja interfejsu API zgodnego z OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->