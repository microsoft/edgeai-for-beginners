# Demo WebGPU + ONNX Runtime

Demo ini menunjukkan cara menjalankan model AI langsung di browser menggunakan WebGPU untuk akselerasi perangkat keras dan ONNX Runtime Web.

## Yang Ditunjukkan

- **AI berbasis browser**: Menjalankan model sepenuhnya di browser
- **Akselerasi WebGPU**: Inferensi yang dipercepat perangkat keras jika tersedia
- **Mengutamakan privasi**: Tidak ada data yang meninggalkan perangkat Anda
- **Tanpa Instalasi**: Berfungsi di browser apa pun yang kompatibel
- **Penggantian yang Lancar**: Beralih ke CPU jika WebGPU tidak tersedia

## Persyaratan

**Kompatibilitas Browser:**
- Chrome/Edge 113+ dengan WebGPU diaktifkan
- Periksa status WebGPU: `chrome://gpu`
- Aktifkan WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Menjalankan Demo

### Opsi 1: Server Lokal (Disarankan)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Opsi 2: Live Server VS Code

1. Pasang ekstensi "Live Server" di VS Code
2. Klik kanan `index.html` → "Buka dengan Live Server"
3. Demo terbuka secara otomatis di browser

## Yang Akan Anda Lihat

1. **Deteksi WebGPU**: Memeriksa kompatibilitas browser
2. **Pemuatan Model**: Mengunduh dan menginisialisasi pengklasifikasi MNIST
3. **Eksekusi Inferensi**: Menjalankan prediksi pada data sampel
4. **Metrik Performa**: Menampilkan waktu pemuatan dan kecepatan inferensi
5. **Tampilan Hasil**: Keyakinan prediksi dan keluaran mentah

## Performa yang Diharapkan

| Penyedia Eksekusi | Pemuatan Model | Inferensi | Catatan |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 dtk | ~10–50 md | Dipercepat perangkat keras |
| **CPU (WASM)** | ~2–5 dtk | ~50–200 md | Penggantian perangkat lunak |

## Pemecahan Masalah

**WebGPU Tidak Tersedia:**
- Perbarui ke Chrome/Edge 113+
- Aktifkan WebGPU di `chrome://flags`
- Pastikan driver GPU sudah terbaru
- Demo akan otomatis beralih ke CPU

**Kesalahan Pemuatan:**
- Pastikan Anda menyajikannya melalui HTTP (bukan file://)
- Periksa koneksi jaringan untuk mengunduh model
- Pastikan CORS tidak memblokir model ONNX

**Masalah Performa:**
- WebGPU memberikan peningkatan kecepatan yang signifikan dibandingkan CPU
- Proses pertama mungkin lebih lambat karena model sedang diunduh
- Proses selanjutnya menggunakan cache browser

## Integrasi dengan Foundry Local

Demo WebGPU ini melengkapi Foundry Local dengan menunjukkan:

- **Inferensi sisi klien** untuk privasi maksimal
- **Kemampuan offline** saat internet tidak tersedia  
- **Penerapan edge** untuk lingkungan dengan sumber daya terbatas
- **Arsitektur hibrida** yang menggabungkan inferensi lokal dan server

Untuk aplikasi produksi, pertimbangkan untuk:
- Menggunakan Foundry Local untuk inferensi sisi server
- Menggunakan WebGPU untuk prapemrosesan sisi klien/pascapemrosesan
- Menerapkan perutean cerdas antara inferensi lokal/dan jarak jauh

## Detail Teknis

**Model yang Digunakan:**
- Pengklasifikasi digit MNIST (Format ONNX)
- Masukan: gambar skala abu-abu 28x28
- Keluaran: distribusi probabilitas 10 kelas
- Ukuran: ~500KB (diunduh dengan cepat)

**ONNX Runtime Web:**
- Penyedia eksekusi WebGPU untuk akselerasi GPU
- Penyedia eksekusi WASM untuk penggantian CPU
- Optimisasi otomatis dan optimisasi graf

**API Browser:**
- WebGPU untuk akses perangkat keras
- Web Workers untuk pemrosesan latar belakang (peningkatan di masa mendatang)
- WebAssembly untuk komputasi yang efisien

## Langkah Berikutnya

- Coba dengan model ONNX khusus
- Terapkan pengunggahan dan klasifikasi gambar sungguhan
- Tambahkan inferensi streaming untuk model yang lebih besar
- Integrasikan dengan kamera/masukan mikrofon

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->