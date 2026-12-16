# Kontroll 16 december: Västerort

Andra kontrollrunda gjord i Playwright/Chromium (mobilbredd) mot länklistor och synlig text.

## Mat Ceylon
- Sociala länkar: **stämmer.** Sidfotens Facebook-länk är https://www.facebook.com/https://www.facebook.com/profile.php?id=61582161613508 och Instagram-länken är https://www.instagram.com/. Kontrollerat i länklistan.
- Jul/nyår saknas: **stämmer.** Ingen träff på jul, nyår eller helg på startsida, Meny, Restaurang och Kontakt.
- Om oss och Catering leder båda till /kontakta-oss: **stämmer.**
- Boka bord leder till kontaktformulär (Namn, E-post, Meddelande): **stämmer.**
- **Struken:** påståendet "menyn saknas på /meny". Texten var tom i första crawlen men menyn laddas i en inbäddad ruta, visade en skärmdump. Menyn finns med priser och används som styrka.

## Kaman Bageri
- Kontakt visar bara veckotider (mån stängt, tis-fre 08-16, lör-sön 08-14:30), inget om jul: **stämmer.** Sökning på jul, nyår, helg i alla fem sidor gav inga träffar.
- Sju kort på startsidan länkar till https://www.kamanbageri.se/#: **stämmer.** Kontrollerat i länklistan.
- Öppettider saknas på startsidan: **stämmer.**
- Glutenfritt-märkning: **stämmer** att texten syns på alla tre bröden, skriven som råd att kontrollera.
- Utbudssidans platshållartext (lorem ipsum, dollarpriser) ligger i dold flik och är **inte använd.**

# Runda 2 (kontroll i Playwright, mobilbredd, 16 december)

## Café Myntan
- Platshållartext (Two Locations One Experience, Etiam placerat...) på /kontakta-oss/: **stämmer**, synlig (bredd och höjd över 0).
- Facebook och LinkedIn till facebook.com och linkedin.com, fyra sidfotslänkar till #: **stämmer.**
- "Café Mintan" på Om oss, "tel:+468381330" som synlig text, 2024 i sidfot: **stämmer.**
- Inget om jul: **stämmer** (ingen träff på jul, nyår, helg).
- Instagram @cafe_myntan finns länkad: **stämmer.**

## Konditori Pallas
- Hemleverans: popupen öppnades med klick och börjar "Med anledning av Covid-19": **stämmer.** Rutan säger "utan någon extra kostnad", popupen "vid köp över 200 kr, annars 70 kr": **stämmer.**
- Facebook-länk till #: **stämmer.** Inget om jul: **stämmer.** Lunch utan tid: **stämmer** (frukost har 07:30-10:00).

## June Café
- Inga öppettider, ingen telefon, bara engelska: **stämmer** (hela sidans text är läst, en sida).
- Our menu leder till https://junecafe.se/menu-nov25.pdf: **stämmer.** PDF-innehållet gick inte att öppna, så inget påstående om hur gammal menyn är.
- E-post står som "hello (at) junecafe.se", skriven så på sidan: **stämmer.** Ägarförhållande obekräftat.

## Lunchfabriken
- Veckans lunch, Julkasse och Catering öppnar canva.link: **stämmer** (länklistan). Ingen menytext på /veckans-lunch: **stämmer.**
- Inget pris, ingen sociala länkar, inget om jul-öppettider: **stämmer.**
- **Struket:** påståendena om Bildgalleri och Kontakta oss-sidorna gick inte att verifiera (sidan svarade med fel), tagna bort.
