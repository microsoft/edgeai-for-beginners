# Przykłady z modułu 08: przewodnik tworzenia aplikacji w Foundry Local

## Przegląd

Ta kompleksowa kolekcja pokazuje zarówno podejście oparte na **Foundry Local SDK** oraz **poleceniach powłoki** do tworzenia gotowych do wdrożenia aplikacji AI. Każdy przykład przedstawia inny aspekt rozwoju brzegowej sztucznej inteligencji — od podstawowej integracji REST po zaawansowane systemy wieloagentowe.

Przykłady w języku Python korzystają z Foundry Local Python SDK 2.5.0. Inicjują
`FoundryLocalManager`, jawnie pobierają/ładują model z katalogu, uruchamiają
opcjonalną usługę HTTP i używają `manager.urls[0]` do obsługi żądań zgodnych z OpenAI.
Klienci zewnętrzni mogą użyć punktu końcowego zwróconego przez `foundry server status`.

## Podejście do programowania: SDK a polecenia powłoki

### Korzystaj z Foundry Local SDK, gdy:

- **Kontrola programowa**: potrzebujesz pełnej kontroli nad cyklem życia agenta, oceną lub przepływami pracy związanymi z wdrażaniem
- **Niestandardowe narzędzia**: tworzysz automatyzację opartą na Foundry Local (CI/integracja CD, orkiestracja wielu agentów)
- **Precyzyjny dostęp**: wymagasz szczegółowych metadanych agenta, wersjonowania lub kontroli nad narzędziem do oceny
- **Integracja z Pythonem**: pracujesz w środowiskach intensywnie wykorzystujących Pythona lub osadzasz logikę Foundry w szerszych aplikacjach
- **Przepływy pracy w przedsiębiorstwie**: wdrażasz modułowe przepływy pracy i powtarzalne potoki oceny zgodne z architekturami referencyjnymi firmy Microsoft

### Korzystaj z poleceń powłoki, gdy:

- **Szybkie testowanie**: przeprowadzasz szybkie lokalne testy, ręcznie uruchamiasz agentów lub weryfikujesz konfigurację
- **Prostota interfejsu CLI**: potrzebujesz prostych operacji CLI do uruchamiania/i zatrzymywania agentów, sprawdzania dzienników lub wykonywania podstawowych ocen
- **Lekka automatyzacja**: tworzysz proste skrypty automatyzujące bez konieczności pełnej integracji z SDK
- **Szybka iteracja**: debugujesz i rozwijasz rozwiązanie, zwłaszcza w ograniczonych środowiskach lub przy wdrożeniach na poziomie grupy zasobów
- **Konfiguracja i weryfikacja**: początkowo konfigurujesz środowisko i wykonujesz szybkie zadania weryfikacyjne

## Najlepsze praktyki i zalecany przepływ pracy

Zgodnie z zasadami zarządzania cyklem życia agentów, śledzenia zależności i powtarzalności przy minimalnych uprawnieniach:

### Etap 1: Podstawy i konfiguracja
1. **Zacznij od poleceń powłoki** aby przeprowadzić początkową konfigurację i szybką weryfikację
2. **Sprawdź środowisko** za pomocą narzędzi CLI i podstawowego wdrożenia modelu
3. **Przetestuj łączność** za pomocą prostych wywołań REST i kontroli kondycji

### Etap 2: Programowanie i integracja
1. **Przejdź na SDK** aby tworzyć skalowalne i możliwe do prześledzenia przepływy pracy
2. **Zaimplementuj kontrolę programową** na potrzeby złożonych interakcji z agentami
3. **Twórz niestandardowe narzędzia** na potrzeby szablonów gotowych do udostępnienia społeczności i integracji z Azure OpenAI

### Etap 3: Produkcja i skalowanie
1. **Podejście hybrydowe** łączące CLI do operacji, a SDK do logiki aplikacji
2. **Integracja z rozwiązaniami dla przedsiębiorstw** obejmująca monitorowanie, rejestrowanie i potoki wdrażania
3. **Wkład społeczności** poprzez wielokrotnego użytku szablony i najlepsze praktyki

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->