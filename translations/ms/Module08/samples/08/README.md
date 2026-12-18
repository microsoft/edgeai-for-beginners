# Contoh Sembang Windows 11 - Foundry Local

Sampel Electron ini menyediakan antara muka sembang desktop ringkas untuk model yang berjalan
pada komputer anda. Electron menggabungkan antara muka web dengan aplikasi desktop.
Mulakan di sini untuk meneroka pemuatan model, permintaan sembang dan jambatan terhad
antara antara muka dengan proses aplikasi utama.

Sampel ini menggunakan Foundry Local JavaScript SDK **2.5.0**. Ia memulakan
perkhidmatan HTTP setempat pilihan SDK dan menghantar permintaan serasi OpenAI menggunakan **model yang telah diselesaikan
ID**, bukan alias katalog. Ia tidak menggunakan model awan atau memerlukan kunci awan.

## Prasyarat

Gunakan Windows 11 pada perkakasan x64 atau ARM64, dengan sekurang-kurangnya 8 GB RAM dan 10 GB ruang
storan kosong. Model yang lebih besar memerlukan lebih banyak memori. Akses Internet diperlukan untuk memasang
kebergantungan dan memuat turun model; balasan dijana secara setempat.

Pasang [Node.js 26 LTS](https://nodejs.org/en/download) dengan npm **11.21.3 atau lebih baharu**,
dan Git. Node.js 26.15.0 dan npm 11.21.3 digunakan untuk semakan di bawah. Pakej ini
menyokong Node.js 22.12 atau lebih baharu, tetapi gunakan keluaran LTS yang disokong dan bukan keluaran yang
telah tamat tempoh sokongannya. Electron ialah kebergantungan projek, jadi anda tidak perlu memasang
Electron secara global.

Untuk semakan katalog baris perintah pilihan, pasang Foundry Local **2.5.0**
mengikut arahan di [Foundry Local](https://foundrylocal.ai).
Aplikasi ini menggunakan pengurus SDK sendiri; memulakan pelayan CLI yang berasingan tidak
mengkonfigurasi titik akhir aplikasi.

## Sediakan dan jalankan

Buka PowerShell dalam repositori yang telah diklon, kemudian beralih ke direktori sampel.
Jalankan perintah seterusnya dalam direktori ini supaya perintah menggunakan manifes sampel.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` memasang versi kebergantungan yang tepat dalam `package-lock.json`.
Manifes itu turut merekodkan kelulusan skrip pemasangan asli Foundry Local yang telah disemak
untuk keluaran npm terkini. Sampel ini membina pemasang NSIS dan
fail boleh laku mudah alih, jadi ia tidak memerlukan pakej pemasang Squirrel daripada electron-builder.
Fail `.npmrc` sampel ini menetapkan `legacy-peer-deps=true`, yang menghalang npm daripada memasang
pakej rakan sebaya yang tidak digunakan itu secara automatik. Jalankan perintah npm dari direktori ini
supaya npm menggunakan tetapan tersebut.

Pelancaran pertama memuat turun dan memuatkan `qwen3-0.6b` sebelum membuka tetingkap.
Proses ini mungkin mengambil masa beberapa minit. Ketersediaan katalog bergantung pada perkakasan anda
dan boleh berubah; model setempat yang disenaraikan bukan jaminan tentang sebarang dasar kitar hayat atau
penyahgunaan awan.

Pilih **Model setempat** dan **Muatkan model** untuk menukar model. Masukkan soalan dan
pilih **Hantar mesej**. Balasan dipaparkan apabila penjanaan selesai (antara muka ini
tidak menstrim token). **Perbualan baharu** mengosongkan konteks sembang semasa.
Menukar model juga memulakan perbualan baharu.

### Versi kebergantungan

Fail kunci merekodkan versi yang diuji di bawah (disemak pada 13 Disember 2026).
Electron dan OpenAI menggunakan julat caret dalam manifes, membolehkan kemas kini dalam
versi major yang sama apabila anda mengemas kini fail kunci dengan sengaja. `npm ci`
terus menggunakan versi yang diuji.

| Pakej | Versi diuji | Keluaran GA terkini yang disemak |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Keluaran GA terkini Electron 45.7.0 dan OpenAI 7.74.0 belum lagi
disahkan dengan sampel ini. Pakej pratonton tidak diperlukan. Aplikasi ini menggunakan
modul terbina dalam Node.js `crypto.randomUUID()` dan bukannya kebergantungan UUID yang berasingan.

## Cara sampel ini berfungsi

Perender ialah halaman web yang dipaparkan dalam Electron. Ia tidak boleh mengakses Node.js atau
model secara langsung. Skrip preload mendedahkan set kecil kaedah
komunikasi antara proses (IPC) supaya halaman boleh meminta pemuatan model dan sembang.

```text
08/
|-- README.md
|-- .npmrc                      Skips unused Squirrel peer packages
|-- package.json
|-- package-lock.json           Exact dependency versions and integrity hashes
|-- electron.js                 Main process, SDK manager, chat and local storage
|-- preload.js                  Restricted IPC bridge
|-- src/
|   |-- index.html              Chat form and model selector
|   |-- styles.css              System-font light/dark styling
|   `-- app.js                  Renderer events and conversation context
|-- scripts/
|   `-- smoke.cjs               Isolated Electron and native SDK startup check
`-- __tests__/
    |-- external-links.test.js  External-link policy regression tests
    `-- setup.test.js           Setup and preload contract checks
```

SDK menyelesaikan alias katalog, memuat turun dan memuatkan model yang dipilih, serta
memulakan perkhidmatan web terbenamnya. Proses utama menyerahkan `model.id` kepada klien OpenAI.
Handle model kekal dalam proses utama; hanya maklumat model yang boleh disiri
merentasi jambatan IPC.

OpenAI SDK masih menyokong `chat.completions.create()`, yang sepadan dengan
titik akhir `/v1/chat/completions` Foundry Local. Mengemas kini klien tidak memerlukan
sampel ini beralih kepada API awan. `electron-store` kini mendedahkan eksport lalai modul ES
yang diakses sebagai `.default` daripada proses utama CommonJS.

## Pembangunan dan pembungkusan

Gunakan mod pembangunan untuk membuka alat pembangun Electron. Ujian unit menggunakan pelari ujian
terbina dalam Node.js dan tidak memerlukan rangka kerja ujian yang berasingan.

```powershell
npm run dev
npm test
npm run test:smoke
```

Ujian asap membuka aplikasi sebenar dengan profil tetapan sementara,
memuatkan SDK asli, menyemak katalog dan jambatan preload, kemudian keluar. Ujian ini
tidak memuat turun model atau menjana balasan, dan tidak mengubah sembang yang disimpan
oleh anda. Ujian unit juga menghantar permintaan OpenAI SDK sebenar ke pelayan ujian setempat; semakan itu
bukan ujian inferens model. Tiada perintah lint JavaScript yang
dikonfigurasikan.

Bina pada Windows untuk sasaran Windows, menggunakan seni bina yang sama dengan
mesin tempat anda memasang kebergantungan (x64 pada x64, ARM64 pada ARM64). Langkah
pemasangan SDK menyediakan pustaka asli untuk mesin itu; jangan gunakan semula direktorinya
`node_modules` untuk seni bina lain. Ikon Electron lalai digunakan;
tiada ikon tersuai atau aset pemasang diperlukan. Arkib aplikasi Electron
(ASAR) dinyahdayakan untuk sampel ini supaya laluan pustaka asli SDK merujuk kepada
fail sebenar pada cakera.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Output pemasang tidak ditandatangani dan sampel pendidikan ini tidak mempunyai perkhidmatan
penerbitan kemas kini atau kebergantungan pengemas kini automatik. Ini bukan aplikasi
yang sedia untuk pengeluaran.

Pada Windows 11 x64, pemasangan bersih, semua 10 ujian API/unit, ujian asap Electron,
titik akhir HTTP asli, `/v1/models` binaan tidak dibungkus, serta pembungkusan NSIS
dan mudah alih berjaya. Selepas kemas kini kebergantungan alat binaan yang diterangkan
di bawah, pemasangan bersih, ujian API/unit, ujian asap, binaan tidak dibungkus,
serta pembungkusan NSIS dan mudah alih sekali lagi berjaya. Binaan tidak dibungkus
mengandungi fail yang sama seperti sebelum kemas kini. Muat turun model dan inferens
sembang, pemasangan fail boleh laku yang dijana dan operasi ARM64 belum
disahkan.

### Penggantian kebergantungan alat binaan

electron-builder 26.18.1, keluaran stabil terkini, bergantung pada versi
`tar`, `glob` dan `minimatch` yang mempunyai nasihat keselamatan diketahui. Pakej ini hanya
digunakan oleh alat binaan, bukan oleh aplikasi yang sedang berjalan. Medan `overrides` ini
dalam `package.json` mengemas kini builder kepada versi lebih baharu yang sudah digunakan oleh
versi major seterusnya electron-builder:

| Penggantian | Kesan |
| --- | --- |
| `@electron/asar` `^4.3.4` | Menggantikan `glob` 7 dengan `glob` 14.0.6 atau lebih baharu |
| `@electron/universal` `^3.0.6` | Menggunakan ASAR 4; hanya diperlukan untuk binaan universal macOS |
| `minimatch` `^11.0.8` bagi `app-builder-lib` | Menggantikan `minimatch` 10 |
| `tar` `^8.0.2` builder untuk `app-builder-lib` | Builder mengekstrak alat binaan yang dimuat turun menggunakan `tar` |

Entri `node-gyp` ini mengekalkan `node-gyp` pada `tar` 7. node-gyp 12.4.0, yang digunakan oleh
`@electron/rebuild` 4.2.1, tidak dapat memuat turun pengepala Node.js dengan `tar` 8.
node-gyp 13.2.0 menambah sokongan `tar` 8. Apabila versi itu tersedia, tambah penggantian
`node-gyp` `^13.2.0` , buang entri `tar` 7 dan naikkan julat
`engines.node` agar sepadan dengan node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Sampel ini menggunakan pustaka asli prabina, jadi pembungkusan tidak menjalankan node-gyp.

Jalankan `npm audit` untuk menyemak nasihat kebergantungan. Pada 13 Disember 2026, audit penuh
melaporkan **1 penemuan berisiko tinggi:** 1 penemuan berisiko tinggi: `tar` 7.5.24, yang hanya digunakan oleh `node-gyp`
melalui `@electron/rebuild`. `npm audit --omit=dev` melaporkan **sifar**. Jangan
jalankan `npm audit fix --force` secara membuta tuli: tindakan itu boleh mengubah rantaian alat yang telah diuji.

## Penyelesaian masalah dan penyimpanan data

Jika permulaan gagal, aplikasi memaparkan dialog ralat. Semak mesej,
ruang cakera yang tersedia, akses rangkaian untuk muat turun awal dan katalog model
yang tersedia. Anda boleh memeriksa alias yang tersedia dengan `foundry model list` jika
CLI pilihan dipasang. Jika alias lalai tidak tersedia, kemas kini nilai lalai dalam
`model` sebelum pelancaran pertama. `electron.js` Tetapan dan sejarah perbualan disimpan oleh

pakej `electron-store` dalam direktori data aplikasi bagi setiap pengguna Electron. Storan ini
tidak disulitkan **tidak disulitkan**. Menutup
aplikasi akan menyahmuat model semasa dan melupuskan pengurus SDKnya.
Jangan masukkan maklumat sensitif ke dalam sampel pendidikan ini.

Jika anda telah melancarkan versi terdahulu, menukar nilai lalai sumber tidak akan
menggantikan pilihan model yang disimpan. Apabila aplikasi ditutup, buat sandaran dan buang
fail `config.json` daripada folder `Foundry Local Chat` atau
`foundry-local-chat-windows11` dalam `%APPDATA%` untuk menetapkan semula tetapan
dan sejarah. Nama folder yang tepat bergantung pada cara Electron dilancarkan.

Penukaran awan, eksport perbualan, kesan Mica, kemas kini automatik dan
ujian hujung ke hujung tidak dilaksanakan atau dikonfigurasikan dalam sampel ini. Dasar
Keselamatan Kandungan menyekat sambungan rangkaian perender; permintaan model
dibuat hanya oleh proses utama.

## Teruskan pembelajaran

Terokai [sampel 09](../09/README.md) untuk orkestrasi berbilang ejen, atau
[sampel 10](../10/README.md) untuk penyepaduan alat. Untuk API SDK, lihat dokumentasi
[Foundry Local JavaScript SDK v2](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->