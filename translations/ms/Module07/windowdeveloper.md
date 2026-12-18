# Panduan Pembangunan Edge AI Windows

## Pengenalan

Selamat datang ke Pembangunan Edge AI Windows — panduan menyeluruh anda untuk membina aplikasi pintar yang memanfaatkan kuasa AI pada peranti menggunakan platform Windows AI Foundry Microsoft. Panduan ini direka khusus untuk pembangun Windows yang ingin mengintegrasikan keupayaan Edge AI terkini ke dalam aplikasi mereka sambil memanfaatkan sepenuhnya pecutan perkakasan Windows.

### Kelebihan AI Windows

Windows AI Foundry ialah platform yang menyatukan kebolehpercayaan dan keselamatan, serta menyokong keseluruhan kitar hayat pembangun AI — daripada pemilihan dan penalaan halus model hingga pengoptimuman dan pelaksanaan merentas seni bina CPU, GPU, NPU dan awan hibrid. Platform ini mendemokrasikan pembangunan AI dengan menyediakan:

- **Abstraksi Perkakasan**: Pelaksanaan lancar merentas cip AMD, Intel, NVIDIA dan Qualcomm
- **Kecerdasan Pada Peranti**: AI yang memelihara privasi dan berjalan sepenuhnya pada perkakasan setempat
- **Prestasi Dioptimumkan**: Model yang dioptimumkan terlebih dahulu untuk konfigurasi perkakasan Windows
- **Sedia untuk Perusahaan**: Ciri keselamatan dan pematuhan bertaraf pengeluaran

### Windows ML 
Windows Machine Learning (ML) membolehkan pembangun C#, C++, dan Python menjalankan model AI ONNX secara setempat pada PC Windows melalui ONNX Runtime, dengan pengurusan penyedia pelaksanaan automatik untuk perkakasan yang berbeza (CPU, GPU, NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) boleh digunakan dengan model daripada PyTorch, Tensorflow/Keras, TFLite, scikit-learn dan rangka kerja lain.


![WindowsML Gambar rajah yang menunjukkan model ONNX melalui Windows ML sebelum disalurkan kepada NPU, GPU dan CPU.l](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML menyediakan salinan ONNX Runtime yang dikongsi di seluruh Windows, serta keupayaan untuk memuat turun penyedia pelaksanaan secara dinamik (EP).

### Mengapa Windows untuk Edge AI?

**Sokongan Perkakasan Sejagat**
Windows ML menyediakan pengoptimuman perkakasan automatik merentas seluruh ekosistem Windows, memastikan aplikasi AI anda berprestasi optimum tanpa mengira seni bina cip yang mendasarinya.

**Runtime AI Bersepadu**
Enjin inferens Windows ML terbina dalam menghapuskan keperluan persediaan yang rumit, membolehkan pembangun menumpukan perhatian pada logik aplikasi dan bukannya isu infrastruktur.

**Pengoptimuman Copilot+ PC**
API yang dibina khusus untuk peranti Windows generasi seterusnya dengan Unit Pemprosesan Neural khusus (NPU) yang memberikan prestasi luar biasa bagi setiap watt.

**Ekosistem Pembangun**
Peralatan kaya termasuk penyepaduan Visual Studio, dokumentasi menyeluruh dan aplikasi contoh yang mempercepat kitaran pembangunan.

## Objektif Pembelajaran

Dengan melengkapkan panduan pembangunan Edge AI Windows ini, anda akan menguasai kemahiran penting untuk membina aplikasi AI sedia pengeluaran pada platform Windows.

### Kecekapan Teknikal Teras

**Penguasaan Windows AI Foundry**
- Fahami seni bina dan komponen platform Windows AI Foundry
- Telusuri keseluruhan kitar hayat pembangunan AI dalam ekosistem Windows
- Laksanakan amalan terbaik keselamatan untuk aplikasi AI pada peranti
- Optimumkan aplikasi untuk pelbagai konfigurasi perkakasan Windows

**Kepakaran Penyepaduan API**
- Kuasai API Windows AI untuk aplikasi teks, penglihatan dan multimodal
- Laksanakan penyepaduan model bahasa Phi Silica untuk penjanaan teks dan penaakulan
- Gunakan keupayaan penglihatan komputer melalui API pemprosesan imej terbina dalam
- Sesuaikan model terlatih menggunakan LoRA (Penyesuaian Pangkat Rendah) teknik

**Pelaksanaan Foundry Local**
- Semak imbas, nilai dan laksanakan model bahasa sumber terbuka menggunakan CLI Foundry Local
- Fahami pengoptimuman dan pengkuantitian model untuk pelaksanaan setempat
- Laksanakan keupayaan AI luar talian yang berfungsi tanpa sambungan Internet
- Urus kitar hayat dan kemas kini model dalam persekitaran pengeluaran

**Pelaksanaan Windows ML**
- Bawa model ONNX tersuai ke aplikasi Windows menggunakan Windows ML
- Manfaatkan pecutan perkakasan automatik merentas seni bina CPU, GPU dan NPU
- Laksanakan inferens masa nyata dengan penggunaan sumber yang optimum
- Reka aplikasi AI boleh skala untuk pelbagai kategori peranti Windows

### Kemahiran Pembangunan Aplikasi

**Pembangunan Windows Merentas Platform**
- Bina aplikasi berkuasa AI menggunakan .NET MAUI untuk pelaksanaan Windows sejagat
- Integrasikan keupayaan AI ke dalam aplikasi Win32, UWP dan Progressive Web
- Laksanakan reka bentuk UI responsif yang menyesuaikan diri dengan keadaan pemprosesan AI
- Kendalikan operasi AI tak segerak dengan corak pengalaman pengguna yang sesuai

**Pengoptimuman Prestasi**
- Profilkan dan optimumkan prestasi inferens AI merentas pelbagai konfigurasi perkakasan
- Laksanakan pengurusan memori yang cekap untuk model bahasa besar
- Reka aplikasi yang menurun tarafnya secara beransur-ansur berdasarkan keupayaan perkakasan yang tersedia
- Gunakan strategi caching untuk operasi AI yang kerap digunakan

**Kesediaan Pengeluaran**
- Laksanakan pengendalian ralat dan mekanisme sandaran yang menyeluruh
- Reka telemetri dan pemantauan untuk prestasi aplikasi AI
- Amalkan amalan terbaik keselamatan bagi penyimpanan dan pelaksanaan model AI setempat
- Rancang strategi pelaksanaan untuk aplikasi perusahaan dan pengguna

### Pemahaman Perniagaan dan Strategik

**Seni Bina Aplikasi AI**
- Reka seni bina hibrid yang mengoptimumkan pemprosesan AI setempat dan awan
- Nilai pertukaran antara saiz model, ketepatan dan kelajuan inferens
- Rancang seni bina aliran data yang mengekalkan privasi sambil membolehkan kecerdasan
- Laksanakan penyelesaian AI kos efektif yang boleh diskalakan mengikut permintaan pengguna

**Penentududukan Pasaran**
- Fahami kelebihan daya saing aplikasi AI natif Windows
- Kenal pasti kes penggunaan yang memberikan pengalaman pengguna lebih baik dengan AI pada peranti
- Bangunkan strategi pemasaran untuk aplikasi Windows yang dipertingkatkan AI
- Letakkan aplikasi untuk memanfaatkan kelebihan ekosistem Windows

## Sampel AI Windows App SDK

Windows App SDK menyediakan sampel menyeluruh yang menunjukkan penyepaduan AI merentas berbilang rangka kerja dan senario pelaksanaan. Sampel ini ialah rujukan penting untuk memahami corak pembangunan Windows AI.

### Sampel Windows AI Foundry

| Sampel | Rangka Kerja | Bidang Tumpuan | Ciri Utama |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Penyepaduan API Windows AI | Aplikasi WinUI lengkap yang menunjukkan API Windows AI, pengoptimuman ARM64 dan pelaksanaan berpakej |

**Teknologi Utama:**
- API Windows AI
- Rangka kerja WinUI 3
- Pengoptimuman platform ARM64
- Keserasian Copilot+ PC
- Pelaksanaan aplikasi berpakej

**Prasyarat:**
- Windows 11; Copilot+ PC disyorkan
- Visual Studio 2022
- Konfigurasi binaan ARM64
- Windows App SDK 1.8.1+

### Sampel Windows ML

#### Sampel C++

| Sampel | Jenis | Bidang Tumpuan | Ciri Utama |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplikasi Konsol | Asas Windows ML | Penemuan EP, pilihan baris perintah, penyusunan model |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplikasi Konsol | Pelaksanaan Rangka Kerja | Runtime dikongsi, jejak pelaksanaan lebih kecil |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplikasi Konsol | Pelaksanaan Serba Lengkap | Pelaksanaan kendiri, tiada kebergantungan runtime |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Penggunaan Pustaka | WindowsML dalam pustaka kongsi, pengurusan memori |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demo | Tutorial ResNet | Penukaran model, penyusunan EP, tutorial Build 2025 |

#### C# Sampel

**Aplikasi Konsol**

| Sampel | Jenis | Bidang Tumpuan | Ciri Utama |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Aplikasi Konsol | Asas C# Penyepaduan | Penggunaan pembantu kongsi, antara muka baris perintah |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demo | Tutorial ResNet | Penukaran model, penyusunan EP, tutorial Build 2025 |

**Aplikasi GUI**

| Sampel | Rangka Kerja | Bidang Tumpuan | Ciri Utama |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | GUI Desktop | Pengelasan imej dengan antara muka WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | GUI Tradisional | Pengelasan imej dengan Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | GUI Moden | Pengelasan imej dengan antara muka WinUI 3 |

#### Sampel Python

| Sampel | Bahasa | Bidang Tumpuan | Ciri Utama |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Pengelasan Imej | Ikatan Python WinML, pemprosesan imej kelompok |

### Prasyarat Sampel

**Keperluan Sistem:**
- PC Windows 11 yang menjalankan versi 24H2 (binaan 26100) atau lebih baharu
- Visual Studio 2022 dengan beban kerja C++ dan .NET
- Windows App SDK 1.8.1 atau lebih baharu
- Python 3.10-3.13 untuk sampel Python pada peranti x64 dan ARM64

**Khusus untuk Windows AI Foundry:**
- Copilot+ PC disyorkan untuk prestasi optimum
- Konfigurasi binaan ARM64 untuk sampel Windows AI
- Identiti pakej diperlukan (aplikasi tidak berpakej tidak lagi disokong)

### Aliran Kerja Sampel Lazim

Kebanyakan sampel Windows ML mengikuti corak standard ini:

1. **Mulakan Persekitaran** - Cipta persekitaran ONNX Runtime
2. **Daftarkan Penyedia Pelaksanaan** - Temui dan daftarkan pemecut perkakasan yang tersedia (CPU, GPU, NPU)
3. **Muatkan Model** - Muatkan model ONNX, dan jika perlu susun untuk perkakasan sasaran
4. **Pram proses Input** - Tukarkan imej/data kepada format input model
5. **Jalankan Inferens** - Jalankan model dan dapatkan ramalan
6. **Proses Hasil** - Gunakan softmax dan paparkan ramalan teratas

### Fail Model yang Digunakan

| Model | Tujuan | Disertakan | Nota |
|-------|---------|----------|-------|
| SqueezeNet | Pengelasan imej ringan | ✅ Disertakan | Terlatih terlebih dahulu, sedia digunakan |
| ResNet-50 | Pengelasan imej berketepatan tinggi | ❌ Memerlukan penukaran | Gunakan [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) untuk penukaran |

### Sokongan Perkakasan

Semua sampel mengesan dan menggunakan perkakasan yang tersedia secara automatik:
- **CPU** - Sokongan sejagat merentas semua peranti Windows
- **GPU** - Pengesanan dan pengoptimuman automatik untuk perkakasan grafik yang tersedia
- **NPU** - Memanfaatkan Unit Pemprosesan Neural pada peranti yang disokong (Copilot+ PC)

## Komponen Platform Windows AI Foundry

### 1. API Windows AI

API Windows AI menyediakan keupayaan AI sedia digunakan yang dikuasakan oleh model pada peranti, dioptimumkan untuk kecekapan dan prestasi pada peranti Copilot+ PC dengan persediaan minimum.

#### Kategori API Teras

**Model Bahasa Phi Silica**
- Model bahasa yang kecil tetapi berkuasa untuk penjanaan teks dan penaakulan
- Dioptimumkan untuk inferens masa nyata dengan penggunaan kuasa yang minimum
- Menyokong penalaan halus tersuai menggunakan teknik LoRA
- Penyepaduan dengan carian semantik dan pengambilan pengetahuan Windows

**API Penglihatan Komputer**
- **Pengecaman Teks (OCR)**: Ekstrak teks daripada imej dengan ketepatan tinggi
- **Peningkatan Resolusi Imej**: Besarkan imej menggunakan model AI setempat
- **Pembahagian Imej**: Kenal pasti dan asingkan objek tertentu dalam imej
- **Penerangan Imej**: Jana penerangan teks terperinci untuk kandungan visual
- **Pemadaman Objek**: Alih keluar objek yang tidak diingini daripada imej menggunakan inpainting berkuasa AI

**Keupayaan Multimodal**
- **Penyepaduan Penglihatan-Bahasa**: Gabungkan pemahaman teks dan imej
- **Carian Semantik**: Dayakan pertanyaan bahasa semula jadi merentas kandungan multimedia
- **Pengambilan Pengetahuan**: Bina pengalaman carian pintar menggunakan data setempat

### 2. Foundry Local

Foundry Local memberikan pembangun akses pantas kepada model bahasa sumber terbuka sedia digunakan pada Windows Silicon, dengan keupayaan untuk menyemak imbas, menguji, berinteraksi dan melaksanakan model dalam aplikasi setempat.

#### Aplikasi Contoh Foundry Local

Repositori [Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) menyediakan sampel menyeluruh merentas berbilang bahasa pengaturcaraan dan rangka kerja, yang menunjukkan pelbagai corak penyepaduan dan kes penggunaan.

| Sampel | Bahasa/Rangka Kerja | Bidang Tumpuan | Ciri Utama |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Pelaksanaan RAG | Penyepaduan Semantic Kernel, stor vektor Qdrant, pembenaman JINA, pengingesan dokumen, sembang penstriman |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Aplikasi Sembang Desktop | Sembang merentas platform, pertukaran model setempat/dan awan, penyepaduan OpenAI SDK, penstriman masa nyata |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Penyepaduan Asas | Penggunaan SDK ringkas, pemulaan model, fungsi sembang asas |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Penyepaduan Asas | Penggunaan Python SDK, respons penstriman, API serasi OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Penyepaduan Sistem | Penggunaan SDK aras rendah, operasi tak segerak, klien HTTP reqwest |

#### Kategori Sampel Mengikut Kes Penggunaan

**RAG (Penjanaan Dipertingkat Pengambilan)**
- **dotNET/rag**: Pelaksanaan RAG lengkap menggunakan Semantic Kernel, pangkalan data vektor Qdrant dan pembenaman JINA
- **Seni Bina**: Pengingesan dokumen → Pemecahan teks → Pembenaman vektor → Carian keserupaan → Respons peka konteks
- **Teknologi**: Microsoft.SemanticKernel, Qdrant.Client, pembenaman BERT ONNX, pelengkapan sembang penstriman

**Aplikasi Desktop**
- **electron/foundry-chat**: Aplikasi sembang sedia pengeluaran dengan pertukaran model setempat/dan awan
- **Ciri**: Pemilih model, respons penstriman, pengendalian ralat, pelaksanaan merentas platform
- **Seni Bina**: Proses utama Electron, komunikasi IPC, skrip preload selamat

**Contoh Penyepaduan SDK**
- **JavaScript (Node.js)**: Interaksi model asas dan respons penstriman
- **Python**: Penggunaan API serasi OpenAI dengan penstriman tak segerak
- **Rust**: Penyepaduan aras rendah dengan reqwest dan tokio untuk operasi tak segerak

#### Prasyarat untuk Sampel Foundry Local

**Keperluan Sistem:**
- Windows 11 dengan Foundry Local dipasang
- Node.js v16+ untuk JavaScript/sampel Electron
- .NET 8.0+ untuk C# sampel
- Python 3.10+ untuk sampel Python
- Rust 1.70+ untuk sampel Rust

**Pemasangan:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Persediaan Khusus Sampel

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

**Sampel Sembang Electron:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Sampel Rust:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Ciri Utama

**Katalog Model**
- Koleksi menyeluruh model sumber terbuka yang telah dioptimumkan
- Model dioptimumkan merentas CPU, GPU dan NPU untuk penggunaan segera
- Sokongan untuk keluarga model popular termasuk Llama, Mistral, Phi dan model domain khusus

**Integrasi CLI**
- Antara muka baris perintah untuk pengurusan dan penggunaan model
- Aliran kerja pengoptimuman dan pengkuantitian automatik
- Integrasi dengan persekitaran pembangunan dan saluran paip CI yang popular/saluran paip CD

**Penggunaan Setempat**
- Operasi luar talian sepenuhnya tanpa kebergantungan pada awan
- Sokongan untuk format dan konfigurasi model tersuai
- Penyajian model yang cekap dengan pengoptimuman perkakasan automatik

### 3. Windows ML

Windows ML berfungsi sebagai platform AI teras dan masa jalan inferens bersepadu pada Windows, membolehkan pembangun menggunakan model tersuai dengan cekap merentas ekosistem perkakasan Windows yang luas.

#### Manfaat Seni Bina

**Sokongan Perkakasan Sejagat**
- Pengoptimuman automatik untuk cip AMD, Intel, NVIDIA dan Qualcomm
- Sokongan untuk pelaksanaan CPU, GPU dan NPU dengan pertukaran yang telus
- Abstraksi perkakasan yang menghapuskan kerja pengoptimuman khusus platform

**Fleksibiliti Model**
- Sokongan untuk format model ONNX dengan penukaran automatik daripada rangka kerja popular
- Penggunaan model tersuai dengan prestasi bertaraf produksi
- Integrasi dengan seni bina aplikasi Windows sedia ada

**Integrasi Perusahaan**
- Serasi dengan rangka kerja keselamatan dan pematuhan Windows
- Sokongan untuk alat penggunaan dan pengurusan perusahaan
- Integrasi dengan sistem pengurusan dan pemantauan peranti Windows

## Aliran Kerja Pembangunan

### Fasa 1: Persediaan Persekitaran dan Konfigurasi Alat

**Persediaan Persekitaran Pembangunan**
1. Pasang Visual Studio 2022 dengan beban kerja C++ dan .NET
2. Pasang Windows App SDK 1.8.1 atau yang lebih baharu
3. Konfigurasikan alat CLI Windows AI Foundry
4. Sediakan sambungan AI Toolkit untuk Visual Studio Code
5. Sediakan alat pemprofilan dan pemantauan prestasi
6. Pastikan konfigurasi binaan ARM64 untuk pengoptimuman Copilot+ PC

**Persediaan Repositori Sampel**
1. Klon [repositori Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Pergi ke `Samples/WindowsAIFoundry/cs-winui` untuk contoh Windows AI API
3. Pergi ke `Samples/WindowsML` untuk contoh Windows ML yang menyeluruh
4. Semak [keperluan binaan](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) untuk platform sasaran anda

**Penerokaan AI Dev Gallery**
- Terokai aplikasi sampel dan pelaksanaan rujukan
- Uji Windows AI API dengan demonstrasi interaktif
- Semak kod sumber untuk amalan dan corak terbaik
- Kenal pasti sampel yang berkaitan dengan kes penggunaan khusus anda

### Fasa 2: Pemilihan dan Integrasi Model

**Analisis Keperluan**
- Takrifkan keperluan fungsi untuk keupayaan AI
- Tetapkan kekangan prestasi dan sasaran pengoptimuman
- Nilai keperluan privasi dan keselamatan
- Rancang seni bina penggunaan dan strategi penskalaan

**Penilaian Model**
- Gunakan Foundry Local untuk menguji model sumber terbuka bagi kes penggunaan anda
- Tanda aras Windows AI API berbanding keperluan model tersuai
- Nilai pertukaran antara saiz model, ketepatan dan kelajuan inferens
- Bina prototaip pendekatan integrasi dengan model terpilih

### Fasa 3: Pembangunan Aplikasi

**Integrasi Teras**
- Laksanakan integrasi Windows AI API dengan pengendalian ralat yang sesuai
- Reka antara muka pengguna yang menampung aliran kerja pemprosesan AI
- Laksanakan strategi pencachean dan pengoptimuman untuk inferens model
- Tambahkan telemetri dan pemantauan prestasi operasi AI

**Pengujian dan Pengesahan**
- Uji aplikasi merentas konfigurasi perkakasan Windows yang berbeza
- Sahkan metrik prestasi dalam pelbagai keadaan beban
- Laksanakan pengujian automatik untuk kebolehpercayaan fungsi AI
- Jalankan pengujian pengalaman pengguna bagi ciri yang dipertingkat AI

### Fasa 4: Pengoptimuman dan Penggunaan

**Pengoptimuman Prestasi**
- Profilkan prestasi aplikasi merentas konfigurasi perkakasan sasaran
- Optimumkan penggunaan memori dan strategi pemuatan model
- Laksanakan tingkah laku adaptif berdasarkan keupayaan perkakasan yang tersedia
- Perhalus pengalaman pengguna untuk pelbagai senario prestasi

**Penggunaan Produksi**
- Pakejkan aplikasi dengan kebergantungan model AI yang sesuai
- Laksanakan mekanisme kemas kini untuk model dan logik aplikasi
- Konfigurasikan pemantauan dan analitik untuk persekitaran produksi
- Rancang strategi pelancaran untuk penggunaan perusahaan dan pengguna

## Contoh Pelaksanaan Praktikal

### Contoh 1: Aplikasi Pemprosesan Dokumen Pintar

Bina aplikasi Windows yang memproses dokumen menggunakan pelbagai keupayaan AI:

**Teknologi yang Digunakan:**
- Phi Silica untuk ringkasan dokumen dan menjawab soalan
- API OCR untuk mengekstrak teks daripada dokumen yang diimbas
- API Penerangan Imej untuk menganalisis carta dan rajah
- Model ONNX tersuai untuk pengelasan dokumen

**Pendekatan Pelaksanaan:**
- Reka seni bina modular dengan komponen AI yang boleh dipasang ganti
- Laksanakan pemprosesan tak segerak untuk kelompok dokumen yang besar
- Tambahkan penunjuk kemajuan dan sokongan pembatalan untuk operasi yang mengambil masa lama
- Sertakan keupayaan luar talian untuk memproses dokumen sensitif

### Contoh 2: Sistem Pengurusan Inventori Runcit

Cipta sistem inventori berasaskan AI untuk aplikasi runcit:

**Teknologi yang Digunakan:**
- Pembahagian Imej untuk pengecaman produk
- Model penglihatan tersuai untuk pengelasan jenama dan kategori
- Penggunaan model bahasa khusus runcit melalui Foundry Local
- Integrasi dengan sistem POS dan inventori sedia ada

**Pendekatan Pelaksanaan:**
- Bina integrasi kamera untuk pengimbasan produk masa nyata
- Laksanakan pengecaman produk melalui kod bar dan visual
- Tambahkan pertanyaan inventori bahasa semula jadi menggunakan model bahasa setempat
- Reka seni bina berskala untuk penggunaan berbilang kedai

### Contoh 3: Pembantu Dokumentasi Penjagaan Kesihatan

Bangunkan alat dokumentasi penjagaan kesihatan yang melindungi privasi:

**Teknologi yang Digunakan:**
- Phi Silica untuk penjanaan nota perubatan dan sokongan keputusan klinikal
- OCR untuk mendigitalkan rekod perubatan tulisan tangan
- Model bahasa perubatan tersuai yang digunakan melalui Windows ML
- Storan vektor setempat untuk mendapatkan semula pengetahuan perubatan

**Pendekatan Pelaksanaan:**
- Pastikan operasi luar talian sepenuhnya bagi melindungi privasi pesakit
- Laksanakan pengesahan dan cadangan istilah perubatan
- Tambahkan pengelogan audit untuk pematuhan peraturan
- Reka integrasi dengan sistem Rekod Kesihatan Elektronik sedia ada

## Strategi Pengoptimuman Prestasi

### Pembangunan Peka Perkakasan

**Pengoptimuman NPU**
- Reka aplikasi untuk memanfaatkan keupayaan NPU pada Copilot+ PC
- Laksanakan sandaran lancar kepada GPU/CPU pada peranti tanpa NPU
- Optimumkan format model untuk pecutan khusus NPU
- Pantau penggunaan NPU dan ciri terma

**Pengurusan Memori**
- Laksanakan strategi pemuatan dan pencachean model yang cekap
- Gunakan pemetaan memori untuk model besar bagi mengurangkan masa permulaan
- Reka aplikasi yang menjimatkan memori untuk peranti dengan sumber terhad
- Laksanakan pengkuantitian model untuk pengoptimuman memori

**Kecekapan Bateri**
- Optimumkan operasi AI untuk penggunaan kuasa minimum
- Laksanakan pemprosesan adaptif berdasarkan status bateri
- Reka pemprosesan latar belakang yang cekap untuk operasi AI berterusan
- Gunakan alat pemprofilan kuasa untuk mengoptimumkan penggunaan tenaga

### Pertimbangan Kebolehskalaan

**Berbilang Benang**
- Reka operasi AI yang selamat untuk benang bagi pemprosesan serentak
- Laksanakan pengagihan kerja yang cekap merentas teras yang tersedia
- Gunakan async/corak await untuk operasi AI tak menyekat
- Rancang pengoptimuman kumpulan benang untuk konfigurasi perkakasan yang berbeza

**Strategi Pencachean**
- Laksanakan pencachean pintar untuk operasi AI yang kerap digunakan
- Reka strategi pembatalan cache untuk kemas kini model
- Gunakan pencachean berterusan untuk operasi prapemprosesan yang mahal
- Laksanakan pencachean teragih untuk senario berbilang pengguna

## Amalan Terbaik Keselamatan dan Privasi

### Perlindungan Data

**Pemprosesan Setempat**
- Pastikan data sensitif tidak pernah meninggalkan peranti setempat
- Laksanakan storan selamat untuk model AI dan data sementara
- Gunakan ciri keselamatan Windows untuk pengasingan aplikasi
- Gunakan penyulitan pada model tersimpan dan hasil pemprosesan perantaraan

**Keselamatan Model**
- Sahkan integriti model sebelum pemuatan dan pelaksanaan
- Laksanakan mekanisme kemas kini model yang selamat
- Gunakan model bertandatangan untuk mencegah pengusikan
- Gunakan kawalan akses pada fail dan konfigurasi model

### Pertimbangan Pematuhan

**Pematuhan Peraturan**
- Reka aplikasi untuk memenuhi keperluan GDPR, HIPAA dan peraturan lain
- Laksanakan pengelogan audit untuk proses membuat keputusan AI
- Sediakan ciri ketelusan bagi hasil yang dijana AI
- Berikan pengguna kawalan terhadap pemprosesan data AI

**Keselamatan Perusahaan**
- Integrasikan dengan dasar keselamatan perusahaan Windows
- Sokong penggunaan terurus melalui alat pengurusan perusahaan
- Laksanakan kawalan akses berasaskan peranan untuk ciri AI
- Sediakan kawalan pentadbiran bagi fungsi AI

## Penyelesaian Masalah dan Penyahpepijatan

### Cabaran Pembangunan Lazim

**Isu Konfigurasi Binaan**
- Pastikan konfigurasi platform ARM64 untuk sampel Windows AI API
- Sahkan keserasian versi Windows App SDK (1.8.1+ diperlukan)
- Pastikan identiti pakej dikonfigurasikan dengan betul (diperlukan untuk Windows AI API)
- Sahkan bahawa alat binaan menyokong versi rangka kerja sasaran

**Isu Pemuatan Model**
- Sahkan keserasian model ONNX dengan Windows ML
- Semak integriti fail model dan keperluan format
- Sahkan keperluan keupayaan perkakasan bagi model tertentu
- Nyahpepijat isu peruntukan memori semasa pemuatan model
- Pastikan pendaftaran penyedia pelaksanaan untuk pecutan perkakasan

**Pertimbangan Mod Penggunaan**
- **Mod Kendiri**: Disokong sepenuhnya dengan saiz penggunaan yang lebih besar
- **Mod Bergantung pada Rangka Kerja**: Jejak penggunaan lebih kecil tetapi memerlukan masa jalan kongsi
- **Aplikasi Tanpa Pakej**: Tidak lagi disokong untuk Windows AI API
- Gunakan `dotnet run -p:Platform=ARM64 -p:SelfContained=true` untuk penggunaan ARM64 kendiri

**Masalah Prestasi**
- Profilkan prestasi aplikasi merentas konfigurasi perkakasan yang berbeza
- Kenal pasti kesesakan dalam saluran paip pemprosesan AI
- Optimumkan operasi prapemprosesan dan pascapemprosesan data
- Laksanakan pemantauan prestasi dan amaran

**Kesukaran Integrasi**
- Nyahpepijat isu integrasi API dengan pengendalian ralat yang sesuai
- Sahkan format data input dan keperluan prapemprosesan
- Uji kes pinggir dan keadaan ralat dengan teliti
- Laksanakan pengelogan menyeluruh untuk menyahpepijat isu produksi

### Alat dan Teknik Penyahpepijatan

**Integrasi Visual Studio**
- Gunakan penyahpepijat AI Toolkit untuk menganalisis pelaksanaan model
- Laksanakan pemprofilan prestasi untuk operasi AI
- Nyahpepijat operasi AI tak segerak dengan pengendalian pengecualian yang sesuai
- Gunakan alat pemprofilan memori untuk pengoptimuman

**Alat Windows AI Foundry**
- Manfaatkan CLI Foundry Local untuk pengujian dan pengesahan model
- Gunakan alat pengujian Windows AI API untuk mengesahkan integrasi
- Laksanakan pengelogan tersuai untuk memantau operasi AI
- Cipta pengujian automatik untuk kebolehpercayaan fungsi AI

## Menjadikan Aplikasi Anda Tahan Masa Hadapan

### Teknologi Baharu

**Perkakasan Generasi Seterusnya**
- Reka aplikasi untuk memanfaatkan keupayaan NPU masa hadapan
- Rancang untuk saiz dan kerumitan model yang semakin meningkat
- Laksanakan seni bina adaptif untuk perkakasan yang terus berkembang
- Pertimbangkan algoritma sedia kuantum untuk keserasian masa hadapan

**Keupayaan AI Lanjutan**
- Bersedia untuk integrasi AI multimodal merentas lebih banyak jenis data
- Rancang AI kolaboratif masa nyata antara berbilang peranti
- Reka untuk keupayaan pembelajaran bersekutu
- Pertimbangkan seni bina kecerdasan hibrid pinggir-awan

### Pembelajaran dan Penyesuaian Berterusan

**Kemas Kini Model**
- Laksanakan mekanisme kemas kini model yang lancar
- Reka aplikasi agar dapat menyesuaikan diri dengan keupayaan model yang dipertingkat
- Rancang keserasian ke belakang dengan model sedia ada
- Laksanakan ujian A/B untuk penilaian prestasi model

**Evolusi Ciri**
- Reka seni bina modular yang menampung keupayaan AI baharu
- Rancang integrasi Windows AI API yang baharu muncul
- Laksanakan bendera ciri untuk pelancaran keupayaan secara berperingkat
- Reka antara muka pengguna yang menyesuaikan diri dengan ciri AI yang dipertingkat

## Kesimpulan

Pembangunan Edge AI Windows merupakan gabungan keupayaan AI yang hebat dengan platform Windows yang teguh, selamat dan boleh diskalakan. Dengan menguasai ekosistem Windows AI Foundry, pembangun boleh mencipta aplikasi pintar yang memberikan pengalaman pengguna luar biasa sambil mengekalkan piawaian privasi, keselamatan dan prestasi tertinggi.

Gabungan Windows AI API, Foundry Local dan Windows ML menyediakan asas yang tiada tandingan untuk membina generasi aplikasi Windows pintar yang seterusnya. Seiring perkembangan AI, platform Windows memastikan aplikasi anda dapat berkembang seiring teknologi baharu sambil mengekalkan keserasian dan prestasi merentas ekosistem perkakasan Windows yang pelbagai.

Sama ada anda membina aplikasi pengguna, penyelesaian perusahaan atau alat industri khusus, pembangunan Edge AI Windows membolehkan anda mencipta pengalaman pintar, responsif dan bersepadu mendalam yang memanfaatkan sepenuhnya potensi peranti Windows moden.

## Sumber Tambahan

### Dokumentasi dan Pembelajaran
- [Dokumentasi Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Rujukan Windows AI API](https://learn.microsoft.com/windows/ai/apis/)
- [Mulakan pembinaan aplikasi dengan Windows AI API](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Panduan Permulaan Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Gambaran Keseluruhan Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Keperluan Sistem Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Persediaan Persekitaran Pembangunan Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Repositori Sampel dan Kod
- [Windows App SDK Samples - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Contoh Inferens ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Repositori Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)

### Alat Pembangunan
- [AI Toolkit untuk Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Sampel Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Alat Penukaran Model](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Sokongan Teknikal
- [Dokumentasi Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Dokumentasi ONNX Runtime](https://onnxruntime.ai/docs/)
- [Dokumentasi Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Laporkan Isu - Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Komuniti dan Sokongan
- [Komuniti Pembangun Windows](https://developer.microsoft.com/en-us/windows/)
- [Blog Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Latihan AI Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Panduan ini direka bentuk untuk berkembang seiring ekosistem Windows AI yang maju dengan pesat. Kemas kini berkala memastikan keselarasan dengan keupayaan platform terkini dan amalan terbaik pembangunan.*

[08. Praktikal dengan Microsoft Foundry Local - Kit Alat Pembangun Lengkap](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->