import sys, json, html as H
from pathlib import Path
src = Path('/home/user/Full-controll/byra/granskningar/pdf/boulangerie.html').read_text()
head = src.split('<body>')[0]
def esc(s): return H.escape(s, quote=False)
def build(d):
    h = head.replace('Granskning – Boulangerie Vaxholm', 'Granskning – ' + d['namn'])
    strengths = ''.join(f'<div class="strength"><span><b>{esc(a)}</b> {esc(b)}</span></div>' for a,b in d['styrkor'])
    fixes = ''.join(f'<div class="fix"><span class="n">{i+1}</span><div><h3>{esc(t)}</h3><p>{esc(p)}</p></div><span class="tag{" free" if fr else ""}">{esc(tag)}</span></div>' for i,(t,p,tag,fr) in enumerate(d['fixar']))
    tl = ''.join(f'<div class="tl"><span class="d">{esc(a)}</span><h3>{esc(b)}</h3><p>{esc(c)}</p></div>' for a,b,c in d['tidslinje'])
    brand = '<div class="brand"><span class="dots"><i></i><i></i><i></i></span>Fullt Hus</div>'
    body = f'''<body>
<section class="page cover">{brand}
  <div class="cover-main"><p class="eyebrow">Gratis granskning · {esc(d.get('datum','23 november 2026'))}</p><h1>{esc(d['rubrik'])}</h1><p class="lead">{esc(d['ingress'])}</p></div>
  <div class="facts"><div class="fact"><b>5</b><span>konkreta förbättringar</span></div><div class="fact"><b>{d['gratis']} av 5</b><span>gratis och klara på under 30 minuter</span></div><div class="fact"><b>4</b><span>tillfällen fram till påsk</span></div></div>
  <div class="tables" aria-hidden="true"><i></i><i></i><i class="e"></i><i></i><i></i><i></i><i></i><i></i><i class="e"></i><i></i><i></i><i></i></div>
  <div class="foot"><span>{esc(d['namn'])} · {esc(d['adress'])}</span><span>fullthusbyra.se · fullthus.se@gmail.com</span></div>
</section>
<section class="page">{brand}
  <div style="display:grid;gap:2.5mm"><p class="eyebrow">Det här fungerar redan</p><h2>{esc(d['styrkerubrik'])}</h2></div>
  <div class="strengths">{strengths}</div>
  <div style="display:grid;gap:2.5mm;margin-top:1mm"><p class="eyebrow">Fem saker ni kan fixa</p><h2>Sorterade efter vad som ger mest för minst jobb.</h2></div>
  <div class="fixes">{fixes}</div>
  <p class="note">Granskningen bygger på offentlig information som vi kontrollerade den {esc(d.get('datum','23 november 2026'))}. Vi har inte haft tillgång till er Google-profil eller era konton, så vissa detaljer kan ha ändrats.</p>
  <div class="foot"><span>Granskning · {esc(d['namn'])}</span><span>2 / 3</span></div>
</section>
<section class="page">{brand}
  <div style="display:grid;gap:2.5mm"><p class="eyebrow">Säsongen framåt</p><h2>{esc(d['tidsrubrik'])}</h2></div>
  <div class="timeline">{tl}</div>
  <div style="display:grid;gap:2.5mm;margin-top:1mm"><p class="eyebrow">Så kan Fullt Hus hjälpa er</p><h2>Ni lagar maten. Vi ser till att folk vet om det.</h2></div>
  <div class="help">
    <div><h3>Google-profilen varje vecka</h3><p>Inlägg om veckans lunch och säsongens erbjudanden, nya bilder och rätt öppettider. Vi svarar på alla recensioner i er ton.</p></div>
    <div><h3>Instagram och Facebook</h3><p>Färdiga inlägg och korta videor som personalen kan filma med mobilen på tio minuter. Vi skriver manus och texter.</p></div>
    <div><h3>Kampanjer inför topparna</h3><p>Jul, nyår, semlor och påsk planeras i god tid, med nyhetsbrev till era stamgäster.</p></div>
    <div><h3>Ni godkänner allt</h3><p>Ingenting publiceras utan ert ja. Ni får en kort rapport varje månad. Vi behöver aldrig era lösenord.</p></div>
  </div>
  <div class="ticket"><div style="display:grid;gap:2mm;align-content:start"><span class="eyebrow">Förslag för {esc(d['kort'])}</span><h3>Paket Växa</h3><p class="price">1 498 kr<s>2 995 kr</s></p><span class="muted">per månad exkl. moms, de första 3 månaderna som pilotkund. Ingen bindningstid.</span></div>
    <ul><li>Google-profil: inlägg varje vecka, bilder och svar på recensioner</li><li>12 inlägg på Instagram och Facebook per månad</li><li>4 manus för korta videor</li><li>Nyhetsbrev en gång i månaden</li><li>Säsongskampanj: jul, semlor eller påsk</li><li>Månadsrapport</li></ul></div>
  <div style="display:grid;gap:2.5mm"><p class="eyebrow">Kom igång</p><div class="steps">
    <div><h3>Ett kort samtal</h3><p>Femton minuter i telefon om vad ni vill sälja mer av och vilka dagar som är lugna.</p></div>
    <div><h3>Ett formulär</h3><p>Tio minuter om er meny, era gäster och er ton. Ni bjuder in oss som partner.</p></div>
    <div><h3>Första leveransen</h3><p>Inom en vecka får ni en plan för säsongen och de första inläggen att godkänna.</p></div></div></div>
  <div class="contact"><div><b>{esc(d['cta'])}</b><span>Svara på mejlet eller hör av er, så bokar vi ett kort samtal.</span></div><span class="mail">076-702 44 91<br>fullthusbyra.se<br>fullthus.se@gmail.com</span></div>
  <div class="foot"><span>Fullt Hus · marknadsföring för kaféer och restauranger</span><span>3 / 3</span></div>
</section></body></html>'''
    return h + '<body>' + body.split('<body>',1)[1] if False else h + body
d = json.load(open(sys.argv[1]))
Path(sys.argv[2]).write_text(build(d))
