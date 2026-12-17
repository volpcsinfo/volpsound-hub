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
    ("VolpSound Free Acoustic Notch & Color Noise Starter Pack (3 Extended WAVs)", "$0+ USD", "https://volpsound.gumroad.com/l/free-sampler", "🆓"),
    ("VolpSound All-Access Bundle: Complete Acoustic Notch & Ambient WAV Library (6 Packs • 68 Tracks)", "$19.99 USD", "https://volpsound.gumroad.com/l/all-access", "🎁"),
    ("VolpSound 1h & 3h Ambient, Rain & Color Noise WAV Pack (5 Long-Form Tracks)", "$9 USD", "https://volpsound.gumroad.com/l/uoymaj", "🌧️"),
    ("VolpSound 4.0–12.0 kHz Extended Acoustic Notch Pack (17 WAV Tracks • 3m30s)", "$10 USD", "https://volpsound.gumroad.com/l/oxpgry", "🎚️"),
    ("VolpSound 11.5 & 12.0 kHz High-Frequency Acoustic Notch Pack (6 WAV Loops • White, Green & Blue Noise)", "$4 USD", "https://volpsound.gumroad.com/l/flkeeh", "🔔"),
    ("VolpSound 3.5-Min Seamless Ambient, Fan, Rain & Color Noise WAV Pack (9 Loops)", "$5 USD", "https://volpsound.gumroad.com/l/mlkgtv", "🌀"),
    ("VolpSound 4–11 kHz Acoustic Notch Loop Pack (19 Seamless 60s WAVs)", "$7 USD", "https://volpsound.gumroad.com/l/bdhtq", "🔁"),
    ("VolpSound Color Noise & Everyday Ambient 60s Loop Pack (12 Seamless WAVs)", "$5 USD", "https://volpsound.gumroad.com/l/wnuwyt", "🌙"),
]

FREE_URL = "https://volpsound.gumroad.com/l/free-sampler"
FREE_LABEL = {'ar': 'حزمة عيّنة WAV مجانية (Gumroad)',
 'de': 'Kostenloses WAV-Starterpaket (Gumroad)',
 'el': 'Δωρεάν πακέτο δείγματος WAV (Gumroad)',
 'en': 'Free WAV sample pack (Gumroad)',
 'es': 'Pack de muestra WAV gratis (Gumroad)',
 'fr': "Pack d'essai WAV gratuit (Gumroad)",
 'hi': 'मुफ़्त WAV सैंपल पैक (Gumroad)',
 'it': 'Pack di prova WAV gratuito (Gumroad)',
 'ja': '無料WAVサンプルパック（Gumroad）',
 'ko': '무료 WAV 샘플 팩 (Gumroad)',
 'nl': 'Gratis WAV-proefpakket (Gumroad)',
 'pt': 'Pack de amostra WAV grátis (Gumroad)',
 'ru': 'Бесплатный WAV-пакет для пробы (Gumroad)',
 'sv': 'Gratis WAV-provpaket (Gumroad)',
 'tr': 'Ücretsiz WAV örnek paketi (Gumroad)',
 'zh': '免费WAV试用包（Gumroad）'}
FREE_DESC = {'ar': 'جرّب الصوت أولًا: 3 مقاطع WAV ممتدة من النوتش الصوتي والضوضاء الملونة. مجاني ($0+) ويعمل دون اتصال.',
 'de': 'Erst testen: 3 lange WAV-Tracks mit akustischem Notch und Farbrauschen. Kostenlos ($0+), funktioniert offline.',
 'el': 'Δοκιμάστε πρώτα τον ήχο: 3 εκτεταμένα κομμάτια WAV με ακουστικό notch και έγχρωμους θορύβους. Δωρεάν ($0+), λειτουργεί εκτός σύνδεσης.',
 'en': 'Try the sound first: 3 extended WAV tracks of acoustic notch and color noise. Free ($0+), works offline.',
 'es': 'Prueba primero el sonido: 3 pistas WAV extendidas de notch acústico y ruido de color. Gratis ($0+), funciona sin conexión.',
 'fr': "Essayez d'abord le son : 3 longues pistes WAV de notch acoustique et de bruit coloré. Gratuit ($0+), utilisable hors ligne.",
 'hi': 'पहले आवाज़ आज़माएँ: एकॉस्टिक नॉच और कलर नॉइज़ के 3 लंबे WAV ट्रैक। मुफ़्त ($0+), ऑफ़लाइन चलता है।',
 'it': 'Prova prima il suono: 3 tracce WAV estese di notch acustico e rumore colorato. Gratis ($0+), funziona offline.',
 'ja': 'まずは音を試せます。アコースティック・ノッチとカラーノイズの長尺WAV 3本。無料（$0+）、オフラインで再生可能。',
 'ko': '먼저 소리를 들어보세요. 어쿠스틱 노치와 컬러 노이즈의 확장 WAV 트랙 3개. 무료($0+), 오프라인 재생 가능.',
 'nl': 'Test eerst het geluid: 3 lange WAV-tracks met akoestische notch en gekleurde ruis. Gratis ($0+), werkt offline.',
 'pt': 'Experimente o som primeiro: 3 faixas WAV estendidas de notch acústico e ruído colorido. Grátis ($0+), funciona offline.',
 'ru': 'Сначала попробуйте звук: 3 расширенных WAV-трека с акустическим нотч-фильтром и цветными шумами. Бесплатно ($0+), работает офлайн.',
 'sv': 'Testa ljudet först: 3 utökade WAV-spår med akustisk notch och färgat brus. Gratis ($0+), fungerar offline.',
 'tr': 'Önce sesi deneyin: akustik notch ve renkli gürültüden oluşan 3 uzun WAV parçası. Ücretsiz ($0+), çevrimdışı çalışır.',
 'zh': '先试听：3条声学陷波与彩色噪音的加长WAV音轨。免费（$0+），可离线播放。'}
DISC = {'ar': 'صوت وظيفي للاسترخاء والتركيز وحجب الأصوات. ليس جهازًا طبيًا ولا يغني عن الرعاية المتخصصة. أبقِ مستوى الصوت منخفضًا.',
 'de': 'Funktionales Audio für Entspannung, Fokus und Klangmaskierung. Kein Medizinprodukt und kein Ersatz für professionelle Betreuung. Lautstärke niedrig halten.',
 'el': 'Λειτουργικός ήχος για χαλάρωση, συγκέντρωση και συγκάλυψη ήχων. Δεν είναι ιατρική συσκευή και δεν αντικαθιστά την επαγγελματική φροντίδα. Κρατήστε χαμηλή την ένταση.',
 'en': 'Functional audio for relaxation, focus and sound masking. Not a medical device; it does not replace professional care. Keep the volume low.',
 'es': 'Audio funcional para relajación, enfoque y enmascaramiento sonoro. No es un dispositivo médico ni sustituye la atención profesional. Mantén el volumen bajo.',
 'fr': "Audio fonctionnel pour la détente, la concentration et le masquage sonore. Ce n'est pas un dispositif médical et ne remplace pas un suivi professionnel. Gardez un volume bas.",
 'hi': 'आराम, फ़ोकस और साउंड मास्किंग के लिए फ़ंक्शनल ऑडियो। यह चिकित्सा उपकरण नहीं है और पेशेवर देखभाल का विकल्प नहीं है। आवाज़ कम रखें।',
 'it': "Audio funzionale per rilassamento, concentrazione e mascheramento sonoro. Non è un dispositivo medico e non sostituisce l'assistenza professionale. Tieni il volume basso.",
 'ja': 'リラックス・集中・サウンドマスキングのための機能性オーディオです。医療機器ではなく、専門的なケアの代わりにはなりません。音量は小さめにしてください。',
 'ko': '휴식, 집중, 사운드 마스킹을 위한 기능성 오디오입니다. 의료기기가 아니며 전문적인 진료를 대체하지 않습니다. 볼륨은 낮게 유지하세요.',
 'nl': 'Functionele audio voor ontspanning, focus en geluidsmaskering. Geen medisch hulpmiddel en geen vervanging voor professionele zorg. Houd het volume laag.',
 'pt': 'Áudio funcional para relaxamento, foco e mascaramento sonoro. Não é um dispositivo médico nem substitui acompanhamento profissional. Mantenha o volume baixo.',
 'ru': 'Функциональное аудио для расслабления, концентрации и звукового маскирования. Это не медицинское устройство и не заменяет профессиональную помощь. Держите громкость низкой.',
 'sv': 'Funktionellt ljud för avslappning, fokus och ljudmaskering. Inte en medicinteknisk produkt och ersätter inte professionell vård. Håll volymen låg.',
 'tr': 'Rahatlama, odaklanma ve ses maskeleme için işlevsel ses. Tıbbi cihaz değildir ve profesyonel bakımın yerini tutmaz. Ses seviyesini düşük tutun.',
 'zh': '用于放松、专注和声音遮蔽的功能性音频。它不是医疗器械，也不能替代专业诊疗。请将音量调低。'}


def gum(url, lang, medium):
    """UTM para todo enlace a Gumroad: campaña = producto_idioma, medio = página del hub."""
    slug = url.rstrip("/").split("/")[-1] if "/l/" in url else "store"
    if "/l/" not in url:
        url = url.rstrip("/") + "/"
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source=hub&utm_medium={medium}&utm_campaign={slug}_{lang}"


def tools_link(lang, medium):
    sub = "es/" if lang == "es" else ""
    return f"{TOOLS_URL}{sub}?utm_source=hub&utm_medium={medium}&utm_campaign=tools_{lang}"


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
                    "offers": {"@type": "Offer", "price": p.split()[0].lstrip("$").rstrip("+"), "priceCurrency": "USD", "url": u},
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
        if key == "gumroad":
            cta_row = f"""            <div class="cta-row">
                <a class="cta-btn primary" href="{E(gum(FREE_URL, lang, key))}" target="_blank" rel="noopener noreferrer">🎁 {E(FREE_LABEL[lang])}</a>
                <a class="cta-btn secondary" href="{E(gum(info['ext'], lang, key))}" target="_blank" rel="noopener noreferrer">{info['icon']} {E(cta)}</a>
                <a class="cta-btn secondary" href="{E(main_link(lang, key))}" target="_blank" rel="noopener">🎧 {E(hub_btn)}</a>
            </div>"""
        else:
            cta_row = f"""            <div class="cta-row">
                <a class="cta-btn primary" href="{E(info['ext'])}" target="_blank" rel="noopener noreferrer">{info['icon']} {E(cta)}</a>
                <a class="cta-btn secondary" href="{E(main_link(lang, key))}" target="_blank" rel="noopener">🎧 {E(hub_btn)}</a>
            </div>"""
        if key == "gumroad":
            items = [simple_card(gum(u, lang, key), ic, n, p) for n, p, u, ic in PRODUCTS]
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


        if key in ("home", "gumroad"):
            art_title = "📚 Artículos y Guías (Tinnitus y Sonido)" if lang == "es" else "📚 Articles & Guides (Tinnitus & Sound)"
            art_href = f"{pre}articles/"
            art_items = [
                simple_card(art_href, "📖",
                            "Guía Completa de Sonido con Muesca (4–12 kHz) y Ruido de Colores" if lang == "es"
                            else "Complete Notch Sound Masking Guide (4–12 kHz) & Color Noise",
                            "Guías" if lang == "es" else "Guides", external=False),
            ]
            body.append(f"""        <section class="category-section">
            <h2 class="category-title">{E(art_title)}</h2>
            <div class="cards-grid">
{chr(10).join(art_items)}
            </div>
        </section>""")

    free_card = card(gum(FREE_URL, lang, key), "🎁", FREE_LABEL[lang], "$0+", FREE_DESC[lang], featured=True)
    free_section = f"""        <section class="category-section">
            <div class="cards-grid">
{free_card}
            </div>
        </section>"""
    if key == "home":
        body.insert(0, free_section)
    elif key != "gumroad":
        body.insert(len(body) - (2 if key in ("home", "gumroad") else 1), free_section)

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
                <a class="social-btn" href="{E(gum(GUMROAD, lang, "footer"))}" target="_blank" rel="noopener noreferrer">Gumroad</a>
                <a class="social-btn" href="{PLAY}" target="_blank" rel="noopener noreferrer">Google Play</a>
                <a class="social-btn" href="{APPLE}" target="_blank" rel="noopener noreferrer">Apple Music</a>
                <a class="social-btn" href="{SPOTIFY}" target="_blank" rel="noopener noreferrer">Spotify</a>
                <a class="social-btn" href="{E(tools_link(lang, "footer"))}" target="_blank" rel="noopener">VolpSound Tools</a>
            </div>
            <nav class="lang-footer-nav" aria-label="{E(lang_label)}">
                {pills}
            </nav>
            <p class="home-disclaimer">{E(DISC[lang])}</p>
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
    for slug in ['articles/', 'articles/notched-sound-therapy-tinnitus-guide.html', 'articles/color-noise-sleep-focus-tinnitus.html', 'articles/terapia-sonido-muesca-tinnitus-guia.html', 'articles/ruido-blanco-rosa-marron-verde-sueno-tinnitus.html']:
        out.append(f"  <url>\n    <loc>{BASE_URL}/{slug}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>0.7</priority>\n  </url>")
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
