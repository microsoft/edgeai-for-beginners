# Bab 06: Sistem Agentik SLM: Tinjauan Komprehensif

Bab ini memperkenalkan agen AI dan Model Bahasa Kecil (SLM) melalui tiga pelajaran: konsep agen dan integrasi lokal yang terdokumentasi, pemanggilan fungsi, dan Model Context Protocol (MCP). Contoh-contohnya membedakan Python yang dapat dijalankan dari perbandingan konseptual agar Anda dapat memeriksa setiap API berdasarkan dokumentasi terkininya.

## [Bagian 1: Dasar-Dasar Agen AI dan Model Bahasa Kecil](./01.IntroduceAgent.md)

Bagian pertama memperkenalkan konsep agen, model kecil, dan kompromi dalam penerapan edge. Bagian ini mencakup satu contoh Python terdokumentasi yang menggunakan Microsoft Agent Framework dengan Foundry Local. Perbandingan dengan runtime lain bersifat konseptual, bukan petunjuk instalasi atau contoh API yang telah diverifikasi.

### Konsep Utama yang Dibahas:
- **Konsep agen**: Cara model, alat, dan aplikasi bekerja bersama
- **Dasar-dasar SLM**: Dampak ukuran dan kemampuan model lokal terhadap kebutuhan perangkat
- **Kompromi dalam penerapan edge**: Pertimbangan format model, perangkat keras, dan inferensi lokal
- **Integrasi terdokumentasi**: Contoh Python untuk menghubungkan agen ke Foundry Local

Pelajaran ini menjelaskan pendekatan runtime lain pada tingkat konseptual. Pelajaran ini tidak menyatakan bahwa pemrosesan lokal saja menjamin privasi, keamanan, atau operasi luring.

## [Bagian 2: Pemanggilan Fungsi pada Model Bahasa Kecil](./02.FunctionCalling.md)

Bagian kedua mengulas secara mendalam **kemampuan pemanggilan fungsi**, mekanisme yang mengubah model bahasa statis menjadi agen AI dinamis yang mampu berinteraksi di dunia nyata. Ulasan teknis mendalam ini mencakup alur kerja lengkap, mulai dari deteksi maksud hingga integrasi respons.

### Area Implementasi Utama:
- **Alur Kerja Sistematis**: Pembahasan terperinci tentang integrasi alat, definisi fungsi, deteksi maksud, pembuatan keluaran JSON, dan eksekusi eksternal
- **Integrasi Foundry Local**: Contoh Python yang menggunakan SDK terkini dan bentuk permintaan pemanggilan alat yang kompatibel dengan OpenAI
- **Pola konseptual**: Contoh alat kustom, alur kerja multi-langkah, dan validasi di sisi aplikasi
- **Pertimbangan Produksi**: Pembatasan laju, pencatatan audit, langkah-langkah keamanan, dan strategi pengoptimalan kinerja

Pelajaran ini membedakan contoh Foundry Local yang dapat dijalankan dari integrasi konseptual atau yang dihosting secara eksternal, yang memerlukan pengaturan paket dan layanan terkini tersendiri.

## [Bagian 3: Model Context Protocol (MCP) Integrasi](./03.IntroduceMCP.md)

Bagian terakhir memperkenalkan **Model Context Protocol (MCP)**, standar terbuka untuk menghubungkan aplikasi AI dengan alat dan data. Contoh-contohnya menggunakan SDK Python resmi `mcp` 2.3.0 dan membahas stdio serta transportasi Streamable HTTP terkini.

### Sorotan Integrasi:
- **Arsitektur protokol**: Host, klien, server, serta alat, sumber daya, dan prompt yang mereka sediakan
- **Alur protokol terkini**: Metadata penemuan, permintaan HTTP POST tanpa status, dan respons yang terikat pada permintaan
- **Transportasi**: stdio untuk subproses lokal dan Streamable HTTP untuk akses jaringan; aliran GET lama sudah usang
- **Keamanan**: Validasi Origin, pengikatan lokal, autentikasi, keluaran alat yang tidak tepercaya, dan sandboxing

MCP tidak bergantung pada ukuran model atau penyedia. Menghubungkan server tidak otomatis membuat alatnya aman; aplikasi host harus memvalidasi keluaran dan mengendalikan izin.

## Implikasi Strategis

Ketiga bagian ini bersama-sama membangun pemahaman, mulai dari dasar-dasar agen, dilanjutkan dengan pemanggilan fungsi, hingga interoperabilitas MCP:

- **Pemilihan model** menyeimbangkan kualitas tugas dengan keterbatasan perangkat
- **Alat yang dikendalikan aplikasi** dapat memperluas kemampuan model
- **MCP** menyediakan protokol bersama untuk menghubungkan klien dan server
- **Kontrol keamanan** tetap menjadi tanggung jawab aplikasi dan server

Pelajaran ini menggunakan integrasi lokal terdokumentasi jika tersedia dan dengan jelas menandai pola kode yang belum diverifikasi sebagai konseptual. Pastikan versi paket, kemampuan model, dan perilaku keamanan sebelum mengadaptasi contoh untuk aplikasi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->