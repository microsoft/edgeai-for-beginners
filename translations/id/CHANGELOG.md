# Catatan Perubahan

Semua perubahan penting pada EdgeAI for Beginners didokumentasikan di sini. Proyek ini menggunakan entri berdasarkan tanggal dan gaya Keep a Changelog (Ditambahkan, Diubah, Diperbaiki, Dihapus, Dokumentasi, Dipindahkan).

## 2026-12-13

### Diubah
- Memigrasikan contoh cloud Azure dari `2024-08-01-preview` endpoint bertanggal ke API Microsoft Foundry Models v1 yang tersedia secara umum di `/openai/v1/`.
- Memperbarui minimum SDK Python OpenAI menjadi 3.68.0 di seluruh persyaratan kursus dan contoh instalasi.
- Mendokumentasikan bahwa Foundry Local adalah produk GA, sementara paket SDK Python saat ini masih berstatus Alpha di PyPI dan CLI-nya masih berstatus Preview; kursus mempertahankan pin paket Python terbaru karena belum ada rilis SDK Python GA yang terverifikasi.
- Memperbarui pin dependensi Workshop ke rilis terbaru yang mendukung minimum Python 3.11 untuk kursus: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1, dan Rich 15.0.0. NumPy 2.5 dan scikit-learn 1.10 memerlukan Python 3.12.
- Memperbarui `requests` pin Module08 menjadi 2.34.2.
- Memigrasikan contoh RAGAS dan notebook Workshop Sesi 2 dari `ragas.metrics` instance yang tidak digunakan lagi dan `evaluate()` pemanggilan menjadi `ragas.metrics.collections` dengan `llm_factory`.
- Memperbarui contoh LangChain dan Semantic Kernel pada sampel 10 Module08 ke LangChain 1.x `create_agent` dan `async_client` argumen kata kunci Semantic Kernel `kernel.invoke` , serta menaikkan minimum persyaratan yang sesuai.

### Dihapus
- Menghapus `asyncio` backport PyPI yang tidak digunakan lagi dari sampel 09 dan 10 Module08; `asyncio` sudah disertakan bersama Python.
- Menghapus dependensi `langchain-community` yang tidak digunakan dari sampel 10 Module08.

## 2026-12-12

### Diubah
- Memperbarui contoh CLI Foundry Local agar menggunakan `foundry run`, `foundry server`saat ini, serta perintah cache model/.
- Memperjelas bahwa Foundry Local menetapkan port dinamis dan sampel harus menggunakan endpoint yang ditampilkan oleh `foundry server status`.
- Menghapus klaim durasi kursus agregat dan performa Phi Silica yang tidak didukung.
- Memperbarui panduan Gemma dan Qwen untuk membedakan bobot model yang tersedia dari ketentuan lisensi, serta merujuk ke kartu model terkini.

### Diperbaiki
- Memperbaiki pencocokan impor skrip validasi Workshop dan kesalahan sintaks Python.
- Memperbarui runner smoke test Workshop agar menjalankan sampel sebagai modul dan menggunakan perintah status Foundry Local terkini.
- Memperbaiki linter CLI Markdown agar mengizinkan perintah `foundry model info`, `download`yang didukung, serta `unload` memulihkan contoh berbahasa Inggrisnya dan menambahkan pengujian regresi.
- Memperbarui dependensi Chainlit pada sampel chat Module08 ke rilis tambalan terkini.

## 2025-10-30

### Ditambahkan - Peningkatan Komprehensif AI Agents Module06
- **Integrasi Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Bagian lengkap tentang Microsoft Agent Framework untuk pengembangan agen siap produksi
  - Pola integrasi terperinci dengan Foundry Local untuk penerapan di edge
  - Contoh orkestrasi multi-agen dengan model SLM khusus
  - Pola penerapan perusahaan dengan pengelolaan sumber daya dan pemantauan
  - Fitur keamanan dan kepatuhan untuk sistem agen edge
  - Contoh implementasi di dunia nyata (ritel, layanan kesehatan, layanan pelanggan)

- **Strategi Penerapan SLM Produksi**:
  - **Foundry Local**: Dokumentasi runtime AI edge kelas perusahaan yang lengkap, mencakup instalasi, konfigurasi, dan pola produksi
  - **Ollama**: Penerapan yang berfokus pada komunitas dan ditingkatkan dengan pemantauan serta pengelolaan model yang komprehensif
  - **VLLM**: Mesin inferensi berperforma tinggi dengan teknik pengoptimalan tingkat lanjut dan fitur perusahaan
  - Daftar periksa penerapan produksi dan tabel perbandingan untuk ketiga platform

- **Peningkatan Framework SLM yang Dioptimalkan untuk Edge**:
  - **ONNX Runtime**: Bagian komprehensif baru untuk penerapan agen SLM lintas platform
  - Pola penerapan universal di Windows, Linux, macOS, iOS, dan Android
  - Opsi akselerasi perangkat keras (CPU, GPU, NPU) dengan deteksi otomatis
  - Fitur siap produksi dan pengoptimalan khusus agen
  - Contoh implementasi lengkap dengan integrasi Microsoft Agent Framework

- **Referensi dan Bacaan Lanjutan**:
  - Pustaka sumber daya komprehensif dengan lebih dari 100 sumber tepercaya
  - Makalah penelitian utama tentang agen AI dan Small Language Models
  - Dokumentasi resmi untuk semua framework dan alat utama
  - Laporan industri, analisis pasar, dan tolok ukur teknis
  - Sumber daya pendidikan, konferensi, dan forum komunitas
  - Standar, spesifikasi, dan framework kepatuhan

### Diubah - Modernisasi Konten Module06
- **Peningkatan Tujuan Pembelajaran**: Menambahkan penguasaan Microsoft Agent Framework dan kemampuan penerapan edge
- **Fokus Produksi**: Beralih dari panduan konseptual ke panduan siap implementasi dengan contoh produksi
- **Contoh Kode**: Memperbarui semua contoh agar menggunakan pola SDK modern dan praktik terbaik
- **Pola Arsitektur**: Menambahkan arsitektur agen hierarkis dan koordinasi edge-ke-cloud
- **Pengoptimalan Performa**: Ditingkatkan dengan rekomendasi pengelolaan sumber daya dan penskalaan otomatis

### Dokumentasi - Peningkatan Struktur Module06
- **Cakupan Agent Framework yang Komprehensif**: Dari konsep dasar hingga penerapan perusahaan
- **Strategi Penerapan Produksi**: Panduan lengkap untuk Foundry Local, Ollama, dan VLLM
- **Pengoptimalan Lintas Platform**: Menambahkan ONNX Runtime untuk penerapan universal
- **Pustaka Sumber Daya**: Referensi luas untuk pembelajaran dan implementasi berkelanjutan

### Ditambahkan - Pembaruan Dokumentasi Model Context Protocol Module06 (MCP) Pembaruan Dokumentasi
- **Modernisasi Pengantar MCP** (`Module06/03.IntroduceMCP.md`):
  - Diperbarui dengan spesifikasi MCP terbaru dari modelcontextprotocol.io (versi 2025-06-18)
  - Menambahkan analogi USB-C resmi untuk koneksi aplikasi AI yang terstandardisasi
  - Memperbarui bagian arsitektur dengan desain dua lapis resmi (Lapisan Data + Lapisan Transport)
  - Meningkatkan dokumentasi primitif inti dengan primitif server (Tools, Resources, Prompts) dan primitif klien (Sampling, Elicitation, Logging)

- **Referensi dan Sumber Daya MCP yang Komprehensif**:
  - Menambahkan **MCP untuk Pemula** tautan (https://aka.ms/mcp-for-beginners) 
  - Dokumentasi dan spesifikasi MCP resmi (modelcontextprotocol.io)
  - Sumber daya pengembangan, termasuk MCP Inspector dan implementasi referensi
  - Standar teknis (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Ditambahkan - Integrasi Qualcomm QNN Module04
- **Bagian 7 Baru: Qualcomm QNN Optimization Suite** (`Module04/05.QualcommQNN.md`):
  - Panduan komprehensif lebih dari 400 baris yang membahas framework inferensi AI terpadu Qualcomm
  - Cakupan komputasi heterogen yang terperinci (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Pengoptimalan yang memperhatikan perangkat keras untuk platform Snapdragon dengan distribusi beban kerja cerdas
  - Teknik kuantisasi tingkat lanjut (INT8, INT16, presisi campuran) untuk penerapan seluler
  - Pengoptimalan inferensi hemat daya untuk perangkat bertenaga baterai dan aplikasi waktu nyata
  - Panduan instalasi lengkap dengan penyiapan QNN SDK dan konfigurasi lingkungan
  - Contoh praktis: konversi PyTorch ke QNN, pengoptimalan multi-backend, pembuatan biner konteks
  - Pola penggunaan tingkat lanjut: konfigurasi backend khusus, kuantisasi dinamis, pembuatan profil performa
  - Bagian pemecahan masalah yang komprehensif dan sumber daya komunitas

- **Struktur Module04 yang ditingkatkan**:
  - Memperbarui README.md agar mencakup 7 bagian progresif (sebelumnya 6)
  - Menambahkan Qualcomm QNN ke tabel tolok ukur performa (Peningkatan kecepatan 5-15x, pengurangan memori 50-80%)
  - Hasil pembelajaran komprehensif untuk penerapan AI seluler dan pengoptimalan daya

### Diubah - Pembaruan Dokumentasi Module04
- **Peningkatan dokumentasi Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Menambahkan bagian "Olive Recipes Repository" yang komprehensif, mencakup lebih dari 100 resep pengoptimalan siap pakai
  - Cakupan terperinci keluarga model yang didukung (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Contoh penggunaan praktis untuk penyesuaian resep dan kontribusi komunitas
  - Ditingkatkan dengan tolok ukur performa dan panduan integrasi

- **Pengurutan ulang bagian di Module04**:
  - Apple MLX dipindahkan ke Bagian 5 (sebelumnya Bagian 6)
  - Workflow Synthesis dipindahkan ke Bagian 6 (sebelumnya Bagian 7)  
  - Qualcomm QNN ditempatkan sebagai Bagian 7 (seluler khusus/fokus edge)
  - Memperbarui semua referensi file dan tautan navigasi yang sesuai

### Diperbaiki - Validasi Sampel Workshop
- **chat_bootstrapValidasi dan perbaikan .py**:
  - Memperbaiki pernyataan impor yang rusak (`util.util.workshop_utils` → `util.workshop_utils`)
  - Membuat `__init__.py` yang hilang dalam paket util agar resolusi modul Python berjalan dengan benar
  - Menginstal dependensi yang diperlukan (openai, foundry-local-sdk) di lingkungan conda
  - Berhasil memvalidasi eksekusi sampel dengan prompt default dan khusus
  - Mengonfirmasi integrasi dengan layanan Foundry Local dan pemuatan model (phi-4-mini dengan pengoptimalan CUDA)

### Dokumentasi - Pembaruan Panduan Komprehensif
- **Restrukturisasi menyeluruh README.md Module04**:
  - Menambahkan Qualcomm QNN sebagai framework pengoptimalan utama bersama OpenVINO, Olive, dan MLX
  - Memperbarui hasil pembelajaran bab agar mencakup penerapan AI seluler dan pengoptimalan daya
  - Meningkatkan tabel perbandingan performa dengan metrik QNN dan kasus penggunaan/edge seluler
  - Mempertahankan alur logis dari solusi perusahaan ke pengoptimalan khusus platform

- **Referensi silang dan navigasi**:
  - Memperbarui semua tautan internal dan referensi file untuk penomoran bagian yang baru
  - Menyempurnakan deskripsi workflow synthesis agar mencakup lingkungan seluler, desktop, dan cloud
  - Menambahkan tautan sumber daya komprehensif untuk ekosistem developer Qualcomm

## 2025-10-08

### Ditambahkan - Pembaruan Komprehensif Workshop
- **Penulisan ulang menyeluruh README.md Workshop**:
  - Menambahkan pengantar komprehensif yang menjelaskan proposisi nilai Edge AI (privasi, performa, biaya)
  - Membuat 6 tujuan pembelajaran inti dengan kompetensi terperinci
  - Menambahkan tabel hasil pembelajaran dengan hasil kerja dan matriks kompetensi
  - Menyertakan bagian keterampilan siap karier agar relevan dengan industri
  - Menambahkan panduan mulai cepat dengan prasyarat dan penyiapan 3 langkah
  - Membuat tabel sumber daya untuk sampel Python (8 file dengan waktu eksekusi)
  - Menambahkan tabel notebook Jupyter (8 notebook dengan peringkat tingkat kesulitan)
  - Membuat tabel dokumentasi (7 dokumen utama dengan panduan "Kapan Digunakan")
  - Menambahkan rekomendasi jalur pembelajaran untuk berbagai tingkat keterampilan

- **Infrastruktur validasi dan pengujian Workshop**:
  - Membuat `scripts/validate_samples.py` - Alat validasi komprehensif untuk sintaks, impor, dan praktik terbaik
  - Membuat `scripts/test_samples.py` - Runner smoke test untuk semua sampel Python
  - Menambahkan dokumentasi validasi ke `scripts/README.md`

- **Dokumentasi komprehensif**:
  - Membuat `SAMPLES_UPDATE_SUMMARY.md` - Panduan terperinci lebih dari 400 baris yang membahas semua peningkatan
  - Membuat `UPDATE_COMPLETE.md` - Ringkasan eksekutif penyelesaian pembaruan
  - Membuat `QUICK_REFERENCE.md` - Kartu referensi cepat untuk Workshop

### Diubah - Modernisasi Sampel Python Workshop
- **Semua 8 sampel Python diperbarui dengan praktik terbaik**:
  - Meningkatkan penanganan kesalahan dengan blok try-except di sekitar semua operasi I/O
  - Menambahkan petunjuk tipe dan docstring komprehensif
  - Menerapkan pola [INFO]/[ERROR]/[RESULT] logging yang konsisten
  - Melindungi impor opsional dengan petunjuk instalasi
  - Meningkatkan umpan balik pengguna di seluruh sampel

- **session01/chat_bootstrap.py**:
  - Meningkatkan inisialisasi klien dengan pesan kesalahan yang komprehensif
  - Meningkatkan penanganan kesalahan streaming dengan validasi chunk
  - Menambahkan penanganan pengecualian yang lebih baik saat layanan tidak tersedia

- **session02/rag_pipeline.py**:
  - Menambahkan pengaman impor untuk sentence-transformers dengan petunjuk instalasi
  - Meningkatkan penanganan kesalahan untuk operasi embedding dan generasi
  - Meningkatkan pemformatan keluaran dengan hasil terstruktur

- **session02/rag_eval_ragas.py**:
  - Melindungi impor opsional (ragas, datasets) dengan pesan kesalahan yang mudah dipahami pengguna
  - Menambahkan penanganan kesalahan untuk metrik evaluasi
  - Meningkatkan pemformatan keluaran untuk hasil evaluasi

- **session03/benchmark_oss_models.py**:
  - Menerapkan penurunan fungsi secara elegan (tetap berjalan jika model mengalami kegagalan)
  - Menambahkan pelaporan progres terperinci dan penanganan kesalahan per model
  - Meningkatkan penghitungan statistik dengan pemulihan kesalahan yang komprehensif

- **session04/model_compare.py**:
  - Menambahkan petunjuk tipe (Tipe nilai kembalian Tuple)
  - Meningkatkan pemformatan keluaran dengan hasil JSON terstruktur
  - Menerapkan penanganan kesalahan per model dengan pemulihan

- **session05/agents_orchestrator.py**:
  - Meningkatkan Agent.act() dengan docstring komprehensif
  - Menambahkan penanganan kesalahan pipeline dengan pencatatan log tahap demi tahap
  - Meningkatkan pengelolaan memori dan pelacakan status

- **session06/models_router.py**:
  - Meningkatkan dokumentasi fungsi untuk semua komponen perutean
  - Menambahkan pencatatan log terperinci dalam fungsi() route
  - Meningkatkan keluaran pengujian dengan hasil terstruktur

- **session06/models_pipeline.py**:
  - Menambahkan penanganan kesalahan ke chat() fungsi pembantu
  - Meningkatkan pipeline() dengan pencatatan log tahap dan pelaporan progres
  - Meningkatkan main() dengan pemulihan kesalahan yang komprehensif

### Dokumentasi - Peningkatan Dokumentasi Workshop
- Memperbarui README.md utama dengan bagian Workshop yang menyoroti jalur pembelajaran praktik
- Menyempurnakan STUDY_GUIDE.md dengan bagian Workshop komprehensif yang mencakup:
  - Tujuan pembelajaran dan area fokus studi
  - Pertanyaan penilaian mandiri
  - Latihan praktik dengan perkiraan waktu
  - Alokasi waktu untuk belajar intensif dan paruh waktu
  - Menambahkan Workshop ke templat pelacakan progres
- Memperbarui panduan alokasi waktu dari 20 jam menjadi 30 jam (termasuk Workshop)
- Menambahkan deskripsi sampel Workshop dan hasil pembelajaran ke README

### Diperbaiki
- Menyelesaikan pola penanganan kesalahan yang tidak konsisten di seluruh sampel Workshop
- Memperbaiki kesalahan impor dependensi opsional dengan pengaman yang tepat
- Memperbaiki petunjuk tipe yang hilang dalam fungsi penting
- Mengatasi kurangnya umpan balik pengguna dalam skenario kesalahan
- Memperbaiki masalah validasi dengan infrastruktur pengujian komprehensif

---

## 2025-09-23

### Perubahan - Modernisasi Besar Modul 08
- **Penyelarasan menyeluruh dengan pola repositori Microsoft Foundry-Local**
  - Memperbarui semua contoh kode agar menggunakan `FoundryLocalManager` modern dan integrasi OpenAI SDK
  - Mengganti pemanggilan manual `requests` yang sudah usang dengan penggunaan SDK yang tepat
  - Menyelaraskan pola implementasi dengan dokumentasi dan contoh resmi Microsoft

- **Modernisasi 05.AIPoweredAgents.md**:
  - Memperbarui orkestrasi multi-agen agar menggunakan pola SDK modern
  - Menyempurnakan implementasi koordinator dengan fitur-fitur canggih (siklus umpan balik, pemantauan kinerja)
  - Menambahkan penanganan kesalahan menyeluruh dan pemeriksaan kesehatan layanan
  - Mengintegrasikan referensi yang tepat ke sampel lokal (`samples/05/multi_agent_orchestration.ipynb`)
  - Memperbarui contoh pemanggilan fungsi agar menggunakan `tools` parameter alih-alih parameter usang `functions`
  - Menambahkan pola siap produksi dengan pemantauan dan pelacakan statistik

- **Penulisan ulang menyeluruh 06.ModelsAsTools.md**:
  - Mengganti registri alat dasar dengan implementasi perute model cerdas
  - Menambahkan pemilihan model berbasis kata kunci untuk berbagai jenis tugas (umum, penalaran, kode, kreatif)
  - Mengintegrasikan konfigurasi berbasis lingkungan dengan penetapan model yang fleksibel
  - Menyempurnakan pemantauan kesehatan layanan dan penanganan kesalahan secara menyeluruh
  - Menambahkan pola penerapan produksi dengan pemantauan permintaan dan pelacakan kinerja
  - Menyelaraskan dengan implementasi lokal di `samples/06/router.py` dan `samples/06/model_router.ipynb`

- **Penyempurnaan struktur dokumentasi**:
  - Menambahkan bagian ikhtisar yang menyoroti modernisasi dan penyelarasan SDK
  - Menyempurnakan dengan emoji dan pemformatan yang lebih baik agar lebih mudah dibaca
  - Menambahkan referensi yang tepat ke berkas sampel lokal di seluruh dokumentasi
  - Menyertakan panduan implementasi siap produksi dan praktik terbaik

### Ditambahkan
- Bagian ikhtisar menyeluruh dalam berkas Modul 08 yang menyoroti integrasi SDK modern
- Sorotan arsitektur yang menampilkan fitur-fitur canggih (sistem multi-agen, perutean cerdas)
- Referensi langsung ke implementasi sampel lokal untuk pengalaman praktik langsung
- Panduan penerapan produksi dengan pola pemantauan dan penanganan kesalahan
- Contoh notebook Jupyter interaktif dengan fitur-fitur canggih dan tolok ukur

### Diperbaiki
- Ketidaksesuaian antara dokumentasi dan implementasi sampel yang sebenarnya
- Pola penggunaan SDK yang sudah usang di seluruh Modul 08
- Referensi yang belum tersedia ke pustaka sampel lokal yang lengkap
- Pendekatan implementasi yang tidak konsisten di berbagai bagian

---

## 2025-09-18

### Ditambahkan
- Modul 08: Microsoft Foundry Local – Perangkat Pengembang Lengkap
  - Enam sesi: penyiapan, integrasi Azure AI Foundry, model sumber terbuka, demo mutakhir, agen, dan model sebagai alat
  - Sampel yang dapat dijalankan di `Module08/samples/01`–`06` dengan instruksi Windows cmd
    - `01` Obrolan cepat REST (`chat_quickstart.py`)
    - `02` Mulai cepat SDK dengan OpenAI/Dukungan Foundry Local dan Azure OpenAI (`sdk_quickstart.py`)
    - `03` Pencantuman dan tolok ukur melalui CLI (`list_and_bench.cmd`)
    - `04` Demo Chainlit (`app.py`)
    - `05` Orkestrasi multi-agen (`python -m samples.05.agents.coordinator`)
    - `06` Perute model sebagai alat (`router.py`)
- Dukungan Azure OpenAI dalam sampel SDK Sesi 2 dengan konfigurasi variabel lingkungan
- `.vscode/settings.json` untuk mengarah ke `Module08/.venv` dan meningkatkan resolusi analisis Python
- `.env` dengan `PYTHONPATH` petunjuk untuk VS Code/dukungan Pylance

### Diubah
- Model default diperbarui menjadi `phi-4-mini` di seluruh dokumen dan sampel Modul 08; menghapus penyebutan `phi-3.5` yang masih tersisa dalam Modul 08
- Perute (`Module08/samples/06/router.py`) penyempurnaan:
  - Penemuan endpoint melalui `foundry service status` dengan penguraian regex
  - `/v1/models` pemeriksaan kesehatan saat startup
  - Registri model yang dapat dikonfigurasi melalui lingkungan (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Persyaratan diperbarui: `Module08/requirements.txt` kini menyertakan `openai` (bersama `requests`, `chainlit`)
- Panduan sampel Chainlit diperjelas dan pemecahan masalah ditambahkan; resolusi impor melalui pengaturan ruang kerja

### Diperbaiki
- Masalah impor diatasi:
  - Perute tidak lagi bergantung pada `utils` modul yang tidak ada; fungsi disertakan langsung
  - Koordinator menggunakan impor relatif (`from .specialists import ...`) dan dipanggil melalui jalur modul
  - VS Code/Konfigurasi Pylance untuk me-resolusi `chainlit` dan impor paket
- Memperbaiki salah ketik kecil di `STUDY_GUIDE.md` dan menambahkan cakupan Modul 08

### Dihapus
- Menghapus `Module08/infra/obs.py` yang tidak digunakan dan menghapus direktori `infra/` yang kosong; pola observabilitas tetap tersedia sebagai opsi dalam dokumentasi

### Dipindahkan
- Menggabungkan demo Modul 08 di bawah `Module08/samples` dengan folder bernomor sesuai sesi
  - Memindahkan aplikasi Chainlit ke `samples/04`
  - Memindahkan agen ke `samples/05` dan menambahkan berkas `__init__.py` untuk resolusi paket

### Dokumentasi
- Dokumentasi sesi Modul 08 dan semua README sampel diperkaya dengan referensi Microsoft Learn dan vendor tepercaya
- `Module08/README.md` diperbarui dengan Ikhtisar Sampel, konfigurasi perute, dan kiat validasi
- `Module07/README.md` Bagian Windows Foundry Local divalidasi berdasarkan dokumentasi Learn
- `STUDY_GUIDE.md` diperbarui:
  - Menambahkan Modul 08 ke ikhtisar, jadwal, dan pelacak progres
  - Menambahkan bagian Referensi yang lengkap (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Historis (ringkasan)
- Arsitektur kursus dan modul ditetapkan (Modul 01–07)
- Modernisasi konten secara iteratif, standardisasi pemformatan, dan penambahan studi kasus
- Memperluas cakupan kerangka kerja pengoptimalan (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Belum dirilis / Backlog (usulan)
- Uji asap opsional per sampel untuk memvalidasi ketersediaan Foundry Local
- Tinjau terjemahan agar selaras dengan referensi model (misalnya, `phi-4-mini`) jika sesuai
- Tambahkan konfigurasi pyright minimal jika tim lebih menyukai aturan ketat di seluruh ruang kerja

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->