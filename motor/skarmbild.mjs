// node motor/skarmbild.mjs <fil eller url> <ut.png> [bredd] [höjd]
import { webblasare, url } from './gemensamt.mjs';
const [, , f, ut, w = 820, h = 1160] = process.argv, b = await webblasare(), p = await b.newPage({ viewport: { width: +w, height: +h } });
await p.goto(/^http/.test(f) ? f : url(f)); await p.waitForTimeout(500); await p.screenshot({ path: ut, fullPage: true }); await b.close();
