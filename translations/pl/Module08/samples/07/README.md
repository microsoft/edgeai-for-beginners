# Foundry Local jako API — przykład

Ten przykład używa pakietu Python SDK Foundry Local v2 do wczytywania modeli z katalogu i uruchamiania opcjonalnej usługi HTTP, a następnie pokazuje wzorce bezpośredniej integracji przez HTTP.

## Przegląd

Na podstawie oficjalnych wzorców Microsoft Foundry Local ten przykład obejmuje:
- Bezpośrednią integrację z REST API za pomocą FoundryLocalManager
- Niestandardową implementację klienta HTTP
- Zarządzanie modelami i monitorowanie stanu
- Obsługę odpowiedzi strumieniowych i niestrumieniowych
- Gotową do wdrożenia obsługę błędów i logikę ponawiania prób

## Wymagania wstępne

1. **Instalacja Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Zależności Pythona**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Użyj Pythona 3.11–3.13 ze wspólnymi wymaganiami Module08.

## Architektura

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Najważniejsze funkcje

### 1. **Bezpośrednia integracja przez HTTP**
- Bezpośrednie wywołania REST API bez zależności od SDK
- Niestandardowe uwierzytelnianie i nagłówki
- Pełna kontrola nad obsługą żądań/i odpowiedzi

### 2. **Zarządzanie modelami**
- Dynamiczne wczytywanie i zwalnianie modeli
- Monitorowanie stanu i sprawdzanie statusu
- Zbieranie metryk wydajności

### 3. **Wzorce produkcyjne**
- Mechanizmy ponawiania prób z wykładniczym opóźnieniem
- Wyłącznik obwodu zapewniający odporność na błędy
- Kompleksowe rejestrowanie i monitorowanie

### 4. **Elastyczna obsługa odpowiedzi**
- Odpowiedzi strumieniowe dla aplikacji działających w czasie rzeczywistym
- Przetwarzanie wsadowe w scenariuszach wymagających dużej przepustowości
- Niestandardowe analizowanie i sprawdzanie poprawności odpowiedzi

## Przykłady użycia

### Podstawowa integracja z API
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### Integracja strumieniowa
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### Monitorowanie stanu
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Struktura plików

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Integracja z Microsoft Foundry Local

Ten przykład jest zgodny ze wzorcem pakietu Python SDK Foundry Local v2.5.0:

1. **Integracja z SDK**: Inicjuje `Configuration` i używa `FoundryLocalManager` singletona
2. **Punkty końcowe REST**: Bezpośrednie wywołania do `/v1/chat/completions` i innych punktów końcowych
3. **Uwierzytelnianie**: Używa wartości klucza API lokalnej usługi `none`
4. **Zarządzanie modelami**: Wyszukiwanie w katalogu, pobieranie, wczytywanie i zwalnianie za pomocą uchwytów modeli
5. **Obsługa błędów**: Zalecane przez Microsoft kody błędów i odpowiedzi

## Pierwsze kroki

1. **Instalowanie zależności**
   ```bash
   pip install -r requirements.txt
   ```

2. **Uruchamianie podstawowego przykładu**
   ```bash
   python examples/basic_usage.py
   ```

3. **Wypróbowanie trybu strumieniowego**
   ```bash
   python examples/streaming.py
   ```

4. **Konfiguracja produkcyjna**
   ```bash
   python examples/production.py
   ```

## Konfiguracja

Zmienne środowiskowe umożliwiające dostosowanie:
- `FOUNDRY_MODEL`: Domyślny model do użycia (domyślnie: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Limit czasu żądania w sekundach (domyślnie: 30)
- `FOUNDRY_RETRIES`: Liczba prób ponowienia (domyślnie: 3)
- `FOUNDRY_LOG_LEVEL`: Poziom rejestrowania (domyślnie: "INFO")

## Najlepsze praktyki

1. **Zarządzanie połączeniami**: Aby zwiększyć wydajność, ponownie używaj połączeń HTTP
2. **Obsługa błędów**: Zaimplementuj prawidłową logikę ponawiania prób z wykładniczym opóźnieniem
3. **Monitorowanie zasobów**: Śledź zużycie pamięci przez modele i ich wydajność
4. **Bezpieczeństwo**: Stosuj właściwe uwierzytelnianie nawet w przypadku usług lokalnych
5. **Testowanie**: Uwzględnij testy jednostkowe i integracyjne

## Rozwiązywanie problemów

### Typowe problemy

**Usługa nie odpowiada**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Problemy z wczytywaniem modelu**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Błędy połączenia**
- Sprawdź, czy wybrany alias modelu znajduje się w katalogu SDK
- Sprawdź ustawienia zapory sieciowej
- Upewnij się, że nagłówki uwierzytelniania są prawidłowe

## Optymalizacja wydajności

1. **Pula połączeń**: Do wielu żądań używaj obiektów sesji
2. **Operacje asynchroniczne**: Wykorzystuj asyncio do równoczesnego wykonywania żądań
3. **Buforowanie**: W razie potrzeby buforuj odpowiedzi modeli
4. **Monitorowanie**: Śledź czasy odpowiedzi i dostosowuj limity czasu

## Efekty nauki

Po ukończeniu tego przykładu będziesz rozumieć:
- Bezpośrednią integrację z REST API Foundry Local
- Wzorce implementacji niestandardowego klienta HTTP
- Gotową do wdrożenia obsługę błędów i monitorowanie
- Architekturę usługi Microsoft Foundry Local
- Techniki optymalizacji wydajności lokalnych usług AI

## Następne kroki

- Zapoznaj się z przykładem 08: aplikacja czatu dla systemu Windows 11
- Wypróbuj przykład 09: orkiestracja wielu agentów
- Poznaj przykład 10: Foundry Local jako integracja z narzędziami

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->