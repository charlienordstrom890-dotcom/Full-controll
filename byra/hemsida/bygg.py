"""Bygger den publicerbara hemsidan från index.html (som också är förhandsvisningen på claude.ai).

Kör:  python3 byra/hemsida/bygg.py
Resultat: byra/hemsida/publicera/index.html (det som GitHub Pages lägger ut).
"""
from pathlib import Path

HERE = Path(__file__).parent
KONTAKT_EPOST = "fullthus.se@gmail.com"   # ändra här om adressen blir en annan
WEBBADRESS = "https://fullthusbyra.se/"
FORMULAR_URL = "https://tally.so/r/jeB8OJ"  # Tally-länk (bäddas in) eller Formspree-endpoint; tomt = öppna e-post med förifylld text

src = (HERE / "index.html").read_text(encoding="utf-8")

head = f"""<!doctype html>
<html lang="sv">
<head>
<meta charset="utf-8">
<!-- Google tag (Google Ads) -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-WHC8LV9R"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="canonical" href="{WEBBADRESS}">
<meta property="og:type" content="website">
<meta property="og:url" content="{WEBBADRESS}">
<meta property="og:site_name" content="Fullt Hus">
<meta property="og:locale" content="sv_SE">
<meta property="og:title" content="Fullt Hus · Vi fyller era bord. Ni lagar maten.">
<meta property="og:description" content="Byrån för Stockholms bagerier och kaféer. Marknadsföring på abonnemang. Google och sociala medier från 1 195 kr i månaden, utan bindningstid.">
<meta property="og:image" content="{WEBBADRESS}delning.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"ProfessionalService","name":"Fullt Hus","description":"Byrån för Stockholms bagerier och kaféer. Marknadsföring på abonnemang: Google-profil, recensioner och sociala medier.","url":"{WEBBADRESS}","image":"{WEBBADRESS}delning.png","telephone":"+46767024491","email":"{KONTAKT_EPOST}","areaServed":{{"@type":"City","name":"Stockholm"}},"founder":{{"@type":"Person","name":"Charlie Nordström"}},"priceRange":"1195–2995 kr/mån","sameAs":["https://share.google/qEhesSbXQq4eIwOu8","https://www.instagram.com/fullthus.se/","https://www.facebook.com/profile.php?id=61597881172169","https://www.tiktok.com/@fullt.hus2"]}}</script>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='12' cy='32' r='9' fill='%23C8322B'/%3E%3Ccircle cx='32' cy='32' r='9' fill='%23C8322B'/%3E%3Ccircle cx='52' cy='32' r='9' fill='%23C8322B'/%3E%3C/svg%3E">
<style>:root{{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}html{{scroll-behavior:smooth}}</style>
"""

# Byt formulärets demo-hantering mot en riktig: skicka till FORMULAR_URL, annars öppna e-post.
old = """    // Koppla här till Tally, Formspree eller liknande när sajten läggs upp på riktigt.
    document.getElementById('thanks-email').textContent = email.value.trim();
    form.hidden = true;
    document.getElementById('thanks').hidden = false;"""
new = f"""    var data = new FormData(form);
    var done = function () {{
      document.getElementById('thanks-email').textContent = email.value.trim();
      form.hidden = true;
      document.getElementById('thanks').hidden = false;
    }};
    var endpoint = {FORMULAR_URL!r};
    if (endpoint) {{
      fetch(endpoint, {{ method: 'POST', body: data, headers: {{ 'Accept': 'application/json' }} }})
        .then(function (r) {{ if (!r.ok) throw new Error(); done(); }})
        .catch(function () {{ msg.textContent = 'Det gick inte att skicka. Mejla oss på {KONTAKT_EPOST} i stället.'; }});
    }} else {{
      var body = 'Hej! Jag vill ha en gratis granskning.%0D%0A%0D%0A';
      data.forEach(function (v, k) {{ body += encodeURIComponent(k + ': ' + v) + '%0D%0A'; }});
      window.location.href = 'mailto:{KONTAKT_EPOST}?subject=' + encodeURIComponent('Gratis granskning: ' + data.get('namn')) + '&body=' + body;
      msg.textContent = 'Ditt mejlprogram öppnas. Fungerar det inte, mejla oss på {KONTAKT_EPOST}.';
    }}"""
assert old in src, "formulärkoden har ändrats — uppdatera bygg.py"
src = src.replace(old, new)
src = src.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "")

# Tally: byt hemsidans eget formulär mot det inbäddade Tally-formuläret.
# Tally skickar besökaren till /tack/ efter inskick (inställt i Tally), där Google Ads räknar konverteringen.
if "tally.so/r/" in FORMULAR_URL:
    import re
    tally_id = FORMULAR_URL.rstrip("/").split("/")[-1]
    embed = ('<div class="card-form" style="background:#fff;color:#1d1d1f;border:1px solid #e5e2dc;border-radius:18px;padding:20px 16px;min-width:0;color-scheme:light">\n'
             '          <iframe data-tally-src="https://tally.so/embed/' + tally_id + '?alignLeft=1&hideTitle=1&transparentBackground=1&dynamicHeight=1" '
             'loading="lazy" width="100%" height="620" frameborder="0" marginheight="0" marginwidth="0" title="Gratis granskning av ert ställe"></iframe>\n'
             '          <noscript><a class="btn btn-primary" href="' + FORMULAR_URL + '">Öppna formuläret</a></noscript>\n'
             '          <p class="form-fine" style="color:#5a5a5a">Vi använder uppgifterna bara för att skicka granskningen och höra av oss en gång. Fungerar inte formuläret? <a href="' + FORMULAR_URL + '">Öppna det här</a>.</p>\n'
             '        </div>\n'
             '        <script>var d=document,w="https://tally.so/widgets/embed.js",v=function(){"undefined"!=typeof Tally?Tally.loadEmbeds():d.querySelectorAll("iframe[data-tally-src]:not([src])").forEach(function(e){e.src=e.dataset.tallySrc})};if("undefined"!=typeof Tally)v();else if(d.querySelector(\'script[src="\'+w+\'"]\')==null){var s=d.createElement("script");s.src=w,s.onload=v,s.onerror=v,d.body.appendChild(s)}window.addEventListener("message",function(e){if(e.origin!=="https://tally.so")return;var m=e.data;try{if(typeof m==="string")m=JSON.parse(m)}catch(x){return}if(m&&m.event==="Tally.FormSubmitted")window.location.href="/tack/"});</script>')
    src, n = re.subn(r'<form class="card-form" id="audit-form".*?</form>\s*<div class="thanks" id="thanks" hidden>.*?</div>', lambda m: embed, src, count=1, flags=re.S)
    assert n == 1, "hittade inte formuläret i index.html"
    src = src.replace("form.addEventListener('submit'", "if (form) form.addEventListener('submit'", 1)


out = HERE / "publicera" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(head + src + "\n</html>\n", encoding="utf-8")
(out.parent / ".nojekyll").write_text("")
(out.parent / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {WEBBADRESS}sitemap.xml\n")
(out.parent / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{WEBBADRESS}</loc></url></urlset>\n')
print("Byggd:", out)
