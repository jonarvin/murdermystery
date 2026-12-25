// Kodar src/data/<namn>.json till src/site/<namn>/data.js (base64), så att texterna inte går att läsa av misstag i källkoden.
// Kör: node src/data/koda.mjs  – därefter node build.mjs --only=site
import fs from 'node:fs';
for (const n of ['kustspar', 'ledtradar']) {
  const f = new URL(n + '.json', import.meta.url); if (!fs.existsSync(f)) continue;
  fs.writeFileSync(new URL(`../site/${n}/data.js`, import.meta.url), `window.DATA=${JSON.stringify(Buffer.from(JSON.stringify(JSON.parse(fs.readFileSync(f, 'utf8')))).toString('base64'))};\n`);
}
