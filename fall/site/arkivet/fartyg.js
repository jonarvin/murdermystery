const F = [
  { n: 'ALMA', typ: 'Backebåt, däckad', b: '1931', h: 'Södra Hamnskär', l: '14 m', a: 'Bröderna Bäck', s: 'Ej tilldelad', o: 'Upplagd 1968. Skrovet blev lekstuga, sedan ved.' },
  { n: 'FRIDA AV HAMNSKÄR', typ: 'Trålare', b: '1974', h: 'Södra Hamnskär', l: '19 m', a: 'Hamnskärs Fiske AB', s: 'Se nu gällande register', o: 'I drift.' },
  { n: 'GUDRUN', typ: 'Sandkil', b: '1922', h: 'Stora Grynnan', l: '16 m', a: 'E. Wallgren', s: 'Ej tilldelad', o: 'Förliste i storm 1949 med last av tegel. Lodat av föreningen 1983: 11 meter. Besättningen räddades av lotsen.' },
  { n: 'HAVÖRN', typ: 'Lotsbåt', b: '1938', h: 'Måsskär', l: '11 m', a: 'Lotsverket', s: 'Uppgift saknas', o: 'Såld till Danmark 1971.' },
  { n: 'INGEBORG', typ: 'Galeas', b: '1897', h: 'Stora Grynnan', l: '22 m', a: 'Partrederi, 8 delägare', s: 'JQTB (före 1934)', o: 'Brann vid kaj 1926. Kaminen.' },
  { n: 'MAJ-BRITT', typ: 'Fiskebåt', b: '1981', h: 'Stora Grynnan', l: '9 m', a: 'R. Edsberg', s: 'Ej tilldelad', o: 'I drift. Köpt begagnad 1999.' },
  { n: 'TRE SYSTRAR', typ: 'Kutter', b: '1944', h: 'Södra Hamnskär', l: '15 m', a: 'O. Bäck', s: 'Uppgift saknas', o: 'Skrotad 1987. Roderhjulet finns hos arkivet.' },
  { n: 'VENDELA', typ: 'Kutter (M/S)', b: '1958', h: 'Stora Grynnan', l: '18 m', a: 'Grynnans Rederi HB (H. Wallgren, C. Norling)', s: 'Kortet är vattenskadat och bokstäverna går inte att läsa. Fotografier där fartyget för sin signal ska finnas i privat ägo.', o: 'Brann och sjönk i september 1996. En man omkom. Skeppare: R. Edsberg. Se Grynnebladet samma månad. Ej lodat av föreningen, djupet framgår av sjökortet.' },
];
const $ = i => document.getElementById(i);
const norm = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9 ]/g, ' ');
function lista(t) {
  const ord = norm(t).split(/\s+/).filter(x => x && x !== 'm' && x !== 's');
  const r = F.filter(f => ord.every(o => norm(Object.values(f).join(' ')).includes(o)));
  $('post').innerHTML = '';
  $('antal').textContent = !r.length ? 'Inga poster hittades. Prova ett kortare sökord.' : r.length === 1 ? '1 post hittades.' : r.length + ' poster hittades.';
  $('lista').innerHTML = r.length ? '<table><tr><th>Namn</th><th>Typ</th><th>Byggår</th><th>Hemmahamn</th></tr>' + r.map(f => `<tr><td><button class="link" data-i="${F.indexOf(f)}">${f.n}</button></td><td>${f.typ}</td><td>${f.b}</td><td>${f.h}</td></tr>`).join('') + '</table>' : '';
  if (r.length === 1 && t) visa(F.indexOf(r[0]));
}
function visa(i) {
  const f = F[i];
  $('post').innerHTML = `<div class="post"><h2 style="margin-top:0">${f.n}</h2><dl><dt>Typ</dt><dd>${f.typ}</dd><dt>Byggår</dt><dd>${f.b}</dd><dt>Längd</dt><dd>${f.l}</dd><dt>Hemmahamn</dt><dd>${f.h}</dd><dt>Ägare</dt><dd>${f.a}</dd><dt>Anropssignal</dt><dd>${f.s}</dd><dt>Öde</dt><dd>${f.o}</dd></dl></div>`;
}
$('sok').onsubmit = e => { e.preventDefault(); lista($('q').value); };
$('alla').onclick = () => { $('q').value = ''; lista(''); };
$('lista').onclick = e => { const i = e.target.dataset.i; if (i) { visa(i); $('post').focus({ preventScroll: true }); $('post').scrollIntoView({ block: 'center' }); } };
lista('');
