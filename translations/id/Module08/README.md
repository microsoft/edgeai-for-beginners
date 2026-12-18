# Modul 08: Praktik Langsung dengan Microsoft Foundry Local - Toolkit Developer Lengkap

## Gambaran Umum

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) mewakili generasi berikutnya dari pengembangan AI edge, menyediakan alat canggih bagi developer untuk membangun, menerapkan, dan menskalakan aplikasi AI secara lokal sambil mempertahankan integrasi yang lancar dengan Azure AI Foundry. Modul ini membahas Foundry Local secara menyeluruh, mulai dari instalasi hingga pengembangan agen tingkat lanjut.

**Teknologi Utama:**
- CLI dan SDK Microsoft Foundry Local
- Integrasi Azure AI Foundry
- Inferensi model di perangkat
- Penyimpanan cache dan pengoptimalan model lokal
- Arsitektur berbasis agen

## Tujuan Pembelajaran

Setelah menyelesaikan modul ini, Anda akan mampu:

- **Menguasai Foundry Local**: Menginstal, mengonfigurasi, dan mengoptimalkannya untuk pengembangan Windows 11
- **Menerapkan Beragam Model**: Menjalankan model phi, qwen, deepseek, dan GPT secara lokal dengan perintah CLI
- **Membangun Solusi Siap Produksi**: Membuat aplikasi AI dengan rekayasa prompt tingkat lanjut dan integrasi data
- **Memanfaatkan Ekosistem Sumber Terbuka**: Mengintegrasikan model Hugging Face dan kontribusi komunitas
- **Mengembangkan Agen AI**: Membangun agen cerdas dengan kemampuan grounding dan orkestrasi
- **Menerapkan Pola Perusahaan**: Membuat solusi AI modular dan skalabel untuk penerapan produksi

## Struktur Sesi

### [1: Memulai dengan Foundry Local](./01.FoundryLocalSetup.md)
**Fokus**: Instalasi, penyiapan CLI, penerapan model, dan pengoptimalan perangkat keras

**Topik Utama**: Instalasi lengkap • Perintah CLI • Cache model • Akselerasi perangkat keras • Penerapan multi-model

**Contoh**: [Panduan Cepat REST Chat](./samples/01/README.md) • [Integrasi OpenAI SDK](./samples/02/README.md) • [Penemuan & Pembandingan Model](./samples/03/README.md)

**Durasi**: 2-3 jam | **Tingkat**: Pemula

---

### [2: Membangun Solusi AI dengan Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Fokus**: Rekayasa prompt tingkat lanjut, integrasi data, dan konektivitas cloud

**Topik Utama**: Rekayasa prompt • Integrasi data • Alur kerja Azure • Pengoptimalan performa • Pemantauan

**Contoh**: [Aplikasi RAG Chainlit](./samples/04/README.md)

**Durasi**: 2-3 jam | **Tingkat**: Menengah

---

### [3: Model Sumber Terbuka di Foundry Local](./03.OpenSourceModels.md)
**Fokus**: Integrasi Hugging Face, strategi BYOM, dan model komunitas

**Topik Utama**: Integrasi HuggingFace • Bawa model Anda sendiri • Wawasan Model Mondays • Kontribusi komunitas • Pemilihan model

**Contoh**: [Orkestrasi Multi-Agen](./samples/05/README.md)

**Durasi**: 2-3 jam | **Tingkat**: Menengah

---

### [4: Menjelajahi Model Mutakhir](./04.CuttingEdgeModels.md)
**Fokus**: LLM vs SLM, implementasi EdgeAI, dan demo tingkat lanjut

**Topik Utama**: Perbandingan model • Inferensi edge vs cloud • Phi + ONNX Runtime • Aplikasi RAG Chainlit • Pengoptimalan WebGPU

**Contoh**: [Router Models-as-Tools](./samples/06/README.md)

**Durasi**: 3-4 jam | **Tingkat**: Lanjutan

---

### [5: Membangun Agen Berbasis AI dengan Cepat](./05.AIPoweredAgents.md)
**Fokus**: Arsitektur agen, prompt sistem, grounding, dan orkestrasi

**Topik Utama**: Pola desain agen • Rekayasa prompt sistem • Teknik grounding • Sistem multi-agen • Penerapan produksi

**Contoh**: [Orkestrasi Multi-Agen](./samples/05/README.md) • [Sistem Multi-Agen Tingkat Lanjut](./samples/09/README.md)

**Durasi**: 3-4 jam | **Tingkat**: Lanjutan

---

### [6: Foundry Local - Model sebagai Alat](./06.ModelsAsTools.md)
**Fokus**: Solusi AI modular, penskalaan perusahaan, dan pola produksi

**Topik Utama**: Model sebagai alat • Penerapan di perangkat • SDK/Integrasi API • Arsitektur perusahaan • Strategi penskalaan

**Contoh**: [Router Models-as-Tools](./samples/06/README.md) • [Kerangka Kerja Foundry Tools](./samples/10/README.md)

**Durasi**: 3-4 jam | **Tingkat**: Ahli

---

### [7: Pola Integrasi API Langsung](./samples/07/README.md)
**Fokus**: Integrasi API REST murni tanpa dependensi SDK untuk kontrol maksimal

**Topik Utama**: Implementasi klien HTTP • Autentikasi kustom • Pemantauan kesehatan model • Respons streaming • Penanganan kesalahan produksi

**Contoh**: [Klien API Langsung](./samples/07/README.md)

**Durasi**: 2-3 jam | **Tingkat**: Menengah

---

### [8: Aplikasi Chat Native Windows 11](./samples/08/README.md)
**Fokus**: Membangun aplikasi chat native modern dengan integrasi Foundry Local

**Topik Utama**: Pengembangan Electron • Fluent Design System • Integrasi native Windows • Streaming waktu nyata • Desain antarmuka chat

**Contoh**: [Aplikasi Chat Windows 11](./samples/08/README.md)

**Durasi**: 3-4 jam | **Tingkat**: Lanjutan

---

### [9: Orkestrasi Multi-Agen Tingkat Lanjut](./samples/09/README.md)
**Fokus**: Koordinasi agen yang canggih, pendelegasian tugas khusus, dan alur kerja AI kolaboratif

**Topik Utama**: Koordinasi agen cerdas • Pola pemanggilan fungsi • Komunikasi lintas agen • Orkestrasi alur kerja • Mekanisme jaminan kualitas

**Contoh**: [Sistem Multi-Agen Tingkat Lanjut](./samples/09/README.md)

**Durasi**: 4-5 jam | **Tingkat**: Ahli

---

### [10: Foundry Local sebagai Kerangka Kerja Tools](./samples/10/README.md)
**Fokus**: Arsitektur yang mengutamakan tool untuk mengintegrasikan Foundry Local ke aplikasi dan kerangka kerja yang sudah ada

**Topik Utama**: Integrasi LangChain • Fungsi Semantic Kernel • Kerangka kerja REST API • Tool CLI • Integrasi Jupyter • Pola penerapan produksi

**Contoh**: [Kerangka Kerja Foundry Tools](./samples/10/README.md)

**Durasi**: 4-5 jam | **Tingkat**: Ahli

## Prasyarat

Secara default, Foundry Local menetapkan port dinamis. Contoh Python yang menggunakan
SDK v2 `manager.urls`akan memulai layanan HTTP opsional dan membaca URL-nya dari
; klien eksternal mungkin memerlukan port yang ditampilkan oleh `foundry server status`.

### Persyaratan Sistem
- **Sistem Operasi**: Windows 11 (22H2 atau yang lebih baru)
- **Memori**: RAM 16 GB (32 GB direkomendasikan untuk model yang lebih besar)
- **Penyimpanan**: Ruang kosong 50 GB untuk cache model
- **Perangkat Keras**: Perangkat yang mendukung NPU direkomendasikan (PC Copilot+), GPU opsional
- **Jaringan**: Internet berkecepatan tinggi untuk mengunduh model pertama kali

### Lingkungan Pengembangan
- Visual Studio Code dengan ekstensi AI Toolkit
- Python 3.11–3.13 dan pip (kompatibel dengan persyaratan Module08 bersama)
- Git untuk kontrol versi
- PowerShell atau Command Prompt
- Azure CLI (opsional untuk integrasi cloud)

### Prasyarat Pengetahuan
- Pemahaman dasar tentang AI/konsep ML
- Keakraban dengan baris perintah
- Dasar-dasar pemrograman Python
- Konsep REST API
- Pengetahuan dasar tentang prompting dan inferensi model

## Linimasa Modul

**Perkiraan total bagian**: 28-38 jam jika menjumlahkan perkiraan untuk kesepuluh bagian. Beberapa bagian menggunakan kembali contoh yang sama, sehingga jumlah ini tidak mencerminkan waktu yang diperlukan untuk menyelesaikan setiap contoh unik satu kali.

| Sesi | Area Fokus | Contoh | Waktu | Kompleksitas |
|---------|------------|---------|------|------------|
|  1 | Penyiapan & Dasar-Dasar | 01, 02, 03 | 2-3 jam | Pemula |
|  2 | Solusi AI | 04 | 2-3 jam | Menengah |
|  3 | Sumber Terbuka | 05 | 2-3 jam | Menengah |
|  4 | Model Tingkat Lanjut | 06 | 3-4 jam | Lanjutan |
|  5 | Agen AI | 05, 09 | 3-4 jam | Lanjutan |
|  6 | Tools Perusahaan | 06, 10 | 3-4 jam | Ahli |
|  7 | Integrasi API Langsung | 07 | 2-3 jam | Menengah |
|  8 | Aplikasi Chat Windows 11 | 08 | 3-4 jam | Lanjutan |
|  9 | Multi-Agen Tingkat Lanjut | 09 | 4-5 jam | Ahli |
| 10 | Kerangka Kerja Tools | 10 | 4-5 jam | Ahli |

## Sumber Daya Utama

**Dokumentasi Resmi:**
- [GitHub Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Kode sumber dan contoh resmi
- [Dokumentasi Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Panduan penyiapan dan penggunaan lengkap
- [Seri Model Mondays](https://aka.ms/model-mondays) - Sorotan model dan tutorial mingguan

**Komunitas & Dukungan:**
- [Diskusi Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - Tanya jawab komunitas dan permintaan fitur
- [Komunitas Developer Microsoft AI](https://techcommunity.microsoft.com/category/artificialintelligence) - Berita terbaru dan praktik terbaik

## Hasil Pembelajaran

Setelah menyelesaikan modul ini, Anda akan mampu:

### Penguasaan Teknis
- **Menerapkan dan Mengelola**: Instalasi Foundry Local di lingkungan pengembangan dan produksi
- **Mengintegrasikan Model**: Bekerja dengan lancar menggunakan beragam keluarga model dari Microsoft, Hugging Face, dan sumber komunitas
- **Membangun Aplikasi**: Membuat aplikasi AI siap produksi dengan fitur dan pengoptimalan tingkat lanjut
- **Mengembangkan Agen**: Menerapkan agen AI canggih dengan grounding, penalaran, dan integrasi tool

### Pemahaman Strategis
- **Keputusan Arsitektur**: Memilih dengan tepat antara penerapan lokal dan cloud
- **Pengoptimalan Performa**: Mengoptimalkan performa inferensi di berbagai konfigurasi perangkat keras
- **Penskalaan Perusahaan**: Merancang aplikasi yang dapat diskalakan dari prototipe lokal hingga penerapan perusahaan
- **Privasi dan Keamanan**: Menerapkan solusi AI yang menjaga privasi dengan inferensi lokal

### Kapabilitas Inovasi
- **Pembuatan Prototipe Cepat**: Membangun dan menguji konsep aplikasi AI dengan cepat menggunakan seluruh 10 pola contoh
- **Integrasi Komunitas**: Memanfaatkan model sumber terbuka dan berkontribusi pada ekosistem
- **Pola Tingkat Lanjut**: Menerapkan pola AI mutakhir, termasuk RAG, agen, dan integrasi tool
- **Penguasaan Kerangka Kerja**: Integrasi tingkat ahli dengan LangChain, Semantic Kernel, Chainlit, dan Electron
- **Penerapan Produksi**: Menerapkan solusi AI skalabel dari prototipe lokal hingga sistem perusahaan
- **Pengembangan Siap Masa Depan**: Membangun aplikasi yang siap menghadapi teknologi dan pola AI baru

## Memulai

1. **Penyiapan Lingkungan**: Pastikan menggunakan Windows 11 dengan perangkat keras yang direkomendasikan (lihat Prasyarat)
2. **Instal Foundry Local**: Ikuti Sesi 1 untuk instalasi dan konfigurasi lengkap
3. **Jalankan Contoh 01**: Mulai dengan integrasi REST API dasar untuk memverifikasi penyiapan
4. **Lanjutkan Mengerjakan Contoh**: Selesaikan contoh 01-10 untuk penguasaan menyeluruh

## Metrik Keberhasilan

Pantau kemajuan Anda melalui seluruh 10 contoh komprehensif:

### Tingkat Fondasi (Contoh 01-03)
- [ ] Berhasil menginstal dan mengonfigurasi Foundry Local
- [ ] Menyelesaikan integrasi REST API (Contoh 01)
- [ ] Menerapkan kompatibilitas OpenAI SDK (Contoh 02)
- [ ] Melakukan penemuan dan pembandingan model (Contoh 03)

### Tingkat Aplikasi (Contoh 04-06)
- [ ] Menerapkan dan menjalankan setidaknya 4 keluarga model yang berbeda
- [ ] Membangun aplikasi chat RAG yang berfungsi (Contoh 04)
- [ ] Membuat sistem orkestrasi multi-agen (Contoh 05)
- [ ] Menerapkan perutean model cerdas (Contoh 06)

### Tingkat Integrasi Lanjutan (Contoh 07-10)
- [ ] Membangun klien API siap produksi (Contoh 07)
- [ ] Mengembangkan aplikasi chat native Windows 11 (Contoh 08)
- [ ] Menerapkan sistem multi-agen tingkat lanjut (Contoh 09)
- [ ] Membuat kerangka kerja tools yang komprehensif (Contoh 10)

### Indikator Penguasaan
- [ ] Berhasil menjalankan semua 10 contoh tanpa kesalahan
- [ ] Menyesuaikan setidaknya 3 contoh untuk kebutuhan penggunaan tertentu
- [ ] Menerapkan 2+ contoh di lingkungan yang menyerupai produksi
- [ ] Berkontribusi dengan perbaikan atau ekstensi pada kode contoh
- [ ] Mengintegrasikan pola Foundry Local ke dalam proyek/pribadi dan profesional

## Panduan Mulai Cepat - Semua 10 Contoh

### Penyiapan Lingkungan (Wajib untuk Semua Contoh)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### Contoh Fondasi Inti (01-06)

**Contoh 01: Panduan Cepat REST Chat**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Contoh 02: Integrasi OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Contoh 03: Penemuan & Pembandingan Model**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Contoh 04: Aplikasi RAG Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Contoh 05: Orkestrasi Multi-Agen**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Contoh 06: Router Models-as-Tools**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Contoh Integrasi Lanjutan (07-10)

**Contoh 07: Klien API Langsung**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**Contoh 08: Aplikasi Chat Windows 11**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**Contoh 09: Sistem Multi-Agen Tingkat Lanjut**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**Contoh 10: Framework Foundry Tools**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### Pemecahan Masalah Umum

**Kesalahan Koneksi Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Masalah Pemuatan Model**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Masalah Dependensi**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Ringkasan

Modul ini merepresentasikan perkembangan paling mutakhir dalam pengembangan AI edge, dengan memadukan alat Microsoft berstandar perusahaan dan fleksibilitas serta inovasi ekosistem sumber terbuka. Dengan menguasai Foundry Local melalui seluruh 10 contoh komprehensif, Anda akan berada di garis depan pengembangan aplikasi AI.

**Jalur Pembelajaran Lengkap:**
- **Dasar** (Contoh 01-03): integrasi API dan pengelolaan model
- **Aplikasi** (Contoh 04-06): RAG, agen, dan perutean cerdas 
- **Lanjutan** (Contoh 07-10): framework produksi dan integrasi perusahaan

Untuk integrasi Azure OpenAI (Sesi 2), lihat file README masing-masing contoh untuk mengetahui variabel lingkungan yang diperlukan dan pengaturan versi API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->