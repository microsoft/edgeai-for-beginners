# Demo WebGPU + ONNX Runtime

Demo ini menunjukkan cara menjalankan model AI terus dalam pelayar menggunakan WebGPU untuk pecutan perkakasan dan ONNX Runtime Web.

## Perkara yang Ditunjukkan

- **AI berasaskan pelayar**: Jalankan model sepenuhnya dalam pelayar
- **Pecutan WebGPU**: Inferens dipercepatkan perkakasan apabila tersedia
- **Mengutamakan privasi**: Tiada data meninggalkan peranti anda
- **Tanpa pemasangan**: Berfungsi dalam mana-mana pelayar yang serasi
- **Sandaran lancar**: Beralih kepada CPU jika WebGPU tidak tersedia

## Keperluan

**Keserasian Pelayar:**
- Chrome/Edge 113+ dengan WebGPU didayakan
- Semak status WebGPU: `chrome://gpu`
- Dayakan WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Menjalankan Demo

### Pilihan 1: Pelayan Setempat (Disyorkan)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Pilihan 2: Live Server VS Code

1. Pasang sambungan "Live Server" dalam VS Code
2. Klik kanan `index.html` → "Buka dengan Live Server"
3. Demo dibuka secara automatik dalam pelayar

## Perkara yang Akan Anda Lihat

1. **Pengesanan WebGPU**: Menyemak keserasian pelayar
2. **Memuatkan Model**: Memuat turun dan memulakan pengelas MNIST
3. **Pelaksanaan Inferens**: Menjalankan ramalan pada data sampel
4. **Metrik Prestasi**: Menunjukkan masa pemuatan dan kelajuan inferens
5. **Paparan Keputusan**: Keyakinan ramalan dan output mentah

## Prestasi yang Dijangka

| Penyedia Pelaksanaan | Pemuatan Model | Inferens | Catatan |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2-5s | ~10-50ms | Dipercepatkan perkakasan |
| **CPU (WASM)** | ~2-5s | ~50-200ms | Sandaran perisian |

## Penyelesaian Masalah

**WebGPU Tidak Tersedia:**
- Kemas kini kepada Chrome/Edge 113+
- Dayakan WebGPU dalam `chrome://flags`
- Pastikan pemacu GPU terkini
- Demo akan beralih kepada CPU secara automatik

**Ralat Pemuatan:**
- Pastikan anda menyediakannya melalui HTTP (bukan file://)
- Semak sambungan rangkaian untuk muat turun model
- Pastikan CORS tidak menyekat model ONNX

**Masalah Prestasi:**
- WebGPU memberikan peningkatan kelajuan yang ketara berbanding CPU
- Larian pertama mungkin lebih perlahan kerana model perlu dimuat turun
- Larian seterusnya menggunakan cache pelayar

## Penyepaduan dengan Foundry Local

Demo WebGPU ini melengkapi Foundry Local dengan menunjukkan:

- **Inferens pada sisi klien** untuk privasi maksimum
- **Keupayaan luar talian** apabila internet tidak tersedia  
- **Pelaksanaan di pinggir** untuk persekitaran dengan sumber terhad
- **Seni bina hibrid** menggabungkan inferens setempat dan pelayan

Untuk aplikasi produksi, pertimbangkan untuk:
- Menggunakan Foundry Local untuk inferens pada sisi pelayan
- Menggunakan WebGPU untuk prapemprosesan pada sisi klien/pascapemprosesan
- Melaksanakan penghalaan pintar antara inferens setempat/dan inferens jauh

## Butiran Teknikal

**Model yang Digunakan:**
- Pengelas digit MNIST (Format ONNX)
- Input: imej skala kelabu 28x28
- Output: taburan kebarangkalian 10 kelas
- Saiz: ~500KB (muat turun pantas)

**ONNX Runtime Web:**
- Penyedia pelaksanaan WebGPU untuk pecutan GPU
- Penyedia pelaksanaan WASM untuk sandaran CPU
- Pengoptimuman automatik dan pengoptimuman graf

**API Pelayar:**
- WebGPU untuk akses perkakasan
- Web Workers untuk pemprosesan latar belakang (penambahbaikan pada masa hadapan)
- WebAssembly untuk pengiraan yang cekap

## Langkah Seterusnya

- Cuba dengan model ONNX tersuai
- Laksanakan muat naik imej dan pengelasan sebenar
- Tambah inferens penstriman untuk model yang lebih besar
- Sepadukan dengan kamera/dan input mikrofon

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->