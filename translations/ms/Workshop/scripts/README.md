# Skrip Bengkel

Direktori ini mengandungi skrip automasi dan sokongan yang digunakan untuk mengekalkan kualiti dan konsistensi merentas bahan Bengkel.

## Kandungan

| Fail | Tujuan |
|------|---------|
| `lint_markdown_cli.py` | Memeriksa blok kod Markdown untuk menghalang corak arahan CLI Foundry Local yang telah lapuk. |
| `export_benchmark_markdown.py` | Menjalankan penanda aras kependaman berbilang model dan menghasilkan laporan Markdown + JSON. |

## 1. Linter Corak CLI Markdown

`lint_markdown_cli.py` mengimbas semua fail bukan terjemahan `.md` untuk mencari corak CLI Foundry Local yang tidak dibenarkan **di dalam blok kod berpagar** (``` ... ```). Teks penerangan masih boleh menyebut arahan yang telah lapuk untuk konteks sejarah.

### Corak Lapuk (Disekat Dalam Blok Kod)

Linter menyekat corak CLI yang telah lapuk. Sebaliknya, gunakan alternatif moden.

### Penggantian yang Diperlukan
| Lapuk | Gunakan Sebagai Ganti |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Skrip penanda aras + alat sistem (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Kod Keluar
| Kod | Maksud |
|------|---------|
| 0 | Tiada pelanggaran dikesan |
| 1 | Satu atau lebih corak lapuk ditemui |

### Menjalankan Secara Setempat
Dari akar repositori (disyorkan):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Cangkuk Prakomit (Pilihan)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Ini menyekat komit yang memperkenalkan corak lapuk.

### Penyepaduan CI
Aliran kerja GitHub Actions (`.github/workflows/markdown-cli-lint.yml`) menjalankan linter pada setiap tolakan dan permintaan tarik ke `main` dan `Reactor` cabang. Kerja yang gagal mesti dibaiki sebelum penggabungan.

### Menambah Corak Lapuk Baharu
1. Buka `lint_markdown_cli.py`.
2. Tambah satu tupel `(regex, suggestion)` pada `DEPRECATED` senarai. Gunakan rentetan mentah dan sertakan `\b` sempadan perkataan jika sesuai.
3. Jalankan linter secara setempat untuk mengesahkan pengesanan.
4. Komit dan tolak; CI akan menguatkuasakan peraturan baharu itu.

Contoh penambahan:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Membenarkan Sebutan Penerangan
Oleh sebab hanya blok kod berpagar yang dikuatkuasakan, anda boleh menerangkan arahan yang telah lapuk dengan selamat dalam teks naratif. Jika anda *mesti* memaparkannya di dalam blok berpagar untuk perbandingan, tambahkan blok berpagar **tanpa** tiga tanda aksen grave (contohnya, dengan menginden atau memetik) atau tulis semula dalam bentuk pseudo.

### Melangkau Fail Tertentu (Lanjutan)
Jika perlu, letakkan contoh legasi dalam fail berasingan di luar repositori atau tukar sambungannya semasa penyediaan. Fail salinan terjemahan yang sengaja dilangkau akan dikesan secara automatik (laluan yang mengandungi `translations`).

### Penyelesaian Masalah
| Isu | Punca | Penyelesaian |
|-------|-------|-----------|
| Linter menandakan baris yang anda kemas kini | Ungkapan nalar terlalu luas | Kecilkan corak dengan menambahkan sempadan perkataan (`\b`) atau sauh |
| CI gagal tetapi ujian setempat lulus | Versi Python berbeza atau perubahan belum dikomit | Jalankan semula secara setempat, pastikan pepohon kerja bersih dan semak versi Python aliran kerja (3.11) |
| Perlu memintas buat sementara waktu | Pembaikan segera | Gunakan pembaikan dengan serta-merta selepas itu; pertimbangkan untuk menggunakan cabang sementara dan PR susulan (elakkan daripada menambah suis pintasan) |

### Rasional
Mengekalkan dokumentasi agar selaras dengan *permukaan CLI stabil semasa* mengelakkan gangguan dalam bengkel dan kekeliruan pelajar, serta memusatkan pengukuran prestasi melalui skrip Python yang diselenggara, bukannya subperintah CLI yang berubah-ubah.

---
Diselenggara sebagai sebahagian daripada rangkaian alat kualiti bengkel. Untuk penambahbaikan (cth., cadangan pembaikan automatik atau penjanaan laporan HTML), buka isu atau hantar PR.

## 2. Skrip Pengesahan Sampel

`validate_samples.py` mengesahkan sintaks, import dan pematuhan amalan terbaik bagi semua fail sampel Python.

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

### Perkara yang diperiksa
- ✅ Kesahan sintaks Python
- ✅ Import yang diperlukan tersedia
- ✅ Pelaksanaan pengendalian ralat (mod verbose)
- ✅ Penggunaan petunjuk jenis (mod verbose)
- ✅ Docstring fungsi (mod verbose)
- ✅ Pautan rujukan SDK (mod verbose)

### Pemboleh Ubah Persekitaran
- `SKIP_IMPORT_CHECK=1` - Langkau pengesahan import
- `SKIP_SYNTAX_CHECK=1` - Langkau pengesahan sintaks

### Kod Keluar
- `0` - Semua sampel lulus pengesahan
- `1` - Satu atau lebih sampel gagal

## 3. Pelaksana Ujian Sampel

`test_samples.py` menjalankan ujian asap pada semua sampel untuk mengesahkan bahawa sampel tersebut boleh dilaksanakan tanpa ralat.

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
- Perkhidmatan Foundry Local sedang berjalan: `foundry server start`
- Model telah dimuatkan: `foundry run phi-4-mini`
- Kebergantungan telah dipasang: `pip install -r requirements.txt`

### Perkara yang diuji
- ✅ Sampel boleh dilaksanakan tanpa ralat masa jalan
- ✅ Output yang diperlukan dijana
- ✅ Pengendalian ralat yang betul apabila berlaku kegagalan
- ✅ Prestasi (masa pelaksanaan)

### Pemboleh Ubah Persekitaran
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Model yang akan digunakan untuk ujian
- `TEST_TIMEOUT=30` - Had masa bagi setiap sampel dalam saat

### Kegagalan yang Dijangka
Sesetengah ujian mungkin gagal jika kebergantungan pilihan tidak dipasang (cth., `ragas`, `sentence-transformers`). Pasang dengan:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Kod Keluar
- `0` - Semua ujian lulus
- `1` - Satu atau lebih ujian gagal

## 4. Pengeksport Markdown Penanda Aras

Skrip: `export_benchmark_markdown.py`

Menjana jadual prestasi yang boleh dihasilkan semula untuk sekumpulan model.

### Penggunaan
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Output
| Fail | Penerangan |
|------|-------------|
| `benchmark_report.md` | Jadual Markdown (purata, p95, token/saat, token pertama pilihan) |
| `benchmark_report.json` | Tatasusunan metrik mentah untuk perbandingan perbezaan & sejarah |

### Pilihan
| Bendera | Penerangan | Lalai |
|------|-------------|---------|
| `--models` | Alias model yang dipisahkan dengan koma | (diperlukan) |
| `--prompt` | Gesaan yang digunakan setiap pusingan | (diperlukan) |
| `--rounds` | Pusingan bagi setiap model | 3 |
| `--output` | Fail output Markdown | `benchmark_report.md` |
| `--json` | Fail output JSON | `benchmark_report.json` |
| `--fail-on-empty` | Keluar dengan kod bukan sifar jika semua penanda aras gagal | tidak aktif |

Pemboleh ubah persekitaran `BENCH_STREAM=1` menambah pengukuran kependaman token pertama.

### Nota
- Menggunakan semula `workshop_utils` untuk penyediaan model dan caching yang konsisten.
- Jika dijalankan dari direktori kerja yang berbeza, skrip akan mencuba laluan alternatif untuk mencari `workshop_utils`.
- Untuk perbandingan GPU: jalankan sekali, aktifkan pecutan melalui konfigurasi CLI, jalankan semula dan bandingkan JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->