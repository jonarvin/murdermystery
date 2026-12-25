# Fallet Grynnan

Ett mordmysterium på svenska för 1–6 spelare, ca 2–3 timmar.

> **Spoilervarning!** Ska du spela? Öppna inte `design/`, `src/`, `build.mjs` eller spelledarguiden. Lösningen står där i klartext. `docs/` går bra.

## Spela
Öppna https://jonarvin.github.io/murdermystery/ i mobilen. Allt går att läsa där, ingen utskrift behövs.

## Bygga om
`npm ci && BASE_URL=https://din-adress/ npm run build`

`BASE_URL` är adressen som skrivs ut i dokument och QR-koder. Bygget kräver Playwright med Chromium; sökvägen står i `build.mjs`.
