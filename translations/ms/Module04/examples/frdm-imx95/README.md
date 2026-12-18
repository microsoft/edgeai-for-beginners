# Makmal pilihan: Jalankan model bahasa terkuantum pada NXP FRDM-i.MX95

Makmal pilihan ini menggunakan NXP FRDM-i.MX95 untuk mengukur inferens setempat pada Linux terbenam. Setiap laluan berfungsi secara berasingan, jadi anda boleh menyelesaikan salah satu daripadanya.
Setiap laluan berfungsi secara berasingan, jadi anda boleh menyelesaikan salah satu daripadanya.
Hasilnya diperoleh daripada rakaman pada papan fizikal. Persediaan dan contoh pelaksanaan dalam
panduan ini ialah arahan untuk menghasilkan semula ujian. Arahan lengkap belum
diuji semula pada papan.

- **Laluan A** membina llama.cpp dan menjalankan GGUF Qwen2.5-0.5B-Instruct pada
  CPU ARM64. Anda akan mengukur pemprosesan gesaan, penjanaan teks dan memori proses.
- **Laluan B** menjalankan model ONNX Danube-500M-q8 berpakej yang sama dan set soalan
  dua kali dalam NXP eIQ GenAI Flow. Anda akan membandingkan tetapan CPU dan
  penyedia pelaksanaan Neutron.

Makmal sumbangan komuniti ini menggunakan [pilihan kuantifikasi dan format model](../../01.Introduce.md)
serta [aliran kerja pembinaan dan pelaksanaan llama.cpp](../../02.Llamacpp.md) pada Linux terbenam.
Pelajaran [Olive](../../03.MicrosoftOlive.md) merangkumi pengoptimuman ONNX dan pemilihan
penyedia. Makmal ini bermula dengan model yang telah dipakejkan oleh NXP. Gunakan
[pelajaran sintesis aliran kerja](../../06.workflow-synthesis.md) untuk mengaitkan ukuran
dengan keperluan kependaman, daya pemprosesan dan memori anda sendiri.

![Dua beban kerja inferens pada satu FRDM-i.MX95. llama.cpp menjalankan Q4_K_M GGUF pada CPU ARM64. eIQ GenAI Flow menjalankan model ONNX q8 berpakej dengan penyedia pelaksanaan CPU atau Neutron yang dipilih.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Prasyarat papan dan persediaan yang direkodkan

Mulakan dengan FRDM-i.MX95 yang menjalankan NXP Linux dan boleh diakses melalui shell.
Gunakan panduan FRDM-IMX95 NXP untuk memasang atau memulakan pakej sokongan papan (BSP) pada
papan baharu. Laluan A memerlukan pengkompil AArch64 C/C++ dan CMake pada papan.
Arkib sumber dan model boleh dimuat turun pada stesen kerja Linux dan
dipindahkan ke papan. [Panduan permulaan NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Sifat | Konfigurasi daripada nota papan dan rekod penanda aras penyumbang |
| --- | --- |
| Papan | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Pengedaran Linux | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM dan swap yang kelihatan kepada Linux | RAM 7.5 GiB, tiada swap |
| Pengagih Memori Berterusan (CMA) | `CmaTotal: 5177344 kB` seperti yang dipaparkan oleh Linux |
| Peranti dan perisian tegar Neutron | `/dev/neutron0` tersedia, perisian tegar `3.2.1-0X0bcd547b` |
| ONNX Runtime vendor | 1.24.3, komit binaan `2412fcb81` |

Gunakan semakan baca sahaja ini untuk membandingkan papan anda dengan persediaan yang direkodkan:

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

NXP mendokumenkan sokongan LLM Neutron untuk i.MX95 B0 dengan BSP yang serasi,
pepohon peranti yang didayakan Neutron, ONNX Runtime BSP dan CMA lanjutan.
DTB dan tetapan U-Boot tepat yang digunakan untuk pelaksanaan yang direkodkan tidak diketahui.
`imx95-15x15-frdm-neutron.dtb` ialah sasaran dalam sumber kernel NXP yang sepadan.
Nama sasaran sahaja tidak dapat mengenal pasti apa yang dimulakan oleh papan. Ikuti
arahan BSP untuk papan anda jika imej semasa perlu mendayakan Neutron.
Beban kerja CPU boleh dijalankan secara berasingan daripada Neutron.
[Penyelesaian masalah NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Sasaran DTB kernel NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Laluan A: Jalankan Qwen2.5-0.5B-Instruct dengan llama.cpp

### Muat turun sumber dan model

Penanda aras papan menggunakan arkib Git bagi komit llama.cpp
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Binari yang dirakam melaporkan
`build_commit: "unknown"` kerana arkib tersebut tidak menyertakan sejarah Git. Arkib sumber yang direkodkan
mempunyai SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Arkib yang
dihasilkan semula dengan versi Git atau pemampatan yang berbeza mungkin mempunyai cincangan fail
yang berbeza. [Sumber llama.cpp yang dipinkan](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Keluaran llama.cpp [v1.1.1 yang lebih baharu](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
mendokumenkan `llama-cli` bendera (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) dan `llama-bench` bendera (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) makmal ini dalam rujukan
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
dan [penanda aras](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
, tetapi ia tidak diuji pada papan dan hasilnya mungkin berbeza.

Model kecil yang ditala untuk arahan menjadikan keperluan cakera dan RAM rendah bagi
latihan CPU. Q4_K_M menggunakan kuantifikasi 4-bit untuk banyak pemberat dan ketepatan lebih tinggi
bagi tensor terpilih. GGUF itu bersaiz 491,400,032 bait. Penanda aras
melaporkan 630,167,424 parameter dan `model_size` sebanyak 485,452,288
bait, yang mengira data tensor. Saiz fail dan memori proses mengambil kira
perkara yang berbeza, termasuk metadata model pada cakera dan peruntukan masa jalan dalam
memori.

GGUF yang diuji secara setempat dikenal pasti melalui SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Muat turun Qwen yang dipinkan menerbitkan SHA-256 dan bilangan bait yang sama. Pengedar asal dan laluan muat turun bagi salinan pada papan masih belum disahkan.
Pengedar asal dan laluan muat turun bagi salinan pada papan masih belum disahkan.
[Metadata fail Qwen yang dipinkan](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Arahan pemerolehan ini menghasilkan semula arkib sumber dan memuat turun model yang sepadan dengan jumlah semak. Jalankannya pada stesen kerja Linux, kemudian salin
dan GGUF ke dalam
`llama-source.tar.gz` pada papan. `$HOME/imx95-lab` pada papan.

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

### Sahkan model dan bina llama.cpp

Pada papan, sahkan GGUF yang dimuat turun atau dipindahkan. Teruskan apabila
`sha256sum` melaporkan `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Arahan di bawah mengkonfigurasi binaan Release untuk CPU dan membina sasaran
`llama-cli` dan `llama-bench` . Langkah-langkah ini untuk menghasilkan semula binaan adalah berdasarkan
sumber yang dipinkan. Seruan binaan asal tidak tersedia.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Jalankan gesaan contoh

Gunakan shell dan direktori kerja yang sama untuk arahan Laluan A yang selebihnya.
Ini ialah ujian ringkas ilustrasi bagi CLI yang dipinkan. Hasil yang dirakam
berasal daripada `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Ukur daya pemprosesan

Transkrip penanda aras penyumbang merekodkan
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, dengan
`<local GGUF>` merujuk kepada laluan model pada papan. Contoh yang boleh dijalankan di bawah
menggunakan pilihan yang sama dengan laluan makmal. Ujian gesaan 128 token dan penjanaan 64 token ialah fasa berasingan, setiap satunya dijalankan lima kali pada empat bebenang.
Ujian gesaan 128 token dan penjanaan 64 token ialah fasa berasingan, setiap satunya dijalankan lima kali pada empat bebenang. [Dokumentasi llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Fasa | Purata token/s | Sisihan piawai, token/s |
| --- | ---: | ---: |
| Pemprosesan gesaan, 128 token | 18.389055 | 0.004735 |
| Penjanaan, 64 token | 11.970925 | 0.003726 |

Pelaksanaan melaporkan bahagian belakang CPU. Setiap nilai ialah purata bagi lima ulangan ujian masing-masing.
Sisihan piawai menerangkan sejauh mana kadar bagi lima ulangan itu berubah.
Fasa penanda aras ini tidak merangkumi ukuran masa interaktif sehingga token pertama
. [JSON daya pemprosesan](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Ukur memori proses

Pelaksanaan papan yang berasingan merekodkan satu ulangan bagi setiap fasa dan `VmHWM` sampel.
Gelung pengundian dan sela 0.2 saat di bawah ialah pembinaan semula. Gelung dan sela asal belum disahkan.
Gelung dan sela asal belum disahkan. `VmHWM` ialah saiz set pemastautin puncak proses setakat ini. Linux melabelkannya sebagai
dan melaporkannya dalam unit `kB` 1,024 bait
KiB (KiB).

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

Sampel tertinggi yang direkodkan ialah **758,624 KiB (740.84 MiB)**. Persampelan berakhir
apabila proses keluar, jadi laporkan nilai maksimum yang anda perhatikan. Papan itu
`/usr/bin/time -v` mengembalikan sifar untuk RSS pada imej ini, dan hasil ini menggunakan
sampel `/proc` sampel.
[JSON pelaksanaan memori](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [Sampel VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Laluan B: Penanda aras model Danube-500M-q8 berpakej NXP

### Semak persekitaran vendor

Pasang NXP eIQ GenAI Flow dan model Danube-500M-q8 berpakejnya menggunakan
arahan vendor untuk BSP anda. NXP menyediakan model ONNX INT8 berpakej yang sama untuk kedua-dua tetapan.
Keluaran awam yang dipautkan ialah rujukan persediaan.
Semakan pakej dan jumlah semak model disulitkan daripada
pelaksanaan yang direkodkan tidak diketahui. Pemasangan baharu belum disahkan untuk makmal ini.
[Panduan pemasangan NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Jalankan semakan prapelaksanaan daripada direktori demonstrasi yang dipasang. Jika anda
memasang dengan `./install.sh --venv`, jalankan dahulu `source ./venv/bin/activate`.
Bagi pemasangan seluruh sistem lalai, jalankan semakan secara terus. Jika anda
memilih versi Python dengan `--python`, gunakan penterjemah itu untuk semakan
ONNX Runtime.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Penyumbang melaporkan kedua-dua `CPUExecutionProvider` dan
`NeutronExecutionProvider` dalam persekitaran vendor. Untuk pelaksanaan Neutron,
gunakan ONNX Runtime yang disediakan BSP dan semak sama ada ia mendedahkan penyedia tersebut.
[Penyelesaian masalah masa jalan NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Jalankan soalan yang sama dengan kedua-dua penyedia

Semak fail soalan yang dipilih oleh `benchmark_questions_file` dalam eIQ GenAI
Flow `config.py`. Jika fail yang dipasang berbeza, tetapkan tetapan itu kepada salinan setempat bagi fail yang dipinkan untuk kedua-dua pelaksanaan. Kedua-dua log yang dirakam sepadan dengan fail yang dipinkan dari segi teks dan susunan soalan.
salinan setempat bagi fail yang dipinkan untuk kedua-dua pelaksanaan. Kedua-dua log yang dirakam sepadan dengan fail yang dipinkan dari segi teks dan susunan soalan.
salinan setempat bagi fail yang dipinkan untuk kedua-dua pelaksanaan. Kedua-dua log yang dirakam sepadan dengan fail yang dipinkan dari segi teks dan susunan soalan. [Set 20 soalan yang dipinkan](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Jalankan arahan secara berasingan dalam persekitaran yang sama. `-i keyb` memilih mod input
papan kekunci, `--output-mode text` memilih output teks, `-m` memilih model, dan
`-b` menjalankan fail soalan secara automatik. `--use-neutron` meminta penyedia Neutron
untuk pelaksanaan kedua. Penjanaan diperkaya pengambilan semula (RAG),
pertuturan ke teks dan teks ke pertuturan dimatikan untuk kedua-dua pelaksanaan.

Penyumbang mempunyai transkrip pilihan CLI bagi kedua-dua pelaksanaan, termasuk
`--use-neutron` untuk pelaksanaan Neutron. Laporan arkib mengesahkan tetapan dan penyedia yang dipilih.
Baris shell di bawah ialah contoh untuk menghasilkan semula, disusun daripada tetapan tersebut dan sintaks CLI yang didokumenkan oleh NXP.
Baris shell di bawah ialah contoh untuk menghasilkan semula, disusun daripada tetapan tersebut dan sintaks CLI yang didokumenkan oleh NXP. [Mod penanda aras NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Pilihan NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Setiap pelaksanaan menghasilkan JSON ringkasan dan log terperinci. Semak medan log
`Actual ORT Execution Providers` untuk `CPUExecutionProvider` dalam pelaksanaan pertama
dan `NeutronExecutionProvider` dalam pelaksanaan kedua. Pelaksanaan yang direkodkan juga sepadan dari segi
input dan bilangan token yang dijana bagi setiap soalan. Bilangan respons mengukur penyempurnaan.
Kualiti output belum dinilai.

### Hasil Danube yang direkodkan

Masa hingga token pertama (TTFT) ialah kelewatan dari permulaan permintaan LLM sehingga menerima
token pertama yang dijana. Kadar penjanaan vendor membahagikan bilangan token output dengan masa pemprosesan selepas TTFT.
Masa pemprosesan LLM meliputi keseluruhan respons, termasuk TTFT.
Masa pemprosesan LLM meliputi keseluruhan respons, termasuk TTFT. Masa pemulaan ialah masa untuk menyediakan LLM sebelum soalan dijalankan.
Purata memori sistem merangkumi seluruh papan, termasuk sistem pengendalian dan proses lain yang sedang berjalan.
Purata memori sistem merangkumi seluruh papan, termasuk sistem pengendalian dan proses lain yang sedang berjalan.

| Metrik | Tetapan CPU | Tetapan Neutron |
| --- | ---: | ---: |
| Respons selesai | 20/20 | 20/20 |
| Purata TTFT | 0.37 s | 0.19 s |
| Purata kadar penjanaan | 10.54 token/s | 14.08 token/s |
| Purata masa pemprosesan LLM bagi setiap soalan | 9.37 s | 6.95 s |
| Masa pemulaan LLM | 37.51 s | 221.14 s |
| Purata memori sistem yang digunakan (MB seperti yang dilaporkan oleh NXP) | 2,269.86 | 4,118.57 |

Folder hasil mengandungi lima fail yang disalin daripada rakaman asal dan
satu JSON terbitan bagi setiap soalan. Fail [ringkasan CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
dan [ringkasan Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) mengekalkan output
JSON vendor. Data [terbitan bagi setiap soalan](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
menyalin bilangan token input dan output, masa pemprosesan, kadar penjanaan
dan TTFT daripada kedua-dua log mengikut susunan fail soalan yang dipinkan.

### Skop bukti yang direkodkan

Log mengesahkan penyedia yang dipilih oleh aplikasi untuk dua larian yang direkodkan.
Arkib penanda aras tidak mengesahkan peletakan setiap operator, aktiviti
NPU secara berasingan dan butiran peruntukan semasa permulaan. Soalan yang dipinkan
dan binaan ONNX Runtime yang direkodkan mengenal pasti beban kerja dan masa jalan. Untuk mengulangi
pemasangan yang sama dengan tepat, anda juga memerlukan semakan pakej vendor dan
checksum model yang disulitkan.

## Tafsirkan hasil

- Dalam larian Danube yang sepadan, tetapan Neutron mempunyai purata TTFT yang lebih rendah dan purata
  daya pemprosesan penjanaan yang lebih tinggi, dengan masa permulaan lebih lama dan purata penggunaan memori sistem
  yang lebih tinggi. Pemerhatian ini berdasarkan satu larian bagi setiap tetapan. Pertimbangkan kos permulaan
  secara berasingan daripada kependaman bagi setiap soalan semasa merancang aplikasi interaktif.
- Hadkan perbandingan daya pemprosesan kepada dua tetapan Danube tersebut. Fasa
  llama.cpp menggunakan model, format pengkuantuman, masa jalan dan beban kerja yang berbeza.
  Purata memori seluruh sistem Danube dan puncak proses llama.cpp yang disampel juga
  mengukur perkara yang berbeza.

## Latihan pilihan pada hos: Tukarkan Qwen kepada Q4_K_M

Contoh penukaran berasaskan huluan ini adalah untuk stesen kerja Linux. Penukaran
tidak dijalankan dari mula hingga akhir untuk makmal ini. Penanda aras yang direkodkan menggunakan
GGUF yang diuji secara setempat dan dikenal pasti melalui SHA-256 di atas. Sediakan pemberat Qwen yang dipinkan,
pasang kebergantungan penukaran, dan bina `llama-quantize` daripada
sumber llama.cpp yang dipinkan dengan mengikuti panduannya. Jalankan arahan daripada
checkout sumber.
[Pemberat Qwen yang dipinkan](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Panduan penukaran llama.cpp yang dipinkan](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Gunakan checksum dan ukuran fail baharu itu sendiri jika anda mencubanya pada papan anda.

[Kembali ke Modul 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->