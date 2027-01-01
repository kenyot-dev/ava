# Daftar cek dan jebakan

## Sebelum mengirim storyboard
- [ ] `build.mjs` lolos, semua panel sudah dilihat satu per satu pada ukuran setengah
- [ ] bandingkan 3 panel dengan `assets/reference-images/style-1.jpg`: garis, cahaya, kekayaan latar setara
- [ ] `node tools/render.mjs --periksa-3d` menulis "tidak ada benda low poly", dan tiap benda penting sudah dilihat dari dekat (`hd-3d.md`)
- [ ] semua orang dilihat dari dekat (`characters.md`, aturan wajib): rambut seperti rambut orang (utuh, ada helainya, dua telinga kelihatan, tidak ada tempelan di kepala botak) dan tidak ada yang kembar, topi melingkari dahi dan rambut keluar di sampingnya, kaki orang duduk tidak dobel; `build.mjs` tidak menulis "Rambut kembar"
- [ ] daftar periksa di `storyboard.md`
- [ ] 3-6 shot istimewa sudah dipilih, dibandingkan dengan `assets/reference-images/special-shots.jpg`, dan muka tokohnya tetap paling terang

## Sebelum membungkus ZIP
0. **3D HD.** `node tools/render.mjs --periksa-3d` bersih. Benda baru yang ditambahkan sesudah storyboard juga dilihat dari dekat.
1. **Gerak.** Render kecil seluruh film, jalankan `motion.py`. `beku` harus kosong. Setiap `lonjakan` harus bisa dijelaskan (sentakan kamera, tulisan muncul, lampu menyala). `loop` harus sebanding dengan tetangganya.
2. **Lihat urutannya.** `sheet.py` untuk tiap adegan padat, langkah 2-3 frame: kaki tidak meluncur, tangan tetap memegang, pose tidak loncat, orang tidak saling tembus.
3. **Sambungan shot.** Lihat 4 frame sebelum dan 6 frame sesudah setiap potongan.
4. **Shot istimewa.** Lihat 8 frame berurutan dari tiap shot yang memakai `mutu`: pantulannya diam mengikuti lantai, tidak berkedip, subtitle di atasnya tetap terbaca.
5. **Suara.** Ukuran dari `mix.py`; bunyi jatuh di frame kontaknya; VO tetap terdengar jelas di bagian ramai.
6. **Subtitle.** Lihat 6-8 frame bersubtitle pada ukuran penuh: ejaan, letak, tidak menutupi muka.
7. **Paket.** `python3 tools/pack.py --uji` harus menulis "paket jalan dari folder kosong". ZIP render harus memuat `render-<nama>.yml` di akarnya (dibuat pack.py) — itu workflow render GitHub Actions, lihat `render-github.md`.

Laporkan apa adanya: apa yang dicek, apa yang belum bisa dicek di sini (misalnya kecepatan di laptop pemilik film).

## Jebakan yang pernah terjadi
| Gejala | Sebab dan obat |
|---|---|
| Awan atau orang loncat di titik loop | ada nilai yang ikut `f`, bukan `s`. Pakai `loop` di `film({...})` dan tulis shot pertama sebagai fungsi `s` |
| Kepala botak dari belakang | `hat: 'none'` tanpa `hb` |
| Tangan melayang dari setang, sekop, gelas | posisi dikira-kira. Pakai `naik()`, atau hitung titik tangan lalu tulis pose larik |
| Orang gepeng | kamera menukik lebih dari 45 derajat |
| Muka gelap | tokoh di bayangan gedung (geser `az` atau posisinya) atau `kx` terlalu kecil |
| Kulit abu-abu di malam hari | tidak ada lampu hangat di depannya: tambahkan `lampuMuka(x, z)` ke `titik` |
| Lantai basah tapi tidak memantul | kamera terlalu tinggi, `genang` terlalu kecil, atau lantainya buatan sendiri tanpa `userData.lantai` |
| Gambar pucat seperti berkabut | `mutu.sinar` atau `fogD` terlalu besar |
| Gambar kabur saat fokus berpindah | tambahkan `bl: 1` di adegannya |
| Bayangan patah di tepi | `light.bay` terlalu kecil atau `sh` jauh dari adegan |
| Semua buram | `foc` bukan di tokoh, atau `ap` terlalu besar untuk shot lebar |
| Balon atau tulisan bunyi terpotong | di luar bingkai: setengah lebar 0,21 d, setengah tinggi 0,38 d dari titik lihat |
| Tulisan bunyi tidak kelihatan | di belakang benda lain; majukan z atau naikkan |
| Render lambat sekali | nilai gerak tidak dibulatkan `q()`, atau benda baru tidak di-`gab()` |
| Badan bergetar sendiri | gerak otomatis bertabrakan dengan gerak shot: beri `na: 1` |
| Pose salah nama diam-diam jadi aneh | jalankan `build.mjs`; ia menyebut nama terdekat |
| Efek suara menutupi kata | `ruang([...])`, bukan mengecilkan seluruh efek |
| Kedip layar | jangan lebih dari 3 kilat per detik |
| `rm` dengan bintang ditolak | tulis ke folder baru, atau sebut nama folder lengkapnya |

## Masukan pemilik film yang jadi aturan tetap
- Storyboard dulu, tunggu setuju, baru animasi.
- VO tidak diubah.
- Tokoh tetap gambar datar; yang dibuat kaya adalah dunianya.
- Satu video bersubtitle. Tidak perlu versi tanpa subtitle.
- Yang dikirim: ZIP render, thumbnail, judul Shorts, caption. Render penuh dikerjakan GitHub Actions (`render-github.md`): agent cukup mengirim `<nama>-render.zip` apa adanya, workflow `render-<nama>.yml` sudah termasuk di dalam ZIP itu. Jangan render penuh di laptop/VM agent.
- Gambar harus sempat dibaca: minimal 2 detik, ada jeda setelah punchline.
- Tokoh tanpa hidung, di semua film.
- Kamera dinamis untuk cerita yang cepat; gerakan harus halus.
- Cerita di jalan dan tempat umum perlu warga di latar.
- Caption sederhana, tanpa emoji.
- Subtitle hitam-putih saja: putih bergaris hitam, tanpa kuning atau warna lain.
- Teks thumbnail pendek: maksimal 4 kata total, utuh tidak terpotong.
