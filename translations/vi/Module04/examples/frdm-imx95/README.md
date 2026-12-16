# Thực hành tùy chọn: Chạy mô hình ngôn ngữ lượng tử hóa trên NXP FRDM-i.MX95

Bài thực hành tùy chọn này sử dụng NXP FRDM-i.MX95 để đo hiệu năng suy luận cục bộ trên
Linux. Mỗi lộ trình hoạt động độc lập, vì vậy bạn có thể hoàn thành một trong hai.
Kết quả được lấy từ các lần ghi nhận trên bo mạch vật lý. Các bước thiết lập và ví dụ chạy trong
hướng dẫn này là chỉ dẫn để tái hiện kết quả. Toàn bộ chỉ dẫn chưa được
thực hiện lại trên bo mạch.

- **Lộ trình A** biên dịch llama.cpp và chạy GGUF Qwen2.5-0.5B-Instruct trên
  CPU ARM64. Bạn sẽ đo thời gian xử lý prompt, tạo văn bản và bộ nhớ tiến trình.
- **Lộ trình B** chạy cùng mô hình ONNX Danube-500M-q8 đã đóng gói và cùng bộ câu hỏi
  hai lần trong NXP eIQ GenAI Flow. Bạn sẽ so sánh các thiết lập CPU và
  execution provider Neutron.

Bài thực hành do cộng đồng đóng góp này áp dụng [các lựa chọn lượng tử hóa và định dạng mô hình](../../01.Introduce.md)
cùng với [quy trình biên dịch và chạy llama.cpp](../../02.Llamacpp.md) trên Linux nhúng.
Bài học [về Olive](../../03.MicrosoftOlive.md) đề cập đến tối ưu hóa ONNX và lựa chọn provider.
Bài thực hành này bắt đầu với một mô hình đã được NXP đóng gói. Hãy dùng
[bài học tổng hợp quy trình](../../06.workflow-synthesis.md) để đối chiếu các phép đo
với yêu cầu về độ trễ, thông lượng và bộ nhớ của riêng bạn.

![Hai tác vụ suy luận trên cùng một FRDM-i.MX95. llama.cpp chạy một Q4_K_M GGUF trên CPU ARM64. eIQ GenAI Flow chạy mô hình ONNX q8 đã đóng gói với execution provider CPU hoặc Neutron được chọn.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Yêu cầu về bo mạch và cấu hình đã ghi nhận

Bắt đầu với FRDM-i.MX95 chạy NXP Linux và có thể truy cập qua shell.
Dùng hướng dẫn FRDM-IMX95 của NXP để cài đặt hoặc khởi động một gói hỗ trợ bo mạch ((BSP)) trên
bo mạch mới. Lộ trình A cần trình biên dịch AArch64 C/C++ và CMake trên bo mạch.
Có thể tải kho lưu trữ mã nguồn và mô hình xuống máy trạm Linux rồi
chuyển chúng sang bo mạch. [Hướng dẫn bắt đầu với NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Thuộc tính | Cấu hình theo ghi chú về bo mạch và hồ sơ đo điểm chuẩn của người đóng góp |
| --- | --- |
| Bo mạch | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Bản phân phối Linux | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM và swap hiển thị với Linux | RAM 7.5 GiB, không có swap |
| Bộ cấp phát bộ nhớ liên tục (CMA) | `CmaTotal: 5177344 kB` theo thông tin Linux hiển thị |
| Thiết bị và firmware Neutron | `/dev/neutron0` có, firmware `3.2.1-0X0bcd547b` |
| ONNX Runtime của nhà cung cấp | 1.24.3, mã commit bản dựng `2412fcb81` |

Dùng các lệnh kiểm tra chỉ đọc này để so sánh bo mạch của bạn với cấu hình đã ghi nhận:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Điều kiện tiên quyết cho Neutron

NXP ghi nhận hỗ trợ LLM Neutron cho i.MX95 B0 với BSP tương thích,
device tree có bật Neutron, ONNX Runtime của BSP và CMA mở rộng.
Không rõ chính xác DTB và thiết lập U-Boot được dùng trong các lần chạy đã ghi nhận.
`imx95-15x15-frdm-neutron.dtb` là một mục tiêu trong mã nguồn kernel NXP tương ứng.
Chỉ riêng tên mục tiêu không thể xác định bo mạch đã khởi động bằng cấu hình nào. Hãy làm theo
hướng dẫn BSP dành cho bo mạch của bạn nếu cần bật Neutron trong image hiện tại.
Các tác vụ CPU có thể chạy độc lập với Neutron.
[Khắc phục sự cố NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Mục tiêu DTB của kernel NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Lộ trình A: Chạy Qwen2.5-0.5B-Instruct bằng llama.cpp

### Tải mã nguồn và mô hình

Bài đo điểm chuẩn trên bo mạch sử dụng kho lưu trữ Git của llama.cpp tại commit
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Tệp nhị phân được ghi nhận báo
`build_commit: "unknown"` vì kho lưu trữ không bao gồm lịch sử Git. Kho lưu trữ mã nguồn đã ghi nhận
có SHA-256 là
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Kho lưu trữ
được tạo lại bằng phiên bản Git hoặc nén khác có thể có mã băm tệp
khác. [Mã nguồn llama.cpp được ghim phiên bản](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Bản phát hành mới hơn [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
mô tả các `llama-cli` cờ (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) và `llama-bench` cờ (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) của bài thực hành trong tài liệu
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
và [đo điểm chuẩn](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
tham khảo, nhưng chưa được thử nghiệm trên bo mạch và kết quả có thể khác.

Mô hình nhỏ được tinh chỉnh theo chỉ dẫn giúp giảm yêu cầu về dung lượng đĩa và RAM cho
bài thực hành CPU. Q4_K_M sử dụng lượng tử hóa 4 bit cho nhiều trọng số và độ
chính xác cao hơn cho một số tensor được chọn. GGUF có kích thước 491,400,032 byte. Bài đo điểm chuẩn
báo cáo 630,167,424 tham số và `model_size` là 485,452,288
byte, tính theo dữ liệu tensor. Kích thước tệp và bộ nhớ tiến trình tính đến
những yếu tố khác nhau, bao gồm siêu dữ liệu mô hình trên đĩa và các phần cấp phát khi chạy trong
bộ nhớ.

GGUF được kiểm tra cục bộ được xác định bằng SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Bản tải Qwen được ghim phiên bản công bố cùng SHA-256 và số byte. Nhà phân phối
ban đầu và đường tải xuống của bản sao trên bo mạch vẫn chưa được xác minh.
[Siêu dữ liệu tệp Qwen được ghim phiên bản](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Các lệnh tải xuống này tạo lại kho lưu trữ mã nguồn và tải mô hình có
checksum khớp. Hãy chạy chúng trên máy trạm Linux, sau đó sao chép
`llama-source.tar.gz` và GGUF vào `$HOME/imx95-lab` trên bo mạch.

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

### Xác minh mô hình và biên dịch llama.cpp

Trên bo mạch, xác minh GGUF đã tải xuống hoặc chuyển sang. Tiếp tục khi
`sha256sum` hiển thị `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Các lệnh dưới đây cấu hình bản dựng Release cho CPU và biên dịch các mục tiêu
`llama-cli` và `llama-bench` . Đây là các bước tái hiện dựa trên
mã nguồn được ghim phiên bản. Không có lệnh gọi bản dựng ban đầu.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Chạy prompt mẫu

Dùng cùng shell và thư mục làm việc cho các lệnh Lộ trình A còn lại.
Đây là phép thử nhanh minh họa cho CLI đã ghim phiên bản. Kết quả được ghi nhận
lấy từ `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Đo thông lượng

Bản ghi chép đo điểm chuẩn của người đóng góp lưu lại
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, trong đó
`<local GGUF>` là đường dẫn mô hình trên bo mạch. Ví dụ có thể chạy dưới đây
dùng cùng tùy chọn với các đường dẫn của bài thực hành. Các bài kiểm tra prompt 128 token và tạo 64 token
là hai giai đoạn riêng biệt, mỗi giai đoạn chạy năm lần với bốn luồng. [Tài liệu llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Giai đoạn | Số token trung bình/giây | Độ lệch chuẩn, token/giây |
| --- | ---: | ---: |
| Xử lý prompt, 128 token | 18.389055 | 0.004735 |
| Tạo, 64 token | 11.970925 | 0.003726 |

Lần chạy báo cáo backend CPU. Mỗi giá trị là trung bình của năm lần lặp
riêng cho bài kiểm tra tương ứng. Độ lệch chuẩn cho biết mức độ dao động của tốc độ qua năm lần chạy.
Các giai đoạn đo điểm chuẩn này không bao gồm phép đo thời gian đến token đầu tiên
trong tương tác. [JSON thông lượng](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Đo bộ nhớ tiến trình

Một lần chạy riêng trên bo mạch ghi nhận một lần lặp cho mỗi giai đoạn và `VmHWM` các mẫu.
Vòng lặp thăm dò và khoảng thời gian 0.2 giây dưới đây là phần dựng lại. Vòng lặp
và khoảng thời gian ban đầu chưa được xác minh. `VmHWM` là kích thước tập hợp thường trú tối đa
của tiến trình tính đến thời điểm đó. Linux gắn nhãn giá trị này là `kB` và báo cáo theo đơn vị
1.024 byte (KiB).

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

Mẫu ghi nhận cao nhất là **758,624 KiB (740.84 MiB)**. Việc lấy mẫu kết thúc
khi tiến trình thoát, vì vậy hãy báo cáo giá trị tối đa bạn quan sát được. Trên image này,
`/usr/bin/time -v` trả về RSS bằng không; kết quả này sử dụng
các mẫu `/proc` đó.
[JSON lần chạy bộ nhớ](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [Các mẫu VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Lộ trình B: Đo điểm chuẩn mô hình Danube-500M-q8 được NXP đóng gói

### Kiểm tra môi trường của nhà cung cấp

Cài đặt NXP eIQ GenAI Flow và mô hình Danube-500M-q8 được đóng gói theo
hướng dẫn của nhà cung cấp dành cho BSP của bạn. NXP cung cấp cùng một mô hình ONNX INT8
đã đóng gói cho cả hai thiết lập. Bản phát hành công khai được liên kết là tài liệu tham khảo để thiết lập.
Không rõ phiên bản gói và checksum của mô hình được mã hóa từ các lần chạy
đã ghi nhận. Chưa xác minh việc cài đặt mới cho bài thực hành này.
[Hướng dẫn cài đặt của NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Chạy các bước kiểm tra sơ bộ từ thư mục demonstrator đã cài đặt. Nếu bạn
đã cài đặt bằng `./install.sh --venv`, hãy chạy trước `source ./venv/bin/activate`.
Với cài đặt mặc định trên toàn hệ thống, chạy trực tiếp các bước kiểm tra. Nếu bạn
chọn phiên bản Python bằng `--python`, hãy dùng trình thông dịch đó cho bước kiểm tra
ONNX Runtime.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Người đóng góp báo cáo cả `CPUExecutionProvider` và
`NeutronExecutionProvider` trong môi trường của nhà cung cấp. Với lần chạy Neutron,
hãy dùng ONNX Runtime do BSP cung cấp và kiểm tra xem nó có cung cấp provider này hay không.
[Khắc phục sự cố NXP Runtime](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Chạy cùng bộ câu hỏi với cả hai provider

Kiểm tra tệp câu hỏi được chọn bởi `benchmark_questions_file` trong eIQ GenAI
Flow `config.py`. Nếu tệp được cài đặt khác với tệp này, hãy trỏ thiết lập đó đến một bản
sao cục bộ của tệp đã ghim phiên bản cho cả hai lần chạy. Hai nhật ký được ghi nhận khớp với tệp đã ghim
phiên bản về nội dung và thứ tự câu hỏi. [Bộ 20 câu hỏi đã ghim phiên bản](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Chạy riêng từng lệnh trong cùng một môi trường. `-i keyb` chọn chế độ
nhập từ bàn phím, `--output-mode text` chọn đầu ra văn bản, `-m` chọn mô hình và
`-b` tự động chạy tệp câu hỏi. `--use-neutron` yêu cầu provider Neutron
cho lần chạy thứ hai. Tạo sinh tăng cường truy xuất ((RAG),),
chuyển giọng nói thành văn bản và chuyển văn bản thành giọng nói đều tắt trong cả hai lần chạy.

Người đóng góp có bản ghi chép các tùy chọn CLI cho cả hai lần chạy, bao gồm
`--use-neutron` cho lần chạy Neutron. Các báo cáo được lưu trữ xác nhận các thiết lập
và provider đã chọn. Các dòng lệnh shell dưới đây là ví dụ tái hiện
được tổng hợp từ những thiết lập đó và cú pháp CLI do NXP tài liệu hóa. [Chế độ đo điểm chuẩn NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Tùy chọn NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Mỗi lần chạy tạo ra một JSON tóm tắt và một nhật ký chi tiết. Kiểm tra trường
`Actual ORT Execution Providers` trong nhật ký để biết `CPUExecutionProvider` ở lần chạy thứ nhất
và `NeutronExecutionProvider` ở lần chạy thứ hai. Các lần chạy được ghi nhận cũng khớp
về số token đầu vào và được tạo cho mỗi câu hỏi. Số lượng phản hồi đo mức độ
hoàn tất. Chất lượng đầu ra chưa được đánh giá.

### Kết quả Danube đã ghi nhận

Thời gian đến token đầu tiên ((TTFT)) là độ trễ từ lúc bắt đầu một yêu cầu LLM đến khi nhận được
token đầu tiên được tạo. Tốc độ tạo của nhà cung cấp lấy số token đầu ra
chia cho thời gian xử lý sau TTFT. Thời gian xử lý LLM bao gồm toàn bộ
phản hồi, kể cả TTFT. Thời gian khởi tạo là thời gian chuẩn bị LLM trước khi
chạy các câu hỏi. Bộ nhớ hệ thống trung bình bao gồm toàn bộ bo mạch, cả
hệ điều hành và các tiến trình khác đang chạy.

| Chỉ số | Thiết lập CPU | Thiết lập Neutron |
| --- | ---: | ---: |
| Số phản hồi hoàn tất | 20/20 | 20/20 |
| TTFT trung bình | 0.37 s | 0.19 s |
| Tốc độ tạo trung bình | 10.54 token/giây | 14.08 token/giây |
| Thời gian xử lý LLM trung bình mỗi câu hỏi | 9.37 s | 6.95 s |
| Thời gian khởi tạo LLM | 37.51 s | 221.14 s |
| Mức sử dụng bộ nhớ hệ thống trung bình (MB theo báo cáo của NXP) | 2,269.86 | 4,118.57 |

Thư mục kết quả chứa năm tệp được sao chép từ các bản ghi ban đầu và
một JSON theo từng câu hỏi được tạo ra. Bản [tóm tắt CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
và [bản tóm tắt Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) giữ nguyên đầu ra
JSON của nhà cung cấp. Dữ liệu [theo từng câu hỏi được tạo ra](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
ghi lại số lượng token đầu vào và đầu ra, thời gian xử lý, tốc độ tạo
và TTFT từ hai nhật ký theo thứ tự của tệp câu hỏi đã ghim phiên bản.

### Phạm vi bằng chứng đã thu thập

Nhật ký xác nhận các provider do ứng dụng lựa chọn trong hai lần chạy được ghi nhận.
Kho lưu trữ benchmark không xác minh được vị trí đặt từng toán tử, hoạt động
độc lập của NPU và chi tiết cấp phát khi khởi động. Các câu hỏi được ghim
cùng bản dựng ONNX Runtime được ghi nhận xác định workload và runtime. Để lặp lại
chính xác quá trình cài đặt cũng cần phiên bản gói của nhà cung cấp và
checksum của mô hình được mã hóa.

## Diễn giải kết quả

- Trong các lần chạy Danube được đối chiếu, thiết lập Neutron có TTFT trung bình thấp hơn và
  thông lượng tạo sinh trung bình cao hơn, thời gian khởi tạo lâu hơn và mức sử dụng bộ nhớ hệ thống trung bình
  cao hơn. Các quan sát này đến từ một lần chạy cho mỗi thiết lập. Hãy xem xét chi phí khởi động
  riêng biệt với độ trễ cho từng câu hỏi khi lập kế hoạch cho ứng dụng tương tác.
- Chỉ so sánh thông lượng giữa hai thiết lập Danube đó. Các giai đoạn của llama.cpp
  sử dụng mô hình, định dạng lượng tử hóa, runtime và workload khác.
  Mức bộ nhớ trung bình toàn hệ thống của Danube và mức bộ nhớ đỉnh của tiến trình llama.cpp được lấy mẫu cũng
  là các đại lượng khác nhau.

## Bài thực hành tùy chọn trên máy chủ: Chuyển đổi Qwen sang Q4_K_M

Ví dụ chuyển đổi dựa trên upstream này dành cho máy trạm Linux. Quá trình
chuyển đổi chưa được chạy từ đầu đến cuối cho bài thực hành này. Benchmark được ghi nhận sử dụng
tệp GGUF đã được kiểm thử cục bộ, được xác định bằng SHA-256 ở trên. Chuẩn bị các trọng số Qwen đã ghim,
cài đặt các phần phụ thuộc chuyển đổi và dựng `llama-quantize` từ
mã nguồn llama.cpp đã ghim theo hướng dẫn. Chạy các lệnh từ thư mục mã nguồn
đã checkout.
[Trọng số Qwen đã ghim](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Hướng dẫn chuyển đổi llama.cpp đã ghim](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Nếu thử trên bo mạch của bạn, hãy dùng checksum và số đo riêng của tệp mới.

[Quay lại Mô-đun 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->