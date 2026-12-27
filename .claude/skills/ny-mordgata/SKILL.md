---
name: ny-mordgata
description: Skapar en komplett ny mordgåta (dokument, mobil, webbplatser, ledtrådar, åtal) på en egen gren och publicerar den. Använd när användaren vill ha en ny mordgåta, ett nytt fall eller ett nytt mysterium, eller vill ändra eller publicera ett befintligt fall.
---

# Ny mordgåta

Följ stegen i ordning. Läs `CLAUDE.md`, `mallar/KONTRAKT.md` och `mallar/BIBEL.md` först.

## 0. Spoilerskydd (gäller hela tiden)
Utgå från att beställaren själv ska spela. Avslöja inget om lösningen i chatten, i commitmeddelanden, i filnamn eller i beskrivningar av subagenter. Säg i början att verktygsanropen innehåller lösningen och inte ska fällas ut. Beskriv framsteg utan att säga vad som är viktigt.

## 1. Fråga kort
Fråga bara om det som inte redan framgår, i ett enda svep:
- miljö och stämning (eller "överraska mig")
- antal spelare och speltid
- svårighet: lätt, medel eller svår. Referens: *Fallet Grynnan* upplevdes som mellan lätt och medel.
Säger användaren "bara kör": fristående miljö, 6 spelare, 2–3 timmar, medel.

## 2. Grenen
`git fetch origin main && git switch -c fall/<slug> origin/main`. Slug: a–z, 0–9, bindestreck, utan spoiler. Ändra bara i `fall/`. Behöver motorn förbättras görs det på `main` och slås sedan ihop in i fallet.
Titta på tidigare fall (`git branch -r --list 'origin/fall/*'`, `git show origin/<gren>:fall/BIBEL.md`) så att varken miljö, huvudtrick, mördarens roll eller gåttyper upprepas.

### Vad ska vara interaktivt?
Variera. Offrets mobil har använts i flera fall. Motorn har också en **brottsplats** i 360 grader (`platsen`) och ett **förhörsrum** (`forhoren`), se `mallar/KONTRAKT.md`. `git log` och `kort`-raderna på startsidan visar vad som använts sist. Ju mer spelarna får göra själva, desto kortare handlingar.

## 3. Bibeln (gör den själv, delegera inte)
Kopiera `mallar/BIBEL.md` till `fall/BIBEL.md` och fyll i allt innan någon annan skriver en rad. Fyll sedan i `fall/fall.json`. Krav på konstruktionen:
1. **Varje fas behövs.** Faserna är kuvert och mobil i den ordning de öppnas. Minst en slutsats som krävs för åtalet får bara gå att dra i varje fas. Den sista fasen måste krävas för att kunna svara på minst en åtalsfråga, helst *vem*.
2. **Senare faser vänder på något.** Ett säkert alibi spricker eller en misstänkt frias. De ska inte bara bekräfta.
3. **Låskedjan går genom faserna.** Nyckeln till det avgörande beviset (till exempel ett arkiv) ligger i den sista fasen. Ingen sidoväg får gå runt den.
4. **Åtalet prövar resonemanget,** inte bara namnet: vem, hur eller när, och ett bevis som friar någon annan eller binder den skyldige. Frågorna får inte i sig avslöja svaret.
5. **Rättvist.** Varje nödvändig slutsats har minst två oberoende ledtrådar, inom rätt fas. Alla utom den skyldige har ett hållbart alibi eller en fysisk omöjlighet.
6. **Tidiga läckor.** Lista vad som pekar på den skyldige i fas ett (skostorlek, yrke, smycke, överdriven hjälpsamhet, handstil, loggar) och se till att minst två andra ser lika misstänkta ut.
7. Skriv en sann tidslinje och ett skenbart händelseförlopp. Räkna om alla tider, veckodagar, åldrar och tidszoner med ett skript.

Kör `npm run kontroll` tidigt: den stoppar om en fas inte behövs. Uppgifterna i `slutsatser` måste vara ärliga, annars är kontrollen värdelös.

## 4. Produktion med subagenter
Användningen av den här skillen är användarens önskemål om subagenter. Starta dessa parallellt med tydliga ägda filer. Uppdragstexten ska vara spoilerfri och hänvisa till `fall/BIBEL.md` och `mallar/KONTRAKT.md`:
- polisrapporter och teknik: `fall/print/*/`, icke-förhör
- förhör, alla omgångar: samma agent för alla, så att rösterna håller
- trycksaker och föremål: tidningar, kartor, broschyrer
- offrets mobil: `fall/locked/mobil.html`, `fall/locked/anteckning.html`
- extra webbplatser, låsta delar, ledtrådar, epilog och guide: `fall/site/`, `fall/locked/`, `fall/data/`, `fall/print/guide/`
- bilder: `fall/art/`, med `motor/bild/`. Förebild: `git show origin/fall/grynnan:fall/art/_gen/folk.mjs`
Säg till varje agent att kontrollera sitt eget arbete visuellt i 390 px bredd och att bara bygga med `--bara=…`.

## 5. Granskning
1. `npm run test` utan fel.
2. **Faktagranskare** (subagent med bibeln): läser allt, räknar om tider, rättar motsägelser och letar efter tidiga avslöjanden.
3. **Blindtest, en ny subagent per fas.** Ge varje testare en kopia av `ut/` utanför repot och bara koderna till och med sin fas. Förbjud dem att läsa repot, historiken och datafilerna. Fråga: "Kan du redan nu svara på åtalet? Hur säker är du i procent, och varför?"
   - Efter alla faser utom den sista ska testaren **inte** kunna svara säkert (under cirka 50 % på *vem*). Annars flyttas ledtrådar och testet görs om med en ny testare.
   - Efter den sista fasen ska testaren lösa fallet utan ledtrådssidan.
4. Rätta, och kör om blindtestet för varje fas som ändrats. Hoppa inte över omtestet.

## 6. Publicera
1. Committa och pusha `fall/<slug>`.
2. `npm run test && npm run publicera`. Då läggs spelet i grenen `webb` och får adressen `https://jonarvin.github.io/murdermystery/<slug>/`.
3. Öppna den riktiga adressen och kör igenom låsen där. Rapportera vad som är testat och vad som inte är det.
4. Ge användaren bara länken och eventuella praktiska tips, utan spoilers.

## 7. Efter spelet
Fråga hur det gick, spara lärdomar i `mallar/LARDOMAR.md` på `main` och läs den filen inför nästa fall.
