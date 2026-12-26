# Tekniskt kontrakt

`npm run bygg` gör `fall/` + `motor/` till en statisk webbplats i `ut/`. `npm run kontroll` testar den. Ett fall ändrar **bara** `fall/`. Subagenter gör inget i git.

## fall/
| Sökväg | Innehåll |
|---|---|
| `fall.json` | All konfiguration, inklusive koder och svar (spoiler) |
| `BIBEL.md` | Fallbibeln (spoiler) |
| `print/<kuvert-id>/NN-namn.html` | Dokument, ett kuvert per mapp. `print/guide/` innehåller lösningen och hamnar bara i `build/pdf/` |
| `art/namn.html` | Bilder, renderas till JPEG. `art/_gen/` för skript som skapar dem |
| `locked/<id>.html` | Krypterat innehåll: `mobil`, `anteckning`, `epilog` och övriga id:n i `lasta` |
| `site/<sida>/…` | Extra webbplatser i spelet, till exempel ett arkiv. Kan också ersätta filer i `motor/site` |
| `data/<sida>.json` | Blir `<sida>/data.js` (base64 i `window.DATA`). `ledtradar.json` krävs |

## fall.json
- `kuvert`: `{id, namn, text, textOppen, kod}`. Id är en bokstav. Utan `kod` är kuvertet öppet. Valfritt antal. Med `efter` (`"mobil"` eller ett kuvert-id) visas `textInnan` tills den delen är öppnad och först därefter `text` och kodrutan. Använd det när frågan avslöjar något.
- `mobil`: `{rubrik, text, kod (4 siffror), datum, tapet, notiser: [[app, rubrik, text, tid]], felkod: [...], klocka}`. `klocka` (`"HH:MM"`) låser mobilens klocka, annars visar den spelarens tid, eller `null`.
- `lasta`: `{id: kod}` för övriga lås. `anteckning` är den låsta anteckningen i mobilen.
- `atal`: `{typ: person|val|tid|text, fraga, alternativ, svar}`. Tid skrivs `HH:MM`. Valfritt antal.
- `faser`: ordningen materialet öppnas i, till exempel `["a","mobil","b"]`.
- `slutsatser`: `{id, text, faser: [var den går att dra], nodvandig, svarar: [frågenummer i åtalet]}`.
Koder, svar och slutsatser följer aldrig med till spelaren.

## Tokens
`{{art:namn}}` bild · `{{url:mobil/}}` spelets adress · `{{qr:mobil/}}` QR-kod · `{{fall:titel}}` värde ur fall.json.

## Dokument
Första raden: `<!-- title: A07 Förhör … -->`. En eller flera `<section class="sheet">` = en A4 var, `sheet bleed` utan marginal. Inget får svämma över.
Klasser i `motor/print.css`: `police`, `phead`, `kv`, `table.grid`, `stamp`, `hand`, `qa` (`p.q`, `p.a`), `pfoot`. Lägg till `bred` på bladet när tabellens sista kolumn är lång text.
`sheet police` flödar om till läsbar text i mobilen, så placera inget viktigt absolut där. Kartor och ritningar: lägg `<!-- visa: a4 -->` och vid behov `<!-- linjal -->` (rita linjer på skärmen) sist i filen.
Prefixa egen CSS med en unik klass. Skriv "Fiktivt spelmaterial" i foten. Ingen riktig myndighet, inget riktigt varumärke.

## Mobilen
`locked/mobil.html` innehåller `<script type="application/json" id="telefon">` med `img, threads, calls, photos, mail, notes, calRange, calStart, cal, voice, health`. Exempelfallet visar formatet i liten skala; `git show origin/fall/grynnan:fall/locked/mobil.html` är ett fullt exempel.

## Låsta delar på egna sidor
```html
<script src="../lib/lock.js"></script><script src="../data/fall.js"></script><script src="../data/<id>.js"></script>
<script>const html = await unlock('<id>', kod) // null vid fel kod</script>
```
Spara i localStorage med prefixet `FALL.slug + ':'`. Koder och spoilers får inte stå i klartext i `fall/site`.

## Bilder
Första raden: `<!-- size: 1200x900 -->`. Porträtt heter `portratt-<person-id>`, 600x750. Fri HTML, CSS och SVG, inga externa resurser. Typsnitt: alla `@fontsource`-paket i `package.json`.
`motor/bild/`: `lib.mjs` och `ansikte.mjs` ritar porträtt, `flaggor.svg.txt` innehåller signalflaggorna A–Z.

## Titta
`node motor/skarmbild.mjs ut/index.html bild.png 390 844`
