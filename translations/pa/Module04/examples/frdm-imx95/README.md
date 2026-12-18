# ਵਿਕਲਪਿਕ ਲੈਬ: NXP FRDM-i.MX95 ਉੱਤੇ ਕੁਆਂਟਾਈਜ਼ ਕੀਤੇ ਭਾਸ਼ਾ ਮਾਡਲ ਚਲਾਓ

ਇਹ ਵਿਕਲਪਿਕ ਲੈਬ ਐਂਬੈਡਿਡ ਉੱਤੇ ਸਥਾਨਕ ਇਨਫਰੈਂਸ ਮਾਪਣ ਲਈ NXP FRDM-i.MX95 ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ
Linux। ਹਰ ਮਾਰਗ ਸੁਤੰਤਰ ਤੌਰ ’ਤੇ ਕੰਮ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਤੁਸੀਂ ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕੋਈ ਇੱਕ ਪੂਰਾ ਕਰ ਸਕਦੇ ਹੋ।
ਨਤੀਜੇ ਭੌਤਿਕ ਬੋਰਡ ਤੋਂ ਕੀਤੀਆਂ ਕੈਪਚਰਾਂ ਤੋਂ ਲਏ ਗਏ ਹਨ। ਇਸ ਗਾਈਡ ਵਿੱਚ ਸੈੱਟਅੱਪ ਅਤੇ ਚਲਾਉਣ ਦੀਆਂ ਉਦਾਹਰਨਾਂ
ਦੁਹਰਾਉਣ ਲਈ ਹਦਾਇਤਾਂ ਹਨ। ਪੂਰੀਆਂ ਹਦਾਇਤਾਂ ਨੂੰ ਬੋਰਡ ਉੱਤੇ ਮੁੜ
ਨਹੀਂ ਚਲਾਇਆ ਗਿਆ ਹੈ।

- **ਮਾਰਗ A** llama.cpp ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ ARM64
  CPU ਉੱਤੇ Qwen2.5-0.5B-Instruct GGUF ਚਲਾਉਂਦਾ ਹੈ। ਤੁਸੀਂ ਪ੍ਰੌਂਪਟ ਪ੍ਰੋਸੈਸਿੰਗ, ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਅਤੇ ਪ੍ਰੋਸੈਸ ਮੈਮੋਰੀ ਮਾਪੋਗੇ।
- **ਮਾਰਗ B** ਉਸੇ ਪੈਕੇਜ ਕੀਤੇ Danube-500M-q8 ONNX ਮਾਡਲ ਅਤੇ ਸਵਾਲਾਂ ਦੇ ਸਮੂਹ ਨੂੰ
  NXP eIQ GenAI Flow ਵਿੱਚ ਦੋ ਵਾਰ ਚਲਾਉਂਦਾ ਹੈ। ਤੁਸੀਂ CPU ਅਤੇ Neutron
  ਐਗਜ਼ੀਕਿਊਸ਼ਨ-ਪ੍ਰੋਵਾਈਡਰ ਸੈਟਿੰਗਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋਗੇ।

ਭਾਈਚਾਰੇ ਦੇ ਯੋਗਦਾਨ ਨਾਲ ਬਣੀ ਇਹ ਲੈਬ ਲਾਗੂ ਕਰਦੀ ਹੈ [ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਅਤੇ ਮਾਡਲ ਫਾਰਮੈਟ ਦੀਆਂ ਚੋਣਾਂ](../../01.Introduce.md)
ਅਤੇ [llama.cpp ਬਣਾਉਣ ਅਤੇ ਚਲਾਉਣ ਦਾ ਵਰਕਫਲੋ](../../02.Llamacpp.md) ਐਂਬੈਡਿਡ Linux ਉੱਤੇ।
ਇਹ [Olive ਪਾਠ](../../03.MicrosoftOlive.md) ONNX ਅਨੁਕੂਲਨ ਅਤੇ ਪ੍ਰੋਵਾਈਡਰ
ਦੀ ਚੋਣ ਬਾਰੇ ਹੈ। ਇਸ ਲੈਬ ਦੀ ਸ਼ੁਰੂਆਤ NXP ਵੱਲੋਂ ਪਹਿਲਾਂ ਹੀ ਪੈਕੇਜ ਕੀਤੇ ਮਾਡਲ ਨਾਲ ਹੁੰਦੀ ਹੈ। ਵਰਤੋ
[ਵਰਕਫਲੋ ਸੰਸ਼ਲੇਸ਼ਣ ਪਾਠ](../../06.workflow-synthesis.md) ਮਾਪਾਂ ਨੂੰ ਜੋੜਨ ਲਈ
ਆਪਣੀਆਂ ਲੇਟੈਂਸੀ, ਥਰੂਪੁੱਟ ਅਤੇ ਮੈਮੋਰੀ ਦੀਆਂ ਲੋੜਾਂ ਨਾਲ।

![ਇੱਕ FRDM-i.MX95 ਉੱਤੇ ਦੋ ਇਨਫਰੈਂਸ ਵਰਕਲੋਡ। llama.cpp ਚਲਾਉਂਦਾ ਹੈ Q4_K_M ARM64 CPU ਉੱਤੇ GGUF। eIQ GenAI Flow ਪੈਕੇਜ ਕੀਤਾ q8 ONNX ਮਾਡਲ ਚਲਾਉਂਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ CPU ਜਾਂ Neutron ਐਗਜ਼ੀਕਿਊਸ਼ਨ ਪ੍ਰੋਵਾਈਡਰ ਵਿੱਚੋਂ ਇੱਕ ਚੁਣਿਆ ਜਾਂਦਾ ਹੈ।](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## ਬੋਰਡ ਦੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ ਅਤੇ ਦਰਜ ਕੀਤਾ ਸੈੱਟਅੱਪ

NXP Linux ਚੱਲ ਰਹੇ FRDM-i.MX95 ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ, ਜਿਸਨੂੰ ਸ਼ੈੱਲ ਰਾਹੀਂ ਵਰਤਿਆ ਜਾ ਸਕੇ।
ਬੋਰਡ ਸਪੋਰਟ ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਨ ਜਾਂ ਬੂਟ ਕਰਨ ਲਈ NXP ਦੀ FRDM-IMX95 ਗਾਈਡ (BSP) ਨੂੰ
ਨਵੇਂ ਬੋਰਡ ਉੱਤੇ ਵਰਤੋ। ਮਾਰਗ A ਲਈ ਬੋਰਡ ਉੱਤੇ AArch64 C/C++ ਕੰਪਾਈਲਰ ਅਤੇ CMake ਦੀ ਲੋੜ ਹੈ।
ਸਰੋਤ ਆਰਕਾਈਵ ਅਤੇ ਮਾਡਲ Linux ਵਰਕਸਟੇਸ਼ਨ ਉੱਤੇ ਡਾਊਨਲੋਡ ਕਰਕੇ
ਬੋਰਡ ਉੱਤੇ ਭੇਜੇ ਜਾ ਸਕਦੇ ਹਨ। [NXP FRDM-IMX95 ਸ਼ੁਰੂਆਤੀ ਗਾਈਡ](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| ਵਿਸ਼ੇਸ਼ਤਾ | ਯੋਗਦਾਨਕਰਤਾ ਦੇ ਬੋਰਡ ਨੋਟਸ ਅਤੇ ਬੈਂਚਮਾਰਕ ਰਿਕਾਰਡਾਂ ਅਨੁਸਾਰ ਸੰਰਚਨਾ |
| --- | --- |
| ਬੋਰਡ | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux ਡਿਸਟ੍ਰੀਬਿਊਸ਼ਨ | NXP i.MX Distro 6.18-wrynose |
| ਕਰਨਲ | `6.18.37-2.1.0-g6e694eda40aa` |
| Linux ਵੱਲੋਂ ਦਿਸਦੀ RAM ਅਤੇ ਸਵੈਪ | 7.5 GiB RAM, ਸਵੈਪ ਨਹੀਂ |
| Contiguous Memory Allocator (CMA) | `CmaTotal: 5177344 kB` ਜਿਵੇਂ Linux ਵੱਲੋਂ ਦਿਖਾਇਆ ਗਿਆ |
| Neutron ਡਿਵਾਈਸ ਅਤੇ ਫਰਮਵੇਅਰ | `/dev/neutron0` ਮੌਜੂਦ, ਫਰਮਵੇਅਰ `3.2.1-0X0bcd547b` |
| Vendor ONNX Runtime | 1.24.3, ਬਿਲਡ ਕਮਿਟ `2412fcb81` |

ਆਪਣੇ ਬੋਰਡ ਦੀ ਦਰਜ ਕੀਤੇ ਸੈੱਟਅੱਪ ਨਾਲ ਤੁਲਨਾ ਕਰਨ ਲਈ ਇਹ ਸਿਰਫ਼-ਪੜ੍ਹਨ ਵਾਲੀਆਂ ਜਾਂਚਾਂ ਵਰਤੋ:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron ਦੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ

NXP, ਅਨੁਕੂਲ BSP ਵਾਲੇ i.MX95 B0 ਲਈ Neutron LLM ਸਮਰਥਨ ਦਾ ਦਸਤਾਵੇਜ਼ ਦਿੰਦਾ ਹੈ,
Neutron-ਸਮਰਥਿਤ ਡਿਵਾਈਸ ਟ੍ਰੀ, BSP ਦਾ ONNX Runtime ਅਤੇ ਵਧਾਈ ਹੋਈ CMA ਸਮੇਤ।
ਦਰਜ ਕੀਤੇ ਰਨ ਲਈ ਵਰਤੀਆਂ ਗਈਆਂ ਸਹੀ DTB ਅਤੇ U-Boot ਸੈਟਿੰਗਾਂ ਅਣਜਾਣ ਹਨ।
`imx95-15x15-frdm-neutron.dtb` ਮੇਲ ਖਾਂਦੇ NXP ਕਰਨਲ ਸਰੋਤ ਵਿੱਚ ਇੱਕ ਟਾਰਗੇਟ ਹੈ।
ਸਿਰਫ਼ ਟਾਰਗੇਟ ਦਾ ਨਾਮ ਇਹ ਨਹੀਂ ਦੱਸ ਸਕਦਾ ਕਿ ਬੋਰਡ ਨੇ ਕੀ ਬੂਟ ਕੀਤਾ ਸੀ। ਜੇ ਮੌਜੂਦਾ ਇਮੇਜ ਵਿੱਚ Neutron ਚਾਲੂ ਕਰਨ ਦੀ ਲੋੜ ਹੈ ਤਾਂ
ਆਪਣੇ ਬੋਰਡ ਲਈ BSP ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ।
CPU ਵਰਕਲੋਡ Neutron ਤੋਂ ਸੁਤੰਤਰ ਤੌਰ ’ਤੇ ਚੱਲ ਸਕਦੇ ਹਨ।
[NXP Neutron ਸਮੱਸਿਆ-ਨਿਵਾਰਣ](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP ਕਰਨਲ DTB ਟਾਰਗੇਟ](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## ਮਾਰਗ A: llama.cpp ਨਾਲ Qwen2.5-0.5B-Instruct ਚਲਾਓ

### ਸਰੋਤ ਅਤੇ ਮਾਡਲ ਡਾਊਨਲੋਡ ਕਰੋ

ਬੋਰਡ ਬੈਂਚਮਾਰਕ ਵਿੱਚ llama.cpp ਕਮਿਟ ਦਾ Git ਆਰਕਾਈਵ ਵਰਤਿਆ ਗਿਆ ਸੀ
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. ਕੈਪਚਰ ਕੀਤੀ ਬਾਇਨਰੀ ਰਿਪੋਰਟ ਕਰਦੀ ਹੈ
`build_commit: "unknown"` ਕਿਉਂਕਿ ਆਰਕਾਈਵ ਵਿੱਚ Git ਇਤਿਹਾਸ ਨਹੀਂ ਹੈ। ਦਰਜ ਕੀਤੇ
ਸਰੋਤ ਆਰਕਾਈਵ ਦਾ SHA-256 ਹੈ
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. ਵੱਖਰੇ Git ਜਾਂ ਕੰਪ੍ਰੈਸ਼ਨ ਵਰਜਨ ਨਾਲ
ਦੁਬਾਰਾ ਬਣਾਏ ਆਰਕਾਈਵ ਦਾ ਫਾਈਲ ਹੈਸ਼ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ
। [ਪਿੰਨ ਕੀਤਾ llama.cpp ਸਰੋਤ](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

ਨਵਾਂ [llama.cpp v1.1.1 ਰਿਲੀਜ਼](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
ਲੈਬ ਦੇ `llama-cli` ਫلیگز (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) ਅਤੇ `llama-bench` ਫلیگز (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) ਨੂੰ ਆਪਣੇ
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
ਅਤੇ [ਬੈਂਚਮਾਰਕ](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
ਹਵਾਲਿਆਂ ਵਿੱਚ ਦਰਜ ਕਰਦੀ ਹੈ, ਪਰ ਇਸਨੂੰ ਬੋਰਡ ਉੱਤੇ ਪਰਖਿਆ ਨਹੀਂ ਗਿਆ ਸੀ ਅਤੇ ਇਸਦੇ ਨਤੀਜੇ ਵੱਖਰੇ ਹੋ ਸਕਦੇ ਹਨ।

ਛੋਟਾ, ਨਿਰਦੇਸ਼-ਅਨੁਕੂਲਿਤ ਮਾਡਲ CPU ਅਭਿਆਸ ਲਈ ਡਿਸਕ ਅਤੇ RAM ਦੀਆਂ ਲੋੜਾਂ ਘੱਟ ਰੱਖਦਾ ਹੈ।
। Q4_K_M ਕਈ ਵੇਟਾਂ ਲਈ 4-bit ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਵਰਤਦਾ ਹੈ ਅਤੇ ਚੁਣੇ ਹੋਏ ਟੈਂਸਰਾਂ ਲਈ ਵੱਧ
ਸ਼ੁੱਧਤਾ ਵਰਤਦਾ ਹੈ। GGUF ਦਾ ਆਕਾਰ 491,400,032 bytes ਹੈ। ਬੈਂਚਮਾਰਕ
630,167,424 ਪੈਰਾਮੀਟਰ ਅਤੇ `model_size` 485,452,288 bytes ਦਾ
ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ, ਜੋ ਟੈਂਸਰ ਡੇਟਾ ਗਿਣਦਾ ਹੈ। ਫਾਈਲ ਦਾ ਆਕਾਰ ਅਤੇ ਪ੍ਰੋਸੈਸ ਮੈਮੋਰੀ ਵੱਖ-ਵੱਖ ਚੀਜ਼ਾਂ ਦਾ ਹਿਸਾਬ ਰੱਖਦੇ ਹਨ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਡਿਸਕ ਉੱਤੇ ਮਾਡਲ ਮੈਟਾਡੇਟਾ ਅਤੇ
ਮੈਮੋਰੀ ਵਿੱਚ ਰਨਟਾਈਮ ਅਲੋਕੇਸ਼ਨ ਸ਼ਾਮਲ ਹਨ।
।

ਸਥਾਨਕ ਤੌਰ ’ਤੇ ਪਰਖਿਆ GGUF SHA-256 ਨਾਲ ਪਛਾਣਿਆ ਗਿਆ ਹੈ
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
ਪਿੰਨ ਕੀਤਾ Qwen ਡਾਊਨਲੋਡ ਇਹੋ SHA-256 ਅਤੇ ਬਾਈਟ ਗਿਣਤੀ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਦਾ ਹੈ। ਬੋਰਡ ਵਾਲੀ ਕਾਪੀ ਦਾ
ਮੂਲ ਵਿਤਰਕ ਅਤੇ ਡਾਊਨਲੋਡ ਰਸਤਾ ਹਾਲੇ ਤਸਦੀਕ ਨਹੀਂ ਹੋਏ।
[ਪਿੰਨ ਕੀਤੇ Qwen ਫਾਈਲ ਮੈਟਾਡੇਟਾ](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

ਇਹ ਪ੍ਰਾਪਤੀ ਕਮਾਂਡਾਂ ਸਰੋਤ ਆਰਕਾਈਵ ਮੁੜ ਬਣਾਉਂਦੀਆਂ ਹਨ ਅਤੇ
ਚੈੱਕਸਮ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਮਾਡਲ ਡਾਊਨਲੋਡ ਕਰਦੀਆਂ ਹਨ। ਇਨ੍ਹਾਂ ਨੂੰ Linux ਵਰਕਸਟੇਸ਼ਨ ਉੱਤੇ ਚਲਾਓ, ਫਿਰ
`llama-source.tar.gz` ਅਤੇ GGUF ਨੂੰ ਬੋਰਡ ਉੱਤੇ `$HOME/imx95-lab` ਕਾਪੀ ਕਰੋ।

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

### ਮਾਡਲ ਦੀ ਜਾਂਚ ਕਰੋ ਅਤੇ llama.cpp ਬਣਾਓ

ਬੋਰਡ ਉੱਤੇ ਡਾਊਨਲੋਡ ਕੀਤੇ ਜਾਂ ਟ੍ਰਾਂਸਫਰ ਕੀਤੇ GGUF ਦੀ ਜਾਂਚ ਕਰੋ। ਅੱਗੇ ਤਦੋਂ ਵਧੋ ਜਦੋਂ
`sha256sum` ਰਿਪੋਰਟ ਕਰੇ `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ CPU ਲਈ Release ਬਿਲਡ ਸੰਰਚਿਤ ਕਰਦੀਆਂ ਹਨ ਅਤੇ
`llama-cli` ਅਤੇ `llama-bench` ਟਾਰਗੇਟ ਬਣਾਉਂਦੀਆਂ ਹਨ। ਇਹ
ਪਿੰਨ ਕੀਤੇ ਸਰੋਤ ਉੱਤੇ ਆਧਾਰਿਤ ਦੁਹਰਾਉਣ ਦੇ ਕਦਮ ਹਨ। ਅਸਲ ਬਿਲਡ ਕਮਾਂਡ ਉਪਲਬਧ ਨਹੀਂ ਸੀ।

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### ਨਮੂਨਾ ਪ੍ਰੌਂਪਟ ਚਲਾਓ

ਮਾਰਗ A ਦੀਆਂ ਬਾਕੀ ਕਮਾਂਡਾਂ ਲਈ ਉਹੀ ਸ਼ੈੱਲ ਅਤੇ ਵਰਕਿੰਗ ਡਾਇਰੈਕਟਰੀ ਵਰਤੋ।
ਇਹ ਪਿੰਨ ਕੀਤੇ CLI ਲਈ ਇੱਕ ਉਦਾਹਰਨਾਤਮਕ ਸਮੋਕ ਟੈਸਟ ਹੈ। ਕੈਪਚਰ ਕੀਤੇ ਨਤੀਜੇ
ਤੋਂ ਆਉਂਦੇ ਹਨ `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### ਥਰੂਪੁੱਟ ਮਾਪੋ

ਯੋਗਦਾਨਕਰਤਾ ਦੇ ਬੈਂਚਮਾਰਕ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਵਿੱਚ ਦਰਜ ਹੈ
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, ਜਿੱਥੇ
`<local GGUF>` ਬੋਰਡ ਦੇ ਮਾਡਲ ਪਾਥ ਲਈ ਹੈ। ਹੇਠਾਂ ਦਿੱਤੀ ਚਲਾਈ ਜਾ ਸਕਣ ਵਾਲੀ ਉਦਾਹਰਨ
ਲੈਬ ਦੇ ਪਾਥਾਂ ਨਾਲ ਉਹੀ ਵਿਕਲਪ ਵਰਤਦੀ ਹੈ। 128-ਟੋਕਨ ਪ੍ਰੌਂਪਟ ਅਤੇ 64-ਟੋਕਨ ਜਨਰੇਸ਼ਨ ਟੈਸਟ ਵੱਖਰੇ ਪੜਾਅ ਹਨ, ਹਰ ਇੱਕ ਚਾਰ ਥ੍ਰੈਡਾਂ ਉੱਤੇ ਪੰਜ ਵਾਰ ਚਲਾਇਆ ਜਾਂਦਾ ਹੈ।
। [llama-bench ਦਸਤਾਵੇਜ਼](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| ਪੜਾਅ | ਔਸਤ ਟੋਕਨ/ਸ | ਮਿਆਰੀ ਵਿਵਹਾਰ, ਟੋਕਨ/ਸ |
| --- | ---: | ---: |
| ਪ੍ਰੌਂਪਟ ਪ੍ਰੋਸੈਸਿੰਗ, 128 ਟੋਕਨ | 18.389055 | 0.004735 |
| ਜਨਰੇਸ਼ਨ, 64 ਟੋਕਨ | 11.970925 | 0.003726 |

ਰਨ ਨੇ CPU ਬੈਕਐਂਡ ਦੀ ਰਿਪੋਰਟ ਕੀਤੀ। ਹਰੇਕ ਮੁੱਲ ਆਪਣੇ ਟੈਸਟ ਦੀਆਂ ਪੰਜ ਦੁਹਰਾਈਆਂ ਦਾ ਔਸਤ ਹੈ
। ਮਿਆਰੀ ਵਿਵਹਾਰ ਦੱਸਦਾ ਹੈ ਕਿ ਪੰਜ ਦਰਾਂ ਵਿੱਚ ਕਿੰਨਾ ਫ਼ਰਕ ਸੀ।
ਇਨ੍ਹਾਂ ਬੈਂਚਮਾਰਕ ਪੜਾਵਾਂ ਵਿੱਚ ਇੰਟਰਐਕਟਿਵ ਪਹਿਲੇ ਟੋਕਨ ਤੱਕ ਦੇ ਸਮੇਂ ਦਾ
ਮਾਪ ਸ਼ਾਮਲ ਨਹੀਂ ਹੈ। [ਥਰੂਪੁੱਟ JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### ਪ੍ਰੋਸੈਸ ਮੈਮੋਰੀ ਮਾਪੋ

ਬੋਰਡ ਦੇ ਇੱਕ ਵੱਖਰੇ ਰਨ ਵਿੱਚ ਹਰ ਪੜਾਅ ਲਈ ਇੱਕ ਦੁਹਰਾਈ ਅਤੇ `VmHWM` ਨਮੂਨੇ ਦਰਜ ਕੀਤੇ ਗਏ।
ਹੇਠਾਂ ਦਿੱਤਾ ਪੋਲਿੰਗ ਲੂਪ ਅਤੇ 0.2-ਸਕਿੰਟ ਦਾ ਅੰਤਰਾਲ ਮੁੜ ਬਣਾਇਆ ਗਿਆ ਹੈ।
ਅਸਲ ਲੂਪ ਅਤੇ ਅੰਤਰਾਲ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੋਈ। `VmHWM` ਹੁਣ ਤੱਕ ਦਾ ਪ੍ਰੋਸੈਸ ਦਾ ਪੀਕ
ਰੈਜ਼ਿਡੈਂਟ ਸੈੱਟ ਸਾਈਜ਼ ਹੈ। Linux ਇਸਨੂੰ `kB` ਦਾ ਲੇਬਲ ਦਿੰਦਾ ਹੈ ਅਤੇ ਇਸਨੂੰ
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

ਦਰਜ ਕੀਤਾ ਸਭ ਤੋਂ ਉੱਚਾ ਨਮੂਨਾ ਸੀ **758,624 KiB (740.84 MiB)**. ਨਮੂਨਾ ਲੈਣਾ ਬੰਦ ਹੁੰਦਾ ਹੈ
ਜਦੋਂ ਪ੍ਰੋਸੈਸ ਬੰਦ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਆਪਣੇ ਵੱਲੋਂ ਦੇਖਿਆ ਗਿਆ ਅਧਿਕਤਮ ਦਰਜ ਕਰੋ। ਇਸ ਇਮੇਜ ਉੱਤੇ ਬੋਰਡ ਦੇ
`/usr/bin/time -v` ਨੇ RSS ਲਈ ਸਿਫ਼ਰ ਦਿੱਤਾ, ਅਤੇ ਇਹ ਨਤੀਜਾ
ਵਰਤਦਾ ਹੈ `/proc` ਨਮੂਨਿਆਂ ਨੂੰ।
[ਮੈਮੋਰੀ ਰਨ JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM ਨਮੂਨੇ](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## ਮਾਰਗ B: NXP ਦੇ ਪੈਕੇਜ ਕੀਤੇ Danube-500M-q8 ਮਾਡਲ ਦਾ ਬੈਂਚਮਾਰਕ ਕਰੋ

### ਵੈਂਡਰ ਵਾਤਾਵਰਣ ਦੀ ਜਾਂਚ ਕਰੋ

NXP eIQ GenAI Flow ਅਤੇ ਇਸਦੇ ਪੈਕੇਜ ਕੀਤੇ Danube-500M-q8 ਮਾਡਲ ਨੂੰ
ਆਪਣੇ BSP ਲਈ ਵੈਂਡਰ ਦੀਆਂ ਹਦਾਇਤਾਂ ਨਾਲ ਇੰਸਟਾਲ ਕਰੋ। NXP ਦੋਹਾਂ ਸੈਟਿੰਗਾਂ ਲਈ ਇੱਕੋ ਪੈਕੇਜ ਕੀਤਾ INT8 ONNX
ਮਾਡਲ ਦਿੰਦਾ ਹੈ। ਲਿੰਕ ਕੀਤਾ ਜਨਤਕ ਰਿਲੀਜ਼ ਸੈੱਟਅੱਪ ਲਈ ਹਵਾਲਾ ਹੈ।
ਦਰਜ ਕੀਤੇ ਰਨਾਂ ਤੋਂ ਪੈਕੇਜ ਰੀਵਿਜ਼ਨ ਅਤੇ ਇਨਕ੍ਰਿਪਟ ਕੀਤੇ ਮਾਡਲ ਦਾ ਚੈੱਕਸਮ
ਅਣਜਾਣ ਹਨ। ਇਸ ਲੈਬ ਲਈ ਨਵੀਂ ਇੰਸਟਾਲੇਸ਼ਨ ਦੀ ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਗਈ।
[NXP ਇੰਸਟਾਲੇਸ਼ਨ ਗਾਈਡ](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

ਇੰਸਟਾਲ ਕੀਤੀ ਡੈਮੋਨਸਟ੍ਰੇਟਰ ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਪ੍ਰੀਫਲਾਈਟ ਜਾਂਚਾਂ ਚਲਾਓ। ਜੇ ਤੁਸੀਂ
ਨਾਲ ਇੰਸਟਾਲ ਕੀਤਾ ਹੈ `./install.sh --venv`, ਤਾਂ ਪਹਿਲਾਂ ਚਲਾਓ `source ./venv/bin/activate`.
ਡਿਫਾਲਟ ਸਿਸਟਮ-ਵਿਆਪੀ ਇੰਸਟਾਲੇਸ਼ਨ ਲਈ ਜਾਂਚਾਂ ਸਿੱਧੀਆਂ ਚਲਾਓ। ਜੇ ਤੁਸੀਂ
ਨਾਲ Python ਵਰਜਨ ਚੁਣਿਆ ਹੈ `--python`, ਤਾਂ
ONNX Runtime ਜਾਂਚ ਲਈ ਉਹ ਇੰਟਰਪ੍ਰੀਟਰ ਵਰਤੋ।

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

ਯੋਗਦਾਨਕਰਤਾ ਨੇ ਵੈਂਡਰ ਵਾਤਾਵਰਣ ਵਿੱਚ ਦੋਵੇਂ `CPUExecutionProvider` ਅਤੇ
`NeutronExecutionProvider` ਦੀ ਰਿਪੋਰਟ ਦਿੱਤੀ। Neutron ਰਨ ਲਈ,
BSP ਵੱਲੋਂ ਦਿੱਤਾ ONNX Runtime ਵਰਤੋ ਅਤੇ ਜਾਂਚੋ ਕਿ ਇਹ ਪ੍ਰੋਵਾਈਡਰ ਦਿਖਾਉਂਦਾ ਹੈ।
[NXP ਰਨਟਾਈਮ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### ਦੋਹਾਂ ਪ੍ਰੋਵਾਈਡਰਾਂ ਨਾਲ ਇੱਕੋ ਸਵਾਲ ਚਲਾਓ

ਵੱਲੋਂ ਚੁਣੀ ਗਈ ਸਵਾਲਾਂ ਦੀ ਫਾਈਲ ਜਾਂਚੋ `benchmark_questions_file` eIQ GenAI
Flow ਦੀ `config.py`। ਜੇ ਇੰਸਟਾਲ ਕੀਤੀ ਫਾਈਲ ਵੱਖਰੀ ਹੈ, ਤਾਂ ਦੋਹਾਂ ਰਨਾਂ ਲਈ ਉਸ ਸੈਟਿੰਗ ਨੂੰ ਪਿੰਨ ਕੀਤੀ ਫਾਈਲ ਦੀ ਸਥਾਨਕ
ਕਾਪੀ ਵੱਲ ਸੈੱਟ ਕਰੋ। ਕੈਪਚਰ ਕੀਤੇ ਦੋਵੇਂ ਲੌਗਾਂ ਵਿੱਚ ਸਵਾਲਾਂ ਦਾ ਟੈਕਸਟ ਅਤੇ ਕ੍ਰਮ ਪਿੰਨ ਕੀਤੀ
ਫਾਈਲ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਸਨ। [ਪਿੰਨ ਕੀਤੇ 20-ਸਵਾਲਾਂ ਦਾ ਸਮੂਹ](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

ਕਮਾਂਡਾਂ ਇੱਕੋ ਵਾਤਾਵਰਣ ਵਿੱਚ ਵੱਖ-ਵੱਖ ਚਲਾਓ। `-i keyb` ਕੀਬੋਰਡ
ਇਨਪੁੱਟ ਮੋਡ ਚੁਣਦਾ ਹੈ, `--output-mode text` ਟੈਕਸਟ ਆਉਟਪੁੱਟ ਚੁਣਦਾ ਹੈ, `-m` ਮਾਡਲ ਚੁਣਦਾ ਹੈ, ਅਤੇ
`-b` ਸਵਾਲਾਂ ਦੀ ਫਾਈਲ ਆਪਣੇ ਆਪ ਚਲਾਉਂਦਾ ਹੈ। `--use-neutron` ਦੂਜੇ ਰਨ ਲਈ Neutron
ਪ੍ਰੋਵਾਈਡਰ ਦੀ ਬੇਨਤੀ ਕਰਦਾ ਹੈ। ਰੀਟਰੀਵਲ-ਆਗਮੈਂਟਿਡ ਜਨਰੇਸ਼ਨ (RAG),
ਸਪੀਚ-ਟੂ-ਟੈਕਸਟ ਅਤੇ ਟੈਕਸਟ-ਟੂ-ਸਪੀਚ ਦੋਹਾਂ ਰਨਾਂ ਲਈ ਬੰਦ ਹਨ।

ਯੋਗਦਾਨਕਰਤਾ ਕੋਲ ਦੋਹਾਂ ਰਨਾਂ ਲਈ CLI ਵਿਕਲਪਾਂ ਦਾ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਹੈ, ਜਿਸ ਵਿੱਚ
`--use-neutron` Neutron ਰਨ ਲਈ ਵੀ ਸ਼ਾਮਲ ਹੈ। ਆਰਕਾਈਵ ਕੀਤੀਆਂ ਰਿਪੋਰਟਾਂ ਸੈਟਿੰਗਾਂ
ਅਤੇ ਚੁਣੇ ਹੋਏ ਪ੍ਰੋਵਾਈਡਰਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦੀਆਂ ਹਨ। ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਸ਼ੈੱਲ ਲਾਈਨਾਂ ਉਹਨਾਂ ਸੈਟਿੰਗਾਂ
ਅਤੇ NXP ਦੇ ਦਸਤਾਵੇਜ਼ੀ CLI ਸਿੰਟੈਕਸ ਤੋਂ ਤਿਆਰ ਕੀਤੀਆਂ ਦੁਹਰਾਉਣ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਹਨ। [NXP ਬੈਂਚਮਾਰਕ ਮੋਡ](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron ਵਿਕਲਪ](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

ਹਰ ਰਨ ਇੱਕ ਸੰਖੇਪ JSON ਅਤੇ ਵਿਸਤ੍ਰਿਤ ਲੌਗ ਬਣਾਉਂਦਾ ਹੈ। ਲੌਗ ਦੇ
`Actual ORT Execution Providers` ਫੀਲਡ ਨੂੰ `CPUExecutionProvider` ਪਹਿਲੇ
ਰਨ ਵਿੱਚ ਅਤੇ `NeutronExecutionProvider` ਦੂਜੇ ਵਿੱਚ ਜਾਂਚੋ। ਦਰਜ ਕੀਤੇ ਰਨਾਂ ਵਿੱਚ ਹਰੇਕ ਸਵਾਲ ਲਈ ਇਨਪੁੱਟ ਅਤੇ ਬਣਾਏ ਟੋਕਨਾਂ ਦੀ ਗਿਣਤੀ ਵੀ
ਮੇਲ ਖਾਂਦੀ ਸੀ। ਜਵਾਬਾਂ ਦੀ ਗਿਣਤੀ ਪੂਰਾ ਹੋਣਾ ਮਾਪਦੀ ਹੈ।
ਆਉਟਪੁੱਟ ਦੀ ਗੁਣਵੱਤਾ ਦਾ ਮੁਲਾਂਕਣ ਨਹੀਂ ਕੀਤਾ ਗਿਆ।

### ਦਰਜ ਕੀਤੇ Danube ਨਤੀਜੇ

ਪਹਿਲੇ ਟੋਕਨ ਤੱਕ ਦਾ ਸਮਾਂ (TTFT) LLM ਬੇਨਤੀ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾ ਜਨਰੇਟ ਕੀਤਾ ਟੋਕਨ ਮਿਲਣ ਤੱਕ ਦੀ ਦੇਰੀ
ਹੈ। ਵੈਂਡਰ ਦੀ ਜਨਰੇਸ਼ਨ ਦਰ, TTFT ਤੋਂ ਬਾਅਦ ਦੇ ਪ੍ਰੋਸੈਸਿੰਗ ਸਮੇਂ ਨਾਲ ਆਉਟਪੁੱਟ ਟੋਕਨਾਂ ਦੀ
ਗਿਣਤੀ ਨੂੰ ਭਾਗ ਦੇ ਕੇ ਕੱਢੀ ਜਾਂਦੀ ਹੈ। LLM ਪ੍ਰੋਸੈਸਿੰਗ ਸਮਾਂ ਪੂਰੇ ਜਵਾਬ ਨੂੰ, TTFT ਸਮੇਤ, ਕਵਰ ਕਰਦਾ ਹੈ।
ਸ਼ੁਰੂਆਤੀਕਰਨ ਸਮਾਂ ਸਵਾਲ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ LLM ਤਿਆਰ ਕਰਨ ਦਾ ਸਮਾਂ ਹੈ।
ਔਸਤ ਸਿਸਟਮ ਮੈਮੋਰੀ ਪੂਰੇ ਬੋਰਡ ਨੂੰ ਕਵਰ ਕਰਦੀ ਹੈ, ਜਿਸ ਵਿੱਚ
ਓਪਰੇਟਿੰਗ ਸਿਸਟਮ ਅਤੇ ਹੋਰ ਚੱਲ ਰਹੀਆਂ ਪ੍ਰੋਸੈਸਾਂ ਸ਼ਾਮਲ ਹਨ।

| ਮਾਪਦੰਡ | CPU ਸੈਟਿੰਗ | Neutron ਸੈਟਿੰਗ |
| --- | ---: | ---: |
| ਪੂਰੇ ਹੋਏ ਜਵਾਬ | 20/20 | 20/20 |
| ਔਸਤ TTFT | 0.37 s | 0.19 s |
| ਔਸਤ ਜਨਰੇਸ਼ਨ ਦਰ | 10.54 ਟੋਕਨ/ਸ | 14.08 ਟੋਕਨ/ਸ |
| ਹਰ ਸਵਾਲ ਲਈ ਔਸਤ LLM ਪ੍ਰੋਸੈਸਿੰਗ ਸਮਾਂ | 9.37 s | 6.95 s |
| LLM ਸ਼ੁਰੂਆਤੀਕਰਨ ਸਮਾਂ | 37.51 s | 221.14 s |
| ਔਸਤ ਸਿਸਟਮ ਮੈਮੋਰੀ ਵਰਤੋਂ (NXP ਵੱਲੋਂ ਰਿਪੋਰਟ ਕੀਤੇ MB) | 2,269.86 | 4,118.57 |

ਨਤੀਜਿਆਂ ਵਾਲੇ ਫੋਲਡਰ ਵਿੱਚ ਮੂਲ ਕੈਪਚਰਾਂ ਤੋਂ ਕਾਪੀ ਕੀਤੀਆਂ ਪੰਜ ਫਾਈਲਾਂ ਅਤੇ
ਇੱਕ ਤਿਆਰ ਕੀਤੀ ਪ੍ਰਤੀ-ਸਵਾਲ JSON ਫਾਈਲ ਹੈ। [CPU ਸੰਖੇਪ](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
ਅਤੇ [Neutron ਸੰਖੇਪ](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) ਵੈਂਡਰ ਦੇ
JSON ਆਉਟਪੁੱਟ ਨੂੰ ਬਰਕਰਾਰ ਰੱਖਦੇ ਹਨ। [ਤਿਆਰ ਕੀਤਾ ਪ੍ਰਤੀ-ਸਵਾਲ ਡੇਟਾ](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
ਪਿੰਨ ਕੀਤੀ ਸਵਾਲ ਫਾਈਲ ਦੇ ਕ੍ਰਮ ਅਨੁਸਾਰ ਦੋ ਲੌਗਾਂ ਤੋਂ ਇਨਪੁੱਟ ਅਤੇ ਆਉਟਪੁੱਟ ਟੋਕਨਾਂ ਦੀ ਗਿਣਤੀ, ਪ੍ਰੋਸੈਸਿੰਗ ਸਮਾਂ, ਜਨਰੇਸ਼ਨ ਦਰ,
ਅਤੇ TTFT ਦਰਜ ਕਰਦਾ ਹੈ।

### ਦਰਜ ਕੀਤੇ ਸਬੂਤਾਂ ਦਾ ਦਾਇਰਾ

ਲੌਗ ਦੋ ਦਰਜ ਕੀਤੇ ਰਨ ਲਈ ਐਪਲੀਕੇਸ਼ਨ ਵੱਲੋਂ ਚੁਣੇ ਗਏ ਪ੍ਰੋਵਾਈਡਰਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦੇ ਹਨ।
ਬੈਂਚਮਾਰਕ ਆਰਕਾਈਵ ਵਿਅਕਤੀਗਤ ਓਪਰੇਟਰ ਪਲੇਸਮੈਂਟ, ਸੁਤੰਤਰ
NPU ਗਤੀਵਿਧੀ ਅਤੇ ਸ਼ੁਰੂਆਤੀ ਅਲਾਟਮੈਂਟ ਦੇ ਵੇਰਵਿਆਂ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦਾ। ਪਿੰਨ ਕੀਤੇ ਸਵਾਲ
ਅਤੇ ਦਰਜ ਕੀਤੀ ONNX Runtime ਬਿਲਡ ਵਰਕਲੋਡ ਅਤੇ ਰਨਟਾਈਮ ਦੀ ਪਛਾਣ ਕਰਦੇ ਹਨ। ਉਸੇ
ਇੰਸਟਾਲੇਸ਼ਨ ਨੂੰ ਬਿਲਕੁਲ ਦੁਹਰਾਉਣ ਲਈ ਵਿਕਰੇਤਾ ਪੈਕੇਜ ਦਾ ਰਿਵਿਜ਼ਨ ਅਤੇ
ਇਨਕ੍ਰਿਪਟ ਕੀਤਾ ਮਾਡਲ ਚੈਕਸਮ ਵੀ ਲੋੜੀਂਦਾ ਹੈ।

## ਨਤੀਜਿਆਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ

- Danube ਦੇ ਇੱਕੋ ਜਿਹੀਆਂ ਸੈਟਿੰਗਾਂ ਵਾਲੇ ਰਨਾਂ ਵਿੱਚ, Neutron ਸੈਟਿੰਗ ਦਾ ਔਸਤ TTFT ਘੱਟ ਅਤੇ ਔਸਤ
  ਜਨਰੇਸ਼ਨ ਥਰੂਪੁੱਟ ਵੱਧ ਸੀ, ਪਰ ਇਨੀਸ਼ੀਅਲਾਈਜ਼ੇਸ਼ਨ ਵਧੇਰੇ ਲੰਮੀ ਅਤੇ ਔਸਤ ਸਿਸਟਮ
  ਮੈਮੋਰੀ ਦੀ ਵਰਤੋਂ ਵੱਧ ਸੀ। ਇਹ ਨਿਰੀਖਣ ਹਰ ਸੈਟਿੰਗ ਲਈ ਇੱਕ ਰਨ ਤੋਂ ਮਿਲੇ ਹਨ। ਇੰਟਰਐਕਟਿਵ ਐਪ ਦੀ ਯੋਜਨਾ ਬਣਾਉਂਦੇ ਸਮੇਂ
  ਹਰ ਸਵਾਲ ਦੀ ਲੇਟੈਂਸੀ ਤੋਂ ਸ਼ੁਰੂਆਤੀ ਲਾਗਤ ਨੂੰ ਵੱਖਰਾ ਧਿਆਨ ਵਿੱਚ ਰੱਖੋ।
- ਥਰੂਪੁੱਟ ਦੀ ਤੁਲਨਾ ਸਿਰਫ਼ Danube ਦੀਆਂ ਇਨ੍ਹਾਂ ਦੋ ਸੈਟਿੰਗਾਂ ਵਿਚਕਾਰ ਕਰੋ। llama.cpp ਦੇ
  ਪੜਾਵਾਂ ਵਿੱਚ ਵੱਖਰਾ ਮਾਡਲ, ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਫਾਰਮੈਟ, ਰਨਟਾਈਮ ਅਤੇ ਵਰਕਲੋਡ ਵਰਤੇ ਗਏ ਹਨ।
  Danube ਦੀ ਸਿਸਟਮ-ਵਿਆਪੀ ਔਸਤ ਮੈਮੋਰੀ ਅਤੇ llama.cpp ਦੀ ਨਮੂਨਾ-ਆਧਾਰਿਤ ਪ੍ਰੋਸੈੱਸ ਪੀਕ ਵੀ
  ਵੱਖੋ-ਵੱਖਰੀਆਂ ਚੀਜ਼ਾਂ ਮਾਪਦੇ ਹਨ।

## ਵਿਕਲਪਿਕ ਹੋਸਟ ਅਭਿਆਸ: Qwen ਨੂੰ Q4_K_M

Q4_K_M ਵਿੱਚ ਬਦਲੋ ਇਹ ਅੱਪਸਟ੍ਰੀਮ-ਆਧਾਰਿਤ ਕਨਵਰਜ਼ਨ ਉਦਾਹਰਨ Linux ਵਰਕਸਟੇਸ਼ਨ ਲਈ ਹੈ।
ਇਸ ਲੈਬ ਲਈ ਕਨਵਰਜ਼ਨ ਨੂੰ ਸ਼ੁਰੂ ਤੋਂ ਅੰਤ ਤੱਕ ਨਹੀਂ ਚਲਾਇਆ ਗਿਆ ਸੀ। ਦਰਜ ਕੀਤੇ ਬੈਂਚਮਾਰਕ ਵਿੱਚ
ਉੱਪਰ SHA-256 ਨਾਲ ਪਛਾਣਿਆ ਗਿਆ, ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਪਰਖਿਆ GGUF ਵਰਤਿਆ ਗਿਆ ਹੈ। ਪਿੰਨ ਕੀਤੇ Qwen ਵਜ਼ਨ ਤਿਆਰ ਕਰੋ,
ਕਨਵਰਜ਼ਨ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਬਿਲਡ ਕਰੋ `llama-quantize` ਇਸ ਤੋਂ
ਗਾਈਡ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹੋਏ ਪਿੰਨ ਕੀਤੇ llama.cpp ਸਰੋਤ ਤੋਂ। ਕਮਾਂਡਾਂ ਸਰੋਤ
ਚੈੱਕਆਉਟ ਵਿੱਚੋਂ ਚਲਾਓ।
[ਪਿੰਨ ਕੀਤੇ Qwen ਵਜ਼ਨ](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [ਪਿੰਨ ਕੀਤੀ llama.cpp ਕਨਵਰਜ਼ਨ ਗਾਈਡ](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

ਜੇ ਤੁਸੀਂ ਇਸਨੂੰ ਆਪਣੇ ਬੋਰਡ 'ਤੇ ਅਜ਼ਮਾਓ, ਤਾਂ ਨਵੀਂ ਫ਼ਾਈਲ ਦਾ ਆਪਣਾ ਚੈਕਸਮ ਅਤੇ ਮਾਪ ਵਰਤੋ।

[ਮੋਡੀਊਲ 04 'ਤੇ ਵਾਪਸ ਜਾਓ](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->