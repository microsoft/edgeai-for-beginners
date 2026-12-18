# オプション実習：NXP FRDM-i.MX95で量子化言語モデルを実行する

このオプション実習では、NXP FRDM-i.MX95を使って組み込み
Linux上のローカル推論を測定します。各手順は独立しているため、どちらか一方だけでも完了できます。
結果は実機ボードで取得した記録に基づいています。このガイドのセットアップと実行例は、再現のための手順です。手順全体を
ボード上で再実行したわけではありません。
ボード上で再実行したわけではありません。

- **手順A** ではllama.cppをビルドし、ARM64
  CPU上でQwen2.5-0.5B-Instruct GGUFを実行します。プロンプト処理、テキスト生成、プロセスメモリを測定します。
- **手順B** では、同じパッケージ済みDanube-500M-q8 ONNXモデルと質問セットをNXP eIQ GenAI Flowで
  2回実行します。CPUとNeutron
  実行プロバイダーの設定を比較します。

コミュニティ提供のこの実習では、 [量子化とモデル形式の選択](../../01.Introduce.md)
および [llama.cppのビルドと実行のワークフロー](../../02.Llamacpp.md) を組み込みLinuxに適用します。
また、 [Oliveのレッスン](../../03.MicrosoftOlive.md) ではONNXの最適化とプロバイダーの
選択を扱います。この実習では、NXPがすでにパッケージ化したモデルを使用します。測定値を自分のレイテンシ、スループット、メモリ要件に
[ワークフロー統合のレッスン](../../06.workflow-synthesis.md) で結び付け、
検討してください。

![1台のFRDM-i.MX95で実行する2種類の推論ワークロード。llama.cppはARM64 CPU上で Q4_K_M GGUFを実行します。eIQ GenAI Flowは、CPUまたはNeutron実行プロバイダーを選択して、パッケージ済みのq8 ONNXモデルを実行します。](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## ボードの前提条件と記録されたセットアップ

NXP Linuxを実行し、シェルからアクセスできるFRDM-i.MX95を用意します。
ボードサポートパッケージをインストールまたは起動するには、NXPのFRDM-IMX95ガイドを使って (（BSP）) を
新しいボードにセットアップします。手順Aでは、ボード上にAArch64 C/C++コンパイラーとCMakeが必要です。
ソースアーカイブとモデルはLinuxワークステーションでダウンロードし、
ボードに転送できます。 [NXP FRDM-IMX95スタートガイド](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| 項目 | 貢献者のボードメモとベンチマーク記録に基づく構成 |
| --- | --- |
| ボード | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linuxディストリビューション | NXP i.MX Distro 6.18-wrynose |
| カーネル | `6.18.37-2.1.0-g6e694eda40aa` |
| Linuxから認識されるRAMとスワップ | RAM 7.5 GiB、スワップなし |
| 連続メモリアロケーター (（CMA）) | `CmaTotal: 5177344 kB` Linuxの表示値 |
| Neutronデバイスとファームウェア | `/dev/neutron0` 存在、ファームウェア `3.2.1-0X0bcd547b` |
| ベンダー版ONNX Runtime | 1.24.3、ビルドコミット `2412fcb81` |

以下の読み取り専用チェックを使って、ボードを記録済みのセットアップと比較します。

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutronの前提条件

NXPは、互換性のあるBSP、Neutron対応デバイスツリー、BSPのONNX Runtime、および拡張CMAを備えたi.MX95 B0でのNeutron LLMサポートを文書化しています。
NXPは、互換性のあるBSP、Neutron対応デバイスツリー、BSPのONNX Runtime、および拡張CMAを備えたi.MX95 B0でのNeutron LLMサポートを文書化しています。
記録された実行で使われた正確なDTBとU-Boot設定は不明です。
`imx95-15x15-frdm-neutron.dtb` は、対応するNXPカーネルソースにあるターゲットです。
ターゲット名だけでは、ボードが起動したものを特定できません。現在のイメージでNeutronを有効にする必要がある場合は、
ボードのBSP手順に従ってください。
CPUワークロードはNeutronとは独立して実行できます。
[NXP Neutronのトラブルシューティング](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXPカーネルのDTBターゲット](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## 手順A：llama.cppでQwen2.5-0.5B-Instructを実行する

### ソースとモデルをダウンロードする

ボードのベンチマークでは、llama.cppのコミット
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`のGitアーカイブを使用しました。キャプチャされたバイナリの報告では
`build_commit: "unknown"` となっています。これはアーカイブにGit履歴が含まれていないためです。記録された
ソースアーカイブのSHA-256は
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`です。異なるGitまたは圧縮バージョンで
再作成したアーカイブは、ファイルハッシュが異なる場合があります。
ファイルハッシュが異なる場合があります。 [固定したllama.cppソース](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

より新しい [llama.cpp v1.1.1リリース](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
には、この実習の `llama-cli` フラグ (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) および `llama-bench` フラグ (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) が、その
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
および [ベンチマーク](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
のリファレンスに記載されていますが、ボードではテストされていないため、結果が異なる可能性があります。

小型の指示チューニング済みモデルを使うことで、CPU演習に必要なディスク容量とRAMを抑えられます。
CPU演習に必要なディスク容量とRAMを抑えられます。 Q4_K_M では、多くの重みが4ビット量子化され、一部のテンソルにはより高い
精度が使われています。GGUFのサイズは491,400,032バイトです。ベンチマークでは、630,167,424個のパラメーターと
485,452,288バイトの `model_size` を報告しています。これはテンソルデータを数えたものです。ファイルサイズとプロセスメモリは、
ディスク上のモデルメタデータや
メモリ内のランタイム割り当てなど、異なるものを計上します。
メモリ内のランタイム割り当てなど、異なるものを計上します。

ローカルでテストしたGGUFは、SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
で識別されます。固定したQwenのダウンロード元には、同じSHA-256とバイト数が公開されています。
ボード上のコピーの元の配布元とダウンロード経路は未検証です。
[固定したQwenファイルのメタデータ](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

以下の取得コマンドでソースアーカイブを再作成し、チェックサムが一致するモデルをダウンロードします。
Linuxワークステーションで実行してから、
`llama-source.tar.gz` とGGUFをボード上の `$HOME/imx95-lab` にコピーします。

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

### モデルを検証してllama.cppをビルドする

ボード上で、ダウンロードまたは転送したGGUFを検証します。
`sha256sum` が `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

と報告することを確認したら続行します。以下のコマンドはCPU向けのReleaseビルドを構成し、
`llama-cli` および `llama-bench` ターゲットをビルドします。固定したソースに基づく再現手順です。
元のビルドコマンドは入手できませんでした。

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### サンプルプロンプトを実行する

手順Aの残りのコマンドでも、同じシェルと作業ディレクトリを使います。
これは固定したCLIの動作確認用の例です。キャプチャした結果は
から得られたものです。 `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### スループットを測定する

貢献者のベンチマーク記録には、
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`と記録されています。ここで
`<local GGUF>` はボード上のモデルパスを表します。以下の実行例では、実習用のパスで同じオプションを
使用しています。128トークンのプロンプトと64トークンの生成は別々のフェーズで、それぞれ4スレッドで5回実行します。
それぞれ4スレッドで5回実行します。 [llama-benchのドキュメント](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| フェーズ | 平均トークン数/秒 | 標準偏差、トークン数/秒 |
| --- | ---: | ---: |
| プロンプト処理、128トークン | 18.389055 | 0.004735 |
| 生成、64トークン | 11.970925 | 0.003726 |

実行結果ではCPUバックエンドが報告されています。各値は、各テストを5回繰り返した平均です。
標準偏差は、5回のレートのばらつきを表します。
これらのベンチマークフェーズには、対話型の初回トークン出力時間の測定は含まれていません。
測定は含まれていません。 [スループットのJSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### プロセスメモリを測定する

別のボード実行では、各フェーズを1回ずつ実行し、 `VmHWM` サンプルを記録しました。
以下のポーリングループと0.2秒の間隔は再構成したものです。
元のループと間隔は未検証です。 `VmHWM` は、これまでのプロセスの最大
常駐セットサイズです。Linuxでは `kB` と表記され、単位は
1,024バイトです (KiB).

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

記録されたサンプルの最大値は **758,624 KiB (740.84 MiB)**. です。
プロセスの終了時にサンプリングが終わるため、観測した最大値を報告してください。このボードでは
`/usr/bin/time -v` はこのイメージ上でRSSに0を返したため、この結果では
の `/proc` サンプルを使用しています。
[メモリ測定のJSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWMのサンプル](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## 手順B：NXPのパッケージ済みDanube-500M-q8モデルをベンチマークする

### ベンダー環境を確認する

BSP向けのベンダー手順に従い、NXP eIQ GenAI Flowとパッケージ済みのDanube-500M-q8モデルを
インストールします。NXPは両方の設定に同じパッケージ済みINT8 ONNXモデルを提供しています。リンク先の公開リリースはセットアップの参考資料です。
リンク先の公開リリースはセットアップの参考資料です。
記録された実行で使われたパッケージのリビジョンと暗号化モデルのチェックサムは
不明です。この実習用に新規インストールした環境は検証されていません。
[NXPインストールガイド](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

インストール済みのデモンストレーターのディレクトリから、事前チェックを実行します。
でインストールした場合は、 `./install.sh --venv`最初に実行してください。 `source ./venv/bin/activate`.
システム全体へのデフォルトインストールでは、チェックを直接実行します。
でPythonバージョンを選択した場合は、 `--python`ONNX Runtimeのチェックにそのインタープリターを使います。
ONNX Runtimeのチェックにそのインタープリターを使います。

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

貢献者はベンダー環境で `CPUExecutionProvider` と
`NeutronExecutionProvider` の両方を報告しています。Neutronの実行では、
BSP提供のONNX Runtimeを使い、プロバイダーが公開されていることを確認してください。
[NXPランタイムのトラブルシューティング](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### 両方のプロバイダーで同じ質問を実行する

eIQ GenAI Flowの `benchmark_questions_file` 設定で選択されている質問ファイルを確認します。
Flowの `config.py`。インストールされているファイルが異なる場合は、両方の実行でこの固定ファイルのローカルコピーを指すように設定します。キャプチャした2つのログは、質問のテキストと順序が固定ファイルと一致していました。
キャプチャした2つのログは、質問のテキストと順序が固定ファイルと一致していました。
キャプチャした2つのログは、質問のテキストと順序が固定ファイルと一致していました。 [固定した20問のセット](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

同じ環境でコマンドを個別に実行します。 `-i keyb` はキーボード
入力モードを選択し、 `--output-mode text` はテキスト出力を選択し、 `-m` はモデルを選択し、
`-b` は質問ファイルを自動的に実行します。 `--use-neutron` は2回目の実行でNeutron
プロバイダーを要求します。検索拡張生成（ (RAG）、),
音声テキスト変換、およびテキスト音声変換は、両方の実行で無効です。

貢献者は、Neutron実行の
`--use-neutron` を含め、両方の実行に対するCLIオプションの記録を持っています。アーカイブされたレポートでは設定と選択されたプロバイダーが確認できます。
以下のシェルコマンドは、これらの設定とNXPが文書化したCLI構文から組み立てた再現例です。
以下のシェルコマンドは、これらの設定とNXPが文書化したCLI構文から組み立てた再現例です。 [NXPベンチマークモード](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutronオプション](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

各実行では、要約JSONと詳細ログが生成されます。ログの
`Actual ORT Execution Providers` フィールドを確認し、 `CPUExecutionProvider` 1回目の実行では
、2回目では `NeutronExecutionProvider` となっていることを確認します。記録された実行では、各質問の入力トークン数と生成トークン数も
一致していました。応答数は完了を示す指標です。出力品質は評価されていません。
出力品質は評価されていません。

### 記録されたDanubeの結果

初回トークン出力時間 (（TTFT）) は、LLMリクエストの開始から
最初の生成トークンを受け取るまでの遅延です。ベンダーの生成レートは、出力トークン数をTTFT後の処理時間で割った値です。LLM処理時間はTTFTを含む応答全体を対象とします。初期化時間は、質問の実行前にLLMを準備する時間です。平均システムメモリは、OSやその他の実行中プロセスを含むボード全体のメモリを対象とします。
LLM処理時間はTTFTを含む応答全体を対象とします。初期化時間は、質問の実行前にLLMを準備する時間です。
初期化時間は、質問の実行前にLLMを準備する時間です。
平均システムメモリは、OSやその他の実行中プロセスを含むボード全体のメモリを対象とします。
OSやその他の実行中プロセスを含むボード全体のメモリを対象とします。

| 指標 | CPU設定 | Neutron設定 |
| --- | ---: | ---: |
| 完了した応答数 | 20/20 | 20/20 |
| 平均TTFT | 0.37秒 | 0.19秒 |
| 平均生成レート | 10.54トークン/秒 | 14.08トークン/秒 |
| 質問あたりの平均LLM処理時間 | 9.37秒 | 6.95秒 |
| LLM初期化時間 | 37.51秒 | 221.14秒 |
| 平均システムメモリ使用量 (NXPの報告値、MB) | 2,269.86 | 4,118.57 |

結果フォルダーには、元のキャプチャからコピーした5つのファイルと、
質問ごとに派生させたJSONが1つ含まれています。 [CPUの要約](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
と [Neutronの要約](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) には、ベンダーの
JSON出力がそのまま保持されています。 [質問ごとの派生データ](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
には、固定した質問ファイルの順に、2つのログから転記した入力と出力のトークン数、処理時間、生成レート、
およびTTFTが含まれています。

### 収集された証拠の範囲

ログから、記録された2回の実行でアプリケーションが選択したプロバイダーを確認できます。
ベンチマークのアーカイブでは、個々の演算子の配置や、独立した
NPU の動作、起動時の割り当ての詳細は検証されていません。固定された質問と
記録された ONNX Runtime ビルドによって、ワークロードとランタイムを特定できます。
まったく同じインストールを再現するには、ベンダーパッケージのリビジョンと
暗号化されたモデルのチェックサムも必要です。

## 結果の解釈

- 条件を揃えた Danube の実行では、Neutron の設定の方が平均 TTFT が短く、
  平均生成スループットが高い一方、初期化に時間がかかり、平均システム
  メモリ使用量も多くなりました。これらの結果は各設定につき1回の実行から得られたものです。対話型アプリを計画する際は、起動
  コストと質問ごとのレイテンシを分けて検討してください。
- スループットの比較は、この2つの Danube 設定の間に限ってください。llama.cpp の
  各フェーズでは、モデル、量子化形式、ランタイム、ワークロードが異なります。
  また、Danube のシステム全体の平均メモリ使用量と llama.cpp のサンプリングされたプロセスのピーク値も、
  異なるものを測定しています。

## 任意のホスト演習：Qwen の変換先： Q4_K_M

このアップストリームに基づく変換例は、Linux ワークステーション向けです。
このラボでは、変換を最初から最後まで実行していません。記録されたベンチマークでは、
上記の SHA-256 で特定される、ローカルでテスト済みの GGUF を使用しています。固定された Qwen の重みを用意し、
変換用の依存関係をインストールして、次をビルドします： `llama-quantize` ビルド元は、
固定された llama.cpp ソースです。そのガイドを使用してください。コマンドはソースの
チェックアウト先で実行してください。
[固定された Qwen の重み](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [固定された llama.cpp 変換ガイド](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

ボードで試す場合は、新しいファイル自体のチェックサムと測定値を使用してください。

[Module 04 に戻る](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->