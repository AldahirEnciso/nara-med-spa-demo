# -*- coding: utf-8 -*-
import os
import json
import html as html_lib
from urllib.parse import quote

OUT_DIR = r"E:\PROYECTOS-ANTIGRAVITY\nara-med-spa"
os.makedirs(OUT_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# BASE DE DATOS REAL DE NARA MED SPA (Fotos, Videos, Álbumes Before/After, Servicios)
# ---------------------------------------------------------------------------

ALBUMS = {
    "labios": {
        "title": "Aumento y Diseño de Labios con Ácido Hialurónico",
        "short": "Aumento de Labios",
        "category": "Rellenos Faciales",
        "service_link": "servicio-labios.html",
        "desc": "Perfilado natural, hidratación profunda, corrección de asimetrías y técnica de Labios Rusos con ácido hialurónico certificado por COFEPRIS.",
        "photos": [
            ("https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Labios.png", "Aumento y Perfilado Labial · Caso Clínico 1"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Labios2.png", "Volumen e Hidratación con Ácido Hialurónico · Caso 2"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Rellenolabios.png", "Diseño y Proyección de Arco de Cupido · Caso 3"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Relleno-de-labios-sutil.png", "Relleno de Labios Sutil y Natural · Caso 4"),
            ("https://naramedspa.com/wp-content/uploads/2025/08/Resultados-labios-1.png", "Aumento de Volumen Labial · Caso 5"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Resultado-labios.png", "Hidratación y Definición de Contorno · Caso 6"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/resultado-horizontal.png", "Comparativa Horizontal Antes y Después · Caso 7"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Labios.png", "Armonía y Estructura Labial · Caso 8"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Labios2.png", "Volumen Equilibrado sin Cirugía · Caso 9"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Labios3.png", "Perfilado Ruso con Ácido Hialurónico · Caso 10"),
        ],
    },
    "rinomodelacion": {
        "title": "Rinomodelación sin Cirugía",
        "short": "Rinomodelación",
        "category": "Rellenos Faciales",
        "service_link": "servicio-rinomodelacion.html",
        "desc": "Corrección de giba dorsal, elevación de punta nasal y rectificación del perfil en 30 minutos mediante ácido hialurónico de alta densidad, sin quirófano.",
        "photos": [
            ("https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Rino.png", "Rinomodelación Perfil Completo · Caso Clínico 1"),
            ("https://naramedspa.com/wp-content/uploads/2025/08/Resultados-Rino.png", "Elevación de Punta y Rectificación de Dorso · Caso 2"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Rinomodelacion.png", "Armonización de Perfil Nasal · Caso 3"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Rinomodelacion2.png", "Corrección de Curvatura Nasal · Caso 4"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Rino-mujer.png", "Perfilado Nasal Femenino · Caso 5"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Rino.png", "Rinomodelación con Ácido Hialurónico · Caso 6"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Rino2.png", "Proyección de Punta Nasal · Caso 7"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Rino4.png", "Rectificación de Dorso sin Cirugía · Caso 8"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Rino5.png", "Resultado Inmediato en Consultorio · Caso 9"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Rino6.png", "Perfil Armónico Antes y Después · Caso 10"),
        ],
    },
    "toxina": {
        "title": "Toxina Botulínica (Botox y Baby Botox)",
        "short": "Toxina Botulínica (Botox)",
        "category": "Rejuvenecimiento",
        "service_link": "servicio-toxina-botulinica.html",
        "desc": "Prevención y eliminación de líneas de expresión en frente, entrecejo y patas de gallo, además de aplicación terapéutica en bruxismo y sonrisa gingival.",
        "photos": [
            ("https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Toxina.png", "Suavizado de Líneas de Frente y Entrecejo · Caso 1"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Toxina-botulinica-resultado.png", "Rejuvenecimiento de Tercio Superior · Caso 2"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Toxina-botulinica.png", "Eliminación de Arrugas Dinámicas · Caso 3"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Toxina-botulinica-1.png", "Aplicación Precisa de Toxina Botulínica · Caso 4"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Toxina2.png", "Control de Líneas Periocular y Frente · Caso 5"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Toxina23.png", "Resultado Natural sin Expresión Congelada · Caso 6"),
        ],
    },
    "armonizacion": {
        "title": "Armonización Facial, Contorno Mandibular, Mentón y Pómulos",
        "short": "Armonización y Mandíbula",
        "category": "Rellenos Faciales",
        "service_link": "servicio-armonizacion-facial.html",
        "desc": "Equilibrio integral de las facciones mediante marcaje mandibular, proyección de mentón, reposición de pómulos y ocultamiento de papada en mujeres y hombres.",
        "photos": [
            ("https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Marcaje.png", "Marcaje Mandibular y Definición de Ángulo · Caso 1"),
            ("https://naramedspa.com/wp-content/uploads/2024/10/Armonizacionfacial2.png", "Armonización Facial Integral (Nariz, Labios y Mentón) · Caso 2"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Armonizacion2.png", "Proyección de Mentón y Perfil Facial · Caso 3"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Marcaje-mujer.png", "Definición Mandibular Femenina · Caso 4"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Marcaje-hombre-1.png", "Marcaje Mandibular Masculino · Caso 5"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Lifting-hombre.png", "Relleno de Pómulos y Lifting Masculino · Caso 6"),
            ("https://naramedspa.com/wp-content/uploads/2024/10/Armonizacion-facial2.png", "Balance de Tercios Faciales · Caso 7"),
        ],
    },
    "ojeras": {
        "title": "Corrección de Ojeras y Rejuvenecimiento con ADN de Salmón (PDRN)",
        "short": "Ojeras y ADN de Salmón",
        "category": "Contorno de Ojos y Piel",
        "service_link": "servicio-pdrn-rejuvenecimiento.html",
        "desc": "Relleno de surco lagrimal con ácido hialurónico, enzimas Specific Periocular y bio-regeneración celular con polinucleótidos de ADN de salmón.",
        "photos": [
            ("https://naramedspa.com/wp-content/uploads/2024/10/Beforeafter_Relleno-de-ojeras.png", "Corrección de Hundimiento en Ojeras · Caso 1"),
            ("https://naramedspa.com/wp-content/uploads/2024/10/Relleno-de-ojeras2.png", "Iluminación y Relleno de Surco Lagrimal · Caso 2"),
            ("https://naramedspa.com/wp-content/uploads/2024/10/Ojeras.png", "Hidratación y Despigmentación Periocular · Caso 3"),
            ("https://naramedspa.com/wp-content/uploads/2025/12/REJUVENECIMIENTO-ADN-de-salmon.png", "Bio-regeneración Facial con ADN de Salmón (PDRN) · Caso 4"),
            ("https://naramedspa.com/wp-content/uploads/2025/12/REJUVENECIMIENTO-ADN-de-salmon-1.png", "Luminosidad y Textura con PDRN · Caso 5"),
            ("https://naramedspa.com/wp-content/uploads/2025/12/pure-eyes.png", "ADN de Salmón en Contorno de Ojos · Caso 6"),
        ],
    },
    "bioestimulacion": {
        "title": "Bioestimulación de Colágeno, Hilos Tensores PDO y Aparatología (HIFU / CO2)",
        "short": "Hilos PDO, Colágeno y HIFU",
        "category": "Rejuvenecimiento y Aparatología",
        "service_link": "servicio-aparatologia.html",
        "desc": "Combate la flacidez facial y corporal estimulando colágeno propio mediante Sculptra, Hidroxiapatita, Hilos PDO, Ultraformer HIFU y Láser CO2 Fraccionado.",
        "photos": [
            ("https://naramedspa.com/wp-content/uploads/2024/10/Hilos-PDO.png", "Lifting sin Cirugía con Hilos Tensores PDO · Caso 1"),
            ("https://naramedspa.com/wp-content/uploads/2024/10/Hilos-PDO2.png", "Reposicionamiento Facial con Hilos Espiculados · Caso 2"),
            ("https://naramedspa.com/wp-content/uploads/2024/10/Beforeafter_Sculptra.png", "Bioestimulación con Sculptra / Colágeno · Caso 3"),
            ("https://naramedspa.com/wp-content/uploads/2024/10/HIFU1.png", "Tensado Facial con Ultraformer HIFU · Caso 4"),
            ("https://naramedspa.com/wp-content/uploads/2024/10/HIFU2.png", "Reducción de Papada y Flacidez con HIFU · Caso 5"),
            ("https://naramedspa.com/wp-content/uploads/2024/09/Bioestimulacion-manos.png", "Rejuvenecimiento de Manos con Bioestimulación · Caso 6"),
            ("https://naramedspa.com/wp-content/uploads/2025/09/Captura-de-pantalla-2025-09-17-114025.png", "Rejuvenecimiento de Cuello sin Cirugía · Caso 7"),
        ],
    },
    "piel_corporal": {
        "title": "Control de Acné, Melasma, Várices y Remodelación Corporal (Glúteos)",
        "short": "Acné, Manchas, Várices y Glúteos",
        "category": "Piel y Corporal",
        "service_link": "servicio-piel-corporal.html",
        "desc": "Enzimas recombinantes para acné activo, súper despigmentante de melasma, escleroterapia de várices y aumento de glúteos sin cirugía.",
        "photos": [
            ("https://naramedspa.com/wp-content/uploads/2025/09/Control-de-acne.png", "Control Clínico de Acné con Enzimas Equilibrium · Caso 1"),
            ("https://naramedspa.com/wp-content/uploads/2025/09/Acne-2.png", "Recuperación de Textura y Brotes de Acné · Caso 2"),
            ("https://naramedspa.com/wp-content/uploads/2025/08/Resultados2.png", "Súper Despigmentante de Melasma y Manchas · Caso 3"),
            ("https://naramedspa.com/wp-content/uploads/2025/08/Resultados3.png", "Unificación de Tono Facial · Caso 4"),
            ("https://naramedspa.com/wp-content/uploads/2025/08/Resultados4.png", "Eliminación de Hiperpigmentación · Caso 5"),
            ("https://naramedspa.com/wp-content/uploads/2025/09/varices.png", "Eliminación de Várices y Arañitas Vasculares · Caso 6"),
            ("https://naramedspa.com/wp-content/uploads/2024/10/RellenoGluteos2-1.png", "Aumento y Proyección de Glúteos con Ácido Hialurónico · Caso 7"),
            ("https://naramedspa.com/wp-content/uploads/2024/10/RellenoGluteosss.png", "Remodelación de Glúteos sin Cirugía · Caso 8"),
            ("https://naramedspa.com/wp-content/uploads/2024/10/Celulitis.png", "Tratamiento Corporal Anti-Celulitis · Caso 9"),
        ],
    },
}

SHARED_CSS = """
    :root {
      --bg-ivory: #FAF6F3;
      --bg-blush: #F7E7E5;
      --bg-dark: #6B4346;
      --bg-dark-card: #7A4D51;
      --rose-primary: #BF8A8E;
      --rose-deep: #9C6868;
      --terracotta: #BC5D54;
      --gold: #C9A46A;
      --gold-light: #E6C994;
      --text-main: #2A2220;
      --text-muted: #6E6560;
      --text-light: #F9F5F2;
      --border-soft: rgba(191, 138, 142, 0.25);
      --border-gold: rgba(201, 164, 106, 0.38);
      --shadow-lux: 0 20px 50px rgba(29, 22, 24, 0.08);
      --shadow-hover: 0 28px 65px rgba(150, 83, 88, 0.18);
      --radius-xl: 28px;
      --radius-lg: 20px;
      --radius-md: 14px;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    html { scroll-behavior: smooth; }
    body {
      font-family: 'Montserrat', sans-serif;
      background-color: var(--bg-ivory);
      color: var(--text-main);
      line-height: 1.65;
      overflow-x: hidden;
    }
    h1, h2, h3, h4, .serif {
      font-family: 'Montserrat', sans-serif;
      font-weight: 600;
      letter-spacing: -0.01em;
    }
    .script {
      font-family: 'Moon Dance', cursive;
      font-weight: 400;
      font-style: normal;
      letter-spacing: 0;
      line-height: 1.1;
    }

    /* BARRA DE PROGRESO DE LECTURA */
    .scroll-progress {
      position: fixed;
      top: 0;
      left: 0;
      height: 3px;
      background: linear-gradient(90deg, var(--rose-primary), var(--gold), #fff);
      width: 0%;
      z-index: 99999;
      transition: width 0.1s ease;
    }

    /* TOPBAR */
    .topbar {
      background: var(--bg-dark);
      color: #e9dfd9;
      font-size: 0.79rem;
      padding: 9px 24px;
      border-bottom: 1px solid rgba(201, 164, 106, 0.22);
    }
    .topbar-inner {
      max-width: 1340px;
      margin: 0 auto;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
    }
    .topbar-badges { display: flex; align-items: center; gap: 18px; flex-wrap: wrap; }
    .topbar-badges span { display: inline-flex; align-items: center; gap: 6px; }
    .gold-dot { width: 6px; height: 6px; border-radius: 50%; background: var(--gold); display: inline-block; box-shadow: 0 0 8px var(--gold); }
    .topbar-links { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; }
    .topbar-links a { color: var(--gold-light); text-decoration: none; font-weight: 600; }

    /* NAVBAR + MEGA MENU CON PUENTE INVISIBLE (NUNCA SE CIERRA AL MOVER EL MOUSE) */
    .navbar {
      position: sticky;
      top: 0;
      z-index: 3000;
      background: rgba(133, 86, 90, 0.97);
      backdrop-filter: blur(18px);
      -webkit-backdrop-filter: blur(18px);
      border-bottom: 1px solid rgba(201, 164, 106, 0.3);
      box-shadow: 0 12px 34px rgba(0, 0, 0, 0.28);
    }
    .nav-container {
      max-width: 1380px;
      margin: 0 auto;
      padding: 0 24px;
      min-height: 76px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      position: relative;
    }
    .brand-logo { display: flex; align-items: center; text-decoration: none; padding: 10px 0; }
    .brand-logo img { height: 50px; width: auto; object-fit: contain; transition: transform 0.3s ease; }
    .brand-logo:hover img { transform: scale(1.04); }
    .nav-links {
      display: flex;
      align-items: stretch;
      gap: 12px;
      list-style: none;
      min-height: 76px;
    }
    .nav-item {
      position: relative;
      display: flex;
      align-items: center;
    }
    .nav-item.has-mega { position: static; }
    .nav-link {
      text-decoration: none;
      color: #f6efec;
      font-size: 0.83rem;
      font-weight: 600;
      padding: 24px 3px;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      cursor: pointer;
      transition: color 0.2s;
      background: none;
      border: none;
      font-family: inherit;
      white-space: nowrap;
    }
    .nav-actions {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-shrink: 0;
    }
    .nav-actions .btn {
      padding: 11px 18px;
      font-size: 0.83rem;
      white-space: nowrap;
    }
    .nav-search-btn {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      height: 40px;
      padding: 0 11px;
      border-radius: 999px;
      border: 1px solid rgba(201, 164, 106, 0.5);
      background: rgba(255, 255, 255, 0.08);
      color: #f6efec;
      font-family: inherit;
      font-size: 0.82rem;
      font-weight: 600;
      cursor: pointer;
      white-space: nowrap;
      transition: background 0.2s ease, border-color 0.2s ease, color 0.2s ease, transform 0.2s ease;
    }
    .nav-search-btn:hover {
      background: rgba(201, 164, 106, 0.2);
      border-color: var(--gold-light);
      color: #fff;
      transform: translateY(-1px);
    }
    .nav-search-btn svg { width: 15px; height: 15px; flex-shrink: 0; }
    .nav-kbd {
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 0.66rem;
      font-weight: 700;
      padding: 2px 6px;
      border-radius: 6px;
      background: rgba(0, 0, 0, 0.22);
      border: 1px solid rgba(255, 255, 255, 0.18);
      color: var(--gold-light);
      letter-spacing: 0.02em;
    }
    @media (max-width: 1280px) {
      .nav-kbd { display: none; }
      .nav-links { gap: 10px; }
      .nav-link { font-size: 0.81rem; }
    }
    .nav-link:hover, .nav-link.active { color: var(--gold-light); }
    .nav-caret { font-size: 0.7rem; transition: transform 0.25s ease; color: var(--gold); }
    .has-mega.open .nav-caret, .nav-item.dropdown-open .nav-caret { transform: rotate(180deg); }

    /* MEGA MENU PANEL CON PUENTE INVISIBLE Y RETARDO DE CIERRE */
    .mega-menu {
      position: absolute;
      top: 100%;
      left: 24px;
      right: 24px;
      width: auto;
      max-width: 1292px;
      max-height: calc(100vh - 185px);
      overflow-y: auto;
      overscroll-behavior: contain;
      margin: 0 auto;
      transform: translateY(8px);
      background: var(--bg-dark-card);
      border: 1.5px solid var(--border-gold);
      border-radius: 0 0 22px 22px;
      padding: 18px 22px;
      box-shadow: 0 36px 90px rgba(0, 0, 0, 0.88);
      opacity: 0;
      visibility: hidden;
      pointer-events: none;
      transition: opacity 0.22s ease, transform 0.22s ease, visibility 0.22s;
      z-index: 9999;
    }
    /* Puente invisible de 24px hacia arriba para que el mouse jamás pierda el foco */
    .mega-menu::before {
      content: "";
      position: absolute;
      top: -24px;
      left: 0;
      right: 0;
      height: 26px;
      background: transparent;
    }
    .has-mega.open .mega-menu {
      opacity: 1;
      visibility: visible;
      pointer-events: auto;
      transform: translateY(0px);
    }
    .mega-grid {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 14px;
    }
    .mega-col {
      background: rgba(255, 255, 255, 0.025);
      border: 1px solid rgba(255, 255, 255, 0.06);
      border-radius: 14px;
      padding: 12px 13px;
      transition: border-color 0.25s ease, background 0.25s ease;
    }
    .mega-col:hover {
      border-color: rgba(201, 164, 106, 0.45);
      background: rgba(255, 255, 255, 0.045);
    }
    .mega-col-title {
      font-family: 'Montserrat', sans-serif;
      font-size: 0.98rem;
      color: var(--gold-light);
      margin-bottom: 6px;
      padding-bottom: 6px;
      border-bottom: 1px solid rgba(201, 164, 106, 0.25);
      display: flex;
      align-items: center;
      justify-content: space-between;
      text-decoration: none;
    }
    .mega-col-title:hover { color: #fff; }
    .mega-subhead {
      font-size: 0.69rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--rose-primary);
      font-weight: 800;
      margin: 7px 0 4px;
      display: block;
    }
    a.mega-subhead-link {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      text-decoration: none;
      color: #f0b8bc;
      border-bottom: 1px solid rgba(201, 164, 106, 0.35);
      padding-bottom: 2px;
      transition: color 0.2s ease, border-color 0.2s ease, transform 0.2s ease;
    }
    a.mega-subhead-link:hover {
      color: var(--gold-light);
      border-color: var(--gold-light);
      transform: translateX(3px);
    }
    .mega-list { list-style: none; }
    .mega-list li { margin-bottom: 2px; }
    .mega-list a {
      color: #dfd4d6;
      text-decoration: none;
      font-size: 0.78rem;
      line-height: 1.35;
      display: flex;
      align-items: center;
      gap: 5px;
      padding: 2px 6px;
      border-radius: 7px;
      transition: all 0.18s ease;
    }
    .mega-list a:hover {
      color: var(--gold-light);
      background: rgba(201, 164, 106, 0.14);
      transform: translateX(4px);
    }
    .mega-footer {
      margin-top: 12px;
      padding-top: 10px;
      border-top: 1px solid rgba(255, 255, 255, 0.08);
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
    }

    /* DROPDOWN SIMPLE PARA ANTES Y DESPUÉS CON PUENTE INVISIBLE */
    .dropdown-menu {
      position: absolute;
      top: 100%;
      left: 0;
      min-width: 295px;
      background: var(--bg-dark-card);
      border: 1.5px solid var(--border-gold);
      border-radius: 0 0 16px 16px;
      padding: 14px;
      box-shadow: 0 24px 60px rgba(0,0,0,0.65);
      opacity: 0;
      visibility: hidden;
      pointer-events: none;
      transform: translateY(8px);
      transition: all 0.2s ease;
      z-index: 9999;
      list-style: none;
    }
    .dropdown-menu::before {
      content: "";
      position: absolute;
      top: -20px;
      left: 0;
      right: 0;
      height: 22px;
      background: transparent;
    }
    .nav-item.dropdown-open .dropdown-menu,
    .nav-item.has-dropdown:hover .dropdown-menu {
      opacity: 1;
      visibility: visible;
      pointer-events: auto;
      transform: translateY(0px);
    }
    .dropdown-menu li a {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 9px 12px;
      color: #e9dfe1;
      text-decoration: none;
      font-size: 0.85rem;
      border-radius: 10px;
      transition: background 0.2s, color 0.2s;
    }
    .dropdown-menu li a:hover {
      background: rgba(201, 164, 106, 0.16);
      color: var(--gold-light);
    }

    /* BOTONES CON EFECTO SHIMMER */
    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      padding: 13px 26px;
      border-radius: 999px;
      font-weight: 700;
      font-size: 0.89rem;
      text-decoration: none;
      cursor: pointer;
      border: none;
      transition: all 0.28s cubic-bezier(0.22, 1, 0.36, 1);
      font-family: inherit;
      position: relative;
      overflow: hidden;
    }
    .btn::after {
      content: "";
      position: absolute;
      top: 0;
      left: -100%;
      width: 60%;
      height: 100%;
      background: linear-gradient(90deg, transparent, rgba(255,255,255,0.28), transparent);
      transform: skewX(-20deg);
      transition: left 0.6s ease;
    }
    .btn:hover::after { left: 140%; }
    .btn-primary {
      background: linear-gradient(135deg, #b8777c 0%, #8e4c51 100%);
      color: #fff;
      box-shadow: 0 10px 25px rgba(150, 83, 88, 0.32);
    }
    .btn-primary:hover { transform: translateY(-2px); box-shadow: 0 15px 32px rgba(150, 83, 88, 0.45); }
    .btn-gold {
      background: linear-gradient(135deg, #d7b47c 0%, #b0884a 100%);
      color: #161113;
      box-shadow: 0 10px 25px rgba(201, 164, 106, 0.3);
    }
    .btn-gold:hover { transform: translateY(-2px); box-shadow: 0 16px 34px rgba(201, 164, 106, 0.48); }
    .btn-outline {
      background: rgba(255, 255, 255, 0.85);
      color: var(--text-main);
      border: 1.5px solid var(--rose-primary);
    }
    .btn-outline:hover { background: var(--rose-deep); color: #fff; border-color: var(--rose-deep); }

    /* COMPONENTES GENERALES */
    .section { padding: 84px 24px; position: relative; }
    .container { max-width: 1320px; margin: 0 auto; }
    .eyebrow {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 6px 15px;
      border-radius: 999px;
      background: rgba(191, 138, 142, 0.16);
      border: 1px solid rgba(191, 138, 142, 0.4);
      color: var(--rose-deep);
      font-size: 0.77rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      margin-bottom: 16px;
    }
    .section-head {
      text-align: center;
      max-width: 780px;
      margin: 0 auto 48px;
    }
    .section-head h1, .section-head h2 {
      font-size: clamp(2.1rem, 3.6vw, 3.3rem);
      line-height: 1.12;
      margin-bottom: 14px;
    }
    .section-head p { color: var(--text-muted); font-size: 1.02rem; }

    /* HERO SUBPÁGINAS */
    .page-hero {
      background: radial-gradient(circle at top right, #9C6868 0%, #6B4346 70%);
      color: #fff;
      padding: 68px 24px 74px;
      border-bottom: 1px solid var(--border-gold);
      position: relative;
      overflow: hidden;
    }
    .breadcrumb {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 0.82rem;
      color: var(--gold-light);
      margin-bottom: 16px;
      flex-wrap: wrap;
    }
    .breadcrumb a { color: #d8c8ca; text-decoration: none; }
    .breadcrumb a:hover { color: var(--gold-light); }

    /* TARJETAS Y GRIDS CON ANIMACIÓN TILT / HOVER */
    .grid-3 { display: grid; grid-template-columns: repeat(auto-fill, minmax(330px, 1fr)); gap: 26px; }
    .grid-4 { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 22px; }
    .card {
      background: #fff;
      border-radius: var(--radius-lg);
      overflow: hidden;
      border: 1px solid var(--border-soft);
      box-shadow: var(--shadow-lux);
      display: flex;
      flex-direction: column;
      transition: transform 0.35s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.35s ease, border-color 0.35s ease;
    }
    .card:hover {
      transform: translateY(-7px);
      box-shadow: var(--shadow-hover);
      border-color: var(--gold);
    }
    .card-img {
      position: relative;
      height: 240px;
      overflow: hidden;
      background: #1e1618;
    }
    .card-img img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.65s ease;
    }
    .card:hover .card-img img { transform: scale(1.07); }
    .card-img.portrait-team { height: 350px; background: #F7F6FA; }
    .card-img.portrait-team img { object-fit: cover; object-position: 50% 16%; }
    .card-img.portrait-facility {
      aspect-ratio: 2 / 3;
      height: auto;
      background: var(--bg-blush);
    }
    .card-img.portrait-facility img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center;
    }
    .facility-featured-card {
      display: grid;
      grid-template-columns: minmax(280px, 360px) 1fr;
      align-items: stretch;
      margin-bottom: 28px;
    }
    .card-img.portrait-facility-featured {
      aspect-ratio: 2 / 3;
      height: auto;
      min-height: 0;
      max-height: none;
      background: var(--bg-blush);
    }
    .card-img.portrait-facility-featured img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center;
    }
    .conocenos-hero-photo {
      width: 100%;
      max-width: 340px;
      aspect-ratio: 2 / 3;
      margin-left: auto;
      border-radius: 24px;
      overflow: hidden;
      border: 3px solid var(--border-gold);
      background: var(--bg-blush);
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.25);
    }
    .conocenos-hero-photo img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center;
      display: block;
    }
    .card-img.portrait-logo img { object-position: center 22%; }
    .card-badge {
      position: absolute;
      top: 14px;
      left: 14px;
      background: rgba(107, 67, 70, 0.88);
      color: var(--gold-light);
      padding: 5px 13px;
      border-radius: 999px;
      font-size: 0.73rem;
      font-weight: 700;
      letter-spacing: 0.05em;
      text-transform: uppercase;
      border: 1px solid rgba(201,164,106,0.4);
    }
    .card-body { padding: 24px; display: flex; flex-direction: column; flex: 1; }
    .card-body h3 { font-size: 1.5rem; margin-bottom: 8px; line-height: 1.2; color: var(--text-main); }
    .card-body p { font-size: 0.91rem; color: var(--text-muted); margin-bottom: 16px; flex: 1; }

    /* =======================================================================
       WIDGET 1: DESLIZADOR INTERACTIVO ANTES / DESPUÉS REAL (SEPARA ANTES ARRIBA Y DESPUÉS ABAJO EN 2 CAPAS SUPERPUESTAS)
       ======================================================================= */
    .ba-interactive-wrap {
      background: var(--bg-dark-card);
      border: 1.5px solid var(--border-gold);
      border-radius: 26px;
      padding: 32px;
      color: #fff;
      box-shadow: 0 28px 70px rgba(0,0,0,0.28);
    }
    .ba-stage-grid {
      display: grid;
      grid-template-columns: 1.08fr 0.92fr;
      gap: 34px;
      align-items: center;
    }
    .ba-drag-viewport {
      position: relative;
      width: 100%;
      aspect-ratio: 16 / 10;
      max-height: 430px;
      border-radius: 20px;
      overflow: hidden;
      user-select: none;
      background: #0d0a0b;
      border: 2px solid rgba(201,164,106,0.55);
      box-shadow: 0 20px 50px rgba(0,0,0,0.45);
    }
    .ba-layer-after, .ba-layer-before {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      overflow: hidden;
    }
    /* Las fotos Beforeafter_*.png de Nara tienen la mitad superior = ANTES y la mitad inferior = DESPUÉS.
       Con height:200% mostramos exactamente la mitad inferior en la capa DESPUÉS y la mitad superior en la capa ANTES,
       para que al arrastrar la barra horizontalmente se transforme de verdad el ANTES en el DESPUÉS real */
    .ba-layer-after img {
      position: absolute;
      top: -96%;
      left: 0;
      width: 100%;
      height: 196%;
      object-fit: cover;
      display: block;
      pointer-events: none;
    }
    .ba-layer-before {
      clip-path: inset(0 50% 0 0);
    }
    .ba-layer-before img {
      position: absolute;
      top: 0%;
      left: 0;
      width: 100%;
      height: 196%;
      object-fit: cover;
      display: block;
      pointer-events: none;
    }
    .ba-divider-line {
      position: absolute;
      top: 0;
      bottom: 0;
      left: 50%;
      width: 3px;
      background: var(--gold-light);
      box-shadow: 0 0 15px rgba(201,164,106,0.9);
      transform: translateX(-50%);
      pointer-events: none;
      z-index: 5;
    }
    .ba-handle-circle {
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
      width: 52px;
      height: 52px;
      border-radius: 50%;
      background: linear-gradient(135deg, #e6c994, #b0884a);
      color: #140f11;
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 900;
      font-size: 1.05rem;
      box-shadow: 0 8px 25px rgba(0,0,0,0.55);
      border: 3px solid #fff;
      pointer-events: none;
      z-index: 6;
    }
    .ba-range-input {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      opacity: 0;
      cursor: ew-resize;
      z-index: 10;
    }
    .ba-tag-pill {
      position: absolute;
      top: 14px;
      padding: 6px 14px;
      border-radius: 999px;
      font-size: 0.74rem;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      z-index: 4;
      pointer-events: none;
    }
    .ba-tag-left { left: 14px; background: rgba(107,67,70,0.88); color: #e2d5d7; border: 1px solid rgba(255,255,255,0.2); }
    .ba-tag-right { right: 14px; background: rgba(201,164,106,0.92); color: #140f11; }

    /* =======================================================================
       WIDGET 2: SIMULADOR Y MAPA FACIAL INTERACTIVO (HOTSPOTS ANATÓMICOS)
       ======================================================================= */
    .face-simulator-grid {
      display: grid;
      grid-template-columns: 0.95fr 1.05fr;
      gap: 38px;
      align-items: center;
      background: #fff;
      border: 1.5px solid var(--border-soft);
      border-radius: 28px;
      padding: 36px;
      box-shadow: var(--shadow-lux);
    }
    .face-map-stage {
      position: relative;
      border-radius: 24px;
      overflow: hidden;
      background: linear-gradient(180deg, #8A5B5E 0%, #6B4346 100%);
      aspect-ratio: 4 / 4.5;
      border: 2px solid var(--border-gold);
      box-shadow: 0 22px 55px rgba(0,0,0,0.22);
    }
    .face-map-stage img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center top;
      opacity: 0.92;
      transition: transform 0.6s ease;
    }
    .hotspot-pin {
      position: absolute;
      width: 34px;
      height: 34px;
      border-radius: 50%;
      background: var(--gold);
      color: #140f11;
      border: 2.5px solid #fff;
      font-weight: 800;
      font-size: 0.8rem;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transform: translate(-50%, -50%);
      box-shadow: 0 6px 18px rgba(0,0,0,0.45);
      transition: all 0.25s ease;
      z-index: 5;
    }
    .hotspot-pin::after {
      content: "";
      position: absolute;
      inset: -7px;
      border-radius: 50%;
      border: 2px solid var(--gold-light);
      animation: pulsePin 2s infinite;
    }
    .hotspot-pin:hover, .hotspot-pin.active {
      background: var(--rose-deep);
      color: #fff;
      transform: translate(-50%, -50%) scale(1.22);
      z-index: 8;
    }
    @keyframes pulsePin {
      0% { transform: scale(0.85); opacity: 0.9; }
      100% { transform: scale(1.55); opacity: 0; }
    }

    /* =======================================================================
       WIDGET 3: CALCULADORA DE PAQUETES, VALOR Y AHORRO VS SAN DIEGO / CIRUGÍA
       ======================================================================= */
    .calc-box {
      background: radial-gradient(circle at top right, #9C6868 0%, #6B4346 75%);
      border: 1.5px solid var(--border-gold);
      border-radius: 28px;
      padding: 40px;
      color: #fff;
      box-shadow: 0 28px 75px rgba(0,0,0,0.35);
    }
    .calc-grid {
      display: grid;
      grid-template-columns: 1.15fr 0.85fr;
      gap: 34px;
      align-items: start;
    }
    .treat-toggle-list {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
      gap: 12px;
    }
    .treat-check-card {
      background: rgba(255,255,255,0.05);
      border: 1.5px solid rgba(255,255,255,0.12);
      border-radius: 16px;
      padding: 14px 16px;
      cursor: pointer;
      transition: all 0.22s ease;
      display: flex;
      flex-direction: column;
      gap: 4px;
    }
    .treat-check-card:hover {
      border-color: rgba(201,164,106,0.5);
      background: rgba(255,255,255,0.08);
    }
    .treat-check-card.selected {
      background: linear-gradient(135deg, rgba(201,164,106,0.22), rgba(191,138,142,0.18));
      border-color: var(--gold-light);
      box-shadow: 0 10px 25px rgba(0,0,0,0.3);
    }
    .calc-summary-panel {
      background: var(--bg-dark);
      border: 1.5px solid var(--border-gold);
      border-radius: 22px;
      padding: 28px;
      position: sticky;
      top: 100px;
    }

    /* ANIMACIONES DE SCROLL REVEAL */
    .reveal-up {
      opacity: 0;
      transform: translateY(26px);
      transition: opacity 0.6s cubic-bezier(0.22, 1, 0.36, 1), transform 0.6s cubic-bezier(0.22, 1, 0.36, 1);
    }
    .reveal-up.in-view {
      opacity: 1;
      transform: translateY(0);
    }

    /* MODAL LIGHTBOX */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(11, 8, 9, 0.92);
      backdrop-filter: blur(10px);
      z-index: 99999;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 24px;
    }
    .modal-backdrop.open { display: flex; }
    .modal-content {
      max-width: 1020px;
      width: 100%;
      max-height: 90vh;
      overflow-y: auto;
      background: #1a1315;
      border: 1px solid var(--border-gold);
      border-radius: 24px;
      position: relative;
      padding: 28px;
      color: #fff;
      box-shadow: 0 30px 90px rgba(0,0,0,0.7);
    }
    .modal-close {
      position: sticky;
      top: 6px;
      float: right;
      z-index: 10;
      width: 42px;
      height: 42px;
      border-radius: 50%;
      background: rgba(0,0,0,0.8);
      color: #fff;
      border: 1px solid rgba(255,255,255,0.35);
      font-size: 1.2rem;
      cursor: pointer;
    }

    /* FOOTER */
    footer {
      background: var(--bg-dark);
      color: #F1E4E2;
      padding: 70px 24px 36px;
      border-top: 1px solid rgba(201, 164, 106, 0.25);
    }
    .footer-grid {
      max-width: 1320px;
      margin: 0 auto;
      display: grid;
      grid-template-columns: 1.3fr 1fr 1fr 1.1fr;
      gap: 34px;
      margin-bottom: 44px;
    }
    .footer-col h4 { font-size: 1.4rem; color: #fff; margin-bottom: 14px; }
    .footer-col ul { list-style: none; }
    .footer-col ul li { margin-bottom: 9px; font-size: 0.87rem; }
    .footer-col a { color: #F1E4E2; text-decoration: none; transition: color 0.2s; }
    .footer-col a:hover { color: var(--gold-light); }

    .wa-float {
      position: fixed;
      bottom: 24px;
      right: 24px;
      z-index: 2900;
      background: #25D366;
      color: #fff;
      text-decoration: none;
      padding: 14px 22px;
      border-radius: 999px;
      font-weight: 800;
      font-size: 0.9rem;
      display: inline-flex;
      align-items: center;
      gap: 10px;
      box-shadow: 0 14px 32px rgba(37, 211, 102, 0.38);
      transition: transform 0.25s ease;
    }
    .wa-float:hover { transform: translateY(-4px); }

    /* =======================================================================
       BUSCADOR INTELIGENTE GLOBAL (<dialog> nativo + barra en portada)
       ======================================================================= */
    .nara-search-dialog {
      width: min(760px, calc(100vw - 24px));
      max-height: min(82vh, 720px);
      margin: auto;
      padding: 0;
      border: 1px solid rgba(201, 164, 106, 0.55);
      border-radius: 24px;
      background: var(--bg-ivory);
      color: var(--text-main);
      box-shadow: 0 28px 80px rgba(32, 16, 18, 0.45);
      overflow: hidden;
    }
    .nara-search-dialog[open] {
      display: flex;
      flex-direction: column;
    }
    .nara-search-dialog:modal {
      overscroll-behavior: contain;
    }
    .nara-search-dialog::backdrop {
      background: rgba(42, 22, 25, 0.62);
      backdrop-filter: blur(5px);
      overflow: hidden;
      overscroll-behavior: contain;
    }
    .nara-search-head {
      background: linear-gradient(135deg, #6B4346 0%, #85565A 100%);
      padding: 18px 20px;
      display: flex;
      align-items: center;
      gap: 12px;
      border-bottom: 1px solid rgba(201, 164, 106, 0.35);
    }
    .nara-search-title-sr {
      position: absolute;
      width: 1px;
      height: 1px;
      padding: 0;
      margin: -1px;
      overflow: hidden;
      clip: rect(0, 0, 0, 0);
      white-space: nowrap;
      border: 0;
    }
    .nara-search-input-wrap {
      flex: 1;
      display: flex;
      align-items: center;
      gap: 10px;
      background: rgba(255, 255, 255, 0.96);
      border: 1px solid rgba(201, 164, 106, 0.6);
      border-radius: 999px;
      padding: 0 16px;
      min-height: 46px;
    }
    .nara-search-input-wrap svg { width: 18px; height: 18px; color: var(--rose-deep); flex-shrink: 0; }
    .nara-search-input {
      flex: 1;
      width: 100%;
      border: none;
      background: transparent;
      color: var(--text-main);
      font-family: inherit;
      font-size: 0.96rem;
      font-weight: 500;
      outline: none;
      padding: 10px 0;
    }
    .nara-search-input::placeholder { color: #8c7b77; }
    .nara-search-input::-webkit-search-cancel-button,
    .home-search-box input::-webkit-search-cancel-button,
    .catalog-search-bar input::-webkit-search-cancel-button {
      -webkit-appearance: none;
      appearance: none;
      display: none;
    }
    .nara-search-close {
      width: 40px;
      height: 40px;
      border-radius: 50%;
      border: 1px solid rgba(201, 164, 106, 0.45);
      background: rgba(255, 255, 255, 0.1);
      color: #fff;
      font-size: 1rem;
      cursor: pointer;
      flex-shrink: 0;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      transition: background 0.2s ease, color 0.2s ease;
    }
    .nara-search-close:hover { background: var(--gold); color: #241819; }
    .nara-search-body {
      padding: 16px 20px 20px;
      overflow-y: auto;
      overscroll-behavior: contain;
      flex: 1;
    }
    .nara-search-hint {
      font-size: 0.78rem;
      font-weight: 700;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.06em;
      margin-bottom: 10px;
    }
    .nara-search-chips {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 14px;
    }
    .nara-sugg-chip {
      border: 1px solid rgba(156, 104, 104, 0.3);
      background: #fff;
      color: var(--rose-deep);
      padding: 7px 13px;
      border-radius: 999px;
      font-family: inherit;
      font-size: 0.8rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.18s ease;
    }
    .nara-sugg-chip:hover {
      background: var(--rose-deep);
      border-color: var(--rose-deep);
      color: #fff;
    }
    .nara-search-group { margin-bottom: 16px; }
    .nara-search-group:last-child { margin-bottom: 0; }
    .nara-search-group-title {
      font-size: 0.73rem;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--rose-deep);
      padding-bottom: 6px;
      margin-bottom: 8px;
      border-bottom: 1px solid var(--border-soft);
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .nara-search-list { list-style: none; display: grid; gap: 6px; }
    .nara-search-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding: 11px 14px;
      border-radius: 14px;
      background: #fff;
      border: 1px solid var(--border-soft);
      text-decoration: none;
      color: var(--text-main);
      transition: border-color 0.18s ease, background 0.18s ease, transform 0.18s ease;
    }
    .nara-search-item:hover, .nara-search-item.is-active {
      border-color: var(--gold);
      background: var(--bg-blush);
      transform: translateX(3px);
    }
    .nara-search-item-main { min-width: 0; }
    .nara-search-item-title {
      display: block;
      font-size: 0.92rem;
      font-weight: 700;
      color: var(--text-main);
      margin-bottom: 2px;
    }
    .nara-search-item-desc {
      display: block;
      font-size: 0.78rem;
      color: var(--text-muted);
      line-height: 1.35;
    }
    .nara-search-item-tag {
      font-size: 0.68rem;
      font-weight: 700;
      color: var(--rose-deep);
      background: rgba(191, 138, 142, 0.18);
      padding: 4px 10px;
      border-radius: 999px;
      white-space: nowrap;
      flex-shrink: 0;
    }
    .nara-search-empty {
      text-align: center;
      padding: 26px 14px;
      background: #fff;
      border: 1px dashed rgba(156, 104, 104, 0.35);
      border-radius: 16px;
      color: var(--text-muted);
    }
    .nara-search-foot {
      padding: 11px 20px;
      background: #f3e9e6;
      border-top: 1px solid var(--border-soft);
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
      font-size: 0.75rem;
      color: var(--text-muted);
    }
    .nara-search-foot a { color: var(--rose-deep); font-weight: 700; text-decoration: none; }
    .nara-search-foot a:hover { color: var(--terracotta); text-decoration: underline; }

    /* BARRA DE BÚSQUEDA VISIBLE EN PORTADA */
    .home-search-strip {
      padding: 28px 24px;
      background: linear-gradient(180deg, #6B4346 0%, #5b373a 100%);
      border-top: 1px solid rgba(201, 164, 106, 0.38);
      border-bottom: 1px solid rgba(201, 164, 106, 0.38);
      position: relative;
      z-index: 20;
    }
    .home-search-card {
      max-width: 1140px;
      margin: 0 auto;
    }
    .home-search-top {
      display: flex;
      align-items: center;
      gap: 14px;
      flex-wrap: wrap;
    }
    .home-search-box {
      flex: 1 1 360px;
      display: flex;
      align-items: center;
      gap: 10px;
      background: #fff;
      border: 2px solid rgba(201, 164, 106, 0.7);
      border-radius: 999px;
      padding: 4px 8px 4px 18px;
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.22);
    }
    .home-search-box svg { width: 19px; height: 19px; color: var(--rose-deep); flex-shrink: 0; }
    .home-search-box input {
      flex: 1;
      border: none;
      background: transparent;
      font-family: inherit;
      font-size: 0.96rem;
      color: var(--text-main);
      padding: 11px 0;
      outline: none;
      min-width: 0;
    }
    .home-search-box input::placeholder { color: #8c7b77; }
    .home-search-clear {
      border: none;
      background: var(--bg-blush);
      color: var(--rose-deep);
      width: 30px;
      height: 30px;
      border-radius: 50%;
      cursor: pointer;
      font-weight: 700;
      display: none;
      align-items: center;
      justify-content: center;
    }
    .home-search-clear.visible { display: inline-flex; }
    .home-search-chips {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
      margin-top: 12px;
    }
    .home-search-chips-label {
      font-size: 0.75rem;
      font-weight: 700;
      color: var(--gold-light);
      letter-spacing: 0.04em;
      text-transform: uppercase;
      margin-right: 4px;
    }
    .home-search-chips .nara-sugg-chip {
      background: rgba(255, 255, 255, 0.12);
      border-color: rgba(201, 164, 106, 0.42);
      color: #f8efec;
      padding: 5px 12px;
      font-size: 0.77rem;
    }
    .home-search-chips .nara-sugg-chip:hover {
      background: var(--gold);
      border-color: var(--gold);
      color: #241819;
    }
    .home-search-results {
      display: none;
      margin-top: 16px;
      background: var(--bg-ivory);
      border: 1px solid rgba(201, 164, 106, 0.55);
      border-radius: 20px;
      padding: 18px;
      box-shadow: 0 22px 54px rgba(0, 0, 0, 0.28);
      max-height: 460px;
      overflow-y: auto;
    }
    .home-search-results.open { display: block; }

    /* =======================================================================
       CATÁLOGO COMPLETO DE SERVICIOS (servicios.html)
       ======================================================================= */
    .catalog-search-bar {
      max-width: 720px;
      margin: 22px 0 18px;
      display: flex;
      align-items: center;
      gap: 10px;
      background: #fff;
      border: 2px solid var(--gold);
      border-radius: 999px;
      padding: 5px 10px 5px 20px;
      box-shadow: 0 14px 36px rgba(0, 0, 0, 0.22);
    }
    .catalog-search-bar svg { width: 20px; height: 20px; color: var(--rose-deep); flex-shrink: 0; }
    .catalog-search-bar input {
      flex: 1;
      border: none;
      background: transparent;
      color: var(--text-main);
      font-family: inherit;
      font-size: 0.98rem;
      padding: 11px 0;
      outline: none;
      min-width: 0;
    }
    .catalog-chips {
      display: flex;
      flex-wrap: wrap;
      gap: 9px;
      margin-top: 14px;
    }
    .catalog-chip {
      border: 1px solid rgba(230, 201, 148, 0.45);
      background: rgba(255, 255, 255, 0.1);
      color: #f8efec;
      padding: 8px 15px;
      border-radius: 999px;
      font-family: inherit;
      font-size: 0.8rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.18s ease;
    }
    .catalog-chip:hover {
      background: rgba(201, 164, 106, 0.28);
      border-color: var(--gold-light);
      color: #fff;
    }
    .catalog-chip[aria-pressed="true"] {
      background: var(--gold);
      border-color: var(--gold);
      color: #241819;
      font-weight: 700;
    }
    .catalog-status-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
      margin-bottom: 28px;
      padding: 12px 18px;
      background: #fff;
      border: 1px solid var(--border-soft);
      border-radius: 16px;
      font-size: 0.88rem;
      color: var(--text-muted);
    }
    .catalog-group { margin-bottom: 44px; }
    .catalog-group:last-child { margin-bottom: 0; }
    .catalog-group-head {
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      flex-wrap: wrap;
      gap: 12px;
      padding-bottom: 12px;
      margin-bottom: 20px;
      border-bottom: 2px solid rgba(191, 138, 142, 0.35);
    }
    .catalog-group-head h2 { font-size: clamp(1.45rem, 2.4vw, 1.9rem); color: var(--text-main); margin: 2px 0 0; }
    .catalog-group-link {
      font-size: 0.84rem;
      font-weight: 700;
      color: var(--rose-deep);
      text-decoration: none;
    }
    .catalog-group-link:hover { color: var(--terracotta); text-decoration: underline; }
    .catalog-grid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 20px;
    }
    .catalog-card {
      background: #fff;
      border: 1px solid var(--border-soft);
      border-radius: 20px;
      padding: 20px;
      display: flex;
      flex-direction: column;
      gap: 10px;
      box-shadow: var(--shadow-soft);
      transition: transform 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease;
    }
    .catalog-card:hover {
      transform: translateY(-4px);
      box-shadow: var(--shadow-hover);
      border-color: var(--gold);
    }
    .catalog-card-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }
    .catalog-cat-tag {
      font-size: 0.68rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--rose-deep);
      background: var(--bg-blush);
      padding: 4px 10px;
      border-radius: 999px;
    }
    .catalog-card h3 { font-size: 1.08rem; line-height: 1.3; color: var(--text-main); margin: 0; }
    .catalog-card p { font-size: 0.86rem; color: var(--text-muted); line-height: 1.5; flex: 1; margin: 0; }
    .catalog-card-actions {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 10px;
      padding-top: 12px;
      border-top: 1px solid var(--border-soft);
    }
    .catalog-card-actions .btn-wa-sm {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 7px 12px;
      border-radius: 999px;
      background: #e9f8ef;
      border: 1px solid #25D366;
      color: #156e38;
      font-size: 0.76rem;
      font-weight: 700;
      text-decoration: none;
      transition: background 0.18s ease, color 0.18s ease;
    }
    .catalog-card-actions .btn-wa-sm:hover { background: #25D366; color: #fff; }
    .catalog-card-actions .btn-link-sm {
      font-size: 0.82rem;
      font-weight: 700;
      color: var(--rose-deep);
      text-decoration: none;
    }
    .catalog-card-actions .btn-link-sm:hover { color: var(--terracotta); text-decoration: underline; }

    @media (max-width: 1040px) {
      .mega-grid, .ba-stage-grid, .face-simulator-grid, .calc-grid { grid-template-columns: 1fr; }
      .footer-grid, .catalog-grid { grid-template-columns: 1fr 1fr; }
      .conocenos-hero-photo { margin: 0 auto; }
    }
    @media (max-width: 760px) {
      .mega-grid, .footer-grid, .catalog-grid { grid-template-columns: 1fr; }
      .facility-featured-card { grid-template-columns: 1fr; }
      /* En celular, las rejillas de varias columnas pasan a una sola */
      [style*="grid-template-columns"]:not([style*="minmax(96px"]) { grid-template-columns: 1fr !important; }
      [style*="grid-template-columns"] > * { min-width: 0; }
      html, body { overflow-x: clip; }
    }

    /* MENÚ MÓVIL (HAMBURGUESA) */
    .nav-toggle { display: none; }
    @media (max-width: 1040px) {
      .nav-container { min-height: 64px; padding: 0 16px; gap: 10px; }
      .brand-logo { padding: 0; }
      .brand-logo img { height: 72px; margin: -6px -10px; }
      .nav-toggle {
        display: inline-flex; flex-direction: column; justify-content: center; gap: 5px;
        width: 44px; height: 44px; padding: 10px; margin-left: 4px;
        background: none; border: 1px solid rgba(201, 164, 106, 0.45); border-radius: 12px; cursor: pointer;
      }
      .nav-toggle span { display: block; height: 2px; background: var(--gold-light); border-radius: 2px; transition: transform 0.25s ease, opacity 0.25s ease; }
      .navbar.menu-open .nav-toggle span:nth-child(1) { transform: translateY(7px) rotate(45deg); }
      .navbar.menu-open .nav-toggle span:nth-child(2) { opacity: 0; }
      .navbar.menu-open .nav-toggle span:nth-child(3) { transform: translateY(-7px) rotate(-45deg); }
      .nav-actions { margin-left: auto; gap: 6px; }
      .nav-actions .btn { padding: 9px 12px; font-size: 0.78rem; white-space: nowrap; }
      .nav-search-btn { width: 40px; height: 40px; padding: 0; justify-content: center; }
      .nav-search-label, .nav-kbd { display: none; }
      .nav-toggle { width: 40px; height: 40px; padding: 9px; margin-left: 0; }
      .navbar nav {
        display: none; position: absolute; top: 100%; left: 0; right: 0;
        max-height: calc(100vh - 64px); overflow-y: auto;
        background: #85565A; border-bottom: 1px solid rgba(201, 164, 106, 0.3);
        padding: 8px 20px 20px;
      }
      .navbar.menu-open nav { display: block; }
      .nav-links { flex-direction: column; align-items: stretch; gap: 0; min-height: 0; }
      .nav-item { display: block; border-bottom: 1px solid rgba(201, 164, 106, 0.15); }
      .nav-link { width: 100%; justify-content: space-between; padding: 15px 2px; font-size: 1rem; text-align: left; }
      .mega-menu, .dropdown-menu {
        display: none; position: static; transform: none; opacity: 1; visibility: visible; pointer-events: auto;
        min-width: 0; max-width: none; max-height: none; overflow-y: visible; margin: 0 0 12px; padding: 14px; box-shadow: none; border-radius: 14px;
      }
      .mega-menu::before, .dropdown-menu::before { display: none; }
      .has-mega.open .mega-menu, .nav-item.dropdown-open .dropdown-menu { display: block; }
      .nav-item.has-dropdown:hover .dropdown-menu { display: none; }
      .nav-item.dropdown-open.has-dropdown:hover .dropdown-menu { display: block; }
      .mega-grid { grid-template-columns: 1fr; }
    }
"""

def render_header(active_page="inicio"):
    return f"""  <div class="scroll-progress" id="scrollProgress"></div>
  <!-- Topbar de Credenciales Médicas -->
  <div class="topbar">
    <div class="topbar-inner">
      <div class="topbar-badges">
        <span><i class="gold-dot"></i> Torre Norte, Piso 1, Consultorio 101 · Zona Río, Tijuana, B.C.</span>
        <span><i class="gold-dot"></i> Dra. Stephanie Flores · Céd. Prof. 11777648</span>
        <span><i class="gold-dot"></i> Productos Certificados por COFEPRIS</span>
      </div>
      <div class="topbar-links">
        <span>Lun – Vie: 9:00 A.M. – 7:00 P.M. | Sáb: 9:00 A.M. – 6:00 P.M.</span>
        <a href="tel:+526632061157">📞 +52 663 206 1157</a>
        <a href="auditoria.html" style="background: rgba(255,77,94,0.2); color: #ff9aa3; padding: 3px 10px; border-radius: 99px; border: 1px solid rgba(255,77,94,0.4);">Ver Diagnóstico Web Actual</a>
      </div>
    </div>
  </div>

  <!-- Barra de Navegación con Mega-Menú Desplegable (Con puente anti-cierre y delay de 350ms) -->
  <header class="navbar" id="navbar">
    <div class="nav-container">
      <a href="index.html" class="brand-logo" aria-label="Nara Med Spa Inicio">
        <img src="https://naramedspa.com/wp-content/uploads/2024/09/Nara_logo_horizontal_gold.png" alt="Logotipo oficial Nara Med Spa Tijuana" />
      </a>

      <nav aria-label="Navegación principal">
        <ul class="nav-links">
          <li class="nav-item">
            <a href="index.html" class="nav-link {'active' if active_page=='inicio' else ''}">Inicio</a>
          </li>

          <!-- MEGA-MENÚ DESPLEGABLE DE TODOS LOS SERVICIOS -->
          <li class="nav-item has-mega" id="megaTrigger">
            <a href="servicios.html" class="nav-link {'active' if active_page=='servicios' else ''}" id="megaBtn" aria-expanded="false">
              Servicios y Tratamientos <span class="nav-caret">▼</span>
            </a>
            <div class="mega-menu" id="megaPanel" role="region" aria-label="Todos los servicios de Nara Med Spa">
              <div class="mega-grid">
                <!-- Columna 1: Rejuvenecimiento y Toxina -->
                <div class="mega-col">
                  <a href="servicio-toxina-botulinica.html" class="mega-col-title">Rejuvenecimiento <span>→</span></a>
                  <span class="mega-subhead">Medicina Estética</span>
                  <ul class="mega-list">
                    <li><a href="servicio-toxina-botulinica.html">✦ Líneas de expresión (Botox)</a></li>
                    <li><a href="servicio-toxina-botulinica.html#baby-botox">✦ Baby Botox Preventivo</a></li>
                    <li><a href="servicio-pdrn-rejuvenecimiento.html">✦ Bioestimulación de Colágeno</a></li>
                    <li><a href="servicio-pdrn-rejuvenecimiento.html#hilos-pdo">✦ Hilos Tensores PDO (Lifting)</a></li>
                    <li><a href="servicio-pdrn-rejuvenecimiento.html#hilos-lisos">✦ Revitalizante con Hilos Lisos</a></li>
                    <li><a href="servicio-pdrn-rejuvenecimiento.html#pdrn">✦ ADN de Salmón Facial (PDRN)</a></li>
                    <li><a href="servicio-pdrn-rejuvenecimiento.html#colageno">✦ Nutrición Facial (Skinbooster)</a></li>
                  </ul>
                  <span class="mega-subhead">Toxina Terapéutica</span>
                  <ul class="mega-list">
                    <li><a href="servicio-toxina-botulinica.html#bruxismo">✦ Bruxismo (Afinamiento)</a></li>
                    <li><a href="servicio-toxina-botulinica.html#sonrisa-gingival">✦ Sonrisa Gingival</a></li>
                    <li><a href="servicio-toxina-botulinica.html#hiperhidrosis">✦ Sudoración Excesiva</a></li>
                  </ul>
                </div>

                <!-- Columna 2: Rellenos Faciales y Contorno de Ojos -->
                <div class="mega-col">
                  <a href="servicio-labios.html" class="mega-col-title">Rellenos y Armonía <span>→</span></a>
                  <span class="mega-subhead">Ácido Hialurónico</span>
                  <ul class="mega-list">
                    <li><a href="servicio-labios.html">✦ Aumento y Diseño de Labios</a></li>
                    <li><a href="servicio-rinomodelacion.html">✦ Rinomodelación sin Cirugía</a></li>
                    <li><a href="servicio-armonizacion-facial.html">✦ Armonización Facial Completa</a></li>
                    <li><a href="servicio-armonizacion-facial.html#mandibula">✦ Contorno Mandibular</a></li>
                    <li><a href="servicio-armonizacion-facial.html#pomulos">✦ Relleno de Pómulos</a></li>
                    <li><a href="servicio-armonizacion-facial.html#menton">✦ Relleno y Proyección de Mentón</a></li>
                  </ul>
                  <span class="mega-subhead">Contorno de Ojos</span>
                  <ul class="mega-list">
                    <li><a href="servicio-pdrn-rejuvenecimiento.html#ojeras">✦ Corrección de Ojeras</a></li>
                    <li><a href="servicio-pdrn-rejuvenecimiento.html#bolsas-subpalpebrales">✦ Bolsas Subpalpebrales</a></li>
                    <li><a href="servicio-pdrn-rejuvenecimiento.html#pdrn-ojos">✦ Líneas Finas Periocular</a></li>
                    <li><a href="servicio-pdrn-rejuvenecimiento.html#pdrn-ojos">✦ ADN de Salmón en Ojos</a></li>
                  </ul>
                </div>

                <!-- Columna 3: Piel y Procedimientos Corporales -->
                <div class="mega-col">
                  <a href="servicio-piel-corporal.html" class="mega-col-title">Piel y Corporal <span>→</span></a>
                  <span class="mega-subhead">Dermatología Estética</span>
                  <ul class="mega-list">
                    <li><a href="servicio-piel-corporal.html#acne">✦ Control Clínico de Acné</a></li>
                    <li><a href="servicio-piel-corporal.html#melasma">✦ Despigmentante / Melasma</a></li>
                    <li><a href="servicio-piel-corporal.html#acne">✦ Control de Piel Grasa y Poros</a></li>
                    <li><a href="servicio-piel-corporal.html#cuello-manos">✦ Enzimas Reafirmantes</a></li>
                    <li><a href="servicio-piel-corporal.html#verrugas">✦ Verrugas (Plasma Pen)</a></li>
                    <li><a href="servicio-piel-corporal.html#cuello-manos">✦ Control de Caída de Cabello</a></li>
                  </ul>
                  <span class="mega-subhead">Médico Corporal</span>
                  <ul class="mega-list">
                    <li><a href="servicio-piel-corporal.html#gluteos">✦ Relleno de Glúteos sin Cirugía</a></li>
                    <li><a href="servicio-piel-corporal.html#peptidos-otesaly">✦ Péptidos (Quemador Otesaly)</a></li>
                    <li><a href="servicio-piel-corporal.html#tirzepatida">✦ Control de Peso (Tirzepatida)</a></li>
                    <li><a href="servicio-piel-corporal.html#varices">✦ Eliminación de Várices</a></li>
                    <li><a href="servicio-piel-corporal.html#cuello-manos">✦ Rejuvenecimiento Cuello y Manos</a></li>
                  </ul>
                </div>

                <!-- Columna 4: Aparatología y Cosmetología -->
                <div class="mega-col">
                  <a href="servicio-aparatologia.html" class="mega-col-title">Aparatología <span>→</span></a>
                  <span class="mega-subhead">Tecnología Médica</span>
                  <ul class="mega-list">
                    <li><a href="servicio-aparatologia.html#hifu">✦ Ultraformer HIFU</a></li>
                    <li><a href="servicio-aparatologia.html#co2">✦ Láser CO2 Fraccionado</a></li>
                    <li><a href="servicio-aparatologia.html#picolaser">✦ Picoláser y Hollywood Peel</a></li>
                    <li><a href="servicio-aparatologia.html#endolaser">✦ Endoláser · Perfilado Láser</a></li>
                    <li><a href="servicio-aparatologia.html#rf-fraccionada">✦ RF Facial y Fraccionada</a></li>
                    <li><a href="servicio-aparatologia.html#ipl">✦ IPL y Microneedling PDRN</a></li>
                    <li><a href="servicio-aparatologia.html#camara-hiperbarica">✦ Cámara Hiperbárica</a></li>
                    <li><a href="servicio-aparatologia.html#soprano">✦ Depilación Soprano Titanium</a></li>
                  </ul>
                  <a href="servicio-cosmetologia.html" class="mega-subhead mega-subhead-link">Cosmetología Clínica <span>→</span></a>
                  <ul class="mega-list">
                    <li><a href="servicio-cosmetologia.html#microdermoabrasion">✦ Faciales, Microdermo y Despigmentante</a></li>
                    <li><a href="servicio-cosmetologia.html#cavitacion">✦ Cavitación, RF Corporal y Anticelulítico</a></li>
                    <li><a href="servicio-cosmetologia.html#levantamiento-gluteos">✦ Levantamiento Glúteos y Cintura Perfecta</a></li>
                    <li><a href="servicio-cosmetologia.html#masaje-reductivo">✦ Masaje Reductivo y Detox Iónico</a></li>
                  </ul>
                </div>

                <!-- Columna 5: Servicio Destacado Sueroterapia IV -->
                <div class="mega-col" style="background: linear-gradient(160deg, rgba(201,164,106,0.16), rgba(191,138,142,0.12)); border-color: rgba(201,164,106,0.4);">
                  <a href="sueroterapia.html" class="mega-col-title">★ Sueroterapia IV <span>→</span></a>
                  <span class="mega-subhead">Servicio Destacado</span>
                  <ul class="mega-list">
                    <li><a href="sueroterapia.html#nad">💧 Suero NAD+ (Longevidad)</a></li>
                    <li><a href="sueroterapia.html#glutation">💧 Glutatión (Detox y Piel)</a></li>
                    <li><a href="sueroterapia.html#power-boost">💧 Power Boost (Energía)</a></li>
                    <li><a href="sueroterapia.html#vitamina-c">💧 Megadosis Vitamina C</a></li>
                  </ul>
                  <a href="sueroterapia.html" class="btn btn-gold" style="width: 100%; margin-top: 12px; padding: 9px 14px; font-size: 0.78rem;">Ver Lounge de Sueros (4 Fórmulas) →</a>
                </div>
              </div>

              <div class="mega-footer">
                <span style="font-size: 0.84rem; color: #F1E4E2;">✨ Explora nuestro <strong>catálogo completo</strong>, el <strong>Simulador Facial</strong> o cotiza con la <strong>Calculadora</strong>.</span>
                <div style="display: flex; gap: 10px; flex-wrap: wrap;">
                  <a href="servicios.html" class="btn btn-gold" style="padding: 8px 18px; font-size: 0.8rem;">Ver Todos los Servicios →</a>
                  <a href="index.html#simulador-facial" class="btn btn-outline" style="padding: 8px 16px; font-size: 0.78rem;">Abrir Simulador Facial</a>
                  <a href="index.html#calculadora-paquetes" class="btn btn-outline" style="padding: 8px 16px; font-size: 0.78rem;">Cotizar Paquete →</a>
                </div>
              </div>
            </div>
          </li>

          <!-- DROPDOWN DE ÁLBUMES DE ANTES Y DESPUÉS -->
          <li class="nav-item has-dropdown" id="baDropdownTrigger">
            <a href="antes-y-despues.html" class="nav-link {'active' if active_page=='resultados' else ''}">
              Antes y Después <span class="nav-caret">▼</span>
            </a>
            <ul class="dropdown-menu">
              <li><a href="antes-y-despues.html#album-labios">Aumento de Labios <span>10 fotos</span></a></li>
              <li><a href="antes-y-despues.html#album-rinomodelacion">Rinomodelación sin Cirugía <span>10 fotos</span></a></li>
              <li><a href="antes-y-despues.html#album-toxina">Toxina Botulínica (Botox) <span>6 fotos</span></a></li>
              <li><a href="antes-y-despues.html#album-armonizacion">Armonización y Mandíbula <span>7 fotos</span></a></li>
              <li><a href="antes-y-despues.html#album-ojeras">Ojeras y ADN de Salmón <span>6 fotos</span></a></li>
              <li><a href="antes-y-despues.html#album-bioestimulacion">Hilos PDO, Colágeno y HIFU <span>7 fotos</span></a></li>
              <li><a href="antes-y-despues.html#album-piel_corporal">Acné, Manchas, Várices y Glúteos <span>9 fotos</span></a></li>
            </ul>
          </li>

          <li class="nav-item">
            <a href="sueroterapia.html" class="nav-link {'active' if active_page=='sueroterapia' else ''}" style="color: var(--gold-light);">★ Sueroterapia IV</a>
          </li>
          <li class="nav-item">
            <a href="conocenos.html" class="nav-link {'active' if active_page=='conocenos' else ''}">Quiénes Somos</a>
          </li>
          <li class="nav-item">
            <a href="blog.html" class="nav-link {'active' if active_page=='blog' else ''}">Blog Médico</a>
          </li>
          <li class="nav-item">
            <a href="contacto.html" class="nav-link {'active' if active_page=='contacto' else ''}">Ubicación y Contacto</a>
          </li>
        </ul>
      </nav>

      <div class="nav-actions">
        <button type="button" class="nav-search-btn" id="openSearchBtn" aria-label="Buscar tratamientos, doctores o secciones" aria-haspopup="dialog" aria-controls="naraSearchDialog">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
          <span class="nav-search-label">Buscar</span>
          <kbd class="nav-kbd">Ctrl+K</kbd>
        </button>
        <a href="contacto.html#agendar" class="btn btn-gold">Agendar Cita</a>
      </div>
      <button type="button" class="nav-toggle" id="navToggle" aria-label="Abrir menú" aria-expanded="false"><span></span><span></span><span></span></button>
    </div>
  </header>
"""

def render_interactive_slider_widget(default_album="labios"):
    meta_defaults = {
        "labios": ("30 – 40 min", "Inmediata (Sin reposo)", "8 a 12 Meses"),
        "rinomodelacion": ("25 – 35 min", "Sin incapacidad", "12 a 18 Meses"),
        "toxina": ("20 min", "Inmediata", "4 a 6 Meses"),
        "armonizacion": ("45 – 60 min", "Inmediata", "12 a 18 Meses"),
        "ojeras": ("30 min", "Sin reposo", "10 a 12 Meses"),
        "bioestimulacion": ("45 – 60 min", "Inmediata", "12 a 24 Meses"),
        "piel_corporal": ("45 – 60 min", "Ambulatoria", "12 a 18 Meses"),
    }
    m_time, m_rec, m_dur = meta_defaults.get(default_album, meta_defaults["labios"])

    pills_cfg = [
        ("labios", 0, "👄 Labios Rusos"),
        ("rinomodelacion", 0, "👃 Rinomodelación"),
        ("toxina", 0, "✨ Botox Frente"),
        ("armonizacion", 0, "💎 Marcaje Mandibular"),
        ("ojeras", 0, "👁️ Relleno de Ojeras"),
        ("bioestimulacion", 0, "⚡ Hilos PDO / HIFU"),
        ("piel_corporal", 6, "🍑 Glúteos sin Cirugía"),
    ]
    pills_html = ""
    for p_key, p_idx, p_label in pills_cfg:
        if p_key == default_album:
            pills_html += f'<button type="button" class="btn btn-gold" style="padding:8px 15px;font-size:0.8rem;" onclick="loadSliderCase(\'{p_key}\', {p_idx}, this)">{p_label}</button>\n          '
        else:
            pills_html += f'<button type="button" class="btn btn-outline" style="background:rgba(255,255,255,0.08);color:#fff;border-color:rgba(255,255,255,0.25);padding:8px 15px;font-size:0.8rem;" onclick="loadSliderCase(\'{p_key}\', {p_idx}, this)">{p_label}</button>\n          '

    photo_count = len(ALBUMS[default_album]["photos"])

    return f"""
  <!-- COMPARADOR INTERACTIVO ARRASTRABLE (DRAG SLIDER EN TIEMPO REAL) -->
  <div class="ba-interactive-wrap reveal-up" style="margin-bottom: 48px;">
    <div class="ba-stage-grid">
      <div>
        <div class="ba-drag-viewport" id="baDragViewport">
          <!-- Imagen Resultado Final / Zoom Comparativo -->
          <div class="ba-layer-after">
            <img id="baSliderImgAfter" src="{ALBUMS[default_album]['photos'][0][0]}" alt="Después del tratamiento en Nara Med Spa" />
          </div>
          <!-- Capa Deslizable Interactiva (Mitad Superior = ANTES REAL) -->
          <div class="ba-layer-before" id="baLayerBefore">
            <img id="baSliderImgBefore" src="{ALBUMS[default_album]['photos'][0][0]}" alt="Antes del tratamiento en Nara Med Spa" />
          </div>
          <span class="ba-tag-pill ba-tag-left">◀ ANTES REAL</span>
          <span class="ba-tag-pill ba-tag-right">DESPUÉS REAL ▶</span>
          <div class="ba-divider-line" id="baDividerLine"></div>
          <div class="ba-handle-circle" id="baHandleCircle">⇄</div>
          <input type="range" min="5" max="95" value="50" class="ba-range-input" id="baRangeInput" aria-label="Arrastrar comparador de Antes y Después" oninput="updateBaSlider(this.value)" />
        </div>
      </div>

      <div>
        <span class="eyebrow" style="background:rgba(201,164,106,0.18);color:var(--gold-light);border-color:rgba(201,164,106,0.4);">✦ Escáner Clínico Interactivo · Arrastra el Control ⇄</span>
        <h3 class="serif" id="baSliderTitle" style="font-size:clamp(1.9rem,3vw,2.6rem);color:#fff;margin-bottom:10px;">{ALBUMS[default_album]['title']}</h3>
        <p id="baSliderDesc" style="color:#d0c3c5;font-size:0.95rem;margin-bottom:20px;">
          Mueve la barra central de izquierda a derecha sobre la fotografía para inspeccionar a detalle la simetría, hidratación y proyección lograda sin cirugía.
        </p>

        <p style="font-size:0.78rem;text-transform:uppercase;letter-spacing:0.08em;color:var(--gold-light);font-weight:700;margin-bottom:10px;">Cambia el procedimiento en el comparador en vivo:</p>
        <div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:22px;" id="baSliderPills">
          {pills_html}
        </div>

        <div style="background:rgba(255,255,255,0.05);border:1px solid rgba(201,164,106,0.3);border-radius:16px;padding:16px 20px;margin-bottom:22px;display:grid;grid-template-columns:repeat(3,1fr);gap:12px;">
          <div>
            <span style="font-size:0.72rem;color:#EAD7D4;display:block;">Tiempo en Consultorio</span>
            <strong id="baMetaTime" style="color:var(--gold-light);font-size:1rem;">{m_time}</strong>
          </div>
          <div>
            <span style="font-size:0.72rem;color:#EAD7D4;display:block;">Recuperación</span>
            <strong id="baMetaRecovery" style="color:var(--gold-light);font-size:1rem;">{m_rec}</strong>
          </div>
          <div>
            <span style="font-size:0.72rem;color:#EAD7D4;display:block;">Duración del Efecto</span>
            <strong id="baMetaDuration" style="color:var(--gold-light);font-size:1rem;">{m_dur}</strong>
          </div>
        </div>

        <div style="display:flex;gap:12px;flex-wrap:wrap;">
          <button type="button" class="btn btn-gold" id="baOpenFullAlbumBtn" onclick="openAlbumModal('{default_album}', 0)">Abrir las {photo_count} Fotos de Este Álbum →</button>
          <a href="contacto.html#agendar" class="btn btn-primary">Quiero Este Resultado</a>
        </div>
      </div>
    </div>
  </div>
"""

def render_footer():
    return """  <!-- FOOTER MULTI-PÁGINA CON ENLACES INTERNOS SEO -->
  <footer>
    <div class="footer-grid">
      <div class="footer-col">
        <img src="https://naramedspa.com/wp-content/uploads/2024/10/Diseno_sin_titulo__17_-removebg-preview.png" alt="Nara Med Spa Logotipo Blanco" style="height: 54px; margin-bottom: 16px;" />
        <p style="font-size: 0.88rem; margin-bottom: 14px;">
          Clínica de Medicina Estética, Aparatología Avanzada, Sueroterapia Intravenosa y Cosmetología en Zona Río, Tijuana. Insumos avalados por COFEPRIS.
        </p>
        <p style="font-size: 0.82rem; color: var(--gold-light);">Dra. Stephanie Flores · Céd. Prof. 11777648</p>
      </div>

      <div class="footer-col">
        <h4>Páginas de Tratamientos</h4>
        <ul>
          <li><a href="servicios.html" style="color:var(--gold-light);font-weight:700;">Ver Todos los Servicios (57) →</a></li>
          <li><a href="servicio-labios.html">Aumento y Diseño de Labios</a></li>
          <li><a href="servicio-rinomodelacion.html">Rinomodelación sin Cirugía</a></li>
          <li><a href="servicio-toxina-botulinica.html">Toxina Botulínica, Bruxismo y Sudoración</a></li>
          <li><a href="servicio-armonizacion-facial.html">Armonización, Mandíbula y Mentón</a></li>
          <li><a href="servicio-pdrn-rejuvenecimiento.html">ADN de Salmón (PDRN), Ojeras e Hilos PDO</a></li>
          <li><a href="servicio-aparatologia.html">Ultraformer HIFU, Láser CO2, Picoláser, Endoláser y Cámara Hiperbárica</a></li>
          <li><a href="servicio-piel-corporal.html">Acné, Melasma, Glúteos y Control de Peso</a></li>
          <li><a href="servicio-cosmetologia.html">Cosmetología, Faciales y Masajes</a></li>
        </ul>
      </div>

      <div class="footer-col">
        <h4>Herramientas Interactivas</h4>
        <ul>
          <li><a href="index.html#simulador-facial">✦ Mapa Facial Interactivo</a></li>
          <li><a href="index.html#calculadora-paquetes">✦ Calculadora de Paquetes y Ahorro</a></li>
          <li><a href="sueroterapia.html">★ Sueroterapia IV en Tijuana</a></li>
          <li><a href="antes-y-despues.html">Galerías de Antes y Después (55+ Casos)</a></li>
          <li><a href="conocenos.html">Quiénes Somos y Equipo Médico</a></li>
          <li><a href="blog.html">Blog de Medicina Estética</a></li>
          <li><a href="contacto.html">Mapa Zona Río y Contacto</a></li>
        </ul>
      </div>

      <div class="footer-col">
        <h4>Ubicación y Contacto</h4>
        <ul>
          <li>📍 Torre Norte, Av. Diego Rivera 2351, Piso 1, Consultorio 101, Zona Urbana Río, 22010 Tijuana, B.C.</li>
          <li>📞 <a href="tel:+526632061157">+52 663 206 1157</a></li>
          <li>🕘 Lunes a Viernes: 9:00 A.M. – 7:00 P.M. · Sábados: 9:00 A.M. – 6:00 P.M.</li>
          <li style="margin-top: 10px;">
            <a href="https://www.instagram.com/naramedspa/" target="_blank" rel="noopener">Instagram @naramedspa</a> ·
            <a href="https://www.facebook.com/Naramedspa" target="_blank" rel="noopener">Facebook</a>
          </li>
        </ul>
      </div>
    </div>

    <div style="max-width: 1320px; margin: 0 auto; padding-top: 22px; border-top: 1px solid rgba(255,255,255,0.08); display: flex; justify-content: space-between; flex-wrap: wrap; gap: 12px; font-size: 0.8rem; color: #8c7f82;">
      <span>© 2026 Nara Med Spa Tijuana. Todos los derechos reservados.</span>
      <a href="auditoria.html" style="color: var(--gold-light); text-decoration: none;">Ver Reporte de Diagnóstico Técnico y SEO →</a>
    </div>
  </footer>

  <a href="https://api.whatsapp.com/send?phone=526632061157&text=Hola%20Nara%20Med%20Spa,%20quiero%20agendar%20una%20cita" target="_blank" rel="noopener" class="wa-float">
    <span>💬 WhatsApp Directo</span>
  </a>

  <!-- MODAL GLOBAL PARA ÁLBUMES Y VIDEOS -->
  <div class="modal-backdrop" id="globalModal" onclick="closeGlobalModal(event)">
    <div class="modal-content">
      <button class="modal-close" onclick="closeGlobalModal(event, true)" aria-label="Cerrar">✕</button>
      <div id="globalModalBody"></div>
    </div>
  </div>

  <!-- MODAL NATIVO DE BUSCADOR INTELIGENTE GLOBAL -->
  <dialog id="naraSearchDialog" class="nara-search-dialog" closedby="any" aria-labelledby="naraSearchTitle">
    <div class="nara-search-head">
      <h1 id="naraSearchTitle" class="nara-search-title-sr">Buscador inteligente de Nara Med Spa</h1>
      <div class="nara-search-input-wrap">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
        <input type="search" id="naraSearchInput" class="nara-search-input" placeholder="Busca un tratamiento, doctor o duda (ej. verrugas, botox, doctores, precios)…" autocomplete="off" autofocus aria-label="Buscar en Nara Med Spa" />
      </div>
      <form method="dialog" style="margin:0;">
        <button type="submit" class="nara-search-close" aria-label="Cerrar buscador">✕</button>
      </form>
    </div>
    <div class="nara-search-body" id="naraSearchBody" aria-live="polite"></div>
    <div class="nara-search-foot">
      <span>Usa <strong>↑ ↓</strong> para elegir · <strong>Enter</strong> para abrir · <strong>Esc</strong> para cerrar</span>
      <a href="servicios.html">Ver Catálogo Completo (57 Tratamientos) →</a>
    </div>
  </dialog>
"""

ALBUMS_JS = "const NARA_ALBUMS = {\n"
for k, v in ALBUMS.items():
    photos_js = ",\n".join([f'      {{ url: "{p[0]}", caption: "{p[1]}" }}' for p in v["photos"]])
    ALBUMS_JS += f"""  "{k}": {{
    title: "{v['title']}",
    desc: "{v['desc']}",
    link: "{v['service_link']}",
    photos: [
{photos_js}
    ]
  }},\n"""
ALBUMS_JS += "};\n"

SHARED_SCRIPT = f"""  <script>
{ALBUMS_JS}
    // -----------------------------------------------------------------------
    // 1. MEGA-MENÚ CON RETARDO DE CIERRE (350ms) PARA QUE NUNCA SE QUITE AL MOVER EL MOUSE
    // -----------------------------------------------------------------------
    (function initMobileMenu() {{
      const navbar = document.getElementById('navbar');
      const toggle = document.getElementById('navToggle');
      if (!navbar || !toggle) return;
      toggle.addEventListener('click', () => {{
        const open = navbar.classList.toggle('menu-open');
        toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
        toggle.setAttribute('aria-label', open ? 'Cerrar menú' : 'Abrir menú');
      }});
      navbar.querySelectorAll('nav a').forEach(a => a.addEventListener('click', (e) => {{
        const isMobile = window.matchMedia('(max-width: 1040px)').matches;
        const isMegaToggle = a.id === 'megaBtn' && !document.getElementById('megaTrigger')?.classList.contains('open');
        const baParent = a.closest('#baDropdownTrigger');
        const isBaToggle = baParent && a.classList.contains('nav-link') && !baParent.classList.contains('dropdown-open');
        if (isMobile && (isMegaToggle || isBaToggle)) return;
        if (!e.defaultPrevented) navbar.classList.remove('menu-open');
      }}));
    }})();

    (function initStableMenus() {{
      const isMobileNav = () => window.matchMedia('(max-width: 1040px)').matches;
      const megaTrigger = document.getElementById('megaTrigger');
      const megaBtn = document.getElementById('megaBtn');
      let megaCloseTimer = null;

      if (megaTrigger && megaBtn) {{
        const openMega = () => {{
          clearTimeout(megaCloseTimer);
          megaTrigger.classList.add('open');
          megaBtn.setAttribute('aria-expanded', 'true');
        }};
        const scheduleCloseMega = () => {{
          clearTimeout(megaCloseTimer);
          megaCloseTimer = setTimeout(() => {{
            megaTrigger.classList.remove('open');
            megaBtn.setAttribute('aria-expanded', 'false');
          }}, 360);
        }};

        megaTrigger.addEventListener('mouseenter', () => {{ if (!isMobileNav()) openMega(); }});
        megaTrigger.addEventListener('mouseleave', () => {{ if (!isMobileNav()) scheduleCloseMega(); }});
        // En escritorio navega directo a servicios.html; en móvil el primer toque expande el acordeón y el segundo navega.
        megaBtn.addEventListener('click', (e) => {{
          if (isMobileNav() && !megaTrigger.classList.contains('open')) {{
            e.preventDefault();
            e.stopPropagation();
            openMega();
          }}
        }});
      }}

      // Dropdown de Antes y Después con el mismo retardo suave
      const baTrigger = document.getElementById('baDropdownTrigger');
      let baTimer = null;
      if (baTrigger) {{
        baTrigger.addEventListener('mouseenter', () => {{
          if (isMobileNav()) return;
          clearTimeout(baTimer);
          baTrigger.classList.add('dropdown-open');
        }});
        baTrigger.addEventListener('mouseleave', () => {{
          if (isMobileNav()) return;
          clearTimeout(baTimer);
          baTimer = setTimeout(() => baTrigger.classList.remove('dropdown-open'), 320);
        }});
        // En celular: el primer toque abre la lista; el segundo entra a la página.
        const baLink = baTrigger.querySelector('.nav-link');
        if (baLink) baLink.addEventListener('click', (e) => {{
          if (isMobileNav() && !baTrigger.classList.contains('dropdown-open')) {{
            e.preventDefault(); e.stopPropagation();
            baTrigger.classList.add('dropdown-open');
          }}
        }});
      }}

      document.addEventListener('click', (e) => {{
        if (megaTrigger && !megaTrigger.contains(e.target)) {{
          megaTrigger.classList.remove('open');
        }}
      }});
    }})();

    // -----------------------------------------------------------------------
    // 2. BARRA DE PROGRESO DE SCROLL Y ANIMACIONES REVEAL
    // -----------------------------------------------------------------------
    window.addEventListener('scroll', () => {{
      const prog = document.getElementById('scrollProgress');
      if (prog) {{
        const h = document.documentElement.scrollHeight - window.innerHeight;
        prog.style.width = (h > 0 ? (window.scrollY / h) * 100 : 0) + '%';
      }}
    }});

    const revealObserver = new IntersectionObserver((entries) => {{
      entries.forEach(entry => {{
        if (entry.isIntersecting) entry.target.classList.add('in-view');
      }});
    }}, {{ threshold: 0.08 }});
    document.querySelectorAll('.reveal-up').forEach(el => revealObserver.observe(el));

    // -----------------------------------------------------------------------
    // 3. CONTROLADOR DEL DESLIZADOR INTERACTIVO ANTES / DESPUÉS
    // -----------------------------------------------------------------------
    const SLIDER_META = {{
      labios: {{ time: "30 – 40 min", rec: "Inmediata", dur: "8 a 12 Meses" }},
      rinomodelacion: {{ time: "25 – 35 min", rec: "Sin incapacidad", dur: "12 a 18 Meses" }},
      toxina: {{ time: "20 min", rec: "Inmediata", dur: "4 a 6 Meses" }},
      armonizacion: {{ time: "45 – 60 min", rec: "Inmediata", dur: "12 a 18 Meses" }},
      ojeras: {{ time: "30 min", rec: "Sin reposo", dur: "10 a 12 Meses" }},
      bioestimulacion: {{ time: "45 – 60 min", rec: "Inmediata", dur: "12 a 24 Meses" }},
      piel_corporal: {{ time: "45 – 60 min", rec: "Ambulatoria", dur: "12 a 18 Meses" }}
    }};

    function updateBaSlider(val) {{
      const beforeLayer = document.getElementById('baLayerBefore');
      const divider = document.getElementById('baDividerLine');
      const handle = document.getElementById('baHandleCircle');
      if (!beforeLayer) return;
      const rightClip = 100 - Number(val);
      beforeLayer.style.clipPath = `inset(0 ${{rightClip}}% 0 0)`;
      divider.style.left = val + '%';
      handle.style.left = val + '%';
    }}

    function loadSliderCase(albumKey, photoIdx, btnEl) {{
      const album = NARA_ALBUMS[albumKey];
      if (!album) return;
      const photo = album.photos[photoIdx] || album.photos[0];
      const imgAfter = document.getElementById('baSliderImgAfter');
      const imgBefore = document.getElementById('baSliderImgBefore');
      if (imgAfter && imgBefore) {{
        imgAfter.src = photo.url;
        imgBefore.src = photo.url;
      }}
      const titleEl = document.getElementById('baSliderTitle');
      if (titleEl) titleEl.textContent = album.title;
      const meta = SLIDER_META[albumKey] || SLIDER_META.labios;
      if (document.getElementById('baMetaTime')) document.getElementById('baMetaTime').textContent = meta.time;
      if (document.getElementById('baMetaRecovery')) document.getElementById('baMetaRecovery').textContent = meta.rec;
      if (document.getElementById('baMetaDuration')) document.getElementById('baMetaDuration').textContent = meta.dur;
      const fullBtn = document.getElementById('baOpenFullAlbumBtn');
      if (fullBtn) {{
        fullBtn.textContent = `Abrir las ${{album.photos.length}} Fotos de Este Álbum →`;
        fullBtn.setAttribute('onclick', `openAlbumModal('${{albumKey}}', ${{photoIdx}})`);
      }}
      if (btnEl && btnEl.parentElement) {{
        Array.from(btnEl.parentElement.children).forEach(b => {{
          b.className = 'btn btn-outline';
          b.style.background = 'rgba(255,255,255,0.08)';
          b.style.color = '#fff';
        }});
        btnEl.className = 'btn btn-gold';
        btnEl.style.background = '';
        btnEl.style.color = '#140f11';
      }}
      const range = document.getElementById('baRangeInput');
      if (range) {{ range.value = 50; updateBaSlider(50); }}
    }}

    // -----------------------------------------------------------------------
    // 4. MODAL DE ÁLBUMES COMPLETOS DE ANTES Y DESPUÉS
    // -----------------------------------------------------------------------
    function openAlbumModal(albumKey, startIndex = 0) {{
      const album = NARA_ALBUMS[albumKey];
      if (!album) return;
      const modal = document.getElementById('globalModal');
      const body = document.getElementById('globalModalBody');
      const featured = album.photos[startIndex] || album.photos[0];

      let thumbsHtml = album.photos.map((p, idx) => `
        <div onclick="switchAlbumPhoto('${{albumKey}}', ${{idx}})" style="cursor:pointer;border-radius:12px;overflow:hidden;border:2px solid ${{idx===startIndex ? '#C9A46A' : 'rgba(255,255,255,0.12)'}};aspect-ratio:1/1;background:#0e0a0b;">
          <img src="${{p.url}}" alt="${{p.caption}}" style="width:100%;height:100%;object-fit:cover;" loading="lazy" />
        </div>
      `).join('');

      body.innerHTML = `
        <div style="padding: 6px 8px;">
          <span style="color:#E6C994;font-size:0.76rem;font-weight:700;text-transform:uppercase;letter-spacing:0.08em;">✦ Galería Clínica Completa (${{album.photos.length}} Casos Reales)</span>
          <h2 class="serif" style="font-size:2rem;margin:4px 0 8px;color:#fff;">${{album.title}}</h2>
          <p style="color:#F1E4E2;font-size:0.9rem;margin-bottom:20px;">${{album.desc}}</p>

          <div style="background:#0f0b0c;border:1px solid rgba(201,164,106,0.35);border-radius:18px;padding:16px;text-align:center;margin-bottom:20px;">
            <img id="albumMainImg" src="${{featured.url}}" alt="${{featured.caption}}" style="max-height:54vh;max-width:100%;border-radius:12px;object-fit:contain;" />
            <p id="albumMainCaption" style="margin-top:10px;color:#E6C994;font-weight:700;font-size:0.92rem;">${{featured.caption}} (Caso ${{startIndex + 1}} de ${{album.photos.length}})</p>
          </div>

          <h4 style="font-size:1.1rem;margin-bottom:10px;color:#fff;">Selecciona otro caso real de este procedimiento:</h4>
          <div style="display:grid;grid-template-columns:repeat(auto-fill, minmax(96px, 1fr));gap:10px;margin-bottom:22px;">
            ${{thumbsHtml}}
          </div>

          <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;padding-top:14px;border-top:1px solid rgba(255,255,255,0.1);">
            <a href="${{album.link}}" class="btn btn-outline" style="background:transparent;color:#fff;border-color:rgba(255,255,255,0.35);">Ver Página Completa del Tratamiento →</a>
            <a href="https://api.whatsapp.com/send?phone=526632061157&text=${{encodeURIComponent('Hola Nara Med Spa, vi la galería de Antes y Después de ' + album.title + ' y quiero agendar una valoración')}}" target="_blank" rel="noopener" class="btn btn-gold">Quiero Este Resultado · Agendar por WhatsApp →</a>
          </div>
        </div>
      `;
      modal.classList.add('open');
    }}

    function switchAlbumPhoto(albumKey, idx) {{
      openAlbumModal(albumKey, idx);
    }}

    function closeGlobalModal(e, force = false) {{
      const modal = document.getElementById('globalModal');
      if (force || (e && e.target === modal)) {{
        document.getElementById('globalModalBody').innerHTML = '';
        modal.classList.remove('open');
      }}
    }}
  </script>
"""

# ===========================================================================
# CATÁLOGO MAESTRO DE SERVICIOS (57 TRATAMIENTOS) + ÍNDICE GLOBAL DE BÚSQUEDA
# ===========================================================================
SERVICE_CATEGORIES = [
    ("rejuvenecimiento", "Rejuvenecimiento y Toxina", "servicio-toxina-botulinica.html", "Ver Toxina y Rejuvenecimiento →"),
    ("rellenos", "Rellenos y Armonización", "servicio-armonizacion-facial.html", "Ver Armonización y Rellenos →"),
    ("ojos-pdrn", "Contorno de Ojos y PDRN", "servicio-pdrn-rejuvenecimiento.html", "Ver PDRN y Ojos →"),
    ("dermatologia", "Dermatología y Corporal", "servicio-piel-corporal.html", "Ver Piel y Corporal →"),
    ("aparatologia", "Aparatología Avanzada", "servicio-aparatologia.html", "Ver Aparatología →"),
    ("cosmetologia", "Cosmetología Clínica", "servicio-cosmetologia.html", "Ver Cosmetología Clínica →"),
    ("sueroterapia", "Sueroterapia IV", "sueroterapia.html", "Ver Lounge de Sueros IV →"),
]

CAT_LABEL_MAP = {k: label for k, label, _, _ in SERVICE_CATEGORIES}

SERVICE_CATALOG = [
    # --- Rejuvenecimiento y Toxina (8) ---
    {"title": "Líneas de Expresión (Frente, Entrecejo y Patas de Gallo)", "category": "rejuvenecimiento", "url": "servicio-toxina-botulinica.html#lineas", "badge": "Toxina Botulínica", "desc": "Relaja suavemente músculos faciales para evitar pliegues logrando un rostro descansado y natural.", "keywords": "botox toxina botulinica arrugas frente entrecejo patas de gallo lineas de expresion envejecimiento rejuvenecimiento"},
    {"title": "Baby Botox Preventivo", "category": "rejuvenecimiento", "url": "servicio-toxina-botulinica.html#baby-botox", "badge": "Preventivo", "desc": "Micro-dosis desde los 23–30 años para prevenir surcos permanentes conservando naturalidad en tu gesto.", "keywords": "baby botox preventivo microdosis toxina arrugas finas jovenes rejuvenecimiento"},
    {"title": "Tratamiento de Bruxismo (Músculo Masetero)", "category": "rejuvenecimiento", "url": "servicio-toxina-botulinica.html#bruxismo", "badge": "Terapéutico", "desc": "Libera tensión mandibular, protege el desgaste dental y afina un rostro de contorno cuadrado.", "keywords": "bruxismo masetero apretar dientes mandibula afinamiento facial dolor quijada botox terapeutico"},
    {"title": "Corrección de Sonrisa Gingival", "category": "rejuvenecimiento", "url": "servicio-toxina-botulinica.html#sonrisa-gingival", "badge": "Toxina Terapéutica", "desc": "Disminuye la exposición excesiva de encía superior al sonreír de forma sutil y armónica.", "keywords": "sonrisa gingival encia botox sonrisa alta labios"},
    {"title": "Sudoración Excesiva (Hiperhidrosis)", "category": "rejuvenecimiento", "url": "servicio-toxina-botulinica.html#hiperhidrosis", "badge": "Control Médico", "desc": "Bloquea temporalmente las glándulas sudoríparas hiperactivas en axilas, palmas o plantas.", "keywords": "sudoracion excesiva hiperhidrosis sudor axilas manos pies botox"},
    {"title": "Levantamiento Facial con Hilos Tensores PDO", "category": "rejuvenecimiento", "url": "servicio-pdrn-rejuvenecimiento.html#hilos-pdo", "badge": "Lifting sin Cirugía", "desc": "Hilos espiculados reabsorbibles que reposicionan tejidos para lograr un efecto lifting inmediato sin quirófano.", "keywords": "hilos tensores pdo espiculados lifting facial sin cirugia flacidez jowls mejillas"},
    {"title": "Revitalizante Facial con Hilos Lisos PDO", "category": "rejuvenecimiento", "url": "servicio-pdrn-rejuvenecimiento.html#hilos-lisos", "badge": "Redensificación", "desc": "Red de hilos monofilamento que estimula la síntesis progresiva de colágeno sin aportar volumen extra.", "keywords": "hilos lisos pdo monofilamento revitalizante colageno flacidez firmeza textura nuevo"},
    {"title": "Bioestimulación de Colágeno y Skinbooster", "category": "rejuvenecimiento", "url": "servicio-pdrn-rejuvenecimiento.html#colageno", "badge": "Firmeza y Elasticidad", "desc": "Combate flacidez y nutre la piel en profundidad con ácido hialurónico e hidroxiapatita de calcio.", "keywords": "bioestimulacion colageno skinbooster radiesse sculptra hidroxiapatita hidratacion profunda flacidez firmeza"},

    # --- Rellenos y Armonización (10) ---
    {"title": "Perfilado e Hidratación Labial Natural", "category": "rellenos", "url": "servicio-labios.html#perfilado", "badge": "Ácido Hialurónico", "desc": "Define bordes, corrige resequedad y aporta jugosidad sutil respetando la anatomía de tus labios.", "keywords": "labios boca perfilado hidratacion acido hialuronico relleno labios natural"},
    {"title": "Técnica Labios Rusos (Russian Lips)", "category": "rellenos", "url": "servicio-labios.html#russian-lips", "badge": "Volumen Definido", "desc": "Eleva verticalmente el labio y realza el arco de Cupido logrando proyección definida sin efecto pato.", "keywords": "labios rusos russian lips volumen arco de cupido aumento labios relleno boca acido hialuronico"},
    {"title": "Corrección de Asimetrías y Rejuvenecimiento Labial", "category": "rellenos", "url": "servicio-labios.html#correccion", "badge": "Diseño Labial", "desc": "Restaura soporte en comisuras y equilibra la proporción entre el labio superior e inferior.", "keywords": "asimetria labios comisuras rejuvenecimiento labial relleno labios correccion codigo de barras"},
    {"title": "Rectificación de Dorso y Giba Nasal", "category": "rellenos", "url": "servicio-rinomodelacion.html#dorso", "badge": "Sin Cirugía", "desc": "Suaviza el caballete o giba dorsal alineando el puente nasal al instante con ácido hialurónico.", "keywords": "rinomodelacion nariz giba caballete dorso nasal sin cirugia rino acido hialuronico"},
    {"title": "Elevación y Proyección de Punta Nasal", "category": "rellenos", "url": "servicio-rinomodelacion.html#punta", "badge": "Perfil Armónico", "desc": "Soporte preciso en columela y punta para corregir caída al sonreír y afinar el perfil.", "keywords": "rinomodelacion punta nasal caida elevar nariz respingada nariz sin cirugia"},
    {"title": "Perfiloplastia (Nariz + Mentón + Labios)", "category": "rellenos", "url": "servicio-rinomodelacion.html#rino-armonizacion", "badge": "Tres Tercios", "desc": "Combina rinomodelación con mentón o labios para equilibrar los tres tercios faciales.", "keywords": "perfiloplastia nariz menton labios perfil facial armonizacion sin cirugia"},
    {"title": "Contorno y Marcaje Mandibular", "category": "rellenos", "url": "servicio-armonizacion-facial.html#mandibula", "badge": "Definición Facial", "desc": "Define borde mandibular y ángulo gonial con AH o hidroxiapatita disimulando la papada.", "keywords": "mandibula marcaje mandibular contorno jawline papada angulo gonial acido hialuronico hombre mujer"},
    {"title": "Relleno y Proyección de Mentón", "category": "rellenos", "url": "servicio-armonizacion-facial.html#menton", "badge": "Tercio Inferior", "desc": "Corrige mentón retraído y estiliza el perfil del tercio inferior al instante sin incapacidad.", "keywords": "menton barbilla proyeccion relleno menton retraido perfil papada"},
    {"title": "Relleno de Pómulos (Efecto Lifting)", "category": "rellenos", "url": "servicio-armonizacion-facial.html#pomulos", "badge": "Tercio Medio", "desc": "Restaura soporte del tercio medio y suaviza surcos nasogenianos logrando efecto lifting sutil.", "keywords": "pomulos mejillas lifting surcos nasogenianos relleno pomulos soporte facial"},
    {"title": "Armonización Facial Full Face", "category": "rellenos", "url": "servicio-armonizacion-facial.html#armonizacion-total", "badge": "Plan Integral", "desc": "Protocolo integral personalizado que alinea nariz, labios, pómulos, mentón y mandíbula.", "keywords": "armonizacion facial full face equilibrio facial rellenos acido hialuronico perfil"},

    # --- Contorno de Ojos y PDRN (4) ---
    {"title": "ADN de Salmón Facial (PDRN)", "category": "ojos-pdrn", "url": "servicio-pdrn-rejuvenecimiento.html#pdrn", "badge": "Regenerativo", "desc": "Polinucleótidos regenerativos que devuelven firmeza, luminosidad, elasticidad e hidratación celular.", "keywords": "adn de salmon pdrn polinucleotidos regeneracion facial luminosidad piel glow"},
    {"title": "Corrección y Relleno de Ojeras", "category": "ojos-pdrn", "url": "servicio-pdrn-rejuvenecimiento.html#ojeras", "badge": "Mirada Descansada", "desc": "Trata hundimientos profundos o pigmentación en párpado inferior devolviendo frescura a la mirada.", "keywords": "ojeras hundidas relleno ojeras ojos cansados acido hialuronico pigmentacion mirada"},
    {"title": "Tratamiento de Bolsas Subpalpebrales", "category": "ojos-pdrn", "url": "servicio-pdrn-rejuvenecimiento.html#bolsas-subpalpebrales", "badge": "Contorno de Ojos", "desc": "Enzimas específicas y bioestimulación periocular para desinflamar bolsas y tensar piel fina.", "keywords": "bolsas subpalpebrales bolsas en los ojos parpados inflamados ojeras enzimas periocular"},
    {"title": "ADN de Salmón y Enzimas en Contorno de Ojos", "category": "ojos-pdrn", "url": "servicio-pdrn-rejuvenecimiento.html#pdrn-ojos", "badge": "Periocular", "desc": "Enzimas Specific Periocular y PDRN para suavizar líneas finas y mejorar tono del párpado.", "keywords": "adn salmon ojos pdrn ojos contorno de ojos lineas finas periocular enzimas"},

    # --- Dermatología y Corporal (8) ---
    {"title": "Relleno y Proyección de Glúteos sin Cirugía", "category": "dermatologia", "url": "servicio-piel-corporal.html#gluteos", "badge": "AH Corporal", "desc": "Aumenta volumen, mejora proyección y corrige depresiones ('hip dips') sin pasar por quirófano.", "keywords": "relleno gluteos aumento gluteos sin cirugia hip dips pompis caderas acido hialuronico corporal"},
    {"title": "Control Médico de Peso (Tirzepatida) y Quemador", "category": "dermatologia", "url": "servicio-piel-corporal.html#tirzepatida", "badge": "Reducción de Tallas", "desc": "Programa supervisado con Tirzepatida para regular apetito y glucosa con enzimas lipo-reductoras.", "keywords": "bajar de peso tirzepatida mounjaro adelgazar control de peso grasa obesidad apetito quemador"},
    {"title": "Péptidos (Quemador de Grasa Otesaly)", "category": "dermatologia", "url": "servicio-piel-corporal.html#peptidos-otesaly", "badge": "Grasa Localizada", "desc": "Péptidos biomiméticos y quemador Otesaly para disolver adiposidad en papada, abdomen, flancos o brazos.", "keywords": "peptidos otesaly quemador de grasa lipo sin cirugia grasa localizada papada abdomen brazos"},
    {"title": "Control Clínico de Acné y Piel Grasa", "category": "dermatologia", "url": "servicio-piel-corporal.html#acne", "badge": "Equilibrium & Multivit", "desc": "Renueva la capa superficial, controla brotes activos, cierra poros dilatados y atenúa marcas post-acné.", "keywords": "acne espinillas barros piel grasa poros dilatados marcas cicatrices enzimas"},
    {"title": "Súper Despigmentante de Melasma y Manchas", "category": "dermatologia", "url": "servicio-piel-corporal.html#melasma", "badge": "Enzimas Radiant", "desc": "Trata melasma, lentigo solar, manchas hormonales y pigmentación postinflamatoria en rostro y cuerpo.", "keywords": "melasma manchas paño despigmentante manchas solares hiperpigmentacion cara"},
    {"title": "Verrugas (Plasma Pen)", "category": "dermatologia", "url": "servicio-piel-corporal.html#verrugas", "badge": "Remoción Precisa", "desc": "Eliminación controlada de verrugas, acrocordones y lesiones benignas sin bisturí ni puntos.", "keywords": "verrugas verruga mezquinos mezquino plasma plasma pen lunares fibromas fibroma acrocordones quitar verrugas dermatologia"},
    {"title": "Eliminación de Várices y Anti-Celulitis", "category": "dermatologia", "url": "servicio-piel-corporal.html#varices", "badge": "Piernas Impecables", "desc": "Trata arañitas vasculares (telangiectasias) y mejora la apariencia de piel de naranja.", "keywords": "varices aranitas vasculares piernas celulitis piel de naranja anti celulitis"},
    {"title": "Rejuvenecimiento de Cuello, Manos y Cabello", "category": "dermatologia", "url": "servicio-piel-corporal.html#cuello-manos", "badge": "Cuidado Integral", "desc": "Enzimas Specific Hands, tensado de cuello y mesoterapia capilar médica contra caída de cabello.", "keywords": "cuello manos cabello caida de cabello alopecia mesoterapia capilar enzimas reafirmantes"},

    # --- Aparatología Avanzada (11) ---
    {"title": "Ultraformer (HIFU Facial y Corporal)", "category": "aparatologia", "url": "servicio-aparatologia.html#hifu", "badge": "Lifting sin Agujas", "desc": "Ultrasonido micro y macrofocalizado de alta frecuencia para tensar y elevar rostro o cuerpo.", "keywords": "ultraformer hifu ultrasonido lifting sin agujas flacidez papada reafirmar aparatologia"},
    {"title": "Láser CO2 Fraccionado", "category": "aparatologia", "url": "servicio-aparatologia.html#co2", "badge": "Renovación Dérmica", "desc": "Activa colágeno, suaviza arrugas profundas, cicatrices de acné y renueva la textura cutánea.", "keywords": "laser co2 fraccionado cicatrices acne arrugas profundas marcas textura piel"},
    {"title": "Picoláser", "category": "aparatologia", "url": "servicio-aparatologia.html#picolaser", "badge": "Manchas y Tatuajes", "desc": "Pulsos en picosegundos para fragmentar melasma, manchas solares, marcas post-acné y tatuajes.", "keywords": "picolaser pico laser manchas melasma tatuajes borrar tatuaje cicatrices pigmento"},
    {"title": "Endoláser (Perfilado Láser)", "category": "aparatologia", "url": "servicio-aparatologia.html#endolaser", "badge": "Tensado Subdérmico", "desc": "Fibra óptica láser que reduce grasa localizada en papada y tercio inferior y retrae la piel.", "keywords": "endolaser endolift perfilado laser papada grasa subdermica tensado flacidez mandibula"},
    {"title": "Cámara Hiperbárica", "category": "aparatologia", "url": "servicio-aparatologia.html#camara-hiperbarica", "badge": "Oxigenación Celular", "desc": "Terapia de oxígeno hiperbárico para regeneración celular, desinflamación y recuperación rápida.", "keywords": "camara hiperbarica oxigeno hiperbarico recuperacion desinflamacion energia regeneracion celular"},
    {"title": "Radiofrecuencia Facial", "category": "aparatologia", "url": "servicio-aparatologia.html#rf-facial", "badge": "Firmeza Inmediata", "desc": "Energía térmica dérmica no invasiva para reafirmar óvalo facial y aportar luminosidad inmediata.", "keywords": "radiofrecuencia facial rf firmeza colageno flacidez luminosidad lifting suave"},
    {"title": "Radiofrecuencia Fraccionada en Rostro y Papada", "category": "aparatologia", "url": "servicio-aparatologia.html#rf-fraccionada", "badge": "Tensado Profundo", "desc": "Remodelación térmica fraccionada para flacidez en mejillas, línea mandibular, papada y poros.", "keywords": "radiofrecuencia fraccionada morpheus papada flacidez poros cicatrices mandibula rostro"},
    {"title": "Hollywood Peel", "category": "aparatologia", "url": "servicio-aparatologia.html#hollywood-peel", "badge": "Glass Skin", "desc": "Peeling láser con carbón activado para limpiar poros, regular grasa e iluminar sin tiempo de reposo.", "keywords": "hollywood peel carbon activado laser poros grasa luminosidad evento peeling"},
    {"title": "IPL (Luz Pulsada Intensa)", "category": "aparatologia", "url": "servicio-aparatologia.html#ipl", "badge": "Fotorrejuvenecimiento", "desc": "Atenúa manchas solares, rojeces, rosácea leve y daño solar para lograr un tono uniforme.", "keywords": "ipl luz pulsada intensa manchas solares rojeces rosacea fotorrejuvenecimiento"},
    {"title": "Microneedling con PDRN de Salmón", "category": "aparatologia", "url": "servicio-aparatologia.html#microneedling-pdrn", "badge": "Regeneración", "desc": "Microcanales dérmicos controlados combinados con ADN de salmón para cerrar poros y revitalizar.", "keywords": "microneedling dermapen pdrn adn de salmon microagujas poros cicatrices regeneracion"},
    {"title": "Depilación Láser Tridiodo (Soprano Titanium)", "category": "aparatologia", "url": "servicio-aparatologia.html#soprano", "badge": "Hasta 90% Menos Vello", "desc": "Depilación rápida, cómoda y segura para todo tipo de piel y vello; previene la foliculitis.", "keywords": "depilacion laser soprano titanium tridiodo vello definitiva foliculitis axilas bikini piernas"},

    # --- Cosmetología Clínica (12) ---
    {"title": "Limpiezas Faciales Personalizadas", "category": "cosmetologia", "url": "servicio-cosmetologia.html#faciales", "badge": "Valoración Previa", "desc": "Extracción profunda, alta frecuencia, mascarillas e hidratación adaptadas a tu biotipo de piel.", "keywords": "limpieza facial profunda faciales extraccion puntos negros hidratacion cosmetologia cosmiatra"},
    {"title": "Microdermoabrasión", "category": "cosmetologia", "url": "servicio-cosmetologia.html#microdermoabrasion", "badge": "Punta de Diamante", "desc": "Exfoliación mecánica controlada que retira células muertas, afina poros y suaviza textura.", "keywords": "microdermoabrasion punta de diamante exfoliacion poros textura piel suave facial cosmetologia"},
    {"title": "Tratamiento Despigmentante (Cosmetología)", "category": "cosmetologia", "url": "servicio-cosmetologia.html#tratamiento-despigmentante", "badge": "Tono Uniforme", "desc": "Protocolo cosmiátrico para aclarar manchas superficiales, marcas solares y unificar el tono.", "keywords": "tratamiento despigmentante manchas superficiales tono uniforme cosmetologia aclarante facial"},
    {"title": "Desintoxicación Iónica de Pies", "category": "cosmetologia", "url": "servicio-cosmetologia.html#desintoxicacion-ionica", "badge": "Detox y Bienestar", "desc": "Pediluvio iónico relajante para sensación de ligereza y bienestar circulatorio integral.", "keywords": "desintoxicacion ionica pies detox ionico pediluvio circulacion bienestar spa"},
    {"title": "Masajes Manuales Terapéuticos y Relajantes", "category": "cosmetologia", "url": "servicio-cosmetologia.html#masajes", "badge": "Bienestar Físico", "desc": "Masaje descontracturante, craneofacial, terapéutico, circulatorio y deportivo con especialista.", "keywords": "masajes relajante descontracturante terapeutico craneofacial deportivo espalda estres masoterapia"},
    {"title": "Masaje Reductivo", "category": "cosmetologia", "url": "servicio-cosmetologia.html#masaje-reductivo", "badge": "Moldeo Manual", "desc": "Técnicas manuales y drenaje moldeador para movilizar grasa localizada y estilizar medidas.", "keywords": "masaje reductivo moldeador medidas abdomen cintura drenaje grasa"},
    {"title": "Cavitación", "category": "cosmetologia", "url": "servicio-cosmetologia.html#cavitacion", "badge": "Reducción sin Agujas", "desc": "Ultrasonido estético de baja frecuencia para reducir grasa localizada en abdomen, cintura o muslos.", "keywords": "cavitacion ultrasonido grasa localizada medidas abdomen piernas brazos sin agujas"},
    {"title": "Radiofrecuencia Corporal", "category": "cosmetologia", "url": "servicio-cosmetologia.html#radiofrecuencia-corporal", "badge": "Reafirmación", "desc": "Calor terapéutico que estimula colágeno y firmeza en abdomen, brazos y piernas con flacidez.", "keywords": "radiofrecuencia corporal rf flacidez firmeza abdomen brazos piernas reafirmante"},
    {"title": "Levantamiento de Glúteos (No Invasivo)", "category": "cosmetologia", "url": "servicio-cosmetologia.html#levantamiento-gluteos", "badge": "Tonificación", "desc": "Aparatología estética y maniobras moldeadoras para elevar y tonificar el contorno glúteo sin cirugía.", "keywords": "levantamiento de gluteos tonificar gluteos copa vacum pompis sin cirugia cosmetologia"},
    {"title": "Cintura Perfecta", "category": "cosmetologia", "url": "servicio-cosmetologia.html#cintura-perfecta", "badge": "Definición Silueta", "desc": "Sesiones personalizadas de moldeo manual y aparatología para afinar y definir la cintura.", "keywords": "cintura perfecta moldeo silueta abdomen afinar cintura corporal"},
    {"title": "Anti Celulítico", "category": "cosmetologia", "url": "servicio-cosmetologia.html#anti-celulitico", "badge": "Piel Más Lisa", "desc": "Tratamiento drenante y reafirmante para atenuar visiblemente el aspecto de piel de naranja.", "keywords": "anti celulitico celulitis piel de naranja muslos gluteos drenaje reafirmante"},
    {"title": "Tratamientos Corporales No Invasivos", "category": "cosmetologia", "url": "servicio-cosmetologia.html#corporales", "badge": "Sin Cirugía", "desc": "Drenaje linfático, protocolos moldeadores y reafirmación corporal personalizada sin bisturí.", "keywords": "tratamientos corporales drenaje linfatico moldeadores reafirmacion retencion liquidos"},

    # --- Sueroterapia IV (4) ---
    {"title": "Sueroterapia NAD+", "category": "sueroterapia", "url": "sueroterapia.html#nad", "badge": "Longevidad Celular", "desc": "Coenzima intravenosa para energía mitocondrial, claridad mental y reparación celular/ADN.", "keywords": "suero nad nad+ sueroterapia iv longevidad energia antiedad claridad mental vitaminas"},
    {"title": "Sueroterapia Glutatión", "category": "sueroterapia", "url": "sueroterapia.html#glutation", "badge": "Detox y Piel", "desc": "Antioxidante maestro para detox hepático y luminosidad uniforme de la piel desde adentro.", "keywords": "suero glutation sueroterapia iv antioxidante detox higado piel luminosa manchas"},
    {"title": "Sueroterapia Power Boost", "category": "sueroterapia", "url": "sueroterapia.html#power-boost", "badge": "Energía y Defensas", "desc": "Multivitamínico energético ideal para rendimiento deportivo, laboral y alergias estacionales.", "keywords": "suero power boost energia vitaminas cansancio deporte alergias defensas sueroterapia iv"},
    {"title": "Megadosis Vitamina C", "category": "sueroterapia", "url": "sueroterapia.html#vitamina-c", "badge": "Inmunidad y Colágeno", "desc": "Infusión antioxidante de alta concentración para sistema inmune y síntesis natural de colágeno.", "keywords": "megadosis vitamina c suero vitamina c inmunidad defensas colageno antioxidante sueroterapia iv"},
]

SITE_PAGES_INDEX = [
    {"title": "Quiénes Somos y Equipo Médico", "url": "conocenos.html", "tag": "Equipo · Clínica", "desc": "Conoce a la Dra. Stephanie Flores (Céd. Prof. 11777648), Sherline González, Sherlyn Carballo, Karen Rangel, Lic. Mónica Casillas y Sara Aguirre.", "keywords": "doctores doctora doctoras medico medicos especialistas equipo quienes somos conocenos stephanie flores sherline gonzalez sherlyn carballo karen rangel monica casillas sara aguirre cosmetologa cosmiatra enfermera masajista masoterapeuta asesora cedula 11777648 cofepris historia"},
    {"title": "Nuestras Instalaciones (Consultorio 101)", "url": "conocenos.html#instalaciones", "tag": "Clínica · 7 Fotos", "desc": "Recorrido fotográfico por recepción, sala de espera, consultorio de valoración y nuestras cabinas en Torre Norte, Piso 1.", "keywords": "instalaciones cabinas recepcion consultorio 101 sala de espera fotos clinica torre norte piso 1 sueroterapia masajes cosmetologia"},
    {"title": "Ubicación, Horarios y Contacto", "url": "contacto.html", "tag": "Zona Río · Mapa", "desc": "Torre Norte, Av. Diego Rivera 2351, Piso 1, Consultorio 101, Tijuana. Lun–Vie 9–7, Sáb 9–6. Tel. +52 663 206 1157.", "keywords": "ubicacion direccion consultorio 101 torre norte piso 1 zona rio tijuana horario horarios mapa garita san ysidro otay aeropuerto telefono whatsapp cita agendar contacto como llegar estacionamiento"},
    {"title": "Calculadora de Paquetes y Ahorro", "url": "index.html#calculadora-paquetes", "tag": "Precios · Paquetes", "desc": "Cotiza tu paquete combinado en segundos, revisa descuentos y compara ahorro frente a San Diego y cirugía.", "keywords": "precios precio costo costos cuanto cuesta paquetes paquete descuento descuentos promociones ahorro calculadora cotizar presupuesto san diego"},
    {"title": "Simulador Facial Interactivo", "url": "index.html#simulador-facial", "tag": "Interactivo", "desc": "Haz clic en 7 zonas del rostro para descubrir qué tratamiento te conviene y qué pasa si lo postergas.", "keywords": "simulador rostro cara zonas diagnostico interactivo mapa facial que necesito"},
    {"title": "Galería de Antes y Después (55+ Casos)", "url": "antes-y-despues.html", "tag": "Resultados Reales", "desc": "Comparador interactivo deslizable y 7 álbumes completos de casos reales realizados en Nara Med Spa.", "keywords": "antes despues resultados fotos casos galeria albumes evidencia comparador reales"},
    {"title": "Catálogo Completo de Servicios (57)", "url": "servicios.html", "tag": "Todos los Servicios", "desc": "Buscador y filtros por categoría para explorar los 57 tratamientos vigentes de Medicina Estética, Aparatología, Cosmetología y Sueroterapia.", "keywords": "servicios servicio tratamientos tratamiento catalogo lista completa todos menu"},
    {"title": "Cosmetología Clínica (Subpágina)", "url": "servicio-cosmetologia.html", "tag": "Categoría", "desc": "Faciales personalizados, microdermoabrasión, cavitación, radiofrecuencia corporal, masajes y moldeo con Sherline González.", "keywords": "cosmetologia cosmiatria faciales limpieza facial masajes reductivo cavitacion gluteos cintura celulitis sherline"},
    {"title": "Aparatología Médica Avanzada (Subpágina)", "url": "servicio-aparatologia.html", "tag": "Categoría", "desc": "Ultraformer HIFU, Láser CO2, Picoláser, Endoláser, Cámara Hiperbárica, RF, Hollywood Peel, IPL, Microneedling y Soprano Titanium.", "keywords": "aparatologia tecnologia medica equipos laser hifu co2 picolaser endolaser hiperbarica soprano ipl"},
    {"title": "Sueroterapia IV Destacada (4 Fórmulas)", "url": "sueroterapia.html", "tag": "Servicio Estrella", "desc": "Infusiones intravenosas personalizadas de NAD+, Glutatión, Power Boost y Megadosis de Vitamina C.", "keywords": "sueroterapia sueros suero iv intravenosa vitaminoterapia nad glutation power boost vitamina c karen"},
    {"title": "Blog de Medicina Estética", "url": "blog.html", "tag": "Guías Médicas", "desc": "Artículos educativos sobre ADN de salmón (PDRN), labios con ácido hialurónico, rinomodelación y toxina botulínica.", "keywords": "blog articulos guias informacion aprender preguntas dudas pdrn labios rinomodelacion botox"},
    {"title": "Diagnóstico Técnico y SEO del Sitio Actual", "url": "auditoria.html", "tag": "Auditoría", "desc": "Reporte técnico y de oportunidades de mejora sobre naramedspa.com.", "keywords": "auditoria diagnostico reporte seo tecnico mejoras"},
]

SEARCH_INDEX_PAYLOAD = {
    "treatments": [
        {
            "title": s["title"],
            "url": s["url"],
            "tag": CAT_LABEL_MAP[s["category"]],
            "desc": s["desc"],
            "keywords": f"{s['keywords']} {s['badge']} {CAT_LABEL_MAP[s['category']]}",
        }
        for s in SERVICE_CATALOG
    ],
    "pages": SITE_PAGES_INDEX,
}

SEARCH_SCRIPT_TEMPLATE = r"""  <script>
    // -----------------------------------------------------------------------
    // BUSCADOR INTELIGENTE GLOBAL (NARA_SEARCH_INDEX + <dialog> + portada)
    // -----------------------------------------------------------------------
    window.NARA_SEARCH_INDEX = __NARA_SEARCH_INDEX__;

    (function initNaraGlobalSearch() {
      const INDEX = window.NARA_SEARCH_INDEX || { treatments: [], pages: [] };
      const QUICK_CHIPS = [
        { label: 'Doctores', q: 'doctores' },
        { label: 'Verrugas', q: 'verrugas' },
        { label: 'Botox', q: 'botox' },
        { label: 'Labios', q: 'labios' },
        { label: 'Cosmetología', q: 'cosmetologia' },
        { label: 'Picoláser', q: 'picolaser' },
        { label: 'Sueroterapia', q: 'sueroterapia' },
        { label: 'Precios', q: 'precios' },
        { label: 'Ubicación', q: 'ubicacion' }
      ];

      function esc(str) {
        return String(str || '').replace(/[&<>"']/g, (c) => ({
          '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
        }[c]));
      }

      function norm(str) {
        return String(str || '')
          .toLowerCase()
          .normalize('NFD')
          .replace(/[\u0300-\u036f]/g, '')
          .replace(/[^a-z0-9+]+/g, ' ')
          .trim();
      }

      function prepare(items) {
        return items.map((item) => ({
          ...item,
          _title: norm(item.title),
          _tag: norm(item.tag),
          _desc: norm(item.desc),
          _kw: norm(item.keywords)
        }));
      }

      const TREATMENTS = prepare(INDEX.treatments || []);
      const PAGES = prepare(INDEX.pages || []);

      function scoreItem(item, qNorm, tokens) {
        let score = 0;
        if (item._title === qNorm) score += 140;
        else if (item._title.includes(qNorm)) score += 90;
        if (item._kw.split(' ').includes(qNorm)) score += 80;
        else if (item._kw.includes(qNorm)) score += 55;
        if (item._tag.includes(qNorm)) score += 45;
        if (item._desc.includes(qNorm)) score += 25;

        let matchedTokens = 0;
        for (const tok of tokens) {
          if (!tok) continue;
          let hit = false;
          if (item._title.includes(tok)) { score += 30; hit = true; }
          if (item._kw.split(' ').some((w) => w === tok)) { score += 28; hit = true; }
          else if (item._kw.split(' ').some((w) => w.startsWith(tok))) { score += 18; hit = true; }
          else if (item._kw.includes(tok)) { score += 12; hit = true; }
          if (item._tag.includes(tok)) { score += 14; hit = true; }
          if (item._desc.includes(tok)) { score += 8; hit = true; }
          if (hit) matchedTokens++;
        }

        if (tokens.length > 0 && matchedTokens < tokens.length) return 0;
        return score;
      }

      function search(query) {
        const qNorm = norm(query);
        if (!qNorm) return { treatments: [], pages: [], empty: true };
        const tokens = qNorm.split(' ').filter(Boolean);
        const rank = (arr, limit) => arr
          .map((item) => ({ item, score: scoreItem(item, qNorm, tokens) }))
          .filter((x) => x.score > 0)
          .sort((a, b) => b.score - a.score || a.item.title.localeCompare(b.item.title, 'es'))
          .slice(0, limit)
          .map((x) => x.item);
        return {
          pages: rank(PAGES, 6),
          treatments: rank(TREATMENTS, 10),
          empty: false
        };
      }

      function renderGroupHtml(title, items) {
        if (!items.length) return '';
        const list = items.map((it) => `
          <li>
            <a class="nara-search-item" href="${esc(it.url)}">
              <div class="nara-search-item-main">
                <span class="nara-search-item-title">${esc(it.title)}</span>
                <span class="nara-search-item-desc">${esc(it.desc)}</span>
              </div>
              <span class="nara-search-item-tag">${esc(it.tag)}</span>
            </a>
          </li>
        `).join('');
        return `
          <div class="nara-search-group">
            <div class="nara-search-group-title">
              <span>${esc(title)}</span>
              <span>${items.length}</span>
            </div>
            <ul class="nara-search-list">${list}</ul>
          </div>
        `;
      }

      function renderResultsHtml(query, showSuggestionsWhenEmpty) {
        const res = search(query);
        if (res.empty) {
          if (!showSuggestionsWhenEmpty) return '';
          const chips = QUICK_CHIPS.map((c) => `<button type="button" class="nara-sugg-chip" data-dialog-q="${esc(c.q)}">${esc(c.label)}</button>`).join('');
          return `
            <p class="nara-search-hint">Búsquedas frecuentes</p>
            <div class="nara-search-chips">${chips}</div>
            <div class="nara-search-group">
              <div class="nara-search-group-title"><span>Accesos rápidos</span><span>4</span></div>
              <ul class="nara-search-list">
                <li><a class="nara-search-item" href="servicios.html"><div class="nara-search-item-main"><span class="nara-search-item-title">Catálogo Completo de Servicios (57)</span><span class="nara-search-item-desc">Explora y filtra todos los tratamientos vigentes en un solo lugar.</span></div><span class="nara-search-item-tag">Catálogo</span></a></li>
                <li><a class="nara-search-item" href="conocenos.html"><div class="nara-search-item-main"><span class="nara-search-item-title">Quiénes Somos y Equipo Médico</span><span class="nara-search-item-desc">Dra. Stephanie Flores, especialistas certificadas y nuestras 7 instalaciones.</span></div><span class="nara-search-item-tag">Equipo</span></a></li>
                <li><a class="nara-search-item" href="index.html#calculadora-paquetes"><div class="nara-search-item-main"><span class="nara-search-item-title">Calculadora de Paquetes y Ahorro</span><span class="nara-search-item-desc">Combina procedimientos y calcula tu ahorro estimado.</span></div><span class="nara-search-item-tag">Precios</span></a></li>
                <li><a class="nara-search-item" href="contacto.html"><div class="nara-search-item-main"><span class="nara-search-item-title">Ubicación, Horarios y Contacto</span><span class="nara-search-item-desc">Torre Norte, Piso 1, Consultorio 101 · Zona Río, Tijuana.</span></div><span class="nara-search-item-tag">Mapa</span></a></li>
              </ul>
            </div>
          `;
        }

        const total = res.treatments.length + res.pages.length;
        if (!total) {
          const wa = 'https://api.whatsapp.com/send?phone=526632061157&text=' + encodeURIComponent('Hola Nara Med Spa, busqué "' + query + '" en su sitio web y me gustaría recibir orientación.');
          return `
            <div class="nara-search-empty">
              <strong style="display:block;color:#2A2220;margin-bottom:6px;">No encontramos coincidencias exactas para «${esc(query)}»</strong>
              <p style="font-size:0.84rem;margin-bottom:14px;">Prueba con términos como <em>botox, verrugas, doctores, cosmetología, picoláser, labios</em> o <em>precios</em>.</p>
              <div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;">
                <a href="servicios.html" class="btn btn-outline" style="padding:8px 16px;font-size:0.8rem;">Explorar los 57 Servicios</a>
                <a href="${esc(wa)}" target="_blank" rel="noopener" class="btn btn-gold" style="padding:8px 16px;font-size:0.8rem;">Preguntar por WhatsApp →</a>
              </div>
            </div>
          `;
        }

        // Priorizar Páginas / Equipo cuando la búsqueda es claramente de navegación/equipo; si no, Tratamientos primero.
        const qNorm = norm(query);
        const pageFirst = /\b(doctor|doctores|doctora|doctoras|medico|medicos|especialista|especialistas|equipo|quienes|conocenos|stephanie|sherline|sherlyn|karen|monica|sara|instalaciones|cabinas|recepcion|ubicacion|direccion|horario|mapa|garita|telefono|cita|agendar|precios|costo|paquetes|calculadora|simulador|antes|despues|resultados|fotos|catalogo|servicios)\b/.test(qNorm);
        const gPages = renderGroupHtml('Páginas / Equipo', res.pages);
        const gTreats = renderGroupHtml('Tratamientos', res.treatments);
        return pageFirst ? (gPages + gTreats) : (gTreats + gPages);
      }

      // --- 1. Modal nativo <dialog id="naraSearchDialog"> ---
      const dialog = document.getElementById('naraSearchDialog');
      const openBtn = document.getElementById('openSearchBtn');
      const modalInput = document.getElementById('naraSearchInput');
      const modalBody = document.getElementById('naraSearchBody');
      let activeIdx = -1;

      function updateModalResults() {
        if (!modalBody || !modalInput) return;
        activeIdx = -1;
        modalBody.innerHTML = renderResultsHtml(modalInput.value, true);
        modalBody.querySelectorAll('[data-dialog-q]').forEach((chip) => {
          chip.addEventListener('click', () => {
            modalInput.value = chip.getAttribute('data-dialog-q') || '';
            updateModalResults();
            modalInput.focus();
          });
        });
      }

      function openSearchModal(initialQuery) {
        if (!dialog) return;
        const navbar = document.getElementById('navbar');
        if (navbar) navbar.classList.remove('menu-open');
        if (typeof initialQuery === 'string' && modalInput) modalInput.value = initialQuery;
        updateModalResults();
        if (!dialog.open) dialog.showModal();
        setTimeout(() => { if (modalInput) modalInput.focus(); }, 20);
      }

      window.openNaraSearch = openSearchModal;

      if (openBtn) openBtn.addEventListener('click', () => openSearchModal());
      if (modalInput) {
        modalInput.addEventListener('input', updateModalResults);
        modalInput.addEventListener('keydown', (e) => {
          if (e.key === 'Escape' && dialog && dialog.open) {
            e.preventDefault();
            dialog.close();
            return;
          }
          if (!modalBody) return;
          const items = Array.from(modalBody.querySelectorAll('a.nara-search-item'));
          if (!items.length) return;
          if (e.key === 'ArrowDown') {
            e.preventDefault();
            activeIdx = (activeIdx + 1) % items.length;
          } else if (e.key === 'ArrowUp') {
            e.preventDefault();
            activeIdx = (activeIdx - 1 + items.length) % items.length;
          } else if (e.key === 'Enter' && activeIdx >= 0 && items[activeIdx]) {
            e.preventDefault();
            items[activeIdx].click();
            return;
          } else {
            return;
          }
          items.forEach((el, idx) => el.classList.toggle('is-active', idx === activeIdx));
          items[activeIdx].scrollIntoView({ block: 'nearest' });
        });
      }

      if (dialog) {
        // Fallback para navegadores sin closedby="any" (ej. Safari)
        if (!('closedBy' in HTMLDialogElement.prototype)) {
          dialog.addEventListener('click', (event) => {
            if (event.target !== dialog) return;
            const rect = dialog.getBoundingClientRect();
            const inside = rect.top <= event.clientY && event.clientY <= rect.top + rect.height &&
                           rect.left <= event.clientX && event.clientX <= rect.left + rect.width;
            if (!inside) dialog.close();
          });
        }
        dialog.addEventListener('close', () => { dialog.returnValue = ''; });
      }

      document.addEventListener('keydown', (e) => {
        if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
          e.preventDefault();
          if (dialog && dialog.open) dialog.close();
          else openSearchModal();
        } else if (e.key === '/' && !(dialog && dialog.open)) {
          const tag = (document.activeElement && document.activeElement.tagName || '').toLowerCase();
          if (tag !== 'input' && tag !== 'textarea' && tag !== 'select' && !document.activeElement.isContentEditable) {
            e.preventDefault();
            openSearchModal();
          }
        }
      });

      // --- 2. Barra de búsqueda visible en portada (index.html) ---
      const homeInput = document.getElementById('homeSearchInput');
      const homeClear = document.getElementById('homeSearchClear');
      const homeResults = document.getElementById('homeSearchResults');
      const homeStrip = document.getElementById('nara-quick-search');

      function updateHomeResults() {
        if (!homeInput || !homeResults) return;
        const val = homeInput.value.trim();
        if (homeClear) homeClear.classList.toggle('visible', val.length > 0);
        if (!val) {
          homeResults.classList.remove('open');
          homeResults.innerHTML = '';
          return;
        }
        homeResults.innerHTML = renderResultsHtml(val, false);
        homeResults.classList.add('open');
      }

      if (homeInput) {
        homeInput.addEventListener('input', updateHomeResults);
        homeInput.addEventListener('focus', () => { if (homeInput.value.trim()) updateHomeResults(); });
        homeInput.addEventListener('keydown', (e) => {
          if (e.key === 'Escape') {
            homeInput.value = '';
            updateHomeResults();
            homeInput.blur();
          } else if (e.key === 'Enter') {
            const first = homeResults && homeResults.querySelector('a.nara-search-item');
            if (first) { e.preventDefault(); first.click(); }
          }
        });
      }
      if (homeClear && homeInput) {
        homeClear.addEventListener('click', () => {
          homeInput.value = '';
          updateHomeResults();
          homeInput.focus();
        });
      }
      document.querySelectorAll('[data-home-q]').forEach((chip) => {
        chip.addEventListener('click', () => {
          if (!homeInput) return;
          homeInput.value = chip.getAttribute('data-home-q') || '';
          updateHomeResults();
          homeInput.focus();
        });
      });
      if (homeStrip && homeResults) {
        document.addEventListener('click', (e) => {
          if (!homeStrip.contains(e.target)) homeResults.classList.remove('open');
        });
      }

      // Exponer helper de normalización para servicios.html
      window.naraNormText = norm;
      window.naraEscHtml = esc;
    })();
  </script>
"""

SEARCH_SCRIPT = SEARCH_SCRIPT_TEMPLATE.replace(
    "__NARA_SEARCH_INDEX__",
    json.dumps(SEARCH_INDEX_PAYLOAD, ensure_ascii=False, separators=(",", ":")),
)

def write_page(filename, title, meta_desc, active_nav, body_html):
    html = f"""<!DOCTYPE html>
<html lang="es-MX">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="robots" content="noindex, nofollow" />
  <title>{title}</title>
  <meta name="description" content="{meta_desc}" />
  <link rel="icon" href="https://naramedspa.com/wp-content/uploads/2024/10/Diseno-sin-titulo-16.png" type="image/png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&family=Moon+Dance&display=swap" rel="stylesheet" />
  <style>{SHARED_CSS}</style>
</head>
<body>
{render_header(active_nav)}
{body_html}
{render_footer()}
{SHARED_SCRIPT}
{SEARCH_SCRIPT}
</body>
</html>
"""
    with open(os.path.join(OUT_DIR, filename), "w", encoding="utf-8") as f:
        f.write(html)

# ===========================================================================
# 1. PÁGINA DE INICIO (index.html) CON 3 SUPER-WIDGETS INTERACTIVOS
# ===========================================================================
album_cards_home = ""
for key, alb in ALBUMS.items():
    cover = alb["photos"][0][0]
    count = len(alb["photos"])
    album_cards_home += f"""
        <article class="card reveal-up" style="cursor:pointer;" onclick="openAlbumModal('{key}', 0)">
          <div class="card-img" style="height:265px;">
            <img src="{cover}" alt="Antes y Después {alb['title']} en Nara Med Spa Tijuana" loading="lazy" />
            <span class="card-badge">📸 {count} Fotos Reales · Clic para abrir álbum</span>
          </div>
          <div class="card-body">
            <span style="font-size:0.75rem;font-weight:800;color:var(--rose-deep);text-transform:uppercase;letter-spacing:0.06em;">{alb['category']}</span>
            <h3>{alb['short']}</h3>
            <p>{alb['desc']}</p>
            <div style="display:flex;justify-content:space-between;align-items:center;padding-top:12px;border-top:1px solid rgba(0,0,0,0.06);">
              <span style="color:var(--rose-deep);font-weight:800;font-size:0.86rem;">Abrir Galería ({count} casos) →</span>
              <a href="{alb['service_link']}" onclick="event.stopPropagation();" style="font-size:0.8rem;color:var(--text-muted);text-decoration:underline;">Ver servicio</a>
            </div>
          </div>
        </article>
    """

HOME_BODY = f"""
  <!-- HERO PRINCIPAL CON ANIMACIONES Y ACCESO RÁPIDO A SIMULADORES -->
  <section style="padding: 58px 24px 76px; background: radial-gradient(circle at 85% 15%, rgba(191, 138, 142, 0.25) 0%, transparent 45%), linear-gradient(180deg, #faf6f3 0%, #f3e7e3 100%);">
    <div class="container" style="display:grid;grid-template-columns:1.05fr 0.95fr;gap:44px;align-items:center;">
      <div class="reveal-up in-view">
        <div class="eyebrow">✦ Clínica de Medicina Estética y Cosmetología · Zona Río, Tijuana</div>
        <h1 style="font-size:clamp(2.5rem, 4.6vw, 4.2rem);line-height:1.06;margin-bottom:18px;">Tu belleza en <em class="script" style="color:var(--rose-deep);font-size:1.3em;">manos médicas expertas</em>, resultados sin cirugía.</h1>
        <p style="font-size:1.05rem;color:var(--text-muted);margin-bottom:26px;max-width:590px;">
          Exterioriza tu belleza interior en Torre Norte, Zona Río. Experimenta abajo nuestro <strong>Simulador Facial Interactivo</strong>, arrastra el <strong>Escáner de Antes y Después</strong> o arma tu paquete con ahorro frente a precios de San Diego y cirugía.
        </p>
        <div style="display:flex;flex-wrap:wrap;gap:12px;margin-bottom:32px;">
          <a href="#simulador-facial" class="btn btn-primary">Probar Simulador Facial Interactivo →</a>
          <a href="#calculadora-paquetes" class="btn btn-gold">Calculadora de Paquetes y Costos</a>
          <a href="#resultados" class="btn btn-outline">Comparador Antes / Después ⇄</a>
        </div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;padding-top:22px;border-top:1px solid var(--border-soft);">
          <div>
            <strong class="serif" style="font-size:2rem;color:var(--rose-deep);display:block;line-height:1;">+35</strong>
            <span style="font-size:0.8rem;color:var(--text-muted);font-weight:600;">Tratamientos Faciales y Corporales</span>
          </div>
          <div>
            <strong class="serif" style="font-size:2rem;color:var(--rose-deep);display:block;line-height:1;">65% Ahorro</strong>
            <span style="font-size:0.8rem;color:var(--text-muted);font-weight:600;">Vs. Clínicas en San Diego / California</span>
          </div>
          <div>
            <strong class="serif" style="font-size:2rem;color:var(--rose-deep);display:block;line-height:1;">COFEPRIS</strong>
            <span style="font-size:0.8rem;color:var(--text-muted);font-weight:600;">Céd. Prof. 11777648 · Zona Río</span>
          </div>
        </div>
      </div>

      <!-- Video Oficial de Bienvenida Con Poster Interactivo (Nunca bloquea el Mega-Menú) -->
      <div class="reveal-up in-view" style="background:#6B4346;border-radius:26px;overflow:hidden;border:3px solid #fff;box-shadow:0 28px 65px rgba(29,22,24,0.22);position:relative;z-index:1;">
        <div id="heroVideoBox" style="position:relative;aspect-ratio:16/10;background:#0e0a0b;cursor:pointer;overflow:hidden;" onclick="var f=document.createElement('iframe');f.src='https://player.vimeo.com/video/1009728451?autoplay=1&color=C9A46A&title=0&portrait=0&byline=0';f.style.cssText='position:absolute;inset:0;width:100%;height:100%;border:0;';f.allow='autoplay; fullscreen; picture-in-picture';f.allowFullscreen=true;this.innerHTML='';this.appendChild(f);">
          <img src="assets/img/recepcion-consultorio-101.webp" alt="Recepción Principal Nara Med Spa en Consultorio 101, Zona Río Tijuana" style="width:100%;height:100%;object-fit:cover;object-position:center 22%;filter:brightness(0.82);" />
          <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,15,17,0.1) 30%,rgba(20,15,17,0.88) 100%);display:flex;flex-direction:column;justify-content:flex-end;padding:24px;">
            <div style="display:inline-flex;align-items:center;gap:12px;background:rgba(201,164,106,0.95);color:#140f11;padding:12px 22px;border-radius:999px;font-weight:800;font-size:0.9rem;width:fit-content;margin-bottom:10px;box-shadow:0 12px 28px rgba(0,0,0,0.4);">
              <span>▶</span> <span>Reproducir Video Oficial de Nara Med Spa</span>
            </div>
            <span style="color:#e9dfe1;font-size:0.85rem;">Haz clic para reproducir el recorrido por nuestra clínica en Zona Río</span>
          </div>
        </div>
        <div style="padding:18px 24px;display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;color:#fff;">
          <div style="display:flex;align-items:center;gap:12px;">
            <img src="assets/img/equipo-dra-stephanie.webp" alt="Dra. Stephanie Flores" style="width:48px;height:48px;border-radius:50%;object-fit:cover;object-position:50% 15%;border:2px solid var(--gold);" />
            <div>
              <strong style="display:block;font-size:0.95rem;">Dra. Stephanie Flores · Directora Médica</strong>
              <span style="font-size:0.78rem;color:var(--gold-light);">Maestría en Medicina Estética y Regenerativa · Céd. 11777648</span>
            </div>
          </div>
          <a href="conocenos.html" style="color:var(--gold-light);font-size:0.84rem;font-weight:700;text-decoration:none;">Conocer al Equipo →</a>
        </div>
      </div>
    </div>
  </section>

  <!-- BUSCADOR INTELIGENTE VISIBLE EN PORTADA -->
  <section class="home-search-strip" id="nara-quick-search" aria-label="Buscador rápido de tratamientos y equipo">
    <div class="home-search-card">
      <div class="home-search-top">
        <div class="home-search-box">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
          <input type="search" id="homeSearchInput" placeholder="¿Qué buscas hoy? Ej.: verrugas, botox, labios, doctores, cosmetología, picoláser, precios…" autocomplete="off" aria-label="Buscar tratamientos, doctores o información en Nara Med Spa" />
          <button type="button" id="homeSearchClear" class="home-search-clear" aria-label="Limpiar búsqueda">✕</button>
        </div>
        <a href="servicios.html" class="btn btn-gold" style="padding: 13px 22px; font-size: 0.86rem; white-space: nowrap;">Ver Catálogo Completo (57) →</a>
      </div>
      <div class="home-search-chips">
        <span class="home-search-chips-label">Búsquedas rápidas:</span>
        <button type="button" class="nara-sugg-chip" data-home-q="doctores">Doctores y Equipo</button>
        <button type="button" class="nara-sugg-chip" data-home-q="verrugas">Verrugas</button>
        <button type="button" class="nara-sugg-chip" data-home-q="botox">Botox</button>
        <button type="button" class="nara-sugg-chip" data-home-q="labios">Labios</button>
        <button type="button" class="nara-sugg-chip" data-home-q="picolaser">Picoláser</button>
        <button type="button" class="nara-sugg-chip" data-home-q="cosmetologia">Cosmetología</button>
        <button type="button" class="nara-sugg-chip" data-home-q="sueroterapia">Sueroterapia</button>
        <button type="button" class="nara-sugg-chip" data-home-q="precios">Precios y Paquetes</button>
      </div>
      <div class="home-search-results" id="homeSearchResults" aria-live="polite"></div>
    </div>
  </section>

  <!-- =======================================================================
       SUPER-WIDGET INTERACTIVO 1: MAPA ANATÓMICO FACIAL Y CORPORAL EN TIEMPO REAL
       ======================================================================= -->
  <section class="section" id="simulador-facial">
    <div class="container">
      <div class="section-head reveal-up">
        <div class="eyebrow">✦ Diagnóstico Interactivo en Tiempo Real</div>
        <h2>Explora Tu Rostro: Haz Clic en Cualquier Zona para Ver Qué Tratamiento Te Conviene</h2>
        <p>Toca los puntos dorados sobre el mapa anatómico o elige una zona para ver en tiempo real qué logra el tratamiento, qué pasa si lo postergas y un caso real de Antes y Después.</p>
      </div>

      <div class="face-simulator-grid reveal-up">
        <!-- Mapa Visual con Hotspots Pulsantes Calibrados al Rostro -->
        <div class="face-map-stage">
          <img src="https://naramedspa.com/wp-content/uploads/2024/10/Sin-titulo-1_0010_Foto-Dra.-Steph-1.png" alt="Mapa Anatómico Facial Nara Med Spa" style="transform: scale(1.38); transform-origin: 50% 14%;" />
          <div style="position:absolute;top:14px;left:14px;background:rgba(107,67,70,0.9);color:var(--gold-light);padding:6px 14px;border-radius:999px;font-size:0.75rem;font-weight:700;border:1px solid rgba(201,164,106,0.4);z-index:6;">
            ✦ Toca un punto anatómico (1 a 7)
          </div>

          <button type="button" class="hotspot-pin active" style="top: 17%; left: 50%;" onclick="selectFaceZone('frente', this)" title="1. Frente y Entrecejo">1</button>
          <button type="button" class="hotspot-pin" style="top: 24%; left: 42%;" onclick="selectFaceZone('ojeras', this)" title="2. Contorno de Ojos y Ojeras">2</button>
          <button type="button" class="hotspot-pin" style="top: 27%; left: 50%;" onclick="selectFaceZone('nariz', this)" title="3. Nariz (Rinomodelación)">3</button>
          <button type="button" class="hotspot-pin" style="top: 28%; left: 59%;" onclick="selectFaceZone('pomulos', this)" title="4. Pómulos y Piel (PDRN / HIFU)">4</button>
          <button type="button" class="hotspot-pin" style="top: 33%; left: 50%;" onclick="selectFaceZone('labios', this)" title="5. Labios (Ácido Hialurónico)">5</button>
          <button type="button" class="hotspot-pin" style="top: 38%; left: 59%;" onclick="selectFaceZone('mandibula', this)" title="6. Mandíbula, Mentón y Bruxismo">6</button>
          <button type="button" class="hotspot-pin" style="top: 48%; left: 50%;" onclick="selectFaceZone('cuello', this)" title="7. Cuello, Papada y Corporal">7</button>
        </div>

        <!-- Panel Dinámico de Diagnóstico por Zona -->
        <div id="faceZonePanel">
          <div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:20px;" id="faceZoneButtons">
            <button type="button" class="btn btn-gold" style="padding:8px 14px;font-size:0.78rem;" onclick="selectFaceZone('frente')">1. Frente y Arrugas</button>
            <button type="button" class="btn btn-outline" style="padding:8px 14px;font-size:0.78rem;" onclick="selectFaceZone('ojeras')">2. Ojeras y Mirada</button>
            <button type="button" class="btn btn-outline" style="padding:8px 14px;font-size:0.78rem;" onclick="selectFaceZone('nariz')">3. Nariz sin Cirugía</button>
            <button type="button" class="btn btn-outline" style="padding:8px 14px;font-size:0.78rem;" onclick="selectFaceZone('pomulos')">4. Pómulos y Piel</button>
            <button type="button" class="btn btn-outline" style="padding:8px 14px;font-size:0.78rem;" onclick="selectFaceZone('labios')">5. Labios</button>
            <button type="button" class="btn btn-outline" style="padding:8px 14px;font-size:0.78rem;" onclick="selectFaceZone('mandibula')">6. Mandíbula y Bruxismo</button>
            <button type="button" class="btn btn-outline" style="padding:8px 14px;font-size:0.78rem;" onclick="selectFaceZone('cuello')">7. Papada y Corporal</button>
          </div>

          <div style="background:var(--bg-ivory);border:1.5px solid var(--border-gold);border-radius:22px;padding:26px;">
            <span id="fzBadge" style="font-size:0.75rem;font-weight:800;text-transform:uppercase;color:var(--rose-deep);letter-spacing:0.06em;">Zona 1 · Tercio Superior Facial</span>
            <h3 id="fzTitle" style="font-size:2.1rem;margin:4px 0 10px;color:var(--text-main);">Toxina Botulínica (Botox y Baby Botox)</h3>
            <p id="fzDesc" style="font-size:0.94rem;color:var(--text-muted);margin-bottom:18px;">
              Relaja selectivamente los músculos de la frente, entrecejo y patas de gallo para eliminar arrugas dinámicas conservando tu expresión natural.
            </p>

            <!-- Comparativa: Hacerlo Hoy vs Postergarlo -->
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:18px;">
              <div style="background:#fff;border-left:4px solid #2e9e5b;padding:12px 14px;border-radius:12px;box-shadow:0 6px 16px rgba(0,0,0,0.04);">
                <strong style="font-size:0.8rem;color:#217a45;display:block;margin-bottom:4px;">✓ Si te lo realizas a tiempo:</strong>
                <p id="fzDoIt" style="font-size:0.82rem;color:var(--text-main);">Piel lisa en 4 a 7 días, previenes que la piel se fracture y necesitas menos unidades a futuro.</p>
              </div>
              <div style="background:#fff;border-left:4px solid #d94352;padding:12px 14px;border-radius:12px;box-shadow:0 6px 16px rgba(0,0,0,0.04);">
                <strong style="font-size:0.8rem;color:#b82c3a;display:block;margin-bottom:4px;">⚠ Si lo dejas pasar:</strong>
                <p id="fzSkipIt" style="font-size:0.82rem;color:var(--text-main);">Las líneas de expresión dinámicas quiebran la dermis y se vuelven surcos estáticos profundos más costosos de corregir.</p>
              </div>
            </div>

            <!-- Mini caso real asociado a la zona -->
            <div style="display:flex;align-items:center;gap:16px;background:#fff;padding:12px;border-radius:16px;border:1px solid var(--border-soft);margin-bottom:18px;">
              <img id="fzImg" src="https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Toxina.png" alt="Resultado real de la zona seleccionada" style="width:88px;height:88px;border-radius:12px;object-fit:cover;" />
              <div style="flex:1;">
                <strong style="font-size:0.88rem;display:block;color:var(--text-main);">Evidencia Real en Nara Med Spa</strong>
                <span id="fzPriceHint" style="font-size:0.82rem;color:var(--rose-deep);font-weight:700;display:block;margin:2px 0 6px;">Inversión estimada: $3,200 – $4,800 MXN (vs. $650 USD en San Diego)</span>
                <button type="button" id="fzAlbumBtn" class="btn btn-outline" style="padding:6px 14px;font-size:0.76rem;" onclick="openAlbumModal('toxina', 0)">Ver Álbum Completo de Esta Zona →</button>
              </div>
            </div>

            <div style="display:flex;gap:12px;flex-wrap:wrap;">
              <a id="fzPageLink" href="servicio-toxina-botulinica.html" class="btn btn-primary">Ir a la Subpágina del Tratamiento →</a>
              <a id="fzWaLink" href="https://api.whatsapp.com/send?phone=526632061157&text=Hola%20Nara%20Med%20Spa,%20prob%C3%A9%20el%20Simulador%20Facial%20y%20me%20interesa%20Toxina%20Botul%C3%ADnica" target="_blank" rel="noopener" class="btn btn-gold">Cotizar Esta Zona por WhatsApp</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- =======================================================================
       SUPER-WIDGET INTERACTIVO 2: COMPARADOR ARRASTRABLE + 7 ÁLBUMES DE ANTES Y DESPUÉS
       ======================================================================= -->
  <section class="section" style="background: var(--bg-blush);" id="resultados">
    <div class="container">
      <div class="section-head reveal-up">
        <div class="eyebrow">✦ Interacción Manual + 55 Fotografías Clínicas Reales</div>
        <h2>Arrastra el Comparador en Vivo o Abre los Álbumes por Procedimiento</h2>
        <p>Desliza manualmente el control central sobre la imagen para comparar el antes y después, o haz clic en cualquiera de las 7 tarjetas inferiores para abrir su galería completa.</p>
      </div>

      {render_interactive_slider_widget('labios')}

      <div class="grid-3">
        {album_cards_home}
      </div>

      <div style="text-align:center;margin-top:42px;">
        <a href="antes-y-despues.html" class="btn btn-primary">Ver Página Completa con los 55+ Casos de Antes y Después →</a>
      </div>
    </div>
  </section>

  <!-- =======================================================================
       SUPER-WIDGET INTERACTIVO 3: CALCULADORA DE PAQUETES, PROMOCIONES Y AHORRO VS SAN DIEGO / CIRUGÍA
       ======================================================================= -->
  <section class="section" id="calculadora-paquetes">
    <div class="container">
      <div class="section-head reveal-up">
        <div class="eyebrow">✦ Cotizador Interactivo y Comparador de Valor</div>
        <h2>Arma Tu Paquete o Elige una Promoción: Mira Cuánto Ahorras sin Cirugía</h2>
        <p>Selecciona uno o varios procedimientos para calcular en tiempo real tu inversión estimada en Nara Med Spa (Zona Río), tu descuento por paquete combinado y tu ahorro frente a clínicas de San Diego o quirófano.</p>
      </div>

      <div class="calc-box reveal-up">
        <!-- Paquetes Prearmados con 1 Clic -->
        <div style="margin-bottom:26px;padding-bottom:20px;border-bottom:1px solid rgba(255,255,255,0.12);display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;">
          <span style="font-size:0.85rem;color:var(--gold-light);font-weight:700;">⚡ Paquetes Recomendados (Clic para cargar combinación):</span>
          <div style="display:flex;flex-wrap:wrap;gap:10px;">
            <button type="button" class="btn btn-gold" style="padding:8px 16px;font-size:0.8rem;" onclick="applyPresetPackage(['labios','rino'])">✨ Pack Perfil Perfecto (Labios + Rino)</button>
            <button type="button" class="btn btn-outline" style="background:rgba(255,255,255,0.08);color:#fff;border-color:rgba(255,255,255,0.3);padding:8px 16px;font-size:0.8rem;" onclick="applyPresetPackage(['botox','pdrn','facial'])">🌟 Pack Glow & Rejuvenecimiento</button>
            <button type="button" class="btn btn-outline" style="background:rgba(255,255,255,0.08);color:#fff;border-color:rgba(255,255,255,0.3);padding:8px 16px;font-size:0.8rem;" onclick="applyPresetPackage(['labios','rino','mandibula','botox'])">👑 Full Face Armonización 360°</button>
            <button type="button" class="btn btn-outline" style="background:rgba(255,255,255,0.08);color:#fff;border-color:rgba(255,255,255,0.3);padding:8px 16px;font-size:0.8rem;" onclick="applyPresetPackage(['hifu','suero'])">💎 Lifting sin Agujas + Suero NAD+</button>
          </div>
        </div>

        <div class="calc-grid">
          <div>
            <h3 style="font-size:1.55rem;margin-bottom:14px;color:#fff;">1. Haz clic en los tratamientos que te gustaría realizarte:</h3>
            <div class="treat-toggle-list" id="calcTreatList">
              <div class="treat-check-card selected" data-id="labios" data-name="Diseño y Aumento de Labios (AH)" data-mxn="4200" data-usd="750" data-surg="35000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                  <strong style="font-size:0.93rem;color:#fff;">👄 Aumento de Labios (AH)</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;">~$4,200 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">En San Diego: ~$750 USD ($14,200 MXN)</span>
              </div>

              <div class="treat-check-card selected" data-id="rino" data-name="Rinomodelación sin Cirugía" data-mxn="4800" data-usd="950" data-surg="75000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                  <strong style="font-size:0.93rem;color:#fff;">👃 Rinomodelación sin Cirugía</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;">~$4,800 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">Rinoplastia quirúrgica: +$75,000 MXN</span>
              </div>

              <div class="treat-check-card" data-id="botox" data-name="Toxina Botulínica (Botox 3 Zonas)" data-mxn="3800" data-usd="650" data-surg="45000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                  <strong style="font-size:0.93rem;color:#fff;">✨ Toxina Botulínica (3 Zonas)</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;">~$3,800 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">En San Diego: ~$650 USD ($12,300 MXN)</span>
              </div>

              <div class="treat-check-card" data-id="mandibula" data-name="Contorno Mandibular / Mentón" data-mxn="4600" data-usd="850" data-surg="65000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                  <strong style="font-size:0.93rem;color:#fff;">💎 Marcaje Mandibular / Mentón</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;">~$4,600 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">Implante quirúrgico: +$65,000 MXN</span>
              </div>

              <div class="treat-check-card" data-id="pdrn" data-name="ADN de Salmón (PDRN) / Ojeras" data-mxn="3500" data-usd="600" data-surg="40000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                  <strong style="font-size:0.93rem;color:#fff;">🧬 ADN de Salmón (PDRN) / Ojeras</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;">~$3,500 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">Blefaroplastia quirúrgica: +$40,000 MXN</span>
              </div>

              <div class="treat-check-card" data-id="hifu" data-name="Ultraformer HIFU / Láser CO2" data-mxn="5500" data-usd="1200" data-surg="95000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                  <strong style="font-size:0.93rem;color:#fff;">⚡ Ultraformer HIFU / Láser CO2</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;">~$5,500 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">Lifting quirúrgico: +$95,000 MXN</span>
              </div>

              <div class="treat-check-card" data-id="suero" data-name="Sueroterapia IV (NAD+ / Glutatión)" data-mxn="2200" data-usd="380" data-surg="8000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                  <strong style="font-size:0.93rem;color:#fff;">💧 Sueroterapia IV (NAD+ / Detox)</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;">~$2,200 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">En San Diego IV Lounge: ~$380 USD</span>
              </div>

              <div class="treat-check-card" data-id="facial" data-name="Limpieza Facial Profunda +Valoración" data-mxn="1200" data-usd="220" data-surg="4500" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                  <strong style="font-size:0.93rem;color:#fff;">🌸 Limpieza Facial Clínica</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;">~$1,200 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">Con cosmetóloga certificada</span>
              </div>
            </div>
          </div>

          <!-- Panel de Resultado Financiero y Beneficio en Tiempo Real -->
          <div class="calc-summary-panel">
            <span style="font-size:0.74rem;text-transform:uppercase;letter-spacing:0.08em;color:var(--gold-light);font-weight:800;">✦ Tu Plan Personalizado en Zona Río</span>
            <h3 class="serif" id="calcCountTitle" style="font-size:1.9rem;margin:4px 0 12px;color:#fff;">2 Tratamientos Seleccionados</h3>

            <div id="calcSelectedPills" style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:18px;"></div>

            <div style="background:rgba(0,0,0,0.35);border-radius:16px;padding:18px;margin-bottom:16px;border:1px solid rgba(255,255,255,0.08);">
              <div style="display:flex;justify-content:space-between;font-size:0.86rem;color:#c9bcc0;margin-bottom:6px;">
                <span>Precio Regular Individual:</span>
                <span id="calcRegularMxn" style="text-decoration:line-through;">$9,000 MXN</span>
              </div>
              <div style="display:flex;justify-content:space-between;font-size:0.88rem;color:#6ce09b;font-weight:700;margin-bottom:10px;">
                <span id="calcDiscountLabel">Beneficio Paquete Nara (12% OFF):</span>
                <span id="calcDiscountMxn">-$1,080 MXN</span>
              </div>
              <div style="display:flex;justify-content:space-between;align-items:baseline;padding-top:10px;border-top:1px solid rgba(255,255,255,0.12);">
                <span style="font-weight:700;font-size:0.95rem;">Inversión Estimada Nara:</span>
                <div style="text-align:right;">
                  <strong id="calcFinalMxn" style="font-size:1.75rem;color:var(--gold-light);display:block;line-height:1;">$7,920 MXN</strong>
                  <span id="calcFinalUsd" style="font-size:0.78rem;color:#F1E4E2;">Aprox. ~$415 USD · Valoración incluida</span>
                </div>
              </div>
            </div>

            <!-- Comparativa de Ahorro vs San Diego y Cirugía -->
            <div style="background:rgba(46,158,91,0.14);border:1px solid rgba(108,224,155,0.35);border-radius:14px;padding:14px 16px;margin-bottom:18px;">
              <div style="font-size:0.82rem;color:#d9f7e5;margin-bottom:4px;">
                🇺🇸 <strong>En San Diego pagarías:</strong> <span id="calcSdCost">$1,700 USD (~$32,300 MXN)</span>
              </div>
              <div style="font-size:0.88rem;color:#6ce09b;font-weight:800;">
                💰 Te ahorras en Nara Tijuana: <span id="calcSdSavings">$24,380 MXN (75% menos)</span>
              </div>
              <div style="font-size:0.77rem;color:#F1E4E2;margin-top:4px;">
                🏥 Vs. Cirugía plástica (<span id="calcSurgCost">$110,000 MXN</span>): <strong>0 días de hospitalización ni cicatrices</strong>.
              </div>
            </div>

            <a id="calcWaBtn" href="https://api.whatsapp.com/send?phone=526632061157&text=Hola%20Nara%20Med%20Spa,%20arm%C3%A9%20mi%20paquete%20en%20la%20web%20y%20quiero%20agendar" target="_blank" rel="noopener" class="btn btn-gold" style="width:100%;padding:15px;">
              Reservar Este Paquete por WhatsApp →
            </a>
            <span style="display:block;text-align:center;font-size:0.73rem;color:#E2CFCD;margin-top:8px;">*Precios orientativos sujetos a valoración médica personalizada en consultorio.</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ARQUITECTURA DE SUBPÁGINAS DE SERVICIOS -->
  <section class="section" id="especialidades" style="background: var(--bg-blush);">
    <div class="container">
      <div class="section-head reveal-up">
        <div class="eyebrow">✦ Arquitectura Clínica Especializada</div>
        <h2>Explora Nuestras Áreas Médicas y Subpáginas</h2>
        <p>Cada especialidad cuenta con su propia página dedicada con protocolos, videos clínicos, preguntas frecuentes y galería completa de casos reales.</p>
      </div>

      <div class="grid-4">
        <article class="card reveal-up">
          <div class="card-img">
            <img src="https://naramedspa.com/wp-content/uploads/2025/08/Resultados-labios-1.png" alt="Aumento de labios en Nara Med Spa Tijuana" loading="lazy" />
            <span class="card-badge">Subpágina Dedicada</span>
          </div>
          <div class="card-body">
            <h3>Aumento y Diseño de Labios</h3>
            <p>Perfilado natural, hidratación profunda y técnica de Labios Rusos con ácido hialurónico. Incluye álbum con 10 casos reales.</p>
            <a href="servicio-labios.html" class="btn btn-outline" style="width:100%;">Entrar a Página de Labios →</a>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img">
            <img src="https://naramedspa.com/wp-content/uploads/2025/08/Resultados-Rino.png" alt="Rinomodelación sin cirugía en Tijuana" loading="lazy" />
            <span class="card-badge">Subpágina Dedicada</span>
          </div>
          <div class="card-body">
            <h3>Rinomodelación sin Cirugía</h3>
            <p>Perfilado nasal inmediato con ácido hialurónico sin quirófano ni incapacidad. Incluye álbum con 10 casos de antes y después.</p>
            <a href="servicio-rinomodelacion.html" class="btn btn-outline" style="width:100%;">Entrar a Rinomodelación →</a>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img">
            <img src="https://naramedspa.com/wp-content/uploads/2024/09/Toxina-botulinica.png" alt="Toxina Botulínica Botox en Tijuana" loading="lazy" />
            <span class="card-badge">Subpágina + Video</span>
          </div>
          <div class="card-body">
            <h3>Toxina Botulínica, Bruxismo y Sudoración</h3>
            <p>Eliminación de arrugas, Baby Botox, alivio de bruxismo, sonrisa gingival e hiperhidrosis con video explicativo.</p>
            <a href="servicio-toxina-botulinica.html" class="btn btn-outline" style="width:100%;">Entrar a Toxina Botulínica →</a>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img">
            <img src="https://naramedspa.com/wp-content/uploads/2024/09/Armonizacion2.png" alt="Armonización facial y contorno mandibular Tijuana" loading="lazy" />
            <span class="card-badge">Subpágina Dedicada</span>
          </div>
          <div class="card-body">
            <h3>Armonización, Mandíbula, Mentón y Pómulos</h3>
            <p>Definición del perfil facial femenino y masculino mediante ácido hialurónico e hidroxiapatita de calcio.</p>
            <a href="servicio-armonizacion-facial.html" class="btn btn-outline" style="width:100%;">Entrar a Armonización →</a>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img">
            <img src="https://naramedspa.com/wp-content/uploads/2025/12/REJUVENECIMIENTO-ADN-de-salmon.png" alt="ADN de salmón PDRN, ojeras e hilos PDO en Tijuana" loading="lazy" />
            <span class="card-badge">Subpágina Dedicada</span>
          </div>
          <div class="card-body">
            <h3>ADN de Salmón (PDRN), Ojeras e Hilos PDO</h3>
            <p>Bio-regeneración con polinucleótidos de salmón, corrección de ojeras, Skinbooster, Sculptra e hilos tensores PDO.</p>
            <a href="servicio-pdrn-rejuvenecimiento.html" class="btn btn-outline" style="width:100%;">Entrar a Bio-Regeneración →</a>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img">
            <img src="https://naramedspa.com/wp-content/uploads/2024/10/PORTADA1HIFU.png" alt="Aparatología Ultraformer HIFU, Láser CO2 y Soprano Titanium" loading="lazy" />
            <span class="card-badge">Subpágina + Video</span>
          </div>
          <div class="card-body">
            <h3>Aparatología: HIFU, Láser CO2, Picoláser y Soprano</h3>
            <p>Ultrasonido Ultraformer HIFU, Láser CO2 Fraccionado, Picoláser, Endoláser, Cámara Hiperbárica, IPL, Hollywood Peel, Radiofrecuencia Fraccionada y Soprano Titanium.</p>
            <a href="servicio-aparatologia.html" class="btn btn-outline" style="width:100%;">Entrar a Aparatología →</a>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img">
            <img src="https://naramedspa.com/wp-content/uploads/2024/10/RellenoGluteos2-1.png" alt="Glúteos sin cirugía, acné, melasma y control de peso en Tijuana" loading="lazy" />
            <span class="card-badge">Subpágina + Video</span>
          </div>
          <div class="card-body">
            <h3>Piel y Corporal: Acné, Manchas, Glúteos y Peso</h3>
            <p>Relleno de glúteos (con video real), control de peso con Tirzepatida, várices, anticelulitis, acné y súper despigmentante.</p>
            <a href="servicio-piel-corporal.html" class="btn btn-outline" style="width:100%;">Entrar a Piel y Corporal →</a>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img">
            <img src="assets/img/cabina-cosmetologia.webp" alt="Cabina de cosmetología, limpiezas faciales y masajes en Nara Med Spa Tijuana" style="object-position: center 35%;" loading="lazy" />
            <span class="card-badge">Subpágina Dedicada</span>
          </div>
          <div class="card-body">
            <h3>Cosmetología: Limpiezas Faciales y Masajes</h3>
            <p>Limpiezas faciales profundas, microdermoabrasión, despigmentante, cavitación, radiofrecuencia corporal, masaje reductivo, levantamiento de glúteos, cintura perfecta, anti celulítico y detox iónico.</p>
            <a href="servicio-cosmetologia.html" class="btn btn-outline" style="width:100%;">Entrar a Cosmetología →</a>
          </div>
        </article>
      </div>
    </div>
  </section>

  <!-- SERVICIO DESTACADO: SUEROTERAPIA INTRAVENOSA -->
  <section class="section" style="background: radial-gradient(circle at top left, #9C6868 0%, #6B4346 70%); color:#fff;">
    <div class="container" style="display:grid;grid-template-columns:0.95fr 1.05fr;gap:40px;align-items:center;">
      <div class="reveal-up" style="border-radius:26px;overflow:hidden;border:2px solid var(--border-gold);position:relative;">
        <img src="https://naramedspa.com/wp-content/uploads/2026/01/Sueroterapia-tijuana-Nara.jpg" alt="Sueroterapia Intravenosa en Nara Med Spa Tijuana" style="width:100%;height:480px;object-fit:cover;display:block;" loading="lazy" />
        <div style="position:absolute;bottom:0;inset-inline:0;padding:24px;background:linear-gradient(180deg,transparent,rgba(14,10,11,0.94));">
          <span style="color:var(--gold-light);font-size:0.75rem;font-weight:700;text-transform:uppercase;letter-spacing:0.08em;">★ Servicio Estrella en Tijuana</span>
          <h3 class="serif" style="font-size:1.9rem;">IV Drip Lounge · 4 Fórmulas Intravenosas</h3>
        </div>
      </div>
      <div class="reveal-up">
        <div class="eyebrow" style="background:rgba(201,164,106,0.16);color:var(--gold-light);border-color:rgba(201,164,106,0.4);">★ Servicio Destacado · Bienestar y Longevidad</div>
        <h2 style="font-size:clamp(2.1rem,3.5vw,3.1rem);line-height:1.12;margin-bottom:16px;color:#fff;">Sueroterapia Intravenosa: NAD+, Glutatión y Multivitamínicos</h2>
        <p style="color:#F1E4E2;margin-bottom:24px;">
          Nutrición celular directa al torrente sanguíneo con absorción del 100%. Fortalece tu sistema inmunológico, desintoxica el hígado, ilumina tu piel y combate la fatiga crónica en sesiones de 45 minutos.
        </p>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:26px;">
          <a href="sueroterapia.html#nad" style="background:rgba(255,255,255,0.06);padding:12px 16px;border-radius:12px;color:#fff;text-decoration:none;border:1px solid rgba(201,164,106,0.3);">💧 <strong>NAD+</strong> · Energía y Longevidad</a>
          <a href="sueroterapia.html#glutation" style="background:rgba(255,255,255,0.06);padding:12px 16px;border-radius:12px;color:#fff;text-decoration:none;border:1px solid rgba(201,164,106,0.3);">💧 <strong>Glutatión</strong> · Detox y Piel</a>
          <a href="sueroterapia.html#power-boost" style="background:rgba(255,255,255,0.06);padding:12px 16px;border-radius:12px;color:#fff;text-decoration:none;border:1px solid rgba(201,164,106,0.3);">💧 <strong>Power Boost</strong> · Energía y Rendimiento</a>
          <a href="sueroterapia.html#vitamina-c" style="background:rgba(255,255,255,0.06);padding:12px 16px;border-radius:12px;color:#fff;text-decoration:none;border:1px solid rgba(201,164,106,0.3);">💧 <strong>Megadosis Vitamina C</strong> · Inmunidad y Colágeno</a>
        </div>
        <a href="sueroterapia.html" class="btn btn-gold">Entrar a la Subpágina de Sueroterapia IV →</a>
      </div>
    </div>
  </section>

  <!-- UBICACIÓN INTERACTIVA EN PORTADA (CON MAPA EN VIVO DE ZONA RÍO) -->
  <section class="section" id="ubicacion-rapida">
    <div class="container">
      <div class="section-head reveal-up">
        <div class="eyebrow">✦ Ubicación Estratégica a 8 Minutos de la Garita de San Ysidro</div>
        <h2>Visítanos en Torre Norte · Zona Urbana Río Tijuana</h2>
        <p>Av. Diego Rivera 2351, Piso 1, Consultorio 101, Zona Urbana Río, 22010 Tijuana, B.C. · Estacionamiento y seguridad en el edificio.</p>
      </div>

      <div class="reveal-up" style="display:grid;grid-template-columns:1.2fr 0.8fr;gap:28px;background:#fff;border:1.5px solid var(--border-soft);border-radius:26px;overflow:hidden;box-shadow:var(--shadow-lux);">
        <div style="min-height:380px;position:relative;background:#e9e4de;">
          <iframe
            title="Mapa Interactivo Nara Med Spa en Torre Norte Zona Río Tijuana"
            src="https://maps.google.com/maps?q=Torre+Norte+Av+Diego+Rivera+2351+Zona+Urbana+Rio+Tijuana&amp;t=&amp;z=16&amp;ie=UTF8&amp;iwloc=&amp;output=embed"
            style="width:100%;height:100%;min-height:380px;border:0;display:block;"
            allowfullscreen
            loading="lazy"
            referrerpolicy="no-referrer-when-downgrade">
          </iframe>
        </div>
        <div style="padding:32px;display:flex;flex-direction:column;justify-content:center;">
          <span class="eyebrow" style="width:fit-content;">📍 Zona Río Tijuana</span>
          <h3 style="font-size:2rem;margin-bottom:10px;">Torre Norte · Consultorio 101, Piso 1</h3>
          <p style="font-size:0.93rem;color:var(--text-muted);margin-bottom:16px;">
            <strong>Dirección exacta:</strong> Av. Diego Rivera 2351, Piso 1, Consultorio 101, Zona Urbana Río, C.P. 22010, Tijuana, B.C.
          </p>
          <div style="background:var(--bg-blush);padding:14px 16px;border-radius:14px;margin-bottom:20px;font-size:0.86rem;">
            <div>🚗 <strong>Desde Garita San Ysidro:</strong> 8 minutos por Paseo de los Héroes.</div>
            <div style="margin-top:4px;">🕘 <strong>Horario:</strong> Lunes a Viernes de 9:00 A.M. a 7:00 P.M. · Sábados de 9:00 A.M. a 6:00 P.M.</div>
            <div style="margin-top:4px;">📞 <strong>Recepción:</strong> +52 663 206 1157</div>
          </div>
          <div style="display:flex;gap:10px;flex-wrap:wrap;">
            <a href="https://www.google.com/maps/search/?api=1&query=Torre+Norte+Av+Diego+Rivera+2351+Zona+Urbana+Rio+Tijuana" target="_blank" rel="noopener" class="btn btn-gold">Abrir Ruta en Google Maps →</a>
            <a href="contacto.html" class="btn btn-primary">Ir a Página de Contacto</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <script>
    // -----------------------------------------------------------------------
    // LÓGICA DEL SIMULADOR FACIAL INTERACTIVO (7 ZONAS ANATÓMICAS)
    // -----------------------------------------------------------------------
    const FACE_ZONES = {{
      frente: {{
        badge: "Zona 1 · Tercio Superior Facial",
        title: "Toxina Botulínica (Botox y Baby Botox)",
        desc: "Relaja selectivamente los músculos de la frente, entrecejo y patas de gallo para eliminar arrugas dinámicas conservando tu expresión natural.",
        doIt: "Piel lisa y descansada en 4 a 7 días; previenes que la piel se quiebre y requieres menos unidades a futuro.",
        skipIt: "Las líneas dinámicas fracturan el colágeno dérmico convirtiéndose en surcos profundos permanentes.",
        img: "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Toxina.png",
        price: "Inversión estimada: ~$3,800 MXN (vs. $650 USD en San Diego)",
        album: "toxina",
        page: "servicio-toxina-botulinica.html"
      }},
      ojeras: {{
        badge: "Zona 2 · Contorno Periocular",
        title: "Corrección de Ojeras y ADN de Salmón (PDRN)",
        desc: "Rellena el hundimiento del surco lagrimal con ácido hialurónico específico y regenera la piel fina del párpado con polinucleótidos de salmón o Enzimas Periocular.",
        doIt: "Eliminas el aspecto de cansancio crónico al instante e iluminas la mirada sin pasar por blefaroplastia.",
        skipIt: "La piel periocular pierde densidad, acentuando la sombra oscura, las bolsas y las líneas finas.",
        img: "https://naramedspa.com/wp-content/uploads/2024/10/Beforeafter_Relleno-de-ojeras.png",
        price: "Inversión estimada: ~$3,500 – $4,500 MXN (vs. $750 USD en San Diego)",
        album: "ojeras",
        page: "servicio-pdrn-rejuvenecimiento.html"
      }},
      nariz: {{
        badge: "Zona 3 · Perfil Nasal",
        title: "Rinomodelación sin Cirugía",
        desc: "Rectifica el dorso nasal y eleva la punta en 30 minutos mediante micro-depósitos de ácido hialurónico estructural de alta densidad.",
        doIt: "Perfil recto y armónico de inmediato en consultorio, sin anestesia general, sin yeso y sin incapacidad.",
        skipIt: "Una rinoplastia quirúrgica cuesta más de $75,000 MXN y requiere semanas de inflamación y reposo.",
        img: "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Rino.png",
        price: "Inversión estimada: ~$4,800 MXN (Ahorras +85% vs cirugía)",
        album: "rinomodelacion",
        page: "servicio-rinomodelacion.html"
      }},
      pomulos: {{
        badge: "Zona 4 · Tercio Medio y Calidad de Piel",
        title: "Relleno de Pómulos, HIFU y ADN de Salmón",
        desc: "Reposiciona el soporte de las mejillas disminuyendo el surco nasogeniano y bioestimula el colágeno con Ultraformer HIFU, Hilos PDO o PDRN.",
        doIt: "Efecto lifting inmediato que levanta el rostro y devuelve luminosidad tipo 'glass skin'.",
        skipIt: "La caída de los compartimentos grasos del pómulo profundiza los surcos nasogenianos y marca la flacidez.",
        img: "https://naramedspa.com/wp-content/uploads/2025/12/REJUVENECIMIENTO-ADN-de-salmon.png",
        price: "Inversión estimada: ~$3,500 – $5,500 MXN según protocolo",
        album: "bioestimulacion",
        page: "servicio-pdrn-rejuvenecimiento.html"
      }},
      labios: {{
        badge: "Zona 5 · Armonía Labial",
        title: "Aumento, Perfilado e Hidratación de Labios",
        desc: "Define el arco de Cupido, corrige asimetrías e hidrata o proyecta el volumen desde un acabado sutil hasta técnica de Labios Rusos.",
        doIt: "Labios jugosos, simétricos y definidos al instante con ácido hialurónico biocompatible.",
        skipIt: "Con los años el labio pierde ácido hialurónico natural, adelgazándose y formando líneas verticales ('código de barras').",
        img: "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Labios.png",
        price: "Inversión estimada: ~$4,200 MXN (vs. $750 USD en San Diego)",
        album: "labios",
        page: "servicio-labios.html"
      }},
      mandibula: {{
        badge: "Zona 6 · Tercio Inferior y Masetero",
        title: "Contorno Mandibular, Mentón y Alivio de Bruxismo",
        desc: "Define el ángulo mandibular y proyecta el mentón con ácido hialurónico o afina el rostro cuadrado relajando el músculo masetero con toxina botulínica.",
        doIt: "Rostro estilizado, perfil equilibrado, ocultamiento visual de papada y alivio del dolor por apretar los dientes.",
        skipIt: "El bruxismo desgasta las piezas dentales e hipertrofia el músculo ensanchando la parte baja del rostro.",
        img: "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Marcaje.png",
        price: "Inversión estimada: ~$4,200 – $4,800 MXN",
        album: "armonizacion",
        page: "servicio-armonizacion-facial.html"
      }},
      cuello: {{
        badge: "Zona 7 · Cuello, Papada y Remodelación Corporal",
        title: "Ultraformer HIFU, Enzimas Lipo-reductoras y Corporal",
        desc: "Elimina grasa localizada en papada y cuerpo con enzimas recombinantes, tensa la piel del cuello y remodela glúteos sin cirugía.",
        doIt: "Reducción progresiva de grasa localizada y tensado dérmico sin liposucción ni tiempos de reposo.",
        skipIt: "La flacidez submentoniana y del cuello suele delatar la edad incluso cuando el rostro luce joven.",
        img: "https://naramedspa.com/wp-content/uploads/2024/10/HIFU2.png",
        price: "Inversión estimada: ~$2,800 – $5,500 MXN",
        album: "piel_corporal",
        page: "servicio-piel-corporal.html"
      }}
    }};

    function selectFaceZone(zoneKey, pinEl) {{
      const z = FACE_ZONES[zoneKey];
      if (!z) return;
      document.getElementById('fzBadge').textContent = z.badge;
      document.getElementById('fzTitle').textContent = z.title;
      document.getElementById('fzDesc').textContent = z.desc;
      document.getElementById('fzDoIt').textContent = z.doIt;
      document.getElementById('fzSkipIt').textContent = z.skipIt;
      document.getElementById('fzImg').src = z.img;
      document.getElementById('fzPriceHint').textContent = z.price;
      document.getElementById('fzAlbumBtn').setAttribute('onclick', `openAlbumModal('${{z.album}}', 0)`);
      document.getElementById('fzPageLink').href = z.page;
      document.getElementById('fzWaLink').href = `https://api.whatsapp.com/send?phone=526632061157&text=${{encodeURIComponent('Hola Nara Med Spa, usé el Simulador Facial en su web y quiero cotizar: ' + z.title)}}`;

      const keys = Object.keys(FACE_ZONES);
      const idx = keys.indexOf(zoneKey);
      document.querySelectorAll('.hotspot-pin').forEach((p, i) => {{
        p.classList.toggle('active', i === idx);
      }});
      const btns = document.getElementById('faceZoneButtons').children;
      Array.from(btns).forEach((b, i) => {{
        b.className = (i === idx) ? 'btn btn-gold' : 'btn btn-outline';
      }});
    }}

    // -----------------------------------------------------------------------
    // LÓGICA DE LA CALCULADORA DE PAQUETES Y AHORRO VS SAN DIEGO / CIRUGÍA
    // -----------------------------------------------------------------------
    function toggleCalcItem(cardEl) {{
      cardEl.classList.toggle('selected');
      recalcPackage();
    }}

    function applyPresetPackage(ids) {{
      document.querySelectorAll('#calcTreatList .treat-check-card').forEach(card => {{
        card.classList.toggle('selected', ids.includes(card.dataset.id));
      }});
      recalcPackage();
    }}

    function recalcPackage() {{
      const selected = Array.from(document.querySelectorAll('#calcTreatList .treat-check-card.selected'));
      let sumMxn = 0;
      let sumUsdSd = 0;
      let sumSurg = 0;
      const names = [];

      selected.forEach(c => {{
        sumMxn += Number(c.dataset.mxn || 0);
        sumUsdSd += Number(c.dataset.usd || 0);
        sumSurg += Number(c.dataset.surg || 0);
        names.push(c.dataset.name);
      }});

      const count = selected.length;
      const discRate = count >= 3 ? 0.15 : (count === 2 ? 0.12 : 0.05);
      const discMxn = Math.round(sumMxn * discRate);
      const finalMxn = sumMxn - discMxn;
      const finalUsd = Math.round(finalMxn / 19);
      const sdMxn = sumUsdSd * 19;
      const savedVsSd = Math.max(0, sdMxn - finalMxn);
      const savedPct = sdMxn > 0 ? Math.round((savedVsSd / sdMxn) * 100) : 0;

      document.getElementById('calcCountTitle').textContent = count === 0
        ? "Selecciona al menos 1 tratamiento"
        : `${{count}} ${{count === 1 ? 'Tratamiento Seleccionado' : 'Tratamientos en Tu Paquete'}}`;

      document.getElementById('calcSelectedPills').innerHTML = names.map(n =>
        `<span style="background:rgba(201,164,106,0.2);color:#E6C994;font-size:0.75rem;font-weight:700;padding:4px 10px;border-radius:99px;border:1px solid rgba(201,164,106,0.4);">✓ ${{n}}</span>`
      ).join('');

      document.getElementById('calcRegularMxn').textContent = `$${{sumMxn.toLocaleString('es-MX')}} MXN`;
      document.getElementById('calcDiscountLabel').textContent = `Beneficio Paquete Nara (${{Math.round(discRate*100)}}% OFF):`;
      document.getElementById('calcDiscountMxn').textContent = `-$${{discMxn.toLocaleString('es-MX')}} MXN`;
      document.getElementById('calcFinalMxn').textContent = `$${{finalMxn.toLocaleString('es-MX')}} MXN`;
      document.getElementById('calcFinalUsd').textContent = `Aprox. ~$${{finalUsd.toLocaleString('es-MX')}} USD · Valoración médica incluida`;
      document.getElementById('calcSdCost').textContent = `$${{sumUsdSd.toLocaleString('es-MX')}} USD (~$${{sdMxn.toLocaleString('es-MX')}} MXN)`;
      document.getElementById('calcSdSavings').textContent = `$${{savedVsSd.toLocaleString('es-MX')}} MXN (${{savedPct}}% menos)`;
      document.getElementById('calcSurgCost').textContent = `$${{sumSurg.toLocaleString('es-MX')}} MXN`;

      const msg = `Hola Nara Med Spa ✨, armé mi paquete en la calculadora web (${{names.join(' + ')}}) con inversión estimada de $${{finalMxn.toLocaleString('es-MX')}} MXN y quiero agendar mi valoración.`;
      document.getElementById('calcWaBtn').href = `https://api.whatsapp.com/send?phone=526632061157&text=${{encodeURIComponent(msg)}}`;
    }}

    window.addEventListener('DOMContentLoaded', recalcPackage);
  </script>
"""

write_page(
    "index.html",
    "Nara Med Spa | Medicina Estética, Simulador Facial y Sueroterapia en Zona Río, Tijuana",
    "Clínica de Medicina Estética, Aparatología Avanzada, Sueroterapia IV y Cosmetología en Zona Río, Tijuana. Dra. Stephanie Flores (Céd. Prof. 11777648). Prueba nuestro simulador facial y calculadora de paquetes.",
    "inicio",
    HOME_BODY,
)

# ===========================================================================
# 2. PÁGINA DEDICADA DE ANTES Y DESPUÉS (antes-y-despues.html) CON COMPARADOR ARRASTRABLE + 7 ÁLBUMES
# ===========================================================================
ba_sections_html = ""
for key, alb in ALBUMS.items():
    photos_grid = ""
    for idx, (purl, pcap) in enumerate(alb["photos"]):
        photos_grid += f"""
        <div class="card reveal-up" style="cursor:pointer;" onclick="openAlbumModal('{key}', {idx})">
          <div class="card-img" style="height:270px;">
            <img src="{purl}" alt="{pcap} - Nara Med Spa Tijuana" loading="lazy" />
            <span class="card-badge">Caso {idx+1} · Ampliar</span>
          </div>
          <div class="card-body" style="padding:16px 18px;">
            <strong style="font-size:0.95rem;color:var(--text-main);">{pcap}</strong>
            <span style="font-size:0.78rem;color:var(--rose-deep);margin-top:4px;">Clic para abrir visor de galería →</span>
          </div>
        </div>
        """
    ba_sections_html += f"""
  <section class="section" id="album-{key}" style="border-bottom: 1px solid var(--border-soft);">
    <div class="container">
      <div style="display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:16px;margin-bottom:28px;">
        <div>
          <span class="eyebrow">✦ {alb['category']} · {len(alb['photos'])} Casos Documentados</span>
          <h2 style="font-size:clamp(1.9rem,3vw,2.6rem);">{alb['title']}</h2>
          <p style="color:var(--text-muted);max-width:740px;">{alb['desc']}</p>
        </div>
        <div style="display:flex;gap:10px;flex-wrap:wrap;">
          <button class="btn btn-outline" onclick="openAlbumModal('{key}', 0)">Abrir Álbum en Pantalla Completa ({len(alb['photos'])} fotos)</button>
          <a href="{alb['service_link']}" class="btn btn-primary">Ver Página del Tratamiento →</a>
        </div>
      </div>
      <div class="grid-4">
        {photos_grid}
      </div>
    </div>
  </section>
    """

BA_PAGE_BODY = f"""
  <section class="page-hero">
    <div class="container">
      <div class="breadcrumb"><a href="index.html">Inicio</a> <span>/</span> <span>Galerías de Antes y Después</span></div>
      <h1 style="font-size:clamp(2.4rem,4.3vw,3.8rem);margin-bottom:14px;">Comparador Interactivo y Galerías de Antes y Después (55+ Casos)</h1>
      <p style="color:#d6c8ca;max-width:780px;font-size:1.05rem;margin-bottom:24px;">
        Arrastra el comparador interactivo en tiempo real o explora nuestros 7 álbumes fotográficos organizados por procedimiento.
      </p>
      <div style="display:flex;flex-wrap:wrap;gap:10px;">
        <a href="#album-labios" class="btn btn-gold" style="padding:9px 18px;font-size:0.82rem;">Labios (10)</a>
        <a href="#album-rinomodelacion" class="btn btn-outline" style="background:rgba(255,255,255,0.1);color:#fff;border-color:rgba(255,255,255,0.3);padding:9px 18px;font-size:0.82rem;">Rinomodelación (10)</a>
        <a href="#album-toxina" class="btn btn-outline" style="background:rgba(255,255,255,0.1);color:#fff;border-color:rgba(255,255,255,0.3);padding:9px 18px;font-size:0.82rem;">Toxina / Botox (6)</a>
        <a href="#album-armonizacion" class="btn btn-outline" style="background:rgba(255,255,255,0.1);color:#fff;border-color:rgba(255,255,255,0.3);padding:9px 18px;font-size:0.82rem;">Armonización y Mandíbula (7)</a>
        <a href="#album-ojeras" class="btn btn-outline" style="background:rgba(255,255,255,0.1);color:#fff;border-color:rgba(255,255,255,0.3);padding:9px 18px;font-size:0.82rem;">Ojeras y ADN de Salmón (6)</a>
        <a href="#album-bioestimulacion" class="btn btn-outline" style="background:rgba(255,255,255,0.1);color:#fff;border-color:rgba(255,255,255,0.3);padding:9px 18px;font-size:0.82rem;">Hilos PDO y HIFU (7)</a>
        <a href="#album-piel_corporal" class="btn btn-outline" style="background:rgba(255,255,255,0.1);color:#fff;border-color:rgba(255,255,255,0.3);padding:9px 18px;font-size:0.82rem;">Acné, Manchas, Várices y Glúteos (9)</a>
      </div>
    </div>
  </section>

  <section class="section" style="padding-bottom: 20px;">
    <div class="container">
      {render_interactive_slider_widget('labios')}
    </div>
  </section>

  {ba_sections_html}
"""

write_page(
    "antes-y-despues.html",
    "Antes y Después Reales | Comparador Interactivo y 55+ Casos — Nara Med Spa Tijuana",
    "Arrastra el comparador interactivo de Antes y Después y explora 55+ casos reales en Nara Med Spa Tijuana: aumento de labios, rinomodelación, Botox, marcaje mandibular, ojeras y HIFU.",
    "resultados",
    BA_PAGE_BODY,
)

# ===========================================================================
# 3. GENERADOR DE SUBPÁGINAS DE SERVICIOS (CON COMPARADOR ARRASTRABLE PROPIO + VIDEO + GALERÍA)
# ===========================================================================
def build_service_subpage(filename, seo_title, seo_desc, h1, category, lead, album_key, sub_treatments, video_embed=None, video_caption=None, faqs=None):
    alb = ALBUMS[album_key]
    gallery_cards = ""
    for idx, (purl, pcap) in enumerate(alb["photos"]):
        gallery_cards += f"""
        <div class="card reveal-up" style="cursor:pointer;" onclick="openAlbumModal('{album_key}', {idx})">
          <div class="card-img" style="height:250px;">
            <img src="{purl}" alt="{pcap} - Nara Med Spa Tijuana" loading="lazy" />
            <span class="card-badge">Caso Real {idx+1} · Ampliar</span>
          </div>
          <div class="card-body" style="padding:14px 18px;">
            <strong style="font-size:0.93rem;">{pcap}</strong>
          </div>
        </div>
        """

    subs_html = ""
    for st in sub_treatments:
        img_pos = st.get("img_pos") or ("center 35%" if st["img"].startswith("assets/img/") else "")
        img_style = f' style="object-position: {img_pos};"' if img_pos else ""
        subs_html += f"""
        <article class="card reveal-up" id="{st['id']}">
          <div class="card-img" style="height:220px;">
            <img src="{st['img']}" alt="{st['name']} en Nara Med Spa Tijuana"{img_style} loading="lazy" />
            <span class="card-badge">{st['badge']}</span>
          </div>
          <div class="card-body">
            <h3>{st['name']}</h3>
            <p>{st['desc']}</p>
            <a href="https://api.whatsapp.com/send?phone=526632061157&text=Hola%20Nara%20Med%20Spa,%20me%20interesa%20agendar%20cita%20para%20{st['name']}" target="_blank" rel="noopener" class="btn btn-primary" style="width:100%;">Cotizar {st['name']} por WhatsApp →</a>
          </div>
        </article>
        """

    video_block = ""
    if video_embed:
        if "vimeo.com" in video_embed:
            vimeo_id = video_embed.split("/video/")[-1].split("?")[0].strip("/")
            vimeo_src = f"https://player.vimeo.com/video/{vimeo_id}?color=C9A46A&title=0&byline=0&portrait=0&autoplay=1"
            video_poster = "https://naramedspa.com/wp-content/uploads/2024/10/RellenoGluteos2-1.png"
            video_media_html = f"""
        <div role="button" tabindex="0" aria-label="Reproducir Video Clínico sobre {h1}" data-vimeo-src="{vimeo_src}" data-vimeo-title="{h1} Video Clínico" style="position:relative;display:block;padding-top:56.25%;background:#0e0a0b;cursor:pointer;overflow:hidden;" onclick="if(this.querySelector('iframe'))return;var f=document.createElement('iframe');f.src=this.dataset.vimeoSrc;f.title=this.dataset.vimeoTitle;f.style.cssText='position:absolute;inset:0;width:100%;height:100%;border:0;';f.allow='autoplay; fullscreen; picture-in-picture; clipboard-write';f.allowFullscreen=true;this.removeAttribute('role');this.removeAttribute('tabindex');this.style.cursor='default';this.innerHTML='';this.appendChild(f);" onkeydown="if(event.key==='Enter'||event.key===' '){{event.preventDefault();this.click();}}">
          <img src="{video_poster}" alt="{h1} Video Clínico en Nara Med Spa Tijuana" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:brightness(0.76);transition:transform 0.55s ease;" />
          <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,15,17,0.18) 0%,rgba(20,15,17,0.82) 100%);display:flex;flex-direction:column;align-items:center;justify-content:center;padding:24px;text-align:center;gap:12px;">
            <span class="btn btn-gold" style="pointer-events:none;box-shadow:0 14px 32px rgba(0,0,0,0.45);">▶ Reproducir Aquí</span>
            <span style="color:#F1E4E2;font-size:0.84rem;font-weight:500;">Haz clic para reproducir el video en alta definición sin salir de la página</span>
          </div>
        </div>"""
        else:
            video_media_html = f"""
        <div style="position:relative;padding-top:56.25%;">
          <iframe src="{video_embed}" title="{h1} Video Clínico" style="position:absolute;inset:0;width:100%;height:100%;border:0;" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen loading="lazy"></iframe>
        </div>"""
        video_block = f"""
  <section class="section" style="background: var(--bg-dark); color:#fff;">
    <div class="container" style="display:grid;grid-template-columns:1.1fr 0.9fr;gap:38px;align-items:center;">
      <div style="border-radius:22px;overflow:hidden;border:2px solid var(--border-gold);background:#0c090a;">{video_media_html}
      </div>
      <div>
        <span class="eyebrow" style="background:rgba(201,164,106,0.16);color:var(--gold-light);border-color:rgba(201,164,106,0.4);">✦ Video Clínico del Procedimiento</span>
        <h2 style="font-size:2.4rem;color:#fff;margin-bottom:14px;">Conoce Cómo Realizamos Este Tratamiento en Consultorio</h2>
        <p style="color:#F1E4E2;margin-bottom:22px;">{video_caption}</p>
        <a href="contacto.html#agendar" class="btn btn-gold">Agendar Valoración Personalizada →</a>
      </div>
    </div>
  </section>
        """

    faq_html = ""
    if faqs:
        items = "".join([f"""
        <div class="reveal-up" style="background:#fff;border:1px solid var(--border-soft);border-radius:16px;padding:22px;">
          <h3 style="font-size:1.3rem;margin-bottom:8px;color:var(--text-main);">{q}</h3>
          <p style="font-size:0.92rem;color:var(--text-muted);">{a}</p>
        </div>
        """ for q, a in faqs])
        faq_html = f"""
  <section class="section">
    <div class="container">
      <div class="section-head">
        <div class="eyebrow">✦ Dudas Frecuentes Resueltas por la Dra. Stephanie Flores</div>
        <h2>Preguntas Frecuentes sobre {h1}</h2>
      </div>
      <div class="grid-3">{items}</div>
    </div>
  </section>
        """

    body = f"""
  <section class="page-hero">
    <div class="container" style="display:grid;grid-template-columns:1.1fr 0.9fr;gap:40px;align-items:center;">
      <div>
        <div class="breadcrumb"><a href="index.html">Inicio</a> <span>/</span> <a href="index.html#especialidades">Servicios</a> <span>/</span> <span>{h1}</span></div>
        <span class="eyebrow" style="background:rgba(201,164,106,0.16);color:var(--gold-light);border-color:rgba(201,164,106,0.4);">✦ {category} · Zona Río, Tijuana</span>
        <h1 style="font-size:clamp(2.4rem,4.2vw,3.7rem);line-height:1.08;margin-bottom:16px;">{h1}</h1>
        <p style="color:#d8cacc;font-size:1.05rem;margin-bottom:26px;">{lead}</p>
        <div style="display:flex;flex-wrap:wrap;gap:12px;">
          <a href="https://api.whatsapp.com/send?phone=526632061157&text=Hola%20Nara%20Med%20Spa,%20quiero%20agendar%20cita%20para%20{h1}" target="_blank" rel="noopener" class="btn btn-gold">Agendar por WhatsApp →</a>
          <button class="btn btn-outline" style="background:rgba(255,255,255,0.1);color:#fff;border-color:rgba(255,255,255,0.35);" onclick="openAlbumModal('{album_key}', 0)">Ver Álbum de Antes y Después ({len(alb['photos'])} fotos)</button>
        </div>
      </div>
      <div style="border-radius:24px;overflow:hidden;border:3px solid rgba(201,164,106,0.5);box-shadow:0 24px 60px rgba(0,0,0,0.45);">
        <img src="{alb['photos'][0][0]}" alt="{h1} en Nara Med Spa Tijuana" style="width:100%;height:390px;object-fit:cover;display:block;" />
      </div>
    </div>
  </section>

  <!-- PROCEDIMIENTOS INCLUIDOS EN ESTA ESPECIALIDAD -->
  <section class="section">
    <div class="container">
      <div class="section-head">
        <div class="eyebrow">✦ Protocolos Médicos Certificados por COFEPRIS</div>
        <h2>Tratamientos y Variantes de {h1}</h2>
        <p>Selecciona el procedimiento específico que deseas consultar o cotizar directamente con nuestras especialistas.</p>
      </div>
      <div class="grid-3">
        {subs_html}
      </div>
    </div>
  </section>

  <!-- COMPARADOR INTERACTIVO ARRASTRABLE EN CADA SUBPÁGINA DE SERVICIO -->
  <section class="section" style="background: var(--bg-blush);" id="galeria">
    <div class="container">
      <div class="section-head">
        <div class="eyebrow">✦ Escáner Interactivo + {len(alb['photos'])} Casos Reales</div>
        <h2>Arrastra el Comparador de Antes y Después: {alb['short']}</h2>
        <p>Desliza el control central sobre la imagen o haz clic en cualquiera de las fotografías inferiores para abrir el álbum completo.</p>
      </div>

      {render_interactive_slider_widget(album_key)}

      <div class="grid-4">
        {gallery_cards}
      </div>
    </div>
  </section>

  {video_block}
  {faq_html}
    """
    write_page(filename, seo_title, seo_desc, "servicios", body)

# Generar las 8 subpáginas de servicios
build_service_subpage(
    "servicio-labios.html",
    "Aumento y Diseño de Labios con Ácido Hialurónico en Tijuana | Nara Med Spa",
    "Relleno, perfilado, hidratación profunda y técnica de Labios Rusos con ácido hialurónico certificado por COFEPRIS en Zona Río, Tijuana. Mira 10 casos reales de Antes y Después.",
    "Aumento y Diseño de Labios con Ácido Hialurónico",
    "Rellenos Faciales · Ácido Hialurónico",
    "El relleno de labios, además de aportar volumen, permite perfilar el arco de Cupido, corregir asimetrías, rejuvenecer e hidratar a profundidad. Logra desde un acabado sutil y natural hasta técnica de Labios Rusos.",
    "labios",
    [
        {"id": "perfilado", "name": "Perfilado e Hidratación Labial Natural", "badge": "Sutil y Armónico", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Relleno-de-labios-sutil.png", "desc": "Ideal para primera vez: define los bordes labiales, corrige resequedad y aporta jugosidad sin cambiar drásticamente el volumen."},
        {"id": "russian-lips", "name": "Técnica Labios Rusos (Russian Lips)", "badge": "Mayor Proyección", "img": "https://naramedspa.com/wp-content/uploads/2025/08/Resultados-labios-1.png", "desc": "Eleva verticalmente el labio y realza el arco de Cupido logrando labios definidos, simétricos y con volumen elegante."},
        {"id": "correccion", "name": "Corrección de Asimetrías y Rejuvenecimiento", "badge": "Armonía Facial", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Rellenolabios.png", "desc": "Restaura el soporte perdido en las comisuras y equilibra la proporción entre el labio superior e inferior."},
    ],
    video_embed="https://www.youtube.com/embed/0J1jGHoDPcQ",
    video_caption="Observa cómo aplicamos ácido hialurónico de grado médico con anestesia tópica/dental para que tu diseño de labios sea cómodo, seguro y con resultado visible al instante.",
    faqs=[
        ("¿Cuánto dura el relleno de labios con ácido hialurónico?", "La duración promedio es de 8 a 12 meses dependiendo del metabolismo de cada paciente y la reticulación del ácido hialurónico utilizado."),
        ("¿Duele el procedimiento?", "Utilizamos anestesia local para que la sesión sea sumamente cómoda y prácticamente indolora. Tarda alrededor de 30 a 40 minutos."),
        ("¿Puedo elegir un resultado muy natural?", "¡Por supuesto! Antes de aplicar realizamos una valoración anatómica para decidir juntos si buscas solo hidratación/perfilado o mayor volumen."),
    ]
)

build_service_subpage(
    "servicio-rinomodelacion.html",
    "Rinomodelación sin Cirugía con Ácido Hialurónico en Tijuana | Nara Med Spa",
    "Corrige la forma de tu nariz, eleva la punta y rectifica el dorso nasal sin cirugía en 30 minutos con ácido hialurónico en Zona Río, Tijuana. 10 fotos reales de Antes y Después.",
    "Rinomodelación sin Cirugía",
    "Armonización Nasal · Sin Quirófano",
    "Tratamiento médico no invasivo que corrige la forma de la nariz y armoniza tu perfil facial utilizando ácido hialurónico de alta densidad, sin cirugía, sin anestesia general y con resultados inmediatos.",
    "rinomodelacion",
    [
        {"id": "dorso", "name": "Rectificación de Dorso y Giba Nasal", "badge": "Perfil Recto", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Rino.png", "desc": "Suaviza visualmente el caballete o giba dorsal alineando el puente nasal para un perfil recto y estilizado."},
        {"id": "punta", "name": "Elevación y Proyección de Punta Nasal", "badge": "Efecto Lifting Nasal", "img": "https://naramedspa.com/wp-content/uploads/2025/08/Resultados-Rino.png", "desc": "Soporte estructural en columela y punta nasal para corregir la caída al sonreír y afinar el perfil."},
        {"id": "rino-armonizacion", "name": "Perfiloplastia (Nariz + Mentón + Labios)", "badge": "Armonía 360°", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Rino-mujer.png", "desc": "Combina la rinomodelación con proyección de mentón o diseño labial para equilibrar los tres tercios del rostro."},
    ],
    video_embed="https://www.youtube.com/embed/0J1jGHoDPcQ",
    video_caption="La Dra. Stephanie Flores evalúa los ángulos nasofaciales y aplica micro-depósitos de ácido hialurónico estructural logrando cambios inmediatos en menos de 30 minutos.",
    faqs=[
        ("¿Cuánto tiempo dura el efecto de la rinomodelación?", "Por ser una zona de poca movilidad muscular, el ácido hialurónico de alta densidad suele durar entre 12 y 18 meses."),
        ("¿Requiere reposo o incapacidad?", "No requiere incapacidad; puedes retomar tus actividades diarias el mismo día siguiendo cuidados sencillos como no usar lentes pesados los primeros días."),
        ("¿Es seguro el procedimiento?", "Sí, es realizado exclusivamente por médico estético certificado (Dra. Stephanie Flores, Céd. 11777648) con productos avalados por COFEPRIS."),
    ]
)

build_service_subpage(
    "servicio-toxina-botulinica.html",
    "Toxina Botulínica (Botox), Bruxismo y Sudoración en Tijuana | Nara Med Spa",
    "Aplicación médica de Toxina Botulínica (Botox y Baby Botox) para líneas de expresión, bruxismo, sonrisa gingival y sudoración excesiva en Zona Río, Tijuana.",
    "Toxina Botulínica (Botox), Bruxismo y Aplicaciones Terapéuticas",
    "Rejuvenecimiento y Toxina Terapéutica",
    "Conoce el procedimiento médico no invasivo número uno para prevenir arrugas, eliminar líneas de expresión y tratar condiciones funcionales como el bruxismo, la sonrisa gingival y la hiperhidrosis.",
    "toxina",
    [
        {"id": "lineas", "name": "Líneas de Expresión (Frente, Entrecejo y Patas de Gallo)", "badge": "Rejuvenecimiento", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Toxina.png", "desc": "Relaja temporalmente los músculos faciales para evitar que la piel se pliegue, logrando un rostro descansado y luminoso."},
        {"id": "baby-botox", "name": "Baby Botox Preventivo", "badge": "Prevención Joven", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Toxina-botulinica-resultado.png", "desc": "Micro-dosis estratégicas ideales a partir de los 23-30 años para prevenir que las líneas dinámicas se conviertan en surcos permanentes."},
        {"id": "bruxismo", "name": "Tratamiento de Bruxismo (Músculo Masetero)", "badge": "Alivio + Afinamiento Facial", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Bruxismo2-scaled.jpg", "desc": "Libera la tensión mandibular, evita el desgaste dental y dolores de cabeza, y suaviza el efecto de 'cara cuadrada'."},
        {"id": "sonrisa-gingival", "name": "Corrección de Sonrisa Gingival", "badge": "Armonía al Sonreír", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Sonrisa-gingival-scaled.jpg", "desc": "Disminuye la exposición excesiva de encía superior al sonreír en pocos minutos con resultado natural."},
        {"id": "hiperhidrosis", "name": "Sudoración Excesiva (Hiperhidrosis)", "badge": "Control de Sudor", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Sudoracion-excesiva-scaled.jpg", "desc": "Bloquea temporalmente la hiperactividad de las glándulas sudoríparas en axilas, palmas o plantas de los pies."},
    ],
    video_embed="https://www.youtube.com/embed/9dpRJV1DF_k",
    video_caption="Video clínico sobre la aplicación segura y personalizada de Toxina Botulínica en Nara Med Spa Zona Río.",
    faqs=[
        ("¿Cuándo se empiezan a ver los resultados del Botox?", "El efecto comienza entre el día 3 y 5 posterior a la aplicación, alcanzando su resultado máximo a los 14 días."),
        ("¿Perderé mi expresión natural?", "No. Nuestra técnica prioriza la naturalidad para que luzcas descansada y fresca sin efecto congelado."),
        ("¿Cada cuánto tiempo se recomienda reaplicar?", "El efecto tiene una duración de 4 a 6 meses dependiendo de la fuerza muscular de cada paciente."),
    ]
)

build_service_subpage(
    "servicio-armonizacion-facial.html",
    "Armonización Facial, Contorno Mandibular, Mentón y Pómulos en Tijuana | Nara Med Spa",
    "Definición de contorno mandibular, proyección de mentón, relleno de pómulos y armonización facial con ácido hialurónico e hidroxiapatita en Zona Río, Tijuana.",
    "Armonización Facial, Contorno Mandibular, Mentón y Pómulos",
    "Estructura y Perfilado Facial",
    "Equilibra las proporciones de tu rostro tanto en mujeres como en hombres. Definimos el ángulo mandibular, proyectamos el mentón, reposicionamos pómulos y ocultamos la papada sin cirugía.",
    "armonizacion",
    [
        {"id": "mandibula", "name": "Contorno y Marcaje Mandibular", "badge": "Definición y Adiós Papada", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Marcaje.png", "desc": "Define el borde mandibular y el ángulo gonial con ácido hialurónico o hidroxiapatita de calcio, disimulando la papada."},
        {"id": "menton", "name": "Relleno y Proyección de Mentón", "badge": "Equilibrio de Perfil", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Armonizacion2.png", "desc": "Corrige el mentón retraído y estiliza el tercio inferior del rostro de forma inmediata y natural."},
        {"id": "pomulos", "name": "Relleno de Pómulos (Efecto Lifting)", "badge": "Disminuye Surcos", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Lifting-hombre.png", "desc": "Restaura el soporte del tercio medio y disminuye notablemente los surcos nasogenianos."},
        {"id": "armonizacion-total", "name": "Armonización Facial Full Face", "badge": "Diseño Integral", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Armonizacionfacial2.png", "desc": "Plan personalizado que alinea nariz, labios, pómulos, mentón y mandíbula en perfecta proporción áurea."},
    ],
    video_embed="https://www.youtube.com/embed/0J1jGHoDPcQ",
    video_caption="Conoce cómo planeamos una armonización facial respetando las facciones únicas de cada paciente."
)

build_service_subpage(
    "servicio-pdrn-rejuvenecimiento.html",
    "ADN de Salmón (PDRN), Ojeras, Bioestimulación e Hilos PDO en Tijuana | Nara Med Spa",
    "Tratamientos regenerativos con ADN de salmón (PDRN), relleno de ojeras, bolsas subpalpebrales, Skinbooster, Sculptra e hilos tensores y lisos PDO en Zona Río, Tijuana.",
    "ADN de Salmón (PDRN), Contorno de Ojos, Colágeno e Hilos PDO",
    "Medicina Regenerativa y Bioestimulación",
    "Estimula la producción natural de colágeno y regenera la piel desde nivel celular con polinucleótidos de ADN de salmón, hilos tensores y lisos PDO, bioestimuladores y tratamiento especializado de ojeras y bolsas subpalpebrales.",
    "ojeras",
    [
        {"id": "pdrn", "name": "ADN de Salmón Facial (PDRN)", "badge": "Regeneración Celular", "img": "https://naramedspa.com/wp-content/uploads/2025/12/REJUVENECIMIENTO-ADN-de-salmon.png", "desc": "Polinucleótidos de alto poder regenerativo que devuelven firmeza, luminosidad, hidratación y elasticidad a la piel."},
        {"id": "ojeras", "name": "Corrección y Relleno de Ojeras", "badge": "Mirada Descansada", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Beforeafter_Relleno-de-ojeras.png", "desc": "Trata hundimientos profundos, bolsas o pigmentación en el párpado inferior e hidrata profundamente."},
        {"id": "bolsas-subpalpebrales", "name": "Tratamiento de Bolsas Subpalpebrales", "badge": "Descongestión Periocular", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Relleno-de-ojeras2.png", "desc": "Protocolo médico no quirúrgico con enzimas específicas y bioestimulación periocular para desinflamar bolsas debajo de los ojos, tensar la piel fina y devolver frescura a la mirada."},
        {"id": "pdrn-ojos", "name": "ADN de Salmón y Enzimas en Contorno de Ojos", "badge": "Periocular", "img": "https://naramedspa.com/wp-content/uploads/2025/12/pure-eyes.png", "desc": "Enzimas Specific Periocular y PDRN para líneas finas, antioxidación y unificación del tono del párpado."},
        {"id": "hilos-pdo", "name": "Levantamiento Facial con Hilos Tensores PDO", "badge": "Lifting sin Cirugía", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Hilos-PDO.png", "desc": "Hilos espiculados de tracción mecánica reabsorbibles que reposicionan los tejidos para lograr un efecto lifting inmediato sin quirófano."},
        {"id": "hilos-lisos", "name": "Revitalizante Facial con Hilos Lisos PDO", "badge": "Colágeno y Redensificación", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Hilos-PDO2.png", "desc": "Red de hilos monofilamento reabsorbibles que estimulan la síntesis progresiva de colágeno propio, mejorando la firmeza, densidad y textura cutánea sin aportar volumen extra."},
        {"id": "colageno", "name": "Bioestimulación de Colágeno y Skinbooster", "badge": "Firmeza y Elasticidad", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Beforeafter_Sculptra.png", "desc": "Trata la flacidez facial y restaura la suavidad y nutrición profunda con ácido hialurónico e hidroxiapatita."},
    ]
)

build_service_subpage(
    "servicio-aparatologia.html",
    "Ultraformer HIFU, Láser CO2, Picoláser, Endoláser y Soprano Titanium en Tijuana | Nara Med Spa",
    "Aparatología médica avanzada en Zona Río, Tijuana: Ultraformer HIFU, Láser CO2 Fraccionado, Picoláser, Endoláser, Cámara Hiperbárica, Radiofrecuencia Facial y Fraccionada, Hollywood Peel, IPL, Microneedling con PDRN y depilación Soprano Titanium.",
    "Aparatología Avanzada: Ultraformer HIFU, Láser CO2, Picoláser, Endoláser y Soprano Titanium",
    "Tecnología Médica No Invasiva",
    "Contamos con la tecnología médica más avanzada en Tijuana para tensado facial y corporal, renovación de cicatrices y manchas, oxigenación celular, perfilado láser y depilación definitiva para todo tipo de piel.",
    "bioestimulacion",
    [
        {"id": "hifu", "name": "Ultraformer (HIFU Facial y Corporal)", "badge": "Ultrasonido Focalizado", "img": "https://naramedspa.com/wp-content/uploads/2024/10/PORTADA1HIFU.png", "desc": "Ultrasonido micro y macrofocalizado de alta frecuencia que estimula colágeno y elastina creando un efecto lifting sin agujas."},
        {"id": "co2", "name": "Láser CO2 Fraccionado", "badge": "Renovación de Piel", "img": "https://naramedspa.com/wp-content/uploads/2025/08/PORTADA-Laser-co2.png", "desc": "Activa la producción natural de colágeno, suaviza arrugas profundas, cicatrices de acné y mejora la textura y firmeza."},
        {"id": "picolaser", "name": "Picoláser", "badge": "Manchas y Tatuajes", "img": "https://naramedspa.com/wp-content/uploads/2025/08/Resultados3.png", "desc": "Pulsos ultracortos en picosegundos que fragmentan pigmentos de melasma, manchas solares, marcas post-acné y tatuajes con máxima precisión y mínima recuperación."},
        {"id": "endolaser", "name": "Endoláser (Perfilado Láser)", "badge": "Tensado Subdérmico", "img": "https://naramedspa.com/wp-content/uploads/2024/10/HIFU2.png", "desc": "Fibra óptica láser mínimamente invasiva que reduce grasa localizada en papada y tercio inferior mientras retrae la piel y estimula colágeno profundo sin cirugía."},
        {"id": "camara-hiperbarica", "name": "Cámara Hiperbárica", "badge": "Oxigenación Celular", "img": "assets/img/cabina-medicina-estetica.webp", "img_pos": "center 40%", "desc": "Terapia de oxígeno hiperbárico que potencia la regeneración celular, reduce inflamación, acelera la recuperación post-tratamiento y eleva tu energía y luminosidad."},
        {"id": "rf-facial", "name": "Radiofrecuencia Facial", "badge": "Firmeza y Luminosidad", "img": "https://naramedspa.com/wp-content/uploads/2024/10/HIFU1.png", "desc": "Energía térmica dérmica no invasiva que estimula colágeno y elastina para reafirmar el óvalo facial, suavizar líneas finas y lograr un efecto buena cara inmediato."},
        {"id": "rf-fraccionada", "name": "Radiofrecuencia Fraccionada en Rostro y Papada", "badge": "Tensado Profundo", "img": "https://naramedspa.com/wp-content/uploads/2025/08/PORTADA-aPARATOLOGIA.png", "desc": "Remodelación térmica fraccionada que combate flacidez en mejillas, línea mandibular y papada, afina poros dilatados y mejora textura y cicatrices."},
        {"id": "hollywood-peel", "name": "Hollywood Peel", "badge": "Efecto Glass Skin", "img": "https://naramedspa.com/wp-content/uploads/2025/08/Resultados2.png", "desc": "Peeling láser con carbón activado que limpia poros a profundidad, regula la grasa, ilumina al instante y deja la piel suave y lista para eventos sin tiempo de reposo."},
        {"id": "ipl", "name": "IPL (Luz Pulsada Intensa)", "badge": "Fotorrejuvenecimiento", "img": "https://naramedspa.com/wp-content/uploads/2025/08/Resultados4.png", "desc": "Fotorrejuvenecimiento médico que atenúa manchas solares, rojeces, rosácea leve y daño solar para recuperar un tono facial uniforme y radiante."},
        {"id": "microneedling-pdrn", "name": "Microneedling con PDRN de Salmón", "badge": "Regeneración Avanzada", "img": "https://naramedspa.com/wp-content/uploads/2025/12/REJUVENECIMIENTO-ADN-de-salmon-1.png", "desc": "Microcanales dérmicos controlados combinados con polinucleótidos de ADN de salmón (PDRN) para multiplicar la absorción celular, cerrar poros y revitalizar la piel."},
        {"id": "soprano", "name": "Depilación Láser Tridiodo (Soprano Titanium)", "badge": "Elimina 90% del Vello", "img": "https://naramedspa.com/wp-content/uploads/2025/08/20250812_144522-scaled.jpg", "desc": "Rápido, cómodo y seguro para todo tipo de piel y vello (fino, claro, oscuro o grueso). Previene la foliculitis."},
    ],
    video_embed="https://www.youtube.com/embed/DPYDIvv0yNA",
    video_caption="Conoce nuestra aparatología médica en acción dentro de las cabinas de Nara Med Spa en Zona Río."
)

build_service_subpage(
    "servicio-piel-corporal.html",
    "Acné, Despigmentante, Verrugas, Péptidos Otesaly, Glúteos y Control de Peso en Tijuana | Nara Med Spa",
    "Tratamientos dermatológicos y corporales en Tijuana: control de acné, melasma, verrugas con Plasma Pen, péptidos quemadores Otesaly, eliminación de várices, relleno de glúteos sin cirugía y Tirzepatida.",
    "Procedimientos para la Piel y Remodelación Corporal Médica",
    "Dermatología Estética y Médico Corporal",
    "Soluciones médicas sin cirugía para acné activo, manchas difíciles/melasma, remoción de verrugas con Plasma Pen, caída de cabello, aumento de glúteos con ácido hialurónico, eliminación de várices, péptidos Otesaly y control médico de peso con Tirzepatida.",
    "piel_corporal",
    [
        {"id": "gluteos", "name": "Relleno y Proyección de Glúteos sin Cirugía", "badge": "Ácido Hialurónico Corporal", "img": "https://naramedspa.com/wp-content/uploads/2024/10/RellenoGluteos2-1.png", "desc": "Aumenta el volumen, mejora la proyección y corrige depresiones ('hip dips') en glúteos y caderas sin cirugía."},
        {"id": "tirzepatida", "name": "Control Médico de Peso (Tirzepatida) y Quemador", "badge": "Reducción de Tallas", "img": "https://naramedspa.com/wp-content/uploads/2025/08/PORTADA-Control-de-peso.png", "desc": "Programa supervisado con Tirzepatida para regular apetito y glucosa, complementado con enzimas lipo-reductoras."},
        {"id": "peptidos-otesaly", "name": "Péptidos (Quemador de Grasa Otesaly)", "badge": "Reducción Localizada", "img": "https://naramedspa.com/wp-content/uploads/2025/08/PORTADA-Control-de-peso.png", "desc": "Protocolo médico con péptidos biomiméticos y quemador de grasa Otesaly para disolver adiposidad localizada en papada, abdomen, flancos o brazos sin cirugía ni incapacidad."},
        {"id": "acne", "name": "Control Clínico de Acné y Piel Grasa", "badge": "Enzimas Equilibrium & Multivit", "img": "https://naramedspa.com/wp-content/uploads/2025/09/Control-de-acne.png", "desc": "Renueva la capa superficial, controla brotes de acné, cierra poros dilatados y atenúa marcas post-acné."},
        {"id": "melasma", "name": "Súper Despigmentante de Melasma y Manchas", "badge": "Enzimas Radiant", "img": "https://naramedspa.com/wp-content/uploads/2025/08/PORTADA-Super-despigmentante.png", "desc": "Trata melasma, lentigo solar, manchas hormonales y pigmentación postinflamatoria en rostro y cuerpo."},
        {"id": "verrugas", "name": "Verrugas (Plasma Pen)", "badge": "Remoción Precisa", "img": "https://naramedspa.com/wp-content/uploads/2025/09/Captura-de-pantalla-2025-09-17-114025.png", "desc": "Eliminación médica controlada de verrugas, acrocordones y lesiones benignas superficiales mediante tecnología Plasma Pen sin bisturí, sin puntos y con rápida recuperación."},
        {"id": "varices", "name": "Eliminación de Várices y Anti-Celulitis", "badge": "Piernas Impecables", "img": "https://naramedspa.com/wp-content/uploads/2025/08/PORTADA-varices.png", "desc": "Elimina arañitas vasculares (telangiectasias) en pocas sesiones y mejora la piel de naranja con protocolo anticelulitis."},
        {"id": "cuello-manos", "name": "Rejuvenecimiento de Cuello, Manos y Cabello", "badge": "Cuidado Integral", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Bioestimulacion-manos.png", "desc": "Enzimas Specific Hands, tensado y bioestimulación de cuello, y mesoterapia capilar médica contra la caída de cabello."},
    ],
    video_embed="https://player.vimeo.com/video/1027023903?color=C9A46A&title=0&byline=0&portrait=0",
    video_caption="Video clínico real en Nara Med Spa sobre remodelación corporal, relleno de glúteos sin cirugía y protocolo anticelulitis."
)

build_service_subpage(
    "servicio-cosmetologia.html",
    "Cosmetología Clínica: Limpiezas Faciales, Masajes y Moldeo Corporal en Tijuana | Nara Med Spa",
    "Tratamientos cosmetológicos en Zona Río, Tijuana por Cosmetóloga Cosmiatra certificada: limpiezas faciales profundas, microdermoabrasión, cavitación, masajes reductivos y moldeo corporal.",
    "Cosmetología Clínica: Limpiezas Faciales, Masajes y Tratamientos Corporales",
    "Cosmetología Terapéutica · Cosmetóloga Cosmiatra Sherline González",
    "En Nara Med Spa la cosmetología clínica potencia y mantiene los resultados de la medicina estética. Todos nuestros faciales y terapias manuales inician con una valoración profesional de tu piel.",
    "piel_corporal",
    [
        {"id": "faciales", "name": "Limpiezas Faciales Personalizadas", "badge": "Con Valoración Previa", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Fondo-faciales.png", "desc": "Extracción profunda de impurezas, exfoliación, alta frecuencia, mascarillas específicas e hidratación según tu biotipo cutáneo."},
        {"id": "microdermoabrasion", "name": "Microdermoabrasión", "badge": "Renovación Cutánea", "img": "assets/img/cabina-cosmetologia.webp", "img_pos": "center 42%", "desc": "Exfoliación mecánica controlada con punta de diamante que retira células muertas, afina poros, suaviza textura y deja la piel luminosa y receptiva a activos."},
        {"id": "tratamiento-despigmentante", "name": "Tratamiento Despigmentante", "badge": "Tono Uniforme", "img": "https://naramedspa.com/wp-content/uploads/2025/08/PORTADA-Super-despigmentante.png", "desc": "Protocolo cosmiátrico con activos despigmentantes y renovación suave orientado a aclarar manchas superficiales, marcas solares y unificar el tono cutáneo."},
        {"id": "desintoxicacion-ionica", "name": "Desintoxicación Iónica de Pies", "badge": "Detox y Bienestar", "img": "assets/img/sala-espera-confort.webp", "img_pos": "center 55%", "desc": "Terapia relajante de pediluvio iónico que favorece la sensación de ligereza, estimula el bienestar circulatorio y complementa tus protocolos de cuidado integral."},
        {"id": "masajes", "name": "Masajes Manuales Terapéuticos y Relajantes", "badge": "Bienestar Físico", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Masajes-fondo.png", "desc": "Masaje descontracturante, craneofacial, terapéutico, circulatorio y deportivo realizados por especialista en masoterapia y estética corporal."},
        {"id": "masaje-reductivo", "name": "Masaje Reductivo", "badge": "Moldeo Manual", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Masajes-fondo.png", "desc": "Técnicas manuales vigorosas y drenaje moldeador diseñadas para movilizar tejido adiposo localizado, favorecer la circulación y estilizar medidas corporales."},
        {"id": "cavitacion", "name": "Cavitación", "badge": "Reducción sin Agujas", "img": "assets/img/cabina-cosmetologia.webp", "img_pos": "center 42%", "desc": "Ultrasonido estético de baja frecuencia no invasivo enfocado en reducir medidas y grasa localizada en abdomen, cintura, brazos y muslos sin dolor."},
        {"id": "radiofrecuencia-corporal", "name": "Radiofrecuencia Corporal", "badge": "Reafirmación Corporal", "img": "assets/img/cabina-masajes.webp", "img_pos": "center 40%", "desc": "Calor terapéutico controlado que estimula colágeno y elastina en zonas con flacidez corporal, mejorando la firmeza y calidad de la piel en abdomen, brazos y piernas."},
        {"id": "levantamiento-gluteos", "name": "Levantamiento de Glúteos", "badge": "Tonificación No Invasiva", "img": "https://naramedspa.com/wp-content/uploads/2024/10/RellenoGluteosss.png", "desc": "Protocolo combinado con aparatología estética y maniobras moldeadoras que ayuda a elevar, tonificar y proyectar de forma natural el contorno glúteo sin cirugía."},
        {"id": "cintura-perfecta", "name": "Cintura Perfecta", "badge": "Definición de Silueta", "img": "https://naramedspa.com/wp-content/uploads/2024/10/RellenoGluteos2-1.png", "desc": "Sesiones personalizadas de moldeo manual y aparatología estética enfocadas en afinar y definir la línea de la cintura armonizando tu silueta."},
        {"id": "anti-celulitico", "name": "Anti Celulítico", "badge": "Piel Más Lisa", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Celulitis.png", "desc": "Tratamiento corporal drenante y reafirmante que mejora la microcirculación y atenúa visiblemente el aspecto de piel de naranja en muslos y glúteos."},
        {"id": "corporales", "name": "Tratamientos Corporales No Invasivos", "badge": "Sin Agujas ni Cirugía", "img": "assets/img/cabina-masajes.webp", "img_pos": "center 40%", "desc": "Protocolos moldeadores, drenaje linfático y reafirmación corporal personalizados para estilizar tu figura y potenciar tus resultados médicos."},
    ],
    video_embed="https://www.youtube.com/embed/Fb8hdIoyv0k",
    video_caption="Conoce cómo combinamos protocolos manuales y aparatología cosmetológica para mejorar la textura y firmeza de la piel."
)

# ===========================================================================
# 7. PÁGINA DE UBICACIÓN Y CONTACTO (contacto.html) CON MAPA INTERACTIVO EN VIVO + CALCULADORA DE RUTA
# ===========================================================================
CONTACTO_BODY = """
  <section class="page-hero">
    <div class="container">
      <div class="breadcrumb"><a href="index.html">Inicio</a> <span>/</span> <span>Ubicación y Contacto</span></div>
      <span class="eyebrow" style="background:rgba(201,164,106,0.18);color:var(--gold-light);border-color:rgba(201,164,106,0.4);">✦ Torre Norte · Piso 1, Consultorio 101 · Zona Urbana Río Tijuana</span>
      <h1 style="font-size:clamp(2.4rem,4.3vw,3.8rem);margin-bottom:14px;">Ubicación en Zona Río, Mapa Interactivo y Citas</h1>
      <p style="color:#d8cacc;max-width:760px;font-size:1.05rem;">
        Ubicados en Torre Norte (Av. Diego Rivera 2351, Piso 1, Consultorio 101), en la zona médica más segura y accesible de Tijuana, a solo 8 minutos de la garita internacional de San Ysidro.
      </p>
    </div>
  </section>

  <section class="section" id="agendar">
    <div class="container" style="display:grid;grid-template-columns:1.05fr 0.95fr;gap:40px;align-items:start;">
      <!-- Columna Izquierda: Mapa Interactivo en Vivo + Calculadora de Tiempo de Llegada -->
      <div>
        <div class="card" style="margin-bottom:24px;overflow:hidden;">
          <div style="height:340px;position:relative;background:#e8e2dc;">
            <iframe
              title="Mapa Interactivo en Vivo Nara Med Spa Torre Norte Zona Río Tijuana"
              src="https://maps.google.com/maps?q=Torre+Norte+Av+Diego+Rivera+2351+Zona+Urbana+Rio+Tijuana&amp;t=&amp;z=16&amp;ie=UTF8&amp;iwloc=&amp;output=embed"
              style="width:100%;height:100%;border:0;display:block;"
              allowfullscreen
              loading="lazy"
              referrerpolicy="no-referrer-when-downgrade">
            </iframe>
          </div>
          <div class="card-body">
            <span class="eyebrow" style="width:fit-content;">📍 Mapa Interactivo · Torre Norte Piso 1</span>
            <h3>Torre Norte · Consultorio 101, Piso 1, Zona Río</h3>
            <p style="margin-bottom:8px;">Av. Diego Rivera 2351, Piso 1, Consultorio 101, Zona Urbana Río, C.P. 22010, Tijuana, B.C.</p>
            <p style="margin-bottom:14px;font-size:0.88rem;color:var(--rose-deep);font-weight:600;">🕘 Horario: Lunes a Viernes de 9:00 A.M. a 7:00 P.M. · Sábados de 9:00 A.M. a 6:00 P.M.</p>

            <!-- Selector Interactivo de Punto de Partida -->
            <div style="background:var(--bg-blush);border:1px solid var(--border-gold);border-radius:14px;padding:14px 16px;margin-bottom:16px;">
              <strong style="font-size:0.82rem;color:var(--rose-deep);display:block;margin-bottom:8px;">🚗 Calcula tu tiempo estimado de llegada a Nara Med Spa:</strong>
              <div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px;">
                <button type="button" class="btn btn-gold" style="padding:6px 12px;font-size:0.76rem;" onclick="setRouteInfo('Garita San Ysidro', '8 – 12 min (3.4 km por Paseo de los Héroes)', 'https://www.google.com/maps/dir/San+Ysidro+Port+of+Entry/Torre+Norte+Av+Diego+Rivera+2351+Tijuana')">Desde Garita San Ysidro</button>
                <button type="button" class="btn btn-outline" style="padding:6px 12px;font-size:0.76rem;" onclick="setRouteInfo('Garita Otay', '15 – 20 min (9.2 km por Vía Rápida)', 'https://www.google.com/maps/dir/Otay+Mesa+Port+of+Entry/Torre+Norte+Av+Diego+Rivera+2351+Tijuana')">Desde Garita Otay</button>
                <button type="button" class="btn btn-outline" style="padding:6px 12px;font-size:0.76rem;" onclick="setRouteInfo('Aeropuerto TIJ', '14 – 18 min (8.1 km)', 'https://www.google.com/maps/dir/Aeropuerto+Internacional+de+Tijuana/Torre+Norte+Av+Diego+Rivera+2351+Tijuana')">Desde Aeropuerto TIJ</button>
                <button type="button" class="btn btn-outline" style="padding:6px 12px;font-size:0.76rem;" onclick="setRouteInfo('Playas de Tijuana', '18 – 22 min (11 km)', 'https://www.google.com/maps/dir/Playas+de+Tijuana/Torre+Norte+Av+Diego+Rivera+2351+Tijuana')">Desde Playas / Hipódromo</button>
              </div>
              <div id="routeResultBox" style="font-size:0.86rem;color:var(--text-main);">
                Ruta desde <strong>Garita San Ysidro</strong>: <strong>8 – 12 min (3.4 km por Paseo de los Héroes)</strong>.
              </div>
            </div>

            <div style="display:flex;gap:10px;flex-wrap:wrap;">
              <a id="gmapsRouteBtn" href="https://www.google.com/maps/dir/San+Ysidro+Port+of+Entry/Torre+Norte+Av+Diego+Rivera+2351+Tijuana" target="_blank" rel="noopener" class="btn btn-gold">📍 Trazar Ruta en Google Maps →</a>
              <a href="https://www.google.com/maps/search/?api=1&query=Torre+Norte+Av+Diego+Rivera+2351+Zona+Urbana+Rio+Tijuana" target="_blank" rel="noopener" class="btn btn-outline">Ver Ficha en Google Maps</a>
              <a href="tel:+526632061157" class="btn btn-outline">📞 Llamar +52 663 206 1157</a>
            </div>
          </div>
        </div>
      </div>

      <!-- Formulario Inteligente de Reserva -->
      <form class="card" style="padding:36px;" onsubmit="submitContactBooking(event)">
        <span class="eyebrow">✦ Confirmación Inmediata</span>
        <h2 style="font-size:2.2rem;margin-bottom:8px;">Agenda Tu Cita o Valoración</h2>
        <p style="color:var(--text-muted);font-size:0.92rem;margin-bottom:22px;">
          Completa tus datos y el procedimiento que te interesa para enviarte directo con recepción por WhatsApp con toda tu solicitud prellenada.
        </p>

        <div style="margin-bottom:16px;">
          <label style="display:block;font-size:0.8rem;font-weight:700;text-transform:uppercase;margin-bottom:6px;">Nombre Completo</label>
          <input type="text" id="cName" required placeholder="Ej. Mariana López" style="width:100%;padding:13px 16px;border-radius:12px;border:1.5px solid #e0d3d0;font-family:inherit;font-size:0.95rem;" />
        </div>

        <div style="margin-bottom:16px;">
          <label style="display:block;font-size:0.8rem;font-weight:700;text-transform:uppercase;margin-bottom:6px;">Teléfono / WhatsApp</label>
          <input type="tel" id="cPhone" required placeholder="Ej. 664 123 4567" style="width:100%;padding:13px 16px;border-radius:12px;border:1.5px solid #e0d3d0;font-family:inherit;font-size:0.95rem;" />
        </div>

        <div style="margin-bottom:16px;">
          <label style="display:block;font-size:0.8rem;font-weight:700;text-transform:uppercase;margin-bottom:6px;">Especialidad o Tratamiento</label>
          <select id="cTreatment" style="width:100%;padding:13px 16px;border-radius:12px;border:1.5px solid #e0d3d0;font-family:inherit;font-size:0.95rem;">
            <option value="Valoración General de Medicina Estética">Valoración General de Medicina Estética</option>
            <option value="Aumento y Diseño de Labios (Ácido Hialurónico)">Aumento y Diseño de Labios (Ácido Hialurónico)</option>
            <option value="Rinomodelación sin Cirugía">Rinomodelación sin Cirugía</option>
            <option value="Toxina Botulínica (Botox / Baby Botox)">Toxina Botulínica (Botox / Baby Botox)</option>
            <option value="Bruxismo / Sonrisa Gingival / Sudoración Excesiva">Bruxismo / Sonrisa Gingival / Sudoración Excesiva</option>
            <option value="Armonización Facial / Contorno Mandibular / Mentón / Pómulos">Armonización Facial / Contorno Mandibular / Mentón / Pómulos</option>
            <option value="ADN de Salmón (PDRN) / Skinbooster / Ojeras">ADN de Salmón (PDRN) / Skinbooster / Ojeras</option>
            <option value="Hilos Tensores PDO / Bioestimulación de Colágeno">Hilos Tensores PDO / Bioestimulación de Colágeno</option>
            <option value="Aparatología: Ultraformer HIFU / Láser CO2 / Picoláser / Endoláser / Cámara Hiperbárica / Soprano">Aparatología: Ultraformer HIFU / Láser CO2 / Picoláser / Endoláser / Cámara Hiperbárica / Soprano</option>
            <option value="Control de Acné / Despigmentante de Melasma / Enzimas">Control de Acné / Despigmentante de Melasma / Enzimas</option>
            <option value="Relleno de Glúteos / Control de Peso (Tirzepatida) / Várices">Relleno de Glúteos / Control de Peso (Tirzepatida) / Várices</option>
            <option value="Sueroterapia Intravenosa (NAD+, Glutatión, Power Boost, Vitamina C)">Sueroterapia Intravenosa (NAD+, Glutatión, Power Boost, Vitamina C)</option>
            <option value="Cosmetología: Limpieza Facial / Masajes">Cosmetología: Limpieza Facial / Masajes</option>
          </select>
        </div>

        <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:16px;">
          <div>
            <label style="display:block;font-size:0.8rem;font-weight:700;text-transform:uppercase;margin-bottom:6px;">Día Preferido</label>
            <select id="cDay" style="width:100%;padding:13px 16px;border-radius:12px;border:1.5px solid #e0d3d0;font-family:inherit;font-size:0.95rem;">
              <option value="Lo antes posible">Lo antes posible</option>
              <option value="Entre semana (Lunes a Viernes)">Entre semana (Lun - Vie)</option>
              <option value="Sábado">Sábado</option>
            </select>
          </div>
          <div>
            <label style="display:block;font-size:0.8rem;font-weight:700;text-transform:uppercase;margin-bottom:6px;">Horario</label>
            <select id="cTime" style="width:100%;padding:13px 16px;border-radius:12px;border:1.5px solid #e0d3d0;font-family:inherit;font-size:0.95rem;">
              <option value="Mañana (9:00 AM - 1:00 PM)">Mañana (9:00 AM - 1:00 PM)</option>
              <option value="Tarde (1:00 PM - 7:00 PM Lun-Vie / 6:00 PM Sáb)">Tarde (1:00 PM - 7:00 PM Lun-Vie / 6:00 PM Sáb)</option>
            </select>
          </div>
        </div>

        <div style="margin-bottom:20px;">
          <label style="display:block;font-size:0.8rem;font-weight:700;text-transform:uppercase;margin-bottom:6px;">Comentarios o Dudas (Opcional)</label>
          <textarea id="cNotes" rows="3" placeholder="Cuéntanos qué resultado te gustaría lograr..." style="width:100%;padding:13px 16px;border-radius:12px;border:1.5px solid #e0d3d0;font-family:inherit;font-size:0.95rem;"></textarea>
        </div>

        <button type="submit" class="btn btn-primary" style="width:100%;padding:16px;font-size:1rem;">
          Enviar Solicitud de Cita por WhatsApp →
        </button>
      </form>
    </div>
  </section>

  <script>
    function setRouteInfo(origin, eta, url) {
      document.getElementById('routeResultBox').innerHTML = `Ruta desde <strong>${origin}</strong>: <strong>${eta}</strong>.`;
      document.getElementById('gmapsRouteBtn').href = url;
    }
    function submitContactBooking(e) {
      e.preventDefault();
      const name = document.getElementById('cName').value.trim();
      const phone = document.getElementById('cPhone').value.trim();
      const treat = document.getElementById('cTreatment').value;
      const day = document.getElementById('cDay').value;
      const time = document.getElementById('cTime').value;
      const notes = document.getElementById('cNotes').value.trim();
      let msg = `Hola Nara Med Spa ✨, soy *${name}* (Tel: ${phone}).\\n\\nQuiero agendar una cita en Torre Norte Zona Río:\\n• *Tratamiento:* ${treat}\\n• *Día:* ${day}\\n• *Horario:* ${time}`;
      if (notes) msg += `\\n• *Comentarios:* ${notes}`;
      window.open(`https://api.whatsapp.com/send?phone=526632061157&text=${encodeURIComponent(msg)}`, '_blank');
    }
  </script>
"""

write_page(
    "contacto.html",
    "Ubicación en Zona Río Tijuana, Mapa Interactivo y Contacto | Torre Norte Piso 1, Consultorio 101 — Nara Med Spa",
    "Mapa interactivo y rutas a Nara Med Spa Tijuana: Torre Norte, Av. Diego Rivera 2351, Piso 1, Consultorio 101, Zona Urbana Río. Teléfono y WhatsApp +52 663 206 1157.",
    "contacto",
    CONTACTO_BODY,
)

SUERO_BODY = """
  <section class="page-hero">
    <div class="container" style="display:grid;grid-template-columns:1.05fr 0.95fr;gap:42px;align-items:center;">
      <div>
        <div class="breadcrumb"><a href="index.html">Inicio</a> <span>/</span> <span>Sueroterapia Intravenosa (IV Drip Lounge)</span></div>
        <span class="eyebrow" style="background:rgba(201,164,106,0.18);color:var(--gold-light);border-color:rgba(201,164,106,0.4);">★ Servicio Destacado en Zona Río, Tijuana</span>
        <h1 style="font-size:clamp(2.4rem,4.4vw,3.9rem);line-height:1.08;margin-bottom:16px;">Sueroterapia Intravenosa para Energía, Inmunidad y Longevidad</h1>
        <p style="color:#d8cacc;font-size:1.05rem;margin-bottom:26px;">
          Nuestros sueros multivitaminados e infusiones celulares entregan nutrientes, antioxidantes y coenzimas directamente al torrente sanguíneo con una biodisponibilidad del 100%, superando cualquier suplemento oral.
        </p>
        <a href="https://api.whatsapp.com/send?phone=526632061157&text=Hola%20Nara%20Med%20Spa,%20quiero%20reservar%20una%20sesi%C3%B3n%20de%20Sueroterapia%20IV" target="_blank" rel="noopener" class="btn btn-gold">Reservar Sesión de Sueroterapia por WhatsApp →</a>
      </div>
      <div style="border-radius:26px;overflow:hidden;border:3px solid var(--border-gold);box-shadow:0 26px 65px rgba(0,0,0,0.45);">
        <img src="https://naramedspa.com/wp-content/uploads/2026/01/nurse-applying-iv-drip-patient-1-scaled.jpg" alt="Aplicación médica de Sueroterapia IV en Nara Med Spa Tijuana" style="width:100%;height:410px;object-fit:cover;display:block;" />
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <div class="eyebrow">✦ 4 Fórmulas Intravenosas Personalizadas</div>
        <h2>Catálogo Completo de Sueros Intravenosos</h2>
        <p>Cada fórmula es preparada y administrada bajo supervisión médica y de enfermería especializada en nuestras cabinas de Torre Norte, Piso 1, Zona Río.</p>
      </div>

      <div class="grid-4">
        <article class="card reveal-up" id="nad">
          <div class="card-img"><img src="https://naramedspa.com/wp-content/uploads/2026/01/Sueroterapia-tijuana-Nara.jpg" alt="Suero NAD+ en Tijuana Nara Med Spa" /><span class="card-badge">Longevidad y Cerebro</span></div>
          <div class="card-body">
            <h3>1. Sueroterapia NAD+</h3>
            <p>Coenzima esencial que impulsa la energía mitocondrial, mejora la claridad mental y función cognitiva, reduce la inflamación sistémica y favorece la reparación celular y del ADN.</p>
            <a href="https://api.whatsapp.com/send?phone=526632061157&text=Hola,%20quiero%20agendar%20Sueroterapia%20NAD+" target="_blank" rel="noopener" class="btn btn-primary">Agendar Suero NAD+ →</a>
          </div>
        </article>

        <article class="card reveal-up" id="glutation">
          <div class="card-img"><img src="https://naramedspa.com/wp-content/uploads/2026/01/closeup-iv-drip-chamber-scaled.jpg" alt="Suero Glutatión en Tijuana" /><span class="card-badge">Detox y Piel Luminosa</span></div>
          <div class="card-body">
            <h3>2. Sueroterapia Glutatión</h3>
            <p>El antioxidante maestro del organismo: favorece la desintoxicación profunda del hígado, neutraliza radicales libres y contribuye al rejuvenecimiento y aclarado uniforme de la piel.</p>
            <a href="https://api.whatsapp.com/send?phone=526632061157&text=Hola,%20quiero%20agendar%20Sueroterapia%20Glutati%C3%B3n" target="_blank" rel="noopener" class="btn btn-primary">Agendar Suero Glutatión →</a>
          </div>
        </article>

        <article class="card reveal-up" id="power-boost">
          <div class="card-img"><img src="https://naramedspa.com/wp-content/uploads/2026/01/girl-doing-exercise-park-scaled.jpg" alt="Suero Power Boost Energía Tijuana" /><span class="card-badge">Energía y Rendimiento</span></div>
          <div class="card-body">
            <h3>3. Sueroterapia Power Boost</h3>
            <p>Multivitamínico energético que impulsa tu rendimiento deportivo y laboral, favorece la regeneración neuronal y ayuda a aliviar síntomas de alergias estacionales.</p>
            <a href="https://api.whatsapp.com/send?phone=526632061157&text=Hola,%20quiero%20agendar%20Sueroterapia%20Power%20Boost" target="_blank" rel="noopener" class="btn btn-primary">Agendar Power Boost →</a>
          </div>
        </article>

        <article class="card reveal-up" id="vitamina-c">
          <div class="card-img"><img src="https://naramedspa.com/wp-content/uploads/2026/01/Sueroterapia-tijuana-1.jpg" alt="Megadosis Vitamina C Intravenosa en Tijuana Nara Med Spa" /><span class="card-badge">Inmunidad y Colágeno</span></div>
          <div class="card-body">
            <h3>4. Megadosis Vitamina C</h3>
            <p>Infusión antioxidante de alta concentración que fortalece el sistema inmunológico, estimula la síntesis natural de colágeno, combate el estrés oxidativo y aporta luminosidad a la piel.</p>
            <a href="https://api.whatsapp.com/send?phone=526632061157&text=Hola,%20quiero%20agendar%20Megadosis%20Vitamina%20C" target="_blank" rel="noopener" class="btn btn-primary">Agendar Vitamina C →</a>
          </div>
        </article>
      </div>
    </div>
  </section>
"""

CONOCENOS_BODY = """
  <section class="page-hero">
    <div class="container" style="display:grid;grid-template-columns:1.05fr 0.95fr;gap:40px;align-items:center;">
      <div>
        <div class="breadcrumb"><a href="index.html">Inicio</a> <span>/</span> <span>Quiénes Somos</span></div>
        <span class="eyebrow" style="background:rgba(201,164,106,0.18);color:var(--gold-light);border-color:rgba(201,164,106,0.4);">✦ Nuestra Historia y Filosofía en Zona Río</span>
        <h1 style="font-size:clamp(2.4rem,4.2vw,3.7rem);line-height:1.08;margin-bottom:16px;">Calidez Humana, Ética Médica y Resultados Naturales</h1>
        <p style="color:#d8cacc;font-size:1.03rem;margin-bottom:18px;">
          Nacimos en 2022 en Zona Río, Tijuana, como un spa médico con productos avalados por la Secretaría de Salud (COFEPRIS) y especialistas certificadas. En 2024 integramos el área de cosmetología clínica para complementar y potenciar los resultados de la medicina estética.
        </p>
        <p class="script" style="color:var(--gold-light);font-size:2.3rem;">
          “Nara Medical Spa se encarga de brindarte un servicio con calidez, calidad y, sobre todo, un excelente precio.”
        </p>
      </div>
      <div class="conocenos-hero-photo">
        <img src="assets/img/recepcion-consultorio-101.webp" alt="Recepción Principal de Nara Med Spa en Consultorio 101, Zona Río Tijuana" />
      </div>
    </div>
  </section>

  <section class="section" id="equipo">
    <div class="container">
      <div class="section-head">
        <div class="eyebrow">✦ Especialistas con Cédula Profesional</div>
        <h2>Conoce al Equipo de Nara Med Spa</h2>
        <p>Profesionales apasionadas por la restauración estética, la salud de la piel y el trato cálido en cada visita.</p>
      </div>

      <div class="grid-3">
        <article class="card reveal-up">
          <div class="card-img portrait-team">
            <img src="assets/img/equipo-dra-stephanie.webp" alt="Dra. Stephanie Flores Médico Estético" />
          </div>
          <div class="card-body">
            <span style="font-size:0.74rem;font-weight:800;color:var(--rose-deep);text-transform:uppercase;">Médico Estético · CÉD. PROF. 11777648</span>
            <h3>Dra. Stephanie Flores</h3>
            <p>Médico General con Maestría en Medicina Estética y Regenerativa y más de 5 años de experiencia restaurando la belleza y salud con trato cálido y humano.</p>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img portrait-team">
            <img src="assets/img/equipo-sherline-gonzalez.webp" alt="Sherline González Cosmetóloga Cosmiatra en Nara Med Spa" />
          </div>
          <div class="card-body">
            <span style="font-size:0.74rem;font-weight:800;color:var(--rose-deep);text-transform:uppercase;">Cosmetóloga Cosmiatra</span>
            <h3>Sherline González</h3>
            <p>Soy Cosmetóloga Cosmiatra, apasionada por la estética, el cuidado de la piel y el bienestar integral. Me distingo por mi compromiso, profesionalismo y atención al detalle. Cuento con conocimientos en tratamientos faciales, corporales y aparatología estética, enfocados en mejorar la salud y apariencia de la piel mediante protocolos personalizados. Mi objetivo es brindar una atención ética, segura y de calidad, destacando la belleza natural de cada paciente y ofreciendo resultados que reflejen confianza, bienestar y armonía.</p>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img portrait-team">
            <img src="assets/img/equipo-sherlyn-carballo.webp" alt="Sherlyn Carballo Especialista en Masoterapia y Estética Corporal en Nara Med Spa" />
          </div>
          <div class="card-body">
            <span style="font-size:0.74rem;font-weight:800;color:var(--rose-deep);text-transform:uppercase;">Especialista en Masoterapia y Estética Corporal</span>
            <h3>Sherlyn Carballo</h3>
            <p>Experta en técnicas de masaje terapéutico, relajante y estético, enfocada en el bienestar integral del cuerpo. Brindando tratamientos personalizados que ayudan a liberar tensiones musculares, favorecer la relajación, estimular la circulación y mejorar la sensación de bienestar, combinando técnicas manuales y aparatología estética para ofrecer una experiencia de cuidado y armonía.</p>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img portrait-team">
            <img src="assets/img/equipo-karen-rangel.webp" alt="Karen Rangel Enfermera Cuidados Clínicos y Sueroterapia IV en Nara Med Spa" />
          </div>
          <div class="card-body">
            <span style="font-size:0.74rem;font-weight:800;color:var(--rose-deep);text-transform:uppercase;">Enfermera · Cuidados Clínicos y Sueroterapia IV</span>
            <h3>Karen Rangel</h3>
            <p>Enfermera especialista en cuidados clínicos y sueroterapia intravenosa. Atención médica personalizada, procedimientos estéticos y de salud, brindando calidez, seguridad y bienestar integral.</p>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img portrait-team">
            <img src="assets/img/equipo-monica-casillas.webp" alt="Lic. Mónica Casillas Asesora" />
          </div>
          <div class="card-body">
            <span style="font-size:0.74rem;font-weight:800;color:var(--rose-deep);text-transform:uppercase;">Asesora Clínica</span>
            <h3>Lic. Mónica Casillas</h3>
            <p>Brinda asesoría personalizada considerando a cada paciente como una obra de arte para expresar su verdadera esencia mediante tratamientos seguros.</p>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img portrait-team">
            <img src="assets/img/equipo-sara-aguirre.webp" alt="Sara Aguirre Recepcionista" />
          </div>
          <div class="card-body">
            <span style="font-size:0.74rem;font-weight:800;color:var(--rose-deep);text-transform:uppercase;">Recepción y Atención al Paciente</span>
            <h3>Sara Aguirre</h3>
            <p>Con más de 6 años de experiencia en el rubro médico estético, garantiza que desde tu llegada vivas una experiencia amable, puntual y cálida.</p>
          </div>
        </article>
      </div>
    </div>
  </section>

  <!-- RECORRIDO FOTOGRÁFICO COMPLETO POR LAS INSTALACIONES -->
  <section class="section" id="instalaciones" style="background: var(--bg-blush);">
    <div class="container">
      <div class="section-head">
        <div class="eyebrow">✦ Torre Norte · Av. Diego Rivera 2351, Piso 1, Consultorio 101</div>
        <h2>Nuestras Instalaciones en Zona Río, Tijuana</h2>
        <p>Espacios clínicos diseñados para brindarte privacidad, higiene hospitalaria y relajación total.</p>
      </div>

      <article class="card reveal-up facility-featured-card">
        <div class="card-img portrait-facility-featured">
          <img src="assets/img/recepcion-consultorio-101.webp" alt="Recepción Principal Consultorio 101 Nara Med Spa" />
        </div>
        <div class="card-body" style="padding:32px;justify-content:center;">
          <span class="eyebrow" style="width:fit-content;">✦ Torre Norte · Piso 1, Consultorio 101</span>
          <h3 style="font-size:2rem;margin-bottom:12px;">Recepción Principal · Consultorio 101</h3>
          <p style="font-size:0.96rem;margin-bottom:14px;flex:0;">
            Te recibimos en nuestra nueva ubicación con acceso directo y cómodo en <strong>Piso 1, Consultorio 101</strong> de Torre Norte, Zona Urbana Río. Un ambiente cálido, moderno y armonioso pensado para que desde el primer instante te sientas en total confianza.
          </p>
          <p style="font-size:0.88rem;color:var(--rose-deep);font-weight:600;margin-bottom:20px;flex:0;">
            🕘 Lunes a Viernes: 9:00 A.M. – 7:00 P.M. · Sábados: 9:00 A.M. – 6:00 P.M.
          </p>
          <div>
            <a href="https://api.whatsapp.com/send?phone=526632061157&text=Hola%20Nara%20Med%20Spa,%20quiero%20agendar%20una%20visita%20al%20Consultorio%20101" target="_blank" rel="noopener" class="btn btn-gold">Agendar Visita por WhatsApp →</a>
          </div>
        </div>
      </article>

      <div class="grid-3">
        <div class="card reveal-up"><div class="card-img portrait-facility"><img src="assets/img/cabina-medicina-estetica.webp" alt="Cabina de Medicina Estética y Láser Nara Med Spa" /></div><div class="card-body" style="padding:14px 18px;"><strong>Cabina de Medicina Estética y Láser</strong></div></div>
        <div class="card reveal-up"><div class="card-img portrait-facility"><img src="assets/img/consultorio-valoracion.webp" alt="Consultorio de Valoración Médica Dra. Stephanie Flores" /></div><div class="card-body" style="padding:14px 18px;"><strong>Consultorio de Valoración Médica</strong></div></div>
        <div class="card reveal-up"><div class="card-img portrait-facility"><img src="assets/img/cabina-cosmetologia.webp" alt="Cabina de Cosmetología y Faciales Nara Med Spa" /></div><div class="card-body" style="padding:14px 18px;"><strong>Cabina de Cosmetología y Faciales</strong></div></div>
        <div class="card reveal-up"><div class="card-img portrait-facility"><img src="assets/img/area-sueroterapia.webp" alt="Área de Sueroterapia IV Nara Med Spa" /></div><div class="card-body" style="padding:14px 18px;"><strong>Área de Sueroterapia IV</strong></div></div>
        <div class="card reveal-up"><div class="card-img portrait-facility"><img src="assets/img/sala-espera-confort.webp" alt="Sala de Espera y Confort Nara Med Spa" /></div><div class="card-body" style="padding:14px 18px;"><strong>Sala de Espera y Confort</strong></div></div>
        <div class="card reveal-up"><div class="card-img portrait-facility"><img src="assets/img/cabina-masajes.webp" alt="Cabina de Masajes y Estética Corporal Nara Med Spa" /></div><div class="card-body" style="padding:14px 18px;"><strong>Cabina de Masajes y Estética Corporal</strong></div></div>
      </div>
    </div>
  </section>
"""

BLOG_BODY = """
  <section class="page-hero">
    <div class="container">
      <div class="breadcrumb"><a href="index.html">Inicio</a> <span>/</span> <span>Blog de Medicina Estética</span></div>
      <span class="eyebrow" style="background:rgba(201,164,106,0.18);color:var(--gold-light);border-color:rgba(201,164,106,0.4);">✦ Guías Médicas y Cuidado de la Piel</span>
      <h1 style="font-size:clamp(2.4rem,4.3vw,3.8rem);margin-bottom:14px;">Blog de Medicina Estética y Regenerativa</h1>
      <p style="color:#d8cacc;max-width:760px;font-size:1.05rem;">
        Artículos informativos redactados por las especialistas de Nara Med Spa en Tijuana para ayudarte a tomar decisiones seguras e informadas sobre tus tratamientos.
      </p>
    </div>
  </section>

  <section class="section">
    <div class="container" style="display:grid;gap:42px;">
      <!-- Artículo 1: PDRN -->
      <article class="card reveal-up" id="articulo-pdrn" style="display:grid;grid-template-columns:0.85fr 1.15fr;align-items:stretch;">
        <div class="card-img" style="height:100%;min-height:320px;">
          <img src="https://naramedspa.com/wp-content/uploads/2025/06/Diseno-sin-titulo-24-1024x1024.png" alt="PDRN de salmón en Nara Med Spa Tijuana" />
          <span class="card-badge">Medicina Regenerativa</span>
        </div>
        <div class="card-body" style="padding:34px;">
          <span style="color:var(--rose-deep);font-size:0.8rem;font-weight:800;text-transform:uppercase;">Por Dra. Stephanie Flores · Lectura de 4 min</span>
          <h2 style="font-size:2.2rem;margin:6px 0 14px;">PDRN de Salmón: La Fórmula Estrella de Bio-Regeneración Facial</h2>
          <p>El <strong>PDRN (Polidesoxirribonucleótido)</strong> es una sustancia derivada del ADN del salmón purificado que posee un altísimo poder regenerativo y antiinflamatorio. Utilizado durante años en medicina regenerativa y cicatrización tisular, hoy es uno de los tratamientos más solicitados en estética facial y periocular.</p>
          <p><strong>Beneficios clínicos comprobados:</strong> Estimula los fibroblastos para producir colágeno y elastina propios, mejora la densidad de la piel fina (especialmente en contorno de ojos), aporta luminosidad tipo <em>glass skin</em>, cierra poros y acelera la reparación de marcas de acné.</p>
          <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:14px;">
            <a href="servicio-pdrn-rejuvenecimiento.html" class="btn btn-primary">Ver Tratamiento de ADN de Salmón →</a>
            <button class="btn btn-outline" onclick="openAlbumModal('ojeras', 3)">Ver Fotos Antes y Después</button>
          </div>
        </div>
      </article>

      <!-- Artículo 2: Relleno de Labios -->
      <article class="card reveal-up" id="articulo-labios" style="display:grid;grid-template-columns:0.85fr 1.15fr;align-items:stretch;">
        <div class="card-img" style="height:100%;min-height:320px;">
          <img src="https://naramedspa.com/wp-content/uploads/2024/09/resultado-horizontal-1024x1024.png" alt="Guía sobre relleno de labios con ácido hialurónico" />
          <span class="card-badge">Ácido Hialurónico</span>
        </div>
        <div class="card-body" style="padding:34px;">
          <span style="color:var(--rose-deep);font-size:0.8rem;font-weight:800;text-transform:uppercase;">Por Dra. Stephanie Flores · Lectura de 5 min</span>
          <h2 style="font-size:2.2rem;margin:6px 0 14px;">Todo lo que Debes Saber sobre el Relleno de Labios con Ácido Hialurónico</h2>
          <p>El relleno de labios con ácido hialurónico se ha convertido en uno de los procedimientos estéticos más populares gracias a su capacidad para <strong>definir el contorno, hidratar a profundidad, corregir asimetrías y aumentar el volumen</strong> de forma segura, biocompatible y reversible.</p>
          <p><strong>¿Labios sutiles o Labios Rusos?</strong> En Nara Med Spa adaptamos la técnica a tu anatomía facial: podemos realizar desde una hidratación y perfilado casi imperceptible hasta una proyección vertical con técnica rusa.</p>
          <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:14px;">
            <a href="servicio-labios.html" class="btn btn-primary">Ver Página de Aumento de Labios →</a>
            <button class="btn btn-outline" onclick="openAlbumModal('labios', 0)">Ver 10 Casos Antes y Después</button>
          </div>
        </div>
      </article>

      <!-- Artículo 3: Rinomodelación -->
      <article class="card reveal-up" id="articulo-rinomodelacion" style="display:grid;grid-template-columns:0.85fr 1.15fr;align-items:stretch;">
        <div class="card-img" style="height:100%;min-height:320px;">
          <img src="https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Rino.png" alt="Rinomodelación con ácido hialurónico sin cirugía" />
          <span class="card-badge">Armonización Nasal</span>
        </div>
        <div class="card-body" style="padding:34px;">
          <span style="color:var(--rose-deep);font-size:0.8rem;font-weight:800;text-transform:uppercase;">Por Dra. Stephanie Flores · Lectura de 4 min</span>
          <h2 style="font-size:2.2rem;margin:6px 0 14px;">Rinomodelación con Ácido Hialurónico: La Alternativa sin Cirugía</h2>
          <p>Si siempre has querido mejorar el perfil de tu nariz pero no deseas pasar por el quirófano, la rinomodelación con ácido hialurónico es la solución médica no invasiva ideal. En una sesión de 30 minutos logramos disimular la giba dorsal y elevar la punta nasal con resultados inmediatos.</p>
          <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:14px;">
            <a href="servicio-rinomodelacion.html" class="btn btn-primary">Ver Página de Rinomodelación →</a>
            <button class="btn btn-outline" onclick="openAlbumModal('rinomodelacion', 0)">Ver 10 Casos Antes y Después</button>
          </div>
        </div>
      </article>

      <!-- Artículo 4: Toxina Botulínica -->
      <article class="card reveal-up" id="articulo-toxina" style="display:grid;grid-template-columns:0.85fr 1.15fr;align-items:stretch;">
        <div class="card-img" style="height:100%;min-height:320px;">
          <img src="https://naramedspa.com/wp-content/uploads/2024/09/Toxina-botulinica-resultado-1024x1024.png" alt="Guía médica sobre Toxina Botulínica Botox" />
          <span class="card-badge">Rejuvenecimiento</span>
        </div>
        <div class="card-body" style="padding:34px;">
          <span style="color:var(--rose-deep);font-size:0.8rem;font-weight:800;text-transform:uppercase;">Por Dra. Stephanie Flores · Lectura de 5 min</span>
          <h2 style="font-size:2.2rem;margin:6px 0 14px;">Todo lo que Debes Saber sobre la Toxina Botulínica (Botox)</h2>
          <p>La toxina botulínica actúa relajando temporalmente la contracción de los músculos faciales responsables de las arrugas dinámicas en frente, entrecejo y contorno de ojos. Aplicada por manos médicas expertas, conserva tu expresividad natural mientras previene que la piel se fracture.</p>
          <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:14px;">
            <a href="servicio-toxina-botulinica.html" class="btn btn-primary">Ver Página de Toxina Botulínica →</a>
            <button class="btn btn-outline" onclick="openAlbumModal('toxina', 0)">Ver 6 Casos Antes y Después</button>
          </div>
        </div>
      </article>
    </div>
  </section>
"""

# ===========================================================================
# 10. CATÁLOGO COMPLETO DE SERVICIOS (servicios.html) — 57 TRATAMIENTOS
# ===========================================================================
def build_servicios_body():
    total = len(SERVICE_CATALOG)
    cat_counts = {}
    for s in SERVICE_CATALOG:
        cat_counts[s["category"]] = cat_counts.get(s["category"], 0) + 1

    chips_html = f'<button type="button" class="catalog-chip" data-cat="todos" aria-pressed="true">Todos ({total})</button>'
    for key, label, _, _ in SERVICE_CATEGORIES:
        chips_html += f'\n          <button type="button" class="catalog-chip" data-cat="{key}" aria-pressed="false">{html_lib.escape(label)} ({cat_counts.get(key, 0)})</button>'

    groups_html = ""
    for key, label, cat_url, cat_cta in SERVICE_CATEGORIES:
        items = [s for s in SERVICE_CATALOG if s["category"] == key]
        cards_html = ""
        for s in items:
            wa_msg = quote(f"Hola Nara Med Spa, me interesa información y cotización de: {s['title']}")
            search_blob = html_lib.escape(f"{s['title']} {label} {s['badge']} {s['desc']} {s['keywords']}")
            cards_html += f"""
            <article class="catalog-card" data-cat="{key}" data-search="{search_blob}">
              <div class="catalog-card-top">
                <span class="catalog-cat-tag">{html_lib.escape(label)}</span>
                <span style="font-size:0.72rem;font-weight:700;color:var(--text-muted);">{html_lib.escape(s['badge'])}</span>
              </div>
              <h3>{html_lib.escape(s['title'])}</h3>
              <p>{html_lib.escape(s['desc'])}</p>
              <div class="catalog-card-actions">
                <a href="{html_lib.escape(s['url'])}" class="btn-link-sm">Ver Tratamiento →</a>
                <a href="https://api.whatsapp.com/send?phone=526632061157&text={wa_msg}" target="_blank" rel="noopener" class="btn-wa-sm">💬 Cotizar</a>
              </div>
            </article>"""

        groups_html += f"""
      <section class="catalog-group" id="cat-{key}" data-group-cat="{key}">
        <div class="catalog-group-head">
          <div>
            <span class="eyebrow" style="margin-bottom:4px;">✦ {len(items)} Tratamientos</span>
            <h2>{html_lib.escape(label)}</h2>
          </div>
          <a href="{html_lib.escape(cat_url)}" class="catalog-group-link">{html_lib.escape(cat_cta)}</a>
        </div>
        <div class="catalog-grid">
          {cards_html}
        </div>
      </section>"""

    return f"""
  <section class="page-hero">
    <div class="container">
      <div class="breadcrumb"><a href="index.html">Inicio</a> / Catálogo de Servicios</div>
      <div class="eyebrow" style="background:rgba(201,164,106,0.18);color:var(--gold-light);border-color:rgba(201,164,106,0.45);">✦ {total} Tratamientos Vigentes · Zona Río, Tijuana</div>
      <h1 style="max-width:860px;">Catálogo Completo de Servicios y Tratamientos</h1>
      <p style="max-width:740px;">
        Explora todos nuestros procedimientos de Medicina Estética, Rellenos y Armonización, Contorno de Ojos y PDRN, Dermatología y Corporal, Aparatología Avanzada, Cosmetología Clínica y Sueroterapia IV. Busca por nombre o síntoma y filtra por categoría al instante.
      </p>

      <div class="catalog-search-bar">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
        <input type="search" id="catalogSearchInput" placeholder="Buscar tratamiento o síntoma (ej. verrugas, botox, picoláser, cavitación, suero NAD+)…" autocomplete="off" aria-label="Filtrar catálogo de servicios" />
        <button type="button" id="catalogSearchClear" class="home-search-clear" aria-label="Limpiar filtro">✕</button>
      </div>

      <div class="catalog-chips" role="group" aria-label="Filtrar por categoría">
        {chips_html}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="catalog-status-bar">
        <span id="catalogCount" aria-live="polite">Mostrando <strong>{total}</strong> de {total} tratamientos</span>
        <div style="display:flex;gap:14px;align-items:center;flex-wrap:wrap;">
          <button type="button" id="catalogResetBtn" style="background:none;border:none;color:var(--rose-deep);font-family:inherit;font-size:0.84rem;font-weight:700;cursor:pointer;text-decoration:underline;">Restablecer filtros</button>
          <a href="index.html#calculadora-paquetes" class="btn btn-gold" style="padding:8px 16px;font-size:0.78rem;">Calculadora de Paquetes →</a>
        </div>
      </div>

      <div id="catalogGroupsWrap">
        {groups_html}
      </div>

      <div id="catalogEmptyState" style="display:none;" class="nara-search-empty">
        <strong style="display:block;color:#2A2220;font-size:1.05rem;margin-bottom:8px;">No encontramos tratamientos que coincidan con tu búsqueda</strong>
        <p style="margin-bottom:16px;font-size:0.9rem;">Intenta con palabras clave como <em>verrugas, botox, labios, melasma, picoláser, microdermoabrasión</em> o <em>glutatión</em>.</p>
        <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;">
          <button type="button" id="catalogEmptyReset" class="btn btn-outline" style="padding:10px 20px;font-size:0.84rem;">Ver Todos los {total} Servicios</button>
          <a href="https://api.whatsapp.com/send?phone=526632061157&text=Hola%20Nara%20Med%20Spa,%20necesito%20asesor%C3%ADa%20para%20elegir%20el%20tratamiento%20ideal" target="_blank" rel="noopener" class="btn btn-gold" style="padding:10px 20px;font-size:0.84rem;">Consultar por WhatsApp →</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section" style="background: linear-gradient(135deg, #6B4346 0%, #85565A 100%); color:#fff; padding:64px 24px;">
    <div class="container" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:24px;">
      <div style="max-width:680px;">
        <div class="eyebrow" style="background:rgba(201,164,106,0.2);color:var(--gold-light);border-color:rgba(201,164,106,0.45);">✦ Atención Personalizada en Zona Río</div>
        <h2 style="color:#fff;margin-bottom:10px;">¿No sabes cuál tratamiento es ideal para ti?</h2>
        <p style="color:#F1E4E2;">Usa nuestro Simulador Facial Interactivo, estima tu paquete en la calculadora o agenda una valoración médica en Torre Norte, Piso 1, Consultorio 101.</p>
      </div>
      <div style="display:flex;gap:12px;flex-wrap:wrap;">
        <a href="index.html#simulador-facial" class="btn btn-outline" style="color:#fff;border-color:rgba(255,255,255,0.45);background:transparent;">Abrir Simulador Facial</a>
        <a href="contacto.html#agendar" class="btn btn-gold">Agendar Valoración →</a>
      </div>
    </div>
  </section>

  <script>
    (function initCatalogFilters() {{
      const input = document.getElementById('catalogSearchInput');
      const clearBtn = document.getElementById('catalogSearchClear');
      const countEl = document.getElementById('catalogCount');
      const resetBtn = document.getElementById('catalogResetBtn');
      const emptyState = document.getElementById('catalogEmptyState');
      const emptyReset = document.getElementById('catalogEmptyReset');
      const chips = Array.from(document.querySelectorAll('.catalog-chip'));
      const cards = Array.from(document.querySelectorAll('.catalog-card'));
      const groups = Array.from(document.querySelectorAll('.catalog-group'));
      const total = cards.length;
      let activeCat = 'todos';

      const norm = (s) => (window.naraNormText ? window.naraNormText(s) : String(s || '').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g, ''));

      const preparedCards = cards.map((card) => ({{
        el: card,
        cat: card.getAttribute('data-cat') || '',
        blob: norm(card.getAttribute('data-search') || card.textContent)
      }}));

      function applyFilters() {{
        const qNorm = norm(input ? input.value : '');
        const tokens = qNorm.split(/\\s+/).filter(Boolean);
        if (clearBtn) clearBtn.classList.toggle('visible', qNorm.length > 0);

        let shown = 0;
        const groupCounts = {{}};

        preparedCards.forEach((c) => {{
          const catOk = activeCat === 'todos' || c.cat === activeCat;
          const qOk = tokens.length === 0 || tokens.every((t) => c.blob.includes(t));
          const visible = catOk && qOk;
          c.el.style.display = visible ? '' : 'none';
          if (visible) {{
            shown++;
            groupCounts[c.cat] = (groupCounts[c.cat] || 0) + 1;
          }}
        }});

        groups.forEach((g) => {{
          const gCat = g.getAttribute('data-group-cat') || '';
          g.style.display = (groupCounts[gCat] || 0) > 0 ? '' : 'none';
        }});

        if (countEl) {{
          countEl.innerHTML = 'Mostrando <strong>' + shown + '</strong> de ' + total + ' tratamientos';
        }}
        if (emptyState) emptyState.style.display = shown === 0 ? 'block' : 'none';
      }}

      chips.forEach((chip) => {{
        chip.addEventListener('click', () => {{
          activeCat = chip.getAttribute('data-cat') || 'todos';
          chips.forEach((c) => c.setAttribute('aria-pressed', c === chip ? 'true' : 'false'));
          applyFilters();
        }});
      }});

      function resetAll() {{
        activeCat = 'todos';
        if (input) input.value = '';
        chips.forEach((c) => c.setAttribute('aria-pressed', c.getAttribute('data-cat') === 'todos' ? 'true' : 'false'));
        applyFilters();
      }}

      if (input) input.addEventListener('input', applyFilters);
      if (clearBtn) clearBtn.addEventListener('click', () => {{ if (input) {{ input.value = ''; input.focus(); }} applyFilters(); }});
      if (resetBtn) resetBtn.addEventListener('click', resetAll);
      if (emptyReset) emptyReset.addEventListener('click', resetAll);

      // Soportar ?q=... y ?cat=... en URL
      const params = new URLSearchParams(window.location.search);
      const qParam = params.get('q');
      const catParam = params.get('cat');
      if (qParam && input) input.value = qParam;
      if (catParam && chips.some((c) => c.getAttribute('data-cat') === catParam)) {{
        activeCat = catParam;
        chips.forEach((c) => c.setAttribute('aria-pressed', c.getAttribute('data-cat') === activeCat ? 'true' : 'false'));
      }}
      applyFilters();
    }})();
  </script>
"""

# Regenerar también Sueroterapia, Conócenos, Blog y el nuevo Catálogo Completo de Servicios
write_page("sueroterapia.html", "Sueroterapia Intravenosa en Tijuana (NAD+, Glutatión, Power Boost, Vitamina C) | Nara Med Spa", "Sueroterapia IV en Zona Río, Tijuana: sueros intravenosos de NAD+, Glutatión, Power Boost y Megadosis de Vitamina C en Nara Med Spa.", "sueroterapia", SUERO_BODY)
write_page("conocenos.html", "Quiénes Somos | Dra. Stephanie Flores y Equipo Médico — Nara Med Spa Tijuana", "Conoce la historia de Nara Med Spa en Zona Río, Tijuana, a la Dra. Stephanie Flores (Céd. Prof. 11777648), nuestro equipo de cosmetología y nuestras instalaciones en Torre Norte.", "conocenos", CONOCENOS_BODY)
write_page("blog.html", "Blog de Medicina Estética en Tijuana | PDRN, Labios, Rinomodelación y Botox — Nara Med Spa", "Artículos y guías médicas de Nara Med Spa Tijuana sobre ADN de salmón (PDRN), relleno de labios con ácido hialurónico, rinomodelación sin cirugía y toxina botulínica.", "blog", BLOG_BODY)
write_page("servicios.html", "Catálogo Completo de Servicios y Tratamientos (57) | Nara Med Spa Tijuana", "Explora los 57 tratamientos vigentes de Nara Med Spa en Zona Río, Tijuana: toxina botulínica, rellenos, armonización, PDRN, dermatología, aparatología avanzada, cosmetología clínica y sueroterapia IV.", "servicios", build_servicios_body())

print("Actualizadas exitosamente las 15 paginas (incluyendo servicios.html) en:", OUT_DIR)
