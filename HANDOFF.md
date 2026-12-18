# HANDOFF — Nara Med Spa (`E:\PROYECTOS-ANTIGRAVITY\nara-med-spa`)

- **Ruta del proyecto:** `E:\PROYECTOS-ANTIGRAVITY\nara-med-spa`
- **Instrucciones completas Co-Cerebro:** `E:\PROYECTOS-ANTIGRAVITY\nara-med-spa\PROYECTO-COMPARTIDO.md`
- **Estado actual (2026-12-18):** Aplicados todos los cambios solicitados por Diana (Consultorio 101 Piso 1, nuevo horario Lun–Vie 9–7 / Sáb 9–6, nuevo equipo con Sherline González, Sherlyn Carballo y Karen Rangel sin Leticia Calleja, 7 fotos WebP nuevas de instalaciones en `assets/img/`, +21 tratamientos y retiro de Zeus + 3 sueros). QA independiente aprobado en escritorio y móvil (0 errores consola/HTTP, 0 imágenes rotas, Mega-Menú calibrado).
- **Links en vivo actualizados:**
  - Preview cliente (Cloudflare): `https://nara-med-spa-preview.abundiss-hub.workers.dev/`
  - GitHub Pages: `https://aldahirenciso.github.io/nara-med-spa-demo/`
- **Pendientes con cliente:** (1) Foto grupal actualizada del equipo para reemplazar la provisional de Recepción en el hero de `conocenos.html`, (2) confirmar precios reales de la calculadora (`$3,200–$4,800 MXN` y `$75,000 MXN` cirugía), (3) fotos opcionales propias de equipos/tratamientos nuevos (Picoláser, Endoláser, Cámara Hiperbárica, etc.).
- **Siguiente paso:** Esperar validación de Diana/Nara y aplicar cualquier ajuste final en `generate_site.py` + `python generate_site.py` + copiar a `_deploy_cf/` + `npx wrangler deploy` + `git push`.
