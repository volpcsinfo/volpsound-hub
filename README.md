# VolpSound Hub (GitHub Pages — 100% HTML, JS y CSS, sin npm)

Directorio oficial multilingüe de **VolpSound** en **16 idiomas** (con soporte RTL para árabe), optimizado para PC, tablet y celular.

## Estructura
- **80 páginas del hub**: 5 vistas (`inicio`, `gumroad`, `app`, `apple-music`, `youtube`) × 16 idiomas (`en, es, de, fr, it, pt, ja, ko, ar, tr, ru, nl, el, hi, zh, sv`).
- **48 guías editoriales en HTML puro**: 3 páginas (`articles/`, `articles/acoustic-notch-filtering-guide/`, `articles/color-noise-sleep-focus-guide/`) × 16 idiomas, sin redirección automática para indexación directa y rápida en Google Search Console (`Article`, `FAQPage`, `CollectionPage`, `BreadcrumbList` JSON-LD y `hreflang` recíproco).
- **4 URLs heredadas preservadas** en `articles/*.html` con `<link rel="canonical">` apuntando a las nuevas guías canónicas.
- **128 URLs canónicas** en `sitemap.xml` con `xhtml:link hreflang` recíproco.
- **Datos públicos y JS puro**: `catalog-data.js`, `i18n-views.js`, `views.js`, `links.js` y `style.css` (sin `npm` ni compilación para GitHub Pages).
- **Versionado de caché**: todos los CSS, JS, imágenes, favicons e imágenes Open Graph incluyen `?v=2026.12.31.2`.
- **Privacidad**: no se expone ninguna métrica privada (vistas, horas, CTR, impresiones, suscriptores ni ventas).

## Regenerar (opcional)
Si actualizas textos o enlaces en `i18n.py`, `articles_i18n.py` o `build_hub.py`, incrementa `ASSET_VERSION` en `build_hub.py` y ejecuta:

```bash
cd volpsound-hub-main
python3 build_hub.py
```

Luego sube el contenido de esta carpeta a tu repositorio de GitHub Pages (incluye `.nojekyll`, `sitemap.xml`, `robots.txt` y `404.html`).
