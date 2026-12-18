# EdgeAI untuk Pemula - Lokakarya

> **Jalur Pembelajaran Praktis untuk Membangun Aplikasi Edge AI Siap Produksi**
>
> Kuasai penerapan AI lokal dengan Microsoft Foundry Local, mulai dari penyelesaian chat pertama hingga orkestrasi multi-agen dalam 6 sesi bertahap.

---

## 🎯 Pendahuluan

Selamat datang di **Lokakarya EdgeAI untuk Pemula** - panduan praktis dan langsung yang akan membantu Anda membangun aplikasi cerdas yang berjalan sepenuhnya di perangkat keras lokal. Lokakarya ini mengubah konsep teoretis Edge AI menjadi keterampilan nyata melalui latihan yang semakin menantang menggunakan Microsoft Foundry Local dan Small Language Models (SLM).

### Mengapa Lokakarya Ini?

**Revolusi Edge AI Telah Tiba**

Organisasi di seluruh dunia beralih dari AI yang bergantung pada cloud ke komputasi edge karena tiga alasan utama:

1. **Privasi & Kepatuhan** - Proses data sensitif secara lokal tanpa mengirimkannya ke cloud (HIPAA, GDPR, regulasi keuangan)
2. **Performa** - Hilangkan latensi jaringan (50–500 md secara lokal dibandingkan 500–2000 md untuk pulang-pergi melalui cloud)
3. **Pengendalian Biaya** - Hilangkan biaya API per token dan tingkatkan skala tanpa biaya cloud

**Namun, Edge AI Berbeda**

Menjalankan AI di lingkungan lokal memerlukan keterampilan baru:
- Pemilihan dan pengoptimalan model sesuai keterbatasan sumber daya
- Pengelolaan layanan lokal dan akselerasi perangkat keras
- Rekayasa prompt untuk model yang lebih kecil
- Pola penerapan produksi untuk perangkat edge

**Lokakarya Ini Membekali Anda dengan Keterampilan Tersebut**

Dalam enam sesi terfokus, Anda akan berkembang dari contoh chat lokal dasar hingga perbandingan model, retrieval, dan pola multi-agen. Pilih latihan opsional sesuai pengaturan dan waktu yang tersedia.

---

## 📚 Tujuan Pembelajaran

Setelah menyelesaikan lokakarya ini, Anda akan mampu:

### Kompetensi Inti
1. **Menerapkan dan Mengelola Layanan AI Lokal**
   - Memasang dan mengonfigurasi Microsoft Foundry Local
   - Memilih model yang sesuai untuk penerapan edge
   - Mengelola siklus hidup model (mengunduh, memuat, menyimpan dalam cache)
   - Memantau penggunaan sumber daya dan mengoptimalkan performa

2. **Membangun Aplikasi Berbasis AI**
   - Menerapkan penyelesaian chat yang kompatibel dengan OpenAI secara lokal
   - Merancang prompt yang efektif untuk Small Language Models
   - Menangani respons streaming demi pengalaman pengguna yang lebih baik
   - Mengintegrasikan model lokal ke dalam aplikasi yang sudah ada

3. **Membuat Sistem RAG (Retrieval Augmented Generation) (RAG)**
   - Membangun pencarian semantik dengan embedding
   - Mendasarkan respons LLM pada pengetahuan khusus domain
   - Mengevaluasi kualitas RAG dengan metrik standar industri
   - Meningkatkan skala dari prototipe ke produksi

4. **Mengoptimalkan Performa Model**
   - Menguji tolok ukur beberapa model untuk kebutuhan Anda
   - Mengukur latensi, throughput, dan waktu hingga token pertama
   - Memilih model optimal berdasarkan kecepatan/pertukaran kualitas
   - Membandingkan kompromi SLM dan LLM dalam skenario nyata

5. **Mengorkestrasi Sistem Multi-Agen**
   - Merancang agen khusus untuk tugas yang berbeda
   - Menerapkan memori agen dan pengelolaan konteks
   - Mengoordinasikan agen dalam alur kerja yang kompleks
   - Merutekan permintaan secara cerdas di antara beberapa model

6. **Menerapkan Solusi Siap Produksi**
   - Menerapkan penanganan kesalahan dan logika percobaan ulang
   - Memantau penggunaan token dan sumber daya sistem
   - Membangun arsitektur yang dapat diskalakan dengan pola model sebagai alat
   - Merencanakan jalur migrasi dari edge ke hybrid (edge + cloud)

---

## 🎓 Hasil Pembelajaran

### Yang Akan Anda Bangun

Di akhir lokakarya ini, Anda akan membuat:

| Sesi | Hasil | Keterampilan yang Ditunjukkan |
|---------|-------------|---------------------|
| **1** | Aplikasi chat dengan streaming | Penyiapan layanan, penyelesaian dasar, pengalaman pengguna streaming |
| **2** | Sistem RAG dengan evaluasi | Embedding, pencarian semantik, metrik kualitas |
| **3** | Rangkaian tolok ukur multi-model | Pengukuran performa, perbandingan model |
| **4** | Pembanding SLM dan LLM | Analisis kompromi, strategi pengoptimalan |
| **5** | Orkestrator multi-agen | Desain agen, pengelolaan memori, koordinasi |
| **6** | Sistem perutean cerdas | Deteksi maksud, pemilihan model, skalabilitas |

### Matriks Kompetensi

| Tingkat Keterampilan | Sesi 1–2 | Sesi 3–4 | Sesi 5–6 |
|-------------|-------------|-------------|-------------|
| **Pemula** | ✅ Penyiapan & dasar-dasar | ⚠️ Menantang | ❌ Terlalu lanjut |
| **Menengah** | ✅ Tinjauan singkat | ✅ Pembelajaran inti | ⚠️ Target tambahan |
| **Lanjutan** | ✅ Selesaikan dengan mudah | ✅ Penyempurnaan | ✅ Pola produksi |

### Keterampilan Siap Karier

**Setelah lokakarya ini, Anda akan siap untuk:**

✅ **Membangun Aplikasi yang Mengutamakan Privasi**
- Aplikasi kesehatan yang menangani PHI/PII secara lokal
- Layanan keuangan dengan persyaratan kepatuhan
- Sistem pemerintahan yang memerlukan kedaulatan data

✅ **Mengoptimalkan untuk Lingkungan Edge**
- Perangkat IoT dengan sumber daya terbatas
- Aplikasi seluler yang mengutamakan penggunaan offline
- Sistem real-time berlatensi rendah

✅ **Merancang Arsitektur Cerdas**
- Sistem multi-agen untuk alur kerja yang kompleks
- Penerapan hybrid edge-cloud
- Infrastruktur AI yang dioptimalkan untuk biaya

✅ **Memimpin Inisiatif Edge AI**
- Mengevaluasi kelayakan Edge AI untuk proyek
- Memilih model dan framework yang sesuai
- Merancang solusi AI lokal yang dapat diskalakan

---

## 🗺️ Struktur Lokakarya

### Ringkasan Sesi (6 Sesi × 30 Menit = 3 Jam)

| Sesi | Topik | Fokus | Durasi |
|---------|-------|-------|----------|
| **1** | Memulai dengan Foundry Local | Memasang, memvalidasi, menjalankan penyelesaian pertama | 30 menit |
| **2** | Membangun Solusi AI dengan RAG | Rekayasa prompt, embedding, evaluasi | 30 menit |
| **3** | Model Sumber Terbuka | Penemuan model, pengujian tolok ukur, pemilihan | 30 menit |
| **4** | Model Mutakhir | SLM vs LLM, pengoptimalan, framework | 30 menit |
| **5** | Agen Berbasis AI | Desain agen, orkestrasi, memori | 30 menit |
| **6** | Model sebagai Alat | Perutean, perangkaian, strategi penskalaan | 30 menit |

---

## 🚀 Mulai Cepat

### Prasyarat

**Persyaratan Sistem:**
- **OS**: Windows 10/11, macOS 11+, atau Linux (Ubuntu 20.04+)
- **RAM**: Minimal 8 GB, disarankan 16 GB+
- **Penyimpanan**: Ruang kosong 10 GB+ untuk model
- **CPU**: Prosesor modern dengan dukungan AVX2
- **GPU** (opsional): kompatibel dengan CUDA atau NPU Qualcomm untuk akselerasi

**Persyaratan Perangkat Lunak:**
- **Python 3.11+** ([Unduh](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Panduan Instalasi](#1-install-foundry-local))
- **Git** ([Unduh](https://git-scm.com/downloads))
- **Visual Studio Code** (disarankan) ([Unduh](https://code.visualstudio.com/))

### Penyiapan dalam 3 Langkah

#### 1. Pasang Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verifikasi Instalasi:**
```bash
foundry --version
foundry server status
```

**Jalankan Foundry Local untuk contoh ini dengan port yang ditentukan secara eksplisit**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Verifikasi bahwa semuanya berfungsi:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Menemukan Model yang Tersedia**
Untuk melihat model yang tersedia di instans Foundry Local Anda, kueri endpoint model:

```bash
# cmd/bash/powershell
foundry model list
```

Menggunakan Endpoint Web 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Kloning Repositori & Pasang Dependensi

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Jalankan Contoh Pertama Anda

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Berhasil!** Anda akan melihat respons streaming tentang Edge AI.

---

## 📦 Sumber Daya Lokakarya

### Contoh Python

Contoh praktis bertahap yang menunjukkan setiap konsep:

| Sesi | Contoh | Deskripsi | Waktu Proses |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Chat dasar & streaming | ~30 dtk |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG dengan embedding | ~45 dtk |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Evaluasi kualitas RAG | ~60 dtk |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Pengujian tolok ukur multi-model | ~2–3 mnt |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Perbandingan SLM dan LLM | ~45 dtk |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Sistem multi-agen | ~60 dtk |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Perutean berbasis maksud | ~45 dtk |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Pipeline multi-langkah | ~60 dtk |

### Notebook Jupyter

Eksplorasi interaktif dengan penjelasan dan visualisasi:

| Sesi | Notebook | Deskripsi | Tingkat Kesulitan |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Dasar-dasar chat & streaming | ⭐ Pemula |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Membangun sistem RAG | ⭐⭐ Menengah |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Mengevaluasi kualitas RAG | ⭐⭐ Menengah |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Pengujian tolok ukur model | ⭐⭐ Menengah |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Perbandingan model | ⭐⭐ Menengah |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Orkestrasi agen | ⭐⭐⭐ Lanjutan |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Perutean maksud | ⭐⭐⭐ Lanjutan |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Orkestrasi pipeline | ⭐⭐⭐ Lanjutan |

### Dokumentasi

Panduan dan referensi lengkap:

| Dokumen | Deskripsi | Gunakan Saat |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Panduan penyiapan cepat | Memulai dari awal |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Contekan perintah & API | Memerlukan jawaban cepat |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | Pola & contoh SDK | Menulis kode |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Panduan variabel lingkungan | Mengonfigurasi contoh |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Masalah umum & solusinya | Menangani masalah |

---

## 🎓 Rekomendasi Jalur Pembelajaran

### Untuk Pemula (3–4 jam)
1. ✅ Sesi 1: Memulai (fokus pada penyiapan dan chat dasar)
2. ✅ Sesi 2: Dasar-Dasar RAG (lewati evaluasi untuk sementara)
3. ✅ Sesi 3: Pengujian Tolok Ukur Sederhana (hanya 2 model)
4. ⏭️ Lewati Sesi 4–6 untuk saat ini
5. 🔄 Kembali ke Sesi 4–6 setelah membangun aplikasi pertama

### Untuk Developer Tingkat Menengah (3 jam)
1. ⚡ Sesi 1: Validasi penyiapan cepat
2. ✅ Sesi 2: Pipeline RAG lengkap dengan evaluasi
3. ✅ Sesi 3: Rangkaian pengujian tolok ukur lengkap
4. ✅ Sesi 4: Pengoptimalan model
5. ✅ Sesi 5–6: Fokus pada pola arsitektur

### Untuk Praktisi Tingkat Lanjut (2–3 jam)
1. ⚡ Sesi 1–3: Tinjauan dan validasi cepat
2. ✅ Sesi 4: Pendalaman pengoptimalan
3. ✅ Sesi 5: Arsitektur multi-agen
4. ✅ Sesi 6: Pola produksi dan penskalaan
5. 🚀 Kembangkan: Bangun logika perutean khusus dan penerapan hybrid

---

## Paket Sesi Lokakarya (Praktik Terfokus 30 Menit)

Jika Anda mengikuti format lokakarya ringkas 6 sesi, gunakan panduan khusus ini (masing-masing dipetakan ke dan melengkapi dokumen modul yang lebih luas di atas):

| Sesi Lokakarya | Panduan | Fokus Utama |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Memasang, memvalidasi, menjalankan phi & GPT-OSS-20B, akselerasi |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Rekayasa prompt, pola RAG, landasan CSV & dokumen, migrasi |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Integrasi Hugging Face, pengujian tolok ukur, pemilihan model |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM vs LLM, WebGPU, RAG Chainlit, akselerasi ONNX |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Peran agen, memori, alat, orkestrasi |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Perutean, perangkaian, jalur penskalaan ke Azure |

Setiap file sesi mencakup: abstrak, tujuan pembelajaran, alur demo 30 menit, proyek awal, daftar periksa validasi, pemecahan masalah, dan referensi ke Foundry Local Python SDK resmi.

### Contoh Skrip

Instal dependensi lokakarya (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Jika menjalankan layanan Foundry Local di (Windows) mesin atau VM lain dari macOS, ekspor endpoint:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Sesi | Skrip(skrip) | Deskripsi |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Inisialisasi layanan & chat streaming |
| 2 | `samples/session02/rag_pipeline.py` | RAG minimal (embedding dalam memori) |
|   | `samples/session02/rag_eval_ragas.py` | Evaluasi RAG dengan metrik ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | Tolok ukur latensi & throughput beberapa model |
| 4 | `samples/session04/model_compare.py` | Perbandingan SLM vs LLM (latensi & contoh keluaran) |
| 5 | `samples/session05/agents_orchestrator.py` | Alur kerja riset dua agen → editorial |
| 6 | `samples/session06/models_router.py` | Demo perutean berbasis maksud |
|   | `samples/session06/models_pipeline.py` | Rencana beberapa langkah/eksekusi/rantai penyempurnaan |

### Variabel Lingkungan (Umum untuk Semua Contoh)

| Variabel | Tujuan | Contoh |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Alias model tunggal default untuk contoh dasar | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | SLM eksplisit vs model yang lebih besar untuk perbandingan | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Daftar alias yang dipisahkan koma untuk tolok ukur | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Pengulangan tolok ukur per model | `3` |
| `BENCH_PROMPT` | Prompt yang digunakan dalam tolok ukur | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Model embedding sentence-transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Ganti kueri pengujian untuk pipeline RAG | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Ganti kueri pipeline agen | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Alias model untuk agen riset | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Alias model untuk agen editor (bisa berbeda) | `gpt-oss-20b` |
| `SHOW_USAGE` | Jika `1`, mencetak penggunaan token untuk setiap penyelesaian | `1` |
| `RETRY_ON_FAIL` | Jika `1`, coba lagi sekali saat terjadi kesalahan chat sementara | `1` |
| `RETRY_BACKOFF` | Detik untuk menunggu sebelum mencoba lagi | `1.0` |

Jika suatu variabel tidak diatur, skrip menggunakan nilai default yang sesuai. Untuk demo satu model, biasanya Anda hanya memerlukan `FOUNDRY_LOCAL_ALIAS`.

### Modul Utilitas

Semua contoh kini menggunakan helper bersama `samples/workshop_utils.py` yang menyediakan:

* Klien OpenAI yang di-cache `FoundryLocalManager` + pembuatan klien OpenAI
* `chat_once()` helper dengan percobaan ulang opsional + pencetakan penggunaan
* Pelaporan penggunaan token sederhana (aktifkan melalui `SHOW_USAGE=1`)

Ini mengurangi duplikasi dan menyoroti praktik terbaik untuk orkestrasi model lokal yang efisien.

## Peningkatan Opsional (Lintas Sesi)

| Tema | Peningkatan | Sesi | Variabel Lingkungan / Pengalih |
|-------|-------------|----------|--------------|
| Determinisme | Suhu tetap + kumpulan prompt stabil | 1–6 | Atur `temperature=0`, `top_p=1` |
| Visibilitas Penggunaan Token | Pengajaran efisiensi biaya yang konsisten/pengajaran efisiensi | 1–6 | `SHOW_USAGE=1` |
| Token Pertama Streaming | Metrik latensi yang dirasakan | 1,3,4,6 | `BENCH_STREAM=1` (tolok ukur) |
| Ketahanan Percobaan Ulang | Menangani cold start sementara | Semua | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agen Multi-Model | Spesialisasi peran yang beragam | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Perutean Adaptif | Heuristik maksud + biaya | 6 | Perluas router dengan logika eskalasi |
| Memori Vektor | Pengingatan semantik jangka panjang | 2,5,6 | Integrasikan FAISS/indeks embedding Chroma |
| Ekspor Jejak | Audit & evaluasi | 2,5,6 | Tambahkan baris JSON untuk setiap langkah |
| Rubrik Kualitas | Pelacakan kualitatif | 3–6 | Prompt penilaian sekunder |
| Pengujian Asap | Validasi cepat sebelum lokakarya | Semua | `python Workshop/tests/smoke.py` |

### Mulai Cepat Deterministik

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Jumlah token akan tetap stabil untuk masukan identik yang diulang.

### Evaluasi RAG (Sesi 2)

Gunakan `rag_eval_ragas.py` untuk menghitung relevansi jawaban, faithfulness, dan presisi konteks pada kumpulan data sintetis kecil:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Kembangkan dengan memberikan JSONL yang lebih besar berisi pertanyaan, konteks, dan jawaban acuan, lalu konversikan ke format Hugging Face `Dataset`.

## Lampiran Akurasi Perintah CLI

Lokakarya ini sengaja hanya menggunakan perintah CLI Foundry Local yang saat ini terdokumentasi dan / stabil.

### Perintah Stabil yang Dirujuk

| Kategori | Perintah | Tujuan |
|----------|---------|---------|
| Inti | `foundry --version` | Tampilkan versi yang terinstal |
| Layanan | `foundry server start` | Mulai layanan lokal (jika tidak otomatis) |
| Layanan | `foundry server status` | Tampilkan status layanan |
| Model | `foundry model list` | Daftar katalog / model yang tersedia |
| Model | `foundry model download <alias>` | Unduh bobot model ke cache |
| Model | `foundry run <alias>` | Jalankan model; CLI akan mengunduhnya jika diperlukan |
| Model | `foundry model unload <alias>` | Keluarkan model dari memori |
| Model | `foundry complete <model> "<prompt>"` | Kirim prompt sekali jalan |
| Layanan | `foundry server stop` | Hentikan server Foundry Local |
| Cache | `foundry cache remove <alias>` | Hapus model yang di-cache |
| Cache | `foundry cache list` | Daftar model yang di-cache (yang diunduh) model |

### Pola Prompt Sekali Jalan

Alih-alih menggunakan subperintah `model chat` yang sudah tidak digunakan, gunakan:

```powershell
foundry complete <alias> "Your question here"
```

Ini menjalankan satu siklus prompt/dan respons, lalu keluar.

### Pola yang Dihapus / yang Harus Dihindari

| Tidak digunakan lagi / Tidak terdokumentasi | Pengganti / Panduan |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Gunakan `foundry model list` |
| `foundry model list --cached` | Gunakan `foundry cache list` |
| `foundry model stats <model>` | Gunakan skrip Python tolok ukur + alat OS (Task Manager / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Tolok Ukur & Telemetri

- Latensi, p95, token/detik: `samples/session03/benchmark_oss_models.py`
- Latensi token pertama (streaming): atur `BENCH_STREAM=1`
- Penggunaan sumber daya: pemantau OS (Task Manager, Activity Monitor, `nvidia-smi`).

Saat perintah telemetri CLI baru menjadi stabil di upstream, perintah tersebut dapat ditambahkan dengan sedikit perubahan pada Markdown sesi.

### Penjaga Lint Otomatis

Linter otomatis mencegah pola CLI yang sudah tidak digunakan muncul kembali di dalam blok kode berpagar pada file Markdown:

Skrip: `Workshop/scripts/lint_markdown_cli.py`

Pola yang sudah tidak digunakan diblokir di dalam pagar kode.

Pengganti yang disarankan:
| Tidak digunakan lagi | Pengganti |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Skrip tolok ukur + alat sistem |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Jalankan secara lokal:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action: `.github/workflows/markdown-cli-lint.yml` dijalankan pada setiap push & PR.

Hook pre-commit opsional:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Tabel Migrasi Cepat CLI → SDK

| Tugas | Perintah CLI Satu Baris | Padanan SDK (Python) Setara | Catatan |
|------|---------------|-------------------------|-------|
| Jalankan model sekali (prompt) | `foundry complete qwen3-0.6b "Hello"` | Inisialisasi `FoundryLocalManager` dengan `Configuration`, gunakan `manager.catalog.get_model("qwen3-0.6b")`, unduh/muat, panggil `manager.start_web_service()`, lalu gunakan `manager.urls[0] + "/v1"` | singleton SDK 2.5.0 dan pola layanan web opsional |
| Unduh (cache) model | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Temukan model di katalog SDK |
| Daftar katalog | `foundry model list` | `# use manager for each alias or maintain known list` | CLI menggabungkan hasil; SDK saat ini melakukan instansiasi per alias |
| Daftar model yang di-cache | `foundry cache list` | Gunakan Foundry Local CLI untuk memeriksa model yang diunduh | SDK 2.5.0 mengelola model melalui katalog |
| Dapatkan URL endpoint | (implisit) | `manager.urls[0] + "/v1"` | Memerlukan konfigurasi layanan web opsional |
| Panaskan model | `foundry run <alias>` lalu prompt pertama | `chat_once(alias, messages=[...])` (utilitas) | Utilitas menangani pemanasan latensi cold start awal |
| Ukur latensi | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (atau skrip eksportir baru) | Utamakan skrip untuk metrik yang konsisten |
| Hentikan / keluarkan model dari memori | `foundry model unload <alias>` | (Tidak tersedia – mulai ulang layanan / proses) | Biasanya tidak diperlukan untuk alur lokakarya |
| Ambil penggunaan token | (lihat keluaran) | `resp.usage.total_tokens` | Disediakan jika backend mengembalikan objek penggunaan |

## Ekspor Markdown Tolok Ukur

Gunakan skrip `Workshop/scripts/export_benchmark_markdown.py` untuk menjalankan tolok ukur baru (logika yang sama dengan `samples/session03/benchmark_oss_models.py`) dan menghasilkan tabel Markdown yang ramah GitHub beserta JSON mentah.

### Contoh

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

File yang dihasilkan:
| File | Konten |
|------|----------|
| `benchmark_report.md` | Tabel Markdown + petunjuk interpretasi |
| `benchmark_report.json` | Array metrik mentah (untuk membandingkan perbedaan / pelacakan tren) |

Atur `BENCH_STREAM=1` di lingkungan untuk menyertakan latensi token pertama jika didukung.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->