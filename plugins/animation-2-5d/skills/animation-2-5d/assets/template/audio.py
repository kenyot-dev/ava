"""Musik + efek film mini "Payung". Jalankan dari folder proyek: python3 audio.py && python3 tools/mix.py
P(suara, detik, keras) menaruh efek; bas/drum/riff/pad/sting menaruh musik; cut(a, b) menghentikan musik. Daftar bunyi: tools/sounds.py"""
import sys; sys.path.insert(0,'tools'); import sounds; sounds.mulai(9.0); from sounds import *
# ================= MUSIK =================
b=np.pi/6.4 # satu langkah JL(s) = 0,491 dtk; musik jalan dibuat seirama langkahnya
bas(0,3.38,[45,52,49,52],b/1,.18); riff(0,3.38,b/2,[69,0,73,76,0,73,71,0],.13); riff(b/2,3.38,b,[64,69],.07); sting(.95,(57,61,64,69),.16)
bas(3.45,5.1,[40,45,39,44],.24,.18); riff(3.45,5.1,.24,[57,60,58,57],.12); cut(5.12,5.2,.02)
place(M,pad([45,51,57,60],1.2,700),5.2,.26); [place(M,tuba(m,.3),t,.2) for m,t in((40,5.4),(39,5.8),(38,6.1))]; cut(6.33,6.6,.02)
mars(6.62,8.6,.245,(33,40,36,40)); riff(6.62,8.6,.245,G_,.14); stab([(8.3,(57,61,64,69),.3)],.2)
# ================= EFEK =================
[whip(f/30,.4) for f in(48,102,156,259)]; whip(198/30,.34); snap(.95,.5); P(whoosh(1.0,200,1800),7.6,.2)
P(ting(93,.8),.98,.3); P(bird(3100),1.9,.08); P(bird(3500),2.7,.06); langkah(1.62,3.35,6.4,.34)
P(ting(88,.6),3.78,.3); P(hmm(.5,118),4.0,.26); P(poof(300,.18),4.02,.26); P(crowd(1.0,900),4.1,.1)
P(angin(1.3),5.2,.34); P(boom()*1.4,6.33,.9); P(filt(noise(1.1),hi=420)*np.exp(-T(1.1)*3),6.34,.9)
P(deras(2.5),6.45,.3); [P(step(),6.5+i*.09,.3) for i in range(6)]; [P(hmm(.35,f),t,.16) for t,f in((7.2,110),(7.5,142),(7.9,98))]; P(crowd(1.6,900),7.0,.14)
simpan([0,3.4,5.12,6.6,9.0],{0:.8,5.12:.8})
