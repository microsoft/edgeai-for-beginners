# 선택 실습: NXP FRDM-i.MX95에서 양자화 언어 모델 실행

이 선택 실습에서는 NXP FRDM-i.MX95를 사용해 임베디드
Linux에서 로컬 추론을 측정합니다. 각 경로는 독립적으로 진행할 수 있으므로 둘 중 하나만 완료해도 됩니다.
결과는 실제 보드에서 캡처한 것입니다. 이 안내서의 설정 및 실행 예시는
재현을 위한 지침입니다. 전체 지침을 보드에서
다시 실행해 검증한 것은 아닙니다.

- **경로 A** 는 llama.cpp를 빌드하고 ARM64
  CPU에서 Qwen2.5-0.5B-Instruct GGUF를 실행합니다. 프롬프트 처리, 텍스트 생성, 프로세스 메모리를 측정합니다.
- **경로 B** 는 패키징된 동일한 Danube-500M-q8 ONNX 모델과 질문 세트를
  NXP eIQ GenAI Flow에서 두 번 실행합니다. CPU 및 Neutron
  실행 공급자 설정을 비교합니다.

커뮤니티에서 제공한 이 실습은 [양자화 및 모델 형식 선택](../../01.Introduce.md)
과 [llama.cpp 빌드 및 실행 워크플로](../../02.Llamacpp.md) 를 임베디드 Linux에 적용합니다.
이 [Olive 실습](../../03.MicrosoftOlive.md) 에서는 ONNX 최적화와 공급자
선택을 다룹니다. 이 실습은 NXP에서 이미 패키징한 모델로 시작합니다. 측정값을
[워크플로 종합 실습](../../06.workflow-synthesis.md) 과 연계해
자신의 지연 시간, 처리량, 메모리 요구 사항을 고려해 보세요.

![FRDM-i.MX95 한 대에서 실행하는 두 가지 추론 워크로드. llama.cpp는 Q4_K_M ARM64 CPU에서 GGUF를 실행합니다. eIQ GenAI Flow는 CPU 또는 Neutron 실행 공급자를 선택해 패키징된 q8 ONNX 모델을 실행합니다.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## 보드 사전 요구 사항 및 기록된 설정

NXP Linux를 실행하고 셸로 접근할 수 있는 FRDM-i.MX95로 시작하세요.
NXP의 FRDM-IMX95 가이드를 따라 보드 지원 패키지 ((BSP)) 를 설치하거나 새
보드에서 부팅하세요. 경로 A에는 보드에 AArch64 C/C++ 컴파일러와 CMake가 필요합니다.
소스 아카이브와 모델은 Linux 워크스테이션에서 다운로드한 다음
보드로 전송할 수 있습니다. [NXP FRDM-IMX95 시작하기 가이드](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| 속성 | 기여자가 작성한 보드 메모 및 벤치마크 기록의 구성 |
| --- | --- |
| 보드 | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux 배포판 | NXP i.MX Distro 6.18-wrynose |
| 커널 | `6.18.37-2.1.0-g6e694eda40aa` |
| Linux에서 확인되는 RAM 및 스왑 | RAM 7.5 GiB, 스왑 없음 |
| 연속 메모리 할당자 ((CMA)) | `CmaTotal: 5177344 kB` Linux에 표시된 값 |
| Neutron 장치 및 펌웨어 | `/dev/neutron0` 존재, 펌웨어 `3.2.1-0X0bcd547b` |
| 공급업체 ONNX Runtime | 1.24.3, 빌드 커밋 `2412fcb81` |

다음 읽기 전용 점검을 사용해 보드를 기록된 설정과 비교하세요:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron 사전 요구 사항

NXP는 호환되는 BSP, Neutron 지원 장치 트리, BSP의 ONNX Runtime 및 확장 CMA를 갖춘 i.MX95 B0에서
Neutron LLM을 지원한다고 문서화하고 있습니다.
기록된 실행에 사용된 정확한 DTB 및 U-Boot 설정은 알려져 있지 않습니다.
`imx95-15x15-frdm-neutron.dtb` 는 일치하는 NXP 커널 소스의 대상입니다.
대상 이름만으로는 보드가 어떤 항목으로 부팅했는지 알 수 없습니다. 현재 이미지에서 Neutron을 활성화해야 한다면
보드의 BSP 지침을 따르세요.
CPU 워크로드는 Neutron과 독립적으로 실행할 수 있습니다.
[NXP Neutron 문제 해결](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP 커널 DTB 대상](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## 경로 A: llama.cpp로 Qwen2.5-0.5B-Instruct 실행

### 소스 및 모델 다운로드

보드 벤치마크에는 llama.cpp 커밋
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`의 Git 아카이브를 사용했습니다. 캡처된 바이너리는
`build_commit: "unknown"` 아카이브에 Git 기록이 없기 때문에 이를 보고합니다. 기록된
소스 아카이브의 SHA-256은
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`입니다. 다른 Git 또는 압축 버전으로
다시 만든 아카이브는 파일 해시가
다를 수 있습니다. [고정된 llama.cpp 소스](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

최신 [llama.cpp v1.1.1 릴리스](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
에는 실습에서 사용한 `llama-cli` 플래그 (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) 와 `llama-bench` 플래그 (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) 가
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
및 [벤치마크](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
참조 자료에 문서화되어 있지만, 보드에서 테스트하지 않았으므로 결과가 다를 수 있습니다.

작고 명령어에 맞게 미세 조정된 모델을 사용하면
CPU 실습에 필요한 디스크와 RAM 용량을 줄일 수 있습니다. Q4_K_M 는 많은 가중치에 4비트 양자화를, 선택된 텐서에는 더 높은
정밀도를 사용합니다. GGUF 크기는 491,400,032바이트입니다. 벤치마크는
매개변수 630,167,424개와 `model_size` 485,452,288바이트의
를 보고하며, 이는 텐서 데이터를 계산한 것입니다. 파일 크기와 프로세스 메모리는 디스크의 모델 메타데이터와 메모리의 런타임 할당 등
서로 다른 항목을 고려합니다.
메모리에서

로컬에서 테스트한 GGUF는 SHA-256으로 식별됩니다.
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
고정된 Qwen 다운로드에는 동일한 SHA-256 및 바이트 수가 공개되어 있습니다. 보드에 복사된 파일의
원래 배포자와 다운로드 경로는 확인되지 않았습니다.
[고정된 Qwen 파일 메타데이터](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

다음 다운로드 명령은 소스 아카이브를 다시 만들고
체크섬이 일치하는 모델을 다운로드합니다. Linux 워크스테이션에서 실행한 다음
`llama-source.tar.gz` 와 GGUF를 보드의 `$HOME/imx95-lab` 로 복사하세요.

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

### 모델 확인 및 llama.cpp 빌드

보드에서 다운로드하거나 전송한 GGUF를 확인하세요. 그다음
`sha256sum` 가 다음을 보고하면 계속 진행하세요: `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

아래 명령은 CPU용 Release 빌드를 구성하고
`llama-cli` 및 `llama-bench` 대상을 빌드합니다. 고정된 소스를 바탕으로 한 재현 단계이며,
원래 빌드 명령은 확인할 수 없었습니다.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### 샘플 프롬프트 실행

경로 A의 나머지 명령에서도 같은 셸과 작업 디렉터리를 사용하세요.
이는 고정된 CLI를 시험하기 위한 예시 스모크 테스트입니다. 캡처된 결과는
에서 나왔습니다. `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### 처리량 측정

기여자의 벤치마크 기록에는
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`가 기록되어 있으며, 여기서
`<local GGUF>` 는 보드의 모델 경로를 나타냅니다. 아래 실행 가능한 예시는 실습 경로를 사용해 동일한 옵션을
적용합니다. 128토큰 프롬프트와 64토큰 생성 테스트는 서로 별개의 단계이며, 각각 네 개 스레드로
다섯 번 실행합니다. [llama-bench 문서](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| 단계 | 평균 토큰/초 | 표준 편차, 토큰/초 |
| --- | ---: | ---: |
| 프롬프트 처리, 128토큰 | 18.389055 | 0.004735 |
| 생성, 64토큰 | 11.970925 | 0.003726 |

실행 결과 CPU 백엔드가 보고되었습니다. 각 값은 해당 테스트를 다섯 번 반복한 평균입니다.
표준 편차는 다섯 번의 속도 값이 얼마나 달랐는지를 나타냅니다.
이 벤치마크 단계에는 대화형 첫 토큰 도달 시간 측정이 포함되지 않습니다.
측정입니다. [처리량 JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### 프로세스 메모리 측정

별도의 보드 실행에서는 단계마다 한 번씩 기록했고 `VmHWM` 샘플을 수집했습니다.
아래 폴링 루프와 0.2초 간격은 재구성한 것입니다.
원래 루프와 간격은 확인되지 않았습니다. `VmHWM` 는 지금까지 프로세스가 사용한 최대
상주 세트 크기입니다. Linux에서는 이를 `kB` 라고 표시하고
1,024바이트 ((KiB) 단위로 보고합니다.).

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

기록된 샘플 중 가장 큰 값은 **758,624 KiB ((740.84 MiB)였습니다.)**. 프로세스가 종료되면 샘플링이
끝나므로 관측한 최대값을 보고하세요. 이 이미지에서는 보드의
`/usr/bin/time -v` 가 RSS에 대해 0을 반환했으며, 이 결과는
의 `/proc` 샘플을 사용합니다.
[메모리 실행 JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM 샘플](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## 경로 B: NXP의 패키징된 Danube-500M-q8 모델 벤치마크

### 공급업체 환경 확인

BSP에 해당하는 공급업체 지침에 따라 NXP eIQ GenAI Flow와 패키징된 Danube-500M-q8 모델을 설치하세요.
NXP는 두 설정 모두에 동일한 패키징된 INT8 ONNX 모델을 제공합니다.
링크된 공개 릴리스는 설정 참고 자료입니다.
기록된 실행의 패키지 리비전과 암호화된 모델 체크섬은
알려져 있지 않습니다. 이 실습을 위해 새로 설치해 검증하지는 않았습니다.
[NXP 설치 가이드](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

설치된 데모 디렉터리에서 사전 점검을 실행하세요. 다음 옵션으로
설치했다면 `./install.sh --venv`, 먼저 실행하세요. `source ./venv/bin/activate`.
기본 시스템 전체 설치에서는 점검을 직접 실행하세요. 다음으로 Python 버전을
선택했다면 `--python`, ONNX Runtime 점검에도 해당 인터프리터를 사용하세요.
를 확인하세요.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

기여자는 공급업체 환경에서 `CPUExecutionProvider` 와
`NeutronExecutionProvider` 를 모두 보고했습니다. Neutron 실행에서는
BSP에서 제공하는 ONNX Runtime을 사용하고, 해당 런타임에서 공급자가 노출되는지 확인하세요.
[NXP 런타임 문제 해결](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### 두 공급자로 동일한 질문 실행

eIQ GenAI에서 `benchmark_questions_file` 선택한 질문 파일을 확인하세요.
Flow의 `config.py`입니다. 설치된 파일이 다르면 해당 설정이 두 실행 모두에서 고정된 파일의 로컬 복사본을 가리키도록 하세요. 캡처된 두
로그는 질문 텍스트와 순서가 고정된 파일과 일치했습니다.
파일과 일치했습니다. [고정된 20개 질문 세트](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

같은 환경에서 명령을 각각 따로 실행하세요. `-i keyb` 는 키보드
입력 모드를, `--output-mode text` 는 텍스트 출력을, `-m` 는 모델을 선택하며,
`-b` 는 질문 파일을 자동으로 실행합니다. `--use-neutron` 는 두 번째 실행에서 Neutron
공급자를 요청합니다. 검색 증강 생성 ((RAG),),
음성-텍스트 변환 및 텍스트-음성 변환은 두 실행 모두에서 꺼져 있습니다.

기여자는 Neutron 실행의
`--use-neutron` 를 포함해 두 실행의 CLI 옵션 기록을 보유하고 있습니다. 보관된 보고서는 설정과
선택된 공급자를 확인해 줍니다. 아래 셸 명령은 해당 설정과 NXP에서 문서화한 CLI 구문을 바탕으로
조합한 재현 예시입니다. [NXP 벤치마크 모드](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron 옵션](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

각 실행은 요약 JSON과 상세 로그를 생성합니다. 로그의
`Actual ORT Execution Providers` 필드에서 첫 번째 `CPUExecutionProvider` 실행의
와 두 번째 실행의 `NeutronExecutionProvider` 를 확인하세요. 기록된 실행에서는 각 질문의 입력 및 생성 토큰 수도 서로 일치했습니다.
응답 수는 완료 여부를 나타냅니다.
출력 품질은 평가하지 않았습니다.

### 기록된 Danube 결과

첫 토큰 도달 시간 ((TTFT)) 은 LLM 요청을 시작한 시점부터
첫 번째 생성 토큰을 받을 때까지의 지연 시간입니다. 공급업체의 생성 속도는 출력 토큰 수를 TTFT 이후 처리 시간으로 나눕니다. LLM 처리 시간은 TTFT를 포함한 전체 응답 시간을 나타냅니다. 초기화 시간은
질문 실행 전 LLM을 준비하는 데 걸리는 시간입니다.
평균 시스템 메모리는 운영체제와 기타 실행 중인 프로세스를 포함해 보드 전체를 대상으로 합니다.
합니다.
포함합니다.

| 측정 항목 | CPU 설정 | Neutron 설정 |
| --- | ---: | ---: |
| 완료된 응답 | 20/20 | 20/20 |
| 평균 TTFT | 0.37초 | 0.19초 |
| 평균 생성 속도 | 초당 10.54토큰/초 | 초당 14.08토큰/초 |
| 질문당 평균 LLM 처리 시간 | 9.37초 | 6.95초 |
| LLM 초기화 시간 | 37.51초 | 221.14초 |
| 평균 시스템 메모리 사용량 (NXP가 보고한 MB) | 2,269.86 | 4,118.57 |

결과 폴더에는 원본 캡처에서 복사한 파일 다섯 개와
파생된 질문별 JSON 하나가 들어 있습니다. [CPU 요약](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
과 [Neutron 요약](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) 에는 공급업체의
JSON 출력이 보존되어 있습니다. [파생된 질문별 데이터](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
에는 고정된 질문 파일 순서대로 두 로그의 입력 및 출력 토큰 수, 처리 시간, 생성 속도,
TTFT가 기록되어 있습니다.

### 캡처된 증거의 범위

로그를 통해 기록된 두 실행에서 애플리케이션이 선택한 공급자를 확인할 수 있습니다.
벤치마크 아카이브만으로는 개별 연산자의 배치, 독립적인
NPU 활동, 시작 시 메모리 할당 세부 정보를 확인할 수 없습니다. 고정된 질문과
기록된 ONNX Runtime 빌드를 통해 워크로드와 런타임을 파악할 수 있습니다. 동일한
설치를 재현하려면 공급업체 패키지 리비전과
암호화된 모델 체크섬도 필요합니다.

## 결과 해석

- 조건을 맞춘 Danube 실행에서 Neutron 설정은 평균 TTFT가 더 낮고 평균
  생성 처리량은 더 높았지만, 초기화 시간은 더 길고 평균 시스템
  메모리 사용량은 더 높았습니다. 이러한 관측 결과는 설정별 단일 실행에서 나온 것입니다. 대화형 앱을 계획할 때는
  질문별 지연 시간과 시작 비용을 별도로 고려하세요.
- 처리량 비교는 해당 두 Danube 설정 내에서만 수행하세요. llama.cpp
  단계에서는 다른 모델, 양자화 형식, 런타임 및 워크로드를 사용합니다.
  Danube의 시스템 전체 평균 메모리와 llama.cpp의 샘플링된 프로세스 최고 메모리도
  서로 다른 항목을 측정합니다.

## 선택적 호스트 실습: Qwen을 다음 형식으로 변환하기: Q4_K_M

업스트림 기반 변환 예제는 Linux 워크스테이션용입니다. 이 실습에서는
변환을 처음부터 끝까지 실행하지 않았습니다. 캡처된 벤치마크는 위의 SHA-256으로 식별된
로컬에서 테스트한 GGUF를 사용합니다. 고정된 Qwen 가중치를 준비하고,
변환 종속 항목을 설치한 다음 고정된 llama.cpp 소스에서 `llama-quantize` 빌드하세요. 가이드에 따라
체크아웃한 소스에서 명령을 실행하세요.
소스 체크아웃에서 명령을 실행하세요.
[고정된 Qwen 가중치](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [고정된 llama.cpp 변환 가이드](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

보드에서 시도한다면 새 파일 자체의 체크섬과 측정값을 사용하세요.

[모듈 04로 돌아가기](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->