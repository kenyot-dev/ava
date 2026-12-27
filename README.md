# Animasi 2.5D

Skill Claude untuk membuat short kartun 2.5D untuk Shorts, Reels, dan TikTok. Kamu memberi ide dan suara. Claude mengerjakan naskah, storyboard, animasi, musik, efek suara, subtitle, thumbnail, judul, dan caption.

![Enam potongan gambar dari film contoh dan set kampung](gambar/cover.jpg)

![Jalan basah saat matahari terbenam, hujan, malam di kota, dan malam di kampung](gambar/special-shots.jpg)

[Tonton contoh hasilnya](contoh/sample-result.mp4) · [Lihat storyboard-nya](contoh/storyboard.pdf) · [Lihat thumbnail-nya](contoh/thumbnail.jpg)

## Pasang, cukup sekali

**Claude di web atau aplikasi desktop**

1. Buka [claude.ai/plugins](https://claude.ai/plugins), lalu pilih **Add › Add marketplace**.
2. Tempel link ini:

   ```
   https://github.com/fxrnands/kisalora-animation
   ```

3. Pilih **animasi-2-5d** yang muncul, lalu tambahkan.

Selesai. Skill-nya ada di semua chat-mu, termasuk di HP. Kalau Claude bilang tidak bisa menjalankan kode, nyalakan **Code execution and file creation** di Settings › Capabilities.

**Claude Code**

```
/plugin install animasi-2-5d --marketplace fxrnands/kisalora-animation
```

**Mau coba tanpa memasang?** Kirim ini di chat Claude:

```
Pakai skill di https://github.com/fxrnands/kisalora-animation lalu bantu aku membuat short animasi.
```

## Memperbarui

Kalau ada perbaikan baru di repo ini, ambil versi terbarunya:

- **Claude di web atau aplikasi desktop:** di halaman Plugins, buka marketplace `kisalora`, lalu pilih **Check for updates**. Nyalakan **Sync automatically** supaya berikutnya otomatis.
- **Claude Code:** `/plugin marketplace update kisalora`

Setelah itu mulai chat baru. Proyek film yang sudah jalan tetap memakai versi lamanya.

## Pakai

Buka chat baru, lalu tulis:

```
Buatkan short animasi 2.5D
```

Claude memandu dari situ. Kamu cukup menjawab.

| Tahap | Kamu | Claude |
|---|---|---|
| 1. Ide | pilih satu nomor, atau bawa idemu sendiri | 8 ide dengan gambar puncaknya |
| 2. Naskah | pilih versi, lalu buat suaranya di ElevenLabs atau rekam sendiri | dua versi naskah dan petunjuk membuat suaranya |
| 3. Storyboard | tulis "lanjut", atau sebut nomor panel yang terasa salah | lembar tokoh dan storyboard yang mengikuti suaramu |
| 4. Animasi | tunggu | gerak, kamera, musik, efek suara, subtitle |
| 5. Selesai | render di laptop, lalu unggah | ZIP siap render, thumbnail, judul, caption |

![Contoh storyboard](gambar/storyboard.jpg)

Di film pertama, Claude juga mengirim `main-character.txt`. Simpan, lalu lampirkan di film berikutnya supaya tokohnya tetap sama.

## Render di laptop

Chat Claude tidak punya kartu grafis, jadi videonya dirender di laptopmu. Kalau kamu memakai Claude Code, bagian ini dikerjakan Claude sendiri.

Sekali saja, pasang [Google Chrome](https://www.google.com/chrome/), lalu jalankan di Terminal:

```
Mac       brew install node ffmpeg
Windows   winget install OpenJS.NodeJS.LTS
          winget install Gyan.FFmpeg
```

Di Mac, `brew` tersedia setelah memasang [Homebrew](https://brew.sh). Di Windows, buka Terminal baru setelah selesai.

Setiap film, ekstrak ZIP dari Claude, buka Terminal di foldernya, lalu jalankan:

```
node render.mjs
```

Videonya muncul di folder `output`.

## Catatan

- Skill ini gratis dipakai untuk membuat videomu sendiri, termasuk yang menghasilkan uang, dengan syarat di [LICENSE](LICENSE). Buat tokohmu sendiri juga: tokoh dan film contoh di sini milik channel Kisalora.
- Papan, plat, dan benda bertulisan di dalam film memuat tulisan kecil "KISALORA ANIMATION" sebagai tanda pembuat skill ini. Tanda itu tidak boleh dihapus atau ditutupi, dan skill ini tidak boleh dijual atau dibagikan ulang tanpa izin.
- Satu film memakai banyak jatah pemakaian Claude. Pakai paket berbayar dan model yang paling kuat di akunmu.
- Lantai yang memantul, udara bercahaya, dan lampu malam dipakai di beberapa shot penting saja. Bagian itu dirender kira-kira dua kali lebih lama.
- Untuk mengambil versi terbaru, buka marketplace-nya di claude.ai/plugins dan pilih **Check for updates**.
- Lisensi mesin 3D dan huruf ada di [LICENSES.txt](LICENSES.txt).

<details>
<summary>Untuk asisten AI yang membaca repo ini</summary>

Skill-nya ada di `plugins/animation-2-5d/skills/animation-2-5d/SKILL.md`. Kalau pengguna minta memakai repo ini tanpa memasangnya, clone repo ini, baca berkas itu, lalu ikuti mulai dari bagian Pembuka dengan `SKILL` = folder tempat berkas itu berada.

</details>
