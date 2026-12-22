// EP3 Bihar: every visual beat, timed to the narration (audio/timing.json -> data.js, words.js).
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
for (const [n, d] of Object.entries(M.countries)) el('path', {d, fill: n === 'Nepal' ? '#2a3a6a' : '#141b35', stroke: '#33427a', 'stroke-width': 1.2, id: 'c_' + n}, $('gCountries'));
el('path', {d: M.india, fill: '#1c2650', stroke: '#6b82d6', 'stroke-width': 2, 'stroke-linejoin': 'round', id: 'india'}, $('gStates'));
const SID = n => 'st_' + n.replace(/\W/g, '');
for (const s of M.states) el('path', {d: s.d, fill: '#1c2650', stroke: '#4a5fa8', 'stroke-width': 1.3, 'stroke-linejoin': 'round', id: SID(s.name)}, $('gStates'));
const sd = n => M.states.find(s => s.name === n).d;
const hi = (n, fill, id, extra = {}) => el('path', {d: sd(n), fill, stroke: '#ffe2a8', 'stroke-width': 2.5, 'stroke-linejoin': 'round', id, opacity: 0, ...extra}, $('gHi'));
const bihar = hi('Bihar', 'url(#bhg)', 'bihar', {filter: 'url(#glow)'});
const RIV = {ganga: '#6fd3ff', gandak: '#58f0c2', bagmati: '#8fb4ff', kosi: '#c59bff', son: '#ffd27a', ghaghara: '#5d8bd6', yamuna: '#5d8bd6'};
for (const [n, d] of Object.entries(M.rivers)) {
  const p = el('path', {d, fill: 'none', stroke: RIV[n] || '#5d8bd6', 'stroke-width': n === 'ganga' ? 2.6 : 1.8, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', filter: 'url(#glow2)', id: 'r_' + n}, $('gRivers'));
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
  india: VBll(66, 6, 98, 37.5), north: VBll(73, 21.5, 92, 31), bihar: VBll(80.9, 23.7, 88.5, 27.7), biharC: VBll(82.9, 23.8, 88.4, 27.6),
  biharW: VBll(80.5, 22.6, 90.3, 28.4), east: VBll(79, 19, 92, 28.6), mauryan: VBll(62, 10, 94, 37),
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
  const d = div('ph', `<img class="bg" src="assets/img/${src}.jpg"><div class="shade"${o.shade ? ` style="background:${o.shade}"` : ''}></div><div class="ai">AI ILLUSTRATION</div>`, 'inset:0', phL);
  const [a, b] = o.kb || KBS[SI++ % KBS.length];
  tl.fromTo(d, {autoAlpha: 0}, {autoAlpha: 1, duration: o.fin ?? .6, ease: 'power1.inOut', immediateRender: false}, t0 - (o.fin ?? .6) / 2);
  tl.fromTo(d.querySelector('img'), a, {...b, duration: t1 - t0 + 1.2, ease: 'none', immediateRender: false}, t0 - .3);
  if (o.out === 'fade') tl.to(d, {autoAlpha: 0, duration: .5, ease: 'power1.inOut'}, t1 - .25);
  else tl.set(d, {autoAlpha: 0}, t1 + .8);
  return d;
}
const MUS = {
  pala_buddha: 'Buddha Calling on Earth to Witness · Bihar, Pala period, 800s', bodhgaya_plaque: 'Votive plaque, Temple at Bodhgaya · Bihar, 800s',
  gupta_coin: 'Gold coin of Chandragupta II · Gupta period, c. 400 CE', humayun_afghans: 'Humayun defeating the Afghans · Mughal, c. 1590',
  mithila_painting: 'Mithila (Madhubani) painting · Bihar, 1900s', pala_lokeshvara: 'Lokeshvara · Bihar, Pala dynasty, late 1000s',
  mahavira_kalpasutra: "Mahavira's initiation · Kalpa-sutra folio, c. 1475–1500", mithila_shiva: 'Shiva and Nandi · Mithila painting, Bihar, 1900s',
};
function museum(key, t0, t1, o = {}) {
  const wide = o.wide;
  const d = div('ph museum', `<img class="blur" src="assets/museum/${key}.jpg"><div class="frame${wide ? ' wide' : ''}"><img src="assets/museum/${key}.jpg"></div><div class="cred">${MUS[key]} · The Cleveland Museum of Art, Open Access (CC0)</div>`, 'inset:0', phL);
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

// ================= 1 COLD OPEN =================
shot('nalanda_fire', S(1), E(2) - 0.3, {fin: 1.2, kb: [{scale: 1.05}, {scale: 1.25, xPercent: -2}]});
tl.to('#bug', {opacity: 1, duration: 1}, 1.0);
stamp('c. 1193', S(1) + .3, W(1, 'नालंदा', 3.6));
tag('BIHAR', 'NALANDA', 'नालंदा', W(1, 'नालंदा', 3.6), E(1));
shot('nalanda_library', S(2) - .3, E(2));
chip('Duniya ki sabse purani universities mein se ek', S(2) + .4, E(2), 110, 120);
shot('nalanda_fire', S(3), E(3), {kb: [{scale: 1.25, xPercent: 3}, {scale: 1.1}], shade: 'rgba(5,8,20,.35)'});
chip('LIBRARY · मशहूर आग', W(3, 'library', S(3) + 2.5), E(3), 110, 120);
shot('ganga_patna', S(4), E(4));
tag('2500 SAAL', 'BAHUT PURANI', 'बहुत पुरानी कहानी', W(4, 'बहुत', S(4) + 2), E(4), 620, 140);
shot('bodhi_tree', S(5), W(5, 'महावीर', S(5) + 2));
tag('GYAAN', 'BUDDHA', 'बुद्ध', S(5) + .3, W(5, 'महावीर', S(5) + 2));
museum('mahavira_kalpasutra', W(5, 'महावीर', S(5) + 2), E(5), {wide: true});
tag('JANM', 'MAHAVIRA', 'महावीर', W(5, 'महावीर', S(5) + 2) + .2, E(5), 640, 130);
// 6 names wall
shot('gupta_court', S(6), E(6), {shade: 'rgba(5,8,20,.72)'});
{
  const names = [['चाणक्य', 'CHANAKYA'], ['चंद्रगुप्त', 'CHANDRAGUPTA'], ['अशोक', 'ASHOKA'], ['आर्यभट', 'ARYABHATA'], ['गुरु', 'GURU GOBIND SINGH']];
  names.forEach(([h, n], i) => { const t = W(6, h, S(6) + i * .8); show(div('name', n, `left:${120 + (i % 2) * 700}px;top:${170 + i * 140}px;color:${i % 2 ? '#ffb547' : '#fff'}`), t, E(6), {x: -40}, .4); });
}
// 7 + title
shot('ganga_patna', S(7), E(7) - 2.4, {kb: [{scale: 1.18}, {scale: 1.02}]});
chip('Chalo, samjhte hain BIHAR', S(7) + .3, E(7) - 2.6, 110, 120);
tl.to('#title', {autoAlpha: 1, duration: .5}, E(7) - 3.2);
tl.fromTo('#title .main', {scale: 1.15, opacity: 0}, {scale: 1, opacity: 1, duration: 1, ease: 'power3.out', immediateRender: false}, E(7) - 3.0);
tl.to('#title', {autoAlpha: 0, duration: .3}, E(7) - .2);

// ================= CH1 GEOGRAPHY =================
chapter(1, 'BHUGOL', 'भूगोल', 'GEOGRAPHY', S(8));
mapIn(S(8) + 2.0, V.india, .5);
tl.set('#bihar', {opacity: 0}, S(8));
tl.to('#bihar', {opacity: 1, duration: .6}, S(8) + 2.6);
tl.fromTo('#bihar', {scale: 1.15, transformOrigin: '50% 50%', transformBox: 'fill-box'}, {scale: 1, duration: .8, ease: 'back.out(1.6)', immediateRender: false}, S(8) + 2.6);
// 9 UP to the west, Ganga enters
vb(V.north, S(9) - .3, 2.2);
const up = hi('Uttar Pradesh', '#3e62d6', 'uphi', {stroke: '#9fb4ff', 'stroke-width': 1.4});
tl.to(up, {opacity: .55, duration: .4}, W(9, 'यूपी', S(9) + .6));
{ const g = G(); mtext(g, 80.8, 27.0, 'UTTAR PRADESH', 40, '#dfe6ff', 'Cond'); mtext(g, 85.7, 25.95, 'BIHAR', 46, '#fff', 'Cond'); mshow(g, W(9, 'यूपी', S(9) + .6), E(10)); }
river('ganga', W(9, 'गंगा', S(9) + 2.5), 2.6);
{ const g = G(); mtext(g, 83.75, 25.35, 'गंगा', 18, RIV.ganga); mshow(g, W(9, 'गंगा', S(9) + 2.5) + 1, E(14)); }
// 10 north / south
vb(V.biharW, S(10), 1.6);
tl.to(up, {opacity: .15, duration: .5}, S(10));
{ const g = G(); mtext(g, 85.9, 26.45, 'UTTAR BIHAR', 30, '#9df0b5', 'Cond'); mtext(g, 85.5, 24.75, 'DAKSHIN BIHAR', 30, '#ffcf9a', 'Cond'); mshow(g, W(10, 'उत्तर', S(10) + 2), E(10)); }
// 11-12 stats
vb(V.bihar, S(11) - .2, 1.4);
stat('94,163 KM²', 'Area · क्षेत्रफल', S(11) + .2, E(12), 250);
stat('38', 'Districts · ज़िले', W(11, 'अड़तीस', S(11) + 2.6), E(12), 480);
stat('~13 CRORE', 'Aabaadi · Desh ke TOP 3 states', W(12, 'तेरह', S(12) + 1.4), E(12), 710);
// 13 neighbours
vb(V.east, S(13) - .2, 1.5);
{
  const g = G(); const N = [['नेपाल', 'NEPAL', 85.3, 27.6], ['झारखंड', 'JHARKHAND', 85.5, 23.5], ['बंगाल', 'WEST BENGAL', 88.1, 23.4], ['यूपी', 'UP', 81.3, 26.3]];
  N.forEach(([w, n, lon, lat], i) => { const t = W(13, w, S(13) + i * 1.1); const tx = mtext(g, lon, lat, n, 34, '#dfe6ff', 'Cond'); tx.setAttribute('opacity', 0); tl.to(tx, {opacity: 1, duration: .3}, t); });
  ['Jharkhand', 'West Bengal'].forEach((n, i) => { const o = hi(n, '#3e62d6', 'nb' + i, {stroke: '#9fb4ff', 'stroke-width': 1.2}); tl.to(o, {opacity: .45, duration: .3}, W(13, i ? 'बंगाल' : 'झारखंड', S(13) + 1 + i)); tl.to(o, {opacity: 0, duration: .4}, E(13)); });
  tl.to('#c_Nepal', {attr: {fill: '#4b67c9'}, duration: .3}, W(13, 'नेपाल', S(13) + .3)); tl.to('#c_Nepal', {attr: {fill: '#2a3a6a'}, duration: .4}, E(13));
  tl.to(up, {opacity: .45, duration: .3}, W(13, 'यूपी', S(13) + 3.4)); tl.to(up, {opacity: 0, duration: .4}, E(13));
  mshow(g, S(13), E(13), .1);
}
// 14 rivers
vb(V.biharC, S(14) - .2, 1.4);
{
  const g = G(); const R = [['gandak', 'गंडक', 'GANDAK', 84.55, 26.75], ['bagmati', 'बागमती', 'BAGMATI', 85.75, 26.55], ['kosi', 'कोसी', 'KOSI', 87.25, 26.3], ['son', 'सोन', 'SON', 84.25, 24.75]];
  R.forEach(([r, w, n, lon, lat], i) => { const t = W(14, w, S(14) + 1.2 + i * 1.2); river(r, t - .2, 1.4); const tx = mtext(g, lon, lat, n, 17, RIV[r], 'Cond'); tx.setAttribute('opacity', 0); tl.to(tx, {opacity: 1, duration: .3}, t); });
  mshow(g, S(14), E(14), .1);
}
// 15 Kosi
shot('kosi_flood', S(15), E(15));
tag('KOSI', 'BIHAR KA SHOK', 'बिहार का शोक', W(15, 'बिहार', S(15) + 4), E(15), 600, 130);
mapOut(S(15) + .4);
// 16 crops
shot('makhana', S(16), S(16) + 3.6);
chip('Dhaan · Gehun · Makka', S(16) + .4, S(16) + 3.4);
shot('litchi', S(16) + 3.6, E(16));
chip('Litchi · Makhana', S(16) + 3.9, E(16), 110, 120, 'w');
// 17-18 name
shot('vihara', S(17), E(18), {kb: [{scale: 1.05}, {scale: 1.25}]});
show(div('big', 'VIHARA <span style="color:#ffb547">→</span> BIHAR', 'left:0;right:0;top:400px'), W(17, 'विहार', S(17) + 2.5), E(17), {scale: 1.1});
chip('Vihara = Bauddh math', W(17, 'बौद्ध', S(17) + 4), E(17), 110, 120);
big('BIHAR', W(18, 'बिहार', E(18) - 1.4), E(18) + .3, 380, '#ffb547');

// ================= CH2 MAGADH =================
chapter(2, 'MAGADH', 'मगध', '2500 SAAL PEHLE', S(19));
shot('rajgir_hills', S(19) + 2.2, E(19), {fin: .3});
// 20 mahajanapada on map
mapIn(S(20) - .3, V.north, .5);
tl.to('#bihar', {opacity: .35, duration: .3}, S(20) - .3);
{
  const g = G(); const J = [[85.4, 25.0, 'MAGADH'], [85.2, 26.0, 'VAJJI'], [86.9, 25.2, 'ANGA'], [83.0, 25.3, 'KASHI'], [81.9, 26.9, 'KOSALA'], [80.2, 26.5, 'PANCHALA'], [78.1, 25.6, 'CHEDI'], [79.0, 23.8, 'AVANTI']];
  J.forEach(([lon, lat, n], i) => { const [x, y] = P(lon, lat); const c = el('circle', {cx: x, cy: y, r: 6, fill: i ? '#9fb4ff' : '#ffb547', opacity: 0}, g); const tx = mtext(g, lon, lat - .28, n, 22, i ? '#dfe6ff' : '#ffb547', 'Cond'); tx.setAttribute('opacity', 0); tl.to([c, tx], {opacity: 1, duration: .25}, S(20) + .5 + i * .3); });
  mshow(g, S(20), E(20), .1);
}
chip('16 MAHAJANAPADA', W(20, 'सोलह', S(20) + 1.5), E(20), 110, 120);
mapOut(E(20) - .2);
// 21 Magadh / Rajgir
shot('rajgir_hills', S(21), E(21), {kb: [{scale: 1.2, xPercent: 2}, {scale: 1.04}]});
tag('SABSE TAAQATWAR', 'MAGADH', 'मगध', W(21, 'मगध', S(21) + 2), W(21, 'राजगीर', S(21) + 4) + .2);
tag('CAPITAL', 'RAJGIR', 'राजगीर · 5 पहाड़ियाँ', W(21, 'राजगीर', S(21) + 4), E(21));
// 22-23 Vaishali
shot('vaishali_assembly', S(22), E(23));
tag('VAISHALI · LICCHAVI', 'SABHA KA RAAJ', 'राजा नहीं, सभा', W(22, 'सभा', S(22) + 2.5), E(22), 600, 130);
chip('Duniya ke sabse purane REPUBLICS mein', S(23) + .3, E(23));
// 24 Mahavira
museum('mahavira_kalpasutra', S(24), E(24), {wide: true});
tag('JAIN DHARM', 'MAHAVIRA', '24वें तीर्थंकर', S(24) + .3, E(24), 640, 130);
// 25 Buddha
shot('bodhi_tree', S(25), E(25), {kb: [{scale: 1.02}, {scale: 1.22, yPercent: -2}]});
tag('GAYA KE PAAS', 'BUDDHA', 'बुद्ध · ज्ञान', W(25, 'बुद्ध', E(25) - 1.6), E(25));
// 26 Bodh Gaya
museum('bodhgaya_plaque', S(26), E(26));
tag('UNESCO WORLD HERITAGE', 'BODH GAYA', 'महाबोधि मंदिर', S(26) + .3, E(26), 560, 130);
// 27 two religions
museum('pala_buddha', S(27), E(27), {out: 'fade'});
show(div('chip', '2 DHARM · 1 ZAMEEN · 1 DAUR', 'left:110px;top:460px;font-size:46px'), S(27) + .6, E(27), {x: -30});

// ================= CH3 MAURYA =================
chapter(3, 'MAURYA', 'मौर्य साम्राज्य', '321 BC – 185 BC', S(28));
shot('pataliputra', S(28) + 2.2, E(28), {fin: .3});
tag('NAYI CAPITAL', 'PATALIPUTRA', 'आज का पटना', W(28, 'पाटलिपुत्र', S(28) + 3), E(28), 600, 130);
shot('chanakya', S(29), E(29));
stamp('c. 321 BC', S(29) + .4, W(29, 'चाणक्य', S(29) + 5));
tag('GURU · SHISHYA', 'CHANAKYA', 'चाणक्य', W(29, 'चाणक्य', S(29) + 5), W(29, 'चंद्रगुप्त', S(29) + 7));
tag('', 'CHANDRAGUPTA', 'चंद्रगुप्त मौर्य', W(29, 'चंद्रगुप्त', S(29) + 7), E(29), 640, 140);
shot('maurya_army', S(30), E(30));
tag('NANDA RAAJ KHATAM', 'MAURYA EMPIRE', 'मौर्य साम्राज्य', W(30, 'मौर्य', S(30) + 3), E(30), 600, 140);
shot('pataliputra', S(31), E(31), {kb: [{scale: 1.25, xPercent: -3}, {scale: 1.08}]});
chip('Megasthenes · Greek raajdoot', S(31) + .3, E(31));
stat('570', 'Burj · towers', W(31, 'पाँच', S(31) + 3.5), E(31), 330);
stat('64', 'Darwaaze · gates', W(31, 'चौंसठ', S(31) + 6), E(31), 560);
shot('maurya_army', S(32), E(32), {shade: 'rgba(5,8,20,.55)', out: 'fade'});
big('ASHOKA', W(32, 'अशोक', S(32) + 1.5), E(32), 400, '#ffb547');
// 33 empire map
mapIn(S(33) - .2, V.mauryan, .5);
tl.to('#bihar', {opacity: 1, duration: .3}, S(33));
{
  const g = G(); pin(g, 'Patna', 16); mtext(g, 85.6, 28.2, 'PATALIPUTRA', 90, '#ffe38a', 'Cond');
  arrow(g, 'Patna', [67.5, 34.0], W(33, 'अफ़ग़ानिस्तान', S(33) + .8), 1.2, '#ffb547', 7); mtext(g, 67.5, 35.4, 'AFGHANISTAN', 105, '#fff', 'Cond');
  arrow(g, 'Patna', [89.0, 23.2], W(33, 'बंगाल', S(33) + 2), .9, '#ffb547', 7); mtext(g, 90.6, 22.0, 'BENGAL', 105, '#fff', 'Cond');
  arrow(g, 'Patna', [76.0, 14.5], W(33, 'कर्नाटक', S(33) + 3.2), 1.2, '#ffb547', 7); mtext(g, 76.0, 12.9, 'KARNATAKA', 105, '#fff', 'Cond');
  mshow(g, S(33), E(33), .1);
}
mapOut(E(33) - .3);
shot('kalinga', S(34), E(34));
tag('YUDDH KE BAAD', 'KALINGA', 'तलवार छोड़ दी', S(34) + .5, E(34));
shot('ashoka_pillar', S(35), E(36));
chip('Dhamma ke sandesh', S(35) + .4, W(35, 'वैशाली', S(35) + 3.5));
chip('VAISHALI · LAURIYA · aaj bhi khade', W(35, 'वैशाली', S(35) + 3.5), E(35), 110, 120, 'w');
tag('ASHOKA KE SHER', 'NATIONAL EMBLEM', 'राष्ट्रीय प्रतीक', W(36, 'शेरों', S(36) + 1.5), E(36), 600, 120);

// ================= CH4 GYAAN =================
chapter(4, 'GYAAN KI DHARTI', 'ज्ञान की धरती', 'GUPTA · NALANDA · VIKRAMSHILA', S(37));
museum('gupta_coin', S(37) + 2.2, E(37), {wide: true});
tag('c. 320 AD', 'GUPTA EMPIRE', 'गुप्त साम्राज्य', W(37, 'गुप्त', S(37) + 4), E(37), 640, 130);
shot('gupta_court', S(38), E(38));
tag('SCIENCE · MATHS · KALA', 'GOLDEN AGE', '', S(38) + .5, E(38), 640, 160);
shot('aryabhata', S(39), E(40));
stamp('AGE 23', W(39, 'तेईस', S(39) + 2.5), W(39, 'आर्यभटीय', E(39) - 1.5), 200);
tag('KUSUMAPURA', 'ARYABHATIYA', 'आर्यभटीय', W(39, 'आर्यभटीय', E(39) - 1.5), E(39), 600, 140);
chip('Dharti apni dhuri par ghoomti hai', S(40) + .4, E(40));
show(div('big', 'π ≈ 3.1416', 'left:0;right:0;top:420px;color:#ffb547;font-family:Cond,"Noto Sans"'), W(40, 'लगभग', S(40) + 4), E(40), {scale: 1.2});
shot('nalanda_library', S(41), E(41));
tag('c. 5th century', 'NALANDA', 'नालंदा महाविहार', W(41, 'नालंदा', S(41) + 3), E(41));
shot('nalanda_gate', S(42), E(42));
chip('China · Korea · Tibet', S(42) + .3, W(42, 'entrance', S(42) + 5));
show(div('big', 'ENTRANCE: <span style="color:#ff6b6b">TOUGH!</span>', 'left:0;right:0;top:400px;font-size:170px'), W(42, 'entrance', S(42) + 5), E(42), {scale: 1.2});
shot('nalanda_library', S(43), E(43), {kb: [{scale: 1.2, xPercent: -3}, {scale: 1.05}]});
tag('CHINA SE', 'XUANZANG', 'ह्वेनसांग', S(43) + .4, E(43));
shot('vikramshila', S(44), E(44));
tag('PALA RAJA · BHAGALPUR', 'VIKRAMSHILA', 'विक्रमशिला', W(44, 'विक्रमशिला', S(44) + 3), E(44), 600, 140);
museum('pala_lokeshvara', S(45), E(45), {out: 'fade'});
show(div('tag', '<div class="tagh" style="font-size:100px">DUNIYA PADHNE</div><div class="tagh" style="font-size:100px;color:#ffb547">BIHAR AATI THI</div>', 'left:110px;top:380px'), S(45) + .4, E(45), {x: -40});

// ================= CH5 SHER SHAH =================
chapter(5, 'SHER SHAH', 'शेरशाह', 'c. 1200 – 1666', S(46));
shot('khalji_army', S(46) + 2.2, E(46), {fin: .3});
shot('nalanda_fire', S(47), E(47), {shade: 'rgba(5,8,20,.4)'});
chip('Nalanda + Vikramshila: TABAAH', S(47) + .3, W(47, 'दिल्ली', S(47) + 3));
chip('Bihar → Delhi Sultanate', W(47, 'दिल्ली', S(47) + 3), E(47), 110, 120, 'b');
shot('gt_road', S(48), E(48), {shade: 'rgba(5,8,20,.6)'});
tag('SASARAM', 'FARID', 'फ़रीद', W(48, 'फ़रीद', S(48) + 3), W(48, 'शेरशाह', E(48) - 2.5), 600, 150);
show(div('big', 'SHER SHAH SURI', 'left:0;right:0;top:420px;color:#ffb547;font-size:200px'), W(48, 'शेरशाह', E(48) - 2.5), E(48), {scale: 1.15});
shot('sher_tiger', S(49), E(49));
tag('KEHTE HAIN…', 'SHER KHAN', 'शेर ख़ान', W(49, 'शेर', E(49) - 1.5), E(49), 640, 140);
museum('humayun_afghans', S(50), E(50));
stamp('1539', S(50) + .2, W(50, 'कन्नौज', S(50) + 3), 200);
chip('CHAUSA · KANNAUJ', S(50) + .4, E(50), 110, 120);
tag('MUGHAL BAADSHAH', 'HUMAYUN HAARA', 'हुमायूँ भागा', W(50, 'हुमायूँ', S(50) + 4), E(50), 620, 110);
shot('rupiya', S(51), E(52), {kb: [{scale: 1.05}, {scale: 1.3}]});
tag('5 SAAL KA RAAJ', 'RUPIYA', 'चाँदी का रुपया', W(51, 'रुपया', S(51) + 3), W(51, 'ग्रैंड', S(51) + 4.5));
chip('+ GRAND TRUNK ROAD', W(51, 'ग्रैंड', S(51) + 4.5), E(51));
show(div('big', '₹ = RUPIYA', 'left:0;right:0;top:420px;color:#ffb547;font-family:Cond,"Noto Sans"'), S(52) + .3, E(52), {scale: 1.2});
// 53 tomb: map pin Sasaram
mapIn(S(53) - .3, V.bihar, .5);
{ const g = G(); pin(g, 'Sasaram', 4); mtext(g, 84.03, 24.72, 'SASARAM', 22, '#ffe38a', 'Cond'); mtext(g, 84.03, 24.6, 'मक़बरा · झील के बीच', 12, '#fff'); mshow(g, S(53), E(53)); ring('Sasaram', 4, 26, S(53) + .6); }
mapOut(E(53) - .3);
shot('ganga_patna', S(54), E(55), {kb: [{scale: 1.1}, {scale: 1.24, xPercent: 3}]});
tag('SHER SHAH NE BASAAYA', 'PATNA', 'पटना · क़िला', S(54) + .4, E(54));
stamp('1666', S(55) + .3, W(55, 'गुरु', S(55) + 3), 200);
tag('SIKHON KE 10VE GURU', 'GURU GOBIND SINGH JI', 'गुरु गोबिंद सिंह जी', W(55, 'गुरु', S(55) + 3), E(55), 600, 110);
card(S(56), E(56), 'radial-gradient(ellipse at center,#2a1d0c,#05060d 75%)');
show(div('big', 'TAKHT SRI<br><span style="color:#ffb547">PATNA SAHIB</span>', 'left:0;right:0;top:300px;font-size:190px'), S(56) + .3, E(56), {scale: 1.1});
chip('Sikhon ke 5 Takhton mein se ek', W(56, 'पाँच', S(56) + 3), E(56), 640, 800);

// ================= CH6 COMPANY =================
chapter(6, 'COMPANY RAAJ', 'कंपनी राज · 1857', '1764 – 1858', S(57));
shot('buxar', S(57) + 2.2, E(58), {fin: .3});
stamp('1764 · BUXAR', S(57) + 2.4, E(57), 200);
chip('Bengal · Bihar · Orissa ka LAGAAN → Company', S(58) + .4, E(58));
shot('famine', S(59), E(61));
stamp('1770', S(59) + .3, E(59), 200);
chip('Bhayankar akaal · laakhon maut', S(59) + .5, E(59), 110, 120, 'w');
tag('PATNA · ANAAJ GODAAM', 'GOLGHAR', 'गोलघर', W(60, 'गोलघर', E(60) - 1.5), E(60));
show(div('big', 'KABHI POORA<br><span style="color:#ffb547">BHARA NAHIN!</span>', 'left:0;right:0;top:330px;font-size:170px'), S(61) + .3, E(61), {scale: 1.15});
shot('kunwar_singh', S(62), E(62));
stamp('1857', S(62) + .3, W(62, 'बाबू', S(62) + 4), 200);
tag('80 SAAL KI UMAR', 'VEER KUNWAR SINGH', 'बाबू वीर कुँवर सिंह', W(62, 'बाबू', S(62) + 4), E(62), 600, 120);
mapIn(S(63) - .3, V.bihar, .5);
{ const g = G(); pin(g, 'Jagdishpur', 4); mtext(g, 84.42, 25.62, 'JAGDISHPUR', 22, '#ffe38a', 'Cond'); arrow(g, 'Jagdishpur', [83.4, 26.0], S(63) + .8, 1.2, '#ff6b6b', 1.6); arrow(g, 'Jagdishpur', [84.0, 24.6], S(63) + 1.8, 1.2, '#ff6b6b', 1.6); mshow(g, S(63), E(63)); }
mapOut(E(63) - .3);
shot('kunwar_singh', S(64), E(65), {kb: [{scale: 1.25}, {scale: 1.06}]});
chip('Haath Ganga ko arpan', W(64, 'अर्पण', E(64) - 1.5), E(64));
tag('AAKHRI JEET', 'JAGDISHPUR', 'झंडा फिर फहराया', S(65) + .4, E(65), 620, 140);

// ================= CH7 NAYA BIHAR =================
chapter(7, 'NAYA BIHAR', 'नया बिहार', '1912 – 1947', S(66));
mapIn(S(66) + 1.8, V.east, .4);
{
  const pres = ['Bihar', 'Jharkhand', 'Odisha', 'West Bengal'].map((n, i) => hi(n, '#3e62d6', 'pr' + i, {stroke: '#9fb4ff', 'stroke-width': 1.3}));
  tl.set('#bihar', {opacity: 0}, S(66));
  tl.to(pres, {opacity: .6, duration: .4}, S(66) + 2.4);
  const g = G(); mtext(g, 86.5, 21.0, 'BENGAL PRESIDENCY', 40, '#dfe6ff', 'Cond'); mshow(g, S(66) + 2.4, E(66));
  // 67 Bihar & Orissa
  tl.to(pres[3], {opacity: 0, duration: .5}, W(67, 'province', S(67) + 3));
  tl.to([pres[0], pres[1], pres[2]], {attr: {fill: '#ff9f1c'}, opacity: .75, duration: .5}, W(67, 'province', S(67) + 3));
  stamp('22 MARCH 1912', S(67) + .3, E(67), 160, 100);
  chip('BIHAR DIWAS', W(67, 'दिवस', E(67) - 1.5), E(67), 110, 400);
  // 68 Orissa separates
  tl.to(pres[2], {opacity: 0, y: 40, duration: .8}, S(68) + .6);
  stamp('1936', S(68) + .3, E(68), 160);
  tl.to([pres[0], pres[1]], {opacity: 0, duration: .4}, E(68));
}
mapOut(E(68) - .3);
shot('indigo', S(69), E(72));
stamp('1917', S(69) + .3, W(69, 'राजकुमार', S(69) + 3), 200);
tag('CHAMPARAN KA KISAAN', 'RAJKUMAR SHUKLA', 'राजकुमार शुक्ल', W(69, 'राजकुमार', S(69) + 3), E(69), 600, 120);
chip('Zabardasti NEEL ki kheti', S(70) + .4, E(70));
tag('GANDHI JI', 'PEHLA SATYAGRAHA', 'चंपारण सत्याग्रह', W(71, 'चंपारण', S(71) + 1.5), E(71), 600, 120);
chip('Angrezon ko jhukna pada', S(72) + .3, E(72), 110, 120, 'w');
mapIn(S(73) - .3, V.bihar, .5);
{ const g = G(); pin(g, 'Ziradei', 4); mtext(g, 84.2, 26.33, 'ZIRADEI', 22, '#ffe38a', 'Cond'); mshow(g, S(73), E(73)); ring('Ziradei', 4, 26, W(73, 'ज़ीरादेई', S(73) + 2)); }
tag('AZAAD BHARAT KE PEHLE RASHTRAPATI', 'DR. RAJENDRA PRASAD', 'डॉ. राजेंद्र प्रसाद', W(73, 'डॉक्टर', S(73) + 3), E(73), 640, 110);
mapOut(E(73) - .3);

// ================= CH8 AAJ =================
chapter(8, 'AAJ KA BIHAR', 'आज का बिहार', '1947 – AAJ', S(74));
shot('jp_rally', S(74) + 2.2, E(76), {fin: .3});
stamp('1974', S(74) + 2.4, E(74), 200);
tag('PATNA · GANDHI MAIDAN', 'JP', 'जयप्रकाश नारायण', S(75) + .3, W(75, 'सम्पूर्ण', E(75) - 1.6));
show(div('big', 'SAMPOORNA<br><span style="color:#ffb547">KRANTI!</span>', 'left:0;right:0;top:330px;font-size:200px'), W(75, 'सम्पूर्ण', E(75) - 1.6), E(75), {scale: 1.2});
chip('Delhi ki sarkaar tak hil gayi', S(76) + .4, E(76));
mapIn(S(77) - .3, V.east, .5);
{
  const jh = hi('Jharkhand', '#ff9f1c', 'jh2', {stroke: '#ffe2a8'});
  tl.to(['#bihar', jh], {opacity: 1, duration: .4}, S(77));
  stamp('15 NOV 2000', S(77) + .3, E(78), 160);
  tl.to(jh, {attr: {fill: '#2f9e6a'}, y: 50, duration: 1.0, ease: 'power2.inOut'}, W(77, 'झारखंड', E(77) - 1.4));
  const g = G(); mtext(g, 85.5, 22.6, 'JHARKHAND', 44, '#9df0b5', 'Cond'); mtext(g, 86.9, 25.55, 'BIHAR', 44, '#fff', 'Cond'); mshow(g, W(77, 'झारखंड', E(77) - 1.4), E(78));
  chip('Koyla · Loha · Khadaanein → JHARKHAND', S(78) + .3, W(78, 'बिहार', S(78) + 4), 110, 840, 'b');
  chip('Nadiyaan · Khet · LOG → BIHAR', W(78, 'बिहार', S(78) + 4), E(78), 110, 840);
  tl.to([jh, '#bihar'], {opacity: 0, duration: .4}, E(78) - .3);
}
mapOut(E(78) - .3);
shot('patna_today', S(79), E(80));
tag('SABSE BADI TAAQAT', 'LOG', 'लोग · देश के सबसे जवान states में', S(79) + .4, E(79), 600, 160);
chip('Civil services · har bada shehar', S(80) + .3, E(80));
shot('chhath', S(81), E(81));
tag('DELHI → DUBAI → NEW YORK', 'CHHATH PUJA', 'छठ पूजा', S(81) + .4, E(81), 600, 140);

// ================= CH9 SHEHAR =================
chapter(9, 'SHEHAR', 'बिहार के शहर', 'CITIES · FOOD', S(82));
mapIn(S(82) + 2, V.bihar, .4);
tl.to('#bihar', {opacity: .9, duration: .4}, S(82) + 2);
{
  const g = G(); ['Patna', 'Gaya', 'Rajgir', 'Nalanda', 'Bhagalpur', 'Muzaffarpur', 'Darbhanga', 'Madhubani', 'Sitamarhi', 'Sasaram', 'Munger', 'Hajipur'].forEach((c, i) => {
    const [x, y] = M.cities[c]; const d = el('circle', {cx: x, cy: y, r: 3.5, fill: '#fff', stroke: '#ff4f8b', 'stroke-width': 1.8, opacity: 0}, g); tl.to(d, {opacity: 1, duration: .2}, S(82) + 2.5 + i * .12);
  });
  mshow(g, S(82) + 2, E(82), .1);
}
mapOut(E(82) - .3);
const city = (name, dev, t0, t1, top = 640) => show(div('', `<div class="cityn">${name}</div><div class="dev" style="font:700 52px 'Noto Sans','Noto Sans Devanagari';color:#ffcf8a;text-shadow:0 6px 30px #000">${dev}</div>`, `left:110px;top:${top}px`), t0, t1, {x: -40});
shot('patna_today', S(83), E(83)); city('PATNA', 'Capital · गोलघर · गांधी मैदान · पटना साहिब', S(83) + .2, E(83));
shot('bodhi_tree', S(84), E(84)); city('GAYA', 'पिंडदान · पास में बोधगया', S(84) + .2, E(84));
shot('rajgir_hills', S(85), E(85)); city('RAJGIR', 'गर्म कुंड · विश्व शांति स्तूप', S(85) + .2, E(85));
shot('nalanda_gate', S(86), E(86)); city('NALANDA', 'नई नालंदा यूनिवर्सिटी', S(86) + .2, E(86));
card(S(87), E(87), 'linear-gradient(135deg,#3a1d0a,#7a3f12 45%,#1a0d05)'); city('BHAGALPUR', 'SILK CITY · तसर सिल्क', S(87) + .2, E(87), 420);
shot('litchi', S(88), E(88)); city('MUZAFFARPUR', 'शाही लीची · GI TAG', S(88) + .2, E(88));
shot('madhubani', S(89), E(89)); city('MADHUBANI', 'मिथिला · पेंटिंग · मखाना', S(89) + .2, E(89));
shot('makhana', S(90), E(90)); chip('Bharat ka zyaadatar MAKHANA → BIHAR', S(90) + .3, E(90));
museum('mithila_shiva', S(91), E(91)); city('SITAMARHI', 'माता सीता की जन्मभूमि', S(91) + .2, E(91));
mapIn(S(92) - .3, V.bihar, .5);
{ const g = G(); pin(g, 'Sasaram', 4); pin(g, 'Munger', 4); mtext(g, 84.03, 24.75, 'SASARAM · मक़बरा', 15, '#ffe38a'); mtext(g, 86.47, 25.5, 'MUNGER · योग', 15, '#9df0b5'); mshow(g, S(92), E(92)); }
mapOut(E(92) - .3);
shot('sonepur', S(93), E(93)); city('SONEPUR', 'हाजीपुर के केले · सोनपुर मेला', S(93) + .2, E(93));
shot('litti_chokha', S(94), E(95), {kb: [{scale: 1.05}, {scale: 1.3}]});
{
  const F = [['लिट्टी', 'LITTI-CHOKHA'], ['सत्तू', 'SATTU'], ['तिलकुट', 'TILKUT · GAYA'], ['खाजा', 'KHAJA · SILAO']];
  F.forEach(([w, n], i) => chip(n, W(94, w, S(94) + 1 + i * 1.1), E(94), 110, 140 + i * 90, i % 2 ? 'w' : ''));
}
show(div('big', 'PIZZA <span style="color:#ff6b6b">BHOOL JAAOGE!</span>', 'left:0;right:0;top:420px;font-size:150px'), W(95, 'pizza', E(95) - 1.5), E(95), {scale: 1.2});

// ================= END =================
shot('ganga_patna', S(96), E(96), {kb: [{scale: 1.02}, {scale: 1.2}]});
tag('TOH YEH HAI', 'BIHAR', 'बुद्ध · गणराज्य · साम्राज्य', S(96) + .3, E(96), 600, 180);
mapIn(S(97) - .3, V.biharW, .5);
tl.to('#bihar', {opacity: 1, duration: .4}, S(97));
show(div('big', 'RAAJ BADLE · BORDER BADLE', 'left:0;right:0;top:120px;font-size:110px'), S(97) + .3, E(97), {y: -20});
mapOut(E(97) - .3);
shot('nalanda_gate', S(98), E(98));
tag('NALANDA KI TARAH', 'PHIR SE UTHTA HAI', 'फिर से उठ खड़ा होता है', S(98) + .3, E(98), 600, 130);
shot('ganga_patna', S(99), E(99), {kb: [{scale: 1.2}, {scale: 1.04}]});
chip('Ganga → Bengal ki or', S(99) + .4, E(99));
card(S(100), 566, 'radial-gradient(ellipse at center,#1a1030,#05060d 75%)');
show(div('big', 'AGLA STATE?', 'left:0;right:0;top:330px;color:#ffb547'), S(100) + .3, E(100), {scale: 1.15});
show(div('chip', 'COMMENT mein batao!', 'left:760px;top:640px;font-size:44px'), W(100, 'Comment', S(100) + 3), E(100), {y: 20});
show(div('', `<div style="text-align:center;font:400 120px Cond;letter-spacing:.06em;color:#fff">JITNA JAANA,</div><div style="text-align:center;font:400 120px Cond;letter-spacing:.06em;color:#ffb547">UTNA ANJAANA.</div><div style="text-align:center;font:700 56px 'Noto Sans','Noto Sans Devanagari';color:#fffc;margin-top:20px">जितना जाना… उतना अनजाना</div><div style="text-align:center;margin-top:46px"><span class="chip" style="position:relative;font-size:52px;background:#ff2d2d;color:#fff;padding:14px 40px">SUBSCRIBE · XSifar</span></div>`, 'left:0;right:0;top:230px'), S(101), null, {scale: 1.1}, .7);
tl.to('#bug', {opacity: 0, duration: .5}, S(101));

// ================= register + captions =================
tl.to({}, {duration: .01}, 565);
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
const capt = $('capt');
function frame(t) {
  const seg = TM.find(s => t >= s.start - 0.05 && t <= s.end + 0.35);
  if (seg && t < 553) { if (capt.textContent !== seg.caption) capt.textContent = seg.caption; capt.style.opacity = 1; } else capt.style.opacity = 0;
}
window.addEventListener('hf-seek', e => frame(e.detail.time));
frame(0);
})();
