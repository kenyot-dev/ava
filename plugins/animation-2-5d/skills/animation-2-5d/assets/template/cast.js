// cast.js: gambar khusus film ini. Digabung di belakang pustaka, jadi semua alat pustaka bisa dipakai langsung: p.poly, p.ell, p.stroke, curve, rrect, ellPts, withT, txt, mul, mix, INK.
// Kanvas 1000 x 1000, tengah badan x = 500, telapak kaki y = 975, 1 unit = 2,25 mm. Habis menambah gambar, lihat hasilnya: python3 tools/catalog.py

/** Benda di tangan: (p, x, y, s, o) = titik tangan, s = -1 kiri, 1 kanan. Dipakai lewat hr / hl. Payung menaungi kepala, py = miring */
HOOK.payung = (p, x, y, s, o) => withT(p, x, y, (o.py || 0) - 7 * s, 1, 1, () => {
  const Y = y - 430, C = o.payungC || ["#e2473f", "#fff3df"]; p.stroke([[x, y + 60], [x, Y - 122]], 22); p.stroke([[x, y + 60], [x, Y - 122]], 9, "#c9d3e6"); p.stroke(curve([x, y + 56], [x - 4, y + 104], [x - 40, y + 92], 8), 24); p.stroke(curve([x, y + 56], [x - 4, y + 104], [x - 40, y + 92], 8), 11, "#8a5a34");
  const kubah = ellPts(x, Y + 120, 290, 226, 180, 360), tepi = [];
  for (let i = 5; i >= 0; i--) { const a = x - 290 + i * 96.7; tepi.push(...curve([a + 96.7, Y + 120], [a + 48, Y + 82], [a, Y + 120], 6)); }
  const q = [...kubah, ...tepi]; p.gradFill(q, C[0], mul(C[0], [0.66, 0.6, 0.7]), DEF_LIGHT);
  p.clip(q, () => { for (const [a, b] of [[-1, 0], [1, 2], [-3, -2]].map((v) => v.map((n) => n * 96.7))) p.poly([[x, Y - 110], [x + a, Y + 130], [x + (b || 0) , Y + 130]], C[1], 0); for (let i = -2; i <= 2; i++) p.stroke(curve([x, Y - 104], [x + i * 78, Y - 20], [x + i * 96.7, Y + 122], 10), 6, "rgba(36,23,38,.45)"); });
  p.poly(q, null, 13);
});
/** Pakaian badan: (p, x, o). Digambar di dalam siluet badan, dipakai lewat bx */
HOOK.kaosBola = (p, x, o) => { for (const [a, b] of [[-54, 560], [18, 548], [70, 610], [-20, 632], [-72, 672], [40, 690]]) p.ell(x + a, b, 15, 15, "#fff3df", 0); krah(p, x, o, mul(o.cloth, [0.66, 0.6, 0.76])); };
/** Ekspresi baru: gabungan mata, alis [kiri, kanan], mulut yang sudah ada */
FACE.jumawa = { eye: ["lid", "lid"], brow: [-7, -9], mouth: "smirk" };
