# Przykład 02: Integracja z OpenAI SDK

Pokazuje zaawansowaną integrację z OpenAI Python SDK, obsługującą zarówno Microsoft Foundry Local, jak i Azure OpenAI, z odpowiedziami strumieniowymi i odpowiednią obsługą błędów.

## Omówienie

Ten przykład pokazuje:
- Płynne przełączanie między Foundry Local a Azure OpenAI
- Strumieniowe generowanie odpowiedzi czatu zapewniające lepsze wrażenia użytkownika
- Prawidłowe użycie SDK FoundryLocalManager
- Solidna obsługa błędów i mechanizmy awaryjne
- Wzorce kodu gotowe do użycia produkcyjnego

Ścieżka chmurowa Azure korzysta z ogólnodostępnego interfejsu API Microsoft Foundry Models v1. Ustaw
punkt końcowy zasobu bez ścieżki; przykładowa aplikacja dodaje `/openai/v1/` i nie
wymaga `api-version` ustawienia.

## Wymagania wstępne

- **Foundry Local**: Zainstalowane (SDK ładuje wybrany model i może uruchomić opcjonalną usługę HTTP)
- **Python**: 3.11–3.13 ze współdzielonymi wymaganiami Module08 i OpenAI SDK
- **Azure OpenAI**: Prawidłowy punkt końcowy i klucz API (do wnioskowania w chmurze)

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

3. **Wybierz model lokalny (opcjonalnie):** ustaw `MODEL` na alias z katalogu; domyślnie jest to `qwen3-0.6b`.

Przykład strumieniowy wyświetla ostrzeżenie, gdy model nie zwraca widocznego tekstu lub osiąga limit
wyjściowy. Pomyślna odpowiedź HTTP nie zawsze oznacza, że odpowiedź jest kompletna.
W przypadku domyślnego modelu Foundry Local Qwen3 szybki start dodaje udokumentowany
`/no_think` przełącznik i używa co najmniej 512 tokenów wyjściowych, aby krótka demonstracja miała wystarczająco dużo miejsca
na widoczny tekst. Inni dostawcy i aliasy modeli zachowują dotychczasowe ustawienia.

## Scenariusze użycia

### Foundry Local (Domyślnie)

**Opcja 1: użycie FoundryLocalManager (Zalecane)**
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

## Architektura kodu

### Wzorzec fabryki klientów

Przykład wykorzystuje wzorzec fabryki do tworzenia odpowiednich klientów:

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

### Odpowiedzi strumieniowe

Przykład pokazuje strumieniowanie w celu generowania odpowiedzi w czasie rzeczywistym:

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

## Zmienne środowiskowe

### Konfiguracja Foundry Local

| Zmienna | Opis | Wartość domyślna | Wymagane |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local lub nazwa wdrożenia Azure | `qwen3-0.6b` | Nie |

### Konfiguracja Azure OpenAI

| Zmienna | Opis | Wartość domyślna | Wymagane |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Punkt końcowy zasobu Azure OpenAI | - | Tak |
| `AZURE_OPENAI_API_KEY` | Klucz API Azure OpenAI | - | Tak |
| `MODEL` | Nazwa wdrożenia Azure | `your-deployment-name` | Tak |

## Funkcje zaawansowane

### Automatyczne wykrywanie usługi

Przykład automatycznie wykrywa odpowiednią usługę na podstawie zmiennych środowiskowych:

1. **Tryb Azure**: Jeśli `AZURE_OPENAI_ENDPOINT` i `AZURE_OPENAI_API_KEY` są ustawione
2. **Foundry Local**: Używane domyślnie, gdy dane uwierzytelniające Azure nie są skonfigurowane

### Obsługa błędów

- Jasne komunikaty o błędach ułatwiające diagnozowanie problemów
- Jasne komunikaty o błędach ułatwiające diagnozowanie problemów
- Prawidłowa obsługa wyjątków związanych z problemami sieciowymi
- Weryfikacja wymaganych zmiennych środowiskowych

## Kwestie wydajności

### Kompromisy między rozwiązaniem lokalnym a chmurowym

**Zalety Foundry Local:**
- ✅ Brak kosztów za API
- ✅ Prywatność danych (żadne dane nie opuszczają urządzenia)
- ✅ Niskie opóźnienia w przypadku obsługiwanych modeli
- ✅ Działa w trybie offline

**Zalety Azure OpenAI:**
- ✅ Dostęp do najnowszych dużych modeli
- ✅ Większa przepustowość
- ✅ Brak wymagań dotyczących lokalnych zasobów obliczeniowych
- ✅ Umowa SLA klasy korporacyjnej

## Rozwiązywanie problemów

### Typowe problemy

1. **Błąd importu SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Błędy uwierzytelniania Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Model jest niedostępny:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Kontrole stanu

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Następne kroki

- **Przykład 03**: Wykrywanie modeli i testy porównawcze
- **Przykład 04**: Tworzenie aplikacji RAG w Chainlit
- **Przykład 05**: Orkiestracja wielu agentów
- **Przykład 06**: Routing modeli jako narzędzi

## Materiały źródłowe

- [Dokumentacja Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Cykl życia interfejsu API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Dokumentacja SDK Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dokumentacja OpenAI Python SDK](https://github.com/openai/openai-python)
- [Przewodnik po strumieniowym generowaniu odpowiedzi](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->