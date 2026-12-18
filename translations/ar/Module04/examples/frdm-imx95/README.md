# مختبر اختياري: تشغيل نماذج اللغة المكمّمة على NXP FRDM-i.MX95

يستخدم هذا المختبر الاختياري لوحة NXP FRDM-i.MX95 لقياس الاستدلال المحلي على
Linux مضمّن. يعمل كل مسار بشكل مستقل، لذا يمكنك إكمال أيٍّ منهما.
تأتي النتائج من عمليات التقاط على لوحة فعلية. أما الإعدادات وأمثلة التشغيل في
هذا الدليل فهي تعليمات لإعادة الإنتاج. ولم تُعَد جميع التعليمات
على اللوحة.

- **المسار A** يبني llama.cpp ويشغّل نموذج Qwen2.5-0.5B-Instruct بتنسيق GGUF على
  وحدة المعالجة المركزية ARM64. ستقيس معالجة المطالبة وتوليد النص وذاكرة العملية.
- **المسار B** يشغّل نموذج ONNX نفسه، المعبأ مسبقًا باسم Danube-500M-q8، ومجموعة الأسئلة
  مرتين في NXP eIQ GenAI Flow. ستقارن إعدادات مزوّد التنفيذ CPU وNeutron.
  للتنفيذ.

يطبّق هذا المختبر، الذي أسهم به المجتمع، [خيارات التكميم وتنسيق النموذج](../../01.Introduce.md)
و [سير عمل بناء llama.cpp وتشغيله](../../02.Llamacpp.md) على Linux مضمّن.
يتناول [درس Olive](../../03.MicrosoftOlive.md) تحسين ONNX واختيار المزوّد.
يبدأ هذا المختبر بنموذج عبأته NXP مسبقًا. استخدم
[درس تركيب سير العمل](../../06.workflow-synthesis.md) لربط القياسات
بمتطلباتك الخاصة لزمن الاستجابة ومعدل النقل والذاكرة.

![عبئا استدلال على لوحة FRDM-i.MX95 واحدة. يشغّل llama.cpp ملف Q4_K_M GGUF على وحدة المعالجة المركزية ARM64. ويشغّل eIQ GenAI Flow نموذج ONNX مُعبأً بتكميم q8 مع اختيار مزوّد التنفيذ CPU أو Neutron.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## المتطلبات المسبقة للوحة والإعداد المسجّل

ابدأ بلوحة FRDM-i.MX95 تعمل بنظام NXP Linux ويمكن الوصول إليها عبر shell.
استخدم دليل NXP الخاص بـ FRDM-IMX95 لتثبيت حزمة دعم اللوحة أو إقلاعها ((BSP)) على
لوحة جديدة. يحتاج المسار A إلى مترجم C لـ AArch64/ولغتي C++ وCMake على اللوحة.
يمكن تنزيل أرشيف المصدر والنموذج على محطة عمل Linux، ثم
نقلهما إلى اللوحة. [دليل البدء باستخدام NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| الخاصية | الإعدادات وفقًا لملاحظات لوحة المساهم وسجلات قياس الأداء |
| --- | --- |
| اللوحة | NXP FRDM-IMX95 rev2.0 (AArch64) |
| توزيعة Linux | NXP i.MX Distro 6.18-wrynose |
| النواة | `6.18.37-2.1.0-g6e694eda40aa` |
| ذاكرة RAM وذاكرة swap الظاهرتان لنظام Linux | ذاكرة RAM بسعة 7.5 GiB، من دون swap |
| مخصّص الذاكرة المتجاورة ((CMA)) | `CmaTotal: 5177344 kB` كما يعرضهما Linux |
| جهاز Neutron والبرنامج الثابت | `/dev/neutron0` موجود، والبرنامج الثابت `3.2.1-0X0bcd547b` |
| وقت تشغيل ONNX من المورّد | 1.24.3، معرّف بناء `2412fcb81` |

استخدم فحوصات القراءة فقط هذه لمقارنة لوحتك بالإعداد المسجّل:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### المتطلبات المسبقة لـ Neutron

توثّق NXP دعم Neutron لنماذج LLM على i.MX95 B0 مع BSP متوافق،
وشجرة أجهزة مفعّلة لـ Neutron، ووقت تشغيل ONNX الخاص بـ BSP، وCMA موسّع.
إعدادات DTB وU-Boot الدقيقة المستخدمة في عمليات التشغيل المسجّلة غير معروفة.
`imx95-15x15-frdm-neutron.dtb` هو هدف في مصدر نواة NXP المطابق.
لا يكفي اسم الهدف وحده لتحديد ما أقلعت به اللوحة. اتبع
تعليمات BSP الخاصة بلوحتك إذا كانت الصورة الحالية تحتاج إلى تفعيل Neutron.
يمكن تشغيل أعباء عمل CPU بشكل مستقل عن Neutron.
[استكشاف أخطاء NXP Neutron وإصلاحها](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [هدف DTB لنواة NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## المسار A: تشغيل Qwen2.5-0.5B-Instruct باستخدام llama.cpp

### تنزيل المصدر والنموذج

استخدم قياس الأداء على اللوحة أرشيف Git لـ llama.cpp عند الإيداع
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. ويعرض الملف التنفيذي الذي جرى التقاطه
`build_commit: "unknown"` لأن الأرشيف لا يتضمن سجل Git. ويبلغ SHA-256 لأرشيف المصدر
المسجّل
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. وقد يختلف أرشيف
أُعيد إنشاؤه بإصدار مختلف من Git أو أداة ضغط عن الأرشيف الأصلي في قيمة تجزئة
الملف. [مصدر llama.cpp المثبّت](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

يشرح إصدار [llama.cpp v1.1.1 الأحدث](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
أعلام المختبر `llama-cli` ‎ (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) و `llama-bench` ‎ (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) في مراجع
[واجهة سطر الأوامر](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
و [قياس الأداء](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
لكن لم يُختبر على اللوحة، وقد تختلف نتائجه.

يُبقي نموذج صغير مضبوط للتعليمات متطلبات القرص وذاكرة RAM منخفضة في
تمرين وحدة المعالجة المركزية. Q4_K_M يستخدم تكميم 4 بت لكثير من الأوزان ودقة أعلى
لموترات مختارة. يبلغ حجم GGUF ‏491,400,032 بايت. ويذكر قياس الأداء
أن عدد المعلمات 630,167,424، وأن `model_size` ‎485,452,288
بايت هي حجم بيانات الموترات. ويقيس حجم الملف وذاكرة العملية أشياء
مختلفة، ومنها البيانات الوصفية للنموذج على القرص وعمليات تخصيص وقت التشغيل في
الذاكرة.

يُعرّف ملف GGUF الذي اختُبر محليًا بواسطة SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
ويعلن تنزيل Qwen المثبّت قيمة SHA-256 نفسها وعدد البايتات نفسه. أما
الموزّع الأصلي ومسار تنزيل النسخة الموجودة على اللوحة فلم يتم التحقق منهما.
[بيانات الملف الوصفية المثبّتة لـ Qwen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

تعيد أوامر الحصول على الملفات هذه إنشاء أرشيف المصدر وتنزيل النموذج
المطابق لقيمة التحقق. شغّلها على محطة عمل Linux، ثم انسخ
`llama-source.tar.gz` وGGUF إلى `$HOME/imx95-lab` على اللوحة.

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

### التحقق من النموذج وبناء llama.cpp

تحقّق على اللوحة من ملف GGUF الذي نزّلته أو نقلته. تابع عندما
`sha256sum` يعرض `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

تضبط الأوامر أدناه بناء إصدار Release لوحدة المعالجة المركزية وتبني الهدفين
`llama-cli` و `llama-bench` . هذه خطوات لإعادة الإنتاج تستند إلى
المصدر المثبّت. ولم يكن أمر البناء الأصلي متاحًا.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### تشغيل مطالبة تجريبية

استخدم shell ودليل العمل نفسيهما في بقية أوامر المسار A.
هذا اختبار توضيحي سريع لواجهة سطر الأوامر المثبّتة. أما النتائج التي جرى التقاطها
فتأتي من `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### قياس معدل النقل

يسجل نص قياس الأداء للمساهم
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`‎، حيث
`<local GGUF>` يمثل مسار النموذج على اللوحة. يستخدم المثال القابل للتشغيل أدناه
الخيارات نفسها مع مسارات المختبر. ويُختبر كل من مطالبة من 128 رمزًا
وتوليد من 64 رمزًا في مرحلة منفصلة، خمس مرات وباستخدام أربعة خيوط. [توثيق llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| المرحلة | متوسط الرموز/في الثانية | الانحراف المعياري، الرموز/في الثانية |
| --- | ---: | ---: |
| معالجة مطالبة من 128 رمزًا | 18.389055 | 0.004735 |
| توليد 64 رمزًا | 11.970925 | 0.003726 |

أفاد التشغيل باستخدام الواجهة الخلفية لوحدة المعالجة المركزية. كل قيمة متوسط خمس مرات تكرار
للاختبار الخاص بها. ويصف الانحراف المعياري مقدار تفاوت المعدلات الخمسة.
لا تتضمن مرحلتا قياس الأداء قياسًا تفاعليًا للزمن حتى أول رمز
(TTFT). [JSON لمعدل النقل](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### قياس ذاكرة العملية

سجّل تشغيل منفصل على اللوحة تكرارًا واحدًا لكل مرحلة، مع أخذ `VmHWM` عينات.
حلقة الاستطلاع والفاصل الزمني البالغ 0.2 ثانية أدناه إعادة بناء. أما
الحلقة والفاصل الأصليان فلم يتم التحقق منهما. `VmHWM` هو الحد الأقصى الذي بلغته حتى الآن لحجم مجموعة المقيمات
(RSS) للعملية. ويسمّيه Linux `kB` ويعرضه بوحدات
1,024 بايت ((KiB).).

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

كانت أعلى عينة مسجّلة **758,624 KiB ((740.84 MiB).)**. ينتهي أخذ العينات
عند خروج العملية، لذا أبلغ عن الحد الأقصى الذي رصدته. وقد أعادت
`/usr/bin/time -v` على اللوحة قيمة صفر لـ RSS في هذه الصورة، وتستخدم هذه النتيجة
ال `/proc` عينات.
[JSON لتشغيل قياس الذاكرة](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [عينات VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## المسار B: قياس أداء نموذج Danube-500M-q8 المعبأ من NXP

### التحقق من بيئة المورّد

ثبّت NXP eIQ GenAI Flow ونموذج Danube-500M-q8 المعبأ معه وفقًا
لتعليمات المورّد الخاصة بـ BSP. توفر NXP نموذج ONNX نفسه المعبأ بتنسيق INT8
لكلا الإعدادين. ويُعد الإصدار العام المرتبط مرجعًا للإعداد.
مراجعة الحزمة وقيمة التحقق للنموذج المشفّر في
عمليات التشغيل المسجّلة غير معروفتين. ولم يتم التحقق من تثبيت جديد لهذا المختبر.
[دليل التثبيت من NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

شغّل فحوصات ما قبل التشغيل من دليل العرض التوضيحي المثبّت. إذا
ثبّت باستخدام `./install.sh --venv`، فشغّل أولًا `source ./venv/bin/activate`.
أما في التثبيت الافتراضي على مستوى النظام، فشغّل الفحوصات مباشرةً. وإذا
اخترت إصدار Python باستخدام `--python`فاستخدم ذلك المفسّر لفحص
وقت تشغيل ONNX.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

أفاد المساهم بوجود كل من `CPUExecutionProvider` و
`NeutronExecutionProvider` في بيئة المورّد. وفي تشغيل Neutron،
استخدم وقت تشغيل ONNX الذي يوفّره BSP، وتحقق من أنه يتيح المزوّد.
[استكشاف أخطاء وقت تشغيل NXP وإصلاحها](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### تشغيل الأسئلة نفسها باستخدام كلا المزوّدين

تحقّق من ملف الأسئلة الذي اختاره `benchmark_questions_file` في eIQ GenAI
Flow، وهو `config.py`. إذا اختلف الملف المثبّت، فغيّر ذلك الإعداد ليشير إلى
نسخة محلية من الملف المثبّت في كلا التشغيلين. وتطابق السجلان الملتقطان في نص
الأسئلة وترتيبها مع الملف المثبّت. [مجموعة الأسئلة العشرين المثبّتة](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

شغّل الأمرين كلًّا على حدة في البيئة نفسها. `-i keyb` يحدّد
وضع الإدخال عبر لوحة المفاتيح، ويحدّد `--output-mode text` إخراج النص، ويحدّد `-m` النموذج، و
`-b` يشغّل ملف الأسئلة تلقائيًا. `--use-neutron` يطلب
مزوّد Neutron للتشغيل الثاني. ويكون التوليد المعزّز بالاسترجاع ((RAG)،),
وتحويل الكلام إلى نص، وتحويل النص إلى كلام، معطّلة في كلا التشغيلين.

لدى المساهم نص لسطر الأوامر يبيّن خيارات التشغيلين، بما فيها
`--use-neutron` لتشغيل Neutron. وتؤكد التقارير المؤرشفة الإعدادات
ومزوّدي التنفيذ المحددين. أما أوامر shell أدناه فهي أمثلة لإعادة الإنتاج
جُمعت من تلك الإعدادات ومن صياغة سطر الأوامر الموثّقة من NXP. [وضع قياس الأداء من NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [خيار NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

ينتج كل تشغيل ملخص JSON وسجلًا تفصيليًا. تحقّق من حقل
`Actual ORT Execution Providers` في السجل بحثًا عن `CPUExecutionProvider` في التشغيل الأول و
في التشغيل الثاني. كما تطابقت عمليات التشغيل المسجّلة في `NeutronExecutionProvider` مدخلات كل سؤال وعدد الرموز المولّدة. وتقيس أعداد الاستجابات
الإكمال. أما جودة المخرجات فلم تُقيّم.
‎

### نتائج Danube المسجّلة

الزمن حتى أول رمز ((TTFT)) هو التأخير بين بدء طلب LLM واستلام
أول رمز مولّد. ويقسم معدل التوليد لدى المورّد عدد رموز المخرجات
على زمن المعالجة بعد TTFT. ويغطي زمن معالجة LLM الاستجابة بأكملها،
بما فيها TTFT. أما التهيئة فهي الزمن اللازم لإعداد LLM قبل تشغيل
الأسئلة. ويشمل متوسط ذاكرة النظام اللوحة بأكملها، بما فيها
نظام التشغيل والعمليات الأخرى قيد التشغيل.

| المقياس | إعداد CPU | إعداد Neutron |
| --- | ---: | ---: |
| الاستجابات المكتملة | 20/20 | 20/20 |
| متوسط TTFT | 0.37 ثانية | 0.19 ثانية |
| متوسط معدل التوليد | 10.54 رمزًا/في الثانية | 14.08 رمزًا/في الثانية |
| متوسط زمن معالجة LLM لكل سؤال | 9.37 ثانية | 6.95 ثانية |
| زمن تهيئة LLM | 37.51 ثانية | 221.14 ثانية |
| متوسط ذاكرة النظام المستخدمة (ميغابايت، بحسب ما أبلغت به NXP) | 2,269.86 | 4,118.57 |

يحتوي مجلد النتائج على خمسة ملفات نُسخت من عمليات الالتقاط الأصلية، وعلى
ملف JSON مشتق لكل سؤال. ويحافظ [ملخص CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
و [ملخص Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) على مخرجات المورّد بصيغة
JSON. أما [البيانات المشتقة لكل سؤال](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
فتنسخ أعداد رموز الإدخال والإخراج وزمن المعالجة ومعدل التوليد،
وTTFT من السجلين وفق ترتيب ملف الأسئلة المثبّت.

### نطاق الأدلة المسجّلة

تؤكد السجلات موفّري التنفيذ اللذين اختارهما التطبيق في التشغيلين المسجّلين.
لا يتيح أرشيف الاختبار التحقق من موضع كل عامل على حدة، أو
نشاط NPU المستقل، أو تفاصيل تخصيص الذاكرة عند بدء التشغيل. وتحدد الأسئلة المثبّتة
وبنية ONNX Runtime المسجّلة عبء العمل وبيئة التشغيل. ويتطلب تكرار
التثبيت نفسه أيضًا معرفة مراجعة حزمة المورّد و
المجموع الاختباري للنموذج المشفّر.

## تفسير النتائج

- في تشغيلَي Danube المتطابقين، حقق إعداد Neutron متوسطًا أقل لزمن TTFT ومعدل إنتاج أعلى
  لمتوسط التوليد، مع تهيئة أطول واستخدام أعلى لمتوسط ذاكرة النظام.
  تستند هذه الملاحظات إلى تشغيل واحد لكل إعداد. ضع تكلفة بدء التشغيل
  في الحسبان بصورة منفصلة عن زمن الاستجابة لكل سؤال عند التخطيط لتطبيق تفاعلي.
- احصر مقارنات معدل الإنتاج ضمن إعدادَي Danube هذين. تستخدم مراحل llama.cpp
  نموذجًا مختلفًا وتنسيق تكميم مختلفًا وبيئة تشغيل وعبء عمل مختلفين.
  كما أن متوسط الذاكرة على مستوى النظام في Danube والذروة المقاسة لعملية llama.cpp
  يقيسان أمرين مختلفين.

## تمرين اختياري على المضيف: تحويل Qwen إلى Q4_K_M

مثال التحويل هذا المستند إلى المصدر الأصلي مخصّص لمحطة عمل Linux. لم يُنفّذ
التحويل من البداية إلى النهاية في هذا المختبر. يستخدم الاختبار المسجّل
ملف GGUF الذي اختُبر محليًا والمحدد ببصمة SHA-256 أعلاه. جهّز أوزان Qwen المثبّتة،
وثبّت تبعيات التحويل، وابنِ `llama-quantize` من
مصدر llama.cpp المثبّت باتباع دليله. نفّذ الأوامر من
مجلد نسخة المصدر.
[أوزان Qwen المثبّتة](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [دليل تحويل llama.cpp المثبّت](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

استخدم البصمة الاختبارية والقياسات الخاصة بالملف الجديد إذا جرّبته على لوحتك.

[العودة إلى الوحدة 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->