# Sampel Chat Windows 11 - Foundry Local

Sampel Electron ini menyediakan antarmuka chat desktop sederhana untuk model yang berjalan
di komputer Anda. Electron menggabungkan antarmuka web dengan aplikasi desktop.
Mulailah di sini untuk menjelajahi pemuatan model, permintaan chat, dan jembatan terbatas
antara antarmuka dan proses aplikasi utama.

Sampel ini menggunakan Foundry Local JavaScript SDK **2.5.0**. Sampel ini memulai
layanan HTTP lokal opsional SDK dan mengirim permintaan yang kompatibel dengan OpenAI menggunakan **model yang telah ditetapkan
ID**, bukan alias katalog. Sampel ini tidak menggunakan model cloud atau memerlukan kunci cloud.

## Prasyarat

Gunakan Windows 11 pada perangkat keras x64 atau ARM64, dengan RAM minimal 8 GB dan ruang penyimpanan kosong 10 GB
lebih besar. Model yang lebih besar memerlukan lebih banyak memori. Akses internet diperlukan untuk menginstal
dependensi dan mengunduh model; balasan dibuat secara lokal.

Instal [Node.js 26 LTS](https://nodejs.org/en/download) dengan npm **11.21.3 atau yang lebih baru**,
dan Git. Node.js 26.15.0 dan npm 11.21.3 digunakan untuk pemeriksaan di bawah ini. Paket
mendukung Node.js 22.12 atau yang lebih baru, tetapi gunakan rilis LTS yang masih didukung, bukan rilis
yang sudah mencapai akhir masa pakainya. Electron merupakan dependensi proyek, jadi Anda tidak memerlukan instalasi
Electron global.

Untuk pemeriksaan katalog baris perintah opsional, instal Foundry Local **2.5.0**
dengan mengikuti petunjuk di [Foundry Local](https://foundrylocal.ai).
Aplikasi ini menggunakan pengelola SDK-nya sendiri; memulai server CLI terpisah tidak
mengonfigurasi endpoint aplikasi.

## Siapkan dan jalankan

Buka PowerShell di repositori yang telah Anda klon, lalu pindah ke direktori sampel.
Jalankan perintah berikutnya di direktori ini agar menggunakan manifes sampel.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` menginstal versi dependensi yang persis tercantum di `package-lock.json`. Manifes
juga mencatat persetujuan skrip instalasi native Foundry Local yang telah ditinjau
untuk rilis npm terbaru. Sampel ini membuat installer NSIS dan
file executable portabel, sehingga tidak memerlukan paket installer Squirrel dari electron-builder.
Sampel `.npmrc` menetapkan `legacy-peer-deps=true`, yang mencegah npm menginstal
paket peer yang tidak digunakan tersebut secara otomatis. Jalankan perintah npm dari direktori ini
agar npm menggunakan pengaturan tersebut.

Peluncuran pertama mengunduh dan memuat `qwen3-0.6b` sebelum membuka jendela.
Proses ini dapat memakan waktu beberapa menit. Ketersediaan katalog bergantung pada perangkat keras Anda
dan dapat berubah; model lokal yang tercantum bukan jaminan mengenai kebijakan siklus hidup
atau penghentian apa pun untuk layanan cloud.

Pilih **Model lokal** dan **Muat model** untuk mengganti model. Masukkan pertanyaan, lalu
pilih **Kirim pesan**. Balasan muncul setelah proses pembuatan selesai (antarmuka ini
tidak mengalirkan token). **Percakapan baru** menghapus konteks chat saat ini.
Mengganti model juga memulai percakapan baru.

### Versi dependensi

Lockfile mencatat versi yang telah diuji berikut ini (diperiksa pada 13 Desember 2026).
Electron dan OpenAI menggunakan rentang caret di manifes, sehingga pembaruan dalam
versi mayor yang sama dimungkinkan saat Anda sengaja memperbarui lockfile. `npm ci`
tetap menggunakan versi yang telah diuji.

| Paket | Versi yang diuji | Rilis GA terbaru yang diperiksa |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Rilis GA terbaru Electron 45.7.0 dan OpenAI 7.74.0 belum
divalidasi dengan sampel ini. Tidak diperlukan paket pratinjau. Aplikasi menggunakan
bawaan Node.js `crypto.randomUUID()` alih-alih dependensi UUID terpisah.

## Cara kerja sampel ini

Renderer adalah halaman web yang ditampilkan di dalam Electron. Renderer tidak dapat mengakses Node.js atau
model secara langsung. Skrip preload mengekspos sekumpulan kecil metode
komunikasi antarproses (IPC) agar halaman dapat meminta pemuatan model dan chat.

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

SDK menetapkan alias katalog, mengunduh dan memuat model yang dipilih, lalu
memulai layanan web yang disematkan. Proses utama meneruskan `model.id` ke klien OpenAI
Model tetap berada di proses utama; hanya informasi model yang dapat diserialisasi
yang melintasi jembatan IPC.

OpenAI SDK masih mendukung `chat.completions.create()`, yang cocok dengan endpoint
Foundry Local `/v1/chat/completions` . Memperbarui klien tidak mengharuskan
sampel ini beralih ke API cloud. `electron-store` kini mengekspos ekspor default
modul ES, yang diakses sebagai `.default` dari proses utama CommonJS.

## Pengembangan dan pemaketan

Gunakan mode pengembangan untuk membuka alat pengembang Electron. Pengujian unit menggunakan
test runner bawaan Node.js dan tidak memerlukan kerangka kerja pengujian terpisah.

```powershell
npm run dev
npm test
npm run test:smoke
```

Uji asap membuka aplikasi sebenarnya dengan profil pengaturan sementara,
memuat SDK native, memeriksa katalog dan jembatan preload, lalu keluar. Uji ini
tidak mengunduh model atau membuat balasan, dan tidak mengubah chat tersimpan Anda
Pengujian unit juga mengirim permintaan OpenAI SDK sungguhan ke server pengujian lokal; pemeriksaan
tersebut bukan pengujian inferensi model. Tidak ada perintah lint
JavaScript yang dikonfigurasi.

Lakukan build di Windows untuk target Windows, dengan arsitektur yang sama seperti
mesin tempat Anda menginstal dependensi (x64 pada x64, ARM64 pada ARM64). Langkah
instalasi SDK menyiapkan pustaka native untuk mesin tersebut; jangan gunakan kembali
`node_modules` direktorinya
untuk arsitektur yang berbeda. Ikon Electron default digunakan;
(ASAR) arsip aplikasi Electron dinonaktifkan untuk sampel ini agar jalur pustaka native SDK menunjuk ke
file sebenarnya di disk.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Hasil installer tidak ditandatangani dan sampel edukasi ini tidak memiliki layanan
publikasi pembaruan atau dependensi updater otomatis. Ini bukan aplikasi
yang siap digunakan dalam produksi.

Pada Windows 11 x64, instalasi bersih, seluruh 10 pengujian unit/API, uji asap Electron,
endpoint HTTP native, `/v1/models` build yang tidak dipaketkan, serta pemaketan NSIS
dan portabel berhasil. Setelah pembaruan dependensi alat build yang dijelaskan
di bawah, instalasi bersih, pengujian unit/API, uji asap, build yang tidak dipaketkan,
serta pemaketan NSIS dan portabel kembali berhasil. Build yang tidak dipaketkan
berisi file yang sama seperti sebelum pembaruan. Pengunduhan model dan inferensi
chat, instalasi executable yang dihasilkan, serta operasi ARM64 belum
divalidasi.

### Penggantian dependensi alat build

electron-builder 26.18.1, rilis stabil terbaru, bergantung pada versi
`tar`, `glob` dan `minimatch` yang memiliki advisori keamanan yang diketahui. Paket-paket ini hanya
digunakan oleh alat build, bukan oleh aplikasi yang sedang berjalan. Kolom `overrides` field
di `package.json` memperbarui builder ke versi lebih baru yang telah digunakan oleh
versi mayor berikutnya dari electron-builder:

| Penggantian | Dampak |
| --- | --- |
| `@electron/asar` `^4.3.4` | Mengganti `glob` 7 dengan `glob` 14.0.6 atau yang lebih baru |
| `@electron/universal` `^3.0.6` | Menggunakan ASAR 4; hanya diperlukan untuk build universal macOS |
| `minimatch` `^11.0.8` untuk `app-builder-lib` | Mengganti `minimatch` 10 |
| `tar` `^8.0.2` milik builder untuk `app-builder-lib` | Builder mengekstrak alat build yang diunduh menggunakan `tar` |

Entri `node-gyp` mempertahankan `node-gyp` pada `tar` 7. node-gyp 12.4.0, yang digunakan oleh
`@electron/rebuild` 4.2.1, tidak dapat mengunduh header Node.js dengan `tar` 8.
node-gyp 13.2.0 menambahkan dukungan `tar` 8. Setelah versi tersebut tersedia, tambahkan
`node-gyp` `^13.2.0` penggantian, hapus entri `tar` 7, dan naikkan rentang
`engines.node` agar sesuai dengan node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Sampel ini menggunakan pustaka native yang telah dibangun sebelumnya, sehingga pemaketan tidak menjalankan node-gyp.

Jalankan `npm audit` untuk memeriksa advisori dependensi. Pada 13 Desember 2026, audit lengkap
melaporkan **1 temuan tingkat tinggi:** 1 temuan: `tar` 7.5.24, yang hanya digunakan oleh `node-gyp`
melalui `@electron/rebuild`. `npm audit --omit=dev` melaporkan **nol**. Jangan
menjalankan `npm audit fix --force` secara membabi buta: tindakan ini dapat mengubah toolchain yang telah diuji.

## Pemecahan masalah dan penyimpanan data

Jika aplikasi gagal dimulai, aplikasi akan menampilkan dialog kesalahan. Periksa pesan,
ruang disk yang tersedia, akses jaringan untuk pengunduhan awal, dan katalog
model. Anda dapat memeriksa alias yang tersedia dengan `foundry model list` jika
CLI opsional telah diinstal. Jika alias default tidak tersedia, perbarui nilai default
`model` di `electron.js` sebelum peluncuran pertama.

Pengaturan dan riwayat percakapan disimpan oleh `electron-store` di direktori data aplikasi per pengguna Electron.
Penyimpanan ini **tidak dienkripsi**. Menutup
aplikasi akan membongkar model saat ini dan membuang pengelola SDK-nya.
Jangan masukkan informasi sensitif ke dalam sampel edukasi ini.

Jika Anda sudah pernah meluncurkan versi yang lebih lama, mengubah nilai default di sumber tidak akan
mengganti pilihan model yang tersimpan. Saat aplikasi ditutup, cadangkan lalu hapus
direktori `config.json` dari `Foundry Local Chat` atau
`foundry-local-chat-windows11` folder di bawah `%APPDATA%` untuk mengatur ulang pengaturan
dan riwayat. Nama folder yang tepat bergantung pada cara Electron diluncurkan.

Peralihan ke cloud, ekspor percakapan, efek Mica, pembaruan otomatis, dan
pengujian menyeluruh tidak diimplementasikan atau dikonfigurasi oleh sampel ini. Kebijakan
Keamanan Konten memblokir koneksi jaringan renderer; permintaan model
hanya dilakukan oleh proses utama.

## Pelajari lebih lanjut

Jelajahi [sampel 09](../09/README.md) untuk orkestrasi multiagen, atau
[sampel 10](../10/README.md) untuk integrasi alat. Untuk API SDK, lihat dokumentasi
[Foundry Local JavaScript SDK v2](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->