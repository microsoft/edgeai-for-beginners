# EdgeAI untuk Pemula 


![Gambar sampul kursus](../../translated_images/id/cover.eb18d1b9605d754b.webp)

[![Kontributor GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![Masalah GitHub](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![Permintaan pull GitHub](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Kami menyambut PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Fork GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Ikuti langkah-langkah berikut untuk mulai menggunakan sumber daya ini:

1. **Fork repositori**: Klik [![Fork GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Klon repositori**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Bergabunglah dengan Discord Azure AI Foundry dan temui para ahli serta sesama pengembang**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Dukungan Multibahasa

#### Terjemahan dikelola dengan [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arab](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgaria](../bg/README.md) | [Burma (Myanmar)](../my/README.md) | [Tionghoa (Sederhana)](../zh-CN/README.md) | [Tionghoa (Tradisional, Hong Kong)](../zh-HK/README.md) | [Tionghoa (Tradisional, Makau)](../zh-MO/README.md) | [Tionghoa (Tradisional, Taiwan)](../zh-TW/README.md) | [Kroasia](../hr/README.md) | [Ceko](../cs/README.md) | [Denmark](../da/README.md) | [Belanda](../nl/README.md) | [Estonia](../et/README.md) | [Finlandia](../fi/README.md) | [Prancis](../fr/README.md) | [Jerman](../de/README.md) | [Yunani](../el/README.md) | [Ibrani](../he/README.md) | [Hindi](../hi/README.md) | [Hungaria](../hu/README.md) | [Indonesia](./README.md) | [Italia](../it/README.md) | [Jepang](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korea](../ko/README.md) | [Lituania](../lt/README.md) | [Melayu](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Pidgin Nigeria](../pcm/README.md) | [Norwegia](../no/README.md) | [Persia (Farsi)](../fa/README.md) | [Polandia](../pl/README.md) | [Portugis (Brasil)](../pt-BR/README.md) | [Portugis (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumania](../ro/README.md) | [Rusia](../ru/README.md) | [Serbia (Sirilik)](../sr/README.md) | [Slovakia](../sk/README.md) | [Slovenia](../sl/README.md) | [Spanyol](../es/README.md) | [Swahili](../sw/README.md) | [Swedia](../sv/README.md) | [Tagalog (Filipina)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turki](../tr/README.md) | [Ukraina](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnam](../vi/README.md)

> **Lebih suka mengklon secara lokal??**
>
> Repositori ini mencakup terjemahan dalam lebih dari 50 bahasa, sehingga ukuran unduhannya bertambah secara signifikan. Untuk mengklon tanpa terjemahan, gunakan sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Cara ini menyediakan semua yang Anda perlukan untuk menyelesaikan kursus dengan unduhan yang jauh lebih cepat.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Jika Anda menginginkan dukungan untuk bahasa terjemahan tambahan, daftarnya tercantum [di sini](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Pendahuluan

Selamat datang di **EdgeAI untuk Pemula** – perjalanan komprehensif Anda menjelajahi dunia transformatif Kecerdasan Buatan Edge. Kursus ini menjembatani kesenjangan antara kemampuan AI yang canggih dan penerapan praktis di dunia nyata pada perangkat edge, sehingga Anda dapat memanfaatkan potensi AI langsung di tempat data dihasilkan dan keputusan perlu dibuat.

### Yang Akan Anda Kuasai

Kursus ini membawa Anda dari konsep dasar hingga implementasi siap produksi, yang mencakup:
- **Model Bahasa Kecil (SLM)** yang dioptimalkan untuk penerapan edge
- **Optimisasi yang mempertimbangkan perangkat keras** di berbagai platform
- **Inferensi waktu nyata** dengan kemampuan yang menjaga privasi
- **Penerapan produksi** strategi untuk aplikasi perusahaan

### Alasan EdgeAI Penting

AI edge mewakili perubahan paradigma yang mengatasi berbagai tantangan penting masa kini:
- **Privasi & Keamanan**: Proses data sensitif secara lokal tanpa mengeksposnya ke cloud
- **Performa Waktu Nyata**: Hilangkan latensi jaringan untuk aplikasi yang sensitif terhadap waktu
- **Efisiensi Biaya**: Kurangi penggunaan bandwidth dan biaya komputasi cloud
- **Operasi yang Tangguh**: Pertahankan fungsionalitas saat jaringan mengalami gangguan
- **Kepatuhan terhadap Peraturan**: Penuhi persyaratan kedaulatan data

### AI edge

AI edge adalah menjalankan algoritme AI dan model bahasa secara lokal pada perangkat keras, dekat dengan tempat data dihasilkan, tanpa mengandalkan sumber daya cloud untuk inferensi. AI edge mengurangi latensi, meningkatkan privasi, dan memungkinkan pengambilan keputusan waktu nyata.

### Prinsip Inti:
- **Inferensi di perangkat**: Model AI dijalankan pada perangkat edge (ponsel, router, mikrokontroler, PC industri)
- **Kemampuan offline**: Berfungsi tanpa koneksi internet yang terus-menerus
- **Latensi rendah**: Respons langsung yang cocok untuk sistem waktu nyata
- **Kedaulatan data**: Menjaga data sensitif tetap lokal, sehingga meningkatkan keamanan dan kepatuhan

### Model Bahasa Kecil (SLM)

SLM seperti Phi-4, Mistral-7B, dan Gemma adalah versi LLM yang lebih besar dan telah dioptimalkan—dilatih atau didistilasi untuk:
- **Jejak penggunaan memori yang lebih kecil**: Penggunaan memori perangkat edge yang terbatas secara efisien
- **Kebutuhan komputasi yang lebih rendah**: Dioptimalkan untuk performa CPU dan GPU edge
- **Waktu mulai yang lebih cepat**: Inisialisasi cepat untuk aplikasi yang responsif

SLM membuka kemampuan NLP yang canggih sekaligus memenuhi keterbatasan:
- **Sistem tertanam**: Perangkat IoT dan pengendali industri
- **Perangkat seluler**: Ponsel pintar dan tablet dengan kemampuan offline
- **Perangkat IoT**: Sensor dan perangkat pintar dengan sumber daya terbatas
- **Server edge**: Unit pemrosesan lokal dengan sumber daya GPU terbatas
- **Komputer Pribadi**: Skenario penerapan desktop dan laptop

## Modul Kursus & Navigasi

| Modul | Topik | Area Fokus | Konten Utama | Tingkat | Durasi |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Pengantar EdgeAI](./introduction.md) | Dasar & Konteks | Ikhtisar EdgeAI • Aplikasi Industri • Pengantar SLM • Tujuan Pembelajaran | Pemula | 1–2 jam |
| [📚 01](../../Module01) | [Dasar-Dasar EdgeAI](./Module01/README.md) | Perbandingan AI cloud dan edge | Dasar-Dasar EdgeAI • Studi Kasus Dunia Nyata • Panduan Implementasi • Penerapan Edge | Pemula | 3–4 jam |
| [🧠 02](../../Module02) | [Dasar-Dasar Model SLM](./Module02/README.md) | Keluarga model & arsitektur | Keluarga Phi • Keluarga Qwen • Keluarga Gemma • BitNET • μModel • Phi-Silica | Pemula | 4–5 jam |
| [🚀 03](../../Module03) | [Praktik Penerapan SLM](./Module03/README.md) | Penerapan lokal & cloud | Pembelajaran Lanjutan • Lingkungan Lokal • Penerapan Cloud | Menengah | 4–5 jam |
| [⚙️ 04](../../Module04) | [Perangkat Optimisasi Model](./Module04/README.md) | Optimisasi lintas platform | Pengantar • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Sintesis Alur Kerja | Menengah | 5–6 jam |
| [🔧 05](../../Module05) | [Operasi Produksi SLM](./Module05/README.md) | Operasi produksi | Pengantar SLMOps • Distilasi Model • Penyetelan Halus • Penerapan Produksi | Lanjutan | 5–6 jam |
| [🤖 06](../../Module06) | [Agen AI & Pemanggilan Fungsi](./Module06/README.md) | Kerangka kerja agen & MCP | Pengantar Agen • Pemanggilan Fungsi • Protokol Konteks Model | Lanjutan | 4–5 jam |
| [💻 07](../../Module07) | [Implementasi Platform](./Module07/README.md) | Contoh lintas platform | AI Toolkit • Foundry Local • Pengembangan Windows | Lanjutan | 3–4 jam |
| [🏭 08](../../Module08) | [Toolkit Foundry Local](./Module08/README.md) | Contoh siap produksi | Aplikasi contoh (lihat detail di bawah) | Ahli | Bervariasi; lihat perkiraan durasi di bagian terkait |

### 🏭 **Modul 08: Aplikasi Contoh**

- [01: Mulai Cepat REST Chat](./Module08/samples/01/README.md)
- [02: Integrasi OpenAI SDK](./Module08/samples/02/README.md)
- [03: Penemuan & Tolok Ukur Model](./Module08/samples/03/README.md)
- [04: Aplikasi RAG Chainlit](./Module08/samples/04/README.md)
- [05: Orkestrasi Multi-Agen](./Module08/samples/05/README.md)
- [06: Perute Model sebagai Alat](./Module08/samples/06/README.md)
- [07: Klien API Langsung](./Module08/samples/07/README.md)
- [08: Aplikasi Chat Windows 11](./Module08/samples/08/README.md)
- [09: Sistem Multi-Agen Lanjutan](./Module08/samples/09/README.md)
- [10: Kerangka Kerja Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **Lokakarya: Jalur Pembelajaran Praktik Langsung**

Materi lokakarya praktik langsung yang komprehensif dengan implementasi siap produksi:

- **[Panduan Lokakarya](./Workshop/Readme.md)** - Tujuan pembelajaran, hasil, dan navigasi sumber daya yang lengkap
- **Contoh Python** (6 sesi) - Diperbarui dengan praktik terbaik, penanganan kesalahan, dan dokumentasi komprehensif
- **Notebook Jupyter** (8 interaktif) - Tutorial langkah demi langkah dengan tolok ukur dan pemantauan performa
- **Panduan Sesi** - Panduan Markdown terperinci untuk setiap sesi lokakarya
- **Alat Validasi** - Skrip untuk memverifikasi kualitas kode dan menjalankan pengujian dasar

**Yang Akan Anda Bangun:**
- Aplikasi chat AI lokal dengan dukungan streaming
- Pipeline RAG dengan evaluasi kualitas (RAGAS)
- Alat tolok ukur dan perbandingan multi-model
- Sistem orkestrasi multi-agen
- Perutean model cerdas dengan pemilihan berdasarkan tugas

### 🎙️ **Lokakarya Agentic Praktik Langsung - Studio Podcast AI**

Bangun pipeline produksi podcast bertenaga AI dari awal! Lokakarya imersif ini mengajarkan Anda membuat sistem multi-agen lengkap yang mengubah ide menjadi episode podcast profesional.

**[🎬 Mulai Lokakarya Studio Podcast AI](./WorkshopForAgentic/README.md)**

**Misi Anda**: Luncurkan "Future Bytes" — podcast teknologi yang sepenuhnya didukung oleh agen AI yang Anda bangun sendiri. Tanpa ketergantungan pada cloud, tanpa biaya API — semuanya berjalan secara lokal di komputer Anda.

**Keistimewaannya:**
- **🤖 Orkestrasi Multi-Agen Sesungguhnya** - Bangun agen AI khusus untuk melakukan riset, menulis, dan memproduksi audio
- **🎯 Pipeline Produksi Lengkap** - Dari pemilihan topik hingga keluaran audio podcast final
- **💻 Penerapan 100% Lokal** - Menggunakan Ollama dan model lokal (Qwen-3-8B) untuk privasi dan kendali penuh
- **🎤 Integrasi Text-to-Speech** - Ubah naskah menjadi percakapan multi-pembicara yang terdengar alami
- **✋ Alur Kerja dengan Keterlibatan Manusia** - Gerbang persetujuan memastikan kualitas sekaligus mempertahankan otomatisasi

**Perjalanan Belajar Tiga Babak:**

| Babak | Fokus | Keterampilan Utama | Durasi |
|-----|-------|------------|----------|
| **[Babak 1: Berkenalan dengan Asisten AI Anda](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Bangun agen AI pertama Anda | Integrasi alat • Penelusuran web • Pemecahan masalah • Penalaran agentik | 2–3 jam |
| **[Babak 2: Rakit Tim Produksi Anda](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Orkestrasi beberapa agen | Koordinasi tim • Alur kerja persetujuan • Antarmuka DevUI • Pengawasan manusia | 3–4 jam |
| **[Babak 3: Hidupkan Podcast Anda](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Hasilkan audio podcast | Text-to-speech • Sintesis multi-pembicara • Audio berdurasi panjang • Otomatisasi penuh | 2–3 jam |

**Teknologi yang Digunakan:**
- **Microsoft Agent Framework** - Orkestrasi dan koordinasi multi-agen
- **Ollama** - Runtime model AI lokal (tidak memerlukan cloud)
- **Qwen-3-8B** - Model bahasa sumber terbuka yang dioptimalkan untuk tugas agentik
- **API Text-to-Speech** - Sintesis suara alami untuk pembuatan podcast

**Dukungan Perangkat Keras:**
- ✅ **Mode CPU** - Berfungsi di komputer modern apa pun (Disarankan RAM 8 GB atau lebih)
- 🚀 **Akselerasi GPU** - Inferensi jauh lebih cepat dengan GPU NVIDIA/dan AMD
- ⚡ **Dukungan NPU** - Akselerasi unit pemrosesan neural generasi berikutnya

**Cocok untuk:**
- Pengembang yang mempelajari sistem AI multi-agen
- Siapa pun yang tertarik dengan otomatisasi dan alur kerja AI
- Kreator konten yang mengeksplorasi produksi berbantuan AI
- Mahasiswa yang mempelajari pola orkestrasi AI praktis

**Mulai Membangun**: [🎙️ Lokakarya Studio Podcast AI →](./WorkshopForAgentic/README.md)

### 📊 **Ringkasan Jalur Pembelajaran**
- **Jalur Pemula**: Modul 01–02, mencakup dasar-dasar Edge AI dan keluarga model SLM
- **Jalur Menengah**: Modul 03–04, mencakup deployment lokal dan cloud serta optimisasi model
- **Jalur Lanjutan**: Modul 05–07, mencakup SLMOps, agen AI, dan implementasi platform
- **Jalur Ahli**: Modul 08, dengan sepuluh sampel Foundry Local

## Yang Akan Anda Bangun

### 🎯 Kompetensi Inti
- **Arsitektur Edge AI**: Rancang sistem AI yang mengutamakan pemrosesan lokal dengan integrasi cloud
- **Optimisasi Model**: Kuantisasi dan kompresi model untuk deployment edge, lalu ukur kualitas dan kinerjanya pada perangkat target
- **Deployment Multi-Platform**: Sistem hibrida Windows, seluler, tertanam, dan cloud-edge
- **Operasi Produksi**: Memantau, menskalakan, dan memelihara AI edge di lingkungan produksi

### 🏗️ Proyek Praktis
- **Aplikasi Chat Foundry Local**: Aplikasi native Windows 11 dengan penggantian model
- **Sistem Multi-Agen**: Koordinator dengan agen spesialis untuk alur kerja yang kompleks  
- **Aplikasi RAG**: Pemrosesan dokumen lokal dengan penelusuran vektor
- **Router Model**: Pemilihan model yang cerdas berdasarkan analisis tugas
- **Kerangka Kerja API**: Klien siap produksi dengan streaming dan pemantauan kesehatan
- **Alat Lintas Platform**: LangChain/Pola integrasi Semantic Kernel

### 🏢 Penerapan Industri
**Manufaktur** • **Layanan Kesehatan** • **Kendaraan Otonom** • **Kota Cerdas** • **Aplikasi Seluler**

## Mulai Cepat

**Jalur Pembelajaran yang Disarankan** (waktu bergantung pada modul, sampel, dan latihan yang Anda pilih):

0. **📖 Pendahuluan** ([Introduction.md](./introduction.md)): Dasar EdgeAI + konteks industri + kerangka pembelajaran
1. **📚 Fondasi** (Modul 01–02): Konsep EdgeAI + keluarga model SLM
2. **⚙️ Optimisasi** (Modul 03–04): Deployment + kerangka kerja kuantisasi  
3. **🚀 Produksi** (Modul 05–06): SLMOps + agen AI + pemanggilan fungsi
4. **💻 Implementasi** (Modul 07–08): Sampel platform + perangkat Foundry Local

Setiap modul mencakup teori, latihan praktik, dan sampel kode siap produksi.

## Dampak Karier

**Peran Teknis**: Arsitek Solusi EdgeAI • Insinyur ML (Edge) • Pengembang AI IoT • Pengembang AI Seluler

**Sektor Industri**: Manufaktur 4.0 • Teknologi Layanan Kesehatan • Sistem Otonom • FinTech • Elektronik Konsumen

**Proyek Portofolio**: Sistem multi-agen • Aplikasi RAG siap produksi • Deployment lintas platform • Optimisasi kinerja

## Struktur Repositori

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## Sorotan Kursus

✅ **Pembelajaran Bertahap**: Teori → Praktik → Deployment produksi  
✅ **Studi Kasus Nyata**: Microsoft, Japan Airlines, implementasi perusahaan  
✅ **Sampel Praktik**: 10 sampel Foundry Local, 6 sesi Python lokakarya, dan 8 notebook
✅ **Fokus pada Kinerja**: Ukur kualitas model, latensi, dan penggunaan sumber daya pada perangkat target Anda
✅ **Multi-Platform**: Windows, seluler, tertanam, hibrida cloud-edge  
✅ **Siap Produksi**: Kerangka kerja pemantauan, penskalaan, keamanan, dan kepatuhan

📖 **[Panduan Belajar Tersedia](STUDY_GUIDE.md)**: Jalur pembelajaran terstruktur dan alat penilaian mandiri; pilih aktivitas sesuai waktu yang tersedia.

---

**EdgeAI adalah masa depan deployment AI**: mengutamakan pemrosesan lokal, menjaga privasi, dan efisien. Kuasai keterampilan ini untuk membangun generasi berikutnya aplikasi cerdas.

## Kursus Lainnya

Tim kami membuat kursus lainnya! Lihat:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j untuk Pemula](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js untuk Pemula](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain untuk Pemula](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agen
[![AZD untuk Pemula](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI untuk Pemula](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP untuk Pemula](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agen AI untuk Pemula](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seri AI Generatif
[![AI Generatif untuk Pemula](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Pembelajaran Inti
[![ML untuk Pemula](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Ilmu Data untuk Pemula](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI untuk Pemula](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Keamanan Siber untuk Pemula](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Pengembangan Web untuk Pemula](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT untuk Pemula](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Pengembangan XR untuk Pemula](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seri Copilot
[![Copilot untuk Pemrograman Berpasangan dengan AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot untuk C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Petualangan Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Mendapatkan Bantuan

Jika Anda mengalami kendala atau memiliki pertanyaan tentang pembuatan aplikasi AI, bergabunglah di:

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Jika Anda memiliki masukan produk atau menemukan kesalahan saat membangun, kunjungi:

[![Forum Developer Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->