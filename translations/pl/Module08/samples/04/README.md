# Przykład 04: Produkcyjne aplikacje czatu z Chainlit

Kompleksowy przykład przedstawiający różne sposoby tworzenia gotowych do wdrożenia aplikacji czatu przy użyciu Microsoft Foundry Local, z nowoczesnymi interfejsami internetowymi, strumieniowymi odpowiedziami i najnowocześniejszymi technologiami przeglądarkowymi.

## Co zawiera

- **🚀 Aplikacja czatu Chainlit** (`app.py`): Gotowa do wdrożenia aplikacja czatu ze strumieniowym przesyłaniem odpowiedzi
- **🌐 Demo WebGPU** (`webgpu-demo/`): Wnioskowanie AI w przeglądarce z akceleracją sprzętową
- **🎨 Integracja z Open WebUI** (`open-webui-guide.md`): Profesjonalny interfejs przypominający ChatGPT
- **📚 Notatnik edukacyjny** (`chainlit_app.ipynb`): Interaktywne materiały do nauki

## Szybki start

### 1. Aplikacja czatu Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Otwiera się pod adresem: `http://localhost:8080`

### 2. Demo WebGPU w przeglądarce

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Otwiera się pod adresem: `http://localhost:5173`

### 3. Konfiguracja Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Otwiera się pod adresem: `http://localhost:3000`

## Wzorce architektury

### Macierz wyboru: lokalnie czy w chmurze

| Scenariusz | Zalecenie | Uzasadnienie |
|----------|----------------|--------|
| **Dane wrażliwe z punktu widzenia prywatności** | 🏠 Lokalnie (Foundry) | Dane nigdy nie opuszczają urządzenia |
| **Złożone wnioskowanie** | ☁️ Chmura (Azure OpenAI) | Dostęp do większych modeli |
| **Czat w czasie rzeczywistym** | 🏠 Lokalnie (Foundry) | Niższe opóźnienia i szybsze odpowiedzi |
| **Analiza dokumentów** | 🔄 Hybrydowo | Lokalnie do ekstrakcji, w chmurze do analizy |
| **Generowanie kodu** | 🏠 Lokalnie (Foundry) | Prywatność i modele specjalistyczne |
| **Zadania badawcze** | ☁️ Chmura (Azure OpenAI) | Potrzebna szeroka baza wiedzy |

### Porównanie technologii

| Technologia | Zastosowanie | Zalety | Wady |
|------------|----------|------|------|
| **Chainlit** | Dla programistów Pythona, szybkie prototypowanie | Łatwa konfiguracja, obsługa strumieniowania | Tylko Python |
| **WebGPU** | Maksymalna prywatność, scenariusze offline | Natywnie w przeglądarce, bez potrzeby używania serwera | Ograniczony rozmiar modelu |
| **Open WebUI** | Wdrożenia produkcyjne, zespoły | Profesjonalny interfejs, zarządzanie użytkownikami | Wymaga Dockera |

## Wymagania wstępne

- **Foundry Local**: Zainstalowany i uruchomiony ([Pobierz](https://aka.ms/foundry-local-installer))
- **Python**: W wersji od 3.11 do 3.13 ze środowiskiem wirtualnym
- **Chainlit**: 2.12.0, zainstalowany z `Module08/requirements.txt`
- **Model**: Zgodny model lokalny, taki jak `qwen3-0.6b`
- **Przeglądarka**: Chrome/Edge z obsługą WebGPU do demonstracji
- **Docker**: W przypadku Open WebUI (opcjonalnie)

## Instalacja i konfiguracja

### 1. Konfiguracja środowiska Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Konfiguracja Foundry Local

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## Przykładowe aplikacje

### Aplikacja czatu Chainlit

**Funkcje:**
- 🚀 **Strumieniowanie w czasie rzeczywistym**: Tokeny pojawiają się w miarę ich generowania
- 🛡️ **Solidna obsługa błędów**: Łagodne przejście do trybu awaryjnego i odzyskiwanie działania
- 🎨 **Nowoczesny interfejs**: Profesjonalny interfejs czatu gotowy do użycia
- 🔧 **Elastyczna konfiguracja**: Zmienne środowiskowe i automatyczne wykrywanie
- 📱 **Responsywny projekt**: Działa na komputerach i urządzeniach mobilnych

**Szybki start:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### Demo WebGPU w przeglądarce

**Funkcje:**
- 🌐 **AI natywnie w przeglądarce**: Nie wymaga serwera, działa w całości w przeglądarce
- ⚡ **Akceleracja WebGPU**: Akceleracja sprzętowa, gdy jest dostępna
- 🔒 **Maksymalna prywatność**: Dane nigdy nie opuszczają urządzenia
- 🎯 **Bez instalacji**: Działa w każdej zgodnej przeglądarce
- 🔄 **Łagodne przejście awaryjne**: W razie braku WebGPU używany jest procesor CPU

**Uruchamianie:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Integracja z Open WebUI

**Funkcje:**
- 🎨 **Interfejs przypominający ChatGPT**: Profesjonalny, znajomy interfejs
- 👥 **Obsługa wielu użytkowników**: Konta użytkowników i historia rozmów
- 📁 **Przetwarzanie plików**: Przesyłanie i analizowanie dokumentów
- 🔄 **Przełączanie modeli**: Łatwe przełączanie między różnymi modelami
- 🐳 **Wdrożenie za pomocą Dockera**: Gotowa do wdrożenia produkcyjnego konfiguracja oparta na kontenerach

**Szybka konfiguracja:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Informacje o konfiguracji

### Zmienne środowiskowe

| Zmienna | Opis | Wartość domyślna | Przykład |
|----------|-------------|---------|----------|
| `MODEL` | Alias używanego modelu | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Punkt końcowy Foundry Local | Wykrywany automatycznie | `http://localhost:<port>` |
| `API_KEY` | Klucz API (opcjonalny w przypadku użycia lokalnego) | `""` | `your-api-key` |

## Rozwiązywanie problemów

### Częste problemy

**Aplikacja Chainlit:**

1. **Usługa niedostępna:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Konflikty portów:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Problemy ze środowiskiem Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Demo WebGPU:**

1. **Brak obsługi WebGPU:**
   - Zaktualizuj przeglądarkę do Chrome/Edge 113 lub nowszej wersji
   - Włącz WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Sprawdź stan GPU: `chrome://gpu`
   - Demo automatycznie przełączy się na procesor CPU

2. **Błędy podczas ładowania modelu:**
   - Upewnij się, że masz połączenie z internetem, aby pobrać model
   - Sprawdź w konsoli przeglądarki, czy występują błędy CORS
   - Upewnij się, że aplikacja jest udostępniana przez HTTP (a nie przez file:////)

**Open WebUI:**

1. **Odmowa połączenia:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Modele się nie wyświetlają:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Lista kontrolna weryfikacji

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## Zaawansowane użycie

### Optymalizacja wydajności

**Chainlit:**
- Korzystaj ze strumieniowania, aby zwiększyć odczuwaną wydajność
- Zastosuj pulę połączeń, aby obsługiwać dużą współbieżność
- Buforuj odpowiedzi modelu dla powtarzających się zapytań
- Monitoruj zużycie pamięci w przypadku długiej historii rozmów

**WebGPU:**
- Korzystaj z WebGPU, aby uzyskać maksymalną prywatność i szybkość
- Zastosuj kwantyzację modelu, aby zmniejszyć jego rozmiar
- Używaj Web Workers do przetwarzania w tle
- Buforuj skompilowane modele w pamięci przeglądarki

**Open WebUI:**
- Korzystaj z trwałych woluminów do przechowywania historii rozmów
- Skonfiguruj limity zasobów dla kontenera Docker
- Wdróż strategie tworzenia kopii zapasowych danych użytkowników
- Skonfiguruj odwrotne proxy do obsługi zakończenia połączeń SSL

### Wzorce integracji

**Hybrydowy: lokalnie/i w chmurze:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**Potok multimodalny:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## Wdrożenie produkcyjne

### Uwagi dotyczące bezpieczeństwa

- **Klucze API**: Używaj zmiennych środowiskowych; nigdy nie umieszczaj kluczy na stałe w kodzie
- **Sieć**: W środowisku produkcyjnym używaj HTTPS; rozważ VPN dla dostępu zespołowego
- **Kontrola dostępu**: Zaimplementuj uwierzytelnianie w Open WebUI
- **Prywatność danych**: Sprawdź, które dane pozostają lokalnie, a które trafiają do chmury
- **Aktualizacje**: Aktualizuj Foundry Local i kontenery

### Monitorowanie i konserwacja

- **Kontrole stanu**: Monitoruj punkty końcowe
- **Rejestrowanie**: Centralizuj dzienniki ze wszystkich komponentów
- **Metryki**: Śledź czasy odpowiedzi, odsetek błędów i zużycie zasobów
- **Kopia zapasowa**: Regularnie twórz kopie zapasowe danych rozmów i konfiguracji

## Materiały i zasoby

### Dokumentacja
- [Dokumentacja Chainlit](https://docs.chainlit.io/) - Kompletny przewodnik po frameworku
- [Dokumentacja Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Oficjalna dokumentacja Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Integracja z WebGPU
- [Dokumentacja Open WebUI](https://docs.openwebui.com/) - Zaawansowana konfiguracja

### Pliki przykładowe
- [`app.py`](../../../../../Module08/samples/04/app.py) - Produkcyjna aplikacja Chainlit
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Notatnik edukacyjny
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Wnioskowanie AI w przeglądarce
- [`open-webui-guide.md`](./open-webui-guide.md) - Pełna konfiguracja Open WebUI

### Powiązane przykłady
- [Dokumentacja sesji 4](../../04.CuttingEdgeModels.md) - Kompletny przewodnik po sesji
- [Przykłady Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Oficjalne przykłady

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->