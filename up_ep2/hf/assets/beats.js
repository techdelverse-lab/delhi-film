// EP2 beats for lines 16-99 (69 s → end). Loaded after the main script: uses tl, el, $, P, M, label, VB.
(() => {
const WD = window.WORDS_V1 || window.WORDS || [];
window.__chapNew = window.__chapNew || []; window.__late = window.__late || [];
const W = (id, sub, fb) => { const w = WD.find(x => String(x.id) === String(id) && x.w.includes(sub)); return w ? w.t : fb; };
const phL = $('phL'), txL = $('txL');

// ---------- DOM helpers ----------
function div(cls, html, css, parent = txL) { const d = document.createElement('div'); if (cls) d.className = cls; if (html != null) d.innerHTML = html; if (css) d.style.cssText = css; d.style.visibility = 'hidden'; d.style.opacity = 0; parent.appendChild(d); return d; }
function show(e, t0, t1, from = {y: 30}, d = .5) {
  tl.fromTo(e, {autoAlpha: 0, ...from}, {autoAlpha: 1, x: 0, y: 0, scale: 1, duration: d, ease: 'power3.out', immediateRender: false}, t0);
  if (t1 != null) tl.to(e, {autoAlpha: 0, duration: .35}, t1);
  return e;
}
const KBS = [[{scale: 1.04}, {scale: 1.18}], [{scale: 1.2}, {scale: 1.05}], [{scale: 1.14, xPercent: 3}, {scale: 1.14, xPercent: -3}],
  [{scale: 1.14, xPercent: -3}, {scale: 1.16, xPercent: 3}], [{scale: 1.06, yPercent: 2}, {scale: 1.2, yPercent: -2}]];
let SI = 0;
// photo shot: src = AI key or 'real/<key>.jpg'. out: 'cut' (hidden after the next shot covers it) or 'fade' (fades to reveal the map/card below)
function shot(src, t0, t1, o = {}) {
  const real = src.startsWith('real/');
  const d = div('ph', `<img src="assets/${real ? src : 'img/' + src + '.jpg'}"><div class="shade"${o.shade ? ` style="background:${o.shade}"` : ''}></div>${real ? '' : '<div class="ai">AI ILLUSTRATION</div>'}${o.credit ? `<div class="cred">Photo: ${o.credit}</div>` : ''}`, 'position:absolute;inset:0;overflow:hidden', phL);
  const [a, b] = o.kb || KBS[SI++ % KBS.length];
  tl.fromTo(d, {autoAlpha: 0}, {autoAlpha: 1, duration: o.fin ?? .6, ease: 'power1.inOut', immediateRender: false}, t0);
  tl.fromTo(d.querySelector('img'), a, {...b, duration: t1 - t0 + 1, ease: 'none'}, t0);
  if (o.out === 'fade') tl.to(d, {autoAlpha: 0, duration: o.fout ?? .6, ease: 'power1.inOut'}, t1);
  else tl.set(d, {autoAlpha: 0}, t1 + .9);
  return d;
}
const tag = (kick, head, t0, t1, top = 640, size = 92) => show(div('tag', `<div class="kick" style="position:relative">${kick}</div><div class="tagh" style="font-size:${size}px">${head}</div>`, `position:absolute;left:110px;top:${top}px`), t0, t1, {x: -40});
const stamp = (yr, t0, t1, top = 250) => show(div('stamp', yr, `position:absolute;left:100px;top:${top}px`), t0, t1, {scale: 1.25});
const chip = (text, t0, t1, left = 110, top = 120, bg) => show(div('chip', text, `position:absolute;left:${left}px;top:${top}px${bg ? ';background:' + bg : ''}`), t0, t1, {y: -20});
const scrim = (t0, t1, a = .55) => show(div('', '', `position:absolute;inset:0;background:rgba(4,6,14,${a})`), t0, t1, {}, .4);

// ---------- map helpers ----------
const G = () => el('g', {opacity: 0}, $('gLabels'));
const mshow = (g, t0, t1, d = .4) => { tl.to(g, {opacity: 1, duration: d}, t0); if (t1 != null) tl.to(g, {opacity: 0, duration: .3}, t1); return g; };
function mtext(g, x, y, text, size, color = '#fff', anchor = 'middle', fam) {
  const t = el('text', {x, y, 'font-size': size, fill: color, 'text-anchor': anchor, 'font-family': fam || 'Noto Sans, Noto Sans Devanagari', 'font-weight': fam ? 400 : 700, style: `paint-order:stroke;stroke:#070b16;stroke-width:${size * .18}`}, g);
  if (fam) t.setAttribute('letter-spacing', size * .06);
  t.textContent = text; return t;
}
const XY = p => typeof p === 'string' ? M.cities[p] : P(p[0], p[1]);
function pin(g, p, r, color = '#ff9f1c') { const [x, y] = XY(p); el('circle', {cx: x, cy: y, r, fill: '#fff', stroke: color, 'stroke-width': r * .5}, g); return [x, y]; }
function ring(p, r0, r1, t, color = '#ffe38a', w = 1.2, dur = 1.2) {
  const [x, y] = XY(p); const c = el('circle', {cx: x, cy: y, r: r0, fill: 'none', stroke: color, 'stroke-width': w, opacity: 0}, $('gCities'));
  tl.fromTo(c, {attr: {r: r0}, opacity: 1}, {attr: {r: r1}, opacity: 0, duration: dur, ease: 'power2.out', immediateRender: false}, t);
}
let AN = 0;
function arrow(g, p0, p1, t, dur, color = '#ffb547', w = 2, bend = .18, dash) {
  const [x0, y0] = XY(p0), [x1, y1] = XY(p1); const mx = (x0 + x1) / 2, my = (y0 + y1) / 2, dx = x1 - x0, dy = y1 - y0;
  const cx = mx - dy * bend, cy = my + dx * bend;
  const p = el('path', {d: `M${x0},${y0} Q${cx},${cy} ${x1},${y1}`, fill: 'none', stroke: color, 'stroke-width': w, 'stroke-linecap': 'round', id: 'r_arr' + (AN++), filter: 'url(#glow2)'}, g);
  const L = p.getTotalLength(); p.style.strokeDasharray = L; p.style.strokeDashoffset = L;
  tl.to(p, {strokeDashoffset: 0, duration: dur, ease: 'power1.inOut'}, t);
  if (dash) tl.set(p, {strokeDasharray: dash}, t + dur + .02);
  const ang = Math.atan2(y1 - cy, x1 - cx) * 180 / Math.PI, s = w * 3.2;
  const h = el('path', {d: `M0,0 L${-s},${-s * .6} L${-s},${s * .6} Z`, fill: color, transform: `translate(${x1},${y1}) rotate(${ang})`, opacity: 0}, g);
  tl.to(h, {opacity: 1, duration: .15}, t + dur - .1);
  return p;
}
const statePath = n => M.states.find(s => s.name === n).d;
function overlay(d, fill, parent = $('gUP'), extra = {}) { return el('path', {d, fill, stroke: 'none', opacity: 0, ...extra}, parent); }
function mapIn(t, vb, dur) { tl.set('#mapL', {autoAlpha: 1}, t); if (dur) tl.to('#map', {attr: {viewBox: vb}, duration: dur, ease: 'power2.inOut'}, t); else tl.set('#map', {attr: {viewBox: vb}}, t); }
const mapOut = t => tl.set('#mapL', {autoAlpha: 0}, t);
const vbMove = (vb, t, dur, ease = 'power2.inOut') => tl.to('#map', {attr: {viewBox: vb}, duration: dur, ease}, t);
const V = {
  nb: '20 250 1400 788', up: '150 335 1000 563', north: '40 420 1300 731', ghazni: '-200 102 1156 650', west: '330 470 420 236',
  east: '600 560 420 236', awadh: '620 560 230 129', upE: '420 420 700 394', india: '-1150 -30 2900 1631', mini: '470 385 460 432'
};

// ========== 16 wheat & sugarcane (69.4) ==========
tl.to(['#l_sangam', '#d_prayag', '#l_prayag', '#up'], {opacity: 0, duration: .3}, 69.5);
shot('fields', 69.2, 73.3, {fin: .9, out: 'fade'});
chip('गेहूँ · गन्ना · No. 1', W(16, 'गेहूँ', 71.0), 73.0);
// ========== 17 neighbours (73.5) ==========
tl.set('#up', {opacity: 1}, 73.2); tl.set(['#r_gandak', '#r_son', '#r_betwa', '#r_chambal', '#r_gomti', '#r_ghaghara'], {opacity: .35}, 73.2);
mapIn(73.2, V.nb);
vbMove('60 280 1300 731', 73.3, 11, 'none');
{
  const g = G(), nb = ['Uttarakhand', 'Himachal Pradesh', 'Haryana', 'Rajasthan', 'Madhya Pradesh', 'Chhattisgarh', 'Jharkhand', 'Bihar'];
  const lab = {Uttarakhand: [79.3, 30.2], 'Himachal Pradesh': [77.2, 31.9], Haryana: [76.2, 29.2], Rajasthan: [74.2, 26.6], 'Madhya Pradesh': [78.3, 23.6], Chhattisgarh: [82.0, 21.6], Jharkhand: [85.4, 23.7], Bihar: [85.8, 25.9]};
  const tD = W(17, 'Delhi', 75.1), t8 = W(17, 'आठ', 75.9), tN = W(17, 'Nepal', 77.1);
  const dP = overlay(statePath('Delhi'), '#ff4f8b', g); tl.to(dP, {opacity: 1, duration: .3}, tD);
  const [dx, dy] = P(77.1, 28.62); mtext(g, dx - 8, dy + 3, 'DELHI', 22, '#ff9cc0', 'end', 'Cond');
  nb.forEach((n, i) => {
    const o = overlay(statePath(n), '#3e62d6', g, {stroke: '#9fb4ff', 'stroke-width': 1.4, 'vector-effect': 'non-scaling-stroke'});
    tl.fromTo(o, {opacity: 0}, {opacity: .55, duration: .25, immediateRender: false}, t8 + i * .13);
    const [x, y] = P(...lab[n]); const tx = mtext(g, x, y, n.toUpperCase(), 24, '#dfe6ff', 'middle', 'Cond'); tx.setAttribute('opacity', 0);
    tl.to(tx, {opacity: 1, duration: .25}, t8 + i * .13);
  });
  tl.to('#c_Nepal', {attr: {fill: '#4b67c9'}, duration: .4}, tN);
  const [nx, ny] = P(83.6, 28.4); const nt = mtext(g, nx, ny, 'NEPAL', 28, '#fff', 'middle', 'Cond'); nt.setAttribute('opacity', 0); tl.to(nt, {opacity: 1, duration: .3}, tN);
  mshow(g, 73.4, 77.7, .1);
  tl.to('#c_Nepal', {attr: {fill: '#2a3a6a'}, duration: .4}, 77.7);
}
chip('पड़ोसी: Delhi + 8 states + Nepal', 74.0, 77.6);
// ========== 18 regions (77.9) ==========
vbMove(V.up, 77.75, 1.4);
{
  const g = G();
  const R = [['पश्चिमी UP', 77.85, 29.35, 'पश्चिमी', '#ffd27a'], ['BRAJ', 77.75, 27.35, 'Braj', '#ff9cc0'], ['ROHILKHAND', 79.4, 28.55, 'Rohilkhand', '#9df0b5'],
    ['AWADH', 81.25, 26.95, 'Awadh', '#ffb547'], ['PURVANCHAL', 83.0, 26.15, 'Purvanchal', '#8fd3ff'], ['BUNDELKHAND', 79.6, 25.2, 'Bundelkhand', '#ffcf9a']];
  R.forEach(([t, lon, lat, w, c], i) => {
    const [x, y] = P(lon, lat); const tx = mtext(g, x, y, t, t.includes('UP') ? 26 : 30, c, 'middle', t.includes('UP') ? null : 'Cond'); tx.setAttribute('opacity', 0);
    const tt = W(18, w, 79.6 + i * .9);
    tl.fromTo(tx, {opacity: 0, attr: {y: y + 8}}, {opacity: 1, attr: {y}, duration: .35, immediateRender: false}, tt - .05);
  });
  mshow(g, 77.9, 87.8, .1);
}
// ========== 19 food (85.1) ==========
shot('food', 85.0, 88.0, {out: 'fade', fout: .4});
mapOut(85.7);
chip('बोली अलग · खाना अलग · अंदाज़ अलग', 85.5, 87.8);

// ---------- chapter cards ----------
function chapter(n, k, h, t, d = 2.6) {
  // card plays on the overlay timeline in new time, over the start of the next line: no pause in the narration
  const c = div('chapc', `<div class="k">CHAPTER ${n}</div><div class="h">${h}</div><div class="s">${k}</div>`, 'position:absolute;inset:0;z-index:5');
  window.__late.push((T, f) => { const a = f(t) - .15, D = 2.1;
    T.fromTo(c, {autoAlpha: 0}, {autoAlpha: 1, duration: .25, immediateRender: false}, a);
    T.fromTo(c.querySelector('.h'), {scale: 1.12, opacity: 0}, {scale: 1, opacity: 1, duration: .7, ease: 'power3.out', immediateRender: false}, a + .05);
    T.to(c, {autoAlpha: 0, duration: .35}, a + D);
    window.__chapNew.push([a, a + D + .35]); });
}
chapter(2, '1000 – 1194', 'Kannauj की लड़ाई', 88.1, 3.0);
// ========== 20 rewind to 1000 (91.1) ==========
{
  const c = div('chapc', `<div class="k" style="top:300px;letter-spacing:.08em">समय में पीछे</div><div class="h" style="font:400 260px Cond;color:#ffb547;top:380px"><span id="rewv">2025</span></div>`, 'position:absolute;inset:0;background:radial-gradient(ellipse at center,#1f1636,#05060d 75%)');
  tl.fromTo(c, {autoAlpha: 0}, {autoAlpha: 1, duration: .3, immediateRender: false}, 91.0);
  tl.to(c, {autoAlpha: 0, duration: .5}, 95.3);
}
// ========== 21 Kannauj (95.5) ==========
shot('kannauj', 95.3, 99.0, {out: 'fade', fout: .5});
tag('सन 1000 के आसपास', 'KANNAUJ', 96.2, 98.8, 640, 150);
// ========== 22 triangular struggle (99.0) ==========
mapIn(98.9, V.north); vbMove('60 380 1240 698', 99.0, 6.8, 'none');
{
  const g = G(); const K = 'Kannauj';
  const [kx, ky] = pin(g, K, 7); mtext(g, kx, ky - 16, 'KANNAUJ', 30, '#ffe38a', 'middle', 'Cond');
  const t3 = W(22, 'तीन', 99.65);
  const POW = [[[73.8, 25.8], 'PRATIHARA', '#ff7a7a', 'पश्चिम'], [[87.0, 24.6], 'PALA', '#7ad1ff', 'पूरब'], [[77.4, 21.6], 'RASHTRAKUTA', '#9df0b5', 'दक्षिण']];
  POW.forEach(([p, n, c, s], i) => {
    const [x, y] = P(...p); const gg = el('g', {opacity: 0}, g);
    el('circle', {cx: x, cy: y, r: 9, fill: c}, gg); const up_ = i === 2; mtext(gg, up_ ? x - 20 : x, up_ ? y + 10 : y + 40, n, 30, c, up_ ? 'end' : 'middle', 'Cond'); mtext(gg, up_ ? x - 20 : x, up_ ? y + 38 : y + 68, s, 20, '#fffa', up_ ? 'end' : 'middle');
    tl.to(gg, {opacity: 1, duration: .3}, t3 + i * .35);
    arrow(g, p, [79.85, 27.0], t3 + .3 + i * .35, 1.2, c, 4, i === 1 ? -.15 : .15);
  });
  ring(K, 6, 60, W(22, 'Kannauj', 100.7), '#ffe38a', 3);
  ring(K, 6, 60, W(22, 'triangular', 104.4), '#ffe38a', 3);
  const tt = mtext(g, 980, 470, 'TRIANGULAR STRUGGLE', 46, '#ffb547', 'middle', 'Cond'); tt.setAttribute('opacity', 0);
  tl.to(tt, {opacity: 1, duration: .3}, W(22, 'triangular', 104.4));
  mshow(g, 99.0, 106.0, .1);
}
// ========== 23 Mahmud 1018 (106.1) ==========
shot('raid', 105.9, 109.6, {out: 'fade', fout: .45});
stamp('1018', 106.3, 109.4); tag('Ghazni से', 'MAHMUD', W(23, 'Mahmud', 108.2), 109.4, 520, 110);
// ========== 24 Ghazni route (109.8) ==========
mapIn(109.5, V.ghazni); tl.set(['#r_gandak', '#r_son', '#r_betwa', '#r_chambal'], {opacity: 0}, 109.5);
{
  const g = G();
  const [gx, gy] = pin(g, 'Ghazni', 5, '#ff5d5d'); mtext(g, gx + 14, gy + 8, 'GHAZNI', 34, '#ff9a9a', 'start', 'Cond');
  arrow(g, 'Ghazni', 'Mathura', 109.7, 1.1, '#ff5d5d', 3.2, .12);
  const tM = W(24, 'Mathura', 109.8), tK = W(24, 'Kannauj', 110.6);
  const gm = el('g', {opacity: 0}, g); const [mx, my] = pin(gm, 'Mathura', 5); mtext(gm, mx - 12, my - 10, 'MATHURA', 30, '#fff', 'end', 'Cond'); tl.to(gm, {opacity: 1, duration: .2}, tM + .1);
  ring('Mathura', 4, 40, tM + .2, '#ff5d5d', 2.4);
  arrow(g, 'Mathura', 'Kannauj', tM + .3, .7, '#ff5d5d', 3.2, -.25);
  const gk = el('g', {opacity: 0}, g); const [kx, ky] = pin(gk, 'Kannauj', 5); mtext(gk, kx + 12, ky - 10, 'KANNAUJ', 30, '#fff', 'start', 'Cond'); tl.to(gk, {opacity: 1, duration: .2}, tK + .1);
  ring('Kannauj', 4, 40, tK + .2, '#ff5d5d', 2.4);
  arrow(g, 'Kannauj', 'Ghazni', W(24, 'वापस', 112.5) - .5, 1.3, '#ffd27a', 2.4, .22, '6 6');
  const tx = mtext(g, 330, 340, 'खज़ाना → वापस', 40, '#ffd27a'); tx.setAttribute('opacity', 0); tl.to(tx, {opacity: 1, duration: .3}, W(24, 'खज़ाना', 111.8));
  mshow(g, 109.6, 114.2, .1);
}
// ========== 25 Gahadavalas (114.0) ==========
shot('varanasi_old', 113.9, 117.9);
mapOut(114.6);
tag('फिर से संभाला', 'GAHADAVALA राजा', 114.6, 117.6, 640, 96);
chip('Kannauj + Varanasi', 115.6, 117.6);
// ========== 26 Chandawar 1194 (118.1) ==========
shot('battle', 117.9, 123.5, {out: 'fade', fout: .45});
stamp('1194', 118.3, 123.2); tag('Chandawar की लड़ाई', 'GHORI vs JAICHAND', W(26, 'Muhammad', 121.2), 123.2, 560, 96);
// ========== 27 Delhi sultans take over (123.7) ==========
mapIn(123.4, V.upE);
{
  const g = G(); const [dx, dy] = pin(g, 'Delhi', 5, '#2fd39a'); mtext(g, dx + 10, dy - 10, 'DELHI', 26, '#7ff0c3', 'start', 'Cond');
  const o = overlay(up.d, '#1f9e72', $('gUP')); tl.set('#up', {opacity: .9}, 123.4);
  tl.to(o, {opacity: .82, duration: 2.0, ease: 'power1.inOut'}, 124.6);
  ring('Delhi', 4, 120, 124.4, '#2fd39a', 3, 2.2);
  const tx = mtext(g, 800, 480, 'DELHI SULTANS', 44, '#7ff0c3', 'middle', 'Cond'); tx.setAttribute('opacity', 0); tl.to(tx, {opacity: 1, duration: .4}, 125.2);
  mshow(g, 123.5, 127.5, .1); tl.to(o, {opacity: 0, duration: .3}, 127.5);
}
chapter(3, '1194 – 1526', 'सल्तनत', 127.6, 2.8);
mapOut(127.9);
// ========== 28 Sultanate (130.6) ==========
shot('sultanate', 130.4, 133.9, {out: 'fade', fout: .45});
tag('अगले 200 साल', 'DELHI SULTANATE', 131.0, 133.7);
// ========== 29 Jaunpur 1394 (134.0) ==========
mapIn(133.8, V.up); vbMove(V.east, 134.2, 2.2);
{
  const g = G(); const tJ = W(29, 'Jaunpur', 135.6);
  const gj = el('g', {opacity: 0}, g); const [x, y] = pin(gj, 'Jaunpur', 3); mtext(gj, x, y - 9, 'JAUNPUR', 15, '#ffe38a', 'middle', 'Cond');
  tl.to(gj, {opacity: 1, duration: .3}, tJ); ring('Jaunpur', 2, 26, tJ + .1, '#ffe38a', 1.4);
  const disc = el('circle', {cx: x, cy: y, r: 34, fill: '#ff9f1c', opacity: 0}, $('gCities'));
  tl.to(disc, {opacity: .22, duration: 1}, tJ + .4); tl.to(disc, {opacity: 0, duration: .3}, 139.6);
  const s1 = mtext(g, x, y + 36, 'SHARQI SULTANATE', 18, '#ffb547', 'middle', 'Cond'); s1.setAttribute('opacity', 0); tl.to(s1, {opacity: 1, duration: .3}, W(29, 'Sharqi', 138.3));
  mshow(g, 134.0, 139.6, .1);
}
stamp('1394', 134.4, 139.4, 200);
// ========== 30-31 Jaunpur / Atala (139.7) ==========
shot('real/atala.jpg', 139.5, 147.6, {credit: 'Rangan Datta Wiki · CC BY-SA 4.0'});
mapOut(140.2);
tag('Jaunpur', 'SHIRAZ-E-HIND', W(30, 'Shiraz', 142.0) - .3, 143.7, 600, 120);
tag('आज भी खड़ी है', 'ATALA MASJID · 1408', 144.1, 147.4, 640, 96);
// ========== 32 Kabir (147.7) ==========
shot('loom', 147.5, 160.0, {out: 'fade', fout: .5});
tag('Varanasi का एक जुलाहा', 'KABIR', W(32, 'Kabir', 151.0) - .2, 152.0, 640, 150);
// ========== 33-34 doha (152.2) ==========
scrim(152.1, 159.8, .62);
show(div('quote', '“पोथी पढ़ि पढ़ि जग मुआ,<br>पंडित भया न कोय।”<div class="by">— कबीर</div>', 'position:absolute;left:0;right:0;top:330px'), 152.3, 159.7, {y: 20}, .7);
chip('सीधी बात · NO FILTER', 156.4, 159.7, 760, 760, '#ffd27a');
chapter(4, '1526 – 1720', 'Mughal', 160.0, 2.8);
// ========== 35 Panipat 1526 (163.0) ==========
shot('panipat', 162.8, 167.5, {out: 'fade', fout: .45});
stamp('1526', 163.1, 167.3); tag('Panipat', 'BABUR जीता', W(35, 'Babur', 165.4), 167.3, 560, 110);
// ========== 36-38 Agra, fort, Fatehpur Sikri (167.6) ==========
mapIn(167.3, V.up); vbMove(V.west, 167.5, 2.0); tl.to('#up', {opacity: .45, duration: 1.5}, 167.5);
{
  const g = G(); const ga = el('g', {opacity: 0}, g);
  const [ax, ay] = pin(ga, 'Agra', 3.2); mtext(ga, ax + 8, ay + 4, 'AGRA', 20, '#ffe38a', 'start', 'Cond');
  tl.to(ga, {opacity: 1, duration: .3}, W(36, 'Agra', 169.8) - .2 || 169.6); ring('Agra', 2, 30, 169.8, '#ffe38a', 1.6);
  const pc = mtext(g, ax, ay - 26, 'MUGHAL POWER CENTRE', 13, '#ffb547', 'middle', 'Cond'); pc.setAttribute('opacity', 0); tl.to(pc, {opacity: 1, duration: .3}, 169.9);
  tl.to(pc, {opacity: 0, duration: .3}, 170.7);
  // fort icon: red square bastion
  const gf = el('g', {opacity: 0}, g); el('rect', {x: ax - 7, y: ay - 22, width: 14, height: 10, fill: '#c0392b', stroke: '#ffcf9a', 'stroke-width': .8, rx: 1}, gf);
  mtext(gf, ax, ay - 27, 'AGRA FORT · लाल पत्थर', 11, '#ffcf9a'); tl.to(gf, {opacity: 1, duration: .3}, 171.2);
  const gs = el('g', {opacity: 0}, g); const [sx, sy] = pin(gs, 'Fatehpur Sikri', 2.6, '#ff4f8b'); mtext(gs, sx - 6, sy + 4, 'FATEHPUR SIKRI', 15, '#ff9cc0', 'end', 'Cond');
  tl.to(gs, {opacity: 1, duration: .3}, W(38, 'Fatehpur', 176.6) - .1);
  arrow(g, 'Agra', 'Fatehpur Sikri', 174.6, 1.0, '#ff9cc0', 1.2, .3);
  ring('Fatehpur Sikri', 2, 24, W(38, 'Fatehpur', 176.6), '#ff9cc0', 1.4);
  mshow(g, 167.6, 177.8, .1);
}
chip('AKBAR', 170.9, 177.6);
// ========== 39 Ilahabad (178.0) ==========
vbMove(VB.sangam, 177.7, 1.6);
{
  const g = G(); const [x, y] = pin(g, 'Prayagraj', 2.2);
  const t1 = mtext(g, x, y - 12, 'PRAYAG', 9, '#fff', 'middle', 'Cond');
  const gf = el('g', {opacity: 0}, g); el('rect', {x: x - 4, y: y + 4, width: 8, height: 6, fill: '#c0392b', stroke: '#ffcf9a', 'stroke-width': .5}, gf); mtext(gf, x + 7, y + 10, 'क़िला', 6.5, '#ffcf9a', 'start');
  tl.to(gf, {opacity: 1, duration: .3}, W(39, 'क़िला', 180.6));
  const t2 = mtext(g, x, y - 12, 'ILAHABAD', 11, '#ffe38a', 'middle', 'Cond'); t2.setAttribute('opacity', 0);
  tl.to(t1, {opacity: 0, duration: .3}, W(39, 'Ilahabad', 183.1) - .3); tl.to(t2, {opacity: 1, duration: .4}, W(39, 'Ilahabad', 183.1) - .15);
  ring('Prayagraj', 2, 16, W(39, 'संगम', 179.6), '#ffe38a', .8);
  mshow(g, 177.9, 184.3, .1);
}
tl.set(['#r_ganga', '#r_yamuna'], {opacity: 1}, 177.7);
// ========== 40-41 Tulsidas (184.2) ==========
shot('manuscript', 184.1, 191.9);
mapOut(184.8);
stamp('1574', 184.4, 191.4); tag('Ramcharitmanas · Awadhi में', 'TULSIDAS', 186.0, 191.5, 560, 120);
shot('chaupai', 191.7, 195.9);
chip('आज भी · लाखों घरों में', 192.2, 195.5);
// ========== 42-44 Shah Jahan, Taj (195.9) ==========
const taj = shot('real/taj.jpg', 195.7, 208.9, {credit: 'Yann (edit: King of Hearts) · CC BY-SA 4.0', kb: [{scale: 1.25, yPercent: 3}, {scale: 1.02, yPercent: 0}]});
tl.fromTo(taj.querySelector('img'), {filter: 'brightness(.25) blur(6px)'}, {filter: 'brightness(1) blur(0px)', duration: 1.4, ease: 'power2.inOut', immediateRender: false}, W(43, 'बना', 203.2) - .2);
tag('बेगम Mumtaz Mahal की याद में', 'SHAH JAHAN', 196.6, 200.9, 560, 110); stamp('1631', W(42, 'सोलह', 199.9), 201.4, 260);
tag('Yamuna किनारे', 'TAJ MAHAL', W(43, 'Taj', 203.6) - .1, 208.6, 640, 150);
chip('~20 साल लगे', W(44, 'बीस', 205.0), 208.6, 110, 120);
chip('दुनिया के 7 अजूबों में', W(44, 'सात', 207.3), 208.6, 420, 120, '#ff4f8b');
// ========== 45 decline (209.1) ==========
shot('decline', 208.9, 213.8, {out: 'fade', fout: .4});
tag('Aurangzeb के बाद', 'MUGHAL कमज़ोर', 209.4, 213.5);
chapter(5, '1722 – 1856', 'Awadh के Nawab', 213.8, 2.8);
// ========== 46 Awadh 1722 (216.8) ==========
mapIn(216.4, V.up); tl.set('#up', {opacity: .9}, 216.4);
{
  const g = G(); const [lx, ly] = M.cities.Lucknow;
  const cp = el('clipPath', {id: 'upclip'}, $('map').querySelector('defs')); el('path', {d: up.d}, cp);
  const rg = el('radialGradient', {id: 'awg'}, $('map').querySelector('defs'));
  el('stop', {offset: 0, 'stop-color': '#ffe38a', 'stop-opacity': .95}, rg); el('stop', {offset: 1, 'stop-color': '#ff9f1c', 'stop-opacity': 0}, rg);
  const aw = el('circle', {cx: lx + 20, cy: ly, r: 150, fill: 'url(#awg)', 'clip-path': 'url(#upclip)', opacity: 0}, $('gUP'));
  tl.to(aw, {opacity: 1, duration: 1}, 217.2); tl.to(aw, {opacity: 0, duration: .4}, 224.2);
  const t = mtext(g, lx + 30, ly - 50, 'AWADH', 40, '#fff', 'middle', 'Cond');
  mshow(g, 217.4, 224.2, .5);
}
stamp('1722', 216.9, 220.6, 200); tag('Governor', 'SAADAT KHAN', 217.6, 220.6, 640, 96);
// ========== 47 nawab court (220.9) ==========
shot('nawab_court', 220.7, 224.6, {out: 'fade', fout: .45});
tag('लगभग आज़ाद', 'AWADH के NAWAB', 221.2, 224.3);
// ========== 48 Faizabad → Lucknow 1775 (224.4) ==========
vbMove(V.awadh, 224.3, 1.2); tl.to('#up', {opacity: .45, duration: 1.0}, 224.3);
{
  const g = G();
  const [fx, fy] = pin(g, 'Faizabad', 1.6); mtext(g, fx, fy + 8, 'FAIZABAD', 7.5, '#fff', 'middle', 'Cond');
  const gl = el('g', {opacity: 0}, g); const [lx, ly] = pin(gl, 'Lucknow', 2.2, '#ff4f8b'); mtext(gl, lx, ly + 9, 'LUCKNOW', 9, '#ffe38a', 'middle', 'Cond');
  const cr = mtext(g, fx, fy - 6, '★ CAPITAL', 6.5, '#ffb547', 'middle', 'Cond');
  ring('Faizabad', 1.5, 12, W(48, 'Faizabad', 225.3), '#ffe38a', .7);
  tl.to(gl, {opacity: 1, duration: .3}, 228.0);
  arrow(g, 'Faizabad', 'Lucknow', 229.4, 1.3, '#ffb547', .9, -.25);
  tl.to(cr, {attr: {x: lx, y: ly - 6}, duration: 1.3, ease: 'power2.inOut'}, 229.4);
  ring('Lucknow', 2, 16, 230.9, '#ff4f8b', .8);
  mshow(g, 224.5, 232.1, .2);
}
stamp('1775', W(48, 'सत्रह', 226.4), 231.6, 200); chip('Nawab Asaf-ud-Daula', 228.0, 231.6, 110, 120);
// ========== 49-51 Bara Imambara (232.0) ==========
shot('famine_build', 231.9, 243.9);
mapOut(232.6);
stamp('1784', 232.2, 237.5, 200); tag('अकाल में रोज़गार', 'BARA IMAMBARA', W(49, 'Bara', 236.7) - .1, 243.4, 640, 120);
chip('दिन में बनाओ · रात में तोड़ो', 238.4, 243.4, 110, 120, '#ffd27a');
const q2 = div('quote', '“जिसको न दे मौला,<br>उसको दे आसफ़-उद-दौला”', 'position:absolute;left:0;right:0;top:360px;background:radial-gradient(ellipse at center,#2a1832,#070b16 70%);height:1080px;top:0;padding-top:360px');
show(q2, 243.7, 247.9, {}, .5);
// ========== 52 tehzeeb (248.1) ==========
shot('nawab_court', 247.9, 252.0, {kb: [{scale: 1.3, xPercent: -6}, {scale: 1.22, xPercent: -2}]});
tag('Lucknow की पहचान', 'तहज़ीब · पहले आप', 248.4, 251.6, 640, 96);
// ========== 53 kebab chikan kathak thumri (251.9) ==========
{
  const ts = [W(53, 'कबाब', 251.9), W(53, 'chikankari', 252.4), W(53, 'kathak', 253.2), W(53, 'thumri', 253.6)];
  const nm = ['KABAB', 'CHIKANKARI', 'KATHAK', 'THUMRI'], im = ['kebab', 'chikan', 'kathak', 'nawab_court'];
  ts.forEach((t, i) => {
    const s = shot(im[i], t - .1, i < 3 ? ts[i + 1] - .1 : 256.7, {fin: .2, kb: i === 3 ? [{scale: 1.1, xPercent: 4}, {scale: 1.2, xPercent: 6}] : undefined});
    show(div('cityn', nm[i], 'position:absolute;left:110px;top:700px'), t, i < 3 ? ts[i + 1] - .1 : 256.5, {x: -30}, .25);
  });
  chip('सब इसी दरबार में', 254.5, 256.5);
}
// ========== 54-55 annexation 1856 (256.9) ==========
const rc = shot('redcoats', 256.7, 266.3, {out: 'fade', fout: .6});
stamp('1856', 257.0, 263.8, 200); tag('Awadh पर British कब्ज़ा', 'WAJID ALI SHAH → CALCUTTA', 258.8, 263.8, 640, 80);
tl.to(rc.querySelector('img'), {filter: 'brightness(.35) saturate(.6)', duration: 1.2}, 264.0);
show(div('big2', 'एक साल बाद…', 'position:absolute;left:0;right:0;top:440px;text-align:center'), 264.3, 266.2, {scale: 1.1});
chapter(6, '1857', 'बगावत', 266.4, 2.8);
// ========== 56 Meerut (269.4) ==========
shot('mutiny', 269.2, 276.5, {out: 'fade', fout: .45});
show(div('stamp', '10 MAY 1857', 'position:absolute;left:100px;top:300px;font-size:170px'), 269.5, 272.6, {scale: 1.2});
tag('', 'MEERUT', W(56, 'Meerut', 271.4) || 271.4, 272.6, 520, 150);
chip('सिपाहियों की बगावत', 273.0, 276.2);
// ========== 57-59 spread, Ballia, Kanpur (276.6) ==========
mapIn(276.2, V.up); tl.set('#up', {opacity: .9}, 276.2);
{
  const g = G();
  const fire = overlay(up.d, '#ff3b1f', $('gUP')); tl.fromTo(fire, {opacity: 0}, {opacity: .7, duration: 1.4, immediateRender: false}, 275.0); tl.to(fire, {opacity: 0, duration: .5}, 287.0);
  const C = ['Meerut', 'Delhi', 'Bareilly', 'Lucknow', 'Kanpur', 'Jhansi', 'Prayagraj', 'Varanasi', 'Ballia', 'Gorakhpur', 'Aligarh', 'Agra'];
  C.forEach((c, i) => { pin(g, c, 3, '#ff5d1f'); ring(c, 2, 30, 275.2 + i * .12, '#ffb547', 1.6, 1.4); });
  const [mx, my] = M.cities.Meerut; mtext(g, mx - 8, my - 8, 'MEERUT', 28, '#ffd27a', 'end', 'Cond');
  mshow(g, 276.3, 287.0, .2);
  const gb = el('g', {opacity: 0}, $('gLabels')); const [bx, by] = M.cities.Ballia; mtext(gb, bx, by - 14, 'BALLIA', 32, '#fff', 'middle', 'Cond'); mtext(gb, bx, by + 34, 'Mangal Pandey', 26, '#ffd27a');
  ring('Ballia', 3, 44, 278.9, '#fff', 2.2); mshow(gb, 278.8, 280.5, .2);
  const gk = el('g', {opacity: 0}, $('gLabels')); const [kx, ky] = M.cities.Kanpur; mtext(gk, kx, ky - 14, 'KANPUR', 32, '#fff', 'middle', 'Cond'); mtext(gk, kx, ky + 34, 'Nana Sahib', 26, '#ffd27a');
  ring('Kanpur', 3, 44, 280.8, '#fff', 2.2); mshow(gk, 280.7, 283.0, .2);
}
vbMove('300 380 900 506', 276.8, 6, 'none');
// ========== 60 Lucknow siege (282.9) ==========
shot('real/imambara.jpg', 282.8, 287.4, {credit: 'Dey.sandip · CC BY-SA 4.0 · Residency, Lucknow (आज)'});
mapOut(283.5);
tag('Residency की घेराबंदी', 'BEGUM HAZRAT MAHAL', 283.3, 286.9, 640, 96);
// ========== 61 Jhansi (287.1) ==========
shot('real/jhansi_fort.jpg', 287.0, 293.2, {credit: 'Pinakpani · CC BY-SA 4.0 · Jhansi Fort'});
tag('Jhansi', 'RANI LAKSHMIBAI', W(61, 'Rani', 288.3) - .1, 292.6, 640, 110);
// ========== 62 Crown (292.9) ==========
{
  const c = div('chapc', `<div class="k" style="top:360px">1858</div><div class="h" style="top:430px;font:400 150px Cond;letter-spacing:.04em">COMPANY <span style="color:#ff9f1c">→</span> CROWN</div><div class="s" style="top:640px">India अब सीधे British Crown के हाथ में</div>`, 'position:absolute;inset:0;background:radial-gradient(ellipse at center,#2a1020,#05060d 75%)');
  show(c, 292.9, 296.9, {}, .5);
}
chapter(7, '1902 – 1947', 'United Provinces', 296.9, 2.9);
// ========== 63-64 United Provinces 1902 (299.9) ==========
mapIn(299.6, '120 250 1050 591'); tl.set('#up', {opacity: 1}, 299.6);
const uk = overlay(statePath('Uttarakhand'), 'url(#upg)', $('gUP'), {stroke: '#ffe2a8', 'stroke-width': 3, filter: 'url(#glow)', 'vector-effect': 'non-scaling-stroke'});
tl.to(uk, {opacity: 1, duration: .8}, 300.8);
{
  const g = G();
  const t1 = mtext(g, 680, 320, 'UNITED PROVINCES OF AGRA AND OUDH', 44, '#fff', 'middle', 'Cond'); t1.setAttribute('opacity', 0);
  tl.to(t1, {opacity: 1, duration: .4}, W(63, 'United', 303.5));
  const t2 = mtext(g, 690, 640, 'U.P.', 150, '#fff', 'middle', 'Cond'); t2.setAttribute('opacity', 0);
  tl.fromTo(t2, {opacity: 0, attr: {'font-size': 220}}, {opacity: 1, attr: {'font-size': 150}, duration: .5, ease: 'back.out(1.6)', immediateRender: false}, W(64, 'U.P.', 307.2) - .1);
  mshow(g, 299.8, 310.0, .1);
  const n = mtext(g, 680, 352, '(आज का Uttarakhand भी इसमें था)', 20, '#ffd27a');
}
stamp('1902', W(63, 'उन्नीस', 301.9), 309.6, 200);
// ========== 65 Kanpur mills (310.0) ==========
shot('kanpur_mill', 309.8, 314.5);
mapOut(310.5); tl.set(uk, {opacity: 0}, 310.5);
tag('Kanpur', 'MANCHESTER OF THE EAST', 311.0, 313.9, 640, 96);
// ========== 66 Allahabad politics (314.3) ==========
shot('protest', 314.2, 320.9, {kb: [{scale: 1.2, xPercent: 4}, {scale: 1.06}]});
tag('Politics का centre', 'ALLAHABAD', 314.6, 320.5, 560, 130);
chip('Anand Bhawan · Nehru family का घर', 316.8, 320.5, 110, 760);
// ========== 67 Chauri Chaura 1922 (320.8) ==========
shot('protest', 320.7, 327.6, {kb: [{scale: 1.05, xPercent: -3}, {scale: 1.2, xPercent: 2}], shade: 'linear-gradient(90deg,rgba(40,5,5,.8),rgba(20,5,5,.2) 60%,rgba(0,0,0,.1))'});
stamp('1922', 321.0, 327.3, 200); tag('Gorakhpur', 'CHAURI CHAURA', W(67, 'Chauri', 322.6) - .1, 327.3, 640, 120);
chip('Gandhi जी ने Non-Cooperation रोक दिया', W(67, 'Gandhi', 324.6), 327.3, 110, 120, '#ffd27a');
// ========== 68 Kakori 1925 (327.8) ==========
shot('train', 327.7, 334.3);
stamp('1925', 328.0, 333.8, 200); tag('Bismil · Ashfaqulla', 'KAKORI', W(68, 'Kakori', 328.9) - .1, 333.8, 640, 150);
// ========== 69 Azad 1931 (334.2) ==========
shot('park', 334.1, 340.6, {out: 'fade', fout: .5});
stamp('1931', 334.5, 340.2, 200); tag('Alfred Park, Allahabad', 'CHANDRASHEKHAR AZAD', W(69, 'Chandrashekhar', 337.7) - .2, 340.2, 640, 96);
chapter(8, '1947 – आज', 'Uttar Pradesh', 340.4, 2.9);
// ========== 70 1947 (343.4) ==========
shot('freedom', 343.2, 345.9, {out: 'fade', fout: .45});
stamp('1947', 343.5, 345.6, 200); tag('', 'आज़ादी', 343.9, 345.6, 560, 150);
// ========== 71-72 rename 1950 (345.7) ==========
{
  const c = div('chapc', `<div class="k" style="top:300px">24 JANUARY 1950</div><div class="h" id="rn1" style="top:400px;font:400 140px Cond;letter-spacing:.04em;color:#8b95b8">UNITED PROVINCES</div><div class="h" id="rn2" style="top:400px;font:700 150px 'Noto Sans','Noto Sans Devanagari';opacity:0;background:linear-gradient(90deg,#ffcf70,#ff7a1a 50%,#ff4f8b);-webkit-background-clip:text;color:transparent">उत्तर प्रदेश</div><div class="h" id="rn3" style="top:640px;font:400 120px Cond;opacity:0">U.P. <span style="color:#ff9f1c">=</span> U.P.</div>`, 'position:absolute;inset:0;background:radial-gradient(ellipse at center,#1a1030,#05060d 75%)');
  show(c, 345.6, 355.2, {}, .4);
  const tU = W(71, 'Uttar', 350.5);
  tl.to('#rn1', {opacity: 0, y: -60, duration: .5}, tU - .3); tl.fromTo('#rn2', {opacity: 0, y: 60}, {opacity: 1, y: 0, duration: .6, ease: 'power3.out', immediateRender: false}, tU - .2);
  tl.fromTo('#rn3', {opacity: 0, scale: 1.3}, {opacity: 1, scale: 1, duration: .5, ease: 'back.out(1.6)', immediateRender: false}, W(72, 'U.P.', 354.5) - .15);
}
// ========== 73 Lucknow capital, Pant (355.4) ==========
mapIn(355.0, V.up); tl.set('#up', {opacity: .9}, 355.0);
{
  const g = G(); const [lx, ly] = pin(g, 'Lucknow', 5, '#ff4f8b');
  mtext(g, lx, ly - 16, '★ LUCKNOW', 30, '#ffe38a', 'middle', 'Cond'); mtext(g, lx, ly + 34, 'CAPITAL', 20, '#ffb547', 'middle', 'Cond');
  ring('Lucknow', 4, 60, 355.8, '#ffe38a', 2.4);
  mshow(g, 355.3, 360.1, .2);
}
chip('पहले CM: Govind Ballabh Pant', W(73, 'Chief', 357.5) - .4 || 357.2, 359.6, 110, 120);
// ========== 74 road to Delhi (360.0) ==========
vbMove('230 330 760 427', 359.9, 1.2);
{
  const g = G(); const [dx, dy] = pin(g, 'Delhi', 4, '#ff4f8b'); mtext(g, dx, dy - 12, 'DELHI की गद्दी', 18, '#ff9cc0');
  arrow(g, 'Lucknow', 'Delhi', 360.6, 1.6, '#ffe38a', 3, .2);
  mshow(g, 360.0, 363.5, .2);
}
// ========== 75 nine PMs (363.4) ==========
{
  const names = ['Nehru', 'Shastri', 'Indira Gandhi', 'Charan Singh', 'Rajiv Gandhi', 'V. P. Singh', 'Chandra Shekhar', 'Vajpayee', 'Modi'];
  const c = div('chapc', `<div class="h" style="top:190px;font:400 320px/1 Cond;color:#ffb547"><span id="pmv">0</span></div><div class="s" style="top:520px;font:700 56px 'Noto Sans','Noto Sans Devanagari';color:#fff">Prime Ministers · UP की seats से</div><div id="pmn" style="position:absolute;left:260px;right:260px;top:640px;display:flex;flex-wrap:wrap;justify-content:center;gap:14px 18px"></div>`, 'position:absolute;inset:0;background:radial-gradient(ellipse at center,#14203f,#05060d 75%)');
  names.forEach((n, i) => { const s = document.createElement('div'); s.className = 'pmn'; s.textContent = n; s.style.opacity = 0; c.querySelector('#pmn').appendChild(s); tl.fromTo(s, {opacity: 0, y: 14}, {opacity: 1, y: 0, duration: .25, immediateRender: false}, 364.3 + i * .22); });
  show(c, 363.4, 367.8, {}, .35);
}
// ========== 76 Uttarakhand split (368.0) ==========
mapIn(367.6, '120 250 1050 591'); tl.set('#up', {opacity: 1}, 367.6);
tl.set(uk, {opacity: 1, x: 0, y: 0}, 367.6);
{
  const tA = W(76, 'अलग', 370.3);
  tl.to(uk, {x: 30, y: -40, duration: .8, ease: 'power2.inOut'}, tA - .2);
  tl.to(uk, {attr: {fill: '#2fbf7a'}, duration: .6}, tA + .2);
  const g = G(); const [x, y] = P(79.2, 30.6);
  const t = mtext(g, x + 70, y - 40, 'UTTARAKHAND · 2000', 34, '#9df0b5', 'middle', 'Cond'); t.setAttribute('opacity', 0); tl.to(t, {opacity: 1, duration: .4}, W(76, 'Uttarakhand', 372.5) - .2);
  mshow(g, 367.7, 373.4, .1);
  tl.to(uk, {opacity: 0, duration: .3}, 373.3);
}
stamp('2000', W(76, 'दो', 368.5), 373.1, 200);
chapter(9, 'हर शहर की अपनी पहचान', 'UP के शहर', 373.3, 2.9);
// ========== 77 all cities pop (376.3) ==========
mapIn(376.1, V.up); tl.set('#up', {opacity: .85}, 376.1);
const CITY = ['Lucknow', 'Kanpur', 'Varanasi', 'Prayagraj', 'Agra', 'Ayodhya', 'Mathura', 'Kannauj', 'Firozabad', 'Moradabad', 'Aligarh', 'Meerut', 'Bhadohi', 'Bareilly', 'Malihabad', 'Saharanpur', 'Noida'];
{
  const g = G();
  CITY.forEach((c, i) => {
    const gg = el('g', {opacity: 0}, g); const [x, y] = pin(gg, c, 4); mtext(gg, x, y - 9, c.toUpperCase(), 17, '#fff', 'middle', 'Cond');
    tl.fromTo(gg, {opacity: 0}, {opacity: 1, duration: .2, immediateRender: false}, 376.8 + i * .18);
  });
  mshow(g, 376.3, 380.8, .1);
}
// ========== 78-93 city montage with mini-map ==========
const mini = div('', '', 'position:absolute;right:40px;top:40px;width:300px;height:282px;border-radius:16px;background:rgba(7,11,22,.72);border:1px solid #ffffff26');
const ms = document.createElementNS(NS, 'svg'); ms.setAttribute('viewBox', V.mini); ms.setAttribute('width', 300); ms.setAttribute('height', 282); mini.appendChild(ms);
el('path', {d: up.d, fill: '#2a3a7a', stroke: '#ffb547', 'stroke-width': 1.5, 'vector-effect': 'non-scaling-stroke'}, ms);
el('path', {d: M.rivers.ganga, fill: 'none', stroke: '#6fd3ff', 'stroke-width': 1.6, opacity: .7}, ms);
const mdot = el('circle', {cx: 0, cy: 0, r: 9, fill: '#ff4f8b', stroke: '#fff', 'stroke-width': 3}, ms);
const mring = el('circle', {cx: 0, cy: 0, r: 9, fill: 'none', stroke: '#ffe38a', 'stroke-width': 2.5, opacity: 0}, ms);
show(mini, 380.8, 444.6, {x: 30}, .4);
// [line, city, start, end, name, tagline, [images with cut fractions]]
const CT = [
  [78, 'Lucknow', 380.9, 384.7, 'LUCKNOW', 'Capital · नवाबी अंदाज़ · Tunday के कबाब', [['nawab_court', 0], ['kebab', .55]]],
  [79, 'Kanpur', 384.9, 388.2, 'KANPUR', 'Industry · Leather · Mills', [['leather', 0]]],
  [80, 'Varanasi', 388.4, 396.3, 'VARANASI', 'सबसे पुराने ज़िंदा शहरों में से एक', [['real/ghats.jpg', 0], ['aarti', .45], ['loom', .8]]],
  [81, 'Prayagraj', 396.5, 399.4, 'PRAYAGRAJ', 'संगम · Kumbh', [['kumbh_aerial', 0]]],
  [82, 'Agra', 399.6, 402.8, 'AGRA', 'Taj Mahal · पेठा', [['real/taj.jpg', 0], ['petha', .55]]],
  [83, 'Ayodhya', 403.0, 405.3, 'AYODHYA', 'भगवान राम की नगरी', [['ayodhya', 0]]],
  [84, 'Mathura', 405.5, 410.1, 'MATHURA · VRINDAVAN', 'Krishna की नगरी · Holi', [['holi', 0]]],
  [85, 'Kannauj', 410.3, 416.4, 'KANNAUJ', 'India की perfume capital · इत्र', [['itr', 0]]],
  [86, 'Firozabad', 416.6, 420.4, 'FIROZABAD', 'चूड़ियाँ · सुहाग नगरी', [['bangles', 0]]],
  [87, 'Moradabad', 420.6, 423.4, 'MORADABAD', 'पीतल नगरी', [['brass', 0]]],
  [88, 'Aligarh', 423.6, 426.7, 'ALIGARH', 'ताले · Aligarh Muslim University', [['locks', 0]]],
  [89, 'Meerut', 426.9, 429.8, 'MEERUT', 'Cricket bats · Sports goods', [['bats', 0]]],
  [90, 'Bhadohi', 430.0, 432.9, 'BHADOHI', 'Carpets · पूरी दुनिया में', [['carpet', 0]]],
  [91, 'Bareilly', 433.1, 436.2, 'BAREILLY', 'झुमका गिरा रे!', [['jhumka', 0]]],
  [92, 'Malihabad', 436.4, 440.1, 'MALIHABAD', 'दशहरी आम', [['mango', 0], ['carving', .5]]],
  [93, 'Noida', 440.3, 444.6, 'NOIDA', 'Mobile phone factories', [['phones', 0]]],
];
CT.forEach(([id, city, t0, t1, name, line, imgs], ci) => {
  imgs.forEach(([im, f], j) => {
    const a = t0 + (t1 - t0) * f - .1, b = j < imgs.length - 1 ? t0 + (t1 - t0) * imgs[j + 1][1] - .1 : t1;
    const real = im.startsWith('real/');
    shot(im, a, b, {fin: j === 0 ? .35 : .3, out: ci === CT.length - 1 && j === imgs.length - 1 ? 'fade' : 'cut', credit: real ? (im.includes('taj') ? 'Yann (edit: King of Hearts) · CC BY-SA 4.0' : 'Maskaravivek · CC BY-SA 3.0') : null});
  });
  const nm = id === 92 ? 'MALIHABAD' : name;
  const n = show(div('cityn', nm, 'position:absolute;left:110px;top:560px'), t0 + .1, id === 92 ? t0 + (t1 - t0) * .5 - .15 : t1 - .05, {x: -40}, .35);
  show(div('chip', line, 'position:absolute;left:110px;top:745px;font-size:38px'), t0 + .35, id === 92 ? t0 + (t1 - t0) * .5 - .15 : t1 - .05, {y: 16}, .3);
  const [x, y] = M.cities[city];
  tl.set(mdot, {attr: {cx: x, cy: y}}, t0); tl.set(mring, {attr: {cx: x, cy: y}}, t0);
  tl.fromTo(mring, {attr: {r: 8}, opacity: 1}, {attr: {r: 40}, opacity: 0, duration: .9, ease: 'power2.out', immediateRender: false}, t0 + .05);
  if (id === 92) {
    const t2 = t0 + (t1 - t0) * .5;
    show(div('cityn', 'SAHARANPUR', 'position:absolute;left:110px;top:560px'), t2, t1 - .05, {x: -40}, .35);
    show(div('chip', 'लकड़ी की नक्काशी', 'position:absolute;left:110px;top:745px;font-size:38px'), t2 + .2, t1 - .05, {y: 16}, .3);
    const [sx, sy] = M.cities.Saharanpur; tl.set([mdot, mring], {attr: {cx: sx, cy: sy}}, t2);
    tl.fromTo(mring, {attr: {r: 8}, opacity: 1}, {attr: {r: 40}, opacity: 0, duration: .9, ease: 'power2.out', immediateRender: false}, t2 + .05);
  }
});
// ========== 94 Kannauj → Lucknow (447.6) ==========
mapIn(444.3, V.up); tl.set('#up', {opacity: .9}, 444.3);
{
  const g = G();
  const gk = el('g', {}, g); const [kx, ky] = pin(gk, 'Kannauj', 4); mtext(gk, kx, ky - 12, 'KANNAUJ', 22, '#fff', 'middle', 'Cond');
  const gl = el('g', {opacity: 0}, g); const [lx, ly] = pin(gl, 'Lucknow', 4.5, '#ff4f8b'); mtext(gl, lx, ly + 30, 'LUCKNOW', 22, '#ffe38a', 'middle', 'Cond');
  arrow(g, 'Kannauj', 'Lucknow', 448.6, 1.6, '#ffe38a', 3.5, -.3);
  tl.to(gl, {opacity: 1, duration: .3}, 450.0);
  const t = mtext(g, 690, 690, '1000 साल', 34, '#ffb547');
  mshow(g, 444.6, 451.4, .3);
}
// ========== 95-96 who came, what changed (451.5) ==========
{
  const c = div('', '', 'position:absolute;inset:0;background:radial-gradient(ellipse at center,#1a1030,#05060d 75%)');
  show(c, 451.3, 460.4, {}, .4);
  const A = [['SULTANS', 'sultanate'], ['MUGHALS', 'panipat'], ['NAWABS', 'nawab_court'], ['BRITISH', 'redcoats']];
  const d95 = 455.2 - 451.5;
  A.forEach(([n, im], i) => {
    const t = 451.6 + i * d95 / 4;
    const card = div('era', `<img src="assets/img/${im}.jpg"><div>${n}</div>`, `position:absolute;left:${120 + i * 430}px;top:250px`, c);
    tl.fromTo(card, {autoAlpha: 0, y: 40}, {autoAlpha: 1, y: 0, duration: .4, ease: 'power3.out', immediateRender: false}, t);
  });
  const B = ['राजा बदले', 'नाम बदले', 'capital बदली', 'border बदले'];
  const d96 = 459.8 - 455.6;
  B.forEach((n, i) => {
    const s = div('chip', n, `position:absolute;left:${170 + i * 410}px;top:700px;font-size:42px;background:#ffd27a`, c);
    tl.fromTo(s, {autoAlpha: 0, scale: .7}, {autoAlpha: 1, scale: 1, duration: .3, ease: 'back.out(2)', immediateRender: false}, 455.7 + i * d96 / 4);
  });
}
// ========== 97-98 Ganga (460.2) ==========
shot('ganga_end', 460.0, 466.0, {fin: 1.0, out: 'fade', fout: .8, kb: [{scale: 1.02}, {scale: 1.16, yPercent: -2}]});
show(div('quote', 'पर गंगा?<br><span style="color:#ffb547">वो वैसे ही बहती रही।</span>', 'position:absolute;left:0;right:0;top:300px'), 460.4, 462.6, {y: 20}, .6);
show(div('quote', 'और UP भी…<br><span style="color:#ffb547">अपने style में।</span>', 'position:absolute;left:0;right:0;top:300px'), 462.9, 465.8, {y: 20}, .6);
// ========== 99 end card (465.9 → end) ==========
{
  const c = div('chapc', `<div class="k" style="top:250px;letter-spacing:.08em">अगला EPISODE</div><div class="h" style="top:320px;font:400 300px/1 Cond;color:#ffb547">EP 3 ?</div><div class="s" style="top:640px;font-size:56px;color:#fff">किस state की कहानी सुनना चाहोगे?</div><div class="s" style="top:740px"><span class="chip" style="position:relative;font-size:44px">💬 Comment में बताओ</span></div><div class="s" style="top:900px;font-size:30px;color:#fff8">EP 1 · DELHI &nbsp;·&nbsp; EP 2 · UTTAR PRADESH</div>`, 'position:absolute;inset:0;background:radial-gradient(ellipse at center,#1a1030,#05060d 75%)');
  show(c, 465.7, null, {}, .7);
  tl.fromTo(c.querySelector('.h'), {scale: 1.2}, {scale: 1, duration: 1.2, ease: 'power3.out', immediateRender: false}, 465.8);
}
mapOut(466.6);
tl.to('#root', {opacity: 0, duration: 1.4}, 477.4);
tl.set({}, {}, 479);


// ---------- re-time: old (v1 voice) timeline -> new voice timeline ----------
{
  const O = window.TIMING_V1, N = window.TIMING, OLD_END = 479, NEW_END = 504.6;
  const nb = new Map(N.map(s => [s.id, s]));
  const pts = [[0, 0]];
  O.forEach(o => { const n = nb.get(o.id); if (n) { pts.push([o.start, n.start]); pts.push([o.end, n.end]); } });
  pts.push([OLD_END, NEW_END]); pts.sort((a, b) => a[0] - b[0]);
  const lerp = (P, x, i, j) => { if (x <= P[0][i]) return P[0][j] + (x - P[0][i]); for (let q = 1; q < P.length; q++) if (x <= P[q][i]) { const [a, b] = [P[q - 1], P[q]]; const d = b[i] - a[i]; return d <= 1e-6 ? b[j] : a[j] + (x - a[i]) / d * (b[j] - a[j]); } const L = P[P.length - 1]; return L[j] + (x - L[i]); };
  const f = x => lerp(pts, x, 0, 1), finv = x => lerp(pts, x, 1, 0);
  window.__f = f; window.__finv = finv;
  tl.getChildren(false, true, true).forEach(c => {
    const s = c.startTime(), D = c.totalDuration(), ns = f(s);
    if (D > 0) { const nd = f(s + D) - ns; if (nd > 0.02) c.timeScale(c.timeScale() * D / nd); }
    c.startTime(ns);
  });
  const T = gsap.timeline();
  window.__late.forEach(fn => fn(T, f));
  tl.add(T, 0);
  tl.set({}, {}, NEW_END);
}
// year badge + counters (called from frame())
const YEARS = [[91.1, 'सन ~1000'], [106.1, 'सन 1018'], [114.0, 'सन ~1090'], [118.1, 'सन 1194'], [130.6, '1200s'], [134.0, 'सन 1394'], [144.0, 'सन 1408'], [147.7, '1400s'],
  [163.0, 'सन 1526'], [170.8, '1560s'], [173.7, 'सन 1571'], [184.2, 'सन 1574'], [195.9, 'सन 1631'], [209.1, '1700s'], [216.8, 'सन 1722'], [224.4, 'सन 1775'], [232.0, 'सन 1784'],
  [248.1, '1800s'], [256.9, 'सन 1856'], [269.4, 'सन 1857'], [292.9, 'सन 1858'], [299.9, 'सन 1902'], [310.0, '1900s'], [320.8, 'सन 1922'], [327.8, 'सन 1925'], [334.2, 'सन 1931'],
  [343.4, 'सन 1947'], [345.7, 'सन 1950'], [368.0, 'सन 2000'], [373.3, null]];
const yb = $('yr'), rew = $('rewv'), pmv = $('pmv');
window.__extraFrame = (t, tn = t) => {
  let y = null; for (const [a, s] of YEARS) if (t >= a) y = s;
  const chap = [[91.0, 95.3], [345.6, 355.2], [363.4, 367.8], [292.9, 296.9]].some(([a, b]) => t >= a && t <= b) || window.__chapNew.some(([a, b]) => tn >= a && tn <= b);
  if (y && !chap) { if (yb.textContent !== y) yb.textContent = y; yb.style.opacity = 1; } else yb.style.opacity = 0;
  const k = Math.min(1, Math.max(0, (t - 91.6) / 2.6)); rew.textContent = Math.round(2025 - 1025 * (1 - Math.pow(1 - k, 2.2)));
  const k2 = Math.min(1, Math.max(0, (t - 363.8) / 1.2)); pmv.textContent = Math.round(9 * k2);
};
window.__hideCap = new Set(['33', '51', '99']);
})();
