# ရွေးချယ်နိုင်သော လက်တွေ့ခန်း- NXP FRDM-i.MX95 တွင် quantized language model များကို လုပ်ဆောင်ခြင်း

ဤရွေးချယ်နိုင်သော လက်တွေ့ခန်းတွင် embedded
Linux ပေါ်ရှိ local inference ကို တိုင်းတာရန် NXP FRDM-i.MX95 ကို အသုံးပြုသည်။ နည်းလမ်းတစ်ခုစီကို သီးခြားလုပ်ဆောင်နိုင်သောကြောင့် တစ်ခုခုကို ရွေးချယ်ပြီး ပြီးမြောက်နိုင်သည်။
ရလဒ်များသည် ရုပ်ပိုင်းဆိုင်ရာ board ပေါ်မှ မှတ်တမ်းတင်ထားသော အချက်အလက်များဖြစ်သည်။ ဤလမ်းညွှန်ရှိ စနစ်တပ်ဆင်ပုံနှင့် လုပ်ဆောင်ပုံ ဥပမာများသည်
ပြန်လည်လုပ်ဆောင်ရန် ညွှန်ကြားချက်များဖြစ်သည်။ ညွှန်ကြားချက်အပြည့်အစုံကို board ပေါ်တွင်
ပြန်လည်စမ်းသပ်ထားခြင်း မရှိပါ။

- **နည်းလမ်း A** llama.cpp ကို build လုပ်ပြီး ARM64
  CPU ပေါ်တွင် Qwen2.5-0.5B-Instruct GGUF ကို လုပ်ဆောင်သည်။ prompt ကို လုပ်ဆောင်ချိန်၊ စာသားထုတ်လုပ်ချိန်နှင့် process memory ကို တိုင်းတာမည်။
- **နည်းလမ်း B** NXP eIQ GenAI Flow တွင် တူညီသော ထုပ်ပိုးပြီးသား Danube-500M-q8 ONNX model နှင့် မေးခွန်းအစုကို
  နှစ်ကြိမ် လုပ်ဆောင်သည်။ CPU နှင့် Neutron
  execution-provider ဆက်တင်များကို နှိုင်းယှဉ်မည်။

အသိုင်းအဝိုင်းမှ ပံ့ပိုးထားသော ဤလက်တွေ့ခန်းတွင် [quantization နှင့် model format ရွေးချယ်မှုများ](../../01.Introduce.md)
နှင့် [llama.cpp build နှင့် run လုပ်ငန်းစဉ်](../../02.Llamacpp.md) တို့ကို embedded Linux တွင် အသုံးချထားသည်။
ဤ [Olive သင်ခန်းစာ](../../03.MicrosoftOlive.md) တွင် ONNX optimization နှင့် provider
ရွေးချယ်မှုကို ဖော်ပြထားသည်။ ဤလက်တွေ့ခန်းသည် NXP က ထုပ်ပိုးပြီးသား model ဖြင့် စတင်သည်။ တိုင်းတာချက်များကို သင့်ကိုယ်ပိုင် latency၊ throughput နှင့် memory လိုအပ်ချက်များနှင့် ဆက်စပ်ကြည့်ရန်
[လုပ်ငန်းစဉ်ပေါင်းစပ်သင်ခန်းစာ](../../06.workflow-synthesis.md) ကို အသုံးပြုပါ
။

![FRDM-i.MX95 တစ်ခုတည်းပေါ်ရှိ inference workload နှစ်မျိုး။ llama.cpp သည် Q4_K_M ARM64 CPU ပေါ်တွင် GGUF ကို လုပ်ဆောင်သည်။ eIQ GenAI Flow သည် CPU သို့မဟုတ် Neutron execution provider ကို ရွေးချယ်၍ ထုပ်ပိုးပြီးသား q8 ONNX model ကို လုပ်ဆောင်သည်။](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Board ကြိုတင်လိုအပ်ချက်များနှင့် မှတ်တမ်းတင်ထားသော စနစ်တပ်ဆင်မှု

NXP Linux အသုံးပြုထားပြီး shell မှတစ်ဆင့် ဝင်ရောက်နိုင်သော FRDM-i.MX95 ဖြင့် စတင်ပါ။
အသစ်စက်စက် board တွင် board support package တစ်ခုကို တပ်ဆင်ရန် သို့မဟုတ် boot လုပ်ရန် NXP ၏ FRDM-IMX95 လမ်းညွှန်ကို (BSP) ကို
fresh board ပေါ်တွင် အသုံးပြုပါ။ နည်းလမ်း A အတွက် board ပေါ်တွင် AArch64 C/C++ compiler နှင့် CMake လိုအပ်သည်။
source archive နှင့် model ကို Linux workstation မှ ဒေါင်းလုဒ်လုပ်ပြီး
board သို့ လွှဲပြောင်းနိုင်သည်။ [NXP FRDM-IMX95 စတင်အသုံးပြုရန် လမ်းညွှန်](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| အချက်အလက် | ပံ့ပိုးသူ၏ board မှတ်စုများနှင့် benchmark မှတ်တမ်းများမှ ရရှိသော ဖွဲ့စည်းပုံ |
| --- | --- |
| Board | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux ဖြန့်ချိမှု | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| Linux တွင် မြင်ရသော RAM နှင့် swap | RAM 7.5 GiB၊ swap မရှိ |
| Contiguous Memory Allocator (CMA) | `CmaTotal: 5177344 kB` Linux တွင် ဖော်ပြထားသည့်အတိုင်း |
| Neutron စက်နှင့် firmware | `/dev/neutron0` ရှိပြီး၊ firmware `3.2.1-0X0bcd547b` |
| Vendor ONNX Runtime | 1.24.3၊ build commit `2412fcb81` |

သင့် board ကို မှတ်တမ်းတင်ထားသော စနစ်တပ်ဆင်မှုနှင့် နှိုင်းယှဉ်ရန် ဤဖတ်ရှုရန်သာဖြစ်သော စစ်ဆေးမှုများကို အသုံးပြုပါ-

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron ကြိုတင်လိုအပ်ချက်များ

i.MX95 B0 တွင် တွဲဖက်အသုံးပြုနိုင်သော BSP၊
Neutron ဖွင့်ထားသည့် device tree၊ BSP ၏ ONNX Runtime နှင့် တိုးချဲ့ထားသော CMA ဖြင့် Neutron LLM ကို အသုံးပြုနိုင်ကြောင်း NXP က မှတ်တမ်းတင်ထားသည်။
မှတ်တမ်းတင်ထားသော လုပ်ဆောင်မှုများတွင် အသုံးပြုခဲ့သည့် DTB နှင့် U-Boot ဆက်တင်အတိအကျကို မသိရပါ။
`imx95-15x15-frdm-neutron.dtb` သည် ကိုက်ညီသည့် NXP kernel source ထဲရှိ target တစ်ခုဖြစ်သည်။
target အမည်တစ်ခုတည်းဖြင့် board က boot လုပ်ခဲ့သည့်အရာကို မသိနိုင်ပါ။ လက်ရှိ image တွင် Neutron ဖွင့်ရန် လိုအပ်ပါက
သင့် board အတွက် BSP ညွှန်ကြားချက်များကို လိုက်နာပါ။
CPU workload များကို Neutron မပါဘဲ သီးခြားလုပ်ဆောင်နိုင်သည်။
[NXP Neutron ပြဿနာဖြေရှင်းခြင်း](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP kernel DTB target](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## နည်းလမ်း A- llama.cpp ဖြင့် Qwen2.5-0.5B-Instruct ကို လုပ်ဆောင်ခြင်း

### source နှင့် model ကို ဒေါင်းလုဒ်လုပ်ခြင်း

board benchmark တွင် llama.cpp commit
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`၏ Git archive ကို အသုံးပြုခဲ့သည်။ မှတ်တမ်းတင်ထားသော binary က
`build_commit: "unknown"` ကို ပြသသည်၊ အကြောင်းမှာ archive တွင် Git history မပါဝင်သောကြောင့်ဖြစ်သည်။ မှတ်တမ်းတင်ထားသော
source archive ၏ SHA-256 သည်
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`ဖြစ်သည်။ မတူညီသော Git သို့မဟုတ် compression ဗားရှင်းဖြင့်
ပြန်လည်ဖန်တီးထားသော archive တွင် မတူညီသည့်ဖိုင်
hash ရှိနိုင်သည်။ [သတ်မှတ်ထားသော llama.cpp source](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

ပိုမိုသစ်လွင်သော [llama.cpp v1.1.1 release](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
တွင် လက်တွေ့ခန်း၏ `llama-cli` flags (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) နှင့် `llama-bench` flags (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) တို့ကို ၎င်း၏
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
နှင့် [benchmark](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
ကိုးကားချက်များတွင် မှတ်တမ်းတင်ထားသော်လည်း board ပေါ်တွင် မစမ်းသပ်ခဲ့သဖြင့် ရလဒ်များ ကွဲပြားနိုင်သည်။

ညွှန်ကြားချက်အတိုင်း ချိန်ညှိထားသော အရွယ်အစားသေးငယ်သည့် model သည် CPU လေ့ကျင့်ခန်းအတွက် disk နှင့် RAM လိုအပ်ချက်ကို အနည်းငယ်သာ ဖြစ်စေသည်။
ဤ CPU လေ့ကျင့်ခန်းအတွက် disk နှင့် RAM လိုအပ်ချက်ကို နည်းစေရန် Q4_K_M weight အများအပြားတွင် 4-bit quantization ကို အသုံးပြုပြီး ရွေးချယ်ထားသည့် tensor များတွင် ပိုမိုမြင့်မားသော
precision ကို သုံးသည်။ GGUF ဖိုင်သည် 491,400,032 bytes ရှိသည်။ benchmark တွင်
parameter 630,167,424 ခုနှင့် `model_size` 485,452,288 bytes ရှိသော
ကို ဖော်ပြထားပြီး ၎င်းသည် tensor data ကို ရေတွက်ထားခြင်းဖြစ်သည်။ ဖိုင်အရွယ်အစားနှင့် process memory သည်
disk ပေါ်ရှိ model metadata နှင့်
memory အတွင်းရှိ runtime allocation များအပါအဝင် မတူညီသောအရာများကို ကိုယ်စားပြုသည်။

စက်တွင်းတွင် စမ်းသပ်ထားသော GGUF ကို SHA-256 ဖြင့် သတ်မှတ်ထားသည်-
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
သတ်မှတ်ထားသော Qwen ဒေါင်းလုဒ်တွင် တူညီသော SHA-256 နှင့် byte အရေအတွက်ကို ဖော်ပြထားသည်။ သို့သော် board ပေါ်ရှိ မိတ္တူ၏
မူရင်းဖြန့်ချိသူနှင့် ဒေါင်းလုဒ်ရယူခဲ့သည့် လမ်းကြောင်းကို အတည်မပြုရသေးပါ။
[သတ်မှတ်ထားသော Qwen ဖိုင် metadata](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

ဤရယူမှု command များသည် source archive ကို ပြန်လည်ဖန်တီးပြီး
checksum ကိုက်ညီသော model ကို ဒေါင်းလုဒ်လုပ်သည်။ ၎င်းတို့ကို Linux workstation တွင် လုပ်ဆောင်ပြီးနောက်
`llama-source.tar.gz` နှင့် GGUF ကို `$HOME/imx95-lab` board ပေါ်သို့ ကူးယူပါ။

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

### model ကို အတည်ပြုပြီး llama.cpp ကို build လုပ်ခြင်း

board ပေါ်တွင် ဒေါင်းလုဒ်လုပ်ထားသော သို့မဟုတ် လွှဲပြောင်းထားသော GGUF ကို အတည်ပြုပါ။
`sha256sum` ဖော်ပြသည့်အခါ ဆက်လုပ်ပါ။ `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

အောက်ပါ command များသည် CPU အတွက် Release build ကို ပြင်ဆင်သတ်မှတ်ပြီး
`llama-cli` နှင့် `llama-bench` target များကို build လုပ်သည်။ ၎င်းတို့သည်
သတ်မှတ်ထားသော source ကို အခြေခံသည့် ပြန်လည်လုပ်ဆောင်ရန် အဆင့်များဖြစ်သည်။ မူရင်း build command ကို မရရှိနိုင်ပါ။

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### နမူနာ prompt ကို လုပ်ဆောင်ခြင်း

နည်းလမ်း A ၏ ကျန်ရှိသော command များအတွက် shell နှင့် working directory တူညီသည်ကို အသုံးပြုပါ။
ဤသည် သတ်မှတ်ထားသော CLI ကို အမြန်စမ်းသပ်ရန် ဥပမာတစ်ခုဖြစ်သည်။ မှတ်တမ်းတင်ထားသော ရလဒ်များသည်
မှ `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### throughput ကို တိုင်းတာခြင်း

ပံ့ပိုးသူ၏ benchmark မှတ်တမ်းတွင်
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`ကို မှတ်တမ်းတင်ထားပြီး၊
`<local GGUF>` သည် board ၏ model လမ်းကြောင်းကို ဆိုလိုသည်။ အောက်ပါ လုပ်ဆောင်နိုင်သော ဥပမာတွင်
လက်တွေ့ခန်းအတွက် လမ်းကြောင်းများနှင့်အတူ ရွေးချယ်စရာတူညီများကို အသုံးပြုထားသည်။ 128-token prompt နှင့် 64-token
ထုတ်လုပ်မှု စမ်းသပ်မှုများသည် သီးခြားအဆင့်များဖြစ်ပြီး thread လေးခုဖြင့် တစ်ခုစီကို ငါးကြိမ် လုပ်ဆောင်ထားသည်။ [llama-bench စာရွက်စာတမ်း](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| အဆင့် | ပျမ်းမျှ token/တစ်စက္ကန့်လျှင် | စံသွေဖည်မှု၊ token/တစ်စက္ကန့်လျှင် |
| --- | ---: | ---: |
| prompt လုပ်ဆောင်ခြင်း၊ 128 tokens | 18.389055 | 0.004735 |
| ထုတ်လုပ်ခြင်း၊ 64 tokens | 11.970925 | 0.003726 |

လုပ်ဆောင်မှုတွင် CPU backend ကို ဖော်ပြထားသည်။ တန်ဖိုးတစ်ခုစီသည် သက်ဆိုင်ရာ စမ်းသပ်မှုကို
ငါးကြိမ် ထပ်လုပ်ထားသည့် ပျမ်းမျှဖြစ်သည်။ စံသွေဖည်မှုက ထိုငါးကြိမ်၏နှုန်းများ မည်မျှကွဲပြားကြောင်း ဖော်ပြသည်။
ဤ benchmark အဆင့်များတွင် အပြန်အလှန်အသုံးပြုသည့် ပထမဆုံး token ရောက်ချိန်
တိုင်းတာမှု မပါဝင်ပါ။ [Throughput JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### process memory ကို တိုင်းတာခြင်း

သီးခြား board လုပ်ဆောင်မှုတစ်ခုတွင် အဆင့်တစ်ခုစီအတွက် တစ်ကြိမ်ထပ်လုပ်မှုနှင့် `VmHWM` နမူနာများကို မှတ်တမ်းတင်ခဲ့သည်။
အောက်ပါ polling loop နှင့် 0.2-second ကြားကာလသည် ပြန်လည်တည်ဆောက်ထားခြင်းဖြစ်သည်။
မူရင်း loop နှင့် ကြားကာလကို အတည်မပြုရသေးပါ။ `VmHWM` သည် process ၏ ယခုအချိန်အထိ အများဆုံး
resident set size ဖြစ်သည်။ Linux က ၎င်းကို `kB` ဟု အမည်တပ်ပြီး
1,024 bytes (KiB ယူနစ်ဖြင့် ဖော်ပြသည်။).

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

မှတ်တမ်းတင်ထားသော အမြင့်ဆုံးနမူနာမှာ **758,624 KiB (740.84 MiB)**. ဖြစ်သည်။ process ပိတ်သွားသောအခါ
နမူနာယူမှု ရပ်သွားသဖြင့် သင်တွေ့ရှိသော အများဆုံးတန်ဖိုးကို ဖော်ပြပါ။ ဤ image တွင် board ၏
`/usr/bin/time -v` သည် RSS အတွက် သုညကို ပြန်ပေးခဲ့ပြီး ဤရလဒ်တွင်
ကို အသုံးပြုထားသည်။ `/proc` နမူနာများ။
[Memory run JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM နမူနာများ](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## နည်းလမ်း B- NXP ၏ ထုပ်ပိုးပြီးသား Danube-500M-q8 model ကို benchmark လုပ်ခြင်း

### vendor ပတ်ဝန်းကျင်ကို စစ်ဆေးခြင်း

သင့် BSP အတွက် vendor ညွှန်ကြားချက်များကို အသုံးပြုပြီး NXP eIQ GenAI Flow နှင့် ၎င်း၏ ထုပ်ပိုးပြီးသား Danube-500M-q8 model ကို
တပ်ဆင်ပါ။ NXP သည် ဆက်တင်နှစ်မျိုးလုံးအတွက် တူညီသော ထုပ်ပိုးပြီးသား INT8 ONNX
model ကို ပံ့ပိုးပေးသည်။ လင့်ခ်ချိတ်ထားသော အများပြည်သူသုံး release သည် စနစ်တပ်ဆင်မှုကို ကိုးကားရန်ဖြစ်သည်။
မှတ်တမ်းတင်ထားသော လုပ်ဆောင်မှုများမှ package revision နှင့်
ကုဒ်ဝှက်ထားသော model checksum ကို မသိရပါ။ ဤလက်တွေ့ခန်းအတွက် အသစ်တပ်ဆင်မှုကို အတည်ပြုမထားပါ။
[NXP တပ်ဆင်မှုလမ်းညွှန်](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

တပ်ဆင်ထားသော demonstrator directory မှ preflight စစ်ဆေးမှုများကို လုပ်ဆောင်ပါ။
ဖြင့် တပ်ဆင်ခဲ့ပါက `./install.sh --venv`ဦးစွာ လုပ်ဆောင်ပါ။ `source ./venv/bin/activate`.
ပုံမှန် system-wide တပ်ဆင်မှုအတွက် စစ်ဆေးမှုများကို တိုက်ရိုက်လုပ်ဆောင်ပါ။
ဖြင့် Python ဗားရှင်းတစ်ခုကို ရွေးထားပါက `--python`ONNX Runtime စစ်ဆေးမှုအတွက် ထို interpreter ကို အသုံးပြုပါ။
။

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

ပံ့ပိုးသူက vendor ပတ်ဝန်းကျင်တွင် `CPUExecutionProvider` နှင့်
`NeutronExecutionProvider` နှစ်ခုစလုံးရှိကြောင်း ဖော်ပြခဲ့သည်။ Neutron လုပ်ဆောင်မှုအတွက်
BSP က ပံ့ပိုးသော ONNX Runtime ကို အသုံးပြုပြီး ၎င်းတွင် provider ပါဝင်ကြောင်း စစ်ဆေးပါ။
[NXP runtime ပြဿနာဖြေရှင်းခြင်း](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### provider နှစ်မျိုးလုံးဖြင့် တူညီသော မေးခွန်းများကို လုပ်ဆောင်ခြင်း

eIQ GenAI တွင် ရွေးထားသော မေးခွန်းဖိုင်ကို `benchmark_questions_file` စစ်ဆေးပါ။
Flow ၏ `config.py`။ တပ်ဆင်ထားသောဖိုင် ကွဲပြားပါက ထိုဆက်တင်ကို မေးခွန်းနှစ်ကြိမ်လုံးအတွက် သတ်မှတ်ဖိုင်၏ local မိတ္တူသို့ ညွှန်ပေးပါ။ မှတ်တမ်းတင်ထားသော
log နှစ်ခုတွင် မေးခွန်းစာသားနှင့် အစီအစဉ်သည် သတ်မှတ်ဖိုင်နှင့် ကိုက်ညီသည်။
။ [သတ်မှတ်ထားသော မေးခွန်း 20 ခုပါ အစု](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

တူညီသော ပတ်ဝန်းကျင်တွင် command များကို သီးခြားစီ လုပ်ဆောင်ပါ။ `-i keyb` သည် ကီးဘုတ်
ထည့်သွင်းမှုမုဒ်ကို ရွေးချယ်ပြီး၊ `--output-mode text` သည် စာသားထုတ်ပေးမှုကို ရွေးချယ်ကာ၊ `-m` သည် model ကို ရွေးချယ်ပြီး၊
`-b` သည် မေးခွန်းဖိုင်ကို အလိုအလျောက် လုပ်ဆောင်သည်။ `--use-neutron` သည် ဒုတိယအကြိမ်လုပ်ဆောင်မှုအတွက် Neutron
provider ကို တောင်းဆိုသည်။ Retrieval-augmented generation (RAG),
speech-to-text နှင့် text-to-speech တို့ကို လုပ်ဆောင်မှုနှစ်ခုစလုံးတွင် ပိတ်ထားသည်။

ပံ့ပိုးသူထံတွင် လုပ်ဆောင်မှုနှစ်ခုလုံးအတွက် CLI ရွေးချယ်စရာများ မှတ်တမ်းရှိပြီး၊
`--use-neutron` Neutron လုပ်ဆောင်မှုအတွက် ပါဝင်သည်။ သိမ်းဆည်းထားသော အစီရင်ခံစာများက ဆက်တင်များနှင့်
ရွေးချယ်ထားသော provider များကို အတည်ပြုသည်။ အောက်ပါ shell command များသည် ထိုဆက်တင်များနှင့် NXP ၏ မှတ်တမ်းတင်ထားသော CLI syntax မှ စုစည်းထားသည့်
ပြန်လည်လုပ်ဆောင်ရန် ဥပမာများဖြစ်သည်။ [NXP benchmark မုဒ်](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron ရွေးချယ်မှု](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

လုပ်ဆောင်မှုတစ်ခုစီသည် summary JSON နှင့် အသေးစိတ် log တစ်ခုစီကို ထုတ်ပေးသည်။ ပထမ
`Actual ORT Execution Providers` လုပ်ဆောင်မှုရှိ `CPUExecutionProvider` အကွက်နှင့် ဒုတိယလုပ်ဆောင်မှုရှိ
အကွက်ကို log တွင် စစ်ဆေးပါ။ မှတ်တမ်းတင်ထားသော လုပ်ဆောင်မှုများတွင် မေးခွန်းတစ်ခုစီအတွက် `NeutronExecutionProvider` input နှင့် ထုတ်ပေးသည့် token အရေအတွက်လည်း ကိုက်ညီခဲ့သည်။
။ တုံ့ပြန်မှုအရေအတွက်သည် ပြီးစီးမှုကို တိုင်းတာသည်။
အဖြေထွက်အရည်အသွေးကို အကဲဖြတ်ထားခြင်း မရှိပါ။

### မှတ်တမ်းတင်ထားသော Danube ရလဒ်များ

ပထမ token ရောက်ချိန် (TTFT) သည် LLM တောင်းဆိုမှု စတင်ချိန်မှ ပထမဆုံးထုတ်လုပ်ထားသော token ကို လက်ခံရရှိချိန်အထိ
ကြာချိန်ဖြစ်သည်။ vendor ၏ generation rate သည် TTFT ပြီးနောက် လုပ်ဆောင်သည့်အချိန်အတွင်း ထုတ်ပေးသော token
အရေအတွက်ကို စားထားခြင်းဖြစ်သည်။ LLM လုပ်ဆောင်ချိန်တွင် TTFT အပါအဝင် တုံ့ပြန်မှုတစ်ခုလုံး ပါဝင်သည်။
မေးခွန်းများ မလုပ်ဆောင်မီ LLM ကို ပြင်ဆင်ရန် initialization အချိန်လိုအပ်သည်။
စနစ် memory ပျမ်းမျှတွင် operating system နှင့် အခြားလုပ်ဆောင်နေသည့် process များအပါအဝင် board တစ်ခုလုံး ပါဝင်သည်။
။

| တိုင်းတာချက် | CPU ဆက်တင် | Neutron ဆက်တင် |
| --- | ---: | ---: |
| ပြီးစီးသော တုံ့ပြန်မှုများ | 20/20 | 20/20 |
| ပျမ်းမျှ TTFT | 0.37 s | 0.19 s |
| ပျမ်းမျှ generation rate | 10.54 token/တစ်စက္ကန့်လျှင် | 14.08 token/တစ်စက္ကန့်လျှင် |
| မေးခွန်းတစ်ခုစီအတွက် ပျမ်းမျှ LLM လုပ်ဆောင်ချိန် | 9.37 s | 6.95 s |
| LLM စတင်ပြင်ဆင်ချိန် | 37.51 s | 221.14 s |
| အသုံးပြုသော ပျမ်းမျှစနစ် memory (NXP ဖော်ပြသည့် MB) | 2,269.86 | 4,118.57 |

ရလဒ်ဖိုင်တွဲတွင် မူရင်းမှတ်တမ်းများမှ ကူးယူထားသော ဖိုင်ငါးခုနှင့်
မေးခွန်းတစ်ခုစီအလိုက် ဆင်းသက်ဖန်တီးထားသော JSON တစ်ခု ပါဝင်သည်။ [CPU အကျဉ်းချုပ်](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
နှင့် [Neutron အကျဉ်းချုပ်](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) တို့တွင် vendor ၏
JSON အထွက်ကို မပြောင်းလဲဘဲ ထိန်းသိမ်းထားသည်။ [ဆင်းသက်ဖန်တီးထားသော မေးခွန်းတစ်ခုစီအလိုက် ဒေတာ](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
တွင် input နှင့် output token အရေအတွက်၊ လုပ်ဆောင်ချိန်၊ generation rate
နှင့် TTFT တို့ကို သတ်မှတ်ထားသော မေးခွန်းဖိုင်၏ အစီအစဉ်အတိုင်း log နှစ်ခုမှ ကူးရေးထားသည်။

### မှတ်တမ်းတင်ထားသော အထောက်အထားများ၏ အကျယ်အဝန်း

မှတ်တမ်းများအရ မှတ်တမ်းတင်ထားသော run နှစ်ခုတွင် အက်ပ်က ရွေးချယ်ထားသည့် provider များကို အတည်ပြုနိုင်သည်။
benchmark archive တွင် operator တစ်ခုချင်းစီ၏ နေရာချထားမှု၊ သီးခြား
NPU လုပ်ဆောင်မှုနှင့် စတင်ချိန် allocation အသေးစိတ်များကို အတည်မပြုနိုင်ပါ။ Pin လုပ်ထားသော မေးခွန်းများနှင့်
မှတ်တမ်းတင်ထားသော ONNX Runtime build တို့က workload နှင့် runtime ကို သတ်မှတ်ဖော်ပြသည်။ တူညီသော
installation ကို အတိအကျ ထပ်မံပြုလုပ်ရန် vendor package revision နှင့်
စာဝှက်ထားသော model checksum ကိုလည်း လိုအပ်သည်။

## ရလဒ်များကို အဓိပ္ပာယ်ဖော်ခြင်း

- နှိုင်းယှဉ်ထားသော Danube run များတွင် Neutron setting ၌ ပျမ်းမျှ TTFT ပိုနည်းပြီး ပျမ်းမျှ
  generation throughput ပိုမြင့်သော်လည်း initialization ပိုကြာကာ ပျမ်းမျှ system memory
  အသုံးပြုမှု ပိုများသည်။ ဤလေ့လာချက်များသည် setting တစ်ခုလျှင် run တစ်ကြိမ်မှ ရရှိထားခြင်းဖြစ်သည်။ အပြန်အလှန်အသုံးပြုသည့် app တစ်ခုကို စီစဉ်ရာတွင် စတင်ချိန်ကုန်ကျစရိတ်ကို
  မေးခွန်းတစ်ခုချင်းစီ၏ latency နှင့် သီးခြားစဉ်းစားပါ။
- throughput နှိုင်းယှဉ်မှုများကို ထို Danube setting နှစ်ခုအတွင်းသာ ပြုလုပ်ပါ။ llama.cpp
  အဆင့်များတွင် မတူညီသော model၊ quantization format၊ runtime နှင့် workload ကို အသုံးပြုထားသည်။
  Danube ၏ စနစ်တစ်ခုလုံးဆိုင်ရာ ပျမ်းမျှ memory အသုံးပြုမှုနှင့် llama.cpp ၏ နမူနာယူတိုင်းတာထားသော process အမြင့်ဆုံးအသုံးပြုမှုတို့သည်လည်း
  မတူညီသောအရာများကို တိုင်းတာသည်။

## ရွေးချယ်နိုင်သော host လေ့ကျင့်ခန်း- Qwen ကို Q4_K_M

ပြောင်းလဲခြင်း
ဤ upstream အခြေပြု conversion ဥပမာသည် Linux workstation အတွက်ဖြစ်သည်။ ဤ
lab အတွက် conversion ကို အစမှအဆုံး မလုပ်ဆောင်ခဲ့ပါ။ မှတ်တမ်းတင်ထားသော benchmark တွင် အထက်ပါ SHA-256 ဖြင့် သတ်မှတ်ထားသည့် စက်တွင်းစမ်းသပ်ပြီးသား GGUF ကို အသုံးပြုထားသည်။ Pin လုပ်ထားသော Qwen weights များကို ပြင်ဆင်ပြီး၊
conversion dependency များကို ထည့်သွင်းကာ `llama-quantize` ထို
လမ်းညွှန်ချက်အတိုင်း pin လုပ်ထားသော llama.cpp source မှ build လုပ်ပါ။ command များကို source
checkout မှ လုပ်ဆောင်ပါ။
[Pin လုပ်ထားသော Qwen weights](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Pin လုပ်ထားသော llama.cpp conversion လမ်းညွှန်](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

သင့် board ပေါ်တွင် စမ်းကြည့်ပါက ဖိုင်အသစ်၏ ကိုယ်ပိုင် checksum နှင့် တိုင်းတာချက်များကို အသုံးပြုပါ။

[Module 04 သို့ ပြန်သွားရန်](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->