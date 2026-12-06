# Erbjudande: Gratis julfix (december 2026)

**Löfte:** Vi fixar er Google-profil inför jul, gratis. Gillar ni resultatet fortsätter vi med **Synas för 1 495 kr/mån exkl. moms**, utan bindningstid. Annars har ni fått det gratis.

**Begränsning (ärlig):** fem platser före 20 december, för att Charlie hinner göra fem ordentligt före jul.

## Det ingår
1. Jul- och nyårstider i Google-profilen (särskilda öppettider 23 dec–6 jan).
2. Ett julinlägg i Google-profilen om det de vill sälja (julbord, lussebullar, presentkort, catering).
3. Högst tio bilder som kunden skickar (mat, lokal, personal).
4. Svar på de senaste recensionerna (upp till tio), i kundens ton.
5. Kunden godkänner allt innan det publiceras.

## Det ingår inte
Ändringar på hemsidan, annonser, Instagram och Facebook. (Det kan ingå i Synas/Växa efteråt.)

## Så går det till (cirka 2 timmar per ställe)
1. **Ja via mejl/telefon** → skicka bekräftelse (mall nedan).
2. **Åtkomst:** kunden går till sin Google-profil → *Profilinställningar → Personer och åtkomst → Lägg till* → `fullthus.se@gmail.com` som **Ansvarig (Manager)**. Aldrig lösenord.
3. **Underlag:** kunden svarar på 4 frågor: jul- och nyårstider, vad de vill sälja i jul, 5–10 bilder, ton (du/ni, emoji eller inte).
4. **Claude skriver** julinlägg och recensionssvar (`/byra manad <kund>`), Charlie skickar dem för godkännande.
5. **Charlie publicerar** inom 2 vardagar efter godkännande.
6. **Efter 14 dagar:** skärmdump av Google-statistiken (visningar, samtal, vägbeskrivningar) och fråga: "Vill ni att vi fortsätter för 1 495 kr/mån?"
7. **Ja** → `node byra/stripe/ny-kund.mjs --namn ... --epost ... --paket synas --live`. **Nej** → tacka, be om ett omdöme.

## Bekräftelsemejl (när någon tackar ja)
> Hej!
>
> Vad roligt, då har ni en av platserna. Två saker behöver jag från er:
>
> 1. Bjud in fullthus.se@gmail.com som ansvarig i er Google-profil (Profilinställningar → Personer och åtkomst → Lägg till). Då behöver jag aldrig ert lösenord.
> 2. Svara på fyra korta frågor: Vilka tider har ni öppet 23 december till 6 januari? Vad vill ni sälja mest i jul? Kan ni skicka 5–10 bilder? Säger ni du eller ni till gästerna?
>
> Inget publiceras innan ni har sagt ja. Jag hör av mig med förslaget inom två dagar.
>
> Vänliga hälsningar
> Charlie Nordström
> Fullt Hus · fullthusbyra.se
