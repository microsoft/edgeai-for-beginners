# Opsyonal na lab: Magpatakbo ng mga quantized language model sa NXP FRDM-i.MX95

Ginagamit ng opsyonal na lab na ito ang NXP FRDM-i.MX95 upang sukatin ang lokal na inference sa naka-embed na
Linux. Gumagana nang magkahiwalay ang bawat landas, kaya maaari mong kumpletuhin ang alinman sa mga ito.
Mula sa mga pagkuha ng datos sa pisikal na board ang mga resulta. Mga tagubilin sa muling paggawa ang setup at mga halimbawa ng pagpapatakbo sa
gabay na ito. Hindi pa muling naisagawa sa board ang kumpletong mga tagubilin.
ang mga ito.

- **Landas A** ang nagbu-build ng llama.cpp at nagpapatakbo ng Qwen2.5-0.5B-Instruct GGUF sa ARM64
  CPU. Susukatin mo ang pagproseso ng prompt, pagbuo ng teksto, at memorya ng proseso.
- **Landas B** ang nagpapatakbo nang dalawang beses sa parehong naka-package na Danube-500M-q8 ONNX model at hanay ng mga tanong
  sa NXP eIQ GenAI Flow. Ihahambing mo ang mga setting ng CPU at Neutron
  execution provider.

Iniaangkop ng lab na ito, na ambag ng komunidad, ang [mga pagpili ng quantization at format ng modelo](../../01.Introduce.md)
at ang [workflow ng pagbuo at pagpapatakbo ng llama.cpp](../../02.Llamacpp.md) sa naka-embed na Linux.
Tinutukoy ng [aralin tungkol sa Olive](../../03.MicrosoftOlive.md) ang ONNX optimization at pagpili ng provider. Nagsisimula ang lab na ito sa isang modelong naka-package na ng NXP. Gamitin ang
aralin tungkol sa sintesis ng workflow
[upang maiugnay ang mga sukat](../../06.workflow-synthesis.md) sa sarili mong mga kinakailangan sa latency, throughput, at memorya.
sa sarili mong mga kinakailangan sa latency, throughput, at memorya.

![Dalawang inference workload sa iisang FRDM-i.MX95. Nagpapatakbo ang llama.cpp ng Q4_K_M GGUF sa ARM64 CPU. Nagpapatakbo ang eIQ GenAI Flow ng naka-package na q8 ONNX model, gamit ang CPU o Neutron execution provider.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Mga kailangan sa board at naitalang setup

Magsimula sa FRDM-i.MX95 na nagpapatakbo ng NXP Linux at naa-access sa pamamagitan ng shell.
Gamitin ang gabay ng NXP para sa FRDM-IMX95 upang mag-install o mag-boot ng board support package ((BSP)) sa
malinis na board. Kailangan ng Landas A ng AArch64 C/C++ compiler at CMake sa board.
Maaaring i-download ang source archive at modelo sa Linux workstation at
ilipat sa board. [Gabay sa pagsisimula sa NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Katangian | Konpigurasyon mula sa mga tala ng board at benchmark record ng nag-ambag |
| --- | --- |
| Board | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Pamamahagi ng Linux | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM at swap na nakikita ng Linux | 7.5 GiB RAM, walang swap |
| Contiguous Memory Allocator ((CMA)) | `CmaTotal: 5177344 kB` ayon sa ipinapakita ng Linux |
| Neutron device at firmware | `/dev/neutron0` naroroon, firmware `3.2.1-0X0bcd547b` |
| Vendor ONNX Runtime | 1.24.3, commit ng build `2412fcb81` |

Gamitin ang mga read-only na pagsusuring ito upang ihambing ang board mo sa naitalang setup:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Mga kailangan para sa Neutron

Nagdodokumento ang NXP ng suporta sa Neutron LLM para sa i.MX95 B0 na may katugmang BSP,
device tree na pinagana ang Neutron, ONNX Runtime ng BSP, at pinalawak na CMA.
Hindi alam ang eksaktong DTB at mga setting ng U-Boot na ginamit sa mga naitalang pagpapatakbo.
`imx95-15x15-frdm-neutron.dtb` ay target sa katugmang source ng NXP kernel.
Hindi matutukoy sa pangalan lang ng target kung ano ang na-boot ng board. Sundin ang
mga tagubilin ng BSP para sa board mo kung kailangang paganahin ang Neutron sa kasalukuyang image.
Maaaring patakbuhin nang hiwalay sa Neutron ang mga CPU workload.
[Pag-troubleshoot ng NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Target ng NXP kernel DTB](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Landas A: Patakbuhin ang Qwen2.5-0.5B-Instruct gamit ang llama.cpp

### I-download ang source at modelo

Gumamit ang benchmark ng board ng Git archive ng llama.cpp commit
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Iniulat ng nakuhang binary ang
`build_commit: "unknown"` dahil walang Git history ang archive. Ang naitalang
source archive ay may SHA-256 na
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Maaaring magkaiba ang file
hash ng archive na muling ginawa gamit ang ibang bersyon ng Git o compression.
hash. [Nakatakdang bersyon ng llama.cpp source](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Ang mas bagong [llama.cpp v1.1.1 release](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
ay nagdodokumento ng mga `llama-cli` flag (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) at `llama-bench` flag (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) ng lab sa mga sanggunian nito para sa
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
at [benchmark](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
, ngunit hindi ito sinubukan sa board at maaaring magkaiba ang mga resulta nito.

Pinananatiling katamtaman ng maliit na modelong nakatutok sa mga tagubilin ang mga kinakailangan sa disk at RAM para sa
pagsasanay sa CPU. Q4_K_M gumagamit ng 4-bit quantization para sa maraming weight at mas mataas na
precision para sa mga piling tensor. 491,400,032 byte ang laki ng GGUF. Iniulat ng benchmark ang
630,167,424 parameter at `model_size` na may sukat na 485,452,288
byte, na binibilang ang datos ng tensor. Magkaibang bagay ang kinakatawan ng laki ng file at memorya ng proseso, kabilang ang metadata ng modelo sa disk at mga alokasyon sa runtime sa
memorya.
memorya.

Tinutukoy ang lokal na sinubok na GGUF sa pamamagitan ng SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Inilalathala ng nakatakdang Qwen download ang parehong SHA-256 at bilang ng byte. Hindi pa nabeberipika ang
orihinal na distributor at paraan ng pag-download para sa kopya ng board.
[Metadata ng nakatakdang Qwen file](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Muling ginagawa ng mga command na ito ang source archive at dina-download ang modelong
tugma ang checksum. Patakbuhin ang mga ito sa Linux workstation, pagkatapos ay kopyahin ang
`llama-source.tar.gz` at ang GGUF papunta sa `$HOME/imx95-lab` board.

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

### Beripikahin ang modelo at i-build ang llama.cpp

Sa board, beripikahin ang na-download o nailipat na GGUF. Magpatuloy kapag
`sha256sum` iniulat nito ang `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Kinokonpigura ng mga command sa ibaba ang Release build para sa CPU at bina-build ang mga
`llama-cli` at `llama-bench` target. Mga hakbang ito para sa muling paggawa batay sa
nakatakdang source. Hindi makuha ang orihinal na command ng build.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Magpatakbo ng halimbawang prompt

Gamitin ang parehong shell at working directory para sa natitirang mga command ng Landas A.
Ilustratibong smoke test ito para sa nakatakdang CLI. Ang mga nakuhang resulta
ay mula sa `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Sukatin ang throughput

Nakatala sa benchmark transcript ng nag-ambag ang
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, kung saan ang
`<local GGUF>` ay tumutukoy sa path ng modelo sa board. Ginagamit ng mapapatakbong halimbawa sa ibaba
ang parehong mga opsyon at path ng lab. Magkahiwalay na yugto ang mga pagsubok gamit ang 128-token na prompt at 64-token na
pagbuo; limang beses pinatakbo ang bawat isa gamit ang apat na thread. [Dokumentasyon ng llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Yugto | Karaniwang bilang ng token//s | Karaniwang paglihis, token//s |
| --- | ---: | ---: |
| Pagproseso ng prompt, 128 token | 18.389055 | 0.004735 |
| Pagbuo, 64 token | 11.970925 | 0.003726 |

Iniulat ng pagpapatakbo ang CPU backend. Bawat halaga ay ang karaniwan sa limang pag-uulit
ng sarili nitong pagsubok. Inilalarawan ng karaniwang paglihis kung gaano nag-iba ang bilis sa limang pagsubok.
Hindi kasama sa mga yugtong ito ng benchmark ang sukat ng interactive na oras bago ang unang token
. [Throughput JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Sukatin ang memorya ng proseso

Nagtala ang hiwalay na pagpapatakbo sa board ng tig-isang pag-uulit bawat yugto at `VmHWM` mga sample.
Muling binuo ang polling loop at 0.2 segundong pagitan sa ibaba. Hindi beripikado ang
orihinal na loop at pagitan. `VmHWM` ang pinakamataas na
resident set size ng proseso hanggang sa puntong iyon. Tinatawag ito ng Linux na `kB` at iniuulat sa yunit na
1,024 byte (KiB).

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

Ang pinakamataas na naitalang sample ay **758,624 KiB (740.84 MiB)**. Tinatapos ang sampling
kapag lumabas na ang proseso, kaya iulat ang pinakamataas na nasukat mo. Nagbalik ng zero ang
`/usr/bin/time -v` para sa RSS sa board na ito, at ginagamit sa resultang ito ang
mga `/proc` sample.
[Memory run JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [Mga VmHWM sample](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Landas B: I-benchmark ang naka-package na Danube-500M-q8 model ng NXP

### Suriin ang kapaligiran ng vendor

I-install ang NXP eIQ GenAI Flow at ang naka-package nitong Danube-500M-q8 model gamit ang
mga tagubilin ng vendor para sa BSP mo. Ibinibigay ng NXP ang parehong naka-package na INT8 ONNX
model para sa dalawang setting. Sanggunian sa setup ang naka-link na pampublikong release.
Hindi alam ang rebisyon ng package at naka-encrypt na checksum ng modelo mula sa
mga naitalang pagpapatakbo. Hindi nabeberipika para sa lab na ito ang bagong pag-install.
[Gabay sa pag-install ng NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Patakbuhin ang mga paunang pagsusuri mula sa naka-install na direktoryo ng demonstrator. Kung
nag-install ka gamit ang `./install.sh --venv`, patakbuhin muna ang `source ./venv/bin/activate`.
Para sa default na system-wide na pag-install, direktang patakbuhin ang mga pagsusuri. Kung
pumili ka ng bersyon ng Python gamit ang `--python`, gamitin ang interpreter na iyon para sa pagsusuri ng
ONNX Runtime.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Iniulat ng nag-ambag ang parehong `CPUExecutionProvider` at
`NeutronExecutionProvider` sa kapaligiran ng vendor. Para sa pagpapatakbo sa Neutron,
gamitin ang ONNX Runtime na ibinigay ng BSP at tiyaking inilalantad nito ang provider.
[Pag-troubleshoot ng NXP runtime](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Patakbuhin ang parehong mga tanong gamit ang dalawang provider

Suriin ang file ng mga tanong na pinili ng `benchmark_questions_file` sa eIQ GenAI
Flow na `config.py`. Kung iba ang naka-install na file, ituro ang setting na iyon sa lokal na
kopya ng nakatakdang file para sa dalawang pagpapatakbo. Magkatugma ang dalawang nakuhang log sa nakatakdang
file pagdating sa teksto at pagkakasunod-sunod ng mga tanong. [Nakatakdang hanay ng 20 tanong](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Patakbuhin nang magkahiwalay ang mga command sa parehong kapaligiran. `-i keyb` pinipili ang mode ng
pag-input mula sa keyboard, `--output-mode text` pinipili ang text output, `-m` pinipili ang modelo, at
`-b` awtomatikong pinapatakbo ang file ng mga tanong. `--use-neutron` humihiling ng Neutron
provider para sa ikalawang pagpapatakbo. Naka-off ang retrieval-augmented generation ((RAG),),
speech-to-text, at text-to-speech sa parehong pagpapatakbo.

May transcript ang nag-ambag ng mga opsyon sa CLI para sa dalawang pagpapatakbo, kabilang ang
`--use-neutron` para sa pagpapatakbo sa Neutron. Kinukumpirma ng mga naka-arkibong ulat ang mga setting
at piniling provider. Mga halimbawang command para sa muling paggawa ang mga linya ng shell sa ibaba,
na binuo mula sa mga setting na iyon at sa dokumentadong CLI syntax ng NXP. [NXP benchmark mode](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Opsyon ng NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Gumagawa ang bawat pagpapatakbo ng buod na JSON at detalyadong log. Suriin ang field na
`Actual ORT Execution Providers` ng log para sa `CPUExecutionProvider` sa unang
pagpapatakbo at `NeutronExecutionProvider` sa ikalawa. Magkatugma rin ang mga naitalang pagpapatakbo sa
mga bilang ng input at nabuong token para sa bawat tanong. Sinusukat ng mga bilang ng tugon ang pagkumpleto.
Hindi pa nasusuri ang kalidad ng output.

### Mga naitalang resulta ng Danube

Oras bago ang unang token ((TTFT)) ang tagal mula nang magsimula ang isang kahilingan sa LLM hanggang sa matanggap
ang unang nabuong token. Hinahati ng generation rate ng vendor ang bilang ng output token sa
oras ng pagproseso pagkatapos ng TTFT. Saklaw ng oras ng pagproseso ng LLM ang buong tugon, kasama ang TTFT. Ang oras ng pagsisimula ay ang panahong kailangan upang ihanda ang LLM bago
patakbuhin ang mga tanong. Saklaw ng karaniwang memorya ng system ang buong board, kabilang ang
operating system at iba pang tumatakbong proseso.
proseso.

| Sukat | Setting ng CPU | Setting ng Neutron |
| --- | ---: | ---: |
| Mga nakumpletong tugon | 20/20 | 20/20 |
| Karaniwang TTFT | 0.37 s | 0.19 s |
| Karaniwang generation rate | 10.54 token//s | 14.08 token//s |
| Karaniwang oras ng pagproseso ng LLM bawat tanong | 9.37 s | 6.95 s |
| Oras ng pagsisimula ng LLM | 37.51 s | 221.14 s |
| Karaniwang nagamit na memorya ng system (MB ayon sa iniulat ng NXP) | 2,269.86 | 4,118.57 |

Naglalaman ang folder ng mga resulta ng limang file na kinopya mula sa orihinal na mga nakuhang datos at
isang JSON na hinango para sa bawat tanong. Pinananatili ng [buod ng CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
at [buod ng Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) ang
JSON output ng vendor. Itinatala ng [datos na hinango para sa bawat tanong](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
ang mga bilang ng input at output token, oras ng pagproseso, generation rate,
at TTFT ayon sa pagkakasunod-sunod ng nakatakdang file ng mga tanong.

### Saklaw ng nakuhang ebidensya

Kinukumpirma ng mga log ang mga provider na pinili ng application para sa dalawang naitalang run.
Hindi napapatunayan ng benchmark archive ang pagkakalagay ng bawat operator, independiyenteng
aktibidad ng NPU, at mga detalye ng paglalaan sa startup. Tinutukoy ng mga naka-pin na tanong
at ng naitalang build ng ONNX Runtime ang workload at runtime. Nangangailangan din ang pag-uulit
ng eksaktong pag-install ng rebisyon ng package ng vendor at
naka-encrypt na checksum ng modelo.

## Pagbibigay-kahulugan sa mga resulta

- Sa magkatugmang Danube run, mas mababa ang mean TTFT at mas mataas ang mean generation throughput sa setting ng Neutron,
  ngunit mas mahaba ang initialization at mas mataas ang mean na paggamit ng system
  memory. Isang run lang bawat setting ang pinagmulan ng mga obserbasyong ito. Isaalang-alang nang hiwalay ang gastos sa startup
  sa latency bawat tanong kapag nagpaplano ng interactive na app.
- Panatilihin ang mga paghahambing ng throughput sa loob ng dalawang setting ng Danube na iyon. Iba ang
  mga phase ng llama.cpp dahil gumagamit ang mga ito ng ibang modelo, format ng quantization, runtime, at workload.
  Magkaiba rin ang sinusukat ng system-wide average memory ng Danube at ng nasampol na process peak ng llama.cpp
  na memory.

## Opsyonal na pagsasanay sa host: I-convert ang Qwen sa Q4_K_M

Ang halimbawang conversion na ito na batay sa upstream ay para sa Linux workstation. Hindi
isinagawa ang conversion hanggang dulo para sa lab na ito. Ginagamit ng nakuhang benchmark ang
lokal na sinubok na GGUF na tinukoy ng SHA-256 sa itaas. Ihanda ang naka-pin na mga weight ng Qwen,
i-install ang mga dependency sa conversion, at buuin `llama-quantize` mula sa
naka-pin na source ng llama.cpp gamit ang gabay nito. Patakbuhin ang mga command mula sa
checkout ng source.
[Naka-pin na mga weight ng Qwen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Naka-pin na gabay sa conversion ng llama.cpp](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Gamitin ang sariling checksum at mga sukat ng bagong file kung susubukan mo ito sa board mo.

[Bumalik sa Module 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->