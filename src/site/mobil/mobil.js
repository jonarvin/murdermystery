(function () {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const scr = $('#screen'), glass = $('#glass');
  const KEY = 'grynnan:mobil', NKEY = 'grynnan:anteckning', RKEY = 'grynnan:mobil-last';
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch { /* privat läge */ } },
    del(k) { try { localStorage.removeItem(k); } catch { /* privat läge */ } }
  };
  let D = null, tpl = null, noteHtml = null, onKey = null, pinTimer = null;
  let read = new Set(JSON.parse(store.get(RKEY) || '[]'));

  // --- hjälpare ---
  const MON = ['januari', 'februari', 'mars', 'april', 'maj', 'juni', 'juli', 'augusti', 'september', 'oktober', 'november', 'december'];
  const WD = ['söndag', 'måndag', 'tisdag', 'onsdag', 'torsdag', 'fredag', 'lördag'];
  const parts = d => d.split('-').map(Number);
  const dShort = d => { const [, m, x] = parts(d); return x + ' ' + MON[m - 1].slice(0, 3); };
  const dLong = d => { const [y, m, x] = parts(d); return WD[new Date(y, m - 1, x, 12).getDay()] + ' ' + x + ' ' + MON[m - 1]; };
  const cap = s => s[0].toUpperCase() + s.slice(1);
  function h(tag, props, ...kids) {
    const e = document.createElement(tag);
    for (const [k, v] of Object.entries(props || {})) {
      if (v == null || v === false) continue;
      if (k === 'on') for (const n in v) e.addEventListener(n, v[n]);
      else if (k === 'html') e.innerHTML = v;
      else if (k === 'text') e.textContent = v;
      else e.setAttribute(k, v === true ? '' : v);
    }
    e.append(...kids.flat().filter(x => x != null && x !== false));
    return e;
  }
  const svg = p => '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + '</svg>';
  const I = {
    back: '<svg width="13" height="21" viewBox="0 0 13 21" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 2 2.500 10.500 11 19"/></svg>',
    lock: svg('<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>')
  };
  const APPS = {
    meddelanden: ['Meddelanden', '#1f8a5b', '<path d="M4 5h16v11H11l-5 4v-4H4z"/>'],
    samtal: ['Samtal', '#2d7d46', '<path d="M6 3h3l2 5-2.500 1.500a12 12 0 0 0 6 6L16 13l5 2v3a3 3 0 0 1-3 3A15 15 0 0 1 3 6a3 3 0 0 1 3-3z"/>'],
    bilder: ['Bilder', '#b0562a', '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8.500" cy="10" r="1.500"/><path d="m4 18 6-5 3 2.500 3-3.500 5 5"/>'],
    mejl: ['Mejl', '#22639c', '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>'],
    anteckningar: ['Anteckningar', '#a37a10', '<path d="M6 3h9l4 4v14H6zM9 11h7M9 15h7"/>'],
    kalender: ['Kalender', '#a8322d', '<rect x="4" y="5" width="16" height="16" rx="2"/><path d="M4 10h16M8 3v4M16 3v4"/>'],
    rost: ['Röstmedd.', '#5b4a8a', '<circle cx="7" cy="12" r="4"/><circle cx="17" cy="12" r="4"/><path d="M7 16h10"/>'],
    halsa: ['Hälsa', '#a3325f', '<path d="M12 20S4 15 4 9a4 4 0 0 1 8-1.500A4 4 0 0 1 20 9c0 6-8 11-8 11z"/>']
  };
  const icon = id => h('span', { class: 'ic', style: 'background:' + APPS[id][1], html: svg(APPS[id][2]) });
  let toastT;
  function toast(t) { const e = $('#toast'); e.textContent = t; e.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => e.classList.remove('on'), 3200); }
  const now = () => new Date().toLocaleTimeString('sv-SE', { hour: '2-digit', minute: '2-digit' });
  function tick() { const t = now(); $('#sclock').textContent = t; document.querySelectorAll('.liveclock').forEach(e => e.textContent = t); }
  setInterval(tick, 5000);
  function show(el, dark, anim) {
    onKey = null; clearInterval(pinTimer);
    el.classList.add('screen'); if (anim) el.classList.add('enter');
    scr.replaceChildren(el); glass.classList.toggle('dark', !!dark);
    $('#homebar').hidden = !D; tick();
  }

  // --- låsskärm ---
  function notif(app, title, text, time) {
    return h('div', { class: 'notif' }, icon(app), h('div', {}, h('b', { text: title }), text), h('time', { text: time }));
  }
  function lockScreen() {
    const go = () => pinScreen();
    show(h('div', { class: 'wall lock' },
      h('p', { class: 'date', text: 'Onsdag 29 oktober' }),
      h('p', { class: 'clock liveclock' }),
      notif('meddelanden', 'Meddelanden', 'Nya meddelanden. Lås upp för att läsa.', 'måndag'),
      notif('samtal', 'Missade samtal', 'Du har missade samtal', 'måndag'),
      notif('halsa', 'Hälsa', 'Dags för medicin. Morgon, 1 tablett.', '08:00'),
      h('button', { class: 'unlockbtn', type: 'button', on: { click: go } }, 'Lås upp'),
      h('a', { href: '../index.html' }, 'Till utredningen')), true);
    onKey = e => {
      if (/^\d$/.test(e.key)) { go(); onKey(e); }
      else if (e.key === 'Enter' && document.activeElement.tagName !== 'A') { e.preventDefault(); go(); }
    };
  }

  const QUIPS = ['Fel kod.', 'Fortfarande fel kod.', 'Fel igen. Kriminalteknikern har redan provat 1234.',
    'Nej. Telefonen har tålamod. Har du?', 'Fel kod. Gissa mindre, läs mer.',
    'Fel. Det finns tiotusen möjligheter. Någon har redan berättat hur han tänkte.'];
  let fails = 0;
  function pinScreen() {
    let code = '', busy = false;
    const dots = h('div', { class: 'dots', role: 'img' }, [0, 1, 2, 3].map(() => h('i')));
    const msg = h('p', { class: 'pinmsg', role: 'status' });
    const paint = () => { [...dots.children].forEach((d, i) => d.classList.toggle('on', i < code.length)); dots.setAttribute('aria-label', code.length + ' av 4 siffror ifyllda'); };
    const setBusy = b => { busy = b; dots.classList.toggle('busy', b); };
    async function add(n) {
      if (busy || code.length > 3) return;
      code += n; paint();
      if (code.length < 4) return;
      setBusy(true);
      const c = code; let ok = false;
      try { ok = await openPhone(c); } catch (e) { msg.textContent = e.message; code = ''; paint(); setBusy(false); return; }
      if (ok) { store.set(KEY, c); history.replaceState({ d: 0 }, '', '#/'); render(true); return; }
      fails++;
      dots.classList.remove('shake'); void dots.offsetWidth; dots.classList.add('shake');
      if (navigator.vibrate) navigator.vibrate(120);
      const quip = QUIPS[(fails - 1) % QUIPS.length];
      const done = () => {
        msg.textContent = quip;
        if (fails >= 6) msg.append(' ', h('a', { href: '../ledtradar/index.html' }, 'Ta en ledtråd'));
        setBusy(false);
      };
      setTimeout(() => { code = ''; paint(); }, 450);
      if (fails % 5 === 0) {
        let s = 5; const f = () => { msg.textContent = 'Telefonen drar efter andan: ' + s + ' s'; if (s-- <= 0) { clearInterval(pinTimer); done(); } };
        f(); pinTimer = setInterval(f, 1000);
      } else { msg.textContent = quip; setTimeout(done, 500); }
    }
    const del = () => { if (!busy) { code = code.slice(0, -1); paint(); } };
    const K = (t, f, c, l) => h('button', { type: 'button', class: c, 'aria-label': l, on: { click: f } }, t);
    show(h('div', { class: 'wall' }, h('div', { class: 'screen pin' },
      h('h1', { text: 'Ange kod' }), dots, msg,
      h('div', { class: 'keys' }, [1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => K(String(n), () => add(n))),
        K('Avbryt', lockScreen, 't'), K('0', () => add(0)), K('Radera', del, 't', 'Radera senaste siffran')))), true);
    paint();
    onKey = e => { if (/^\d$/.test(e.key)) add(e.key); else if (e.key === 'Backspace') { e.preventDefault(); del(); } else if (e.key === 'Escape') lockScreen(); };
  }
  async function openPhone(code) {
    const html = await unlock('mobil', code);
    if (html == null) return false;
    tpl = new DOMParser().parseFromString(html, 'text/html');
    D = JSON.parse(tpl.querySelector('#telefon').textContent);
    return true;
  }
  function lockPhone() {
    if (!D) return;
    D = tpl = noteHtml = null; store.del(KEY); store.del(NKEY);
    history.replaceState({ d: 0 }, '', location.pathname + location.search); lockScreen();
  }

  // --- navigering ---
  const route = () => decodeURIComponent(location.hash.replace(/^#\/?/, '')).split('/').filter(Boolean);
  function nav(r) { history.pushState({ d: ((history.state && history.state.d) || 0) + 1 }, '', '#/' + r); render(true); }
  function swap(r) { history.replaceState(history.state, '', '#/' + r); render(false); }
  function back() {
    if (history.state && history.state.d > 0) history.back();
    else { const r = route(); r.pop(); history.replaceState({ d: 0 }, '', '#/' + r.join('/')); render(false); }
  }
  function home() { if (route().length) nav(''); }
  function appView(title, sub, body, backLabel) {
    const hd = h('h1', { tabindex: '-1' }, title, sub && h('small', { text: sub }));
    const v = h('div', { class: 'appv' },
      h('header', { class: 'bar' }, h('button', { class: 'back', type: 'button', 'aria-label': 'Tillbaka', on: { click: back } }, h('span', { html: I.back, style: 'display:flex' }), backLabel || 'Hem'), hd, h('span', { class: 'sp' })), body);
    return v;
  }
  function mark(k) { if (!read.has(k)) { read.add(k); store.set(RKEY, JSON.stringify([...read])); } }
  const unread = (k, x) => x.unread && !read.has(k + x.id);
  const colorOf = s => ['#31708a', '#8a5a31', '#4d7a46', '#7d4663', '#59608f', '#8a4038'][[...s].reduce((a, c) => a + c.charCodeAt(0), 0) % 6];
  const avatar = n => h('span', { class: 'av', 'aria-hidden': 'true', style: 'background:' + colorOf(n), text: /^[\d+]/.test(n) ? '?' : n[0] });
  function pic(p, full) {
    if (p.tpl) { const s = document.importNode(tpl.querySelector('#' + p.tpl).content, true).firstElementChild;
      s.classList.add('pic'); s.setAttribute('role', 'img'); s.setAttribute('aria-label', p.alt); s.setAttribute('preserveAspectRatio', full ? 'xMidYMid meet' : 'xMidYMid slice'); return s; }
    return h('img', { class: 'pic', src: D.img[p.src], alt: p.alt, draggable: 'false' });
  }

  function homeView() {
    const n = { meddelanden: D.threads.filter(t => unread('t', t)).length, mejl: D.mail.filter(t => unread('m', t)).length, rost: D.voice.filter(t => unread('v', t)).length };
    show(h('div', { class: 'wall home' },
      h('div', { class: 'hi' }, h('b', { class: 'liveclock' }), h('h1', { text: 'Onsdag 29 oktober', tabindex: '-1' })),
      h('div', { class: 'apps' }, Object.keys(APPS).map(id => h('button', { class: 'app', type: 'button', on: { click: () => nav(id) } }, icon(id), APPS[id][0],
        n[id] ? h('span', { class: 'badge', 'aria-label': n[id] + ' olästa', text: n[id] }) : null))),
      h('div', { class: 'end' }, h('a', { href: '../index.html' }, 'Till utredningen'), h('button', { type: 'button', on: { click: lockPhone } }, 'Lås'))), true);
  }

  const V = {
    meddelanden(id) {
      if (!id) return appView('Meddelanden', null, h('div', { class: 'body' }, D.threads.map(t => {
        const l = t.msgs[t.msgs.length - 1];
        return h('button', { class: 'row' + (unread('t', t) ? ' un' : ''), type: 'button', on: { click: () => nav('meddelanden/' + t.id) } }, avatar(t.name),
          h('span', { class: 'm' }, h('b', { text: t.name }), h('span', { class: 'sub', text: (l.o ? 'Du: ' : '') + l.x })), h('time', { text: dShort(l.d) }));
      })));
      const t = D.threads.find(x => x.id === id); if (!t) return null;
      mark('t' + id);
      const c = h('div', { class: 'chat' }); let day;
      for (const m of t.msgs) {
        if (m.d !== day) { day = m.d; c.append(h('div', { class: 'day', text: cap(dLong(day)) })); }
        const p = m.img && D.photos.find(x => x.id === m.img);
        c.append(h('div', { class: 'b' + (m.o ? ' o' : '') },
          p && h('button', { type: 'button', 'aria-label': 'Öppna bild', on: { click: () => nav('bilder/' + p.id) } }, pic(p)),
          m.x && h('p', { text: m.x }), h('time', { text: m.t })));
      }
      if (t.foot) c.append(h('p', { class: 'foot', text: t.foot }));
      const b = h('div', { class: 'body' }, c);
      const v = appView(t.name, t.sub, b, 'Alla');
      v.after_ = () => { b.scrollTop = b.scrollHeight; };
      return v;
    },
    samtal() {
      return appView('Samtal', null, h('div', { class: 'body' }, D.calls.map(c => h('div', { class: 'row' }, avatar(c.n),
        h('span', { class: 'm' }, h('b', { class: c.k === 'missat' ? 'miss' : '', text: c.n }), h('span', { text: { in: 'Inkommande', ut: 'Utgående', missat: 'Missat' }[c.k] + (c.l ? ', ' + c.l : '') })),
        h('time', {}, dShort(c.d), h('br'), c.t))), h('p', { class: 'foot', text: 'Visar samtal från och med 20 september' })));
    },
    bilder(id) {
      if (id) return photoView(id);
      const b = h('div', { class: 'body' }); let g, grid;
      for (const p of D.photos) {
        const [y, m] = parts(p.d), k = cap(MON[m - 1]) + ' ' + y;
        if (k !== g) { g = k; b.append(h('h2', { class: 'sec', text: k }), grid = h('div', { class: 'grid' })); }
        grid.append(h('button', { type: 'button', 'aria-label': p.cap || p.alt, on: { click: () => nav('bilder/' + p.id) } }, pic(p)));
      }
      b.append(h('p', { class: 'foot', text: D.photos.length + ' bilder på telefonen. Äldre bilder ligger på datorn.' }));
      return appView('Bilder', null, b);
    },
    mejl(id) {
      if (!id) { const b = h('div', { class: 'body' }); let f;
        for (const m of D.mail) { if (m.f !== f) { f = m.f; b.append(h('h2', { class: 'sec', text: f })); }
          b.append(h('button', { class: 'row' + (unread('m', m) ? ' un' : ''), type: 'button', on: { click: () => nav('mejl/' + m.id) } },
            h('span', { class: 'm' }, h('b', { text: m.f === 'Inkorg' ? m.from : 'Till: ' + m.to }), h('span', { class: 'sub', text: m.s }), h('span', { text: m.x.replace(/\s+/g, ' ') })), h('time', { text: dShort(m.d) }))); }
        return appView('Mejl', null, b); }
      const m = D.mail.find(x => x.id === id); if (!m) return null;
      mark('m' + id);
      return appView('Mejl', null, h('div', { class: 'body' }, h('article', { class: 'doc' }, h('h2', { text: m.s }),
        h('p', { class: 'meta' }, 'Från: ' + m.from + (m.addr ? ' <' + m.addr + '>' : ''), h('br'), 'Till: ' + m.to, h('br'), cap(dLong(m.d)) + ' ' + parts(m.d)[0] + ', ' + m.t),
        h('p', { class: 'tx', text: m.x }), m.link && h('a', { class: 'lnk', href: m.link.href, target: '_blank', rel: 'noopener' }, m.link.text),
        m.x2 && h('p', { class: 'tx', text: m.x2 }), m.att && h('div', { class: 'att', text: 'Bilaga: ' + m.att + ' (ej hämtad)' }))), 'Alla');
    },
    anteckningar(id) {
      if (!id) return appView('Anteckningar', null, h('div', { class: 'body' }, D.notes.map(n => h('button', { class: 'row', type: 'button', on: { click: () => nav('anteckningar/' + n.id) } },
        n.locked && h('span', { style: 'width:24px;color:var(--mut)', html: I.lock }),
        h('span', { class: 'm' }, h('b', { text: n.s, style: 'font-weight:700' }), h('span', { text: n.locked ? 'Låst' : n.x.replace(/\s+/g, ' ') })), h('time', { text: dShort(n.d) })))));
      const n = D.notes.find(x => x.id === id); if (!n) return null;
      const body = h('div', { class: 'body' });
      const v = appView('Anteckningar', null, body, 'Alla');
      if (n.locked) noteLock(n, body); else body.append(h('article', { class: 'doc' }, h('h2', { text: n.s }), h('p', { class: 'meta', text: 'Ändrad ' + dLong(n.d) + ' ' + parts(n.d)[0] }), h('p', { class: 'tx', text: n.x })));
      return v;
    },
    kalender() {
      const [first, last] = D.calRange; let ym = D.calStart.slice(0, 7), sel = null;
      const b = h('div', { class: 'body' });
      const paint = foc => {
        const [y, m] = ym.split('-').map(Number), n = new Date(y, m, 0).getDate(), off = (new Date(y, m - 1, 1).getDay() + 6) % 7;
        const step = k => { const x = new Date(y, m - 1 + k, 1); ym = x.getFullYear() + '-' + String(x.getMonth() + 1).padStart(2, '0'); sel = null; paint(k < 0 ? '.pv' : '.nx'); };
        const days = h('div', { class: 'days' }, ['må', 'ti', 'on', 'to', 'fr', 'lö', 'sö'].map(t => h('span', { text: t })), Array.from({ length: off }, () => h('span')));
        for (let i = 1; i <= n; i++) { const d = ym + '-' + String(i).padStart(2, '0'), has = D.cal.some(e => e.d === d);
          days.append(h('button', { type: 'button', class: has ? 'has' : null, 'data-d': d, 'aria-pressed': String(d === sel), 'aria-current': d === D.calStart ? 'date' : null, 'aria-label': i + ' ' + MON[m - 1] + (has ? ', har händelser' : ''), on: { click: () => { sel = sel === d ? null : d; paint('[data-d="' + d + '"]'); } } }, String(i))); }
        const list = D.cal.filter(e => sel ? e.d === sel : e.d.startsWith(ym));
        const top = b.scrollTop, out = []; let day;
        for (const e of list) { if (e.d !== day) { day = e.d; out.push(h('h2', { class: 'sec', text: cap(dLong(day)) })); }
          out.push(h('div', { class: 'ev' }, h('time', { text: e.t || 'Heldag' }), h('div', {}, h('b', { text: e.s }), e.x && h('span', { text: e.x })))); }
        b.replaceChildren(h('div', { class: 'cal' }, h('div', { class: 'mh' },
          h('button', { class: 'pv', type: 'button', 'aria-label': 'Föregående månad', disabled: ym <= first, on: { click: () => step(-1) } }, '‹'), h('h2', { text: cap(MON[m - 1]) + ' ' + y }),
          h('button', { class: 'nx', type: 'button', 'aria-label': 'Nästa månad', disabled: ym >= last, on: { click: () => step(1) } }, '›')), days),
          ...(out.length ? out : [h('p', { class: 'foot', text: 'Inget inplanerat' })]));
        b.scrollTop = top; if (foc) { const f = $(foc, b); if (f) f.focus({ preventScroll: true }); }
      };
      paint(); return appView('Kalender', null, b);
    },
    rost(id) {
      if (id) mark('v' + id);
      return appView('Röstmeddelanden', null, h('div', { class: 'body' }, h('p', { class: 'foot', text: 'Ljudet är inte hämtat. Telefonen visar automatisk utskrift.' }), D.voice.map(m => {
        const open = m.id === id;
        return h('div', { class: 'vm' }, h('button', { class: 'row' + (unread('v', m) ? ' un' : ''), type: 'button', 'aria-expanded': String(open), on: { click: () => swap(open ? 'rost' : 'rost/' + m.id) } }, avatar(m.n),
          h('span', { class: 'm' }, h('b', { text: m.n }), h('span', { text: open ? 'Utskrift' : m.x })), h('time', {}, dShort(m.d) + ' ' + m.t, h('br'), m.l)),
          open && h('div', { class: 'wave', 'aria-hidden': 'true' }, Array.from({ length: 34 }, (_, i) => h('i', { style: 'height:' + (6 + Math.abs(Math.sin(i * 1.7 + m.x.length) * Math.cos(i * .6)) * 26).toFixed(0) + 'px' }))),
          open && h('p', { class: 'txn', text: m.x }));
      })));
    },
    halsa() {
      return appView('Hälsa', null, h('div', { class: 'body' }, D.health.map(c => h('section', { class: 'hc' }, h('h2', { text: c.s }), c.big && h('p', { class: 'big' }, c.big + ' ', h('small', { text: c.unit })),
        c.rows && h('ul', {}, c.rows.map(r => h('li', {}, h('span', { text: r[0] }), h('span', { text: r[1] }))))))));
    }
  };

  function noteLock(n, body) {
    const open = html => body.replaceChildren(h('article', { class: 'doc', html }));
    if (noteHtml) return open(noteHtml);
    const err = h('p', { class: 'err', role: 'alert' });
    const inp = h('input', { type: 'text', maxlength: '12', autocomplete: 'off', autocapitalize: 'characters', spellcheck: 'false', 'aria-label': 'Lösenord till anteckningen' });
    let busy = false;
    const form = h('form', { class: 'lk', on: { submit: async e => {
      e.preventDefault(); if (busy || !inp.value.trim()) return;
      busy = true; err.textContent = '';
      try {
        const r = await unlock('anteckning', inp.value);
        if (r != null) { noteHtml = r; store.set(NKEY, inp.value); open(r); body.scrollTop = 0; return; }
        err.textContent = 'Fel lösenord.'; inp.classList.remove('shake'); void inp.offsetWidth; inp.classList.add('shake'); inp.select();
      } catch (x) { err.textContent = x.message; } finally { busy = false; }
    } } }, h('span', { html: I.lock }), h('h2', { text: 'Låst anteckning' }), h('p', { class: 'hint', text: 'Ledtext: ' + n.hint }), inp,
      h('button', { class: 'go', type: 'submit' }, 'Öppna'), err);
    body.append(form);
  }

  function photoView(id) {
    const i = D.photos.findIndex(p => p.id === id); if (i < 0) return null;
    const p = D.photos[i], el = pic(p, true), stage = h('div', { class: 'stage' }, el);
    const go = k => { const q = D.photos[i + k]; if (q) swap('bilder/' + q.id); };
    let s = 1, x = 0, y = 0; const pts = new Map(); let moved = 0, startX = 0, lastTap = 0, pinched = false;
    const apply = () => { const r = stage.getBoundingClientRect(); s = Math.min(6, Math.max(1, s));
      x = Math.min(0, Math.max(r.width * (1 - s), x)); y = Math.min(0, Math.max(r.height * (1 - s), y));
      el.style.transform = 'translate(' + x + 'px,' + y + 'px) scale(' + s + ')'; stage.classList.toggle('z', s > 1); };
    const zoom = (f, cx, cy) => { const r = stage.getBoundingClientRect(); cx = cx == null ? r.width / 2 : cx - r.left; cy = cy == null ? r.height / 2 : cy - r.top;
      const n = Math.min(6, Math.max(1, s * f)), k = n / s; x = cx - (cx - x) * k; y = cy - (cy - y) * k; s = n; apply(); };
    const mid = () => { const [a, b] = [...pts.values()]; return [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, Math.hypot(a[0] - b[0], a[1] - b[1])]; };
    stage.addEventListener('wheel', e => { e.preventDefault(); zoom(e.deltaY < 0 ? 1.2 : 1 / 1.2, e.clientX, e.clientY); }, { passive: false });
    stage.addEventListener('pointerdown', e => { try { stage.setPointerCapture(e.pointerId); } catch { /* saknad pekare */ } pts.set(e.pointerId, [e.clientX, e.clientY]); if (pts.size === 1) { moved = 0; startX = e.clientX; pinched = false; } else pinched = true; });
    stage.addEventListener('pointermove', e => { const o = pts.get(e.pointerId); if (!o) return;
      if (pts.size === 2) { const a = mid(); pts.set(e.pointerId, [e.clientX, e.clientY]); const b = mid(); x += b[0] - a[0]; y += b[1] - a[1]; if (a[2]) zoom(b[2] / a[2], b[0], b[1]); }
      else { const dx = e.clientX - o[0], dy = e.clientY - o[1]; moved += Math.abs(dx) + Math.abs(dy); pts.set(e.pointerId, [e.clientX, e.clientY]); if (s > 1) { x += dx; y += dy; apply(); } } });
    const up = e => { if (!pts.delete(e.pointerId) || pts.size || pinched || e.type === 'pointercancel') return;
      if (s === 1 && Math.abs(e.clientX - startX) > 60) return go(e.clientX < startX ? 1 : -1);
      if (moved < 8) { if (e.timeStamp - lastTap < 320) { s > 1 ? (s = 1, apply()) : zoom(2.8, e.clientX, e.clientY); lastTap = 0; } else lastTap = e.timeStamp; } };
    stage.addEventListener('pointerup', up); stage.addEventListener('pointercancel', up);
    const T = (t, l, f, dis) => h('button', { type: 'button', 'aria-label': l, disabled: dis, on: { click: f } }, t);
    const v = appView(cap(dLong(p.d)), parts(p.d)[0] + ', ' + p.t, stage, 'Bilder');
    $('.back', v).lastChild.textContent = '';
    v.classList.add('view');
    v.append(h('div', { class: 'cap' }, p.cap && h('p', { text: p.cap }), p.info && h('p', { class: 'mut', text: p.info })),
      h('div', { class: 'tools' }, T('‹', 'Föregående bild', () => go(-1), i === 0), T('−', 'Zooma ut', () => zoom(1 / 1.6)), T('+', 'Zooma in', () => zoom(1.6)), T('›', 'Nästa bild', () => go(1), i === D.photos.length - 1)));
    v.keys_ = e => { if (e.key === 'ArrowLeft') go(-1); else if (e.key === 'ArrowRight') go(1); else if (e.key === '+') zoom(1.6); else if (e.key === '-') zoom(1 / 1.6); };
    v.dark_ = true;
    return v;
  }

  function render(anim) {
    if (!D) return lockScreen();
    const [app, id] = route();
    if (!app) return homeView();
    const v = Object.hasOwn(V, app) ? V[app](id) : null;
    if (!v) { history.replaceState(history.state, '', '#/'); return homeView(); }
    show(v, v.dark_, anim); onKey = v.keys_ || null;
    if (v.after_) v.after_();
    if (anim) { const t = $('h1', v); if (t) t.focus({ preventScroll: true }); }
  }

  window.addEventListener('popstate', () => { if (D) render(false); });
  document.addEventListener('keydown', e => {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    if (D && e.key === 'Escape') { if (route().length) back(); return; }
    if (onKey) onKey(e);
  });
  $('#power').addEventListener('click', () => { if (D) { lockPhone(); toast('Telefonen är låst'); } });
  $('#homebar').addEventListener('click', home);

  (async function () {
    tick();
    const c = store.get(KEY);
    try {
      if (c && await openPhone(c)) {
        const n = store.get(NKEY); if (n) noteHtml = await unlock('anteckning', n);
        if (!history.state) history.replaceState({ d: 0 }, '', location.hash || '#/');
        return render(false);
      }
    } catch { /* visa låsskärmen */ }
    lockScreen();
  })();
})();
