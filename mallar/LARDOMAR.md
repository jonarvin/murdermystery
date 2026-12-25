# Lärdomar från spelade fall

Skriv utan spoilers.

## Fallet Grynnan
- Nivån upplevdes som mellan lätt och medel, och uppskattades.
- **Den sista fasen behövdes inte.** Spelarna löste allt med första kuvertet och mobilen. Orsaken var att det avgörande beviset gick att nå via mobilen, och att åtalet inte krävde något ur sista kuvertet. Därför finns nu faskontrollen i `motor/kontroll.mjs` och ett blindtest per fas.
- En blindtestare varnade för tidiga avslöjanden. Rättningarna testades inte om, och det borde de ha gjorts.
- Alla spelade på mobil utan skrivare. Allt måste gå att läsa och lösa på en telefon.

### Version 2 av Grynnan
- Faskontrollen räcker inte. Blindtest visade att spelare ändå pekade ut rätt person genom uteslutning. Leta efter: öppna register, åldrar som bara passar en person, att andra misstänkta friar varandra för tidigt, och fynd som bara en viss grupp behövt.
- Låt en annan misstänkt vara nästan lika stark tills den sista fasen, och lägg den personens alibi där.
- Be blindtestaren skilja på fakta och genrekänsla. Fakta ska ligga under 50 % före sista fasen; ren magkänsla går inte att bygga bort.
