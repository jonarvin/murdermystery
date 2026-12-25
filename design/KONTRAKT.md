# Tekniskt kontrakt

Ren statisk sajt. `node build.mjs` bygger `src/` → `docs/` (GitHub Pages). Rör bara de filer du äger. Redigera aldrig `docs/` eller `build/` för hand. Inget git (ingen commit).

## Tokens (ersätts vid bygget i alla .html-filer i src/print, src/locked, src/site, src/art)
- `{{art:namn}}` → data-URI (JPEG) av `src/art/namn.html`. Använd `<img src="{{art:namn}}" alt="…">`. Bara i print/ och locked/, samt för icke-spoilande bilder i site/.
- `{{url:mobil/}}` → absolut spelar-URL som text. `{{qr:mobil/}}` → data-URI (SVG) med QR-kod.
Alla handstilstypsnitt i BIBEL samt `Special Elite`, `Courier Prime`, `Source Serif 4`, `Inter`, `Playfair Display`, `Oswald` är tillgängliga som font-family (vikt 400 och 700 där de finns). Inga externa resurser alls.

## src/art/namn.html
Fragment (style + markup, inte helt dokument). Första raden: `<!-- size: 1200x900 -->`. Renderas i den storleken (body margin 0) och skärmdumpas till JPEG. Fri HTML/CSS/inline-SVG/canvas-JS. Får inte använda {{art}}.

## src/print/a|b|guide/NN-namn.html
Fragment med en eller flera `<section class="sheet">` = exakt en A4 (210×297 mm) per section, **inget får svämma över** (bygget varnar med filnamn). Klassen `sheet` har 18 mm marginal; `sheet bleed` har 0. Första raden `<!-- title: A07 Förhör Agneta Wallgren -->` (visas i portalen). Egen CSS i `<style>` ska prefixas med en unik klass per fil. Gemensamma klasser i `src/print/print.css`: `.police` (på section), `.phead` (rubrikblock), `.kv` (dl nyckel/värde), `table.grid`, `.stamp`, `.hand` (Kalam-anteckning), `.qa` (förhör: `<p class="q">`, `<p class="a">`), `.pfoot`. Varje blad ska ha "Fiktivt spelmaterial" diskret i foten.

## Låst innehåll: src/locked/<id>.html
Krypteras (AES-GCM, nyckel ur koden) → `docs/data/<id>.js`. Id:n och koder står i build.mjs. Innehållet är ett HTML-fragment (kan innehålla `<style>` och `<script type="application/json">`, men skript körs inte när det infogas; lägg logik på sidan).
På sidan:
```html
<script src="../lib/lock.js"></script><script src="../data/mobil.js"></script>
<script>const html = await unlock('mobil', kod) // sträng, eller null vid fel kod</script>
```
Koder normaliseras (versaler, bara A–Ö och 0–9). Klartextkoder och spoilers får ALDRIG stå i src/site (syns i källkoden).

## src/site/<sida>/index.html
Hela dokument. Får egna .css/.js-filer i samma mapp (kopieras rakt av). `../lib/fonts.css` ger typsnitten. Måste fungera i mobil (360 px) och desktop, via http och helst file://. Spara upplåsta koder i localStorage med prefix `grynnan:` så att omladdning fungerar.

## Kontrollera
`node build.mjs --only=art|print|site` (utan flagga: allt). Titta sedan på resultatet: `node shot.mjs <docs/fil.html eller build/print/x.html> <ut.png> [bredd] [höjd]` och läs PNG:n. Färdig art: `build/art/*.jpg`. Skriv skärmdumpar till din scratch-mapp. Saknad art från en annan agent ger bara en grå platshållare.

## Dataformat för portalen
`docs/data/kuverta.js` → `window.KUVERT_A = {css, docs:[{id,title,html}]}`; `unlock('kuvertb', pin)` → JSON-sträng `{css, docs, pdf(base64)}`. Visa ett dokument i en iframe (`srcdoc`) med `<base href>`-oberoende css + `../lib/fonts.css` och skala bladet (210 mm brett) till skärmbredden. Kuvert A finns som `pdf/Kuvert-A.pdf`.
Åtalet: `unlock('svar1', namn)`, `svar2` (fyra siffror HHMM), `svar3` (efternamn) ger 'ok' eller null; `unlock('epilog', svar1+svar2+svar3)`.

## Artlista (ägs av Art-agenten; liggande 1200x900 om inget annat sägs)
portratt-agneta, portratt-simon, portratt-rolf, portratt-mira, portratt-cecilia, portratt-jonas, portratt-henrik (600x750) · foto-salong-selfie · foto-salong-teknik · foto-badhus · foto-lod · foto-lapp · foto-vendela · foto-1996-par (daterat 1996) · foto-daniel · foto-kontor · foto-algavtryck · foto-pensionatet · foto-hund (vardagsbild) · foto-solnedgang (vardagsbild) · bakgrund-mobil (900x1600) · foto-flaskor (stillbild ur Simons film)
Ägs av den som gör trycksaker: sjokort, planritning.
