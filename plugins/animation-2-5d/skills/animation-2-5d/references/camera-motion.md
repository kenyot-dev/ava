# Kamera dan gerak: resep yang sudah terbukti

Isi: [Tempo](#tempo) · [Alat waktu](#alat-waktu) · [Enam alat gerak wajib](#enam-alat-gerak-wajib) · [Resep kamera](#resep-kamera) · [Resep tokoh](#resep-tokoh) · [Kerumunan](#kerumunan) · [Kendaraan](#kendaraan) · [Waktu berlalu](#waktu-berlalu) · [Pola tiga puluh shot](#pola-shot-yang-bisa-ditiru)

Semua contoh memakai `s` = detik film. Lihat bentuk utuhnya di `web/story.js` templat (berkomentar) dan `assets/examples/excavation/story.js` (35 shot). Potongan di film contoh itu lebih rapat daripada aturan tempo di bawah: tiru cara menulis kodenya, bukan jumlah shotnya.

## Tempo
- Satu kalimat, satu gambar, minimal 2 detik. Film 60 detik = 24-30 shot, 45 detik = 18-22. Momen lucu yang perlu dibaca 2,5-3,5 detik.
- Deret cepat (0,6-1 detik per gambar) boleh sekali per film, paling banyak 4 gambar, dan ada alasannya: panik, daftar kejadian, waktu berlari.
- Kalau satu gambar terlalu lama, jangan dipotong. Tambah kejadian di dalamnya: ada yang masuk, tokohnya bereaksi, kamera maju.
- Frame pertama = satu benda atau satu muka yang besar dan sudah bergerak. Bukan kota dari atas, bukan kerumunan kecil. Harus dimengerti tanpa suara.
- Setelah punchline, tahan 0,7-1 detik tanpa potongan. Hanya reaksi kecil: kedip, melongo, sandal jatuh.
- Reaksi visual jatuh 0-3 frame SEBELUM katanya. Tulis waktu kata di variabel `t`, lalu gantungkan semuanya di situ.
- Setiap gerakan: ancang-ancang 3-6 frame, aksi cepat 3-6 frame, kelewatan sedikit, reda 6-12 frame.
- Sesudah gerakan heboh, beri napas 8-15 frame. Semua heboh terus-menerus sama saja dengan tidak ada yang heboh.
- Keras-pelan bergantian: shot terkunci yang sepi membuat klakson berikutnya terasa.

## Alat waktu
| Alat | Hasil |
|---|---|
| `E(s, a, b)` | 0 -> 1 halus antara detik a dan b |
| `ramp(s, a, b)` | 0 -> 1 lurus. `M.easeOut(ramp(...))` mengerem |
| `kv(s, [[d, nilai, cara], ...])` | nilai per kunci waktu |
| `K(s, [[d, cam(...), cara], ...])` | kamera per kunci waktu |
| `pop(s, t)` | muncul memantul (tangan, menoleh, balon) |
| `dip(s, t)` | jongkok sebentar lalu kembali (kaget, mendarat) |
| `ring(s, t, kali per detik, reda)` | sisa ayunan (kepala, es teh, pintu) |
| `kick(s, t, besar)` | getar (kamera, benda dipukul) |
| `idleMotion(s, seed, besar)` | tokoh diam tetap hidup: napas, tumpuan, menoleh |
| `cameraOrbit(s, {...})` | kamera memutar mengelilingi pusat, selalu menatap |
| `reactionBeat(s, t, {...})` | reaksi tiga tahap: membeku, menyentak, reda |
| `shotVariation(i, { pusat })` | resep sudut/ukuran bergiliran, anti shot kembar |
| `cameraShake(s, t, besar)` | getaran hentakan berlapis untuk `shake:` |
| `cameraDrone(s, {...})` | kamera melayang maju + menyamping (tracking shot) |
| `cameraTruck` / `cameraDolly` / `cameraDiagonalTracking` / `cameraCrane` | empat nama geraknya: menyamping saja / maju saja / diagonal / naik-mundur |

Cara: `io` halus dua ujung, `halus`, `lin`, `out` mengerem, `in`, `snap` (menyentak dan kelewatan sedikit).

## Enam alat gerak wajib
Enam ini yang membedakan film hidup dari slideshow. Semuanya fungsi murni dari `s` di `director.js`, diimpor di `story.js` seperti alat lain.

**1. Idle motion** — tidak ada tokoh yang diam membeku. Setiap orang yang berdiri menunggu memakai `...idleMotion(s, seed)` (seed beda per orang). Tokoh latar dan kerumunan juga, besar 0,7. Diam total (`besar: 0` / `na: 1`) hanya untuk lelucon membeku, dan itu pun maksimal satu shot.
```js
m({ ...W1, expr: 'santai', ...idleMotion(s, 3) }, [2.5, 0.12, -13.4])
```

**2. Camera orbit** — minimal dua shot per film kamera memutar mengelilingi tokoh/benda penting (pengungkapan, momen sombong, kerumunan, benda yang ditakuti). 20-35 derajat dalam 2-3,5 detik, boleh sambil mendekat (`jarakKe`) atau menanjak (`tinggiKe`). Di atas 45 derajat kartu tokoh terlihat datar: beri `ikut: 1` di pose `rig()` atau potong shot.
```js
cam: cameraOrbit(s, { pusat: [0.6, 0, -6], jarak: 4.5, jarakKe: 3.4, tinggi: 1.2, dari: -20, ke: 16, mulai: a, selesai: b })
```

**3. Reaction beat** — setiap punchline dan kabar mengejutkan dijawab badan, bukan cuma ganti ekspresi. `reactionBeat` memberi tiga tahapnya: membeku 0,18 detik, menyentak, reda berayun. Tokoh utama minimal tiga reaction beat per film; orang di sekitarnya menyusul 0,1-0,2 detik kemudian dengan `besar` lebih kecil. Sesudahnya tahan 0,7-1 detik tanpa potongan.
```js
m({ ...KAMU, ...reactionBeat(s, t, { sebelum: 'santai', sesudah: 'kaget', arah: -1 }) }, p)
```

**4. Shot variation** — dua shot berurutan tidak pernah sama ukuran DAN sudutnya. Gilirannya: dekat, lebar, rendah, sedang, tinggi, samping, belakang, atas. Pakai `shotVariation(nomor, { pusat })` sebagai titik awal lalu geser seperlunya, atau tulis sendiri mengikuti giliran itu. Di storyboard, kolom kamera tiap panel menyebut nama variasinya; panel bersebelahan yang namanya sama harus diubah salah satu.
```js
const v = shotVariation(4, { pusat: [0.6, 0, -6] });  // v.nama = 'tinggi', v.cam siap pakai / digeser
```

**5. Camera shake** — hanya di hentakan nyata: benda jatuh, pintu dibanting, crash zoom, tanah bergetar, ledakan. Jatuh tepat di frame kontak bunyinya. Besar 0,006 kecil, 0,012 sedang, 0,02 besar; jangan di atas 0,025. Shake di semua shot = tidak ada yang terasa menghentak.
```js
shake: cameraShake(s, t, 0.012)   // dua hentakan: tambahkan cameraShake kedua di t2
```

**6. Camera drone (tracking shot)** — kamera melayang berpindah tempat: maju sambil bergeser ke samping, seperti drone. Istilahnya: geser menyamping saja = *truck*, maju saja = *dolly/push-in*, gabungannya *diagonal tracking*, naik sambil mundur = *crane/reveal*. Beda dengan pan: pan kamera diam dan memutar, drone badannya berpindah sehingga latar bergerak berlapis (parallax) — itu yang terasa mahal. Minimal satu shot drone per film, 2,5-4 detik, geser 2-4 m, dan wajib ada benda depan (pohon, tiang, warga, gerobak) yang dilewati kamera. Cocok untuk pembuka, mengikuti tokoh berjalan, dan mengungkap lokasi.
```js
cam: cameraDrone(s, { dari: [-1.5, 1.6, 1.5], ke: [1.8, 2.2, -2.5], lihat: [0.6, 1.1, -6], mulai: a, selesai: b })
```
Empat namanya, tulis yang sesuai di storyboard dan kode supaya maksudnya langsung terbaca:
- **Truck** — geser menyamping saja: `cameraTruck(s, { dari: [-2, 1.4, 0], ke: [2, 1.4, 0], lihat, mulai, selesai })`. Buat mengungkap barisan orang/benda atau mengikuti tokoh menyusuri jalan.
- **Dolly / push-in** — maju saja mendekati tokoh: `cameraDolly(...)` dengan `ke` lebih dekat ke `lihat`. Mundur menjauh = dolly out/pull-back. Buat kata kunci dan momen menyadari sesuatu.
- **Diagonal tracking** — maju + menyamping melayang kayak drone: `cameraDiagonalTracking(...)` (sama dengan `cameraDrone`). Yang paling terasa mahal, parallax-nya paling kuat.
- **Crane / reveal** — naik sambil mundur mengungkap lokasi: `cameraCrane(...)` dengan `ke` lebih tinggi dan lebih jauh. Buat membuka skala tempat sesudah shot dekat.

## Resep kamera
```js
// 1. Menyentak dekat di kata kunci (crash zoom). Gerak pelan dulu, lalu 5 frame menyentak, lalu merayap
cam: K(s, [[a, cam(jauh, muka, 40, -2)], [t - 0.06, cam(sedikitMaju, muka, 40, -3), 'halus'], [t + 0.12, cam(dekat, muka, 39, 2), 'snap'], [b, cam(dekatLagi, muka, 39, 0), 'lin']]), shake: kick(s, t, 0.012)
// 2. Disentak ke shot berikutnya: cukup tulis di TR: '2A': ['W', -1, 0]
// 3. Menembus maju: TR: '3B': ['Z']
// 4. Mengungkap dari muka ke udara: posisi naik 8-20 m sambil mundur, 'out', light: { bay: 20 }, ap mengecil ke 0.0005
// 5. Fokus pindah: foc: lerp3(benda depan, orang belakang, E(s, t - 0.3, t)), bl: 1
// 6. Seirama langkah: kamera mundur dengan z tokoh yang sama, naik-turun 0.012 * abs(sin(s * 6.4)), miring 1.2 * sin(s * 3.2)
// 7. Mata tokoh (POV): kamera setinggi 1,3 m, menunduk pelan ke benda yang dilihat
// 8. Dari dalam lubang / dari bawah meja: kamera y -0,3..0,4, fov 53-58, miring 3-7 derajat
// 9. Terkunci diam seperti CCTV: hand: 0, satu cam, biarkan isi gambarnya yang berubah
// 10. Memutar pelan mengelilingi kerumunan: cameraOrbit(s, { pusat, dari: -15, ke: 15, mulai: a, selesai: b })
// 11. Shot istimewa: kamera setinggi lutut (y 0,5-0,8) merayap maju di atas genangan, tokoh dan langit terpantul, light: SORE_BASAH
```
Miring 1-3 derajat membuat gambar hidup; 5-9 hanya untuk panik atau rem mendadak. Arah sentakan berurutan jangan selalu sama.

Aturan yang selalu berlaku:
- Kamera tidak pernah masuk ke dalam benda, juga di tengah gerakannya. `collide.mjs` memeriksanya di semua frame.
- Kamera bergeser ke samping: badan tokoh diam, mata dan mukanya yang mengikuti (`ikut: 1` di `rig()`).
- Kamera tidak diputar 180 derajat untuk menunjukkan pantulan. Lantainya yang memantulkan.
- Gambar dekat benda (roda, tombol, liontin) bendanya diperiksa ulang pada jarak itu; yang halus dari jauh bisa kasar dari dekat.

## Resep tokoh
```js
// berjalan: 1,35 m/detik untuk irama 1. Kaki tidak meluncur kalau kecepatan = 1.35 * irama
const z = -15 + 1.35 * (s - 6), j = JL(s);  m({ ...KAMU, L: 'down', R: 'down', ...j }, [0.85, 0.12, z])
// berhenti: kecilkan langkahnya, bukan diputus. w dari 1 ke 0
const w = 1 - E(s, t - 0.25, t), j = JL(s, 1, w), z = kv(s, [[a, -3.3], [t, -2.1, 'out']]);  m({ ...KAMU, ...j, step: s < t ? j.step : undefined }, ...)
// menoleh: mata dan kepala, lalu alis; tahan kedipnya
const n = clamp(pop(s, t, 0.2, 1.5), 0, 1.1);  m({ ...X1, expr: s < t ? 'santai' : 'kepo', facing: q(0.7 * n), look: q(clamp(n)), headTilt: q(6 * ring(s, t, 1.8, 4)), blink: s > t ? 0 : undefined }, p)
// berbalik badan seperti kertas
const [d, sx] = balik(s, t, 1, 0, 0.14);  m(d ? Bk(KAMU) : { ...KAMU, expr: 'nyengir' }, p, 1, { sx: q(sx, 3) })
// tangan pindah pose
m({ ...KAMU, R: 'down', R2: 'garuk', rk: q(clamp(pop(s, t, 0.25)), 3) }, p)
// kaget: jongkok sedikit lalu meloncat tegak
cr: q(-12 * dip(s, t, 9))
// bicara: mulut mengikuti suara, tangan ikut
m({ ...X1, expr: 'talk', open: q(0.15 + 0.5 * abs(sin(s * 11))), wa: q(8 * sin(s * 7)) }, p)
```
**Akting harus terbaca tanpa suara.** Tulis reaksi sebagai gerakan seluruh badan, bukan ganti ekspresi: "mundur dua langkah, sandalnya ketinggalan", bukan "kaget". Reaksi besar punya tiga bagian: diam sebentar (6-10 frame), badan bergerak lebih dulu, lalu muka dan tangan menyusul. Tokoh utama minimal tiga kali bereaksi dengan seluruh badan dalam satu film.

**Kalimat yang diucapkan tokoh sendiri** (bukan narator): mulutnya ikut bergerak tepat selama kalimat itu, dan kameranya cukup dekat untuk melihatnya.
```js
// t1..t2 = detik kalimat tokoh, dari timing.json. Di luar itu mulutnya menutup
const bicara = s > t1 && s < t2;  m({ ...X1, expr: 'kepo', open: bicara ? q(0.12 + 0.55 * abs(sin(s * 11) * sin(s * 4.3 + 1))) : undefined }, p)
```
Kalau yang bicara narator, mulut tokoh diam.

Dua orang yang melakukan hal sama diberi selisih 0,1-0,2 detik. Kepala, rambut, dan benda di tangan telat 2-4 frame dari badan.

`...balon('BANG?!\nSAYA?', [x, y, z], 0.5, s - t, { n: 1 + Math.floor((s - t) / 0.2), f: -1.4 })` dan `...TX('TIN!', [x, y, z], 0.4, '#ffd23a', s - t)` mengembalikan larik, jadi disebar dengan `...`. Letakkan di dalam bingkai: pada jarak d dari kamera, setengah lebar bingkai 0,21 d dan setengah tinggi 0,38 d.

## Kerumunan
- Datang satu per satu tiap 0,12-0,15 detik, masing-masing dengan `dip` mendarat, lalu diam dalam pose yang sama.
- Susun 2-3 lapis: orang di seberang menghadap kamera, samping miring 4 derajat ke tengah, depan membelakangi kamera dan buram.
- `ikut(i)` dan `manggut(i)` membuat semua kepala mengikuti satu benda dengan telat yang berbeda.
- 5 orang sudah terasa ramai di layar sempit kalau rapat (jarak 0,65 m). Untuk pandangan udara 15-25 orang.

## Kendaraan
```js
const a = naik('motorA', { ...PM, expr: 'kepo' }, [-4.5, 0, z], arah, nungging, 0.92, oleng);
world: { p: { ...LOK, ...a.p }, kaki: ['motorA'] }, act: [a.a]
```
Mengerem: `z` berkurang kuadrat, `nungging` naik 0,16 lalu kembali dengan `ring`, bekas ban `rem`, asap `X('asapB', ...)`, tulisan CEKIIIT, kamera `hand: 1.3`. Mobil klakson: `...goyang(LOK, ['mobilA', 'bus'], s, [t1, t2], 0.03)` + tulisan TIN di atasnya.

## Waktu berlalu
Kamera terkunci, `light: mixL(SIANG, PETANG, u)`, `world.t: s + 170 * u` (awan berlari), `J.WK = 9 * u` (kepala ikut dipercepat), lampu menyala mendadak dengan satu kedipan. Orangnya tidak berpindah; di situ lucunya.

## Pola shot yang bisa ditiru
| Fungsi | Contoh di film Galian |
|---|---|
| Kail: tuduhan + skala | 1A muka panik ditunjuk enam tangan, 1B terbang ke udara |
| Mundur ke awal cerita | 2A jalan santai, musik ganti total |
| Sisipan dekat | 2B sandal dan es teh, 3A ngerem di bibir lubang |
| Yang dilihat tokoh | 2D melongok ke lubang |
| Satu jadi banyak | 5A-5B sudut terkunci, orang bertambah |
| Pola tiga kali | tangan mengunci KLIK di 3B, 6C, 8C dengan sudut berbeda |
| Penumpang ditinggal | 9C balon BANG?! SAYA GIMANA?! |
| Mendadak sunyi | 11A kucing di kap mobil, semua suara putus |
| Lelucon penutup | 12C kamera turun dari penonton, ke tukang, ke ayam yang ternyata menggali |
| Ajakan + loop | 13B menunjuk tempat kosong, 13C menyambung ke 1A |
