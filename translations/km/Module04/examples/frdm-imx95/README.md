# មន្ទីរពិសោធន៍ជាជម្រើស៖ ដំណើរការម៉ូដែលភាសាបរិមាណលើ NXP FRDM-i.MX95

មន្ទីរពិសោធន៍ជាជម្រើសនេះប្រើ NXP FRDM-i.MX95 ដើម្បីវាស់ការសន្និដ្ឋានក្នុងមូលដ្ឋានលើប្រព័ន្ធបង្កប់
Linux។ វិធីនីមួយៗដំណើរការដោយឡែកពីគ្នា ដូច្នេះអ្នកអាចបញ្ចប់តែមួយក៏បាន។
លទ្ធផលបានមកពីការកត់ត្រាលើបន្ទះរូបវន្ត។ ការរៀបចំ និងឧទាហរណ៍ដំណើរការក្នុង
មគ្គុទ្ទេសក៍នេះជាការណែនាំសម្រាប់ធ្វើឡើងវិញ។ សេចក្ដីណែនាំពេញលេញមិនទាន់ត្រូវបាន
អនុវត្តឡើងវិញលើបន្ទះនៅឡើយទេ។

- **វិធី A** បង្កើត llama.cpp ហើយដំណើរការ Qwen2.5-0.5B-Instruct GGUF លើ ARM64
  CPU។ អ្នកនឹងវាស់ដំណើរការបញ្ចូលប្រអប់បញ្ចូល ការបង្កើតអត្ថបទ និងអង្គចងចាំរបស់ដំណើរការ។
- **វិធី B** ដំណើរការម៉ូដែល ONNX Danube-500M-q8 ដែលបានវេចខ្ចប់ដូចគ្នា និងសំណុំសំណួរ
  ពីរដងក្នុង NXP eIQ GenAI Flow។ អ្នកនឹងប្រៀបធៀប CPU និង Neutron
  ការកំណត់ execution-provider។

មន្ទីរពិសោធន៍ដែលសហគមន៍បានចូលរួមបង្កើតនេះ អនុវត្ត [ជម្រើសបរិមាណកម្ម និងទម្រង់ម៉ូដែល](../../01.Introduce.md)
និង [លំហូរការបង្កើត និងដំណើរការ llama.cpp](../../02.Llamacpp.md) លើ Linux សម្រាប់ប្រព័ន្ធបង្កប់។
មេរៀន [Olive](../../03.MicrosoftOlive.md) ពិភាក្សាអំពីការបង្កើនប្រសិទ្ធភាព ONNX និងការជ្រើសរើស provider។
មន្ទីរពិសោធន៍នេះចាប់ផ្ដើមពីម៉ូដែលដែល NXP បានវេចខ្ចប់រួចជាស្រេច។ ប្រើ
[មេរៀនសំយោគលំហូរការងារ](../../06.workflow-synthesis.md) ដើម្បីភ្ជាប់ការវាស់វែង
ទៅនឹងតម្រូវការរបស់អ្នកផ្ទាល់ចំពោះ latency, throughput និងអង្គចងចាំ។

![បន្ទុកការសន្និដ្ឋានពីរលើ FRDM-i.MX95 មួយ។ llama.cpp ដំណើរការ Q4_K_M GGUF លើ ARM64 CPU។ eIQ GenAI Flow ដំណើរការម៉ូដែល ONNX q8 ដែលបានវេចខ្ចប់ ដោយជ្រើសរើស execution provider ជា CPU ឬ Neutron។](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## តម្រូវការជាមុនរបស់បន្ទះ និងការរៀបចំដែលបានកត់ត្រា

ចាប់ផ្ដើមដោយ FRDM-i.MX95 ដែលដំណើរការ NXP Linux និងអាចចូលប្រើតាម shell។
ប្រើមគ្គុទ្ទេសក៍ FRDM-IMX95 របស់ NXP ដើម្បីដំឡើង ឬចាប់ផ្ដើម board support package (BSP) លើ
បន្ទះថ្មី។ វិធី A ត្រូវការ AArch64 C/C++ compiler និង CMake លើបន្ទះ។
អាចទាញយក source archive និងម៉ូដែលលើ Linux workstation ហើយ
ផ្ទេរទៅបន្ទះ។ [មគ្គុទ្ទេសក៍ចាប់ផ្ដើមប្រើ NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| លក្ខណៈសម្បត្តិ | ការកំណត់តាមកំណត់ត្រាបន្ទះ និងកំណត់ត្រា benchmark របស់អ្នកចូលរួម |
| --- | --- |
| បន្ទះ | NXP FRDM-IMX95 rev2.0 (AArch64) |
| ការចែកចាយ Linux | NXP i.MX Distro 6.18-wrynose |
| ខឺណែល | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM និង swap ដែល Linux មើលឃើញ | RAM 7.5 GiB គ្មាន swap |
| Contiguous Memory Allocator (CMA) | `CmaTotal: 5177344 kB` តាមដែល Linux បង្ហាញ |
| ឧបករណ៍ និង firmware Neutron | `/dev/neutron0` មាន, firmware `3.2.1-0X0bcd547b` |
| ONNX Runtime របស់អ្នកលក់ | 1.24.3, build commit `2412fcb81` |

ប្រើការត្រួតពិនិត្យតែអានទាំងនេះ ដើម្បីប្រៀបធៀបបន្ទះរបស់អ្នកនឹងការរៀបចំដែលបានកត់ត្រា៖

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### តម្រូវការជាមុនរបស់ Neutron

NXP រៀបរាប់ពីការគាំទ្រ Neutron LLM សម្រាប់ i.MX95 B0 ជាមួយ BSP ដែលត្រូវគ្នា,
device tree ដែលបើក Neutron, ONNX Runtime របស់ BSP និង CMA ដែលបានពង្រីក។
មិនដឹងពី DTB និងការកំណត់ U-Boot ពិតប្រាកដដែលបានប្រើសម្រាប់ការដំណើរការដែលបានកត់ត្រាទេ។
`imx95-15x15-frdm-neutron.dtb` គឺជាគោលដៅក្នុងប្រភព kernel របស់ NXP ដែលត្រូវគ្នា។
ឈ្មោះគោលដៅតែឯងមិនអាចបញ្ជាក់ថាបន្ទះបានចាប់ផ្ដើមជាមួយអ្វីទេ។ អនុវត្តតាម
សេចក្ដីណែនាំ BSP សម្រាប់បន្ទះរបស់អ្នក ប្រសិនបើរូបភាពបច្ចុប្បន្នត្រូវការបើក Neutron។
បន្ទុកការងារ CPU អាចដំណើរការដោយឯករាជ្យពី Neutron។
[ការដោះស្រាយបញ្ហា NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [គោលដៅ DTB របស់ NXP kernel](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## វិធី A៖ ដំណើរការ Qwen2.5-0.5B-Instruct ជាមួយ llama.cpp

### ទាញយកប្រភពកូដ និងម៉ូដែល

benchmark លើបន្ទះបានប្រើ Git archive នៃ commit llama.cpp
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. កម្មវិធី binary ដែលបានកត់ត្រាបង្ហាញ
`build_commit: "unknown"` ដោយសារតែ archive មិនមាន Git history។ source archive ដែលបានកត់ត្រា
មាន SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Archive ដែល
បង្កើតឡើងវិញដោយប្រើ Git ឬ compression version ផ្សេង អាចមាន file hash
ខុសគ្នា។ [ប្រភព llama.cpp ដែលបានកំណត់ជាក់លាក់](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

កំណែថ្មីជាងនេះ [llama.cpp v1.1.1 release](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
រៀបរាប់ពី `llama-cli` flags (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) និង `llama-bench` flags (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) របស់មន្ទីរពិសោធន៍ក្នុងឯកសារយោង
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
និង [benchmark](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
ប៉ុន្តែមិនបានសាកល្បងលើបន្ទះទេ ហើយលទ្ធផលអាចខុសគ្នា។

ម៉ូដែលតូចដែលបានកែសម្រួលសម្រាប់ការធ្វើតាមសេចក្ដីណែនាំ ជួយរក្សាតម្រូវការថាស និង RAM ឱ្យតិចសម្រាប់
លំហាត់ CPU។ Q4_K_M ប្រើ quantization 4-bit សម្រាប់ទម្ងន់ជាច្រើន និង
ភាពជាក់លាក់ខ្ពស់ជាងសម្រាប់ tensor ដែលបានជ្រើសរើស។ GGUF មានទំហំ 491,400,032 bytes។ benchmark
រាយការណ៍ថាមានប៉ារ៉ាម៉ែត្រ 630,167,424 និង `model_size` ចំនួន 485,452,288
bytes ដែលរាប់ទិន្នន័យ tensor។ ទំហំឯកសារ និងអង្គចងចាំដំណើរការរាប់អ្វីៗ
ខុសៗគ្នា រួមទាំងទិន្នន័យមេតាម៉ូដែលនៅលើថាស និងការបែងចែកអង្គចងចាំពេលដំណើរការ
ក្នុងអង្គចងចាំ។

GGUF ដែលបានសាកល្បងក្នុងមូលដ្ឋានត្រូវបានកំណត់អត្តសញ្ញាណដោយ SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
ការទាញយក Qwen ដែលបានកំណត់ជាក់លាក់បង្ហោះ SHA-256 និងចំនួន bytes ដូចគ្នា។
អ្នកចែកចាយដើម និងវិធីទាញយកច្បាប់ចម្លងលើបន្ទះនៅមិនទាន់បានផ្ទៀងផ្ទាត់ទេ។
[ទិន្នន័យមេតាឯកសារ Qwen ដែលបានកំណត់ជាក់លាក់](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

ពាក្យបញ្ជាទទួលយកទាំងនេះបង្កើត source archive ឡើងវិញ និងទាញយក
ម៉ូដែលដែលត្រូវគ្នានឹង checksum។ ដំណើរការវាលើ Linux workstation រួចចម្លង
`llama-source.tar.gz` និង GGUF ទៅកាន់ `$HOME/imx95-lab` លើបន្ទះ។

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

### ផ្ទៀងផ្ទាត់ម៉ូដែល និងបង្កើត llama.cpp

លើបន្ទះ ផ្ទៀងផ្ទាត់ GGUF ដែលបានទាញយក ឬផ្ទេរមក។ បន្តនៅពេល
`sha256sum` រាយការណ៍ `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

ពាក្យបញ្ជាខាងក្រោមកំណត់រចនាសម្ព័ន្ធ Release build សម្រាប់ CPU និងបង្កើត
`llama-cli` និង `llama-bench` គោលដៅ។ វាជាជំហានធ្វើឡើងវិញដោយផ្អែកលើ
ប្រភពដែលបានកំណត់ជាក់លាក់។ មិនមានពាក្យបញ្ជា build ដើមទេ។

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### ដំណើរការប្រអប់បញ្ចូលសាកល្បង

ប្រើ shell និងថតធ្វើការដូចគ្នាសម្រាប់ពាក្យបញ្ជា Path A ដែលនៅសល់។
នេះជាការសាកល្បងបឋមជាឧទាហរណ៍សម្រាប់ CLI ដែលបានកំណត់ជាក់លាក់។ លទ្ធផលដែលបានកត់ត្រា
បានមកពី `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### វាស់ throughput

ប្រតិចារឹក benchmark របស់អ្នកចូលរួមកត់ត្រា
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, ដែល
`<local GGUF>` តំណាងឱ្យផ្លូវម៉ូដែលរបស់បន្ទះ។ ឧទាហរណ៍ដែលអាចដំណើរការខាងក្រោម
ប្រើជម្រើសដូចគ្នាជាមួយផ្លូវរបស់មន្ទីរពិសោធន៍។ ការសាកល្បងប្រអប់បញ្ចូល 128-token និងការបង្កើត 64-token
ជាដំណាក់កាលដាច់ដោយឡែកពីគ្នា ដែលដំណើរការប្រាំដងលើបួន threads ក្នុងមួយដំណាក់កាល។ [ឯកសារ llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| ដំណាក់កាល | មធ្យមភាគ tokens/ក្នុងមួយវិនាទី | គម្លាតស្តង់ដារ, tokens/ក្នុងមួយវិនាទី |
| --- | ---: | ---: |
| ដំណើរការប្រអប់បញ្ចូល, 128 tokens | 18.389055 | 0.004735 |
| ការបង្កើត, 64 tokens | 11.970925 | 0.003726 |

ការដំណើរការបានរាយការណ៍ backend CPU។ តម្លៃនីមួយៗជាមធ្យមភាគនៃការសាកល្បងផ្ទាល់ខ្លួនចំនួនប្រាំដង
។ គម្លាតស្តង់ដារបង្ហាញពីកម្រិតប្រែប្រួលនៃអត្រាទាំងប្រាំ។
ដំណាក់កាល benchmark ទាំងនេះមិនរាប់បញ្ចូលការវាស់ពេលពីការបញ្ចូលប្រអប់សន្ទនារហូតដល់ token ដំបូង
នោះទេ។ [JSON throughput](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### វាស់អង្គចងចាំដំណើរការ

ការដំណើរការដាច់ដោយឡែកលើបន្ទះបានកត់ត្រាការធ្វើម្តងមួយដងក្នុងមួយដំណាក់កាល និង `VmHWM` គំរូ។
រង្វិលជុំ polling និងចន្លោះពេល 0.2 វិនាទីខាងក្រោម គឺជាការបង្កើតឡើងវិញ។
រង្វិលជុំ និងចន្លោះពេលដើមមិនទាន់បានផ្ទៀងផ្ទាត់ទេ។ `VmHWM` គឺជា peak
resident set size របស់ដំណើរការរហូតមកដល់ពេលនោះ។ Linux ដាក់ឈ្មោះវាថា `kB` ហើយរាយការណ៍ជាឯកតា
1,024 bytes (KiB).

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

គំរូខ្ពស់បំផុតដែលបានកត់ត្រាគឺ **758,624 KiB (740.84 MiB)**. ការយកគំរូបញ្ចប់
នៅពេលដំណើរការចេញ ដូច្នេះរាយការណ៍តម្លៃអតិបរមាដែលអ្នកបានសង្កេត។ បន្ទះ
`/usr/bin/time -v` បានត្រឡប់តម្លៃ RSS សូន្យលើរូបភាពនេះ ហើយលទ្ធផលនេះប្រើ
គំរូ `/proc` ។
[JSON ដំណើរការអង្គចងចាំ](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [គំរូ VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## វិធី B៖ Benchmark ម៉ូដែល Danube-500M-q8 ដែលបានវេចខ្ចប់របស់ NXP

### ពិនិត្យបរិស្ថានរបស់អ្នកលក់

ដំឡើង NXP eIQ GenAI Flow និងម៉ូដែល Danube-500M-q8 ដែលបានវេចខ្ចប់របស់វា ដោយប្រើ
សេចក្ដីណែនាំរបស់អ្នកលក់សម្រាប់ BSP របស់អ្នក។ NXP ផ្ដល់ម៉ូដែល ONNX INT8 ដែលបានវេចខ្ចប់ដូចគ្នា
សម្រាប់ការកំណត់ទាំងពីរ។ កំណែ public release ដែលបានភ្ជាប់គឺជាឯកសារយោងសម្រាប់ការរៀបចំ។
កំណែកញ្ចប់ និង checksum ម៉ូដែលដែលបានអ៊ិនគ្រីបពី
ការដំណើរការដែលបានកត់ត្រាមិនត្រូវបានដឹងទេ។ ការដំឡើងថ្មីមិនត្រូវបានផ្ទៀងផ្ទាត់សម្រាប់មន្ទីរពិសោធន៍នេះទេ។
[មគ្គុទ្ទេសក៍ដំឡើង NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

ដំណើរការការត្រួតពិនិត្យមុនដំណើរការពីថត demonstrator ដែលបានដំឡើង។ ប្រសិនបើអ្នក
បានដំឡើងដោយប្រើ `./install.sh --venv`, សូមដំណើរការ `source ./venv/bin/activate`.
ជាដំបូង។ សម្រាប់ការដំឡើងលំនាំដើមទូទាំងប្រព័ន្ធ ដំណើរការការត្រួតពិនិត្យដោយផ្ទាល់។ ប្រសិនបើអ្នក
បានជ្រើសរើសកំណែ Python ដោយប្រើ `--python`, ប្រើ interpreter នោះសម្រាប់ការត្រួតពិនិត្យ
ONNX Runtime។

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

អ្នកចូលរួមបានរាយការណ៍ថាមានទាំង `CPUExecutionProvider` និង
`NeutronExecutionProvider` នៅក្នុងបរិស្ថានរបស់អ្នកលក់។ សម្រាប់ការដំណើរការ Neutron,
ប្រើ ONNX Runtime ដែលផ្ដល់ដោយ BSP ហើយពិនិត្យថាវាបង្ហាញ provider នោះ។
[ការដោះស្រាយបញ្ហា NXP runtime](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### ដំណើរការសំណួរដូចគ្នាជាមួយ provider ទាំងពីរ

ពិនិត្យឯកសារសំណួរដែលត្រូវបានជ្រើសរើសដោយ `benchmark_questions_file` ក្នុង eIQ GenAI
Flow `config.py`. ប្រសិនបើឯកសារដែលបានដំឡើងខុសគ្នា សូមកំណត់ការកំណត់នោះទៅច្បាប់ចម្លងក្នុងមូលដ្ឋាន
នៃឯកសារដែលបានកំណត់ជាក់លាក់ សម្រាប់ការដំណើរការទាំងពីរ។ កំណត់ហេតុដែលបានកត់ត្រាទាំងពីរត្រូវគ្នានឹងឯកសារដែលបានកំណត់ជាក់លាក់
ទាំងខ្លឹមសារសំណួរ និងលំដាប់។ [សំណុំសំណួរ 20 ដែលបានកំណត់ជាក់លាក់](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

ដំណើរការពាក្យបញ្ជាដាច់ដោយឡែកពីគ្នាក្នុងបរិស្ថានដូចគ្នា។ `-i keyb` ជ្រើសរើសរបៀបបញ្ចូលតាមក្តារចុច
, `--output-mode text` ជ្រើសរើសលទ្ធផលជាអត្ថបទ `-m` , ជ្រើសរើសម៉ូដែល ហើយ
`-b` ដំណើរការឯកសារសំណួរដោយស្វ័យប្រវត្តិ។ `--use-neutron` ស្នើសុំ Neutron
provider សម្រាប់ការដំណើរការលើកទីពីរ។ ការបង្កើតដែលបន្ថែមការទាញយកព័ត៌មាន (RAG),
ការបម្លែងសំឡេងទៅជាអត្ថបទ និងអត្ថបទទៅជាសំឡេង ត្រូវបានបិទសម្រាប់ការដំណើរការទាំងពីរ។

អ្នកចូលរួមមានប្រតិចារឹកជម្រើស CLI សម្រាប់ការដំណើរការទាំងពីរ រួមទាំង
`--use-neutron` សម្រាប់ការដំណើរការ Neutron។ របាយការណ៍ដែលបានទុកក្នុងបណ្ណសារបញ្ជាក់ពីការកំណត់
និង provider ដែលបានជ្រើសរើស។ បន្ទាត់ shell ខាងក្រោមជាឧទាហរណ៍សម្រាប់ធ្វើឡើងវិញ
ដែលរៀបចំពីការកំណត់ទាំងនោះ និងវាក្យសម្ព័ន្ធ CLI ដែល NXP បានចងក្រងជាឯកសារ។ [របៀប benchmark របស់ NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [ជម្រើស NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

ការដំណើរការនីមួយៗបង្កើត JSON សង្ខេប និងកំណត់ហេតុលម្អិត។ ពិនិត្យវាលក្នុងកំណត់ហេតុ
`Actual ORT Execution Providers` សម្រាប់ `CPUExecutionProvider` ក្នុងការដំណើរការទីមួយ
និង `NeutronExecutionProvider` ក្នុងការដំណើរការទីពីរ។ ការដំណើរការដែលបានកត់ត្រាក៏ត្រូវគ្នានឹង
ចំនួន token បញ្ចូល និង token ដែលបានបង្កើតសម្រាប់សំណួរនីមួយៗ។ ចំនួនការឆ្លើយតបវាស់
ការបញ្ចប់។ គុណភាពលទ្ធផលមិនទាន់បានវាយតម្លៃទេ។

### លទ្ធផល Danube ដែលបានកត់ត្រា

ពេលដល់ token ដំបូង (TTFT) គឺជាការពន្យារពេលចាប់ពីចាប់ផ្ដើមសំណើ LLM រហូតដល់ទទួលបាន
token ដែលបង្កើតដំបូង។ អត្រាបង្កើតរបស់អ្នកលក់ចែកចំនួន token លទ្ធផល
នឹងពេលដំណើរការបន្ទាប់ពី TTFT។ ពេលដំណើរការ LLM គ្របដណ្ដប់លើការឆ្លើយតបទាំងមូល
រួមទាំង TTFT។ ពេលចាប់ផ្ដើម គឺជាពេលរៀបចំ LLM មុនពេលដំណើរការសំណួរ។
អង្គចងចាំប្រព័ន្ធមធ្យមគ្របដណ្ដប់លើបន្ទះទាំងមូល រួមទាំង
ប្រព័ន្ធប្រតិបត្តិការ និងដំណើរការផ្សេងៗដែលកំពុងដំណើរការ។

| រង្វាស់ | ការកំណត់ CPU | ការកំណត់ Neutron |
| --- | ---: | ---: |
| ការឆ្លើយតបដែលបានបញ្ចប់ | 20/20 | 20/20 |
| TTFT មធ្យម | 0.37 s | 0.19 s |
| អត្រាបង្កើតមធ្យម | 10.54 tokens/ក្នុងមួយវិនាទី | 14.08 tokens/ក្នុងមួយវិនាទី |
| ពេលដំណើរការ LLM មធ្យមក្នុងមួយសំណួរ | 9.37 s | 6.95 s |
| ពេលចាប់ផ្ដើម LLM | 37.51 s | 221.14 s |
| ការប្រើអង្គចងចាំប្រព័ន្ធមធ្យម (MB តាមរបាយការណ៍ NXP) | 2,269.86 | 4,118.57 |

ថតលទ្ធផលមានឯកសារប្រាំដែលបានចម្លងពីការកត់ត្រាដើម និង
JSON មួយដែលបានបង្កើតសម្រាប់សំណួរនីមួយៗ។ [សេចក្ដីសង្ខេប CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
និង [សេចក្ដីសង្ខេប Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) រក្សាទុកលទ្ធផល JSON
របស់អ្នកលក់។ ទិន្នន័យ [ដែលបានបង្កើតសម្រាប់សំណួរនីមួយៗ](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
ចម្លងចំនួន token បញ្ចូល និងលទ្ធផល ពេលដំណើរការ អត្រាបង្កើត
និង TTFT ពីកំណត់ហេតុទាំងពីរ តាមលំដាប់ក្នុងឯកសារសំណួរដែលបានកំណត់ជាក់លាក់។

### វិសាលភាពនៃភស្តុតាងដែលបានកត់ត្រា

កំណត់ហេតុបញ្ជាក់ពីអ្នកផ្តល់សេវាដែលកម្មវិធីបានជ្រើសរើស សម្រាប់ការដំណើរការពីរលើកដែលបានកត់ត្រា។
បណ្ណសារគោលបានទុកឱ្យមិនមានការផ្ទៀងផ្ទាត់អំពីការដាក់ប្រតិបត្តិករនីមួយៗ ទីតាំង
សកម្មភាព NPU ដោយឯករាជ្យ និងព័ត៌មានលម្អិតអំពីការបម្រុងទុកអង្គចងចាំពេលចាប់ផ្តើម។ សំណួរដែលបានកំណត់ជាក់លាក់
និងការបង្កើត ONNX Runtime ដែលបានកត់ត្រា កំណត់អត្តសញ្ញាណបន្ទុកការងារ និង runtime។ ការធ្វើម្តងទៀត
នូវការដំឡើងដូចគ្នាពិតប្រាកដ ក៏តម្រូវឱ្យមានកំណែកញ្ចប់របស់អ្នកផ្គត់ផ្គង់ និង
ឆែកសាំម៉ូដែលដែលបានអ៊ិនគ្រីបផងដែរ។

## ការបកស្រាយលទ្ធផល

- ក្នុងការដំណើរការ Danube ពីរលើកដែលបានផ្គូផ្គង ការកំណត់ Neutron មានមធ្យម TTFT ទាបជាង និង
  អត្រាបង្កើតមធ្យមខ្ពស់ជាង ប៉ុន្តែមានរយៈពេលចាប់ផ្តើមយូរជាង និងការប្រើប្រាស់អង្គចងចាំប្រព័ន្ធមធ្យមខ្ពស់ជាង។
  ការសង្កេតទាំងនេះបានមកពីការដំណើរការមួយលើកក្នុងមួយការកំណត់។ ពិចារណាលើថ្លៃដើមពេលចាប់ផ្តើម
  ដោយឡែកពីភាពយឺតយ៉ាវក្នុងមួយសំណួរ នៅពេលរៀបចំផែនការសម្រាប់កម្មវិធីអន្តរកម្ម។
- រក្សាការប្រៀបធៀបអត្រាដំណើរការឱ្យស្ថិតក្នុងការកំណត់ Danube ទាំងពីរនោះ។ ដំណាក់កាល
  llama.cpp ប្រើម៉ូដែល ទម្រង់ quantization runtime និងបន្ទុកការងារផ្សេងគ្នា។
  អង្គចងចាំជាមធ្យមទូទាំងប្រព័ន្ធរបស់ Danube និងកម្រិតខ្ពស់បំផុតនៃដំណើរការដែលបានយកសំណាករបស់ llama.cpp ក៏
  វាស់វែងអ្វីៗខុសគ្នាដែរ។

## លំហាត់ស្រេចចិត្តលើម៉ាស៊ីនផ្ទាល់៖ បម្លែង Qwen ទៅជា Q4_K_M

ឧទាហរណ៍នៃការបម្លែងដែលផ្អែកលើកំណែ upstream នេះ គឺសម្រាប់ម៉ាស៊ីន Linux។ ការ
បម្លែងនេះមិនត្រូវបានដំណើរការចប់ពីដើមដល់ចប់សម្រាប់មន្ទីរពិសោធន៍នេះទេ។ គោលដែលបានកត់ត្រាប្រើ
GGUF ដែលបានសាកល្បងក្នុងមូលដ្ឋាន និងកំណត់អត្តសញ្ញាណដោយ SHA-256 ខាងលើ។ រៀបចំទម្ងន់ Qwen ដែលបានកំណត់ជាក់លាក់,
ដំឡើង dependency សម្រាប់ការបម្លែង ហើយបង្កើត `llama-quantize` ពី
កូដប្រភព llama.cpp ដែលបានកំណត់ជាក់លាក់ ដោយប្រើមគ្គុទ្ទេសក៍របស់វា។ ដំណើរការពាក្យបញ្ជាពី checkout
នៃកូដប្រភព។
[ទម្ងន់ Qwen ដែលបានកំណត់ជាក់លាក់](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [មគ្គុទ្ទេសក៍ការបម្លែង llama.cpp ដែលបានកំណត់ជាក់លាក់](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

ប្រើឆែកសាំ និងការវាស់វែងផ្ទាល់របស់ឯកសារថ្មី ប្រសិនបើអ្នកសាកល្បងវានៅលើបន្ទះឧបករណ៍របស់អ្នក។

[ត្រឡប់ទៅម៉ូឌុល 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->