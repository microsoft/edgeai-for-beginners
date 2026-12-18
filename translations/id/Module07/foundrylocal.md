# Foundry Local di Windows & Mac

Panduan ini membantu Anda menginstal, menjalankan, dan mengintegrasikan Microsoft Foundry Local di Windows dan Mac. Semua langkah dan perintah telah divalidasi berdasarkan dokumentasi Microsoft Learn.

- Memulai: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arsitektur: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referensi CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integrasikan SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Kompilasi Model HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: Lokal vs Cloud: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Instal / Tingkatkan versi di Windows

- Instal:
```cmd
winget install Microsoft.FoundryLocal
```
- Tingkatkan versi:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Periksa versi:
```cmd
foundry --version
```
     
**Instal / Mac**

**macOS**: 
Buka terminal dan jalankan perintah berikut:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Dasar-Dasar CLI (Tiga Kategori)

- Model:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Layanan:
```cmd
foundry server --help
foundry server status
foundry status
```
- Cache:
```cmd
foundry cache --help
foundry cache list
```

Catatan:
- Layanan ini menyediakan REST API yang kompatibel dengan OpenAI. Port endpoint dialokasikan secara dinamis; gunakan `foundry server status` untuk menemukannya.
- Gunakan SDK untuk kemudahan; SDK menangani penemuan endpoint secara otomatis jika didukung.
- Untuk Windows Foundry Local v2.5.0, alias small-chat `qwen3-0.6b` mengarah ke `qwen3-0.6b-generic-cpu:4`. Gunakan alias tersebut dengan CLI dan ID varian yang telah ditentukan dalam permintaan yang kompatibel dengan OpenAI. Entri katalog dan varian yang dapat digunakan bergantung pada perangkat, perangkat keras, dan ketersediaan katalog; periksa `foundry model list` di mesin target.
- Lihat [catatan rilis Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [panduan memulai cepat SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), dan [referensi SDK saat ini](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Temukan Endpoint Lokal (Port Dinamis)

Foundry Local menetapkan port dinamis setiap kali layanan dimulai:
```cmd
foundry server status
```
Gunakan `http://localhost:<PORT>` sebagai `base_url` dengan jalur yang kompatibel dengan OpenAI (misalnya, `/v1/chat/completions`).

## 4) Uji Cepat melalui OpenAI Python SDK

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
Referensi:
- Integrasi SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Gunakan Model Anda Sendiri (Kompilasi dengan Olive)

Jika Anda memerlukan model yang tidak ada dalam katalog, kompilasikan model tersebut ke ONNX untuk Foundry Local menggunakan Olive.

Alur tingkat tinggi (lihat dokumentasi untuk langkah-langkahnya):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentasi:
- Kompilasi BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Pemecahan Masalah

- Periksa status layanan dan log:
```cmd
foundry server status
foundry status
```
- Hapus atau pindahkan cache:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Perbarui ke pratinjau terbaru:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Pengalaman Pengembang Windows Terkait

- Pilihan AI lokal vs cloud di Windows, termasuk Foundry Local dan Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Toolkit AI VS Code dengan Foundry Local (gunakan `foundry server status` untuk mendapatkan URL endpoint obrolan):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Pengembang Windows Berikutnya](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->