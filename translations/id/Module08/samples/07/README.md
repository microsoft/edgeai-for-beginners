# Foundry Local sebagai Contoh API

Contoh ini menggunakan Foundry Local v2 Python SDK untuk memuat model katalog dan memulai layanan HTTP opsionalnya, lalu mendemonstrasikan pola integrasi HTTP langsung.

## Ikhtisar

Berdasarkan pola resmi Foundry Local dari Microsoft, contoh ini menyediakan:
- Integrasi REST API langsung dengan FoundryLocalManager
- Implementasi klien HTTP kustom
- Pengelolaan model dan pemantauan kesehatan
- Penanganan respons streaming dan non-streaming
- Penanganan kesalahan dan logika percobaan ulang yang siap digunakan di lingkungan produksi

## Prasyarat

1. **Instalasi Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Dependensi Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Gunakan Python 3.11–3.13 dengan persyaratan Module08 bersama.

## Arsitektur

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Fitur Utama

### 1. **Integrasi HTTP Langsung**
- Pemanggilan REST murni tanpa dependensi SDK
- Autentikasi dan header kustom
- Kontrol penuh atas penanganan/permintaan dan respons

### 2. **Pengelolaan Model**
- Pemuatan dan pembongkaran model secara dinamis
- Pemantauan kesehatan dan pemeriksaan status
- Pengumpulan metrik performa

### 3. **Pola Produksi**
- Mekanisme percobaan ulang dengan jeda eksponensial
- Pemutus sirkuit untuk toleransi kesalahan
- Pencatatan dan pemantauan yang menyeluruh

### 4. **Penanganan Respons yang Fleksibel**
- Respons streaming untuk aplikasi real-time
- Pemrosesan batch untuk skenario throughput tinggi
- Penguraian dan validasi respons kustom

## Contoh Penggunaan

### Integrasi API Dasar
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

### Integrasi Streaming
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

### Pemantauan Kesehatan
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Struktur File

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

Contoh ini mengikuti pola Foundry Local v2.5.0 Python SDK:

1. **Integrasi SDK**: Menginisialisasi `Configuration` dan menggunakan `FoundryLocalManager` singleton
2. **Endpoint REST**: Pemanggilan langsung ke `/v1/chat/completions` dan endpoint lainnya
3. **Autentikasi**: Menggunakan nilai kunci API layanan lokal `none`
4. **Pengelolaan Model**: Pencarian katalog, pengunduhan, pemuatan, dan pembongkaran melalui handle model
5. **Penanganan Kesalahan**: Kode dan respons kesalahan yang direkomendasikan Microsoft

## Memulai

1. **Instal Dependensi**
   ```bash
   pip install -r requirements.txt
   ```

2. **Jalankan Contoh Dasar**
   ```bash
   python examples/basic_usage.py
   ```

3. **Coba Streaming**
   ```bash
   python examples/streaming.py
   ```

4. **Penyiapan Produksi**
   ```bash
   python examples/production.py
   ```

## Konfigurasi

Variabel lingkungan untuk penyesuaian:
- `FOUNDRY_MODEL`: Model default yang akan digunakan (default: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Batas waktu permintaan dalam detik (default: 30)
- `FOUNDRY_RETRIES`: Jumlah percobaan ulang (default: 3)
- `FOUNDRY_LOG_LEVEL`: Tingkat pencatatan (default: "INFO")

## Praktik Terbaik

1. **Pengelolaan Koneksi**: Gunakan kembali koneksi HTTP untuk meningkatkan performa
2. **Penanganan Kesalahan**: Terapkan logika percobaan ulang yang tepat dengan jeda eksponensial
3. **Pemantauan Sumber Daya**: Pantau penggunaan memori model dan performa
4. **Keamanan**: Gunakan autentikasi yang tepat, bahkan untuk layanan lokal
5. **Pengujian**: Sertakan pengujian unit dan integrasi

## Pemecahan Masalah

### Masalah Umum

**Layanan Tidak Merespons**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Masalah Pemuatan Model**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Kesalahan Koneksi**
- Pastikan alias model yang dipilih tersedia di katalog SDK
- Periksa pengaturan firewall
- Pastikan header autentikasi sudah benar

## Optimasi Performa

1. **Pengumpulan Koneksi**: Gunakan objek sesi untuk beberapa permintaan
2. **Operasi Asinkron**: Manfaatkan asyncio untuk permintaan serentak
3. **Penyimpanan Cache**: Simpan respons model dalam cache jika sesuai
4. **Pemantauan**: Pantau waktu respons dan sesuaikan batas waktu

## Hasil Pembelajaran

Setelah menyelesaikan contoh ini, Anda akan memahami:
- Integrasi REST API langsung dengan Foundry Local
- Pola implementasi klien HTTP kustom
- Penanganan kesalahan dan pemantauan yang siap digunakan di lingkungan produksi
- Arsitektur layanan Microsoft Foundry Local
- Teknik optimasi performa untuk layanan AI lokal

## Langkah Berikutnya

- Jelajahi Contoh 08: Aplikasi Chat Windows 11
- Coba Contoh 09: Orkestrasi Multi-Agen
- Pelajari Contoh 10: Integrasi Foundry Local sebagai Tools

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->