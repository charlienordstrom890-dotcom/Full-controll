# Säljlista 2026-12-28: Täby, Danderyd (Djursholm, Mörby, Stocksund, Enebyberg), Vallentuna (Karby, Brottby, Lindholmen)

Metod: kandidater från Google Maps (gmfind.js) och webbsökning, sedan öppnade jag varje hemsida själv i Playwright/Chromium (bara synlig text) 2026-12-28 och gjorde en andra kontrollrunda på huvudfynden. Ställen från 16 december och tidigare är uteslutna. Ägarförhållande behöver bekräftas för alla (utom där sidan själv berättar). Gränsfall: La Piazza (även cocktailbar), Östergårds (stor anläggning med fest och konferens), Surgubbens (bageri med hämtning bara lördagar), Wester och Wester (lunchmatsal och catering).

| Namn | Område | Hemsida | E-post (var den hittades) | Telefon | Instagram | Huvudfynd | Slug |
|---|---|---|---|---|---|---|---|
| Jaktvillan | Täby (Arninge) | https://www.jaktvillan.se/ | info@jaktvillan.se (startsidan under Välkommen till Jaktvillan, mailto-länk) | 08-756 95 57 | ingen länk (bara Facebook: facebook.com/Jaktvillan) | Lunchcatering-sidan visar fortfarande menyn för 12-18 maj | jaktvillan-taby |
| Gotti | Täby (Arninge) | https://gotti.se/ | info@gotti.se (sidfoten på startsidan, mailto-länk) | 073-642 60 62 (sidan), 08-756 31 25 (Google-kortet) | ikon finns men länken går ingenstans | Knapparna 'Dagens meny' och 'Om oss' gör ingenting | gotti-taby |
| P2 Kök | Danderyd (Mörby) | https://xn--p2kk-7qa.se/ (p2kök.se) | P2kok@hotmail.com (https://xn--p2kk-7qa.se/kontakta-oss/, synlig text i sidans nederdel) | 08-755 29 34 | ingen länk på hemsidan | Cateringsidans beställningsformulär är ersatt av 'This form is currently undergoing maintenance' | p2-kok-danderyd |
| La Choupette | Danderyd (Mörby) | https://www.lachoupette.se/ | bonjour@lachoupette.se (startsidan och sidfoten på Lunch och Catering, mailto-länk) | 070-969 84 00 | ingen länk hittad på hemsidan | Fredagslunchen har två olika tider: 11-14 högst upp, 11-15 längre ned | la-choupette-danderyd |
| La Piazza | Djursholm | https://lapiazzadjursholm.se/ | info@lapiazzadjursholm.se (kontaktblocket längst ned på startsidan) | 08-755 07 70 | @lapiazzadjursholm (länkad på sidan) | Knappen 'LUNCH MENY' leder till Facebooks inloggning | la-piazza-djursholm |
| Wester och Wester (Trimbles matsal) | Danderyd (Rinkeby) | https://westerochwester.se/ | info@westerochwester.se (sidfoten på Meny, Kontakt och Catering, mailto-länk) | 076-081 51 97 | @westerochwester (länkad på sidan) | Cateringpriser anges utan moms även mot privatpersoner | wester-och-wester-danderyd |
| Surgubbens Hantverksbageri | Vallentuna (Brottby) | https://surgubbensbageri.se/ | info@surgubbensbageri.se (https://surgubbensbageri.se/om-oss/, synlig text och mailto) | inget nummer hittat | @surgubbenshantverksbageri (länkad på sidan) | 12 av 17 bröd har knappen BOKA men är 'Inte bokningsbart' | surgubbens-bageri-vallentuna |
| Östergårds | Danderyd | https://www.ostergards.se/ | info@ostergards.se (sidfoten på startsidan och restaurangsidorna, mailto-länk) | 08-755 24 40 | @ostergards_danderyd (länkad på sidan) | Startsidan visar fortfarande höstkampanjen för oktober-november | ostergards-danderyd |

## Ringrader
- **Jaktvillan** (08-756 95 57): Er sida Lunchcatering visar fortfarande menyn för 12-18 maj.
- **Gotti** (073-642 60 62 (sidan), 08-756 31 25 (Google-kortet)): Knapparna Dagens meny och Om oss på er hemsida gör ingenting när man klickar.
- **P2 Kök** (08-755 29 34): På er cateringsida går det inte att beställa, formuläret säger att det är under underhåll.
- **La Choupette** (070-969 84 00): Er hemsida har två olika tider för fredagslunchen, 11-14 på ett ställe och 11-15 på ett annat.
- **La Piazza** (08-755 07 70): Knappen Lunch meny på er hemsida skickar gästen till Facebooks inloggning.
- **Wester och Wester (Trimbles matsal)** (076-081 51 97): Era cateringpriser står utan moms, fast ni vänder er till privatpersoner också.
- **Surgubbens Hantverksbageri** (inget nummer hittat): De flesta av era bröd visar Boka men går inte att boka när man klickar.
- **Östergårds** (08-755 24 40): Er startsida visar fortfarande höstkampanjen för oktober och november.

## Bevis per fix (URL och text)

### jaktvillan-taby
- https://www.jaktvillan.se/lunchcatering/ : 'MÅNDAG 12 MAJ' till 'SÖNDAG 18 MAJ', 'Bond omelette Gäller 12-18 maj' (screenshot).
- https://www.jaktvillan.se/veckans-lunch/ : rubriken 'Veckans Lunch', ingen rätt, bara 'Vi tar emot Catering alla tider på Dygnet Öppet Hela Året'. Filknappen https://pdf.gastrogate.com/pdf-lunch/jaktvillan ger PDF 'Vecka 53, Lunch 150 kr, Serveras vardagar 10:00 - 14:00' utan rätter.
- https://www.jaktvillan.se/helgmeny/ : bara rubriken 'Helgmeny' och en filknapp (screenshot).
- https://www.jaktvillan.se/student-erbjudande/ : skickar vidare till student-2026-2.pdf, en bild utan läsbar text (rättat av Claude).

### gotti-taby
- https://gotti.se/ : 'DAGENS MENY' och 'OM OSS' har href='#'. Klick i Chromium (bredd 1280): samma adress, samma text, ingen rullning. På bredd 390 syns knapparna inte.
- Samma sida: ikonlänkarna för Facebook, Instagram, LinkedIn och Twitter/X har href='#'.
- Sidan: '073-642 60 62'. Google Maps-kortet 'Gotti, Hantverkarvägen 1': +46 8 756 31 25.
- Veckans meny: 'Bouef bourguignon med morötter och doft avv rödvin', 'Schweizer schnitzel fylld med ost och skicka'.

### p2-kok-danderyd
- https://xn--p2kk-7qa.se/catering/ : 'Gör en beställning genom att fylla i formuläret nedan...' följt av 'This form is currently undergoing maintenance. Please try again later.' (screenshot).
- https://xn--p2kk-7qa.se/ : 'kontakta gärna oss via mail eller telefon', inget nummer och ingen e-post i sidans text.
- https://xn--p2kk-7qa.se/kontakta-oss/ : 'Öppettider: Mån-Fre: 09.00 - 14.00', '08 - 755 29 34', 'P2kok@hotmail.com'.
- https://xn--p2kk-7qa.se/veckans-meny/ : 'Vecka 52', 145 kr.

### la-choupette-danderyd
- https://www.lachoupette.se/lunch : 'Lunch v. 2' (screenshot).
- Samma sida: rubriken 'FREDAG' två gånger. Först 'Kalv tri tip' 185:- och 'Bouillabaisse' 185:-, sedan 'Fisk- och skaldjursgryta' 175:- och 'Kalv tri tip' 180:-.
- Lunch-sidan och startsidan överst: 'helgfri vardag 11.00-14.00'. Startsidans frågor: 'mån-tors 11.00 - 14.00 samt fredagar 11.00 - 15.00'.
- https://www.lachoupette.se/catering : 'SOMMARENS LÄCKERHETER', 'SOMMARBUFFE - perfekt för stundent-/sommarfesten'.

### la-piazza-djursholm
- https://lapiazzadjursholm.se/ : knappen 'LUNCH MENY' har href https://www.facebook.com/LaPiazzaDjursholm/?locale=sv_SE. Klick (bredd 1280 och 390) hamnade på facebook.com/login.
- Samma sida, kontaktblocket: 'SEMESTER STÄNGT 20 JULI- 2 AGUSTI' och 'ÖPPNAR IGEN 3 AUGUSTI'. Överst: '20+ ÅRS ERFARNHET'.
- https://lapiazzadjursholm.se/meny/ : 'Skinka, mozzarella, champinjoner, basilika test', 'MARGHERITA DE LUX', 'frittered grönkäl'.

### wester-och-wester-danderyd
- https://westerochwester.se/frukost_catering/ : 'Priser är ex 12% moms.'
- https://westerochwester.se/catering/ : 'Observera att priserna inte inkluderar 12% moms.' och 'För privatpersoner erbjuder vi festcatering'.
- https://westerochwester.se/hitta-oss/ : texten 'Kom förbi och njut...', karta, mejl och telefon, ingen gatuadress.
- https://westerochwester.se/om_oss/ : 'Vi skiljer oss inte bra åt i vår matlagning utan också på sättet vi bemöter våra kunder'.

### surgubbens-bageri-vallentuna
- https://surgubbensbageri.se/sortiment/ : alla bröd har knappen 'BOKA'.
- Produktsidorna: 'Inte bokningsbart' på t.ex. https://surgubbensbageri.se/produkt/kanelbulle/ , /dinkel/ , /moore/ . Alla 18 öppnade: bara baguette, fralla, fröfralla, ölandslevain och surdegsrost går att lägga i varukorgen.
- https://surgubbensbageri.se/ : 'På gång i bageriet / Julmarknad lördag 28 november' och 'Bageriet ligger straxt utanför Brottby'.
- https://surgubbensbageri.se/produkt/fralla/ : 'Fralla bakat på Ölandsvete'.

### ostergards-danderyd
- https://www.ostergards.se/ : 'HÖSTKAMPANJ CURLING & MIDDAG 995 kr/person ex. moms · oktober - november'. https://www.ostergards.se/restaurang/curling-middag : 'Menyn gäller okt - nov 2026'.
- Sidtiteln på https://www.ostergards.se/fest-och-brollop och /fest-och-brollop/mottagning : 'Julbord Danderyd 2026 | Östergårds – boka lunch, kväll & julfest'.
- https://www.ostergards.se/restaurang/middag : '531 kr ex moms/kuvert'.
- https://www.ostergards.se/restaurang/lunch : 'Vi öppnar igen den 11 januari', inget pris och inga rätter.

## Strukna, med orsak
- Gästis Kök & Bar (Vallentuna): nattklubb fredag och lördag.
- Brasserie Greta (Djursholm): restaurang med bar, sent öppet, ingen e-post på sidan.
- Lunara (Stocksund): restaurang och bar, sidan uppdaterad och utan tydligt fel.
- Stigen av Knut (Täby): två enheter (Täby och Västerås).
- Lilla Slottskrogen (Täby): del av hotellet Näsby Slott.
- Bagheeras (Enebyberg): flera enheter.
- PLOQ, Marrakech, Grekiska, Melanders, Kardemumma, Vallentuna Stenugnsbageri, Triften: kedja eller flera enheter.
- Arninge Boden: foodtruck, ingen e-post på sidan.
- Beekind Café (Danderyd): bara formulär, ingen e-post på sidan.
- Mulligans (Djursholms GK): stängt december och januari, inget tydligt fel utöver det.
- Djursholmsgrillen: inget tydligt fel.
- Lilla Valentina: pizzeria, ingen e-post på sidan.
- Le Petit Chalet (Brottby): bokad middagsupplevelse, inte lunch.
- Cosmo Coffee: rosteri och fikabil, hämtning i Åkersberga.
- Täby folkdansgille, Café Täby OK, Karby Gård: förening eller kulturcentrum (Karby Gårds kafé drivs av Triften).
- Luncherian Täby, Bistro Kevinge: sidan gick inte att nå härifrån (502), DNS finns, alltså inte bedömd.
- Vallentuna Golfrestaurang: sidan bakom robotskydd (403). Kristorante: bara sida hos restaurang24, gick inte att nå.
- Café Valkyria, Träffpunkten, Valleli, Rookie Café, MFD, Starfish & coffee, Ljuvliga Bakverk: ingen egen hemsida hittad (Valkyria bara Facebook).
- Chaplin: hemsidan på Google går till kvartersmenyn.se.
