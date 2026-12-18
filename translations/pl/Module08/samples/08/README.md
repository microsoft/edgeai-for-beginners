# Przykład czatu w systemie Windows 11 — Foundry Local

Ten przykład aplikacji Electron udostępnia niewielki interfejs czatu na komputerze dla modelu działającego
na Twoim komputerze. Electron łączy interfejs internetowy z aplikacją desktopową.
Zacznij tutaj, aby poznać wczytywanie modeli, żądania czatu i ograniczony most
między interfejsem a głównym procesem aplikacji.

W tym przykładzie użyto pakietu Foundry Local JavaScript SDK **2.5.0**. Uruchamia on opcjonalną
lokalną usługę HTTP SDK i wysyła żądania zgodne z OpenAI, używając **rozpoznanego
identyfikatora**, modelu, a nie aliasu z katalogu. Nie korzysta z modelu w chmurze ani nie wymaga klucza do chmury.

## Wymagania wstępne

Użyj systemu Windows 11 na sprzęcie x64 lub ARM64, z co najmniej 8 GB pamięci RAM i 10 GB wolnego
miejsca na dysku. Większe modele wymagają więcej pamięci. Dostęp do Internetu jest potrzebny do zainstalowania
zależności i pobrania modelu; odpowiedzi są generowane lokalnie.

Zainstaluj [Node.js 26 LTS](https://nodejs.org/en/download) z npm **w wersji 11.21.3 lub nowszej**,
oraz Git. Do poniższych testów użyto Node.js 26.15.0 i npm 11.21.3. Pakiet
obsługuje Node.js 22.12 lub nowszy, ale używaj obsługiwanej wersji LTS, a nie
wersji, której cykl życia dobiegł końca. Electron jest zależnością projektu, więc nie musisz
instalować Electron globalnie.

Aby opcjonalnie sprawdzać katalog z wiersza poleceń, zainstaluj Foundry Local **2.5.0**
zgodnie z instrukcjami na stronie [Foundry Local](https://foundrylocal.ai).
Aplikacja korzysta z własnego menedżera SDK; uruchomienie osobnego serwera CLI nie
konfiguruje punktu końcowego aplikacji.

## Konfiguracja i uruchomienie

Otwórz PowerShell w sklonowanym repozytorium, a następnie przejdź do katalogu przykładu.
Kolejne polecenia uruchamiaj w tym katalogu, aby korzystały z manifestu przykładu.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` instaluje dokładne wersje zależności zapisane w `package-lock.json`.
Manifest zawiera również zatwierdzenie skryptu instalacji natywnej Foundry Local, wymagane
w nowszych wersjach npm. Ten przykład tworzy instalatory NSIS i przenośne
pliki wykonywalne, dlatego nie potrzebuje pakietów instalatora Squirrel z electron-builder.
Ustawienie `.npmrc` przykładu `legacy-peer-deps=true`, które zapobiega automatycznej instalacji przez npm
tych nieużywanych pakietów równorzędnych. Polecenia npm uruchamiaj z tego katalogu,
aby npm korzystał z tego ustawienia.

Przy pierwszym uruchomieniu pobierany i wczytywany jest `qwen3-0.6b` zanim otworzy się okno.
Może to potrwać kilka minut. Dostępność modeli w katalogu zależy od sprzętu
i może się zmieniać; obecność modelu lokalnego na liście nie gwarantuje żadnej polityki
cyklu życia ani wycofywania modeli w chmurze.

Wybierz **Model lokalny** i **Wczytaj model** aby zmienić model. Wpisz pytanie i
wybierz **Wyślij wiadomość**. Odpowiedzi pojawiają się po zakończeniu generowania (ten interfejs
nie przesyła tokenów strumieniowo). **Nowa konwersacja** czyści bieżący kontekst czatu.
Zmiana modelu również rozpoczyna nową konwersację.

### Wersje zależności

Plik blokady zawiera poniższe przetestowane wersje (sprawdzone 13 grudnia 2026 r.).
Electron i OpenAI używają w manifeście zakresów wersji z daszkiem, co pozwala aktualizować
je w ramach tej samej wersji głównej po celowej aktualizacji pliku blokady. `npm ci`
nadal korzysta z przetestowanych wersji.

| Pakiet | Przetestowana wersja | Najnowsza sprawdzona wersja GA |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Najnowsze wersje GA Electron 45.7.0 i OpenAI 7.74.0 nie zostały jeszcze
zatwierdzone do użycia z tym przykładem. Pakiety w wersji zapoznawczej nie są wymagane. Aplikacja używa
wbudowanego w Node.js `crypto.randomUUID()` zamiast osobnej zależności UUID.

## Jak działa ten przykład

Renderer to strona internetowa wyświetlana w Electronie. Nie ma bezpośredniego dostępu do Node.js ani
modelu. Skrypt preload udostępnia niewielki zestaw metod komunikacji
międzyprocesowej (IPC) umożliwiających stronie żądanie wczytania modelu i wysłanie wiadomości czatu.

```text
08/
|-- README.md
|-- .npmrc                      Skips unused Squirrel peer packages
|-- package.json
|-- package-lock.json           Exact dependency versions and integrity hashes
|-- electron.js                 Main process, SDK manager, chat and local storage
|-- preload.js                  Restricted IPC bridge
|-- src/
|   |-- index.html              Chat form and model selector
|   |-- styles.css              System-font light/dark styling
|   `-- app.js                  Renderer events and conversation context
|-- scripts/
|   `-- smoke.cjs               Isolated Electron and native SDK startup check
`-- __tests__/
    |-- external-links.test.js  External-link policy regression tests
    `-- setup.test.js           Setup and preload contract checks
```

SDK rozpoznaje alias z katalogu, pobiera i wczytuje wybrany model oraz
uruchamia wbudowaną usługę internetową. Główny proces przekazuje `model.id` klientowi OpenAI
punkt końcowy. Uchwyt modelu pozostaje w głównym procesie; przez most IPC przechodzą tylko
informacje o modelu, które można serializować.

OpenAI SDK nadal obsługuje `chat.completions.create()`, zgodne z usługą
Foundry Local `/v1/chat/completions` . Aktualizacja klienta nie wymaga
przełączania tego przykładu na interfejs API w chmurze. `electron-store` udostępnia teraz eksport domyślny modułu ES
, dostępny w głównym procesie CommonJS jako `.default` .

## Tworzenie i pakowanie

Użyj trybu programistycznego, aby otworzyć narzędzia deweloperskie Electron. Testy jednostkowe korzystają z
wbudowanego narzędzia testowego Node.js i nie wymagają osobnego środowiska testowego.

```powershell
npm run dev
npm test
npm run test:smoke
```

Test dymny uruchamia rzeczywistą aplikację z tymczasowym profilem ustawień,
wczytuje natywne SDK, sprawdza katalog i most preload, a następnie kończy działanie. Nie
pobiera modelu ani nie generuje odpowiedzi i nie zmienia zapisanych czatów.
Testy jednostkowe wysyłają również rzeczywiste żądanie OpenAI SDK do lokalnego serwera
testowego; nie jest to test wnioskowania modelu. Nie skonfigurowano polecenia
lint dla JavaScriptu.

Kompiluj w systemie Windows na potrzeby systemu Windows, używając tej samej architektury co
komputer, na którym zainstalowano zależności (x64 na x64, ARM64 na ARM64). Etap
instalacji SDK przygotowuje biblioteki natywne dla tego komputera; nie używaj ponownie jego
`node_modules` katalogu dla innej architektury. Używana jest domyślna ikona Electron;
nie są wymagane własna ikona ani zasoby instalatora. Archiwum aplikacji Electron
(ASAR) jest w tym przykładzie wyłączone, aby ścieżki do bibliotek natywnych SDK wskazywały
rzeczywiste pliki na dysku.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Wynikowy instalator nie jest podpisany, a ten edukacyjny przykład nie ma usługi
publikowania aktualizacji ani zależności od automatycznego aktualizatora. Nie jest to
aplikacja gotowa do wdrożenia produkcyjnego.

W systemie Windows 11 x64 pomyślnie przeszły: czysta instalacja, wszystkie 10 testów jednostkowych/API, test dymny Electron,
natywny punkt końcowy HTTP, `/v1/models` kompilacja bez pakowania oraz pakowanie NSIS
i wersji przenośnej. Po opisanej poniżej aktualizacji zależności narzędzi budowania
ponownie pomyślnie przeszły czysta instalacja, testy jednostkowe/API, test dymny, kompilacja bez pakowania
oraz pakowanie NSIS i wersji przenośnej. Kompilacja bez pakowania
zawierała te same pliki co przed aktualizacją. Nie zweryfikowano pobierania modelu,
wnioskowania w czacie, instalowania wygenerowanego pliku wykonywalnego ani działania na ARM64.
Nie przeprowadzono weryfikacji.

### Nadpisania zależności narzędzi budowania

electron-builder 26.18.1, najnowsza stabilna wersja, zależy od wersji
`tar`, `glob` pakietów `minimatch` mających znane ostrzeżenia dotyczące bezpieczeństwa. Pakiety te są
używane wyłącznie przez narzędzia budowania, a nie przez uruchomioną aplikację. Pole `overrides` w manifeście
w sekcji `package.json` przypina nowsze wersje, których electron-builder używa już w swojej
następnej wersji głównej:

| Nadpisanie | Skutek |
| --- | --- |
| `@electron/asar` `^4.3.4` | Zastępuje `glob` wersję 7 wersją `glob` 14.0.6 lub nowszą |
| `@electron/universal` `^3.0.6` | Używa ASAR 4; potrzebne tylko do kompilacji uniwersalnych wersji na macOS |
| `minimatch` `^11.0.8` dla `app-builder-lib` | Zastępuje zależność buildera `minimatch` 10 |
| `tar` `^8.0.2` wersją `app-builder-lib` | Builder rozpakowuje pobrane narzędzia budowania za pomocą `tar` |

Wpis `node-gyp` pozostawia `node-gyp` w wersji `tar` 7. node-gyp 12.4.0, z którego korzysta
`@electron/rebuild` 4.2.1, nie może pobierać nagłówków Node.js z `tar` 8.
node-gyp 13.2.0 dodaje obsługę `tar` 8. Gdy ta wersja będzie dostępna, dodaj
`node-gyp` `^13.2.0` nadpisanie, usuń wpis `tar` 7 i zwiększ zakres
`engines.node` tak, aby odpowiadał node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Ten przykład korzysta z gotowych bibliotek natywnych, więc pakowanie nie uruchamia node-gyp.

Uruchom `npm audit` aby sprawdzić ostrzeżenia dotyczące zależności. 13 grudnia 2026 r. pełny
audyt wykazał **1 poważny** problem: `tar` 7.5.24, używany wyłącznie przez `node-gyp`
za pośrednictwem `@electron/rebuild`. `npm audit --omit=dev` zgłosił **zero**. Nie uruchamiaj
bez namysłu: to polecenie może zmienić przetestowany zestaw narzędzi. `npm audit fix --force` Używaj ostrożnie.

## Rozwiązywanie problemów i przechowywanie danych

Jeśli uruchomienie się nie powiedzie, aplikacja wyświetli okno dialogowe z błędem. Sprawdź komunikat,
dostępne miejsce na dysku, połączenie sieciowe potrzebne do pierwszego pobrania oraz katalog modeli.
Dostępne aliasy możesz sprawdzić za pomocą `foundry model list` jeśli zainstalowano
opcjonalne CLI. Jeśli domyślny alias jest niedostępny, zmień wartość domyślną
`model` w `electron.js` przed pierwszym uruchomieniem.

Ustawienia i historia konwersacji są przechowywane przez `electron-store` w katalogu
danych aplikacji danego użytkownika w Electronie. Dane te **nie są szyfrowane**. Zamknięcie
aplikacji powoduje wyładowanie bieżącego modelu i zwolnienie menedżera SDK.
Nie wpisuj poufnych informacji w tym edukacyjnym przykładzie.

Jeśli uruchomiono już starszą wersję, zmiana domyślnego ustawienia w kodzie źródłowym nie
zastąpi zapisanego wyboru modelu. Przy zamkniętej aplikacji wykonaj kopię zapasową i usuń
jej plik `config.json` z folderu `Foundry Local Chat` lub
`foundry-local-chat-windows11` z folderu `%APPDATA%` aby zresetować ustawienia
i historię. Dokładna nazwa folderu zależy od sposobu uruchomienia Electron.

Ten przykład nie implementuje ani nie konfiguruje przełączania na chmurę, eksportu konwersacji, efektów Mica,
automatycznych aktualizacji ani testów kompleksowych. Zastosowana w nim
polityka bezpieczeństwa treści blokuje połączenia sieciowe renderera; żądania do modelu
są wysyłane wyłącznie przez główny proces.

## Dowiedz się więcej

Poznaj [przykład 09](../09/README.md) dotyczący orkiestracji wielu agentów lub
[przykład 10](../10/README.md) dotyczący integracji narzędzi. Informacje o interfejsach API SDK znajdziesz w dokumentacji
[Foundry Local JavaScript SDK v2](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->