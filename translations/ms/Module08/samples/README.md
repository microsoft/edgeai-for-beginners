# Modul 08 Sampel: Panduan Pembangunan Foundry Local

## Gambaran Keseluruhan

Koleksi komprehensif ini menunjukkan kedua-dua pendekatan **Foundry Local SDK** dan **Perintah Shell** untuk membina aplikasi AI sedia produksi. Setiap sampel mempamerkan aspek pembangunan AI pinggir yang berbeza, daripada integrasi REST asas hingga sistem berbilang ejen lanjutan.

Contoh Python menggunakan Foundry Local Python SDK 2.5.0. Contoh ini memulakan
`FoundryLocalManager`, memuat turun secara eksplisit/dan memuatkan model katalog, memulakan
perkhidmatan HTTP pilihan, dan menggunakan `manager.urls[0]` untuk permintaan yang serasi dengan OpenAI.
Klien luaran boleh menggunakan titik akhir yang dilaporkan oleh `foundry server status`.

## Pendekatan Pembangunan: SDK berbanding Perintah Shell

### Gunakan Foundry Local SDK apabila:

- **Kawalan Terprogram**: Anda memerlukan kawalan penuh ke atas kitar hayat ejen, penilaian atau aliran kerja pelaksanaan
- **Alat Tersuai**: Membina automasi untuk Foundry Local (CI/Integrasi CD, pengaturan berbilang ejen)
- **Akses Terperinci**: Memerlukan metadata ejen terperinci, pengawalan versi atau kawalan pelaksana penilaian
- **Integrasi Python**: Bekerja dalam persekitaran yang banyak menggunakan Python atau membenamkan logik Foundry ke dalam aplikasi yang lebih luas
- **Aliran Kerja Perusahaan**: Melaksanakan aliran kerja modular dan saluran paip penilaian boleh ulang yang sejajar dengan seni bina rujukan Microsoft

### Gunakan Perintah Shell apabila:

- **Pengujian Pantas**: Melakukan pengujian setempat dengan pantas, melancarkan ejen secara manual atau mengesahkan persediaan
- **Kesederhanaan CLI**: Memerlukan operasi CLI yang mudah untuk memulakan/dan menghentikan ejen, menyemak log atau menjalankan penilaian asas
- **Automasi Ringan**: Menskiripkan automasi ringkas tanpa memerlukan integrasi SDK penuh
- **Pengulangan Pantas**: Kitaran penyahpepijatan dan pembangunan, terutamanya dalam persekitaran terkekang atau pelaksanaan pada peringkat kumpulan sumber
- **Persediaan & Pengesahan**: Konfigurasi persekitaran awal dan tugasan pengesahan pantas

## Amalan Terbaik & Aliran Kerja yang Disyorkan

Berdasarkan prinsip pengurusan kitar hayat ejen, penjejakan kebergantungan dan kebolehulangan dengan keistimewaan minimum:

### Fasa 1: Asas & Persediaan
1. **Mulakan dengan Perintah Shell** untuk persediaan awal dan pengesahan pantas
2. **Sahkan Persekitaran** menggunakan alat CLI dan pelaksanaan model asas
3. **Uji Ketersambungan** dengan panggilan REST ringkas dan pemeriksaan kesihatan

### Fasa 2: Pembangunan & Integrasi
1. **Beralih kepada SDK** untuk aliran kerja yang boleh diskala dan dijejak
2. **Laksanakan Kawalan Terprogram** untuk interaksi ejen yang kompleks
3. **Bina Alat Tersuai** untuk templat sedia komuniti dan integrasi Azure OpenAI

### Fasa 3: Produksi & Skala
1. **Pendekatan Hibrid** menggabungkan CLI untuk operasi dan SDK untuk logik aplikasi
2. **Integrasi Perusahaan** dengan saluran paip pemantauan, pengelogan dan pelaksanaan
3. **Sumbangan Komuniti** melalui templat boleh guna semula dan amalan terbaik

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->