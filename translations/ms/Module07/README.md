# Bab 07: Sampel EdgeAI

Edge AI mewakili gabungan kecerdasan buatan dengan pengkomputeran pinggir, yang membolehkan pemprosesan pintar dilakukan terus pada peranti tanpa bergantung pada sambungan awan. Bab ini meneroka lima pelaksanaan EdgeAI yang berbeza merentas pelbagai platform dan rangka kerja, serta mempamerkan kepelbagaian dan keupayaan menjalankan model AI pada pinggir.

## 1. EdgeAI pada NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano merupakan satu kejayaan dalam pengkomputeran AI pinggir yang mudah diakses, dengan prestasi AI sehingga 67 TOPS dalam bentuk kompak sebesar kad kredit. Platform AI pinggir yang berkuasa ini mendemokrasikan pembangunan AI generatif untuk penggemar, pelajar dan pembangun profesional.

### Ciri Utama
- Memberikan prestasi AI sehingga 67 TOPS—peningkatan 1.7X berbanding pendahulunya
- 1024 teras CUDA dan sehingga 32 teras Tensor untuk pemprosesan AI
- CPU 64-bit 6 teras Arm Cortex-A78AE v8.2 dengan frekuensi maksimum 1.5 GHz
- Berharga hanya $249, memberikan pembangun, pelajar dan pencipta platform yang paling mampu milik dan mudah diakses

### Aplikasi
Jetson Orin Nano cemerlang dalam menjalankan model AI generatif moden termasuk transformer penglihatan, model bahasa besar dan model bahasa-penglihatan. Ia direka khusus untuk kes penggunaan GenAI, dan kini anda boleh menjalankan beberapa LLM pada peranti sebesar tapak tangan. Kes penggunaan popular termasuk robotik berkuasa AI, dron pintar, kamera pintar dan peranti pinggir autonomi.

**Ketahui Lebih Lanjut**: [Superkomputer Jetson Orin Nano NVIDIA: Perkara Besar Seterusnya dalam EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI dalam Aplikasi Mudah Alih dengan .NET MAUI dan ONNX Runtime GenAI

Penyelesaian ini menunjukkan cara mengintegrasikan AI Generatif dan Model Bahasa Besar (LLM) ke dalam aplikasi mudah alih merentas platform menggunakan .NET MAUI (Antara Muka Pengguna Aplikasi Berbilang Platform) dan ONNX Runtime GenAI. Pendekatan ini membolehkan pembangun .NET membina aplikasi mudah alih canggih berkuasa AI yang berjalan secara natif pada peranti Android dan iOS.

### Ciri Utama
- Dibina menggunakan rangka kerja .NET MAUI, yang menyediakan satu pangkalan kod untuk aplikasi Android dan iOS
- Integrasi ONNX Runtime GenAI membolehkan model AI generatif dijalankan terus pada peranti mudah alih
- Menyokong pelbagai pemecut perkakasan yang disesuaikan untuk peranti mudah alih, termasuk CPU, GPU dan pemproses AI mudah alih khusus
- Pengoptimuman khusus platform seperti CoreML untuk iOS dan NNAPI untuk Android melalui ONNX Runtime
- Melaksanakan gelung AI generatif yang lengkap termasuk pemprosesan sebelum dan selepas, inferens, pemprosesan logits, carian dan pensampelan serta pengurusan cache KV

### Manfaat Pembangunan
Pendekatan .NET MAUI membolehkan pembangun memanfaatkan kemahiran sedia ada mereka dalam C# dan .NET sambil membina aplikasi AI merentas platform. Rangka kerja ONNX Runtime GenAI menyokong berbilang seni bina model termasuk Llama, Mistral, Phi, Gemma dan banyak lagi. Kernel ARM64 yang dioptimumkan mempercepat pendaraban matriks berkuantiti INT4, bagi memastikan prestasi cekap pada perkakasan mudah alih sambil mengekalkan pengalaman pembangunan .NET yang biasa.

### Kes Penggunaan
Penyelesaian ini sesuai untuk pembangun yang ingin membina aplikasi mudah alih berkuasa AI menggunakan teknologi .NET, termasuk chatbot pintar, aplikasi pengecaman imej, alat terjemahan bahasa dan sistem pengesyoran diperibadikan yang berjalan sepenuhnya pada peranti demi privasi dan keupayaan luar talian yang lebih baik.

**Ketahui Lebih Lanjut**: [Contoh .NET MAUI ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI dalam Azure dengan Enjin Model Bahasa Kecil

Penyelesaian EdgeAI Microsoft berasaskan Azure memberi tumpuan kepada penggunaan Model Bahasa Kecil (SLM) secara cekap dalam persekitaran hibrid awan-pinggir. Pendekatan ini merapatkan jurang antara perkhidmatan AI berskala awan dengan keperluan penggunaan di pinggir.

### Kelebihan Seni Bina
- Integrasi lancar dengan perkhidmatan Azure AI
- Jalankan SLM/LLM dan model multimodal pada peranti serta dalam awan dengan ONNX Runtime
- Dioptimumkan untuk penggunaan berskala perusahaan
- Menyokong kemas kini dan pengurusan model secara berterusan

### Kes Penggunaan
Pelaksanaan Azure EdgeAI cemerlang dalam senario yang memerlukan penggunaan AI bertaraf perusahaan dengan keupayaan pengurusan awan. Ini termasuk pemprosesan dokumen pintar, analitik masa nyata dan aliran kerja AI hibrid yang memanfaatkan sumber pengkomputeran awan serta pinggir.

**Ketahui Lebih Lanjut**: [Enjin SLM Azure EdgeAI](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI dengan Windows ML](./windowdeveloper.md)

Windows ML ialah masa jalan terkini Microsoft yang dioptimumkan untuk inferens model pada peranti yang berprestasi tinggi dan penggunaan yang dipermudah, serta menjadi asas bagi Windows AI Foundry. Platform ini membolehkan pembangun mencipta aplikasi Windows berkuasa AI yang memanfaatkan keseluruhan keupayaan perkakasan PC.

### Keupayaan Platform
- Berfungsi pada semua PC Windows 11 yang menjalankan versi 24H2 (binaan 26100) atau lebih baharu
- Berfungsi pada semua perkakasan PC x64 dan ARM64, termasuk PC yang tidak mempunyai NPU atau GPU
- Membolehkan pembangun membawa model mereka sendiri dan menggunakannya dengan cekap merentas ekosistem rakan kongsi silikon termasuk AMD, Intel, NVIDIA dan Qualcomm, merangkumi CPU, GPU dan NPU
- Dengan memanfaatkan API infrastruktur, pembangun tidak lagi perlu mencipta berbilang binaan aplikasi mereka untuk menyasarkan silikon yang berbeza

### Manfaat untuk Pembangun
Windows ML mengabstrakkan perkakasan dan penyedia pelaksanaan, supaya anda boleh menumpukan perhatian pada penulisan kod. Selain itu, Windows ML dikemas kini secara automatik untuk menyokong NPU, GPU dan CPU terkini sebaik sahaja ia dikeluarkan. Platform ini menyediakan rangka kerja bersatu untuk pembangunan AI merentas ekosistem perkakasan Windows yang pelbagai.

**Ketahui Lebih Lanjut**: 
- [Gambaran Keseluruhan Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Panduan Pembangunan Windows EdgeAI](./windowdeveloper.md) - Panduan menyeluruh untuk pembangunan Windows Edge AI

## [5. EdgeAI dengan Aplikasi Foundry Local](./foundrylocal.md)

Foundry Local membolehkan pembangun Windows dan Mac membina aplikasi Penjanaan Dipertingkatkan Pengambilan Semula (RAG) menggunakan sumber setempat dalam .NET, dengan menggabungkan model bahasa setempat dan keupayaan carian semantik. Pendekatan ini menyediakan penyelesaian AI yang mengutamakan privasi dan beroperasi sepenuhnya pada infrastruktur setempat.

### Seni Bina Teknikal
- Menggabungkan model bahasa Phi, Embedding Setempat dan Semantic Kernel untuk mencipta senario RAG
- Menggunakan embedding sebagai vektor (tatasusunan) nilai titik terapung yang mewakili kandungan dan makna semantiknya
- Semantic Kernel bertindak sebagai penyelaras utama, mengintegrasikan Phi dan Smart Components untuk mencipta aliran kerja RAG yang lancar
- Menyokong pangkalan data vektor setempat termasuk SQLite dan Qdrant

### Manfaat Pelaksanaan
RAG, atau Penjanaan Dipertingkatkan Pengambilan Semula, hanyalah cara yang lebih canggih untuk mengatakan "cari beberapa maklumat dan masukkannya ke dalam prompt". Pelaksanaan setempat ini memastikan privasi data sambil memberikan respons pintar yang berasaskan pangkalan pengetahuan tersuai. Pendekatan ini amat bernilai untuk senario perusahaan yang memerlukan kedaulatan data dan keupayaan operasi luar talian.

**Ketahui Lebih Lanjut**: 
- [Foundry Local](./foundrylocal.md)
- [Sampel RAG Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local menyediakan pelayan REST yang serasi dengan OpenAI dan dikuasakan oleh ONNX Runtime untuk menjalankan model secara setempat pada Windows. Berikut ialah ringkasan ringkas yang telah disahkan; rujuk dokumentasi rasmi untuk butiran lengkap.

- Bermula: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Seni bina: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Rujukan CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Panduan Windows lengkap dalam repositori ini: [foundrylocal.md](./foundrylocal.md)

Pasang atau tingkatkan pada Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Terokai kategori CLI:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Jalankan model dan temui titik akhir dinamik:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Untuk contoh Windows Foundry Local v2.5.0, `qwen3-0.6b` ialah alias CLI. Ketersediaan model dan varian mungkin bergantung pada peranti sasaran; rujuk [panduan Foundry Local](./foundrylocal.md) untuk butiran katalog.

Semakan REST pantas untuk menyenaraikan model (gantikan PORT dengan nilai daripada status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Petua:
- Integrasi SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Bawa model anda sendiri (kompilasi): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Sumber Pembangunan Windows EdgeAI

Untuk pembangun yang menyasarkan platform Windows secara khusus, kami telah menyediakan panduan menyeluruh yang merangkumi keseluruhan ekosistem Windows EdgeAI. Sumber ini memberikan maklumat terperinci tentang Windows AI Foundry, termasuk API, alat dan amalan terbaik untuk pembangunan EdgeAI pada Windows.

### Platform Windows AI Foundry
Platform Windows AI Foundry menyediakan rangkaian alat dan API menyeluruh yang direka khusus untuk pembangunan Edge AI pada peranti Windows. Ini termasuk sokongan khusus untuk perkakasan yang dipercepatkan NPU, integrasi Windows ML dan teknik pengoptimuman khusus platform.

**Panduan Menyeluruh**: [Panduan Pembangunan Windows EdgeAI](./windowdeveloper.md)

Panduan ini merangkumi:
- Gambaran keseluruhan platform Windows AI Foundry dan komponennya
- API Phi Silica untuk inferens cekap pada perkakasan NPU
- API Computer Vision untuk pemprosesan imej dan OCR
- Integrasi dan pengoptimuman masa jalan Windows ML
- CLI Foundry Local untuk pembangunan dan pengujian setempat
- Strategi pengoptimuman perkakasan untuk peranti Windows
- Contoh pelaksanaan praktikal dan amalan terbaik

### [AI Toolkit untuk Pembangunan Edge AI](./aitoolkit.md)
Untuk pembangun yang menggunakan Visual Studio Code, sambungan AI Toolkit menyediakan persekitaran pembangunan menyeluruh yang direka khusus untuk membina, menguji dan menggunakan aplikasi Edge AI. Toolkit ini memudahkan keseluruhan aliran kerja pembangunan Edge AI dalam VS Code.

**Panduan Pembangunan**: [AI Toolkit untuk Pembangunan Edge AI](./aitoolkit.md)

Panduan AI Toolkit merangkumi:
- Penemuan dan pemilihan model untuk penggunaan di pinggir
- Aliran kerja pengujian dan pengoptimuman setempat
- Integrasi ONNX dan Ollama untuk model pinggir
- Teknik penukaran dan pengkuantitian model
- Pembangunan ejen untuk senario pinggir
- Penilaian dan pemantauan prestasi
- Persediaan penggunaan dan amalan terbaik

## Kesimpulan

Lima pelaksanaan EdgeAI ini menunjukkan kematangan dan kepelbagaian penyelesaian AI pinggir yang tersedia hari ini. Daripada peranti pinggir dipercepat perkakasan seperti Jetson Orin Nano kepada rangka kerja perisian seperti ONNX Runtime GenAI dan Windows ML, pembangun kini mempunyai pilihan yang belum pernah ada sebelum ini untuk menggunakan aplikasi pintar di pinggir. 

Persamaan antara semua platform ini ialah pendemokrasian keupayaan AI, yang menjadikan pembelajaran mesin canggih mudah diakses oleh pembangun dengan pelbagai tahap kemahiran dan kes penggunaan. Sama ada membina aplikasi mudah alih, perisian desktop atau sistem terbenam, penyelesaian EdgeAI ini menyediakan asas bagi generasi aplikasi pintar seterusnya yang beroperasi dengan cekap dan menjaga privasi di pinggir.

Setiap platform menawarkan kelebihan tersendiri: Jetson Orin Nano untuk pengkomputeran pinggir dipercepat perkakasan, ONNX Runtime GenAI untuk pembangunan mudah alih merentas platform, Azure EdgeAI untuk integrasi awan-pinggir perusahaan, Windows ML untuk aplikasi natif Windows dan Foundry Local untuk pelaksanaan RAG yang mengutamakan privasi. Bersama-sama, semuanya membentuk ekosistem menyeluruh untuk pembangunan EdgeAI.

[AI Toolkit Seterusnya](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->