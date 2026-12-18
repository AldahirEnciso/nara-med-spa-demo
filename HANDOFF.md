# HANDOFF — Nara Med Spa (`E:\PROYECTOS-ANTIGRAVITY\nara-med-spa`)

- **Ruta del proyecto:** `E:\PROYECTOS-ANTIGRAVITY\nara-med-spa`
- **Instrucciones completas Co-Cerebro:** `E:\PROYECTOS-ANTIGRAVITY\nara-med-spa\PROYECTO-COMPARTIDO.md`
- **Estado actual (2026-12-18):** Sitio completo de **15 páginas** generado desde `generate_site.py` y sincronizado a `_deploy_cf/` (paridad SHA-256). Nuevas mejoras: 7 fotos verticales 2:3 retocadas de instalaciones mostradas íntegras sin recorte en `conocenos.html` (+ 6 retratos del equipo con degradado rosa uniforme), nueva página **`servicios.html`** (57 tratamientos vigentes con buscador y 7 chips de categoría + botón WhatsApp), enlace directo en navbar/mega-menú/footer (`Servicios y Tratamientos → servicios.html`, `Cosmetología Clínica →`), y **buscador inteligente global** (`NARA_SEARCH_INDEX` con sinónimos en `<dialog>` `Ctrl+K`/`Esc` en las 15 páginas + barra visible bajo el Hero en `index.html`). QA independiente Playwright `APROBADO` (2.ª pasada: 0 errores consola/HTTP, 0 imágenes rotas, 0 overflow, acordeón móvil 1.º/2.º toque y navbar simétrico).
- **Links en vivo actualizados:**
  - Preview cliente (Cloudflare, versión `8e3cf96e-86ea-4ecd-acca-7f0cf86340fd`): `https://nara-med-spa-preview.abundiss-hub.workers.dev/`
  - Catálogo nuevo en vivo: `https://nara-med-spa-preview.abundiss-hub.workers.dev/servicios.html`
  - GitHub Pages: `https://aldahirenciso.github.io/nara-med-spa-demo/`
- **Pendientes con cliente:** (1) Foto grupal actualizada del equipo para reemplazar la provisional de Recepción en el hero de `conocenos.html`, (2) confirmar precios reales de la calculadora (`$3,200–$4,800 MXN` y `$75,000 MXN` cirugía), (3) fotos opcionales propias de equipos/tratamientos nuevos (Picoláser, Endoláser, Cámara Hiperbárica, etc.), (4) confirmar en navegador real la reproducción de los dos embeds de Vimeo (`1009728451` y `1027023903`), ya que en Chromium headless Vimeo responde HTTP 401/Turnstile.
- **Siguiente paso:** Esperar validación de Diana/Nara y aplicar cualquier ajuste final en `generate_site.py` + `python generate_site.py` + sincronizar `_deploy_cf/` + `npx wrangler deploy` + `git push`.
