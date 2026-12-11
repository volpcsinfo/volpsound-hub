# VolpSound Hub

Landings dedicadas e indexables (16 idiomas) que llevan a cada plataforma y a VolpSoundM.

URL: https://volpcsinfo.github.io/volpsound-hub/

| Página | Ruta | Destino principal |
|---|---|---|
| Home | `/` | VolpSoundM |
| Gumroad | `/gumroad/` | tienda Gumroad |
| App | `/app/` | Google Play |
| Apple Music | `/apple-music/` (Spotify y YouTube secundarios) | Apple Music |
| YouTube | `/youtube/` | canal de YouTube |

Idiomas: `/es/gumroad/`, `/de/app/`, etc. En las páginas en inglés se detecta el idioma del dispositivo y se redirige.

## Editar
Textos: `i18n.py`. Enlaces, productos y nombre del repo (`BASE_URL`): `build_hub.py`.
```bash
python build_hub.py
```
Regenera las 80 páginas, `sitemap.xml`, `robots.txt` y `404.html`.
