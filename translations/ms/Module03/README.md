# Bab 03: Menggunakan Model Bahasa Kecil (SLM)

Bab komprehensif ini meneroka keseluruhan kitar hayat Model Bahasa Kecil (SLM) daripada penggunaan, meliputi asas teori, strategi pelaksanaan praktikal dan penyelesaian berkontena yang sedia untuk pengeluaran. Bab ini disusun dalam tiga bahagian progresif yang membawa pembaca daripada konsep asas kepada senario penggunaan lanjutan.

## Struktur Bab dan Perjalanan Pembelajaran

### **[Bahagian 1: Pembelajaran Lanjutan SLM - Asas dan Pengoptimuman](./01.SLMAdvancedLearning.md)**
Bahagian pembukaan ini menyediakan asas teori untuk memahami Model Bahasa Kecil dan kepentingan strategiknya dalam penggunaan AI di pinggir. Bahagian ini merangkumi:

- **Rangka Kerja Pengelasan Parameter**: Penerokaan terperinci kategori SLM daripada SLM Mikro (100M-1.4B parameter) hingga SLM Sederhana (14B-30B parameter), dengan tumpuan khusus pada model seperti Phi-4-mini-3.8B, siri Qwen3 dan Google Gemma3, termasuk keperluan perkakasan dan analisis jejak memori bagi setiap peringkat model
- **Teknik Pengoptimuman Lanjutan**: Liputan menyeluruh kaedah pengkuantitian menggunakan rangka kerja Llama.cpp, Microsoft Olive dan Apple MLX, termasuk pengkuantitian BitNET 1-bit yang terkini dengan contoh kod praktikal yang menunjukkan saluran paip pengkuantitian dan hasil penanda aras
- **Strategi Pemerolehan Model**: Analisis mendalam ekosistem Hugging Face dan Katalog Model Azure AI Foundry untuk penggunaan SLM gred perusahaan, dengan contoh kod untuk memuat turun model secara terprogram, mengesahkan dan menukar format
- **API Pembangun**: Contoh kod dalam Python, C++ dan C# yang menunjukkan cara memuatkan model, menjalankan inferens dan menyepadukannya dengan rangka kerja popular seperti PyTorch, TensorFlow dan ONNX Runtime

Bahagian asas ini menekankan keseimbangan antara kecekapan operasi, fleksibiliti penggunaan dan keberkesanan kos yang menjadikan SLM ideal untuk senario pengkomputeran pinggir, dengan contoh kod praktikal yang boleh dilaksanakan terus oleh pembangun dalam projek mereka.

### **[Bahagian 2: Penggunaan dalam Persekitaran Setempat - Penyelesaian yang Mengutamakan Privasi](./02.DeployingSLMinLocalEnv.md)**
Bahagian kedua beralih daripada teori kepada pelaksanaan praktikal, dengan tumpuan pada strategi penggunaan setempat yang mengutamakan kedaulatan data dan kebebasan operasi. Bidang utama termasuk:

- **Platform Sejagat Ollama**: Penerokaan menyeluruh penggunaan merentas platform dengan penekanan pada aliran kerja mesra pembangun, pengurusan kitar hayat model dan penyesuaian melalui Modelfiles, termasuk contoh lengkap penyepaduan REST API dan skrip automasi CLI
- **Microsoft Foundry Local**: Penyelesaian penggunaan gred perusahaan dengan pengoptimuman berasaskan ONNX, penyepaduan Windows ML dan ciri keselamatan menyeluruh, dengan contoh kod C# dan Python untuk penyepaduan aplikasi natif
- **Analisis Perbandingan**: Perbandingan rangka kerja terperinci yang merangkumi seni bina teknikal, ciri prestasi dan garis panduan pengoptimuman kes penggunaan, dengan kod penanda aras untuk menilai kelajuan inferens dan penggunaan memori pada perkakasan yang berbeza
- **Penyepaduan API**: Aplikasi contoh yang menunjukkan cara membina perkhidmatan web, aplikasi sembang dan saluran paip pemprosesan data menggunakan penggunaan SLM setempat, dengan contoh kod dalam Node.js, Python Flask/FastAPI dan ASP.NET Core
- **Rangka Kerja Pengujian**: Pendekatan pengujian automatik untuk jaminan kualiti model, termasuk contoh ujian unit dan integrasi bagi pelaksanaan SLM

Bahagian ini menyediakan panduan praktikal untuk organisasi yang ingin melaksanakan penyelesaian AI yang memelihara privasi sambil mengekalkan kawalan penuh terhadap persekitaran penggunaan mereka, dengan contoh kod sedia guna yang boleh disesuaikan oleh pembangun mengikut keperluan khusus mereka.

### **[Bahagian 3: Penggunaan Awan Berkontena - Penyelesaian Berskala Pengeluaran](./03.DeployingSLMinCloud.md)**
Bahagian terakhir memuncak dengan strategi penggunaan berkontena lanjutan, dengan Phi-4-mini-instruct Microsoft sebagai kajian kes utama. Bahagian ini merangkumi:

- **Penggunaan vLLM**: Pengoptimuman inferens berprestasi tinggi dengan API yang serasi dengan OpenAI, pecutan GPU lanjutan dan konfigurasi gred pengeluaran, termasuk Dockerfile lengkap, manifes Kubernetes dan parameter penalaan prestasi
- **Orkestrasi Bekas Ollama**: Aliran kerja penggunaan yang dipermudah dengan Docker Compose, varian pengoptimuman model dan penyepaduan UI web, dengan contoh CI/CD untuk penggunaan dan pengujian automatik
- **Pelaksanaan ONNX Runtime**: Penggunaan yang dioptimumkan untuk pinggir dengan penukaran model menyeluruh, strategi pengkuantitian dan keserasian merentas platform, termasuk contoh kod terperinci untuk pengoptimuman dan penggunaan model
- **Pemantauan dan Kebolehcerapan**: Pelaksanaan papan pemuka Prometheus/Grafana dengan metrik tersuai untuk pemantauan prestasi SLM, termasuk konfigurasi amaran dan pengagregatan log
- **Pengimbangan Beban dan Penskalaan**: Contoh praktikal strategi penskalaan mendatar dan menegak dengan konfigurasi penskalaan automatik berdasarkan CPU/penggunaan GPU dan corak permintaan
- **Pengukuhan Keselamatan**: Amalan terbaik keselamatan bekas termasuk pengurangan keistimewaan, dasar rangkaian dan pengurusan rahsia bagi kunci API serta kelayakan akses model

Setiap pendekatan penggunaan disertakan dengan contoh konfigurasi lengkap, prosedur pengujian, senarai semak kesediaan pengeluaran dan templat infrastruktur sebagai kod yang boleh digunakan terus oleh pembangun dalam aliran kerja penggunaan mereka.

## Hasil Pembelajaran Utama

Dengan melengkapkan bab ini, pembaca akan menguasai:

1. **Pemilihan Model Strategik**: Memahami sempadan parameter dan memilih SLM yang sesuai berdasarkan kekangan sumber serta keperluan prestasi
2. **Penguasaan Pengoptimuman**: Melaksanakan teknik pengkuantitian lanjutan merentas pelbagai rangka kerja untuk mencapai keseimbangan prestasi-kecekapan yang optimum
3. **Fleksibiliti Penggunaan**: Memilih antara penyelesaian setempat yang menumpukan privasi dengan penggunaan berkontena yang boleh diskalakan berdasarkan keperluan organisasi
4. **Kesediaan Pengeluaran**: Mengkonfigurasi sistem pemantauan, keselamatan dan penskalaan untuk penggunaan SLM gred perusahaan

## Tumpuan Praktikal dan Aplikasi Dunia Sebenar

Bab ini mengekalkan orientasi praktikal yang kukuh sepanjang kandungannya, dengan mengetengahkan:

- **Contoh Amali**: Fail konfigurasi lengkap, prosedur pengujian API dan skrip penggunaan
- **Penandaarasan Prestasi**: Perbandingan terperinci kelajuan inferens, penggunaan memori dan keperluan sumber
- **Pertimbangan Keselamatan**: Amalan keselamatan gred perusahaan, rangka kerja pematuhan dan strategi perlindungan data
- **Amalan Terbaik**: Garis panduan yang terbukti dalam pengeluaran untuk pemantauan, penskalaan dan penyelenggaraan

## Perspektif Bersedia untuk Masa Hadapan

Bab ini diakhiri dengan pandangan berorientasikan masa hadapan tentang trend yang sedang muncul, termasuk:

- Seni bina model lanjutan dengan nisbah kecekapan yang lebih baik
- Penyepaduan perkakasan yang lebih mendalam dengan pemecut AI khusus
- Evolusi ekosistem ke arah penyeragaman dan kebolehoperasian
- Corak penerimaan perusahaan yang didorong oleh keperluan privasi dan pematuhan

Pendekatan komprehensif ini memastikan pembaca bersedia untuk menghadapi cabaran penggunaan SLM semasa dan perkembangan teknologi masa hadapan, serta membuat keputusan termaklum yang selaras dengan keperluan dan kekangan khusus organisasi mereka.

Bab ini berfungsi sebagai panduan praktikal untuk pelaksanaan segera dan sumber strategik bagi perancangan penggunaan AI jangka panjang, dengan menekankan keseimbangan kritikal antara keupayaan, kecekapan dan kecemerlangan operasi yang menjadi ciri kejayaan penggunaan SLM.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->