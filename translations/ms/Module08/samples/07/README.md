# Foundry Local sebagai Contoh API

Contoh ini menggunakan SDK Python Foundry Local v2 untuk memuatkan model katalog dan memulakan perkhidmatan HTTP pilihan, kemudian menunjukkan corak integrasi HTTP secara langsung.

## Gambaran Keseluruhan

Berdasarkan corak rasmi Foundry Local daripada Microsoft, contoh ini menyediakan:
- Integrasi API REST secara langsung dengan FoundryLocalManager
- Pelaksanaan klien HTTP tersuai
- Pengurusan model dan pemantauan kesihatan
- Pengendalian respons penstriman dan bukan penstriman
- Pengendalian ralat dan logik percubaan semula sedia untuk pengeluaran

## Prasyarat

1. **Pemasangan Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Kebergantungan Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Gunakan Python 3.11–3.13 bersama keperluan Module08 yang dikongsi.

## Seni Bina

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Ciri Utama

### 1. **Integrasi HTTP Secara Langsung**
- Panggilan API REST tulen tanpa kebergantungan SDK
- Pengesahan dan pengepala tersuai
- Kawalan penuh terhadap/pengendalian respons

### 2. **Pengurusan Model**
- Pemuatan dan pemunggahan model secara dinamik
- Pemantauan kesihatan dan semakan status
- Pengumpulan metrik prestasi

### 3. **Corak Pengeluaran**
- Mekanisme percubaan semula dengan tempoh menunggu eksponen
- Pemutus litar untuk toleransi terhadap kerosakan
- Pengelogan dan pemantauan menyeluruh

### 4. **Pengendalian Respons yang Fleksibel**
- Respons penstriman untuk aplikasi masa nyata
- Pemprosesan kelompok untuk senario daya pemprosesan tinggi
- Penghuraian dan pengesahan respons tersuai

## Contoh Penggunaan

### Integrasi API Asas
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### Integrasi Penstriman
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### Pemantauan Kesihatan
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Struktur Fail

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Integrasi Microsoft Foundry Local

Contoh ini mengikut corak SDK Python Foundry Local v2.5.0:

1. **Integrasi SDK**: Memulakan `Configuration` dan menggunakan `FoundryLocalManager` singleton
2. **Titik Akhir REST**: Panggilan terus kepada `/v1/chat/completions` dan titik akhir lain
3. **Pengesahan**: Menggunakan nilai kunci API perkhidmatan setempat `none`
4. **Pengurusan Model**: Carian katalog, muat turun, pemuatan dan pemunggahan melalui pemegang model
5. **Pengendalian Ralat**: Kod dan respons ralat yang disyorkan Microsoft

## Langkah Bermula

1. **Pasang Kebergantungan**
   ```bash
   pip install -r requirements.txt
   ```

2. **Jalankan Contoh Asas**
   ```bash
   python examples/basic_usage.py
   ```

3. **Cuba Penstriman**
   ```bash
   python examples/streaming.py
   ```

4. **Persediaan Pengeluaran**
   ```bash
   python examples/production.py
   ```

## Konfigurasi

Pemboleh ubah persekitaran untuk penyesuaian:
- `FOUNDRY_MODEL`: Model lalai untuk digunakan (lalai: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Had masa permintaan dalam saat (lalai: 30)
- `FOUNDRY_RETRIES`: Bilangan percubaan semula (lalai: 3)
- `FOUNDRY_LOG_LEVEL`: Tahap pengelogan (lalai: "INFO")

## Amalan Terbaik

1. **Pengurusan Sambungan**: Gunakan semula sambungan HTTP untuk prestasi yang lebih baik
2. **Pengendalian Ralat**: Laksanakan logik percubaan semula yang betul dengan tempoh menunggu eksponen
3. **Pemantauan Sumber**: Jejak penggunaan memori dan prestasi model
4. **Keselamatan**: Gunakan pengesahan yang betul walaupun untuk perkhidmatan setempat
5. **Pengujian**: Sertakan ujian unit dan integrasi

## Penyelesaian Masalah

### Isu Lazim

**Perkhidmatan Tidak Memberi Respons**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Isu Pemuatan Model**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Ralat Sambungan**
- Pastikan alias model yang dipilih wujud dalam katalog SDK
- Semak tetapan tembok api
- Pastikan pengepala pengesahan ditetapkan dengan betul

## Pengoptimuman Prestasi

1. **Pengumpulan Sambungan**: Gunakan objek sesi untuk berbilang permintaan
2. **Operasi Tak Segerak**: Manfaatkan asyncio untuk permintaan serentak
3. **Penyinggahan**: Singgah respons model apabila sesuai
4. **Pemantauan**: Jejak masa respons dan laraskan had masa

## Hasil Pembelajaran

Selepas melengkapkan contoh ini, anda akan memahami:
- Integrasi API REST secara langsung dengan Foundry Local
- Corak pelaksanaan klien HTTP tersuai
- Pengendalian ralat dan pemantauan sedia untuk pengeluaran
- Seni bina perkhidmatan Microsoft Foundry Local
- Teknik pengoptimuman prestasi untuk perkhidmatan AI setempat

## Langkah Seterusnya

- Terokai Contoh 08: Aplikasi Sembang Windows 11
- Cuba Contoh 09: Orkestrasi Berbilang Ejen
- Pelajari Contoh 10: Integrasi Foundry Local sebagai Alat

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->