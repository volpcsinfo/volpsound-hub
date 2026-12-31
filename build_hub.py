# -*- coding: utf-8 -*-
"""Genera el hub estático completo de VolpSound (100% HTML, JS y CSS, sin npm).

Salidas:
  - 80 páginas del hub (5 vistas × 16 idiomas, RTL en árabe)
  - 48 guías/artículos localizados en HTML puro (3 páginas × 16 idiomas)
  - 4 URLs heredadas en articles/ con canonical hacia las nuevas guías
  - sitemap.xml (128 URLs canónicas con hreflang recíproco)
  - robots.txt, 404.html y .nojekyll

Todos los recursos locales se versionan con ?v=2026.12.31.1.
Uso:  cd volpsound-hub-main && python3 build_hub.py
"""
import os
import json
import html

from i18n import T, NAV, LANG_NAMES
from articles_i18n import COMMON_LABELS, ARTICLES_DATA

ASSET_VERSION = "2026.12.31.2"
BUILD_DATE = "2026-12-31"
REPO_NAME = "volpsound-hub"
BASE_URL = f"https://volpcsinfo.github.io/{REPO_NAME}"
MAIN_URL = "https://volpcsinfo.github.io/VolpSoundM"
TOOLS_URL = "https://volpcsinfo.github.io/utilsvolpsound/"
KINDLE_URL = "https://volpcsinfo.github.io/volpsound-guia"

LANGS = LANG_NAMES
OTHER_LANGS = [c for c, _ in LANGS if c != "en"]

YT = "https://youtube.com/@volpsound?sub_confirmation=1"
PLAY = "https://play.google.com/store/apps/details?id=com.volpcs.volptasksapp"
GUMROAD = "https://volpsound.gumroad.com"
FREE_URL = "https://volpsound.gumroad.com/l/free-sampler"
ALL_ACCESS_URL = "https://volpsound.gumroad.com/l/all-access"
APPLE = "https://music.apple.com/artist/volpsound/1885946987"
SPOTIFY = "https://open.spotify.com/artist/13FTmj2I6k1Cp0mE8f2nvO"

# 8 published Gumroad products (zero drafts; verified pricing: 6 paid packs sum to $40.00)
PRODUCTS = [
    ("free-sampler", "VolpSound Free Acoustic Notch & Color Noise Starter Pack (3 Extended WAVs)", "$0+", "https://volpsound.gumroad.com/l/free-sampler", "3 extended WAVs"),
    ("all-access", "VolpSound All-Access Bundle: Complete Acoustic Notch & Ambient WAV Library (6 Packs · 68 Tracks)", "$19.99", "https://volpsound.gumroad.com/l/all-access", "6 packs · 68 WAVs"),
    ("uoymaj", "VolpSound 1h & 3h Ambient, Rain & Color Noise WAV Pack (5 Long-Form Tracks)", "$9", "https://volpsound.gumroad.com/l/uoymaj", "5 tracks · 1h & 3h"),
    ("oxpgry", "VolpSound 4.0–12.0 kHz Extended Acoustic Notch Pack (17 WAV Tracks · 3m30s)", "$10", "https://volpsound.gumroad.com/l/oxpgry", "17 tracks · 3m30s"),
    ("bdhtq", "VolpSound 4–11 kHz Acoustic Notch Loop Pack (19 Seamless 60s WAVs)", "$7", "https://volpsound.gumroad.com/l/bdhtq", "19 loops · 60s"),
    ("mlkgtv", "VolpSound 3.5-Min Seamless Ambient, Fan, Rain & Color Noise WAV Pack (9 Loops)", "$5", "https://volpsound.gumroad.com/l/mlkgtv", "9 loops · 3.5m"),
    ("wnuwyt", "VolpSound Color Noise & Everyday Ambient 60s Loop Pack (12 Seamless WAVs)", "$5", "https://volpsound.gumroad.com/l/wnuwyt", "12 loops · 60s"),
    ("flkeeh", "VolpSound 11.5 & 12.0 kHz High-Frequency Acoustic Notch Pack (6 WAV Loops)", "$4", "https://volpsound.gumroad.com/l/flkeeh", "6 loops · high-freq"),
]

# Top 6 verified Apple Music singles (clean direct URLs, NO full color albums, NO /es/ or /ar/)
TOP_SINGLES = [
    (6000, "https://music.apple.com/album/6000-hz-notch-filter-for-tinnitus-relief-single-ep/1886457956"),
    (5500, "https://music.apple.com/album/5500-hz-notch-filter-for-tinnitus-relief-single-ep/1890675300"),
    (7500, "https://music.apple.com/album/7500-hz-notch-filter-for-tinnitus-relief-single-ep/1890542212"),
    (11000, "https://music.apple.com/album/11000-hz-notch-filter-for-tinnitus-relief-single-ep/1887664843"),
    (10000, "https://music.apple.com/album/10000-hz-notch-filter-for-tinnitus-relief-single-ep/1886691324"),
    (8500, "https://music.apple.com/album/8500-hz-notch-filter-for-tinnitus-relief-single-ep/1890542651"),
]

# Disclaimer in all 16 languages (mandatory non-medical-device note + low volume)
DISC = {
    "ar": "صوت وظيفي للاسترخاء والتركيز وحجب الأصوات. ليس جهازًا طبيًا ولا يغني عن الرعاية المتخصصة. أبقِ مستوى الصوت منخفضًا.",
    "de": "Funktionales Audio für Entspannung, Fokus und Klangmaskierung. Kein Medizinprodukt und kein Ersatz für professionelle Betreuung. Lautstärke niedrig halten.",
    "el": "Λειτουργικός ήχος για χαλάρωση, συγκέντρωση και συγκάλυψη ήχων. Δεν είναι ιατρική συσκευή και δεν αντικαθιστά την επαγγελματική φροντίδα. Κρατήστε χαμηλή την ένταση.",
    "en": "Functional audio for relaxation, focus and sound masking. Not a medical device; it does not replace professional care. Keep the volume low.",
    "es": "Audio funcional para relajación, enfoque y enmascaramiento sonoro. No es un dispositivo médico ni sustituye la atención profesional. Mantén el volumen bajo.",
    "fr": "Audio fonctionnel pour la détente, la concentration et le masquage sonore. Ce n'est pas un dispositif médical et ne remplace pas un suivi professionnel. Gardez un volume bas.",
    "hi": "आराम, फ़ोकस और साउंड मास्किंग के लिए फ़ंक्शनल ऑडियो। यह चिकित्सा उपकरण नहीं है और पेशेवर देखभाल का विकल्प नहीं है। आवाज़ कम रखें।",
    "it": "Audio funzionale per rilassamento, concentrazione e mascheramento sonoro. Non è un dispositivo medico e non sostituisce l'assistenza professionale. Tieni il volume basso.",
    "ja": "リラックス・集中・サウンドマスキングのための機能性オーディオです。医療機器ではなく、専門的なケアの代わりにはなりません。音量は小さめにしてください。",
    "ko": "휴식, 집중, 사운드 마스킹을 위한 기능성 오디오입니다. 의료기기가 아니며 전문적인 진료를 대체하지 않습니다. 볼륨은 낮게 유지하세요.",
    "nl": "Functionele audio voor ontspanning, focus en geluidsmaskering. Geen medisch hulpmiddel en geen vervanging voor professionele zorg. Houd het volume laag.",
    "pt": "Áudio funcional para relaxamento, foco e mascaramento sonoro. Não é um dispositivo médico nem substitui acompanhamento profissional. Mantenha o volume baixo.",
    "ru": "Функциональное аудио для расслабления, концентрации и звукового маскирования. Это не медицинское устройство и не заменяет профессиональную помощь. Держите громкость низкой.",
    "sv": "Funktionellt ljud för avslappning, fokus och ljudmaskering. Inte en medicinteknisk produkt och ersätter inte professionell vård. Håll volymen låg.",
    "tr": "Rahatlama, odaklanma ve ses maskeleme için işlevsel ses. Tıbbi cihaz değildir ve profesyonel bakımın yerini tutmaz. Ses seviyesini düşük tutun.",
    "zh": "用于放松、专注和声音遮蔽的功能性音频。它不是医疗器械，也不能替代专业诊疗。请将音量调低。",
}

# Clean localized labels for UI elements (zero medical claims)
UI = {
    "home_k1": {"en": "8 Packs", "es": "8 Packs"},
    "home_l1": {"en": "Gumroad WAV Store", "es": "Tienda WAV Gumroad"},
    "home_s1": {"en": "Free starter ($0+) to 68-track bundle", "es": "Desde gratis ($0+) hasta 68 pistas"},
    "home_k2": {"en": "45 Links", "es": "45 Enlaces"},
    "home_l2": {"en": "Apple Music Catalog", "es": "Catálogo Apple Music"},
    "home_s2": {"en": "17 pure singles + 28 Color+Hz tracks", "es": "17 singles puros + 28 pistas Color+Hz"},
    "home_k3": {"en": "10 h / 1 h", "es": "10 h / 1 h"},
    "home_l3": {"en": "YouTube Audio Sessions", "es": "Sesiones en YouTube"},
    "home_s3": {"en": "Black Screen sleep & 30s checks", "es": "Pantalla negra y pruebas rápidas"},
    "home_k4": {"en": "Ad-Free", "es": "Sin anuncios"},
    "home_l4": {"en": "Android Audio App", "es": "App Audio Android"},
    "home_s4": {"en": "Freemium · optional PRO $2.99/mo", "es": "Freemium · PRO opcional $2.99/mes"},

    "store_spotlight_h": {"en": "Start free or unlock the complete WAV library", "es": "Empieza gratis o desbloquea la librería WAV completa"},
    "store_free_k": {"en": "Best way to test first", "es": "Ideal para probar primero"},
    "store_free_t": {"en": "Free Acoustic Notch & Color Noise Starter Pack", "es": "Pack Inicial Gratis de Notch Acústico y Ruido de Color"},
    "store_free_d": {"en": "Test 3 extended uncompressed WAV tracks offline with your headphones or bedside speaker before buying anything.", "es": "Prueba 3 pistas WAV extendidas sin compresión offline con tus auriculares o altavoz antes de comprar."},
    "store_free_cta": {"en": "Download Free ($0+)", "es": "Descargar Gratis ($0+)"},
    "store_bundle_k": {"en": "Best value · 6 paid packs in 1", "es": "Mejor valor · 6 packs en 1"},
    "store_bundle_t": {"en": "All-Access Bundle (68 WAV Tracks)", "es": "Bundle All-Access (68 pistas WAV)"},
    "store_bundle_d": {"en": "Every published Acoustic Notch, Long-Form 1h/3h, Rain, Fan and Color Noise loop pack in one download.", "es": "Todos los packs de Notch Acústico, sesiones de 1h/3h, lluvia, ventilador y ruido de color en una sola descarga."},
    "store_bundle_save": {"en": "Save $20.01 (50%) vs $40.00", "es": "Ahorras $20.01 (50%) vs $40.00"},
    "store_bundle_cta": {"en": "Get All-Access ($19.99)", "es": "Obtener All-Access ($19.99)"},
    "store_grid_h": {"en": "All 8 published WAV packs", "es": "Los 8 packs WAV publicados"},
    "store_grid_sub": {"en": "Filter by category or search by frequency and noise color. Uncompressed WAV · instant Gumroad delivery.", "es": "Filtra por categoría o busca por frecuencia y color de ruido. WAV sin compresión · entrega instantánea."},
    "store_trust_h": {"en": "Why listeners choose direct WAV downloads", "es": "Por qué elegir descargas WAV directas"},

    "app_feat_h": {"en": "5 verified PRO capabilities", "es": "5 funciones PRO verificadas"},
    "app_feat_sub": {"en": "Freemium offline Android audio generator. Zero ads (no AdMob). Optional PRO subscription at $2.99 USD/month.", "es": "Generador de audio Android offline modelo freemium. Cero anuncios. Suscripción PRO opcional de $2.99 USD/mes."},
    "app_k1": {"en": "Sleep-Master", "es": "Sleep-Master"},
    "app_k2": {"en": "Multi-Layer Mixer", "es": "Mezclador Multicapa"},
    "app_k3": {"en": "12-Hour Sessions", "es": "Sesiones de 12 Horas"},
    "app_k4": {"en": "WAV Exports (6/mo)", "es": "Exportación WAV (6/mes)"},
    "app_k5": {"en": "PDF Reports & Log", "es": "Reportes PDF y Registro"},

    "guides_h": {"en": "Practical Sound Guides", "es": "Guías Prácticas de Sonido"},
    "guides_sub": {"en": "Learn how acoustic notch filtering and color noises work before choosing your tracks.", "es": "Aprende cómo funcionan el filtrado notch y los ruidos de color antes de elegir tus pistas."},
    "kindle_t": {"en": "Protocolo de 7 Noches (Kindle · ES)", "es": "Protocolo de 7 Noches (Guía Kindle)"},
    "kindle_d": {"en": "26-page practical night routine guide ($2.99 USD) in Spanish, paired with VolpSound soundscapes.", "es": "Guía práctica de 26 páginas ($2.99 USD) con rutina nocturna estructurada y paisajes sonoros."},
    "tools_t": {"en": "Free Web Sound Tools", "es": "Herramientas Web Gratis"},
    "tools_d": {"en": "Browser-based frequency helpers and acoustic reference utilities.", "es": "Utilidades de referencia acústica y frecuencias directamente en el navegador."},
    "site_t": {"en": "Official Multilingual Site", "es": "Sitio Oficial Multilingüe"},
    "site_d": {"en": "Extended VolpSound brand overview, documentation and ecosystem links.", "es": "Información ampliada del ecosistema VolpSound y recursos oficiales."},
    "open_link": {"en": "Open", "es": "Abrir"},
    "open_guide": {"en": "Read guide", "es": "Leer guía"},
    "listen_spotify": {"en": "Spotify Artist", "es": "Artista en Spotify"},
    "view_store": {"en": "Browse WAV Store", "es": "Ver tienda WAV"},
    "explore_all": {"en": "Explore", "es": "Explorar"},
}


def ui(key, lang):
    d = UI[key]
    return d["es"] if lang == "es" else d["en"]


def v(path):
    return f"{path}?v={ASSET_VERSION}"


def gum(url, lang, medium):
    slug = url.rstrip("/").split("/")[-1] if "/l/" in url else "store"
    if "/l/" not in url:
        url = url.rstrip("/") + "/"
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source=hub&utm_medium={medium}&utm_campaign={slug}_{lang}"


def play_utm(lang, medium):
    ref = f"utm_source=hub&utm_medium={medium}&utm_campaign=app_{lang}"
    return f"{PLAY}&referrer={ref.replace('&', '%26').replace('=', '%3D')}"


def tools_link(lang, medium):
    sub = "es/" if lang == "es" else ""
    return f"{TOOLS_URL}{sub}?utm_source=hub&utm_medium={medium}&utm_campaign=tools_{lang}"


def main_link(lang, medium):
    sub = "" if lang == "en" else f"{lang}/"
    return f"{MAIN_URL}/{sub}?utm_source=hub&utm_medium=landing&utm_campaign={medium}_{lang}"


# ---------- Inline SVG Icons (clean stroke icons, zero OS emojis) ----------
SVGS = {
    "gumroad": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/></svg>',
    "app": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="2" width="14" height="20" rx="2"/><path d="M12 18h.01"/><path d="M9 9v3"/><path d="M12 7v7"/><path d="M15 10v2"/></svg>',
    "apple-music": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/></svg>',
    "youtube": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="3"/><path d="m10 9 5 3-5 3V9Z"/></svg>',
    "arrow": '<svg class="cta-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M7 7h10v10"/></svg>',
}

PAGES = {
    "home":        {"slug": "",            "brand": "VolpSound",   "ext": None},
    "gumroad":     {"slug": "gumroad",     "brand": "Gumroad",     "ext": GUMROAD},
    "app":         {"slug": "app",         "brand": "Google Play", "ext": PLAY},
    "apple-music": {"slug": "apple-music", "brand": "Apple Music", "ext": APPLE},
    "youtube":     {"slug": "youtube",     "brand": "YouTube",     "ext": YT},
}
DEST = ["gumroad", "app", "apple-music", "youtube"]
E = html.escape

OG_LOCALE = {
    "en": "en_US", "es": "es_ES", "de": "de_DE", "fr": "fr_FR",
    "it": "it_IT", "pt": "pt_PT", "ja": "ja_JP", "ko": "ko_KR",
    "ar": "ar_AR", "tr": "tr_TR", "ru": "ru_RU", "nl": "nl_NL",
    "el": "el_GR", "hi": "hi_IN", "zh": "zh_CN", "sv": "sv_SE",
}

ART_KEYS = ["hub", "notch", "color"]
ART_SLUGS = {
    "hub": "",
    "notch": "acoustic-notch-filtering-guide",
    "color": "color-noise-sleep-focus-guide",
}
SWATCH_HEX = {
    "white": "#e6edf5",
    "pink": "#c985a1",
    "brown": "#9b6d52",
    "green": "#5cb88a",
    "silver": "#a9b4bf",
    "blue": "#6cc2f5",
    "violet": "#8e66bd",
}
# Verified direct Apple Music singles mapped to the 4 bands in the Notch guide
BAND_LINKS = [
    [
        ("4000 Hz", "https://music.apple.com/album/tinnitus-4000hz-relief-single-ep/1886014029"),
        ("5500 Hz", "https://music.apple.com/album/5500-hz-notch-filter-for-tinnitus-relief-single-ep/1890675300"),
    ],
    [
        ("6000 Hz", "https://music.apple.com/album/6000-hz-notch-filter-for-tinnitus-relief-single-ep/1886457956"),
        ("7500 Hz", "https://music.apple.com/album/7500-hz-notch-filter-for-tinnitus-relief-single-ep/1890542212"),
    ],
    [
        ("8500 Hz", "https://music.apple.com/album/8500-hz-notch-filter-for-tinnitus-relief-single-ep/1890542651"),
        ("9000 Hz", "https://music.apple.com/album/9000-hz-notch-filter-for-tinnitus-relief-single-ep/1887664781"),
    ],
    [
        ("10000 Hz", "https://music.apple.com/album/10000-hz-notch-filter-for-tinnitus-relief-single-ep/1886691324"),
        ("11000 Hz", "https://music.apple.com/album/11000-hz-notch-filter-for-tinnitus-relief-single-ep/1887664843"),
        ("12000 Hz", "https://music.apple.com/album/12000-hz-notch-filter-for-tinnitus-relief-single-ep/1886691218"),
    ],
]
# Verified direct Color+6kHz Apple Music individual songs (NO full albums, NO /es/ or /ar/)
COLOR_SONG_LINKS = {
    "white":  "https://music.apple.com/song/white-6khz-tinnitus-relief/6821670978",
    "pink":   "https://music.apple.com/song/pink-6khz-tinnitus-relief/6821670972",
    "brown":  "https://music.apple.com/song/brown-6khz-tinnitus-relief/6821670980",
    "green":  "https://music.apple.com/song/green-6khz-tinnitus-relief/6821670977",
    "silver": "https://music.apple.com/song/silver-6khz-tinnitus-relief/6821670974",
    "blue":   "https://music.apple.com/song/blue-6khz-tinnitus-relief/6821670976",
    "violet": "https://music.apple.com/song/violet-6khz-tinnitus-relief/6821670979",
}


# ---------- Routing helpers ----------
def path_of(lang, key):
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


def art_path_of(lang, akey):
    p = "" if lang == "en" else f"{lang}/"
    slug = ART_SLUGS[akey]
    return p + "articles/" + (f"{slug}/" if slug else "")


def art_url_of(lang, akey):
    return f"{BASE_URL}/{art_path_of(lang, akey)}"


def art_prefix_of(lang, akey):
    depth = (0 if lang == "en" else 1) + 1 + (0 if ART_SLUGS[akey] == "" else 1)
    return "../" * depth


def art_rel(lang_from, akey_from, lang_to, akey_to):
    return art_prefix_of(lang_from, akey_from) + art_path_of(lang_to, akey_to)


def hub_guides_href(lang, pre):
    p = "" if lang == "en" else f"{lang}/"
    return f"{pre}{p}articles/"


# ---------- Shared Chrome ----------
def render_head(lang, key, title, desc, url, pre, extra_head="", canonical_override=None, og_type="website", hreflang_urls=None):
    rtl = ' dir="rtl"' if lang == "ar" else ""
    canon = canonical_override or url
    img_abs = f"{BASE_URL}/{v('og-image.jpg')}"
    css_href = v(f"{pre}style.css")
    fav_ico = v(f"{pre}favicon.ico")
    fav_32 = v(f"{pre}favicon-32.png")
    fav_192 = v(f"{pre}favicon-192.png")
    apple_icon = v(f"{pre}apple-touch-icon.png")
    og_locale = OG_LOCALE.get(lang, "en_US")

    hreflangs = ""
    if hreflang_urls and not canonical_override:
        lines = [f'    <link rel="alternate" hreflang="{l}" href="{hreflang_urls[l]}">' for l, _ in LANGS]
        lines.append(f'    <link rel="alternate" hreflang="x-default" href="{hreflang_urls["en"]}">')
        hreflangs = "\n" + "\n".join(lines)
    elif key in PAGES and not canonical_override:
        lines = [f'    <link rel="alternate" hreflang="{l}" href="{url_of(l, key)}">' for l, _ in LANGS]
        lines.append(f'    <link rel="alternate" hreflang="x-default" href="{url_of("en", key)}">')
        hreflangs = "\n" + "\n".join(lines)

    return f"""<!DOCTYPE html>
<html lang="{lang}"{rtl}>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{E(title)}</title>
    <meta name="description" content="{E(desc)}">
    <meta name="robots" content="index, follow, max-image-preview:large">
    <meta name="theme-color" content="#080b12">
    <link rel="canonical" href="{canon}">{hreflangs}
    <meta property="og:type" content="{og_type}">
    <meta property="og:locale" content="{og_locale}">
    <meta property="og:site_name" content="VolpSound">
    <meta property="og:title" content="{E(title)}">
    <meta property="og:description" content="{E(desc)}">
    <meta property="og:url" content="{canon}">
    <meta property="og:image" content="{img_abs}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{E(title)}">
    <meta name="twitter:description" content="{E(desc)}">
    <meta name="twitter:image" content="{img_abs}">
    <link rel="icon" href="{fav_ico}" sizes="48x48">
    <link rel="icon" type="image/png" sizes="32x32" href="{fav_32}">
    <link rel="icon" type="image/png" sizes="192x192" href="{fav_192}">
    <link rel="apple-touch-icon" href="{apple_icon}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@600;700&display=swap" rel="stylesheet">
    {extra_head}<link rel="stylesheet" href="{css_href}">
</head>"""


def render_top_nav(lang, key, pre, is_article=False, art_key=None):
    nav_labels = NAV.get(lang, NAV["en"])
    lang_label = T[lang]["c"][5]
    guides_lbl = COMMON_LABELS[lang][0]
    mark_src = v(f"{pre}assets/volpsound-mark.png")
    home_href = (pre + ("" if lang == "en" else f"{lang}/")) if is_article else rel(lang, key, lang, "home")

    order = ["home", "gumroad", "app", "apple-music", "youtube"]
    nav_links = []
    for idx, k in enumerate(order):
        lbl = nav_labels[idx]
        if is_article:
            href = pre + path_of(lang, k)
            active = ""
        else:
            href = rel(lang, key, lang, k)
            active = " active" if k == key else ""
        aria = ' aria-current="page"' if active else ""
        nav_links.append(f'<a class="top-nav-link{active}" href="{href}"{aria}>{E(lbl)}</a>')

    guides_href = art_rel(lang, art_key, lang, "hub") if art_key else hub_guides_href(lang, pre)
    g_active = " active" if is_article else ""
    g_aria = ' aria-current="page"' if is_article else ""
    nav_links.append(f'<a class="top-nav-link{g_active}" href="{guides_href}"{g_aria}>{E(guides_lbl)}</a>')

    if art_key:
        options = "\n".join(
            f'                    <option value="{art_rel(lang, art_key, l, art_key)}" data-lang="{l}"{" selected" if l == lang else ""}>{E(lbl)}</option>'
            for l, lbl in LANGS
        )
        sel_html = f"""<select id="language-selector" aria-label="{E(lang_label)}">
{options}
                </select>"""
    elif is_article:
        sel_html = f'<a class="icon-btn" href="{guides_href}">{E(guides_lbl)}</a>'
    else:
        options = "\n".join(
            f'                    <option value="{rel(lang, key, l, key)}" data-lang="{l}"{" selected" if l == lang else ""}>{E(lbl)}</option>'
            for l, lbl in LANGS
        )
        sel_html = f"""<select id="language-selector" aria-label="{E(lang_label)}">
{options}
                </select>"""

    return f"""    <div class="spectrum-hairline" aria-hidden="true"></div>
    <header class="top-nav">
        <div class="top-nav-inner">
            <a class="brand-wordmark" href="{home_href}">
                <img class="brand-mark" src="{mark_src}" alt="VolpSound" width="28" height="28">
                <span>VolpSound</span>
            </a>
            <nav class="top-nav-links" aria-label="Main">
                {"".join(nav_links)}
            </nav>
            <div class="top-nav-actions">
                {sel_html}
            </div>
        </div>
    </header>"""


def render_footer(lang, key, pre, include_lang_pills=True, art_key=None):
    lang_label = T[lang]["c"][5]
    mark_src = v(f"{pre}assets/volpsound-mark.png")
    pills_html = ""
    if include_lang_pills:
        if art_key:
            pills = " ".join(
                f'<a href="{art_rel(lang, art_key, l, art_key)}" hreflang="{l}" class="lang-pill{" active" if l == lang else ""}">{E(lbl)}</a>'
                for l, lbl in LANGS
            )
            pills_html = f"""            <nav class="lang-footer-nav" aria-label="{E(lang_label)}">
                {pills}
            </nav>"""
        elif key in PAGES:
            pills = " ".join(
                f'<a href="{rel(lang, key, l, key)}" hreflang="{l}" class="lang-pill{" active" if l == lang else ""}">{E(lbl)}</a>'
                for l, lbl in LANGS
            )
            pills_html = f"""            <nav class="lang-footer-nav" aria-label="{E(lang_label)}">
                {pills}
            </nav>"""

    articles_href = art_rel(lang, art_key, lang, "hub") if art_key else hub_guides_href(lang, pre)
    articles_lbl = COMMON_LABELS[lang][0]

    return f"""        <footer class="social-footer">
            <div class="footer-brand">
                <img class="brand-mark" src="{mark_src}" alt="VolpSound" width="24" height="24">
                <span>VolpSound</span>
                <span class="footer-spectrum-mini" aria-hidden="true"></span>
            </div>
            <div class="social-links">
                <a class="social-btn" href="{E(main_link(lang, key))}" target="_blank" rel="noopener">VolpSound</a>
                <a class="social-btn" href="{YT}" target="_blank" rel="noopener noreferrer">YouTube</a>
                <a class="social-btn" href="{E(gum(GUMROAD, lang, 'footer'))}" target="_blank" rel="noopener noreferrer">Gumroad</a>
                <a class="social-btn" href="{E(play_utm(lang, 'footer'))}" target="_blank" rel="noopener noreferrer">Google Play</a>
                <a class="social-btn" href="{APPLE}" target="_blank" rel="noopener noreferrer">Apple Music</a>
                <a class="social-btn" href="{SPOTIFY}" target="_blank" rel="noopener noreferrer">Spotify</a>
                <a class="social-btn" href="{E(tools_link(lang, 'footer'))}" target="_blank" rel="noopener">Tools</a>
                <a class="social-btn" href="{articles_href}">{E(articles_lbl)}</a>
            </div>
{pills_html}
            <p class="home-disclaimer">{E(DISC[lang])}</p>
            <p class="copyright">© 2026 VolpSound Audio</p>
        </footer>"""


# ---------- JSON-LD Schema ----------
def jsonld(lang, key):
    title, desc, h1 = T[lang][key][0], T[lang][key][1], T[lang][key][2]
    url = url_of(lang, key)
    logo_abs = f"{BASE_URL}/{v('assets/volpsound-logo.jpg')}"
    org = {
        "@type": "Organization", "@id": f"{BASE_URL}/#org", "name": "VolpSound",
        "url": f"{MAIN_URL}/", "logo": logo_abs,
        "sameAs": [YT, GUMROAD, APPLE, SPOTIFY, PLAY, f"{MAIN_URL}/", TOOLS_URL],
    }
    crumbs = [{"@type": "ListItem", "position": 1, "name": "VolpSound Hub", "item": url_of(lang, "home")}]
    if key != "home":
        crumbs.append({"@type": "ListItem", "position": 2, "name": h1, "item": url})
    page = {
        "@type": "WebPage", "@id": f"{url}#page", "url": url, "name": title, "description": desc,
        "inLanguage": lang, "isPartOf": {"@type": "WebSite", "name": "VolpSound Hub", "url": f"{BASE_URL}/"},
        "about": {"@id": f"{BASE_URL}/#org"},
        "primaryImageOfPage": f"{BASE_URL}/{v('og-image.jpg')}",
    }
    graph = [org, page, {"@type": "BreadcrumbList", "itemListElement": crumbs}]
    if key == "gumroad":
        graph.append({
            "@type": "ItemList", "name": h1,
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "item": {
                    "@type": "Product", "name": n, "url": u, "brand": {"@id": f"{BASE_URL}/#org"},
                    "offers": {"@type": "Offer", "price": p.lstrip("$").rstrip("+"), "priceCurrency": "USD", "url": u},
                }} for i, (_, n, p, u, _) in enumerate(PRODUCTS)
            ],
        })
    elif key == "app":
        graph.append({
            "@type": "SoftwareApplication", "name": "VolpSound Audio Generator",
            "operatingSystem": "Android", "applicationCategory": "MultimediaApplication",
            "url": PLAY, "description": desc,
            "publisher": {"@id": f"{BASE_URL}/#org"},
            "offers": {"@type": "Offer", "price": "2.99", "priceCurrency": "USD"},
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


# ---------- Visual Hero Right Panel ----------
def hero_visual(lang, key, pre):
    logo_src = v(f"{pre}assets/volpsound-logo.webp")
    spec_src = v(f"{pre}assets/volpsound-spectrum.webp")
    notch_src = v(f"{pre}assets/notch-backdrop.webp")

    if key == "app":
        lbl_sleep = "Sleep-Master"
        lbl_mix = "Mixer" if lang != "es" else "Mezclador"
        lbl_nature = "Rain / Nature" if lang != "es" else "Lluvia / Ambiente"
        lbl_noise = "Pink Noise" if lang != "es" else "Ruido Rosa"
        lbl_tone = "Acoustic Base" if lang != "es" else "Base Acústica"
        foot_l = "Offline · Zero Ads" if lang != "es" else "Offline · Sin anuncios"
        foot_r = "12h max · WAV export" if lang != "es" else "12h máx. · Export WAV"
        return f"""            <div class="app-preview-panel" aria-hidden="true">
                <div class="app-preview-head">
                    <span class="app-preview-title">VolpSound · {lbl_mix}</span>
                    <span class="app-preview-price">PRO $2.99/mo</span>
                </div>
                <div class="mixer-channels">
                    <div class="mixer-row"><span>{lbl_tone}</span><div class="mixer-track"><div class="mixer-fill" style="width:74%;background:#6cc2f5;"></div></div><span class="mixer-val">74%</span></div>
                    <div class="mixer-row"><span>{lbl_noise}</span><div class="mixer-track"><div class="mixer-fill" style="width:58%;background:#c985a1;"></div></div><span class="mixer-val">58%</span></div>
                    <div class="mixer-row"><span>{lbl_nature}</span><div class="mixer-track"><div class="mixer-fill" style="width:42%;background:#9b6d52;"></div></div><span class="mixer-val">42%</span></div>
                    <div class="mixer-row"><span>{lbl_sleep}</span><div class="mixer-track"><div class="mixer-fill" style="width:90%;background:#8e66bd;"></div></div><span class="mixer-val">15m</span></div>
                </div>
                <div class="app-preview-foot">
                    <span>{foot_l}</span>
                    <span class="mono">{foot_r}</span>
                </div>
            </div>"""

    if key in ("apple-music", "youtube"):
        meta_txt = (
            "17 Singles / EPs · 28 Color + Hz Tracks · 4–12 kHz" if key == "apple-music"
            else "10 h Black Screen · 1 h Focus · 16–31 s Tests"
        )
        sub_txt = "Direct region-free catalog" if key == "apple-music" else "Bilingual channel · EN / ES"
        if lang == "es":
            sub_txt = "Catálogo directo sin prefijo regional" if key == "apple-music" else "Canal bilingüe · ES / EN"
        return f"""            <div class="channel-hero-visual">
                <img src="{notch_src}" alt="" width="1200" height="630" loading="eager">
                <div class="channel-hero-scrim">
                    <div class="hero-brand-lockup">
                        <div class="hero-brand-avatar"><img src="{logo_src}" alt="VolpSound" width="48" height="48"></div>
                        <div>
                            <div class="hero-visual-title">VolpSound · {E(PAGES[key]['brand'])}</div>
                            <div class="hero-visual-meta">{E(meta_txt)}<span class="sep">·</span>{E(sub_txt)}</div>
                        </div>
                    </div>
                </div>
            </div>"""

    # Home & Gumroad: signature 6-band logo spectrum visual
    meta_r = "8 Published Packs · Uncompressed WAV" if key == "gumroad" else "Relax. Focus. Sleep."
    if lang == "es" and key == "gumroad":
        meta_r = "8 Packs Publicados · WAV sin compresión"
    return f"""            <div class="channel-hero-visual spectrum-bg">
                <div class="hero-center-emblem">
                    <img class="hero-spectrum-img" src="{spec_src}" alt="VolpSound Spectrum" width="112" height="112">
                    <div class="hero-ripple-wordmark">volpsound</div>
                    <div class="hero-ripple-sub">Relax. Focus. Sleep.</div>
                </div>
                <div class="channel-hero-scrim">
                    <div class="hero-brand-lockup">
                        <div class="hero-brand-avatar"><img src="{logo_src}" alt="VolpSound" width="48" height="48"></div>
                        <div>
                            <div class="hero-visual-title">VolpSound Audio</div>
                            <div class="hero-visual-meta">{E(meta_r)}</div>
                        </div>
                    </div>
                </div>
            </div>"""


# ---------- Page Body Builders ----------
def build_home_body(lang, pre):
    dest_order = ["app", "gumroad", "apple-music", "youtube"] if lang == "es" else ["gumroad", "apple-music", "app", "youtube"]
    dest_meta = {
        "gumroad": "8 WAV Packs · $0+ – $19.99",
        "app": "Google Play · $2.99/mo PRO",
        "apple-music": "17 Singles · 28 Color+Hz",
        "youtube": "10 h Black Screen · EN/ES",
    }
    cards_html = []
    for idx, k in enumerate(dest_order):
        feat = " featured" if idx == 0 else ""
        href = rel(lang, "home", lang, k)
        cards_html.append(f"""                <a class="dest-card{feat}" href="{href}">
                    <div class="dest-card-top">
                        <span class="dest-icon">{SVGS[k]}</span>
                        <span class="dest-meta">{E(dest_meta[k])}</span>
                    </div>
                    <h3>{E(T[lang][k][2])}</h3>
                    <p>{E(T[lang][k][1])}</p>
                    <span class="dest-link-label">{E(ui('explore_all', lang))} {SVGS['arrow']}</span>
                </a>""")

    art_href = hub_guides_href(lang, pre)
    guide_url = f"{KINDLE_URL}?utm_source=hub&utm_medium=home&utm_campaign=guia_{lang}"
    return f"""        <section class="kpi-section">
            <div class="kpi-grid">
                <div class="kpi-cell"><span class="kpi-value">{E(ui('home_k1', lang))}</span><span class="kpi-label">{E(ui('home_l1', lang))}</span><span class="kpi-sub">{E(ui('home_s1', lang))}</span></div>
                <div class="kpi-cell"><span class="kpi-value">{E(ui('home_k2', lang))}</span><span class="kpi-label">{E(ui('home_l2', lang))}</span><span class="kpi-sub">{E(ui('home_s2', lang))}</span></div>
                <div class="kpi-cell"><span class="kpi-value">{E(ui('home_k3', lang))}</span><span class="kpi-label">{E(ui('home_l3', lang))}</span><span class="kpi-sub">{E(ui('home_s3', lang))}</span></div>
                <div class="kpi-cell"><span class="kpi-value">{E(ui('home_k4', lang))}</span><span class="kpi-label">{E(ui('home_l4', lang))}</span><span class="kpi-sub">{E(ui('home_s4', lang))}</span></div>
            </div>
        </section>

        <section class="hub-section">
            <div class="section-heading-row">
                <div>
                    <h2 class="section-title">{E(T[lang]['c'][4])}</h2>
                    <p class="section-subtitle">{E(T[lang]['c'][0])}</p>
                </div>
            </div>
            <div class="dest-grid">
{chr(10).join(cards_html)}
            </div>
            <div class="companion-grid">
                <a class="companion-card" href="{E(guide_url)}" target="_blank" rel="noopener noreferrer">
                    <span class="companion-card-meta">Amazon Kindle · $2.99 · ES</span>
                    <h3>{E(ui('kindle_t', lang))}</h3>
                    <p>{E(ui('kindle_d', lang))}</p>
                    <span class="dest-link-label">{E(ui('open_link', lang))} {SVGS['arrow']}</span>
                </a>
                <a class="companion-card" href="{art_href}">
                    <span class="companion-card-meta">16 {E(T[lang]['c'][5])} · HTML</span>
                    <h3>{E(ui('guides_h', lang))}</h3>
                    <p>{E(ui('guides_sub', lang))}</p>
                    <span class="dest-link-label">{E(COMMON_LABELS[lang][5])} {SVGS['arrow']}</span>
                </a>
                <a class="companion-card" href="{E(tools_link(lang, 'home'))}" target="_blank" rel="noopener">
                    <span class="companion-card-meta">Web Utilities · Free</span>
                    <h3>{E(ui('tools_t', lang))}</h3>
                    <p>{E(ui('tools_d', lang))}</p>
                    <span class="dest-link-label">{E(ui('open_link', lang))} {SVGS['arrow']}</span>
                </a>
            </div>
        </section>

        <section class="hub-section">
            <div class="store-spotlight">
                <div class="offer-card">
                    <span class="offer-kicker">{E(ui('store_free_k', lang))}</span>
                    <h3 class="offer-title">{E(ui('store_free_t', lang))}</h3>
                    <div class="offer-price-row">
                        <span class="offer-price">$0+</span>
                        <span class="kpi-note">USD · Gumroad</span>
                    </div>
                    <p class="offer-desc">{E(ui('store_free_d', lang))}</p>
                    <div class="cta-row">
                        <a class="cta-btn secondary" href="{E(gum(FREE_URL, lang, 'home'))}" target="_blank" rel="noopener noreferrer">{E(ui('store_free_cta', lang))} {SVGS['arrow']}</a>
                    </div>
                </div>
                <div class="offer-card highlight">
                    <span class="offer-kicker">{E(ui('store_bundle_k', lang))}</span>
                    <h3 class="offer-title">{E(ui('store_bundle_t', lang))}</h3>
                    <div class="offer-price-row">
                        <span class="offer-price">$19.99</span>
                        <span class="offer-compare">$40.00</span>
                        <span class="offer-save">{E(ui('store_bundle_save', lang))}</span>
                    </div>
                    <p class="offer-desc">{E(ui('store_bundle_d', lang))}</p>
                    <div class="cta-row">
                        <a class="cta-btn primary" href="{E(gum(ALL_ACCESS_URL, lang, 'home'))}" target="_blank" rel="noopener noreferrer">{E(ui('store_bundle_cta', lang))} {SVGS['arrow']}</a>
                    </div>
                </div>
            </div>
        </section>"""


def build_gumroad_body(lang, pre):
    static_cards = []
    for slug, name, price, url, meta in PRODUCTS:
        static_cards.append(f"""                <article class="product-card">
                    <div class="product-body">
                        <div class="product-meta">{E(meta)} · WAV</div>
                        <h3 class="product-title">{E(name)}</h3>
                        <div class="product-foot">
                            <span class="product-price">{E(price)} USD</span>
                            <a class="media-action-primary" href="{E(gum(url, lang, 'gumroad'))}" target="_blank" rel="noopener noreferrer">{E(ui('open_link', lang))} &#8599;</a>
                        </div>
                    </div>
                </article>""")

    trust_items = [
        ("Uncompressed WAV", "WAV sin compresión", "Preserves narrow acoustic notch curves cleanly without streaming artifacts.", "Conserva curvas notch estrechas limpias sin artefactos de streaming."),
        ("Offline Playback", "Reproducción Offline", "Play continuously overnight on any phone, computer, or bedside speaker.", "Reproduce toda la noche en cualquier teléfono, PC o altavoz."),
        ("Instant Checkout", "Compra Segura", "Processed directly through Gumroad with immediate digital download.", "Procesado directamente por Gumroad con descarga digital inmediata."),
        ("Creator License", "Licencia Libre", "Clean royalty-free audio ready for focus rooms, videos, and routines.", "Audio limpio libre de regalías para rutinas, estudio y proyectos."),
    ]
    trust_html = "\n".join(
        f'                <div class="trust-item"><h3>{E(t_es if lang == "es" else t_en)}</h3><p>{E(d_es if lang == "es" else d_en)}</p></div>'
        for t_en, t_es, d_en, d_es in trust_items
    )

    art_href = hub_guides_href(lang, pre)
    return f"""        <section class="kpi-section">
            <div class="kpi-grid">
                <div class="kpi-cell"><span class="kpi-value">8</span><span class="kpi-label">{"Packs publicados" if lang == "es" else "Published packs"}</span><span class="kpi-sub">{"Catálogo oficial en Gumroad" if lang == "es" else "Verified live Gumroad catalog"}</span></div>
                <div class="kpi-cell"><span class="kpi-value">68</span><span class="kpi-label">{"Pistas en All-Access" if lang == "es" else "All-Access tracks"}</span><span class="kpi-sub">{"6 packs de pago incluidos" if lang == "es" else "All 6 paid packs combined"}</span></div>
                <div class="kpi-cell"><span class="kpi-value">50%</span><span class="kpi-label">{"Ahorro en el Bundle" if lang == "es" else "Bundle savings"}</span><span class="kpi-sub">$19.99 vs $40.00 ({"-$20.01" if lang == "es" else "save $20.01"})</span></div>
                <div class="kpi-cell"><span class="kpi-value">WAV</span><span class="kpi-label">{"Audio sin compresión" if lang == "es" else "Uncompressed audio"}</span><span class="kpi-sub">{"Listo para uso offline" if lang == "es" else "Ready for offline looping"}</span></div>
            </div>
        </section>

        <section class="hub-section">
            <div class="section-heading-row">
                <div><h2 class="section-title">{E(ui('store_spotlight_h', lang))}</h2></div>
            </div>
            <div class="store-spotlight">
                <div class="offer-card">
                    <span class="offer-kicker">{E(ui('store_free_k', lang))}</span>
                    <h3 class="offer-title">{E(ui('store_free_t', lang))}</h3>
                    <div class="offer-price-row">
                        <span class="offer-price">$0+</span>
                        <span class="kpi-note">3 extended WAVs</span>
                    </div>
                    <p class="offer-desc">{E(ui('store_free_d', lang))}</p>
                    <div class="cta-row">
                        <a class="cta-btn secondary" href="{E(gum(FREE_URL, lang, 'gumroad'))}" target="_blank" rel="noopener noreferrer">{E(ui('store_free_cta', lang))} {SVGS['arrow']}</a>
                    </div>
                </div>
                <div class="offer-card highlight">
                    <span class="offer-kicker">{E(ui('store_bundle_k', lang))}</span>
                    <h3 class="offer-title">{E(ui('store_bundle_t', lang))}</h3>
                    <div class="offer-price-row">
                        <span class="offer-price">$19.99</span>
                        <span class="offer-compare">$40.00</span>
                        <span class="offer-save">{E(ui('store_bundle_save', lang))}</span>
                    </div>
                    <p class="offer-desc">{E(ui('store_bundle_d', lang))}</p>
                    <div class="cta-row">
                        <a class="cta-btn primary" href="{E(gum(ALL_ACCESS_URL, lang, 'gumroad'))}" target="_blank" rel="noopener noreferrer">{E(ui('store_bundle_cta', lang))} {SVGS['arrow']}</a>
                    </div>
                </div>
            </div>
        </section>

        <section class="hub-section" id="volp-dynamic-view" data-view="gumroad">
            <div class="section-heading-row">
                <div>
                    <h2 class="section-title">{E(ui('store_grid_h', lang))}</h2>
                    <p class="section-subtitle">{E(ui('store_grid_sub', lang))}</p>
                </div>
            </div>
            <div class="filter-toolbar" id="gr-toolbar"></div>
            <div class="results-summary" id="gr-summary"></div>
            <div class="product-grid" id="gr-grid">
{chr(10).join(static_cards)}
            </div>
        </section>

        <section class="hub-section">
            <div class="section-heading-row"><div><h2 class="section-title">{E(ui('store_trust_h', lang))}</h2></div></div>
            <div class="trust-grid">
{trust_html}
            </div>
            <div class="companion-grid">
                <a class="companion-card" href="{art_href}">
                    <span class="companion-card-meta">16 {E(T[lang]['c'][5])}</span>
                    <h3>{E(ui('guides_h', lang))}</h3>
                    <p>{E(ui('guides_sub', lang))}</p>
                    <span class="dest-link-label">{E(COMMON_LABELS[lang][5])} {SVGS['arrow']}</span>
                </a>
                <a class="companion-card" href="{rel(lang, 'gumroad', lang, 'apple-music')}">
                    <span class="companion-card-meta">Streaming</span>
                    <h3>{E(T[lang]['apple-music'][2])}</h3>
                    <p>{E(T[lang]['apple-music'][1])}</p>
                    <span class="dest-link-label">{E(ui('explore_all', lang))} {SVGS['arrow']}</span>
                </a>
                <a class="companion-card" href="{rel(lang, 'gumroad', lang, 'app')}">
                    <span class="companion-card-meta">Android · $2.99/mo</span>
                    <h3>{E(T[lang]['app'][2])}</h3>
                    <p>{E(T[lang]['app'][1])}</p>
                    <span class="dest-link-label">{E(ui('explore_all', lang))} {SVGS['arrow']}</span>
                </a>
            </div>
        </section>"""


def build_app_body(lang, pre):
    # STRICT Google Play policy: ZERO forbidden words (tinnitus, acúfeno, terapia, therapy,
    # tratamiento, treatment, clínico, clinical) anywhere on /app/ in ANY language.
    # Only the mandatory non-medical-device disclaimer mentions medical/médico.
    if lang == "es":
        feats = [
            ("01", "Sleep-Master", "Detección de movimiento con fundido suave de 15 minutos para apagar la sesión automáticamente al descansar.", True),
            ("02", "Mezclador Multicapa", "Combina capas instrumentales, ruido de fondo y sonidos de naturaleza con control independiente de volumen.", False),
            ("03", "Sesiones de 12 Horas", "Reproducción continua extendida para acompañar la noche completa o largas jornadas de enfoque sin cortes.", False),
            ("04", "Exportación WAV (6/mes)", "Genera y exporta hasta 6 archivos WAV de alta calidad cada mes para escuchar en cualquier reproductor offline.", False),
            ("05", "Reportes PDF y Registro", "Guarda un registro acústico personal y genera reportes PDF claros de tus sesiones diarias.", False),
        ]
        kpis = [
            ("Freemium", "Modelo honesto", "Descarga gratis + PRO opcional"),
            ("$2.99/mes", "Suscripción PRO", "USD/mes · cancela cuando quieras"),
            ("0 Anuncios", "Sin AdMob", "Escucha limpia y sin interrupciones"),
            ("12 h", "Sesiones continuas", "Funcionamiento offline en Android"),
        ]
        kindle_sub = "Combina la app con la guía práctica en español"
    else:
        feats = [
            ("01", "Sleep-Master", "Motion-sensor sleep detection paired with a gentle 15-minute fade-out so playback winds down naturally.", True),
            ("02", "Multi-Layer Mixer", "Layer instrumental textures, color noise beds and nature sounds with independent volume controls.", False),
            ("03", "12-Hour Extended Sessions", "Uninterrupted long-form offline playback built for full overnight rest or deep focus blocks.", False),
            ("04", "WAV Exports (6/month)", "Render and export up to 6 high-quality WAV files per month for use on any offline audio player.", False),
            ("05", "PDF Reports & Acoustic Log", "Keep a personal acoustic listening log and generate clean PDF summaries of your sessions.", False),
        ]
        kpis = [
            ("Freemium", "Transparent model", "Free download + optional PRO"),
            ("$2.99/mo", "PRO subscription", "USD/month · cancel anytime"),
            ("Zero Ads", "No AdMob", "Calm, uninterrupted audio"),
            ("12 h", "Continuous playback", "Built for offline Android use"),
        ]
        kindle_sub = "Companion 26-page Spanish PDF/Kindle routine guide"

    feat_html = "\n".join(
        f"""                <div class="feature-card{' wide' if is_wide else ''}">
                    <span class="feature-num">{num}</span>
                    <h3>{E(title)}</h3>
                    <p>{E(desc)}</p>
                </div>"""
        for num, title, desc, is_wide in feats
    )
    kpi_html = "\n".join(
        f'                <div class="kpi-cell"><span class="kpi-value">{E(val)}</span><span class="kpi-label">{E(lbl)}</span><span class="kpi-sub">{E(sub)}</span></div>'
        for val, lbl, sub in kpis
    )
    guide_url = f"{KINDLE_URL}?utm_source=hub&utm_medium=app&utm_campaign=guia_{lang}"
    return f"""        <section class="kpi-section">
            <div class="kpi-grid">
{kpi_html}
            </div>
        </section>

        <section class="hub-section">
            <div class="section-heading-row">
                <div>
                    <h2 class="section-title">{E(ui('app_feat_h', lang))}</h2>
                    <p class="section-subtitle">{E(ui('app_feat_sub', lang))}</p>
                </div>
            </div>
            <div class="features-grid">
{feat_html}
            </div>
        </section>

        <section class="hub-section">
            <div class="companion-grid">
                <a class="companion-card" href="{E(guide_url)}" target="_blank" rel="noopener noreferrer">
                    <span class="companion-card-meta">Amazon Kindle · $2.99 · ES</span>
                    <h3>{E(ui('kindle_t', lang))}</h3>
                    <p>{E(kindle_sub)}</p>
                    <span class="dest-link-label">{E(ui('open_link', lang))} {SVGS['arrow']}</span>
                </a>
                <a class="companion-card" href="{rel(lang, 'app', lang, 'gumroad')}">
                    <span class="companion-card-meta">Gumroad · WAV</span>
                    <h3>{E(T[lang]['gumroad'][2])}</h3>
                    <p>{E(T[lang]['gumroad'][1])}</p>
                    <span class="dest-link-label">{E(ui('view_store', lang))} {SVGS['arrow']}</span>
                </a>
                <a class="companion-card" href="{rel(lang, 'app', lang, 'youtube')}">
                    <span class="companion-card-meta">YouTube · EN / ES</span>
                    <h3>{E(T[lang]['youtube'][2])}</h3>
                    <p>{E(T[lang]['youtube'][1])}</p>
                    <span class="dest-link-label">{E(ui('explore_all', lang))} {SVGS['arrow']}</span>
                </a>
            </div>
        </section>"""


def build_dynamic_fallback(lang, key):
    if key == "apple-music":
        links = " ".join(
            f'<a class="freq-link top" href="{u}" target="_blank" rel="noopener noreferrer">{hz} Hz</a>'
            for hz, u in TOP_SINGLES
        )
        return f"""        <section class="hub-section" id="volp-dynamic-view" data-view="apple-music">
            <div class="section-heading-row">
                <div>
                    <h2 class="section-title">{"Frecuencias destacadas en Apple Music" if lang == "es" else "Featured Apple Music Frequencies"}</h2>
                    <p class="section-subtitle">{E(T[lang]['apple-music'][1])}</p>
                </div>
            </div>
            <div class="freq-strip">{links}</div>
        </section>"""
    return f"""        <section class="hub-section" id="volp-dynamic-view" data-view="youtube">
            <div class="section-heading-row">
                <div>
                    <h2 class="section-title">{E(T[lang]['youtube'][2])}</h2>
                    <p class="section-subtitle">{E(T[lang]['youtube'][1])}</p>
                </div>
            </div>
            <div class="cta-row"><a class="cta-btn primary" href="{YT}" target="_blank" rel="noopener noreferrer">{E(T[lang]['youtube'][4])} {SVGS['arrow']}</a></div>
        </section>"""


def render_page(lang, key):
    title, desc, h1, intro, cta = T[lang][key]
    tagline = T[lang]["c"][0]
    pre = prefix_of(lang, key)
    url = url_of(lang, key)
    info = PAGES[key]
    auto = auto_lang_script(key) if lang == "en" else ""
    home_rel = rel(lang, key, lang, "home")
    crumb = "" if key == "home" else f'<nav class="crumb" aria-label="breadcrumb"><a href="{home_rel}">VolpSound Hub</a> <span aria-hidden="true">/</span> <span>{E(h1)}</span></nav>'

    # Hero CTAs aligned with ES/EN conversion routing
    if key == "home":
        if lang == "es":
            cta_row = f"""                <div class="cta-row">
                    <a class="cta-btn primary" href="{E(play_utm(lang, 'hero'))}" target="_blank" rel="noopener noreferrer">{E(cta)} {SVGS['arrow']}</a>
                    <a class="cta-btn secondary" href="{E(gum(FREE_URL, lang, 'hero'))}" target="_blank" rel="noopener noreferrer">{E(ui('store_free_cta', lang))}</a>
                    <a class="cta-btn ghost" href="{E(APPLE)}" target="_blank" rel="noopener noreferrer">Apple Music</a>
                </div>"""
        else:
            cta_row = f"""                <div class="cta-row">
                    <a class="cta-btn primary" href="{E(gum(FREE_URL, lang, 'hero'))}" target="_blank" rel="noopener noreferrer">{E(cta)} {SVGS['arrow']}</a>
                    <a class="cta-btn secondary" href="{E(gum(ALL_ACCESS_URL, lang, 'hero'))}" target="_blank" rel="noopener noreferrer">{E(ui('store_bundle_cta', lang))}</a>
                    <a class="cta-btn ghost" href="{E(APPLE)}" target="_blank" rel="noopener noreferrer">Apple Music</a>
                </div>"""
    elif key == "gumroad":
        cta_row = f"""                <div class="cta-row">
                    <a class="cta-btn primary" href="{E(gum(FREE_URL, lang, 'gumroad-hero'))}" target="_blank" rel="noopener noreferrer">{E(cta)} {SVGS['arrow']}</a>
                    <a class="cta-btn secondary" href="{E(gum(ALL_ACCESS_URL, lang, 'gumroad-hero'))}" target="_blank" rel="noopener noreferrer">{E(ui('store_bundle_cta', lang))}</a>
                    <a class="cta-btn ghost" href="{E(gum(GUMROAD, lang, 'gumroad-hero'))}" target="_blank" rel="noopener noreferrer">Gumroad</a>
                </div>"""
    elif key == "app":
        cta_row = f"""                <div class="cta-row">
                    <a class="cta-btn primary" href="{E(play_utm(lang, 'app-hero'))}" target="_blank" rel="noopener noreferrer">{E(cta)} {SVGS['arrow']}</a>
                    <a class="cta-btn secondary" href="{E(KINDLE_URL + '?utm_source=hub&utm_medium=app-hero&utm_campaign=guia_' + lang)}" target="_blank" rel="noopener noreferrer">{E(ui('kindle_t', lang))}</a>
                </div>"""
    elif key == "apple-music":
        cta_row = f"""                <div class="cta-row">
                    <a class="cta-btn primary" href="{E(APPLE)}" target="_blank" rel="noopener noreferrer">{E(cta)} {SVGS['arrow']}</a>
                    <a class="cta-btn secondary" href="{E(SPOTIFY)}" target="_blank" rel="noopener noreferrer">{E(ui('listen_spotify', lang))}</a>
                    <a class="cta-btn ghost" href="{E(gum(FREE_URL, lang, 'apple-hero'))}" target="_blank" rel="noopener noreferrer">{E(ui('store_free_cta', lang))}</a>
                </div>"""
    else:  # youtube
        cta_row = f"""                <div class="cta-row">
                    <a class="cta-btn primary" href="{E(YT)}" target="_blank" rel="noopener noreferrer">{E(cta)} {SVGS['arrow']}</a>
                    <a class="cta-btn secondary" href="{E(APPLE)}" target="_blank" rel="noopener noreferrer">Apple Music</a>
                    <a class="cta-btn ghost" href="{E(gum(FREE_URL, lang, 'youtube-hero'))}" target="_blank" rel="noopener noreferrer">{E(ui('store_free_cta', lang))}</a>
                </div>"""

    if key == "home":
        body_html = build_home_body(lang, pre)
    elif key == "gumroad":
        body_html = build_gumroad_body(lang, pre)
    elif key == "app":
        body_html = build_app_body(lang, pre)
    else:
        body_html = build_dynamic_fallback(lang, key)

    needs_catalog_js = key in ("gumroad", "apple-music", "youtube")
    extra_scripts = ""
    if needs_catalog_js:
        extra_scripts = f"""    <script src="{v(f'{pre}catalog-data.js')}"></script>
    <script src="{v(f'{pre}i18n-views.js')}"></script>
    <script src="{v(f'{pre}views.js')}"></script>
"""

    head = render_head(lang, key, title, desc, url, pre, extra_head=auto)
    head = head.replace(
        "</head>",
        f"""    <script type="application/ld+json">
{jsonld(lang, key)}
    </script>
</head>""",
    )

    return f"""{head}
<body>
    <div class="background-glow" aria-hidden="true"></div>
{render_top_nav(lang, key, pre)}
    <main class="container container-wide">
        <section class="channel-hero">
            <div class="channel-hero-copy">
                {crumb}
                <p class="hero-kicker">{E(tagline)}</p>
                <h1 class="hero-title">{E(h1)}</h1>
                <p class="bio">{E(intro)}</p>
{cta_row}
                <p class="hero-safety-line">{E(DISC[lang])}</p>
            </div>
{hero_visual(lang, key, pre)}
        </section>

{body_html}

{render_footer(lang, key, pre)}
    </main>
{extra_scripts}    <script src="{v(f'{pre}links.js')}"></script>
</body>
</html>
"""


# ---------- Localized Pure-HTML Guides (3 pages × 16 languages = 48 canonical pages) ----------
def article_jsonld(lang, akey):
    data = ARTICLES_DATA[lang][akey]
    url = art_url_of(lang, akey)
    logo_abs = f"{BASE_URL}/{v('assets/volpsound-logo.jpg')}"
    og_abs = f"{BASE_URL}/{v('og-image.jpg')}"
    org = {
        "@type": "Organization", "@id": f"{BASE_URL}/#org", "name": "VolpSound",
        "url": f"{MAIN_URL}/", "logo": logo_abs,
        "sameAs": [YT, GUMROAD, APPLE, SPOTIFY, PLAY, f"{MAIN_URL}/", TOOLS_URL],
    }
    crumbs = [
        {"@type": "ListItem", "position": 1, "name": "VolpSound Hub", "item": url_of(lang, "home")},
        {"@type": "ListItem", "position": 2, "name": COMMON_LABELS[lang][0], "item": art_url_of(lang, "hub")},
    ]
    if akey != "hub":
        crumbs.append({"@type": "ListItem", "position": 3, "name": data["h1"], "item": url})

    graph = [org, {"@type": "BreadcrumbList", "itemListElement": crumbs}]
    if akey == "hub":
        graph.append({
            "@type": "CollectionPage", "@id": f"{url}#page", "url": url,
            "name": data["title"], "description": data["desc"], "inLanguage": lang,
            "isPartOf": {"@type": "WebSite", "name": "VolpSound Hub", "url": f"{BASE_URL}/"},
            "about": {"@id": f"{BASE_URL}/#org"},
            "hasPart": [
                {"@type": "Article", "headline": ARTICLES_DATA[lang]["notch"]["h1"], "url": art_url_of(lang, "notch")},
                {"@type": "Article", "headline": ARTICLES_DATA[lang]["color"]["h1"], "url": art_url_of(lang, "color")},
            ],
        })
    else:
        graph.append({
            "@type": "Article", "@id": f"{url}#article",
            "headline": data["h1"], "description": data["desc"], "inLanguage": lang,
            "datePublished": BUILD_DATE, "dateModified": BUILD_DATE,
            "image": og_abs,
            "author": {"@id": f"{BASE_URL}/#org"},
            "publisher": {"@id": f"{BASE_URL}/#org"},
            "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        })
        graph.append({
            "@type": "FAQPage", "@id": f"{url}#faq",
            "mainEntity": [
                {
                    "@type": "Question", "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                } for q, a in data["faqs"]
            ],
        })
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def render_localized_article(lang, akey):
    lbl = COMMON_LABELS[lang]
    # lbl = (nav_guides, kicker_guides, lbl_updated, lbl_read_time, lbl_faq_h, lbl_read_guide,
    #        lbl_col_color, lbl_col_char, lbl_col_use, lbl_store_cta, lbl_free_cta, lbl_bundle_cta)
    nav_guides, kicker_guides, lbl_updated, lbl_read_time, lbl_faq_h, lbl_read_guide, lbl_col_color, lbl_col_char, lbl_col_use, lbl_store_cta, lbl_free_cta, lbl_bundle_cta = lbl
    d = ARTICLES_DATA[lang][akey]
    pre = art_prefix_of(lang, akey)
    url = art_url_of(lang, akey)
    hreflang_urls = {l: art_url_of(l, akey) for l, _ in LANGS}
    og_type = "website" if akey == "hub" else "article"

    home_href = pre + path_of(lang, "home")
    hub_href = art_rel(lang, akey, lang, "hub")
    gumroad_page_href = pre + path_of(lang, "gumroad")
    app_page_href = pre + path_of(lang, "app")
    apple_page_href = pre + path_of(lang, "apple-music")

    if akey == "hub":
        crumb_html = f'<nav class="crumb" aria-label="breadcrumb"><a href="{home_href}">VolpSound Hub</a> <span aria-hidden="true">/</span> <span>{E(nav_guides)}</span></nav>'
        notch_d = ARTICLES_DATA[lang]["notch"]
        color_d = ARTICLES_DATA[lang]["color"]
        if lang == "es":
            cta_buttons = f"""                <a class="cta-btn primary" href="{E(play_utm(lang, 'guides-hub'))}" target="_blank" rel="noopener noreferrer">App Android (Google Play) {SVGS['arrow']}</a>
                <a class="cta-btn secondary" href="{E(KINDLE_URL + '?utm_source=hub&utm_medium=guides-hub&utm_campaign=guia_es')}" target="_blank" rel="noopener noreferrer">Guía 7 Noches ($2.99)</a>
                <a class="cta-btn ghost" href="{E(gum(FREE_URL, lang, 'guides-hub'))}" target="_blank" rel="noopener noreferrer">{E(lbl_free_cta)}</a>"""
        else:
            cta_buttons = f"""                <a class="cta-btn primary" href="{E(gum(FREE_URL, lang, 'guides-hub'))}" target="_blank" rel="noopener noreferrer">{E(lbl_free_cta)} {SVGS['arrow']}</a>
                <a class="cta-btn secondary" href="{E(gum(ALL_ACCESS_URL, lang, 'guides-hub'))}" target="_blank" rel="noopener noreferrer">{E(lbl_bundle_cta)}</a>
                <a class="cta-btn ghost" href="{gumroad_page_href}">{E(lbl_store_cta)}</a>"""

        body_html = f"""        <section class="hub-section">
            <p class="bio" style="max-width:70ch;margin-bottom:1.5rem;">{E(d['intro'])}</p>
            <div class="cards-grid wide-2">
                <a class="link-card featured" href="{art_rel(lang, 'hub', lang, 'notch')}">
                    <div class="card-content">
                        <div class="card-header"><span class="card-title">{E(notch_d['h1'])}</span><span class="card-tag">4–12 kHz</span></div>
                        <p class="card-desc">{E(notch_d['desc'])}</p>
                        <span class="dest-link-label" style="margin-top:0.75rem;">{E(lbl_read_guide)} {SVGS['arrow']}</span>
                    </div>
                </a>
                <a class="link-card featured" href="{art_rel(lang, 'hub', lang, 'color')}">
                    <div class="card-content">
                        <div class="card-header"><span class="card-title">{E(color_d['h1'])}</span><span class="card-tag">7 Colors</span></div>
                        <p class="card-desc">{E(color_d['desc'])}</p>
                        <span class="dest-link-label" style="margin-top:0.75rem;">{E(lbl_read_guide)} {SVGS['arrow']}</span>
                    </div>
                </a>
            </div>
        </section>

        <section class="hub-section">
            <div class="companion-grid">
                <a class="companion-card" href="{gumroad_page_href}">
                    <span class="companion-card-meta">8 Packs · WAV</span>
                    <h3>{E(T[lang]['gumroad'][2])}</h3>
                    <p>{E(T[lang]['gumroad'][1])}</p>
                    <span class="dest-link-label">{E(lbl_store_cta)} {SVGS['arrow']}</span>
                </a>
                <a class="companion-card" href="{apple_page_href}">
                    <span class="companion-card-meta">17 Singles · 28 Color+Hz</span>
                    <h3>{E(T[lang]['apple-music'][2])}</h3>
                    <p>{E(T[lang]['apple-music'][1])}</p>
                    <span class="dest-link-label">Apple Music {SVGS['arrow']}</span>
                </a>
                <a class="companion-card" href="{app_page_href}">
                    <span class="companion-card-meta">Android · Offline</span>
                    <h3>{E(T[lang]['app'][2])}</h3>
                    <p>{E(T[lang]['app'][1])}</p>
                    <span class="dest-link-label">Google Play {SVGS['arrow']}</span>
                </a>
            </div>
        </section>

        <div class="cta-box">
            <h2>{E(lbl_store_cta)}</h2>
            <p>{E(d['tagline'])}</p>
            <div class="cta-row">
{cta_buttons}
            </div>
        </div>"""
    else:
        crumb_html = f'<nav class="crumb" aria-label="breadcrumb"><a href="{home_href}">VolpSound Hub</a> <span aria-hidden="true">/</span> <a href="{hub_href}">{E(nav_guides)}</a> <span aria-hidden="true">/</span> <span>{E(d["h1"])}</span></nav>'
        meta_bar = f"""            <div class="article-meta-bar">
                <span>{E(kicker_guides)}</span>
                <span>{E(lbl_updated)}: <time datetime="{BUILD_DATE}">{BUILD_DATE}</time></span>
                <span>{E(lbl_read_time)}</span>
            </div>"""

        if akey == "notch":
            bullets_html = "\n".join(f"                <li>{E(b)}</li>" for b in d["b1"])
            rows_html = []
            for idx, (band, bdesc) in enumerate(d["ranges"]):
                singles = " ".join(
                    f'<a class="freq-link" href="{u}" target="_blank" rel="noopener noreferrer">{hz_lbl}</a>'
                    for hz_lbl, u in BAND_LINKS[idx]
                )
                rows_html.append(f"""                        <tr>
                            <td><strong class="mono">{E(band)}</strong></td>
                            <td>{E(bdesc)}</td>
                            <td><div class="freq-strip" style="margin:0;">{singles}</div></td>
                        </tr>""")
            main_section = f"""            <h2>{E(d['h2_1'])}</h2>
            <p>{E(d['p1'])}</p>
            <ul>
{bullets_html}
            </ul>

            <h2>{E(d['h2_2'])}</h2>
            <p>{E(d['p2'])}</p>
            <div class="article-table-wrap">
                <table class="article-table">
                    <thead>
                        <tr>
                            <th>Hz</th>
                            <th>{E(lbl_col_use)}</th>
                            <th>Apple Music</th>
                        </tr>
                    </thead>
                    <tbody>
{chr(10).join(rows_html)}
                    </tbody>
                </table>
            </div>

            <h2>{E(d['h2_3'])}</h2>
            <p>{E(d['p3'])}</p>
            <ul>
                <li><a href="{E(gum('https://volpsound.gumroad.com/l/bdhtq', lang, 'article-notch'))}" target="_blank" rel="noopener noreferrer">4–11 kHz Loop Pack (19 WAVs · $7) &rarr;</a></li>
                <li><a href="{E(gum('https://volpsound.gumroad.com/l/oxpgry', lang, 'article-notch'))}" target="_blank" rel="noopener noreferrer">4.0–12.0 kHz Extended Pack (17 WAVs · $10) &rarr;</a></li>
                <li><a href="{E(gum('https://volpsound.gumroad.com/l/flkeeh', lang, 'article-notch'))}" target="_blank" rel="noopener noreferrer">11.5 &amp; 12.0 kHz High-Frequency Pack (6 WAVs · $4) &rarr;</a></li>
                <li><a href="{art_rel(lang, 'notch', lang, 'color')}">{E(ARTICLES_DATA[lang]['color']['h1'])} &rarr;</a></li>
            </ul>"""
            cta_med = "article-notch"
        else:  # color
            rows_html = []
            for code, cname, cchar, cuse in d["colors"]:
                hex_c = SWATCH_HEX[code]
                s_url = COLOR_SONG_LINKS[code]
                rows_html.append(f"""                        <tr>
                            <td><span class="swatch-dot" style="background:{hex_c};" aria-hidden="true"></span><strong>{E(cname)}</strong></td>
                            <td>{E(cchar)}</td>
                            <td>{E(cuse)} · <a href="{s_url}" target="_blank" rel="noopener noreferrer">6 kHz &#8599;</a></td>
                        </tr>""")
            main_section = f"""            <h2>{E(d['h2_1'])}</h2>
            <p>{E(d['p1'])}</p>
            <div class="article-table-wrap">
                <table class="article-table">
                    <thead>
                        <tr>
                            <th>{E(lbl_col_color)}</th>
                            <th>{E(lbl_col_char)}</th>
                            <th>{E(lbl_col_use)}</th>
                        </tr>
                    </thead>
                    <tbody>
{chr(10).join(rows_html)}
                    </tbody>
                </table>
            </div>

            <h2>{E(d['h2_2'])}</h2>
            <p>{E(d['p2'])}</p>

            <h2>{E(d['h2_3'])}</h2>
            <p>{E(d['p3'])}</p>
            <ul>
                <li><a href="{E(gum('https://volpsound.gumroad.com/l/uoymaj', lang, 'article-color'))}" target="_blank" rel="noopener noreferrer">1h &amp; 3h Long-Form Pack (5 WAVs · $9) &rarr;</a></li>
                <li><a href="{E(gum('https://volpsound.gumroad.com/l/mlkgtv', lang, 'article-color'))}" target="_blank" rel="noopener noreferrer">3.5-Min Seamless Loop Pack (9 WAVs · $5) &rarr;</a></li>
                <li><a href="{E(gum('https://volpsound.gumroad.com/l/wnuwyt', lang, 'article-color'))}" target="_blank" rel="noopener noreferrer">60s Everyday Ambient &amp; Color Pack (12 WAVs · $5) &rarr;</a></li>
                <li><a href="{art_rel(lang, 'color', lang, 'notch')}">{E(ARTICLES_DATA[lang]['notch']['h1'])} &rarr;</a></li>
            </ul>"""
            cta_med = "article-color"

        faqs_html = "\n".join(
            f"""                <details class="faq-item">
                    <summary>{E(q)}</summary>
                    <p>{E(a)}</p>
                </details>""" for q, a in d["faqs"]
        )
        if lang == "es":
            cta_buttons = f"""                    <a class="cta-btn primary" href="{E(play_utm(lang, cta_med))}" target="_blank" rel="noopener noreferrer">App Android (Google Play) {SVGS['arrow']}</a>
                    <a class="cta-btn secondary" href="{E(KINDLE_URL + '?utm_source=hub&utm_medium=' + cta_med + '&utm_campaign=guia_es')}" target="_blank" rel="noopener noreferrer">Guía 7 Noches ($2.99)</a>
                    <a class="cta-btn ghost" href="{E(gum(ALL_ACCESS_URL, lang, cta_med))}" target="_blank" rel="noopener noreferrer">{E(lbl_bundle_cta)}</a>"""
        else:
            cta_buttons = f"""                    <a class="cta-btn primary" href="{E(gum(FREE_URL, lang, cta_med))}" target="_blank" rel="noopener noreferrer">{E(lbl_free_cta)} {SVGS['arrow']}</a>
                    <a class="cta-btn secondary" href="{E(gum(ALL_ACCESS_URL, lang, cta_med))}" target="_blank" rel="noopener noreferrer">{E(lbl_bundle_cta)}</a>
                    <a class="cta-btn ghost" href="{apple_page_href}">Apple Music</a>"""

        body_html = f"""        <article class="article-body">
{meta_bar}
            <p>{E(d['lead'])}</p>

{main_section}

            <h2>{E(lbl_faq_h)}</h2>
            <div class="faq-list">
{faqs_html}
            </div>

            <div class="cta-box">
                <h3>{E(lbl_store_cta)}</h3>
                <p>{E(d['tagline'])}</p>
                <div class="cta-row">
{cta_buttons}
                </div>
            </div>
            <p class="disclaimer"><em>{E(DISC[lang])}</em></p>
        </article>"""

    # NO auto-lang redirect on article pages so Googlebot indexes all 16 languages directly.
    head = render_head(lang, "home", d["title"], d["desc"], url, pre, og_type=og_type, hreflang_urls=hreflang_urls)
    head = head.replace(
        "</head>",
        f"""    <script type="application/ld+json">
{article_jsonld(lang, akey)}
    </script>
</head>""",
    )
    container_cls = "container container-wide" if akey == "hub" else "container"
    return f"""{head}
<body>
    <div class="background-glow" aria-hidden="true"></div>
{render_top_nav(lang, 'home', pre, is_article=True, art_key=akey)}
    <main class="{container_cls}">
        <header class="profile-header">
            <div class="avatar-ring">
                <img src="{v(f'{pre}assets/volpsound-logo.webp')}" alt="VolpSound" width="72" height="72">
            </div>
            {crumb_html}
            <div class="title-wrapper">
                <h1>{E(d['h1'])}</h1>
            </div>
            <p class="tagline">{E(d['tagline'])}</p>
        </header>

{body_html}

{render_footer(lang, 'home', pre, include_lang_pills=True, art_key=akey)}
    </main>
    <script src="{v(f'{pre}links.js')}"></script>
</body>
</html>
"""


# ---------- 4 Legacy Article URLs (preserved with canonical pointing to new localized guides) ----------
LEGACY_ARTICLES = [
    {
        "file": "notched-sound-therapy-tinnitus-guide.html",
        "lang": "en",
        "target_akey": "notch",
        "title": "Acoustic Notch Filtering Guide (4–12 kHz) | VolpSound",
        "desc": "Updated guide: learn how acoustic notch filtering works across 4.0 to 12.0 kHz and why uncompressed WAV preserves narrow curves.",
        "h1": "How Acoustic Notch Filtering Works (4–12 kHz)",
        "tagline": "This guide moved to our updated 16-language acoustic reference.",
    },
    {
        "file": "color-noise-sleep-focus-tinnitus.html",
        "lang": "en",
        "target_akey": "color",
        "title": "White, Pink, Brown & Color Noise Guide | VolpSound",
        "desc": "Updated guide: compare white, pink, brown, green, blue, silver and violet noise for sleep, focus and sound masking.",
        "h1": "White, Pink, Brown & Color Noise Explained",
        "tagline": "This guide moved to our updated 16-language acoustic reference.",
    },
    {
        "file": "terapia-sonido-muesca-tinnitus-guia.html",
        "lang": "es",
        "target_akey": "notch",
        "title": "Guía de filtrado acústico notch (4–12 kHz) | VolpSound",
        "desc": "Guía actualizada: aprende cómo funciona el filtrado acústico notch entre 4.0 y 12.0 kHz y por qué usar WAV sin compresión.",
        "h1": "Cómo funciona el filtrado acústico notch (4–12 kHz)",
        "tagline": "Esta guía se actualizó en nuestra nueva sección de guías en 16 idiomas.",
    },
    {
        "file": "ruido-blanco-rosa-marron-verde-sueno-tinnitus.html",
        "lang": "es",
        "target_akey": "color",
        "title": "Ruido Blanco, Rosa, Marrón y Verde | VolpSound",
        "desc": "Guía actualizada: compara ruido blanco, rosa, marrón, verde, azul, plateado y violeta para dormir y concentrarte.",
        "h1": "Ruido Blanco, Rosa, Marrón y Verde",
        "tagline": "Esta guía se actualizó en nuestra nueva sección de guías en 16 idiomas.",
    },
]


def render_legacy_article(leg):
    lang = leg["lang"]
    pre = "../"
    target_url = art_url_of(lang, leg["target_akey"])
    target_rel = pre + art_path_of(lang, leg["target_akey"])
    d = ARTICLES_DATA[lang][leg["target_akey"]]
    lbl_read = COMMON_LABELS[lang][5]
    head = render_head(lang, "home", leg["title"], leg["desc"], target_url, pre, canonical_override=target_url, og_type="article")
    return f"""{head}
<body>
    <div class="background-glow" aria-hidden="true"></div>
{render_top_nav(lang, 'home', pre, is_article=True)}
    <main class="container">
        <header class="profile-header">
            <div class="avatar-ring">
                <img src="{v(f'{pre}assets/volpsound-logo.webp')}" alt="VolpSound" width="72" height="72">
            </div>
            <nav class="crumb" aria-label="breadcrumb"><a href="{pre}{path_of(lang, 'home')}">VolpSound Hub</a> <span aria-hidden="true">/</span> <a href="{hub_guides_href(lang, pre)}">{E(COMMON_LABELS[lang][0])}</a></nav>
            <div class="title-wrapper">
                <h1>{E(leg['h1'])}</h1>
            </div>
            <p class="tagline">{E(leg['tagline'])}</p>
        </header>

        <article class="article-body">
            <p>{E(d['lead'])}</p>
            <div class="cta-box">
                <h2>{E(d['h1'])}</h2>
                <p>{E(d['desc'])}</p>
                <div class="cta-row">
                    <a class="cta-btn primary" href="{target_rel}">{E(lbl_read)} {SVGS['arrow']}</a>
                    <a class="cta-btn secondary" href="{hub_guides_href(lang, pre)}">{E(COMMON_LABELS[lang][0])}</a>
                </div>
            </div>
            <p class="disclaimer"><em>{E(DISC[lang])}</em></p>
        </article>

{render_footer(lang, 'home', pre, include_lang_pills=False)}
    </main>
    <script src="{v(f'{pre}links.js')}"></script>
</body>
</html>
"""


def render_404():
    base_abs = f"/{REPO_NAME}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>404 | VolpSound Hub</title>
    <meta name="robots" content="noindex">
    <link rel="icon" href="{base_abs}/favicon.ico?v={ASSET_VERSION}" sizes="48x48">
    <link rel="stylesheet" href="{base_abs}/style.css?v={ASSET_VERSION}">
</head>
<body>
    <div class="spectrum-hairline" aria-hidden="true"></div>
    <main class="container" style="text-align:center; padding-top:5rem;">
        <div class="avatar-ring"><img src="{base_abs}/assets/volpsound-logo.webp?v={ASSET_VERSION}" alt="VolpSound" width="72" height="72"></div>
        <h1 class="hero-title" style="margin-top:0.5rem;">404</h1>
        <p class="bio" style="margin-inline:auto;">Page not found. Return to the official VolpSound directory.</p>
        <div class="cta-row center">
            <a class="cta-btn primary" href="{base_abs}/">VolpSound Hub</a>
            <a class="cta-btn secondary" href="{base_abs}/gumroad/">WAV Store</a>
            <a class="cta-btn ghost" href="{base_abs}/articles/">Guides</a>
            <a class="cta-btn ghost" href="{base_abs}/es/">Español</a>
        </div>
    </main>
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
            out.append(f"  <url>\n    <loc>{url_of(l, key)}</loc>\n    <lastmod>{BUILD_DATE}</lastmod>\n"
                       f"    <priority>{pr}</priority>\n{alts}\n  </url>")
    for akey in ART_KEYS:
        alts = "\n".join(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{art_url_of(l, akey)}"/>' for l, _ in LANGS)
        alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{art_url_of("en", akey)}"/>'
        for l, _ in LANGS:
            pr = "0.8" if akey == "hub" else "0.9"
            out.append(f"  <url>\n    <loc>{art_url_of(l, akey)}</loc>\n    <lastmod>{BUILD_DATE}</lastmod>\n"
                       f"    <priority>{pr}</priority>\n{alts}\n  </url>")
    out.append("</urlset>\n")
    return "\n".join(out)


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    n_hub = 0
    for key in PAGES:
        for lang, _ in LANGS:
            p = path_of(lang, key)
            if p:
                os.makedirs(p, exist_ok=True)
            out_file = os.path.join(p, "index.html") if p else "index.html"
            with open(out_file, "w", encoding="utf-8") as f:
                f.write(render_page(lang, key))
            n_hub += 1

    n_art = 0
    for akey in ART_KEYS:
        for lang, _ in LANGS:
            p = art_path_of(lang, akey)
            os.makedirs(p, exist_ok=True)
            with open(os.path.join(p, "index.html"), "w", encoding="utf-8") as f:
                f.write(render_localized_article(lang, akey))
            n_art += 1

    os.makedirs("articles", exist_ok=True)
    for leg in LEGACY_ARTICLES:
        with open(os.path.join("articles", leg["file"]), "w", encoding="utf-8") as f:
            f.write(render_legacy_article(leg))

    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sitemap())
    with open("robots.txt", "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n")
    with open("404.html", "w", encoding="utf-8") as f:
        f.write(render_404())
    open(".nojekyll", "w").close()
    print(f"OK: Generadas {n_hub} hub + {n_art} guías localizadas + {len(LEGACY_ARTICLES)} legacy con canonical = {n_hub + n_art} URLs canónicas en sitemap.xml (v={ASSET_VERSION})")
