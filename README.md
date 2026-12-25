# Mordgåtor

Mordgåtor på svenska som spelas i mobilen: polisrapporter, förhör, bevis, offrets låsta telefon och egna webbplatser att leta i.

**Spela:** https://jonarvin.github.io/murdermystery/

> **Spoilervarning!** Ska du spela? Öppna inte grenarna `fall/…` här på GitHub. Lösningarna står där i klartext.

## Skapa en ny mordgåta
Starta Claude Code i repot och skriv till exempel:

> Skapa en ny mordgåta på ett nattåg genom Norrland. Sex spelare, medelsvår. Jag ska spela själv.

Claude följer instruktionerna i repot, skapar grenen `fall/<namn>`, bygger, testar och publicerar spelet.

## Så hänger det ihop
- `main` – motor, mallar och instruktioner
- `fall/<namn>` – en gren per mordgåta
- `webb` – de färdiga spelen, publiceras med GitHub Pages (grenen `webb`, mappen `/ (root)`)
