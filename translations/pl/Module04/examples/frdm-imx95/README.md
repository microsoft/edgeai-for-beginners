# Laboratorium opcjonalne: uruchamianie skwantyzowanych modeli językowych na NXP FRDM-i.MX95

To opcjonalne laboratorium wykorzystuje płytkę NXP FRDM-i.MX95 do pomiaru lokalnego wnioskowania w systemie wbudowanym
Linux. Każda ścieżka działa niezależnie, więc możesz wykonać tylko jedną z nich.
Wyniki pochodzą z pomiarów przeprowadzonych na fizycznej płytce. Konfiguracja i przykładowe uruchomienia w
tym przewodniku to instrukcje pozwalające odtworzyć testy. Kompletna procedura nie została
ponownie wykonana na płytce.

- **Ścieżka A** kompiluje llama.cpp i uruchamia model Qwen2.5-0.5B-Instruct GGUF na procesorze
  ARM64. Zmierzysz przetwarzanie promptu, generowanie tekstu i pamięć procesu.
- **Ścieżka B** dwukrotnie uruchamia ten sam spakowany model ONNX Danube-500M-q8 i zestaw pytań
  w NXP eIQ GenAI Flow. Porównasz ustawienia procesora i
  dostawcy wykonania Neutron.

To laboratorium przygotowane przez społeczność omawia [kwantyzację i wybór formatu modelu](../../01.Introduce.md)
oraz [proces kompilacji i uruchamiania llama.cpp](../../02.Llamacpp.md) w systemie wbudowanym Linux.
Lekcja [Olive](../../03.MicrosoftOlive.md) dotyczy optymalizacji ONNX i wyboru dostawcy wykonania. To laboratorium zaczyna się od modelu już spakowanego przez NXP. Skorzystaj z
lekcji syntezy przepływu pracy
[aby odnieść pomiary](../../06.workflow-synthesis.md) do własnych wymagań dotyczących opóźnienia, przepustowości i pamięci.
—

![Dwa zadania wnioskowania na jednej płytce FRDM-i.MX95. llama.cpp uruchamia model Q4_K_M GGUF na procesorze ARM64. eIQ GenAI Flow uruchamia spakowany model ONNX q8 z wybranym dostawcą wykonania CPU lub Neutron.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Wymagania wstępne dotyczące płytki i zarejestrowana konfiguracja

Zacznij od płytki FRDM-i.MX95 z systemem NXP Linux, do której masz dostęp przez powłokę.
Skorzystaj z przewodnika NXP dla FRDM-IMX95, aby zainstalować lub uruchomić pakiet obsługi płytki ((BSP)) na czystej płytce. Ścieżka A wymaga kompilatora C AArch64
oraz kompilatora C++/i CMake na płytce.
Archiwum źródłowe i model można pobrać na stacji roboczej z systemem Linux, a następnie
przesłać na płytkę. [Przewodnik NXP FRDM-IMX95 dla początkujących](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Właściwość | Konfiguracja według notatek autora i zapisów z testów porównawczych |
| --- | --- |
| Płytka | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Dystrybucja systemu Linux | NXP i.MX Distro 6.18-wrynose |
| Jądro | `6.18.37-2.1.0-g6e694eda40aa` |
| Pamięć RAM i swap widoczne w systemie Linux | 7,5 GiB RAM, bez swapu |
| Contiguous Memory Allocator ((CMA)) | `CmaTotal: 5177344 kB` zgodnie z informacjami wyświetlanymi przez system Linux |
| Urządzenie Neutron i oprogramowanie sprzętowe | `/dev/neutron0` obecne, oprogramowanie sprzętowe `3.2.1-0X0bcd547b` |
| Vendor ONNX Runtime | 1.24.3, commit kompilacji `2412fcb81` |

Użyj tych poleceń tylko do odczytu, aby porównać swoją płytkę z zarejestrowaną konfiguracją:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Wymagania wstępne dotyczące Neutron

NXP dokumentuje obsługę modeli LLM przez Neutron dla i.MX95 B0 ze zgodnym BSP,
drzewem urządzeń z obsługą Neutron, środowiskiem ONNX Runtime z BSP i rozszerzonym CMA.
Dokładne ustawienia DTB i U-Boot użyte podczas zarejestrowanych testów są nieznane.
`imx95-15x15-frdm-neutron.dtb` jest celem w odpowiadającym mu źródle jądra NXP.
Sama nazwa celu nie pozwala ustalić, co uruchomiła płytka. Postępuj zgodnie z
instrukcjami BSP dla swojej płytki, jeśli bieżący obraz wymaga włączenia Neutron.
Zadania dla procesora mogą działać niezależnie od Neutron.
[Rozwiązywanie problemów z NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Cel DTB w jądrze NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Ścieżka A: uruchamianie Qwen2.5-0.5B-Instruct z llama.cpp

### Pobieranie źródła i modelu

W teście płytki wykorzystano archiwum Git z repozytorium llama.cpp, commit
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Zarejestrowany plik binarny zgłasza
`build_commit: "unknown"` ponieważ archiwum nie zawiera historii Git. Zarejestrowane
archiwum źródłowe ma sumę SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Archiwum
odtworzone przy użyciu innej wersji Git lub kompresji może mieć inną
sumę kontrolną pliku. [Przypięte źródło llama.cpp](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Nowsza wersja [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
opisuje flagi użyte w laboratorium `llama-cli` flagi (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) oraz `llama-bench` flagi (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) w swoich
[dokumentach CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
i [testów porównawczych](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
, ale nie została przetestowana na płytce, a jej wyniki mogą się różnić.

Niewielki model dostrojony instrukcyjnie ogranicza wymagania dotyczące dysku i pamięci RAM w
ćwiczeniu z procesorem. Q4_K_M wykorzystuje 4-bitową kwantyzację wielu wag i wyższą
precyzję wybranych tensorów. Plik GGUF ma 491 400 032 bajty. Test porównawczy
podaje 630 167 424 parametrów i `model_size` wynoszący 485 452 288
bajtów, co odpowiada rozmiarowi danych tensorów. Rozmiar pliku i pamięć procesu obejmują
różne elementy, w tym metadane modelu na dysku i alokacje środowiska wykonawczego w
pamięci.

Lokalnie przetestowany plik GGUF jest identyfikowany przez sumę SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Przypięty plik Qwen ma taką samą opublikowaną sumę SHA-256 i liczbę bajtów. Oryginalny
dystrybutor i sposób pobrania kopii użytej na płytce nie zostały zweryfikowane.
[Metadane przypiętego pliku Qwen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Te polecenia pobierają archiwum źródłowe i model zgodny z
sumą kontrolną. Wykonaj je na stacji roboczej z systemem Linux, a następnie skopiuj
`llama-source.tar.gz` oraz plik GGUF do katalogu `$HOME/imx95-lab` na płytce.

```bash
mkdir -p "$HOME/imx95-lab"
cd "$HOME/imx95-lab"

llama_commit=4ed88da2ea2a51edc158efe0ee2a1e452d75644d
git clone --filter=blob:none --no-checkout https://github.com/ggml-org/llama.cpp.git llama-git
git -C llama-git archive --format=tar.gz "$llama_commit" > llama-source.tar.gz

model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_revision=872f8a96064a1242ac3a3359cad77c3042548405
gguf_repo=https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
curl --fail --location --output "$model" "$gguf_repo/resolve/$gguf_revision/$model"
```

### Weryfikowanie modelu i kompilowanie llama.cpp

Na płytce sprawdź pobrany lub przesłany plik GGUF. Kontynuuj, gdy
`sha256sum` zwróci `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Poniższe polecenia konfigurują kompilację Release dla procesora i budują cele
`llama-cli` oraz `llama-bench` . To instrukcje odtworzenia oparte na
przypiętym źródle. Pierwotne polecenie kompilacji nie było dostępne.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Uruchom przykładowy prompt

W pozostałych poleceniach ścieżki A używaj tej samej powłoki i katalogu roboczego.
To przykładowy test poprawności przypiętego interfejsu CLI. Zarejestrowane wyniki
pochodzą z `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Pomiar przepustowości

Transkrypcja testu autora zawiera zapis
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, gdzie
`<local GGUF>` oznacza ścieżkę do modelu na płytce. Poniższy przykład uruchomienia
wykorzystuje te same opcje ze ścieżkami użytymi w laboratorium. Testy promptu o długości 128 tokenów i
generowania 64 tokenów to osobne etapy, każdy uruchomiony pięć razy na czterech wątkach. [Dokumentacja llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Etap | Średnia liczba tokenów/na sekundę | Odchylenie standardowe, tokeny/na sekundę |
| --- | ---: | ---: |
| Przetwarzanie promptu, 128 tokenów | 18.389055 | 0.004735 |
| Generowanie, 64 tokeny | 11.970925 | 0.003726 |

Uruchomienie zgłosiło użycie backendu CPU. Każda wartość to średnia z pięciu powtórzeń
danego testu. Odchylenie standardowe opisuje zmienność pięciu zmierzonych szybkości.
Te etapy testu porównawczego nie obejmują pomiaru czasu do pierwszego tokenu
w trybie interaktywnym. [Dane JSON dotyczące przepustowości](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Pomiar pamięci procesu

W osobnym teście na płytce zarejestrowano jedno powtórzenie każdego etapu i pobrano `VmHWM` próbki.
Pętla odpytywania i odstęp 0,2 sekundy poniżej to rekonstrukcja. Oryginalna pętla i
odstęp nie zostały zweryfikowane. `VmHWM` to dotychczasowy szczytowy
rozmiar pamięci rezydentnej procesu. W systemie Linux jest oznaczany jako `kB` i podawany w jednostkach
1024 bajtów ((KiB)).

```bash
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 1 -o json \
  > my-results/qwen2.5-0.5b-llama-memory-run.json &
bench_pid=$!

while kill -0 "$bench_pid" 2>/dev/null; do
  awk '/^VmHWM:/ { print $2 }' "/proc/$bench_pid/status" 2>/dev/null || break
  sleep 0.2
done > my-results/qwen2.5-0.5b-llama-memory-kib.txt

wait "$bench_pid" && awk '
  { if ($1 > peak) peak = $1 }
  END {
    if (NR == 0) exit 1
    printf "Maximum observed VmHWM: %d KiB (%.2f MiB)\n", peak, peak / 1024
  }' my-results/qwen2.5-0.5b-llama-memory-kib.txt
```

Najwyższa zarejestrowana próbka wyniosła **758 624 KiB ((740,84 MiB))**. Próbkowanie kończy się
po zakończeniu procesu, więc podaj zaobserwowaną wartość maksymalną. Na tym obrazie płytki
`/usr/bin/time -v` zwracało zero dla RSS, a ten wynik wykorzystuje
wartości `/proc` z próbek.
[Dane JSON dotyczące pomiaru pamięci](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [Próbki VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Ścieżka B: test porównawczy spakowanego modelu Danube-500M-q8 firmy NXP

### Sprawdź środowisko dostawcy

Zainstaluj NXP eIQ GenAI Flow i dołączony do niego model Danube-500M-q8 zgodnie z
instrukcjami dostawcy dla używanego BSP. NXP dostarcza ten sam spakowany model ONNX INT8
dla obu ustawień. Połączone publiczne wydanie stanowi punkt odniesienia dla konfiguracji.
Wersja pakietu i suma kontrolna zaszyfrowanego modelu z
zarejestrowanych testów są nieznane. Nie zweryfikowano świeżej instalacji na potrzeby tego laboratorium.
[Instrukcja instalacji NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Uruchom kontrole wstępne z katalogu zainstalowanego demonstratora. Jeśli
instalacja odbyła się z użyciem `./install.sh --venv`, najpierw uruchom `source ./venv/bin/activate`.
W przypadku domyślnej instalacji systemowej uruchom kontrole bezpośrednio. Jeśli
wybrano wersję Pythona za pomocą `--python`, użyj tego interpretera do kontroli
ONNX Runtime.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Autor zgłosił obecność obu `CPUExecutionProvider` i
`NeutronExecutionProvider` w środowisku dostawcy. W teście Neutron
użyj ONNX Runtime dostarczonego z BSP i sprawdź, czy udostępnia tego dostawcę.
[Rozwiązywanie problemów z środowiskiem wykonawczym NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Uruchom te same pytania z obydwoma dostawcami

Sprawdź plik z pytaniami wybrany przez `benchmark_questions_file` w aplikacji eIQ GenAI
Flow, w pliku `config.py`. Jeśli zainstalowany plik jest inny, wskaż to ustawienie lokalnej
kopii przypiętego pliku dla obu uruchomień. Dwa zarejestrowane dzienniki były zgodne z przypiętym
plikiem pod względem treści i kolejności pytań. [Przypięty zestaw 20 pytań](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Uruchom polecenia osobno w tym samym środowisku. `-i keyb` włącza tryb
wprowadzania z klawiatury, `--output-mode text` włącza wyjście tekstowe, `-m` wybiera model, a
`-b` automatycznie uruchamia plik z pytaniami. `--use-neutron` żąda dostawcy
Neutron dla drugiego uruchomienia. Generowanie wspomagane wyszukiwaniem ((RAG),),
zamiana mowy na tekst i zamiana tekstu na mowę są wyłączone w obu uruchomieniach.

Autor dysponuje transkrypcją opcji CLI dla obu uruchomień, w tym
`--use-neutron` dla uruchomienia Neutron. Zarchiwizowane raporty potwierdzają ustawienia
i wybranych dostawców. Poniższe polecenia powłoki to przykłady odtworzenia
utworzone na podstawie tych ustawień i udokumentowanej składni CLI firmy NXP. [Tryb testu porównawczego NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Opcja NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Każde uruchomienie tworzy podsumowanie JSON i szczegółowy dziennik. Sprawdź pole
`Actual ORT Execution Providers` w dzienniku pod kątem wartości `CPUExecutionProvider` w pierwszym
uruchomieniu oraz wartości `NeutronExecutionProvider` w drugim. Zarejestrowane uruchomienia miały również zgodne
liczby tokenów wejściowych i wygenerowanych dla każdego pytania. Liczby odpowiedzi potwierdzają
ukończenie. Jakość wyników nie została oceniona.

### Zarejestrowane wyniki Danube

Czas do pierwszego tokenu ((TTFT)) to czas od rozpoczęcia żądania do modelu LLM do otrzymania
pierwszego wygenerowanego tokenu. Szybkość generowania podawana przez dostawcę to iloraz liczby tokenów wyjściowych
i czasu przetwarzania po TTFT. Czas przetwarzania LLM obejmuje całą
odpowiedź, łącznie z TTFT. Inicjalizacja to czas przygotowania LLM przed
uruchomieniem pytań. Średnie zużycie pamięci przez system obejmuje całą płytkę, w tym
system operacyjny i inne uruchomione procesy.

| Metryka | Ustawienie CPU | Ustawienie Neutron |
| --- | ---: | ---: |
| Ukończone odpowiedzi | 20/20 | 20/20 |
| Średni TTFT | 0,37 s | 0,19 s |
| Średnia szybkość generowania | 10,54 tokena/na sekundę | 14,08 tokena/na sekundę |
| Średni czas przetwarzania LLM na pytanie | 9,37 s | 6,95 s |
| Czas inicjalizacji LLM | 37,51 s | 221,14 s |
| Średnie zużycie pamięci przez system (MB według danych NXP) | 2,269.86 | 4,118.57 |

Folder z wynikami zawiera pięć plików skopiowanych z oryginalnych pomiarów i
jeden plik JSON z danymi pochodnymi dla poszczególnych pytań. Podsumowanie [CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
oraz [Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) zachowują wyjściowy format JSON
dostawcy. Plik [z danymi pochodnymi dla poszczególnych pytań](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
zawiera transkrypcję liczby tokenów wejściowych i wyjściowych, czasu przetwarzania, szybkości generowania
i TTFT z dwóch dzienników, w kolejności zgodnej z przypiętym plikiem pytań.

### Zakres udokumentowanych danych

Dzienniki potwierdzają dostawców wybranych przez aplikację w dwóch zarejestrowanych przebiegach.
Archiwum testów porównawczych nie pozwala zweryfikować rozmieszczenia poszczególnych operatorów, niezależnej
aktywności NPU ani szczegółów alokacji pamięci podczas uruchamiania. Przypięte pytania
i zarejestrowana kompilacja ONNX Runtime pozwalają zidentyfikować obciążenie i środowisko uruchomieniowe. Odtworzenie
dokładnie tej samej instalacji wymaga również rewizji pakietu dostawcy oraz
sumy kontrolnej zaszyfrowanego modelu.

## Interpretacja wyników

- W porównywalnych przebiegach Danube ustawienie Neutron miało niższą średnią TTFT i wyższą
  średnią przepustowość generowania, a zarazem dłuższy czas inicjalizacji i większe średnie zużycie pamięci
  systemowej. Obserwacje te pochodzą z jednego przebiegu dla każdego ustawienia. Planując aplikację interaktywną,
  uwzględnij koszt uruchomienia niezależnie od opóźnienia dla poszczególnych pytań.
- Porównania przepustowości ogranicz do tych dwóch ustawień Danube. Fazy llama.cpp
  wykorzystują inny model, format kwantyzacji, środowisko uruchomieniowe i obciążenie.
  Średnie zużycie pamięci w całym systemie przez Danube oraz szczytowe zużycie pamięci procesu llama.cpp, mierzone próbkowaniem,
  również dotyczą różnych wielkości.

## Opcjonalne ćwiczenie na komputerze hosta: konwersja Qwen do Q4_K_M

Ten przykład konwersji oparty na projekcie upstream jest przeznaczony dla stacji roboczej z systemem Linux. Tego
procesu konwersji nie przeprowadzono od początku do końca w ramach tego laboratorium. W zarejestrowanym teście porównawczym użyto
przetestowanego lokalnie pliku GGUF wskazanego powyżej za pomocą sumy SHA-256. Przygotuj przypięte wagi Qwen,
zainstaluj zależności konwersji i zbuduj `llama-quantize` na podstawie
przypiętego kodu źródłowego llama.cpp, korzystając z jego przewodnika. Polecenia uruchamiaj
w katalogu kopii repozytorium źródłowego.
[Przypięte wagi Qwen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Przewodnik konwersji llama.cpp dla przypiętej wersji](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Jeśli wypróbujesz go na swojej płytce, użyj własnej sumy kontrolnej i pomiarów nowego pliku.

[Powrót do modułu 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->