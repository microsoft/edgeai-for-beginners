# Contoh 02: Integrasi OpenAI SDK

Menunjukkan integrasi lanjutan dengan OpenAI Python SDK, menyokong Microsoft Foundry Local dan Azure OpenAI dengan respons penstriman serta pengendalian ralat yang betul.

## Gambaran Keseluruhan

Contoh ini menunjukkan:
- Peralihan lancar antara Foundry Local dengan Azure OpenAI
- Penyiapan sembang penstriman untuk pengalaman pengguna yang lebih baik
- Penggunaan FoundryLocalManager SDK yang betul
- Pengendalian ralat dan mekanisme sandaran yang teguh
- Corak kod sedia untuk pengeluaran

Laluan awan Azure menggunakan API Microsoft Foundry Models v1 GA. Tetapkan
titik akhir sumber tanpa laluan; aplikasi contoh menambah `/openai/v1/` dan tidak
memerlukan `api-version` tetapan.

## Prasyarat

- **Foundry Local**: Dipasang (SDK memuatkan model yang dipilih dan boleh memulakan perkhidmatan HTTP pilihan)
- **Python**: 3.11–3.13 dengan kebergantungan Module08 yang dikongsi dan OpenAI SDK
- **Azure OpenAI**: Titik akhir dan kunci API yang sah (untuk inferens awan)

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

3. **Pilih model setempat (pilihan):** tetapkan `MODEL` kepada alias katalog; nilai lalai ialah `qwen3-0.6b`.

Contoh penstriman memberikan amaran apabila model tidak memulangkan teks yang kelihatan atau mencapai had
outputnya. Respons kejayaan HTTP tidak semestinya bermakna jawapan sudah lengkap.
Dengan model Foundry Local Qwen3 lalai, panduan mula pantas menambah
`/no_think` suis yang didokumenkan dan menggunakan sekurang-kurangnya 512 token output supaya demo ringkas ini mempunyai ruang
untuk memaparkan teks. Pembekal dan alias model lain mengekalkan tetapan sedia ada.

## Senario Penggunaan

### Foundry Local (Lalai)

**Pilihan 1: Menggunakan FoundryLocalManager (Disyorkan)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Seni Bina Kod

### Corak Kilang Klien

Contoh ini menggunakan corak kilang untuk mencipta klien yang sesuai:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Respons Penstriman

Contoh ini menunjukkan penstriman untuk menjana respons dalam masa nyata:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Pemboleh Ubah Persekitaran

### Konfigurasi Foundry Local

| Pemboleh Ubah | Perihalan | Lalai | Diperlukan |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local atau nama penggunaan Azure | `qwen3-0.6b` | Tidak |

### Konfigurasi Azure OpenAI

| Pemboleh Ubah | Perihalan | Lalai | Diperlukan |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Titik akhir sumber Azure OpenAI | - | Ya |
| `AZURE_OPENAI_API_KEY` | Kunci API Azure OpenAI | - | Ya |
| `MODEL` | Nama penggunaan Azure | `your-deployment-name` | Ya |

## Ciri Lanjutan

### Penemuan Perkhidmatan Automatik

Contoh ini mengesan perkhidmatan yang sesuai secara automatik berdasarkan pemboleh ubah persekitaran:

1. **Mod Azure**: Jika `AZURE_OPENAI_ENDPOINT` dan `AZURE_OPENAI_API_KEY` ditetapkan
2. **Foundry Local**: Digunakan secara lalai apabila kelayakan Azure tidak dikonfigurasikan

### Pengendalian Ralat

- Mesej ralat yang jelas untuk penyelesaian masalah
- Mesej ralat yang jelas untuk penyelesaian masalah
- Pengendalian pengecualian yang betul untuk masalah rangkaian
- Pengesahan pemboleh ubah persekitaran yang diperlukan

## Pertimbangan Prestasi

### Timbang Tara Setempat dengan Awan

**Kelebihan Foundry Local:**
- ✅ Tiada kos API
- ✅ Privasi data (tiada data meninggalkan peranti)
- ✅ Kependaman rendah untuk model yang disokong
- ✅ Berfungsi di luar talian

**Kelebihan Azure OpenAI:**
- ✅ Akses kepada model besar terkini
- ✅ Daya pemprosesan lebih tinggi
- ✅ Tiada keperluan pengiraan setempat
- ✅ SLA bertaraf perusahaan

## Penyelesaian Masalah

### Isu Lazim

1. **Ralat import SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Ralat pengesahan Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Model tidak tersedia:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Semakan Kesihatan

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Langkah Seterusnya

- **Contoh 03**: Penemuan dan penanda aras model
- **Contoh 04**: Membina aplikasi RAG Chainlit
- **Contoh 05**: Orkestrasi berbilang ejen
- **Contoh 06**: Penghalaan model-sebagai-alat

## Rujukan

- [Dokumentasi Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Kitar Hayat API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Rujukan Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dokumentasi OpenAI Python SDK](https://github.com/openai/openai-python)
- [Panduan Penyiapan Penstriman](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->