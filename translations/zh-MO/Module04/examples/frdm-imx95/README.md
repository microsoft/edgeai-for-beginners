# 選修實驗：在 NXP FRDM-i.MX95 上執行量化語言模型

本選修實驗使用 NXP FRDM-i.MX95，測量嵌入式 Linux 上的本機推論。
每條路徑均可獨立完成，因此你可以選擇其中一條進行。
結果來自實體開發板的擷取資料。本指南中的設定及執行範例
是重現指引。完整指引尚未
在開發板上重新執行驗證。

- **路徑 A** 會建置 llama.cpp，並在 ARM64 CPU 上執行 Qwen2.5-0.5B-Instruct GGUF
  模型。你將測量提示處理、文字生成及程序記憶體用量。
- **路徑 B** 會在 NXP eIQ GenAI Flow 中，使用相同的已封裝 Danube-500M-q8 ONNX 模型及問題集
  執行兩次。你將比較 CPU 與 Neutron
  執行提供者設定。

本社群貢獻的實驗會將 [量化及模型格式選擇](../../01.Introduce.md)
以及 [llama.cpp 建置及執行工作流程](../../02.Llamacpp.md) 應用於嵌入式 Linux。
《 [Olive 課程](../../03.MicrosoftOlive.md) 》涵蓋 ONNX 最佳化及執行提供者
選擇。本實驗從 NXP 已封裝的模型開始。請使用
[工作流程綜合課程](../../06.workflow-synthesis.md) 將測量結果與
你自己的延遲、輸送量及記憶體需求聯繫起來。

![在一部 FRDM-i.MX95 上執行兩種推論工作負載。llama.cpp 在 ARM64 CPU 上執行 Q4_K_M GGUF。eIQ GenAI Flow 則執行已封裝的 q8 ONNX 模型，並選用 CPU 或 Neutron 執行提供者。](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## 開發板先決條件及已記錄的設定

準備一部正在執行 NXP Linux 並可透過 Shell 存取的 FRDM-i.MX95。
使用 NXP 的 FRDM-IMX95 指南，在全新開發板上安裝或啟動板級支援套件 (BSP) 。
路徑 A 需要開發板上有 AArch64 C/C++ 編譯器及 CMake。
可在 Linux 工作站下載原始碼封存檔及模型，然後
傳輸至開發板。 [NXP FRDM-IMX95 入門指南](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| 屬性 | 貢獻者的開發板筆記及基準測試記錄中的設定 |
| --- | --- |
| 開發板 | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux 發行版 | NXP i.MX Distro 6.18-wrynose |
| 核心 | `6.18.37-2.1.0-g6e694eda40aa` |
| Linux 可見的 RAM 及 Swap | 7.5 GiB RAM，沒有 Swap |
| 連續記憶體配置器 (CMA) | `CmaTotal: 5177344 kB` Linux 顯示的數值 |
| Neutron 裝置及韌體 | `/dev/neutron0` 存在，韌體 `3.2.1-0X0bcd547b` |
| 廠商 ONNX Runtime | 1.24.3，建置提交版本 `2412fcb81` |

使用以下唯讀檢查，將你的開發板與已記錄的設定作比較：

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

NXP 說明，Neutron 支援 i.MX95 B0 上的 LLM，並需要相容的 BSP、
啟用 Neutron 的裝置樹、BSP 的 ONNX Runtime，以及擴充的 CMA。
已記錄執行所用的確切 DTB 及 U-Boot 設定未知。
`imx95-15x15-frdm-neutron.dtb` 是相符 NXP 核心原始碼中的一個目標。
單靠目標名稱無法識別開發板啟動時使用的內容。若目前映像檔需要啟用 Neutron，
請按照適用於你開發板的 BSP 指引操作。
CPU 工作負載可獨立於 Neutron 執行。
[NXP Neutron 疑難排解](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP 核心 DTB 目標](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## 路徑 A：使用 llama.cpp 執行 Qwen2.5-0.5B-Instruct

### 下載原始碼及模型

開發板基準測試使用了 llama.cpp commit
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`的 Git 封存檔。擷取的二進制檔回報
`build_commit: "unknown"` ，因為封存檔不包含 Git 歷史記錄。已記錄的
原始碼封存檔的 SHA-256 為
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`。使用不同 Git 或壓縮版本
重新建立的封存檔可能會有不同的檔案
雜湊值。 [固定版本的 llama.cpp 原始碼](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

較新的 [llama.cpp v1.1.1 發行版本](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
記錄了本實驗的 `llama-cli` 旗標 (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) 及 `llama-bench` 旗標 (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) ，請參閱其
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
及 [基準測試](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
參考資料；但該版本未在開發板上測試，結果亦可能不同。

小型指令微調模型可讓 CPU 練習所需的磁碟及 RAM 用量保持較低。
模型 Q4_K_M 對許多權重使用 4 位元量化，並對選定張量使用較高
精度。GGUF 大小為 491,400,032 位元組。基準測試
回報 630,167,424 個參數，以及 `model_size` 485,452,288 位元組的
數值，代表張量資料。檔案大小及程序記憶體的計算範圍
不同，包括磁碟上的模型中繼資料，以及記憶體中的執行階段配置。
記憶體。

本機測試的 GGUF，其 SHA-256 為
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
固定版本的 Qwen 下載項目公布了相同的 SHA-256 及位元組數。
開發板副本的原始發佈者及下載途徑仍未經核實。
[固定版本的 Qwen 檔案中繼資料](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

以下取得指令會重新建立原始碼封存檔，並下載
校驗碼相符的模型。請在 Linux 工作站上執行，然後將
`llama-source.tar.gz` 及 GGUF 複製至開發板上的 `$HOME/imx95-lab` 。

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

在開發板上驗證已下載或傳輸的 GGUF。待
`sha256sum` 回報 `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

以下指令會設定 CPU 的 Release 建置，並建置
`llama-cli` 及 `llama-bench` 目標。這些是根據
固定版本原始碼編寫的重現步驟。原始建置指令不可用。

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

在路徑 A 的其餘指令中，使用相同的 Shell 及工作目錄。
這是對固定版本 CLI 的示範性冒煙測試。擷取的結果
來自 `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### 測量輸送量

貢獻者的基準測試記錄記載了
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`，其中
`<local GGUF>` 代表開發板上的模型路徑。以下可執行範例
使用相同選項及本實驗的路徑。128 個 Token 的提示與 64 個 Token 的
生成測試分開進行；每個階段均在四個執行緒上執行五次。 [llama-bench 文件](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| 階段 | 平均 Token 數/秒 | Token 數標準差/秒 |
| --- | ---: | ---: |
| 提示處理，128 個 Token | 18.389055 | 0.004735 |
| 生成，64 個 Token | 11.970925 | 0.003726 |

執行結果回報使用 CPU 後端。每個數值是該測試各自五次重複執行的平均值。
標準差描述五次測得速率的變動幅度。
這些基準測試階段不包括互動式的首個 Token 時間
測量。 [輸送量 JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### 測量程序記憶體用量

另一組開發板執行記錄了每個階段一次重複執行，並以 `VmHWM` 取樣。
以下的輪詢迴圈及 0.2 秒間隔是重建所得。
原始迴圈及間隔未經核實。 `VmHWM` 是程序目前為止的峰值
常駐集大小。Linux 將其標記為 `kB` ，並以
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

記錄到的最高取樣值為 **758,624 KiB (740.84 MiB)**. 取樣會在程序結束時
停止，因此請回報你觀察到的最大值。在這個映像檔上，開發板的
`/usr/bin/time -v` 對 RSS 回傳零；本結果使用
這些 `/proc` 取樣值。
[記憶體執行 JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM 取樣值](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## 路徑 B：基準測試 NXP 已封裝的 Danube-500M-q8 模型

### 檢查廠商環境

按照廠商針對你的 BSP 提供的指引，安裝 NXP eIQ GenAI Flow 及其已封裝的 Danube-500M-q8 模型。
NXP 為兩種設定提供相同的已封裝 INT8 ONNX
模型。連結的公開發行版本可作為設定參考。
套件版本及已記錄執行所用的加密模型校驗碼
未知。本實驗未驗證全新安裝。
[NXP 安裝指南](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

從已安裝的示範程式目錄執行預檢查。若你使用
安裝， `./install.sh --venv`請先執行 `source ./venv/bin/activate`.
如使用預設的全系統安裝，請直接執行檢查。若你
選擇了某個 Python 版本， `--python`請使用該直譯器執行
ONNX Runtime 檢查。

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

貢獻者回報廠商環境中同時有 `CPUExecutionProvider` 及
`NeutronExecutionProvider` 。進行 Neutron 執行時，
請使用 BSP 提供的 ONNX Runtime，並檢查它是否提供該執行提供者。
[NXP 執行階段疑難排解](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### 使用兩種執行提供者執行相同問題

檢查 eIQ GenAI Flow 中 `benchmark_questions_file` 所選用的問題檔
的 `config.py`。若已安裝的檔案不同，請將該設定指向固定版本檔案的本機副本，供兩次執行使用。兩份擷取的記錄在問題文字及順序上均與固定版本檔案相符。
兩份擷取記錄的問題文字及順序均與固定版本檔案相符。
。 [固定版本的 20 題問題集](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

在相同環境中分別執行以下指令。 `-i keyb` 會選用鍵盤
輸入模式； `--output-mode text` 會選用文字輸出； `-m` 會選用模型；而
`-b` 會自動執行問題檔。 `--use-neutron` 會在第二次執行時要求使用 Neutron
執行提供者。檢索增強生成 (RAG),
兩次執行均關閉語音轉文字及文字轉語音。

貢獻者留有兩次執行的 CLI 選項記錄，其中包括 Neutron 執行所用的
`--use-neutron` 。封存報告確認了各項設定
及所選的執行提供者。以下 Shell 指令是根據這些設定及 NXP 記錄的 CLI 語法
整理而成的重現範例。 [NXP 基準測試模式](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron 選項](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

每次執行都會產生摘要 JSON 及詳細記錄。請檢查記錄中的
`Actual ORT Execution Providers` 欄位，以確認 `CPUExecutionProvider` 第一次
執行中及第二次執行中分別使用了 `NeutronExecutionProvider` 。已記錄的執行在每個問題的輸入及生成 Token 數方面亦相符。
回應數量可衡量完成情況。輸出品質尚未評估。
。

### 已記錄的 Danube 結果

首個 Token 時間 (TTFT) 是指從開始提出 LLM 請求到收到
第一個生成 Token 的延遲。廠商的生成速率以 TTFT 之後的處理時間除以輸出 Token
數量計算。LLM 處理時間涵蓋整個回應，包括 TTFT。初始化時間是執行
問題前準備 LLM 所需的時間。系統平均記憶體涵蓋整部開發板，包括
作業系統及其他正在執行的程序。
。

| 指標 | CPU 設定 | Neutron 設定 |
| --- | ---: | ---: |
| 已完成的回應 | 20/20 | 20/20 |
| 平均 TTFT | 0.37 秒 | 0.19 秒 |
| 平均生成速率 | 10.54 個 Token/秒 | 14.08 個 Token/秒 |
| 每題平均 LLM 處理時間 | 9.37 秒 | 6.95 秒 |
| LLM 初始化時間 | 37.51 秒 | 221.14 秒 |
| 系統平均記憶體用量 (MB（NXP 回報值）) | 2,269.86 | 4,118.57 |

結果資料夾包含從原始擷取資料複製的五個檔案，以及
一份衍生的逐題 JSON。 [CPU 摘要](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
及 [Neutron 摘要](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) 保留了廠商的
JSON 輸出。 [衍生的逐題資料](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
按固定版本問題檔的順序，轉錄兩份記錄中的輸入及輸出 Token 數、處理時間、生成速率
及 TTFT。

### 已擷取證據的範圍

記錄確認了兩次測試中由應用程式選擇的提供者。
基準測試封存資料未能核實個別運算子的配置、獨立
NPU 活動及啟動時的記憶體配置細節。已固定版本的問題項目
及記錄中的 ONNX Runtime 組建版本，確定了工作負載及執行階段。若要重現
完全相同的安裝，還需要供應商套件的修訂版本及
加密模型的校驗和。

## 解讀結果

- 在兩次條件相同的 Danube 測試中，Neutron 設定的平均 TTFT 較低，平均
  生成吞吐量較高，但初始化時間較長，平均系統
  記憶體用量亦較高。這些觀察結果各自只來自一次測試。規劃互動式應用程式時，請將啟動
  成本與每條問題的延遲分開考慮。
- 吞吐量比較應限於這兩種 Danube 設定。llama.cpp 的
  階段採用了不同的模型、量化格式、執行階段及工作負載。
  Danube 的全系統平均記憶體用量與 llama.cpp 抽樣所得的程序峰值
  衡量的亦是不同指標。

## 可選的主機練習：將 Qwen 轉換為 Q4_K_M

這個基於上游版本的轉換範例適用於 Linux 工作站。這項
轉換並未在本實驗中完整執行。所擷取的基準測試使用
上方以 SHA-256 識別、並在本機測試過的 GGUF。請準備已固定版本的 Qwen 權重，
安裝轉換所需的相依項目，並建置 `llama-quantize` ，以
已固定版本的 llama.cpp 原始碼為基礎，並按照其指南操作。請從原始碼
檢出目錄執行指令。
[已固定版本的 Qwen 權重](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [已固定版本的 llama.cpp 轉換指南](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

如果你在自己的開發板上嘗試，請使用新檔案本身的校驗和及測量結果。

[返回模組 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->