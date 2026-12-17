# Notatniki warsztatowe — przewodnik rozwiązywania problemów

## Spis treści

- [Typowe problemy i rozwiązania](#common-issues-and-solutions)
- [Problemy specyficzne dla sesji 04](#session-04-specific-issues)
- [Problemy specyficzne dla sesji 05](#session-05-specific-issues)
- [Problemy specyficzne dla sesji 06](#session-06-specific-issues)
- [Problemy związane ze sprzętem](#hardware-specific-issues)
- [Polecenia diagnostyczne](#diagnostic-commands)
- [Uzyskiwanie pomocy](#getting-help)

---

## Typowe problemy i rozwiązania

### 🔴 Brak pamięci CUDA

**Komunikat o błędzie:**
```
CUDA failure 2: out of memory
```

**Przyczyna:** Karta GPU nie ma wystarczającej ilości pamięci VRAM, aby załadować model.

**Rozwiązania:**

#### Opcja 1: użyj wariantów CPU (Zalecane)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Opcja 2: użyj mniejszych modeli na GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Opcja 3: zwolnij pamięć GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Opcja 4: zwiększ pamięć GPU (jeśli to możliwe)
- Zamknij karty przeglądarki, edytory wideo i inne aplikacje korzystające z GPU
- Ogranicz efekty wizualne systemu Windows
- Użyj dedykowanej karty GPU, jeśli masz kartę zintegrowaną i dedykowaną

---

### 🔴 APIConnectionError: błąd połączenia

**Komunikat o błędzie:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Przyczyna:** Usługa Foundry Local nie jest uruchomiona lub jest niedostępna.

**Rozwiązania:**

#### Krok 1: sprawdź stan usługi
```bash
foundry server status
```

#### Krok 2: uruchom zatrzymaną usługę
```bash
foundry server start
```

#### Krok 3: zweryfikuj punkt końcowy
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Krok 4: załaduj wymagane modele
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Krok 5: uruchom ponownie jądro notatnika
Po uruchomieniu usługi i załadowaniu modeli uruchom ponownie jądro notatnika i wykonaj ponownie wszystkie komórki.

---

### 🔴 Nie znaleziono modelu w katalogu

**Komunikat o błędzie:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Przyczyna:** Model nie został pobrany ani załadowany w Foundry Local.

**Rozwiązania:**

#### Opcja 1: pobierz i załaduj modele
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Opcja 2: użyj trybu automatycznego wyboru
Zaktualizuj CATALOG, aby używał nazw modeli bazowych (bez `-cpu` sufiksu):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Pakiet Foundry Local SDK automatycznie wybierze najlepszy wariant (CPU, GPU lub NPU) odpowiedni dla twojego sprzętu.

---

### 🔴 HttpResponseError: 500 — nie udało się załadować modelu

**Komunikat o błędzie:**
```
HttpResponseError: 500 - Failed loading model
```

**Przyczyna:** Plik modelu jest uszkodzony lub niezgodny ze sprzętem.

**Rozwiązania:**

#### Pobierz model ponownie
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Użyj innego wariantu
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: nie znaleziono modułu

**Komunikat o błędzie:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Przyczyna:** Pakiet foundry-local-sdk nie jest zainstalowany.

**Rozwiązania:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🔴 Pierwsze żądanie jest powolne

**Objaw:** Pierwsze wygenerowanie odpowiedzi trwa ponad 30 sekund, kolejne żądania są szybkie.

**Przyczyna:** To normalne zachowanie — podczas pierwszego żądania usługa ładuje model do pamięci.

**Rozwiązania:**

#### Wstępnie załaduj modele
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Nie wyłączaj usługi
```bash
# Start service manually and leave it running
foundry server start
```

---

## Problemy specyficzne dla sesji 04

### Nieprawidłowa konfiguracja portu

**Problem:** Notatnik korzysta z nieaktualnego lub nieprawidłowego punktu końcowego.

**Rozwiązanie:**

1. Sprawdź, którego punktu końcowego używa Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Zaktualizuj komórkę 10 w notatniku:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Uruchom ponownie jądro i wykonaj ponownie komórki 6, 8, 10, 12, 16, 20, 22

---

### Nieprawidłowy wybór modelu

**Problem:** Notatnik pokazuje gpt-oss-20b lub qwen2.5-7b zamiast qwen2.5-1.5b

**Rozwiązanie:**

1. Uruchom ponownie jądro notatnika (czyści poprzedni stan zmiennych)
2. Wykonaj ponownie komórkę 10 (Ustaw aliasy modeli)
3. Wykonaj ponownie komórkę 12 (Wyświetl konfigurację)
4. **Sprawdź:** W komórce 12 powinno być widoczne `LLM Model: qwen2.5-1.5b`

---

### Komórka diagnostyczna kończy się niepowodzeniem

**Problem:** W komórce 16 pojawia się komunikat „❌ Nie znaleziono usługi Foundry Local!"

**Rozwiązanie:**

1. Sprawdź, czy usługa jest uruchomiona:
```bash
foundry server status
```

2. Ręcznie przetestuj punkt końcowy:
```bash
curl http://localhost:<port>/v1/models
```

3. Jeśli curl działa, ale notatnik nie:
   - Uruchom ponownie jądro notatnika
   - Wykonaj komórki po kolei: 6, 8, 10, 12, 14, 16

4. Jeśli curl nie działa:
   - Uruchom usługę: `foundry server start`
   - Załaduj modele: `foundry run phi-4-mini` oraz `foundry run qwen2.5-1.5b`

---

### Kontrola wstępna kończy się niepowodzeniem

**Problem:** W komórce 20 występują błędy połączenia, mimo że diagnostyka zakończyła się powodzeniem

**Rozwiązanie:**

1. Sprawdź, czy modele są załadowane:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Jeśli brakuje modeli:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Wykonaj ponownie komórkę 20 po załadowaniu modeli

---

### Porównanie kończy się niepowodzeniem i zwraca wartości None

**Problem:** Komórka 22 kończy działanie, ale pokazuje opóźnienie jako None

**Rozwiązanie:**

1. Najpierw sprawdź, czy kontrola wstępna zakończyła się powodzeniem (Komórka 20)
2. Wykonaj ponownie komórkę 22 — modele mogą wymagać rozgrzania przy pierwszym żądaniu
3. Sprawdź, czy oba modele są załadowane: `foundry model list`

---

## Problemy specyficzne dla sesji 05

### Agent używa niewłaściwego modelu

**Problem:** Agent nie używa oczekiwanego modelu

**Rozwiązanie:**

Zweryfikuj konfigurację:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Uruchom ponownie jądro, jeśli modele są nieprawidłowe.

---

### Przepełnienie kontekstu pamięci

**Problem:** Jakość odpowiedzi agenta pogarsza się z czasem

**Rozwiązanie:** Jest to już obsługiwane automatycznie — agenci przechowują w pamięci tylko 6 ostatnich wiadomości.

---

## Problemy specyficzne dla sesji 06

### Nieporozumienia dotyczące modeli CPU i GPU

**Problem:** Występują błędy CUDA przy użyciu domyślnej konfiguracji

**Rozwiązanie:** Domyślna konfiguracja używa teraz modeli CPU. Jeśli pojawiają się błędy CUDA:

1. Sprawdź, czy używasz domyślnego katalogu CPU:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Uruchom ponownie jądro i wykonaj ponownie wszystkie komórki

---

### Wykrywanie intencji nie działa

**Problem:** Polecenia są kierowane do niewłaściwych modeli

**Rozwiązanie:**

Przetestuj wykrywanie intencji:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Zaktualizuj RULES, jeśli wzorce wymagają korekty.

---

## Problemy związane ze sprzętem

### Karta NVIDIA GPU

**Sprawdź stan GPU:**
```bash
nvidia-smi
```

**Typowe problemy:**
- **Nieaktualny sterownik**: Zaktualizuj sterowniki NVIDIA
- **Niezgodna wersja CUDA**: Zainstaluj ponownie Foundry Local
- **Fragmentacja pamięci GPU**: Uruchom ponownie system

### NPU Qualcomm

**Sprawdź stan NPU:**
```bash
foundry device info
```

**Typowe problemy:**
- **Sterowniki NPU nie są zainstalowane**: Zainstaluj sterowniki NPU firmy Qualcomm
- **Wariant NPU jest niedostępny**: Użyj wariantu CPU
- **Wersja systemu Windows jest zbyt stara**: Zaktualizuj system do najnowszej wersji Windows 11

### Systemy korzystające wyłącznie z CPU

**Zalecane modele:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Wskazówki dotyczące wydajności:**
- Używaj najmniejszych modeli
- Zmniejsz max_tokens
- Zachowaj cierpliwość przy pierwszym żądaniu

---

## Polecenia diagnostyczne

### Sprawdź wszystko
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### W Pythonie
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## Uzyskiwanie pomocy

### 1. Sprawdź dzienniki
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Zgłoszenia na GitHubie
- Wyszukaj istniejące zgłoszenia: https://github.com/microsoft/Foundry-Local/issues
- Utwórz nowe zgłoszenie i podaj:
  - komunikat o błędzie (pełny tekst)
  - wynik polecenia `foundry server status`
  - wynik polecenia `foundry --version`
  - informacje o GPU/informacje o NPU (nvidia-smi itp.)
  - kroki pozwalające odtworzyć problem

### 3. Dokumentacja
- **Repozytorium główne**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Dokumentacja CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Rozwiązywanie problemów**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Lista szybkich rozwiązań

Gdy pojawią się problemy, wypróbuj kolejno następujące rozwiązania:

- [ ] Sprawdź, czy usługa jest uruchomiona: `foundry server status`
- [ ] Uruchom ponownie usługę: `foundry server stop && foundry server start`
- [ ] Sprawdź, czy model istnieje: `foundry model list | grep phi-4-mini`
- [ ] Załaduj wymagane modele: `foundry run phi-4-mini`
- [ ] Sprawdź pamięć GPU: `nvidia-smi` (jeśli używasz karty NVIDIA)
- [ ] Użyj aliasu modelu bazowego obsługującego CPU, takiego jak `qwen3-0.6b`; pozwól katalogowi wybrać wariant
- [ ] Uruchom ponownie jądro notatnika
- [ ] Wyczyść wyniki w notatniku i wykonaj ponownie wszystkie komórki
- [ ] Zainstaluj ponownie SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Uruchom ponownie system (ostateczność)

---

## Wskazówki zapobiegawcze

### Najlepsze praktyki

1. **Zawsze najpierw sprawdzaj usługę:**
   ```bash
   foundry server status
   ```

2. **Domyślnie używaj wariantów CPU:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Wstępnie załaduj modele przed uruchomieniem notatników:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Nie wyłączaj usługi:**
   - Nie zatrzymuj ani/nie uruchamiaj usługi bez potrzeby
   - Pozostaw ją uruchomioną w tle między sesjami

5. **Monitoruj zasoby:**
   - Przed uruchomieniem sprawdź pamięć GPU
   - Zamknij niepotrzebne aplikacje korzystające z GPU
   - Użyj Menedżera zadań / nvidia-smi

6. **Regularnie aktualizuj:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Ostatnia aktualizacja:** 8 października 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->