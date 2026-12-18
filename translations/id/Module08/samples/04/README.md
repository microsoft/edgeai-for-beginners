# Contoh 04: Aplikasi Chat Produksi dengan Chainlit

Contoh komprehensif yang menunjukkan berbagai pendekatan untuk membangun aplikasi chat siap produksi menggunakan Microsoft Foundry Local, dengan antarmuka web modern, respons streaming, dan teknologi browser mutakhir.

## Yang Disertakan

- **🚀 Aplikasi Chat Chainlit** (`app.py`): Aplikasi chat siap produksi dengan streaming
- **🌐 Demo WebGPU** (`webgpu-demo/`): Inferensi AI berbasis browser dengan akselerasi perangkat keras
- **🎨 Integrasi Open WebUI** (`open-webui-guide.md`): Antarmuka profesional serupa ChatGPT
- **📚 Notebook Edukasi** (`chainlit_app.ipynb`): Materi pembelajaran interaktif

## Mulai Cepat

### 1. Aplikasi Chat Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Buka di: `http://localhost:8080`

### 2. Demo Browser WebGPU

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Buka di: `http://localhost:5173`

### 3. Penyiapan Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Buka di: `http://localhost:3000`

## Pola Arsitektur

### Matriks Keputusan Lokal vs Cloud

| Skenario | Rekomendasi | Alasan |
|----------|----------------|--------|
| **Data Sensitif Privasi** | 🏠 Lokal (Foundry) | Data tidak pernah meninggalkan perangkat |
| **Penalaran Kompleks** | ☁️ Cloud (Azure OpenAI) | Akses ke model yang lebih besar |
| **Chat Real-Time** | 🏠 Lokal (Foundry) | Latensi lebih rendah, respons lebih cepat |
| **Analisis Dokumen** | 🔄 Hibrida | Lokal untuk ekstraksi, cloud untuk analisis |
| **Pembuatan Kode** | 🏠 Lokal (Foundry) | Privasi + model khusus |
| **Tugas Riset** | ☁️ Cloud (Azure OpenAI) | Memerlukan basis pengetahuan yang luas |

### Perbandingan Teknologi

| Teknologi | Kasus Penggunaan | Kelebihan | Kekurangan |
|------------|----------|------|------|
| **Chainlit** | Pengembang Python, pembuatan prototipe cepat | Penyiapan mudah, mendukung streaming | Hanya Python |
| **WebGPU** | Privasi maksimum, skenario offline | Berjalan langsung di browser, tidak memerlukan server | Ukuran model terbatas |
| **Open WebUI** | Deployment produksi, tim | UI profesional, manajemen pengguna | Memerlukan Docker |

## Prasyarat

- **Foundry Local**: Terpasang dan berjalan ([Unduh](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 hingga 3.13 dengan lingkungan virtual
- **Chainlit**: 2.12.0, dipasang dari `Module08/requirements.txt`
- **Model**: Model lokal yang kompatibel, seperti `qwen3-0.6b`
- **Browser**: Chrome/Edge dengan dukungan WebGPU untuk demo
- **Docker**: Untuk Open WebUI (opsional)

## Instalasi & Penyiapan

### 1. Penyiapan Lingkungan Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Penyiapan Foundry Local

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## Aplikasi Contoh

### Aplikasi Chat Chainlit

**Fitur:**
- 🚀 **Streaming Real-Time**: Token muncul saat dibuat
- 🛡️ **Penanganan Kesalahan yang Andal**: Degradasi dan pemulihan yang lancar
- 🎨 **UI Modern**: Antarmuka chat profesional yang siap digunakan
- 🔧 **Konfigurasi Fleksibel**: Variabel lingkungan dan deteksi otomatis
- 📱 **Desain Responsif**: Berfungsi di perangkat desktop dan seluler

**Mulai Cepat:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### Demo Browser WebGPU

**Fitur:**
- 🌐 **AI langsung di browser**: Tidak memerlukan server, berjalan sepenuhnya di browser
- ⚡ **Akselerasi WebGPU**: Akselerasi perangkat keras saat tersedia
- 🔒 **Privasi Maksimum**: Data tidak pernah meninggalkan perangkat Anda
- 🎯 **Tanpa Instalasi**: Berfungsi di browser apa pun yang kompatibel
- 🔄 **Pengalihan yang Lancar**: Beralih ke CPU jika WebGPU tidak tersedia

**Menjalankan:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Integrasi Open WebUI

**Fitur:**
- 🎨 **Antarmuka Serupa ChatGPT**: UI profesional yang familier
- 👥 **Dukungan Multi-Pengguna**: Akun pengguna dan riwayat percakapan
- 📁 **Pemrosesan File**: Unggah dan analisis dokumen
- 🔄 **Penggantian Model**: Mudah beralih di antara berbagai model
- 🐳 **Deployment Docker**: Penyiapan berbasis kontainer yang siap produksi

**Penyiapan Cepat:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Referensi Konfigurasi

### Variabel Lingkungan

| Variabel | Deskripsi | Nilai Default | Contoh |
|----------|-------------|---------|----------|
| `MODEL` | Alias model yang akan digunakan | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Endpoint Foundry Local | Terdeteksi otomatis | `http://localhost:<port>` |
| `API_KEY` | Kunci API (opsional untuk penggunaan lokal) | `""` | `your-api-key` |

## Pemecahan Masalah

### Masalah Umum

**Aplikasi Chainlit:**

1. **Layanan tidak tersedia:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Konflik port:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Masalah lingkungan Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Demo WebGPU:**

1. **WebGPU tidak didukung:**
   - Perbarui ke Chrome/Edge 113+
   - Aktifkan WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Periksa status GPU: `chrome://gpu`
   - Demo akan otomatis beralih ke CPU

2. **Kesalahan pemuatan model:**
   - Pastikan koneksi internet tersedia untuk mengunduh model
   - Periksa kesalahan CORS di konsol browser
   - Pastikan Anda menyajikannya melalui HTTP (bukan file://)

**Open WebUI:**

1. **Koneksi ditolak:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Model tidak muncul:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Daftar Periksa Validasi

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## Penggunaan Lanjutan

### Optimasi Performa

**Chainlit:**
- Gunakan streaming agar performa terasa lebih baik
- Terapkan pengumpulan koneksi untuk konkurensi tinggi
- Simpan respons model dalam cache untuk kueri berulang
- Pantau penggunaan memori dengan riwayat percakapan yang panjang

**WebGPU:**
- Gunakan WebGPU untuk privasi dan kecepatan maksimum
- Terapkan kuantisasi model untuk model yang lebih kecil
- Gunakan Web Workers untuk pemrosesan latar belakang
- Simpan model yang telah dikompilasi dalam penyimpanan browser

**Open WebUI:**
- Gunakan volume persisten untuk riwayat percakapan
- Konfigurasikan batas sumber daya untuk kontainer Docker
- Terapkan strategi pencadangan untuk data pengguna
- Siapkan proksi terbalik untuk terminasi SSL

### Pola Integrasi

**Lokal Hibrida/Cloud:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**Pipeline Multi-Modal:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## Deployment Produksi

### Pertimbangan Keamanan

- **Kunci API**: Gunakan variabel lingkungan, jangan pernah menuliskannya langsung di kode
- **Jaringan**: Gunakan HTTPS di lingkungan produksi, pertimbangkan VPN untuk akses tim
- **Kontrol Akses**: Terapkan autentikasi untuk Open WebUI
- **Privasi Data**: Audit data mana yang tetap lokal dan mana yang dikirim ke cloud
- **Pembaruan**: Selalu perbarui Foundry Local dan kontainer

### Pemantauan dan Pemeliharaan

- **Pemeriksaan Kesehatan**: Terapkan pemantauan endpoint
- **Pencatatan Log**: Pusatkan log dari semua komponen
- **Metrik**: Lacak waktu respons, tingkat kesalahan, dan penggunaan sumber daya
- **Pencadangan**: Pencadangan rutin data percakapan dan konfigurasi

## Referensi dan Sumber Daya

### Dokumentasi
- [Dokumentasi Chainlit](https://docs.chainlit.io/) - Panduan kerangka kerja lengkap
- [Dokumentasi Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Dokumentasi resmi Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Integrasi WebGPU
- [Dokumentasi Open WebUI](https://docs.openwebui.com/) - Konfigurasi lanjutan

### File Contoh
- [`app.py`](../../../../../Module08/samples/04/app.py) - Aplikasi Chainlit siap produksi
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Notebook edukasi
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Inferensi AI berbasis browser
- [`open-webui-guide.md`](./open-webui-guide.md) - Penyiapan Open WebUI lengkap

### Contoh Terkait
- [Dokumentasi Sesi 4](../../04.CuttingEdgeModels.md) - Panduan sesi lengkap
- [Contoh Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Contoh resmi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->