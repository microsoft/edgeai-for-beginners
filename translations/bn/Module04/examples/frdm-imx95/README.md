# ঐচ্ছিক ল্যাব: NXP FRDM-i.MX95-এ কোয়ান্টাইজড ভাষা মডেল চালান

এই ঐচ্ছিক ল্যাবে এমবেডেড ডিভাইসে স্থানীয় ইনফারেন্স পরিমাপ করতে NXP FRDM-i.MX95 ব্যবহার করা হয়েছে
Linux-এ। প্রতিটি পদ্ধতি স্বতন্ত্রভাবে কাজ করে, তাই আপনি যেকোনো একটি সম্পন্ন করতে পারেন।
ফলাফলগুলো বাস্তব বোর্ডে ধারণ করা হয়েছে। এই নির্দেশিকার সেটআপ ও চালানোর উদাহরণগুলো
পুনরুৎপাদনের নির্দেশনা। সম্পূর্ণ নির্দেশনাগুলো বোর্ডে আবার চালিয়ে যাচাই করা
হয়নি।

- **পদ্ধতি A** llama.cpp তৈরি করে ARM64-এ Qwen2.5-0.5B-Instruct GGUF চালায়
  CPU-তে। আপনি প্রম্পট প্রক্রিয়াকরণ, টেক্সট তৈরি এবং প্রক্রিয়ার মেমরি পরিমাপ করবেন।
- **পদ্ধতি B** একই প্যাকেজ করা Danube-500M-q8 ONNX মডেল ও প্রশ্নসেট দুবার
  NXP eIQ GenAI Flow-তে চালায়। আপনি CPU এবং Neutron
  এক্সিকিউশন-প্রোভাইডারের সেটিংস তুলনা করবেন।

কমিউনিটি-অবদানকৃত এই ল্যাবে প্রয়োগ করা হয়েছে [কোয়ান্টাইজেশন ও মডেল ফরম্যাটের পছন্দ](../../01.Introduce.md)
এবং [llama.cpp বিল্ড ও চালানোর কর্মপ্রবাহ](../../02.Llamacpp.md) এমবেডেড Linux-এ।
এই [Olive পাঠে](../../03.MicrosoftOlive.md) ONNX অপ্টিমাইজেশন ও প্রোভাইডার
নির্বাচন আলোচনা করা হয়েছে। এই ল্যাব শুরু হয় NXP-এর আগে থেকেই প্যাকেজ করা একটি মডেল দিয়ে। ব্যবহার করুন
[কর্মপ্রবাহ সংশ্লেষণ পাঠ](../../06.workflow-synthesis.md) পরিমাপগুলোকে সম্পর্কিত করতে
আপনার নিজস্ব লেটেন্সি, থ্রুপুট ও মেমরির প্রয়োজনীয়তার সঙ্গে।

![একটি FRDM-i.MX95-এ দুটি ইনফারেন্স ওয়ার্কলোড। llama.cpp চালায় একটি Q4_K_M ARM64 CPU-তে GGUF। eIQ GenAI Flow CPU বা Neutron এক্সিকিউশন প্রোভাইডার নির্বাচন করে একটি প্যাকেজ করা q8 ONNX মডেল চালায়।](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## বোর্ডের পূর্বশর্ত ও নথিভুক্ত সেটআপ

NXP Linux চালিত এবং শেল দিয়ে ব্যবহারযোগ্য একটি FRDM-i.MX95 দিয়ে শুরু করুন।
নতুন বোর্ডে বোর্ড সাপোর্ট প্যাকেজ (BSP) ইনস্টল করতে বা বুট করতে NXP-এর FRDM-IMX95 নির্দেশিকা অনুসরণ করুন
বোর্ডে একটি AArch64 C/C++ কম্পাইলার ও CMake প্রয়োজন।
সোর্স আর্কাইভ ও মডেল একটি Linux ওয়ার্কস্টেশনে ডাউনলোড করে
বোর্ডে স্থানান্তর করা যায়। [NXP FRDM-IMX95 শুরু করার নির্দেশিকা](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| বৈশিষ্ট্য | অবদানকারীর বোর্ড নোট ও বেঞ্চমার্ক রেকর্ড থেকে কনফিগারেশন |
| --- | --- |
| বোর্ড | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux ডিস্ট্রিবিউশন | NXP i.MX Distro 6.18-wrynose |
| কার্নেল | `6.18.37-2.1.0-g6e694eda40aa` |
| Linux-এ দৃশ্যমান RAM ও swap | 7.5 GiB RAM, swap নেই |
| কন্টিগুয়াস মেমরি অ্যালোকেটর (CMA) | `CmaTotal: 5177344 kB` Linux-এ প্রদর্শিত মান অনুযায়ী |
| Neutron ডিভাইস ও ফার্মওয়্যার | `/dev/neutron0` উপস্থিত, ফার্মওয়্যার `3.2.1-0X0bcd547b` |
| ভেন্ডরের ONNX Runtime | 1.24.3, বিল্ড কমিট `2412fcb81` |

আপনার বোর্ডের সঙ্গে নথিভুক্ত সেটআপের তুলনা করতে এই কেবল-পাঠযোগ্য পরীক্ষা চালান:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron-এর পূর্বশর্ত

NXP i.MX95 B0-এর জন্য Neutron LLM সমর্থনের নথি দিয়েছে, যার জন্য প্রয়োজন সামঞ্জস্যপূর্ণ BSP,
Neutron-সক্ষম ডিভাইস ট্রি, BSP-এর ONNX Runtime এবং বর্ধিত CMA।
নথিভুক্ত রানগুলোর জন্য ব্যবহৃত সঠিক DTB ও U-Boot সেটিংস অজানা।
`imx95-15x15-frdm-neutron.dtb` মিলযুক্ত NXP কার্নেল সোর্সে একটি টার্গেট।
শুধু টার্গেটের নাম থেকে বোর্ডটি কী দিয়ে বুট হয়েছে তা শনাক্ত করা যায় না। অনুসরণ করুন
বর্তমান ইমেজে Neutron সক্রিয় করার প্রয়োজন হলে আপনার বোর্ডের BSP নির্দেশনা।
CPU ওয়ার্কলোডগুলো Neutron থেকে স্বতন্ত্রভাবে চালানো যায়।
[NXP Neutron সমস্যা সমাধান](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP কার্নেল DTB টার্গেট](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## পদ্ধতি A: llama.cpp দিয়ে Qwen2.5-0.5B-Instruct চালান

### সোর্স ও মডেল ডাউনলোড করুন

বোর্ড বেঞ্চমার্কে llama.cpp কমিটের একটি Git আর্কাইভ ব্যবহার করা হয়েছে
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. ধারণ করা বাইনারিতে দেখায়
`build_commit: "unknown"` কারণ আর্কাইভে Git ইতিহাস নেই। নথিভুক্ত
সোর্স আর্কাইভের SHA-256 হলো
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. একটি আর্কাইভ
ভিন্ন Git বা কম্প্রেশন সংস্করণ দিয়ে পুনর্নির্মাণ করলে ফাইলের
হ্যাশ ভিন্ন হতে পারে। [নির্দিষ্ট llama.cpp সোর্স](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

নতুনতর [llama.cpp v1.1.1 রিলিজে](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
ল্যাবের `llama-cli` ফ্ল্যাগগুলো (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) এবং `llama-bench` ফ্ল্যাগগুলো (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) এর
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
ও [বেঞ্চমার্ক](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
রেফারেন্সে নথিভুক্ত আছে, তবে এটি বোর্ডে পরীক্ষা করা হয়নি এবং এর ফলাফল ভিন্ন হতে পারে।

একটি ছোট নির্দেশনা-সূক্ষ্মভাবে প্রশিক্ষিত মডেল CPU অনুশীলনের জন্য ডিস্ক ও RAM-এর
প্রয়োজন তুলনামূলকভাবে কম রাখে। Q4_K_M অনেক ওজনে 4-বিট কোয়ান্টাইজেশন এবং নির্বাচিত টেনসরে বেশি
নির্ভুলতা ব্যবহার করে। GGUF ফাইলটি 491,400,032 বাইট। বেঞ্চমার্কে
630,167,424টি প্যারামিটার এবং `model_size` 485,452,288 বাইটের
মান দেখানো হয়েছে, যা টেনসর ডেটা গণনা করে। ফাইলের আকার ও প্রক্রিয়ার মেমরিতে
ভিন্ন জিনিস অন্তর্ভুক্ত হয়—যেমন ডিস্কে মডেল মেটাডেটা এবং মেমরিতে রানটাইম
অ্যালোকেশন।

স্থানীয়ভাবে পরীক্ষিত GGUF-টি SHA-256 দিয়ে শনাক্ত করা হয়েছে
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
নির্দিষ্ট Qwen ডাউনলোডে একই SHA-256 ও বাইট সংখ্যা প্রকাশিত আছে।
বোর্ডে ব্যবহৃত কপিটির মূল বিতরণকারী ও ডাউনলোডের পথ যাচাই করা হয়নি।
[নির্দিষ্ট Qwen ফাইলের মেটাডেটা](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

এই সংগ্রহের কমান্ডগুলো সোর্স আর্কাইভ পুনরায় তৈরি করে এবং
চেকসাম-মেলা মডেল ডাউনলোড করে। এগুলো Linux ওয়ার্কস্টেশনে চালিয়ে
`llama-source.tar.gz` এবং GGUF ফাইলটি কপি করুন `$HOME/imx95-lab` বোর্ডে।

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

### মডেল যাচাই করে llama.cpp তৈরি করুন

বোর্ডে ডাউনলোড করা বা স্থানান্তরিত GGUF যাচাই করুন। এগিয়ে যান যখন
`sha256sum` দেখায় `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

নিচের কমান্ডগুলো CPU-এর জন্য Release বিল্ড কনফিগার করে এবং
`llama-cli` ও `llama-bench` টার্গেটগুলো তৈরি করে। এগুলো
নির্দিষ্ট সোর্সের ওপর ভিত্তি করে পুনরুৎপাদনের ধাপ। মূল বিল্ড কমান্ডটি পাওয়া যায়নি।

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### একটি নমুনা প্রম্পট চালান

পদ্ধতি A-এর বাকি কমান্ডগুলোর জন্য একই শেল ও কার্যকরী ডিরেক্টরি ব্যবহার করুন।
এটি নির্দিষ্ট CLI-এর জন্য একটি উদাহরণমূলক স্মোক টেস্ট। ধারণ করা ফলাফলগুলো
থেকে এসেছে `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### থ্রুপুট পরিমাপ করুন

অবদানকারীর বেঞ্চমার্ক ট্রান্সক্রিপ্টে নথিভুক্ত আছে
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, যেখানে
`<local GGUF>` বোর্ডের মডেল পাথ বোঝায়। নিচের চালানো যায় এমন উদাহরণটি
ল্যাবের পাথসহ একই অপশন ব্যবহার করে। 128-টোকেন প্রম্পট ও 64-টোকেন
জেনারেশন পরীক্ষা পৃথক ধাপ, প্রতিটি চারটি থ্রেডে পাঁচবার চালানো হয়েছে। [llama-bench ডকুমেন্টেশন](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| ধাপ | গড় টোকেন/প্রতি সেকেন্ড | মানক বিচ্যুতি, টোকেন/প্রতি সেকেন্ড |
| --- | ---: | ---: |
| প্রম্পট প্রক্রিয়াকরণ, 128 টোকেন | 18.389055 | 0.004735 |
| জেনারেশন, 64 টোকেন | 11.970925 | 0.003726 |

রানে CPU ব্যাকএন্ড ব্যবহারের কথা জানানো হয়েছে। প্রতিটি মান নিজস্ব পরীক্ষার
পাঁচটি পুনরাবৃত্তির গড়। মানক বিচ্যুতি পাঁচটি রেটের তারতম্য বর্ণনা করে।
এই বেঞ্চমার্ক ধাপগুলোতে ইন্টারঅ্যাকটিভ প্রথম-টোকেন-পর্যন্ত সময়ের
পরিমাপ অন্তর্ভুক্ত নেই। [থ্রুপুট JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### প্রক্রিয়ার মেমরি পরিমাপ করুন

বোর্ডে করা আলাদা একটি রানে প্রতিটি ধাপের জন্য একটি পুনরাবৃত্তি এবং `VmHWM` নমুনা রেকর্ড করা হয়েছে।
নিচের পোলিং লুপ ও 0.2-সেকেন্ড বিরতি পুনর্গঠিত।
মূল লুপ ও বিরতির সময় যাচাই করা হয়নি। `VmHWM` এখন পর্যন্ত প্রক্রিয়াটির সর্বোচ্চ
রেসিডেন্ট সেট সাইজ। Linux-এ এর নাম `kB` এবং এটি প্রকাশ করা হয়
1,024 বাইটের এককে (KiB).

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

রেকর্ড করা সর্বোচ্চ নমুনা ছিল **758,624 KiB (740.84 MiB)**. নমুনা সংগ্রহ শেষ হয়
প্রক্রিয়া বন্ধ হলে, তাই আপনার পর্যবেক্ষণ করা সর্বোচ্চ মানটি জানান। বোর্ডের
`/usr/bin/time -v` এই ইমেজে RSS-এর জন্য শূন্য ফেরত দিয়েছে, এবং এই ফলাফলে ব্যবহৃত হয়েছে
দ্য `/proc` নমুনাগুলো।
[মেমরি রান JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM নমুনা](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## পদ্ধতি B: NXP-এর প্যাকেজ করা Danube-500M-q8 মডেল বেঞ্চমার্ক করুন

### ভেন্ডর পরিবেশ পরীক্ষা করুন

NXP eIQ GenAI Flow এবং এর প্যাকেজ করা Danube-500M-q8 মডেল ইনস্টল করুন
আপনার BSP-এর জন্য ভেন্ডরের নির্দেশনা অনুসরণ করে। NXP উভয় সেটিংয়ের জন্য একই প্যাকেজ করা INT8 ONNX
মডেল সরবরাহ করে। লিঙ্ক করা সর্বজনীন রিলিজটি সেটআপের রেফারেন্স।
নথিভুক্ত রানগুলোর প্যাকেজ রিভিশন ও এনক্রিপ্ট করা মডেলের চেকসাম
অজানা। এই ল্যাবের জন্য নতুন ইনস্টলেশন যাচাই করা হয়নি।
[NXP ইনস্টলেশন নির্দেশিকা](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

ইনস্টল করা ডেমনস্ট্রেটর ডিরেক্টরি থেকে প্রিফ্লাইট পরীক্ষা চালান। যদি আপনি
দিয়ে ইনস্টল করে থাকেন, `./install.sh --venv`তবে প্রথমে চালান `source ./venv/bin/activate`.
ডিফল্ট সিস্টেম-ব্যাপী ইনস্টলেশনের ক্ষেত্রে সরাসরি পরীক্ষাগুলো চালান। যদি আপনি
দিয়ে Python সংস্করণ নির্বাচন করে থাকেন, `--python`তবে ONNX Runtime পরীক্ষার জন্য সেই ইন্টারপ্রেটার
ব্যবহার করুন।

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

অবদানকারী উভয় `CPUExecutionProvider` এবং
`NeutronExecutionProvider` ভেন্ডর পরিবেশে ব্যবহারের কথা জানিয়েছেন। Neutron রানটির জন্য,
BSP-প্রদত্ত ONNX Runtime ব্যবহার করুন এবং পরীক্ষা করুন যে এটি প্রোভাইডারটি দেখায়।
[NXP রানটাইম সমস্যা সমাধান](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### উভয় প্রোভাইডার দিয়ে একই প্রশ্নগুলো চালান

দিয়ে নির্বাচিত প্রশ্ন ফাইলটি পরীক্ষা করুন `benchmark_questions_file` eIQ GenAI
Flow-এর `config.py`। ইনস্টল করা ফাইলটি ভিন্ন হলে, সেই সেটিংয়ে নির্দিষ্ট ফাইলটির একটি স্থানীয়
কপি উভয় রানের জন্য ব্যবহার করুন। ধারণ করা দুটি লগে নির্দিষ্ট ফাইলের প্রশ্নের
টেক্সট ও ক্রমের সঙ্গে মিল ছিল। [নির্দিষ্ট ২০-প্রশ্নের সেট](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

একই পরিবেশে কমান্ডগুলো আলাদাভাবে চালান। `-i keyb` কীবোর্ড
ইনপুট মোড নির্বাচন করে, `--output-mode text` টেক্সট আউটপুট নির্বাচন করে, `-m` মডেল নির্বাচন করে, এবং
`-b` প্রশ্ন ফাইল স্বয়ংক্রিয়ভাবে চালায়। `--use-neutron` দ্বিতীয় রানের জন্য Neutron
প্রোভাইডার অনুরোধ করে। রিট্রিভাল-অগমেন্টেড জেনারেশন (RAG),
স্পিচ-টু-টেক্সট এবং টেক্সট-টু-স্পিচ—উভয় রানেই বন্ধ।

অবদানকারীর কাছে উভয় রানের CLI অপশনগুলোর ট্রান্সক্রিপ্ট রয়েছে, যার মধ্যে
`--use-neutron` Neutron রানের জন্যও অন্তর্ভুক্ত। সংরক্ষিত রিপোর্টগুলো সেটিংস
এবং নির্বাচিত প্রোভাইডার নিশ্চিত করে। নিচের শেল কমান্ডগুলো পুনরুৎপাদনের উদাহরণ,
যা ওই সেটিংস ও NXP-এর নথিভুক্ত CLI সিনট্যাক্স থেকে তৈরি। [NXP বেঞ্চমার্ক মোড](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron অপশন](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

প্রতিটি রান একটি সারাংশ JSON ও বিস্তারিত লগ তৈরি করে। লগের
`Actual ORT Execution Providers` ফিল্ডটি পরীক্ষা করুন `CPUExecutionProvider` প্রথম
রানে এবং `NeutronExecutionProvider` দ্বিতীয়টিতে। নথিভুক্ত রানগুলোর প্রতিটি প্রশ্নের ইনপুট ও তৈরি করা টোকেন সংখ্যাও
মিলেছে। উত্তরসংখ্যা সমাপ্তি পরিমাপ করে। আউটপুটের গুণমান মূল্যায়ন করা হয়নি।
আউটপুটের গুণমান মূল্যায়ন করা হয়নি।

### নথিভুক্ত Danube ফলাফল

প্রথম টোকেন পেতে সময় (TTFT) হলো LLM অনুরোধ শুরু করা থেকে
প্রথম তৈরি করা টোকেন পাওয়া পর্যন্ত বিলম্ব। ভেন্ডরের জেনারেশন রেট আউটপুট টোকেন
সংখ্যাকে TTFT-এর পরের প্রক্রিয়াকরণ সময় দিয়ে ভাগ করে। LLM প্রক্রিয়াকরণ সময়ে
TTFT-সহ পুরো উত্তর অন্তর্ভুক্ত। প্রশ্ন চালানোর আগে LLM প্রস্তুত করার সময় হলো
ইনিশিয়ালাইজেশন। গড় সিস্টেম মেমরিতে অপারেটিং সিস্টেম ও অন্যান্য চলমান
প্রক্রিয়াসহ পুরো বোর্ড অন্তর্ভুক্ত।

| মেট্রিক | CPU সেটিং | Neutron সেটিং |
| --- | ---: | ---: |
| সম্পন্ন উত্তর | 20/20 | 20/20 |
| গড় TTFT | 0.37 s | 0.19 s |
| গড় জেনারেশন রেট | 10.54 টোকেন/প্রতি সেকেন্ড | 14.08 টোকেন/প্রতি সেকেন্ড |
| প্রতি প্রশ্নে গড় LLM প্রক্রিয়াকরণ সময় | 9.37 s | 6.95 s |
| LLM ইনিশিয়ালাইজেশনের সময় | 37.51 s | 221.14 s |
| ব্যবহৃত গড় সিস্টেম মেমরি (NXP-এর প্রদর্শিত MB) | 2,269.86 | 4,118.57 |

ফলাফলের ফোল্ডারে মূল ক্যাপচার থেকে কপি করা পাঁচটি ফাইল এবং
প্রতি-প্রশ্নের একটি উদ্ভূত JSON রয়েছে। [CPU সারাংশ](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
এবং [Neutron সারাংশ](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) ভেন্ডরের
JSON আউটপুট সংরক্ষণ করে। [উদ্ভূত প্রতি-প্রশ্নের ডেটা](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
নির্দিষ্ট প্রশ্ন ফাইলের ক্রমে দুটি লগ থেকে ইনপুট ও আউটপুট টোকেনের সংখ্যা, প্রক্রিয়াকরণের সময়, জেনারেশন রেট
এবং TTFT লিপিবদ্ধ করে।

### সংগৃহীত প্রমাণের পরিধি

লগগুলোতে নিশ্চিত করা হয়েছে যে, রেকর্ড করা দুটি রানেই অ্যাপ্লিকেশন-নির্বাচিত প্রোভাইডার ব্যবহৃত হয়েছে।
বেঞ্চমার্ক আর্কাইভে পৃথক অপারেটর প্লেসমেন্ট, স্বতন্ত্র
NPU কার্যকলাপ এবং স্টার্টআপের মেমরি বরাদ্দের বিশদ যাচাই করা হয়নি। নির্দিষ্ট প্রশ্নগুলো
এবং রেকর্ড করা ONNX Runtime বিল্ড থেকে ওয়ার্কলোড ও রানটাইম শনাক্ত করা যায়। পুনরায়
একই ইনস্টলেশন করতে বিক্রেতার প্যাকেজ রিভিশন এবং
এনক্রিপ্ট করা মডেলের চেকসামও প্রয়োজন।

## ফলাফল ব্যাখ্যা করুন

- মিলযুক্ত Danube রান দুটিতে, Neutron সেটিংয়ে গড় TTFT কম এবং গড়
  জেনারেশন থ্রুপুট বেশি ছিল, তবে ইনিশিয়ালাইজেশনে বেশি সময় লেগেছে এবং গড় সিস্টেম
  মেমরি ব্যবহারও বেশি ছিল। এই পর্যবেক্ষণগুলো প্রতিটি সেটিংয়ে একটি করে রান থেকে এসেছে। ইন্টারঅ্যাকটিভ অ্যাপের পরিকল্পনা করার সময়
  প্রতি প্রশ্নের ল্যাটেন্সি থেকে স্টার্টআপের খরচ আলাদাভাবে বিবেচনা করুন।
- থ্রুপুটের তুলনা ওই দুটি Danube সেটিংয়ের মধ্যেই সীমাবদ্ধ রাখুন। llama.cpp
  পর্যায়গুলোতে ভিন্ন মডেল, কোয়ান্টাইজেশন ফরম্যাট, রানটাইম ও ওয়ার্কলোড ব্যবহৃত হয়েছে।
  Danube-র সিস্টেমব্যাপী গড় মেমরি এবং llama.cpp-র নমুনা থেকে নির্ণীত প্রসেসের সর্বোচ্চ মেমরিও
  ভিন্ন জিনিস পরিমাপ করে।

## ঐচ্ছিক হোস্ট অনুশীলন: Qwen-কে রূপান্তর করুন Q4_K_M

এই upstream-ভিত্তিক রূপান্তরের উদাহরণটি একটি Linux ওয়ার্কস্টেশনের জন্য। এই ল্যাবের জন্য
শুরু থেকে শেষ পর্যন্ত রূপান্তরটি চালানো হয়নি। সংগৃহীত বেঞ্চমার্কে উপরে SHA-256 দিয়ে শনাক্ত করা
স্থানীয়ভাবে পরীক্ষিত GGUF ব্যবহার করা হয়েছে। নির্দিষ্ট Qwen ওয়েটগুলো প্রস্তুত করুন,
রূপান্তরের নির্ভরতাগুলো ইনস্টল করুন, এবং বিল্ড করুন `llama-quantize` এর ভিত্তিতে
নির্দিষ্ট করা llama.cpp সোর্সের নির্দেশিকা অনুসরণ করে। সোর্স চেকআউট থেকে কমান্ডগুলো
চালান।
[নির্দিষ্ট Qwen ওয়েট](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [নির্দিষ্ট llama.cpp রূপান্তর নির্দেশিকা](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

বোর্ডে এটি চেষ্টা করলে নতুন ফাইলটির নিজস্ব চেকসাম ও পরিমাপ ব্যবহার করুন।

[মডিউল ০৪-এ ফিরে যান](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->