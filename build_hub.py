# -*- coding: utf-8 -*-
"""Genera el hub de VolpSound: 5 páginas x 16 idiomas + sitemap, robots y 404.

Uso:  python build_hub.py
Cambia BASE_URL si el repositorio se llama distinto.
"""
import os
import json
import html
import datetime

from i18n import T

BASE_URL = "https://volpcsinfo.github.io/volpsound-hub"   # <- nombre del repo
MAIN_URL = "https://volpcsinfo.github.io/VolpSoundM"      # sitio multilingüe principal
TOOLS_URL = "https://volpcsinfo.github.io/utilsvolpsound/"
IMG = "volpsound.jpg"
TODAY = datetime.date.today().isoformat()

LANGS = [
    ("en", "🇺🇸 English"), ("es", "🇪🇸 Español"), ("de", "🇩🇪 Deutsch"), ("fr", "🇫🇷 Français"),
    ("it", "🇮🇹 Italiano"), ("pt", "🇧🇷 Português"), ("ja", "🇯🇵 日本語"), ("ko", "🇰🇷 한국어"),
    ("ar", "🇸🇦 العربية"), ("tr", "🇹🇷 Türkçe"), ("ru", "🇷🇺 Русский"), ("nl", "🇳🇱 Nederlands"),
    ("el", "🇬🇷 Ελληνικά"), ("hi", "🇮🇳 हिन्दी"), ("zh", "🇨🇳 简体中文"), ("sv", "🇸🇪 Svenska"),
]
OTHER_LANGS = [c for c, _ in LANGS if c != "en"]

YT = "https://youtube.com/@volpsound?sub_confirmation=1"
PLAY = "https://play.google.com/store/apps/details?id=com.volpcs.volptasksapp"
GUMROAD = "https://volpsound.gumroad.com"
APPLE = "https://music.apple.com/artist/volpsound/1885946987"
SPOTIFY = "https://open.spotify.com/artist/13FTmj2I6k1Cp0mE8f2nvO"

PRODUCTS = [
    ("Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)", "$16 USD", "https://volpsound.gumroad.com/l/oxpgry", "🎚️"),
    ("High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)", "$12 USD", "https://volpsound.gumroad.com/l/flkeeh", "🔔"),
    ("VolpSound: Baby Sleep & Soothing Ambience Pack (WAV)", "$12 USD", "https://volpsound.gumroad.com/l/qvncnp", "🧸"),
    ("VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)", "$16 USD", "https://volpsound.gumroad.com/l/mlkgtv", "🎬"),
    ("Clinical Notched Sound Therapy Bundle for Tinnitus Relief", "$19 USD", "https://volpsound.gumroad.com/l/bdhtq", "🩺"),
    ("VolpSound: Ultimate Ambient, Sleep & Color Noise Pack", "$12 USD", "https://volpsound.gumroad.com/l/wnuwyt", "🌙"),
]

# slug "" = home. brand = etiqueta corta de tarjeta; ext = destino externo principal.
PAGES = {
    "home":        {"slug": "",            "icon": "🎧", "brand": "VolpSound",   "ext": None},
    "gumroad":     {"slug": "gumroad",     "icon": "🛍️", "brand": "Gumroad",     "ext": GUMROAD},
    "app":         {"slug": "app",         "icon": "🎛️", "brand": "Google Play", "ext": PLAY},
    "apple-music": {"slug": "apple-music", "icon": "🎵", "brand": "Apple Music", "ext": APPLE},
    "youtube":     {"slug": "youtube",     "icon": "📺", "brand": "YouTube",     "ext": YT},
}
DEST = ["gumroad", "app", "apple-music", "youtube"]
E = html.escape


# ---------- rutas ----------
def path_of(lang, key):
    """Ruta relativa a la raíz del sitio, p. ej. 'es/gumroad/'."""
    p = "" if lang == "en" else f"{lang}/"
    slug = PAGES[key]["slug"]
    return p + (f"{slug}/" if slug else "")


def url_of(lang, key):
    return f"{BASE_URL}/{path_of(lang, key)}"


def prefix_of(lang, key):
    depth = (0 if lang == "en" else 1) + (0 if PAGES[key]["slug"] == "" else 1)
    return "../" * depth if depth else "./"


def rel(lang_from, key_from, lang_to, key_to):
    pre = prefix_of(lang_from, key_from)
    target = path_of(lang_to, key_to)
    return (pre + target) if target else pre


def main_link(lang, key):
    sub = "" if lang == "en" else f"{lang}/"
    return f"{MAIN_URL}/{sub}?utm_source=hub&utm_medium=landing&utm_campaign={key}"


# ---------- fragmentos ----------
def card(href, icon, title, tag, desc, featured=False, external=True):
    tgt = ' target="_blank" rel="noopener noreferrer"' if external else ""
    feat = " featured" if featured else ""
    return f"""                <a class="link-card{feat}" href="{E(href)}"{tgt}>
                    <div class="card-icon">{icon}</div>
                    <div class="card-content">
                        <div class="card-header">
                            <span class="card-title">{E(title)}</span>
                            <span class="card-tag">{E(tag)}</span>
                        </div>
                        <p class="card-desc">{E(desc)}</p>
                    </div>
                </a>"""


def simple_card(href, icon, title, tag, external=True):
    tgt = ' target="_blank" rel="noopener noreferrer"' if external else ""
    return f"""                <a class="link-card" href="{E(href)}"{tgt}>
                    <div class="card-icon">{icon}</div>
                    <div class="card-content">
                        <div class="card-header">
                            <span class="card-title">{E(title)}</span>
                            <span class="card-tag">{E(tag)}</span>
                        </div>
                    </div>
                </a>"""


def jsonld(lang, key):
    t = T[lang][key]
    title, desc, h1 = t[0], t[1], t[2]
    url = url_of(lang, key)
    org = {
        "@type": "Organization", "@id": f"{BASE_URL}/#org", "name": "VolpSound",
        "url": f"{MAIN_URL}/", "logo": f"{BASE_URL}/{IMG}",
        "sameAs": [YT, GUMROAD, APPLE, SPOTIFY, PLAY, MAIN_URL + "/", TOOLS_URL],
    }
    crumbs = [{"@type": "ListItem", "position": 1, "name": "VolpSound Hub", "item": url_of(lang, "home")}]
    if key != "home":
        crumbs.append({"@type": "ListItem", "position": 2, "name": h1, "item": url})
    page = {
        "@type": "WebPage", "@id": f"{url}#page", "url": url, "name": title, "description": desc,
        "inLanguage": lang, "isPartOf": {"@type": "WebSite", "name": "VolpSound Hub", "url": f"{BASE_URL}/"},
        "about": {"@id": f"{BASE_URL}/#org"},
        "primaryImageOfPage": f"{BASE_URL}/{IMG}",
    }
    graph = [org, page, {"@type": "BreadcrumbList", "itemListElement": crumbs}]
    if key == "gumroad":
        graph.append({
            "@type": "ItemList", "name": h1,
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "item": {
                    "@type": "Product", "name": n, "url": u, "brand": {"@id": f"{BASE_URL}/#org"},
                    "offers": {"@type": "Offer", "price": p.split()[0].lstrip("$"), "priceCurrency": "USD", "url": u},
                }} for i, (n, p, u, _) in enumerate(PRODUCTS)],
        })
    elif key == "app":
        graph.append({
            "@type": "SoftwareApplication", "name": "VolpSound Audio Generator", "operatingSystem": "Android",
            "applicationCategory": "MultimediaApplication", "url": PLAY, "description": desc,
            "publisher": {"@id": f"{BASE_URL}/#org"},
        })
    elif key == "apple-music":
        graph.append({"@type": "MusicGroup", "name": "VolpSound", "url": APPLE, "sameAs": [APPLE, SPOTIFY, YT]})
    elif key == "youtube":
        graph.append({"@type": "MusicGroup", "name": "VolpSound", "url": YT, "sameAs": [YT, APPLE, SPOTIFY]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def auto_lang_script(key):
    slug = PAGES[key]["slug"]
    suffix = f"{slug}/" if slug else ""
    pre = prefix_of("en", key)
    return f"""<script>
    (function () {{
        try {{
            var supported = {json.dumps(OTHER_LANGS)};
            if (/bot|crawl|spider|slurp|lighthouse|facebookexternalhit|preview/i.test(navigator.userAgent)) return;
            var target = null, saved = null;
            try {{ saved = localStorage.getItem("volpsound_lang"); }} catch (e) {{}}
            if (saved) {{
                if (saved === "en" || supported.indexOf(saved) === -1) return;
                target = saved;
            }} else {{
                var prefs = (navigator.languages && navigator.languages.length) ? navigator.languages : [navigator.language || "en"];
                for (var i = 0; i < prefs.length; i++) {{
                    var code = String(prefs[i]).toLowerCase().split("-")[0];
                    if (code === "en") return;
                    if (supported.indexOf(code) !== -1) {{ target = code; break; }}
                }}
            }}
            if (target) window.location.replace({json.dumps(pre)} + target + "/" + {json.dumps(suffix)} + window.location.search + window.location.hash);
        }} catch (e) {{}}
    }})();
    </script>
    """


def render(lang, key):
    t = T[lang][key]
    c = T[lang]["c"]
    title, desc, h1, intro, cta = t
    tagline, hub_btn, more_h, also_h, explore_h, lang_label = c
    pre = prefix_of(lang, key)
    url = url_of(lang, key)
    rtl = ' dir="rtl"' if lang == "ar" else ""
    info = PAGES[key]
    img_abs = f"{BASE_URL}/{IMG}"

    hreflangs = "\n".join(
        f'    <link rel="alternate" hreflang="{l}" href="{url_of(l, key)}">' for l, _ in LANGS)
    hreflangs += f'\n    <link rel="alternate" hreflang="x-default" href="{url_of("en", key)}">'

    options = "\n".join(
        f'                <option value="{rel(lang, key, l, key)}" data-lang="{l}"{" selected" if l == lang else ""}>{lbl}</option>'
        for l, lbl in LANGS)
    pills = " ".join(
        f'<a href="{rel(lang, key, l, key)}" hreflang="{l}" class="lang-pill{" active" if l == lang else ""}">{lbl}</a>'
        for l, lbl in LANGS)

    # --- cuerpo según página ---
    body = []
    if key == "home":
        cards = [card(rel(lang, key, lang, k), PAGES[k]["icon"], T[lang][k][2], PAGES[k]["brand"], T[lang][k][1],
                      featured=True, external=False) for k in DEST]
        body.append(f"""        <section class="category-section">
            <h2 class="category-title">{E(explore_h)}</h2>
            <div class="cards-grid">
{chr(10).join(cards)}
            </div>
        </section>""")
        cta_row = f"""            <div class="cta-row">
                <a class="cta-btn primary" href="{E(main_link(lang, key))}" target="_blank" rel="noopener">🎧 {E(cta)}</a>
            </div>"""
    else:
        cta_row = f"""            <div class="cta-row">
                <a class="cta-btn primary" href="{E(info['ext'])}" target="_blank" rel="noopener noreferrer">{info['icon']} {E(cta)}</a>
                <a class="cta-btn secondary" href="{E(main_link(lang, key))}" target="_blank" rel="noopener">🎧 {E(hub_btn)}</a>
            </div>"""
        if key == "gumroad":
            items = [simple_card(u, ic, n, p) for n, p, u, ic in PRODUCTS]
            body.append(f"""        <section class="category-section">
            <h2 class="category-title">🛒 Gumroad</h2>
            <div class="cards-grid">
{chr(10).join(items)}
            </div>
        </section>""")
        if key == "apple-music":
            items = [simple_card(SPOTIFY, "🟢", "VolpSound on Spotify", "Spotify"),
                     simple_card(YT, "📺", "VolpSound on YouTube", "YouTube")]
            body.append(f"""        <section class="category-section">
            <h2 class="category-title">{E(also_h)}</h2>
            <div class="cards-grid">
{chr(10).join(items)}
            </div>
        </section>""")
        others = [k for k in DEST if k != key]
        items = [card(rel(lang, key, lang, k), PAGES[k]["icon"], T[lang][k][2], PAGES[k]["brand"], T[lang][k][1],
                      external=False) for k in others]
        body.append(f"""        <section class="category-section">
            <h2 class="category-title">{E(more_h)}</h2>
            <div class="cards-grid">
{chr(10).join(items)}
            </div>
        </section>""")

    auto = auto_lang_script(key) if lang == "en" else ""
    home_rel = rel(lang, key, lang, "home")
    crumb = "" if key == "home" else f'<nav class="crumb" aria-label="breadcrumb"><a href="{home_rel}">VolpSound Hub</a> › <span>{E(h1)}</span></nav>'

    return f"""<!DOCTYPE html>
<html lang="{lang}"{rtl}>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{E(title)}</title>
    <meta name="description" content="{E(desc)}">
    <meta name="robots" content="index, follow, max-image-preview:large">
    <link rel="canonical" href="{url}">
{hreflangs}
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="VolpSound">
    <meta property="og:title" content="{E(title)}">
    <meta property="og:description" content="{E(desc)}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{img_abs}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{E(title)}">
    <meta name="twitter:description" content="{E(desc)}">
    <meta name="twitter:image" content="{img_abs}">
    <link rel="icon" type="image/jpeg" href="{pre}{IMG}">
    <link rel="apple-touch-icon" href="{pre}{IMG}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    {auto}<link rel="stylesheet" href="{pre}style.css">
    <script type="application/ld+json">
{jsonld(lang, key)}
    </script>
</head>
<body>
    <div class="background-glow"></div>
    <main class="container">
        <div class="lang-bar">
            <select id="language-selector" aria-label="{E(lang_label)}">
{options}
            </select>
        </div>

        <header class="profile-header">
            <div class="avatar-ring">
                <img src="{pre}{IMG}" alt="VolpSound" width="82" height="82" style="width:100%; height:100%; border-radius:50%; object-fit:cover;">
            </div>
            {crumb}
            <div class="title-wrapper">
                <h1>{E(h1)}</h1>
            </div>
            <p class="tagline">{E(tagline)}</p>
            <p class="bio">{E(intro)}</p>
{cta_row}
        </header>

{chr(10).join(body)}

        <footer class="social-footer">
            <div class="social-links">
                <a class="social-btn" href="{E(main_link(lang, key))}" target="_blank" rel="noopener">VolpSound</a>
                <a class="social-btn" href="{YT}" target="_blank" rel="noopener noreferrer">YouTube</a>
                <a class="social-btn" href="{GUMROAD}" target="_blank" rel="noopener noreferrer">Gumroad</a>
                <a class="social-btn" href="{PLAY}" target="_blank" rel="noopener noreferrer">Google Play</a>
                <a class="social-btn" href="{APPLE}" target="_blank" rel="noopener noreferrer">Apple Music</a>
                <a class="social-btn" href="{SPOTIFY}" target="_blank" rel="noopener noreferrer">Spotify</a>
            </div>
            <nav class="lang-footer-nav" aria-label="{E(lang_label)}">
                {pills}
            </nav>
            <p class="copyright">© 2026 VolpSound Audio</p>
        </footer>
    </main>
    <script src="{pre}links.js"></script>
</body>
</html>
"""


def sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for key in PAGES:
        alts = "\n".join(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{url_of(l, key)}"/>' for l, _ in LANGS)
        alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{url_of("en", key)}"/>'
        for l, _ in LANGS:
            pr = "1.0" if key == "home" else "0.8"
            out.append(f"  <url>\n    <loc>{url_of(l, key)}</loc>\n    <lastmod>{TODAY}</lastmod>\n"
                       f"    <priority>{pr}</priority>\n{alts}\n  </url>")
    out.append("</urlset>\n")
    return "\n".join(out)


NOT_FOUND = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>404 | VolpSound Hub</title>
    <meta name="robots" content="noindex">
    <link rel="stylesheet" href="/{BASE_URL.rstrip('/').split('/')[-1]}/style.css">
</head>
<body>
    <main class="container" style="text-align:center; padding-top:4rem;">
        <h1>404</h1>
        <p class="bio">Page not found.</p>
        <div class="cta-row"><a class="cta-btn primary" href="/{BASE_URL.rstrip('/').split('/')[-1]}/">VolpSound Hub</a></div>
    </main>
</body>
</html>
"""

if __name__ == "__main__":
    n = 0
    for key in PAGES:
        for lang, _ in LANGS:
            p = path_of(lang, key)
            if p:
                os.makedirs(p, exist_ok=True)
            with open(os.path.join(p, "index.html") if p else "index.html", "w", encoding="utf-8") as f:
                f.write(render(lang, key))
            n += 1
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sitemap())
    with open("robots.txt", "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n")
    with open("404.html", "w", encoding="utf-8") as f:
        f.write(NOT_FOUND)
    open(".nojekyll", "w").close()
    print(f"Generadas {n} páginas, sitemap.xml, robots.txt y 404.html")
