# Bab 03: Menerapkan Model Bahasa Kecil (SLM)

Bab komprehensif ini mengulas siklus hidup lengkap Model Bahasa Kecil (SLM) mulai dari penerapan, mencakup dasar teoretis, strategi implementasi praktis, dan solusi dalam kontainer yang siap produksi. Bab ini disusun dalam tiga bagian bertahap yang membawa pembaca dari konsep dasar hingga skenario penerapan tingkat lanjut.

## Struktur Bab dan Perjalanan Pembelajaran

### **[Bagian 1: Pembelajaran Lanjutan SLM - Dasar dan Optimasi](./01.SLMAdvancedLearning.md)**
Bagian pembuka ini menetapkan landasan teoretis untuk memahami Model Bahasa Kecil dan kepentingan strategisnya dalam penerapan AI edge. Bagian ini mencakup:

- **Kerangka Klasifikasi Parameter**: Pembahasan terperinci tentang kategori SLM, dari SLM Mikro (100 juta-1,4 miliar parameter) hingga SLM Sedang (14-30 miliar parameter), dengan fokus khusus pada model seperti Phi-4-mini-3.8B, seri Qwen3, dan Google Gemma3, termasuk persyaratan perangkat keras dan analisis jejak memori untuk setiap tingkatan model
- **Teknik Optimasi Tingkat Lanjut**: Cakupan menyeluruh metode kuantisasi menggunakan kerangka kerja Llama.cpp, Microsoft Olive, dan Apple MLX, termasuk kuantisasi BitNET 1-bit mutakhir dengan contoh kode praktis yang menunjukkan alur kerja kuantisasi dan hasil benchmarking
- **Strategi Akuisisi Model**: Analisis mendalam tentang ekosistem Hugging Face dan Katalog Model Azure AI Foundry untuk penerapan SLM tingkat perusahaan, dengan contoh kode untuk mengunduh model secara terprogram, memvalidasi, dan mengonversi formatnya
- **API Pengembang**: Contoh kode dalam Python, C++, dan C# yang menunjukkan cara memuat model, melakukan inferensi, dan mengintegrasikannya dengan kerangka kerja populer seperti PyTorch, TensorFlow, dan ONNX Runtime

Bagian dasar ini menekankan keseimbangan antara efisiensi operasional, fleksibilitas penerapan, dan efektivitas biaya yang menjadikan SLM ideal untuk skenario komputasi edge, dengan contoh kode praktis yang dapat langsung diterapkan pengembang dalam proyek mereka.

### **[Bagian 2: Penerapan di Lingkungan Lokal - Solusi yang Mengutamakan Privasi](./02.DeployingSLMinLocalEnv.md)**
Bagian kedua beralih dari teori ke implementasi praktis, dengan fokus pada strategi penerapan lokal yang mengutamakan kedaulatan data dan kemandirian operasional. Area utama meliputi:

- **Platform Universal Ollama**: Pembahasan menyeluruh tentang penerapan lintas platform dengan penekanan pada alur kerja yang ramah pengembang, pengelolaan siklus hidup model, dan penyesuaian melalui Modelfile, termasuk contoh lengkap integrasi REST API dan skrip otomatisasi CLI
- **Microsoft Foundry Local**: Solusi penerapan tingkat perusahaan dengan optimasi berbasis ONNX, integrasi Windows ML, dan fitur keamanan menyeluruh, dengan contoh kode C# dan Python untuk integrasi aplikasi native
- **Analisis Perbandingan**: Perbandingan kerangka kerja terperinci yang mencakup arsitektur teknis, karakteristik kinerja, dan panduan optimasi kasus penggunaan, dengan kode benchmark untuk mengevaluasi kecepatan inferensi dan penggunaan memori pada berbagai perangkat keras
- **Integrasi API**: Contoh aplikasi yang menunjukkan cara membangun layanan web, aplikasi obrolan, dan alur pemrosesan data menggunakan penerapan SLM lokal, dengan contoh kode dalam Node.js, Python Flask/FastAPI, dan ASP.NET Core
- **Kerangka Kerja Pengujian**: Pendekatan pengujian otomatis untuk jaminan kualitas model, termasuk contoh pengujian unit dan integrasi untuk implementasi SLM

Bagian ini memberikan panduan praktis bagi organisasi yang ingin menerapkan solusi AI yang menjaga privasi sekaligus mempertahankan kendali penuh atas lingkungan penerapannya, dengan contoh kode siap pakai yang dapat disesuaikan pengembang sesuai kebutuhan mereka.

### **[Bagian 3: Penerapan Cloud dalam Kontainer - Solusi Skala Produksi](./03.DeployingSLMinCloud.md)**
Bagian terakhir memuncak pada strategi penerapan dalam kontainer tingkat lanjut, dengan Phi-4-mini-instruct dari Microsoft sebagai studi kasus utama. Bagian ini mencakup:

- **Penerapan vLLM**: Optimasi inferensi berkinerja tinggi dengan API yang kompatibel dengan OpenAI, akselerasi GPU tingkat lanjut, dan konfigurasi kelas produksi, termasuk Dockerfile lengkap, manifes Kubernetes, dan parameter penyetelan kinerja
- **Orkestrasi Kontainer Ollama**: Alur kerja penerapan yang disederhanakan dengan Docker Compose, varian optimasi model, dan integrasi UI web, dengan contoh CI/CD untuk penerapan dan pengujian otomatis
- **Implementasi ONNX Runtime**: Penerapan yang dioptimalkan untuk edge dengan konversi model yang menyeluruh, strategi kuantisasi, dan kompatibilitas lintas platform, termasuk contoh kode terperinci untuk optimasi dan penerapan model
- **Pemantauan & Observabilitas**: Implementasi Prometheus/dasbor Grafana dengan metrik khusus untuk memantau kinerja SLM, termasuk konfigurasi pemberitahuan dan agregasi log
- **Penyeimbangan Beban & Penskalaan**: Contoh praktis strategi penskalaan horizontal dan vertikal dengan konfigurasi penskalaan otomatis berdasarkan CPU/pemanfaatan GPU dan pola permintaan
- **Pengerasan Keamanan**: Praktik terbaik keamanan kontainer, termasuk pengurangan hak istimewa, kebijakan jaringan, dan pengelolaan rahasia untuk kunci API serta kredensial akses model

Setiap pendekatan penerapan disajikan dengan contoh konfigurasi lengkap, prosedur pengujian, daftar periksa kesiapan produksi, dan templat infrastruktur sebagai kode yang dapat langsung diterapkan pengembang dalam alur kerja penerapan mereka.

## Capaian Pembelajaran Utama

Setelah menyelesaikan bab ini, pembaca akan menguasai:

1. **Pemilihan Model Strategis**: Memahami batas parameter dan memilih SLM yang sesuai berdasarkan keterbatasan sumber daya dan persyaratan kinerja
2. **Penguasaan Optimasi**: Menerapkan teknik kuantisasi tingkat lanjut di berbagai kerangka kerja untuk mencapai keseimbangan optimal antara kinerja dan efisiensi
3. **Fleksibilitas Penerapan**: Memilih antara solusi lokal yang berfokus pada privasi dan penerapan dalam kontainer yang dapat diskalakan, berdasarkan kebutuhan organisasi
4. **Kesiapan Produksi**: Mengonfigurasi sistem pemantauan, keamanan, dan penskalaan untuk penerapan SLM kelas perusahaan

## Fokus Praktis dan Penerapan di Dunia Nyata

Bab ini secara konsisten berorientasi praktis, dengan menyajikan:

- **Contoh Praktis**: Berkas konfigurasi lengkap, prosedur pengujian API, dan skrip penerapan
- **Benchmarking Kinerja**: Perbandingan terperinci mengenai kecepatan inferensi, penggunaan memori, dan persyaratan sumber daya
- **Pertimbangan Keamanan**: Praktik keamanan kelas perusahaan, kerangka kerja kepatuhan, dan strategi perlindungan data
- **Praktik Terbaik**: Panduan teruji di lingkungan produksi untuk pemantauan, penskalaan, dan pemeliharaan

## Perspektif Siap Menghadapi Masa Depan

Bab ini diakhiri dengan wawasan berorientasi masa depan tentang tren yang sedang berkembang, termasuk:

- Arsitektur model tingkat lanjut dengan rasio efisiensi yang lebih baik
- Integrasi perangkat keras yang lebih mendalam dengan akselerator AI khusus
- Perkembangan ekosistem menuju standardisasi dan interoperabilitas
- Pola adopsi perusahaan yang didorong oleh persyaratan privasi dan kepatuhan

Pendekatan komprehensif ini memastikan pembaca siap menghadapi tantangan penerapan SLM saat ini maupun perkembangan teknologi di masa mendatang, serta mengambil keputusan yang selaras dengan persyaratan dan keterbatasan spesifik organisasi mereka.

Bab ini berfungsi sebagai panduan praktis untuk implementasi segera sekaligus sumber strategis bagi perencanaan penerapan AI jangka panjang, dengan menekankan keseimbangan penting antara kapabilitas, efisiensi, dan keunggulan operasional yang menjadi ciri keberhasilan penerapan SLM.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->