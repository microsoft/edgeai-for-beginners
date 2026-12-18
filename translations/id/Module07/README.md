# Bab 07: Contoh EdgeAI

Edge AI merupakan perpaduan kecerdasan buatan dengan komputasi edge, yang memungkinkan pemrosesan cerdas dilakukan langsung di perangkat tanpa bergantung pada konektivitas cloud. Bab ini membahas lima implementasi EdgeAI berbeda di berbagai platform dan kerangka kerja, serta menampilkan fleksibilitas dan kemampuan menjalankan model AI di edge.

## 1. EdgeAI di NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano merupakan terobosan dalam komputasi AI edge yang mudah diakses, dengan performa AI hingga 67 TOPS dalam bentuk ringkas seukuran kartu kredit. Platform AI edge yang andal ini membuka akses pengembangan AI generatif bagi penghobi, pelajar, dan pengembang profesional.

### Fitur Utama
- Menghadirkan performa AI hingga 67 TOPS—peningkatan 1,7 kali dibandingkan pendahulunya
- 1024 inti CUDA dan hingga 32 inti Tensor untuk pemrosesan AI
- CPU Arm Cortex-A78AE v8.2 64-bit 6 inti dengan frekuensi maksimum 1,5 GHz
- Harganya hanya $249, memberikan platform paling terjangkau dan mudah diakses kepada pengembang, pelajar, dan perakit

### Aplikasi
Jetson Orin Nano sangat andal untuk menjalankan model AI generatif modern, termasuk vision transformer, model bahasa besar, dan model visi-bahasa. Perangkat ini dirancang khusus untuk penggunaan GenAI, dan kini Anda dapat menjalankan beberapa LLM di perangkat genggam. Penggunaan populer mencakup robotika bertenaga AI, drone pintar, kamera cerdas, dan perangkat edge otonom.

**Pelajari Lebih Lanjut**: [SuperComputer Jetson Orin Nano dari NVIDIA: Hal Besar Berikutnya dalam EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI dalam Aplikasi Seluler dengan .NET MAUI dan ONNX Runtime GenAI

Solusi ini menunjukkan cara mengintegrasikan AI Generatif dan Model Bahasa Besar (LLM) ke dalam aplikasi seluler lintas platform menggunakan .NET MAUI (Antarmuka Aplikasi Multiplatform) dan ONNX Runtime GenAI. Pendekatan ini memungkinkan pengembang .NET membuat aplikasi seluler canggih bertenaga AI yang berjalan secara native di perangkat Android dan iOS.

### Fitur Utama
- Dibangun dengan kerangka kerja .NET MAUI, menyediakan satu basis kode untuk aplikasi Android dan iOS
- Integrasi ONNX Runtime GenAI memungkinkan model AI generatif dijalankan langsung di perangkat seluler
- Mendukung berbagai akselerator perangkat keras yang disesuaikan untuk perangkat seluler, termasuk CPU, GPU, dan prosesor AI khusus seluler
- Optimisasi khusus platform seperti CoreML untuk iOS dan NNAPI untuk Android melalui ONNX Runtime
- Mengimplementasikan seluruh siklus AI generatif, termasuk prapemrosesan dan pascapemrosesan, inferensi, pemrosesan logits, pencarian dan pengambilan sampel, serta pengelolaan cache KV

### Manfaat Pengembangan
Pendekatan .NET MAUI memungkinkan pengembang memanfaatkan keterampilan C# dan .NET yang sudah mereka miliki saat membangun aplikasi AI lintas platform. Kerangka kerja ONNX Runtime GenAI mendukung berbagai arsitektur model, termasuk Llama, Mistral, Phi, Gemma, dan banyak lainnya. Kernel ARM64 yang dioptimalkan mempercepat perkalian matriks terkuantisasi INT4, sehingga kinerja pada perangkat keras seluler tetap efisien sekaligus mempertahankan pengalaman pengembangan .NET yang familier.

### Kasus Penggunaan
Solusi ini ideal bagi pengembang yang ingin membuat aplikasi seluler bertenaga AI menggunakan teknologi .NET, termasuk chatbot cerdas, aplikasi pengenalan gambar, alat penerjemahan bahasa, dan sistem rekomendasi yang dipersonalisasi. Semuanya berjalan sepenuhnya di perangkat untuk meningkatkan privasi dan mendukung penggunaan luring.

**Pelajari Lebih Lanjut**: [Contoh .NET MAUI ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI di Azure dengan Small Language Models Engine

Solusi EdgeAI Microsoft berbasis Azure berfokus pada penerapan Small Language Model (SLM) secara efisien di lingkungan hibrida cloud-edge. Pendekatan ini menjembatani kesenjangan antara layanan AI berskala cloud dan kebutuhan penerapan di edge.

### Keunggulan Arsitektur
- Integrasi lancar dengan layanan Azure AI
- Jalankan SLM/LLM dan model multimodal di perangkat maupun di cloud dengan ONNX Runtime
- Dioptimalkan untuk penerapan skala perusahaan
- Mendukung pembaruan dan pengelolaan model secara berkelanjutan

### Kasus Penggunaan
Implementasi Azure EdgeAI unggul dalam skenario yang membutuhkan penerapan AI kelas perusahaan dengan kemampuan pengelolaan cloud. Ini mencakup pemrosesan dokumen cerdas, analitik real-time, dan alur kerja AI hibrida yang memanfaatkan sumber daya komputasi cloud dan edge.

**Pelajari Lebih Lanjut**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI dengan Windows ML](./windowdeveloper.md)

Windows ML merupakan runtime mutakhir dari Microsoft yang dioptimalkan untuk inferensi model di perangkat dengan kinerja tinggi dan penerapan yang lebih sederhana, serta menjadi fondasi Windows AI Foundry. Platform ini memungkinkan pengembang membuat aplikasi Windows bertenaga AI yang memanfaatkan seluruh kemampuan perangkat keras PC.

### Kemampuan Platform
- Berfungsi di semua PC Windows 11 yang menjalankan versi 24H2 (build 26100) atau lebih tinggi
- Berfungsi di semua perangkat keras PC x64 dan ARM64, termasuk PC tanpa NPU atau GPU
- Memungkinkan pengembang menggunakan model mereka sendiri dan menerapkannya secara efisien di seluruh ekosistem mitra silikon, termasuk AMD, Intel, NVIDIA, dan Qualcomm, pada CPU, GPU, dan NPU
- Dengan memanfaatkan API infrastruktur, pengembang tidak perlu lagi membuat beberapa versi aplikasi untuk mendukung jenis silikon yang berbeda

### Manfaat bagi Pengembang
Windows ML mengabstraksikan perangkat keras dan penyedia eksekusi, sehingga Anda dapat berfokus menulis kode. Selain itu, Windows ML diperbarui secara otomatis untuk mendukung NPU, GPU, dan CPU terbaru saat tersedia. Platform ini menyediakan kerangka kerja terpadu untuk pengembangan AI di seluruh ekosistem perangkat keras Windows yang beragam.

**Pelajari Lebih Lanjut**: 
- [Ikhtisar Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Panduan Pengembangan Windows EdgeAI](./windowdeveloper.md) - Panduan lengkap untuk pengembangan Windows Edge AI

## [5. EdgeAI dengan Aplikasi Foundry Local](./foundrylocal.md)

Foundry Local memungkinkan pengembang Windows dan Mac membuat aplikasi Retrieval Augmented Generation (RAG) menggunakan sumber daya lokal di .NET, dengan menggabungkan model bahasa lokal dan kemampuan pencarian semantik. Pendekatan ini menyediakan solusi AI yang mengutamakan privasi dan beroperasi sepenuhnya pada infrastruktur lokal.

### Arsitektur Teknis
- Menggabungkan model bahasa Phi, Local Embeddings, dan Semantic Kernel untuk membuat skenario RAG
- Menggunakan embedding sebagai vektor (array) nilai floating-point yang merepresentasikan konten dan makna semantiknya
- Semantic Kernel berfungsi sebagai orkestrator utama, mengintegrasikan Phi dan Smart Components untuk membentuk alur kerja RAG yang lancar
- Mendukung basis data vektor lokal, termasuk SQLite dan Qdrant

### Manfaat Implementasi
RAG, atau Retrieval Augmented Generation, hanyalah istilah keren untuk mengatakan "cari beberapa informasi lalu masukkan ke dalam prompt". Implementasi lokal ini menjaga privasi data sekaligus memberikan respons cerdas yang berlandaskan basis pengetahuan khusus. Pendekatan ini sangat bermanfaat untuk skenario perusahaan yang membutuhkan kedaulatan data dan kemampuan beroperasi luring.

**Pelajari Lebih Lanjut**: 
- [Foundry Local](./foundrylocal.md)
- [Contoh RAG Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local menyediakan server REST yang kompatibel dengan OpenAI dan didukung ONNX Runtime untuk menjalankan model secara lokal di Windows. Berikut ringkasan singkat yang telah divalidasi; lihat dokumentasi resmi untuk detail lengkap.

- Mulai: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arsitektur: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referensi CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Panduan Windows lengkap di repositori ini: [foundrylocal.md](./foundrylocal.md)

Instal atau tingkatkan versi di Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Jelajahi kategori CLI:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Jalankan model dan temukan endpoint dinamis:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Untuk contoh Windows Foundry Local v2.5.0, `qwen3-0.6b` adalah alias CLI. Ketersediaan model dan varian dapat bergantung pada perangkat target; lihat [panduan Foundry Local](./foundrylocal.md) untuk detail katalog.

Pemeriksaan REST singkat untuk mencantumkan model (ganti PORT dengan nilai dari status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Tips:
- Integrasi SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Gunakan model Anda sendiri (kompilasi): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Sumber Daya Pengembangan Windows EdgeAI

Bagi pengembang yang secara khusus menargetkan platform Windows, kami telah membuat panduan lengkap yang membahas seluruh ekosistem Windows EdgeAI. Sumber daya ini memberikan informasi terperinci tentang Windows AI Foundry, termasuk API, alat, dan praktik terbaik untuk pengembangan EdgeAI di Windows.

### Platform Windows AI Foundry
Platform Windows AI Foundry menyediakan rangkaian alat dan API lengkap yang dirancang khusus untuk pengembangan Edge AI di perangkat Windows. Ini mencakup dukungan khusus untuk perangkat keras dengan akselerasi NPU, integrasi Windows ML, dan teknik optimisasi khusus platform.

**Panduan Lengkap**: [Panduan Pengembangan Windows EdgeAI](./windowdeveloper.md)

Panduan ini membahas:
- Ikhtisar platform dan komponen Windows AI Foundry
- API Phi Silica untuk inferensi efisien pada perangkat keras NPU
- API Computer Vision untuk pemrosesan gambar dan OCR
- Integrasi dan optimisasi runtime Windows ML
- Foundry Local CLI untuk pengembangan dan pengujian lokal
- Strategi optimisasi perangkat keras untuk perangkat Windows
- Contoh implementasi praktis dan praktik terbaik

### [AI Toolkit untuk Pengembangan Edge AI](./aitoolkit.md)
Bagi pengembang yang menggunakan Visual Studio Code, ekstensi AI Toolkit menyediakan lingkungan pengembangan lengkap yang dirancang khusus untuk membangun, menguji, dan menerapkan aplikasi Edge AI. Toolkit ini menyederhanakan seluruh alur kerja pengembangan Edge AI di dalam VS Code.

**Panduan Pengembangan**: [AI Toolkit untuk Pengembangan Edge AI](./aitoolkit.md)

Panduan AI Toolkit membahas:
- Penemuan dan pemilihan model untuk penerapan di edge
- Alur kerja pengujian dan optimisasi lokal
- Integrasi ONNX dan Ollama untuk model edge
- Teknik konversi dan kuantisasi model
- Pengembangan agen untuk skenario edge
- Evaluasi dan pemantauan kinerja
- Persiapan penerapan dan praktik terbaik

## Kesimpulan

Kelima implementasi EdgeAI ini menunjukkan kematangan dan keberagaman solusi AI edge yang tersedia saat ini. Mulai dari perangkat edge berakselerasi perangkat keras seperti Jetson Orin Nano hingga kerangka kerja perangkat lunak seperti ONNX Runtime GenAI dan Windows ML, pengembang kini memiliki pilihan yang belum pernah ada sebelumnya untuk menerapkan aplikasi cerdas di edge. 

Kesamaan semua platform ini adalah demokratisasi kemampuan AI, yang membuat pembelajaran mesin canggih dapat diakses oleh pengembang dengan berbagai tingkat keterampilan dan untuk beragam kasus penggunaan. Baik untuk membangun aplikasi seluler, perangkat lunak desktop, maupun sistem tertanam, solusi EdgeAI ini menjadi fondasi bagi generasi berikutnya aplikasi cerdas yang beroperasi secara efisien dan menjaga privasi di edge.

Setiap platform menawarkan keunggulan tersendiri: Jetson Orin Nano untuk komputasi edge dengan akselerasi perangkat keras, ONNX Runtime GenAI untuk pengembangan seluler lintas platform, Azure EdgeAI untuk integrasi cloud-edge di lingkungan perusahaan, Windows ML untuk aplikasi native Windows, dan Foundry Local untuk implementasi RAG yang mengutamakan privasi. Bersama-sama, semuanya membentuk ekosistem lengkap untuk pengembangan EdgeAI.

[AI Toolkit Berikutnya](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->