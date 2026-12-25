# Fallet Grynnan

Ett mordmysterium på svenska för 1–6 spelare, ca 2–3 timmar.

> **Spoilervarning!** Ska du spela? Öppna inte `design/`, `src/`, `build.mjs` eller spelledarguiden. Lösningen står där i klartext. `docs/` går bra.

## Spela
1. Skriv ut `docs/pdf/Kuvert-A.pdf` (A4, 34 sidor), eller läs det i portalen.
2. Öppna `docs/index.html` i en webbläsare, eller lägg upp mappen `docs/` på ett webbhotell med https.
3. Kuvert B öppnas i portalen när ni har låst upp mobilen.

## Bygga om
`npm ci && BASE_URL=https://din-adress/ npm run build`

`BASE_URL` är adressen som skrivs ut i dokument och QR-koder. Bygget kräver Playwright med Chromium; sökvägen står i `build.mjs`.
