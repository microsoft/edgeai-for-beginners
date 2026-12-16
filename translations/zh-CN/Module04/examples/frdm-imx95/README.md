# 可选实验：在 NXP FRDM-i.MX95 上运行量化语言模型

本可选实验使用 NXP FRDM-i.MX95 测量嵌入式
Linux 上的本地推理。每条路径都可独立完成，因此你可以任选其一。
结果来自实体开发板的实测记录。本指南中的设置和运行示例
是复现实验的说明。完整说明尚未
在开发板上重新执行验证。

- **路径 A** 会构建 llama.cpp，并在 ARM64
  CPU 上运行 Qwen2.5-0.5B-Instruct GGUF。你将测量提示词处理、文本生成和进程内存。
- **路径 B** 会在 NXP eIQ GenAI Flow 中使用相同的已打包 Danube-500M-q8 ONNX 模型和问题集
  运行两次。你将比较 CPU 和 Neutron
  执行提供程序设置。

本实验由社区贡献，介绍如何将 [量化和模型格式选择](../../01.Introduce.md)
以及 [llama.cpp 构建和运行工作流](../../02.Llamacpp.md) 应用于嵌入式 Linux。
《 [Olive 课程](../../03.MicrosoftOlive.md) 》介绍 ONNX 优化和提供程序
选择。本实验从 NXP 已打包的模型开始。请使用
[工作流综合课程](../../06.workflow-synthesis.md) 将测量结果与
你自己的延迟、吞吐量和内存需求联系起来。

![在一台 FRDM-i.MX95 上运行两种推理工作负载。llama.cpp 运行一个 Q4_K_M GGUF 模型，使用 ARM64 CPU。eIQ GenAI Flow 运行一个已打包的 q8 ONNX 模型，可选择 CPU 或 Neutron 执行提供程序。](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## 开发板前提条件和记录的设置

首先准备一台运行 NXP Linux 且可通过 shell 访问的 FRDM-i.MX95。
使用 NXP 的 FRDM-IMX95 指南，在全新开发板上安装或启动 (板级支持包（) ）
。路径 A 需要在开发板上安装 AArch64 C/C++ 编译器和 CMake。
可在 Linux 工作站上下载源代码归档和模型，然后
传输到开发板。 [NXP FRDM-IMX95 入门指南](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| 属性 | 贡献者的开发板记录和基准测试记录中的配置 |
| --- | --- |
| 开发板 | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux 发行版 | NXP i.MX Distro 6.18-wrynose |
| 内核 | `6.18.37-2.1.0-g6e694eda40aa` |
| Linux 可见的 RAM 和交换空间 | 7.5 GiB RAM，无交换空间 |
| 连续内存分配器 (（CMA）) | `CmaTotal: 5177344 kB` Linux 显示的值 |
| Neutron 设备和固件 | `/dev/neutron0` 存在，固件 `3.2.1-0X0bcd547b` |
| 厂商版 ONNX Runtime | 1.24.3，构建提交 `2412fcb81` |

使用以下只读检查项，将你的开发板与记录的设置进行比较：

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron 前提条件

NXP 文档说明，i.MX95 B0 在使用兼容的 BSP、
启用 Neutron 的设备树、BSP 提供的 ONNX Runtime 和扩展 CMA 时支持 Neutron LLM。
记录的运行所用的确切 DTB 和 U-Boot 设置未知。
`imx95-15x15-frdm-neutron.dtb` 是匹配的 NXP 内核源代码中的一个目标。
仅凭目标名称无法确定开发板实际启动了什么。若当前映像需要启用 Neutron，
请遵循适用于你的开发板的 BSP 说明。
CPU 工作负载可以独立于 Neutron 运行。
[NXP Neutron 故障排除](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP 内核 DTB 目标](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## 路径 A：使用 llama.cpp 运行 Qwen2.5-0.5B-Instruct

### 下载源代码和模型

开发板基准测试使用了 llama.cpp 提交
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`的 Git 归档。捕获的二进制报告
`build_commit: "unknown"` ，因为该归档不包含 Git 历史记录。记录的
源代码归档的 SHA-256 为
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`。使用不同 Git 或压缩版本
重新创建的归档可能会有不同的文件
哈希值。 [固定版本的 llama.cpp 源代码](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

较新的 [llama.cpp v1.1.1 发行版](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
在文档中介绍了本实验的 `llama-cli` 标志 (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) 和 `llama-bench` 标志 (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) ，详见其
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
和 [基准测试](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
参考资料，但该版本未在开发板上测试，结果可能有所不同。

小型指令微调模型能让 CPU 实验所需的磁盘和 RAM 空间保持较低。
模型 Q4_K_M 对许多权重采用 4 位量化，并对选定张量采用更高
精度。GGUF 文件大小为 491,400,032 字节。基准测试
报告的参数数量为 630,167,424， `model_size` 为 485,452,288
字节，该数值统计张量数据。文件大小和进程内存代表不同的内容，例如磁盘上的模型元数据，以及
内存中的运行时分配。
的内容。

本地测试的 GGUF 的 SHA-256 标识为
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
固定版本的 Qwen 下载文件公布了相同的 SHA-256 和字节数。
开发板上副本的原始分发方和下载途径仍未核实。
[固定版本的 Qwen 文件元数据](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

以下获取命令可重新创建源代码归档并下载
校验和匹配的模型。在 Linux 工作站上运行这些命令，然后将
`llama-source.tar.gz` 以及 GGUF 文件复制到开发板上的 `$HOME/imx95-lab` 目录中。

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

### 验证模型并构建 llama.cpp

在开发板上验证下载或传输的 GGUF。确认
`sha256sum` 报告 `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

以下命令会为 CPU 配置 Release 构建，并构建
`llama-cli` 和 `llama-bench` 目标。这些是依据固定版本源代码整理的复现步骤；
原始构建命令不可用。

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### 运行示例提示词

在路径 A 后续命令中使用相同的 shell 和工作目录。
这是针对固定版本 CLI 的示例冒烟测试。捕获的结果
来自 `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### 测量吞吐量

贡献者的基准测试记录中记载了
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`，其中
`<local GGUF>` 代表开发板上的模型路径。下面可运行的示例
使用相同选项和本实验的路径。128 个 token 的提示词测试和 64 个 token 的
生成测试是分开的阶段，每个阶段都在四个线程上运行五次。 [llama-bench 文档](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| 阶段 | 平均 token/数/秒 | 标准差，token/数/秒 |
| --- | ---: | ---: |
| 提示词处理，128 个 token | 18.389055 | 0.004735 |
| 生成，64 个 token | 11.970925 | 0.003726 |

运行报告显示使用了 CPU 后端。每个数值都是相应测试五次运行的
平均值。标准差描述五次运行的速率变化幅度。
这些基准测试阶段不包含交互式首 token 延迟
测量。 [吞吐量 JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### 测量进程内存

另一次独立的开发板运行记录了每个阶段的一次重复运行，并 `VmHWM` 进行了采样。
以下轮询循环和 0.2 秒间隔是重新构建的。
原始循环和间隔未经核实。 `VmHWM` 是进程迄今为止的峰值
常驻集大小。Linux 将其标记为 `kB` ，并以
1,024 字节为单位报告 (（KiB）。).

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

记录到的最高采样值为 **758,624 KiB (（740.84 MiB）)**. 采样会在进程退出时结束，
因此请报告你观察到的最大值。在此映像上，开发板的
`/usr/bin/time -v` 返回的 RSS 值为零，因此此结果使用
了 `/proc` 采样值。
[内存运行 JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM 采样值](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## 路径 B：对 NXP 已打包的 Danube-500M-q8 模型进行基准测试

### 检查厂商环境

按照厂商针对你的 BSP 提供的说明，安装 NXP eIQ GenAI Flow 及其已打包的 Danube-500M-q8 模型。
NXP 为两种设置提供相同的已打包 INT8 ONNX
模型。链接的公开发行版可作为设置参考。
记录的运行所用的软件包修订版本和加密模型校验和
未知。本实验未验证全新安装。
[NXP 安装指南](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

从已安装的演示程序目录运行预检。如果你使用
安装， `./install.sh --venv`请先运行 `source ./venv/bin/activate`.
。对于默认的全系统安装，直接运行这些检查。如果你
使用 `--python`选择了某个 Python 版本，则使用该解释器进行
ONNX Runtime 检查。

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

贡献者报告称，厂商环境中同时存在 `CPUExecutionProvider` 和
`NeutronExecutionProvider` 。对于 Neutron 运行，
请使用 BSP 提供的 ONNX Runtime，并检查它是否提供该执行提供程序。
[NXP 运行时故障排除](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### 使用两种提供程序运行相同的问题

检查 eIQ GenAI 中 `benchmark_questions_file` 选定的问题文件
Flow 的 `config.py`。如果已安装的文件不同，请将该设置指向固定版本文件的本地副本，并用于两次运行。两个已捕获的日志在问题文本和顺序上都与固定版本文件
一致。
的问题文本和顺序一致。 [固定版本的 20 个问题集](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

在相同环境中分别运行这些命令。 `-i keyb` 选择键盘
输入模式， `--output-mode text` 选择文本输出， `-m` 选择模型，并且
`-b` 自动运行问题文件。 `--use-neutron` 为第二次运行请求 Neutron
提供程序。两次运行都关闭了检索增强生成 (（RAG）、),
语音转文本和文本转语音。

贡献者保存了两次运行所用 CLI 选项的记录，其中包括 Neutron 运行的
`--use-neutron` 选项。归档报告确认了设置
和所选提供程序。以下 shell 命令是根据这些设置以及 NXP 记录的 CLI 语法整理的
复现示例。 [NXP 基准测试模式](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron 选项](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

每次运行都会生成一个摘要 JSON 和一份详细日志。检查日志中的
`Actual ORT Execution Providers` 字段，在第一次运行中查看 `CPUExecutionProvider` ，在第二次运行中查看
。记录的运行还显示， `NeutronExecutionProvider` 每个问题的输入和生成 token 数量都一致。响应数量用于衡量
完成情况。输出质量尚未评估。
的完成情况。输出质量尚未评估。

### 记录的 Danube 结果

首 token 延迟 (（TTFT）) 是指从启动 LLM 请求到收到
第一个生成 token 的延迟。厂商的生成速率以 TTFT 之后的处理时间除输出 token
数量计算。LLM 处理时间涵盖整个响应，包括 TTFT。初始化时间是运行问题之前准备 LLM 所需的时间。
LLM 初始化时间是运行问题之前准备 LLM 所需的时间。平均系统内存涵盖整台开发板，包括
操作系统和其他正在运行的进程。
的内存使用量涵盖整台开发板，包括操作系统和其他正在运行的进程。

| 指标 | CPU 设置 | Neutron 设置 |
| --- | ---: | ---: |
| 已完成的响应数 | 20/20 | 20/20 |
| 平均 TTFT | 0.37 秒 | 0.19 秒 |
| 平均生成速率 | 10.54 token//秒 | 14.08 token//秒 |
| 每个问题的平均 LLM 处理时间 | 9.37 秒 | 6.95 秒 |
| LLM 初始化时间 | 37.51 秒 | 221.14 秒 |
| 平均系统内存使用量 (NXP 报告的 MB 数) | 2,269.86 | 4,118.57 |

结果文件夹包含从原始记录复制的五个文件，以及
一个派生的逐问题 JSON。 [CPU 摘要](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
和 [Neutron 摘要](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) 保留了厂商的
JSON 输出。 [派生的逐问题数据](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
按固定版本问题文件的顺序转录了两份日志中的输入和输出 token 数、处理时间、生成速率，
以及 TTFT。

### 已捕获证据的范围

日志确认了两次记录的运行中由应用程序选择的提供程序。
基准测试存档无法核实各个算子的放置位置、独立的
NPU 活动情况及启动分配详情。固定的问题和记录的 ONNX Runtime 构建版本标明了工作负载和运行时。要完全复现相同的安装，还需要供应商软件包修订版本和
加密模型校验和。
供应商软件包修订版本和
加密模型校验和。

## 解读结果

- 在匹配的 Danube 运行中，Neutron 设置的平均 TTFT 较低，平均生成吞吐量较高，
  但初始化时间更长，平均系统内存用量也更高。这些观察结果来自每种设置各一次运行。规划交互式应用时，
  应将启动开销与每个问题的延迟分开考虑。
  规划交互式应用时，应将启动开销与每个问题的延迟分开考虑。
- 吞吐量比较仅限于这两种 Danube 设置。llama.cpp 的
  运行阶段使用了不同的模型、量化格式、运行时和工作负载。
  Danube 的全系统平均内存用量与 llama.cpp 采样得到的进程峰值内存
  衡量的也不是同一项指标。

## 可选主机练习：将 Qwen 转换为 Q4_K_M

这个基于上游项目的转换示例适用于 Linux 工作站。此实验未
端到端运行转换流程。所记录的基准测试使用了上方通过 SHA-256 标识的、经本地测试的 GGUF。准备固定版本的 Qwen 权重，
安装转换依赖项，并基于固定版本的 llama.cpp 源代码构建
并构建 `llama-quantize` ，基于
固定版本的 llama.cpp 源代码，并参照其指南进行构建。请从源代码
检出目录中运行命令。
[固定版本的 Qwen 权重](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [固定版本的 llama.cpp 转换指南](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

如果你在自己的开发板上尝试，请使用新文件自身的校验和和测量结果。

[返回模块 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->