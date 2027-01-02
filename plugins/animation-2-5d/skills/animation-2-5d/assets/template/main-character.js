// main-character.js: tokoh utama milik channel ini. Satu berkas, bisa dibawa ke film berikutnya: start.py --tokoh main-character.js
// Isi di bawah hanya contoh cara menulis. Ganti seluruhnya sesuai prompt pemilik film (references/main-character.md), lalu lihat hasilnya: python3 tools/character.py
// Digabung di belakang pustaka, jadi semua alat gambar bisa dipakai langsung. story.js mengambilnya dengan: import { UTAMA } from './toon.js'

/** prompt = kata-kata pemilik film, tidak diubah. ciri = tiga sampai lima hal yang selalu ada di setiap shot */
export const PROFIL = { nama: 'Kamu', prompt: '', sifat: 'Tidak pernah ragu.', ciri: ['kaos bola-bola', 'payung merah', 'rambut acak'] };

/** Baju: digambar di dalam siluet badan. o.back = tampak belakang */
HOOK.kaosBola = (p, x, o) => { for (const [a, b] of [[-54, 560], [18, 548], [70, 610], [-20, 632], [-72, 672], [40, 690]]) p.ell(x + a, b, 15, 15, '#fff3df', 0); krah(p, x, o, mul(o.cloth, [0.66, 0.6, 0.76])); };

/** Tokohnya. Dipakai di semua shot dengan { ...UTAMA, expr: 'kepo' } */
export const UTAMA = { cloth: '#2f9f8f', pant: '#4a5578', skin: '#d99a6c', hat: 'none', h1: 'rambut', hb: 'rambutB', rb: 'A', bx: 'kaosBola', mid: 'panjangKets', ks: ['#2b2140', '#ffffff', '#e2473f'] };
