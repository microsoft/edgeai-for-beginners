# Demo WebGPU + ONNX Runtime

Ta demonstracja pokazuje, jak uruchamiać modele AI bezpośrednio w przeglądarce, korzystając z akceleracji sprzętowej WebGPU i ONNX Runtime Web.

## Co pokazuje ta demonstracja

- **AI w przeglądarce**: Uruchamianie modeli w całości w przeglądarce
- **Akceleracja WebGPU**: Akcelerowane sprzętowo wnioskowanie, gdy jest dostępne
- **Prywatność przede wszystkim**: Żadne dane nie opuszczają urządzenia
- **Bez instalacji**: Działa w każdej kompatybilnej przeglądarce
- **Płynne przejście awaryjne**: W razie braku WebGPU używany jest procesor

## Wymagania

**Kompatybilność przeglądarek:**
- Chrome/Edge 113+ z włączonym WebGPU
- Sprawdź stan WebGPU: `chrome://gpu`
- Włącz WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Uruchamianie demonstracji

### Opcja 1: Serwer lokalny (Zalecane)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Opcja 2: VS Code Live Server

1. Zainstaluj rozszerzenie „Live Server” w VS Code
2. Kliknij prawym przyciskiem myszy `index.html` → „Otwórz za pomocą Live Server”
3. Demonstracja otworzy się automatycznie w przeglądarce

## Co zobaczysz

1. **Wykrywanie WebGPU**: Sprawdza zgodność przeglądarki
2. **Wczytywanie modelu**: Pobiera i inicjuje klasyfikator MNIST
3. **Wykonywanie wnioskowania**: Przeprowadza predykcję na przykładowych danych
4. **Metryki wydajności**: Pokazuje czas wczytywania i szybkość wnioskowania
5. **Wyświetlanie wyników**: Pewność predykcji i surowe wyniki

## Oczekiwana wydajność

| Dostawca wykonawczy | Wczytywanie modelu | Wnioskowanie | Uwagi |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 s | ~10–50 ms | Akceleracja sprzętowa |
| **Procesor (WASM)** | ~2–5 s | ~50–200 ms | Awaryjne użycie oprogramowania |

## Rozwiązywanie problemów

**WebGPU jest niedostępne:**
- Zaktualizuj przeglądarkę Chrome/Edge 113+
- Włącz WebGPU w `chrome://flags`
- Sprawdź, czy sterowniki GPU są aktualne
- Demonstracja automatycznie przełączy się na procesor

**Błędy wczytywania:**
- Upewnij się, że udostępniasz stronę przez HTTP (a nie file://)
- Sprawdź połączenie sieciowe, aby pobrać model
- Sprawdź, czy CORS nie blokuje modelu ONNX

**Problemy z wydajnością:**
- WebGPU znacznie przyspiesza działanie w porównaniu z procesorem
- Pierwsze uruchomienie może być wolniejsze z powodu pobierania modelu
- Kolejne uruchomienia korzystają z pamięci podręcznej przeglądarki

## Integracja z Foundry Local

To demo WebGPU uzupełnia Foundry Local, pokazując:

- **Wnioskowanie po stronie klienta** dla maksymalnej prywatności
- **Możliwość pracy offline** gdy internet jest niedostępny  
- **Wdrażanie na urządzeniach brzegowych** w środowiskach o ograniczonych zasobach
- **Architektury hybrydowe** łączące wnioskowanie lokalne i serwerowe

W przypadku aplikacji produkcyjnych rozważ:
- Użycie Foundry Local do wnioskowania po stronie serwera
- Użycie WebGPU do wstępnego przetwarzania po stronie klienta/przetwarzania końcowego
- Wdrożenie inteligentnego kierowania między wnioskowaniem lokalnym/i zdalnym

## Szczegóły techniczne

**Używany model:**
- Klasyfikator cyfr MNIST (Format ONNX)
- Wejście: obrazy w skali szarości 28x28
- Wyjście: rozkład prawdopodobieństwa dla 10 klas
- Rozmiar: ~500KB (szybkie pobieranie)

**ONNX Runtime Web:**
- Dostawca wykonawczy WebGPU do akceleracji GPU
- Dostawca wykonawczy WASM jako awaryjna opcja dla procesora
- Automatyczna optymalizacja i optymalizacja grafu

**Interfejsy API przeglądarki:**
- WebGPU do dostępu do sprzętu
- Web Workers do przetwarzania w tle (przyszłe ulepszenie)
- WebAssembly do wydajnych obliczeń

## Następne kroki

- Wypróbuj niestandardowe modele ONNX
- Zaimplementuj przesyłanie i klasyfikowanie rzeczywistych obrazów
- Dodaj wnioskowanie strumieniowe dla większych modeli
- Zintegruj z kamerą/i mikrofonem

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->