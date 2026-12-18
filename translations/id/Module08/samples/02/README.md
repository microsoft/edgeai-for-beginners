# Sampel 02: Integrasi OpenAI SDK

Mendemonstrasikan integrasi tingkat lanjut dengan OpenAI Python SDK, mendukung Microsoft Foundry Local dan Azure OpenAI dengan respons streaming serta penanganan kesalahan yang tepat.

## Ikhtisar

Sampel ini menampilkan:
- Peralihan mulus antara Foundry Local dan Azure OpenAI
- Penyelesaian obrolan streaming untuk pengalaman pengguna yang lebih baik
- Penggunaan FoundryLocalManager SDK yang tepat
- Penanganan kesalahan dan mekanisme fallback yang tangguh
- Pola kode siap produksi

Jalur cloud Azure menggunakan API Microsoft Foundry Models v1 GA. Atur
endpoint resource tanpa path; sampel menambahkan `/openai/v1/` dan tidak
memerlukan `api-version` pengaturan.

## Prasyarat

- **Foundry Local**: Terpasang (SDK memuat model yang dipilih dan dapat memulai layanan HTTP opsional)
- **Python**: 3.11–3.13 dengan persyaratan bersama Module08 dan OpenAI SDK
- **Azure OpenAI**: Endpoint dan kunci API yang valid (untuk inferensi cloud)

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

3. **Pilih model lokal (opsional):** atur `MODEL` ke alias katalog; default-nya adalah `qwen3-0.6b`.

Contoh streaming memberikan peringatan saat model tidak mengembalikan teks yang terlihat atau mencapai batas
output. Respons sukses HTTP tidak selalu berarti jawabannya lengkap.
Dengan model Foundry Local Qwen3 default, quickstart menambahkan
`/no_think` sakelar yang didokumentasikan dan menggunakan setidaknya 512 token output agar demo singkat memiliki ruang
untuk teks yang terlihat. Provider dan alias model lain tetap menggunakan pengaturan yang ada.

## Skenario Penggunaan

### Foundry Local (Default)

**Opsi 1: Menggunakan FoundryLocalManager (Direkomendasikan)**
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

## Arsitektur Kode

### Pola Factory Klien

Sampel menggunakan pola factory untuk membuat klien yang sesuai:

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

### Respons Streaming

Sampel ini mendemonstrasikan streaming untuk menghasilkan respons secara real-time:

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

## Variabel Lingkungan

### Konfigurasi Foundry Local

| Variabel | Deskripsi | Default | Wajib |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local atau nama deployment Azure | `qwen3-0.6b` | Tidak |

### Konfigurasi Azure OpenAI

| Variabel | Deskripsi | Default | Wajib |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Endpoint resource Azure OpenAI | - | Ya |
| `AZURE_OPENAI_API_KEY` | Kunci API Azure OpenAI | - | Ya |
| `MODEL` | Nama deployment Azure | `your-deployment-name` | Ya |

## Fitur Lanjutan

### Penemuan Layanan Otomatis

Sampel secara otomatis mendeteksi layanan yang sesuai berdasarkan variabel lingkungan:

1. **Mode Azure**: Jika `AZURE_OPENAI_ENDPOINT` dan `AZURE_OPENAI_API_KEY` ditetapkan
2. **Foundry Local**: Digunakan secara default saat kredensial Azure tidak dikonfigurasi

### Penanganan Kesalahan

- Pesan kesalahan yang jelas untuk pemecahan masalah
- Pesan kesalahan yang jelas untuk pemecahan masalah
- Penanganan pengecualian yang tepat untuk masalah jaringan
- Validasi variabel lingkungan yang diperlukan

## Pertimbangan Performa

### Kompromi Lokal vs Cloud

**Keunggulan Foundry Local:**
- ✅ Tanpa biaya API
- ✅ Privasi data (tidak ada data yang keluar dari perangkat)
- ✅ Latensi rendah untuk model yang didukung
- ✅ Berfungsi offline

**Keunggulan Azure OpenAI:**
- ✅ Akses ke model besar terbaru
- ✅ Throughput lebih tinggi
- ✅ Tidak memerlukan komputasi lokal
- ✅ SLA kelas perusahaan

## Pemecahan Masalah

### Masalah Umum

1. **Kesalahan impor SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Kesalahan autentikasi Azure:**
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

### Pemeriksaan Kesehatan

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Langkah Berikutnya

- **Sampel 03**: Penemuan model dan pembandingan kinerja
- **Sampel 04**: Membangun aplikasi RAG Chainlit
- **Sampel 05**: Orkestrasi multi-agen
- **Sampel 06**: Perutean model-sebagai-alat

## Referensi

- [Dokumentasi Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Siklus hidup API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Referensi Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dokumentasi OpenAI Python SDK](https://github.com/openai/openai-python)
- [Panduan Penyelesaian Streaming](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->