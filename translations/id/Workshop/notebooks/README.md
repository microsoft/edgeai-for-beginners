# Buku Catatan Lokakarya

> **Buku Catatan Jupyter Interaktif untuk Pembelajaran Praktis Edge AI**
>
> Tutorial mandiri bertahap yang berkembang dari penyelesaian obrolan dasar hingga sistem multiagen tingkat lanjut menggunakan Microsoft Foundry Local dan Small Language Models.

---

## 📖 Pendahuluan

Selamat datang di koleksi **Buku Catatan Lokakarya EdgeAI untuk Pemula** . Buku catatan Jupyter interaktif ini memberikan pengalaman belajar praktis yang memungkinkan Anda menulis, menjalankan, dan bereksperimen dengan kode Edge AI secara langsung.

### Mengapa Buku Catatan Jupyter?

Tidak seperti tutorial tradisional, buku catatan ini menawarkan:

- **Pembelajaran Interaktif**: Jalankan sel kode dan lihat hasilnya secara langsung
- **Eksperimen**: Ubah parameter dan amati perubahan secara langsung
- **Dokumentasi**: Penjelasan sebaris dan sel Markdown memandu Anda memahami konsep
- **Reprodusibilitas**: Contoh lengkap yang berfungsi untuk dijadikan referensi dan digunakan kembali
- **Visualisasi**: Lihat metrik performa, embedding, dan hasil secara sebaris

### Apa yang Membuat Buku Catatan Ini Istimewa?

Setiap buku catatan dirancang mengikuti praktik terbaik **siap produksi**:

✅ **Penanganan Kesalahan Komprehensif** - Degradasi yang terkendali dan pesan kesalahan yang informatif  
✅ **Petunjuk Tipe & Dokumentasi** - Signature fungsi dan docstring yang jelas  
✅ **Pemantauan Performa** - Pelacakan penggunaan token dan pengukuran latensi  
✅ **Desain Modular** - Pola yang dapat digunakan kembali dan disesuaikan dengan proyek Anda  
✅ **Kompleksitas Bertahap** - Dibangun secara sistematis berdasarkan sesi sebelumnya

---

## 🎯 Tujuan Pembelajaran

### Keterampilan Inti yang Akan Anda Kembangkan

Dengan mempelajari buku catatan ini, Anda akan menguasai:

1. **Pengelolaan Layanan AI Lokal**
   - Mengonfigurasi dan mengelola layanan Microsoft Foundry Local
   - Memilih dan memuat model yang sesuai untuk perangkat keras Anda
   - Memantau penggunaan sumber daya dan mengoptimalkan performa
   - Menangani penemuan layanan dan pemeriksaan kesehatan

2. **Pengembangan Aplikasi AI**
   - Mengimplementasikan penyelesaian obrolan yang kompatibel dengan OpenAI secara lokal
   - Membangun antarmuka streaming untuk pengalaman pengguna yang lebih baik
   - Merancang prompt yang efektif untuk Small Language Models
   - Mengintegrasikan model lokal ke dalam aplikasi

3. **Retrieval Augmented Generation (RAG)**
   - Membuat pencarian semantik dengan embedding vektor
   - Mendasarkan respons LLM pada dokumen khusus domain
   - Mengevaluasi kualitas RAG dengan metrik RAGAS
   - Meningkatkan skala dari prototipe hingga produksi

4. **Optimasi Performa**
   - Membandingkan beberapa model secara sistematis
   - Mengukur latensi, throughput, dan waktu token pertama
   - Membandingkan Small Language Models dengan Large Language Models
   - Memilih model optimal berdasarkan performa/pertukaran kualitas

5. **Orkestrasi Multiagen**
   - Merancang agen khusus untuk tugas yang berbeda
   - Mengimplementasikan memori agen dan pengelolaan konteks
   - Mengkoordinasikan beberapa agen dalam alur kerja yang kompleks
   - Membangun pola koordinator untuk kolaborasi agen

6. **Perutean Model Cerdas**
   - Mengimplementasikan deteksi intent dan pencocokan pola
   - Merutekan kueri secara otomatis ke model yang sesuai
   - Membangun pipeline multi-langkah (rencanakan → jalankan → sempurnakan)
   - Merancang arsitektur model-sebagai-alat yang skalabel

---

## 🎓 Hasil Pembelajaran

### Yang Akan Anda Bangun

| Buku catatan | Hasil | Keterampilan yang Ditunjukkan | Tingkat Kesulitan |
|----------|-------------|---------------------|------------|
| **Sesi 01** | Aplikasi obrolan dengan streaming | Penyiapan layanan, penyelesaian dasar, UX streaming | ⭐ Pemula |
| **Sesi 02 (RAG)** | Pipeline RAG dengan evaluasi | Embedding, pencarian semantik, metrik kualitas | ⭐⭐ Menengah |
| **Sesi 02 (Evaluasi)** | Evaluator kualitas RAG | Metrik RAGAS, evaluasi sistematis | ⭐⭐ Menengah |
| **Sesi 03** | Benchmark multi-model | Pengukuran performa, perbandingan model | ⭐⭐ Menengah |
| **Sesi 04** | Pembanding SLM vs LLM | Analisis pertukaran, strategi optimasi | ⭐⭐⭐ Lanjutan |
| **Sesi 05** | Orkestrator multiagen | Desain agen, memori, koordinasi | ⭐⭐⭐ Lanjutan |
| **Sesi 06 (Router)** | Sistem perutean cerdas | Deteksi intent, pemilihan model | ⭐⭐⭐ Lanjutan |
| **Sesi 06 (Pipeline)** | Pipeline multi-langkah | Rencanakan/jalankan/sempurnakan alur kerja | ⭐⭐⭐ Lanjutan |

### Perkembangan Kompetensi

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Jadwal Lokakarya

### 🚀 Lokakarya Setengah Hari (3,5 jam)

**Cocok untuk: Sesi pelatihan tim, hackathon, lokakarya konferensi**

| Waktu | Durasi | Sesi | Topik | Aktivitas |
|------|----------|---------|--------|------------|
| **0:00** | 30 menit | Penyiapan & Pengantar | Penyiapan lingkungan, instalasi Foundry Local | Instal dependensi, verifikasi penyiapan |
| **0:30** | 30 menit | Sesi 01 | Penyelesaian obrolan dasar, streaming | Jalankan buku catatan, ubah prompt |
| **1:00** | 45 menit | Sesi 02 | Pipeline RAG, embedding, evaluasi | Bangun sistem RAG, uji kueri |
| **1:45** | 15 menit | Istirahat | ☕ Kopi & tanya jawab | — |
| **2:00** | 30 menit | Sesi 03 | Benchmark multi-model | Bandingkan 3+ model |
| **2:30** | 30 menit | Sesi 04 | Pertukaran SLM vs LLM | Analisis performa/kualitas |
| **3:00** | 30 menit | Sesi 05-06 | Sistem multiagen & perutean | Jelajahi pola tingkat lanjut |

**Hasil**: Peserta akan pulang dengan 6 aplikasi Edge AI yang berfungsi dan pola kode siap produksi.

---

### 🎓 Lokakarya Sehari Penuh (6 jam)

**Cocok untuk: Pelatihan mendalam, bootcamp, mata kuliah universitas**

| Waktu | Durasi | Sesi | Topik | Aktivitas |
|------|----------|---------|--------|------------|
| **0:00** | 45 menit | Penyiapan & Teori | Penyiapan lingkungan, dasar-dasar Edge AI | Instal, verifikasi, bahas kasus penggunaan |
| **0:45** | 45 menit | Sesi 01 | Pendalaman penyelesaian obrolan | Implementasikan obrolan dasar & streaming |
| **1:30** | 30 menit | Istirahat | ☕ Kopi & berjejaring | — |
| **2:00** | 60 menit | Sesi 02 (Keduanya) | Pipeline RAG + evaluasi RAGAS | Bangun sistem RAG lengkap |
| **3:00** | 30 menit | Lab Praktik 1 | RAG khusus untuk domain Anda | Terapkan pada dokumen Anda sendiri |
| **3:30** | 30 menit | Makan siang | 🍽️ | — |
| **4:00** | 45 menit | Sesi 03 | Metodologi benchmarking | Perbandingan model sistematis |
| **4:45** | 45 menit | Sesi 04 | Strategi optimasi | Analisis SLM vs LLM |
| **5:30** | 60 menit | Sesi 05-06 | Orkestrasi tingkat lanjut | Sistem multiagen, perutean |
| **6:30** | 30 menit | Lab Praktik 2 | Bangun sistem agen khusus | Rancang orkestrator Anda sendiri |

**Hasil**: Pemahaman mendalam tentang pola Edge AI ditambah 2 proyek khusus.

---

### 📚 Pembelajaran Mandiri (2 minggu)

**Cocok untuk: Pelajar individual, kursus daring, belajar mandiri**

#### Minggu 1: Dasar-Dasar (6 jam)

| Hari | Fokus | Durasi | Buku Catatan | Pekerjaan Rumah |
|-----|-------|----------|-----------|----------|
| **Sen** | Penyiapan & Dasar-Dasar | 1,5 jam | Sesi 01 | Ubah prompt, uji streaming |
| **Rab** | Dasar-Dasar RAG | 2 jam | Sesi 02 (keduanya) | Tambahkan dokumen Anda sendiri |
| **Jum** | Benchmarking | 1,5 jam | Sesi 03 | Bandingkan model tambahan |
| **Sab** | Tinjauan & Latihan | 1 jam | Seluruh Minggu 1 | Selesaikan latihan, lakukan debugging |

#### Minggu 2: Lanjutan (5 jam)

| Hari | Fokus | Durasi | Buku Catatan | Pekerjaan Rumah |
|-----|-------|----------|-----------|----------|
| **Sen** | Optimasi | 1,5 jam | Sesi 04 | Dokumentasikan pertukaran |
| **Rab** | Sistem Multiagen | 2 jam | Sesi 05 | Rancang agen khusus |
| **Jum** | Perutean Cerdas | 1,5 jam | Sesi 06 (keduanya) | Bangun logika perutean |
| **Sab** | Proyek Akhir | 2 jam | Integrasi | Gabungkan beberapa pola |

**Hasil**: Penguasaan pola Edge AI ditambah proyek portofolio.

---

## 📔 Deskripsi Buku Catatan

### 📘 Sesi 01: Inisialisasi Obrolan
**File**: `session01_chat_bootstrap.ipynb`  
**Durasi**: 20-30 menit  
**Prasyarat**: Tidak ada  
**Tingkat Kesulitan**: ⭐ Pemula

**Yang Akan Anda Pelajari**:
- Instal dan konfigurasi Foundry Local Python SDK
- Gunakan `FoundryLocalManager` untuk penemuan layanan otomatis
- Implementasikan penyelesaian obrolan dasar dengan API yang kompatibel dengan OpenAI
- Bangun respons streaming untuk pengalaman pengguna yang lebih baik
- Tangani kesalahan dan ketidaktersediaan layanan dengan baik

**Konsep Utama**: Pengelolaan layanan, penyelesaian obrolan, streaming, penanganan kesalahan

**Yang Akan Anda Bangun**: Aplikasi obrolan interaktif dengan dukungan streaming

---

### 📗 Sesi 02: Pipeline RAG
**File**: `session02_rag_pipeline.ipynb`  
**Durasi**: 30-45 menit  
**Prasyarat**: Sesi 01  
**Tingkat Kesulitan**: ⭐⭐ Menengah

**Yang Akan Anda Pelajari**:
- Implementasikan Retrieval Augmented Generation (RAG) pola
- Buat embedding vektor dengan sentence-transformers
- Bangun pencarian semantik dengan kemiripan kosinus
- Mendasarkan respons LLM pada dokumen domain
- Tangani dependensi opsional dengan penjaga impor

**Konsep Utama**: Arsitektur RAG, embedding, pencarian semantik, kemiripan vektor

**Yang Akan Anda Bangun**: Sistem tanya jawab berbasis dokumen

---

### 📗 Sesi 02: Evaluasi RAG dengan RAGAS
**File**: `session02_rag_eval_ragas.ipynb`  
**Durasi**: 30-45 menit  
**Prasyarat**: Pipeline RAG Sesi 02  
**Tingkat Kesulitan**: ⭐⭐ Menengah

**Yang Akan Anda Pelajari**:
- Evaluasi kualitas RAG dengan metrik standar industri
- Ukur relevansi konteks, relevansi jawaban, dan kesetiaan
- Gunakan kerangka kerja RAGAS untuk evaluasi sistematis
- Identifikasi dan atasi masalah kualitas RAG
- Bangun set data evaluasi untuk domain Anda

**Konsep Utama**: Evaluasi RAG, metrik RAGAS, pengukuran kualitas, pengujian sistematis

**Yang Akan Anda Bangun**: Kerangka kerja evaluasi kualitas RAG

---

### 📙 Sesi 03: Benchmark Model OSS
**File**: `session03_benchmark_oss_models.ipynb`  
**Durasi**: 30-45 menit  
**Prasyarat**: Sesi 01  
**Tingkat Kesulitan**: ⭐⭐ Menengah

**Yang Akan Anda Pelajari**:
- Lakukan benchmark beberapa model secara sistematis
- Ukur latensi, throughput, dan waktu token pertama
- Terapkan degradasi terkendali saat model gagal
- Bandingkan performa antar-keluarga model
- Visualisasikan dan analisis hasil benchmark

**Konsep Utama**: Benchmarking performa, pengukuran latensi, perbandingan model, analisis statistik

**Yang Akan Anda Bangun**: Rangkaian benchmark multi-model

---

### 📙 Sesi 04: Perbandingan Model (SLM vs LLM)
**File**: `session04_model_compare.ipynb`  
**Durasi**: 30-45 menit  
**Prasyarat**: Sesi 01, 03  
**Tingkat Kesulitan**: ⭐⭐⭐ Lanjutan

**Yang Akan Anda Pelajari**:
- Bandingkan Small Language Models dengan Large Language Models
- Analisis pertukaran antara performa dan kualitas
- Ukur metrik kesesuaian untuk edge
- Pilih model optimal sesuai batasan penerapan
- Dokumentasikan kriteria keputusan pemilihan model

**Konsep Utama**: Pemilihan model, analisis pertukaran, strategi optimasi, perencanaan penerapan

**Yang Akan Anda Bangun**: Kerangka kerja perbandingan SLM vs LLM

---

### 📕 Sesi 05: Orkestrator Multiagen
**File**: `session05_agents_orchestrator.ipynb`  
**Durasi**: 45-60 menit  
**Prasyarat**: Sesi 01-02  
**Tingkat Kesulitan**: ⭐⭐⭐ Lanjutan

**Yang Akan Anda Pelajari**:
- Merancang agen khusus untuk tugas yang berbeda
- Mengimplementasikan memori agen dan pengelolaan konteks
- Membangun pola koordinator untuk kolaborasi agen
- Menangani komunikasi dan serah terima antaragen
- Memantau performa sistem multiagen

**Konsep Utama**: Arsitektur agen, pola koordinator, pengelolaan memori, orkestrasi agen

**Yang Akan Anda Bangun**: Sistem multiagen dengan koordinator dan agen spesialis

---

### 📕 Sesi 06: Router Model
**File**: `session06_models_router.ipynb`  
**Durasi**: 30-45 menit  
**Prasyarat**: Sesi 01, 03  
**Tingkat Kesulitan**: ⭐⭐⭐ Lanjutan

**Yang Akan Anda Pelajari**:
- Mengimplementasikan deteksi intent dan pencocokan pola
- Membangun perutean model berbasis kata kunci
- Merutekan kueri secara otomatis ke model yang sesuai
- Mengonfigurasi registri multi-model
- Memantau keputusan perutean dan performa

**Konsep Utama**: Deteksi intent, perutean model, pencocokan pola, pemilihan cerdas

**Yang Akan Anda Bangun**: Sistem perutean model cerdas

---

### 📕 Sesi 06: Pipeline Multi-Langkah
**File**: `session06_models_pipeline.ipynb`  
**Durasi**: 30-45 menit  
**Prasyarat**: Sesi 01, Router Sesi 06  
**Tingkat Kesulitan**: ⭐⭐⭐ Lanjutan

**Yang Akan Anda Pelajari**:
- Membangun pipeline AI multi-langkah (rencanakan → jalankan → sempurnakan)
- Mengintegrasikan router untuk pemilihan model cerdas
- Mengimplementasikan penanganan dan pemulihan kesalahan pipeline
- Memantau performa dan tahapan pipeline
- Merancang arsitektur model-sebagai-alat yang skalabel

**Konsep Utama**: Arsitektur pipeline, pemrosesan bertahap, pemulihan kesalahan, pola skalabilitas

**Yang Akan Anda Bangun**: Pipeline cerdas multi-langkah dengan perutean

---

## 🚀 Memulai

### Prasyarat

**Persyaratan Sistem**:
- **Sistem Operasi**: Windows 10/11, macOS 11+, atau Linux (Ubuntu 20.04+)
- **RAM**: Minimal 8 GB, disarankan 16 GB atau lebih
- **Penyimpanan**: Ruang kosong 10 GB atau lebih untuk model
- **Perangkat keras**: CPU dengan AVX2; GPU (CUDA, NPU Qualcomm) opsional

**Persyaratan Perangkat Lunak**:
- **Python 3.11+** dengan pip
- **Jupyter Notebook** atau **VS Code** dengan ekstensi Jupyter
- **Microsoft Foundry Local** terpasang dan dikonfigurasi
- **Git** (untuk mengkloning repositori)

### Langkah-Langkah Instalasi

#### 1. Instal Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verifikasi Instalasi**:
```bash
foundry --version
```

#### 2. Siapkan Lingkungan Python

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Jalankan Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Luncurkan Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Verifikasi Cepat

Jalankan ini dalam sel Python untuk memverifikasi penyiapan:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Output yang Diharapkan**: Respons sapaan dari model lokal.

---

## 📝 Praktik Terbaik Lokakarya

### Untuk Instruktur

**Sebelum Lokakarya**:
- ✅ Kirim petunjuk instalasi 1 minggu sebelumnya
- ✅ Uji semua notebook pada perangkat keras yang akan digunakan
- ✅ Siapkan panduan pemecahan masalah untuk kendala umum
- ✅ Siapkan model cadangan (phi-3.5-mini jika phi-4-mini gagal)
- ✅ Siapkan kanal obrolan bersama untuk pertanyaan

**Selama Lokakarya**:
- ✅ Mulai dengan pemeriksaan lingkungan singkat (5 menit)
- ✅ Segera bagikan sumber daya pemecahan masalah
- ✅ Dorong eksperimen dan modifikasi
- ✅ Manfaatkan waktu istirahat secara strategis (setelah setiap 2 sesi)
- ✅ Sediakan asisten pengajar untuk membantu secara pribadi

**Setelah Lokakarya**:
- ✅ Bagikan notebook dan solusi lengkap yang berfungsi
- ✅ Berikan tautan ke sumber daya tambahan
- ✅ Buat survei umpan balik untuk perbaikan
- ✅ Adakan jam konsultasi untuk pertanyaan lanjutan

### Untuk Peserta

**Maksimalkan Pembelajaran Anda**:
- ✅ Selesaikan penyiapan sebelum lokakarya dimulai
- ✅ Jalankan sendiri setiap sel kode (jangan hanya membacanya)
- ✅ Bereksperimenlah dengan parameter dan prompt
- ✅ Catat wawasan dan hal-hal yang perlu diperhatikan
- ✅ Ajukan pertanyaan saat mengalami kesulitan (kemungkinan peserta lain memiliki pertanyaan yang sama)

**Kesalahan Umum yang Perlu Dihindari**:
- ❌ Melewatkan urutan eksekusi sel (jalankan secara berurutan)
- ❌ Tidak membaca pesan kesalahan dengan cermat
- ❌ Terburu-buru tanpa memahami
- ❌ Mengabaikan penjelasan Markdown
- ❌ Tidak menyimpan notebook yang telah dimodifikasi

**Kiat Debugging**:
1. **Layanan Tidak Berjalan**: Periksa `foundry server status`
2. **Kesalahan Impor**: Pastikan lingkungan virtual telah diaktifkan
3. **Model Tidak Ditemukan**: Jalankan `foundry model list` untuk menampilkan daftar model yang dimuat
4. **Kinerja Lambat**: Periksa penggunaan RAM, tutup aplikasi lain
5. **Hasil Tak Terduga**: Mulai ulang kernel dan jalankan semua sel dari awal

---

## 🔗 Sumber Daya Tambahan

### Materi Lokakarya

- **[Panduan Utama Lokakarya](../Readme.md)** - Ikhtisar, tujuan pembelajaran, hasil karier
- **[Contoh Python](../../../../Workshop/samples)** - Skrip Python terkait untuk setiap sesi
- **[Panduan Sesi](../../../../Workshop)** - Panduan Markdown terperinci (Session01-06)
- **[Skrip](../../../../Workshop/scripts)** - Utilitas validasi dan pengujian
- **[Pemecahan Masalah](./TROUBLESHOOTING.md)** - Masalah umum dan solusinya
- **[Mulai Cepat](./quickstart.md)** - Panduan memulai dengan cepat

### Dokumentasi

- **[Dokumentasi Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Dokumentasi resmi Microsoft
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - Referensi OpenAI SDK
- **[Sentence Transformers](https://www.sbert.net/)** - Dokumentasi model embedding
- **[Kerangka Kerja RAGAS](https://docs.ragas.io/)** - Metrik evaluasi RAG

### Komunitas

- **[Diskusi GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Ajukan pertanyaan, bagikan proyek
- **[Discord Azure AI Foundry](https://discord.com/invite/ByRwuEEgH4)** - Dukungan komunitas secara langsung
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Tanya jawab teknis

---

## 🎯 Rekomendasi Jalur Pembelajaran

### Jalur Pemula (Mulai di Sini)

1. **Sesi 01** - Inisialisasi Chat
2. **Sesi 02** - Pipeline RAG
3. **Sesi 03** - Tolok Ukur Model

**Durasi**: ~2 jam | **Fokus**: Pola dasar

---

### Jalur Menengah

1. Selesaikan Jalur Pemula
2. **Sesi 02** - Evaluasi RAG
3. **Sesi 04** - Perbandingan Model

**Durasi**: ~4 jam | **Fokus**: Kualitas dan optimasi

---

### Jalur Lanjutan (Lokakarya Lengkap)

1. Selesaikan Jalur Menengah
2. **Sesi 05** - Orkestrator Multi-Agen
3. **Sesi 06** - Router Model
4. **Sesi 06** - Pipeline Multi-Langkah

**Durasi**: ~6 jam | **Fokus**: Pola produksi

---

### Jalur Proyek Kustom

1. Selesaikan Jalur Pemula (Sesi 01-03)
2. Pilih SATU sesi lanjutan berdasarkan tujuan Anda:
   - **Membangun aplikasi RAG?** → Evaluasi Sesi 02
   - **Mengoptimalkan kinerja?** → Perbandingan Sesi 04
   - **Alur kerja kompleks?** → Orkestrator Sesi 05
   - **Arsitektur yang dapat diskalakan?** → Router + Pipeline Sesi 06

**Durasi**: ~3 jam | **Fokus**: Keterampilan khusus proyek

---

## 📊 Metrik Keberhasilan

Pantau kemajuan Anda dengan pencapaian berikut:

- [ ] **Penyiapan Selesai** - Foundry Local berjalan, semua dependensi terpasang
- [ ] **Chat Pertama** - Sesi 01 selesai, obrolan streaming berfungsi
- [ ] **RAG Dibuat** - Sesi 02 selesai, sistem tanya jawab dokumen berfungsi
- [ ] **Model Dibandingkan** - Sesi 03 selesai, data kinerja terkumpul
- [ ] **Trade-off Dianalisis** - Sesi 04 selesai, kriteria pemilihan model terdokumentasi
- [ ] **Agen Diorkestrasi** - Sesi 05 selesai, sistem multi-agen berfungsi
- [ ] **Perutean Diimplementasikan** - Sesi 06 selesai, pemilihan model cerdas berfungsi
- [ ] **Proyek Kustom** - Terapkan pola lokakarya pada kasus penggunaan Anda sendiri

---

## 🤝 Berkontribusi

Menemukan masalah atau punya saran? Kami menyambut kontribusi!

- **Laporkan Masalah**: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Sarankan Perbaikan**: [Diskusi GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Kirim PR**: Ikuti [Panduan Kontribusi](../../AGENTS.md)

---

## 📄 Lisensi

Lokakarya ini merupakan bagian dari repositori [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) dan dilisensikan dengan [MIT License](../../../../LICENSE).

---

**Siap membangun aplikasi Edge AI yang siap produksi?**  
**Mulai dengan [Sesi 01: Inisialisasi Chat](./session01_chat_bootstrap.ipynb) →**

---

*Terakhir Diperbarui: 8 Oktober 2025 | Versi Lokakarya: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->