# Bab 04: Konversi Format Model dan Kuantisasi - Ikhtisar Bab

Kemunculan EdgeAI menjadikan konversi format model dan kuantisasi teknologi penting untuk menerapkan kemampuan pembelajaran mesin canggih pada perangkat dengan sumber daya terbatas. Bab komprehensif ini memberikan panduan lengkap untuk memahami, menerapkan, dan mengoptimalkan model bagi skenario penerapan di edge.

## 📚 Struktur Bab dan Jalur Pembelajaran

Bab ini disusun menjadi tujuh bagian bertahap, masing-masing dibangun di atas bagian sebelumnya untuk membentuk pemahaman komprehensif tentang pengoptimalan model untuk komputasi edge:

---

## [Bagian 1: Dasar-Dasar Konversi Format Model dan Kuantisasi](./01.Introduce.md)

### 🎯 Ikhtisar
Bagian dasar ini menetapkan kerangka teoretis untuk pengoptimalan model di lingkungan komputasi edge, mencakup rentang kuantisasi dari presisi 1-bit hingga 8-bit serta strategi utama konversi format.

**Topik Utama:**
- Kerangka klasifikasi presisi (presisi ultra-rendah, rendah, sedang)
- Keunggulan dan kasus penggunaan format GGUF dan ONNX
- Manfaat kuantisasi untuk efisiensi operasional dan fleksibilitas penerapan
- Tolok ukur kinerja dan perbandingan jejak memori

**Hasil Pembelajaran:**
- Memahami rentang dan klasifikasi kuantisasi
- Mengidentifikasi teknik konversi format yang sesuai
- Mempelajari strategi pengoptimalan tingkat lanjut untuk penerapan edge

---

## [Bagian 2: Panduan Implementasi Llama.cpp](./02.Llamacpp.md)

### 🎯 Ikhtisar
Tutorial komprehensif untuk mengimplementasikan Llama.cpp, kerangka kerja C++ andal yang memungkinkan inferensi Large Language Model secara efisien dengan penyiapan minimal pada beragam konfigurasi perangkat keras.

**Topik Utama:**
- Instalasi pada platform Windows, macOS, dan Linux
- Konversi format GGUF dan berbagai tingkat kuantisasi (Q2_K hingga Q8_0)
- Akselerasi perangkat keras dengan CUDA, Metal, OpenCL, dan Vulkan
- Integrasi Python dan strategi penerapan produksi

**Hasil Pembelajaran:**
- Menguasai instalasi lintas platform dan kompilasi dari kode sumber
- Menerapkan teknik kuantisasi dan pengoptimalan model
- Menerapkan model dalam mode server dengan integrasi REST API

---

## [Bagian 3: Rangkaian Pengoptimalan Microsoft Olive](./03.MicrosoftOlive.md)

### 🎯 Ikhtisar
Eksplorasi Microsoft Olive, perangkat pengoptimalan model yang mempertimbangkan perangkat keras dengan lebih dari 40 komponen pengoptimalan bawaan, yang dirancang untuk penerapan model tingkat perusahaan di berbagai platform perangkat keras.

**Topik Utama:**
- Fitur pengoptimalan otomatis dengan kuantisasi dinamis dan statis
- Kecerdasan yang mempertimbangkan perangkat keras untuk penerapan CPU, GPU, dan NPU
- Dukungan untuk model populer (Llama, Phi, Qwen, Gemma) langsung tersedia
- Integrasi perusahaan dengan Azure ML dan alur kerja produksi

**Hasil Pembelajaran:**
- Memanfaatkan pengoptimalan otomatis untuk berbagai arsitektur model
- Menerapkan strategi penerapan lintas platform
- Membangun alur pengoptimalan yang siap untuk kebutuhan perusahaan

---

## [Bagian 4: Rangkaian Pengoptimalan OpenVINO Toolkit](./04.openvino.md)

### 🎯 Ikhtisar
Eksplorasi komprehensif OpenVINO toolkit dari Intel, platform sumber terbuka untuk menerapkan solusi AI berkinerja tinggi di lingkungan cloud, lokal, dan edge, dengan Neural Network Compression Framework tingkat lanjut (NNCF) .

**Topik Utama:**
- Penerapan lintas platform dengan akselerasi perangkat keras (CPU, GPU, VPU, akselerator AI)
- Neural Network Compression Framework (NNCF) untuk kuantisasi dan pemangkasan tingkat lanjut
- OpenVINO GenAI untuk pengoptimalan dan penerapan large language model
- Kemampuan server model tingkat perusahaan dan strategi penerapan yang dapat diskalakan

**Hasil Pembelajaran:**
- Menguasai alur kerja konversi dan pengoptimalan model OpenVINO
- Menerapkan teknik kuantisasi tingkat lanjut dengan NNCF
- Menerapkan model yang dioptimalkan di berbagai platform perangkat keras dengan Model Server

---

## [Bagian 5: Pendalaman Kerangka Kerja Apple MLX](./05.AppleMLX.md)

### 🎯 Ikhtisar
Pembahasan komprehensif Apple MLX, kerangka kerja revolusioner yang dirancang khusus untuk pembelajaran mesin yang efisien pada Apple Silicon, dengan penekanan pada kemampuan Large Language Model dan penerapan lokal.

**Topik Utama:**
- Keunggulan arsitektur memori terpadu dan Metal Performance Shaders
- Dukungan untuk model LLaMA, Mistral, Phi-3, Qwen, dan Code Llama
- Penyempurnaan LoRA untuk kustomisasi model yang efisien
- Integrasi Hugging Face dan dukungan kuantisasi (4-bit dan 8-bit)

**Hasil Pembelajaran:**
- Menguasai pengoptimalan Apple Silicon untuk penerapan LLM
- Menerapkan teknik penyempurnaan dan kustomisasi model
- Membangun aplikasi AI perusahaan dengan fitur privasi yang ditingkatkan

---

## [Bagian 6: Sintesis Alur Kerja Pengembangan Edge AI](./06.workflow-synthesis.md)

### 🎯 Ikhtisar
Sintesis komprehensif seluruh kerangka pengoptimalan menjadi alur kerja terpadu, matriks keputusan, dan praktik terbaik untuk penerapan Edge AI siap produksi di berbagai platform dan kasus penggunaan, termasuk lingkungan seluler, desktop, dan cloud.

**Topik Utama:**
- Arsitektur alur kerja terpadu yang mengintegrasikan beberapa kerangka pengoptimalan
- Pohon keputusan pemilihan kerangka kerja dan analisis kompromi kinerja
- Validasi kesiapan produksi dan strategi penerapan yang komprehensif
- Strategi antisipasi masa depan untuk perangkat keras dan arsitektur model baru

**Hasil Pembelajaran:**
- Menguasai pemilihan kerangka kerja secara sistematis berdasarkan persyaratan dan batasan
- Menerapkan pipeline Edge AI tingkat produksi dengan pemantauan komprehensif
- Merancang alur kerja adaptif yang berkembang seiring teknologi dan persyaratan baru

---

## [Bagian 7: Rangkaian Pengoptimalan Qualcomm QNN](./07.QualcommQNN.md)

### 🎯 Ikhtisar
Eksplorasi komprehensif Qualcomm QNN (Qualcomm Neural Network), kerangka kerja inferensi AI terpadu yang dirancang untuk memanfaatkan arsitektur komputasi heterogen Qualcomm, termasuk Hexagon NPU, Adreno GPU, dan Kryo CPU, guna mencapai kinerja dan efisiensi energi maksimal pada perangkat seluler dan edge.

**Topik Utama:**
- Komputasi heterogen dengan akses terpadu ke NPU, GPU, dan CPU
- Pengoptimalan yang mempertimbangkan perangkat keras untuk platform Snapdragon dengan distribusi beban kerja cerdas
- Teknik kuantisasi tingkat lanjut (INT8, INT16, presisi campuran) untuk penerapan seluler
- Inferensi hemat daya yang dioptimalkan untuk perangkat bertenaga baterai dan aplikasi waktu nyata

**Hasil Pembelajaran:**
- Menguasai akselerasi perangkat keras Qualcomm untuk penerapan AI seluler
- Menerapkan strategi pengoptimalan hemat daya untuk komputasi edge
- Menerapkan model siap produksi di seluruh ekosistem Qualcomm dengan kinerja optimal

---

## 🎯 Hasil Pembelajaran Bab

Setelah menyelesaikan bab komprehensif ini, pembaca akan memperoleh:

### **Penguasaan Teknis**
- Pemahaman mendalam tentang rentang kuantisasi dan penerapan praktisnya
- Pengalaman langsung dengan berbagai kerangka pengoptimalan
- Keterampilan penerapan produksi untuk lingkungan komputasi edge

### **Pemahaman Strategis**
- Kemampuan memilih pengoptimalan yang mempertimbangkan perangkat keras
- Pengambilan keputusan yang matang terkait kompromi kinerja
- Strategi penerapan dan pemantauan siap perusahaan

### **Tolok Ukur Kinerja**

| Kerangka kerja | Kuantisasi | Penggunaan Memori | Peningkatan Kecepatan | Kasus Penggunaan |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4GB | 2-3x | Penerapan lintas platform |
| Olive | INT4 | pengurangan 60-75% | 2-6x | Alur kerja perusahaan |
| OpenVINO | INT8/INT4 | pengurangan 50-75% | 2-5x | Pengoptimalan perangkat keras Intel |
| QNN | INT8/INT4 | pengurangan 50-80% | 5-15x | Seluler Qualcomm/edge |
| MLX | 4-bit | ~4GB | 2-4x | Pengoptimalan Apple Silicon |

## 🚀 Langkah Berikutnya dan Aplikasi Tingkat Lanjut

- [Lab opsional: Jalankan model bahasa terkuantisasi pada NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Jalankan model GGUF terkuantisasi pada CPU ARM64 dengan llama.cpp dan coba
  tolok ukur ONNX terpisah dengan pengaturan penyedia CPU dan Neutron.

Bab ini memberikan landasan lengkap untuk:
- Pengembangan model khusus untuk domain tertentu
- Riset pengoptimalan AI edge
- Pengembangan aplikasi AI komersial
- Penerapan AI edge perusahaan berskala besar

Pengetahuan dari tujuh bagian ini menyediakan perangkat yang komprehensif untuk menavigasi lanskap pengoptimalan dan penerapan model AI edge yang berkembang pesat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->