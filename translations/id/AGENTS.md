# AGENTS.md

> **Panduan Pengembang untuk Berkontribusi pada EdgeAI for Beginners**
> 
> Dokumen ini menyediakan informasi lengkap bagi pengembang, agen AI, dan kontributor yang bekerja dengan repositori ini. Isinya mencakup penyiapan, alur kerja pengembangan, pengujian, dan praktik terbaik.
> 
> **Terakhir Diperbarui**: 12 Desember 2026 | **Versi Dokumen**: 3.1

## Daftar Isi

- [Ikhtisar Proyek](#project-overview)
- [Struktur Repositori](#repository-structure)
- [Prasyarat](#prerequisites)
- [Perintah Penyiapan](#setup-commands)
- [Alur Kerja Pengembangan](#development-workflow)
- [Instruksi Pengujian](#testing-instructions)
- [Pedoman Gaya Kode](#code-style-guidelines)
- [Pedoman Pull Request](#pull-request-guidelines)
- [Sistem Terjemahan](#translation-system)
- [Integrasi Foundry Local](#foundry-local-integration)
- [Build dan Deployment](#build-and-deployment)
- [Masalah Umum dan Pemecahan Masalah](#common-issues-and-troubleshooting)
- [Sumber Daya Tambahan](#additional-resources)
- [Catatan Khusus Proyek](#project-specific-notes)
- [Mendapatkan Bantuan](#getting-help)

## Ikhtisar Proyek

EdgeAI for Beginners adalah repositori edukasi komprehensif yang mengajarkan pengembangan Edge AI dengan Small Language Models (SLM). Kursus ini membahas dasar-dasar EdgeAI, deployment model, teknik optimasi, dan implementasi siap produksi menggunakan Microsoft Foundry Local serta berbagai framework AI.

**Teknologi Utama:**
- Python 3.8+ untuk contoh umum; Python 3.11+ untuk contoh Foundry Local SDK
- .NET C# (AI/Contoh ML)
- JavaScript/Node.js dengan Electron (untuk aplikasi desktop)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Framework AI: LangChain, Semantic Kernel, Chainlit
- Optimasi Model: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Jenis Repositori:** Repositori konten edukasi dengan 8 modul dan 10 aplikasi contoh komprehensif

**Arsitektur:** Jalur pembelajaran mult modul dengan contoh praktis yang menunjukkan pola deployment AI edge

## Struktur Repositori

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## Prasyarat

### Alat yang Diperlukan

- **Python 3.11+** - Untuk contoh Foundry Local SDK 2.5.0; contoh lain mungkin memiliki persyaratannya sendiri
- **Node.js 16+** - Untuk aplikasi contoh Electron
- **Git** - Untuk kontrol versi
- **Microsoft Foundry Local** - Untuk menjalankan model AI secara lokal

### Alat yang Direkomendasikan

- **Visual Studio Code** - Dengan ekstensi Python, Jupyter, dan Pylance
- **Windows Terminal** - Untuk pengalaman baris perintah yang lebih baik (pengguna Windows)
- **Docker** - Untuk pengembangan dalam kontainer (opsional)

### Persyaratan Sistem

- **RAM**: Minimum 8 GB, disarankan 16 GB+ untuk skenario mult model
- **Penyimpanan**: Ruang kosong 10 GB+ untuk model dan dependensi
- **OS**: Windows 10/11, macOS 11+, atau Linux (Ubuntu 20.04+)
- **Perangkat Keras**: CPU dengan dukungan AVX2; GPU (CUDA, Qualcomm NPU) opsional, tetapi disarankan

### Prasyarat Pengetahuan

- Pemahaman dasar tentang pemrograman Python
- Terbiasa menggunakan antarmuka baris perintah
- Pemahaman tentang konsep AI/ML (untuk pengembangan contoh)
- Alur kerja Git dan proses pull request

## Perintah Penyiapan

### Penyiapan Repositori

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Penyiapan Contoh Python (Contoh Module08 dan Workshop)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Penyiapan Contoh Node.js (Contoh 08 - Aplikasi Chat Windows)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Penyiapan Foundry Local

Foundry Local diperlukan untuk menjalankan contoh. Unduh dan instal dari repositori resmi:

**Instalasi:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manual**: Unduh dari [halaman rilis](https://github.com/microsoft/Foundry-Local/releases)

**Mulai Cepat:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Catatan**: Foundry Local secara otomatis memilih varian model terbaik untuk perangkat keras Anda (GPU CUDA, Qualcomm NPU, atau CPU).

### Status GA dan Panduan API

- Microsoft mengumumkan Foundry Local telah tersedia secara umum, tetapi jangan berasumsi bahwa setiap SDK atau alat memiliki siklus hidup yang sama. Per 13-12-2026, paket Python terbaru, `foundry-local-sdk` 2.5.0, diklasifikasikan sebagai Alpha di PyPI; paket 1.2.4 sebelumnya juga diklasifikasikan sebagai Alpha. Gunakan paket 2.5.0 yang dipatok untuk contoh ini, tetapi jelaskan bahwa API Python-nya berstatus Alpha sampai metadata paket resmi menunjukkan rilis GA.
- CLI Foundry Local berstatus Preview di Microsoft Learn. Rilis CLI terbaru adalah `cli-preview-0.14.0`; jelaskan instruksi CLI sebagai Preview, bukan GA.
- Contoh cloud Azure dalam kursus ini menggunakan API Microsoft Foundry Models v1 yang kompatibel dengan OpenAI dan telah tersedia secara umum. Atur URL dasar ke `<resource-endpoint>/openai/v1/`; jangan tambahkan parameter `api-version` . Kursus ini saat ini tidak menggunakan `azure-ai-projects`, jadi jangan tambahkan sebagai dependensi yang tidak digunakan.
- Versi minimum klien OpenAI Python di lingkungan kursus adalah `3.68.0`. Pastikan versi minimum tersebut konsisten di seluruh file requirements dan sel instalasi notebook.

Referensi status resmi:

- [Pengumuman GA Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK di PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Referensi CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Siklus hidup API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK di PyPI](https://pypi.org/project/openai/)

## Alur Kerja Pengembangan

### Pengembangan Konten

Repositori ini terutama berisi **konten edukasi Markdown**. Saat membuat perubahan:

1. Edit `.md` file di direktori modul yang sesuai
2. Ikuti pola pemformatan yang sudah ada
3. Pastikan contoh kode akurat dan telah diuji
4. Perbarui konten terjemahan yang sesuai bila perlu (atau biarkan otomatisasi yang menanganinya)

### Pengembangan Aplikasi Contoh

Untuk contoh Python Module08 (contoh 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Untuk contoh Python Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Untuk contoh Electron (contoh 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Pengujian Aplikasi Contoh

Contoh Python tidak memiliki pengujian otomatis, tetapi dapat divalidasi dengan menjalankannya:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Contoh Electron memiliki infrastruktur pengujian:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Instruksi Pengujian

### Validasi Konten

Repositori ini menggunakan alur kerja terjemahan otomatis. Terjemahan tidak memerlukan pengujian manual.

**Validasi manual untuk perubahan konten:**
1. Tinjau hasil render Markdown dengan melihat pratinjau `.md` file
2. Pastikan semua tautan mengarah ke tujuan yang valid
3. Uji cuplikan kode apa pun yang disertakan dalam dokumentasi
4. Pastikan gambar dimuat dengan benar

### Pengujian Aplikasi Contoh

**Module08/contoh/08 (aplikasi Electron) memiliki pengujian komprehensif:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Contoh Python harus diuji secara manual:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## Pedoman Gaya Kode

### Konten Markdown

- Gunakan hierarki judul yang konsisten (# untuk judul, ## untuk bagian utama, ### untuk subbagian)
- Sertakan blok kode dengan penanda bahasa: ```python, ```bash, ```javascript
- Ikuti pemformatan tabel, daftar, dan penekanan yang sudah ada
- Jaga agar baris mudah dibaca (usahakan sekitar ~80-100 karakter, tetapi tidak wajib)
- Gunakan tautan relatif untuk referensi internal

### Gaya Kode Python

- Ikuti konvensi PEP 8
- Gunakan petunjuk tipe bila sesuai
- Sertakan docstring untuk fungsi dan kelas
- Gunakan nama variabel yang bermakna
- Buat fungsi tetap terfokus dan ringkas

### JavaScript/Gaya Kode Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Konvensi utama:**
- Konfigurasi ESLint disediakan dalam contoh 08
- Prettier untuk pemformatan kode
- Gunakan sintaks ES6+ modern
- Ikuti pola yang sudah ada di basis kode

## Pedoman Pull Request

### Alur Kerja Kontribusi

1. **Fork repositori** dan buat cabang baru dari `main`
2. **Buat perubahan Anda** dengan mengikuti pedoman gaya kode
3. **Uji secara menyeluruh** dengan mengikuti instruksi pengujian di atas
4. **Buat commit dengan pesan yang jelas** mengikuti format conventional commits
5. **Push ke fork Anda** dan buat pull request
6. **Tanggapi masukan** dari pengelola selama peninjauan

### Konvensi Penamaan Cabang

- `feature/<module>-<description>` - Untuk fitur atau konten baru
- `fix/<module>-<description>` - Untuk perbaikan bug
- `docs/<description>` - Untuk penyempurnaan dokumentasi
- `refactor/<description>` - Untuk refaktor kode

### Format Pesan Commit

Ikuti [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Contoh:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Format Judul
```
[ModuleXX] Brief description of change
```
atau
```
[Module08/samples/XX] Description for sample changes
```

### Kode Etik

Semua kontributor harus mematuhi [Kode Etik Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/). Harap tinjau [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) sebelum berkontribusi.

### Sebelum Mengirimkan

**Untuk perubahan konten:**
- Pratinjau semua file Markdown yang diubah
- Pastikan tautan dan gambar berfungsi
- Periksa kesalahan ketik dan tata bahasa

**Untuk perubahan kode contoh (Module08/contoh/08):**
```bash
npm run lint
npm test
```

**Untuk perubahan contoh Python:**
- Uji apakah contoh berhasil dijalankan
- Pastikan penanganan kesalahan berfungsi
- Periksa kompatibilitas dengan Foundry Local

### Proses Peninjauan

- Perubahan konten edukasi ditinjau untuk memastikan akurasi dan kejelasan
- Contoh kode diuji fungsinya
- Pembaruan terjemahan ditangani secara otomatis oleh GitHub Actions

## Sistem Terjemahan

**PENTING:** Repositori ini menggunakan terjemahan otomatis melalui GitHub Actions.

- Terjemahan berada di direktori `/translations/` direktori (lebih dari 50 bahasa)
- Otomatis melalui alur kerja `co-op-translator.yml` alur kerja
- **JANGAN mengedit file terjemahan secara manual** - file tersebut akan ditimpa
- Edit hanya file sumber berbahasa Inggris di direktori root dan modul
- Terjemahan dibuat secara otomatis saat push ke cabang `main` cabang

## Integrasi Foundry Local

Sebagian besar contoh Module08 memerlukan Microsoft Foundry Local untuk berjalan.

### Instalasi & Penyiapan

**Instal Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Instal Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Menjalankan Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Penggunaan SDK (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Memverifikasi Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Variabel Lingkungan untuk Contoh

Sebagian besar contoh menggunakan variabel lingkungan berikut:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**Catatan**: Foundry Local SDK 2.5.0 menjalankan inferensi dalam proses secara default. Contoh yang menggunakan HTTP kompatibel OpenAI harus secara eksplisit memulai layanan web opsional dan menggunakan URL yang dilaporkan. Alias katalog dan varian yang tersedia bergantung pada perangkat keras dan dapat berubah seiring waktu. Paket Python diklasifikasikan sebagai Alpha; CLI berstatus Preview.

## Build dan Deployment

### Deployment Konten

Repositori ini terutama berisi dokumentasi—konten tidak memerlukan proses build.

### Build Aplikasi Contoh

**Aplikasi Electron (Module08/contoh/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Contoh Python:**
Tidak memerlukan proses build—contoh dijalankan langsung dengan interpreter Python.

## Masalah Umum dan Pemecahan Masalah

> **Tips**: Lihat [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) untuk mengetahui masalah dan solusi yang sudah diketahui.

### Masalah Kritis (Menghambat)

#### Foundry Local Tidak Berjalan
**Masalah:** Contoh gagal dengan kesalahan koneksi

**Solusi:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### Masalah Umum (Sedang)

#### Masalah Lingkungan Virtual Python
**Masalah:** Kesalahan impor modul

**Solusi:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Masalah Build Electron
**Masalah:** Kegagalan npm install atau build

**Solusi:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Masalah Alur Kerja (Ringan)

#### Konflik Alur Kerja Terjemahan
**Masalah:** PR terjemahan bertentangan dengan perubahan Anda

**Solusi:**
- Edit hanya file sumber berbahasa Inggris
- Biarkan alur kerja terjemahan otomatis menangani terjemahan
- Jika terjadi konflik, gabungkan `main` ke cabang Anda setelah terjemahan digabungkan

#### Kegagalan Pengunduhan Model
**Masalah:** Foundry Local gagal mengunduh model

**Solusi:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Sumber Daya Tambahan

### Jalur Pembelajaran
- **Jalur Pemula:** Modul 01-02 (7-9 jam)
- **Jalur Menengah:** Modul 03-04 (9-11 jam)
- **Jalur Lanjutan:** Modul 05-07 (12-15 jam)
- **Jalur Pakar:** Modul 08 (8-10 jam)
- **Lokakarya Praktik:** Materi lokakarya (6-8 jam)

### Konten Modul Utama
- **Module01:** Dasar-dasar EdgeAI dan studi kasus dunia nyata
- **Module02:** Small Language Model (SLM) keluarga model dan arsitektur
- **Module03:** Strategi deployment lokal dan cloud
- **Module04:** Optimasi model dengan berbagai framework (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - operasi produksi
- **Module06:** Agen AI dan pemanggilan fungsi
- **Module07:** Implementasi khusus platform
- **Module08:** Toolkit Foundry Local dengan 10 contoh komprehensif

### Dependensi Eksternal
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Runtime model AI lokal dengan API yang kompatibel dengan OpenAI
  - [Dokumentasi](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Framework optimasi
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Toolkit optimasi model
- [OpenVINO](https://docs.openvino.ai/) - Toolkit optimasi Intel

## Catatan Khusus Proyek

### Aplikasi Contoh Module08

Repositori ini mencakup 10 aplikasi contoh komprehensif:

1. **01-REST Chat Quickstart** - Integrasi dasar OpenAI SDK
2. **02-OpenAI SDK Integration** - Fitur SDK tingkat lanjut
3. **03-Model Discovery & Benchmarking** - Alat perbandingan model
4. **04-Chainlit RAG Application** - Generasi yang diperkuat dengan pengambilan informasi
5. **05-Multi-Agent Orchestration** - Koordinasi agen dasar
6. **06-Models-as-Tools Router** - Perutean model cerdas
7. **07-Direct API Client** - Integrasi API tingkat rendah
8. **08-Windows 11 Chat App** - Aplikasi desktop Electron native
9. **09-Advanced Multi-Agent System** - Orkestrasi agen yang kompleks
10. **10-Foundry Tools Framework** - LangChain/Integrasi Semantic Kernel

### Aplikasi Contoh Workshop

Workshop ini mencakup 6 sesi bertahap dengan implementasi praktis:

1. **Sesi 01** - Penyiapan chat dengan integrasi Foundry Local
2. **Sesi 02** - Pipeline RAG dan evaluasi dengan RAGAS
3. **Sesi 03** - Benchmark model sumber terbuka
4. **Sesi 04** - Perbandingan dan pemilihan model
5. **Sesi 05** - Sistem orkestrasi multiagen
6. **Sesi 06** - Perutean model dan pengelolaan pipeline

Setiap contoh menunjukkan berbagai aspek pengembangan AI edge dengan Foundry Local.

### Pertimbangan Performa

- SLM dioptimalkan untuk penerapan edge (RAM 2-16GB)
- Inferensi lokal memberikan waktu respons 50-500 md
- Teknik kuantisasi mengurangi ukuran hingga 75% dengan mempertahankan 85% performa
- Kemampuan percakapan waktu nyata dengan model lokal

### Keamanan dan Privasi

- Semua pemrosesan dilakukan secara lokal - tidak ada data yang dikirim ke cloud
- Cocok untuk aplikasi yang sensitif terhadap privasi (kesehatan, keuangan)
- Memenuhi persyaratan kedaulatan data
- Foundry Local sepenuhnya berjalan di perangkat keras lokal

## Mendapatkan Bantuan

### Dokumentasi

- **README Utama**: [README.md](README.md) - Ikhtisar repositori dan jalur pembelajaran
- **Panduan Belajar**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Sumber belajar dan linimasa
- **Dukungan**: [SUPPORT.md](SUPPORT.md) - Cara mendapatkan bantuan
- **Keamanan**: [SECURITY.md](SECURITY.md) - Melaporkan masalah keamanan

### Dukungan Komunitas

- **GitHub Issues**: [Laporkan bug atau ajukan permintaan fitur](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [Ajukan pertanyaan dan bagikan ide](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Masalah teknis dengan Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Kontak

- **Pengelola**: Lihat [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Masalah Keamanan**: Ikuti prosedur pengungkapan yang bertanggung jawab di [SECURITY.md](SECURITY.md)
- **Dukungan Microsoft**: Untuk dukungan perusahaan, hubungi layanan pelanggan Microsoft

### Sumber Daya Tambahan

- **Microsoft Learn**: [Jalur Pembelajaran AI dan Pembelajaran Mesin](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Dokumentasi Foundry Local**: [Dokumentasi Resmi](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Contoh Komunitas**: Lihat [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) untuk kontribusi komunitas

---

**Repositori ini berfokus pada pendidikan dan bertujuan mengajarkan pengembangan AI Edge. Pola kontribusi utama adalah meningkatkan konten edukasi dan menambahkan/serta menyempurnakan aplikasi contoh yang menunjukkan konsep AI Edge.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->