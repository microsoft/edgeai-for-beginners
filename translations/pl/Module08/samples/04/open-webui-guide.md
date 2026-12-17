# Przewodnik po integracji Open WebUI z Foundry Local

Ten przewodnik pokazuje, jak połączyć Open WebUI z Microsoft Foundry Local, aby uzyskać profesjonalny interfejs przypominający ChatGPT, działający w oparciu o lokalne modele AI.

## Omówienie

Open WebUI zapewnia nowoczesny, przyjazny dla użytkownika interfejs czatu, który można połączyć z dowolnym interfejsem API zgodnym z OpenAI. Po połączeniu z Foundry Local zyskujesz:

- **Profesjonalny interfejs**: Interfejs przypominający ChatGPT o nowoczesnym wyglądzie
- **Prywatność lokalna**: Całe przetwarzanie odbywa się na Twoim urządzeniu
- **Przełączanie modeli**: Łatwe przełączanie między różnymi modelami lokalnymi
- **Historia rozmów**: Trwała historia czatów i kontekst
- **Przesyłanie plików**: Możliwość analizowania dokumentów i przetwarzania plików
- **Własne persony**: Niestandardowe prompty systemowe i dostosowywanie ról

## Wymagania wstępne

### Wymagane oprogramowanie

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Załaduj model

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Szybka konfiguracja (Zalecane)

### Krok 1: Uruchom Open WebUI w Dockerze

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### Krok 2: Konfiguracja początkowa

1. **Otwórz przeglądarkę**: Przejdź do `http://localhost:3000`
2. **Utwórz konto**: Skonfiguruj konto administratora (pierwszy użytkownik zostaje administratorem)
3. **Sprawdź połączenie**: Modele powinny automatycznie pojawić się na liście rozwijanej

### Krok 3: Przetestuj połączenie

1. Wybierz model z listy rozwijanej (np. „qwen3-0.6b”)
2. Wpisz wiadomość testową: „Cześć! Czy możesz się przedstawić?”
3. Powinna pojawić się strumieniowa odpowiedź z lokalnego modelu

## Konfiguracja zaawansowana

### Zmienne środowiskowe

| Zmienna | Przeznaczenie | Wartość domyślna | Przykład |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Punkt końcowy Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Klucz API (wymagany, ale niewykorzystywany lokalnie) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Klucz szyfrowania sesji | generowany automatycznie | `your-secret-key` |
| `ENABLE_SIGNUP` | Zezwalaj na rejestrację nowych użytkowników | `True` | `False` |

### Konfiguracja ręczna (Alternatywa)

Jeśli zmienne środowiskowe nie działają, skonfiguruj je ręcznie:

1. **Otwórz ustawienia**: Kliknij Ustawienia (ikona koła zębatego)
2. **Przejdź do Połączeń**: Ustawienia → Połączenia → OpenAI
3. **Ustaw szczegóły API**:
   - Podstawowy adres URL API: `http://host.docker.internal:<port>/v1`
   - Klucz API: `foundry-local-key` (dowolna wartość będzie działać)
4. **Zapisz i przetestuj**: Kliknij „Zapisz”, a następnie przetestuj połączenie z modelem

### Trwałe przechowywanie danych

Aby zachować rozmowy i ustawienia:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Rozwiązywanie problemów

### Problemy z połączeniem

**Problem**: "Odmowa połączenia” lub modele się nie ładują

**Rozwiązania**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### Model się nie wyświetla

**Problem**: Open WebUI nie wyświetla modeli na liście rozwijanej

**Kroki diagnostyczne**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Rozwiązanie**: Upewnij się, że model został prawidłowo załadowany:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Problemy z siecią Docker

**Problem**: `host.docker.internal` nie można rozpoznać nazwy

**Rozwiązanie dla systemu Windows**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**Alternatywa**: Znajdź adres IP swojego komputera:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Problemy z wydajnością

**Powolne odpowiedzi**:
1. Sprawdź, czy model korzysta z akceleracji GPU: `foundry model ls`
2. Sprawdź, czy dostępne są wystarczające zasoby systemowe (pamięć RAM/pamięć GPU)
3. Rozważ użycie mniejszego modelu do testów

**Problemy z pamięcią**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Przewodnik użytkowania

### Podstawowy czat

1. **Wybierz model**: Wybierz model z listy rozwijanej (wyświetla modele Foundry Local)
2. **Wpisz wiadomość**: Użyj pola tekstowego na dole
3. **Wyślij**: Naciśnij Enter lub kliknij przycisk Wyślij
4. **Wyświetl odpowiedź**: Zobacz odpowiedź przesyłaną strumieniowo w czasie rzeczywistym

### Funkcje zaawansowane

**Przesyłanie plików**:
1. Kliknij ikonę spinacza
2. Prześlij dokument (PDF, TXT itp.)
3. Zadawaj pytania dotyczące treści
4. Model przeanalizuje dokument i udzieli odpowiedzi na jego podstawie

**Niestandardowe prompty systemowe**:
1. Ustawienia → Personalizacja
2. Ustaw niestandardowy prompt systemowy
3. Zapewnia spójną osobowość AI/i sposób działania

**Zarządzanie rozmowami**:
- **Nowy czat**: Kliknij „+”, aby rozpocząć nową rozmowę
- **Historia czatów**: Otwórz poprzednie rozmowy z panelu bocznego
- **Eksport**: Pobierz historię czatu jako tekst/JSON

**Porównywanie modeli**:
1. Otwórz kilka kart przeglądarki z tym samym Open WebUI
2. Wybierz różne modele na poszczególnych kartach
3. Porównaj odpowiedzi na te same prompty

### Wzorce integracji

**Proces programowania**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## Wdrożenie produkcyjne

### Bezpieczna konfiguracja

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### Konfiguracja dla wielu użytkowników

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### Monitorowanie i rejestrowanie

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Czyszczenie

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## Następne kroki

### Pomysły na rozszerzenia

1. **Niestandardowe modele**: Dodaj własne modele dostrojone do Foundry Local
2. **Integracja API**: Łącz się z zewnętrznymi interfejsami API za pomocą funkcji Open WebUI
3. **Przetwarzanie dokumentów**: Skonfiguruj zaawansowane potoki RAG
4. **Obsługa wielu typów danych**: Skonfiguruj modele wizyjne do analizy obrazów

### Kwestie związane ze skalowaniem

- **Równoważenie obciążenia**: Wiele instancji Foundry Local za odwrotnym serwerem proxy
- **Przekierowywanie do modeli**: Różne modele do różnych zastosowań
- **Zarządzanie zasobami**: Optymalizacja pamięci GPU dla równoczesnych użytkowników
- **Strategia tworzenia kopii zapasowych**: Regularne tworzenie kopii zapasowych danych rozmów i konfiguracji

## Materiały referencyjne

- [Dokumentacja Open WebUI](https://docs.openwebui.com/)
- [Repozytorium Open WebUI w serwisie GitHub](https://github.com/open-webui/open-webui)
- [Dokumentacja Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Przewodnik instalacji Dockera](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->