#!/usr/bin/env python3
"""Lembar tokoh utama dari main-character.js: depan, belakang, berjalan, berakting, enam ekspresi, warna, dan di dunia 3D.
  python3 tools/character.py            periksa lalu gambar -> output/character/<nama>.jpg
  python3 tools/character.py --acak     tiga bahan acak untuk pemilik film yang menjawab "terserah"
Kalau main-character.js mengekspor PILIHAN = [{...UTAMA, ...}, ...], lembarnya berisi pilihan bernomor untuk ditunjuk."""
import http.server, json, random, re, subprocess, sys, threading
from pathlib import Path
B=Path('main-character.js'); LEMBAR=Path('output/character'); CATATAN=Path('check/character.json')

# ---------- pemeriksaan ----------
NODE='''globalThis.window=globalThis; const T=await import(process.argv[1]), K=T.KATALOG, S=K.BAWAAN, U=T.UTAMA, P=T.PROFIL, L=T.PILIHAN||[], X=[], CONTOH=JSON.parse(process.argv[2]);
const baru=(j,n)=>{ const f=K[j][n]; if(!f||S[j][n]||CONTOH.includes(n)) return false; const t=(v)=>typeof v==='function'?v.toString().replace(/\\s/g,''):JSON.stringify(v,(k,w)=>typeof w==='function'?w.toString().replace(/\\s/g,''):k==='c'||k==='nama'?undefined:w); return !Object.values(S[j]).some((g)=>t(g)===t(f)); };
if(!U||!P) X.push('main-character.js harus mengekspor UTAMA dan PROFIL');
else { for(const n of ['HOOK','RB']) for(const k in S[n]) if(K[n][k]!==S[n][k]) X.push(`Nama ${n}.${k} sudah dipakai pustaka. Beri nama lain`);
  if(!String(P.nama||'').trim()) X.push('PROFIL.nama kosong'); if(String(P.prompt||'').trim().length<3) X.push('PROFIL.prompt kosong. Isi dengan kata-kata pemilik film, tidak diubah'); if(!Array.isArray(P.ciri)||P.ciri.length<3) X.push('PROFIL.ciri minimal tiga hal yang selalu ada pada tokohnya');
  [U,...L].forEach((o,i)=>{ const S_=i?`Pilihan ${i}: `:'', ada=(k)=>o[k]&&!K.HOOK[o[k]]; for(const k of ['h0','h1','hb','f0','bx','mid','hr','hl']) if(ada(k)) X.push(`${S_}${k}: '${o[k]}' tidak ada`); if(o.rb&&!K.RB[o.rb]) X.push(`${S_}rb: '${o.rb}' tidak ada`);
    if(o.hat!=='hijab'&&!o.hb) X.push(S_+'tampak belakang kepalanya belum ada (hb)');
    if(!(o.h1==='rambut'&&baru('RB',o.rb||'A'))&&!['h0','h1','f0'].some((k)=>o[k]&&baru('HOOK',o[k]))) X.push(S_+'kepalanya masih dari pustaka. Gambar rambut, penutup kepala, telinga, atau ciri muka sendiri');
    if(!(o.bx&&baru('HOOK',o.bx))) X.push(S_+'bajunya masih dari pustaka. Gambar bajunya sendiri (bx)'); }); }
console.log(JSON.stringify({galat:X,pilihan:L.length,profil:P||{},utama:U||{}}));'''
def rakit():
    r=subprocess.run(['node','tools/build.mjs'],capture_output=True,text=True,encoding='utf-8',errors='replace'); return '' if r.returncode==0 else (r.stdout+r.stderr).strip()
def contoh():
    """nama gambar di templat dan contoh tokoh: untuk dipelajari, tidak dihitung sebagai buatan sendiri"""
    S=Path(json.loads(Path('flow.json').read_text(encoding='utf-8')).get('skill','')) if Path('flow.json').exists() else Path('-'); F=[S/'assets/template/main-character.js',*(S/'assets/characters').glob('*.js')]
    return ['kaosBola']+[n for f in F if f.is_file() for n in re.findall(r'(?:HOOK|RB)\.(\w+) = ',f.read_text(encoding='utf-8'))]
def isi():
    r=subprocess.run(['node','--input-type=module','-e',NODE,Path('web/toon.js').resolve().as_uri(),json.dumps(contoh())],capture_output=True,text=True,encoding='utf-8',errors='replace')
    return json.loads(r.stdout) if r.returncode==0 else {'galat':['main-character.js tidak bisa dibaca:\n'+r.stderr[-600:]],'pilihan':0,'profil':{},'utama':{}}

# ---------- bahan acak ----------
ACAK={'siapa':['penjaga warnet','tukang servis kipas angin','anak kos semester akhir','ibu penjual gorengan','kurir yang selalu nyasar','penjaga palang kereta','guru olahraga','kucing pemilik warung','robot tua bekas loket','burung hantu ronda malam','petani yang takut cacing','nenek pembalap','tukang parkir','katak pemain orkes','penjahit keliling','anak SD yang sok tahu'],
 'kepala':['rambut mengembang seperti awan','rambut dikuncir dua tidak sama tinggi','caping kecil kebesaran','kupluk rajut dengan bola di ujungnya','rambut belah pinggir sangat rapi','poni miring yang selalu menutup satu alis','ikat kepala kain','topi ember','rambut jabrik ke belakang seperti kena angin','helm sepeda berstiker'],
 'baju':['jaket bertambal kain perca','rompi banyak saku','sweter rajut bergambar ikan','kemeja lengan panjang bermotif awan','baju montir bernoda cat','kaos bertuliskan nama warung','jas hujan pendek transparan','baju tidur bermotif bulan','seragam dengan satu kancing lain warna','overall dengan satu tali lepas'],
 'ciri':['plester di hidung','tas selempang berbentuk telur','pensil di telinga','kacamata satu gagang patah','peluit di leher','gigi depan satu','syal terlalu panjang','jam tangan di kedua tangan','bintik di pipi','sarung tangan beda warna'],
 'warna':['kuning mustar dan biru tua','hijau lumut dan oranye','merah bata dan krem','toska dan merah muda','ungu terong dan kuning','biru langit dan cokelat','hitam arang dan hijau neon','salem dan hijau botol'],
 'sifat':['terlalu percaya diri','selalu telat sadar','panik untuk hal kecil, tenang untuk hal besar','suka mengoreksi orang','baik hati tapi pelupa','curiga pada semua benda','tidak pernah mau kalah','serius di saat yang salah']}

# ---------- lembar gambar ----------
HAL='''<!doctype html><meta charset=utf8><style>@font-face{font-family:Lilita;src:url(LilitaOne_400Regular.ttf)}@font-face{font-family:Fredoka;src:url(Fredoka_600SemiBold.ttf)}
*{box-sizing:border-box;margin:0}body{width:1620px;padding:44px;background:#fbf6ec;color:#241a2e;font:24px/1.35 Fredoka}h1{font:58px/1.1 Lilita}.b{display:flex;gap:22px;margin-top:24px}.k{flex:1}.k canvas,.k img{width:100%;display:block;background:#cfe0ea;border-radius:12px}.p{margin-top:14px;padding:16px 20px;background:#fff;border-radius:12px;white-space:pre-line}.k div{text-align:center;margin-top:6px;font-size:21px}.w{display:flex;gap:12px;margin-top:14px}.k h1{font-size:40px}.k .p{text-align:left}.w i{width:64px;height:44px;border-radius:9px;border:4px solid #241a2e}</style><body><script type=module>
import * as T from './toon.js'; await Promise.all(['Lilita','Fredoka'].map((n)=>document.fonts.load('40px '+n)));
const D=window.DATA, P=T.PROFIL, U=T.UTAMA, N=T.PILIHAN||[], G=[], el=(t,c,x)=>{const e=document.createElement(t); if(c)e.className=c; if(x!==undefined)e.textContent=x; return e;}, body=document.body;
const sel=(b,nama,f,[x,y,w,h],W)=>{const k=el('div','k'),c=el('canvas'),q=W/w; c.width=W; c.height=Math.round(h*q); const g=c.getContext('2d'); g.scale(q,q); g.translate(-x,-y); try{f(new T.Pen(g));}catch(e){G.push(nama+': '+e.message);} k.append(c,el('div','',nama)); b.append(k); return k;}, baris=()=>{const b=el('div','b'); body.append(b); return b;};
const badan=[150,90,700,920], muka=[290,165,420,440], M=(o,x)=>(p)=>T.man(p,{...o,expr:'ramah',L:'down',R:'down',...x}), R=(o,x)=>(p)=>T.manRig(p,{...o,expr:'santai',...x}), Bk={back:true,L:[44,88,-72,128,1],R:[44,88,-72,128,1]};
body.append(el('h1','',P.nama),el('p','',N.length?'Pilih nomornya. Boleh dicampur: rambut nomor 1, baju nomor 3.':(P.ciri||[]).join(' · ')+(P.sifat?' · '+P.sifat:'')));
if(N.length){ for(let i=0;i<N.length;i+=3){const b=baris(); N.slice(i,i+3).forEach((o,j)=>{sel(b,'Pilihan '+(i+j+1),M(o),badan,500);});} const b=baris(); N.forEach((o,i)=>{sel(b,(i+1)+' dari dekat',M(o,{expr:'kepo'}),muka,420); sel(b,(i+1)+' belakang',M(o,Bk),muka,420);}); }
else { let b=baris(); sel(b,'Depan',M(U),badan,500); sel(b,'Belakang',M(U,Bk),badan,500); sel(b,'Menunjuk',R(U,{expr:'songong',ba:-3,bb:5,tR:[690,520,1,150,610]}),badan,500); sel(b,'Berjalan',R(U,{jln:0.9,lat:0.9,facing:0.7,look:0.6,expr:'santai'}),badan,500);
  b=baris(); for(const [n,e,x] of [['Ramah','ramah'],['Kepo','kepo',{facing:0.6,look:0.8}],['Bingung','bingung',{headTilt:7}],['Kaget','oh'],['Sombong','songong',{facing:-0.5}],['Menangis','nangis',{pj:0.8}]]) sel(b,n,M(U,{expr:e,...x}),muka,300);
  b=baris(); if(D.foto){const k=el('div','k'),m=el('img'); m.src=D.foto;  await new Promise((r)=>{m.onload=m.onerror=r;}); k.style.flex='0 0 430px'; k.append(m,el('div','','Di dunia filmnya')); b.append(k);}
  const k=el('div','k'); k.style.flex='2'; k.append(el('h1','','Kelihatan di layar HP')); const s=el('div','b'); s.style.marginTop='12px'; for(const [n,o,x] of [['Jauh',U,{}],['Jauh, belakang',U,Bk]]) {const z=sel(s,n,M(o,x),badan,150); z.style.flex='0 0 150px';} const z=sel(s,'Siluet',(p)=>{T.man(p,{...U,expr:'ramah',L:'down',R:'down'}); const g=p.g; g.globalCompositeOperation='source-atop'; g.fillStyle='#241a2e'; g.fillRect(0,0,1000,1000);},badan,150); z.style.flex='0 0 150px'; k.append(s,el('h1','','Warna')); const w=el('div','w'); for(const c of new Set([U.skin,U.hair,U.cloth,U.pant,U.shoe,...(U.ks||[])])) if(c){const i=el('i'); i.style.background=c; w.append(i);} k.append(w,el('h1','','Permintaanmu')); k.lastChild.style.marginTop='22px'; k.append(el('p','p',P.prompt)); b.append(k); }
document.body.dataset.g=G.join('; '); document.body.dataset.t=Math.ceil(document.body.getBoundingClientRect().height);</script>'''
def gambar(d):
    from PIL import Image
    F=json.loads(Path('film.json').read_text(encoding='utf-8')); nama=re.sub(r'[^a-z0-9]+','-',d['profil']['nama'].lower()).strip('-') or 'tokoh'; foto=None; LEMBAR.mkdir(parents=True,exist_ok=True); Path('check').mkdir(exist_ok=True)
    if not d['pilihan'] and 'UTAMA' in F.get('lain',[]):
        r=subprocess.run(['node','tools/render.mjs','--polos','--ke',str(Path('check').resolve()),'--adegan','UTAMA'],capture_output=True,text=True,encoding='utf-8',errors='replace')
        if Path('check/UTAMA.png').exists() and r.returncode==0: foto='/foto.png'
        else: print('! Gambar di dunia 3D gagal dibuat:\n'+(r.stdout+r.stderr)[-500:])
    W=Path('web').resolve()
    class Srv(http.server.SimpleHTTPRequestHandler):
        def __init__(s,*a,**k): super().__init__(*a,directory=str(W),**k)
        def log_message(s,*a): pass
        def do_GET(s):
            if s.path=='/lembar': b,t=HAL.replace('<script type=module>','<script>window.DATA='+json.dumps({'foto':foto})+'</script><script type=module>',1).encode(),'text/html'
            elif s.path=='/foto.png': b,t=Path('check/UTAMA.png').read_bytes(),'image/png'
            else: return super().do_GET()
            s.send_response(200); s.send_header('Content-Type',t); s.send_header('Content-Length',str(len(b))); s.end_headers(); s.wfile.write(b)
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Srv); threading.Thread(target=srv.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{srv.server_port}/lembar'
    CR=subprocess.run(['node','tools/render.mjs','--chrome'],capture_output=True,text=True).stdout.strip(); C=[CR,'--headless=new','--no-sandbox','--hide-scrollbars','--disable-gpu','--disable-component-update','--disable-background-networking','--no-proxy-server','--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE 127.0.0.1','--virtual-time-budget=20000']
    h=subprocess.run(C+['--window-size=1620,2000','--dump-dom',U],capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=90).stdout; t=re.search(r'data-t="(\d+)"',h); g=re.search(r'data-g="([^"]*)"',h)
    if not t: sys.exit('✗ Lembar tokoh gagal digambar')
    if g and g[1]: sys.exit('✗ Gambar tokohnya error: '+g[1])
    png=Path('check/character.png').resolve(); subprocess.run(C+[f'--window-size=1620,{t[1]}',f'--screenshot={png}',U],capture_output=True,timeout=90); srv.shutdown()
    o=LEMBAR/(nama+('-pilihan' if d['pilihan'] else '')+'.jpg'); Image.open(png).convert('RGB').save(o,quality=90); png.unlink(); return o
def main():
    if '--acak' in sys.argv:
        K={k:random.sample(v,3) for k,v in ACAK.items()}
        for i in range(3): print(f"{i+1}. {K['siapa'][i].capitalize()}. Kepala: {K['kepala'][i]}. Baju: {K['baju'][i]}. Ciri: {K['ciri'][i]}. Warna: {K['warna'][i]}. Sifat: {K['sifat'][i]}.")
        print('\nPakai sebagai bahan, sesuaikan supaya masuk akal, lalu gambar ketiganya sebagai PILIHAN.'); return
    if not B.exists(): sys.exit('✗ main-character.js tidak ada. Jalankan dari folder proyek film.')
    if m:=rakit(): sys.exit('✗ build.mjs gagal:\n'+m)
    from flow import belum, baca, sidik
    if Path('flow.json').exists() and belum('tokoh') and not baca().get('karakter'): sys.exit('✗ Formulir karakter belum dijawab pemilik film: python3 tools/flow.py')
    d=isi()
    if d['galat']: sys.exit('✗ Tokohnya belum siap:\n  ✗ '+'\n  ✗ '.join(d['galat']))
    lama=json.loads(CATATAN.read_text(encoding='utf-8')) if CATATAN.exists() else {}; o=gambar(d); CATATAN.write_text(json.dumps({'tokoh':sidik('main-character.js'),'pilihan':d['pilihan'],'pernah_pilihan':bool(lama.get('pernah_pilihan') or d['pilihan']>1),'lembar':str(o)}),encoding='utf-8'); print(f'✓ {o}\nBuka gambarnya dan lihat sendiri sebelum dikirim.')
if __name__=='__main__': main()
