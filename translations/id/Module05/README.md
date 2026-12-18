# Bab 05: SLMOps - Panduan Lengkap Operasi Model Bahasa Kecil

## Ikhtisar

SLMOps (Operasi Model Bahasa Kecil) merupakan pendekatan revolusioner untuk penerapan AI yang mengutamakan efisiensi, efektivitas biaya, dan kemampuan komputasi edge. Panduan komprehensif ini membahas seluruh siklus hidup operasi SLM, mulai dari memahami konsep dasar hingga menerapkan deployment yang siap produksi.

---

## [Bagian 1: Pengantar SLMOps](./01.IntroduceSLMOps.md)

**Merevolusi Operasi AI di Edge**

Bab dasar ini memperkenalkan pergeseran paradigma dari operasi AI berskala besar tradisional ke Operasi Model Bahasa Kecil (SLMOps). Anda akan mengetahui bagaimana SLMOps menjawab tantangan penting dalam menerapkan AI pada skala besar sekaligus menjaga efisiensi biaya dan kepatuhan privasi.

**Yang Akan Anda Pelajari:**
- Kemunculan dan pentingnya SLMOps dalam strategi AI modern
- Bagaimana SLM menjembatani kesenjangan antara kinerja dan efisiensi sumber daya
- Prinsip operasional inti, termasuk pengelolaan sumber daya yang cerdas dan arsitektur yang mengutamakan privasi
- Tantangan penerapan di dunia nyata beserta solusinya
- Dampak strategis terhadap bisnis dan keunggulan kompetitif

**Inti Penting:** SLMOps mendemokratisasi penerapan AI dengan menyediakan kemampuan pemrosesan bahasa tingkat lanjut bagi organisasi yang memiliki infrastruktur teknis terbatas, sehingga memungkinkan siklus pengembangan yang lebih cepat dan biaya operasional yang lebih terprediksi.

---

## [Bagian 2: Distilasi Model - Dari Teori ke Praktik](./02.SLMOps-Distillation.md)

**Menciptakan Model Efisien melalui Transfer Pengetahuan**

Distilasi model merupakan teknik utama untuk menciptakan model yang lebih kecil dan efisien, tetapi tetap mempertahankan kinerja model yang lebih besar. Bab ini memberikan panduan komprehensif untuk menerapkan alur kerja distilasi yang mentransfer pengetahuan dari model guru berukuran besar ke model siswa yang ringkas.

**Yang Akan Anda Pelajari:**
- Konsep dasar dan manfaat distilasi model
- Proses distilasi dua tahap: pembuatan data sintetis dan pelatihan model siswa
- Strategi penerapan praktis menggunakan model mutakhir seperti DeepSeek V3 dan Phi-4-mini
- Alur kerja distilasi Azure ML dengan contoh langsung
- Praktik terbaik untuk penyetelan hiperparameter dan strategi evaluasi
- Studi kasus nyata yang menunjukkan peningkatan signifikan dalam biaya dan kinerja

**Inti Penting:** Distilasi model memungkinkan organisasi mengurangi waktu inferensi sebesar 85% dan kebutuhan memori sebesar 95% sambil mempertahankan 92% akurasi model asli, sehingga kemampuan AI tingkat lanjut dapat diterapkan secara praktis.

---

## [Bagian 3: Penyetelan Halus - Menyesuaikan Model untuk Tugas Tertentu](./03.SLMOps-Finetuing.md)

**Menyesuaikan Model Pralatih dengan Kebutuhan Unik Anda**

Penyetelan halus mengubah model serbaguna menjadi solusi khusus yang disesuaikan dengan kasus penggunaan dan bidang Anda. Bab ini membahas segala hal, mulai dari penyesuaian parameter dasar hingga teknik lanjutan seperti LoRA dan QLoRA untuk kustomisasi model yang efisien.

**Yang Akan Anda Pelajari:**
- Ikhtisar komprehensif metodologi penyetelan halus dan penerapannya
- Berbagai jenis penyetelan halus: penyetelan halus penuh, penyetelan halus yang efisien dari segi parameter (PEFT), dan pendekatan khusus tugas
- Penerapan langsung menggunakan Microsoft Olive dengan contoh praktis
- Teknik lanjutan, termasuk pelatihan multi-adapter dan optimisasi hiperparameter
- Praktik terbaik untuk persiapan data, konfigurasi pelatihan, dan pengelolaan sumber daya
- Tantangan umum dan solusi terbukti untuk proyek penyetelan halus yang sukses

**Inti Penting:** Penyetelan halus dengan alat seperti Microsoft Olive memungkinkan organisasi menyesuaikan model pralatih secara efisien untuk kebutuhan tertentu sekaligus mengoptimalkan kinerja dan keterbatasan sumber daya, sehingga AI mutakhir dapat digunakan dalam beragam aplikasi.

---

## [Bagian 4: Deployment - Implementasi Model Siap Produksi](./04.SLMOps.Deployment.md)

**Menerapkan Model yang Telah Disetel Halus ke Produksi dengan Foundry Local**

Bab terakhir berfokus pada tahap deployment yang penting, mencakup konversi model, kuantisasi, dan konfigurasi produksi. Anda akan mempelajari cara menerapkan model terkuantisasi yang telah disetel halus menggunakan Foundry Local untuk mengoptimalkan kinerja dan pemanfaatan sumber daya.

**Yang Akan Anda Pelajari:**
- Prosedur lengkap penyiapan lingkungan dan instalasi alat
- Teknik konversi dan kuantisasi model untuk berbagai skenario deployment
- Konfigurasi deployment Foundry Local dengan optimisasi khusus model
- Metodologi tolok ukur kinerja dan validasi kualitas
- Pemecahan masalah deployment umum dan strategi optimisasi
- Praktik terbaik pemantauan dan pemeliharaan produksi

**Inti Penting:** Konfigurasi deployment yang tepat dengan teknik kuantisasi dapat mengurangi ukuran hingga 75% dengan tetap mempertahankan kualitas model yang memadai, sehingga memungkinkan deployment produksi yang efisien di berbagai konfigurasi perangkat keras.

---

## Memulai

Panduan ini dirancang untuk memandu Anda melalui seluruh perjalanan SLMOps, mulai dari memahami konsep dasar hingga menerapkan deployment yang siap produksi. Setiap bab dibangun berdasarkan bab sebelumnya, dengan memberikan pemahaman teoretis sekaligus keterampilan penerapan praktis.

Baik Anda seorang ilmuwan data yang ingin mengoptimalkan deployment model, teknisi DevOps yang menerapkan operasi AI, maupun pemimpin teknis yang mengevaluasi SLMOps untuk organisasi Anda, panduan komprehensif ini menyediakan pengetahuan dan alat yang diperlukan untuk menerapkan Operasi Model Bahasa Kecil dengan sukses.

**Siap memulai?** Mulailah dengan Bab 1 untuk memahami prinsip dasar SLMOps dan membangun landasan bagi teknik penerapan lanjutan yang dibahas dalam bab-bab berikutnya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->