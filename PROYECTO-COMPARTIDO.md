# PROYECTO COMPARTIDO (Co-Cerebro Antigravity ↔ Claude) — Nara Med Spa

## 1. Cerebro Activo y Rol
- **Proyecto:** Rediseño Web Multi-Página + Auditoría Crítica para **Nara Med Spa** (`naramedspa.com`)
- **Carpeta local del proyecto:** `E:\PROYECTOS-ANTIGRAVITY\nara-med-spa`
- **Repositorio GitHub / GitHub Pages activo:**
  - Repo: `https://github.com/AldahirEnciso/nara-med-spa-demo`
  - Prototipo en vivo: `https://aldahirenciso.github.io/nara-med-spa-demo/`
  - Auditoría en vivo: `https://aldahirenciso.github.io/nara-med-spa-demo/auditoria.html`
- **Turno actual:** **Revisión del cliente (Nara Med Spa)** / siguiente turno abierto (Antigravity o Claude según respuesta de Diana).

---

## 2. Plan y Estado de Tareas
- [x] Inspección exhaustiva de `https://naramedspa.com/` (API REST WP: 364 medios, 65 páginas, 5 videos, equipo médico, testimonios).
- [x] Reporte de puntos negativos y áreas de mejora (`auditoria.html`).
- [x] Arquitectura multi-página de 14 páginas + `auditoria.html` (15 archivos HTML en total).
- [x] Mega-Menú desplegable de 5 columnas con puente invisible (`::before`) y retardo `360ms` para que no se cierre al mover el cursor.
- [x] Simulador Anatómico Facial Interactivo (`#simulador-facial`) con 7 pines calibrados sobre el rostro y comparativa *"Si te lo realizas a tiempo vs. Si lo dejas pasar"*.
- [x] Comparador Arrastrable Real de Antes/Después (`Drag Slider`) que separa la mitad superior (`ANTES REAL`) y la mitad inferior (`DESPUÉS REAL`) de las fotos compuestas de Nara.
- [x] 7 Álbumes interactivos en modal con 55+ fotos reales agrupadas por procedimiento.
- [x] Calculadora interactiva de Paquetes, Promociones y Ahorro vs. San Diego y Cirugía (`#calculadora-paquetes`).
- [x] Mapa interactivo en vivo de Torre Norte Consultorio 505 (Zona Río) + Calculador de rutas desde Garita San Ysidro, Otay, Aeropuerto y Playas.
- [ ] **Pendiente para Claude:** Pulir detalles finales que pida el usuario y hacer `git commit` + `git push origin main` para actualizar automáticamente el link de GitHub Pages.

---

## 3. Bitácora de Cambios y Estructura de Archivos
Todos los archivos viven en `E:\PROYECTOS-ANTIGRAVITY\nara-med-spa`:

1. **Generador maestro en Python:**
   - `generate_site.py`: Script que genera de forma centralizada las 14 páginas del prototipo (compartiendo CSS, Mega-Menú, Footer, álbumes JSON de las 55+ fotos y widgets interactivos).
   - **Tip para Claude:** Si quieres hacer un cambio global (en el menú, estilos, colores, footer o widgets compartidos), edita `generate_site.py` y ejecuta `python generate_site.py`. Si quieres editar solo la auditoría, edita directamente `auditoria.html`.
2. **Páginas HTML generadas:**
   - `index.html` (Portada con Hero + Video Vimeo, Simulador Facial 7 zonas, Comparador Arrastrable, 7 Álbumes, Calculadora de Paquetes/Ahorro, Tarjetas de Subpáginas, Sueroterapia Destacada y Mapa Zona Río).
   - `auditoria.html` (Diagnóstico exclusivo de puntos negativos + puntos para mejorar de `naramedspa.com`).
   - `antes-y-despues.html` (Comparador arrastrable + los 7 álbumes completos desplegados con 55+ casos reales).
   - `sueroterapia.html` (Servicio destacado: los 7 sueros IV — NAD+, Glutatión, Biodefense, Stress Relief, Power Boost, Anti Aging y Vitamina C).
   - `servicio-labios.html` (Aumento y diseño de labios + video + comparador + 10 casos + FAQs).
   - `servicio-rinomodelacion.html` (Rinomodelación sin cirugía + video + comparador + 10 casos + FAQs).
   - `servicio-toxina-botulinica.html` (Botox, Baby Botox, Bruxismo, Sonrisa Gingival y Sudoración + video + 6 casos + FAQs).
   - `servicio-armonizacion-facial.html` (Armonización, Mandíbula, Mentón y Pómulos + video + 7 casos).
   - `servicio-pdrn-rejuvenecimiento.html` (ADN de Salmón PDRN, Ojeras, Colágeno e Hilos PDO + 6 casos).
   - `servicio-aparatologia.html` (Ultraformer HIFU, Láser CO2, Zeus RF y Soprano Titanium + video + 7 casos).
   - `servicio-piel-corporal.html` (Acné, Melasma, Glúteos sin cirugía con video Vimeo `1027023903`, Control de Peso Tirzepatida y Várices + 9 casos).
   - `servicio-cosmetologia.html` (Limpiezas faciales, masajes y moldeo corporal + video + galería).
   - `conocenos.html` (Historia, filosofía, equipo médico con Céd. Prof. `11777648` y galería de instalaciones en Torre Norte).
   - `blog.html` (4 artículos completos para SEO: PDRN, Labios, Rinomodelación y Toxina Botulínica).
   - `contacto.html` (Mapa interactivo en vivo + calculador de tiempo desde garitas + formulario que prellena WhatsApp `+52 663 206 1157`).

---

## 4. Cómo Publicar Cambios al Link Compartible
Después de hacer cualquier ajuste en `E:\PROYECTOS-ANTIGRAVITY\nara-med-spa`, basta con correr:
```bash
git add -A && git commit -m "Ajustes finales Claude" && git push origin main
```
En ~40 segundos se actualiza automáticamente `https://aldahirenciso.github.io/nara-med-spa-demo/`.

---

## 5. Turno Claude — 2026-11-24
- Artefacto **Diagnóstico** (21 fallas filtrables, evidencia, plan en 3 fases): https://claude.ai/artifact/Y8wd8th7ZQWSSneXJQ2iMS — fuente `_entregables/diagnostico-nara.html`.
- Artefacto **Prototipo para cliente** (14 páginas): https://claude.ai/artifact/AqFM6ZtCCsx2dDyw5HKbzA — se arma con `python build_artefacto.py` → `_artefacto/`.
  - El visor de artefactos bloquea imágenes externas e iframes: el script baja las 92 fotos a WebP locales (6.3 MB), cambia YouTube/Vimeo/mapa por tarjetas que abren en otra pestaña y `window.open` por enlace.
  - Los HTML originales y GitHub Pages no se tocaron. Tras regenerar con `generate_site.py`, correr `build_artefacto.py` y republicar.
- Ojo: mientras trabajaba apareció `build_claude_artifact.py` + `NARA-ARTEFACTO-CLAUDE-COMPLETO.html` (no son míos). Ese bundle deja las fotos apuntando a naramedspa.com, que el artefacto bloquea.
- Pendiente de validar con el usuario: precios de la calculadora (p. ej. $3,200–$4,800 MXN, $75,000 MXN cirugía) — confirmar que son reales de Nara antes de enviar.
- Sin commit/push en este turno.

---

## 6. Turno Antigravity — 2026-12-18
- **Respaldo previo:** commit `03d18fb` antes de editar (excluyendo `NARA-ARTEFACTO-CLAUDE-COMPLETO.html` y `_artefacto/` vía `.gitignore`).
- **Cambios aplicados en `generate_site.py` (+ `auditoria.html` L454 y `build_artefacto.py`):**
  - Ubicación global `Consultorio 505` → `Consultorio 101, Piso 1`; horario → `Lun–Vie 9:00 A.M.–7:00 P.M. | Sáb 9:00 A.M.–6:00 P.M.`
  - Equipo (`conocenos.html` en `.grid-3` de 6 tarjetas + `servicio-cosmetologia.html`): eliminada Leticia Calleja; agregadas Sherline González, Sherlyn Carballo y Karen Rangel con sus bios literales y fotos optimizadas en `assets/img/*.webp`.
  - Instalaciones: 7 fotos nuevas WebP (tarjeta destacada de Recepción + 6 cabinas en `.grid-3`), sin fotos antiguas del 505.
  - Catálogo (+21 / -4): quitado `Zeus` y 3 sueros (`Biodefense`, `Stress Relief`, `Anti Aging`, conservando `Megadosis Vitamina C`); agregados Picoláser + 7 equipos en Aparatología, 9 en Cosmetología, Hilos Lisos, Bolsas Subpalpebrales, Verrugas (Plasma Pen) y Péptidos Otesaly. Precios de calculadora intactos.
  - QA independiente (`APROBADO` 2.ª pasada): 0 errores consola/HTTP, 0 imágenes rotas, Mega-Menú sin recorte (`731px < 900px`), fachada Vimeo sin 401 y paridad SHA-256 con `_deploy_cf/`.
- **Pendiente (con cliente):** foto grupal nueva del equipo actual (provisionalmente se muestra Recepción 101), validar precios calculadora (`$3,200–$4,800` / `$75,000`) y fotos opcionales propias de equipos nuevos.
- **Publicado:** GitHub Pages (`main`) y Cloudflare Preview (`nara-med-spa-preview.abundiss-hub.workers.dev`). **Turno:** espera feedback del cliente.

---

## 7. Turno Antigravity — 2026-12-18 (Cierre de retratos de estudio y Vimeo)
- **Cambios en `generate_site.py` (+ 14 HTML regenerados y sincronizados a `_deploy_cf/` con paridad SHA-256):**
  - Unificados los 6 retratos del equipo en `conocenos.html` (`background:#F7F6FA;`, `object-fit:cover; object-position:50% 16%;`) reemplazando las 3 fotos con aro rosa (`Foto-Dra.-Steph-1.png`, `Foto-Moni.png`, `Foto-Saris.png`) por `equipo-dra-stephanie.webp`, `equipo-monica-casillas.webp` y `equipo-sara-aguirre.webp` (+ actualización de `equipo-karen-rangel.webp` y `equipo-sherlyn-carballo.webp`).
  - Actualizado el avatar circular de la Dra. Stephanie en el Hero de `index.html` a `assets/img/equipo-dra-stephanie.webp` (`object-position:50% 15%`), dejando intacto el Mapa Anatómico Facial.
  - Cambiado el enlace externo de Vimeo en `servicio-piel-corporal.html` por contenedor clic-para-incrustar (clic, `Enter` y `Espacio`) con póster `RellenoGluteos2-1.png`, botón `▶ Reproducir Aquí` e iframe `1027023903?color=C9A46A&title=0&byline=0&portrait=0&autoplay=1` (`allow="autoplay; fullscreen; picture-in-picture; clipboard-write"`).
- **QA independiente (`APROBADO` en escritorio 1440×900 y móvil 390×844 en vivo):** 0 errores consola/HTTP al cargar, 0 imágenes rotas, 0 URLs/fondos rosas obsoletos. Nota: tras inyectar el iframe en Chromium headless, `player.vimeo.com` devuelve HTTP 401/Cloudflare Turnstile (mismo caso que `1009728451` en `index.html`); validar reproducción real en navegador humano.
- **Publicado:** Cloudflare Preview (`49300e01-e093-4654-8ff6-a6bceed6483d`) y GitHub Pages (`main`). **Turno:** validación final de Diana/Nara.

---

## 8. Turno Antigravity — 2026-12-18 (Galería vertical 2:3, `servicios.html` y buscador global)
- **Respaldo previo:** commit `4211431` con las 7 fotos WebP verticales 2:3 (`832x1248`) retocadas de instalaciones.
- **Cambios exclusivamente en `generate_site.py` (+ 15 HTML regenerados y sincronizados a `_deploy_cf/` con paridad SHA-256):**
  - `conocenos.html`: `.card-img.portrait-facility`, `.facility-featured-card` y hero de recepción en vertical real `aspect-ratio: 2 / 3` (`object-fit: cover; object-position: center;`), conservando los 6 retratos del equipo con degradado rosa uniforme.
  - Navegación y Mega-Menú: **«Servicios y Tratamientos ▾»** ahora enlaza directo a `servicios.html` (hover en escritorio; primer toque abre acordeón y segundo navega en móvil); **Cosmetología Clínica →** clicable en Columna 4; botón principal **Ver Todos los Servicios →** en `.mega-footer` y enlace en footer.
  - Nueva página **`servicios.html`**: catálogo maestro de **57 tratamientos vigentes** (0 Zeus, 0 sueros eliminados) con buscador instantáneo, 7 chips de categoría + `Todos` y cotización directa por WhatsApp.
  - Buscador inteligente global (`NARA_SEARCH_INDEX`, 57 tratamientos + 12 páginas/equipo con sinónimos reales, normalizando acentos/mayúsculas) en `<dialog>` nativo (`Ctrl+K` / `Esc` único / botón lupa en las 15 páginas) y barra visible en `index.html` bajo el Hero.
- **QA independiente Playwright (`APROBADO`, 2.ª pasada tras corregir acordeón móvil B1, `Esc` con texto, margen simétrico `54px/54px` en `1440px` y ocultar doble `×` azul):** 0 errores consola/HTTP, 0 imágenes rotas, 0 overflow, 0 anclas rotas (69 URLs).
- **Publicado:** Cloudflare Preview (`8e3cf96e-86ea-4ecd-acca-7f0cf86340fd`) y GitHub Pages (`main`). **Turno:** revisión final de Diana/Nara.

---

## 9. Turno Antigravity — 2026-12-18 (Lista oficial de 82 precios, Organigrama y Comparador vertical)
- **Cambios exclusivamente en `generate_site.py` (+ 15 HTML regenerados y sincronizados a `_deploy_cf/` con paridad SHA-256):**
  - **Organigrama oficial (todo el sitio):** eliminada la etiqueta errónea `Directora Médica` de la Dra. Stephanie Flores en el video hero de `index.html` → **`Dra. Stephanie Flores · Médico Estético`**. En `conocenos.html`, agregado organigrama visual (`.org-chart-strip`) y reordenadas las 6 tarjetas: 1) **Lic. Mónica Casillas** (`Directora`), 2) **Dra. Stephanie Flores** (`Médico Estético · Céd. Prof. 11777648`), 3) **Sherlyne González** (`Cosmetóloga Cosmiatra`), 4) **Sherlyn Carballo** (`Masoterapeuta`), 5) **Karen Rangel** (`Enfermera`), 6) **Sara Aguirre** (`Recepcionista`). Actualizada ortografía `Sherlyne González` en todo el sitio (conservando `sherline` en sinónimos del buscador).
  - **Lista oficial de precios validada (82 conceptos MXN):** `servicios.html` ampliado de 57 a los **82 servicios y paquetes oficiales** en 8 categorías (incluyendo `Paquetes Especiales`: Duo Tensor `$7,100`, Post Quirúrgico `$12,000`, Hollywood Hydra Glow `$3,900`) con precios MXN/paquetes visibles también en el buscador global, las 8 subpáginas y `sueroterapia.html`.
  - **Calculadora (`#calculadora-paquetes`) y Simulador Facial (`#simulador-facial`):** actualizados al 100 % con precios oficiales (10 tarjetas en calculadora separando Marcaje Mandibular `$8,400` y Relleno de Mentón `$4,200`, Limpieza Facial Básica `$1,300`, Pure Eyes `$2,500`, Rino `$4,200`, Toxina `$3,200`, HIFU `$2,500`, CO2 `$5,300`, NAD+ `$2,300`, Labios `$4,200`; y las 7 zonas del simulador).
  - **Comparador Antes/Después vertical (`.ba-drag-viewport.is-vertical`):** corregidos `Hilos PDO / HIFU` (`Hilos-PDO.png`) y `Glúteos sin Cirugía` (`RellenoGluteos2-1.png`) con detección automática de collages lado-a-lado en proporción vertical `4:7` (`318×556`), manteniendo horizontal `16:10` para los casos arriba/abajo.
- **QA independiente Playwright (`APROBADO`, 1.ª pasada en 1440×900 y 390×844 sobre 7 páginas):** 0 errores consola/HTTP, 0 imágenes rotas, 0 overflow, 0 anclas rotas (94 URLs).
- **Publicado:** Cloudflare Preview (`bcd6dc0c-e07a-4ff9-b35b-ace642a57060`) y GitHub Pages (`main`). **Turno:** confirmación final del cliente.
