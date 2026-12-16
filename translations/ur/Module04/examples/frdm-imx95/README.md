# اختیاری لیب: NXP FRDM-i.MX95 پر کوانٹائزڈ لینگویج ماڈلز چلائیں

اس اختیاری لیب میں NXP FRDM-i.MX95 استعمال کرتے ہوئے ایمبیڈڈ
Linux پر مقامی inference کی پیمائش کی جاتی ہے۔ ہر طریقہ الگ کام کرتا ہے، اس لیے آپ ان میں سے کوئی ایک مکمل کر سکتے ہیں۔
نتائج فزیکل بورڈ سے حاصل کردہ ریکارڈنگز پر مبنی ہیں۔ اس گائیڈ میں
درج سیٹ اپ اور چلانے کی مثالیں دوبارہ آزمانے کی ہدایات ہیں۔ مکمل ہدایات کو
بورڈ پر دوبارہ نہیں آزمایا گیا۔

- **طریقہ A** llama.cpp بناتا ہے اور ARM64
  CPU پر Qwen2.5-0.5B-Instruct GGUF چلاتا ہے۔ آپ prompt کی پروسیسنگ، متن کی تخلیق اور پروسیس میموری کی پیمائش کریں گے۔
- **طریقہ B** اسی پیک کیے گئے Danube-500M-q8 ONNX ماڈل اور سوالات کے مجموعے کو
  NXP eIQ GenAI Flow میں دو بار چلاتا ہے۔ آپ CPU اور Neutron
  execution-provider کی ترتیبات کا موازنہ کریں گے۔

کمیونٹی کی جانب سے تیار کردہ یہ لیب [کوانٹائزیشن اور ماڈل فارمیٹ کے انتخاب](../../01.Introduce.md)
اور [llama.cpp بنانے اور چلانے کے طریقۂ کار](../../02.Llamacpp.md) کو ایمبیڈڈ Linux پر لاگو کرتی ہے۔
سبق [Olive](../../03.MicrosoftOlive.md) ONNX کی اصلاح اور provider
کے انتخاب کا احاطہ کرتا ہے۔ یہ لیب ایسے ماڈل سے شروع ہوتی ہے جسے NXP پہلے ہی پیک کر چکا ہے۔ اپنی پیمائشوں کو
[ورک فلو کی ترکیب کے سبق](../../06.workflow-synthesis.md) سے جوڑ کر دیکھیں
تاکہ انہیں اپنی تاخیر، throughput اور میموری کی ضروریات کے تناظر میں سمجھ سکیں۔

![ایک FRDM-i.MX95 پر inference کے دو کام۔ llama.cpp ایک Q4_K_M GGUF کو ARM64 CPU پر چلاتا ہے۔ eIQ GenAI Flow ایک پیک کیا ہوا q8 ONNX ماڈل چلاتا ہے، جس میں CPU یا Neutron execution provider منتخب ہوتا ہے۔](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## بورڈ کے تقاضے اور ریکارڈ شدہ سیٹ اپ

شروع کرنے کے لیے FRDM-i.MX95 پر NXP Linux چلائیں اور اسے shell کے ذریعے قابلِ رسائی بنائیں۔
بورڈ سپورٹ پیکیج نصب کرنے یا بوٹ کرنے کے لیے NXP کی FRDM-IMX95 گائیڈ استعمال کریں (BSP) ایک
نئے بورڈ پر۔ طریقہ A کے لیے بورڈ پر AArch64 C/C++ compiler اور CMake درکار ہیں۔
سورس آرکائیو اور ماڈل Linux ورک سٹیشن پر ڈاؤن لوڈ کیے جا سکتے ہیں اور
بورڈ پر منتقل کیے جا سکتے ہیں۔ [NXP FRDM-IMX95 شروع کرنے کی گائیڈ](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| خاصیت | شراکت کنندہ کے بورڈ نوٹس اور بینچ مارک ریکارڈز کے مطابق تشکیل |
| --- | --- |
| بورڈ | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux ڈسٹری بیوشن | NXP i.MX Distro 6.18-wrynose |
| کرنل | `6.18.37-2.1.0-g6e694eda40aa` |
| Linux کو نظر آنے والی RAM اور swap | 7.5 GiB RAM، swap نہیں |
| مسلسل میموری مختص کرنے والا (CMA) | `CmaTotal: 5177344 kB` جیسا کہ Linux میں دکھایا گیا ہے |
| Neutron ڈیوائس اور firmware | `/dev/neutron0` موجود، firmware `3.2.1-0X0bcd547b` |
| وینڈر کا ONNX Runtime | 1.24.3، build commit `2412fcb81` |

اپنے بورڈ کا ریکارڈ شدہ سیٹ اپ سے موازنہ کرنے کے لیے یہ صرف پڑھنے والی جانچیں استعمال کریں:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron کے تقاضے

NXP، i.MX95 B0 کے لیے Neutron LLM کی معاونت کو ایک مطابقت رکھنے والے BSP،
Neutron فعال device tree، BSP کے ONNX Runtime، اور توسیع شدہ CMA سے مشروط قرار دیتا ہے۔
ریکارڈ شدہ رنز میں استعمال ہونے والے عین DTB اور U-Boot کی ترتیبات نامعلوم ہیں۔
`imx95-15x15-frdm-neutron.dtb` مطابق NXP kernel source میں ایک ہدف ہے۔
صرف ہدف کا نام یہ نہیں بتا سکتا کہ بورڈ نے کیا بوٹ کیا تھا۔ اگر موجودہ image میں Neutron فعال کرنا ہو تو
اپنے بورڈ کے لیے BSP کی ہدایات پر عمل کریں۔
CPU کے کام Neutron سے آزادانہ طور پر چل سکتے ہیں۔
[NXP Neutron کی خرابیوں کا ازالہ](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP kernel کا DTB ہدف](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## طریقہ A: llama.cpp کے ساتھ Qwen2.5-0.5B-Instruct چلائیں

### سورس اور ماڈل ڈاؤن لوڈ کریں

بورڈ کے بینچ مارک میں llama.cpp کے commit
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`کا Git آرکائیو استعمال کیا گیا۔ ریکارڈ شدہ binary یہ دکھاتی ہے کہ
`build_commit: "unknown"` کیونکہ آرکائیو میں Git کی تاریخ شامل نہیں ہے۔ ریکارڈ شدہ
سورس آرکائیو کا SHA-256 یہ ہے
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`۔ مختلف Git یا compression ورژن کے ساتھ
دوبارہ بنایا گیا آرکائیو مختلف فائل
hash رکھ سکتا ہے۔ [متعین کردہ llama.cpp سورس](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

نئی [llama.cpp v1.1.1 ریلیز](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
لیب کے `llama-cli` اختیارات (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) اور `llama-bench` اختیارات (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) کی دستاویزات اپنے
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
اور [بینچ مارک](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
حوالوں میں دیتی ہے، لیکن بورڈ پر اس کی جانچ نہیں کی گئی اور اس کے نتائج مختلف ہو سکتے ہیں۔

چھوٹا instruction-tuned ماڈل CPU کی مشق کے لیے ڈسک اور RAM کی ضروریات کو کم رکھتا ہے۔
یہ Q4_K_M بہت سے weights کے لیے 4-bit کوانٹائزیشن اور منتخب tensors کے لیے زیادہ
precision استعمال کرتا ہے۔ GGUF کا حجم 491,400,032 بائٹس ہے۔ بینچ مارک
630,167,424 parameters اور `model_size` 485,452,288 بائٹس کے
اعداد دیتا ہے، جس میں tensor data شمار ہوتا ہے۔ فائل کا حجم اور پروسیس میموری
مختلف چیزوں کا حساب رکھتے ہیں، جن میں ڈسک پر ماڈل کا metadata اور
میموری میں runtime کی مختص شدہ جگہ شامل ہیں۔

مقامی طور پر آزمائے گئے GGUF کی شناخت SHA-256 سے ہوتی ہے
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
متعین کردہ Qwen ڈاؤن لوڈ میں یہی SHA-256 اور بائٹس کی تعداد شائع کی گئی ہے۔
بورڈ پر موجود نقل کے اصل تقسیم کار اور ڈاؤن لوڈ کے راستے کی تصدیق نہیں ہوئی۔
[متعین کردہ Qwen فائل کا metadata](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

حصول کے یہ کمانڈز سورس آرکائیو دوبارہ بناتے اور
checksum سے مماثل ماڈل ڈاؤن لوڈ کرتے ہیں۔ انہیں Linux ورک سٹیشن پر چلائیں، پھر
`llama-source.tar.gz` اور GGUF کو بورڈ پر موجود `$HOME/imx95-lab` میں نقل کریں۔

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

### ماڈل کی تصدیق کریں اور llama.cpp بنائیں

بورڈ پر ڈاؤن لوڈ یا منتقل کیے گئے GGUF کی تصدیق کریں۔ آگے بڑھیں جب
`sha256sum` یہ دکھائے `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

ذیل کے کمانڈز CPU کے لیے Release build تشکیل دیتے ہیں اور
`llama-cli` اور `llama-bench` ہدف بناتے ہیں۔ یہ متعین کردہ سورس پر مبنی دوبارہ آزمائش کے مراحل ہیں؛
اصل build کمانڈ دستیاب نہیں تھی۔

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### نمونہ prompt چلائیں

طریقہ A کے بقیہ کمانڈز کے لیے یہی shell اور ورکنگ ڈائریکٹری استعمال کریں۔
یہ متعین کردہ CLI کی ایک توضیحی smoke test ہے۔ ریکارڈ شدہ نتائج
سے حاصل کیے گئے ہیں `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### throughput کی پیمائش کریں

شراکت کنندہ کے بینچ مارک transcript میں
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`درج ہے، جہاں
`<local GGUF>` بورڈ پر موجود ماڈل کا راستہ ہے۔ نیچے چلائی جا سکنے والی مثال
لیب کے راستوں کے ساتھ یہی اختیارات استعمال کرتی ہے۔ 128-token prompt اور 64-token
generation ٹیسٹ الگ مراحل ہیں، اور ہر ایک کو چار threads پر پانچ مرتبہ چلایا گیا ہے۔ [llama-bench کی دستاویزات](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| مرحلہ | اوسط tokens/فی سیکنڈ | معیاری انحراف، tokens/فی سیکنڈ |
| --- | ---: | ---: |
| Prompt کی پروسیسنگ، 128 tokens | 18.389055 | 0.004735 |
| Generation، 64 tokens | 11.970925 | 0.003726 |

رن میں CPU backend کی اطلاع دی گئی۔ ہر قدر اپنے ٹیسٹ کی پانچ تکراروں کا
اوسط ہے۔ معیاری انحراف بتاتا ہے کہ پانچوں شرحوں میں کتنا فرق تھا۔
بینچ مارک کے ان مراحل میں پہلی token تک پہنچنے کا باہمی تعامل پر مبنی وقت
شامل نہیں ہے۔ [Throughput JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### پروسیس میموری کی پیمائش کریں

بورڈ پر ایک الگ رن میں ہر مرحلے کے لیے ایک تکرار ریکارڈ کی گئی اور `VmHWM` نمونے لیے گئے۔
نیچے دیا گیا polling loop اور 0.2 سیکنڈ کا وقفہ دوبارہ تشکیل دیا گیا ہے۔
اصل loop اور وقفے کی تصدیق نہیں ہوئی۔ `VmHWM` اب تک پروسیس کا بلند ترین
resident set size ہے۔ Linux اسے `kB` کے نام سے ظاہر کرتا ہے اور اسے
1,024 بائٹس کی اکائیوں (KiB).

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

میں بتاتا ہے۔ ریکارڈ کیا گیا بلند ترین نمونہ **758,624 KiB (740.84 MiB)**. تھا۔ نمونے لینا
پروسیس کے ختم ہونے پر رک جاتا ہے، اس لیے اپنی دیکھی گئی زیادہ سے زیادہ قدر بتائیں۔ اس image پر بورڈ کے
`/usr/bin/time -v` نے RSS کے لیے صفر واپس کیا، اور یہ نتیجہ
کے `/proc` نمونوں کا استعمال کرتا ہے۔
[میموری رن JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM کے نمونے](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## طریقہ B: NXP کے پیک کیے ہوئے Danube-500M-q8 ماڈل کا بینچ مارک کریں

### وینڈر کا ماحول چیک کریں

NXP eIQ GenAI Flow اور اس کا پیک کیا ہوا Danube-500M-q8 ماڈل
اپنے BSP کے لیے وینڈر کی ہدایات کے مطابق نصب کریں۔ NXP دونوں ترتیبات کے لیے
ایک ہی پیک کیا ہوا INT8 ONNX ماڈل فراہم کرتا ہے۔ منسلک عوامی ریلیز سیٹ اپ کے حوالے کے طور پر ہے۔
پیکیج کا نظرثانی نمبر اور
ریکارڈ شدہ رنز کے encrypted ماڈل checksum نامعلوم ہیں۔ اس لیب کے لیے نئی تنصیب کی تصدیق نہیں کی گئی۔
[NXP کی تنصیب کی گائیڈ](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

نصب شدہ demonstrator ڈائریکٹری سے ابتدائی جانچیں چلائیں۔ اگر آپ نے
کے ساتھ نصب کیا ہے تو `./install.sh --venv`پہلے چلائیں `source ./venv/bin/activate`.
سسٹم کی طے شدہ تنصیب کے لیے جانچیں براہِ راست چلائیں۔ اگر آپ نے
کے ساتھ Python کا کوئی ورژن منتخب کیا ہے تو `--python`ONNX Runtime کی جانچ کے لیے وہی interpreter
استعمال کریں۔

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

شراکت کنندہ نے وینڈر کے ماحول میں `CPUExecutionProvider` اور
`NeutronExecutionProvider` دونوں کی موجودگی بتائی۔ Neutron رن کے لیے،
BSP کے فراہم کردہ ONNX Runtime کا استعمال کریں اور جانچیں کہ اس میں provider موجود ہے۔
[NXP runtime کی خرابیوں کا ازالہ](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### دونوں providers کے ساتھ وہی سوالات چلائیں

eIQ GenAI میں `benchmark_questions_file` منتخب کردہ سوالات کی فائل چیک کریں
Flow کی `config.py`۔ اگر نصب شدہ فائل مختلف ہو تو دونوں رنز کے لیے اس ترتیب کو متعین کردہ فائل کی مقامی نقل پر سیٹ کریں۔ دو ریکارڈ شدہ
لاگز میں سوالات کے متن اور ترتیب کے لحاظ سے متعین کردہ فائل سے مطابقت تھی۔
سوالات کے مجموعے کی متعین کردہ فائل [20 سوالات کا متعین کردہ مجموعہ](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

کمانڈز اسی ماحول میں الگ الگ چلائیں۔ `-i keyb` keyboard
ان پٹ موڈ منتخب کرتا ہے، `--output-mode text` متن کا آؤٹ پٹ منتخب کرتا ہے، `-m` ماڈل منتخب کرتا ہے، اور
`-b` سوالات کی فائل خودکار طور پر چلاتا ہے۔ `--use-neutron` دوسرے رن کے لیے Neutron
provider کی درخواست کرتا ہے۔ Retrieval-augmented generation (RAG),
دونوں رنز میں speech-to-text اور text-to-speech بند ہیں۔

شراکت کنندہ کے پاس دونوں رنز کے CLI اختیارات کا transcript ہے، جس میں Neutron رن کے لیے
`--use-neutron` بھی شامل ہے۔ محفوظ شدہ رپورٹس ترتیبات
اور منتخب providers کی تصدیق کرتی ہیں۔ ذیل کی shell لائنیں ان ترتیبات
اور NXP کے دستاویزی CLI نحو سے ترتیب دی گئی دوبارہ آزمائش کی مثالیں ہیں۔ [NXP کا بینچ مارک موڈ](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP کا Neutron اختیار](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

ہر رن ایک summary JSON اور تفصیلی لاگ بناتا ہے۔ لاگ میں موجود
`Actual ORT Execution Providers` فیلڈ کو دیکھیں، تاکہ `CPUExecutionProvider` پہلے رن میں
اور `NeutronExecutionProvider` دوسرے رن میں موجود ہو۔ ریکارڈ شدہ رنز میں ہر سوال کے لیے ان پٹ اور
تخلیق کردہ tokens کی تعداد بھی یکساں تھی۔ جوابوں کی تعداد تکمیل کی پیمائش کرتی ہے۔
آؤٹ پٹ کے معیار کا جائزہ نہیں لیا گیا۔

### ریکارڈ شدہ Danube نتائج

پہلی token تک پہنچنے کا وقت (TTFT) وہ تاخیر ہے جو LLM کی درخواست شروع کرنے اور
پہلی تخلیق کردہ token موصول ہونے کے درمیان ہوتی ہے۔ وینڈر کی generation rate آؤٹ پٹ tokens
کی تعداد کو TTFT کے بعد کے پروسیسنگ وقت سے تقسیم کرتی ہے۔ LLM پروسیسنگ کا وقت پورے
جواب کا احاطہ کرتا ہے، جس میں TTFT بھی شامل ہے۔ Initialization وہ وقت ہے جو سوالات چلانے سے پہلے
LLM تیار کرنے میں لگتا ہے۔ نظام کی اوسط میموری پورے بورڈ پر محیط ہوتی ہے، جس میں
آپریٹنگ سسٹم اور دیگر چلتے ہوئے پروسیس شامل ہیں۔

| میٹرک | CPU ترتیب | Neutron ترتیب |
| --- | ---: | ---: |
| مکمل کیے گئے جوابات | 20/20 | 20/20 |
| اوسط TTFT | 0.37 s | 0.19 s |
| اوسط generation rate | 10.54 tokens/فی سیکنڈ | 14.08 tokens/فی سیکنڈ |
| فی سوال LLM پروسیسنگ کا اوسط وقت | 9.37 s | 6.95 s |
| LLM کی initialization کا وقت | 37.51 s | 221.14 s |
| استعمال شدہ نظامی میموری کی اوسط (NXP کے بتائے مطابق MB) | 2,269.86 | 4,118.57 |

نتائج کے فولڈر میں اصل ریکارڈنگز سے نقل کی گئی پانچ فائلیں اور
ہر سوال کے لیے اخذ کردہ ایک JSON شامل ہے۔ [CPU کی خلاصہ رپورٹ](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
اور [Neutron کی خلاصہ رپورٹ](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) وینڈر کا
JSON آؤٹ پٹ محفوظ رکھتی ہیں۔ [ہر سوال کے لیے اخذ کردہ ڈیٹا](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
ان پٹ اور آؤٹ پٹ tokens کی تعداد، پروسیسنگ کا وقت، generation rate،
اور متعین کردہ سوالات کی فائل کی ترتیب کے مطابق دونوں لاگز سے TTFT نقل کرتا ہے۔

### ریکارڈ کیے گئے شواہد کا دائرۂ کار

لاگز دونوں ریکارڈ شدہ رنز کے لیے ایپلیکیشن کے منتخب کردہ پرووائیڈرز کی تصدیق کرتے ہیں۔
بینچ مارک آرکائیو انفرادی آپریٹرز کی جگہ، آزادانہ
NPU سرگرمی، اور آغاز کے وقت مختص ہونے والی میموری کی تفصیلات کی تصدیق نہیں کرتا۔ طے شدہ سوالات
اور ریکارڈ شدہ ONNX Runtime بلڈ ورک لوڈ اور رن ٹائم کی شناخت کرتے ہیں۔ بالکل اسی
انسٹالیشن کو دہرانے کے لیے وینڈر پیکیج کا ریویژن اور
انکرپٹڈ ماڈل کا چیکسم بھی درکار ہے۔

## نتائج کی تشریح

- ملتے جلتے Danube رنز میں، Neutron کی ترتیب میں اوسط TTFT کم اور اوسط
  جنریشن تھروپٹ زیادہ تھا، جبکہ آغاز میں زیادہ وقت لگا اور اوسط سسٹم
  میموری کا استعمال زیادہ تھا۔ یہ مشاہدات ہر ترتیب کے ایک ایک رن سے حاصل ہوئے ہیں۔ ایک انٹرایکٹو ایپ کی منصوبہ بندی کرتے وقت
  ہر سوال کی لیٹنسی سے آغاز کی لاگت کو الگ رکھ کر دیکھیں۔
- تھروپٹ کا موازنہ صرف ان دو Danube ترتیبات کے درمیان کریں۔ llama.cpp کے
  مراحل میں ایک مختلف ماڈل، کوانٹائزیشن فارمیٹ، رن ٹائم اور ورک لوڈ استعمال ہوتا ہے۔
  Danube کی پورے سسٹم کی اوسط میموری اور llama.cpp کی نمونے سے حاصل کردہ پراسیس کی زیادہ سے زیادہ میموری بھی
  مختلف چیزیں ناپتی ہیں۔

## اختیاری میزبان مشق: Qwen کو تبدیل کریں Q4_K_M

Q4_K_M میں یہ اپ اسٹریم پر مبنی تبدیلی کی مثال لینکس ورک سٹیشن کے لیے ہے۔ اس
لیب کے لیے تبدیلی کا عمل شروع سے آخر تک نہیں چلایا گیا۔ ریکارڈ شدہ بینچ مارک میں
اوپر SHA-256 سے شناخت کردہ، مقامی طور پر آزمودہ GGUF استعمال ہوتا ہے۔ طے شدہ Qwen ویٹس تیار کریں،
تبدیلی کے انحصارات انسٹال کریں، اور بلڈ تیار کریں `llama-quantize` سے
طے شدہ llama.cpp سورس، اس کی رہنمائی کے مطابق۔ کمانڈز سورس
چیک آؤٹ سے چلائیں۔
[طے شدہ Qwen ویٹس](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [طے شدہ llama.cpp تبدیلی کی رہنمائی](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

اگر آپ اسے اپنے بورڈ پر آزمائیں تو نئی فائل کا اپنا چیکسم اور پیمائشیں استعمال کریں۔

[ماڈیول 04 پر واپس جائیں](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->