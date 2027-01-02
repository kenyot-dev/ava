#!/usr/bin/env python3
"""Pengatur alur: satu tahap dibuka satu per satu, sama untuk semua asisten AI. Jalankan dari folder proyek.
  python3 tools/flow.py                    tahap sekarang, yang harus dibaca, dikerjakan, dan yang masih kurang
  python3 tools/flow.py karakter "jawaban" catat jawaban formulir karakter, kata demi kata dari pemilik film
  python3 tools/flow.py lanjut             periksa tahap ini. Kalau lolos, tahap berikutnya terbuka
  python3 tools/flow.py setuju "jawaban"   catat persetujuan tokoh atau storyboard, dengan jawaban pemilik film kata demi kata
  python3 tools/flow.py butuh TAHAP        dipakai alat lain: keluar dengan galat kalau TAHAP belum lolos
Catatannya di flow.json (dibuat start.py). Jangan disunting dengan tangan. Contoh dan proyek versi lama tidak dibatasi."""
import hashlib, json, re, subprocess, sys, time
from pathlib import Path
SINI=Path(__file__).resolve().parent; CAT=Path('flow.json'); PY='python' if sys.platform=='win32' else 'python3'
sys.path.insert(0,str(SINI))
for s in(sys.stdout,sys.stderr): s.reconfigure(encoding='utf-8',errors='replace')
VO=('voice.mp3','voice.wav','voice.m4a'); JEDA=20    # detik paling cepat antara gambar siap dan persetujuan; lebih cepat berarti bukan dijawab manusia

# dikirim apa adanya ke pemilik film. Salinannya di references/main-character.md dan README.md
FORMULIR='''Karakter: (siapa dia? orang, hewan, robot, atau benda hidup)
Nama:
Rambut / kepala:
Baju:
Ciri khas: (satu hal yang membuat orang langsung ingat)
Warna utama:
Sifat:'''
PESAN=f'''---------- kirim ini ke pemilik film ----------
Buat karaktermu sendiri. Salin, isi, lalu kirim. Yang kosong biar aku yang mengusulkan.

{FORMULIR}

Boleh juga satu kalimat bebas, melampirkan sketsa, atau menjawab "terserah". Punya main-character.js dari film sebelumnya? Lampirkan saja.
-----------------------------------------------'''
# ---------- alat kecil ----------
def baca(): return json.loads(CAT.read_text(encoding='utf-8'))
def simpan(d): CAT.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf-8')
def data(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def sidik(*berkas):
    h=hashlib.sha1()
    for p in berkas:
        if Path(p).exists(): h.update(p.encode()+Path(p).read_bytes().replace(b'\r\n',b'\n'))
    return h.hexdigest()[:12]
def suara(): return next((p for p in VO if Path(p).exists()),None)
def durasi(p):
    r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p)],capture_output=True,text=True)
    try: return float(r.stdout)
    except ValueError: return 0.
def templat(d,*berkas): return [f'{p} masih isi templat. Tulis untuk film ini' for p in berkas if d['templat'].get(p)==sidik(p)]
def rakit():
    r=subprocess.run(['node','tools/build.mjs'],capture_output=True,text=True,encoding='utf-8',errors='replace')
    return [] if r.returncode==0 else ['build.mjs gagal:\n    '+(r.stdout+r.stderr).strip()[-700:].replace('\n','\n    ')]
def baris_subs(): return [l for l in Path('subs.txt').read_text(encoding='utf-8').splitlines() if l.strip() and not l.lstrip().startswith('#')]

# ---------- syarat tiap tahap: mengembalikan daftar yang masih kurang ----------
def rapi(t): return ' '.join(str(t).split()).lower()
def cek_tokoh(d):
    if not d.get('karakter'): return ['Pemilik film belum menjawab formulir karakter. Kirim formulirnya, lalu BERHENTI']
    L=templat(d,'main-character.js') or rakit()
    if L: return L
    from character import CATATAN, isi
    q=isi(); L=list(q['galat']); c=data(CATATAN) if CATATAN.exists() else {}
    if not L and rapi(q['profil'].get('prompt'))!=rapi(d['karakter']['jawaban']): L.append('PROFIL.prompt harus sama persis dengan jawaban pemilik film: '+d['karakter']['jawaban'])
    if not L and not q['pilihan'] and re.search(r'(^|(karakter|tokoh)(nya|ku)?( utama)?(nya)?:? )(terserah|bebas|apa aja|apa saja|random|acak)\b',rapi(d['karakter']['jawaban'])) and len(rapi(d['karakter']['jawaban']))<120 and not c.get('pernah_pilihan'): L.append('Jawabannya "terserah": gambar tiga PILIHAN dulu dan biarkan pemilik film memilih')
    if q['pilihan']: L.append('Masih berisi PILIHAN. Kirim lembarnya, BERHENTI, lalu jadikan yang dipilih UTAMA dan hapus PILIHAN')
    if not L and (c.get('tokoh')!=sidik('main-character.js') or c.get('pilihan') or not Path(c['lembar']).exists()): L.append(f'Lembar tokoh belum dibuat dari berkas yang sekarang: {PY} tools/character.py')
    return L
def cek_naskah(d):
    L=templat(d,'script.txt'); v=suara()
    if not v: return L+['Suara dari pemilik film belum ada (voice.mp3). Kirim naskahnya, lalu BERHENTI menunggu suaranya. Jangan membuat suara sendiri']
    if not Path('timing.json').exists(): return L+[f'timing.json belum ada: {PY} tools/timing.py {v} script.txt']
    t=data('timing.json'); teks='\n'.join(l for l in Path('script.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    if [k['w'] for k in t['kata']]!=[k for k in re.findall(r'\([^)]*\)|\S+',teks) if not k.startswith('(') and re.search(r'\w',k)] or abs(t['dur']-durasi(v))>.3: L.append(f'timing.json tidak cocok dengan naskah atau suara yang sekarang. Ulangi: {PY} tools/timing.py {v} script.txt')
    return L
def cek_storyboard(d):
    L=templat(d,'web/story.js','board.json') or rakit()
    if L: return L
    if 'UTAMA' not in re.sub(r'//.*','',Path('web/story.js').read_text(encoding='utf-8')): L.append("Tokoh utama yang sudah disetujui tidak dipakai. Di story.js: import { UTAMA } from './toon.js'")
    from qc import baca as qc, sidik as kode
    F=data('film.json'); B=data('board.json'); S=F['shot']; n=data('timing.json')['frame']; ada={p[0] for p in B['panel']}|set(B.get('lewati',[]))
    if not n-1<=F['total']<=n+90: L.append(f"Panjang film {F['total']} frame, suaranya {n} frame. Samakan TOTAL di story.js dengan suaranya")
    if F['total']/len(S)>120: L.append(f"Hanya {len(S)} shot untuk {F['total']/30:.0f} detik. Pecah lagi: rata-rata paling lama 4 detik, idealnya 2-2,5")
    if k:=[s['id'] for s in S if s['id'] not in ada]: L.append('Shot belum punya panel di board.json: '+' '.join(k))
    if not B.get('pemeran'): L.append('Lembar pemeran kosong: isi "pemeran" di board.json')
    C=Path('check/board/sidik.json'); c=data(C) if C.exists() else {}
    if c.get('kode')!=kode() or c.get('papan')!=sidik('board.json') or not list(Path('output/storyboard').glob('*.jpg')): L.append(f'Lembar storyboard belum dibuat dari kode yang sekarang: {PY} tools/storyboard.py')
    q=qc()
    if q.get('sidik')!=kode(): L.append(f'Pemeriksaan belum dijalankan untuk kode yang sekarang: {PY} tools/qc.py --cepat')
    else:
        L+=[f'qc: {n} {v}' for n,v in q['otomatis'].items() if v!='lolos' and n!='pose']
        L+=[f"qc pose: {t['shot']} {t['jenis']}, {t['ket']}" for t in data('check/qc-static.json')['temuan'] if t['jenis']!='diam' and not t.get('izin')][:12]
    return L
def cek_animasi(d):
    L=rakit()
    if L: return L
    from qc import baca as qc, sidik as kode
    if d['lulus'].get('storyboard',{}).get('cerita')==sidik('web/story.js'): L.append('web/story.js masih sama dengan storyboard. Adegannya belum dianimasikan')
    q=qc()
    if q.get('sidik')!=kode(): return L+[f'Pemeriksaan belum dijalankan untuk kode yang sekarang: {PY} tools/qc.py --cepat']
    return L+[f'qc: {n} {v}' for n,v in q['otomatis'].items() if v!='lolos']
def cek_suara(d):
    L=templat(d,'audio.py','subs.txt'); T=data('film.json')['total']/30
    if not Path('final.wav').exists(): L.append(f'final.wav belum ada: {PY} audio.py && {PY} tools/mix.py')
    elif abs(durasi('final.wav')-T)>.15: L.append(f'final.wav {durasi("final.wav"):.1f} detik, filmnya {T:.1f} detik. Ulangi audio.py dan tools/mix.py')
    if not Path('subs.txt').exists(): return L+[f'subs.txt belum ada: {PY} tools/subs.py --draf']
    B=baris_subs(); W=data('web/subs.json') if Path('web/subs.json').exists() else []
    if not W or len(W)!=len(B) or any(w[2].replace('\\N',' / ')!=' / '.join(x.strip() for x in b.split('|')[1].split(' / ')) for w,b in zip(W,B)): L.append(f'Subtitle belum dipasang: {PY} tools/subs.py')
    elif W[-1][1]<.8*data('timing.json')['kata'][-1]['e']: L.append('Subtitle berhenti sebelum suaranya habis')
    if not any('*' in b for b in B): L.append('Belum ada kata kunci kuning. Tandai dengan *bintang* di subs.txt')
    return L
def cek_cek(d):
    from qc import kurang
    n=data('project.json')['nama']; return rakit() or kurang()+templat(d,'thumb.json')+([] if Path(f'output/{n}-thumbnail.png').exists() else [f'Thumbnail belum ada: node tools/render.mjs --adegan THUMB --ukuran tajam && {PY} tools/thumb.py'])
def cek_kirim(d):
    n=data('project.json')['nama']; return [] if any(Path(f'output/{n}{x}').exists() for x in('.mp4','-render.zip')) else ['Belum ada video atau ZIP render di folder output']

# ---------- tahap ----------
# nama: judul, bacaan, gambar acuan, langkah, jebakan, syarat, berkas yang membuka lagi tahap ini kalau berubah
TAHAP={
'tokoh':('Tokoh utama',['main-character','characters'],['accessories-1.jpg','wrong-vs-right.jpg'],[
    f'Jawabannya "terserah": {PY} tools/character.py --acak, lalu gambar tiga PILIHAN dari bahan itu.',
    'Tulis main-character.js: rambut atau kepala, baju, dan ciri khasnya digambar sendiri.',
    f'{PY} tools/character.py, buka lembarnya, bandingkan dengan prompt, perbaiki, ulangi.'],[
    'Kepala dan baju dari pustaka ditolak. Pustaka hanya untuk pemeran pembantu.',
    'Setiap hal yang diminta di prompt harus kelihatan di gambar. Yang tidak bisa dibuat dikatakan, bukan dihilangkan diam-diam.',
    'Bukan orang nyata, maskot, atau tokoh milik orang lain.'],cek_tokoh,('main-character.js',)),
'naskah':('Naskah dan suara',['script-voice'],[],[
    'Beri dua versi naskah, perkiraan detiknya, dan mana yang kamu sarankan. BERHENTI, tunggu pilihannya.',
    'Beri petunjuk membuat suaranya. BERHENTI lagi sampai pemilik film mengirim berkas suaranya.',
    'Simpan suaranya sebagai voice.mp3 dan naskah yang persis dibacakan ke script.txt.',
    f'{PY} tools/timing.py voice.mp3 script.txt'],[
    'Suara tidak dibuat sendiri dengan text-to-speech, tidak dipotong, dan tidak diolah.',
    'Belum boleh menulis adegan sebelum timing.json ada: semua gambar mengikuti waktu suaranya.'],cek_naskah,('script.txt',*VO)),
'storyboard':('Storyboard',['storyboard','style','characters','engine','world','hd-3d','camera-motion'],['style-1.jpg','style-2.jpg','wrong-vs-right.jpg','special-shots.jpg'],[
    'Pelajari web/story.js templat dan assets/examples/excavation/story.js di folder skill.',
    "Tulis web/story.js, web/world.js, cast.js, dan board.json untuk film ini. Tokoh utamanya: import { UTAMA } from './toon.js'.",
    f'node tools/build.mjs && {PY} tools/storyboard.py && {PY} tools/qc.py --cepat',
    'Buka semua gambar di output/storyboard satu per satu, bandingkan dengan acuan, perbaiki, ulangi.'],[
    'Mesin (main.js, lighting.js, director.js, rig.js, dan lainnya di web/) tidak diubah, dan tidak diganti mesin buatan sendiri atau generator gambar.',
    'Nama pose, ekspresi, dan alat diambil dari berkas acuan, tidak dikarang.',
    'Benda lengkung dibuat dengan smooth-tools.js, bukan tumpukan kotak dan bola.'],cek_storyboard,('board.json',)),
'animasi':('Animasi',['camera-motion','characters'],['wrong-vs-right.jpg'],[
    'Kerjakan per kelompok shot di bawah ini, jangan seluruh film sekaligus. Tiap kelompok: tulis geraknya, build.mjs, qc.py --cepat, render, sheet.py, lihat, perbaiki.',
    f'Sesudah semua kelompok selesai: {PY} tools/qc.py --cepat'],[
    'Tiap aksi punya ancang-ancang, aksi, kelewatan, dan reda. Kamera bergerak karena ada alasannya.',
    'Susunan shot dan cerita yang sudah disetujui tidak diubah.',
    'Satu cacat dicari di semua shot, bukan hanya di shot yang ketahuan.'],cek_animasi,()),
'suara':('Musik, efek, dan subtitle',['audio','text-thumbnail'],[],[
    f'Tulis audio.py, lalu {PY} audio.py && {PY} tools/mix.py',
    f'Hapus subs.txt templat, lalu {PY} tools/subs.py --draf',
    f'Tandai kata kunci dengan *bintang*, lalu {PY} tools/subs.py'],[
    'Campuran selalu lewat mix.py. Volume tidak diatur dengan cara lain.'],cek_suara,('audio.py','subs.txt')),
'cek':('Cek mutu dan thumbnail',['checks','text-thumbnail'],['wrong-vs-right.jpg'],[
    f'{PY} tools/qc.py',
    'Buka SEMUA check/qc/lihat-*.jpg, lalu isi check/review.md per shot dengan apa yang benar-benar kelihatan.',
    'Perbaiki yang cacat, ulangi qc.py sampai bersih.',
    f'Isi thumb.json, lalu node tools/render.mjs --adegan THUMB --ukuran tajam && {PY} tools/thumb.py'],[
    'review.md tidak diisi tanpa membuka gambarnya, dan tidak diisi dengan skrip.'],cek_cek,()),
'kirim':('Video akhir',['checks'],[],[
    'Di komputer pemilik film: node tools/render.mjs',
    f'Di awan tanpa GPU: {PY} tools/pack.py --uji, lalu kirim ZIP dan cara merendernya (SKILL.md, tahap 7).'],[
    '--paksa hanya kalau pemilik film sendiri yang memintanya.'],cek_kirim,()),
}
URUT=list(TAHAP)
def lulus(d,n):
    from qc import sidik as kode
    r=d['lulus'].get(n); return bool(r) and r['masukan']==sidik(*TAHAP[n][6]) and (n!='suara' or Path('final.wav').exists()) and (n!='cek' or r['kode']==kode())    # kode berubah sesudah cek mutu: cek lagi
def kini(d): return next((n for n in URUT if not lulus(d,n)),None)
def belum(n):
    """pesan kalau tahap n belum lolos, kosong kalau boleh lanjut. Contoh yang belum diubah dan proyek versi lama tidak dibatasi"""
    if not CAT.exists():
        p=data('project.json') if Path('project.json').exists() else {}
        if p.get('alur'): return ['flow.json hilang, padahal film ini memakai pengatur alur. Kembalikan berkasnya, atau buat proyek baru dengan start.py']
        if p.get('contoh') and p['contoh']!=sidik('web/story.js') and n=='cek': return ['Ini salinan film contoh, bukan film baru. Film baru dibuat dengan start.py tanpa --dari, supaya karakternya milik pemilik film']
        return []
    d=baca(); k=kini(d)
    return [f'Tahap "{TAHAP[k][0]}" belum lolos. Lihat yang kurang: {PY} tools/flow.py'] if k and URUT.index(k)<=URUT.index(n) else []
def catat(d,n,**x): d['lulus'][n]={'waktu':time.strftime('%Y-%m-%d %H:%M'),'masukan':sidik(*TAHAP[n][6]),**x}; d.pop('siap',None); simpan(d)

# ---------- tampilan ----------
def folder_skill(d):
    for p in(Path(d.get('skill','')),SINI.parent,Path.home()/'.agents/skills/animation-2-5d'):
        if (p/'SKILL.md').is_file(): return p
SETUJU={'tokoh':('Tokoh','lembar tokoh di output/character','sudah cocok, atau bagian mana yang mau diubah (rambut, baju, warna, ciri)?'),'storyboard':('Storyboard','lembar pemeran dan storyboard di output/storyboard','sudah cocok, atau panel nomor berapa yang terasa salah?')}    # tahap yang butuh jawaban pemilik film
def tunggu(k): print(f'\n■ BERHENTI. Kirim {SETUJU[k][1]} ke pemilik film, lalu akhiri giliranmu.\n  Tanyakan: {SETUJU[k][2]}\n  Sesudah ia menyetujui di pesan berikutnya: '+PY+' tools/flow.py setuju "jawabannya kata demi kata"\n  Kalau ia minta perubahan: perbaiki, lalu jalankan lanjut lagi. Jangan menjawab atas namanya.')
def tampil(d):
    k=kini(d); print('Alur: '+' > '.join(('✓ ' if URUT.index(n)<(URUT.index(k) if k else 99) else '● ' if n==k else '')+TAHAP[n][0] for n in URUT))
    if not k: print('\n✓ Selesai. Kirim: video atau ZIP, thumbnail, 2-3 judul, satu caption, main-character.js (untuk film berikutnya), dan 2-3 kalimat tentang apa yang sudah dan belum dicek.'); return
    judul,B,G,L,J,cek,_=TAHAP[k]; S=folder_skill(d); print(f'\n== Tahap {URUT.index(k)+1} dari {len(URUT)}: {judul}')
    if k=='tokoh' and not d.get('karakter'):
        if 'tanya' not in d: d['tanya']=time.time(); simpan(d)
        print('\n'+PESAN+f'\n\n■ BERHENTI. Kirim formulir itu, lalu akhiri giliranmu. Jangan mengisinya sendiri dan jangan memakai tokoh bawaan.\n  Sesudah dijawab di pesan berikutnya: {PY} tools/flow.py karakter "jawabannya kata demi kata"\n  Belum ada satu gambar pun yang bisa dibuat sebelum karakternya disetujui.'); return
    if k=='tokoh': print('Permintaan pemilik film: '+d['karakter']['jawaban'])
    if S:
        print('Baca sampai habis sebelum mulai:'); [print(f'  {S/"references"/(b+".md")}') for b in B]
        if G: print('Buka gambarnya dan lihat sendiri:'); [print(f'  {S/"assets/reference-images"/g}') for g in G]
    else: print('! Folder skill tidak ketemu. Pasang dulu skill animation-2-5d, karena acuannya di sana: '+', '.join(B))
    print('Kerjakan:'); [print(f'  {i}. {x}') for i,x in enumerate(L,1)]
    if k=='animasi':
        s=data('film.json')['shot']
        for i in range(0,len(s),6): g=s[i:i+6]; print(f"     {' '.join(x['id'] for x in g)}: node tools/render.mjs --cek {g[0]['a']}-{g[-1]['b']} --langkah 3 --tajam")
    print('Aturan:'); [print(f'  - {x}') for x in J]
    M=cek(d); print('\nMasih kurang:' if M else '\nSyaratnya sudah terpenuhi.'); [print('  ✗ '+x) for x in M]
    if k in SETUJU and not M and d.get('siap',{}).get('papan')==papan(k): tunggu(k)
    else: print(f'\nKalau sudah beres: {PY} tools/flow.py lanjut')
def papan(k):
    if k=='tokoh': return sidik('main-character.js')
    from qc import sidik as kode
    return sidik('board.json')+kode()
def main():
    a=sys.argv[1:]
    if not CAT.exists():
        if Path('project.json').exists() and (m:=belum('cek')): sys.exit('✗ '+m[0])
        if Path('project.json').exists(): print('Proyek ini tidak memakai pengatur alur (contoh atau versi lama). Ikuti SKILL.md.'); return
        if a: sys.exit('Belum ada proyek di folder ini. Jalankan dari folder proyek.')
        S=folder_skill({}) or SINI.parent; print(f'''Belum ada proyek di folder ini. Urutannya:
  1. {PY} "{S/'scripts/setup.py'}"
  2. Balasan pertama: kirim formulir karakter di bawah. Belum ada ide? Sertakan 8 ide bernomor di atasnya, tandai 2 yang terkuat. BERHENTI, tunggu jawabannya.
  3. Sesudah dijawab: {PY} "{S/'scripts/start.py'}" ~/film/judul-film --judul "Judul Film" --karakter "jawaban formulirnya kata demi kata"
     Ia melampirkan main-character.js dari film sebelumnya: ganti --karakter dengan --tokoh main-character.js
  4. cd ke folder itu, lalu {PY} tools/flow.py

{PESAN}'''); return
    d=baca(); k=kini(d)
    if not a: return tampil(d)
    if a[0]=='butuh' and len(a)==2 and a[1] in TAHAP:
        if m:=belum(a[1]): sys.exit('✗ '+m[0])
        return
    if a[0]=='karakter' and len(a)==2:
        if k!='tokoh': sys.exit('✗ Karakternya sudah disetujui. Untuk mengubahnya, sunting main-character.js')
        if len(a[1].strip())<3: sys.exit('✗ Tulis jawaban pemilik film kata demi kata')
        if rapi(a[1])==rapi(FORMULIR): sys.exit('✗ Formulirnya masih kosong. Tunggu pemilik film mengisinya')
        if 'tanya' not in d: tampil(d); sys.exit(1)
        if not d.get('karakter') and time.time()-d['tanya']<JEDA: sys.exit('✗ Formulirnya baru saja ditampilkan, jadi belum mungkin dijawab pemilik film. Kirim dan akhiri giliranmu.')
        d['karakter']={'jawaban':a[1].strip(),'waktu':time.strftime('%Y-%m-%d %H:%M')}; simpan(d); return tampil(d)
    if a[0] not in('lanjut','setuju') or (a[0]=='setuju' and len(a)!=2): sys.exit(__doc__)
    if not k: return tampil(d)
    M=TAHAP[k][5](d)
    if M: sys.exit(f'✗ Tahap "{TAHAP[k][0]}" belum lolos:\n  ✗ '+'\n  ✗ '.join(M))
    if k in SETUJU:
        s=d.get('siap',{})
        if a[0]=='lanjut' or s.get('papan')!=papan(k):
            if s.get('papan')!=papan(k): d['siap']={'papan':papan(k),'jam':time.time()}; simpan(d)
            print(f'✓ {SETUJU[k][0]} siap diperlihatkan.'); tunggu(k); sys.exit(0 if a[0]=='lanjut' else 1)
        if len(a[1].strip())<2: sys.exit('✗ Tulis jawaban pemilik film kata demi kata')
        if time.time()-s['jam']<JEDA: sys.exit(f'✗ {SETUJU[k][0]} baru saja siap, jadi belum mungkin disetujui pemilik film. Kirim gambarnya dan akhiri giliranmu.')
        catat(d,k,jawaban=a[1].strip(),**({'cerita':sidik('web/story.js')} if k=='storyboard' else {}))
    elif a[0]=='setuju': sys.exit(f'✗ Yang butuh persetujuan hanya tokoh dan storyboard. Sekarang tahap "{TAHAP[k][0]}": {PY} tools/flow.py lanjut')
    elif k=='cek':
        from qc import sidik as kode
        catat(d,k,kode=kode())
    else: catat(d,k)
    print(f'✓ Tahap "{TAHAP[k][0]}" lolos.\n'); tampil(baca())
if __name__=='__main__': main()
