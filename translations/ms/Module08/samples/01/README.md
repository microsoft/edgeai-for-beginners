# Sampel 01: Sembang Pantas melalui OpenAI SDK

Contoh sembang ringkas yang menunjukkan cara menggunakan OpenAI SDK dengan Microsoft Foundry Local untuk inferens AI setempat.

## Gambaran Keseluruhan

Sampel ini menunjukkan cara untuk:
- Menggunakan OpenAI Python SDK dengan Foundry Local
- Mengendalikan konfigurasi Azure OpenAI dan Foundry setempat
- Melaksanakan pengendalian ralat dan strategi sandaran yang betul
- Menggunakan FoundryLocalManager untuk pengurusan perkhidmatan

## Prasyarat

- **Foundry Local**: Dipasang dan tersedia dalam PATH
- **Python**: 3.11–3.13 (keperluan Module08 yang dikongsi)
- **Model**: Alias model yang tersedia dalam Foundry Local (lalai: `qwen3-0.6b`)

## Pemasangan

1. **Sediakan persekitaran Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Pasang kebergantungan:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Pilih model (pilihan):** tetapkan `MODEL` kepada alias katalog Foundry Local. SDK memuat turun dan memuatkannya.

## Penggunaan

### Foundry Local (Lalai)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Laluan awan menggunakan API Microsoft Foundry Models v1 yang tersedia secara umum pada
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; tetapan versi API bertarikh tidak diperlukan.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Ciri Kod

### Integrasi FoundryLocalManager

Sampel ini menggunakan SDK rasmi Foundry Local untuk pengurusan perkhidmatan yang betul:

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

### Pengendalian Ralat

Sampel ini melaporkan ralat pemuatan model dan permintaan. Azure OpenAI kekal tersedia apabila titik akhir dan kuncinya dikonfigurasikan.

## Pemboleh Ubah Persekitaran

| Pemboleh ubah | Perihalan | Lalai | Diperlukan |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local atau nama penggunaan Azure | `qwen3-0.6b` | Tidak |
| `AZURE_OPENAI_ENDPOINT` | Titik akhir sumber Azure OpenAI, tanpa `/openai/v1/` | - | Untuk Azure |
| `AZURE_OPENAI_API_KEY` | Kunci API Azure OpenAI | - | Untuk Azure |

## Penyelesaian Masalah

### Isu Lazim

1. **Ralat import SDK:** pasang keperluan Module08 yang ditetapkan versinya.

2. **Sambungan ditolak:**
   - Pastikan alias katalog yang dipilih tersedia dan masa jalan setempat telah dipasang.

3. **Model tidak ditemui:**
   - Senaraikan model yang tersedia: `foundry model ls`
   - Semak alias menggunakan `manager.catalog.list_models()` dan cuba semula muat turun.

### Pengesahan

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Rujukan

- [Dokumentasi Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [GitHub Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Rujukan API yang serasi dengan OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->