# Log perubahan

Semua perubahan penting pada EdgeAI for Beginners didokumenkan di sini. Projek ini menggunakan entri berasaskan tarikh dan gaya Keep a Changelog (Ditambah, Diubah, Dibaiki, Dibuang, Dokumen, Dipindahkan).

## 2026-12-13

### Diubah
- Memindahkan contoh awan Azure daripada `2024-08-01-preview` endpoint bertarikh kepada API Microsoft Foundry Models v1 yang tersedia secara umum di `/openai/v1/`.
- Mengemas kini versi minimum SDK OpenAI Python kepada 3.68.0 dalam keperluan kursus dan contoh pemasangan.
- Mendokumentasikan bahawa Foundry Local ialah produk GA, manakala pakej SDK Python semasanya masih Alpha di PyPI dan CLI-nya masih Preview; kursus mengekalkan pin pakej Python terkini kerana tiada keluaran SDK Python GA yang disahkan.
- Mengemas kini pin kebergantungan Workshop kepada keluaran terbaharu yang menyokong minimum Python 3.11 kursus: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 dan Rich 15.0.0. NumPy 2.5 dan scikit-learn 1.10 memerlukan Python 3.12.
- Mengemas kini `requests` pin Module08 kepada 2.34.2.
- Memindahkan sampel RAGAS Sesi 2 Workshop dan buku nota daripada `ragas.metrics` instance yang tidak digunakan lagi dan panggilan `evaluate()` kepada `ragas.metrics.collections` dengan `llm_factory`.
- Mengemas kini contoh LangChain dan Semantic Kernel sampel 10 Module08 kepada LangChain 1.x `create_agent` serta `async_client` argumen kata kunci Semantic Kernel `kernel.invoke` dan menaikkan minimum keperluan yang sepadan.

### Dibuang
- Membuang `asyncio` backport PyPI yang tidak digunakan lagi daripada sampel 09 dan 10 Module08; `asyncio` disertakan bersama Python.
- Membuang kebergantungan `langchain-community` yang tidak digunakan daripada sampel 10 Module08.

## 2026-12-12

### Diubah
- Mengemas kini contoh CLI Foundry Local untuk menggunakan `foundry run`, `foundry server`semasa, serta arahan cache model/.
- Menjelaskan bahawa Foundry Local menetapkan port dinamik dan sampel perlu menggunakan endpoint yang ditunjukkan oleh `foundry server status`.
- Membuang dakwaan agregat yang tidak disokong tentang tempoh kursus dan prestasi Phi Silica.
- Mengemas kini panduan Gemma dan Qwen untuk membezakan pemberat model yang tersedia daripada syarat lesen serta merujuk kad model semasa.

### Dibaiki
- Membetulkan pemadanan import skrip pengesahan Workshop dan ralat sintaks Python.
- Mengemas kini pelaksana smoke test Workshop supaya memanggil sampel sebagai modul dan menggunakan arahan status Foundry Local semasa.
- Membetulkan linter CLI Markdown supaya membenarkan arahan `foundry model info`, `download`yang disokong, serta `unload` memulihkan contoh bahasa Inggerisnya dan menambah ujian regresi.
- Mengemas kini kebergantungan Chainlit sampel sembang Module08 kepada keluaran bertampal semasa.

## 2025-10-30

### Ditambah - Penambahbaikan Menyeluruh Ejen AI Module06
- **Integrasi Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Bahagian lengkap tentang Microsoft Agent Framework untuk pembangunan ejen yang sedia produksi
  - Corak integrasi terperinci dengan Foundry Local untuk penggunaan di edge
  - Contoh orkestrasi berbilang ejen dengan model SLM khusus
  - Corak penggunaan perusahaan dengan pengurusan sumber dan pemantauan
  - Ciri keselamatan dan pematuhan untuk sistem ejen edge
  - Contoh pelaksanaan dunia sebenar (peruncitan, penjagaan kesihatan, khidmat pelanggan)

- **Strategi Penggunaan SLM Produksi**:
  - **Foundry Local**: Dokumentasi runtime AI edge gred perusahaan yang lengkap, termasuk pemasangan, konfigurasi dan corak produksi
  - **Ollama**: Penggunaan berfokuskan komuniti yang dipertingkat dengan pemantauan menyeluruh dan pengurusan model
  - **VLLM**: Enjin inferens berprestasi tinggi dengan teknik pengoptimuman lanjutan dan ciri perusahaan
  - Senarai semak penggunaan produksi dan jadual perbandingan untuk ketiga-tiga platform

- **Penambahbaikan Rangka Kerja SLM Dioptimumkan untuk Edge**:
  - **ONNX Runtime**: Bahagian baharu yang menyeluruh untuk penggunaan ejen SLM merentas platform
  - Corak penggunaan sejagat merentas Windows, Linux, macOS, iOS dan Android
  - Pilihan pecutan perkakasan (CPU, GPU, NPU) dengan pengesanan automatik
  - Ciri sedia produksi dan pengoptimuman khusus ejen
  - Contoh pelaksanaan lengkap dengan integrasi Microsoft Agent Framework

- **Rujukan dan Bacaan Lanjut**:
  - Pustaka sumber menyeluruh dengan lebih 100 sumber berwibawa
  - Kertas penyelidikan teras tentang ejen AI dan Model Bahasa Kecil
  - Dokumentasi rasmi untuk semua rangka kerja dan alat utama
  - Laporan industri, analisis pasaran dan penanda aras teknikal
  - Sumber pendidikan, persidangan dan forum komuniti
  - Piawaian, spesifikasi dan rangka kerja pematuhan

### Diubah - Pemodenan Kandungan Module06
- **Hasil Pembelajaran yang Dipertingkat**: Menambah penguasaan Microsoft Agent Framework dan keupayaan penggunaan edge
- **Fokus Produksi**: Beralih daripada panduan konseptual kepada panduan sedia pelaksanaan dengan contoh produksi
- **Contoh Kod**: Mengemas kini semua contoh untuk menggunakan corak SDK moden dan amalan terbaik
- **Corak Seni Bina**: Menambah seni bina ejen hierarki dan penyelarasan edge-ke-awan
- **Pengoptimuman Prestasi**: Dipertingkat dengan pengurusan sumber dan saranan penskalaan automatik

### Dokumen - Penambahbaikan Struktur Module06
- **Liputan Agent Framework yang Menyeluruh**: Daripada konsep asas hingga penggunaan perusahaan
- **Strategi Penggunaan Produksi**: Panduan lengkap untuk Foundry Local, Ollama dan VLLM
- **Pengoptimuman Merentas Platform**: Menambah ONNX Runtime untuk penggunaan sejagat
- **Pustaka Sumber**: Rujukan meluas untuk pembelajaran dan pelaksanaan berterusan

### Ditambah - Dokumentasi Model Context Protocol Module06 (MCP) Kemas Kini Dokumentasi
- **Pemodenan Pengenalan MCP** (`Module06/03.IntroduceMCP.md`):
  - Dikemas kini dengan spesifikasi MCP terkini daripada modelcontextprotocol.io (versi 2025-06-18)
  - Menambah analogi USB-C rasmi untuk sambungan aplikasi AI yang piawai
  - Mengemas kini bahagian seni bina dengan reka bentuk dua lapisan rasmi (Lapisan Data + Lapisan Pengangkutan)
  - Menambah baik dokumentasi primitif teras dengan primitif pelayan (Alat, Sumber, Gesaan) dan primitif klien (Persampelan, Elisitasi, Pengelogan)

- **Rujukan dan Sumber MCP Menyeluruh**:
  - Menambah **MCP untuk Pemula** pautan (https://aka.ms/mcp-for-beginners) 
  - Dokumentasi dan spesifikasi MCP rasmi (modelcontextprotocol.io)
  - Sumber pembangunan termasuk MCP Inspector dan pelaksanaan rujukan
  - Piawaian teknikal (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Ditambah - Integrasi Qualcomm QNN Module04
- **Bahagian 7 Baharu: Suite Pengoptimuman Qualcomm QNN** (`Module04/05.QualcommQNN.md`):
  - Panduan menyeluruh lebih 400 baris tentang rangka kerja inferens AI terpadu Qualcomm
  - Liputan terperinci tentang pengkomputeran heterogen (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Pengoptimuman berpandukan perkakasan untuk platform Snapdragon dengan pengagihan beban kerja pintar
  - Teknik kuantisasi lanjutan (INT8, INT16, ketepatan campuran) untuk penggunaan mudah alih
  - Pengoptimuman inferens cekap kuasa untuk peranti berkuasa bateri dan aplikasi masa nyata
  - Panduan pemasangan lengkap dengan persediaan QNN SDK dan konfigurasi persekitaran
  - Contoh praktikal: penukaran PyTorch kepada QNN, pengoptimuman berbilang bahagian belakang, penjanaan binari konteks
  - Corak penggunaan lanjutan: konfigurasi bahagian belakang tersuai, kuantisasi dinamik, pemprofilan prestasi
  - Bahagian penyelesaian masalah yang menyeluruh dan sumber komuniti

- **Struktur Module04 yang dipertingkat**:
  - Mengemas kini README.md untuk merangkumi 7 bahagian berperingkat (sebelum ini 6)
  - Menambah Qualcomm QNN pada jadual penanda aras prestasi (Peningkatan kelajuan 5-15x, pengurangan memori 50-80%)
  - Hasil pembelajaran menyeluruh untuk penggunaan AI mudah alih dan pengoptimuman kuasa

### Diubah - Kemas Kini Dokumentasi Module04
- **Penambahbaikan dokumentasi Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Menambah bahagian menyeluruh "Repositori Resipi Olive" yang merangkumi lebih 100 resipi pengoptimuman prabina
  - Liputan terperinci tentang keluarga model yang disokong (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Contoh penggunaan praktikal untuk penyesuaian resipi dan sumbangan komuniti
  - Dipertingkat dengan penanda aras prestasi dan panduan integrasi

- **Penyusunan semula bahagian dalam Module04**:
  - Apple MLX dipindahkan ke Bahagian 5 (sebelum ini Bahagian 6)
  - Sintesis Aliran Kerja dipindahkan ke Bahagian 6 (sebelum ini Bahagian 7)  
  - Qualcomm QNN diletakkan sebagai Bahagian 7 (mudah alih khusus/fokus edge)
  - Mengemas kini semua rujukan fail dan pautan navigasi dengan sewajarnya

### Dibaiki - Pengesahan Sampel Workshop
- **chat_bootstrappengesahan dan pembaikan .py**:
  - Membaiki pernyataan import yang rosak (`util.util.workshop_utils` → `util.workshop_utils`)
  - Mencipta `__init__.py` yang tiada dalam pakej util untuk penyelesaian modul Python yang betul
  - Memasang kebergantungan yang diperlukan (openai, foundry-local-sdk) dalam persekitaran conda
  - Berjaya mengesahkan pelaksanaan sampel dengan gesaan lalai dan tersuai
  - Mengesahkan integrasi dengan perkhidmatan Foundry Local dan pemuatan model (phi-4-mini dengan pengoptimuman CUDA)

### Dokumen - Kemas Kini Panduan Menyeluruh
- **Penstrukturan semula lengkap README.md Module04**:
  - Menambah Qualcomm QNN sebagai rangka kerja pengoptimuman utama bersama OpenVINO, Olive, MLX
  - Mengemas kini hasil pembelajaran bab agar merangkumi penggunaan AI mudah alih dan pengoptimuman kuasa
  - Menambah baik jadual perbandingan prestasi dengan metrik QNN dan kes penggunaan mudah alih/edge
  - Mengekalkan perkembangan logik daripada penyelesaian perusahaan kepada pengoptimuman khusus platform

- **Rujukan silang dan navigasi**:
  - Mengemas kini semua pautan dalaman dan rujukan fail untuk penomboran bahagian baharu
  - Menambah baik huraian sintesis aliran kerja agar merangkumi persekitaran mudah alih, desktop dan awan
  - Menambah pautan sumber menyeluruh untuk ekosistem pembangun Qualcomm

## 2025-10-08

### Ditambah - Kemas Kini Menyeluruh Workshop
- **Penulisan semula lengkap README.md Workshop**:
  - Menambah pengenalan menyeluruh yang menerangkan nilai tawaran Edge AI (privasi, prestasi, kos)
  - Mencipta 6 objektif pembelajaran teras dengan kompetensi terperinci
  - Menambah jadual hasil pembelajaran dengan serahan dan matriks kompetensi
  - Menyertakan bahagian kemahiran sedia kerjaya yang relevan kepada industri
  - Menambah panduan mula pantas dengan prasyarat dan persediaan 3 langkah
  - Mencipta jadual sumber untuk sampel Python (8 fail dengan masa pelaksanaan)
  - Menambah jadual buku nota Jupyter (8 buku nota dengan penarafan kesukaran)
  - Mencipta jadual dokumentasi (7 dokumen utama dengan panduan "Bila Digunakan")
  - Menambah saranan laluan pembelajaran untuk tahap kemahiran berbeza

- **Infrastruktur pengesahan dan pengujian Workshop**:
  - Mencipta `scripts/validate_samples.py` - Alat pengesahan menyeluruh untuk sintaks, import dan amalan terbaik
  - Mencipta `scripts/test_samples.py` - Pelaksana smoke test untuk semua sampel Python
  - Menambah dokumentasi pengesahan kepada `scripts/README.md`

- **Dokumentasi menyeluruh**:
  - Mencipta `SAMPLES_UPDATE_SUMMARY.md` - Panduan terperinci lebih 400 baris yang merangkumi semua penambahbaikan
  - Mencipta `UPDATE_COMPLETE.md` - Ringkasan eksekutif tentang penyelesaian kemas kini
  - Mencipta `QUICK_REFERENCE.md` - Kad rujukan pantas untuk Workshop

### Diubah - Pemodenan Sampel Python Workshop
- **Kesemua 8 sampel Python dikemas kini dengan amalan terbaik**:
  - Pengendalian ralat dipertingkat dengan blok try-except di sekeliling semua operasi I/O
  - Menambah petunjuk jenis dan docstring yang menyeluruh
  - Melaksanakan corak [INFO]/[ERROR]/[RESULT] pengelogan yang konsisten
  - Melindungi import pilihan dengan petunjuk pemasangan
  - Menambah baik maklum balas pengguna dalam semua sampel

- **session01/chat_bootstrap.py**:
  - Mempertingkat pemulaan klien dengan mesej ralat yang menyeluruh
  - Menambah baik pengendalian ralat penstriman dengan pengesahan cebisan
  - Menambah baik pengendalian pengecualian sekiranya perkhidmatan tidak tersedia

- **session02/rag_pipeline.py**:
  - Menambah pengawal import untuk sentence-transformers berserta petunjuk pemasangan
  - Mempertingkat pengendalian ralat bagi operasi pembenaman dan penjanaan
  - Menambah baik pemformatan output dengan hasil berstruktur

- **session02/rag_eval_ragas.py**:
  - Melindungi import pilihan (ragas, datasets) dengan mesej ralat yang mesra pengguna
  - Menambah pengendalian ralat untuk metrik penilaian
  - Mempertingkat pemformatan output untuk hasil penilaian

- **session03/benchmark_oss_models.py**:
  - Melaksanakan kemerosotan terkawal (terus berjalan apabila model gagal)
  - Menambah pelaporan kemajuan terperinci dan pengendalian ralat bagi setiap model
  - Mempertingkat pengiraan statistik dengan pemulihan ralat yang menyeluruh

- **session04/model_compare.py**:
  - Menambah petunjuk jenis (Jenis pulangan Tuple)
  - Mempertingkat pemformatan output dengan hasil JSON berstruktur
  - Melaksanakan pengendalian ralat bagi setiap model berserta pemulihan

- **session05/agents_orchestrator.py**:
  - Menambah baik Agent.act() dengan docstring yang menyeluruh
  - Menambah pengendalian ralat saluran paip dengan pengelogan peringkat demi peringkat
  - Menambah baik pengurusan memori dan penjejakan keadaan

- **session06/models_router.py**:
  - Menambah baik dokumentasi fungsi bagi semua komponen penghalaan
  - Menambah pengelogan terperinci dalam fungsi() route
  - Menambah baik output ujian dengan hasil berstruktur

- **session06/models_pipeline.py**:
  - Menambah pengendalian ralat pada fungsi bantuan() sembang
  - Mempertingkat saluran paip() dengan pengelogan peringkat dan pelaporan kemajuan
  - Menambah baik fungsi utama() dengan pemulihan ralat yang menyeluruh

### Dokumen - Penambahbaikan Dokumentasi Workshop
- Mengemas kini README.md utama dengan bahagian Workshop yang mengetengahkan laluan pembelajaran amali
- Menambah baik STUDY_GUIDE.md dengan bahagian Workshop yang menyeluruh termasuk:
  - Objektif pembelajaran dan bidang tumpuan kajian
  - Soalan penilaian kendiri
  - Latihan amali dengan anggaran masa
  - Peruntukan masa untuk pembelajaran intensif dan separuh masa
  - Menambah Workshop pada templat penjejakan kemajuan
- Mengemas kini panduan peruntukan masa daripada 20 jam kepada 30 jam (termasuk Workshop)
- Menambah huraian sampel Workshop dan hasil pembelajaran pada README

### Dibaiki
- Menyelesaikan corak pengendalian ralat yang tidak konsisten merentas sampel Workshop
- Membaiki ralat import kebergantungan pilihan dengan pengawal yang betul
- Membetulkan petunjuk jenis yang tiada dalam fungsi kritikal
- Menangani maklum balas pengguna yang tidak mencukupi dalam senario ralat
- Membaiki isu pengesahan dengan infrastruktur pengujian menyeluruh

---

## 2025-09-23

### Diubah - Pemodenan Utama Modul 08
- **Penjajaran menyeluruh dengan corak repositori Microsoft Foundry-Local**
  - Mengemas kini semua contoh kod supaya menggunakan `FoundryLocalManager` dan integrasi OpenAI SDK
  - Menggantikan panggilan manual yang telah ditamatkan dengan `requests` panggilan SDK yang betul
  - Menyelaraskan corak pelaksanaan dengan dokumentasi dan contoh rasmi Microsoft

- **Pemodenan 05.AIPoweredAgents.md**:
  - Mengemas kini orkestrasi berbilang ejen agar menggunakan corak SDK moden
  - Mempertingkat pelaksanaan penyelaras dengan ciri lanjutan (gelung maklum balas, pemantauan prestasi)
  - Menambahkan pengendalian ralat menyeluruh dan pemeriksaan kesihatan perkhidmatan
  - Mengintegrasikan rujukan yang betul kepada sampel setempat (`samples/05/multi_agent_orchestration.ipynb`)
  - Mengemas kini contoh panggilan fungsi agar menggunakan `tools` parameter dan bukannya `functions`
  - yang telah ditamatkan

- **Penulisan semula menyeluruh 06.ModelsAsTools.md**:
  - Menggantikan daftar alat asas dengan pelaksanaan penghala model pintar
  - Menambahkan pemilihan model berasaskan kata kunci untuk jenis tugas yang berbeza (umum, penaakulan, kod, kreatif)
  - Mengintegrasikan konfigurasi berasaskan persekitaran dengan penetapan model yang fleksibel
  - Dipertingkat dengan pemantauan kesihatan perkhidmatan dan pengendalian ralat yang menyeluruh
  - Menambahkan corak penggunaan pengeluaran dengan pemantauan permintaan dan penjejakan prestasi
  - Diselaraskan dengan pelaksanaan setempat dalam `samples/06/router.py` dan `samples/06/model_router.ipynb`

- **Penambahbaikan struktur dokumentasi**:
  - Menambahkan bahagian gambaran keseluruhan yang mengetengahkan pemodenan dan penjajaran SDK
  - Dipertingkat dengan emoji dan pemformatan yang lebih baik untuk kebolehbacaan yang lebih tinggi
  - Menambahkan rujukan yang betul kepada fail sampel setempat di seluruh dokumentasi
  - Menyertakan panduan pelaksanaan sedia untuk pengeluaran dan amalan terbaik

### Ditambahkan
- Bahagian gambaran keseluruhan menyeluruh dalam fail Modul 08 yang mengetengahkan integrasi SDK moden
- Sorotan seni bina yang memaparkan ciri lanjutan (sistem berbilang ejen, penghalaan pintar)
- Rujukan terus kepada pelaksanaan sampel setempat untuk pengalaman amali
- Panduan penggunaan pengeluaran dengan corak pemantauan dan pengendalian ralat
- Contoh buku nota Jupyter interaktif dengan ciri lanjutan dan penanda aras

### Dibaiki
- Percanggahan penjajaran antara dokumentasi dengan pelaksanaan sampel sebenar
- Corak penggunaan SDK yang lapuk di seluruh Modul 08
- Ketiadaan rujukan kepada pustaka sampel setempat yang menyeluruh
- Pendekatan pelaksanaan yang tidak konsisten merentas bahagian yang berlainan

---

## 2025-09-18

### Ditambahkan
- Modul 08: Microsoft Foundry Local – Kit Alat Pembangun Lengkap
  - Enam sesi: persediaan, integrasi Azure AI Foundry, model sumber terbuka, demo terkini, ejen dan model sebagai alat
  - Sampel yang boleh dijalankan di bawah `Module08/samples/01`–`06` dengan arahan Windows cmd
    - `01` sembang pantas REST (`chat_quickstart.py`)
    - `02` panduan mula pantas SDK dengan OpenAI/sokongan Foundry Local dan Azure OpenAI (`sdk_quickstart.py`)
    - `03` senarai dan penanda aras CLI (`list_and_bench.cmd`)
    - `04` demo Chainlit (`app.py`)
    - `05` orkestrasi berbilang ejen (`python -m samples.05.agents.coordinator`)
    - `06` penghala Model-sebagai-Alat (`router.py`)
- Sokongan Azure OpenAI dalam sampel SDK Sesi 2 dengan konfigurasi pemboleh ubah persekitaran
- `.vscode/settings.json` untuk menunjuk ke `Module08/.venv` dan meningkatkan resolusi analisis Python
- `.env` dengan `PYTHONPATH` petunjuk untuk VS Code/kesedaran Pylance

### Diubah
- Model lalai dikemas kini kepada `phi-4-mini` di seluruh dokumentasi dan sampel Modul 08; baki sebutan `phi-3.5` dalam Modul 08 dialih keluar
- Penghala (`Module08/samples/06/router.py`) penambahbaikan:
  - Penemuan titik akhir melalui `foundry service status` dengan penghuraian regex
  - `/v1/models` pemeriksaan kesihatan semasa permulaan
  - Daftar model yang boleh dikonfigurasi melalui persekitaran (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Keperluan dikemas kini: `Module08/requirements.txt` kini merangkumi `openai` (bersama `requests`, `chainlit`)
- Panduan sampel Chainlit diperjelas dan penyelesaian masalah ditambahkan; resolusi import melalui tetapan ruang kerja

### Dibaiki
- Isu import diselesaikan:
  - Penghala tidak lagi bergantung pada `utils` modul yang tidak wujud; fungsi disertakan sebaris
  - Penyelaras menggunakan import relatif (`from .specialists import ...`) dan dipanggil melalui laluan modul
  - VS Code/Konfigurasi Pylance untuk menyelesaikan `chainlit` dan import pakej
- Kesilapan taip kecil dalam `STUDY_GUIDE.md` dibetulkan dan liputan Modul 08 ditambahkan

### Dialih keluar
- Memadamkan `Module08/infra/obs.py` yang tidak digunakan dan mengalih keluar direktori `infra/` kosong; corak kebolehcerapan dikekalkan sebagai pilihan dalam dokumentasi

### Dipindahkan
- Demo Modul 08 disatukan di bawah `Module08/samples` dengan folder bernombor mengikut sesi
  - Memindahkan aplikasi Chainlit ke `samples/04`
  - Memindahkan ejen ke `samples/05` dan menambahkan fail `__init__.py` untuk resolusi pakej

### Dokumentasi
- Dokumentasi sesi Modul 08 dan semua README sampel diperkaya dengan rujukan Microsoft Learn dan vendor yang dipercayai
- `Module08/README.md` dikemas kini dengan Gambaran Keseluruhan Sampel, konfigurasi penghala dan petua pengesahan
- `Module07/README.md` Bahagian Windows Foundry Local disahkan berdasarkan dokumentasi Learn
- `STUDY_GUIDE.md` dikemas kini:
  - Modul 08 ditambahkan pada gambaran keseluruhan, jadual dan penjejak kemajuan
  - Bahagian Rujukan yang menyeluruh ditambahkan (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Sejarah (ringkasan)
- Seni bina kursus dan modul diwujudkan (Modul 01–07)
- Pemodenan kandungan secara berulang, penyeragaman pemformatan dan penambahan kajian kes
- Liputan rangka kerja pengoptimuman diperluas (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Belum dikeluarkan / Tunggakan (cadangan)
- Ujian asap pilihan bagi setiap sampel untuk mengesahkan ketersediaan Foundry Local
- Semak terjemahan agar rujukan model selaras (cth., `phi-4-mini`) jika sesuai
- Tambahkan konfigurasi pyright minimum jika pasukan memilih ketegasan di seluruh ruang kerja

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->