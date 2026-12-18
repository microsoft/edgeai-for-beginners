# Contoh Sesi 5: Orkestrasi Berbilang Ejen

Contoh ini menunjukkan corak penyelaras + pakar menggunakan titik akhir serasi OpenAI Foundry Local.

## Jalankan (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK memuat turun dan memuatkan model lalai `qwen3-0.6b` model, kemudian memulakan perkhidmatan HTTP pilihannya.

## Penyelesaian masalah
- Jika VS Code menandakan `import specialists` tidak dapat diselesaikan dalam `coordinator.py`, pastikan anda menjalankannya sebagai modul dan jurubahasa menunjuk kepada `Module08/.venv`:
	- Jalankan: `python -m samples.05.agents.coordinator`
	- Pilih jurubahasa: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Rujukan
- Foundry Local (Ketahui): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Gambaran keseluruhan Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Contoh panggilan fungsi (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->