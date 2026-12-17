# 選修實驗：在 NXP FRDM-i.MX95 上執行量化語言模型

這項選修實驗使用 NXP FRDM-i.MX95，測量嵌入式
Linux 上的本機推論。每條路徑都可獨立操作，因此您可以完成其中任一項。
結果來自實體開發板的擷取資料。本指南中的設定與執行範例是
重現操作說明。完整操作步驟尚未
在開發板上重新執行驗證。

- **路徑 A** 會建置 llama.cpp，並在 ARM64
  CPU 上執行 Qwen2.5-0.5B-Instruct GGUF。您將測量提示處理、文字生成和程序記憶體用量。
- **路徑 B** 會在 NXP eIQ GenAI Flow 中，使用相同的 Danube-500M-q8 ONNX 模型套件與問題集
  執行兩次。您將比較 CPU 和 Neutron
  執行提供者設定。

這項由社群貢獻的實驗，將 [量化與模型格式選擇](../../01.Introduce.md)
以及 [llama.cpp 建置與執行工作流程](../../02.Llamacpp.md) 應用於嵌入式 Linux。
「 [Olive 課程](../../03.MicrosoftOlive.md) 」涵蓋 ONNX 最佳化與提供者
選擇。本實驗從 NXP 已封裝好的模型開始。請參考
[工作流程綜合課程](../../06.workflow-synthesis.md) ，將測量結果
與您自己的延遲、輸送量和記憶體需求連結起來。

![在一台 FRDM-i.MX95 上執行兩種推論工作負載。llama.cpp 執行 Q4_K_M ARM64 CPU 上的 GGUF。eIQ GenAI Flow 執行已封裝的 q8 ONNX 模型，並選用 CPU 或 Neutron 執行提供者。](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## 開發板需求條件與記錄的設定

請先準備一台執行 NXP Linux、且可透過 shell 存取的 FRDM-i.MX95。
使用 NXP 的 FRDM-IMX95 指南，在全新開發板上安裝或啟動板級支援套件 (（BSP）) 。
路徑 A 需要在開發板上安裝 AArch64 C/C++ 編譯器和 CMake。
可在 Linux 工作站下載原始碼封存檔與模型，然後
傳送至開發板。 [NXP FRDM-IMX95 入門指南](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| 屬性 | 貢獻者的開發板筆記與基準測試記錄中的設定 |
| --- | --- |
| 開發板 | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux 發行版 | NXP i.MX Distro 6.18-wrynose |
| 核心 | `6.18.37-2.1.0-g6e694eda40aa` |
| Linux 可見的 RAM 與 swap | 7.5 GiB RAM，未使用 swap |
| 連續記憶體配置器 (（CMA）) | `CmaTotal: 5177344 kB` Linux 顯示的數值 |
| Neutron 裝置與韌體 | `/dev/neutron0` 已就緒，韌體 `3.2.1-0X0bcd547b` |
| 廠商版 ONNX Runtime | 1.24.3，建置提交版本 `2412fcb81` |

使用以下唯讀檢查項目，比對您的開發板與記錄的設定：

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron 先決條件

NXP 說明 Neutron 支援 i.MX95 B0 上的 LLM，並需要相容的 BSP、
啟用 Neutron 的裝置樹、BSP 的 ONNX Runtime，以及擴充的 CMA。
記錄執行時使用的確切 DTB 和 U-Boot 設定未知。
`imx95-15x15-frdm-neutron.dtb` 是相符 NXP 核心原始碼中的一個目標。
僅憑目標名稱無法判斷開發板啟動時使用的設定。如果目前映像檔需要啟用 Neutron，請依照
您開發板的 BSP 說明操作。
CPU 工作負載可以不依賴 Neutron 執行。
[NXP Neutron 疑難排解](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP 核心 DTB 目標](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## 路徑 A：使用 llama.cpp 執行 Qwen2.5-0.5B-Instruct

### 下載原始碼與模型

開發板基準測試使用了 llama.cpp 的 Git 封存檔，提交版本為
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`。擷取的二進位檔回報
`build_commit: "unknown"` ，因為封存檔不包含 Git 歷史記錄。記錄的
原始碼封存檔 SHA-256 為
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`。使用不同 Git 或壓縮版本
重新建立的封存檔，檔案雜湊值可能會不同
。 [固定版本的 llama.cpp 原始碼](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

較新的 [llama.cpp v1.1.1 版本](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
文件記載了實驗使用的 `llama-cli` 旗標 (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) 以及 `llama-bench` 旗標 (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) ，可參考其
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
與 [基準測試](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
參考資料，但未在開發板上測試，結果可能有所不同。

小型指令微調模型可降低 CPU 練習所需的磁碟與 RAM 空間。
使用 Q4_K_M 量化處理許多權重，並對選定的張量使用較高
精度。GGUF 大小為 491,400,032 位元組。基準測試
回報 630,167,424 個參數，以及 `model_size` 485,452,288
位元組，這是張量資料的大小。檔案大小與程序記憶體用量代表
不同項目，包括磁碟上的模型中繼資料，以及記憶體中的執行階段配置。
。

本機測試的 GGUF 以 SHA-256 識別
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
固定版本的 Qwen 下載頁面公布了相同的 SHA-256 與位元組數。開發板上副本的
原始發佈者與下載途徑仍未經確認。
[固定版本的 Qwen 檔案中繼資料](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

以下取得指令會重新建立原始碼封存檔，並下載
校驗碼相符的模型。在 Linux 工作站上執行這些指令，然後將
`llama-source.tar.gz` 與 GGUF 複製到 `$HOME/imx95-lab` 開發板上。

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

### 驗證模型並建置 llama.cpp

在開發板上驗證已下載或傳送的 GGUF。確認
`sha256sum` 回報 `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

以下指令會設定適用於 CPU 的 Release 建置，並建置
`llama-cli` 與 `llama-bench` 目標。這些重現步驟是根據
固定版本的原始碼撰寫。原始建置命令無法取得。

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### 執行範例提示

在路徑 A 後續指令中，請使用相同的 shell 和工作目錄。
這是針對固定版本 CLI 的示範冒煙測試。擷取的結果
來自 `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### 測量輸送量

貢獻者的基準測試記錄中記載
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`，其中
`<local GGUF>` 代表開發板上的模型路徑。以下可執行範例
使用相同選項與實驗路徑。128-token 提示和 64-token
生成測試為分開的階段，每個階段在四個執行緒上執行五次。 [llama-bench 說明文件](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| 階段 | 平均 token 數/／秒 | 標準差，token 數/／秒 |
| --- | ---: | ---: |
| 提示處理，128 tokens | 18.389055 | 0.004735 |
| 生成，64 tokens | 11.970925 | 0.003726 |

執行結果顯示使用 CPU 後端。每個數值都是各自測試執行五次的平均值。
標準差表示五次測得速率的變動幅度。
這些基準測試階段不包含互動式首個 token 延遲
測量。 [輸送量 JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### 測量程序記憶體用量

另一次開發板執行記錄顯示，每個階段各執行一次，並 `VmHWM` 取得樣本。
以下輪詢迴圈與 0.2 秒間隔是重建內容。原始
迴圈與間隔未經確認。 `VmHWM` 是程序目前為止的峰值
常駐集大小。Linux 將其標示為 `kB` ，並以
1,024 位元組 (KiB).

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

記錄到的最高樣本為 **758,624 KiB (（740.84 MiB）)**. 取樣會在
程序結束時停止，因此請回報您觀察到的最大值。在此映像檔上，開發板的
`/usr/bin/time -v` 回傳的 RSS 值為零，此結果使用
這些 `/proc` 樣本。
[記憶體執行 JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM 樣本](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## 路徑 B：基準測試 NXP 封裝的 Danube-500M-q8 模型

### 檢查廠商環境

請依照廠商針對您 BSP 提供的說明，安裝 NXP eIQ GenAI Flow 及其
Danube-500M-q8 模型套件。NXP 為兩種設定提供相同的 INT8 ONNX
模型套件。連結的公開版本可供設定時參考。
記錄執行所用的套件修訂版本與加密模型校驗碼
未知。此實驗未驗證全新安裝。
[NXP 安裝指南](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

在已安裝的示範程式目錄中執行預檢查。如果您使用
安裝，請先執行 `./install.sh --venv`。 `source ./venv/bin/activate`.
若為預設的全系統安裝，請直接執行檢查。如果您
使用 `--python`選取了 Python 版本，請使用該直譯器執行
ONNX Runtime 檢查。

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

貢獻者回報廠商環境中同時有 `CPUExecutionProvider` 與
`NeutronExecutionProvider` 。執行 Neutron 時，
請使用 BSP 提供的 ONNX Runtime，並確認其中提供該提供者。
[NXP 執行階段疑難排解](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### 使用兩種提供者執行相同問題

檢查 eIQ GenAI 中由 `benchmark_questions_file` 選取的問題檔案
Flow 的 `config.py`。如果安裝的檔案不同，請將該設定指向固定版本檔案的本機
副本，供兩次執行使用。擷取的兩份記錄在問題文字與順序上都與固定版本檔案相符。
。 [固定版本的 20 題問題集](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

請在相同環境中分別執行指令。 `-i keyb` 會選取鍵盤
輸入模式， `--output-mode text` 會選取文字輸出， `-m` 會選取模型，而
`-b` 會自動執行問題檔案。 `--use-neutron` 會在第二次執行時要求使用 Neutron
提供者。檢索增強生成 (（RAG）、),
語音轉文字和文字轉語音在兩次執行中皆為關閉。

貢獻者保存了兩次執行的 CLI 選項記錄，其中包含 Neutron 執行所用的
`--use-neutron` 。封存的報告確認了設定
及選取的提供者。以下 shell 命令是根據這些設定與 NXP 記載的 CLI 語法
整理而成的重現範例。 [NXP 基準測試模式](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron 選項](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

每次執行都會產生摘要 JSON 與詳細記錄。請檢查記錄中的
`Actual ORT Execution Providers` 欄位，確認 `CPUExecutionProvider` 第一次
執行時，以及第二次執行時的 `NeutronExecutionProvider` 。記錄的執行結果也顯示，每個問題的輸入與生成 token 數
皆相符。回應數量用來衡量完成情況。輸出品質尚未評估。
。

### 記錄的 Danube 結果

首個 token 延遲 (（TTFT）) 是從啟動 LLM 請求到收到
第一個生成 token 的延遲。廠商的生成速率是以 TTFT 之後的處理時間，除以輸出 token
數計算。LLM 處理時間涵蓋整個回應，包括 TTFT。初始化時間是執行問題前
準備 LLM 所需的時間。系統平均記憶體用量涵蓋整台開發板，包括
作業系統與其他執行中的程序。
。

| 指標 | CPU 設定 | Neutron 設定 |
| --- | ---: | ---: |
| 已完成的回應 | 20/20 | 20/20 |
| 平均 TTFT | 0.37 秒 | 0.19 秒 |
| 平均生成速率 | 10.54 tokens/／秒 | 14.08 tokens/／秒 |
| 每個問題的平均 LLM 處理時間 | 9.37 秒 | 6.95 秒 |
| LLM 初始化時間 | 37.51 秒 | 221.14 秒 |
| 系統平均記憶體用量 (MB，依 NXP 回報) | 2,269.86 | 4,118.57 |

結果資料夾包含從原始擷取資料複製的五個檔案，以及
一份衍生的逐題 JSON。 [CPU 摘要](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
與 [Neutron 摘要](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) 保留了廠商的
JSON 輸出。 [衍生的逐題資料](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
依固定版本問題檔案的順序，轉錄兩份記錄中的輸入與輸出 token 數、處理時間、生成速率
及 TTFT。

### 擷取證據的範圍

記錄確認了兩次執行中由應用程式選取的提供者。
基準測試封存檔無法確認個別運算子的配置、獨立的
NPU 活動，以及啟動時的配置細節。固定版本的問題集
和記錄的 ONNX Runtime 組建版本可識別工作負載和執行階段。若要
重現完全相同的安裝，也需要供應商套件的修訂版本和
加密模型的 checksum。

## 解讀結果

- 在配對的 Danube 執行中，Neutron 設定的平均 TTFT 較低，平均
  生成吞吐量較高，但初始化時間較長，平均系統記憶體使用量也較高。
  這些觀察結果各來自每種設定的一次執行。規劃互動式應用程式時，請將啟動
  成本與每個問題的延遲分開考量。
- 吞吐量比較僅限於這兩種 Danube 設定。llama.cpp 的
  執行階段使用不同的模型、量化格式、執行階段和工作負載。
  Danube 的全系統平均記憶體用量與 llama.cpp 取樣的程序峰值
  衡量的也不是同一件事。

## 選用的主機端練習：將 Qwen 轉換為 Q4_K_M

這個以上游版本為基礎的轉換範例適用於 Linux 工作站。此
實驗室並未從頭到尾執行轉換。擷取的基準測試使用
上方以 SHA-256 識別、在本機測試過的 GGUF。準備固定版本的 Qwen 權重，
安裝轉換所需的相依套件，並建置 `llama-quantize` 自
固定版本的 llama.cpp 原始碼，並依照其指南操作。請在原始碼
檢出目錄中執行指令。
[固定版本的 Qwen 權重](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [固定版本的 llama.cpp 轉換指南](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

如果要在你的開發板上試用，請使用新檔案本身的 checksum 和測量結果。

[返回模組 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->