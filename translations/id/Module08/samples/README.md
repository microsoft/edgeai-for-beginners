# Modul 08 Contoh: Panduan Pengembangan Foundry Local

## Ringkasan

Kumpulan komprehensif ini menunjukkan pendekatan **Foundry Local SDK** dan **Perintah Shell** untuk membangun aplikasi AI siap produksi. Setiap contoh menampilkan berbagai aspek pengembangan AI edge, mulai dari integrasi REST dasar hingga sistem multi-agen tingkat lanjut.

Contoh Python menggunakan Foundry Local Python SDK 2.5.0. Contoh-contoh ini menginisialisasi
`FoundryLocalManager`, mengunduh secara eksplisit/dan memuat model katalog, memulai
layanan HTTP opsional, dan menggunakan `manager.urls[0]` untuk permintaan yang kompatibel dengan OpenAI.
Klien eksternal dapat menggunakan titik akhir yang dilaporkan oleh `foundry server status`.

## Pendekatan Pengembangan: SDK vs Perintah Shell

### Gunakan Foundry Local SDK jika:

- **Kontrol Terprogram**: Anda memerlukan kendali penuh atas siklus hidup agen, evaluasi, atau alur kerja penerapan
- **Perangkat Kustom**: Membangun otomatisasi di sekitar Foundry Local (integrasi CI/dan orkestrasi multi-agen)
- **Akses Terperinci**: Memerlukan metadata agen, pembuatan versi, atau kendali runner evaluasi yang terperinci
- **Integrasi Python**: Bekerja di lingkungan yang banyak menggunakan Python atau menyematkan logika Foundry ke dalam aplikasi yang lebih luas
- **Alur Kerja Perusahaan**: Menerapkan alur kerja modular dan pipeline evaluasi yang dapat direproduksi, selaras dengan arsitektur referensi Microsoft

### Gunakan Perintah Shell jika:

- **Pengujian Cepat**: Melakukan pengujian lokal secara cepat, peluncuran agen manual, atau verifikasi penyiapan
- **Kesederhanaan CLI**: Memerlukan operasi CLI yang sederhana untuk memulai/dan menghentikan agen, memeriksa log, atau melakukan evaluasi dasar
- **Otomatisasi Ringan**: Membuat skrip otomatisasi sederhana tanpa memerlukan integrasi SDK sepenuhnya
- **Iterasi Cepat**: Siklus debug dan pengembangan, terutama di lingkungan terbatas atau penerapan tingkat grup sumber daya
- **Penyiapan & Validasi**: Konfigurasi lingkungan awal dan tugas verifikasi cepat

## Praktik Terbaik & Alur Kerja yang Direkomendasikan

Berdasarkan prinsip pengelolaan siklus hidup agen, pelacakan dependensi, dan reproduktibilitas dengan hak akses minimum:

### Fase 1: Fondasi & Penyiapan
1. **Mulai dengan Perintah Shell** untuk penyiapan awal dan validasi cepat
2. **Verifikasi Lingkungan** menggunakan alat CLI dan penerapan model dasar
3. **Uji Konektivitas** dengan panggilan REST sederhana dan pemeriksaan kesehatan

### Fase 2: Pengembangan & Integrasi
1. **Beralih ke SDK** untuk alur kerja yang dapat diskalakan dan dilacak
2. **Terapkan Kontrol Terprogram** untuk interaksi agen yang kompleks
3. **Bangun Alat Kustom** untuk templat siap komunitas dan integrasi Azure OpenAI

### Fase 3: Produksi & Skala
1. **Pendekatan Hibrida** dengan menggabungkan CLI untuk operasi dan SDK untuk logika aplikasi
2. **Integrasi Perusahaan** dengan pemantauan, pencatatan log, dan pipeline penerapan
3. **Kontribusi Komunitas** melalui templat yang dapat digunakan kembali dan praktik terbaik

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->