# वैकल्पिक प्रयोगशाला: NXP FRDM-i.MX95 मा क्वान्टाइज गरिएका भाषा मोडेलहरू चलाउनुहोस्

यो वैकल्पिक प्रयोगशालामा एम्बेडेड
Linux मा स्थानीय इन्फरेन्स मापन गर्न NXP FRDM-i.MX95 प्रयोग गरिन्छ। प्रत्येक मार्ग स्वतन्त्र रूपमा काम गर्छ, त्यसैले तपाईं कुनै एउटा पूरा गर्न सक्नुहुन्छ।
नतिजाहरू भौतिक बोर्डबाट लिइएका क्याप्चरमा आधारित छन्। यस
गाइडमा दिइएका सेटअप र चलाउने उदाहरणहरू पुनरुत्पादनका निर्देशन हुन्। पूर्ण निर्देशनहरू बोर्डमा पुनः
कार्यान्वयन गरिएका छैनन्।

- **मार्ग A** ले llama.cpp निर्माण गर्छ र ARM64 CPU मा Qwen2.5-0.5B-Instruct GGUF चलाउँछ।
  तपाईंले प्रॉम्प्ट प्रशोधन, पाठ उत्पादन र प्रक्रियाको मेमोरी मापन गर्नुहुनेछ।
- **मार्ग B** ले उही प्याकेज गरिएको Danube-500M-q8 ONNX मोडेल र प्रश्नहरूको सेट
  NXP eIQ GenAI Flow मा दुई पटक चलाउँछ। तपाईंले CPU र Neutron
  execution-provider सेटिङहरूको तुलना गर्नुहुनेछ।

समुदायको योगदानमा आधारित यो प्रयोगशालाले [क्वान्टाइजेसन र मोडेल ढाँचासम्बन्धी विकल्पहरू](../../01.Introduce.md)
र [llama.cpp निर्माण तथा चलाउने कार्यप्रवाह](../../02.Llamacpp.md) लाई एम्बेडेड Linux मा लागू गर्छ।
यस [Olive पाठले](../../03.MicrosoftOlive.md) ONNX अनुकूलन र provider
चयनबारे बताउँछ। यो प्रयोगशाला NXP ले पहिले नै प्याकेज गरेको मोडेलबाट सुरु हुन्छ। मापनलाई आफ्नै
[कार्यप्रवाह संश्लेषण पाठ](../../06.workflow-synthesis.md) सँग सम्बन्धित गर्न
आफ्ना latency, throughput र memory आवश्यकताहरू विचार गर्नुहोस्।

![एउटै FRDM-i.MX95 मा दुई इन्फरेन्स कार्यभार। llama.cpp ले ARM64 CPU मा Q4_K_M GGUF चलाउँछ। eIQ GenAI Flow ले CPU वा Neutron execution provider चयन गरी प्याकेज गरिएको q8 ONNX मोडेल चलाउँछ।](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## बोर्डका पूर्वापेक्षा र अभिलेखित सेटअप

NXP Linux चलिरहेको र shell मार्फत पहुँच गर्न सकिने FRDM-i.MX95 बाट सुरु गर्नुहोस्।
नयाँ बोर्डमा board support package ((BSP)) स्थापना गर्न वा बुट गर्न NXP को FRDM-IMX95 मार्गदर्शिका प्रयोग गर्नुहोस्।
नयाँ बोर्डमा AArch64 C/C++ compiler र CMake चाहिन्छ।
स्रोत अभिलेख र मोडेल Linux workstation मा डाउनलोड गरी
बोर्डमा स्थानान्तरण गर्न सकिन्छ। [NXP FRDM-IMX95 सुरु गर्ने मार्गदर्शिका](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| विशेषता | योगदानकर्ताको बोर्ड नोट र बेन्चमार्क अभिलेखबाट प्राप्त कन्फिगरेसन |
| --- | --- |
| बोर्ड | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux वितरण | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| Linux ले देख्ने RAM र swap | 7.5 GiB RAM, swap छैन |
| Contiguous Memory Allocator ((CMA)) | `CmaTotal: 5177344 kB` Linux मा देखाइएअनुसार |
| Neutron उपकरण र फर्मवेयर | `/dev/neutron0` उपलब्ध, फर्मवेयर `3.2.1-0X0bcd547b` |
| Vendor ONNX Runtime | 1.24.3, build commit `2412fcb81` |

आफ्नो बोर्डलाई अभिलेखित सेटअपसँग तुलना गर्न यी पढ्ने-मात्र जाँचहरू प्रयोग गर्नुहोस्:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron का पूर्वापेक्षा

NXP का अनुसार i.MX95 B0 मा LLM समर्थनका लागि मिल्दो BSP,
Neutron-सक्षम device tree, BSP को ONNX Runtime र विस्तारित CMA चाहिन्छ।
अभिलेखित रनमा प्रयोग गरिएको ठ्याक्कै DTB र U-Boot सेटिङहरू अज्ञात छन्।
`imx95-15x15-frdm-neutron.dtb` सम्बन्धित NXP kernel स्रोतमा लक्ष्य हो।
लक्ष्यको नामले मात्र बोर्डले के बुट गरेको थियो भन्ने पहिचान गर्न सकिँदैन।
हालको image मा Neutron सक्षम गर्नुपर्ने भए आफ्नो बोर्डका लागि BSP निर्देशन पालना गर्नुहोस्।
CPU कार्यभारहरू Neutron बाट स्वतन्त्र रूपमा चल्न सक्छन्।
[NXP Neutron समस्या निवारण](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP kernel DTB लक्ष्य](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## मार्ग A: llama.cpp बाट Qwen2.5-0.5B-Instruct चलाउनुहोस्

### स्रोत र मोडेल डाउनलोड गर्नुहोस्

बोर्ड बेन्चमार्कमा llama.cpp commit
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`को Git archive प्रयोग गरिएको थियो। क्याप्चर गरिएको binary ले
`build_commit: "unknown"` देखाउँछ, किनकि archive मा Git इतिहास छैन। अभिलेखित
स्रोत archive को SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`हो। फरक Git वा compression संस्करणले पुनः सिर्जना गरेको archive को
फाइल
ह्यास फरक हुन सक्छ। [निर्धारित llama.cpp स्रोत](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

नयाँ [llama.cpp v1.1.1 release](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
ले प्रयोगशालाका `llama-cli` flags (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) र `llama-bench` flags (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) बारे आफ्ना
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
र [benchmark](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
सन्दर्भहरूमा बताउँछ, तर बोर्डमा परीक्षण गरिएको थिएन र यसको नतिजा फरक हुन सक्छ।

सानो instruction-tuned मोडेलले CPU अभ्यासका लागि डिस्क र RAM को आवश्यकता सीमित
राख्छ। Q4_K_M ले धेरै weights का लागि 4-bit quantization र चयन गरिएका tensors का लागि उच्च
precision प्रयोग गर्छ। GGUF 491,400,032 bytes को छ। बेन्चमार्कले
630,167,424 parameters र `model_size` 485,452,288 bytes को
देखाउँछ, जसले tensor data गणना गर्छ। फाइलको आकार र प्रक्रियाको मेमोरीले फरक-फरक कुराहरू समेट्छन्, जस्तै डिस्कमा मोडेलको metadata र
मेमोरीमा runtime allocations।
।

स्थानीय रूपमा परीक्षण गरिएको GGUF को पहिचान SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
बाट हुन्छ। निश्चित गरिएको Qwen डाउनलोडले उही SHA-256 र byte count प्रकाशित गर्छ।
बोर्डमा प्रयोग गरिएको प्रतिको मूल वितरक र डाउनलोड मार्ग भने प्रमाणित छैन।
[निश्चित गरिएको Qwen फाइलको metadata](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

यी प्राप्ति आदेशहरूले स्रोत archive पुनः सिर्जना गर्छन् र
checksum मिलेको मोडेल डाउनलोड गर्छन्। तिनलाई Linux workstation मा चलाउनुहोस्, त्यसपछि
`llama-source.tar.gz` र GGUF लाई बोर्डको `$HOME/imx95-lab` मा प्रतिलिपि गर्नुहोस्।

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

### मोडेल जाँच्नुहोस् र llama.cpp निर्माण गर्नुहोस्

बोर्डमा डाउनलोड वा स्थानान्तरण गरिएको GGUF जाँच्नुहोस्। जब
`sha256sum` ले `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

देखाउँछ, त्यसपछि अघि बढ्नुहोस्। तलका आदेशहरूले CPU का लागि Release build कन्फिगर गरी
`llama-cli` र `llama-bench` लक्ष्यहरू निर्माण गर्छन्। यी निश्चित गरिएको स्रोतमा आधारित पुनरुत्पादनका चरण हुन्।
मूल build आदेश उपलब्ध थिएन।

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### नमूना prompt चलाउनुहोस्

मार्ग A का बाँकी आदेशहरूका लागि उही shell र कार्य निर्देशिका प्रयोग गर्नुहोस्।
यो निश्चित गरिएको CLI को उदाहरणात्मक smoke test हो। क्याप्चर गरिएका नतिजाहरू
बाट आउँछन् `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### थ्रुपुट मापन गर्नुहोस्

योगदानकर्ताको बेन्चमार्क transcript मा
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`अभिलेखित छ, जहाँ
`<local GGUF>` बोर्डको मोडेल मार्ग जनाउँछ। तलको चलाउन मिल्ने उदाहरण
प्रयोगशालाका मार्गसहित उही विकल्पहरू प्रयोग गर्छ। 128-token prompt र 64-token
उत्पादन परीक्षण अलग-अलग चरण हुन्; प्रत्येकलाई चार threads मा पाँच पटक चलाइएको छ। [llama-bench दस्तावेजीकरण](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| चरण | औसत tokens/प्रति सेकेन्ड | मानक विचलन, tokens/प्रति सेकेन्ड |
| --- | ---: | ---: |
| Prompt प्रशोधन, 128 tokens | 18.389055 | 0.004735 |
| उत्पादन, 64 tokens | 11.970925 | 0.003726 |

रनले CPU backend प्रयोग भएको देखायो। प्रत्येक मान आफ्नै परीक्षणका पाँच पुनरावृत्तिको
औसत हो। मानक विचलनले पाँच दरहरू कति फरक थिए भन्ने देखाउँछ।
यी बेन्चमार्क चरणमा अन्तरक्रियात्मक time-to-first-token
मापन समावेश छैन। [Throughput JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### प्रक्रियाको मेमोरी मापन गर्नुहोस्

बोर्डमा गरिएको छुट्टै रनमा प्रत्येक चरणको एक पुनरावृत्ति र `VmHWM` नमुनाहरू अभिलेख गरिए।
तलको polling loop र 0.2-सेकेन्डको अन्तर पुनर्निर्माण हुन्।
मूल loop र अन्तर प्रमाणित छैनन्। `VmHWM` प्रक्रियाको हालसम्मको अधिकतम
resident set size हो। Linux ले यसलाई `kB` लेबल गर्छ र
1,024 bytes ((KiB) को एकाइमा देखाउँछ।).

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

अभिलेखित सबैभन्दा उच्च नमुना **758,624 KiB ((740.84 MiB) थियो।)**. नमुना सङ्कलन
प्रक्रिया बन्द भएपछि रोकिन्छ, त्यसैले आफूले देखेको अधिकतम रिपोर्ट गर्नुहोस्। यस image मा बोर्डको
`/usr/bin/time -v` ले RSS का लागि शून्य फर्कायो, र यो नतिजाले
को `/proc` नमुनाहरू प्रयोग गर्छ।
[मेमोरी रन JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM नमुनाहरू](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## मार्ग B: NXP को प्याकेज गरिएको Danube-500M-q8 मोडेल बेन्चमार्क गर्नुहोस्

### विक्रेताको वातावरण जाँच्नुहोस्

आफ्नो BSP का लागि विक्रेताको निर्देशन प्रयोग गरी NXP eIQ GenAI Flow र यसको प्याकेज गरिएको Danube-500M-q8 मोडेल
स्थापना गर्नुहोस्। NXP ले दुवै सेटिङका लागि उही प्याकेज गरिएको INT8 ONNX
मोडेल उपलब्ध गराउँछ। लिङ्क गरिएको सार्वजनिक release सेटअप सन्दर्भ हो।
अभिलेखित रनमा प्रयोग गरिएको प्याकेज संशोधन र गुप्तिकृत मोडेलको checksum
अज्ञात छन्। यो प्रयोगशालाका लागि नयाँ स्थापना प्रमाणित गरिएको थिएन।
[NXP स्थापना मार्गदर्शिका](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

स्थापित demonstrator निर्देशिकाबाट preflight जाँच चलाउनुहोस्। यदि तपाईंले
सँग स्थापना गर्नुभएको हो भने, `./install.sh --venv`पहिले चलाउनुहोस्। `source ./venv/bin/activate`.
पूर्वनिर्धारित system-wide स्थापनाका लागि जाँचहरू सिधै चलाउनुहोस्। यदि तपाईंले
सँग Python संस्करण चयन गर्नुभएको हो भने, `--python`ONNX Runtime जाँचका लागि त्यही interpreter
प्रयोग गर्नुहोस्।

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

योगदानकर्ताले विक्रेताको वातावरणमा दुवै `CPUExecutionProvider` र
`NeutronExecutionProvider` रहेको बताए। Neutron रनका लागि,
BSP ले उपलब्ध गराएको ONNX Runtime प्रयोग गर्नुहोस् र यसले provider उपलब्ध गराएको जाँच गर्नुहोस्।
[NXP runtime समस्या निवारण](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### दुवै provider सँग उही प्रश्नहरू चलाउनुहोस्

eIQ GenAI `benchmark_questions_file` Flow को
ले चयन गरेको प्रश्न फाइल जाँच्नुहोस्। `config.py`यदि स्थापित फाइल फरक छ भने, दुवै रनका लागि त्यो सेटिङलाई निश्चित गरिएको फाइलको स्थानीय प्रतिमा देखाउनुहोस्।
दुवै क्याप्चर गरिएका log मा प्रश्नको पाठ र क्रम निश्चित गरिएको
फाइलसँग मेल खाएका थिए। [निश्चित गरिएको 20-प्रश्नको सेट](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

उही वातावरणमा आदेशहरू अलग-अलग चलाउनुहोस्। `-i keyb` ले keyboard
input mode, `--output-mode text` ले text output, `-m` ले मोडेल चयन गर्छ, र
`-b` ले प्रश्न फाइल स्वचालित रूपमा चलाउँछ। `--use-neutron` ले दोस्रो रनका लागि Neutron
provider माग गर्छ। Retrieval-augmented generation ((RAG),),
speech-to-text र text-to-speech दुवै रनमा बन्द छन्।

योगदानकर्तासँग दुवै रनका CLI विकल्पहरूको transcript छ, जसमा
`--use-neutron` Neutron रनका लागि पनि समावेश छ। संग्रहित रिपोर्टहरूले सेटिङहरू
र चयन गरिएका provider पुष्टि गर्छन्। तलका shell लाइनहरू ती सेटिङ र NXP को दस्तावेजीकृत CLI syntax बाट तयार गरिएका
पुनरुत्पादनका उदाहरण हुन्। [NXP benchmark mode](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron विकल्प](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

प्रत्येक रनले summary JSON र विस्तृत log तयार गर्छ। log को
`Actual ORT Execution Providers` field मा `CPUExecutionProvider` पहिलो
रनका लागि र `NeutronExecutionProvider` दोस्रोमा байгаа कुरा जाँच्नुहोस्। अभिलेखित रनहरूमा प्रत्येक प्रश्नका input र generated token गणना पनि
मेल खाएका थिए। प्रतिक्रिया गणनाले completion मापन गर्छ।
आउटपुटको गुणस्तर मूल्याङ्कन गरिएको छैन।

### अभिलेखित Danube नतिजाहरू

पहिलो token सम्मको समय ((TTFT)) LLM अनुरोध सुरु गरेको समयदेखि
पहिलो उत्पन्न token प्राप्त हुँदासम्मको ढिलाइ हो। विक्रेताको generation rate ले आउटपुट token
गणनालाई TTFT पछिको प्रशोधन समयले भाग गर्छ। LLM प्रशोधन समयले TTFT सहित पूरा प्रतिक्रिया समेट्छ।
प्रारम्भिकरण भनेको प्रश्नहरू चलाउनुअघि LLM तयार पार्न लाग्ने समय हो। औसत प्रणाली मेमोरीले
अपरेटिङ सिस्टम र चलिरहेका अन्य प्रक्रियासहित सम्पूर्ण बोर्डलाई समेट्छ।
।

| मापन | CPU सेटिङ | Neutron सेटिङ |
| --- | ---: | ---: |
| पूरा भएका प्रतिक्रियाहरू | 20/20 | 20/20 |
| औसत TTFT | 0.37 s | 0.19 s |
| औसत generation rate | 10.54 tokens/प्रति सेकेन्ड | 14.08 tokens/प्रति सेकेन्ड |
| प्रति प्रश्न औसत LLM प्रशोधन समय | 9.37 s | 6.95 s |
| LLM प्रारम्भिकरण समय | 37.51 s | 221.14 s |
| प्रयोग गरिएको औसत प्रणाली मेमोरी (NXP ले रिपोर्ट गरेअनुसार MB) | 2,269.86 | 4,118.57 |

नतिजा फोल्डरमा मूल क्याप्चरबाट प्रतिलिपि गरिएका पाँच फाइल र
प्रति-प्रश्नबाट व्युत्पन्न एउटा JSON छ। [CPU सारांश](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
र [Neutron सारांश](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) ले विक्रेताको
JSON आउटपुट सुरक्षित राख्छ। [प्रति-प्रश्नबाट व्युत्पन्न डेटा](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
ले निश्चित गरिएको प्रश्न फाइलको क्रमअनुसार दुवै log बाट input र output token गणना, प्रशोधन समय, generation rate
र TTFT प्रतिलिपि गर्छ।

### क्याप्चर गरिएको प्रमाणको दायरा

लगहरूले रेकर्ड गरिएका दुई रनमा अनुप्रयोगले चयन गरेका प्रदायकहरू पुष्टि गर्छन्।
बेन्चमार्क अभिलेखले व्यक्तिगत अपरेटर कहाँ राखिएका थिए, स्वतन्त्र
NPU गतिविधि र सुरुआती आवंटनका विवरणहरू पुष्टि गर्दैन। निश्चित गरिएका प्रश्नहरू
र रेकर्ड गरिएको ONNX Runtime बिल्डले कार्यभार र रनटाइम पहिचान गर्छन्। ठ्याक्कै
उही स्थापना दोहोर्‍याउन विक्रेता प्याकेजको संशोधन र
इन्क्रिप्ट गरिएको मोडेलको चेकसम पनि आवश्यक हुन्छ।

## नतिजाहरूको अर्थ लगाउनुहोस्

- मिल्दो Danube रनहरूमा, Neutron सेटिङमा औसत TTFT कम र औसत
  जेनेरेसन थ्रुपुट बढी थियो, तर इनिशियलाइजेसन लामो र औसत प्रणाली
  मेमोरी प्रयोग बढी थियो। यी अवलोकनहरू प्रत्येक सेटिङमा गरिएको एउटा रनबाट आएका हुन्। अन्तरक्रियात्मक एपको योजना बनाउँदा
  प्रति-प्रश्न विलम्बताबाट सुरुआती लागतलाई अलग्गै विचार गर्नुहोस्।
- थ्रुपुटको तुलना यी दुई Danube सेटिङहरूबीच मात्र गर्नुहोस्। llama.cpp का
  चरणहरूमा फरक मोडेल, क्वान्टाइजेसन ढाँचा, रनटाइम र कार्यभार प्रयोग भएका छन्।
  Danube को प्रणालीव्यापी औसत मेमोरी र llama.cpp को नमुना लिइएको प्रक्रिया-शिखरले पनि
  फरक कुराहरू मापन गर्छन्।

## ऐच्छिक होस्ट अभ्यास: Qwen लाई Q4_K_M

अपस्ट्रिममा आधारित यो रूपान्तरण उदाहरण Linux वर्कस्टेसनका लागि हो।
यस प्रयोगशालाका लागि रूपान्तरण सुरुदेखि अन्त्यसम्म चलाइएको थिएन। क्याप्चर गरिएको बेन्चमार्कले माथि SHA-256 द्वारा पहिचान गरिएको
स्थानीय रूपमा परीक्षण गरिएको GGUF प्रयोग गर्छ। निश्चित गरिएका Qwen तौलहरू तयार पार्नुहोस्,
रूपान्तरणका निर्भरताहरू स्थापना गर्नुहोस्, र बिल्ड गर्नुहोस् `llama-quantize` बाट
यसको मार्गदर्शिका प्रयोग गरेर निश्चित गरिएको llama.cpp स्रोत। स्रोत
चेकआउटबाट आदेशहरू चलाउनुहोस्।
[निश्चित गरिएका Qwen तौलहरू](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [निश्चित गरिएको llama.cpp रूपान्तरण मार्गदर्शिका](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

यदि आफ्नो बोर्डमा प्रयास गर्नुभयो भने नयाँ फाइलको आफ्नै चेकसम र मापनहरू प्रयोग गर्नुहोस्।

[मोड्युल ०४ मा फर्कनुहोस्](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->