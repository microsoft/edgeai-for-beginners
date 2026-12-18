# Panduan Pengembangan Edge AI Windows

## Pendahuluan

Selamat datang di Pengembangan Edge AI Windows—panduan lengkap Anda untuk membangun aplikasi cerdas yang memanfaatkan kekuatan AI di perangkat menggunakan platform Windows AI Foundry dari Microsoft. Panduan ini dirancang khusus bagi pengembang Windows yang ingin mengintegrasikan kemampuan Edge AI mutakhir ke dalam aplikasi mereka sekaligus memanfaatkan seluruh akselerasi perangkat keras Windows.

### Keunggulan AI Windows

Windows AI Foundry merupakan platform terpadu, andal, dan aman yang mendukung seluruh siklus pengembangan AI—mulai dari pemilihan dan penyesuaian model hingga pengoptimalan dan penerapan pada arsitektur CPU, GPU, NPU, serta cloud hibrida. Platform ini membuka akses pengembangan AI bagi semua orang dengan menyediakan:

- **Abstraksi Perangkat Keras**: Penerapan yang lancar pada silikon AMD, Intel, NVIDIA, dan Qualcomm
- **Kecerdasan di Perangkat**: AI yang menjaga privasi dan berjalan sepenuhnya pada perangkat keras lokal
- **Performa Optimal**: Model yang telah dioptimalkan untuk konfigurasi perangkat keras Windows
- **Siap untuk Perusahaan**: Fitur keamanan dan kepatuhan tingkat produksi

### Windows ML 
Windows Machine Learning (ML) memungkinkan pengembang C#, C++, dan Python menjalankan model AI ONNX secara lokal di PC Windows melalui ONNX Runtime, dengan pengelolaan penyedia eksekusi otomatis untuk berbagai perangkat keras (CPU, GPU, NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) dapat digunakan dengan model dari PyTorch, Tensorflow/Keras, TFLite, scikit-learn, dan kerangka kerja lainnya.


![WindowsML Diagram yang menggambarkan model ONNX melewati Windows ML lalu menjangkau NPU, GPU, dan CPU.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML menyediakan salinan ONNX Runtime bersama untuk seluruh Windows, serta kemampuan mengunduh penyedia eksekusi secara dinamis (EP).

### Mengapa Windows untuk Edge AI?

**Dukungan Perangkat Keras Universal**
Windows ML menyediakan pengoptimalan perangkat keras otomatis di seluruh ekosistem Windows, sehingga aplikasi AI Anda bekerja secara optimal terlepas dari arsitektur silikon yang digunakan.

**Runtime AI Terintegrasi**
Mesin inferensi Windows ML bawaan menghilangkan kebutuhan akan penyiapan yang rumit, sehingga pengembang dapat berfokus pada logika aplikasi alih-alih urusan infrastruktur.

**Pengoptimalan untuk PC Copilot+**
API yang dirancang khusus untuk perangkat Windows generasi berikutnya dengan Unit Pemrosesan Neural khusus (NPU) yang menghadirkan performa luar biasa per watt.

**Ekosistem Pengembang**
Perangkat yang lengkap, termasuk integrasi Visual Studio, dokumentasi menyeluruh, dan aplikasi contoh yang mempercepat siklus pengembangan.

## Tujuan Pembelajaran

Dengan menyelesaikan panduan pengembangan Edge AI Windows ini, Anda akan menguasai keterampilan penting untuk membangun aplikasi AI siap produksi pada platform Windows.

### Kompetensi Teknis Inti

**Penguasaan Windows AI Foundry**
- Memahami arsitektur dan komponen platform Windows AI Foundry
- Menavigasi seluruh siklus pengembangan AI dalam ekosistem Windows
- Menerapkan praktik terbaik keamanan untuk aplikasi AI di perangkat
- Mengoptimalkan aplikasi untuk berbagai konfigurasi perangkat keras Windows

**Keahlian Integrasi API**
- Menguasai API Windows AI untuk aplikasi teks, visi, dan multimodal
- Menerapkan integrasi model bahasa Phi Silica untuk pembuatan teks dan penalaran
- Menerapkan kemampuan visi komputer menggunakan API pemrosesan gambar bawaan
- Menyesuaikan model pralatih menggunakan LoRA (Adaptasi Rank Rendah) teknik

**Implementasi Foundry Local**
- Menelusuri, mengevaluasi, dan menerapkan model bahasa sumber terbuka menggunakan CLI Foundry Local
- Memahami pengoptimalan dan kuantisasi model untuk penerapan lokal
- Menerapkan kemampuan AI luring yang berfungsi tanpa koneksi internet
- Mengelola siklus hidup dan pembaruan model di lingkungan produksi

**Penerapan Windows ML**
- Menghadirkan model ONNX kustom ke aplikasi Windows menggunakan Windows ML
- Memanfaatkan akselerasi perangkat keras otomatis pada arsitektur CPU, GPU, dan NPU
- Menerapkan inferensi real-time dengan pemanfaatan sumber daya yang optimal
- Merancang aplikasi AI yang dapat diskalakan untuk berbagai kategori perangkat Windows

### Keterampilan Pengembangan Aplikasi

**Pengembangan Windows Lintas Platform**
- Membangun aplikasi bertenaga AI menggunakan .NET MAUI untuk penerapan universal di Windows
- Mengintegrasikan kemampuan AI ke dalam Win32, UWP, dan Progressive Web Applications
- Menerapkan desain UI responsif yang beradaptasi dengan status pemrosesan AI
- Menangani operasi AI asinkron dengan pola pengalaman pengguna yang tepat

**Pengoptimalan Performa**
- Menganalisis dan mengoptimalkan performa inferensi AI pada berbagai konfigurasi perangkat keras
- Menerapkan pengelolaan memori yang efisien untuk model bahasa besar
- Merancang aplikasi yang dapat beradaptasi dengan baik berdasarkan kemampuan perangkat keras yang tersedia
- Menerapkan strategi caching untuk operasi AI yang sering digunakan

**Kesiapan Produksi**
- Menerapkan penanganan kesalahan dan mekanisme fallback yang menyeluruh
- Merancang telemetri dan pemantauan untuk performa aplikasi AI
- Menerapkan praktik terbaik keamanan untuk penyimpanan dan eksekusi model AI lokal
- Merencanakan strategi penerapan untuk aplikasi perusahaan dan konsumen

### Pemahaman Bisnis dan Strategis

**Arsitektur Aplikasi AI**
- Merancang arsitektur hibrida yang mengoptimalkan pemrosesan AI lokal dan cloud
- Mengevaluasi kompromi antara ukuran model, akurasi, dan kecepatan inferensi
- Merencanakan arsitektur aliran data yang menjaga privasi sekaligus mendukung kecerdasan
- Menerapkan solusi AI hemat biaya yang dapat diskalakan sesuai kebutuhan pengguna

**Penentuan Posisi Pasar**
- Memahami keunggulan kompetitif aplikasi AI native Windows
- Mengidentifikasi kasus penggunaan saat AI di perangkat memberikan pengalaman pengguna yang lebih baik
- Mengembangkan strategi masuk pasar untuk aplikasi Windows yang ditingkatkan dengan AI
- Memposisikan aplikasi agar memanfaatkan keunggulan ekosistem Windows

## Contoh AI Windows App SDK

Windows App SDK menyediakan contoh lengkap yang menunjukkan integrasi AI pada berbagai kerangka kerja dan skenario penerapan. Contoh-contoh ini merupakan referensi penting untuk memahami pola pengembangan AI Windows.

### Contoh Windows AI Foundry

| Contoh | Kerangka Kerja | Area Fokus | Fitur Utama |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integrasi Windows AI APIs | Aplikasi WinUI lengkap yang menunjukkan Windows AI APIs, pengoptimalan ARM64, dan penerapan dalam paket |

**Teknologi Utama:**
- Windows AI APIs
- Kerangka kerja WinUI 3
- Pengoptimalan platform ARM64
- Kompatibilitas PC Copilot+
- Penerapan aplikasi dalam paket

**Prasyarat:**
- Windows 11; PC Copilot+ direkomendasikan
- Visual Studio 2022
- Konfigurasi build ARM64
- Windows App SDK 1.8.1+

### Contoh Windows ML

#### Contoh C++

| Contoh | Jenis | Area Fokus | Fitur Utama |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplikasi Konsol | Windows ML Dasar | Penemuan EP, opsi baris perintah, kompilasi model |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplikasi Konsol | Penerapan Berbasis Kerangka Kerja | Runtime bersama, ukuran penerapan lebih kecil |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplikasi Konsol | Penerapan Mandiri | Penerapan mandiri, tanpa dependensi runtime |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Penggunaan Pustaka | WindowsML di pustaka bersama, pengelolaan memori |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demo | Tutorial ResNet | Konversi model, kompilasi EP, tutorial Build 2025 |

#### C# Contoh

**Aplikasi Konsol**

| Contoh | Jenis | Area Fokus | Fitur Utama |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Aplikasi Konsol | Integrasi C Dasar# Integrasi | Penggunaan helper bersama, antarmuka baris perintah |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demo | Tutorial ResNet | Konversi model, kompilasi EP, tutorial Build 2025 |

**Aplikasi GUI**

| Contoh | Kerangka Kerja | Area Fokus | Fitur Utama |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | GUI Desktop | Klasifikasi gambar dengan antarmuka WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | GUI Tradisional | Klasifikasi gambar dengan Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | GUI Modern | Klasifikasi gambar dengan antarmuka WinUI 3 |

#### Contoh Python

| Contoh | Bahasa | Area Fokus | Fitur Utama |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Klasifikasi Gambar | Binding Python WinML, pemrosesan gambar batch |

### Prasyarat Contoh

**Persyaratan Sistem:**
- PC Windows 11 yang menjalankan versi 24H2 (build 26100) atau lebih tinggi
- Visual Studio 2022 dengan workload C++ dan .NET
- Windows App SDK 1.8.1 atau lebih baru
- Python 3.10-3.13 untuk contoh Python pada perangkat x64 dan ARM64

**Khusus Windows AI Foundry:**
- PC Copilot+ direkomendasikan untuk performa optimal
- Konfigurasi build ARM64 untuk contoh Windows AI
- Identitas paket diperlukan (aplikasi tanpa paket tidak lagi didukung)

### Alur Kerja Umum Contoh

Sebagian besar contoh Windows ML mengikuti pola standar ini:

1. **Inisialisasi Lingkungan** - Buat lingkungan ONNX Runtime
2. **Daftarkan Penyedia Eksekusi** - Temukan dan daftarkan akselerator perangkat keras yang tersedia (CPU, GPU, NPU)
3. **Muat Model** - Muat model ONNX, dan bila perlu kompilasi untuk perangkat keras target
4. **Pr ap roses Masukan** - Konversikan gambar/data ke format masukan model
5. **Jalankan Inferensi** - Jalankan model dan dapatkan prediksi
6. **Proses Hasil** - Terapkan softmax dan tampilkan prediksi teratas

### File Model yang Digunakan

| Model | Tujuan | Disertakan | Catatan |
|-------|---------|----------|-------|
| SqueezeNet | Klasifikasi gambar ringan | ✅ Disertakan | Pralatih, siap digunakan |
| ResNet-50 | Klasifikasi gambar berakurasi tinggi | ❌ Memerlukan konversi | Gunakan [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) untuk konversi |

### Dukungan Perangkat Keras

Semua contoh secara otomatis mendeteksi dan menggunakan perangkat keras yang tersedia:
- **CPU** - Dukungan universal pada semua perangkat Windows
- **GPU** - Deteksi dan pengoptimalan otomatis untuk perangkat keras grafis yang tersedia
- **NPU** - Memanfaatkan Unit Pemrosesan Neural pada perangkat yang didukung (PC Copilot+)

## Komponen Platform Windows AI Foundry

### 1. Windows AI APIs

Windows AI APIs menyediakan kemampuan AI siap pakai yang didukung model di perangkat, dioptimalkan untuk efisiensi dan performa pada perangkat PC Copilot+ dengan penyiapan minimal.

#### Kategori API Inti

**Model Bahasa Phi Silica**
- Model bahasa yang kecil tetapi canggih untuk pembuatan teks dan penalaran
- Dioptimalkan untuk inferensi real-time dengan konsumsi daya minimal
- Mendukung penyesuaian khusus menggunakan teknik LoRA
- Integrasi dengan pencarian semantik dan pengambilan pengetahuan Windows

**API Visi Komputer**
- **Pengenalan Teks (OCR)**: Ekstrak teks dari gambar dengan akurasi tinggi
- **Super Resolusi Gambar**: Perbesar gambar menggunakan model AI lokal
- **Segmentasi Gambar**: Identifikasi dan pisahkan objek tertentu dalam gambar
- **Deskripsi Gambar**: Buat deskripsi teks terperinci untuk konten visual
- **Penghapusan Objek**: Hapus objek yang tidak diinginkan dari gambar dengan teknik inpainting berbasis AI

**Kemampuan Multimodal**
- **Integrasi Visi-Bahasa**: Gabungkan pemahaman teks dan gambar
- **Pencarian Semantik**: Aktifkan kueri bahasa alami untuk konten multimedia
- **Pengambilan Pengetahuan**: Bangun pengalaman pencarian cerdas dengan data lokal

### 2. Foundry Local

Foundry Local memberi pengembang akses cepat ke model bahasa sumber terbuka siap pakai di Windows Silicon, dengan kemampuan untuk menelusuri, menguji, berinteraksi, dan menerapkan model dalam aplikasi lokal.

#### Aplikasi Contoh Foundry Local

Repositori [Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) menyediakan contoh lengkap dalam berbagai bahasa pemrograman dan kerangka kerja, yang menunjukkan beragam pola integrasi dan kasus penggunaan.

| Contoh | Bahasa/Kerangka Kerja | Area Fokus | Fitur Utama |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Implementasi RAG | Integrasi Semantic Kernel, penyimpanan vektor Qdrant, embedding JINA, penyerapan dokumen, obrolan streaming |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Aplikasi Obrolan Desktop | Obrolan lintas platform, peralihan model lokal/dan cloud, integrasi OpenAI SDK, streaming real-time |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Integrasi Dasar | Penggunaan SDK sederhana, inisialisasi model, fungsi obrolan dasar |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Integrasi Dasar | Penggunaan Python SDK, respons streaming, API yang kompatibel dengan OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Integrasi Sistem | Penggunaan SDK tingkat rendah, operasi asinkron, klien HTTP reqwest |

#### Kategori Contoh Berdasarkan Kasus Penggunaan

**RAG (Retrieval-Augmented Generation)**
- **dotNET/rag**: Implementasi RAG lengkap menggunakan Semantic Kernel, basis data vektor Qdrant, dan embedding JINA
- **Arsitektur**: Penyerapan dokumen → Pemecahan teks → Embedding vektor → Pencarian kemiripan → Respons yang peka konteks
- **Teknologi**: Microsoft.SemanticKernel, Qdrant.Client, embedding BERT ONNX, penyelesaian obrolan streaming

**Aplikasi Desktop**
- **electron/foundry-chat**: Aplikasi obrolan siap produksi dengan peralihan model lokal/dan cloud
- **Fitur**: Pemilih model, respons streaming, penanganan kesalahan, penerapan lintas platform
- **Arsitektur**: Proses utama Electron, komunikasi IPC, skrip preload yang aman

**Contoh Integrasi SDK**
- **JavaScript (Node.js)**: Interaksi model dasar dan respons streaming
- **Python**: Penggunaan API yang kompatibel dengan OpenAI dengan streaming asinkron
- **Rust**: Integrasi tingkat rendah dengan reqwest dan tokio untuk operasi asinkron

#### Prasyarat untuk Contoh Foundry Local

**Persyaratan Sistem:**
- Windows 11 dengan Foundry Local terpasang
- Node.js v16+ untuk JavaScript/sampel Electron
- .NET 8.0+ untuk C# sampel
- Python 3.10+ untuk sampel Python
- Rust 1.70+ untuk sampel Rust

**Instalasi:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Penyiapan Khusus Sampel

**Sampel RAG dotNET:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Sampel Chat Electron:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**Sampel JavaScript/Python/Rust:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Fitur Utama

**Katalog Model**
- Koleksi lengkap model sumber terbuka yang telah dioptimalkan sebelumnya
- Model yang dioptimalkan untuk CPU, GPU, dan NPU agar dapat langsung diterapkan
- Dukungan untuk keluarga model populer termasuk Llama, Mistral, Phi, dan model khusus domain

**Integrasi CLI**
- Antarmuka baris perintah untuk pengelolaan dan penerapan model
- Alur kerja pengoptimalan dan kuantisasi otomatis
- Integrasi dengan lingkungan pengembangan populer dan pipeline CI/CD

**Penerapan Lokal**
- Operasi sepenuhnya luring tanpa ketergantungan pada cloud
- Dukungan untuk format dan konfigurasi model khusus
- Penyajian model yang efisien dengan pengoptimalan perangkat keras otomatis

### 3. Windows ML

Windows ML berfungsi sebagai platform AI inti dan runtime inferensi terintegrasi di Windows, sehingga pengembang dapat menerapkan model khusus secara efisien di berbagai ekosistem perangkat keras Windows.

#### Manfaat Arsitektur

**Dukungan Perangkat Keras Universal**
- Pengoptimalan otomatis untuk silikon AMD, Intel, NVIDIA, dan Qualcomm
- Dukungan eksekusi CPU, GPU, dan NPU dengan peralihan yang transparan
- Abstraksi perangkat keras yang menghilangkan pekerjaan pengoptimalan khusus platform

**Fleksibilitas Model**
- Dukungan untuk format model ONNX dengan konversi otomatis dari framework populer
- Penerapan model khusus dengan performa berkualitas produksi
- Integrasi dengan arsitektur aplikasi Windows yang sudah ada

**Integrasi Perusahaan**
- Kompatibel dengan kerangka kerja keamanan dan kepatuhan Windows
- Dukungan untuk alat penerapan dan pengelolaan perusahaan
- Integrasi dengan sistem pengelolaan dan pemantauan perangkat Windows

## Alur Kerja Pengembangan

### Fase 1: Penyiapan Lingkungan dan Konfigurasi Alat

**Persiapan Lingkungan Pengembangan**
1. Instal Visual Studio 2022 dengan beban kerja C++ dan .NET
2. Instal Windows App SDK 1.8.1 atau yang lebih baru
3. Konfigurasikan alat CLI Windows AI Foundry
4. Siapkan ekstensi AI Toolkit untuk Visual Studio Code
5. Siapkan alat pembuatan profil dan pemantauan performa
6. Pastikan konfigurasi build ARM64 untuk pengoptimalan Copilot+ PC

**Penyiapan Repositori Sampel**
1. Kloning [repositori Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Buka `Samples/WindowsAIFoundry/cs-winui` untuk contoh Windows AI API
3. Buka `Samples/WindowsML` untuk contoh Windows ML yang lengkap
4. Tinjau [persyaratan build](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) untuk platform target Anda

**Penjelajahan AI Dev Gallery**
- Jelajahi aplikasi sampel dan implementasi referensi
- Uji Windows AI API dengan demonstrasi interaktif
- Tinjau kode sumber untuk mengetahui praktik dan pola terbaik
- Temukan sampel yang relevan untuk kasus penggunaan spesifik Anda

### Fase 2: Pemilihan dan Integrasi Model

**Analisis Persyaratan**
- Tentukan persyaratan fungsional untuk kemampuan AI
- Tetapkan batasan performa dan sasaran pengoptimalan
- Evaluasi persyaratan privasi dan keamanan
- Rencanakan arsitektur penerapan dan strategi penskalaan

**Evaluasi Model**
- Gunakan Foundry Local untuk menguji model sumber terbuka bagi kasus penggunaan Anda
- Bandingkan kinerja Windows AI API dengan persyaratan model khusus
- Evaluasi kompromi antara ukuran model, akurasi, dan kecepatan inferensi
- Buat prototipe pendekatan integrasi dengan model yang dipilih

### Fase 3: Pengembangan Aplikasi

**Integrasi Inti**
- Implementasikan integrasi Windows AI API dengan penanganan kesalahan yang tepat
- Rancang antarmuka pengguna yang mengakomodasi alur kerja pemrosesan AI
- Implementasikan strategi caching dan pengoptimalan untuk inferensi model
- Tambahkan telemetri dan pemantauan untuk performa operasi AI

**Pengujian dan Validasi**
- Uji aplikasi di berbagai konfigurasi perangkat keras Windows
- Validasi metrik performa dalam berbagai kondisi beban
- Implementasikan pengujian otomatis untuk keandalan fungsi AI
- Lakukan pengujian pengalaman pengguna untuk fitur yang ditingkatkan AI

### Fase 4: Pengoptimalan dan Penerapan

**Pengoptimalan Performa**
- Buat profil performa aplikasi di berbagai konfigurasi perangkat keras target
- Optimalkan penggunaan memori dan strategi pemuatan model
- Implementasikan perilaku adaptif berdasarkan kemampuan perangkat keras yang tersedia
- Sempurnakan pengalaman pengguna untuk berbagai skenario performa

**Penerapan Produksi**
- Kemas aplikasi dengan dependensi model AI yang sesuai
- Implementasikan mekanisme pembaruan untuk model dan logika aplikasi
- Konfigurasikan pemantauan dan analitik untuk lingkungan produksi
- Rencanakan strategi peluncuran untuk penerapan perusahaan dan konsumen

## Contoh Implementasi Praktis

### Contoh 1: Aplikasi Pemrosesan Dokumen Cerdas

Buat aplikasi Windows yang memproses dokumen menggunakan beberapa kemampuan AI:

**Teknologi yang Digunakan:**
- Phi Silica untuk peringkasan dokumen dan menjawab pertanyaan
- API OCR untuk mengekstrak teks dari dokumen yang dipindai
- API Deskripsi Gambar untuk menganalisis bagan dan diagram
- Model ONNX khusus untuk klasifikasi dokumen

**Pendekatan Implementasi:**
- Rancang arsitektur modular dengan komponen AI yang dapat dipasang
- Implementasikan pemrosesan asinkron untuk kumpulan dokumen berukuran besar
- Tambahkan indikator progres dan dukungan pembatalan untuk operasi yang berjalan lama
- Sertakan kemampuan luring untuk pemrosesan dokumen sensitif

### Contoh 2: Sistem Manajemen Inventaris Ritel

Buat sistem inventaris bertenaga AI untuk aplikasi ritel:

**Teknologi yang Digunakan:**
- Segmentasi Gambar untuk identifikasi produk
- Model visi khusus untuk klasifikasi merek dan kategori
- Penerapan model bahasa khusus ritel melalui Foundry Local
- Integrasi dengan sistem POS dan inventaris yang sudah ada

**Pendekatan Implementasi:**
- Bangun integrasi kamera untuk pemindaian produk secara waktu nyata
- Implementasikan pengenalan produk melalui kode batang dan visual
- Tambahkan kueri inventaris bahasa alami menggunakan model bahasa lokal
- Rancang arsitektur yang dapat diskalakan untuk penerapan di banyak toko

### Contoh 3: Asisten Dokumentasi Layanan Kesehatan

Kembangkan alat dokumentasi layanan kesehatan yang menjaga privasi:

**Teknologi yang Digunakan:**
- Phi Silica untuk membuat catatan medis dan mendukung keputusan klinis
- OCR untuk mendigitalkan rekam medis tulisan tangan
- Model bahasa medis khusus yang diterapkan melalui Windows ML
- Penyimpanan vektor lokal untuk pengambilan pengetahuan medis

**Pendekatan Implementasi:**
- Pastikan operasi sepenuhnya luring demi privasi pasien
- Implementasikan validasi dan saran terminologi medis
- Tambahkan pencatatan audit untuk kepatuhan terhadap peraturan
- Rancang integrasi dengan sistem Rekam Medis Elektronik yang sudah ada

## Strategi Pengoptimalan Performa

### Pengembangan yang Memperhatikan Perangkat Keras

**Pengoptimalan NPU**
- Rancang aplikasi agar memanfaatkan kemampuan NPU di Copilot+ PC
- Implementasikan pengalihan yang lancar ke GPU/dan CPU pada perangkat tanpa NPU
- Optimalkan format model untuk akselerasi khusus NPU
- Pantau penggunaan NPU dan karakteristik termal

**Manajemen Memori**
- Implementasikan strategi pemuatan dan caching model yang efisien
- Gunakan pemetaan memori untuk model besar guna mengurangi waktu startup
- Rancang aplikasi hemat memori untuk perangkat dengan sumber daya terbatas
- Implementasikan kuantisasi model untuk pengoptimalan memori

**Efisiensi Baterai**
- Optimalkan operasi AI agar konsumsi daya seminimal mungkin
- Implementasikan pemrosesan adaptif berdasarkan status baterai
- Rancang pemrosesan latar belakang yang efisien untuk operasi AI berkelanjutan
- Gunakan alat pembuatan profil daya untuk mengoptimalkan penggunaan energi

### Pertimbangan Skalabilitas

**Multi-Threading**
- Rancang operasi AI yang aman untuk thread agar dapat memproses secara bersamaan
- Implementasikan distribusi beban kerja yang efisien di seluruh inti yang tersedia
- Gunakan pola async/await untuk operasi AI yang tidak memblokir
- Rencanakan pengoptimalan thread pool untuk berbagai konfigurasi perangkat keras

**Strategi Caching**
- Implementasikan caching cerdas untuk operasi AI yang sering digunakan
- Rancang strategi invalidasi cache untuk pembaruan model
- Gunakan caching persisten untuk operasi prapemrosesan yang mahal
- Implementasikan caching terdistribusi untuk skenario multi-pengguna

## Praktik Terbaik Keamanan dan Privasi

### Perlindungan Data

**Pemrosesan Lokal**
- Pastikan data sensitif tidak pernah meninggalkan perangkat lokal
- Implementasikan penyimpanan aman untuk model AI dan data sementara
- Gunakan fitur keamanan Windows untuk sandbox aplikasi
- Terapkan enkripsi pada model tersimpan dan hasil pemrosesan antara

**Keamanan Model**
- Validasi integritas model sebelum pemuatan dan eksekusi
- Implementasikan mekanisme pembaruan model yang aman
- Gunakan model bertanda tangan untuk mencegah gangguan
- Terapkan kontrol akses untuk file dan konfigurasi model

### Pertimbangan Kepatuhan

**Keselarasan terhadap Peraturan**
- Rancang aplikasi agar memenuhi persyaratan GDPR, HIPAA, dan peraturan lainnya
- Implementasikan pencatatan audit untuk proses pengambilan keputusan AI
- Sediakan fitur transparansi untuk hasil yang dihasilkan AI
- Berikan pengguna kendali atas pemrosesan data oleh AI

**Keamanan Perusahaan**
- Integrasikan dengan kebijakan keamanan perusahaan Windows
- Dukung penerapan terkelola melalui alat pengelolaan perusahaan
- Implementasikan kontrol akses berbasis peran untuk fitur AI
- Sediakan kontrol administratif untuk fungsi AI

## Pemecahan Masalah dan Debugging

### Tantangan Umum dalam Pengembangan

**Masalah Konfigurasi Build**
- Pastikan konfigurasi platform ARM64 untuk sampel Windows AI API
- Verifikasi kompatibilitas versi Windows App SDK (Diperlukan versi 1.8.1+)
- Pastikan identitas paket dikonfigurasi dengan benar (diperlukan untuk Windows AI API)
- Validasi bahwa alat build mendukung versi kerangka kerja target

**Masalah Pemuatan Model**
- Validasi kompatibilitas model ONNX dengan Windows ML
- Periksa integritas file model dan persyaratan format
- Verifikasi persyaratan kemampuan perangkat keras untuk model tertentu
- Debug masalah alokasi memori selama pemuatan model
- Pastikan pendaftaran penyedia eksekusi untuk akselerasi perangkat keras

**Pertimbangan Mode Penerapan**
- **Mode Mandiri**: Didukung sepenuhnya dengan ukuran penerapan yang lebih besar
- **Mode Bergantung pada Framework**: Jejak yang lebih kecil, tetapi memerlukan runtime bersama
- **Aplikasi Tanpa Paket**: Tidak lagi didukung untuk Windows AI API
- Gunakan `dotnet run -p:Platform=ARM64 -p:SelfContained=true` untuk penerapan ARM64 mandiri

**Masalah Performa**
- Buat profil performa aplikasi di berbagai konfigurasi perangkat keras
- Identifikasi hambatan dalam pipeline pemrosesan AI
- Optimalkan operasi prapemrosesan dan pascapemrosesan data
- Implementasikan pemantauan dan peringatan performa

**Kesulitan Integrasi**
- Debug masalah integrasi API dengan penanganan kesalahan yang tepat
- Validasi format data masukan dan persyaratan prapemrosesan
- Uji kasus ekstrem dan kondisi kesalahan secara menyeluruh
- Implementasikan pencatatan komprehensif untuk men-debug masalah di produksi

### Alat dan Teknik Debugging

**Integrasi Visual Studio**
- Gunakan debugger AI Toolkit untuk menganalisis eksekusi model
- Implementasikan pembuatan profil performa untuk operasi AI
- Debug operasi AI asinkron dengan penanganan pengecualian yang tepat
- Gunakan alat pembuatan profil memori untuk pengoptimalan

**Alat Windows AI Foundry**
- Manfaatkan CLI Foundry Local untuk pengujian dan validasi model
- Gunakan alat pengujian Windows AI API untuk memverifikasi integrasi
- Implementasikan pencatatan khusus untuk memantau operasi AI
- Buat pengujian otomatis untuk keandalan fungsi AI

## Menyiapkan Aplikasi Anda untuk Masa Depan

### Teknologi yang Sedang Berkembang

**Perangkat Keras Generasi Berikutnya**
- Rancang aplikasi agar dapat memanfaatkan kemampuan NPU di masa mendatang
- Bersiaplah untuk ukuran dan kompleksitas model yang meningkat
- Implementasikan arsitektur adaptif untuk perangkat keras yang terus berkembang
- Pertimbangkan algoritma yang siap untuk komputasi kuantum demi kompatibilitas di masa depan

**Kemampuan AI Tingkat Lanjut**
- Bersiaplah untuk integrasi AI multimodal dengan lebih banyak jenis data
- Rencanakan AI kolaboratif waktu nyata di antara beberapa perangkat
- Rancang dukungan untuk kemampuan pembelajaran federatif
- Pertimbangkan arsitektur kecerdasan hibrida edge-cloud

### Pembelajaran dan Adaptasi Berkelanjutan

**Pembaruan Model**
- Implementasikan mekanisme pembaruan model yang lancar
- Rancang aplikasi agar dapat beradaptasi dengan kemampuan model yang lebih baik
- Rencanakan kompatibilitas mundur dengan model yang sudah ada
- Implementasikan pengujian/A/B untuk mengevaluasi performa model

**Evolusi Fitur**
- Rancang arsitektur modular yang dapat mengakomodasi kemampuan AI baru
- Rencanakan integrasi API Windows AI yang sedang berkembang
- Implementasikan feature flag untuk peluncuran kemampuan secara bertahap
- Rancang antarmuka pengguna yang beradaptasi dengan fitur AI yang ditingkatkan

## Kesimpulan

Pengembangan Edge AI Windows merupakan perpaduan antara kemampuan AI yang canggih dan platform Windows yang tangguh, aman, serta dapat diskalakan. Dengan menguasai ekosistem Windows AI Foundry, pengembang dapat membuat aplikasi cerdas yang menghadirkan pengalaman pengguna luar biasa sekaligus mempertahankan standar tertinggi privasi, keamanan, dan performa.

Kombinasi Windows AI API, Foundry Local, dan Windows ML menyediakan landasan tak tertandingi untuk membangun generasi berikutnya aplikasi Windows cerdas. Seiring AI terus berkembang, platform Windows memastikan aplikasi Anda dapat berkembang mengikuti teknologi baru sekaligus mempertahankan kompatibilitas dan performa di beragam ekosistem perangkat keras Windows.

Baik Anda membangun aplikasi konsumen, solusi perusahaan, maupun alat khusus industri, pengembangan Edge AI Windows memberdayakan Anda untuk menciptakan pengalaman cerdas, responsif, dan terintegrasi mendalam yang memanfaatkan seluruh potensi perangkat Windows modern.

## Sumber Daya Tambahan

### Dokumentasi dan Pembelajaran
- [Dokumentasi Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Referensi Windows AI API](https://learn.microsoft.com/windows/ai/apis/)
- [Mulai membangun aplikasi dengan Windows AI API](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Memulai Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Ikhtisar Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Persyaratan Sistem Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Penyiapan Lingkungan Pengembangan Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Repositori Sampel dan Kode
- [Windows App SDK Samples - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Contoh Inferensi ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Repositori Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)

### Alat Pengembangan
- [AI Toolkit untuk Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Sampel Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Alat Konversi Model](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Dukungan Teknis
- [Dokumentasi Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Dokumentasi ONNX Runtime](https://onnxruntime.ai/docs/)
- [Dokumentasi Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Laporkan Masalah - Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Komunitas dan Dukungan
- [Komunitas Pengembang Windows](https://developer.microsoft.com/en-us/windows/)
- [Blog Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Pelatihan AI Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Panduan ini dirancang untuk berkembang seiring pesatnya kemajuan ekosistem Windows AI. Pembaruan rutin memastikan keselarasan dengan kemampuan platform terbaru dan praktik terbaik pengembangan.*

[08. Praktik Langsung dengan Microsoft Foundry Local - Toolkit Pengembang Lengkap](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->