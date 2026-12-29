# Veckans säljmaskin (körs varje måndag morgon)

Mål: **15 nya ställen i veckan** (minst 10, högst 20), granskade, kontrollerade, publicerade och med färdiga mejlutkast i Gmail. Charlie skickar och ringer. Claude skickar aldrig själv.

## 1. Välj område (rotera, ta nästa rad efter förra veckans)
| Vecka | Område A | Område B |
|---|---|---|
| 1 | Vasastan, Odenplan, Sankt Eriksplan | Solna centrum, Huvudsta, Råsunda |
| 2 | Östermalm, Gärdet | Bromma (Brommaplan, Alvik, Äppelviken) |
| 3 | Södermalm (Hornstull, Skanstull, SoFo) | Nacka (Orminge, Älta, Saltsjö-Boo) |
| 4 | Kungsholmen, Fridhemsplan | Huddinge, Flemingsberg, Tumba |
| 5 | Gamla stan, Norrmalm | Täby, Danderyd, Vallentuna |
| 6 | Hammarby sjöstad, Enskede, Farsta | Järfälla, Sollentuna, Upplands Väsby |
| 7 | Liljeholmen, Hägersten, Bredäng | Lidingö, Vaxholm, Åkersberga |
| 8 | Kista, Rinkeby, Spånga | Haninge, Tyresö, Nynäshamn |
Efter vecka 8: börja om, eller fråga Charlie om Göteborg/Malmö.

Skriv vilket nummer som kördes längst ned i den här filen under "Logg".

## 2. Hitta och granska (två byra-granskare parallellt, ett område var, 8 kandidater var)
- Uteslut alla som redan kontaktats: läs alla `byra/salj/lista-*.md` och filnamnen i `byra/granskningar/`.
- Krav per ställe: ägardrivet (ingen kedja), offentlig e-post som granskaren själv sett, minst ett konkret fel som granskaren själv öppnat.
- Granskningsreglerna i `.claude/agents/byra-granskare.md` gäller, särskilt "Kontrollera innan du påstår ett fel".
- Filer: `byra/granskningar/<slug>-ÅÅÅÅ-MM-DD.md`, `byra/granskningar/pdf/data/<slug>.json` (samma format som befintliga), tabell i `byra/salj/lista-ÅÅÅÅ-MM-DD.md`.

## 3. Kontrollera själv (Claude, innan något mejl skrivs)
- Kontrollera **alla fem punkterna** i varje granskning (inte bara huvudfyndet), och styrkorna om de påstår fakta, i en riktig webbläsare (Playwright, `byra/salj/verktyg/ver.js` är ett exempel). Text som är dold (0×0 px) räknas inte.
- Punkter som bara är råd ("lägg in julens tider i Google-profilen") ska vara formulerade som råd, aldrig som påstående om vad som står där.
- Stämmer en punkt inte: skriv om eller byt ut den i JSON och md (anteckna rättelsen överst i md). Stämmer huvudfyndet inte: byt huvudfynd eller stryk stället. Hellre 10 säkra än 20 osäkra.
- Skriv resultatet i `byra/salj/kontroll-ÅÅÅÅ-MM-DD.md`: per ställe och punkt "stämmer / rättad / struken" och hur det kontrollerades.
- Kontrollera att e-postadressen finns på sidan.

## 4. Publicera
```sh
cd byra/granskningar/pdf
python3 pdfgen.py data/<slug>.json <slug>.html   # för varje slug
node ../../salj/verktyg/render.js <slug>:<slug> ...  # kolla att overflow är false
python3 publicera_g.py <slug> ...
```
Commit + push. Vänta tills `https://fullthusbyra.se/g/<slug>/` svarar 200 för alla (kör om deploy vid "Deployment failed").

## 5. Mejlutkast i Gmail (aldrig skicka)
Nytt mejl per ställe, ingen bilaga, länk till granskningen. Mall:
```
Hej!

Jag heter Charlie Nordström och driver Fullt Hus, där jag hjälper restauranger och kaféer att synas på nätet.

När jag tittade på [sajt] såg jag att [huvudfynd]. [En mening om varför det kostar gäster.]

Jag har skrivit en kort granskning med fyra saker till: https://fullthusbyra.se/g/[slug]/

[AKTUELLT ERBJUDANDE, se nedan]

Vill ni ha det? Svara bara här, eller ring mig på 076-702 44 91.

Vänliga hälsningar
Charlie Nordström
Fullt Hus · fullthusbyra.se
```
**Aktuellt erbjudande:**
- Gäller från 29 december 2026, godkänt av Charlie, till och med fettisdagen 9 februari 2027 (sluta när fem har tackat ja):
  "De fem första som tackar ja får sin Google-profil klar inför semlorna gratis: rätta öppettider, ett semmelinlägg och svar på era senaste recensioner. Ni godkänner allt innan något publiceras. Vill ni fortsätta sedan kostar det 1 195 kr i månaden exkl. moms, utan bindningstid."
- Restauranger utan fika: byt "inför semlorna" mot "i februari" och "ett semmelinlägg" mot "ett inlägg om lunchen".
- Efter 9 februari: fråga Charlie igen.

## 5b. Instagram-DM och samtalsmanus (Charlie jobbar 08–17)
Charlie har inte tid att åka ut. För varje ställe, skriv i `byra/salj/kontakt-<datum>.md`:
- **Instagram:** kontot (@...) om det finns, kontrollerat i webbläsaren. Saknas konto: skriv "inget IG".
- **DM-text** (max 3 meningar, skickas på kvällen 19–20):
  "Hej! Jag heter Charlie och hjälper kaféer och bagerier i Stockholm att synas på Google. Jag såg att [huvudfynd, kort]. Jag har gjort en gratis genomgång åt er, vill ni att jag skickar länken?"
- **Samtalsmanus, 30 sekunder** (ring på lunchen, före 11:30 eller efter 13:30):
  "Hej, Charlie från Fullt Hus här. Jag mejlade [dag] om er Google-profil, jag såg att [huvudfynd]. Det tar en kvart att fixa och jag gör det gratis före [erbjudandets slutdatum]. Får jag mejla länken till rätt person?"
  Om nej: "Helt okej, tack för att du tog dig tid!" Om ja: notera e-post, svara i mejltråden samma dag.
- Lägg ringlistan i samma fil, sorterad efter hetast fynd.

## 6. Kalender
En händelse 4 vardagar senare kl. 09:30: "Uppföljning: veckans N ställen", med listan och texten:
"Hej igen! Ville bara se att mejlet kom fram. Svara gärna här eller ring 076-702 44 91 om ni vill ha hjälpen."

## 7. Rapport till Charlie
Kort lista: hur många granskade, hur många strukna och varför, och **ringlista sorterad efter hetast fynd** (namn, telefon om det finns på sidan, huvudfynd i en mening). Påminn: skicka utkasten måndag eller tisdag förmiddag, DM:a på kvällen 19–20, ring på lunchen (före 11:30 eller efter 13:30). Charlie jobbar 08–17 och kan inte åka ut.

## Logg
- 2026-12-06: manuell körning, 10 ställen (Sickla, Sundbyberg, Täby, Hägersten, Midsommarkransen, Årsta, Hammarby sjöstad) + Martas Café Lund.
- 2026-12-07: vecka 1 (Vasastan + Solna/Sundbyberg), 12 ställen, 84 påståenden kontrollerade, 2 rättade.
- 2026-12-14: vecka 2 (Östermalm/Gärdet + Bromma), 15 ställen, ~100 påståenden kontrollerade, 3 rättade/förtydligade.
- 2026-12-15: extra körning på Charlies begäran, vecka 3-områdena (Södermalm + Nacka), 16 granskade, 13 kontaktade, 3 strukna, 2 fixar rättade.
- 2026-12-16: storkörning på Charlies begäran ("100 företag"), 10 områden, ~95 kandidater, 63 granskade + publicerade + Gmail-utkast, 5 strukna efter egen kontroll (Blåbär, Matildas, Lövhagen, Kaman, Sempre). Utskick spritt över 16–18 dec, se ikvall-2026-12-16.md.
- 2026-12-21: vecka 4 (Kungsholmen + Huddinge/Flemingsberg/Tumba), 11 granskade, 9 publicerade, 2 strukna, 2 fixar rättade. Inga mejlutkast: väntar på Charlies beslut om erbjudande efter 20 dec. Förslag: skicka 4 januari.
- 2026-12-22: extra körning på Charlies begäran, Lilla och Stora Essingen, 18 granskade och publicerade (17 nya). Ringtider i kalendern, inga mejlutkast.
- 2026-12-28: vecka 5 (Gamla stan/Norrmalm + Täby/Danderyd/Vallentuna), 16 granskade, 15 publicerade, 1 struken (Agaton), 5 rättade. Inga mejlutkast och ingen kalenderuppföljning: väntar på Charlies beslut om erbjudande. Nästa: vecka 6.
- 2026-12-29: extra körning på Charlies begäran ("100 nya kunder"), Mälardalen, Uppsala, Norrtälje, Södertälje, Nyköping, Örebro och Gävle. 86 nya + 15 från 28 dec = 101 Gmail-utkast med erbjudandet. Utskick 11–22 januari, 10 per vardag, se utskick-2027-01.md. Felen kontrolleras igen 9 januari. Nästa: vecka 6.
