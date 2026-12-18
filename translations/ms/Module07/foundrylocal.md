# Foundry Local pada Windows & Mac

Panduan ini membantu anda memasang, menjalankan dan mengintegrasikan Microsoft Foundry Local pada Windows dan Mac. Semua langkah dan arahan telah disahkan berdasarkan dokumentasi Microsoft Learn.

- Bermula: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Seni bina: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Rujukan CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integrasikan SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Kompil Model HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- AI Windows: Setempat vs Awan: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Pemasangan / Naik taraf pada Windows

- Pasang:
```cmd
winget install Microsoft.FoundryLocal
```
- Naik taraf:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Semakan versi:
```cmd
foundry --version
```
     
**Pemasangan / Mac**

**MacOS**: 
Buka terminal dan jalankan arahan berikut:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Asas CLI (Tiga Kategori)

- Model:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Perkhidmatan:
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

Nota:
- Perkhidmatan ini menyediakan REST API yang serasi dengan OpenAI. Port titik akhir diperuntukkan secara dinamik; gunakan `foundry server status` untuk mengesannya.
- Gunakan SDK untuk kemudahan; SDK mengendalikan pengesanan titik akhir secara automatik jika disokong.
- Untuk Windows Foundry Local v2.5.0, alias small-chat `qwen3-0.6b` diselesaikan kepada `qwen3-0.6b-generic-cpu:4`. Gunakan alias itu dengan CLI dan ID varian yang telah diselesaikan dalam permintaan yang serasi dengan OpenAI. Entri katalog dan varian yang boleh digunakan bergantung pada peranti, perkakasan dan ketersediaan katalog; semak `foundry model list` pada mesin sasaran.
- Lihat [Nota keluaran Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [panduan mula pantas SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), dan [rujukan SDK semasa](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Temui Titik Akhir Setempat (Port Dinamik)

Foundry Local memberikan port dinamik setiap kali perkhidmatan dimulakan:
```cmd
foundry server status
```
Gunakan `http://localhost:<PORT>` sebagai alamat asas anda `base_url` dengan laluan yang serasi dengan OpenAI (contohnya, `/v1/chat/completions`).

## 4) Ujian Pantas melalui OpenAI Python SDK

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
Rujukan:
- Integrasi SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Bawa Model Anda Sendiri (Kompil dengan Olive)

Jika anda memerlukan model yang tiada dalam katalog, kompil model itu kepada ONNX untuk Foundry Local menggunakan Olive.

Aliran peringkat tinggi (lihat dokumentasi untuk langkah-langkahnya):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentasi:
- Kompil BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Penyelesaian Masalah

- Semak status dan log perkhidmatan:
```cmd
foundry server status
foundry status
```
- Kosongkan atau alihkan cache:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Kemas kini kepada pratonton terkini:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Pengalaman Pembangun Windows Berkaitan

- Pilihan AI setempat berbanding awan pada Windows, termasuk Foundry Local dan Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Kit Alat AI VS Code dengan Foundry Local (gunakan `foundry server status` untuk mendapatkan URL titik akhir sembang):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Pembangun Windows Seterusnya](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->