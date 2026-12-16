# Kontroll av påståenden, 16 december (Haninge, Tyresö, Nynäshamn)

Alla påståenden är kontrollerade två gånger i Playwright/Chromium (bara synlig text), först med crawl av upp till 15 sidor, sedan med ett separat skript som sökte exakt text på varje sida i desktopbredd.

## Strukna
Se lista-2026-12-16-haninge-tyreso.md.

## Dalarö Bageri
- Tisdag stängt på startsida, Meny och Öppettider: stämmer. andra körningen hittade "Tisdag: Stängt" på /, /meny och "Tisdagar: Stängt" på /Oppettider.
- Sidfot säger Tisdag 08:00-16:00: stämmer. hittades på /, /Oppettider, /kontakt (och alla sidor).
- Inget om jul och nyår, bara adventserbjudanden: stämmer. sökte "jul|nyår|advent" i alla crawlade sidor, bara "adventserbjudanden".
- Instagramtext @dalarobageri, länk bageridalaro: stämmer. länkarna lästa ur DOM, båda synliga i sidfot och sidhuvud.
- E-post info@dalarobageri.se: stämmer. text på /kontakt.

## Centrum Fiket (Tyresö Centrum Café & Konditori)
- 07:00-18:00 vs 08:00-19:00: stämmer. båda raderna hittade på startsidan.
- "Denna hemsida är fortfarande under arbete": stämmer. elementet är synligt, 289x20 px i mobilbredd.
- Kaffe: Visar 0 av 41: stämmer. öppnade /produkter?category=kaffe och väntade 4 s, alla produkter visar 41 av 41.
- E-post olika: stämmer. gmail på /om-oss, info@ på startsida, Kontakt och sidfot.
- Betyg 4,8 (127): stämmer. text på startsidan, inte kontrollerad mot Google.

## Stegsholms Gård (gårdscafé och bageri)
- Julmarknad 13 december står som kommande: stämmer. startsidan och /aktiviteter/; 13 dec 2026 är en söndag och har passerat.
- Gårdscafé-sidan visar sommartider: stämmer. /gardscafe/ visar "Helgöppet med start 1/5" och "25/6 - 10/8".
- Olika sommardatum startsida/Kontakt: stämmer. startsida 15/7, 5/8, 12/9; Kontakt 2/7, 16/7, 30/7, 13/9.
- Café-e-post stegsholmgard@gmail.com: stämmer. sidfot märkt Åse Borg - Café.
- Instagram-flödet "12 dagar kvar": stämmer. text i startsidans flöde; ej använd som fynd i mejlet.

## Lövhagens Kaffeservering & Vandrarhem
- Servering-sidan saknar meny och priser: stämmer. läste alla fyra sidor, Boende visar pris, Servering inte.
- Öppettider i hopfällda Visa/dölj: stämmer. åtta rader, klickade upp alla.
- Fredag 15 maj: stämmer. text efter uppfällning; 15 maj 2027 är en lördag.
- Stängd 1 dec-3 jan: stämmer. uppfälld rad.
- Inga sociala länkar: stämmer. inga instagram/facebook-länkar på fyra sidor.

## Runda 2
### Mums Freshfood & Cafe
- Ingen meny och inga priser i text: stämmer. Crawl av fem sidor och sökning efter kr och meny, sedan ny körning i desktopbredd.
- Inget om jul och nyår: stämmer. Sökte jul|nyår på alla sidor.
- E-post info@mumsfreshfood.se: stämmer, text på /kontakt.
### TM Bagarstuga
- Bröd, Bullar, Smörgåstårtor "Under uppbyggnad": stämmer. Öppnade ShowProducts 1-7 och matchade flikarnas namn mot länkarna.
- Hemgjord glass ger fel: stämmer. ShowProducts/7 visar "An error occurred".
- Veckans meny tomma rader och ©2017: stämmer. Ny körning i desktopbredd.
- E-post info@tmbagarstuga.se: ENDAST mailto-länk ("Skicka E-Post"), inte synlig text. Kolla om det räcker.
### Caféet i Tyresta By
- Meny utan priser och rätter: stämmer. Inga kr-belopp på /meny/.
- "Vissa öppettider kan ändras vid storhelger" utan datum: stämmer, /kontakta-oss/.
- Öppettider saknas på startsidan: stämmer.
- E-post cafeetityrestaby@gmail.com: stämmer, text.
### Jossans Bistro
- LOREM IPSUM på Sommarmeny: stämmer, synlig text i webbläsaren.
- "TISDAG den 15 december öppnar vi senare 12:30" på startsidan: stämmer.
- Julbord-sidans "9: och 1;e December": stämmer.
- E-post info@jossans.com: stämmer, text.
