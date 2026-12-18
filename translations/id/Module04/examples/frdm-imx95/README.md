# Lab opsional: Jalankan model bahasa terkuantisasi di NXP FRDM-i.MX95

Lab opsional ini menggunakan NXP FRDM-i.MX95 untuk mengukur inferensi lokal pada perangkat tertanam
Linux. Setiap jalur dapat dikerjakan secara mandiri, jadi Anda dapat menyelesaikan salah satunya.
Hasilnya berasal dari pengambilan data pada papan fisik. Penyiapan dan contoh eksekusi dalam
panduan ini merupakan instruksi untuk mereproduksi pengujian. Seluruh instruksi belum
dijalankan ulang pada papan.

- **Jalur A** membangun llama.cpp dan menjalankan GGUF Qwen2.5-0.5B-Instruct pada
  CPU ARM64. Anda akan mengukur pemrosesan prompt, pembuatan teks, dan memori proses.
- **Jalur B** menjalankan model ONNX Danube-500M-q8 terpaket yang sama dan rangkaian pertanyaan
  dua kali di NXP eIQ GenAI Flow. Anda akan membandingkan pengaturan penyedia eksekusi
  CPU dan Neutron.

Lab kontribusi komunitas ini menerapkan [pilihan kuantisasi dan format model](../../01.Introduce.md)
serta [alur kerja pembangunan dan eksekusi llama.cpp](../../02.Llamacpp.md) pada Linux tertanam.
Pelajaran [Olive](../../03.MicrosoftOlive.md) membahas optimasi ONNX dan pemilihan penyedia. Lab ini dimulai dengan model yang sudah dikemas oleh NXP. Gunakan
pelajaran sintesis alur kerja
[untuk mengaitkan pengukuran](../../06.workflow-synthesis.md) dengan kebutuhan latensi, throughput, dan memori Anda.
Dua beban kerja inferensi pada satu FRDM-i.MX95.

![menjalankan Q4_K_M GGUF di CPU ARM64. eIQ GenAI Flow menjalankan model ONNX q8 terpaket dengan penyedia eksekusi CPU atau Neutron yang dipilih.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Prasyarat papan dan penyiapan yang tercatat

Mulailah dengan FRDM-i.MX95 yang menjalankan NXP Linux dan dapat diakses melalui shell.
Gunakan panduan FRDM-IMX95 dari NXP untuk memasang atau mem-boot paket dukungan papan (BSP) pada
papan baru. Jalur A memerlukan kompiler C AArch64/C++ dan CMake pada papan.
Arsip sumber dan model dapat diunduh di stasiun kerja Linux lalu
dipindahkan ke papan. [Panduan memulai NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Properti | Konfigurasi dari catatan papan dan rekaman tolok ukur kontributor |
| --- | --- |
| Papan | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Distribusi Linux | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM dan swap yang terlihat oleh Linux | RAM 7,5 GiB, tanpa swap |
| Contiguous Memory Allocator (CMA) | `CmaTotal: 5177344 kB` sebagaimana ditampilkan oleh Linux |
| Perangkat Neutron dan firmware | `/dev/neutron0` tersedia, firmware `3.2.1-0X0bcd547b` |
| ONNX Runtime Vendor | 1.24.3, commit build `2412fcb81` |

Gunakan pemeriksaan hanya-baca berikut untuk membandingkan papan Anda dengan penyiapan yang tercatat:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Prasyarat Neutron

NXP mendokumentasikan dukungan LLM Neutron untuk i.MX95 B0 dengan BSP yang kompatibel,
device tree yang mendukung Neutron, ONNX Runtime dari BSP, dan CMA yang diperluas.
DTB dan pengaturan U-Boot yang digunakan untuk eksekusi yang tercatat tidak diketahui.
`imx95-15x15-frdm-neutron.dtb` adalah target dalam sumber kernel NXP yang sesuai.
Nama target saja tidak dapat menunjukkan apa yang di-boot oleh papan. Ikuti
petunjuk BSP untuk papan Anda jika image saat ini perlu mengaktifkan Neutron.
Beban kerja CPU dapat dijalankan secara terpisah dari Neutron.
[Pemecahan masalah NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Target DTB kernel NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Jalur A: Jalankan Qwen2.5-0.5B-Instruct dengan llama.cpp

### Unduh sumber dan model

Tolok ukur papan menggunakan arsip Git dari commit llama.cpp
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Biner yang direkam melaporkan
`build_commit: "unknown"` karena arsip tersebut tidak menyertakan riwayat Git. Arsip sumber yang
tercatat memiliki SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Arsip yang
dibuat ulang dengan versi Git atau kompresi yang berbeda dapat memiliki hash
file yang berbeda. [Sumber llama.cpp yang dipatok](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Rilis yang lebih baru, [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
mendokumentasikan `llama-cli` flag (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) dan `llama-bench` flag (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) lab ini dalam referensi
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
dan [tolok ukur](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
nya, tetapi belum diuji pada papan dan hasilnya mungkin berbeda.

Model kecil yang disetel untuk mengikuti instruksi membuat kebutuhan disk dan RAM tetap sederhana untuk
latihan CPU. Q4_K_M menggunakan kuantisasi 4-bit untuk banyak bobot dan presisi lebih tinggi untuk tensor tertentu. GGUF berukuran 491.400.032 byte. Tolok ukur
melaporkan 630.167.424 parameter dan
sebesar 485.452.288 `model_size` byte, yang menghitung data tensor. Ukuran file dan memori proses mencakup
hal yang berbeda, termasuk metadata model di disk dan alokasi runtime di
memori.
GGUF yang diuji secara lokal diidentifikasi dengan SHA-256

Unduhan Qwen yang dipatok menerbitkan SHA-256 dan jumlah byte yang sama. Distributor asli dan jalur unduhan salinan pada papan belum terverifikasi.
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Metadata file Qwen yang dipatok
Perintah pengadaan ini membuat ulang arsip sumber dan mengunduh model
[yang checksum-nya cocok. Jalankan perintah tersebut di stasiun kerja Linux, lalu salin](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

dan GGUF ke
pada papan.
`llama-source.tar.gz` Verifikasi model dan bangun llama.cpp `$HOME/imx95-lab` Pada papan, verifikasi GGUF yang diunduh atau dipindahkan. Lanjutkan setelah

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

### melaporkan

Perintah di bawah mengonfigurasi build Release untuk CPU dan membangun target
`sha256sum` serta `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

. Langkah-langkah ini untuk mereproduksi pengujian berdasarkan sumber
`llama-cli` yang dipatok. Pemanggilan build asli tidak tersedia. `llama-bench` Jalankan prompt contoh
Gunakan shell dan direktori kerja yang sama untuk perintah Jalur A selanjutnya.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Ini adalah uji coba ilustratif untuk CLI yang dipatok. Hasil yang direkam

berasal dari
Ukur throughput
Transkrip tolok ukur kontributor mencatat `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### , dengan

sebagai penanda jalur model papan. Contoh yang dapat dijalankan di bawah
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`menggunakan opsi yang sama dengan jalur lab. Pengujian prompt 128 token dan pembuatan 64 token merupakan fase terpisah, masing-masing dijalankan lima kali dengan empat thread.
`<local GGUF>` Dokumentasi llama-bench
Fase
Rata-rata token [s](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Simpangan baku, token | s/Pemrosesan prompt, 128 token | Pembuatan, 64 token/Eksekusi melaporkan backend CPU. Setiap nilai merupakan rata-rata dari lima pengulangan |
| --- | ---: | ---: |
| pengujiannya sendiri. Simpangan baku menunjukkan seberapa besar variasi laju dalam lima pengujian. | 18.389055 | 0.004735 |
| Fase tolok ukur ini tidak mencakup pengukuran interaktif waktu hingga token pertama. | 11.970925 | 0.003726 |

JSON throughput
Ukur memori proses
Eksekusi terpisah pada papan mencatat satu pengulangan per fase dan
sampel. [Loop polling dan interval 0,2 detik di bawah merupakan rekonstruksi. Loop dan interval asli belum terverifikasi.](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### adalah ukuran set residen puncak proses sejauh ini. Linux memberi label

dan melaporkannya dalam satuan `VmHWM` 1.024 byte
KiB
Sampel tertinggi yang tercatat adalah `VmHWM` 758.624 KiB
740,84 MiB `kB` Pengambilan sampel berhenti
saat proses berakhir, jadi laporkan nilai maksimum yang Anda amati. Pada image ini, (menghasilkan nilai RSS nol, dan hasil ini menggunakan).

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

sampel. **JSON eksekusi memori (Sampel VmHWM)**. Jalur B: Tolok ukur model Danube-500M-q8 terpaket dari NXP
Periksa lingkungan vendor
`/usr/bin/time -v` Pasang NXP eIQ GenAI Flow dan model Danube-500M-q8 terpaketnya menggunakan
petunjuk vendor untuk BSP Anda. NXP menyediakan model ONNX INT8 terpaket yang sama `/proc` untuk kedua pengaturan. Rilis publik yang ditautkan merupakan referensi penyiapan.
[Revisi paket dan checksum model terenkripsi dari](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [eksekusi yang tercatat tidak diketahui. Pemasangan baru belum diverifikasi untuk lab ini.](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Panduan pemasangan NXP

### Jalankan pemeriksaan prapenerbangan dari direktori demonstrator yang terpasang. Jika Anda

memasang dengan
, jalankan terlebih dahulu
Untuk pemasangan seluruh sistem secara default, jalankan pemeriksaan secara langsung. Jika Anda
memilih versi Python dengan
, gunakan interpreter tersebut untuk pemeriksaan
[ONNX Runtime.](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Kontributor melaporkan keberadaan
dan `./install.sh --venv`di lingkungan vendor. Untuk eksekusi Neutron, `source ./venv/bin/activate`.
gunakan ONNX Runtime yang disediakan BSP dan pastikan penyedia tersebut tersedia.
Pemecahan masalah runtime NXP `--python`Jalankan pertanyaan yang sama dengan kedua penyedia
Periksa file pertanyaan yang dipilih oleh

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

di eIQ GenAI Flow `CPUExecutionProvider` . Jika file yang terpasang berbeda, arahkan pengaturan itu ke salinan lokal
`NeutronExecutionProvider` file yang dipatok untuk kedua eksekusi. Kedua log yang direkam cocok dengan file yang dipatok
dalam teks dan urutan pertanyaannya.
[Rangkaian 20 pertanyaan yang dipatok](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Jalankan perintah secara terpisah di lingkungan yang sama.

memilih mode `benchmark_questions_file` masukan papan ketik,
memilih keluaran teks, `config.py`memilih model, dan
menjalankan file pertanyaan secara otomatis.
meminta penyedia Neutron [untuk eksekusi kedua. Generasi yang diperkaya dengan pengambilan informasi](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

(RAG), `-i keyb` ucapan-ke-teks, dan teks-ke-ucapan dinonaktifkan untuk kedua eksekusi.
Kontributor memiliki transkrip opsi CLI untuk kedua eksekusi, termasuk `--output-mode text` untuk eksekusi Neutron. Laporan yang diarsipkan mengonfirmasi pengaturan `-m` dan penyedia yang dipilih. Baris shell di bawah adalah contoh reproduksi
`-b` yang disusun dari pengaturan tersebut dan sintaks CLI yang didokumentasikan NXP. `--use-neutron` Mode tolok ukur NXP
Opsi NXP Neutron (Setiap eksekusi menghasilkan ringkasan JSON dan log terperinci. Periksa kolom),
log untuk

pada eksekusi pertama
`--use-neutron` dan
pada eksekusi kedua. Eksekusi yang tercatat juga memiliki kecocokan
dalam jumlah token masukan dan token yang dihasilkan untuk setiap pertanyaan. Jumlah respons mengukur [penyelesaian. Kualitas keluaran belum dievaluasi.](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Hasil Danube yang tercatat](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Waktu hingga token pertama
`Actual ORT Execution Providers` (TTFT) `CPUExecutionProvider` adalah jeda dari dimulainya permintaan LLM hingga diterimanya
token pertama yang dihasilkan. Laju pembuatan dari vendor membagi jumlah token keluaran `NeutronExecutionProvider` dengan waktu pemrosesan setelah TTFT. Waktu pemrosesan LLM mencakup seluruh
respons, termasuk TTFT. Inisialisasi adalah waktu untuk menyiapkan LLM sebelum
pertanyaan dijalankan. Rata-rata memori sistem mencakup seluruh papan, termasuk

### sistem operasi dan proses lain yang sedang berjalan.

Metrik (Pengaturan CPU) Pengaturan Neutron
Respons selesai
Rata-rata TTFT
0,37 dtk
0,19 dtk
Laju pembuatan rata-rata

| 10,54 token | s | 14,08 token |
| --- | ---: | ---: |
| s | 20/20 | 20/20 |
| Rata-rata waktu pemrosesan LLM per pertanyaan | 9,37 dtk | 6,95 dtk |
| Waktu inisialisasi LLM | 37,51 dtk/221,14 dtk | Rata-rata penggunaan memori sistem/MB sebagaimana dilaporkan oleh NXP |
| Folder hasil berisi lima file yang disalin dari pengambilan data asli dan | satu JSON per pertanyaan yang diturunkan. Ringkasan | CPU |
| dan ringkasan | Neutron | mempertahankan keluaran JSON vendor. Data per pertanyaan yang |
| diturunkan (menyalin jumlah token masukan dan keluaran, waktu pemrosesan, laju pembuatan,) | 2,269.86 | 4,118.57 |

serta TTFT dari kedua log sesuai urutan file pertanyaan yang dipatok.
x [x](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
x [x](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) x
x [x](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
x
x

### Cakupan bukti yang direkam

Log mengonfirmasi provider yang dipilih aplikasi untuk dua proses yang direkam.
Arsip benchmark tidak memverifikasi penempatan operator individual, aktivitas
NPU independen, maupun detail alokasi saat startup. Pertanyaan yang dipatok
dan build ONNX Runtime yang tercatat mengidentifikasi workload dan runtime. Untuk mengulangi
instalasi yang persis sama, diperlukan juga revisi paket vendor dan
checksum model terenkripsi.

## Menafsirkan hasil

- Dalam kedua proses Danube yang dibandingkan, pengaturan Neutron memiliki TTFT rata-rata yang lebih rendah dan throughput generasi rata-rata yang lebih tinggi,
  dengan inisialisasi yang lebih lama dan penggunaan memori sistem rata-rata yang lebih tinggi. Pengamatan ini berasal dari satu proses per pengaturan. Pertimbangkan biaya startup
  secara terpisah dari latensi per pertanyaan saat merencanakan aplikasi interaktif.
  Untuk merencanakan aplikasi interaktif, pertimbangkan biaya startup secara terpisah dari latensi per pertanyaan.
- Batasi perbandingan throughput pada kedua pengaturan Danube tersebut. Fase llama.cpp
  menggunakan model, format kuantisasi, runtime, dan workload yang berbeda.
  Rata-rata memori seluruh sistem Danube dan puncak proses llama.cpp yang diambil sampelnya juga
  mengukur hal yang berbeda.

## Latihan host opsional: Konversi Qwen ke Q4_K_M

Contoh konversi berbasis upstream ini ditujukan untuk workstation Linux. Konversi ini
tidak dijalankan dari awal hingga akhir untuk lab ini. Benchmark yang direkam menggunakan
GGUF yang telah diuji secara lokal dan diidentifikasi dengan SHA-256 di atas. Siapkan bobot Qwen yang dipatok,
instal dependensi konversi, dan build `llama-quantize` dari
sumber llama.cpp yang dipatok dengan mengikuti panduannya. Jalankan perintah dari checkout
kode sumber.
[Bobot Qwen yang dipatok](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Panduan konversi llama.cpp yang dipatok](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Jika Anda mencobanya di board Anda, gunakan checksum dan pengukuran milik file baru tersebut.

[Kembali ke Modul 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->