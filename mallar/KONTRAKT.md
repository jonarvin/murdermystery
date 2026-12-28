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
- `kod` kan vara en lista: första är huvudkoden, övriga är godtagna varianter. `efter` kan också vara `"beslag:NNN"`: delen visas när beslaget är registrerat.
- `platsen` och `forhoren`: `{rubrik, text}`. Slår på brottsplatsen (`plats/`) och förhörsrummet (`forhor/`), se nedan. `mobil` kan utelämnas.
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

## Brottsplatsen och förhörsrummet
Innehållet ligger i `fall/varld/<kuvert-id>/*.json` (alla filer i mappen slås ihop). Delen följer kuvertets lås: `a` är öppen, `b` öppnas när kuvert B är öppnat.
```json
{ "rum": [{ "id": "salen", "namn": "Salen", "pano": "salen.webp", "start": [0, 0], "ljud": "",
    "punkter": [{ "id": "bordet", "namn": "Bordet", "yaw": 35, "pitch": -12, "visas": "start",
      "lagen": { "start": { "bild": "bordet-1.webp", "alt": "…", "text": "Ett bord.", "beslag": 214,
        "val": [{ "text": "Dra ut lådan", "till": "lada" }, { "text": "Använd nyckeln", "till": "x", "kraver": 227 }] },
        "lada": { "bild": "bordet-2.webp", "text": "Tom.", "apparat": "ladan" } } }],
    "dorrar": [{ "namn": "Hallen", "till": "hallen", "yaw": 180, "pitch": 0 }] }],
  "tillagg": { "salen": { "punkter": [ … ] } },
  "beslag": [{ "nr": 214, "namn": "Kniven", "bild": "bordet-1.webp", "text": "En mening om vad det är." }],
  "forhor": [{ "person": "alva", "rubrik": "Första förhöret", "inled": "(Hon sätter sig.)", "min": "lugn",
    "amnen": [{ "id": "kvallen", "fraga": "Var var du klockan nio?", "svar": ["Hemma.", "(Hon ser ut genom fönstret.)"], "min": "lugn",
      "kraver": 214, "efter": "brott-id", "ger": 153, "pastaende": { "id": "hemma", "text": "Jag var hemma hela kvällen." } }],
    "brott": [{ "id": "hemma-brott", "pastaende": "hemma", "bevis": [214], "replik": ["…"], "min": "bruten", "ger": 151 }],
    "nastan": [{ "pastaende": "hemma", "bevis": [227], "replik": ["…"] }],
    "fel": ["Vad ska jag säga om den?"], "avbrott": "Nu vill jag ha en paus.", "slut": { "nar": ["hemma-brott"], "replik": ["…"], "ger": 160 } }] }
```
- `yaw` är grader åt höger från bildens mitt (−180 till 180), `pitch` grader uppåt. Panoramat är ekvirektangulärt, 2:1, och ligger liksom närbilderna i `fall/site/plats/bild/` (webp). Närbilder är 4:3.
- `tillagg` lägger punkter i ett rum från en tidigare del. Har punkten samma id ersätter den den gamla.
- Beslagsnummer är tre siffror och unika. Den som hittar ett beslag säger numret, och de andra för in det för hand. Ett beslag går bara att föra in när dess del är öppen.
- Ett beslag som står på en handling har `"handling": true` och numret utskrivet i texten.
- Ett läge med apparat skriver `apparatGer: [nr]` och `apparatTill: "läge"` för det apparaten kan ge, så att kontrollen kan räkna med det.
- `min`: `lugn`, `spand`, `sluten` eller `bruten`. Bilderna heter `fall/art/min-<person>-<min>.html`, 900x1100, och ligger i `forhor/bild/` i det byggda spelet. Repliker inom parentes visas som regi.
- `kraver` (beslagsnummer) och `efter` (id på ett genombrott) styr när ett ämne syns. `nastan` är bevis som ger ett eget svar men inget genombrott och kostar inget tålamod. Ge varje rimligt bevis ett sådant svar, annars känns pausen orättvis. En senare omgång kan svara på ett äldre påstående med `"pastaende": "a:hemma"`. Då ligger svaret kvar bakom rätt kuvert.
- `apparat` är en egen interaktiv sak. `fall/site/plats/apparater.js` definierar `APPARATER.<namn> = (el, api) => { … }`. `api.las(id, kod)` låser upp en del ur `lasta`, `api.beslag(nr)` registrerar, `api.ga(lage)` byter läge, `api.spara(k, v)` och `api.hamta(k)` minns mellan besök. Returnera gärna en städfunktion.
- `npm run kontroll` spelar igenom grafen: alla beslag, ämnen och genombrott måste gå att nå i sin del.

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
