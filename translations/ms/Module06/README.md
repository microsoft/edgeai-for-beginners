# Bab 06: Sistem Agenik SLM: Gambaran Keseluruhan Komprehensif

Bab ini memperkenalkan agen AI dan Model Bahasa Kecil (SLM) melalui tiga pelajaran: konsep agen dan integrasi setempat yang didokumenkan, panggilan fungsi dan Protokol Konteks Model (MCP). Contoh-contoh ini membezakan Python yang boleh dijalankan daripada perbandingan konseptual supaya anda boleh menyemak setiap API berdasarkan dokumentasi semasanya.

## [Bahagian 1: Asas Agen AI dan Model Bahasa Kecil](./01.IntroduceAgent.md)

Bahagian pertama memperkenalkan konsep agen, model kecil dan pertimbangan kompromi pelaksanaan pada peranti pinggir. Bahagian ini merangkumi satu contoh Python yang didokumenkan menggunakan Microsoft Agent Framework dengan Foundry Local. Perbandingan dengan masa jalan lain bersifat konseptual, bukannya arahan pemasangan atau contoh API yang disahkan.

### Konsep Utama yang Dibincangkan:
- **Konsep agen**: Cara model, alat dan aplikasi berfungsi bersama
- **Asas SLM**: Cara saiz dan keupayaan model setempat mempengaruhi keperluan peranti
- **Pertimbangan kompromi pelaksanaan pada peranti pinggir**: Pertimbangan untuk format model, perkakasan dan inferens setempat
- **Integrasi yang didokumenkan**: Contoh Python untuk menyambungkan agen kepada Foundry Local

Pelajaran ini menerangkan pendekatan masa jalan lain pada peringkat konseptual. Pelajaran ini tidak mendakwa bahawa pemprosesan setempat sahaja menjamin privasi, keselamatan atau operasi luar talian.

## [Bahagian 2: Panggilan Fungsi dalam Model Bahasa Kecil](./02.FunctionCalling.md)

Bahagian kedua mengupas secara mendalam **keupayaan panggilan fungsi**, mekanisme yang mengubah model bahasa statik menjadi agen AI dinamik yang mampu berinteraksi dengan dunia sebenar. Kupasan teknikal ini merangkumi aliran kerja lengkap daripada pengesanan niat hingga penyepaduan respons.

### Bidang Pelaksanaan Teras:
- **Aliran Kerja Sistematik**: Penerokaan terperinci tentang integrasi alat, takrifan fungsi, pengesanan niat, penjanaan output JSON dan pelaksanaan luaran
- **Integrasi Foundry Local**: Contoh Python yang menggunakan SDK semasa dan bentuk permintaan panggilan alat yang serasi dengan OpenAI
- **Corak konseptual**: Contoh alat tersuai, aliran kerja berbilang langkah dan pengesahan pada bahagian aplikasi
- **Pertimbangan untuk Pengeluaran**: Had kadar, pengelogan audit, langkah keselamatan dan strategi pengoptimuman prestasi

Pelajaran ini membezakan contoh Foundry Local yang boleh dijalankan daripada integrasi konseptual atau yang dihoskan secara luaran, yang memerlukan persediaan pakej dan perkhidmatan semasa masing-masing.

## [Bahagian 3: Protokol Konteks Model (MCP) Integrasi](./03.IntroduceMCP.md)

Bahagian terakhir memperkenalkan **Protokol Konteks Model (MCP)**, standard terbuka untuk menyambungkan aplikasi AI dengan alat dan data. Contoh-contohnya menggunakan SDK Python rasmi `mcp` 2.3.0 dan merangkumi stdio serta pengangkutan Streamable HTTP semasa.

### Sorotan Integrasi:
- **Seni bina protokol**: Hos, klien, pelayan serta alat, sumber dan prompt yang didedahkan oleh mereka
- **Aliran protokol semasa**: Metadata penemuan, permintaan HTTP POST tanpa keadaan dan respons khusus permintaan
- **Pengangkutan**: stdio untuk subproses setempat dan Streamable HTTP untuk akses rangkaian; strim GET lama ialah kaedah legasi
- **Keselamatan**: Pengesahan Origin, pengikatan setempat, pengesahan identiti, output alat yang tidak dipercayai dan pengasingan

MCP tidak bergantung pada saiz model atau penyedia. Menyambungkan pelayan tidak secara automatik menjadikan alatnya selamat; aplikasi hos mesti mengesahkan output dan mengawal kebenaran.

## Implikasi Strategik

Secara bersama, tiga bahagian ini membina pemahaman daripada asas agen, kepada panggilan fungsi, seterusnya kepada kebolehoperasian MCP:

- **Pemilihan model** mengimbangi kualiti tugasan dengan kekangan peranti
- **Alat yang dikawal aplikasi** boleh memperluas keupayaan model
- **MCP** menyediakan protokol bersama untuk menyambungkan klien dan pelayan
- **Kawalan keselamatan** kekal menjadi tanggungjawab aplikasi dan pelayan

Pelajaran ini menggunakan integrasi setempat yang didokumenkan apabila tersedia dan menandakan dengan jelas corak kod yang belum disahkan sebagai konseptual. Sahkan versi pakej, keupayaan model dan tingkah laku keselamatan sebelum menyesuaikan contoh untuk aplikasi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->