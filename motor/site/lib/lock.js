// Dekryptering av låst innehåll. window.LOCKED[id] = {s, i, c} (base64)
(function () {
  const b = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
  window.normCode = s => String(s).toUpperCase().replace(/[^A-ZÅÄÖ0-9]/g, '');
  window.unlock = async function (id, code) {
    const d = (window.LOCKED || {})[id];
    if (!d) throw new Error('Data saknas: ' + id);
    const oppna = async (d, code) => {
    if (!window.crypto || !crypto.subtle) throw new Error('Webbläsaren kräver https för att låsa upp innehållet.');
    const base = await crypto.subtle.importKey('raw', new TextEncoder().encode(normCode(code)), 'PBKDF2', false, ['deriveKey']);
    const key = await crypto.subtle.deriveKey({ name: 'PBKDF2', salt: b(d.s), iterations: 120000, hash: 'SHA-256' },
      base, { name: 'AES-GCM', length: 256 }, false, ['decrypt']);
    try {
      return new TextDecoder().decode(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: b(d.i) }, key, b(d.c)));
    } catch { return null; }
    };
    const t = await oppna(d, code); if (t !== null) return t;
    for (const v of d.v || []) { const h = await oppna(v, code); if (h !== null) return oppna(d, h); }
    return null;
  };
})();
