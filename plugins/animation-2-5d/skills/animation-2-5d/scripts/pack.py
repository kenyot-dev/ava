#!/usr/bin/env python3
"""Bungkus film jadi ZIP render yang siap dirender lewat GitHub Actions. Jalankan dari folder proyek setelah mix.py dan subs.py:
  python3 tools/pack.py            -> output/<nama>-render.zip (sudah termasuk render-<nama>.yml di akar ZIP)
  python3 tools/pack.py --uji      lalu ekstrak ke folder kosong dan render 40 frame untuk memastikan paketnya jalan
  python3 tools/pack.py --proyek   -> output/<nama>-project.zip: seluruh proyek, untuk dilanjutkan di chat atau komputer lain

Render penuh dikerjakan GitHub Actions, bukan di laptop/VM agent: agent cukup mengirim
<nama>-render.zip apa adanya. Penerima mengekstrak render-<nama>.yml dari ZIP itu,
mengupload ZIP ke akar repo render dan yml ke .github/workflows/, lalu menjalankan
workflow-nya. Lihat references/render-github.md."""
import json, os, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path
if '--proyek' in sys.argv:
    nama=json.load(open('project.json',encoding='utf-8'))['nama']; Z=Path(f'output/{nama}-project.zip'); Path('output').mkdir(exist_ok=True); buang={'check','output','frame','frame-preview','__pycache__','node_modules'}
    with zipfile.ZipFile(Z,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(Path('.').rglob('*')):
            if p.is_file() and not buang&set(p.parts) and not (p.suffix=='.wav' and p.name in('final.wav','mix_raw.wav','music.wav','sfx.wav')): z.write(p,f'{nama}-project/{p.as_posix()}')
    print(f'{Z}: {Z.stat().st_size/1e6:.1f} MB. Lanjutkan di tempat lain: ekstrak, lalu node tools/build.mjs; suara dibuat ulang dengan audio.py dan tools/mix.py'); sys.exit()
r=subprocess.run(['node','tools/build.mjs']); r.returncode and sys.exit(1)
F=json.load(open('film.json',encoding='utf-8')); nama=F['nama']; Z=Path(f'output/{nama}-render.zip'); Path('output').mkdir(exist_ok=True)
for p,k in(('final.wav','jalankan audio.py lalu tools/mix.py'),('web/subs.json','jalankan tools/subs.py')):
    if not Path(p).exists(): sys.exit(f'{p} belum ada: {k}')
total=F['total']; bagi=12; langkah=-(-total//bagi)
rentang=', '.join(f"'{a}-{min(a+langkah,total)-1}'" for a in range(0,total,langkah))
YML=f"""name: Render {F['judul']}
on: workflow_dispatch

jobs:
  render:
    runs-on: ubuntu-24.04
    timeout-minutes: 350
    strategy:
      fail-fast: false
      matrix:
        bagian: [{rentang}]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
      - run: sudo apt-get update && sudo apt-get install -y ffmpeg
      - run: unzip -q {nama}-render.zip
      - run: node render.mjs --rentang ${{{{ matrix.bagian }}}} --tetap
        working-directory: {nama}-render
      - uses: actions/upload-artifact@v4
        with:
          name: frame-${{{{ matrix.bagian }}}}
          path: {nama}-render/frame/*.jpg
          retention-days: 2

  rakit:
    needs: render
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
      - run: sudo apt-get update && sudo apt-get install -y ffmpeg
      - run: unzip -q {nama}-render.zip
      - uses: actions/download-artifact@v4
        with:
          pattern: frame-*
          merge-multiple: true
          path: {nama}-render/frame
      - name: Pastikan frame lengkap
        run: test "$(ls {nama}-render/frame/*.jpg | wc -l)" -eq {total}
      - run: node render.mjs --tetap
        working-directory: {nama}-render
      - uses: actions/upload-artifact@v4
        with:
          name: video
          path: {nama}-render/output/{nama}.mp4
"""
BACA=f"""{F['judul'].upper()}: paket render

Hasilnya satu video, subtitle sudah menempel: output/{nama}.mp4

RENDER LEWAT GITHUB (cara utama): berkas render-{nama}.yml ada di akar ZIP ini.
Upload {nama}-render.zip ke akar repo render, upload render-{nama}.yml ke
.github/workflows/, lalu jalankan workflow "Render {F['judul']}" dari tab Actions.
MP4 jadinya ada di artifact "video" pada halaman run.

Render lokal (cadangan): butuh Node 18+, ffmpeg, dan Google Chrome. Tidak perlu npm install.
   Mac       brew install node ffmpeg              (butuh Homebrew: https://brew.sh)
   Windows   winget install OpenJS.NodeJS.LTS
             winget install Gyan.FFmpeg            (lalu tutup dan buka lagi Terminal)

1. Ekstrak ZIP ini.
2. Buka Terminal di folder ini.
   Mac       ketik "cd " (pakai spasi), seret folder ini ke jendela Terminal, lalu Enter
   Windows   buka foldernya di Explorer, klik kolom alamat, ketik cmd, lalu Enter
3. Cek dulu versi kecilnya:

   node render.mjs --pratinjau

4. Kalau sudah cocok, render penuh:

   node render.mjs

Pilihan lain:
   node render.mjs --shot 6A,12C   render ulang shot itu saja
   node render.mjs --jendela 2     kurangi Chrome kalau laptop terasa berat (bawaan 3)

Kalau terputus, jalankan lagi perintah yang sama. Frame yang sudah jadi tidak diulang.
Folder "frame" dan "frame-preview" boleh dihapus setelah videonya jadi.
"""
subprocess.run(['ffmpeg','-v','error','-y','-i','final.wav','-c:a','aac','-b:a','256k','audio.m4a'],check=True)
R=f'{nama}-render/'; n=0
with zipfile.ZipFile(Z,'w',zipfile.ZIP_DEFLATED) as z:
    z.writestr(f'render-{nama}.yml',YML)
    z.writestr(R+'README.txt',BACA); z.write('tools/render.mjs',R+'render.mjs'); z.write('film.json',R+'film.json'); z.write('audio.m4a',R+'audio.m4a')
    for p in sorted(Path('web').rglob('*')):
        if p.is_file() and p.suffix in('.js','.html','.json','.ttf','.jpg','.png'): z.write(p,R+str(p.as_posix()))
print(f'{Z}: {Z.stat().st_size/1e6:.1f} MB, {len(zipfile.ZipFile(Z).namelist())} berkas')
if '--uji' in sys.argv:
    t=Path(tempfile.mkdtemp(prefix='pack-test-')); zipfile.ZipFile(Z).extractall(t); d=t/R; q=subprocess.run(['node','render.mjs','--pratinjau','--rentang','0-39'],cwd=d); m=len(list((d/'frame-preview').glob('*.jpg'))); shutil.rmtree(t,ignore_errors=True)
    print('✓ paket jalan dari folder kosong' if q.returncode==0 and m==40 else f'✗ paket gagal: {m}/40 frame'); sys.exit(q.returncode or m!=40)
