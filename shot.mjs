import { createRequire } from 'node:module'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const { chromium } = createRequire('/opt/node-tools/node_modules/')('playwright');
const [, , f, out, w = 820, h = 1160] = process.argv; const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: +w, height: +h } }); await p.goto(/^http/.test(f) ? f : pathToFileURL(path.resolve(f)).href);
await p.waitForTimeout(500); await p.screenshot({ path: out, fullPage: true }); await b.close();
