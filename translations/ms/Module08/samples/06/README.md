# Contoh Sesi 6: Model sebagai Alat

Contoh ini melaksanakan penghala minimum + pendaftaran alat yang memilih model berdasarkan gesaan pengguna dan memanggil titik akhir serasi OpenAI Foundry Local.

## Fail
- `router.py`: pendaftaran ringkas dan penghalaan heuristik; penemuan titik akhir + pemeriksaan kesihatan.

## Jalankan (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Nota
- Penghala memuatkan setiap model katalog yang dikonfigurasikan, menentukan ID variannya, memulakan perkhidmatan web SDK pilihan, dan menghalakan permintaan menggunakan ID tersebut.
- Konfigurasikan melalui pemboleh ubah persekitaran:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Rujukan
- Foundry Local (Ketahui): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integrasikan dengan SDK inferens: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->