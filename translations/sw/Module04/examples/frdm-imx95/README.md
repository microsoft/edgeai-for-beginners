# Maabara ya hiari: Endesha modeli za lugha zilizokwantishwa kwenye NXP FRDM-i.MX95

Maabara hii ya hiari hutumia NXP FRDM-i.MX95 kupima uelekezaji wa modeli ndani ya kifaa kilichopachikwa
Linux. Kila njia inafanya kazi kivyake, kwa hivyo unaweza kukamilisha mojawapo.
Matokeo yametokana na vipimo vilivyorekodiwa kwenye ubao halisi. Mifano ya usanidi na uendeshaji katika
mwongozo huu ni maagizo ya kurudia jaribio. Maagizo yote hayajatekelezwa tena
kwenye ubao.

- **Njia A** huunda llama.cpp na kuendesha GGUF ya Qwen2.5-0.5B-Instruct kwenye
  CPU ya ARM64. Utapima uchakataji wa kidokezo, utengenezaji wa maandishi na kumbukumbu ya mchakato.
- **Njia B** huendesha modeli ileile ya ONNX ya Danube-500M-q8 iliyofungashwa na seti ileile ya maswali
  mara mbili katika NXP eIQ GenAI Flow. Utalinganisha mipangilio ya CPU na
  mtoa huduma wa utekelezaji wa Neutron.

Maabara hii iliyochangiwa na jumuiya hutumia [uchaguzi wa quantization na umbizo la modeli](../../01.Introduce.md)
pamoja na [mtiririko wa kujenga na kuendesha wa llama.cpp](../../02.Llamacpp.md) kwenye Linux iliyopachikwa.
Somo la [Olive](../../03.MicrosoftOlive.md) linahusu uboreshaji wa ONNX na uteuzi wa mtoa huduma.
Maabara hii inaanza na modeli ambayo tayari imefungashwa na NXP. Tumia
[somo la usanisi wa mtiririko wa kazi](../../06.workflow-synthesis.md) kuhusisha vipimo
na mahitaji yako ya muda wa kusubiri, upitishaji na kumbukumbu.

![Mizigo miwili ya uelekezaji kwenye FRDM-i.MX95 moja. llama.cpp huendesha Q4_K_M GGUF kwenye CPU ya ARM64. eIQ GenAI Flow huendesha modeli ya ONNX ya q8 iliyofungashwa, huku mtoa huduma wa utekelezaji akiwa CPU au Neutron.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Mahitaji ya awali ya ubao na usanidi uliorekodiwa

Anza na FRDM-i.MX95 inayotumia NXP Linux na inayoweza kufikiwa kupitia ganda la amri.
Tumia mwongozo wa NXP wa FRDM-IMX95 kusakinisha au kuwasha kifurushi cha usaidizi wa ubao (BSP) kwenye
ubao mpya. Njia A inahitaji mkusanyaji wa C wa AArch64/C++ na CMake kwenye ubao.
Kumbukumbu ya chanzo na modeli zinaweza kupakuliwa kwenye kituo cha kazi cha Linux na
kuhamishiwa kwenye ubao. [Mwongozo wa kuanza kutumia NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Sifa | Usanidi kutoka kwenye madokezo ya ubao ya mchangiaji na rekodi za kipimo cha utendaji |
| --- | --- |
| Ubao | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Usambazaji wa Linux | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM na swap zinazoonekana kwa Linux | RAM ya GiB 7.5, hakuna swap |
| Kitenga Kumbukumbu Inayofuatana (CMA) | `CmaTotal: 5177344 kB` kama inavyoonyeshwa na Linux |
| Kifaa cha Neutron na programu dhibiti | `/dev/neutron0` vipo, programu dhibiti `3.2.1-0X0bcd547b` |
| Muda wa Kuendesha wa ONNX wa Muuzaji | 1.24.3, commit ya build `2412fcb81` |

Tumia ukaguzi huu wa kusoma pekee kulinganisha ubao wako na usanidi uliorekodiwa:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Mahitaji ya awali ya Neutron

NXP inaandika kuwa Neutron hutumia LLM kwenye i.MX95 B0 yenye BSP inayooana,
mti wa vifaa unaowezeshwa na Neutron, ONNX Runtime ya BSP na CMA iliyopanuliwa.
DTB na mipangilio halisi ya U-Boot iliyotumika katika majaribio yaliyorekodiwa haijulikani.
`imx95-15x15-frdm-neutron.dtb` ni lengo katika chanzo cha kernel ya NXP kinacholingana.
Jina la lengo pekee haliwezi kubainisha ubao ulianzisha nini. Fuata
maagizo ya BSP ya ubao wako ikiwa picha ya sasa inahitaji Neutron iwashwe.
Mizigo ya CPU inaweza kuendeshwa bila kutegemea Neutron.
[Utatuzi wa matatizo ya NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Lengo la DTB la kernel ya NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Njia A: Endesha Qwen2.5-0.5B-Instruct kwa kutumia llama.cpp

### Pakua chanzo na modeli

Kipimo cha ubao kilitumia kumbukumbu ya Git ya llama.cpp ya commit
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Faili ya programu iliyorekodiwa inaonyesha
`build_commit: "unknown"` kwa sababu kumbukumbu hiyo haina historia ya Git. Kumbukumbu ya chanzo iliyorekodiwa
ina SHA-256 ya
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Kumbukumbu
iliyoundwa upya kwa toleo tofauti la Git au la ukandamizaji inaweza kuwa na heshi ya faili
tofauti. [Chanzo maalumu cha llama.cpp](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Toleo jipya zaidi la [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
linaandika bendera za maabara `llama-cli` hizo (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) na `llama-bench` bendera (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) hizo katika marejeo yake ya
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
na [kipimo cha utendaji](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
, lakini halikujaribiwa kwenye ubao na matokeo yake yanaweza kutofautiana.

Modeli ndogo iliyorekebishwa kwa maagizo hupunguza mahitaji ya diski na RAM kwa
zoezi la CPU. Q4_K_M hutumia quantization ya biti 4 kwa uzani mwingi na usahihi wa juu zaidi
kwa tenzori zilizochaguliwa. GGUF ina ukubwa wa baiti 491,400,032. Kipimo cha utendaji
kinaonyesha vigezo 630,167,424 na `model_size` ya baiti 485,452,288
, inayohesabu data ya tenzori. Ukubwa wa faili na kumbukumbu ya mchakato huhesabu
vitu tofauti, ikiwa ni pamoja na metadata ya modeli kwenye diski na mgao wa rasilimali wa wakati wa utekelezaji ndani ya
kumbukumbu.

GGUF iliyojaribiwa ndani ya kifaa imetambuliwa kwa SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Upakuaji wa Qwen uliowekwa maalumu unachapisha SHA-256 na idadi ya baiti zinazofanana. Chanzo
cha awali cha msambazaji na njia ya upakuaji wa nakala ya ubao bado havijathibitishwa.
[Metadata ya faili ya Qwen iliyowekwa maalumu](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Amri hizi za kupata faili zinaunda upya kumbukumbu ya chanzo na kupakua modeli inayolingana na
checksum. Zitekeleze kwenye kituo cha kazi cha Linux, kisha nakili
`llama-source.tar.gz` na GGUF kwenye `$HOME/imx95-lab` kwenye ubao.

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

### Thibitisha modeli na ujenge llama.cpp

Kwenye ubao, thibitisha GGUF iliyopakuliwa au kuhamishwa. Endelea mara tu
`sha256sum` itakapoonyesha `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Amri zilizo hapa chini husanidi build ya Release kwa CPU na kujenga malengo ya
`llama-cli` na `llama-bench` . Hizi ni hatua za kurudia jaribio zinazotegemea
chanzo kilichowekwa maalumu. Amri ya awali ya build haikupatikana.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Endesha kidokezo cha mfano

Tumia ganda la amri na saraka ileile ya kazi kwa amri zilizosalia za Njia A.
Huu ni jaribio la mfano la kuthibitisha utendaji wa CLI iliyowekwa maalumu. Matokeo yaliyorekodiwa
yanatokana na `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Pima upitishaji

Nakala ya kipimo cha utendaji ya mchangiaji inaandika
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, ambapo
`<local GGUF>` inawakilisha njia ya modeli kwenye ubao. Mfano unaoweza kuendeshwa hapa chini
hutumia chaguo hizohizo pamoja na njia za maabara. Majaribio ya kidokezo cha tokeni 128 na ya
utengenezaji wa tokeni 64 ni awamu tofauti, kila moja ikiendeshwa mara tano kwa nyuzi nne. [Nyaraka za llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Awamu | Wastani wa tokeni/s | Mkengeuko wa kawaida, tokeni/s |
| --- | ---: | ---: |
| Uchakataji wa kidokezo, tokeni 128 | 18.389055 | 0.004735 |
| Utengenezaji, tokeni 64 | 11.970925 | 0.003726 |

Uendeshaji uliripoti backend ya CPU. Kila thamani ni wastani wa marudio matano
ya jaribio lake. Mkengeuko wa kawaida unaeleza kiasi cha tofauti kati ya viwango vitano.
Awamu hizi za kipimo cha utendaji hazijumuishi kipimo shirikishi cha muda hadi tokeni ya kwanza
. [JSON ya upitishaji](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Pima kumbukumbu ya mchakato

Uendeshaji tofauti kwenye ubao ulirekodi marudio moja kwa kila awamu na `VmHWM` sampuli.
Kitanzi cha upigaji kura na muda wa sekunde 0.2 hapa chini ni ujenzi upya. Kitanzi na muda
wa awali havijathibitishwa. `VmHWM` ni ukubwa wa juu zaidi wa seti ya kumbukumbu ya mkazi wa mchakato
hadi wakati huo. Linux huiita `kB` na huiripoti kwa vipimo vya
baiti 1,024 (KiB).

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

Sampuli ya juu zaidi iliyorekodiwa ilikuwa **KiB 758,624 (MiB 740.84)**. Sampuli huchukuliwa
hadi mchakato utakapoisha, kwa hivyo ripoti kiwango cha juu ulichokiona. Kwenye picha hii ya mfumo ya ubao,
`/usr/bin/time -v` ilirudisha sifuri kwa RSS, na matokeo haya yanatumia
sampuli za `/proc` .
[JSON ya kipimo cha kumbukumbu](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [Sampuli za VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Njia B: Pima modeli ya Danube-500M-q8 iliyofungashwa ya NXP

### Angalia mazingira ya muuzaji

Sakinisha NXP eIQ GenAI Flow na modeli yake ya Danube-500M-q8 iliyofungashwa kwa kutumia
maagizo ya muuzaji kwa BSP yako. NXP hutoa modeli ileile ya ONNX ya INT8 iliyofungashwa
kwa mipangilio yote miwili. Toleo la umma lililounganishwa ni rejeleo la usanidi.
Toleo la kifurushi na checksum ya modeli iliyosimbwa kwa njia fiche kutoka kwenye
majaribio yaliyorekodiwa havijulikani. Usakinishaji mpya haukuthibitishwa kwa maabara hii.
[Mwongozo wa usakinishaji wa NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Endesha ukaguzi wa awali kutoka kwenye saraka ya demonstrator iliyosakinishwa. Ikiwa
ulisakinisha kwa kutumia `./install.sh --venv`, endesha kwanza `source ./venv/bin/activate`.
Kwa usakinishaji chaguomsingi wa mfumo mzima, endesha ukaguzi moja kwa moja. Ikiwa
ulichagua toleo la Python kwa kutumia `--python`, tumia mkalimani huyo kwa ukaguzi wa
ONNX Runtime.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Mchangiaji aliripoti zote mbili, `CPUExecutionProvider` na
`NeutronExecutionProvider` katika mazingira ya muuzaji. Kwa jaribio la Neutron,
tumia ONNX Runtime iliyotolewa na BSP na uhakikishe kuwa inaonyesha mtoa huduma huyo.
[Utatuzi wa matatizo ya NXP runtime](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Endesha maswali yale yale kwa kutumia watoa huduma wote wawili

Angalia faili ya maswali iliyochaguliwa na `benchmark_questions_file` katika eIQ GenAI
Flow ya `config.py`. Ikiwa faili iliyosakinishwa ni tofauti, elekeza mpangilio huo kwenye nakala ya faili maalumu iliyo kwenye kifaa
kwa majaribio yote mawili. Kumbukumbu mbili zilizorekodiwa zililingana na faili maalumu
kwa maandishi ya maswali na mpangilio wake. [Seti ya maswali 20 iliyowekwa maalumu](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Endesha amri hizo kando katika mazingira yale yale. `-i keyb` huchagua hali ya
uingizaji wa kibodi, `--output-mode text` huchagua matokeo ya maandishi, `-m` huchagua modeli, na
`-b` huendesha faili ya maswali kiotomatiki. `--use-neutron` huomba mtoa huduma wa Neutron
kwa jaribio la pili. Uzalishaji ulioboreshwa kwa urejeshaji (RAG),
, hotuba-kuwa-maandishi na maandishi-kuwa-hotuba vimezimwa katika majaribio yote mawili.

Mchangiaji ana nakala ya chaguo za CLI kwa majaribio yote mawili, ikiwa ni pamoja na
`--use-neutron` kwa jaribio la Neutron. Ripoti zilizohifadhiwa zinathibitisha mipangilio
na watoa huduma waliochaguliwa. Mistari ya ganda la amri hapa chini ni mifano ya kurudia jaribio
iliyokusanywa kutokana na mipangilio hiyo na sintaksia ya CLI iliyoandikwa na NXP. [Hali ya kipimo cha utendaji ya NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Chaguo la NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Kila jaribio hutengeneza JSON ya muhtasari na kumbukumbu ya kina. Angalia sehemu ya
`Actual ORT Execution Providers` kwenye kumbukumbu kwa `CPUExecutionProvider` jaribio la kwanza
na `NeutronExecutionProvider` katika la pili. Majaribio yaliyorekodiwa pia yalilingana
katika idadi ya tokeni za ingizo na zilizotengenezwa kwa kila swali. Idadi ya majibu hupima
ukamilishaji. Ubora wa matokeo bado haujatathminiwa.

### Matokeo ya Danube yaliyorekodiwa

Muda hadi tokeni ya kwanza (TTFT) ni ucheleweshaji kuanzia kuanzisha ombi la LLM hadi kupokea
tokeni ya kwanza iliyotengenezwa. Kiwango cha utengenezaji cha muuzaji hugawanya idadi ya tokeni za matokeo
kwa muda wa uchakataji baada ya TTFT. Muda wa uchakataji wa LLM unajumuisha jibu lote,
ikiwemo TTFT. Muda wa uanzishaji ni muda wa kuandaa LLM kabla ya maswali
kuendeshwa. Wastani wa kumbukumbu ya mfumo unajumuisha ubao mzima, pamoja na
mfumo wa uendeshaji na michakato mingine inayoendeshwa.

| Kipimo | Mpangilio wa CPU | Mpangilio wa Neutron |
| --- | ---: | ---: |
| Majibu yaliyokamilika | 20/20 | 20/20 |
| Wastani wa TTFT | sekunde 0.37 | sekunde 0.19 |
| Wastani wa kiwango cha utengenezaji | tokeni 10.54/s | tokeni 14.08/s |
| Wastani wa muda wa uchakataji wa LLM kwa kila swali | sekunde 9.37 | sekunde 6.95 |
| Muda wa uanzishaji wa LLM | sekunde 37.51 | sekunde 221.14 |
| Wastani wa kumbukumbu ya mfumo iliyotumika (MB kama ilivyoripotiwa na NXP) | 2,269.86 | 4,118.57 |

Folda ya matokeo ina faili tano zilizonakiliwa kutoka kwenye vipimo vya awali na
JSON moja ya kila swali iliyotokana na data hizo. Muhtasari wa [CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
na [Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) unahifadhi matokeo ya JSON ya muuzaji. Data
ya JSON. Data ya [kila swali iliyotokana na data hizo](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
hunakili idadi ya tokeni za ingizo na matokeo, muda wa uchakataji, kiwango cha utengenezaji
na TTFT kutoka kwenye kumbukumbu hizo mbili, kwa mpangilio wa faili ya maswali maalumu.

### Wigo wa ushahidi uliorekodiwa

Kumbukumbu zinathibitisha watoa huduma waliochaguliwa na programu kwa ajili ya majaribio mawili yaliyorekodiwa.
Kumbukumbu ya kipimo cha utendaji haithibitishi uwekaji wa kila opereta, shughuli huru za
NPU, wala maelezo ya ugawaji wa kumbukumbu wakati wa uanzishaji. Maswali yaliyobandikwa
na muundo wa ONNX Runtime uliorekodiwa hutambua mzigo wa kazi na mazingira ya utekelezaji. Kurudia
usakinishaji huo huo kunahitaji pia toleo la kifurushi cha muuzaji na
checksum ya modeli iliyosimbwa kwa njia fiche.

## Tafsiri matokeo

- Katika majaribio ya Danube yaliyolinganishwa, mpangilio wa Neutron ulikuwa na wastani mdogo wa TTFT na kasi ya juu zaidi ya wastani ya uzalishaji,
  huku muda wa uanzishaji ukiwa mrefu zaidi na matumizi ya wastani ya kumbukumbu ya mfumo yakiwa juu zaidi. Uchunguzi huu unatokana
  na jaribio moja kwa kila mpangilio. Zingatia gharama ya uanzishaji
  kando na muda wa kusubiri kwa kila swali unapopanga programu shirikishi.
- Linganisha kasi ya uzalishaji ndani ya mipangilio hiyo miwili ya Danube pekee. Awamu za llama.cpp
  hutumia modeli, muundo wa quantization, mazingira ya utekelezaji, na mzigo wa kazi tofauti.
  Wastani wa kumbukumbu ya mfumo mzima wa Danube na kilele cha mchakato cha llama.cpp kilichopimwa kwa sampuli pia
  hupima vitu tofauti.

## Zoezi la hiari la kompyuta mwenyeji: Geuza Qwen kuwa Q4_K_M

Mfano huu wa ubadilishaji unaotegemea upstream ni wa kituo cha kazi cha Linux. Ubadilishaji
haukuendeshwa kutoka mwanzo hadi mwisho kwa maabara hii. Kipimo cha utendaji kilichorekodiwa kinatumia
GGUF iliyojaribiwa ndani, iliyotambuliwa kwa SHA-256 hapo juu. Andaa uzani wa Qwen uliobandikwa,
sakinisha vitegemezi vya ubadilishaji, na ujenge `llama-quantize` kutoka kwa
chanzo cha llama.cpp kilichobandikwa ukitumia mwongozo wake. Tekeleza amri kutoka
kwenye checkout ya chanzo.
[Uzani wa Qwen uliobandikwa](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Mwongozo wa ubadilishaji wa llama.cpp uliobandikwa](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Tumia checksum na vipimo vya utendaji vya faili mpya yenyewe ukiijaribu kwenye bodi yako.

[Rudi kwenye Moduli 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->