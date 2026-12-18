# Sesi 1: Bermula dengan Foundry Local

## Abstrak

Pelajari cara memasang, mengkonfigurasi dan menjalankan model AI pertama anda menggunakan Microsoft Foundry Local. Sesi amali ini memberikan pengenalan langkah demi langkah kepada inferens setempat, daripada pemasangan hingga membina aplikasi sembang pertama anda menggunakan model seperti Phi-4, Qwen dan DeepSeek.

**Status keluaran:** Foundry Local ialah produk GA, tetapi pakej SDK Python semasa
diklasifikasikan sebagai Alpha di PyPI dan CLI berada dalam Pratonton. Bengkel ini
menggunakan pakej SDK semasa untuk sampelnya; semak [status pakej](https://pypi.org/project/foundry-local-sdk/)
dan [kitaran hayat CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
sebelum menggunakan antara muka tersebut dalam persekitaran produksi.

## Objektif Pembelajaran

Pada akhir sesi ini, anda akan dapat:

- **Pasang dan Konfigurasikan**: Sediakan Foundry Local dengan pengesahan pemasangan yang sewajarnya
- **Kuasai Operasi CLI**: Gunakan CLI Foundry Local untuk pengurusan dan pelaksanaan model
- **Jalankan Model Pertama Anda**: Berjaya melaksanakan dan berinteraksi dengan model AI setempat
- **Bina Aplikasi Sembang**: Cipta aplikasi sembang asas menggunakan SDK Python Foundry Local
- **Fahami AI Setempat**: Fahami asas inferens setempat dan pengurusan model

## Prasyarat

### Keperluan Sistem

- **Windows**: Windows 11 (22H2 atau lebih baharu) ATAU **macOS**: macOS 11+ (sokongan terhad)
- **RAM**: Minimum 8GB, disyorkan 16GB+
- **Storan**: Ruang kosong 10GB+ untuk model
- **Python**: Versi 3.11 atau lebih baharu dipasang
- **Akses Pentadbir**: Keistimewaan pentadbir diperlukan untuk pemasangan

### Persekitaran Pembangunan

- Visual Studio Code dengan sambungan Python (disyorkan)
- Akses baris perintah (PowerShell pada Windows, Terminal pada macOS)
- Git untuk mengklon repositori (pilihan)

## Aliran Bengkel (30 minit)

### Langkah 1: Pasang Foundry Local (5 minit)

#### Pemasangan Windows

Pasang Foundry Local menggunakan pengurus pakej Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternatif: Muat turun terus daripada [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Pemasangan macOS (Sokongan Terhad)

> [!NOTE]
> Sokongan macOS kini dalam pratonton. Semak dokumentasi rasmi untuk mengetahui ketersediaan terkini.

Jika tersedia, pasang menggunakan Homebrew:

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
- Gunakan VM Windows 11 (Parallels/UTM) dan ikuti langkah Windows
- Jalankan melalui kontena jika tersedia dan konfigurasikannya `FOUNDRY_LOCAL_ENDPOINT`

### Langkah 2: Sahkan Pemasangan (3 minit)

Selepas pemasangan, mulakan semula terminal anda dan sahkan bahawa Foundry Local berfungsi:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Output yang dijangka sepatutnya memaparkan maklumat versi dan perintah yang tersedia.

### Langkah 3: Sediakan Persekitaran Python (5 minit)

Cipta persekitaran Python khusus untuk bengkel ini:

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

### Langkah 4: Jalankan Model Pertama Anda (7 minit)

Sekarang mari jalankan model AI pertama kita secara setempat!

#### Mulakan dengan Phi-4 Mini (Model Pertama yang Disyorkan)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Perintah ini memuat turun model (buat kali pertama) dan memulakan perkhidmatan Foundry Local secara automatik.

#### Semak Perkara yang Sedang Berjalan

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Cuba Model Lain

Setelah phi-4-mini berfungsi, cuba model lain:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Langkah 5: Bina Aplikasi Sembang Pertama Anda (10 minit)

Sekarang mari cipta aplikasi Python yang menggunakan model yang baru kita mulakan.

#### Cipta Skrip Sembang

Cipta fail baharu bernama `my_first_chat.py` (atau gunakan sampel yang disediakan):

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
> **Contoh Berkaitan**: Untuk penggunaan yang lebih lanjut, lihat:
>
> - **Sampel Python**: `Workshop/samples/session01/chat_bootstrap.py` - Termasuk respons penstriman dan pengendalian ralat
> - **Buku Nota Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Versi interaktif dengan penerangan terperinci

#### Uji Aplikasi Sembang Anda

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternatif: Gunakan sampel yang disediakan secara terus

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Atau terokai buku nota interaktif
Buka bengkel/notebooks/session01_chat_bootstrap.ipynb dalam VS Code

Cuba perbualan contoh ini:

- "Apakah Microsoft Foundry Local?"
- "Senaraikan 3 manfaat menjalankan model AI secara setempat"
- "Bantu saya memahami AI pinggir"

## Perkara yang Telah Anda Capai

Tahniah! Anda telah berjaya:

1. ✅ **Memasang Foundry Local** dan mengesahkan bahawa ia berfungsi
2. ✅ **Memulakan model AI pertama anda** (qwen3-0.6b) secara setempat
3. ✅ **Menguji model yang berbeza** melalui baris perintah
4. ✅ **Membina aplikasi sembang** yang bersambung dengan AI setempat anda
5. ✅ **Mengalami inferens AI setempat** tanpa kebergantungan pada awan

## Memahami Perkara yang Berlaku

### Inferens AI Setempat

- Model AI anda berjalan sepenuhnya pada komputer anda
- Tiada data dihantar ke awan
- Respons dijana secara setempat menggunakan CPU/GPU
- Privasi dan keselamatan dikekalkan

### Pengurusan Model

- `foundry run` memuat turun dan memulakan model
- **Foundry Local SDK 2.5.0** memulakan pengurus, perkhidmatan web pilihan dan model katalog
- Model dicache secara setempat untuk kegunaan pada masa hadapan
- Berbilang model boleh dimuat turun tetapi lazimnya hanya satu yang berjalan pada satu-satu masa
- Perkhidmatan mengurus kitaran hayat model secara automatik

### Pendekatan SDK berbanding CLI

- **Pendekatan CLI**: Pengurusan model manual dengan `foundry run <model>`
- **Pendekatan SDK**: Mulakan `FoundryLocalManager` dengan `Configuration`, kemudian muat turun/muatkan model katalog
- **Syor**: Gunakan SDK untuk aplikasi, dan CLI untuk pengujian serta penerokaan

## Rujukan Perintah Lazim

### Perintah CLI Penting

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

### Syor Model

- **qwen3-0.6b**: Model permulaan kecil yang boleh dijalankan pada CPU
- **phi-4-mini**: Model serba guna yang lebih besar
- **qwen2.5-0.5b**: Inferens terpantas, penggunaan memori minimum
- **gpt-oss-20b**: Respons berkualiti lebih tinggi, memerlukan lebih banyak sumber
- **qwen2.5-coder-0.5b**: Dioptimumkan untuk pengaturcaraan dan tugasan kod

## Penyelesaian Masalah

### "Perintah Foundry tidak ditemui"

**Penyelesaian:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "Model gagal dimuatkan"

**Penyelesaian:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "Sambungan ditolak pada localhost"

**Penyelesaian:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Langkah Seterusnya

### Tindakan Segera Seterusnya

1. **Bereksperimen** dengan model dan gesaan yang berbeza
2. **Ubah suai** aplikasi sembang anda untuk mencuba model yang berbeza
3. **Cipta** gesaan anda sendiri dan uji responsnya
4. **Terokai** Sesi 2: Membina aplikasi RAG

### Laluan Pembelajaran Lanjutan

1. **Sesi 2**: Bina penyelesaian AI dengan RAG (Penjanaan Terimbuh Pengambilan Semula)
2. **Sesi 3**: Bandingkan model sumber terbuka yang berbeza
3. **Sesi 4**: Bekerja dengan model termaju
4. **Sesi 5**: Bina sistem AI berbilang ejen

## Pemboleh Ubah Persekitaran (Pilihan)

Untuk penggunaan yang lebih lanjut, anda boleh menetapkan pemboleh ubah persekitaran ini:

| Pemboleh ubah | Tujuan | Contoh |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Model lalai yang hendak digunakan | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Gantikan URL titik akhir | `http://localhost:<port>/v1` |

Cipta fail `.env` dalam direktori projek anda:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Gantikan `<port>` dengan port yang dipaparkan oleh `foundry server status`.

## Sumber Tambahan

### Dokumentasi

- [Rujukan SDK Python Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Panduan Pemasangan Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Katalog Model](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Kod Sampel

- **Sampel Python Session01**: `Workshop/samples/session01/chat_bootstrap.py` - Aplikasi sembang lengkap dengan penstriman
- **Buku Nota Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Tutorial interaktif
- [Sampel Module08 01](../Module08/samples/01/README.md) - Panduan Mula Pantas REST Chat
- [Sampel Module08 02](../Module08/samples/02/README.md) - Penyepaduan OpenAI SDK
- [Sampel Module08 03](../Module08/samples/03/README.md) - Penemuan dan penanda aras model

### Komuniti

- [Perbincangan GitHub Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Komuniti Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Tempoh Sesi**: 30 minit amali + 15 minit soal jawab
**Tahap Kesukaran**: Pemula
**Prasyarat**: Windows 11/macOS 11+, Python 3.11+, akses pentadbir

## Senario Contoh Bengkel

### Konteks Dunia Sebenar

**Senario**: Pasukan IT perusahaan perlu menilai inferens AI pada peranti untuk memproses maklum balas pekerja yang sensitif tanpa menghantar data kepada perkhidmatan luaran.

**Matlamat Anda**: Tunjukkan bahawa model AI setempat boleh memberikan respons berkualiti dengan kependaman di bawah satu saat sambil mengekalkan privasi data sepenuhnya.

### Gesaan Ujian

Gunakan gesaan ini untuk mengesahkan persediaan anda:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Kriteria Kejayaan

- ✅ Semua gesaan mendapat respons dalam masa kurang daripada 2 saat
- ✅ Tiada data meninggalkan komputer setempat anda
- ✅ Respons berkaitan dan membantu
- ✅ Aplikasi sembang anda berfungsi dengan lancar

Pengesahan ini memastikan persediaan Foundry Local anda sedia untuk bengkel lanjutan dalam Sesi 2-6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->