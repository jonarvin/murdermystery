await import('./portratt.mjs');
const fs = await import('node:fs'); if (fs.existsSync(new URL('./scener.mjs', import.meta.url))) await import('./scener.mjs');
