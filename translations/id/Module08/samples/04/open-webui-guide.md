# Panduan Integrasi Open WebUI + Foundry Local

Panduan ini menunjukkan cara menghubungkan Open WebUI ke Microsoft Foundry Local untuk mendapatkan antarmuka profesional mirip ChatGPT yang didukung model AI lokal Anda.

## Ikhtisar

Open WebUI menyediakan antarmuka obrolan modern dan mudah digunakan yang dapat terhubung ke API apa pun yang kompatibel dengan OpenAI. Dengan menghubungkannya ke Foundry Local, Anda akan mendapatkan:

- **Antarmuka Profesional**: Antarmuka mirip ChatGPT dengan desain modern
- **Privasi Lokal**: Semua pemrosesan berlangsung di perangkat Anda
- **Pergantian Model**: Beralih dengan mudah di antara berbagai model lokal
- **Riwayat Percakapan**: Riwayat obrolan dan konteks yang tersimpan
- **Unggahan File**: Kemampuan analisis dokumen dan pemrosesan file
- **Persona Kustom**: Prompt sistem dan kustomisasi peran

## Prasyarat

### Perangkat Lunak yang Diperlukan

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Memuat Model

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Penyiapan Cepat (Disarankan)

### Langkah 1: Jalankan Open WebUI dengan Docker

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### Langkah 2: Penyiapan Awal

1. **Buka Browser**: Buka `http://localhost:3000`
2. **Buat Akun**: Siapkan pengguna admin (pengguna pertama akan menjadi admin)
3. **Verifikasi Koneksi**: Model akan muncul secara otomatis di menu tarik-turun

### Langkah 3: Uji Koneksi

1. Pilih model Anda dari menu tarik-turun (misalnya, "qwen3-0.6b")
2. Ketik pesan uji: "Halo! Bisakah Anda memperkenalkan diri?"
3. Anda akan melihat respons streaming dari model lokal Anda

## Konfigurasi Lanjutan

### Variabel Lingkungan

| Variabel | Tujuan | Default | Contoh |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Endpoint Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Kunci API (wajib diisi tetapi tidak digunakan secara lokal) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Kunci enkripsi sesi | dibuat secara otomatis | `your-secret-key` |
| `ENABLE_SIGNUP` | Izinkan pendaftaran pengguna baru | `True` | `False` |

### Konfigurasi Manual (Alternatif)

Jika variabel lingkungan tidak berfungsi, lakukan konfigurasi secara manual:

1. **Buka Pengaturan**: Klik Pengaturan (ikon roda gigi)
2. **Buka Koneksi**: Pengaturan → Koneksi → OpenAI
3. **Atur Detail API**:
   - URL Dasar API: `http://host.docker.internal:<port>/v1`
   - Kunci API: `foundry-local-key` (nilai apa pun dapat digunakan)
4. **Simpan dan Uji**: Klik "Simpan", lalu uji dengan sebuah model

### Penyimpanan Data Persisten

Untuk menyimpan percakapan dan pengaturan:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Pemecahan Masalah

### Masalah Koneksi

**Masalah**: "Koneksi ditolak" atau model tidak dimuat

**Solusi**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### Model Tidak Muncul

**Masalah**: Open WebUI tidak menampilkan model di menu tarik-turun

**Langkah Debugging**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Perbaikan**: Pastikan model telah dimuat dengan benar:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Masalah Jaringan Docker

**Masalah**: `host.docker.internal` tidak dapat diresolusikan

**Solusi Windows**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**Alternatif**: Temukan IP mesin Anda:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Masalah Performa

**Respons Lambat**:
1. Periksa apakah model menggunakan akselerasi GPU: `foundry model ls`
2. Pastikan sumber daya sistem mencukupi (RAM/memori GPU)
3. Pertimbangkan untuk menggunakan model yang lebih kecil untuk pengujian

**Masalah Memori**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Panduan Penggunaan

### Obrolan Dasar

1. **Pilih Model**: Pilih dari menu tarik-turun (menampilkan model Foundry Local)
2. **Ketik Pesan**: Gunakan kolom input teks di bagian bawah
3. **Kirim**: Tekan Enter atau klik tombol Kirim
4. **Lihat Respons**: Lihat respons streaming secara langsung

### Fitur Lanjutan

**Unggah File**:
1. Klik ikon penjepit kertas
2. Unggah dokumen (PDF, TXT, dll.)
3. Ajukan pertanyaan tentang isinya
4. Model akan menganalisis dan merespons berdasarkan dokumen

**Prompt Sistem Kustom**:
1. Pengaturan → Personalisasi
2. Atur prompt sistem kustom
3. Menciptakan kepribadian AI yang konsisten/perilaku

**Pengelolaan Percakapan**:
- **Obrolan Baru**: Klik "+" untuk memulai percakapan baru
- **Riwayat Obrolan**: Akses percakapan sebelumnya dari bilah sisi
- **Ekspor**: Unduh riwayat obrolan sebagai teks/JSON

**Perbandingan Model**:
1. Buka beberapa tab browser ke Open WebUI yang sama
2. Pilih model berbeda di setiap tab
3. Bandingkan respons terhadap prompt yang sama

### Pola Integrasi

**Alur Kerja Pengembangan**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## Penerapan Produksi

### Penyiapan Aman

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### Penyiapan Multi-Pengguna

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### Pemantauan dan Pencatatan Log

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Pembersihan

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## Langkah Berikutnya

### Ide Pengembangan

1. **Model Kustom**: Tambahkan model hasil fine-tuning Anda sendiri ke Foundry Local
2. **Integrasi API**: Hubungkan ke API eksternal melalui fungsi Open WebUI
3. **Pemrosesan Dokumen**: Siapkan pipeline RAG lanjutan
4. **Multimodal**: Konfigurasikan model visi untuk analisis gambar

### Pertimbangan Penskalaan

- **Penyeimbangan Beban**: Beberapa instans Foundry Local di balik reverse proxy
- **Perutean Model**: Model berbeda untuk kasus penggunaan yang berbeda
- **Pengelolaan Sumber Daya**: Optimasi memori GPU untuk pengguna serentak
- **Strategi Pencadangan**: Pencadangan rutin data percakapan dan konfigurasi

## Referensi

- [Dokumentasi Open WebUI](https://docs.openwebui.com/)
- [Repositori GitHub Open WebUI](https://github.com/open-webui/open-webui)
- [Dokumentasi Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Panduan Instalasi Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->