// EP4 Rajasthan: every visual beat, timed to the narration (audio/timing.json -> data.js, words.js).
(() => {
const M = window.MAP, NS = 'http://www.w3.org/2000/svg', $ = id => document.getElementById(id);
const TM = window.TIMING, WD = window.WORDS || [];
const SEG = {}; TM.forEach((s, i) => SEG[s.id] = {s: s.start, e: (TM[i + 1] ? TM[i + 1].start : s.end + 8)});
const S = id => SEG[id].s, E = id => SEG[id].e;
const W = (id, sub, fb) => { const w = WD.find(x => x.id === id && x.w.includes(sub)); return w ? w.t : (fb ?? S(id)); };
const P = (lon, lat) => [(lon - M.LON0) * M.K * M.CL, (M.LAT1 - lat) * M.K];
const el = (tag, attrs, parent) => { const e = document.createElementNS(NS, tag); if (tag === 'path' && !(attrs.id || '').startsWith('r_')) e.setAttribute('vector-effect', 'non-scaling-stroke'); for (const k in attrs) e.setAttribute(k, attrs[k]); parent && parent.appendChild(e); return e; };
window.__cues = []; const Q = (t, k, db) => window.__cues.push({t: +t.toFixed(3), k, db});
const tl = gsap.timeline({paused: true, defaults: {ease: 'power2.out'}});
const phL = $('phL'), txL = $('txL');


// ================= map =================
const NB = ['Pakistan'];
for (const [n, d] of Object.entries(M.countries)) el('path', {d, fill: n === 'Pakistan' ? '#2a3a6a' : '#141b35', stroke: '#33427a', 'stroke-width': 1.2, id: 'c_' + n}, $('gCountries'));
el('path', {d: M.india, fill: '#1c2650', stroke: '#6b82d6', 'stroke-width': 2, 'stroke-linejoin': 'round', id: 'india'}, $('gStates'));
const SID = n => 'st_' + n.replace(/\W/g, '');
for (const s of M.states) el('path', {d: s.d, fill: '#1c2650', stroke: '#4a5fa8', 'stroke-width': 1.3, 'stroke-linejoin': 'round', id: SID(s.name)}, $('gStates'));
const sd = n => M.states.find(s => s.name === n).d;
const hi = (n, fill, id, extra = {}) => el('path', {d: sd(n), fill, stroke: '#ffe2a8', 'stroke-width': 2.5, 'stroke-linejoin': 'round', id, opacity: 0, ...extra}, $('gHi'));
const raj = hi('Rajasthan', 'url(#bhg)', 'raj', {filter: 'url(#glow)'});
const RIV = {chambal: '#6fd3ff', banas: '#58f0c2', mahi: '#8fb4ff', luni: '#ffd27a', canal: '#9df0ff', aravalli: '#c98a4a', yamuna: '#5d8bd6', ganga: '#5d8bd6', sutlej: '#5d8bd6', indus: '#5d8bd6', narmada: '#5d8bd6', betwa: '#5d8bd6'};
for (const [n, d] of Object.entries(M.rivers)) {
  const isA = n === 'aravalli';
  const p = el('path', {d, fill: 'none', stroke: RIV[n] || '#5d8bd6', 'stroke-width': isA ? 9 : (['chambal', 'luni', 'canal'].includes(n) ? 2.6 : 1.8), 'stroke-linecap': 'round', 'stroke-linejoin': 'round', filter: 'url(#glow2)', id: 'r_' + n, opacity: isA ? .85 : 1}, $('gRivers'));
  const L = p.getTotalLength(); p.style.strokeDasharray = L; p.style.strokeDashoffset = L;
}
const G = () => el('g', {opacity: 0}, $('gLabels'));
function mtext(g, lon, lat, text, size, color = '#fff', fam, anchor = 'middle') {
  const [x, y] = Array.isArray(lon) ? lon : P(lon, lat);
  const t = el('text', {x, y, 'font-size': size, fill: color, 'text-anchor': anchor, 'font-family': fam || 'Noto Sans, Noto Sans Devanagari', 'font-weight': fam ? 400 : 700, style: `paint-order:stroke;stroke:#070b16;stroke-width:${size * .16}`}, g);
  if (fam) t.setAttribute('letter-spacing', size * .05);
  t.textContent = text; return t;
}
const mshow = (g, t0, t1, d = .4) => { tl.to(g, {opacity: 1, duration: d}, t0); if (t1 != null) tl.to(g, {opacity: 0, duration: .35}, t1); return g; };
function pin(g, name, r, color = '#ff9f1c') { const [x, y] = M.cities[name]; el('circle', {cx: x, cy: y, r, fill: '#fff', stroke: color, 'stroke-width': r * .5}, g); return [x, y]; }
function ring(name, r0, r1, t, color = '#ffe38a') {
  const [x, y] = M.cities[name]; const c = el('circle', {cx: x, cy: y, r: r0, fill: 'none', stroke: color, 'stroke-width': 1.4, opacity: 0}, $('gCities'));
  tl.fromTo(c, {attr: {r: r0}, opacity: 1}, {attr: {r: r1}, opacity: 0, duration: 1.2, ease: 'power2.out', immediateRender: false}, t);
}
let AN = 0;
function arrow(g, p0, p1, t, dur, color = '#ffb547', w = 3, bend = .18) {
  const [x0, y0] = typeof p0 === 'string' ? M.cities[p0] : P(...p0), [x1, y1] = typeof p1 === 'string' ? M.cities[p1] : P(...p1);
  const mx = (x0 + x1) / 2, my = (y0 + y1) / 2, dx = x1 - x0, dy = y1 - y0, cx = mx - dy * bend, cy = my + dx * bend;
  const p = el('path', {d: `M${x0},${y0} Q${cx},${cy} ${x1},${y1}`, fill: 'none', stroke: color, 'stroke-width': w, 'stroke-linecap': 'round', id: 'r_arr' + (AN++), filter: 'url(#glow2)'}, g);
  const L = p.getTotalLength(); p.style.strokeDasharray = L; p.style.strokeDashoffset = L;
  tl.to(p, {strokeDashoffset: 0, duration: dur, ease: 'power1.inOut'}, t);
  const ang = Math.atan2(y1 - cy, x1 - cx) * 180 / Math.PI, s = w * 3.4;
  const h = el('path', {d: `M0,0 L${-s},${-s * .6} L${-s},${s * .6} Z`, fill: color, transform: `translate(${x1},${y1}) rotate(${ang})`, opacity: 0}, g);
  tl.to(h, {opacity: 1, duration: .15}, t + dur - .1);
}
// viewBox around lon/lat box at 16:9
function VBll(lon0, lat0, lon1, lat1) {
  const [x0, y0] = P(lon0, lat1), [x1, y1] = P(lon1, lat0); let w = x1 - x0, h = y1 - y0;
  const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2; if (w / h > 16 / 9) h = w * 9 / 16; else w = h * 16 / 9;
  return `${(cx - w / 2).toFixed(1)} ${(cy - h / 2).toFixed(1)} ${w.toFixed(1)} ${h.toFixed(1)}`;
}
const V = {
  india: VBll(66, 6, 98, 37.5), raj: VBll(69.3, 23.0, 78.6, 30.4), rajW: VBll(66.0, 21.0, 81.5, 32.5), rajC: VBll(70.5, 23.8, 77.8, 29.2),
  south: VBll(72.0, 23.6, 76.6, 26.6), east: VBll(74.5, 24.5, 78.4, 28.4), north: VBll(73.2, 25.6, 78.6, 30.6), west: VBll(69.5, 25.0, 74.5, 28.5),
};
const mapIn = (t, vb, d = .6) => { Q(t, 'whoosh', -13); tl.set('#map', {attr: {viewBox: vb}}, t); tl.to('#mapL', {opacity: 1, duration: d}, t); };
const mapOut = (t, d = .5) => tl.to('#mapL', {opacity: 0, duration: d}, t);
const vb = (v, t, d, ease = 'power2.inOut') => tl.to('#map', {attr: {viewBox: v}, duration: d, ease}, t);
const river = (n, t, d = 1.6) => { tl.to('#r_' + n, {strokeDashoffset: 0, duration: d, ease: 'power1.inOut'}, t); tl.set('#r_' + n, {strokeDasharray: 'none'}, t + d + .05); };

// ================= photo / text helpers =================
function div(cls, html, css, parent = txL) { const d = document.createElement('div'); if (cls) d.className = cls; d.innerHTML = html ?? ''; d.style.cssText = 'position:absolute;' + (css || ''); d.style.visibility = 'hidden'; d.style.opacity = 0; parent.appendChild(d); return d; }
function show(e, t0, t1, from = {y: 30}, d = .5) {
  tl.fromTo(e, {autoAlpha: 0, ...from}, {autoAlpha: 1, x: 0, y: 0, scale: 1, duration: d, ease: 'power3.out', immediateRender: false}, t0);
  if (t1 != null) tl.to(e, {autoAlpha: 0, duration: .35}, t1 - .3);
  return e;
}
const KBS = [[{scale: 1.04}, {scale: 1.18}], [{scale: 1.2}, {scale: 1.05}], [{scale: 1.14, xPercent: 3}, {scale: 1.14, xPercent: -3}],
  [{scale: 1.14, xPercent: -3}, {scale: 1.16, xPercent: 3}], [{scale: 1.06, yPercent: 2}, {scale: 1.2, yPercent: -2}]];
let SI = 0;
function shot(src, t0, t1, o = {}) {
  const isReal = src.startsWith('real/'), key = src.split('/')[1];
  const d = div('ph' + (isReal ? ' real' : ''), `<img class="bg" src="assets/${src}.jpg"><div class="shade"${o.shade ? ` style="background:${o.shade}"` : ''}></div>${isReal ? `<div class="cred">${CRED[key]}</div>` : '<div class="ai">AI ILLUSTRATION</div>'}`, 'inset:0', phL);
  const [a, b] = o.kb || KBS[SI++ % KBS.length];
  tl.fromTo(d, {autoAlpha: 0}, {autoAlpha: 1, duration: o.fin ?? .6, ease: 'power1.inOut', immediateRender: false}, t0 - (o.fin ?? .6) / 2);
  tl.fromTo(d.querySelector('img'), a, {...b, duration: t1 - t0 + 1.2, ease: 'none', immediateRender: false}, t0 - .3);
  if (o.out === 'fade') tl.to(d, {autoAlpha: 0, duration: .5, ease: 'power1.inOut'}, t1 - .25);
  else tl.set(d, {autoAlpha: 0}, t1 + .8);
  return d;
}
const MUS = window.MUS;
function museum(key, t0, t1, o = {}) {
  const wide = o.wide;
  const d = div('ph museum', `<img class="blur" src="${o.src || 'assets/mus/' + key + '.jpg'}"><div class="frame${wide ? ' wide' : ''}"><img src="${o.src || 'assets/mus/' + key + '.jpg'}"></div><div class="cred">${o.cred || MUS[key]}</div>`, 'inset:0', phL);
  tl.fromTo(d, {autoAlpha: 0}, {autoAlpha: 1, duration: .6, immediateRender: false}, t0 - .3);
  tl.fromTo(d.querySelector('.frame'), {scale: .94, y: 20}, {scale: 1.03, y: 0, duration: t1 - t0 + 1, ease: 'none', immediateRender: false}, t0 - .3);
  if (o.out === 'fade') tl.to(d, {autoAlpha: 0, duration: .5}, t1 - .25); else tl.set(d, {autoAlpha: 0}, t1 + .8);
  return d;
}
function card(t0, t1, bg = 'radial-gradient(ellipse at center,#1d1838,#05060d 75%)') { const d = div('', '', `inset:0;background:${bg}`, phL); tl.fromTo(d, {autoAlpha: 0}, {autoAlpha: 1, duration: .5, immediateRender: false}, t0 - .25); tl.set(d, {autoAlpha: 0}, t1 + .8); return d; }
const tag = (kick, head, dev, t0, t1, top = 600, size = 150) => show(div('tag', `<div class="kick">${kick}</div><div class="tagh" style="font-size:${size}px">${head}</div>${dev ? `<div class="dev">${dev}</div>` : ''}`, `left:110px;top:${top}px`), t0, t1, {x: -40});
const stamp = (yr, t0, t1, top = 200, left = 100) => (Q(t0, 'hit', -5), 0) || show(div('stamp', yr, `left:${left}px;top:${top}px`), t0, t1, {scale: 1.25});
const chip = (text, t0, t1, left = 110, top = 120, cls = '') => show(div('chip ' + cls, text, `left:${left}px;top:${top}px`), t0, t1, {y: -20});
const big = (html, t0, t1, top = 380, color = '#fff') => (Q(t0, 'hit', -6), 0) || show(div('big', html, `left:0;right:0;top:${top}px;color:${color}`), t0, t1, {scale: 1.15});
const stat = (n, t, t0, t1, top) => show(div('stat', `<div class="n">${n}</div><div class="t">${t}</div>`, `left:100px;top:${top}px`), t0, t1, {x: -40});
const scrim = (t0, t1, a = .55) => show(div('', '', `inset:0;background:rgba(4,6,14,${a})`, phL), t0, t1, {}, .4);
function chapter(n, eng, dev, sub, t) {
  Q(t - .15, 'boom', -6);
  const c = div('chapc', `<div class="k">CHAPTER ${n}</div><div class="h">${eng}</div><div class="d">${dev}</div><div class="s">${sub}</div>`, 'inset:0;z-index:5');
  tl.fromTo(c, {autoAlpha: 0}, {autoAlpha: 1, duration: .25, immediateRender: false}, t - .15);
  tl.fromTo(c.querySelector('.h'), {scale: 1.12, opacity: 0}, {scale: 1, opacity: 1, duration: .7, ease: 'power3.out', immediateRender: false}, t - .1);
  tl.to(c, {autoAlpha: 0, duration: .35}, t + 2.1);
}
const R = k => 'real/' + k, A = k => 'ai/' + k;
const pmus = (k, t0, t1, o = {}) => museum(k, t0, t1, {src: `assets/real/${k}.jpg`, cred: CRED[k], ...o});
const city = (name, dev, t0, t1, top = 560) => show(div('', `<div class="cityn">${name}</div><div class="dev" style="font:700 52px 'Noto Sans','Noto Sans Devanagari';color:#ffcf8a;text-shadow:0 6px 30px #000">${dev}</div>`, `left:110px;top:${top}px`), t0, t1, {x: -40});

// ================= 1 COLD OPEN =================
shot(A('thar'), S(1), E(2) - .2, {fin: 1.2, kb: [{scale: 1.04}, {scale: 1.24, xPercent: -2}]});
tl.to('#bug', {opacity: 1, duration: 1}, 1.0);
show(div('big', 'UK <span style="color:#ffb547">&lt;</span> ITALY <span style="color:#ffb547">&lt;</span> ?', 'left:0;right:0;top:380px;font-size:180px'), W(1, 'UK', S(1) + 1.5), E(1), {scale: 1.15});
chip('Bada hissa REGISTAN · फिर भी सबसे रंगीन', W(2, 'रंगीन', S(2) + 2) - .6, E(2));
{ // 3 four colour cities, quick cuts
  const C = [['hawa1', 'PINK CITY', 'Pink', '#ff8fb1'], ['jodhpur2', 'BLUE CITY', 'Blue', '#7fb2ff'], ['jfort1', 'GOLDEN CITY', 'Golden', '#ffd36e'], ['pichola3', 'CITY OF LAKES', 'Lakes', '#9df0ff']];
  C.forEach(([k, n, w, c], i) => {
    const t0 = i ? W(3, w, S(3) + i * 1.4) - .15 : S(3), t1 = i < 3 ? W(3, C[i + 1][2], S(3) + (i + 1) * 1.4) - .15 : E(3);
    shot(R(k), t0, t1, {fin: .25, kb: [{scale: 1.08}, {scale: 1.18}]});
    show(div('big', n, `left:0;right:0;top:400px;font-size:190px;color:${c}`), t0 + .05, t1 + .3, {scale: 1.2}, .3);
    Q(t0, 'hit', -9);
  });
}
shot(R('kumbhal1'), S(4), E(4));
chip('Kile hi kile · हर किले की एक कहानी', S(4) + .4, E(4));
museum('raj_singh_horse', S(5), E(5), {out: 'fade'});
{
  const names = [['पृथ्वीराज', 'PRITHVIRAJ'], ['कुंभा', 'RANA KUMBHA'], ['प्रताप', 'MAHARANA PRATAP'], ['जय', 'SAWAI JAI SINGH']];
  names.forEach(([h, n], i) => show(div('name', n, `left:110px;top:${180 + i * 150}px;color:${i % 2 ? '#ffb547' : '#fff'}`), W(5, h, S(5) + i * .9), E(5), {x: -40}, .4));
}
shot(A('sunsetfort'), S(6), E(6), {shade: 'rgba(5,8,20,.45)'});
show(div('big', 'RAJA<span style="color:#ffb547">+</span>STHAAN', 'left:0;right:0;top:380px'), W(6, 'राजाओं', S(6) + 1.2), E(6), {scale: 1.15});
shot(A('amber'), S(7), E(7) - 2.4, {kb: [{scale: 1.18}, {scale: 1.02}]});
chip('Chalo, samajhte hain RAJASTHAN', S(7) + .3, E(7) - 2.6);
tl.to('#title', {autoAlpha: 1, duration: .5}, E(7) - 3.2);
tl.fromTo('#title .main', {scale: 1.15, opacity: 0}, {scale: 1, opacity: 1, duration: 1, ease: 'power3.out', immediateRender: false}, E(7) - 3.0);
tl.to('#title', {autoAlpha: 0, duration: .3}, E(7) - .2);

// ================= CH1 GEOGRAPHY =================
chapter(1, 'BHUGOL', 'भूगोल', 'GEOGRAPHY', S(8));
mapIn(S(8) + 2.0, V.india, .5);
tl.to('#raj', {opacity: 1, duration: .6}, S(8) + 2.6);
tl.fromTo('#raj', {scale: 1.15, transformOrigin: '50% 50%', transformBox: 'fill-box'}, {scale: 1, duration: .8, ease: 'back.out(1.6)', immediateRender: false}, S(8) + 2.6);
{ const g = G(); mtext(g, 73.8, 27.0, 'RAJASTHAN', 60, '#fff', 'Cond'); mshow(g, S(8) + 3, E(8)); }
chip('Bharat ka SABSE BADA state', W(8, 'सबसे', S(8) + 3.5), E(8), 110, 900);
vb(V.rajW, S(9) - .3, 1.8);
stat('3,42,239 KM²', 'Area · ~10.4% of India', S(9) + .3, E(10), 220);
stat('41', 'Districts · ज़िले', W(10, 'इकतालीस', S(10) + .3), E(10), 450);
stat('~8 CRORE', 'Aabaadi · lagbhag GERMANY jitni', W(10, 'आठ', S(10) + 2), E(10), 680);
// 11 neighbours
{
  const g = G(); const N = [['पाकिस्तान', 'PAKISTAN', 69.2, 27.6], ['पंजाब', 'PUNJAB', 75.3, 30.9], ['हरियाणा', 'HARYANA', 76.4, 29.4], ['यूपी', 'UP', 79.6, 27.4], ['एमपी', 'MP', 77.6, 24.0], ['गुजरात', 'GUJARAT', 71.9, 22.6]];
  N.forEach(([w, n, lon, lat], i) => { const t = W(11, w, S(11) + .5 + i * .9); const tx = mtext(g, lon, lat, n, 30, '#dfe6ff', 'Cond'); tx.setAttribute('opacity', 0); tl.to(tx, {opacity: 1, duration: .3}, t); });
  [['Punjab', 'पंजाब'], ['Haryana', 'हरियाणा'], ['Uttar Pradesh', 'यूपी'], ['Madhya Pradesh', 'एमपी'], ['Gujarat', 'गुजरात']].forEach(([n, w], i) => { const o = hi(n, '#3e62d6', 'nb' + i, {stroke: '#9fb4ff', 'stroke-width': 1.2}); tl.to(o, {opacity: .45, duration: .3}, W(11, w, S(11) + 1.4 + i * .9)); tl.to(o, {opacity: 0, duration: .4}, E(11)); });
  tl.to('#c_Pakistan', {attr: {fill: '#5a4bb0'}, duration: .3}, W(11, 'पाकिस्तान', S(11) + .5)); tl.to('#c_Pakistan', {attr: {fill: '#2a3a6a'}, duration: .4}, E(11));
  mshow(g, S(11), E(11), .1);
}
// 12 Aravalli diagonal
vb(V.raj, S(12) - .2, 1.4);
tl.to('#raj', {opacity: .55, duration: .4}, S(12));
river('aravalli', W(12, 'अरावली', S(12) + 1.5) - .3, 2.2);
{ const g = G(); mtext(g, 75.6, 25.7, 'ARAVALLI', 22, '#ffcf9a', 'Cond'); mshow(g, W(12, 'अरावली', S(12) + 1.5) + 1.2, E(13)); }
chip('Duniya ki sabse purani parvat shrinkhalaon mein', W(12, 'दुनिया', S(12) + 3), E(12), 110, 900);
// 13 Thar vs plains
{ const g = G(); mtext(g, 71.6, 27.3, 'THAR', 34, '#ffd36e', 'Cond'); mtext(g, 71.6, 26.9, 'रेगिस्तान', 14, '#ffd36e'); mtext(g, 76.9, 26.2, 'UPJAAU MAIDAN', 18, '#9df0b5', 'Cond'); mshow(g, W(13, 'थार', S(13) + 1), E(13)); }
// 14 Guru Shikhar
{ const g = G(); pin(g, 'Mount Abu', 3); mtext(g, 72.71, 24.35, 'GURU SHIKHAR · 1,722 M', 13, '#ffe38a', 'Cond'); mshow(g, S(14) + .3, E(14)); ring('Mount Abu', 3, 22, W(14, 'गुरु', S(14) + 2)); }
vb(V.south, S(14) - .2, 1.4);
// 15 rivers
vb(V.raj, S(15) - .2, 1.4);
{
  const g = G(); const Rv = [['chambal', 'चंबल', 'CHAMBAL', 76.6, 25.6], ['banas', 'बनास', 'BANAS', 75.0, 25.85], ['mahi', 'माही', 'MAHI', 74.3, 23.7], ['luni', 'लूनी', 'LUNI', 72.6, 25.65]];
  Rv.forEach(([r, w, n, lon, lat], i) => { const t = W(15, w, S(15) + 1 + i * 1.1); river(r, t - .2, 1.4); const tx = mtext(g, lon, lat, n, 15, RIV[r], 'Cond'); tx.setAttribute('opacity', 0); tl.to(tx, {opacity: 1, duration: .3}, t); });
  chip('LUNI · aakhir mein KHAARI', W(15, 'खारी', E(15) - 1.2) - .3, E(15), 110, 900);
  mshow(g, S(15), E(15), .1);
}
mapOut(E(15) - .3);
shot(A('stepwell'), S(16), E(16));
tag('बावड़ी · जोहड़', 'PAANI = SONA', 'पानी हमेशा सोना रहा', S(16) + .4, W(16, 'इंदिरा', E(16) - 1.8), 600, 140);
chip('+ INDIRA GANDHI NAHAR', W(16, 'इंदिरा', E(16) - 1.8), E(16), 110, 120, 'b');

// ================= CH2 PURANI KAHAANI =================
chapter(2, 'PURANI KAHAANI', 'प्राचीन राजस्थान', 'HARAPPA SE RAJPUT TAK', S(17));
shot(A('kalibangan'), S(18) - .4, E(19), {fin: .3});
tag('HARAPPA SABHYATA', 'KALIBANGAN', 'कालीबंगा · 4500+ साल', W(18, 'कालीबंगा', S(18) + .3), E(18), 600, 140);
chip('Duniya ke sabse purane JUTE HUE KHET ke nishaan', S(19) + .3, E(19));
shot(A('edict'), S(20), E(20));
tag('MATSYA JANAPAD', 'BAIRAT', 'अशोक का शिलालेख', W(20, 'बैराट', S(20) + 2.5) - .6, E(20), 600, 140);
shot(A('clans'), S(21), E(21));
stamp('7–8 SADI', S(21) + .3, E(21), 200);
tag('UBHRE', 'RAJPUT VANSH', 'राजपूत वंश', W(21, 'राजपूत', E(21) - 1.6), E(21), 600, 140);
shot(A('tarain'), S(22), E(22), {shade: 'rgba(5,8,20,.55)'});
tag('ARAB HAMLON KO ROKA', 'GURJARA-PRATIHARA', 'गुर्जर-प्रतिहार', S(22) + .3, E(22), 600, 110);
museum('abhai_singh_horse', S(23), E(23));
{
  const CL = [['चौहान', 'CHAUHAN · AJMER'], ['सिसोदिया', 'SISODIA · MEWAR'], ['राठौड़', 'RATHORE · MARWAR'], ['कछवाहा', 'KACHHWAHA · AMBER'], ['भाटी', 'BHATI · JAISALMER']];
  CL.forEach(([w, n], i) => chip(n, W(23, w, S(23) + .3 + i * .7), E(23), 110, 140 + i * 95, i % 2 ? 'w' : ''));
}
// 24 Rajputana on map
mapIn(S(24) - .3, V.rajW, .5);
tl.to('#raj', {opacity: 1, duration: .4}, S(24));
{ const g = G(); mtext(g, 73.9, 27.0, 'RAJPUTANA', 56, '#fff', 'Cond'); mtext(g, 73.9, 26.2, 'राजपूताना · BRITISH DAUR', 22, '#ffcf8a'); mshow(g, W(24, 'राजपूताना', S(24) + 2) - .3, E(24)); }
mapOut(E(24) - .3);

// ================= CH3 PRITHVIRAJ =================
chapter(3, 'PRITHVIRAJ', 'पृथ्वीराज चौहान', 'AJMER · DELHI · 1191–92', S(25));
mapIn(S(25) + 1.9, V.north, .4);
tl.to('#raj', {opacity: .45, duration: .3}, S(25) + 1.9);
{ const g = G(); pin(g, 'Ajmer', 4); pin(g, 'Delhi', 4); mtext(g, 74.64, 26.2, 'AJMER', 20, '#ffe38a', 'Cond'); mtext(g, 77.21, 28.38, 'DELHI', 20, '#ffe38a', 'Cond'); arrow(g, 'Ajmer', 'Delhi', W(25, 'दिल्ली', S(25) + 3), 1.0, '#ffb547', 1.6);
  pin(g, 'Tarain', 4); mtext(g, 76.93, 30.08, 'TARAIN', 20, '#ff9a9a', 'Cond'); mshow(g, S(25) + 2, E(25)); }
mapOut(E(25) - .3);
shot(A('tarain'), S(26), E(27));
stamp('1191', S(26) + .3, W(26, 'हराया', E(26) - 1.2), 200);
tag('TARAIN KI PEHLI LADAAI', 'GHORI HAARA', 'मुहम्मद ग़ोरी हारा', W(26, 'हराया', E(26) - 1.2) - .2, E(26), 600, 140);
stamp('1192', S(27) + .3, E(27), 200);
tag('AGLE HI SAAL', 'PRITHVIRAJ HAARE', 'पृथ्वीराज हार गए', W(27, 'हार', E(27) - 1.2) - .3, E(27), 600, 130);
shot(A('raso'), S(28), E(28));
tag('CHAND BARDAI', 'PRITHVIRAJ RASO', 'काव्य · कहानी आज भी ज़िंदा', W(28, 'रासो', E(28) - 1.2) - .5, E(28), 600, 130);
shot(A('dargah'), S(29), E(30));
tag('SUFI SANT · AJMER', 'KHWAJA MOINUDDIN CHISHTI', 'ख़्वाजा मोइनुद्दीन चिश्ती', W(29, 'ख़्वाजा', E(29) - 2.4) - .3, E(29), 620, 90);
chip('Har dharm ke log · चादर', S(30) + .3, E(30), 110, 120, 'w');

// ================= CH4 MEWAR =================
chapter(4, 'MEWAR', 'मेवाड़ · चित्तौड़गढ़', 'KILE · GHERE · VIJAY', S(31));
shot(A('chittor'), S(31) + 2.2, E(32), {fin: .3, kb: [{scale: 1.05}, {scale: 1.22}]});
tag('BHARAT KE SABSE BADE KILON MEIN', 'CHITTORGARH', 'चित्तौड़गढ़', S(32) + .2, E(32), 600, 140);
shot(A('siege'), S(33), E(35));
['1303', '1535', '1568'].forEach((y, i) => { const t = S(33) + 1.8 + i * 1.1; Q(t, 'hit', -7); show(div('stamp', y, `left:${100 + i * 520}px;top:200px;font-size:170px`), t, E(33), {scale: 1.25}, .3); });
chip('3 BADE GHERE', S(33) + .3, E(33), 110, 120);
tag('PEHLA GHERA', 'ALAUDDIN KHALJI', 'अलाउद्दीन ख़िलजी', S(34) + .3, W(34, 'पद्मिनी', E(34) - 1.6) - .2, 600, 130);
chip('+ RANI PADMINI ki mashhoor kahaani', W(34, 'पद्मिनी', E(34) - 1.6) - .3, E(34), 110, 120, 'w');
show(div('big', 'PADMAVAT · 1540', 'left:0;right:0;top:380px;font-size:170px;color:#ffb547'), W(35, 'पद्मावत', S(35) + 2.5) - .4, E(35), {scale: 1.15});
chip('Malik Muhammad Jayasi ka kaavya · KAHAANI / LEGEND', S(35) + .3, E(35), 110, 640, 'w');
shot(R('kumbhal3'), S(36), E(36));
tag('15VI SADI', 'RANA KUMBHA', 'दर्जनों किले', S(36) + .3, E(36), 600, 140);
shot(R('kumbhal1'), S(37), E(37), {kb: [{scale: 1.2, xPercent: 3}, {scale: 1.05, xPercent: -3}]});
stat('~36 KM', 'Kumbhalgarh ki deewar', W(37, 'छत्तीस', S(37) + 2) - .3, E(37), 300);
chip('KEHTE HAIN · duniya ki 2nd sabse lambi deewar', W(37, 'कहते', E(37) - 2.5) - .2, E(37), 110, 560, 'w');
pmus('vijay3', S(38), E(38));
tag('JEET KI YAAD', 'VIJAY STAMBH', 'विजय स्तंभ · चित्तौड़', W(38, 'विजय', E(38) - 1.2) - .5, E(38), 640, 130);
shot(A('khanwa'), S(39), E(39));
stamp('1527', S(39) + .3, W(39, 'खानवा', S(39) + 3), 200);
tag('RANA SANGA vs BABUR', 'KHANWA', 'जीत · बाबर की', W(39, 'खानवा', S(39) + 3) - .2, E(39), 600, 140);

// ================= CH5 PRATAP =================
chapter(5, 'MAHARANA PRATAP', 'महाराणा प्रताप', 'MUGHAL · HALDIGHATI · CHETAK', S(40));
shot(A('akbar'), S(40) + 2.2, E(40), {fin: .3});
chip('AKBAR ki niti: LADAAI + RISHTE', S(40) + 2.5, E(40));
museum('amar_elephant', S(41), E(41), {wide: true});
tag('AMBER KE KACHHWAHA', 'RAJA MAN SINGH', 'अकबर के बड़े सेनापति', W(41, 'मान', S(41) + 2.5) - .3, E(41), 640, 120);
museum('raj_singh_horse', S(42), E(42));
show(div('big', 'MEWAR<br><span style="color:#ffb547">NAHIN JHUKA</span>', 'left:110px;top:330px;text-align:left;font-size:170px'), W(42, 'मेवाड़', S(42) + 1.8) - .2, E(42), {x: -40});
shot(R('pichola1'), S(43), E(43));
stamp('1568', S(43) + .3, W(43, 'उदयपुर', E(43) - 1.2), 200);
tag('NAYI RAJDHANI · UDAI SINGH', 'UDAIPUR', 'उदयपुर · 1559', W(43, 'उदयपुर', E(43) - 1.2) - .3, E(43), 600, 150);
pmus('pratap3', S(44), E(44));
tag('UDAI SINGH KE BETE', 'MAHARANA PRATAP', 'महाराणा प्रताप', S(44) + .3, E(44), 640, 120);
shot(A('haldighati'), S(45), E(45));
stamp('18 JUNE 1576', S(45) + .3, E(45), 170);
tag('PRATAP vs AKBAR KI SENA', 'HALDIGHATI', 'हल्दीघाटी', W(45, 'हल्दीघाटी', S(45) + 3) - .2, E(45), 620, 150);
shot(A('chetak'), S(46), E(47));
chip('Koi SAAF FAISLA nahin', S(46) + .3, W(46, 'चेतक', E(46) - 1) - .3, 110, 120, 'w');
big('CHETAK', W(46, 'चेतक', E(46) - 1) - .2, E(46) + .3, 380, '#ffb547');
chip('KEHTE HAIN · ghayal hokar bhi bachaa le gaya', S(47) + .3, E(47));
shot(A('guerrilla'), S(48), E(48));
tag('ARAVALLI SE LADE', 'HAAR NAHIN MAANI', 'मेवाड़ का बड़ा हिस्सा वापस', S(48) + .4, E(48), 600, 130);

// ================= CH6 BUILDERS =================
chapter(6, 'SHEHAR BASE', 'शहर और किले', 'JAISALMER · JODHPUR · BIKANER · JAIPUR', S(49));
mapIn(S(49) + 1.9, V.raj, .4);
tl.to('#raj', {opacity: .6, duration: .3}, S(49) + 1.9);
{ const g = G(); [['Jaisalmer', 1156], ['Jodhpur', 1459], ['Bikaner', 1488], ['Jaipur', 1727]].forEach(([c, y], i) => { const [x, yy] = pin(g, c, 4); mtext(g, [x, yy - 14], null, `${c.toUpperCase()} · ${y}`, 16, '#ffe38a', 'Cond'); }); mshow(g, S(49) + 2.2, E(49)); }
mapOut(E(49) - .3);
shot(R('jfort1'), S(50), E(50));
stamp('1156', S(50) + .3, W(50, 'जैसलमेर', S(50) + 3), 200);
tag('RAWAL JAISAL', 'SONAR QUILA', 'सोनार क़िला · जैसलमेर', W(50, 'सोनार', E(50) - 1) - .4, E(50), 600, 150);
shot(A('jlanes'), S(51), E(51));
show(div('big', 'ZINDA KILA!', 'left:0;right:0;top:380px;color:#ffd36e'), W(51, 'ज़िंदा', E(51) - 1) - .3, E(51) + .3, {scale: 1.15});
chip('Log aaj bhi kile ke ANDAR rehte hain', S(51) + .3, W(51, 'ज़िंदा', E(51) - 1) - .4);
shot(R('mehran5'), S(52), E(52));
stamp('1459', S(52) + .3, W(52, 'मेहरानगढ़', E(52) - 1.4), 200);
tag('RAO JODHA · JODHPUR', 'MEHRANGARH', 'मेहरानगढ़', W(52, 'मेहरानगढ़', E(52) - 1.4) - .3, E(52), 600, 150);
shot(R('junagarh1'), S(53), E(53));
stamp('1488', S(53) + .3, E(53), 200);
tag('RAO BIKA', 'BIKANER', 'बीकानेर · जूनागढ़ किला', W(53, 'बीकानेर', E(53) - 1) - .4, E(53), 600, 150);
shot(A('jaipur1727'), S(54), E(54), {kb: [{scale: 1.25}, {scale: 1.05}]});
stamp('1727', S(54) + .3, W(54, 'planning', S(54) + 4), 200);
tag('SAWAI JAI SINGH II', 'JAIPUR', 'सीधी सड़कें · चौकोर बाज़ार', W(54, 'जयपुर', S(54) + 3) - .2, E(54), 600, 150);
shot(R('jantar1'), S(55), E(55));
tag('ASTRONOMY KA SHAUK', 'JANTAR MANTAR', 'जंतर मंतर', W(55, 'जंतर', E(55) - 1.2) - .3, E(55), 600, 140);
shot(R('jantar4'), S(56), E(56), {kb: [{scale: 1.05}, {scale: 1.25, yPercent: -2}]});
tag('JANTAR MANTAR · JAIPUR', 'DHOOP-GHADI', 'दुनिया की सबसे बड़ी पत्थर की धूप-घड़ी', S(56) + .4, E(56), 600, 140);
shot(R('kumbhal4'), S(57), E(57));
{ const U = ['JANTAR MANTAR · 2010', 'HILL FORTS (6) · 2013', 'JAIPUR CITY · 2019']; U.forEach((u, i) => chip(u, S(57) + .5 + i * 1.3, E(57), 110, 140 + i * 95, i % 2 ? 'w' : '')); }
tag('', 'UNESCO', 'World Heritage', W(57, 'UNESCO', E(57) - 2) - .3, E(57), 640, 170);

// ================= CH7 MERGER =================
chapter(7, 'RIYAASAT SE RAJYA', 'रियासत से राज्य', '1818 – 1956', S(58));
museum('jawan_falcon', S(58) + 2.2, E(58), {fin: .3});
chip('Mughal KAMZOR · Maratha HAMLE', S(58) + 2.4, E(58));
shot(A('treaty'), S(59), E(59));
stamp('1818', S(59) + .3, E(59), 200);
chip('Riyaasatein + ANGREZ = SANDHI', S(59) + .6, E(59), 110, 440);
museum('bhim_singh', S(60), E(60));
show(div('tag', '<div class="tagh" style="font-size:110px">RAJA MAHAL MEIN</div><div class="tagh" style="font-size:110px;color:#ffb547">TAAQAT ANGREZON KE PAAS</div>', 'left:110px;top:560px'), S(60) + .4, E(60), {x: -40});
shot(A('uprising'), S(61), E(61));
stamp('1857', S(61) + .3, W(61, 'कोटा', S(61) + 2.5), 200);
chip('KOTA', W(61, 'कोटा', S(61) + 2.5) - .2, E(61), 110, 440);
tag('AUWA', 'THAKUR KUSHAL SINGH', 'ठाकुर कुशाल सिंह', W(61, 'कुशाल', E(61) - 1.4) - .4, E(61), 620, 110);
mapIn(S(62) - .3, V.rajW, .5);
tl.to('#raj', {opacity: .35, attr: {fill: '#3e62d6'}, duration: .4}, S(62));
{ // princely states: scattered dots that merge
  const g = G(); const pts = [[71.0, 27.0], [73.0, 26.3], [73.3, 28.0], [75.8, 26.9], [73.7, 24.6], [74.6, 24.9], [75.9, 25.2], [77.4, 27.2], [76.6, 27.6], [76.4, 26.0], [74.6, 26.4], [75.6, 25.5], [76.1, 24.6], [72.7, 24.6], [74.2, 23.6], [75.0, 27.6], [77.0, 26.6], [74.0, 29.0], [72.0, 25.5], [76.6, 25.0], [73.0, 25.0], [75.2, 24.0]];
  pts.forEach(([lon, lat], i) => { const [x, y] = P(lon, lat); const c = el('circle', {cx: x, cy: y, r: 9, fill: ['#ffb547', '#ff4f8b', '#58f0c2', '#8fb4ff'][i % 4], stroke: '#fff', 'stroke-width': 2, opacity: 0}, g); tl.to(c, {opacity: 1, duration: .2}, S(62) + .3 + i * .1); const [cx, cy] = P(74.2, 26.6); tl.to(c, {attr: {cx, cy, r: 3}, opacity: 0, duration: 1.2, ease: 'power2.in'}, S(64) + .2 + i * .03); });
  mshow(g, S(62), E(64), .1);
}
stamp('~22 RIYAASATEIN', W(62, 'दो', S(62) + 3) - .3, E(62), 120, 100);
chip('SARDAR PATEL ki pahal · 7 STAGES', S(63) + .3, E(63), 110, 120);
tl.to('#raj', {opacity: 1, attr: {fill: 'url(#bhg)'}, duration: .8}, S(64) + 1.4);
stamp('30 MARCH 1949', S(64) + .3, E(64), 120, 100);
chip('RAJASTHAN DIWAS', W(64, 'दिवस', E(64) - 1.2) - .3, E(64), 110, 900);
{ const g = G(); pin(g, 'Ajmer', 5); pin(g, 'Mount Abu', 5); mtext(g, 74.64, 26.05, '+ AJMER', 28, '#9df0b5', 'Cond'); mtext(g, 72.71, 24.15, '+ MOUNT ABU', 28, '#9df0b5', 'Cond'); mshow(g, W(65, 'अजमेर', S(65) + 1.5) - .2, E(65)); ring('Ajmer', 5, 40, W(65, 'अजमेर', S(65) + 1.5)); ring('Mount Abu', 5, 40, W(65, 'माउंट', S(65) + 2)); }
stamp('1 NOV 1956', S(65) + .3, E(65), 120, 100);
mapOut(E(65) - .3);

// ================= CH8 AAJ =================
chapter(8, 'AAJ KA RAJASTHAN', 'आज का राजस्थान', 'POKHRAN · SOLAR · MARBLE · SANGEET', S(66));
shot(A('pokhran'), S(67), E(67), {fin: .3});
tag('PARMAANU PAREEKSHAN', 'POKHRAN', '1974 · 1998', W(67, 'पोखरण', S(67) + .3), E(67), 600, 160);
shot(A('solar'), S(68), E(68));
show(div('big', 'NAYA SONA: <span style="color:#ffd36e">DHOOP</span>', 'left:0;right:0;top:300px;font-size:150px'), W(68, 'धूप', S(68) + 2.5) - .3, W(68, 'भड़ला', S(68) + 3.5) - .2, {scale: 1.15});
tag('DUNIYA KE SABSE BADE MEIN', 'BHADLA SOLAR PARK', 'भड़ला सोलर पार्क', W(68, 'भड़ला', S(68) + 3.5) - .3, E(68), 600, 120);
shot(A('marble'), S(69), E(69));
tag('TAJ MAHAL KA PATTHAR', 'MAKRANA', 'मकराना का संगमरमर', S(69) + .3, E(69), 600, 150);
shot(R('kalbelia2'), S(70), E(70));
{ const Mu = [['कालबेलिया', 'KALBELIA · UNESCO'], ['घूमर', 'GHOOMAR'], ['मांगणियार', 'MANGANIYAR']]; Mu.forEach(([w, n], i) => chip(n, W(70, w, S(70) + 1 + i), E(70), 110, 140 + i * 95, i % 2 ? 'w' : '')); }
museum('holi', S(71), E(71));
show(div('tag', '<div class="tagh" style="font-size:110px">SIRF DEKHA NAHIN,</div><div class="tagh" style="font-size:110px;color:#ffb547">MEHSOOS KIYA JAATA HAI</div>', 'left:110px;top:560px'), W(71, 'सिर्फ़', E(71) - 2.4) - .3, E(71), {x: -40});
chip('Har saal KARODON tourists', S(71) + .3, W(71, 'सिर्फ़', E(71) - 2.4) - .4);

// ================= CH9 SHEHAR =================
chapter(9, 'HAR SHEHAR KI PEHCHAAN', 'हर शहर की अपनी पहचान', 'AAPKA FAVOURITE KAUN-SA?', S(72));
mapIn(S(72) + 2.0, V.raj, .3);
tl.to('#raj', {opacity: .9, duration: .3}, S(72) + 2);
{ const g = G(); ['Jaipur', 'Jodhpur', 'Udaipur', 'Jaisalmer', 'Bikaner', 'Ajmer', 'Pushkar', 'Chittorgarh', 'Kota', 'Mount Abu', 'Bharatpur', 'Ranthambore'].forEach((c, i) => { const [x, y] = M.cities[c]; const d = el('circle', {cx: x, cy: y, r: 5, fill: '#fff', stroke: '#ff4f8b', 'stroke-width': 2.4, opacity: 0}, g); tl.to(d, {opacity: 1, duration: .15}, S(72) + 2.2 + i * .07); }); mshow(g, S(72) + 2, E(72), .1); }
mapOut(E(72) - .3);
shot(R('hawa3'), S(73), E(73)); city('JAIPUR', 'PINK CITY · 1876 · Prince of Wales', S(73) + .2, E(73));
shot(R('hawa1'), S(74), E(74), {kb: [{scale: 1.05}, {scale: 1.2}]}); city('HAWA MAHAL', '953 झरोखे · 1799', S(74) + .2, E(74));
shot(R('jodhpur1'), S(75), E(75)); city('JODHPUR', 'BLUE CITY · मेहरानगढ़ के नीचे', S(75) + .2, E(75));
shot(R('pichola4'), S(76), E(76)); city('UDAIPUR', 'CITY OF LAKES · झील पिछोला', S(76) + .2, E(76));
shot(R('jfort3'), S(77), W(77, 'सम', S(77) + 2.5) - .2); city('JAISALMER', 'GOLDEN CITY', S(77) + .2, W(77, 'सम', S(77) + 2.5) - .2);
shot(A('thar'), W(77, 'सम', S(77) + 2.5) - .2, E(77), {fin: .3}); chip('SAM KE TEELE', W(77, 'सम', S(77) + 2.5), E(77));
shot(R('junagarh1'), S(78), E(78), {kb: [{scale: 1.2}, {scale: 1.05}]}); city('BIKANER', 'भुजिया · ऊँट', S(78) + .2, E(78));
shot(A('dargah'), S(79), W(79, 'पुष्कर', S(79) + 2) - .2); city('AJMER', 'दरगाह शरीफ़', S(79) + .2, W(79, 'पुष्कर', S(79) + 2) - .2);
shot(R('pushkar5'), W(79, 'पुष्कर', S(79) + 2) - .2, E(79), {fin: .3}); city('PUSHKAR', 'ब्रह्मा मंदिर · ऊँट मेला', W(79, 'पुष्कर', S(79) + 2), E(79));
shot(R('vijay6'), S(80), E(80)); city('CHITTORGARH', 'मेवाड़ का गर्व', S(80) + .2, E(80));
shot(A('kota'), S(81), E(81)); city('KOTA', 'COACHING · कचौरी', S(81) + .2, E(81));
shot(A('abu'), S(82), W(82, 'दिलवाड़ा', E(82) - 2) - .2); city('MOUNT ABU', 'अकेला HILL STATION', S(82) + .2, W(82, 'दिलवाड़ा', E(82) - 2) - .2);
pmus('dilwara2', W(82, 'दिलवाड़ा', E(82) - 2) - .2, E(82), {wide: true}); chip('DILWARA · संगमरमर मंदिर', W(82, 'दिलवाड़ा', E(82) - 2), E(82), 110, 120, 'w');
shot(R('keoladeo2'), S(83), W(83, 'रणथंभौर', S(83) + 3) - .2); city('BHARATPUR', 'केवलादेव · पक्षियों का स्वर्ग', S(83) + .2, W(83, 'रणथंभौर', S(83) + 3) - .2);
shot(A('tiger'), W(83, 'रणथंभौर', S(83) + 3) - .2, E(83), {fin: .3}); city('RANTHAMBORE', 'बाघ!', W(83, 'रणथंभौर', S(83) + 3), E(83));
shot(A('daalbaati'), S(84), W(84, 'घेवर', S(84) + 5) - .4, {kb: [{scale: 1.05}, {scale: 1.25}]});
shot(A('sweets'), W(84, 'घेवर', S(84) + 5) - .4, E(84), {fin: .3});
{ const F = [['दाल', 'DAL-BAATI-CHURMA'], ['केर', 'KER-SANGRI'], ['लाल', 'LAAL MAAS'], ['घेवर', 'GHEVAR'], ['प्याज़', 'PYAAZ KACHORI']]; F.forEach(([w, n], i) => chip(n, W(84, w, S(84) + 1 + i * 1.1) - .1, E(84), 110, 120 + i * 92, i % 2 ? 'w' : '')); }
card(S(85), E(85), 'radial-gradient(ellipse at center,#3a1530,#05060d 75%)');
show(div('big', 'AAPKA <span style="color:#ffb547">FAVOURITE</span><br>KAUN-SA?', 'left:0;right:0;top:300px;font-size:180px'), S(85) + .2, E(85), {scale: 1.15});
show(div('chip', 'COMMENT mein likho! 👇', 'left:740px;top:720px;font-size:46px'), W(85, 'Comment', S(85) + 2.5) - .2, E(85), {y: 20});

// ================= END =================
shot(A('thar'), S(86), E(86), {kb: [{scale: 1.22}, {scale: 1.03}]});
tag('TOH YEH HAI', 'RAJASTHAN', 'रेगिस्तान में भी रंग कम नहीं', S(86) + .3, E(86), 600, 180);
shot(A('sunsetfort'), S(87), E(87));
tag('RAJA GAYE · RIYAASATEIN GAYIN', 'KILE KHADE HAIN', 'कहानियाँ सुनाते हुए', S(87) + .3, E(87), 600, 140);
card(S(88), 478, 'radial-gradient(ellipse at center,#1a1030,#05060d 75%)');
show(div('big', 'AGLA STATE?', 'left:0;right:0;top:330px;color:#ffb547'), S(88) + .3, E(88), {scale: 1.15});
show(div('chip', 'COMMENT mein batao!', 'left:760px;top:640px;font-size:44px'), W(88, 'Comment', E(88) - 1.6) - .2, E(88), {y: 20});
show(div('', `<div style="text-align:center;font:400 120px Cond;letter-spacing:.06em;color:#fff">JITNA JAANA,</div><div style="text-align:center;font:400 120px Cond;letter-spacing:.06em;color:#ffb547">UTNA ANJAANA.</div><div style="text-align:center;font:700 56px 'Noto Sans','Noto Sans Devanagari';color:#fffc;margin-top:20px">जितना जाना… उतना अनजाना</div><div style="text-align:center;margin-top:46px"><span class="chip" style="position:relative;font-size:52px;background:#ff2d2d;color:#fff;padding:14px 40px">SUBSCRIBE · XSifar</span></div>`, 'left:0;right:0;top:230px'), S(89), null, {scale: 1.1}, .7);
tl.to('#bug', {opacity: 0, duration: .5}, S(89));

// ================= register + captions =================
tl.to({}, {duration: .01}, 477);
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
const capt = $('capt'), CAPEND = TM[TM.length - 1].end + .4;
function frame(t) {
  const seg = TM.find(s => t >= s.start - 0.05 && t <= s.end + 0.35);
  if (seg && t < CAPEND) { if (capt.textContent !== seg.caption) capt.textContent = seg.caption; capt.style.opacity = 1; } else capt.style.opacity = 0;
}
window.addEventListener('hf-seek', e => frame(e.detail.time));
frame(0);
})();
