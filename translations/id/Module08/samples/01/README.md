# Contoh 01: Obrolan Cepat melalui OpenAI SDK

Contoh obrolan sederhana yang menunjukkan cara menggunakan OpenAI SDK dengan Microsoft Foundry Local untuk inferensi AI lokal.

## Ringkasan

Contoh ini menunjukkan cara:
- Menggunakan OpenAI Python SDK dengan Foundry Local
- Menangani konfigurasi Azure OpenAI dan Foundry lokal
- Menerapkan penanganan kesalahan dan strategi fallback yang tepat
- Menggunakan FoundryLocalManager untuk mengelola layanan

## Prasyarat

- **Foundry Local**: Terpasang dan tersedia di PATH
- **Python**: 3.11–3.13 (persyaratan bersama Module08)
- **Model**: Alias model yang tersedia di Foundry Local (default: `qwen3-0.6b`)

## Instalasi

1. **Siapkan lingkungan Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Instal dependensi:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Pilih model (opsional):** atur `MODEL` ke alias katalog Foundry Local. SDK akan mengunduh dan memuatnya.

## Penggunaan

### Foundry Local (Default)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Jalur cloud menggunakan API Microsoft Foundry Models v1 yang tersedia secara umum di
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; pengaturan versi API bertanggal tidak diperlukan.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Fitur Kode

### Integrasi FoundryLocalManager

Contoh ini menggunakan SDK Foundry Local resmi untuk mengelola layanan dengan tepat:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Penanganan Kesalahan

Contoh ini melaporkan kesalahan pemuatan model dan permintaan. Azure OpenAI tetap tersedia jika endpoint dan kuncinya dikonfigurasi.

## Variabel Lingkungan

| Variabel | Deskripsi | Default | Wajib |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local atau nama deployment Azure | `qwen3-0.6b` | Tidak |
| `AZURE_OPENAI_ENDPOINT` | Endpoint sumber daya Azure OpenAI, tanpa `/openai/v1/` | - | Untuk Azure |
| `AZURE_OPENAI_API_KEY` | Kunci API Azure OpenAI | - | Untuk Azure |

## Pemecahan Masalah

### Masalah Umum

1. **Kesalahan impor SDK:** instal persyaratan Module08 yang ditetapkan versinya.

2. **Koneksi ditolak:**
   - Pastikan alias katalog yang dipilih tersedia dan runtime lokal telah terpasang.

3. **Model tidak ditemukan:**
   - Daftar model yang tersedia: `foundry model ls`
   - Periksa alias dengan `manager.catalog.list_models()` lalu coba unduh lagi.

### Verifikasi

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Referensi

- [Dokumentasi Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [GitHub Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Referensi API yang kompatibel dengan OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->