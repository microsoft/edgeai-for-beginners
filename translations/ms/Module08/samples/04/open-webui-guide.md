# Panduan Integrasi Open WebUI + Foundry Local

Panduan ini menunjukkan cara menyambungkan Open WebUI kepada Microsoft Foundry Local untuk mendapatkan antara muka seperti ChatGPT yang profesional, dikuasakan oleh model AI tempatan anda.

## Gambaran Keseluruhan

Open WebUI menyediakan antara muka sembang moden dan mesra pengguna yang boleh disambungkan kepada mana-mana API yang serasi dengan OpenAI. Dengan menyambungkannya kepada Foundry Local, anda akan mendapat:

- **Antara Muka Profesional**: Antara muka seperti ChatGPT dengan reka bentuk moden
- **Privasi Tempatan**: Semua pemprosesan berlaku pada peranti anda
- **Pertukaran Model**: Mudah bertukar antara model tempatan yang berbeza
- **Sejarah Perbualan**: Sejarah sembang dan konteks yang kekal
- **Muat Naik Fail**: Keupayaan analisis dokumen dan pemprosesan fail
- **Persona Tersuai**: Penyesuaian prompt sistem dan peranan

## Prasyarat

### Perisian yang Diperlukan

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Muatkan Model

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Persediaan Pantas (Disyorkan)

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

### Langkah 2: Persediaan Awal

1. **Buka Pelayar**: Pergi ke `http://localhost:3000`
2. **Cipta Akaun**: Sediakan pengguna pentadbir (pengguna pertama akan menjadi pentadbir)
3. **Sahkan Sambungan**: Model sepatutnya muncul secara automatik dalam menu lungsur

### Langkah 3: Uji Sambungan

1. Pilih model anda daripada menu lungsur (contohnya, "qwen3-0.6b")
2. Taip mesej ujian: "Hello! Bolehkah anda memperkenalkan diri?"
3. Anda sepatutnya melihat respons penstriman daripada model tempatan anda

## Konfigurasi Lanjutan

### Pemboleh Ubah Persekitaran

| Pemboleh Ubah | Tujuan | Lalai | Contoh |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Titik akhir Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Kunci API (diperlukan tetapi tidak digunakan secara setempat) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Kunci penyulitan sesi | dijana secara automatik | `your-secret-key` |
| `ENABLE_SIGNUP` | Benarkan pendaftaran pengguna baharu | `True` | `False` |

### Konfigurasi Manual (Alternatif)

Jika pemboleh ubah persekitaran tidak berfungsi, konfigurasikannya secara manual:

1. **Buka Tetapan**: Klik Tetapan (ikon gear)
2. **Pergi ke Sambungan**: Tetapan → Sambungan → OpenAI
3. **Tetapkan Butiran API**:
   - URL Asas API: `http://host.docker.internal:<port>/v1`
   - Kunci API: `foundry-local-key` (sebarang nilai boleh digunakan)
4. **Simpan dan Uji**: Klik "Simpan", kemudian uji dengan model

### Penyimpanan Data Kekal

Untuk mengekalkan perbualan dan tetapan:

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

## Penyelesaian Masalah

### Masalah Sambungan

**Masalah**: "Sambungan ditolak" atau model tidak dimuatkan

**Penyelesaian**:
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

**Masalah**: Open WebUI tidak memaparkan model dalam menu lungsur

**Langkah Penyahpepijatan**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Penyelesaian**: Pastikan model telah dimuatkan dengan betul:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Masalah Rangkaian Docker

**Masalah**: `host.docker.internal` tidak dapat diselesaikan

**Penyelesaian untuk Windows**:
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

**Alternatif**: Cari alamat IP mesin anda:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Masalah Prestasi

**Respons Perlahan**:
1. Pastikan model menggunakan pecutan GPU: `foundry model ls`
2. Pastikan sumber sistem mencukupi (RAM/Memori GPU)
3. Pertimbangkan untuk menggunakan model yang lebih kecil bagi ujian

**Masalah Memori**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Panduan Penggunaan

### Sembang Asas

1. **Pilih Model**: Pilih daripada menu lungsur (memaparkan model Foundry Local)
2. **Taip Mesej**: Gunakan medan input teks di bahagian bawah
3. **Hantar**: Tekan Enter atau klik butang Hantar
4. **Lihat Respons**: Lihat respons penstriman dalam masa nyata

### Ciri Lanjutan

**Muat Naik Fail**:
1. Klik ikon klip kertas
2. Muat naik dokumen (PDF, TXT dan sebagainya)
3. Tanya soalan tentang kandungan
4. Model akan menganalisis dan memberikan respons berdasarkan dokumen

**Prompt Sistem Tersuai**:
1. Tetapan → Pemperibadian
2. Tetapkan prompt sistem tersuai
3. Mewujudkan personaliti AI yang konsisten/tingkah laku

**Pengurusan Perbualan**:
- **Sembang Baharu**: Klik "+" untuk memulakan perbualan baharu
- **Sejarah Sembang**: Akses perbualan terdahulu daripada bar sisi
- **Eksport**: Muat turun sejarah sembang sebagai teks/JSON

**Perbandingan Model**:
1. Buka berbilang tab pelayar kepada Open WebUI yang sama
2. Pilih model yang berbeza dalam setiap tab
3. Bandingkan respons kepada prompt yang sama

### Corak Integrasi

**Aliran Kerja Pembangunan**:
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

## Penggunaan dalam Pengeluaran

### Persediaan Selamat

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

### Persediaan Berbilang Pengguna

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

### Pemantauan dan Pengelogan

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

## Langkah Seterusnya

### Idea Penambahbaikan

1. **Model Tersuai**: Tambahkan model terlaras halus anda sendiri kepada Foundry Local
2. **Integrasi API**: Sambungkan kepada API luaran melalui fungsi Open WebUI
3. **Pemprosesan Dokumen**: Sediakan saluran paip RAG lanjutan
4. **Berbilang Modaliti**: Konfigurasikan model penglihatan untuk analisis imej

### Pertimbangan Penskalaan

- **Pengimbangan Beban**: Berbilang tika Foundry Local di belakang proksi songsang
- **Penghalaan Model**: Model berbeza untuk kegunaan yang berbeza
- **Pengurusan Sumber**: Pengoptimuman memori GPU untuk pengguna serentak
- **Strategi Sandaran**: Sandaran berkala bagi data perbualan dan konfigurasi

## Rujukan

- [Dokumentasi Open WebUI](https://docs.openwebui.com/)
- [Repositori GitHub Open WebUI](https://github.com/open-webui/open-webui)
- [Dokumentasi Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Panduan Pemasangan Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->