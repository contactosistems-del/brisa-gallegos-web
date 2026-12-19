# Brisa Gallegos A. — Sitio web

Sitio estático (HTML, CSS y JS sin dependencias). Propiedad de FLYMPUX LAB.

## Estructura
- `index.src.html` → plantilla editable.
- `build.py` → genera `index.html`, `robots.txt` y `sitemap.xml` con la URL final:
  `python3 build.py https://dominio-final`
- `img/`, `reel.mp4`, `favicon.png` → recursos.
- `data/` → trazos del mapa del Distrito 02 (cartografía INE).

## Publicar
- **Vercel:** importar el repositorio (Framework: Other, sin build, raíz `/`).
- **Cloudflare Pages:** conectar el repositorio (sin comando de build, carpeta `/`).

## Pendientes de validación con Brisa
- Trayectoria detallada (fechas, cargos, logros).
- Link exacto de Facebook y número de WhatsApp.
- Canal para recibir mensajes del formulario (hoy no envía y lo indica).
