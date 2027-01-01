# Render lewat GitHub Actions

Render penuh dikerjakan GitHub Actions secara paralel, bukan di laptop atau VM agent.
Render lokal di mesin tanpa GPU makan waktu berjam-jam; di Actions film ±60 detik
selesai belasan sampai puluhan menit.

## Yang dikirim agent

Cukup satu berkas: **`<nama>-render.zip`** hasil `python3 tools/pack.py`, apa adanya.
ZIP itu sudah termasuk **`render-<nama>.yml`** di akarnya — workflow GitHub Actions
yang dibuat pack.py dari `film.json` (total frame dibagi 12 rentang paralel, lalu
job rakit memastikan frame lengkap sebelum merakit MP4). Agent tidak perlu menulis
yml sendiri, tidak perlu mengirim berkas terpisah, dan tidak me-render penuh sendiri.

## Yang dilakukan penerima paket

1. Ekstrak `render-<nama>.yml` dari ZIP (berkas lain tidak perlu diekstrak).
2. Upload `<nama>-render.zip` ke **akar** repo render, nama berkas persis seperti
   aslinya — jangan diganti nama, workflow mencari nama itu. Kalau mau mengganti
   nama, ganti sebelum upload lewat nama akhir langsung, jangan lewat editor web
   GitHub (isi ZIP bisa kosong).
3. Upload `render-<nama>.yml` ke `.github/workflows/` di repo yang sama.
4. Jalankan workflow "Render <judul>" dari tab Actions (workflow_dispatch).
5. Pantau run-nya sampai selesai. Kalau ada job yang gagal, jalankan ulang job
   yang gagal saja, jangan seluruh workflow.
6. MP4 jadi ada di artifact **"video"** pada halaman run.

## Catatan

- Repo render publik berarti isi paket (voice, naskah, kode film) bisa dilihat
  siapa pun. Sampaikan itu ke pemilik film sebelum upload; jangan diam-diam.
- Jangan menaruh voice/naskah di repo skill ini — repo render terpisah dari repo skill.
- QC akhir tetap mata pemilik film dari HP-nya. Status run Success bukan klaim
  visual bersih; laporkan status saja.
