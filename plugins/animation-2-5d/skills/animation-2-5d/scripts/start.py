#!/usr/bin/env python3
"""Buat folder proyek film baru dari skill ini.
  python3 scripts/start.py FOLDER --judul "Judul Film" --karakter "jawaban formulir karakter, kata demi kata"    film baru
  python3 scripts/start.py FOLDER --judul "..." --tokoh main-character.js   pakai tokoh utama dari film sebelumnya
  python3 scripts/start.py FOLDER --dari excavation               salinan contoh film lengkap
Isi proyek berdiri sendiri: mesin, pustaka tokoh, alat, dan berkas film. Folder skill tidak pernah diubah."""
import argparse, hashlib, json, re, shutil, sys, time
from pathlib import Path
SKILL = Path(__file__).resolve().parent.parent; A = SKILL / 'assets'
ap = argparse.ArgumentParser(); ap.add_argument('folder'); ap.add_argument('--judul'); ap.add_argument('--dari', default='template'); ap.add_argument('--tokoh'); ap.add_argument('--karakter'); a = ap.parse_args()
P = Path(a.folder).expanduser().resolve(); asal = A / 'template' if a.dari == 'template' else A / 'examples' / a.dari
if not asal.is_dir(): sys.exit('Contoh tidak dikenal. Pilihan: template ' + ' '.join(d.name for d in (A / 'examples').iterdir() if d.is_dir()))
T = Path(a.tokoh).expanduser().resolve() if a.tokoh else None
if T and (a.dari != 'template' or not T.is_file()): sys.exit(f'--tokoh harus berkas main-character.js yang ada, dan hanya untuk film baru: {T}')
if T and not all(f'export const {n}' in T.read_text(encoding='utf-8') for n in ('UTAMA', 'PROFIL')): sys.exit(f'{T} bukan main-character.js yang lengkap (UTAMA dan PROFIL). Yang lama (.txt) disalin dulu ke bentuk baru: references/main-character.md')
if a.karakter is not None and len(a.karakter.strip()) < 3: sys.exit('--karakter diisi jawaban pemilik film, kata demi kata')
if (P / 'web').exists(): sys.exit(f'{P} sudah berisi proyek. Pilih folder lain.')
shutil.copytree(A / 'web', P / 'web', dirs_exist_ok=True); shutil.copytree(A / 'library', P / 'library', dirs_exist_ok=True)
shutil.copytree(SKILL / 'scripts', P / 'tools', dirs_exist_ok=True, ignore=shutil.ignore_patterns('start.py', '__pycache__'))
for f in asal.iterdir():
    if f.is_file(): shutil.copy(f, P / 'web' / f.name if f.name in ('story.js', 'world.js') else P / f.name)
for p in [P, *P.rglob('*')]: p.chmod(p.stat().st_mode | (0o700 if p.is_dir() else 0o600))    # folder skill sering hanya-baca; salinannya harus bisa ditulis
judul = a.judul or (json.loads((asal / 'project.json').read_text())['judul'] if (asal / 'project.json').exists() else P.name)
nama = re.sub(r'[^a-z0-9]+', '-', judul.lower()).strip('-') or 'film'
(P / 'project.json').write_text(json.dumps({'judul': judul, 'nama': nama, **({'alur': 1} if a.dari == 'template' else {'contoh': hashlib.sha1(b'web/story.js' + (P / 'web/story.js').read_bytes().replace(b'\r\n', b'\n')).hexdigest()[:12]})}, ensure_ascii=False)); [(P / d).mkdir(exist_ok=True) for d in ('check', 'output')]
if a.dari == 'template':    # film baru: pengatur alur menyala. Sidik templat dipakai untuk tahu mana yang belum ditulis
    sidik = lambda n: hashlib.sha1(n.encode() + (P / n).read_bytes().replace(b'\r\n', b'\n')).hexdigest()[:12]
    (P / 'flow.json').write_text(json.dumps({'skill': str(SKILL), 'templat': {n: sidik(n) for n in ('script.txt', 'board.json', 'audio.py', 'subs.txt', 'thumb.json', 'web/story.js', 'main-character.js')}, 'lulus': {}, **({'karakter': {'jawaban': a.karakter.strip(), 'waktu': time.strftime('%Y-%m-%d %H:%M')}} if a.karakter else {})}, ensure_ascii=False, indent=1), encoding='utf-8')
    if T:    # tokoh dari film sebelumnya sudah disetujui waktu itu
        shutil.copy(T, P / 'main-character.js'); d = json.loads((P / 'flow.json').read_text(encoding='utf-8')); d['lulus']['tokoh'] = {'waktu': time.strftime('%Y-%m-%d %H:%M'), 'masukan': sidik('main-character.js'), 'jawaban': f'dipakai lagi dari {T}'}; (P / 'flow.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
    for n in ('AGENTS.md', 'GEMINI.md'): (P / n).write_text(f'''# {judul}

Film animasi 2.5D. Urutan kerjanya diatur oleh `tools/flow.py`, bukan oleh ingatanmu.

1. Di awal setiap giliran, dan setiap kali percakapan diringkas, jalankan `python3 tools/flow.py` (Windows: `python`). Kerjakan hanya tahap yang ditampilkan.
2. Sesudah selesai, jalankan `python3 tools/flow.py lanjut`. Kalau ditolak, perbaiki yang disebut. Jangan mengubah `flow.json`, `tools/`, atau mesin di `web/`.
3. Kalau tertulis BERHENTI, akhiri giliranmu dan tunggu jawaban pemilik film.
4. Tokoh utamanya `UTAMA` dari `main-character.js`, digambar dari permintaan pemilik film. Sebelum disetujui, semua alat gambar terkunci. Jangan memakai tokoh bawaan atau mengisi formulirnya sendiri.
5. Aturan lengkap ada di `SKILL.md` di folder skill: `{SKILL}`
''', encoding='utf-8')
print(f'Proyek "{judul}" siap di {P}\nLangkah pertama: cd "{P}" && ' + ('python3 tools/flow.py' if a.dari == 'template' else 'node tools/build.mjs && node tools/render.mjs --cek 0,40,90'))
