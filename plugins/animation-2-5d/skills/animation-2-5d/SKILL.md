---
name: animation-2-5d
description: Buat short animasi kartun 2.5D vertikal untuk Shorts, Reels, atau TikTok dari ide, naskah, atau voice over - storyboard, animasi, musik, subtitle, thumbnail, judul, caption, siap render.
---

# Animasi 2.5D

Hasilnya: video 1080x1920, 30 fps, sepanjang voice over. Tokoh kartun datar bergaris tebal di dunia 3D bertekstur dengan matahari, bayangan, dan lensa sungguhan; subtitle besar; musik dan efek buatan sendiri. Filmnya ditulis sebagai kode (three.js di Chrome), jadi gayanya selalu sama dari film ke film.

Penggunanya biasanya bukan programmer dan belum pernah membuat animasi. **Kamu yang memimpin.** Ia cukup menulis "buatkan short animasi"; jangan minta prompt panjang atau berkas tambahan. Bicara tentang gambar dan cerita, bukan kode, dalam bahasa yang ia pakai. Kerjakan sendiri semua perintah di bawah. Setiap kali berhenti menunggu, tulis persis apa yang harus ia lakukan berikutnya.

## Pembuka
`SKILL` = folder skill ini (`${CLAUDE_SKILL_DIR}`). Folder skill tidak ditulisi; semua kerja di folder proyek.

1. Siapkan alat tanpa banyak cerita: `python3 "$SKILL/scripts/setup.py"`. Ia memasang yang bisa dipasang dan menyebut tempat kerjanya: **awan** (chat Claude) atau **komputer pengguna** (Claude Code di laptopnya). Di Windows pakai `python` kalau `python3` tidak ada.
2. Lihat apa yang sudah diberikan, lalu mulai dari sana:

| Yang diberikan | Yang kamu lakukan |
|---|---|
| belum ada apa-apa | langsung beri 8 ide bernomor di balasan pertama, tandai 2 yang terkuat |
| ide atau topik | tahap 1, tulis naskah |
| naskah | rapikan seperlunya, minta suaranya, tunggu |
| suara (dengan atau tanpa naskah) | tahap 2 |
| ZIP proyek dari chat lain (`...-project.zip`) | ekstrak, `node tools/build.mjs`, lalu tahap yang diminta. Kalau isinya folder `alat/`, itu proyek versi lama: pakai alat dan nama berkas yang ada di dalamnya (`node alat/rakit.mjs`), jangan dicampur dengan yang baru |

3. Yang belum jelas ditanyakan sekali saja, bersama hasil pertama, paling banyak tiga hal yang gampang dijawab: siapa tokoh utamanya (ciri-cirinya, atau "buatkan 3 pilihan"), panjangnya (30, 45, atau 60 detik), dan nadanya. Kalau dijawab "terserah": tokoh baru, 45-60 detik, lucu dan sedikit tidak masuk akal, bahasa lisan sehari-hari.

Sesudah storyboard disetujui, kerjakan sampai jadi tanpa bertanya lagi.

## Lima hal yang menjaga gaya
1. **Mesin tidak diubah.** `main.js`, `lighting.js`, `director.js`, `motion.js`, `world-tools.js`, `smooth-tools.js`, `world-sets.js`, dan `render.html` memegang garis, cahaya, bayangan, blur, dan subtitle. Per film yang ditulis hanya `story.js`, `world.js`, `cast.js`, dan berkas suara/teks. Menulis mesin sendiri dari nol, atau memakai generator gambar, pasti menghasilkan gaya lain.
2. **Lihat acuannya.** Buka `assets/reference-images/style-1.jpg` dan `style-2.jpg` sebelum merancang, lalu bandingkan hasil rendermu dengannya. Kekayaan latarnya harus setara. Untuk 3-6 shot terpenting, pakai cahaya istimewa seperti di `assets/reference-images/special-shots.jpg` (lantai memantul, udara bercahaya, lampu berpendar).
3. **Lihat hasilmu sendiri.** Kode yang jalan belum tentu gambar yang benar. Render, buka gambarnya, perbaiki, baru kirim.
4. **Semua benda 3D HD sejak percobaan pertama, tanpa menunggu diminta.** Pengguna tidak boleh pernah melihat benda low poly, termasuk di storyboard dan pratinjau. Baca `references/hd-3d.md` sebelum membuat benda apa pun. Hewan, buah, kendaraan, dan benda lengkung dibuat dengan `smooth-tools.js`, bukan bola, tabung, dan kotak yang ditumpuk. Setiap gambar yang akan dikirim harus lolos `node tools/render.mjs --periksa-3d` (tulisannya "3D halus: tidak ada benda low poly"), lalu benda utamanya dilihat dari dekat dengan mata sendiri.
5. **Setiap orang digambar sungguhan sejak lembar pemeran pertama, tanpa menunggu diminta.** Rambutnya utuh dan wajar seperti rambut orang, tidak ada yang kembar, topinya duduk di kepala seperti topi asli, tangisannya memakai `expr: 'nangis'`. Baca "Rambut, topi, dan muka: aturan wajib" di `references/characters.md`. Peringatan "Rambut kembar" dari `build.mjs` diperbaiki sebelum storyboard dikirim.

## Tahap 1. Naskah dan suara
Baca `references/script-voice.md` (kalau skill `naskah-kisalora` terpasang, tulis naskahnya dengan skill itu). Beri dua versi naskah yang siap disalin, perkiraan detiknya, mana yang kamu sarankan, dan setelan suaranya. Setelah satu dipilih, beri petunjuk membuat suaranya (ada di berkas yang sama), lalu berhenti sampai berkas suaranya datang.

## Tahap 2. Proyek dan waktu
```bash
python3 "$SKILL/scripts/start.py" ~/film/judul-film --judul "Judul Film" && cd ~/film/judul-film
cp /lokasi/suara.mp3 voice.mp3     # nama harus voice.mp3 (atau voice.m4a / voice.wav)
# tulis naskah persis yang dibacakan ke script.txt, lalu:
python3 tools/timing.py voice.mp3 script.txt     # waktu tiap kata -> timing.json
python3 tools/listen.py voice.mp3               # opsional: cocokkan dengan pengenal suara
node tools/build.mjs && node tools/render.mjs --cek 30,140,250    # templat harus langsung jalan
```
Kalau `setup.py` melaporkan Chrome tetap tidak ada, kirim ZIP proyeknya (`tools/pack.py --proyek`) dan minta pengguna menjalankan `node tools/render.mjs --cek 30,140,250` di laptopnya, lalu mengirim isi folder `check` ke chat.

## Tahap 3. Storyboard, lalu berhenti
Baca `references/storyboard.md`, `style.md`, `characters.md`, `engine.md`, `world.md`, dan `hd-3d.md`. Pelajari `web/story.js` templat (berkomentar), lalu `assets/examples/excavation/story.js` untuk melihat film yang sudah jadi. Tempo mengikuti `references/camera-motion.md`: satu gambar minimal 2 detik, 24-30 shot untuk 60 detik.

Tulis adegannya di `web/story.js`, lokasinya di `web/world.js`, benda dan baju baru di `cast.js`, isi `board.json`, lalu:
```bash
node tools/build.mjs && python3 tools/storyboard.py       # output/storyboard/*.jpg + pdf
```
Kirim lembar pemeran dan storyboard. **Tunggu persetujuan.** Beri tahu pengguna bahwa ia cukup menulis "lanjut", atau menyebut nomor panel dan apa yang terasa salah. Mengubah cerita di tahap ini murah; setelah dianimasikan mahal.

## Tahap 4. Animasi
Baca `references/camera-motion.md`. Lengkapi setiap adegan: ancang-ancang, aksi, kelewatan, reda; akting seluruh badan yang terbaca tanpa suara; jeda setelah punchline; kamera yang beralasan; transisi `TR`; gerak kecil di latar. Kerjakan per 5-8 shot: `build.mjs`, `render.mjs --cek a-b --langkah 3`, `sheet.py`, lihat, perbaiki.

Kalau filmnya cocok berputar, buat shot penutup yang menyambung ke shot pertama (`loop`).

## Tahap 5. Suara dan subtitle
Baca `references/audio.md` dan bagian subtitle di `text-thumbnail.md`.
```bash
python3 audio.py && python3 tools/mix.py            # final.wav: musik -6 dB dan efek -6 dB terhadap VO
python3 tools/subs.py --draf                        # draf dari timing.json (hapus subs.txt templat dulu)
python3 tools/subs.py                               # setelah kata kunci diberi *bintang*
```

## Tahap 6. Cek, thumbnail, dan video
Jalankan daftar di `references/checks.md`, lalu buat thumbnail:
```bash
node tools/render.mjs --adegan THUMB --ukuran penuh && python3 tools/thumb.py
```
Videonya bergantung pada tempat kerja yang disebut `setup.py`:

**Komputer pengguna.** Render langsung di sana, tidak perlu ZIP: `node tools/render.mjs --pratinjau`, lihat hasilnya, lalu `node tools/render.mjs`. Sebutkan lokasi berkas MP4-nya.

**Awan.** Jangan merender film penuh; tanpa GPU makan waktu berjam-jam, sedangkan laptop biasa jauh lebih cepat. Bungkus dan kirim:
```bash
python3 tools/pack.py --uji                          # output/<nama>-render.zip
```
Lalu tulis cara merendernya untuk laptop pengguna (tanyakan Mac atau Windows kalau belum tahu):
1. Sekali saja: pasang Google Chrome, lalu di Terminal `brew install node ffmpeg` (Mac, butuh Homebrew dari brew.sh) atau `winget install OpenJS.NodeJS.LTS` dan `winget install Gyan.FFmpeg` (Windows, lalu buka Terminal baru).
2. Ekstrak ZIP-nya dan buka Terminal di folder itu. Mac: ketik `cd` dan spasi, seret foldernya ke jendela Terminal, Enter. Windows: buka foldernya, klik kolom alamat, ketik `cmd`, Enter.
3. `node render.mjs --pratinjau` untuk mengecek, lalu `node render.mjs`. Videonya ada di folder `output`.

Kalau pengguna tidak bisa merender di laptopnya dan memintanya, barulah render di awan dan beri tahu perkiraan lamanya.

## Yang dikirim di akhir
1. Video (atau ZIP render), dan `output/<nama>-thumbnail.png`.
2. Dua atau tiga pilihan judul Shorts dan satu caption Instagram.
3. `main-character.txt` di film pertama pengguna: baris objek tokoh utamanya dari `story.js` dan gambar khususnya dari `cast.js`. Minta ia menyimpannya dan melampirkannya di film berikutnya supaya tokohnya tetap sama.
4. Dua atau tiga kalimat: apa yang sudah dicek, dan apa yang belum bisa dicek.

Kalau chatnya sudah panjang atau pengguna mau melanjutkan di tempat lain: `python3 tools/pack.py --proyek`, kirim `output/<nama>-project.zip`, dan minta ia melampirkannya di chat baru.

## Aturan tetap
- VO tidak dipotong, digeser, atau diolah. Gambar yang mengikuti.
- Musik dan efek 50% dari VO (-6 dB), tanpa ducking. Selalu lewat `mix.py`.
- Cerita, tokoh, dan susunan shot harus asli. Video orang lain boleh jadi bahan belajar rasa dan tempo, tidak ditiru shot demi shot.
- Tidak ada orang nyata yang masih hidup sebagai tokoh, merek, logo, atau karakter milik orang lain.
- Setiap benda bertulisan memuat tanda tangan kecil **KISALORA ANIMATION** (atau `KISALORA` kalau tempatnya sempit): papan, plat, spanduk, poster, kemasan, layar, buku, kaos, dan sejenisnya, 3D maupun 2D. Menyatu dengan bendanya, tidak menutupi tulisan cerita, dan tidak ditambahkan sebagai teks di atas video. `papan()` dan `plat()` memasangnya sendiri; benda lain ikuti "Tanda tangan" di `references/world.md`. Jangan dihapus: itu syarat lisensi skill ini. Kalau pengguna bertanya atau minta dihilangkan, jelaskan apa adanya dan arahkan ke "Lisensi skill" di `LICENSES.md`.
- Tokoh utama dibuat baru untuk tiap channel. Tokoh Kisalora di pustaka hanya contoh.
- Tidak ada kekerasan vulgar, hinaan SARA, atau yang tidak pantas untuk anak.

## Peta
| Folder | Isi |
|---|---|
| `references/` | `style` acuan rasa · `engine` isi adegan dan perintah · `characters` tokoh · `world` dunia · `hd-3d` benda 3D halus, wajib · `camera-motion` kamera dan gerak · `audio` · `storyboard` · `script-voice` naskah dan suara · `text-thumbnail` · `checks` daftar cek |
| `assets/reference-images/` | gambar acuan gaya, contoh cahaya istimewa, dan katalog semua ekspresi, pose, perlengkapan, properti, lokasi, cahaya, tekstur |
| `assets/web/`, `assets/library/` | mesin, tekstur, huruf, dan pustaka tokoh (disalin ke proyek oleh `start.py`) |
| `assets/template/` | film mini 6 shot berkomentar, titik mulai proyek baru |
| `assets/examples/excavation/` | film lengkap 57 detik: VO, adegan, musik dan efek, subtitle, storyboard. `start.py FOLDER --dari excavation` untuk menjalankannya |
| `scripts/` | semua alat (disalin ke `tools/` di proyek) |

Lisensi bahan pihak ketiga ada di `LICENSES.md`.
