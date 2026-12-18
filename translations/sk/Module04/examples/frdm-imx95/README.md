# Voliteľné laboratórne cvičenie: Spúšťanie kvantizovaných jazykových modelov na NXP FRDM-i.MX95

Toto voliteľné laboratórne cvičenie používa NXP FRDM-i.MX95 na meranie lokálnej inferencie v prostredí
Linuxu pre vstavané systémy. Každý postup funguje samostatne, takže môžete dokončiť ktorýkoľvek z nich.
Výsledky pochádzajú zo záznamov vytvorených na fyzickej doske. Nastavenie a príklady spustenia v
tejto príručke sú pokynmi na reprodukciu. Kompletný postup nebol
opätovne vykonaný na doske.

- **Postup A** zostaví llama.cpp a spustí GGUF model Qwen2.5-0.5B-Instruct na procesore
  ARM64. Zmeriate spracovanie promptu, generovanie textu a pamäť procesu.
- **Postup B** dvakrát spustí ten istý zabalený model Danube-500M-q8 ONNX a rovnakú sadu otázok
  v prostredí NXP eIQ GenAI Flow. Porovnáte nastavenia procesora a
  poskytovateľa vykonávania Neutron.

Toto laboratórne cvičenie vytvorené komunitou využíva [voľby kvantizácie a formátu modelu](../../01.Introduce.md)
a [postup zostavenia a spustenia llama.cpp](../../02.Llamacpp.md) pre vstavaný Linux.
Lekcia [Olive](../../03.MicrosoftOlive.md) sa venuje optimalizácii ONNX a výberu poskytovateľa. Toto laboratórne cvičenie začína s modelom, ktorý už zabalilo NXP. Využite
lekciu syntézy pracovného postupu
[na prepojenie meraní](../../06.workflow-synthesis.md) s vlastnými požiadavkami na latenciu, priepustnosť a pamäť.
na vlastné požiadavky na latenciu, priepustnosť a pamäť.

![Dve inferenčné úlohy na jednej doske FRDM-i.MX95. llama.cpp spúšťa model Q4_K_M GGUF na procesore ARM64. eIQ GenAI Flow spúšťa zabalený model q8 ONNX s vybraným poskytovateľom vykonávania CPU alebo Neutron.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Požiadavky na dosku a zaznamenané nastavenie

Začnite s doskou FRDM-i.MX95 so systémom NXP Linux, ku ktorej máte prístup cez shell.
Pomocou príručky NXP pre FRDM-IMX95 nainštalujte alebo spustite balík podpory dosky ((BSP)) na
čistej doske. Postup A vyžaduje kompilátor C pre AArch64 a/C++ a CMake na doske.
Zdrojový archív a model možno stiahnuť do pracovnej stanice so systémom Linux a
preniesť na dosku. [Úvodná príručka NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Vlastnosť | Konfigurácia podľa poznámok k doske a záznamov benchmarkov prispievateľa |
| --- | --- |
| Doska | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Distribúcia Linuxu | NXP i.MX Distro 6.18-wrynose |
| Jadro | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM a swap viditeľné pre Linux | 7,5 GiB RAM, bez swapu |
| Správca súvislej pamäte (CMA) | `CmaTotal: 5177344 kB` podľa zobrazenia v systéme Linux |
| Zariadenie Neutron a firmvér | `/dev/neutron0` prítomné, firmvér `3.2.1-0X0bcd547b` |
| NXP ONNX Runtime od dodávateľa | 1.24.3, revízia zostavenia `2412fcb81` |

Pomocou týchto kontrolných príkazov iba na čítanie porovnajte svoju dosku so zaznamenaným nastavením:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Požiadavky na Neutron

NXP dokumentuje podporu LLM Neutron pre i.MX95 B0 s kompatibilným BSP,
stromom zariadení s povoleným Neutronom, BSP-čkom dodaným ONNX Runtime a rozšíreným CMA.
Presné nastavenia DTB a U-Boot použité pri zaznamenaných spusteniach nie sú známe.
`imx95-15x15-frdm-neutron.dtb` je cieľ v zodpovedajúcom zdrojovom kóde jadra NXP.
Samotný názov cieľa neumožňuje zistiť, čo sa spustilo na doske. Postupujte podľa
pokynov BSP pre vašu dosku, ak treba v aktuálnom obraze povoliť Neutron.
Úlohy procesora možno spúšťať nezávisle od Neutronu.
[Riešenie problémov s NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Cieľ DTB jadra NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Postup A: Spustenie Qwen2.5-0.5B-Instruct s llama.cpp

### Stiahnutie zdroja a modelu

Benchmark dosky použil archív Git s revíziou llama.cpp
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Zachytený binárny súbor uvádza
`build_commit: "unknown"` pretože archív neobsahuje históriu Git. Zaznamenaný
zdrojový archív má kontrolný súčet SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Archív
vytvorený znova pomocou inej verzie Git alebo kompresie môže mať odlišný kontrolný
súčet súboru. [Pripnutý zdrojový kód llama.cpp](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Novšie vydanie [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
dokumentuje príznaky `llama-cli` použité v laboratórnom cvičení (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) a `llama-bench` príznaky (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) v referenčnej dokumentácii
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
a [benchmarku](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
, ale na doske nebolo testované a jeho výsledky sa môžu líšiť.

Malý model doladený na pokyny udržiava nároky na disk a RAM pri
cvičení s procesorom nízke. Q4_K_M používa 4-bitovú kvantizáciu mnohých váh a vyššiu
presnosť vybraných tenzorov. Súbor GGUF má 491 400 032 bajtov. Benchmark
uvádza 630 167 424 parametrov a veľkosť `model_size` 485 452 288 bajtov,
ktorá počíta údaje tenzorov. Veľkosť súboru a pamäť procesu zohľadňujú
rôzne veci vrátane metadát modelu na disku a alokácií za behu v
pamäti.

Lokálne testovaný súbor GGUF je identifikovaný kontrolným súčtom SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Pripnuté stiahnutie Qwen uvádza rovnaký kontrolný súčet SHA-256 aj počet bajtov. Pôvodný
distribútor a spôsob stiahnutia kópie použitej na doske zostávajú neoverené.
[Metadáta pripnutého súboru Qwen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Pomocou týchto príkazov získate znova zdrojový archív a stiahnete model so zhodným
kontrolným súčtom. Spustite ich na pracovnej stanici so systémom Linux a potom skopírujte
`llama-source.tar.gz` a súbor GGUF do adresára `$HOME/imx95-lab` na doske.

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

### Overenie modelu a zostavenie llama.cpp

Overte stiahnutý alebo prenesený súbor GGUF na doske. Pokračujte, keď
`sha256sum` zobrazí `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Nasledujúce príkazy nakonfigurujú zostavenie Release pre procesor a zostavia ciele
`llama-cli` a `llama-bench` . Ide o kroky na reprodukciu založené na
pripnutom zdrojovom kóde. Pôvodné vyvolanie zostavenia nebolo dostupné.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Spustenie ukážkového promptu

Pri zostávajúcich príkazoch postupu A používajte rovnaký shell a pracovný adresár.
Ide o ilustračný test funkčnosti pripnutého rozhrania CLI. Zachytené výsledky
pochádzajú z `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Meranie priepustnosti

Prepis benchmarku prispievateľa zaznamenáva
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, kde
`<local GGUF>` označuje cestu k modelu na doske. Spustiteľný príklad nižšie
používa rovnaké voľby s cestami z laboratórneho cvičenia. Testy promptu s 128 tokenmi a generovania so 64 tokenmi
sú samostatné fázy, pričom každá sa spúšťa päťkrát so štyrmi vláknami. [Dokumentácia llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Fáza | Priemerný počet tokenov/za sekundu | Smerodajná odchýlka, počet tokenov/za sekundu |
| --- | ---: | ---: |
| Spracovanie promptu, 128 tokenov | 18.389055 | 0.004735 |
| Generovanie, 64 tokenov | 11.970925 | 0.003726 |

Spustenie uviedlo backend CPU. Každá hodnota predstavuje priemer piatich opakovaní
príslušného testu. Smerodajná odchýlka vyjadruje, ako veľmi sa líšili rýchlosti v piatich opakovaniach.
Tieto fázy benchmarku nezahŕňajú meranie interaktívneho času do prvého tokenu
. [JSON s priepustnosťou](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Meranie pamäte procesu

Samostatné spustenie na doske zaznamenalo jedno opakovanie na fázu a vzorky `VmHWM` .
Opytovacia slučka a interval 0,2 sekundy uvedené nižšie sú rekonštrukciou. Pôvodná
slučka a interval nie sú overené. `VmHWM` je maximálna veľkosť rezidentnej množiny
procesu zaznamenaná doteraz. Linux ju označuje ako `kB` a uvádza v jednotkách
1 024 bajtov (KiB).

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

Najvyššia zaznamenaná vzorka bola **758 624 KiB (740,84 MiB)**. Vzorkovanie sa skončí
po ukončení procesu, preto uveďte maximum, ktoré ste zaznamenali. Na doske
`/usr/bin/time -v` vrátilo v tomto obraze nulovú hodnotu RSS a tento výsledok používa
vzorky `/proc` .
[JSON so spustením merania pamäte](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [Vzorky VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Postup B: Benchmark zabaleného modelu Danube-500M-q8 od NXP

### Kontrola prostredia dodávateľa

Nainštalujte NXP eIQ GenAI Flow a jeho zabalený model Danube-500M-q8 podľa
pokynov dodávateľa pre vaše BSP. NXP poskytuje rovnaký zabalený model INT8 ONNX
pre obe nastavenia. Prepojené verejné vydanie slúži ako referencia nastavenia.
Revízia balíka a kontrolný súčet zašifrovaného modelu z
zaznamenaných spustení nie sú známe. Čerstvá inštalácia nebola pre toto laboratórne cvičenie overená.
[Inštalačná príručka NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Spustite predbežné kontroly z adresára nainštalovaného demonštračného programu. Ak ste
nainštalovali pomocou `./install.sh --venv`, najprv spustite `source ./venv/bin/activate`.
Pri predvolenej systémovej inštalácii spustite kontroly priamo. Ak ste
vybrali verziu Pythonu pomocou `--python`, použite tento interpret na kontrolu
ONNX Runtime.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Prispievateľ uviedol v prostredí dodávateľa obe hodnoty `CPUExecutionProvider` a
`NeutronExecutionProvider` . Pri spustení s Neutronom
použite ONNX Runtime dodaný v BSP a skontrolujte, či sprístupňuje tohto poskytovateľa.
[Riešenie problémov s runtime prostredia NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Spustenie rovnakých otázok s oboma poskytovateľmi

Skontrolujte súbor s otázkami vybraný nastavením `benchmark_questions_file` v prostredí eIQ GenAI
Flow `config.py`. Ak sa nainštalovaný súbor líši, nastavte túto voľbu na lokálnu
kópiu pripnutého súboru pre obe spustenia. Dva zachytené protokoly sa zhodovali s pripnutým
súborom, pokiaľ ide o text a poradie otázok. [Pripnutá sada 20 otázok](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Príkazy spúšťajte samostatne v rovnakom prostredí. `-i keyb` vyberá režim vstupu z klávesnice,
vyberá textový výstup, `--output-mode text` vyberá model a `-m` automaticky spúšťa súbor s otázkami.
`-b` žiada o poskytovateľa Neutron `--use-neutron` pri druhom spustení. Generovanie s rozšíreným vyhľadávaním
a generovaním ((RAG),),
prevod reči na text a prevod textu na reč sú pri oboch spusteniach vypnuté.

Prispievateľ má prepis možností CLI pre obe spustenia vrátane možnosti
`--use-neutron` pre spustenie s Neutronom. Archivované správy potvrdzujú nastavenia
a vybraných poskytovateľov. Riadky shellu nižšie sú príkladmi na reprodukciu
zostavenými z týchto nastavení a zdokumentovanej syntaxe CLI od NXP. [Režim benchmarku NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Voľba NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Každé spustenie vytvorí súhrnný súbor JSON a podrobný protokol. V protokole skontrolujte pole
`Actual ORT Execution Providers` pre `CPUExecutionProvider` v prvom
spustení a `NeutronExecutionProvider` v druhom. Zaznamenané spustenia sa zhodovali aj v počtoch vstupných a generovaných tokenov pri každej otázke.
Počty odpovedí vyjadrujú dokončenie. Kvalita výstupu nebola vyhodnotená.
Kvalita výstupu nebola vyhodnotená.

### Zaznamenané výsledky Danube

Čas do prvého tokenu ((TTFT)) je oneskorenie od spustenia požiadavky LLM po prijatie
prvého vygenerovaného tokenu. Rýchlosť generovania od dodávateľa sa vypočíta vydelením počtu výstupných tokenov časom spracovania po TTFT. Čas spracovania LLM zahŕňa celú
odpoveď vrátane TTFT. Inicializácia je čas potrebný na prípravu LLM pred
spustením otázok. Priemerná systémová pamäť zahŕňa celú dosku vrátane
operačného systému a ďalších spustených procesov.
operačného systému a ďalších spustených procesov.

| Metrika | Nastavenie CPU | Nastavenie Neutron |
| --- | ---: | ---: |
| Dokončené odpovede | 20/20 | 20/20 |
| Priemerný TTFT | 0,37 s | 0,19 s |
| Priemerná rýchlosť generovania | 10,54 tokenu/za sekundu | 14,08 tokenu/za sekundu |
| Priemerný čas spracovania LLM na otázku | 9,37 s | 6,95 s |
| Čas inicializácie LLM | 37,51 s | 221,14 s |
| Priemerná použitá systémová pamäť (MB podľa údajov NXP) | 2,269.86 | 4,118.57 |

Priečinok s výsledkami obsahuje päť súborov skopírovaných z pôvodných záznamov a
jeden odvodený JSON so záznamami pre jednotlivé otázky. Súhrn [CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
a [Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) zachovávajú výstup JSON od dodávateľa. Údaje
vo formáte JSON. Odvodené [údaje pre jednotlivé otázky](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
prepisujú počty vstupných a výstupných tokenov, čas spracovania, rýchlosť generovania
a TTFT z dvoch protokolov v poradí podľa pripnutého súboru otázok.

### Rozsah zachytených dôkazov

Záznamy potvrdzujú poskytovateľov vybraných aplikáciou pri dvoch zaznamenaných behoch.
Archív benchmarku neumožňuje overiť umiestnenie jednotlivých operátorov, nezávislú
aktivitu NPU ani podrobnosti o alokácii pri spustení. Zafixované otázky
a zaznamenaná zostava ONNX Runtime identifikujú úlohu a runtime. Na zopakovanie
presne rovnakej inštalácie je potrebná aj revízia balíka od dodávateľa a
kontrolný súčet šifrovaného modelu.

## Interpretácia výsledkov

- V porovnateľných behoch Danube mala konfigurácia Neutron nižšiu priemernú hodnotu TTFT a vyššiu
  priemernú priepustnosť generovania, no dlhšiu inicializáciu a vyššiu priemernú spotrebu systémovej
  pamäte. Tieto pozorovania pochádzajú z jedného behu pre každú konfiguráciu. Pri plánovaní
  interaktívnej aplikácie zohľadnite náklady na spustenie oddelene od latencie pri jednotlivých otázkach.
- Porovnávajte priepustnosť iba v rámci týchto dvoch konfigurácií Danube. Fázy llama.cpp
  používajú iný model, formát kvantizácie, runtime a pracovnú záťaž.
  Priemerná spotreba pamäte celého systému v Danube a vzorkované maximum procesu v llama.cpp
  tiež merajú odlišné veličiny.

## Voliteľné cvičenie na hostiteľskom počítači: Konvertujte Qwen do Q4_K_M

Tento príklad konverzie vychádzajúci z upstream projektu je určený pre pracovnú stanicu so systémom Linux. Konverzia
nebola pre toto laboratórne cvičenie vykonaná od začiatku do konca. Zachytený benchmark používa
lokálne otestovaný súbor GGUF identifikovaný vyššie uvedeným kontrolným súčtom SHA-256. Pripravte pripnuté váhy Qwen,
nainštalujte závislosti na konverziu a zostavte `llama-quantize` z
pripnutého zdrojového kódu llama.cpp podľa jeho príručky. Príkazy spúšťajte z
adresára zdrojového kódu.
[Pripnuté váhy Qwen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Príručka konverzie pripnutej verzie llama.cpp](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Ak to vyskúšate na svojej doske, použite vlastný kontrolný súčet a merania nového súboru.

[Späť na modul 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->