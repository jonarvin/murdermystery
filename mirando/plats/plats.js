(async () => {
const $ = i => document.getElementById(i), V = window.VARLDEN, esc = V.esc, rad = Math.PI / 180;
try { await V.ladda(); } catch (e) { $('laddar').textContent = e.message; return; }
V.start();
let rum, yaw = 0, pitch = 0, fov = 72, gl, prog, tex, U = {}, ritaNu = false, stada = null;
const duk = $('duk'), sett = new Set(V.lista('sett')), nyckel = (r, p) => r.id + '/' + p.id + (p.ny || '');

// Panoramat: en ekvirektangulär bild som slås upp per bildpunkt.
function start() {
  gl = duk.getContext('webgl', { antialias: false, preserveDrawingBuffer: false }); if (!gl) return false;
  const sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); return x; };
  prog = gl.createProgram(); gl.attachShader(prog, sh(gl.VERTEX_SHADER, 'attribute vec2 p;varying vec2 v;void main(){v=p;gl_Position=vec4(p,0.,1.);}'));
  gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, 'precision highp float;varying vec2 v;uniform sampler2D t;uniform vec3 f,r,u;void main(){vec3 d=normalize(f+r*v.x+u*v.y);gl_FragColor=texture2D(t,vec2(atan(d.x,d.y)/6.2831853+.5,.5-asin(clamp(d.z,-1.,1.))/3.14159265));}'));
  gl.linkProgram(prog); gl.useProgram(prog); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const a = gl.getAttribLocation(prog, 'p'); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0); for (const k of 'fru') U[k] = gl.getUniformLocation(prog, k); return true;
}
const bas = () => { const y = yaw * rad, p = pitch * rad; return { f: [Math.sin(y) * Math.cos(p), Math.cos(y) * Math.cos(p), Math.sin(p)], r: [Math.cos(y), -Math.sin(y), 0], u: [-Math.sin(y) * Math.sin(p), -Math.cos(y) * Math.sin(p), Math.cos(p)] }; };
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
function rita() { ritaNu = false; const w = duk.clientWidth, h = duk.clientHeight, q = Math.min(2, devicePixelRatio || 1); if (!w) return;
  const th = Math.tan(fov * rad / 2), tw = th * w / h, b = bas();
  if (gl && tex) { if (duk.width !== Math.round(w * q) || duk.height !== Math.round(h * q)) { duk.width = Math.round(w * q); duk.height = Math.round(h * q); } gl.viewport(0, 0, duk.width, duk.height);
    gl.uniform3fv(U.f, b.f); gl.uniform3fv(U.r, b.r.map(x => x * tw)); gl.uniform3fv(U.u, b.u.map(x => x * th)); gl.drawArrays(gl.TRIANGLES, 0, 3); }
  let narmast = null, bast = .34;
  for (const m of $('markor').children) { const y = m.dataset.yaw * rad, p = m.dataset.pitch * rad, d = [Math.sin(y) * Math.cos(p), Math.cos(y) * Math.cos(p), Math.sin(p)], z = dot(d, b.f), x = dot(d, b.r) / z / tw, v = dot(d, b.u) / z / th, syns = z > .05 && Math.abs(x) < 1.1 && Math.abs(v) < 1.1;
    m.style.visibility = syns ? 'visible' : 'hidden'; m.classList.remove('nar'); if (!syns) continue; m.style.transform = `translate(${(x + 1) / 2 * w}px,${(1 - v) / 2 * h}px)`;
    const av = Math.hypot(x, v * h / w); if (av < bast) { bast = av; narmast = m; } }
  narmast?.classList.add('nar'); }
const rit = () => { if (!ritaNu) { ritaNu = true; requestAnimationFrame(rita); } };
const vrid = (dx, dy) => { yaw = ((yaw + dx + 540) % 360) - 180; pitch = Math.max(-80, Math.min(80, pitch + dy)); rit(); };

// Dra, nyp, hjul och tangenter. Ett drag som börjar på en markör vrider också vyn.
const fingrar = new Map(); let fart = [0, 0], dragit = 0, nyp = 0;
$('vy').addEventListener('pointerdown', e => { fingrar.set(e.pointerId, [e.clientX, e.clientY]); fart = [0, 0]; dragit = 0; nyp = 0; });
addEventListener('pointermove', e => { const f = fingrar.get(e.pointerId); if (!f) return; const dx = e.clientX - f[0], dy = e.clientY - f[1]; fingrar.set(e.pointerId, [e.clientX, e.clientY]);
  if (fingrar.size === 2) { const [a, b] = [...fingrar.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (nyp) { fov = Math.max(32, Math.min(90, fov * nyp / d)); rit(); } nyp = d; dragit = 99; return; }
  dragit += Math.abs(dx) + Math.abs(dy); const k = fov / duk.clientHeight; fart = [-dx * k, dy * k]; vrid(...fart); });
const slapp = e => { if (!fingrar.delete(e.pointerId)) return; nyp = 0; if (fingrar.size || matchMedia('(prefers-reduced-motion:reduce)').matches) return; (function glid() { if (fingrar.size || Math.hypot(...fart) < .03) return; vrid(...fart); fart = fart.map(x => x * .92); requestAnimationFrame(glid); })(); };
addEventListener('pointerup', slapp); addEventListener('pointercancel', slapp);
$('vy').addEventListener('wheel', e => { e.preventDefault(); fov = Math.max(32, Math.min(90, fov + e.deltaY * .04)); rit(); }, { passive: false });
duk.addEventListener('keydown', e => { const s = { ArrowLeft: [-8, 0], ArrowRight: [8, 0], ArrowUp: [0, 6], ArrowDown: [0, -6] }[e.key]; if (s) { e.preventDefault(); vrid(...s); } if (e.key === '+') { fov = Math.max(32, fov - 8); rit(); } if (e.key === '-') { fov = Math.min(90, fov + 8); rit(); } });
addEventListener('resize', rit);

let hamtar = 0;
async function gaTill(id) {
  const r = V.rum.find(x => x.id === id) || V.rum[0], nr = ++hamtar; if (rum) rum.vy = [yaw, pitch]; rum = r; V.set('rum', r.id); $('rumnamn').textContent = r.namn; [yaw, pitch] = r.vy || r.start || [0, 0]; fov = duk.clientWidth > duk.clientHeight ? 62 : 78;
  $('laddar').textContent = 'Tänder ljuset …'; $('laddar').hidden = false; $('markor').replaceChildren(); stangArk(); raknaSett();
  try { const im = new Image(); im.src = V.bild(r.pano); await im.decode(); if (nr !== hamtar) return; const max = gl.getParameter(gl.MAX_TEXTURE_SIZE); let k = im;
    if (im.width > max) { k = document.createElement('canvas'); k.width = max; k.height = max / 2; k.getContext('2d').drawImage(im, 0, 0, max, max / 2); }
    if (tex) gl.deleteTexture(tex); tex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, k);
    for (const [a, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, a, v);
  } catch { if (nr !== hamtar) return; $('laddar').textContent = 'Rummet kunde inte visas i den här webbläsaren. Använd listan nere till vänster i stället.'; markorer(); return; }
  $('laddar').hidden = true; markorer(); rit();
}
const mark = (p, klass, namn, fn) => { const b = document.createElement('button'); b.className = 'm ' + klass; b.dataset.yaw = p.yaw; b.dataset.pitch = p.pitch; b.setAttribute('aria-label', namn); b.innerHTML = `<span>${esc(namn)}</span>`; b.onclick = () => { if (dragit < 9) fn(); dragit = 0; }; $('markor').append(b); return b; };
function markorer() { $('markor').replaceChildren(); for (const p of rum.punkter) mark(p, 'sak' + (sett.has(nyckel(rum, p)) ? ' sedd' : ''), p.namn, () => titta(p)); for (const d of rum.dorrar || []) if (V.rum.some(r => r.id === d.till)) mark(d, 'dorr', d.namn, () => gaTill(d.till)); rit(); }
const antalSett = r => r.punkter.filter(p => sett.has(nyckel(r, p))).length;
const raknaSett = () => { $('sett').textContent = `Sett ${antalSett(rum)} av ${rum.punkter.length}`; };

// Rumsval och lista
let fore; const stangArk = () => { for (const a of document.querySelectorAll('.ark')) a.hidden = true; };
function ark(el, rubrik, rader) { const pa = el.hidden; stangArk(); if (!pa) return; fore = document.activeElement; el.hidden = false; el.innerHTML = `<div class="rad"><h2>${rubrik}</h2><button class="x" aria-label="Stäng">✕</button></div><ul></ul>`; const u = el.querySelector('ul');
  for (const [t, s, nu, fn] of rader) { const li = document.createElement('li'); li.innerHTML = `<button${nu ? ' aria-current="true"' : ''}><span>${esc(t)}</span><small>${esc(s)}</small></button>`; li.firstChild.onclick = () => { stangArk(); fn(); }; u.append(li); } const x = el.querySelector('.x'); x.onclick = () => { stangArk(); fore?.focus(); }; x.focus(); }
$('rumknapp').onclick = () => ark($('rumlista'), 'Rum', V.rum.map(r => [r.namn, `${antalSett(r)} av ${r.punkter.length}`, r === rum, () => gaTill(r.id)]));
$('listknapp').onclick = () => ark($('saker'), rum.namn, rum.punkter.map(p => [p.namn, sett.has(nyckel(rum, p)) ? 'sett' : '', false, () => { yaw = p.yaw; pitch = p.pitch; rit(); titta(p); }]));

// Närbilden
function titta(p, lage = p.visas || 'start') {
  const l = p.lagen[lage], n = $('nara'), k = nyckel(rum, p); if (n.hidden) fore = document.activeElement; stada?.(); stada = null;
  if (!sett.has(k)) { sett.add(k); V.set('sett', JSON.stringify([...sett])); raknaSett(); for (const m of $('markor').children) if (m.dataset.yaw == p.yaw && m.dataset.pitch == p.pitch) m.classList.add('sedd'); }
  const val = (l.val || []).filter(v => !v.kraver || [].concat(v.kraver).every(V.har)), forst = p.visas || 'start';
  n.innerHTML = `<div class="ntopp"><h2>${esc(p.namn)}</h2><button class="x" aria-label="Stäng">✕</button></div><div class="in">${l.bild ? `<button class="bildram" aria-label="Förstora bilden"><img src="${esc(V.bild(l.bild))}" alt="${esc(l.alt || p.namn)}"></button>` : ''}<div class="txt">${[].concat(l.text || []).map(t => `<p>${esc(t)}</p>`).join('')}${[].concat(l.beslag || []).map(b => `<p class="sakrat" data-b="${b}" hidden>Säkrat som beslag ${b}.</p>`).join('')}</div>${l.apparat ? '<div class="apparat"></div>' : ''}<div class="val"></div></div>`;
  n.hidden = false; n.scrollTop = 0; const v = n.querySelector('.val');
  for (const x of val) { const b = document.createElement('button'); b.className = 'kn'; b.textContent = x.text; b.onclick = () => titta(p, x.till); v.append(b); }
  if (lage !== forst) { const b = document.createElement('button'); b.className = 'kn tyst'; b.textContent = 'Tillbaka'; b.onclick = () => titta(p, l.tillbaka || forst); v.append(b); }
  n.querySelector('.x').onclick = stangNara; n.querySelector('.bildram')?.addEventListener('click', e => stor(e.currentTarget.querySelector('img')));
  const visaB = () => n.querySelectorAll('[data-b]').forEach(e => { e.hidden = !V.har(e.dataset.b); });
  const fa = b => { const nya = [].concat(b).filter(x => !V.har(x)); if (nya.length) V.visaKort(nya, visaB); visaB(); };
  if (l.apparat) { const el = n.querySelector('.apparat'), A = window.APPARATER[l.apparat]; if (A) stada = A(el, { las: async (id, kod) => { await V.load(`../data/${id}.js`); return unlock(id, kod); }, beslag: fa, ga: t => titta(p, t), bild: V.bild, esc, spara: (a, b) => V.set('app-' + l.apparat + '-' + a, b), hamta: a => V.get('app-' + l.apparat + '-' + a) }) || null; }
  if (l.beslag) fa(l.beslag); else n.querySelector('.x').focus();
}
function stangNara() { stada?.(); stada = null; $('nara').hidden = true; $('nara').innerHTML = ''; if (fore?.isConnected) fore.focus(); else duk.focus(); }
function stor(im) { const d = document.createElement('div'); d.className = 'stor'; d.tabIndex = 0; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', 'Förstorad bild. Tryck för att stänga.'); const b = new Image(); b.src = im.src; b.alt = im.alt; d.append(b); document.body.append(d); d.scrollLeft = (d.scrollWidth - d.clientWidth) / 2; d.onclick = () => d.remove(); d.onkeydown = e => { if (e.key === 'Escape') { e.stopPropagation(); d.remove(); } }; d.focus(); }
addEventListener('keydown', e => { if (e.key !== 'Escape' || document.querySelector('.kortlager,.stor')) return; if (!$('nara').hidden) stangNara(); else stangArk(); });
start(); window.PLATS = { gaTill, titta, V, get rum() { return rum; }, se: (y, p, f) => { yaw = y; pitch = p; if (f) fov = f; rit(); } };
gaTill(new URLSearchParams(location.search).get('rum') || V.get('rum'));
})();
