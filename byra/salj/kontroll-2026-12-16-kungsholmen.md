# Kontroll av påståenden, 16 december (Kungsholmen, Fridhemsplan, Thorildsplan)

Metod: varje påstående kontrollerades i två omgångar med Playwright/Chromium (först en crawl i mobilvy, sedan en separat körning som i skript letade efter exakt text i datorvy 1280 px och mobilvy 390 px). Bara synlig text räknas. "Saknas"-påståenden kontrollerades genom att söka igenom alla sidor som nåddes från menyn.

## Strukna (ej med)
- Bread & Buns Essingen, Bonne Femme, Spisa hos Helena, Systrarna Frö: redan hanterade eller kontaktade.
- Happy Atelier (bageri och café, två enheter), Komet (två enheter), Petite France, Proviant, Pesso: flera enheter eller kedja.
- Wilmer och Grain Café: ingen e-post på sidan. Les Petits Boudins: hemsidan är en casino-sida. Bulleboden och Café Portiken: hemsida gick inte att nå. Restaurang TYP: e-post uppdelad i texten och stor eventverksamhet. Poli Caffè: importörssida, inte kafé.

## Café Blåbär (cafeblabar.se)
- Kontakt-sidan visar "Sommartider T.o.m. 6/8-23, Mån-Fre 9-16": stämmer (datorvy och mobilvy).
- Sidhuvudet visar "Mån-Fre: 8-17": stämmer, men bara i datorvy (syns inte i mobilvy). Texterna är därför skrivna "i sidhuvudet (datorvy)".
- Inget om jul eller nyår på Hem, Frukost, Lunch, Kontakt: stämmer (sökning efter jul, nyår, julafton).
- Catering nämns bara som en mening, ingen cateringsida: stämmer (menyn har bara Hem, Frukost, Lunch, Kontakt).
- Styrkor (129 kr för fyra sallader, soppor dagligen, 45 kr smörgås med kaffe, Foodora-länk): stämmer.
- Obs: Google Maps visar ett andra Café Blåbär på Upplandsgatan 54 med en annan hemsida. Ägarskap ej bekräftat, kan vara en syskonenhet. Coordinator avgör.

## Café Fix (cafefix.se)
- Frukost-sidan "mellan 7 och 11" och startsidan "Helger 09 - 20": stämmer.
- "©2023" i sidfoten och stavningen "Nyhtesbrev": stämmer.
- Inget om jul eller nyår på någon av sju sidor: stämmer.
- Styrkor (Est. 1910, kändisfik, catering 48 timmar, fri leverans över 3499 kr, Wolt och Foodora): stämmer.

## Konditori Genuin (konditorigenuin.se)
- Inga öppettider: sökning efter öppettid, öppet, veckodagar och klockslag gav inga träffar på Hem, Sortiment, Beställning, Galleri, Kontakt, Hitta hit: stämmer.
- Inget om jul eller nyår: stämmer.
- Inga priser på Sortiment: stämmer (inga siffror på sidan; ett skripträff på "kr" var ordet "räkröra", falsklarm).
- E-postadressen finns bara i Regler och villkor och Integritetspolicy, inte på Kontakt eller i sidfoten: stämmer.
- Styrkor (surdeg, beställningsformulär för privat och företag, prinsesstårta och passion- och hallontårta, familj sedan slutet av 2025): stämmer.

## Café Rialto (caferialto.se)
- "Frukost från kl 07.00 vardagar" och "Lunch vardagar kl 10.30-14.00" är de enda tiderna: stämmer. Sökning efter helg, lördag, söndag, stängt gav inga träffar.
- Inget om jul eller nyår: stämmer.
- Stavfel "pelligrino", "ikaffe(havre)", "orginal" på Kaffe-sidan: stämmer.
- E-post står längst ner på Meny-sidan, startsidan har bara telefon: stämmer.
- Styrkor (rosteri, 129 kr, 134 kr, pastöriserad ost, nötfri pesto, engelsk meny): stämmer.
- Hälsningen "Hej Ing-Marie!" bygger på att sidan pekar på Ing-Marie vid order@caferialto.se. Ägarförhållande ej bekräftat.

## Café Bullen (cafebullen.se)
- "Avvikande tider vid helgdagar" utan datum: stämmer, på alla sidor.
- "ring 08-656 88 51" för soppan på Lunch-sidan och "Ring om dagens soppa" på Meny-sidan: stämmer.
- Catering-sidan har Bullbrickan och Söta brickan, inget om jul: stämmer.
- Styrkor (Öppet idag, priser, 4,3 på Google och 263 omdömen enligt sidan, glutenfria bakverk i Vanliga frågor, familj sedan augusti 2025): stämmer.

## Le Bistro (lebistro.nu)
- Lunchmeny-sidan visar "Vecka 17": stämmer. Idag, 16 december 2026, är vecka 51.
- "© Le Bistro 2023": stämmer.
- A la carte och Brunch länkar till PDF: stämmer (kontrollerat i länkarna).
- Inget om jul eller nyår: stämmer.
- Styrkor (155 kr med kaffe och småkakor, brunch lör-sön 11-16, 40 sittande och 120 mingel): stämmer.
- Obs: bistro och bar, passar bara delvis som kafé. Inget om alkohol i texterna.

## Caffè Ugo (caffeugo.se)
- "Lunch vardagar 11-14" med 99 och ingen beskrivning, "18 | 36" utan kolumnrubriker, "Frukost hela dagen 110 | 135" utan beskrivning: stämmer (kontrollerat även på skärmbild av Meny-sidan).
- Inget om jul eller nyår, bara "Vardag 7-17 | Helg 9-16": stämmer.
- E-postadressen är gmail och står i toppraden ("Maila beställning till hellgrund@gmail.com"): stämmer.
- Styrkor (Elena Torrefazione 1863, webbshop, priser, kontorsbeställningar): stämmer.

## Brew & Vittles (brewvittles.se)
- Alla knappar "Lägg en beställning" leder till /contact-us: stämmer (kontrollerat i länkarna).
- Kontaktformuläret visar texten "Lås upp din potential med vägledning! Boka en gratis konsultation för personlig och affärsmässig framgång.": stämmer i datorvy 1280 px. I mobilvy 390 px syntes texten inte, därför står "på datorn" i texterna.
- Öppettider på engelska "Tuesday- Sunday : 11:00 - 18:00" och "Måndag stängt": stämmer.
- "© 2025": stämmer. Inget om jul eller nyår: stämmer.
- Styrkorna om menyn på startsidan och rubriken Cakes and custom cakes (Menyartiklar-sidan): stämmer.
- Menyn på Menyartiklar är en dragspelsmeny som inte visade priser vid kontrollen, därför påstås inget om priser.
