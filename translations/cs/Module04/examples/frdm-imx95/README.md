# Volitelná úloha: Spouštění kvantovaných jazykových modelů na NXP FRDM-i.MX95

V této volitelné úloze použijete NXP FRDM-i.MX95 k měření lokální inference na vestavěném
Linuxu. Obě varianty fungují nezávisle, takže můžete dokončit kteroukoli z nich.
Výsledky pocházejí ze záznamů pořízených na fyzické desce. Příklady nastavení a spuštění v
této příručce slouží jako pokyny k reprodukci. Úplné pokyny nebyly
na desce znovu provedeny.

- **Varianta A** sestaví llama.cpp a spustí model Qwen2.5-0.5B-Instruct ve formátu GGUF na
  procesoru ARM64. Změříte zpracování promptu, generování textu a paměť procesu.
- **Varianta B** spustí stejný zabalený model Danube-500M-q8 ve formátu ONNX a stejnou sadu otázek
  dvakrát v NXP eIQ GenAI Flow. Porovnáte nastavení poskytovatelů
  vykonávání CPU a Neutron.

Tato komunitní úloha využívá [kvantování a volbu formátu modelu](../../01.Introduce.md)
a [postup sestavení a spuštění llama.cpp](../../02.Llamacpp.md) ve vestavěném Linuxu.
Lekce [Olive](../../03.MicrosoftOlive.md) se věnuje optimalizaci ONNX a výběru
poskytovatele. Tato úloha začíná s modelem již zabaleným společností NXP. Pomocí
[lekce o syntéze pracovních postupů](../../06.workflow-synthesis.md) dejte naměřené hodnoty do souvislosti
s vlastními požadavky na latenci, propustnost a paměť.

![Dvě inferenční úlohy na jedné desce FRDM-i.MX95. llama.cpp spouští model Q4_K_M ve formátu GGUF na procesoru ARM64. eIQ GenAI Flow spouští zabalený model q8 ONNX se zvoleným poskytovatelem vykonávání CPU nebo Neutron.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Předpoklady pro desku a zaznamenané nastavení

Začněte s deskou FRDM-i.MX95, na které běží NXP Linux a která je přístupná přes shell.
Podle příručky NXP pro FRDM-IMX95 nainstalujte nebo spusťte balíček podpory desky (BSP) na
nové desce. Varianta A vyžaduje na desce překladač jazyka C/C++ pro AArch64 a CMake.
Archiv zdrojového kódu a model lze stáhnout na linuxové pracovní stanici a
přenést na desku. [Úvodní příručka NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Vlastnost | Konfigurace podle poznámek přispěvatele k desce a záznamů benchmarku |
| --- | --- |
| Deska | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Distribuce Linuxu | NXP i.MX Distro 6.18-wrynose |
| Jádro | `6.18.37-2.1.0-g6e694eda40aa` |
| Paměť RAM a odkládací prostor viditelné v Linuxu | 7,5 GiB RAM, bez odkládacího prostoru |
| Alokátor souvislé paměti (CMA) | `CmaTotal: 5177344 kB` podle údajů Linuxu |
| Zařízení Neutron a firmware | `/dev/neutron0` přítomny, firmware `3.2.1-0X0bcd547b` |
| ONNX Runtime od výrobce | 1.24.3, commit sestavení `2412fcb81` |

Pomocí těchto kontrol, které nic nemění, porovnejte svou desku se zaznamenaným nastavením:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Předpoklady pro Neutron

NXP dokumentuje podporu LLM v Neutron pro i.MX95 B0 s kompatibilním BSP,
stromem zařízení s povoleným Neutron, ONNX Runtime z BSP a rozšířeným CMA.
Přesné nastavení DTB a U-Boot použité při zaznamenaných bězích není známo.
`imx95-15x15-frdm-neutron.dtb` je cílová položka v odpovídajícím zdrojovém kódu jádra NXP.
Samotný název cíle nestačí k určení, co deska spustila. Pokud je v aktuálním obrazu třeba povolit Neutron,
postupujte podle pokynů k BSP pro svou desku.
Úlohy na CPU lze spouštět nezávisle na Neutron.
[Řešení problémů s NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Cíl DTB jádra NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Varianta A: Spuštění Qwen2.5-0.5B-Instruct pomocí llama.cpp

### Stažení zdrojového kódu a modelu

Benchmark na desce použil Git archiv commitu llama.cpp
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Zaznamenaný binární soubor hlásí
`build_commit: "unknown"` protože archiv neobsahuje historii Gitu. Zaznamenaný
archiv zdrojového kódu má hodnotu SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Archiv
znovu vytvořený jinou verzí Gitu nebo kompresního nástroje může mít jiný
hash souboru. [Zdrojový kód llama.cpp s pevně určenou verzí](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Novější [vydání llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
dokumentuje parametry použité v úloze: `llama-cli` parametry (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) a `llama-bench` parametry (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) v referenční dokumentaci
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
a [benchmarku](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
nebylo však na desce testováno a jeho výsledky se mohou lišit.

Malý model doladěný pro plnění instrukcí udržuje nízké nároky na disk a RAM při
úloze na CPU. Q4_K_M používá 4bitové kvantování pro mnoho vah a vyšší
přesnost pro vybrané tenzory. Soubor GGUF má 491 400 032 bajtů. Benchmark
uvádí 630 167 424 parametrů a hodnotu `model_size` 485 452 288
bajtů, která zahrnuje data tenzorů. Velikost souboru a paměť procesu zahrnují
různé položky, mimo jiné metadata modelu na disku a alokace za běhu v
paměti.

Lokálně testovaný soubor GGUF je identifikován hodnotou SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Soubor Qwen s pevně určenou verzí má podle zveřejněných údajů stejnou hodnotu SHA-256 a počet bajtů.
Původní distributor a způsob stažení kopie na desce zůstávají neověřené.
[Metadata souboru Qwen s pevně určenou verzí](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Tyto příkazy pro získání souborů znovu vytvoří archiv zdrojového kódu a stáhnou
model s odpovídajícím kontrolním součtem. Spusťte je na linuxové pracovní stanici a poté zkopírujte
`llama-source.tar.gz` a soubor GGUF do `$HOME/imx95-lab` na desce.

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

### Ověření modelu a sestavení llama.cpp

Na desce ověřte stažený nebo přenesený soubor GGUF. Pokračujte, až
`sha256sum` vypíše `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Níže uvedené příkazy nakonfigurují sestavení typu Release pro CPU a sestaví
`llama-cli` a `llama-bench` . Jde o kroky k reprodukci založené na
zdrojovém kódu s pevně určenou verzí. Původní příkaz pro sestavení nebyl k dispozici.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Spuštění ukázkového promptu

Pro zbývající příkazy varianty A použijte stejný shell a pracovní adresář.
Jde o ilustrativní základní test CLI s pevně určenou verzí. Zaznamenané výsledky
pocházejí z `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Měření propustnosti

Přepis benchmarku od přispěvatele zaznamenává
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, kde
`<local GGUF>` označuje cestu k modelu na desce. Spustitelný příklad níže
používá stejné volby s cestami této úlohy. Testy promptu o 128 tokenech a
generování 64 tokenů jsou samostatné fáze, každá spuštěná pětkrát na čtyřech vláknech. [Dokumentace llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Fáze | Průměr tokenů/s | Směrodatná odchylka, tokenů/s |
| --- | ---: | ---: |
| Zpracování promptu, 128 tokenů | 18.389055 | 0.004735 |
| Generování, 64 tokenů | 11.970925 | 0.003726 |

Běh uvedl použití backendu CPU. Každá hodnota je průměrem z pěti opakování
příslušného testu. Směrodatná odchylka popisuje, jak se pět rychlostí lišilo.
Tyto fáze benchmarku nezahrnují interaktivní měření
času do prvního tokenu. [JSON s propustností](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Měření paměti procesu

Samostatný běh na desce zaznamenal jedno opakování každé fáze a vzorky `VmHWM` .
Níže uvedená dotazovací smyčka a interval 0,2 sekundy jsou rekonstrukcí.
Původní smyčka a interval nejsou ověřeny. `VmHWM` je dosavadní maximální
velikost rezidentní paměti procesu. Linux ji označuje `kB` a uvádí ji v jednotkách po
1 024 bajtech (KiB).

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

Nejvyšší zaznamenaný vzorek byl **758 624 KiB (740,84 MiB)**. Vzorkování končí
při ukončení procesu, proto uveďte nejvyšší pozorovanou hodnotu. Příkaz
`/usr/bin/time -v` na desce v tomto obrazu vrátil pro RSS nulu, a tento výsledek proto používá
vzorky `/proc` .
[JSON z měření paměti](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [Vzorky VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Varianta B: Benchmark zabaleného modelu Danube-500M-q8 od NXP

### Kontrola prostředí výrobce

Nainstalujte NXP eIQ GenAI Flow a zabalený model Danube-500M-q8 podle
pokynů výrobce pro vaše BSP. NXP dodává pro obě nastavení stejný zabalený
model INT8 ONNX. Odkazované veřejné vydání slouží jako reference pro nastavení.
Revize balíčku a kontrolní součet šifrovaného modelu ze
zaznamenaných běhů nejsou známy. Nová instalace nebyla pro tuto úlohu ověřena.
[Instalační příručka NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Spusťte předběžné kontroly z adresáře nainstalovaného demonstrátoru. Pokud jste
instalovali pomocí `./install.sh --venv`, spusťte nejprve `source ./venv/bin/activate`.
Při výchozí celosystémové instalaci spusťte kontroly přímo. Pokud jste
vybrali verzi Pythonu pomocí `--python`, použijte tento interpret pro
kontrolu ONNX Runtime.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Přispěvatel uvedl, že v prostředí výrobce byly přítomny `CPUExecutionProvider` a
`NeutronExecutionProvider` . Pro běh s Neutron
použijte ONNX Runtime dodaný s BSP a ověřte, že zpřístupňuje daného poskytovatele.
[Řešení problémů s běhovým prostředím NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Spuštění stejných otázek s oběma poskytovateli

Zkontrolujte soubor otázek vybraný pomocí `benchmark_questions_file` v souboru
prostředí eIQ GenAI Flow `config.py`. Pokud se nainstalovaný soubor liší, nastavte pro oba běhy cestu k místní
kopii souboru s pevně určenou verzí. Dva zaznamenané logy odpovídaly tomuto
souboru textem i pořadím otázek. [Sada 20 otázek s pevně určenou verzí](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Spusťte příkazy odděleně ve stejném prostředí. `-i keyb` vybírá režim
vstupu z klávesnice, `--output-mode text` vybírá textový výstup, `-m` vybírá model a
`-b` automaticky spustí soubor otázek. `--use-neutron` vyžaduje pro druhý běh
poskytovatele Neutron. Generování rozšířené o vyhledávání (RAG),
převod řeči na text a převod textu na řeč jsou v obou bězích vypnuté.

Přispěvatel má přepis voleb CLI pro oba běhy, včetně
`--use-neutron` pro běh s Neutron. Archivované zprávy potvrzují nastavení
a vybrané poskytovatele. Níže uvedené příkazy shellu jsou příklady k reprodukci
sestavené z těchto nastavení a zdokumentované syntaxe CLI od NXP. [Režim benchmarku NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Volba NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Každý běh vytvoří souhrnný JSON a podrobný log. V poli
`Actual ORT Execution Providers` logu ověřte hodnotu `CPUExecutionProvider` v prvním
běhu a `NeutronExecutionProvider` ve druhém. Zaznamenané běhy se také shodovaly
v počtu vstupních a generovaných tokenů u každé otázky. Počty odpovědí vyjadřují
jejich dokončení. Kvalita výstupu zůstává nevyhodnocena.

### Zaznamenané výsledky modelu Danube

Čas do prvního tokenu (TTFT) je prodleva od zahájení požadavku na LLM do přijetí
prvního vygenerovaného tokenu. Rychlost generování podle výrobce se vypočítá vydělením počtu výstupních tokenů
časem zpracování po TTFT. Čas zpracování LLM zahrnuje celou
odpověď včetně TTFT. Inicializace je čas potřebný k přípravě LLM před
spuštěním otázek. Průměrná systémová paměť zahrnuje celou desku včetně
operačního systému a dalších běžících procesů.

| Metrika | Nastavení CPU | Nastavení Neutron |
| --- | ---: | ---: |
| Dokončené odpovědi | 20/20 | 20/20 |
| Průměrný TTFT | 0,37 s | 0,19 s |
| Průměrná rychlost generování | 10,54 tokenu/s | 14,08 tokenu/s |
| Průměrný čas zpracování LLM na otázku | 9,37 s | 6,95 s |
| Čas inicializace LLM | 37,51 s | 221,14 s |
| Průměrná využitá systémová paměť (MB podle údajů NXP) | 2,269.86 | 4,118.57 |

Složka s výsledky obsahuje pět souborů zkopírovaných z původních záznamů a
jeden odvozený JSON s údaji po jednotlivých otázkách. [Souhrn CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
a [souhrn Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) zachovávají
výstup JSON od výrobce. [Odvozená data po jednotlivých otázkách](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
přepisují počty vstupních a výstupních tokenů, čas zpracování, rychlost generování
a TTFT ze dvou logů v pořadí souboru otázek s pevně určenou verzí.

### Rozsah zaznamenaných důkazů

Protokoly potvrzují poskytovatele vybrané aplikací pro dva zaznamenané běhy.
Archiv benchmarku neumožňuje ověřit umístění jednotlivých operátorů, samostatnou
aktivitu NPU ani podrobnosti o alokaci při spuštění. Předem stanovené otázky
a zaznamenané sestavení ONNX Runtime identifikují úlohu a běhové prostředí. Opakování
přesně stejné instalace navíc vyžaduje revizi balíčku dodavatele a
kontrolní součet zašifrovaného modelu.

## Interpretace výsledků

- Ve srovnatelných bězích Danube mělo nastavení Neutron nižší průměrnou hodnotu TTFT a vyšší
  průměrnou propustnost generování, ale delší inicializaci a vyšší průměrné využití systémové
  paměti. Tato pozorování vycházejí z jednoho běhu pro každé nastavení. Při plánování interaktivní aplikace
  zvažte náklady na spuštění odděleně od latence jednotlivých otázek.
- Porovnávejte propustnost pouze v rámci těchto dvou nastavení Danube. Fáze llama.cpp
  používají jiný model, formát kvantizace, běhové prostředí a úlohu.
  Celková průměrná systémová paměť Danube a maximální hodnota paměti procesu zaznamenaná u llama.cpp navíc
  měří odlišné věci.

## Volitelné cvičení na hostitelském počítači: Převeďte Qwen na Q4_K_M

Tento příklad převodu založený na upstream projektu je určen pro pracovní stanici s Linuxem. Převod
nebyl pro toto laboratorní cvičení proveden od začátku do konce. Zachycený benchmark používá
místně otestovaný GGUF identifikovaný výše uvedeným SHA-256. Připravte váhy Qwen v připnuté verzi,
nainstalujte závislosti pro převod a sestavte `llama-quantize` z
připnutého zdrojového kódu llama.cpp podle jeho průvodce. Příkazy spusťte z
checkoutu zdrojového kódu.
[Váhy Qwen v připnuté verzi](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Průvodce převodem llama.cpp v připnuté verzi](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Pokud to na své vývojové desce vyzkoušíte, použijte vlastní kontrolní součet a měření nového souboru.

[Zpět na modul 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->