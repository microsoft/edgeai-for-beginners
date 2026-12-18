# Optional lab: Run quantized language models on NXP FRDM-i.MX95

Dis optional lab dey use NXP FRDM-i.MX95 to measure local inference for embedded
Linux. Each method dey work by itself, so you fit complete any one of dem.
Dem get these results from physical-board captures. The setup and run examples for
this guide na instructions to reproduce am. Dem never repeat the full instructions
for the board.

- **Path A** dey build llama.cpp and run Qwen2.5-0.5B-Instruct GGUF for the ARM64
  CPU. You go measure prompt processing, text generation, and process memory.
- **Path B** dey run the same packaged Danube-500M-q8 ONNX model and question set
  two times for NXP eIQ GenAI Flow. You go compare the CPU and Neutron
  execution-provider settings.

Na community contributor add dis lab wey apply [quantization and model format choices](../../01.Introduce.md)
and the [llama.cpp build and run workflow](../../02.Llamacpp.md) to embedded Linux.
The [Olive lesson](../../03.MicrosoftOlive.md) dey cover ONNX optimization and provider
selection. Dis lab start with model wey NXP don package already. Use the
[workflow synthesis lesson](../../06.workflow-synthesis.md) to connect the measurements
to wetin you need for latency, throughput, and memory.

![Two inference workloads for one FRDM-i.MX95. llama.cpp dey run a Q4_K_M GGUF for the ARM64 CPU. eIQ GenAI Flow dey run packaged q8 ONNX model with either the CPU or Neutron execution provider selected.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Board requirements and recorded setup

Start with FRDM-i.MX95 wey dey run NXP Linux and you fit access am through shell.
Use NXP FRDM-IMX95 guide to install or boot board support package (BSP) for
fresh board. Path A need AArch64 C/C++ compiler and CMake for the board.
You fit download the source archive and model for Linux workstation and
transfer dem go the board. [NXP FRDM-IMX95 getting started guide](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Property | Configuration from the contributor board notes and benchmark records |
| --- | --- |
| Board | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux distribution | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM and swap wey Linux fit see | 7.5 GiB RAM, no swap |
| Contiguous Memory Allocator (CMA) | `CmaTotal: 5177344 kB` as Linux show am |
| Neutron device and firmware | `/dev/neutron0` dey present, firmware `3.2.1-0X0bcd547b` |
| Vendor ONNX Runtime | 1.24.3, build commit `2412fcb81` |

Use these read-only checks to compare your board with the setup wey dem record:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron requirements

NXP documentation dey state say Neutron LLM support dey for i.MX95 B0 with compatible BSP,
Neutron-enabled device tree, the BSP ONNX Runtime, and extended CMA.
Nobody know the exact DTB and U-Boot settings wey dem use for the recorded runs.
`imx95-15x15-frdm-neutron.dtb` na target wey dey the matching NXP kernel source.
The target name alone no fit show wetin the board boot. Follow the
BSP instructions for your board if the current image need Neutron make dem enable am.
The CPU workloads fit run without Neutron.
[NXP Neutron troubleshooting](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP kernel DTB target](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Path A: Run Qwen2.5-0.5B-Instruct with llama.cpp

### Download the source and model

The board benchmark use Git archive of llama.cpp commit
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. The captured binary report
`build_commit: "unknown"` because the archive no get Git history. The recorded
source archive get SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Archive
wey dem recreate with different Git or compression version fit get different file
hash. [Pinned llama.cpp source](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

The newer [llama.cpp v1.1.1 release](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
dey document the lab `llama-cli` flags (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) and `llama-bench` flags (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) for its
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
and [benchmark](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
references, but dem never test am for the board and the results fit different.

Small instruction-tuned model dey keep disk and RAM requirements low for
the CPU exercise. Q4_K_M dey use 4-bit quantization for many weights and higher
precision for selected tensors. The GGUF na 491,400,032 bytes. The benchmark
report 630,167,424 parameters and `model_size` of 485,452,288
bytes, wey dey count tensor data. File size and process memory dey account for
different things, including model metadata for disk and runtime allocations for
memory.

The GGUF wey dem test locally get SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
The pinned Qwen download publish the same SHA-256 and byte count. The
original distributor and download route for the board copy never get verification.
[Pinned Qwen file metadata](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

These commands go recreate the source archive and download the
model wey checksum match. Run dem for Linux workstation, then copy
`llama-source.tar.gz` and the GGUF go `$HOME/imx95-lab` for the board.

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

### Verify the model and build llama.cpp

For the board, verify the GGUF wey you download or transfer. Continue once
`sha256sum` report `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

The commands below go configure Release build for CPU and build the
`llama-cli` and `llama-bench` targets. Na reproduction steps wey dem base on
the pinned source. The original build command no dey available.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Run sample prompt

Use the same shell and working directory for the remaining Path A commands.
Dis na illustrative smoke test for the pinned CLI. The captured results
come from `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Measure throughput

The contributor benchmark transcript record
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, where
`<local GGUF>` mean the board model path. The runnable example below
dey use the same options with the lab paths. The 128-token prompt and 64-token
generation tests na separate phases, and dem run five times with four threads. [llama-bench documentation](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Phase | Mean tokens/s | Standard deviation, tokens/s |
| --- | ---: | ---: |
| Prompt processing, 128 tokens | 18.389055 | 0.004735 |
| Generation, 64 tokens | 11.970925 | 0.003726 |

The run report the CPU backend. Each value na mean from five repeats
of its own test. Standard deviation dey show how much the five rates change.
These benchmark phases no include interactive time-to-first-token
measurement. [Throughput JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Measure process memory

Separate board run record one repetition for each phase and `VmHWM` samples.
The polling loop and 0.2-second interval below na reconstruction. The
original loop and interval never get verification. `VmHWM` na the process peak
resident set size so far. Linux dey call am `kB` and report am in units of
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

The highest sample wey dem record na **758,624 KiB (740.84 MiB)**. Sampling stop
when the process exit, so report the maximum wey you observe. The board
`/usr/bin/time -v` return zero for RSS for this image, and dis result use
the `/proc` samples.
[Memory run JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM samples](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Path B: Benchmark NXP packaged Danube-500M-q8 model

### Check the vendor environment

Install NXP eIQ GenAI Flow and its packaged Danube-500M-q8 model using the
vendor instructions for your BSP. NXP supply the same packaged INT8 ONNX
model for both settings. The linked public release na reference for setup.
The package revision and encrypted model checksum from the
recorded runs no dey known. Dem never verify fresh installation for dis lab.
[NXP installation guide](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Run the preflight checks from the installed demonstrator directory. If you
install with `./install.sh --venv`, first run `source ./venv/bin/activate`.
For default system-wide installation, run the checks directly. If you
select Python version with `--python`, use that interpreter for the
ONNX Runtime check.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

The contributor report both `CPUExecutionProvider` and
`NeutronExecutionProvider` for the vendor environment. For the Neutron run,
use the ONNX Runtime wey BSP provide and check say e expose the provider.
[NXP runtime troubleshooting](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Run the same questions with both providers

Check the question file wey `benchmark_questions_file` select inside eIQ GenAI
Flow `config.py`. If the installed file different, point that setting to local
copy of the pinned file for both runs. The two captured logs match the pinned
file for question text and order. [Pinned 20-question set](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Run the commands separately for the same environment. `-i keyb` select keyboard
input mode, `--output-mode text` select text output, `-m` select the model, and
`-b` run the question file automatically. `--use-neutron` request the Neutron
provider for the second run. Retrieval-augmented generation (RAG),
speech-to-text, and text-to-speech dey off for both runs.

The contributor get transcript of the CLI options for both runs, including
`--use-neutron` for the Neutron run. The archived reports confirm the settings
and selected providers. The shell lines below na reproduction examples
wey dem assemble from those settings and NXP documented CLI syntax. [NXP benchmark mode](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron option](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Each run dey produce summary JSON and detailed log. Check the log
`Actual ORT Execution Providers` field for `CPUExecutionProvider` for the first
run and `NeutronExecutionProvider` for the second. The recorded runs also match
for input and generated token counts for each question. Response counts measure
completion. Nobody don evaluate output quality.

### Recorded Danube results

Time to first token (TTFT) na the delay from starting LLM request until you receive
the first generated token. The vendor generation rate divide output token
count by processing time after TTFT. LLM processing time cover the whole
response, including TTFT. Initialization na the time to prepare the LLM before
the questions run. Mean system memory cover the whole board, including the
operating system and other processes wey dey run.

| Metric | CPU setting | Neutron setting |
| --- | ---: | ---: |
| Responses wey dem complete | 20/20 | 20/20 |
| Mean TTFT | 0.37 s | 0.19 s |
| Mean generation rate | 10.54 tokens/s | 14.08 tokens/s |
| Mean LLM processing time for each question | 9.37 s | 6.95 s |
| LLM initialization time | 37.51 s | 221.14 s |
| Mean system memory wey dem use (MB as NXP report am) | 2,269.86 | 4,118.57 |

The results folder get five files wey dem copy from the original captures and
one per-question JSON wey dem derive. The [CPU summary](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
and [Neutron summary](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) keep the vendor
JSON output. The [per-question data wey dem derive](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
transcribe input and output token counts, processing time, generation rate,
and TTFT according to the order for the pinned question file.

### Scope of di evidence we capture

Di logs confirm say di app choose providers for di two recorded runs.
Di benchmark archive no confirm where each operator run,
whether di NPU dey active on its own, or di startup allocation details. Di pinned questions
and recorded ONNX Runtime build identify di workload and runtime. To repeat
di exact installation, you still need di vendor package revision and
encrypted model checksum.

## Understand di results

- For di matched Danube runs, di Neutron setting get lower mean TTFT and higher
  mean generation throughput, but initialization take longer and mean system
  memory use higher. Na one run per setting produce these observations. Think about startup
  cost separately from latency for each question when you dey plan an interactive app.
- Compare throughput only between those two Danube settings. Di llama.cpp
  phases use different model, quantization format, runtime, and workload.
  Danube's average memory for di whole system and llama.cpp's sampled process peak
  no dey measure di same things.

## Optional host exercise: Convert Qwen to Q4_K_M

This conversion example wey dey based on upstream na for Linux workstation. Dem
no run di conversion from beginning to end for this lab. Di captured benchmark use
di GGUF wey dem test locally and identify with SHA-256 above. Prepare di pinned Qwen weights,
install di conversion dependencies, and build `llama-quantize` from di
pinned llama.cpp source, using its guide. Run di commands from di source
checkout.
[Pinned Qwen weights](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Pinned llama.cpp conversion guide](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

If you try am for your board, use di new file own checksum and measurements.

[Go back to Module 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->