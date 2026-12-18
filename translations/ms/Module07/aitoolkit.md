# Kit Al untuk Visual Studio Code – Panduan Pembangunan Edge AI

## Pengenalan

Selamat datang ke panduan menyeluruh untuk menggunakan Kit Al bagi Visual Studio Code dalam pembangunan Edge AI. Apabila kecerdasan buatan beralih daripada pengkomputeran awan berpusat kepada peranti pinggir teragih, pembangun memerlukan alat bersepadu yang berkuasa dan mampu menangani cabaran unik pelaksanaan di pinggir—daripada kekangan sumber hingga keperluan operasi luar talian.

Kit Al untuk Visual Studio Code merapatkan jurang ini dengan menyediakan persekitaran pembangunan lengkap yang direka khusus untuk membina, menguji dan mengoptimumkan aplikasi Al yang berjalan dengan cekap pada peranti pinggir. Sama ada anda membangunkan untuk penderia IoT, peranti mudah alih, sistem terbenam atau pelayan pinggir, kit alat ini memperkemas keseluruhan aliran kerja pembangunan anda dalam persekitaran VS Code yang biasa.

Panduan ini akan menerangkan konsep penting, alat dan amalan terbaik untuk memanfaatkan Kit Al dalam projek Edge AI anda, daripada pemilihan model awal hingga pelaksanaan pengeluaran.

## Gambaran Keseluruhan

Kit Al untuk Visual Studio Code ialah sambungan berkuasa yang memperkemas pembangunan ejen dan penciptaan aplikasi Al. Kit alat ini menyediakan keupayaan menyeluruh untuk meneroka, menilai dan melaksanakan model Al daripada penyedia seperti Microsoft Foundry Models, Anthropic, OpenAI dan Google, sambil menyokong pelaksanaan model setempat menggunakan ONNX dan Ollama.

Keistimewaan Kit Al ialah pendekatannya yang menyeluruh terhadap keseluruhan kitar hayat pembangunan Al. Tidak seperti alat pembangunan Al tradisional yang tertumpu pada aspek tertentu sahaja, Kit Al menyediakan persekitaran bersepadu yang meliputi penemuan model, eksperimen, pembangunan ejen, penilaian dan pelaksanaan—semuanya dalam persekitaran VS Code yang biasa.

Platform ini direka khusus untuk prototaip pantas dan pelaksanaan pengeluaran, dengan ciri seperti penjanaan gesaan, pemula pantas, penyepaduan alat MCP yang lancar (Protokol Konteks Model) serta keupayaan penilaian yang meluas. Untuk pembangunan Edge AI, ini bermakna anda boleh membangunkan, menguji dan mengoptimumkan aplikasi Al dengan cekap bagi senario pelaksanaan di pinggir, sambil mengekalkan keseluruhan aliran kerja pembangunan dalam VS Code.

## Objektif Pembelajaran

Pada akhir panduan ini, anda akan dapat:

### Kecekapan Teras
- **Memasang dan mengkonfigurasi** Kit Al untuk Visual Studio Code bagi aliran kerja pembangunan Edge AI
- **Menavigasi dan menggunakan** antara muka Kit Al, termasuk Katalog Model, Playground dan Pembina Ejen
- **Memilih dan menilai** model Al yang sesuai untuk pelaksanaan di pinggir berdasarkan prestasi dan kekangan sumber
- **Menukar dan mengoptimumkan** model menggunakan format ONNX dan teknik pengkuantitian untuk peranti pinggir

### Kemahiran Pembangunan Edge AI
- **Mereka bentuk dan melaksanakan** aplikasi Edge AI menggunakan persekitaran pembangunan bersepadu
- **Menjalankan ujian model** dalam keadaan yang menyerupai persekitaran pinggir menggunakan inferens setempat dan pemantauan sumber
- **Mencipta dan menyesuaikan** ejen Al yang dioptimumkan untuk senario pelaksanaan di pinggir
- **Menilai prestasi model** menggunakan metrik yang berkaitan dengan pengkomputeran pinggir (kependaman, penggunaan memori, ketepatan)

### Pengoptimuman dan Pelaksanaan
- **Menggunakan teknik pengkuantitian dan pemangkasan** untuk mengurangkan saiz model sambil mengekalkan prestasi yang boleh diterima
- **Mengoptimumkan model** untuk platform perkakasan pinggir tertentu, termasuk pecutan CPU, GPU dan NPU
- **Melaksanakan amalan terbaik** untuk pembangunan Edge AI, termasuk pengurusan sumber dan strategi sandaran
- **Menyediakan model dan aplikasi** untuk pelaksanaan pengeluaran pada peranti pinggir

### Konsep Edge AI Lanjutan
- **Menyepadukan dengan rangka kerja Edge AI** termasuk ONNX Runtime, Windows ML dan TensorFlow Lite
- **Melaksanakan seni bina berbilang model** dan senario pembelajaran bersekutu untuk persekitaran pinggir
- **Menyelesaikan masalah Edge AI yang lazim** termasuk kekangan memori, kelajuan inferens dan keserasian perkakasan
- **Mereka bentuk strategi pemantauan dan pengelogan** untuk aplikasi Edge AI dalam persekitaran pengeluaran

### Aplikasi Praktikal
- **Membina penyelesaian Edge AI hujung ke hujung** daripada pemilihan model hingga pelaksanaan
- **Menunjukkan kemahiran** dalam aliran kerja pembangunan dan teknik pengoptimuman khusus pinggir
- **Menggunakan konsep yang dipelajari** pada kes penggunaan Edge AI dunia sebenar, termasuk aplikasi IoT, mudah alih dan terbenam
- **Menilai dan membandingkan** pelbagai strategi pelaksanaan Edge AI serta pertimbang tara masing-masing

## Ciri Utama untuk Pembangunan Edge AI

### 1. Katalog dan Penemuan Model
- **Sokongan Berbilang Penyedia**: Semak imbas dan akses model Al daripada Microsoft Foundry Models, Anthropic, OpenAI, Google dan penyedia lain
- **Penyepaduan Model Setempat**: Penemuan model ONNX dan Ollama untuk pelaksanaan di pinggir yang dipermudah
- **Microsoft Foundry Models**: Sambung kepada model yang telah dilaksanakan menggunakan titik akhir projek Foundry dan kunci API atau pengesahan Microsoft Entra
- **Perbandingan Model**: Bandingkan model secara bersebelahan untuk mencari keseimbangan optimum bagi kekangan peranti pinggir

### 2. Playground Interaktif
- **Persekitaran Ujian Interaktif**: Eksperimen pantas dengan keupayaan model dalam persekitaran terkawal
- **Sokongan Berbilang Modal**: Uji dengan imej, teks dan input lain yang lazim dalam senario pinggir
- **Eksperimen Masa Nyata**: Maklum balas segera tentang respons dan prestasi model
- **Pengoptimuman Parameter**: Laraskan parameter model untuk memenuhi keperluan pelaksanaan di pinggir

### 3. Pembina (Ejen) Gesaan
- **Penjanaan Bahasa Semula Jadi**: Jana gesaan permulaan menggunakan penerangan bahasa semula jadi
- **Penambahbaikan Berulang**: Tingkatkan gesaan berdasarkan respons dan prestasi model
- **Penguraian Tugas**: Pecahkan tugas kompleks menggunakan rantaian gesaan dan output berstruktur
- **Sokongan Pemboleh Ubah**: Gunakan pemboleh ubah dalam gesaan untuk tingkah laku ejen yang dinamik
- **Penjanaan Kod Pengeluaran**: Jana kod sedia pengeluaran untuk pembangunan aplikasi pantas

### 4. Pelaksanaan Berkelompok dan Penilaian
- **Ujian Berbilang Model**: Laksanakan berbilang gesaan merentas model terpilih secara serentak
- **Ujian Berskala dengan Cekap**: Uji pelbagai input dan konfigurasi dengan cekap
- **Kes Ujian Tersuai**: Jalankan ejen dengan kes ujian untuk mengesahkan kefungsian
- **Perbandingan Prestasi**: Bandingkan hasil merentas model dan konfigurasi yang berbeza

### Penilaian Model dengan Set Data
- **Metrik Piawai**: Uji model Al menggunakan penilai terbina dalam (skor F1, kerelevanan, keserupaan, koheren)
- **Penilai Tersuai**: Cipta metrik penilaian anda sendiri untuk kes penggunaan tertentu
- **Penyepaduan Set Data**: Uji model menggunakan set data yang menyeluruh
- **Pengukuran Prestasi**: Kuantifikasikan prestasi model untuk membuat keputusan pelaksanaan di pinggir

### 6. Keupayaan Penalaan Halus
- **Penyesuaian Model**: Sesuaikan model untuk kes penggunaan dan domain tertentu
- **Penyesuaian Khusus**: Sesuaikan model dengan domain dan keperluan khusus
- **Pengoptimuman Pinggir**: Lakukan penalaan halus pada model khusus untuk kekangan pelaksanaan di pinggir
- **Latihan Khusus Domain**: Cipta model yang disesuaikan dengan kes penggunaan pinggir tertentu

### 7. Penyepaduan Alat MCP
- **Kesambungan Alat Luaran**: Sambungkan ejen kepada alat luaran melalui pelayan Protokol Konteks Model
- **Tindakan Dunia Sebenar**: Benarkan ejen membuat pertanyaan pangkalan data, mengakses API atau melaksanakan logik tersuai
- **Pelayan MCP Sedia Ada**: Gunakan alat melalui protokol (stdio) atau HTTP (peristiwa dihantar oleh pelayan) (SSE)
- **Pembangunan MCP Tersuai**: Bina dan sediakan rangka asas pelayan MCP baharu dengan ujian dalam Pembina Ejen

### 8. Pembangunan dan Pengujian Ejen
- **Sokongan Panggilan Fungsi**: Benarkan ejen memanggil fungsi luaran secara dinamik
- **Ujian Penyepaduan Masa Nyata**: Uji penyepaduan melalui pelaksanaan masa nyata dan penggunaan alat
- **Pengeversian Ejen**: Kawalan versi untuk ejen dengan keupayaan membandingkan hasil penilaian
- **Penyahpepijatan dan Penjejakan**: Keupayaan penjejakan dan penyahpepijatan setempat untuk pembangunan ejen

## Aliran Kerja Pembangunan Edge AI

### Fasa 1: Penemuan dan Pemilihan Model
1. **Teroka Katalog Model**: Gunakan katalog model untuk mencari model yang sesuai bagi pelaksanaan di pinggir
2. **Bandingkan Prestasi**: Nilai model berdasarkan saiz, ketepatan dan kelajuan inferens
3. **Uji Secara Setempat**: Gunakan model Ollama atau ONNX untuk ujian setempat sebelum pelaksanaan di pinggir
4. **Nilai Keperluan Sumber**: Tentukan keperluan memori dan pengiraan untuk peranti pinggir sasaran

### Fasa 2: Pengoptimuman Model
1. **Tukar kepada ONNX**: Tukar model terpilih kepada format ONNX agar serasi dengan peranti pinggir
2. **Gunakan Pengkuantitian**: Kurangkan saiz model melalui pengkuantitian INT8 atau INT4
3. **Pengoptimuman Perkakasan**: Optimumkan untuk perkakasan pinggir sasaran (ARM, x86, pemecut khusus)
4. **Pengesahan Prestasi**: Sahkan bahawa model yang dioptimumkan mengekalkan ketepatan yang boleh diterima

### Fasa 3: Pembangunan Aplikasi
1. **Reka Bentuk Ejen**: Gunakan Pembina Ejen untuk mencipta ejen Al yang dioptimumkan bagi peranti pinggir
2. **Kejuruteraan Gesaan**: Bangunkan gesaan yang berfungsi dengan berkesan bersama model pinggir yang lebih kecil
3. **Ujian Penyepaduan**: Uji ejen dalam keadaan pinggir simulasi
4. **Penjanaan Kod**: Jana kod pengeluaran yang dioptimumkan untuk pelaksanaan di pinggir

### Fasa 4: Penilaian dan Pengujian
1. **Penilaian Kelompok**: Uji berbilang konfigurasi untuk mencari tetapan pinggir yang optimum
2. **Pemprofilan Prestasi**: Analisis kelajuan inferens, penggunaan memori dan ketepatan
3. **Simulasi Pinggir**: Uji dalam keadaan yang serupa dengan persekitaran pelaksanaan pinggir sasaran
4. **Ujian Tekanan**: Nilai prestasi di bawah pelbagai keadaan beban

### Fasa 5: Persediaan Pelaksanaan
1. **Pengoptimuman Akhir**: Gunakan pengoptimuman akhir berdasarkan hasil pengujian
2. **Pembungkusan Pelaksanaan**: Bungkus model dan kod untuk pelaksanaan di pinggir
3. **Dokumentasi**: Dokumentasikan keperluan dan konfigurasi pelaksanaan
4. **Persediaan Pemantauan**: Sediakan pemantauan dan pengelogan untuk pelaksanaan di pinggir

## Kumpulan Sasaran untuk Pembangunan Edge AI

### Pembangun Edge AI
- Pembangun aplikasi yang membina peranti pinggir berkuasa Al dan penyelesaian IoT
- Pembangun sistem terbenam yang menyepadukan keupayaan Al ke dalam peranti dengan sumber terhad
- Pembangun mudah alih yang mencipta aplikasi Al pada peranti untuk telefon pintar dan tablet

### Jurutera Edge AI
- Jurutera Al yang mengoptimumkan model untuk pelaksanaan di pinggir dan mengurus saluran paip inferens
- Jurutera DevOps yang melaksanakan dan mengurus model Al merentas infrastruktur pinggir teragih
- Jurutera prestasi yang mengoptimumkan beban kerja Al untuk memenuhi kekangan perkakasan pinggir

### Penyelidik dan Pendidik
- Penyelidik Al yang membangunkan model dan algoritma cekap untuk pengkomputeran pinggir
- Pendidik yang mengajar konsep Edge AI dan menunjukkan teknik pengoptimuman
- Pelajar yang mempelajari cabaran dan penyelesaian dalam pelaksanaan Edge AI

## Kes Penggunaan Edge AI

### Peranti IoT Pintar
- **Pengecaman Imej Masa Nyata**: Laksanakan model penglihatan komputer pada kamera dan penderia IoT
- **Pemprosesan Suara**: Laksanakan pengecaman pertuturan dan pemprosesan bahasa semula jadi pada pembesar suara pintar
- **Penyelenggaraan Ramalan**: Jalankan model pengesanan anomali pada peranti pinggir industri
- **Pemantauan Alam Sekitar**: Laksanakan model analisis data penderia untuk aplikasi alam sekitar

### Aplikasi Mudah Alih dan Terbenam
- **Terjemahan Pada Peranti**: Laksanakan model terjemahan bahasa yang berfungsi di luar talian
- **Realiti Terimbuh**: Laksanakan pengecaman dan penjejakan objek masa nyata untuk aplikasi AR
- **Pemantauan Kesihatan**: Jalankan model analisis kesihatan pada peranti boleh pakai dan peralatan perubatan
- **Sistem Autonomi**: Laksanakan model pembuatan keputusan untuk dron, robot dan kenderaan

### Infrastruktur Pengkomputeran Pinggir
- **Pusat Data Pinggir**: Laksanakan model Al di pusat data pinggir untuk aplikasi berkependaman rendah
- **Penyepaduan CDN**: Sepadukan keupayaan pemprosesan Al ke dalam rangkaian penghantaran kandungan
- **Pinggir 5G**: Manfaatkan pengkomputeran pinggir 5G untuk aplikasi berkuasa Al
- **Pengkomputeran Kabus**: Laksanakan pemprosesan Al dalam persekitaran pengkomputeran kabus

## Pemasangan dan Persediaan

### Pemasangan Sambungan
Pasang sambungan Kit Al terus daripada Visual Studio Code Marketplace:

**ID Sambungan**: `ms-windows-ai-studio.windows-ai-studio`

**Kaedah Pemasangan**:
1. **Visual Studio Code Marketplace**: Cari "AI Toolkit" dalam paparan Extensions
2. **Baris Perintah**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Pemasangan Terus**: Muat turun daripada [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Prasyarat untuk Pembangunan Edge AI
- **Visual Studio Code**: Versi terkini disyorkan
- **Persekitaran Python**: Python 3.8+ dengan pustaka Al yang diperlukan
- **ONNX Runtime** (Pilihan): Untuk inferens model ONNX
- **Ollama** (Pilihan): Untuk penyajian model setempat
- **Alat Pecutan Perkakasan**: CUDA, OpenVINO atau pemecut khusus platform

### Konfigurasi Awal
1. **Pengaktifan Sambungan**: Buka VS Code dan sahkan bahawa Kit Al muncul dalam Bar Aktiviti
2. **Persediaan Penyedia Model**: Konfigurasikan akses kepada Microsoft Foundry Models, OpenAI, Anthropic atau penyedia model lain
3. **Persekitaran Setempat**: Sediakan persekitaran Python dan pasang pakej yang diperlukan
4. **Pecutan Perkakasan**: Konfigurasikan pecutan GPU/atau NPU jika tersedia
5. **Penyepaduan MCP**: Sediakan pelayan Protokol Konteks Model jika perlu

### Senarai Semak Persediaan Kali Pertama
- [ ] Sambungan Kit Al dipasang dan diaktifkan
- [ ] Katalog model boleh diakses dan model boleh ditemui
- [ ] Playground berfungsi untuk menguji model
- [ ] Pembina Ejen boleh diakses untuk pembangunan gesaan
- [ ] Persekitaran pembangunan setempat dikonfigurasikan
- [ ] Pecutan perkakasan (jika tersedia) dikonfigurasikan dengan betul

## Bermula dengan Kit Al

### Panduan Mula Pantas

Microsoft Foundry Models ialah laluan model awan yang disyorkan untuk panduan ini. GitHub Models telah ditamatkan pada 30 Julai 2026, maka playground, katalog dan API inferensnya tidak lagi tersedia. Sebaliknya, gunakan titik akhir projek Foundry dan kunci API atau pengesahan Microsoft Entra.

1. **Pemasangan**: Ikuti [panduan pemasangan](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) untuk menyediakan Kit Al bagi peranti anda
2. **Penemuan Model**: Daripada paparan pepohon sambungan, pilih **KATALOG > Model** untuk meneroka model yang tersedia
3. **Sambung ke Foundry**: Dalam paparan Chat, pilih **Urus Model Bahasa**, pilih **Tambah Model** > **Azure**, dan masukkan titik akhir projek Foundry serta kunci API seperti yang diterangkan dalam panduan migrasi.
4. **Pengujian Playground**: Pada mana-mana kad model, pilih **Cuba dalam Playground** untuk mula mencuba keupayaan model

Titik akhir projek Foundry dan titik akhir sumber yang serasi dengan OpenAI ialah URL yang berbeza. Titik akhir projek berbentuk `https://<resource>.services.ai.azure.com/api/projects/<project>` dan digunakan dengan SDK projek Foundry. Sebaliknya, SDK OpenAI bersambung kepada `https://<resource>.openai.azure.com/openai/v1/`.

Sebagai contoh, SDK projek Foundry boleh menggunakan pengesahan Microsoft Entra:

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()
```

Bagi aplikasi yang menggunakan OpenAI SDK secara langsung, tetapkan `model` kepada nama deployment. Tetapkan `AZURE_INFERENCE_CREDENTIAL` kepada kunci API Foundry, atau gunakan penyedia token Microsoft Entra sebagai gantinya.

**Dasar semakan deployment:** Semakan ini memerlukan tempoh operasi sekurang-kurangnya lapan bulan dari 12 Disember 2026. Deploy hanya model Microsoft Foundry GA yang tepat/versi/tawaran/rantau apabila bukti kitar hayat rasmi menunjukkan bahawa model itu tidak akan ditamatkan sebelum 12 Ogos 2027. Semak [jadual penamatan model Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) dan [ketersediaan rantau](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). Tarikh penamatan selepas tarikh akhir tidak membuktikan tarikh penamatan yang lebih lewat. Jika sumber tidak membuktikan tempoh operasi yang diperlukan, biarkan deployment sebagai pemegang tempat dan jangan dakwa pematuhan.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://<resource>.openai.azure.com/openai/v1/",
    api_key=os.environ["AZURE_INFERENCE_CREDENTIAL"],
)

response = client.chat.completions.create(
    model="<deployment-name>",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

Ini mengekalkan aliran kerja OpenAI SDK yang biasa: titik akhir sumber mengenal pasti sumber Foundry, pemboleh ubah persekitaran membekalkan kunci, dan `model` menamakan deployment. Untuk butiran migrasi, lihat [Berhijrah daripada GitHub Models kepada Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Mulakan penggunaan Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code), dan [Berhijrah kepada OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Pembangunan AI Edge Langkah demi Langkah

#### Langkah 1: Penerokaan dan Pemilihan Model
1. Buka paparan AI Toolkit dalam Bar Aktiviti VS Code
2. Semak Katalog Model untuk mencari model yang sesuai untuk deployment edge
3. Tapis mengikut penyedia (Microsoft Foundry Models, ONNX, Ollama) berdasarkan keperluan edge anda
4. Gunakan **Cuba dalam Playground** untuk menguji keupayaan model dengan segera

#### Langkah 2: Pembangunan Ejen
1. Gunakan **Pembina Ejen (Prompt) Pembina** untuk mencipta ejen AI yang dioptimumkan untuk edge
2. Jana prompt permulaan menggunakan penerangan bahasa semula jadi
3. Ulang dan perhalus prompt berdasarkan respons model
4. Sepadukan alat MCP untuk meningkatkan keupayaan ejen

#### Langkah 3: Pengujian dan Penilaian
1. Gunakan **Larian Pukal** untuk menguji berbilang prompt merentas model yang dipilih
2. Jalankan ejen dengan kes ujian untuk mengesahkan kefungsian
3. Nilai ketepatan dan prestasi menggunakan metrik terbina dalam atau tersuai
4. Bandingkan model dan konfigurasi yang berbeza

#### Langkah 4: Penalaan Halus dan Pengoptimuman
1. Sesuaikan model untuk kes penggunaan edge yang khusus
2. Gunakan penalaan halus khusus domain
3. Optimumkan untuk kekangan deployment edge
4. Versi dan bandingkan konfigurasi ejen yang berbeza

#### Langkah 5: Persediaan Deployment
1. Jana kod sedia produksi menggunakan Agent Builder
2. Sediakan sambungan pelayan MCP untuk penggunaan produksi
3. Sediakan pakej deployment untuk peranti edge
4. Konfigurasikan metrik pemantauan dan penilaian

## Sampel untuk AI Toolkit 

Cuba Sampel Kami
Sampel [AI Toolkit](https://github.com/Azure-Samples/AI_Toolkit_Samples) direka untuk membantu pembangun dan penyelidik meneroka serta melaksanakan penyelesaian AI dengan berkesan. 

Sampel kami merangkumi:

Kod Sampel: Contoh sedia bina yang menunjukkan fungsi AI seperti melatih, menggunakan atau menyepadukan model ke dalam aplikasi.
Dokumentasi: Panduan dan tutorial untuk membantu pengguna memahami ciri AI Toolkit dan cara menggunakannya.
Prasyarat

- Visual Studio Code
- AI Toolkit untuk Visual Studio Code
- Titik akhir projek Microsoft Foundry
- Kunci API Foundry atau pengesahan Microsoft Entra
- Foundry Local

## Amalan Terbaik untuk Pembangunan AI Edge

### Pemilihan Model
- **Had Saiz**: Pilih model yang muat dalam had memori peranti sasaran
- **Kelajuan Inferens**: Utamakan model dengan masa inferens pantas untuk aplikasi masa nyata
- **Pertukaran Ketepatan**: Seimbangkan ketepatan model dengan kekangan sumber
- **Keserasian Format**: Utamakan format ONNX atau format yang dioptimumkan untuk perkakasan bagi deployment edge

### Teknik Pengoptimuman
- **Pengkuantitian**: Gunakan pengkuantitian INT8 atau INT4 untuk mengurangkan saiz model dan meningkatkan kelajuan
- **Pemangkasan**: Buang parameter model yang tidak diperlukan untuk mengurangkan keperluan pengiraan
- **Penyulingan Pengetahuan**: Cipta model yang lebih kecil sambil mengekalkan prestasi model yang lebih besar
- **Pecutan Perkakasan**: Manfaatkan NPU, GPU atau pemecut khusus apabila tersedia

### Aliran Kerja Pembangunan
- **Pengujian Berulang**: Uji dengan kerap dalam keadaan yang menyerupai edge semasa pembangunan
- **Pemantauan Prestasi**: Pantau penggunaan sumber dan kelajuan inferens secara berterusan
- **Kawalan Versi**: Jejaki versi model dan tetapan pengoptimuman
- **Dokumentasi**: Dokumentasikan semua keputusan pengoptimuman dan pertukaran prestasi

### Pertimbangan Deployment
- **Pemantauan Sumber**: Pantau penggunaan memori, CPU dan kuasa dalam produksi
- **Strategi Sandaran**: Laksanakan mekanisme sandaran untuk kegagalan model
- **Mekanisme Kemas Kini**: Rancang kemas kini model dan pengurusan versi
- **Keselamatan**: Laksanakan langkah keselamatan yang sesuai untuk aplikasi AI edge

## Penyepaduan dengan Rangka Kerja AI Edge

### ONNX Runtime
- **Deployment Merentas Platform**: Deploy model ONNX merentas platform edge yang berbeza
- **Pengoptimuman Perkakasan**: Manfaatkan pengoptimuman khusus perkakasan ONNX Runtime
- **Sokongan Mudah Alih**: Gunakan ONNX Runtime Mobile untuk aplikasi telefon pintar dan tablet
- **Penyepaduan IoT**: Deploy pada peranti IoT menggunakan edaran ringan ONNX Runtime

### Windows ML
- **Peranti Windows**: Optimumkan untuk peranti edge dan PC berasaskan Windows
- **Pecutan NPU**: Manfaatkan Unit Pemprosesan Neural pada peranti Windows
- **DirectML**: Gunakan DirectML untuk pecutan GPU pada platform Windows
- **Penyepaduan UWP**: Sepadukan dengan aplikasi Universal Windows Platform

### TensorFlow Lite
- **Pengoptimuman Mudah Alih**: Deploy model TensorFlow Lite pada peranti mudah alih dan terbenam
- **Delegat Perkakasan**: Gunakan delegat perkakasan khusus untuk pecutan
- **Pengawal Mikro**: Deploy pada pengawal mikro menggunakan TensorFlow Lite Micro
- **Sokongan Merentas Platform**: Deploy merentas sistem Android, iOS dan Linux terbenam

### Azure IoT Edge
- **Hibrid Awan-Edge**: Gabungkan latihan awan dengan inferens edge
- **Deployment Modul**: Deploy model AI sebagai modul IoT Edge
- **Pengurusan Peranti**: Urus peranti edge dan kemas kini model dari jauh
- **Telemetri**: Kumpulkan data prestasi dan metrik model daripada deployment edge

## Senario AI Edge Lanjutan

### Deployment Berbilang Model
- **Ensemble Model**: Deploy berbilang model untuk meningkatkan ketepatan atau menyediakan lebihan
- **Ujian/A/B**: Uji model yang berbeza secara serentak pada peranti edge
- **Pemilihan Dinamik**: Pilih model berdasarkan keadaan peranti semasa
- **Perkongsian Sumber**: Optimumkan penggunaan sumber merentas berbilang model yang dideploy

### Pembelajaran Terfederasi
- **Latihan Teragih**: Latih model merentas berbilang peranti edge
- **Pemeliharaan Privasi**: Kekalkan data latihan secara setempat sambil berkongsi penambahbaikan model
- **Pembelajaran Kolaboratif**: Dayakan peranti untuk belajar daripada pengalaman bersama
- **Penyelarasan Edge-Awan**: Selaraskan pembelajaran antara peranti edge dengan infrastruktur awan

### Pemprosesan Masa Nyata
- **Pemprosesan Strim**: Proses strim data berterusan pada peranti edge
- **Inferens Kependaman Rendah**: Optimumkan untuk kependaman inferens minimum
- **Pemprosesan Kelompok**: Proses kelompok data pada peranti edge dengan cekap
- **Pemprosesan Adaptif**: Laraskan pemprosesan berdasarkan keupayaan peranti semasa

## Penyelesaian Masalah Pembangunan AI Edge

### Isu Lazim
- **Kekangan Memori**: Model terlalu besar untuk memori peranti sasaran
- **Kelajuan Inferens**: Inferens model terlalu perlahan untuk keperluan masa nyata
- **Kemerosotan Ketepatan**: Pengoptimuman mengurangkan ketepatan model secara tidak boleh diterima
- **Keserasian Perkakasan**: Model tidak serasi dengan perkakasan sasaran

### Strategi Penyahpepijatan
- **Pemprofilan Prestasi**: Gunakan ciri pengesanan AI Toolkit untuk mengenal pasti kesesakan
- **Pemantauan Sumber**: Pantau penggunaan memori dan CPU semasa pembangunan
- **Pengujian Berperingkat**: Uji pengoptimuman secara berperingkat untuk mengasingkan isu
- **Simulasi Perkakasan**: Gunakan alat pembangunan untuk mensimulasikan perkakasan sasaran

### Penyelesaian Pengoptimuman
- **Pengkuantitian Lanjutan**: Gunakan teknik pengkuantitian yang lebih agresif
- **Seni Bina Model**: Pertimbangkan seni bina model lain yang dioptimumkan untuk edge
- **Pengoptimuman Prapemprosesan**: Optimumkan prapemprosesan data untuk kekangan edge
- **Pengoptimuman Inferens**: Gunakan pengoptimuman inferens khusus perkakasan

## Sumber dan Langkah Seterusnya

### Dokumentasi Rasmi
- [Dokumentasi Pembangun AI Toolkit](https://aka.ms/AIToolkit/doc)
- [Panduan Pemasangan dan Persediaan](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [Dokumentasi Aplikasi Pintar VS Code](https://code.visualstudio.com/docs/intelligentapps)
- [Berhijrah daripada GitHub Models kepada Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Titik akhir Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Jadual penamatan model Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Berhijrah daripada Azure AI Inference SDK kepada OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Mulakan penggunaan Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Protokol Konteks Model (MCP) Dokumentasi](https://modelcontextprotocol.io/)

### Komuniti dan Sokongan
- [Repositori GitHub AI Toolkit](https://github.com/microsoft/vscode-ai-toolkit)
- [Isu GitHub dan Permintaan Ciri](https://aka.ms/AIToolkit/feedback)
- [Komuniti Discord Azure AI Foundry](https://aka.ms/azureaifoundry/discord)
- [Marketplace Sambungan VS Code](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Sumber Teknikal
- [Dokumentasi ONNX Runtime](https://onnxruntime.ai/)
- [Dokumentasi Ollama](https://ollama.ai/)
- [Dokumentasi Windows ML](https://docs.microsoft.com/en-us/windows/ai/)
- [Dokumentasi Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Laluan Pembelajaran
- [Kursus Asas AI Edge](../Module01/README.md)
- [Panduan Model Bahasa Kecil](../Module02/README.md)
- [Strategi Deployment Edge](../Module03/README.md)
- [Pembangunan AI Edge Windows](./windowdeveloper.md)

### Sumber Tambahan
- **Statistik Repositori**: 1.8k+ bintang, 150+ fork, 18+ penyumbang
- **Lesen**: Lesen MIT
- **Keselamatan**: Dasar keselamatan Microsoft terpakai
- **Telemetri**: Mematuhi tetapan telemetri VS Code

## Kesimpulan

AI Toolkit untuk Visual Studio Code ialah platform menyeluruh bagi pembangunan AI moden, yang menyediakan keupayaan pembangunan ejen yang dipermudah dan amat berguna untuk aplikasi AI Edge. Dengan katalog model yang menyokong penyedia seperti Microsoft Foundry Models, Anthropic, OpenAI dan Google, digabungkan dengan pelaksanaan setempat melalui ONNX dan Ollama, toolkit ini menawarkan fleksibiliti yang diperlukan untuk pelbagai senario deployment edge.

Kekuatan toolkit ini terletak pada pendekatan bersepadunya—daripada penemuan model dan percubaan dalam Playground hinggalah pembangunan ejen yang canggih dengan Prompt Builder, keupayaan penilaian menyeluruh dan penyepaduan alat MCP yang lancar. Bagi pembangun AI Edge, ini membolehkan prototaip dan pengujian pantas ejen AI sebelum deployment edge, serta keupayaan untuk mengulangi pembangunan dengan cepat dan mengoptimumkan aplikasi bagi persekitaran yang mempunyai kekangan sumber.

Kelebihan utama untuk pembangunan AI Edge termasuk:
- **Percubaan Pantas**: Uji model dan ejen dengan pantas sebelum membuat keputusan untuk deployment edge
- **Fleksibiliti Berbilang Penyedia**: Akses model daripada pelbagai sumber untuk mencari penyelesaian edge yang optimum
- **Pembangunan Setempat**: Uji dengan ONNX dan Ollama untuk pembangunan luar talian yang memelihara privasi
- **Kesediaan Produksi**: Jana kod sedia produksi dan sepadukan dengan alat luaran melalui MCP
- **Penilaian Menyeluruh**: Gunakan metrik terbina dalam dan tersuai untuk mengesahkan prestasi AI edge

Memandangkan AI semakin beralih ke senario deployment edge, AI Toolkit untuk VS Code menyediakan persekitaran pembangunan dan aliran kerja yang diperlukan untuk membina, menguji dan mengoptimumkan aplikasi pintar bagi persekitaran yang mempunyai kekangan sumber. Sama ada anda membangunkan penyelesaian IoT, aplikasi AI mudah alih atau sistem kecerdasan terbenam, set ciri menyeluruh dan aliran kerja bersepadu toolkit ini menyokong keseluruhan kitar hayat pembangunan AI edge.

Dengan pembangunan berterusan dan komuniti yang aktif (1.8k+ bintang GitHub), AI Toolkit kekal di barisan hadapan alat pembangunan AI, sentiasa berkembang untuk memenuhi keperluan pembangun AI moden yang membina aplikasi untuk senario deployment edge.

[Foundry Local Seterusnya](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->