# Säljlista 2026-12-28: Gamla stan, Norrmalm, City, Hötorget

Metod: nya kandidater från Google Maps (gmfind/gmd) och ställenas egna sidor. Hemsidorna är öppnade 2026-12-28 i Playwright/Chromium, synlig text och länkar räknas, huvudfynden är kontrollerade två gånger. Instagram-konton är de hemsidan länkar till, inte öppnade. Ägarförhållande behöver bekräftas för alla.

**Agaton ströks vid Claudes kontroll 28 december:** välskött sida, och huvudfyndet (en nolla för mycket i skriven text, länken går rätt) är för litet.

| Namn | Område | Hemsida | E-post (var den hittades) | Telefon | Instagram | Huvudfynd | Slug |
|---|---|---|---|---|---|---|---|
| Poke and Greens | City | https://www.pokeandgreens.se/ | info@pokeandgreens.se (Kontaktinformation på startsidan, synlig text. MX finns (one.com).) | inget riktigt nummer på sidan (bara platshållaren +46 123 456 78 90, inget på Google-kortet) | ikon utan länk | Bokningssidan säger 'This page is still in progress' och sidfoten visar platshållarnumret +46 123 456 78 90 | poke-and-greens-city |
| Slingerbulten | Gamla stan | http://www.slingerbulten.com/ | Slingerbulten.gamlastan@gmail.com (Contact-sidan, synlig text.) | 08-10 76 22 | @restaurang_slingerbulten | Hela menyn på hemsidan är en bild utan text, så Google kan inte läsa rätterna (stängt till 14 januari, lunch från 18 januari) | slingerbulten-gamla-stan |
| La Gazelle | Hötorgshallen | http://www.lagazelle.se/ | info@lagazelle.se (sidfoten på alla sidor. Kontaktsidan visar kontakt@lagazelle.se. MX finns (one.com).) | 08-21 24 55 (Google-kortet: 076-291 26 12) | ingen länk på sidan | Hemsidan har inga öppettider på någon av sina tre sidor | la-gazelle-hotorgshallen |
| Socker Sucker | Norrmalm | https://www.sockersucker.se/ | order@sockersucker.se (Kontakt-sidan (/kontakt-1), synlig text. MX finns (one.com).) | 08-93 11 02 | @sockersucker | Tårtmenyn (Winter 2026) visar tre tårtor och två storlekar men inga priser | socker-sucker-norrmalm |
| Dr Mat | Norrmalm (Tegnérgatan) | https://www.drmat.se/ | info@drmat.se (sidfoten på alla sidor. MX finns (Loopia).) | 070-615 32 22 | @drmat.se | Sidan använder två e-postdomäner: info@drmat.se i sidfoten, men info@doktormat.se och catering@doktormat.se för företag och catering | dr-mat-norrmalm |
| Lindquists Konditori | Vasastan (Odengatan) | https://lindquists.nu/ | info@lindquists.nu (sidfoten på alla sidor. MX finns (one.com).) | 08-411 59 55 | @lindquists_konditori | Helgtiderna står olika på samma sida: 09:30–18:00 vid kaféet och 09:00–18:00 längst ned | lindquists-konditori-vasastan |
| Bistro Tartine | City | https://www.bistrotartine.se/ | info@bistrotartine.se (sidfot och Kontakt. MX finns (Websupport).) | 08-564 326 60 | @bistrotartine | Lunchmenyn är bara en bild, med stavfelen 'MÄNDAG' och 'houung' och utan vecka eller datum | bistro-tartine-city |

## Ringrader
- **Poke and Greens** (inget riktigt nummer på sidan (bara platshållaren +46 123 456 78 90, inget på Google-kortet)): Bokningssidan säger 'This page is still in progress' och sidfoten visar platshållarnumret +46 123 456 78 90.
- **Slingerbulten** (08-10 76 22): Hela menyn på hemsidan är en bild utan text, så Google kan inte läsa rätterna (stängt till 14 januari, lunch från 18 januari).
- **La Gazelle** (08-21 24 55 (Google-kortet: 076-291 26 12)): Hemsidan har inga öppettider på någon av sina tre sidor.
- **Socker Sucker** (08-93 11 02): Tårtmenyn (Winter 2026) visar tre tårtor och två storlekar men inga priser.
- **Dr Mat** (070-615 32 22): Sidan använder två e-postdomäner: info@drmat.se i sidfoten, men info@doktormat.se och catering@doktormat.se för företag och catering.
- **Lindquists Konditori** (08-411 59 55): Helgtiderna står olika på samma sida: 09:30–18:00 vid kaféet och 09:00–18:00 längst ned.
- **Bistro Tartine** (08-564 326 60): Lunchmenyn är bara en bild, med stavfelen 'MÄNDAG' och 'houung' och utan vecka eller datum.

## Bevis per fix

### poke-and-greens-city
- https://www.pokeandgreens.se/reservar-ahora : 'Reservar ahora' / 'This page is still in progress.' / 'Come back soon to book our services.'
- https://www.pokeandgreens.se/ : sidfoten '+46 123 456 78 90'. Ikonerna 'Besök vår Facebook-sida', 'X-profil' och 'Instagram-profil' är a-element utan href.
- Knappen 'MENY BOWLS' -> https://www.pokeandgreens.se/onewebmedia/meny%20poke%20and%20greens%202.pdf (24 723 646 byte).
- Menyraden heter 'Reservar ahora' (spanska) på en svensk sida.
- Sidan säger mån-fre 08-15. Google-kortet sa 'Öppnar kl. 10' (kan vara mellandagstider). Kolla.

### slingerbulten-gamla-stan
- http://www.slingerbulten.com/lunch : 'LUNCH v.' / 'kl 11.00-15.00 från 155kr' / 'Vegetarisk: ' (inget efter).
- http://www.slingerbulten.com/menu : sidan har bara navigering och sociala länkar som text, menyn är en bild.
- http://www.slingerbulten.com/ : 'Closed for the holidays between december 21-january 14' och adress, inga öppettider.
- Gmail-adressen är publik på deras egen sida.

### agaton-gamla-stan
- https://restaurangagaton.se/sv : 'Ring +46 08 20 72 99' och samma i sidfoten (tel:-länken går rätt, till +468207299, så bara den skrivna texten är fel).
- https://restaurangagaton.se/sv : märket '25 år på Västerlånggatan' (fast text i HTML), samma sida 'sedan 1999'.
- https://restaurangagaton.se/sv/lunch : 'GÄLLER HELA VECKA 52' (21-25 december).
- Huvudfyndet är litet men tydligt. Vecka 52 kan vara bytt i januari, nämn den inte i mejlet.
- Drivs av JWA Restaurang AB enligt sidfoten.

### la-gazelle-hotorgshallen
- http://www.lagazelle.se/ , /meny.php och /kontakt.php : inga ord om öppettider och inga klockslag. Sidfot '© La Gazelle Catering | Hötorgshallen 40, 111 11 Stockholm | 08-21 24 55 | info@lagazelle.se'.
- http://www.lagazelle.se/kontakt.php : 'Telefon: 08-21 24 55 // 08-21 02 12' och 'E-post: kontakt@lagazelle.se'.
- Google-kortet 'La Gazelle', Hötorgshallen 40, 111 57: telefon +46 76 291 26 12.
- Stavfel på Meny-sidan: 'Betällningen', 'bestäma'.
- Butik 29 (kött) och plats 7 (lunch) ligger i samma hall. Bedömt som ett företag.

### socker-sucker-norrmalm
- https://www.sockersucker.se/kontakt-1 : 'Tårt meny/Cake menu Winter 2026' med Cherry Brownie, Snow Flake, Choco Choux och 'MEDIUM (4-6 bit/pc) LARGE (8-10 bit/pc)'. Inget pris eller 'kr' på sidan.
- https://www.sockersucker.se/ : inget om tårtor. 'Monday Closed'. Länktexterna 'Link' och 'Länk' går till adlibris via tradedoubler.

### dr-mat-norrmalm
- https://www.drmat.se/foretagskund : 'Kontakta oss på info@doktormat.se'. https://www.drmat.se/catering : 'Eller maila oss: catering@doktormat.se' och 'Priserna på all catering är ex. 6% moms.' Sidfot: info@drmat.se.
- https://www.drmat.se/ : 'Beställ direkt på plats eller förbeställ i. Ät här eller ta med.', 'La enkelt på faktura.', 'VÅRA SAMMARBETSPARTNERS'.
- doktormat.se skickar vidare till drmat.se och har egen MX (Microsoft), så adressen kan fungera. Påstå inte att den är trasig.

### lindquists-konditori-vasastan
- https://lindquists.nu/ : 'Måndag–fredag 07:30–18:30 Lördag–söndag 09:30–18:00' (vid Odengatan) och i sidfoten 'Lördag – Söndag : 09:00–18:00'. Svart rad överst 'Our Store is here!'.
- https://lindquists.nu/ : länk href 'tel:+46084115955' (en annan länk har rätt 'tel:084115955').
- https://lindquists.nu/shop/ : 'HALLOWEEN DEKORATION 9 PRODUKTER'.
- Odengatan ligger i Vasastan. Kontrollera att den andra granskaren inte tagit samma ställe.

### bistro-tartine-city
- https://www.bistrotartine.se/lunch-meny : sidans text har bara meny, adress och tider. Menyn är en bild med 'MÄNDAG' (dagens lunch) och 'betor, getost, sallad, valnötter, houung' (Chèvre Chaud 245). Menyraden 'Á la carte'.
- Öppet till 01 fre-lör och nämner drinkar. Har lunch, men kontrollera att den räknas som lunchställe. Ägandet är inte kontrollerat.

## Strukna
- da Peppe Due: öppettiderna krockar (11 i sidfoten, 15 på Boka bord), men Google visar öppning 15 och ingen lunchmeny finns. Osäkert om de har lunch.
- Tutto Bello: ingen e-post på sidan. Stockholms Gästabud: två ställen och ingen e-post.
- Restaurang Nuvara, Ricordi, Olli, Miyakodori, Lebanon Meza Lounge, Bistro Marie, Sjätte Tunnan, Köttmästarn: kvällsinriktade.
- Restaurang Sensum: bara ett svagt fel (svårläst text på bild), lunchfliken har juluppehållstext.
- Smak, Weidao, Bistro Bestick, Lennart & Bror, Restaurang Underbar, Rolf de Maré, Kryp In, Restaurang Tradition, Reggev Hummus, Tribowl, Namami, Olja&Oliv: flera enheter eller koncern.
- Master's Salladsbar: verksamheten har upphört.
- Matrosen Smørrebrød: inget tydligt fel. Moku Moku: bara ett stavfel. Dubbla Deli, Zoey's, Carls Deli, Ingers Kitchen, Under Kastanjen, Restaurang Rydbergs, ERTH, Green Hermitage, Konstnärsbaren, Mancini: inget tillräckligt starkt fel.
- Fika Spot: domänen visar webbhotellets standardsida, ingen riktig e-post.
- In Progress, Kajsas Fisk, Nomad, Wrap World, C&C, Gamla Stan Hof, SUNdeVICH: sidan gick inte att öppna härifrån (kan vara vår proxy).
- An Nam: ingen e-post sedd.
