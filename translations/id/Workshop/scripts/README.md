# Skrip Workshop

Direktori ini berisi skrip otomatisasi dan pendukung yang digunakan untuk menjaga kualitas dan konsistensi materi Workshop.

## Isi

| File | Tujuan |
|------|---------|
| `lint_markdown_cli.py` | Memeriksa blok kode Markdown untuk mencegah pola perintah Foundry Local CLI yang sudah tidak digunakan. |
| `export_benchmark_markdown.py` | Menjalankan benchmark latensi multi-model dan menghasilkan laporan Markdown + JSON. |

## 1. Linter Pola CLI Markdown

`lint_markdown_cli.py` memindai semua file nonterjemahan `.md` untuk mencari pola Foundry Local CLI yang tidak diizinkan **di dalam blok kode berpagar** (``` ... ```). Teks penjelasan tetap boleh menyebutkan perintah yang sudah tidak digunakan untuk konteks historis.

### Pola yang Sudah Tidak Digunakan (Diblokir di Dalam Blok Kode Berpagar)

Linter memblokir pola CLI yang sudah tidak digunakan. Gunakan alternatif modern.

### Pengganti yang Wajib Digunakan
| Sudah Tidak Digunakan | Gunakan Sebagai Pengganti |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Skrip benchmark + alat sistem (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Kode Keluar
| Kode | Arti |
|------|---------|
| 0 | Tidak ditemukan pelanggaran |
| 1 | Ditemukan satu atau beberapa pola yang sudah tidak digunakan |

### Menjalankan Secara Lokal
Dari root repositori (disarankan):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Hook Pre-Commit (Opsional)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Ini memblokir commit yang memperkenalkan pola yang sudah tidak digunakan.

### Integrasi CI
Alur kerja GitHub Action (`.github/workflows/markdown-cli-lint.yml`) menjalankan linter pada setiap push dan pull request ke cabang `main` dan `Reactor` . Pekerjaan yang gagal harus diperbaiki sebelum penggabungan.

### Menambahkan Pola yang Sudah Tidak Digunakan
1. Buka `lint_markdown_cli.py`.
2. Tambahkan sebuah tuple `(regex, suggestion)` ke dalam `DEPRECATED` daftar. Gunakan string mentah dan sertakan `\b` batas kata jika sesuai.
3. Jalankan linter secara lokal untuk memverifikasi deteksi.
4. Commit dan push; CI akan menerapkan aturan baru.

Contoh penambahan:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Mengizinkan Penyebutan untuk Penjelasan
Karena hanya blok kode berpagar yang diberlakukan, Anda dapat menjelaskan perintah yang sudah tidak digunakan dengan aman dalam teks naratif. Jika Anda *harus* menampilkannya di dalam blok berpagar sebagai perbandingan, tambahkan blok berpagar **tanpa** tiga backtick (misalnya, dengan indentasi atau tanda kutip) atau ubah menjadi bentuk semu.

### Mengecualikan File Tertentu (Lanjutan)
Jika diperlukan, letakkan contoh lama dalam file terpisah di luar repositori atau ganti ekstensinya saat masih dalam tahap penyusunan. Pengecualian yang disengaja untuk salinan terjemahan dilakukan secara otomatis (jalur yang memuat `translations`).

### Pemecahan Masalah
| Masalah | Penyebab | Solusi |
|-------|-------|-----------|
| Linter menandai baris yang Anda perbarui | Regex terlalu luas | Persempit pola dengan batas kata tambahan (`\b`) atau jangkar |
| CI gagal, tetapi lokal berhasil | Versi Python berbeda atau ada perubahan yang belum di-commit | Jalankan ulang secara lokal, pastikan working tree bersih, periksa versi Python pada alur kerja (3.11) |
| Perlu melewati sementara | Hotfix darurat | Terapkan perbaikan segera setelahnya; pertimbangkan untuk menggunakan cabang sementara dan PR tindak lanjut (hindari penambahan opsi untuk melewati pemeriksaan) |

### Alasan
Menjaga dokumentasi tetap selaras dengan *permukaan CLI stabil saat ini* mencegah hambatan dalam workshop, menghindari kebingungan peserta, dan memusatkan pengukuran kinerja melalui skrip Python yang terpelihara alih-alih subperintah CLI yang terus berubah.

---
Dipelihara sebagai bagian dari toolchain kualitas workshop. Untuk penyempurnaan (misalnya, saran perbaikan otomatis atau pembuatan laporan HTML), buat issue atau kirimkan PR.

## 2. Skrip Validasi Sampel

`validate_samples.py` memvalidasi semua file sampel Python untuk sintaks, impor, dan kepatuhan terhadap praktik terbaik.

### Penggunaan
```bash
# Validate all samples
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Verbose mode (includes best practice warnings)
python scripts/validate_samples.py --verbose

# Summary only
python scripts/validate_samples.py --summary
```

### Yang diperiksa
- ✅ Validitas sintaks Python
- ✅ Impor yang diwajibkan tersedia
- ✅ Penerapan penanganan kesalahan (mode verbose)
- ✅ Penggunaan petunjuk tipe (mode verbose)
- ✅ Docstring fungsi (mode verbose)
- ✅ Tautan referensi SDK (mode verbose)

### Variabel Lingkungan
- `SKIP_IMPORT_CHECK=1` - Lewati validasi impor
- `SKIP_SYNTAX_CHECK=1` - Lewati validasi sintaks

### Kode Keluar
- `0` - Semua sampel lolos validasi
- `1` - Satu atau beberapa sampel gagal

## 3. Runner Pengujian Sampel

`test_samples.py` menjalankan pengujian smoke pada semua sampel untuk memastikan semuanya berjalan tanpa kesalahan.

### Penggunaan
```bash
# Test all samples
python scripts/test_samples.py

# Test specific session
python scripts/test_samples.py --session 01

# Quick mode (shorter timeouts)
python scripts/test_samples.py --quick

# Verbose mode (show output)
python scripts/test_samples.py --verbose
```

### Prasyarat
- Layanan Foundry Local sedang berjalan: `foundry server start`
- Model telah dimuat: `foundry run phi-4-mini`
- Dependensi telah dipasang: `pip install -r requirements.txt`

### Yang diuji
- ✅ Sampel dapat dijalankan tanpa kesalahan runtime
- ✅ Output yang diwajibkan dihasilkan
- ✅ Penanganan kesalahan yang tepat saat terjadi kegagalan
- ✅ Kinerja (waktu eksekusi)

### Variabel Lingkungan
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Model yang digunakan untuk pengujian
- `TEST_TIMEOUT=30` - Batas waktu untuk setiap sampel dalam detik

### Kegagalan yang Diperkirakan
Beberapa pengujian mungkin gagal jika dependensi opsional tidak dipasang (misalnya, `ragas`, `sentence-transformers`). Pasang dengan:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Kode Keluar
- `0` - Semua pengujian berhasil
- `1` - Satu atau beberapa pengujian gagal

## 4. Pengekspor Markdown Benchmark

Skrip: `export_benchmark_markdown.py`

Menghasilkan tabel kinerja yang dapat direproduksi untuk sekumpulan model.

### Penggunaan
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Output
| File | Deskripsi |
|------|-------------|
| `benchmark_report.md` | Tabel Markdown (rata-rata, p95, token/detik, token pertama opsional) |
| `benchmark_report.json` | Array metrik mentah untuk membandingkan perbedaan & riwayat |

### Opsi
| Flag | Deskripsi | Default |
|------|-------------|---------|
| `--models` | Alias model yang dipisahkan koma | (wajib) |
| `--prompt` | Prompt yang digunakan pada setiap putaran | (wajib) |
| `--rounds` | Putaran per model | 3 |
| `--output` | File output Markdown | `benchmark_report.md` |
| `--json` | File output JSON | `benchmark_report.json` |
| `--fail-on-empty` | Keluar dengan kode bukan nol jika semua benchmark gagal | nonaktif |

Variabel lingkungan `BENCH_STREAM=1` menambahkan pengukuran latensi token pertama.

### Catatan
- Menggunakan kembali `workshop_utils` untuk inisialisasi model dan caching yang konsisten.
- Jika dijalankan dari direktori kerja yang berbeda, skrip akan mencoba fallback jalur untuk menemukan `workshop_utils`.
- Untuk perbandingan GPU: jalankan sekali, aktifkan akselerasi melalui konfigurasi CLI, jalankan ulang, lalu bandingkan JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->