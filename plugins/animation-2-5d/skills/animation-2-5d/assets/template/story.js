// story.js: film mini "Payung" (6 shot, 9 detik). Ganti ceritanya, pertahankan cara menulisnya.
// Potongannya sengaja rapat supaya semua teknik muat dalam 9 detik. Film sungguhan: satu gambar minimal 2 detik (references/camera-motion.md, bagian Tempo).
import { M, clamp, lerp, ramp, sin, abs, J, mixL, kv, q, E, pop, ring, kick, dip, cam, K, m, Bk, JL, balon, TX, bunga, ikut, lajur, potret, film, idleMotion, cameraOrbit, reactionBeat, shotVariation, cameraShake, cameraDrone, cameraTruck, cameraDolly, cameraDiagonalTracking, cameraCrane } from './director.js';
import { SIANG, MENDUNG, HUJAN } from './lighting.js';
import { UTAMA } from './toon.js'; // tokoh utama dari main-character.js

// ---------- waktu: [id shot, frame mulai], 30 frame per detik. Potongan jatuh 0-3 frame sebelum kata pertamanya ----------
export const TOTAL = 270;
const ST = [["1A", 0], ["1B", 48], ["2A", 102], ["2B", 156], ["3A", 198], ["3B", 259]];
/** cara masuk tiap shot: W = kamera disentak ke arah [x, y], Z = tembus maju, tanpa entri = potongan biasa */
const TR = { '1B': ['W', 1, 0], '2A': ['W', 1, 0], '2B': ['W', 0, -1], '3A': ['Z'], '3B': ['W', -1, 0.2] };

// ---------- tokoh: satu objek per orang, dipakai di semua shot supaya tidak pernah berubah ----------
const KAMU = { ...UTAMA, hr: 'payung', R: 'pegangEs', L: 'down' };
const PAKDE = { cloth: '#e0912f', pant: '#4a4460', skin: '#c98a5e', hat: 'cap', cap: '#2f8f86', apron: '#f4efe2', shoe: '#2b2140' };
const SARUNG = { cloth: '#f7f4ea', pant: '#c98a5e', skin: '#c98a5e', hat: 'bald', bx: 'singlet', mid: 'sarung', stache: '#e8e4da', shoe: '#7a4a2c' };
const OJOL = { cloth: '#14ad38', pant: '#2b2f45', skin: '#d99a6c', hat: 'none', h1: 'helm', hb: 'hbO', bx: 'ojolBx', shoe: '#2b2140' };
const W1 = { cloth: '#ef7f5a', pant: '#4a4460', hat: 'hair', hair: '#5a3b2a', skin: '#e2a878', seed: 7 }, W2 = { cloth: '#6f8fe0', pant: '#3b3f5e', hat: 'hair', hair: '#2a2230', skin: '#d99a6c', specs: 1, seed: 4 };

// ---------- lokasi: isi world.p yang dipakai beberapa shot ----------
const WARUNG = { gerobak: { p: [3.3, 0.12, -11.05], r: [0, -0.45, 0] }, bangkuB: { p: [4.3, 0.12, -7.6], r: [0, -1.35, 0] } };
const PARKIR = { motorA: { p: [-3.9, 0, -8.6], r: [0, 0.3, 0] }, mobilB: { p: [-5.0, 0, -14] }, mobilG: { p: [-8.45, 0, -6], r: [0, Math.PI, 0] }, angkot: { p: [-8.4, 0, -17], r: [0, Math.PI, 0] } };
const JLN = { ...WARUNG, ...PARKIR, motorC: { p: [-2.2, 0.12, -9.4], r: [0, 2.2, 0] }, kardusG: { p: [4.6, 0.12, -9.2], r: [0, 0.6, 0] } };

// ---------- adegan: s = detik film. Kembalikan cam, foc (titik fokus), ap (blur), act (kartu), world ----------
/** 1A ditulis sebagai fungsi waktu supaya 3B bisa menyambung ke sini (loop) */
const S1A = (s) => { const t = 0.95; return { // t = saat kata "payung"
  cam: K(s, [[-0.4, cam([0.75, 1.3, -1.2], [0.62, 1.2, -9], 40, 2)], [t - 0.06, cam([0.7, 1.34, -1.8], [0.62, 1.22, -9], 40, 3), 'halus'], [t + 0.12, cam([0.6, 1.62, -3.0], [0.6, 1.5, -9], 40, -2), 'snap'], [1.7, cam([0.6, 1.62, -3.15], [0.6, 1.5, -9], 40, 0), 'lin']]),
  foc: [0.6, 1.4, -6], ap: 0.0016, shake: cameraShake(s, t, 0.01), sh: [0.6, 0, -8], world: { p: { ...JLN, ...bunga(1.55, 0.45, -2.75, 0.3, 0.6) } },
  act: [m({ ...KAMU, expr: s < t ? 'santai' : 'jumawa', py: q(4 * sin(s * 2.4) + 9 * ring(s, t, 2.2, 3)), cr: q(14 * dip(s, t, 7)) }, [0.6, 0.12, -6]), ...TX('TADAA!', [0.6, 2.5, -6.3], 0.46, '#ffd23a', s - t, 0.55)] }; };
const N = {
  // 1A "Kamu bawa payung," Kamera maju pelan lalu menyentak dekat tepat di kata "payung".
  '1A': (f, l, s) => S1A(s),
  // 1B "padahal lagi panas terik." Jalan di trotoar, kamera mundur seirama langkah. Dua orang di pinggir menoleh mengikuti.
  '1B': (f, l, s) => { const z = -15.2 + 1.35 * (s - 1.6), j = JL(s), lihat = (px, pz) => q(clamp((0.85 - px) * 0.5 + (z - pz) * 0.35, -1, 1)); return {
    cam: cam([1.0 + 0.05 * sin(s * 3.2), 1.15 + 0.012 * abs(sin(s * 6.4)), z + 5.2], [0.72, 1.12, z - 1.5], 42, 1.2 * sin(s * 3.2)),
    foc: [0.85, 1, z], ap: 0.0014, sh: [0.8, 0, -14], world: { p: { ...PARKIR, ...bunga(2.2, 0.5, z + 3.4, 0.3, 0.75) } },
    act: [m({ ...KAMU, expr: 'santai', ...j, wa: 0, py: q(3 * sin(s * 6.4)) }, [0.85, 0.12, z]), m({ ...W1, expr: 'kepo', L: 'down', R: 'down', ...idleMotion(s, 3, 0.7), look: lihat(2.5, -13.2), facing: q(0.8 * lihat(2.5, -13.2)) }, [2.5, 0.12, -13.4]), m({ ...W2, expr: 'bingung', L: 'hip', R: 'down', look: lihat(-1.2, -14.4), facing: q(0.8 * lihat(-1.2, -14.4)) }, [-1.2, 0.12, -14.8])] }; },
  // 2A "Semua orang ngeliatin." Warung kopi. Fokus pindah dari gelas kopi di depan ke tiga bapak.
  '2A': (f, l, s) => { const n = clamp(pop(s, 3.75, 0.2, 1.5), 0, 1.1); return {
    cam: K(s, [[3.4, cam([0.85, 1.3, -4.7], [2.3, 1.24, -10.4], 43, -2)], [5.2, cam([1.15, 1.32, -5.3], [2.4, 1.26, -10.4], 42, 0), 'lin']]),
    foc: [2.6, 1, -9.8], ap: 0.0013, sh: [2.6, 0, -9.5], world: { p: { ...JLN, ...bunga(0.55, 0.3, -7.4, 0, 0.6, 'rumputD') } },
    act: [m({ ...PAKDE, expr: 'kepo', L: 'down', R: 'up', facing: q(-0.6 * n), look: q(-n) }, [3.3, 0.3, -12.0]), m({ ...SARUNG, expr: s < 3.8 ? 'santai' : 'kepo', L: 'down', R: 'hold', hr: 'kopi', facing: q(-0.6 * n), look: q(-n), cr: q(-10 * dip(s, 3.75, 9)) }, [2.0, 0.12, -9.8]), m({ ...OJOL, expr: 'songong', L: 'hip', R: 'down', facing: q(-0.5 * n), look: q(-n) }, [3.1, 0.12, -9.4]),
      ...balon('PANAS GINI,\nBUAT APA?', [2.1, 2.45, -9.3], 0.5, s - 4.0, { n: 1 + Math.floor((s - 4.0) / 0.2), f: -0.6, z: 104 })] }; },
  // 2B "Terus..." Dari bawah, menengadah: awan berlari dan langit menggelap di belakang mukanya.
  '2B': (f, l, s) => { const u = E(s, 5.3, 6.3), g = s > 6.33 && s < 6.4 ? 1 : 0; return {
    cam: K(s, [[5.2, cam([0.95, 0.42, -3.4], [0.6, 1.9, -6.4], 48, 5)], [6.6, cam([0.86, 0.36, -3.7], [0.6, 2.0, -6.4], 47, 2), 'lin']]),
    foc: [0.6, 1.5, -6], ap: 0.0012, shake: kick(s, 6.33, 0.014, 0.35), sh: [0.6, 0, -8], light: { ...mixL(SIANG, MENDUNG, u), ex: lerp(0.8, 0.92, u) + 0.5 * g }, world: { p: JLN, t: 30 + s + 60 * u },
    act: [m({ ...KAMU, expr: s < 5.7 ? 'ramah' : s < 6.33 ? 'bingung' : 'oh', look: q(0.6 * sin(s * 3)), headTilt: q(-5 * u) }, [0.6, 0.12, -6]), ...TX('JEGERR!', [0.6, 3.0, -6.4], 0.62, '#ffffff', s - 6.35, 0.4)] }; },
  // 3A "sekarang mereka ikut semua." Hujan. Semua berdesakan di bawah satu payung, kamera naik seperti drone.
  // Shot istimewa: HUJAN = MENDUNG + jalan basah yang memantul. Preset lain dan aturan pakainya di references/style.md, bagian "Shot istimewa".
  '3A': (f, l, s) => { const u = E(s, 7.1, 8.5), R_ = [[PAKDE, -0.42, -0.5, 1], [SARUNG, 1.55, -0.55, -1], [OJOL, -0.62, 0.15, 1], [W1, 1.75, 0.1, -1], [W2, 0.1, -0.75, 1]]; return {
    cam: K(s, [[6.6, cam([0.62, 1.35, -1.6], [0.6, 1.3, -7], 41, -1)], [7.1, cam([0.62, 1.4, -1.9], [0.6, 1.3, -7], 41, 0), 'out'], [8.7, cam([1.9, 5.6, 1.6], [0.1, 0.4, -8.6], 42, 2), 'halus']]),
    foc: [0.6, 1.2, -6], ap: lerp(0.0014, 0.0006, u), light: HUJAN, sh: [0.6, 0, -8], world: { p: JLN, ant: [...lajur(-5.0, -19, 6, 0, 3), ...lajur(-8.42, -22, 5, Math.PI, 7)], hujan: 1, pusat: [0.6, 0, -4], malam: 0.7 },
    act: [m({ ...KAMU, expr: 'jumawa', py: q(3 * sin(s * 3)) }, [0.6, 0.12, -6]), ...R_.map(([o, x, z, d], i) => { const t = 6.62 + i * 0.09, k = M.easeOut(ramp(s, t - 0.3, t)); return m({ ...o, expr: i % 2 ? 'nyengir' : 'relief', L: 'cross', R: 'cross', facing: 0.5 * d, lean: q(7 * d), headTilt: q(5 * d + ikut(i, 0.4)), cr: q(18 + 10 * dip(s, t, 7)) }, [0.6 + (x - 0.6) * (1 + 1.4 * (1 - k)), 0.12, -6 + z]); })] }; },
};
/** Adegan di luar film. THUMB: isi penting di kotak tengah (y 420-1500 dari 1920), sepertiga atas untuk judul */
const LAIN = {
  THUMB: () => ({ cam: cam([0.7, 1.5, -1.95], [0.6, 2.2, -9], 43, -2), foc: [0.6, 1.2, -6], ap: 0.0008, hand: 0, sh: [0.6, 0, -8], world: { p: JLN }, act: [m({ ...KAMU, expr: 'jumawa', na: 1, blink: 0 }, [0.6, 0.12, -6]), m({ ...SARUNG, expr: 'kepo', facing: -0.7, look: -1, na: 1, blink: 0, L: 'down', R: 'hold', hr: 'kopi' }, [1.5, 0.12, -7.2]), m({ ...OJOL, expr: 'kepo', facing: 0.7, look: 1, na: 1, blink: 0 }, [-0.35, 0.12, -7.2])] }),
  UTAMA: potret({ ...UTAMA, expr: 'ramah' }), KAMU: potret({ ...KAMU, expr: 'ramah' }), BELAKANG: potret(Bk({ ...KAMU, hr: undefined })), PAKDE: potret({ ...PAKDE, expr: 'smile', L: 'hip', R: 'down' }), SARUNG: potret({ ...SARUNG, expr: 'smile', L: 'down', R: 'hold', hr: 'kopi' }), OJOL: potret({ ...OJOL, expr: 'nyengir', L: 'down', R: 'up' }),
};
export const { SHOTS, shotAt, camAt, dofAt, lightFor, actorsAt, worldAt } = film({ TOTAL, ST, TR, N, loop: '3B', lain: LAIN });
