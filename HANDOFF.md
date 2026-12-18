# HANDOFF — Nara Med Spa (`E:\PROYECTOS-ANTIGRAVITY\nara-med-spa`)

- **Ruta del proyecto:** `E:\PROYECTOS-ANTIGRAVITY\nara-med-spa`
- **Instrucciones completas Co-Cerebro:** `E:\PROYECTOS-ANTIGRAVITY\nara-med-spa\PROYECTO-COMPARTIDO.md`
- **Estado actual (2026-12-18):** Aplicados todos los cambios de Diana y cierre visual: Consultorio 101 Piso 1, horario Lun–Vie 9–7 / Sáb 9–6, 6 retratos del equipo unificados en estudio blanco (`#F7F6FA`, `object-position:50% 16%`) sin aros rosas, avatar de portada actualizado (`equipo-dra-stephanie.webp`, `50% 15%`), 7 fotos WebP de instalaciones, +21 tratamientos / -4 retirados, y reproductor clic-para-incrustar de Vimeo (`1027023903`) en `servicio-piel-corporal.html` (0 errores 401 al cargar; clic/`Enter`/`Espacio`). QA independiente `APROBADO` en vivo (escritorio y móvil).
- **Links en vivo actualizados:**
  - Preview cliente (Cloudflare, versión `49300e01-e093-4654-8ff6-a6bceed6483d`): `https://nara-med-spa-preview.abundiss-hub.workers.dev/`
  - GitHub Pages: `https://aldahirenciso.github.io/nara-med-spa-demo/`
- **Pendientes con cliente:** (1) Foto grupal actualizada del equipo para reemplazar la provisional de Recepción en el hero de `conocenos.html`, (2) confirmar precios reales de la calculadora (`$3,200–$4,800 MXN` y `$75,000 MXN` cirugía), (3) fotos opcionales propias de equipos/tratamientos nuevos (Picoláser, Endoláser, Cámara Hiperbárica, etc.), (4) confirmar en navegador real la reproducción de los dos embeds de Vimeo (`1009728451` y `1027023903`), ya que en Chromium headless Vimeo responde HTTP 401/Turnstile.
- **Siguiente paso:** Esperar validación de Diana/Nara y aplicar cualquier ajuste final en `generate_site.py` + `python generate_site.py` + sincronizar `_deploy_cf/` + `npx wrangler deploy` + `git push`.
