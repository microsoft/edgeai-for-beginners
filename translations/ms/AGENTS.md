# AGENTS.md

> **Panduan Pembangun untuk Menyumbang kepada EdgeAI for Beginners**
> 
> Dokumen ini menyediakan maklumat menyeluruh untuk pembangun, ejen AI dan penyumbang yang bekerja dengan repositori ini. Dokumen ini merangkumi persediaan, aliran kerja pembangunan, pengujian dan amalan terbaik.
> 
> **Kemas Kini Terakhir**: 12 Disember 2026 | **Versi Dokumen**: 3.1

## Jadual Kandungan

- [Gambaran Keseluruhan Projek](#project-overview)
- [Struktur Repositori](#repository-structure)
- [Prasyarat](#prerequisites)
- [Perintah Persediaan](#setup-commands)
- [Aliran Kerja Pembangunan](#development-workflow)
- [Arahan Pengujian](#testing-instructions)
- [Garis Panduan Gaya Kod](#code-style-guidelines)
- [Garis Panduan Permintaan Tarik](#pull-request-guidelines)
- [Sistem Terjemahan](#translation-system)
- [Integrasi Foundry Local](#foundry-local-integration)
- [Binaan dan Penggunaan](#build-and-deployment)
- [Isu Lazim dan Penyelesaian Masalah](#common-issues-and-troubleshooting)
- [Sumber Tambahan](#additional-resources)
- [Nota Khusus Projek](#project-specific-notes)
- [Dapatkan Bantuan](#getting-help)

## Gambaran Keseluruhan Projek

EdgeAI for Beginners ialah repositori pendidikan menyeluruh yang mengajar pembangunan Edge AI dengan Small Language Models (SLM). Kursus ini merangkumi asas EdgeAI, penggunaan model, teknik pengoptimuman dan pelaksanaan sedia produksi menggunakan Microsoft Foundry Local serta pelbagai rangka kerja AI.

**Teknologi Utama:**
- Python 3.8+ untuk sampel umum; Python 3.11+ untuk sampel Foundry Local SDK
- .NET C# (AI/Sampel ML)
- JavaScript/Node.js dengan Electron (untuk aplikasi desktop)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Rangka Kerja AI: LangChain, Semantic Kernel, Chainlit
- Pengoptimuman Model: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Jenis Repositori:** Repositori kandungan pendidikan dengan 8 modul dan 10 aplikasi sampel menyeluruh

**Seni Bina:** Laluan pembelajaran berbilang modul dengan sampel praktikal yang menunjukkan corak penggunaan edge AI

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

- **Python 3.11+** - Untuk sampel Foundry Local SDK 2.5.0; contoh lain mungkin mempunyai keperluan tersendiri
- **Node.js 16+** - Untuk aplikasi sampel Electron
- **Git** - Untuk kawalan versi
- **Microsoft Foundry Local** - Untuk menjalankan model AI secara setempat

### Alat yang Disyorkan

- **Visual Studio Code** - Dengan sambungan Python, Jupyter dan Pylance
- **Windows Terminal** - Untuk pengalaman baris perintah yang lebih baik (Pengguna Windows)
- **Docker** - Untuk pembangunan berbekas (pilihan)

### Keperluan Sistem

- **RAM**: Minimum 8GB, 16GB+ disyorkan untuk senario berbilang model
- **Storan**: Ruang kosong 10GB+ untuk model dan kebergantungan
- **OS**: Windows 10/11, macOS 11+ atau Linux (Ubuntu 20.04+)
- **Perkakasan**: CPU dengan sokongan AVX2; GPU (CUDA, Qualcomm NPU) pilihan tetapi disyorkan

### Prasyarat Pengetahuan

- Pemahaman asas tentang pengaturcaraan Python
- Kebiasaan dengan antara muka baris perintah
- Pemahaman tentang konsep/AI/ML (untuk pembangunan sampel)
- Aliran kerja Git dan proses permintaan tarik

## Perintah Persediaan

### Persediaan Repositori

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Persediaan Sampel Python (Sampel Module08 dan Workshop)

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

### Persediaan Sampel Node.js (Sampel 08 - Aplikasi Sembang Windows)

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

### Persediaan Foundry Local

Foundry Local diperlukan untuk menjalankan sampel. Muat turun dan pasang daripada repositori rasmi:

**Pemasangan:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manual**: Muat turun daripada [halaman keluaran](https://github.com/microsoft/Foundry-Local/releases)

**Mula Pantas:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Nota**: Foundry Local memilih varian model terbaik untuk perkakasan anda secara automatik (GPU CUDA, Qualcomm NPU atau CPU).

### Status GA dan Panduan API

- Microsoft mengumumkan Foundry Local tersedia secara umum, tetapi jangan anggap setiap SDK atau alat mempunyai kitar hayat yang sama. Setakat 2026-12-13, pakej Python terkini, `foundry-local-sdk` 2.5.0, diklasifikasikan sebagai Alpha di PyPI; pakej terdahulu 1.2.4 juga diklasifikasikan sebagai Alpha. Gunakan pakej 2.5.0 yang ditetapkan untuk sampel ini, tetapi nyatakan API Python sebagai Alpha sehingga metadata pakej rasmi mengenal pasti keluaran GA.
- CLI Foundry Local ialah Pratonton dalam Microsoft Learn. Keluaran CLI terkini ialah `cli-preview-0.14.0`; nyatakan arahan CLI sebagai Pratonton, bukan GA.
- Contoh awan Azure dalam kursus ini menggunakan API serasi OpenAI Microsoft Foundry Models v1 yang tersedia secara umum. Tetapkan URL asas kepada `<resource-endpoint>/openai/v1/`; jangan tambah parameter bertarikh `api-version` Kursus ini tidak menggunakan `azure-ai-projects`, jadi jangan tambahkannya sebagai kebergantungan yang tidak digunakan.
- Versi minimum klien OpenAI Python dalam persekitaran kursus ialah `3.68.0`. Pastikan had minimum itu selaras merentas fail requirements dan sel pemasangan notebook.

Rujukan status rasmi:

- [Pengumuman GA Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK di PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Rujukan CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Kitar hayat API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK di PyPI](https://pypi.org/project/openai/)

## Aliran Kerja Pembangunan

### Pembangunan Kandungan

Repositori ini terutamanya mengandungi **kandungan pendidikan Markdown**. Apabila membuat perubahan:

1. Edit fail `.md` dalam direktori modul yang sesuai
2. Ikut corak pemformatan sedia ada
3. Pastikan contoh kod tepat dan telah diuji
4. Kemas kini kandungan terjemahan yang berkaitan jika perlu (atau biarkan automasi menguruskannya)

### Pembangunan Aplikasi Sampel

Untuk sampel Python Module08 (sampel 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Untuk sampel Python Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Untuk sampel Electron (sampel 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Pengujian Aplikasi Sampel

Sampel Python tidak mempunyai ujian automatik tetapi boleh disahkan dengan menjalankannya:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Sampel Electron mempunyai infrastruktur ujian:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Arahan Pengujian

### Pengesahan Kandungan

Repositori ini menggunakan aliran kerja terjemahan automatik. Pengujian manual tidak diperlukan untuk terjemahan.

**Pengesahan manual untuk perubahan kandungan:**
1. Semak pemaparan Markdown dengan pratonton `.md` fail
2. Pastikan semua pautan menuju ke sasaran yang sah
3. Uji sebarang cebisan kod yang disertakan dalam dokumentasi
4. Pastikan imej dimuatkan dengan betul

### Pengujian Aplikasi Sampel

**Module08/sampel/08 (aplikasi Electron) mempunyai pengujian menyeluruh:**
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

**Sampel Python hendaklah diuji secara manual:**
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

## Garis Panduan Gaya Kod

### Kandungan Markdown

- Gunakan hierarki tajuk yang konsisten (# untuk tajuk, ## untuk bahagian utama, ### untuk subseksyen)
- Sertakan blok kod dengan penentu bahasa: ```python, ```bash, ```javascript
- Ikut pemformatan sedia ada untuk jadual, senarai dan penegasan
- Pastikan baris mudah dibaca (sasaran ~80-100 aksara, tetapi tidak wajib)
- Gunakan pautan relatif untuk rujukan dalaman

### Gaya Kod Python

- Ikut konvensyen PEP 8
- Gunakan petunjuk jenis apabila sesuai
- Sertakan docstring untuk fungsi dan kelas
- Gunakan nama pemboleh ubah yang bermakna
- Pastikan fungsi mempunyai skop yang jelas dan ringkas

### Gaya Kod JavaScript/dan Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Konvensyen utama:**
- Konfigurasi ESLint disediakan dalam sampel 08
- Prettier untuk pemformatan kod
- Gunakan sintaks ES6+ moden
- Ikut corak sedia ada dalam pangkalan kod

## Garis Panduan Permintaan Tarik

### Aliran Kerja Penyumbang

1. **Fork repositori** dan cipta cawangan baharu daripada `main`
2. **Buat perubahan anda** dengan mengikuti garis panduan gaya kod
3. **Uji dengan teliti** menggunakan arahan pengujian di atas
4. **Buat komit dengan mesej yang jelas** mengikut format conventional commits
5. **Tolak perubahan ke fork anda** dan cipta permintaan tarik
6. **Balas maklum balas** daripada penyelenggara semasa semakan

### Konvensyen Penamaan Cawangan

- `feature/<module>-<description>` - Untuk ciri atau kandungan baharu
- `fix/<module>-<description>` - Untuk pembaikan pepijat
- `docs/<description>` - Untuk penambahbaikan dokumentasi
- `refactor/<description>` - Untuk pemfaktoran semula kod

### Format Mesej Komit

Ikut [Conventional Commits](https://www.conventionalcommits.org/):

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

### Format Tajuk
```
[ModuleXX] Brief description of change
```
atau
```
[Module08/samples/XX] Description for sample changes
```

### Tata Kelakuan

Semua penyumbang mesti mematuhi [Tata Kelakuan Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/). Sila semak [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) sebelum menyumbang.

### Sebelum Menghantar

**Untuk perubahan kandungan:**
- Pratonton semua fail Markdown yang diubah suai
- Sahkan pautan dan imej berfungsi
- Semak kesilapan taip dan tatabahasa

**Untuk perubahan kod sampel (Module08/sampel/08):**
```bash
npm run lint
npm test
```

**Untuk perubahan sampel Python:**
- Uji agar sampel berjaya dijalankan
- Sahkan pengendalian ralat berfungsi
- Semak keserasian dengan Foundry Local

### Proses Semakan

- Perubahan kandungan pendidikan disemak dari segi ketepatan dan kejelasan
- Sampel kod diuji dari segi kefungsian
- Kemas kini terjemahan diurus secara automatik oleh GitHub Actions

## Sistem Terjemahan

**PENTING:** Repositori ini menggunakan terjemahan automatik melalui GitHub Actions.

- Terjemahan berada dalam direktori `/translations/` direktori (50+ bahasa)
- Diautomasikan melalui aliran kerja `co-op-translator.yml` aliran kerja
- **JANGAN edit fail terjemahan secara manual** - fail tersebut akan ditulis ganti
- Edit fail sumber bahasa Inggeris sahaja dalam direktori akar dan modul
- Terjemahan dijana secara automatik apabila dihantar ke cawangan `main` cawangan

## Integrasi Foundry Local

Kebanyakan sampel Module08 memerlukan Microsoft Foundry Local sedang berjalan.

### Pemasangan & Persediaan

**Pasang Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Pasang Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Mulakan Foundry Local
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

### Mengesahkan Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Pemboleh Ubah Persekitaran untuk Sampel

Kebanyakan sampel menggunakan pemboleh ubah persekitaran ini:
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

**Nota**: Foundry Local SDK 2.5.0 menjalankan inferens dalam proses secara lalai. Sampel yang menggunakan HTTP serasi OpenAI mesti memulakan perkhidmatan web pilihan secara jelas dan menggunakan URL yang dilaporkannya. Alias katalog dan varian yang tersedia bergantung pada perkakasan dan boleh berubah dari semasa ke semasa. Pakej Python diklasifikasikan sebagai Alpha; CLI ialah Pratonton.

## Binaan dan Penggunaan

### Penggunaan Kandungan

Repositori ini terutamanya dokumentasi - tiada proses binaan diperlukan untuk kandungan.

### Pembinaan Aplikasi Sampel

**Aplikasi Electron (Module08/sampel/08):**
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

**Sampel Python:**
Tiada proses binaan - sampel dijalankan terus menggunakan penterjemah Python.

## Isu Lazim dan Penyelesaian Masalah

> **Petua**: Semak [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) untuk masalah dan penyelesaian yang diketahui.

### Isu Kritikal (Menghalang)

#### Foundry Local Tidak Berjalan
**Isu:** Sampel gagal dengan ralat sambungan

**Penyelesaian:**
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

### Isu Lazim (Sederhana)

#### Isu Persekitaran Maya Python
**Isu:** Ralat import modul

**Penyelesaian:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Isu Binaan Electron
**Isu:** Kegagalan npm install atau binaan

**Penyelesaian:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Isu Aliran Kerja (Kecil)

#### Konflik Aliran Kerja Terjemahan
**Isu:** Konflik permintaan tarik terjemahan dengan perubahan anda

**Penyelesaian:**
- Edit fail sumber bahasa Inggeris sahaja
- Biarkan aliran kerja terjemahan automatik mengurus terjemahan
- Jika berlaku konflik, gabungkan `main` ke dalam cawangan anda selepas terjemahan digabungkan

#### Kegagalan Muat Turun Model
**Isu:** Foundry Local gagal memuat turun model

**Penyelesaian:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Sumber Tambahan

### Laluan Pembelajaran
- **Laluan Pemula:** Modul 01-02 (7-9 jam)
- **Laluan Pertengahan:** Modul 03-04 (9-11 jam)
- **Laluan Lanjutan:** Modul 05-07 (12-15 jam)
- **Laluan Pakar:** Modul 08 (8-10 jam)
- **Bengkel Amali:** Bahan Workshop (6-8 jam)

### Kandungan Modul Utama
- **Module01:** Asas EdgeAI dan kajian kes dunia sebenar
- **Module02:** Small Language Model (SLM) keluarga dan seni bina
- **Module03:** Strategi penggunaan setempat dan awan
- **Module04:** Pengoptimuman model dengan berbilang rangka kerja (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - operasi pengeluaran
- **Module06:** Ejen AI dan panggilan fungsi
- **Module07:** Pelaksanaan khusus platform
- **Module08:** Kit alat Foundry Local dengan 10 sampel menyeluruh

### Kebergantungan Luaran
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Masa jalan model AI setempat dengan API yang serasi dengan OpenAI
  - [Dokumentasi](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Rangka kerja pengoptimuman
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Kit alat pengoptimuman model
- [OpenVINO](https://docs.openvino.ai/) - Kit alat pengoptimuman Intel

## Nota Khusus Projek

### Aplikasi Contoh Module08

Repositori ini merangkumi 10 aplikasi contoh menyeluruh:

1. **01-REST Chat Quickstart** - Penyepaduan asas OpenAI SDK
2. **02-OpenAI SDK Integration** - Ciri lanjutan SDK
3. **03-Model Discovery & Benchmarking** - Alat perbandingan model
4. **04-Chainlit RAG Application** - Penjanaan diperkukuh pengambilan
5. **05-Multi-Agent Orchestration** - Penyelarasan asas ejen
6. **06-Models-as-Tools Router** - Penghalaan model pintar
7. **07-Direct API Client** - Penyepaduan API peringkat rendah
8. **08-Windows 11 Chat App** - Aplikasi desktop Electron natif
9. **09-Advanced Multi-Agent System** - Penyelarasan ejen yang kompleks
10. **10-Foundry Tools Framework** - LangChain/Penyepaduan Semantic Kernel

### Aplikasi Contoh Bengkel

Bengkel ini merangkumi 6 sesi berperingkat dengan pelaksanaan praktikal:

1. **Sesi 01** - Permulaan sembang dengan penyepaduan Foundry Local
2. **Sesi 02** - Saluran paip RAG dan penilaian dengan RAGAS
3. **Sesi 03** - Penanda aras model sumber terbuka
4. **Sesi 04** - Perbandingan dan pemilihan model
5. **Sesi 05** - Sistem penyelarasan berbilang ejen
6. **Sesi 06** - Penghalaan model dan pengurusan saluran paip

Setiap sampel menunjukkan aspek pembangunan AI edge yang berbeza dengan Foundry Local.

### Pertimbangan Prestasi

- SLM dioptimumkan untuk pelaksanaan edge (RAM 2-16GB)
- Inferens setempat memberikan masa respons 50-500ms
- Teknik pengkuantuman mengurangkan saiz sebanyak 75% sambil mengekalkan 85% prestasi
- Keupayaan perbualan masa nyata dengan model setempat

### Keselamatan dan Privasi

- Semua pemprosesan berlaku secara setempat - tiada data dihantar ke awan
- Sesuai untuk aplikasi yang sensitif terhadap privasi (penjagaan kesihatan, kewangan)
- Memenuhi keperluan kedaulatan data
- Foundry Local berjalan sepenuhnya pada perkakasan setempat

## Mendapatkan Bantuan

### Dokumentasi

- **README Utama**: [README.md](README.md) - Gambaran keseluruhan repositori dan laluan pembelajaran
- **Panduan Pembelajaran**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Sumber pembelajaran dan garis masa
- **Sokongan**: [SUPPORT.md](SUPPORT.md) - Cara mendapatkan bantuan
- **Keselamatan**: [SECURITY.md](SECURITY.md) - Melaporkan isu keselamatan

### Sokongan Komuniti

- **Isu GitHub**: [Laporkan pepijat atau minta ciri baharu](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Perbincangan GitHub**: [Ajukan soalan dan kongsi idea](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Isu Foundry Local**: [Isu teknikal dengan Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Hubungi

- **Penyelenggara**: Lihat [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Isu Keselamatan**: Ikuti pendedahan yang bertanggungjawab dalam [SECURITY.md](SECURITY.md)
- **Sokongan Microsoft**: Untuk sokongan perusahaan, hubungi khidmat pelanggan Microsoft

### Sumber Tambahan

- **Microsoft Learn**: [Laluan Pembelajaran AI dan Pembelajaran Mesin](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Dokumentasi Foundry Local**: [Dokumentasi Rasmi](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Sampel Komuniti**: Semak [Perbincangan GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) untuk sumbangan komuniti

---

**Repositori pendidikan ini berfokus pada pengajaran pembangunan AI Edge. Corak sumbangan utama ialah menambah baik kandungan pendidikan dan menambah/baik aplikasi contoh yang menunjukkan konsep AI Edge.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->