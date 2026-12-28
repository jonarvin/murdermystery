// Spelar igenom brottsplatsen och förhören på papper: går allt att nå i sin del?
import fs from 'node:fs';
import { fall, varld } from './gemensamt.mjs';
export function graf() {
  const fel = [], obs = [], delar = fall.kuvert.map(k => [k.id, varld(k.id)]).filter(x => x[1]); if (!delar.length) return { fel, obs, rum: 0 };
  const L = x => x == null ? [] : [].concat(x), alla = {}, rum = {}, har = new Set(), brutna = new Set(), brottId = new Set(), folk = new Set(fall.personer.map(p => p.id));
  const bildfel = (n, var_) => { if (!n) return; if (n.startsWith('min-') ? !fs.existsSync(`fall/art/${n}.html`) : !fs.existsSync('fall/site/plats/bild/' + (/\.\w+$/.test(n) ? n : n + '.webp'))) fel.push(`${var_}: bilden ${n} saknas`); };
  for (const [d, v] of delar) for (const b of v.beslag) { if (!/^\d{3}$/.test(b.nr)) fel.push(`beslag ${b.nr}: numret ska ha tre siffror`); if (alla[b.nr]) fel.push(`beslag ${b.nr} finns två gånger`); alla[b.nr] = { ...b, del: d }; bildfel(b.bild, 'beslag ' + b.nr); }
  const finns = (n, d, var_) => { for (const x of L(n)) if (!alla[x]) fel.push(`${var_}: beslag ${x} finns inte`); else if (delar.findIndex(y => y[0] === alla[x].del) > delar.findIndex(y => y[0] === d)) fel.push(`${var_}: beslag ${x} hör till en senare del`); };
  const aktiva = [];
  for (const [d, v] of delar) {
    for (const r of v.rum) { if (rum[r.id]) fel.push(`rummet ${r.id} finns två gånger`); rum[r.id] = { ...r, punkter: [...r.punkter] }; bildfel(r.pano, r.id); }
    for (const [id, t] of Object.entries(v.tillagg)) { if (!rum[id]) { fel.push(`tillägg till okänt rum ${id}`); continue; } for (const p of t.punkter) { const i = rum[id].punkter.findIndex(x => x.id === p.id); i < 0 ? rum[id].punkter.push(p) : rum[id].punkter[i] = p; } }
    for (const r of Object.values(rum)) { for (const o of r.dorrar || []) if (!delar.some(([, x]) => x.rum.some(y => y.id === o.till))) fel.push(`${r.id}: dörr till okänt rum ${o.till}`);
      const s = new Set(); for (const p of r.punkter) { if (s.has(p.id)) fel.push(`${r.id}: två punkter heter ${p.id}`); s.add(p.id); if (!(Math.abs(p.yaw) <= 180 && Math.abs(p.pitch) <= 90)) fel.push(`${r.id}/${p.id}: fel riktning`); for (const [n, l] of Object.entries(p.lagen)) { bildfel(l.bild, `${r.id}/${p.id}/${n}`); finns(l.beslag, d, `${r.id}/${p.id}`); finns(l.apparatGer, d, `${r.id}/${p.id}`); for (const x of l.val || []) { if (!p.lagen[x.till]) fel.push(`${r.id}/${p.id}: valet "${x.text}" leder till okänt läge`); finns(x.kraver, d, `${r.id}/${p.id}`); } } } }
    for (const f of v.forhor) { aktiva.push(f); const n = `${f.person} (${d})`, pa = new Set(), am = new Set(); if (!folk.has(f.person)) fel.push(`förhör med okänd person ${f.person}`); for (const m of ['lugn', 'spand', 'sluten', 'bruten']) bildfel(`min-${f.person}-${m}`, n);
      for (const a of f.amnen) { if (am.has(a.id)) fel.push(`${n}: två ämnen heter ${a.id}`); am.add(a.id); if (a.pastaende) pa.add(a.pastaende.id); finns(a.kraver, d, n); finns(a.ger, d, n); }
      for (const b of f.brott || []) { if (brottId.has(b.id)) fel.push(`genombrottet ${b.id} finns två gånger`); brottId.add(b.id); if (!pa.has(b.pastaende)) fel.push(`${n}: genombrottet ${b.id} saknar påstående`); finns(b.bevis, d, n); finns(b.ger, d, n); }
      for (const b of f.nastan || []) { if (!pa.has(b.pastaende) && !delar.some(([k, x]) => x.forhor.some(y => y.person === f.person && y.amnen.some(a => a.pastaende && `${k}:${a.pastaende.id}` === b.pastaende)))) fel.push(`${n}: nästan-svar till okänt påstående ${b.pastaende}`); finns(b.bevis, d, n); if ((f.brott || []).some(x => x.pastaende === b.pastaende && L(x.bevis).some(y => L(b.bevis).includes(y)))) fel.push(`${n}: samma bevis är både genombrott och nästan för ${b.pastaende}`); }
      if (f.slut) { finns(f.slut.ger, d, n); for (const x of L(f.slut.nar)) if (!(f.brott || []).some(b => b.id === x)) fel.push(`${n}: slutet väntar på okänt genombrott ${x}`); }
      if ((f.fel || []).length < 4) obs.push(`${n} har färre än fyra fel-svar`); }
    for (const b of v.beslag) if (b.handling) har.add(b.nr);
    for (let fore = -1; fore !== har.size + brutna.size;) { fore = har.size + brutna.size; const ok = x => L(x).every(n => har.has(n)), br = x => L(x).every(n => brutna.has(n));
      for (const r of Object.values(rum)) for (const p of r.punkter) { const ko = [p.visas || 'start'], sedda = new Set(); while (ko.length) { const n = ko.pop(); if (sedda.has(n)) continue; sedda.add(n); const l = p.lagen[n]; if (!l) { fel.push(`${r.id}/${p.id}: läget ${n} saknas`); continue; } [...L(l.beslag), ...L(l.apparatGer)].forEach(x => har.add(x)); if (l.apparatTill) ko.push(l.apparatTill); for (const x of l.val || []) if (ok(x.kraver)) ko.push(x.till); } }
      for (const f of aktiva) { const pa = new Set(); for (const a of f.amnen) if (ok(a.kraver) && br(a.efter)) { L(a.ger).forEach(x => har.add(x)); if (a.pastaende) pa.add(a.pastaende.id); }
        for (const b of f.brott || []) if (pa.has(b.pastaende) && br(b.efter) && L(b.bevis).some(x => har.has(x))) { brutna.add(b.id); L(b.ger).forEach(x => har.add(x)); } if (f.slut && br(f.slut.nar)) L(f.slut.ger).forEach(x => har.add(x)); } }
    for (const b of v.beslag) if (!har.has(b.nr)) fel.push(`beslag ${b.nr} (${b.namn}) går inte att få i del ${d}`);
    for (const f of v.forhor) { for (const b of f.brott || []) if (!brutna.has(b.id)) fel.push(`genombrottet ${b.id} går inte att nå i del ${d}`); for (const a of f.amnen) if (!L(a.kraver).every(n => har.has(n)) || !L(a.efter).every(n => brutna.has(n))) fel.push(`ämnet ${f.person}/${a.id} går inte att nå i del ${d}`); }
  }
  for (const k of fall.kuvert) if (k.efter?.startsWith('beslag:') && !alla[+k.efter.slice(7)]) fel.push(`kuvert ${k.id} väntar på okänt beslag`);
  return { fel, obs, rum: Object.keys(rum).length, beslag: Object.keys(alla).map(Number), genombrott: brottId.size };
}
if (process.argv[1]?.endsWith('graf.mjs')) { const g = graf(); g.obs.forEach(t => console.log('OBS  ' + t)); g.fel.forEach(t => console.log('FEL  ' + t)); console.log(`${g.rum} rum, ${g.beslag?.length || 0} beslag, ${g.genombrott || 0} genombrott, ${g.fel.length} fel.`); }
