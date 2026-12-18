# Contoh Sesi 5: Orkestrasi Multi-Agen

Contoh ini menunjukkan pola koordinator + spesialis menggunakan endpoint yang kompatibel dengan OpenAI dari Foundry Local.

## Jalankan (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK mengunduh dan memuat default `qwen3-0.6b` model, lalu memulai layanan HTTP opsionalnya.

## Pemecahan Masalah
- Jika VS Code menandai `import specialists` tidak dapat diselesaikan di `coordinator.py`, pastikan Anda menjalankannya sebagai modul dan interpreter mengarah ke `Module08/.venv`:
	- Jalankan: `python -m samples.05.agents.coordinator`
	- Pilih interpreter: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Referensi
- Foundry Local (Pelajari): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Ikhtisar Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Contoh pemanggilan fungsi (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->