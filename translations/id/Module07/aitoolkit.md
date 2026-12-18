# AI Toolkit untuk Visual Studio Code - Panduan Pengembangan Edge AI

## Pendahuluan

Selamat datang di panduan lengkap penggunaan AI Toolkit untuk Visual Studio Code dalam pengembangan Edge AI. Seiring kecerdasan buatan beralih dari komputasi cloud terpusat ke perangkat edge terdistribusi, pengembang memerlukan alat terintegrasi yang andal untuk menangani tantangan khusus penerapan edge—mulai dari keterbatasan sumber daya hingga kebutuhan operasi offline.

AI Toolkit untuk Visual Studio Code menjembatani kesenjangan ini dengan menyediakan lingkungan pengembangan lengkap yang dirancang khusus untuk membangun, menguji, dan mengoptimalkan aplikasi AI agar berjalan efisien di perangkat edge. Baik Anda mengembangkan aplikasi untuk sensor IoT, perangkat seluler, sistem tertanam, maupun server edge, toolkit ini menyederhanakan seluruh alur kerja pengembangan dalam lingkungan VS Code yang familier.

Panduan ini akan membahas konsep penting, alat, dan praktik terbaik untuk memanfaatkan AI Toolkit dalam proyek Edge AI Anda, mulai dari pemilihan model awal hingga penerapan produksi.

## Ikhtisar

AI Toolkit untuk Visual Studio Code adalah ekstensi andal yang menyederhanakan pengembangan agen dan pembuatan aplikasi AI. Toolkit ini menyediakan kemampuan menyeluruh untuk menjelajahi, mengevaluasi, dan menerapkan model AI dari penyedia seperti Microsoft Foundry Models, Anthropic, OpenAI, dan Google, sekaligus mendukung eksekusi model lokal menggunakan ONNX dan Ollama.

Keunggulan AI Toolkit adalah pendekatannya yang menyeluruh terhadap seluruh siklus pengembangan AI. Tidak seperti alat pengembangan AI tradisional yang berfokus pada aspek tertentu, AI Toolkit menyediakan lingkungan terintegrasi yang mencakup penemuan model, eksperimen, pengembangan agen, evaluasi, dan penerapan—semuanya dalam lingkungan VS Code yang familier.

Platform ini dirancang khusus untuk pembuatan prototipe cepat dan penerapan produksi, dengan fitur seperti pembuatan prompt, starter cepat, integrasi MCP yang lancar (Model Context Protocol) dan integrasi alat, serta kemampuan evaluasi yang luas. Untuk pengembangan Edge AI, artinya Anda dapat mengembangkan, menguji, dan mengoptimalkan aplikasi AI untuk skenario penerapan edge secara efisien, sekaligus mempertahankan seluruh alur kerja pengembangan di VS Code.

## Tujuan Pembelajaran

Di akhir panduan ini, Anda akan mampu:

### Kompetensi Inti
- **Menginstal dan mengonfigurasi** AI Toolkit untuk Visual Studio Code bagi alur kerja pengembangan Edge AI
- **Menjelajahi dan menggunakan** antarmuka AI Toolkit, termasuk Katalog Model, Playground, dan Agent Builder
- **Memilih dan mengevaluasi** model AI yang sesuai untuk penerapan edge berdasarkan kinerja dan keterbatasan sumber daya
- **Mengonversi dan mengoptimalkan** model menggunakan format ONNX dan teknik kuantisasi untuk perangkat edge

### Keterampilan Pengembangan Edge AI
- **Merancang dan menerapkan** aplikasi Edge AI menggunakan lingkungan pengembangan terintegrasi
- **Melakukan pengujian model** dalam kondisi mirip edge menggunakan inferensi lokal dan pemantauan sumber daya
- **Membuat dan menyesuaikan** agen AI yang dioptimalkan untuk skenario penerapan edge
- **Mengevaluasi kinerja model** menggunakan metrik yang relevan dengan komputasi edge (latensi, penggunaan memori, akurasi)

### Pengoptimalan dan Penerapan
- **Menerapkan kuantisasi dan pruning** untuk mengurangi ukuran model sambil mempertahankan kinerja yang memadai
- **Mengoptimalkan model** untuk platform perangkat keras edge tertentu, termasuk akselerasi CPU, GPU, dan NPU
- **Menerapkan praktik terbaik** untuk pengembangan Edge AI, termasuk pengelolaan sumber daya dan strategi fallback
- **Menyiapkan model dan aplikasi** untuk penerapan produksi pada perangkat edge

### Konsep Edge AI Lanjutan
- **Mengintegrasikan dengan framework Edge AI** termasuk ONNX Runtime, Windows ML, dan TensorFlow Lite
- **Menerapkan arsitektur multi-model** dan skenario pembelajaran terfederasi untuk lingkungan edge
- **Mengatasi masalah umum Edge AI** termasuk keterbatasan memori, kecepatan inferensi, dan kompatibilitas perangkat keras
- **Merancang strategi pemantauan dan pencatatan log** untuk aplikasi Edge AI dalam produksi

### Penerapan Praktis
- **Membangun solusi Edge AI menyeluruh** mulai dari pemilihan model hingga penerapan
- **Menunjukkan kemahiran** dalam alur kerja pengembangan dan teknik pengoptimalan khusus edge
- **Menerapkan konsep yang dipelajari** pada kasus penggunaan Edge AI di dunia nyata, termasuk aplikasi IoT, seluler, dan tertanam
- **Mengevaluasi dan membandingkan** berbagai strategi penerapan Edge AI beserta komprominya

## Fitur Utama untuk Pengembangan Edge AI

### 1. Katalog dan Penemuan Model
- **Dukungan Multi-Penyedia**: Jelajahi dan akses model AI dari Microsoft Foundry Models, Anthropic, OpenAI, Google, dan penyedia lainnya
- **Integrasi Model Lokal**: Penemuan model ONNX dan Ollama untuk penerapan edge yang lebih mudah
- **Microsoft Foundry Models**: Hubungkan ke model yang telah diterapkan menggunakan endpoint proyek Foundry dan kunci API atau autentikasi Microsoft Entra
- **Perbandingan Model**: Bandingkan model secara berdampingan untuk menemukan keseimbangan optimal sesuai keterbatasan perangkat edge

### 2. Playground Interaktif
- **Lingkungan Pengujian Interaktif**: Bereksperimen dengan cepat dengan kemampuan model dalam lingkungan terkendali
- **Dukungan Multimodal**: Uji menggunakan gambar, teks, dan input lain yang umum dalam skenario edge
- **Eksperimen Real-Time**: Dapatkan umpan balik langsung tentang respons dan kinerja model
- **Pengoptimalan Parameter**: Sesuaikan parameter model untuk memenuhi kebutuhan penerapan edge

### 3. Pembuat (Agen) Prompt
- **Pembuatan Bahasa Alami**: Buat prompt awal menggunakan deskripsi bahasa alami
- **Penyempurnaan Iteratif**: Tingkatkan prompt berdasarkan respons dan kinerja model
- **Dekomposisi Tugas**: Uraikan tugas kompleks menggunakan rangkaian prompt dan output terstruktur
- **Dukungan Variabel**: Gunakan variabel dalam prompt untuk perilaku agen yang dinamis
- **Pembuatan Kode Produksi**: Buat kode siap produksi untuk pengembangan aplikasi yang cepat

### 4. Eksekusi Massal dan Evaluasi
- **Pengujian Multi-Model**: Jalankan beberapa prompt secara bersamaan pada model yang dipilih
- **Pengujian Skala Besar yang Efisien**: Uji berbagai input dan konfigurasi secara efisien
- **Kasus Uji Kustom**: Jalankan agen dengan kasus uji untuk memvalidasi fungsionalitas
- **Perbandingan Kinerja**: Bandingkan hasil dari berbagai model dan konfigurasi

### 5. Evaluasi Model dengan Dataset
- **Metrik Standar**: Uji model AI menggunakan evaluator bawaan (Skor F1, relevansi, kemiripan, koherensi)
- **Evaluator Kustom**: Buat metrik evaluasi sendiri untuk kasus penggunaan tertentu
- **Integrasi Dataset**: Uji model menggunakan dataset yang komprehensif
- **Pengukuran Kinerja**: Kuantifikasi kinerja model untuk membantu menentukan penerapan edge

### 6. Kemampuan Fine-Tuning
- **Kustomisasi Model**: Sesuaikan model untuk kasus penggunaan dan domain tertentu
- **Adaptasi Khusus**: Adaptasikan model ke domain dan persyaratan khusus
- **Pengoptimalan Edge**: Lakukan fine-tuning model khusus untuk memenuhi keterbatasan penerapan edge
- **Pelatihan Khusus Domain**: Buat model yang disesuaikan untuk kasus penggunaan edge tertentu

### 7. Integrasi Alat MCP
- **Konektivitas Alat Eksternal**: Hubungkan agen ke alat eksternal melalui server Model Context Protocol
- **Tindakan di Dunia Nyata**: Izinkan agen untuk membuat kueri basis data, mengakses API, atau menjalankan logika kustom
- **Server MCP yang Ada**: Gunakan alat dari protokol (stdio) atau HTTP (peristiwa yang dikirim server) yang sudah tersedia
- **Pengembangan MCP Kustom**: Bangun dan buat kerangka server MCP baru, lalu uji di Agent Builder

### 8. Pengembangan dan Pengujian Agen
- **Dukungan Pemanggilan Fungsi**: Izinkan agen memanggil fungsi eksternal secara dinamis
- **Pengujian Integrasi Real-Time**: Uji integrasi melalui eksekusi real-time dan penggunaan alat
- **Pembuatan Versi Agen**: Kontrol versi untuk agen dengan kemampuan membandingkan hasil evaluasi
- **Debugging dan Pelacakan**: Kemampuan pelacakan dan debugging lokal untuk pengembangan agen

## Alur Kerja Pengembangan Edge AI

### Tahap 1: Penemuan dan Pemilihan Model
1. **Jelajahi Katalog Model**: Gunakan katalog model untuk menemukan model yang sesuai untuk penerapan edge
2. **Bandingkan Kinerja**: Evaluasi model berdasarkan ukuran, akurasi, dan kecepatan inferensi
3. **Uji Secara Lokal**: Gunakan model Ollama atau ONNX untuk pengujian lokal sebelum penerapan edge
4. **Taksir Kebutuhan Sumber Daya**: Tentukan kebutuhan memori dan komputasi perangkat edge target

### Tahap 2: Pengoptimalan Model
1. **Konversi ke ONNX**: Konversi model terpilih ke format ONNX agar kompatibel dengan edge
2. **Terapkan Kuantisasi**: Kurangi ukuran model dengan kuantisasi INT8 atau INT4
3. **Pengoptimalan Perangkat Keras**: Optimalkan untuk perangkat keras edge target (ARM, x86, akselerator khusus)
4. **Validasi Kinerja**: Pastikan model yang dioptimalkan tetap memiliki akurasi yang memadai

### Tahap 3: Pengembangan Aplikasi
1. **Desain Agen**: Gunakan Agent Builder untuk membuat agen AI yang dioptimalkan untuk edge
2. **Rekayasa Prompt**: Kembangkan prompt yang berfungsi efektif dengan model edge yang lebih kecil
3. **Pengujian Integrasi**: Uji agen dalam kondisi edge yang disimulasikan
4. **Pembuatan Kode**: Buat kode yang dioptimalkan untuk penerapan produksi di edge

### Tahap 4: Evaluasi dan Pengujian
1. **Evaluasi Batch**: Uji beberapa konfigurasi untuk menemukan pengaturan edge yang optimal
2. **Pembuatan Profil Kinerja**: Analisis kecepatan inferensi, penggunaan memori, dan akurasi
3. **Simulasi Edge**: Uji dalam kondisi yang menyerupai lingkungan penerapan edge target
4. **Uji Beban**: Evaluasi kinerja dalam berbagai kondisi beban

### Tahap 5: Persiapan Penerapan
1. **Pengoptimalan Akhir**: Terapkan pengoptimalan akhir berdasarkan hasil pengujian
2. **Pengemasan untuk Penerapan**: Kemas model dan kode untuk penerapan edge
3. **Dokumentasi**: Dokumentasikan persyaratan dan konfigurasi penerapan
4. **Penyiapan Pemantauan**: Siapkan pemantauan dan pencatatan log untuk penerapan edge

## Target Pengguna untuk Pengembangan Edge AI

### Pengembang Edge AI
- Pengembang aplikasi yang membangun perangkat edge bertenaga AI dan solusi IoT
- Pengembang sistem tertanam yang mengintegrasikan kemampuan AI ke perangkat dengan sumber daya terbatas
- Pengembang seluler yang membuat aplikasi AI pada perangkat untuk ponsel cerdas dan tablet

### Insinyur Edge AI
- Insinyur AI yang mengoptimalkan model untuk penerapan edge dan mengelola alur inferensi
- Insinyur DevOps yang menerapkan dan mengelola model AI di seluruh infrastruktur edge terdistribusi
- Insinyur kinerja yang mengoptimalkan beban kerja AI sesuai keterbatasan perangkat keras edge

### Peneliti dan Pendidik
- Peneliti AI yang mengembangkan model dan algoritma efisien untuk komputasi edge
- Pendidik yang mengajarkan konsep Edge AI dan mendemonstrasikan teknik pengoptimalan
- Siswa yang mempelajari tantangan dan solusi dalam penerapan Edge AI

## Kasus Penggunaan Edge AI

### Perangkat IoT Cerdas
- **Pengenalan Gambar Real-Time**: Terapkan model visi komputer pada kamera dan sensor IoT
- **Pemrosesan Suara**: Terapkan pengenalan ucapan dan pemrosesan bahasa alami pada speaker pintar
- **Pemeliharaan Prediktif**: Jalankan model deteksi anomali pada perangkat edge industri
- **Pemantauan Lingkungan**: Terapkan model analisis data sensor untuk aplikasi lingkungan

### Aplikasi Seluler dan Tertanam
- **Penerjemahan pada Perangkat**: Terapkan model penerjemahan bahasa yang dapat berfungsi secara offline
- **Realitas Tertambah**: Terapkan pengenalan dan pelacakan objek real-time untuk aplikasi AR
- **Pemantauan Kesehatan**: Jalankan model analisis kesehatan pada perangkat wearable dan peralatan medis
- **Sistem Otonom**: Terapkan model pengambilan keputusan untuk drone, robot, dan kendaraan

### Infrastruktur Komputasi Edge
- **Pusat Data Edge**: Terapkan model AI di pusat data edge untuk aplikasi berlatensi rendah
- **Integrasi CDN**: Integrasikan kemampuan pemrosesan AI ke jaringan pengiriman konten
- **Edge 5G**: Manfaatkan komputasi edge 5G untuk aplikasi bertenaga AI
- **Komputasi Fog**: Terapkan pemrosesan AI di lingkungan komputasi fog

## Instalasi dan Penyiapan

### Instalasi Ekstensi
Instal ekstensi AI Toolkit langsung dari Visual Studio Code Marketplace:

**ID Ekstensi**: `ms-windows-ai-studio.windows-ai-studio`

**Metode Instalasi**:
1. **VS Code Marketplace**: Cari "AI Toolkit" di tampilan Extensions
2. **Baris Perintah**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Instal Langsung**: Unduh dari [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Prasyarat untuk Pengembangan Edge AI
- **Visual Studio Code**: Disarankan menggunakan versi terbaru
- **Lingkungan Python**: Python 3.8+ dengan pustaka AI yang diperlukan
- **ONNX Runtime** (Opsional): Untuk inferensi model ONNX
- **Ollama** (Opsional): Untuk penyajian model lokal
- **Alat Akselerasi Perangkat Keras**: CUDA, OpenVINO, atau akselerator khusus platform

### Konfigurasi Awal
1. **Aktivasi Ekstensi**: Buka VS Code dan pastikan AI Toolkit muncul di Activity Bar
2. **Penyiapan Penyedia Model**: Konfigurasikan akses ke Microsoft Foundry Models, OpenAI, Anthropic, atau penyedia model lainnya
3. **Lingkungan Lokal**: Siapkan lingkungan Python dan instal paket yang diperlukan
4. **Akselerasi Perangkat Keras**: Konfigurasikan akselerasi GPU/NPU jika tersedia
5. **Integrasi MCP**: Siapkan server Model Context Protocol jika diperlukan

### Daftar Periksa Penyiapan Pertama
- [ ] Ekstensi AI Toolkit telah diinstal dan diaktifkan
- [ ] Katalog model dapat diakses dan model dapat ditemukan
- [ ] Playground berfungsi untuk pengujian model
- [ ] Agent Builder dapat diakses untuk pengembangan prompt
- [ ] Lingkungan pengembangan lokal telah dikonfigurasi
- [ ] Akselerasi perangkat keras (jika tersedia) telah dikonfigurasi dengan benar

## Memulai AI Toolkit

### Panduan Mulai Cepat

Microsoft Foundry Models adalah jalur model cloud yang disarankan dalam panduan ini. GitHub Models dihentikan pada 30 Juli 2026, sehingga playground, katalog, dan API inferensinya tidak lagi tersedia. Gunakan endpoint proyek Foundry dan kunci API atau autentikasi Microsoft Entra.

1. **Instalasi**: Ikuti [panduan instalasi](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) untuk menyiapkan AI Toolkit di perangkat Anda
2. **Penemuan Model**: Dari tampilan pohon ekstensi, pilih **KATALOG > Model** untuk menjelajahi model yang tersedia
3. **Menyambungkan ke Foundry**: Di tampilan Chat, pilih **Kelola Model Bahasa**, pilih **Tambahkan Model** > **Azure**, dan masukkan endpoint proyek Foundry serta kunci API seperti yang dijelaskan dalam panduan migrasi.
4. **Pengujian di Playground**: Dari kartu model mana pun, pilih **Coba di Playground** untuk mulai bereksperimen dengan kemampuan model

Endpoint proyek Foundry dan endpoint sumber daya yang kompatibel dengan OpenAI adalah URL yang berbeda. Endpoint proyek berbentuk `https://<resource>.services.ai.azure.com/api/projects/<project>` dan digunakan dengan SDK proyek Foundry. Sebaliknya, OpenAI SDK terhubung ke `https://<resource>.openai.azure.com/openai/v1/`.

Misalnya, SDK proyek Foundry dapat menggunakan autentikasi Microsoft Entra:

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

atur `model` ke nama deployment. Atur `AZURE_INFERENCE_CREDENTIAL` ke kunci API Foundry, atau gunakan penyedia token Microsoft Entra sebagai gantinya.

**Kebijakan peninjauan deployment:** Peninjauan ini mensyaratkan sisa masa operasional minimal delapan bulan sejak 12 Desember 2026. Deploy hanya model Microsoft Foundry GA yang persis/versi/penawaran/wilayah ketika bukti siklus hidup resmi menunjukkan bahwa model tersebut tidak akan dihentikan sebelum 12 Agustus 2027. Periksa [jadwal penghentian model Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) dan [ketersediaan wilayah](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). Tanggal penghentian setelah batas waktu tersebut tidak membuktikan bahwa tanggal penghentiannya lebih lama. Jika sumber tidak membuktikan masa operasional yang disyaratkan, biarkan deployment sebagai placeholder dan jangan menyatakan kepatuhan.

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

Ini mempertahankan alur kerja OpenAI SDK yang sudah dikenal: endpoint sumber daya mengidentifikasi sumber daya Foundry, variabel lingkungan menyediakan kunci, dan `model` menentukan nama deployment. Untuk detail migrasi, lihat [Migrasi dari GitHub Models ke Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Mulai menggunakan Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code), dan [Migrasi ke OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Pengembangan AI Edge Langkah demi Langkah

#### Langkah 1: Eksplorasi dan Pemilihan Model
1. Buka tampilan AI Toolkit di Bilah Aktivitas VS Code
2. Jelajahi Katalog Model untuk mencari model yang cocok untuk deployment edge
3. Filter berdasarkan penyedia (Microsoft Foundry Models, ONNX, Ollama) sesuai kebutuhan edge Anda
4. Gunakan **Coba di Playground** untuk segera menguji kemampuan model

#### Langkah 2: Pengembangan Agen
1. Gunakan **Prompt (Agent) Builder** untuk membuat agen AI yang dioptimalkan untuk edge
2. Buat prompt awal menggunakan deskripsi dalam bahasa alami
3. Ulangi dan sempurnakan prompt berdasarkan respons model
4. Integrasikan alat MCP untuk meningkatkan kemampuan agen

#### Langkah 3: Pengujian dan Evaluasi
1. Gunakan **Jalankan Massal** untuk menguji beberapa prompt pada model yang dipilih
2. Jalankan agen dengan kasus uji untuk memvalidasi fungsionalitas
3. Evaluasi akurasi dan kinerja menggunakan metrik bawaan atau kustom
4. Bandingkan berbagai model dan konfigurasi

#### Langkah 4: Penyetelan Halus dan Optimisasi
1. Sesuaikan model untuk kasus penggunaan edge tertentu
2. Terapkan penyetelan halus khusus domain
3. Optimalkan untuk batasan deployment edge
4. Beri versi dan bandingkan berbagai konfigurasi agen

#### Langkah 5: Persiapan Deployment
1. Buat kode siap produksi menggunakan Agent Builder
2. Siapkan koneksi server MCP untuk penggunaan produksi
3. Siapkan paket deployment untuk perangkat edge
4. Konfigurasikan metrik pemantauan dan evaluasi

## Contoh untuk AI Toolkit 

Coba Contoh Kami
Contoh [AI Toolkit](https://github.com/Azure-Samples/AI_Toolkit_Samples) dirancang untuk membantu pengembang dan peneliti menjelajahi serta menerapkan solusi AI secara efektif. 

Contoh kami mencakup:

Kode Contoh: Contoh siap pakai untuk mendemonstrasikan fungsionalitas AI, seperti melatih, men-deploy, atau mengintegrasikan model ke dalam aplikasi.
Dokumentasi: Panduan dan tutorial untuk membantu pengguna memahami fitur AI Toolkit dan cara menggunakannya.
Prasyarat

- Visual Studio Code
- AI Toolkit untuk Visual Studio Code
- Endpoint proyek Microsoft Foundry
- Kunci API Foundry atau autentikasi Microsoft Entra
- Foundry Local

## Praktik Terbaik untuk Pengembangan AI Edge

### Pemilihan Model
- **Batasan Ukuran**: Pilih model yang sesuai dengan batas memori perangkat target
- **Kecepatan Inferensi**: Prioritaskan model dengan waktu inferensi cepat untuk aplikasi waktu nyata
- **Kompromi Akurasi**: Seimbangkan akurasi model dengan batasan sumber daya
- **Kompatibilitas Format**: Utamakan format ONNX atau format yang dioptimalkan untuk perangkat keras dalam deployment edge

### Teknik Optimisasi
- **Kuantisasi**: Gunakan kuantisasi INT8 atau INT4 untuk mengurangi ukuran model dan meningkatkan kecepatan
- **Pemangkasan**: Hapus parameter model yang tidak diperlukan untuk mengurangi kebutuhan komputasi
- **Distilasi Pengetahuan**: Buat model yang lebih kecil dengan kinerja setara model yang lebih besar
- **Akselerasi Perangkat Keras**: Manfaatkan NPU, GPU, atau akselerator khusus jika tersedia

### Alur Kerja Pengembangan
- **Pengujian Iteratif**: Sering-seringlah menguji dalam kondisi yang menyerupai lingkungan edge selama pengembangan
- **Pemantauan Kinerja**: Pantau terus penggunaan sumber daya dan kecepatan inferensi
- **Kontrol Versi**: Lacak versi model dan pengaturan optimisasi
- **Dokumentasi**: Dokumentasikan semua keputusan optimisasi dan kompromi kinerja

### Pertimbangan Deployment
- **Pemantauan Sumber Daya**: Pantau penggunaan memori, CPU, dan daya di lingkungan produksi
- **Strategi Fallback**: Terapkan mekanisme fallback jika model mengalami kegagalan
- **Mekanisme Pembaruan**: Rencanakan pembaruan model dan pengelolaan versi
- **Keamanan**: Terapkan langkah-langkah keamanan yang sesuai untuk aplikasi AI edge

## Integrasi dengan Kerangka Kerja AI Edge

### ONNX Runtime
- **Deployment Lintas Platform**: Deploy model ONNX di berbagai platform edge
- **Optimisasi Perangkat Keras**: Manfaatkan optimisasi khusus perangkat keras ONNX Runtime
- **Dukungan Seluler**: Gunakan ONNX Runtime Mobile untuk aplikasi ponsel cerdas dan tablet
- **Integrasi IoT**: Deploy di perangkat IoT menggunakan distribusi ringan ONNX Runtime

### Windows ML
- **Perangkat Windows**: Optimalkan untuk perangkat edge dan PC berbasis Windows
- **Akselerasi NPU**: Manfaatkan Neural Processing Unit di perangkat Windows
- **DirectML**: Gunakan DirectML untuk akselerasi GPU di platform Windows
- **Integrasi UWP**: Integrasikan dengan aplikasi Universal Windows Platform

### TensorFlow Lite
- **Optimisasi Seluler**: Deploy model TensorFlow Lite di perangkat seluler dan tertanam
- **Delegat Perangkat Keras**: Gunakan delegat perangkat keras khusus untuk akselerasi
- **Mikrokontroler**: Deploy di mikrokontroler menggunakan TensorFlow Lite Micro
- **Dukungan Lintas Platform**: Deploy di Android, iOS, dan sistem Linux tertanam

### Azure IoT Edge
- **Hibrida Cloud-Edge**: Gabungkan pelatihan cloud dengan inferensi edge
- **Deployment Modul**: Deploy model AI sebagai modul IoT Edge
- **Manajemen Perangkat**: Kelola perangkat edge dan pembaruan model dari jarak jauh
- **Telemetri**: Kumpulkan data kinerja dan metrik model dari deployment edge

## Skenario AI Edge Tingkat Lanjut

### Deployment Multi-Model
- **Ensemble Model**: Deploy beberapa model untuk meningkatkan akurasi atau redundansi
- **A/Pengujian B**: Uji berbagai model secara bersamaan di perangkat edge
- **Pemilihan Dinamis**: Pilih model berdasarkan kondisi perangkat saat ini
- **Berbagi Sumber Daya**: Optimalkan penggunaan sumber daya di antara beberapa model yang di-deploy

### Pembelajaran Terfederasi
- **Pelatihan Terdistribusi**: Latih model di beberapa perangkat edge
- **Perlindungan Privasi**: Simpan data pelatihan secara lokal sambil membagikan peningkatan model
- **Pembelajaran Kolaboratif**: Bantu perangkat belajar dari pengalaman bersama
- **Koordinasi Edge-Cloud**: Koordinasikan pembelajaran antara perangkat edge dan infrastruktur cloud

### Pemrosesan Waktu Nyata
- **Pemrosesan Aliran**: Proses aliran data berkelanjutan di perangkat edge
- **Inferensi Latensi Rendah**: Optimalkan untuk latensi inferensi minimal
- **Pemrosesan Batch**: Proses batch data secara efisien di perangkat edge
- **Pemrosesan Adaptif**: Sesuaikan pemrosesan berdasarkan kemampuan perangkat saat ini

## Pemecahan Masalah Pengembangan AI Edge

### Masalah Umum
- **Batasan Memori**: Model terlalu besar untuk memori perangkat target
- **Kecepatan Inferensi**: Inferensi model terlalu lambat untuk kebutuhan waktu nyata
- **Penurunan Akurasi**: Optimisasi mengurangi akurasi model secara berlebihan
- **Kompatibilitas Perangkat Keras**: Model tidak kompatibel dengan perangkat keras target

### Strategi Debugging
- **Pembuatan Profil Kinerja**: Gunakan fitur pelacakan AI Toolkit untuk menemukan hambatan kinerja
- **Pemantauan Sumber Daya**: Pantau penggunaan memori dan CPU selama pengembangan
- **Pengujian Bertahap**: Uji optimisasi secara bertahap untuk mengisolasi masalah
- **Simulasi Perangkat Keras**: Gunakan alat pengembangan untuk menyimulasikan perangkat keras target

### Solusi Optimisasi
- **Kuantisasi Lebih Lanjut**: Terapkan teknik kuantisasi yang lebih agresif
- **Arsitektur Model**: Pertimbangkan arsitektur model lain yang dioptimalkan untuk edge
- **Optimisasi Prapemrosesan**: Optimalkan prapemrosesan data sesuai batasan edge
- **Optimisasi Inferensi**: Gunakan optimisasi inferensi khusus perangkat keras

## Sumber Daya dan Langkah Berikutnya

### Dokumentasi Resmi
- [Dokumentasi Pengembang AI Toolkit](https://aka.ms/AIToolkit/doc)
- [Panduan Instalasi dan Penyiapan](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [Dokumentasi Aplikasi Cerdas VS Code](https://code.visualstudio.com/docs/intelligentapps)
- [Migrasi dari GitHub Models ke Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Endpoint Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Jadwal penghentian model Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Migrasi dari Azure AI Inference SDK ke OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Mulai menggunakan Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Model Context Protocol (MCP) Dokumentasi](https://modelcontextprotocol.io/)

### Komunitas dan Dukungan
- [Repositori GitHub AI Toolkit](https://github.com/microsoft/vscode-ai-toolkit)
- [Masalah dan Permintaan Fitur GitHub](https://aka.ms/AIToolkit/feedback)
- [Komunitas Discord Azure AI Foundry](https://aka.ms/azureaifoundry/discord)
- [Marketplace Ekstensi VS Code](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Sumber Daya Teknis
- [Dokumentasi ONNX Runtime](https://onnxruntime.ai/)
- [Dokumentasi Ollama](https://ollama.ai/)
- [Dokumentasi Windows ML](https://docs.microsoft.com/en-us/windows/ai/)
- [Dokumentasi Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Jalur Pembelajaran
- [Kursus Dasar-Dasar AI Edge](../Module01/README.md)
- [Panduan Model Bahasa Kecil](../Module02/README.md)
- [Strategi Deployment Edge](../Module03/README.md)
- [Pengembangan AI Edge Windows](./windowdeveloper.md)

### Sumber Daya Tambahan
- **Statistik Repositori**: 1,8 rb+ bintang, 150+ fork, 18+ kontributor
- **Lisensi**: Lisensi MIT
- **Keamanan**: Kebijakan keamanan Microsoft berlaku
- **Telemetri**: Menghormati pengaturan telemetri VS Code

## Kesimpulan

AI Toolkit untuk Visual Studio Code merupakan platform komprehensif untuk pengembangan AI modern, yang menyediakan kemampuan pengembangan agen yang efisien dan sangat bermanfaat khususnya untuk aplikasi AI Edge. Dengan katalog model yang mendukung penyedia seperti Microsoft Foundry Models, Anthropic, OpenAI, dan Google, serta eksekusi lokal melalui ONNX dan Ollama, toolkit ini menawarkan fleksibilitas yang dibutuhkan untuk beragam skenario deployment edge.

Keunggulan toolkit ini terletak pada pendekatan terintegrasinya—mulai dari penemuan model dan eksperimen di Playground hingga pengembangan agen tingkat lanjut dengan Prompt Builder, kemampuan evaluasi komprehensif, serta integrasi alat MCP yang lancar. Bagi pengembang AI Edge, ini berarti pembuatan prototipe dan pengujian agen AI secara cepat sebelum deployment edge, dengan kemampuan untuk melakukan iterasi cepat dan mengoptimalkan aplikasi untuk lingkungan dengan sumber daya terbatas.

Keunggulan utama untuk pengembangan AI Edge meliputi:
- **Eksperimen Cepat**: Uji model dan agen dengan cepat sebelum memutuskan deployment edge
- **Fleksibilitas Multi-Penyedia**: Akses model dari berbagai sumber untuk menemukan solusi edge yang optimal
- **Pengembangan Lokal**: Uji dengan ONNX dan Ollama untuk pengembangan luring yang menjaga privasi
- **Siap Produksi**: Buat kode siap produksi dan integrasikan dengan alat eksternal melalui MCP
- **Evaluasi Komprehensif**: Gunakan metrik bawaan dan kustom untuk memvalidasi kinerja AI edge

Seiring AI terus beralih ke skenario deployment edge, AI Toolkit untuk VS Code menyediakan lingkungan dan alur kerja pengembangan yang diperlukan untuk membangun, menguji, dan mengoptimalkan aplikasi cerdas bagi lingkungan dengan sumber daya terbatas. Baik Anda mengembangkan solusi IoT, aplikasi AI seluler, maupun sistem kecerdasan tertanam, rangkaian fitur komprehensif dan alur kerja terintegrasi toolkit ini mendukung seluruh siklus hidup pengembangan AI edge.

Dengan pengembangan berkelanjutan dan komunitas yang aktif (lebih dari 1,8 rb bintang GitHub), AI Toolkit tetap menjadi yang terdepan dalam perangkat pengembangan AI dan terus berkembang untuk memenuhi kebutuhan pengembang AI modern yang membangun solusi untuk skenario deployment edge.

[Foundry Local Berikutnya](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->