# Mordgåtor

Repo för mordgåtor på svenska som spelas i mobilen. Ägaren vill enkelt kunna beställa nya fall och själv spela dem.

- **Ny, ändrad eller publicerad mordgåta:** använd skillen `ny-mordgata` (`.claude/skills/ny-mordgata/SKILL.md`).
- **Spoilers:** ägaren spelar själv. Skriv aldrig ut lösningen i chatten om ägaren inte uttryckligen säger att fallet är spelat.

## Grenar
| Gren | Innehåll |
|---|---|
| `main` | Motorn, mallarna, instruktionerna och ett litet exempelfall. Aldrig ett riktigt fall |
| `fall/<slug>` | En mordgåta per gren. Skiljer sig från `main` bara i mappen `fall/` |
| `webb` | Färdigbyggda spel, ett per undermapp. Publiceras med GitHub Pages. Ändras bara av `npm run publicera` |

Ägaren har bestämt den här strukturen: nya fall ska ligga på `fall/<slug>`, även när sessionen har fått en annan arbetsgren. Är det inte tillåtet att pusha dit, pusha till sessionens gren och säg det.
Slå aldrig ihop ett fall in i `main`. Förbättringar av motorn görs på `main` och hämtas till ett fall med `git merge origin/main`.

## Kommandon
`npm ci` · `npm run bygg` · `npm run kontroll` · `npm run test` (båda) · `npm run publicera` (`-- --testa` utan push)
