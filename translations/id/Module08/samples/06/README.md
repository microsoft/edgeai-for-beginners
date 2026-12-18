# Contoh Sesi 6: Model sebagai Alat

Contoh ini menerapkan router minimal + registri alat yang memilih model berdasarkan prompt pengguna dan memanggil endpoint yang kompatibel dengan OpenAI milik Foundry Local.

## Berkas
- `router.py`: registri sederhana dan perutean heuristik; penemuan endpoint + pemeriksaan kesehatan.

## Jalankan (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Catatan
- Router memuat setiap model katalog yang dikonfigurasi, menentukan ID variannya, memulai layanan web SDK opsional, dan merutekan permintaan menggunakan ID tersebut.
- Konfigurasikan melalui variabel lingkungan:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Referensi
- Foundry Local (Pelajari): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integrasikan dengan SDK inferensi: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->