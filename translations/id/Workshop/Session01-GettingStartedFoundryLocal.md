# Sesi 1: Memulai dengan Foundry Local

## Ringkasan

Pelajari cara menginstal, mengonfigurasi, dan menjalankan model AI pertama Anda menggunakan Microsoft Foundry Local. Sesi praktik langsung ini memberikan pengenalan langkah demi langkah tentang inferensi lokal, mulai dari instalasi hingga membangun aplikasi obrolan pertama menggunakan model seperti Phi-4, Qwen, dan DeepSeek.

**Status rilis:** Foundry Local adalah produk GA, tetapi paket Python SDK saat ini
diklasifikasikan sebagai Alpha di PyPI dan CLI berstatus Pratinjau. Lokakarya ini
menggunakan paket SDK saat ini untuk contoh-contohnya; periksa [status paket](https://pypi.org/project/foundry-local-sdk/)
dan [siklus hidup CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
sebelum menggunakan antarmuka tersebut di lingkungan produksi.

## Tujuan Pembelajaran

Di akhir sesi ini, Anda akan dapat:

- **Menginstal dan Mengonfigurasi**: Menyiapkan Foundry Local dengan verifikasi instalasi yang tepat
- **Menguasai Operasi CLI**: Menggunakan CLI Foundry Local untuk pengelolaan dan penerapan model
- **Menjalankan Model Pertama**: Berhasil menerapkan dan berinteraksi dengan model AI lokal
- **Membangun Aplikasi Obrolan**: Membuat aplikasi obrolan dasar menggunakan Python SDK Foundry Local
- **Memahami AI Lokal**: Memahami dasar-dasar inferensi lokal dan pengelolaan model

## Prasyarat

### Persyaratan Sistem

- **Windows**: Windows 11 (22H2 atau yang lebih baru) ATAU **macOS**: macOS 11+ (dukungan terbatas)
- **RAM**: Minimal 8 GB, disarankan 16 GB+
- **Penyimpanan**: Ruang kosong 10 GB+ untuk model
- **Python**: Terinstal versi 3.11 atau yang lebih baru
- **Akses Admin**: Hak administrator untuk instalasi

### Lingkungan Pengembangan

- Visual Studio Code dengan ekstensi Python (disarankan)
- Akses baris perintah (PowerShell di Windows, Terminal di macOS)
- Git untuk mengkloning repositori (opsional)

## Alur Lokakarya (30 menit)

### Langkah 1: Instal Foundry Local (5 menit)

#### Instalasi Windows

Instal Foundry Local menggunakan manajer paket Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternatif: Unduh langsung dari [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Instalasi macOS (Dukungan Terbatas)

> [!NOTE]
> Dukungan macOS saat ini masih dalam pratinjau. Periksa dokumentasi resmi untuk mengetahui ketersediaan terbaru.

Jika tersedia, instal menggunakan Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternatif untuk pengguna macOS:**
- Gunakan VM Windows 11 (Parallels/UTM) dan ikuti langkah-langkah Windows
- Jalankan melalui kontainer jika tersedia, lalu lakukan konfigurasi `FOUNDRY_LOCAL_ENDPOINT`

### Langkah 2: Verifikasi Instalasi (3 menit)

Setelah instalasi, mulai ulang terminal dan verifikasi bahwa Foundry Local berfungsi:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Keluaran yang diharapkan akan menampilkan informasi versi dan perintah yang tersedia.

### Langkah 3: Siapkan Lingkungan Python (5 menit)

Buat lingkungan Python khusus untuk lokakarya ini:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Langkah 4: Jalankan Model Pertama (7 menit)

Sekarang mari jalankan model AI pertama kita secara lokal!

#### Mulai dengan Phi-4 Mini (Model Pertama yang Disarankan)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Perintah ini akan mengunduh model (pada penggunaan pertama) dan memulai layanan Foundry Local secara otomatis.

#### Periksa Apa yang Sedang Berjalan

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Coba Model Lain

Setelah phi-4-mini berfungsi, cobalah model lainnya:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Langkah 5: Bangun Aplikasi Obrolan Pertama (10 menit)

Sekarang mari buat aplikasi Python yang menggunakan model yang baru saja kita jalankan.

#### Buat Skrip Obrolan

Buat file baru bernama `my_first_chat.py` (atau gunakan contoh yang disediakan):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **Contoh Terkait**: Untuk penggunaan yang lebih lanjut, lihat:
>
> - **Contoh Python**: `Workshop/samples/session01/chat_bootstrap.py` - Menyertakan respons streaming dan penanganan kesalahan
> - **Notebook Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Versi interaktif dengan penjelasan terperinci

#### Uji Aplikasi Obrolan Anda

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternatif: Gunakan langsung contoh yang disediakan

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Atau jelajahi notebook interaktif
Buka lokakarya/notebook/session01_chat_bootstrap.ipynb di VS Code

Coba percakapan contoh berikut:

- "Apa itu Microsoft Foundry Local?"
- "Sebutkan 3 manfaat menjalankan model AI secara lokal"
- "Bantu saya memahami AI edge"

## Yang Telah Anda Selesaikan

Selamat! Anda berhasil:

1. ✅ **Menginstal Foundry Local** dan memverifikasi bahwa Foundry Local berfungsi
2. ✅ **Memulai model AI pertama** (qwen3-0.6b) secara lokal
3. ✅ **Menguji berbagai model** melalui baris perintah
4. ✅ **Membangun aplikasi obrolan** yang terhubung ke AI lokal Anda
5. ✅ **Mencoba inferensi AI lokal** tanpa ketergantungan pada cloud

## Memahami Hal yang Terjadi

### Inferensi AI Lokal

- Model AI Anda berjalan sepenuhnya di komputer Anda
- Tidak ada data yang dikirim ke cloud
- Respons dibuat secara lokal menggunakan CPU/GPU
- Privasi dan keamanan tetap terjaga

### Pengelolaan Model

- `foundry run` mengunduh dan memulai model
- **Foundry Local SDK 2.5.0** menginisialisasi pengelola, layanan web opsional, dan model katalog
- Model disimpan dalam cache secara lokal untuk penggunaan berikutnya
- Beberapa model dapat diunduh, tetapi biasanya hanya satu yang berjalan pada satu waktu
- Layanan mengelola siklus hidup model secara otomatis

### Pendekatan SDK vs CLI

- **Pendekatan CLI**: Pengelolaan model secara manual dengan `foundry run <model>`
- **Pendekatan SDK**: Inisialisasi `FoundryLocalManager` dengan `Configuration`, lalu unduh/muat model katalog
- **Rekomendasi**: Gunakan SDK untuk aplikasi, CLI untuk pengujian dan eksplorasi

## Referensi Perintah Umum

### Perintah CLI Esensial

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### Rekomendasi Model

- **qwen3-0.6b**: Model pemula berukuran kecil yang dapat berjalan di CPU
- **phi-4-mini**: Model serbaguna yang lebih besar
- **qwen2.5-0.5b**: Inferensi tercepat, penggunaan memori minimal
- **gpt-oss-20b**: Respons berkualitas lebih tinggi, membutuhkan lebih banyak sumber daya
- **qwen2.5-coder-0.5b**: Dioptimalkan untuk pemrograman dan tugas terkait kode

## Pemecahan Masalah

### "Perintah Foundry tidak ditemukan"

**Solusi:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "Model gagal dimuat"

**Solusi:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "Koneksi ditolak di localhost"

**Solusi:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Langkah Selanjutnya

### Langkah Berikutnya yang Dapat Segera Dilakukan

1. **Bereksperimenlah** dengan berbagai model dan prompt
2. **Modifikasi** aplikasi obrolan Anda untuk mencoba berbagai model
3. **Buat** prompt Anda sendiri dan uji responsnya
4. **Jelajahi** Sesi 2: Membangun aplikasi RAG

### Jalur Pembelajaran Lanjutan

1. **Sesi 2**: Bangun solusi AI dengan RAG (Generasi yang Ditingkatkan dengan Pengambilan Informasi)
2. **Sesi 3**: Bandingkan berbagai model sumber terbuka
3. **Sesi 4**: Gunakan model mutakhir
4. **Sesi 5**: Bangun sistem AI multiagen

## Variabel Lingkungan (Opsional)

Untuk penggunaan yang lebih lanjut, Anda dapat mengatur variabel lingkungan berikut:

| Variabel | Tujuan | Contoh |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Model default yang akan digunakan | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Ganti URL endpoint | `http://localhost:<port>/v1` |

Buat file `.env` di direktori proyek Anda:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Ganti `<port>` dengan port yang ditampilkan oleh `foundry server status`.

## Sumber Daya Tambahan

### Dokumentasi

- [Referensi Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Panduan Instalasi Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Katalog Model](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Kode Contoh

- **Contoh Python Sesi 01**: `Workshop/samples/session01/chat_bootstrap.py` - Aplikasi obrolan lengkap dengan streaming
- **Notebook Sesi 01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Tutorial interaktif
- [Contoh 01 Module08](../Module08/samples/01/README.md) - Panduan Cepat REST Chat
- [Contoh 02 Module08](../Module08/samples/02/README.md) - Integrasi OpenAI SDK
- [Contoh 03 Module08](../Module08/samples/03/README.md) - Penemuan dan Pembandingan Model

### Komunitas

- [Diskusi GitHub Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Komunitas Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Durasi Sesi**: 30 menit praktik langsung + 15 menit tanya jawab
**Tingkat Kesulitan**: Pemula
**Prasyarat**: Windows 11/macOS 11+, Python 3.11+, akses admin

## Skenario Contoh Lokakarya

### Konteks Dunia Nyata

**Skenario**: Tim TI perusahaan perlu mengevaluasi inferensi AI di perangkat untuk memproses umpan balik karyawan yang sensitif tanpa mengirimkan data ke layanan eksternal.

**Tujuan Anda**: Tunjukkan bahwa model AI lokal dapat memberikan respons berkualitas dengan latensi di bawah satu detik, sekaligus menjaga privasi data sepenuhnya.

### Prompt Pengujian

Gunakan prompt berikut untuk memvalidasi penyiapan Anda:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Kriteria Keberhasilan

- ✅ Semua prompt mendapat respons dalam waktu kurang dari 2 detik
- ✅ Tidak ada data yang keluar dari komputer lokal Anda
- ✅ Respons relevan dan bermanfaat
- ✅ Aplikasi obrolan Anda berjalan lancar

Validasi ini memastikan penyiapan Foundry Local Anda siap untuk lokakarya lanjutan di Sesi 2–6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->