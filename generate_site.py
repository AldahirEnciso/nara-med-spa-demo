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
    /* Modo vertical real para collages lado-a-lado (Izquierda = ANTES, Derecha = DESPUÉS, ej. Hilos PDO y Glúteos) */
    .ba-drag-viewport.is-vertical {
      aspect-ratio: 4 / 7;
      max-width: 318px;
      max-height: 556px;
      margin: 0 auto;
    }
    .ba-drag-viewport.is-vertical .ba-layer-before img {
      top: 0;
      left: 0;
      width: 210%;
      height: 100%;
      object-fit: cover;
      object-position: center;
    }
    .ba-drag-viewport.is-vertical .ba-layer-after img {
      top: 0;
      left: -110%;
      width: 210%;
      height: 100%;
      object-fit: cover;
      object-position: center;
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
    .catalog-price-row {
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 8px;
      padding: 9px 12px;
      background: linear-gradient(135deg, #fdfaf7 0%, #f6ece9 100%);
      border: 1px solid rgba(201, 164, 106, 0.35);
      border-radius: 12px;
    }
    .catalog-price-main {
      font-size: 1.02rem;
      font-weight: 800;
      color: var(--rose-deep);
      letter-spacing: -0.01em;
    }
    .catalog-price-pack {
      font-size: 0.74rem;
      font-weight: 700;
      color: #6b4346;
      background: rgba(201, 164, 106, 0.24);
      padding: 3px 9px;
      border-radius: 999px;
    }
    .subpage-price-pill {
      display: inline-flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
      margin: 4px 0 12px;
      padding: 7px 12px;
      background: #faf4f1;
      border: 1px solid rgba(201, 164, 106, 0.48);
      border-radius: 12px;
      font-size: 0.84rem;
      font-weight: 800;
      color: var(--rose-deep);
      width: fit-content;
    }
    .subpage-price-pill small {
      font-size: 0.74rem;
      font-weight: 700;
      color: #6b4346;
      background: rgba(201, 164, 106, 0.22);
      padding: 2px 8px;
      border-radius: 999px;
    }
    .nara-search-item-meta {
      display: flex;
      flex-direction: column;
      align-items: flex-end;
      gap: 4px;
      flex-shrink: 0;
    }
    .nara-search-item-price {
      font-size: 0.78rem;
      font-weight: 800;
      color: #6b4346;
      background: #f5ebe6;
      border: 1px solid rgba(201, 164, 106, 0.45);
      padding: 2px 8px;
      border-radius: 999px;
      white-space: nowrap;
    }
    .org-chart-strip {
      background: linear-gradient(135deg, #6b4346 0%, #85565a 100%);
      color: #fff;
      border-radius: 22px;
      padding: 22px 24px;
      margin-bottom: 34px;
      border: 1.5px solid rgba(201, 164, 106, 0.45);
      box-shadow: 0 16px 38px rgba(42, 34, 32, 0.12);
    }
    .org-chart-grid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 12px;
      margin-top: 14px;
    }
    .org-node {
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid rgba(230, 201, 148, 0.32);
      border-radius: 14px;
      padding: 12px 14px;
    }
    .org-node.is-director {
      background: rgba(201, 164, 106, 0.22);
      border-color: var(--gold-light);
    }
    .org-node span {
      display: block;
      font-size: 0.68rem;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--gold-light);
      margin-bottom: 2px;
    }
    .org-node strong {
      font-size: 0.92rem;
      color: #fff;
    }

    @media (max-width: 1040px) {
      .mega-grid, .ba-stage-grid, .face-simulator-grid, .calc-grid { grid-template-columns: 1fr; }
      .footer-grid, .catalog-grid { grid-template-columns: 1fr 1fr; }
      .org-chart-grid { grid-template-columns: 1fr 1fr; }
      .conocenos-hero-photo { margin: 0 auto; }
    }
    @media (max-width: 760px) {
      .mega-grid, .footer-grid, .catalog-grid, .org-chart-grid { grid-template-columns: 1fr; }
      .ba-drag-viewport.is-vertical { max-width: 300px; max-height: 525px; }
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

SIDE_BY_SIDE_BA_TOKENS = (
    "Hilos-PDO.png",
    "Hilos-PDO2.png",
    "HIFU1.png",
    "RellenoGluteos2-1.png",
    "RellenoGluteosss.png",
)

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
    default_idx_map = {k: idx for k, idx, _ in pills_cfg}
    init_idx = default_idx_map.get(default_album, 0)
    init_url = ALBUMS[default_album]["photos"][init_idx][0]
    is_vertical = any(tok in init_url for tok in SIDE_BY_SIDE_BA_TOKENS)
    viewport_cls = "ba-drag-viewport is-vertical" if is_vertical else "ba-drag-viewport"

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
        <div class="{viewport_cls}" id="baDragViewport">
          <!-- Imagen Resultado Final / Zoom Comparativo -->
          <div class="ba-layer-after">
            <img id="baSliderImgAfter" src="{init_url}" alt="Después del tratamiento en Nara Med Spa" />
          </div>
          <!-- Capa Deslizable Interactiva (ANTES REAL) -->
          <div class="ba-layer-before" id="baLayerBefore">
            <img id="baSliderImgBefore" src="{init_url}" alt="Antes del tratamiento en Nara Med Spa" />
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
          <button type="button" class="btn btn-gold" id="baOpenFullAlbumBtn" onclick="openAlbumModal('{default_album}', {init_idx})">Abrir las {photo_count} Fotos de Este Álbum →</button>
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
          <li><a href="servicios.html" style="color:var(--gold-light);font-weight:700;">Ver Todos los Servicios y Precios (82) →</a></li>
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
      <a href="servicios.html">Ver Catálogo y Lista de Precios (82) →</a>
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

    const SIDE_BY_SIDE_BA_TOKENS = [
      "Hilos-PDO.png",
      "Hilos-PDO2.png",
      "HIFU1.png",
      "RellenoGluteos2-1.png",
      "RellenoGluteosss.png"
    ];

    function loadSliderCase(albumKey, photoIdx, btnEl) {{
      const album = NARA_ALBUMS[albumKey];
      if (!album) return;
      const photo = album.photos[photoIdx] || album.photos[0];
      const viewport = document.getElementById('baDragViewport');
      const imgAfter = document.getElementById('baSliderImgAfter');
      const imgBefore = document.getElementById('baSliderImgBefore');
      if (viewport) {{
        const isVertical = SIDE_BY_SIDE_BA_TOKENS.some(tok => (photo.url || '').includes(tok));
        viewport.classList.toggle('is-vertical', isVertical);
      }}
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
# CATÁLOGO MAESTRO Y LISTA OFICIAL DE PRECIOS (82 CONCEPTOS) + ÍNDICE GLOBAL
# ===========================================================================
SERVICE_CATEGORIES = [
    ("rejuvenecimiento", "Medicina Estética · Rejuvenecimiento", "servicio-toxina-botulinica.html", "Ver Rejuvenecimiento y Toxina →"),
    ("rellenos", "Rellenos Faciales (Ácido Hialurónico)", "servicio-armonizacion-facial.html", "Ver Armonización y Rellenos →"),
    ("ojos-pdrn", "Contorno de Ojos", "servicio-pdrn-rejuvenecimiento.html", "Ver Contorno de Ojos y PDRN →"),
    ("dermatologia", "Dérmicos y Corporales Médicos", "servicio-piel-corporal.html", "Ver Dermatología y Corporal →"),
    ("aparatologia", "Aparatología y Depilación Láser", "servicio-aparatologia.html", "Ver Aparatología Avanzada →"),
    ("cosmetologia", "Cosmetología Clínica", "servicio-cosmetologia.html", "Ver Cosmetología Clínica →"),
    ("sueroterapia", "Sueroterapia IV", "sueroterapia.html", "Ver Lounge de Sueros IV →"),
    ("paquetes", "Paquetes Especiales", "index.html#calculadora-paquetes", "Ir a Calculadora de Paquetes →"),
]

CAT_LABEL_MAP = {k: label for k, label, _, _ in SERVICE_CATEGORIES}

SERVICE_CATALOG = [
    # --- Medicina Estética · Rejuvenecimiento (8) ---
    {"title": "Toxina botulínica (Otesaly)", "category": "rejuvenecimiento", "url": "servicio-toxina-botulinica.html#lineas", "badge": "Rejuvenecimiento", "price": "$3,200 MXN", "desc": "Relaja selectivamente músculos faciales para suavizar líneas de expresión (frente, entrecejo y patas de gallo) con resultado natural; también útil en Baby Botox, bruxismo, sonrisa gingival e hiperhidrosis.", "keywords": "botox toxina botulinica otesaly arrugas frente entrecejo patas de gallo baby botox bruxismo masetero sonrisa gingival hiperhidrosis sudoracion rejuvenecimiento"},
    {"title": "Tensado facial con 4 hilos PDO", "category": "rejuvenecimiento", "url": "servicio-pdrn-rejuvenecimiento.html#hilos-pdo", "badge": "Lifting sin Cirugía", "price": "$5,800 MXN", "desc": "Hilos espiculados reabsorbibles que reposicionan tejidos y redefinen el óvalo facial para lograr un efecto lifting inmediato sin quirófano.", "keywords": "hilos tensores pdo 4 hilos espiculados lifting facial sin cirugia flacidez jowls mejillas tensado"},
    {"title": "Revitalizante facial con 5 hilos lisos", "category": "rejuvenecimiento", "url": "servicio-pdrn-rejuvenecimiento.html#hilos-lisos", "badge": "Redensificación", "price": "$1,900 MXN", "desc": "Red de 5 hilos monofilamento PDO que estimula la síntesis progresiva de colágeno propio, mejorando firmeza y textura sin aportar volumen extra.", "keywords": "hilos lisos pdo 5 hilos monofilamento revitalizante colageno flacidez firmeza textura"},
    {"title": "Bioestimulador de colágeno (Plejuv)", "category": "rejuvenecimiento", "url": "servicio-pdrn-rejuvenecimiento.html#colageno", "badge": "Bioestimulación", "price": "$5,900 MXN", "desc": "Bioestimulador médico de colágeno para combatir la flacidez facial, restaurar densidad dérmica y devolver elasticidad natural a la piel.", "keywords": "bioestimulador colageno plejuv flacidez firmeza elasticidad rejuvenecimiento facial"},
    {"title": "Bioestimulador de colágeno (Volassom)", "category": "rejuvenecimiento", "url": "servicio-pdrn-rejuvenecimiento.html#colageno", "badge": "Bioestimulación", "price": "$5,600 MXN", "desc": "Protocolo bioestimulador de colágeno Volassom orientado a mejorar la firmeza, estructura y soporte cutáneo de manera progresiva y natural.", "keywords": "bioestimulador colageno volassom hidroxiapatita flacidez firmeza soporte facial"},
    {"title": "Bioestimulación de colágeno + hidratación (JuveLook)", "category": "rejuvenecimiento", "url": "servicio-pdrn-rejuvenecimiento.html#colageno", "badge": "Colágeno + Glow", "price": "$6,700 MXN", "desc": "Combina bioestimulación de colágeno de larga duración con ácido hialurónico para mejorar textura, poros, luminosidad y firmeza profunda.", "keywords": "juvelook bioestimulacion colageno hidratacion acido polilactico firmeza textura poros glow"},
    {"title": "ADN de salmón facial + hidratación profunda (Pure Pro)", "category": "rejuvenecimiento", "url": "servicio-pdrn-rejuvenecimiento.html#pdrn", "badge": "Regenerativo", "price": "$4,900 MXN", "desc": "Polinucleótidos de ADN de salmón (PDRN) con hidratación profunda Pure Pro que regeneran la piel a nivel celular y devuelven luminosidad.", "keywords": "adn de salmon facial pdrn pure pro hidratacion profunda polinucleotidos regeneracion luminosidad glass skin"},
    {"title": "Skin Booster (AIOR 50)", "category": "rejuvenecimiento", "url": "servicio-pdrn-rejuvenecimiento.html#colageno", "badge": "Hidratación Dérmica", "price": "$2,800 MXN", "desc": "Microhidratación profunda con Skin Booster AIOR 50 que nutre la dermis, suaviza líneas finas y revitaliza pieles opacas o deshidratadas.", "keywords": "skin booster skinbooster aior 50 hidratacion profunda luminosidad piel seca lineas finas"},

    # --- Rellenos Faciales (Ácido Hialurónico) e.p.t.q. (5) ---
    {"title": "Aumento de labios (1 jeringa · AH e.p.t.q.)", "category": "rellenos", "url": "servicio-labios.html#perfilado", "badge": "Ácido Hialurónico", "price": "$4,200 MXN", "desc": "Perfilado, hidratación o proyección labial (incluida técnica Labios Rusos / Russian Lips) con 1 jeringa de ácido hialurónico e.p.t.q. avalado por COFEPRIS.", "keywords": "labios aumento labios perfilado hidratacion labios rusos russian lips boca acido hialuronico eptq relleno labios 1 jeringa"},
    {"title": "Rinomodelación (1 jeringa · AH e.p.t.q.)", "category": "rellenos", "url": "servicio-rinomodelacion.html#dorso", "badge": "Sin Cirugía", "price": "$4,200 MXN", "desc": "Rectifica el dorso nasal, suaviza giba y eleva la punta en 30 minutos con 1 jeringa de ácido hialurónico estructural sin cirugía ni incapacidad.", "keywords": "rinomodelacion nariz sin cirugia giba caballete dorso punta nasal perfiloplastia rino acido hialuronico eptq 1 jeringa"},
    {"title": "Contorno mandibular (2 jeringas · AH e.p.t.q.)", "category": "rellenos", "url": "servicio-armonizacion-facial.html#mandibula", "badge": "Marcaje Facial", "price": "$8,400 MXN", "desc": "Define el borde y ángulo mandibular con 2 jeringas de ácido hialurónico estructural para estilizar el rostro y disimular la papada.", "keywords": "contorno mandibular marcaje mandibular mandibula jawline papada angulo gonial acido hialuronico 2 jeringas armonizacion"},
    {"title": "Relleno de pómulos (1 jeringa · AH e.p.t.q.)", "category": "rellenos", "url": "servicio-armonizacion-facial.html#pomulos", "badge": "Tercio Medio", "price": "$4,200 MXN", "desc": "Restaura el soporte del tercio medio y suaviza surcos nasogenianos logrando un efecto lifting sutil y armónico con 1 jeringa de AH.", "keywords": "relleno pomulos mejillas tercio medio lifting surcos nasogenianos acido hialuronico eptq 1 jeringa armonizacion"},
    {"title": "Relleno de mentón (1 jeringa · AH e.p.t.q.)", "category": "rellenos", "url": "servicio-armonizacion-facial.html#menton", "badge": "Tercio Inferior", "price": "$4,200 MXN", "desc": "Proyecta el mentón retraído y equilibra el perfil facial del tercio inferior de forma inmediata y natural con 1 jeringa de AH.", "keywords": "relleno menton barbilla proyeccion menton retraido perfil papada acido hialuronico eptq 1 jeringa armonizacion"},

    # --- Contorno de Ojos (3) ---
    {"title": "Relleno de ojeras (Ácido hialurónico – Redensity)", "category": "ojos-pdrn", "url": "servicio-pdrn-rejuvenecimiento.html#ojeras", "badge": "Mirada Descansada", "price": "$4,700 MXN", "desc": "Corrige el hundimiento del surco lagrimal y suaviza la sombra periocular con ácido hialurónico específico Redensity para una mirada fresca.", "keywords": "relleno ojeras ojeras hundidas redensity teosyal acido hialuronico ojos cansados surco lagrimal mirada"},
    {"title": "Bolsas subpalpebrales (Enzimas – PB Serum)", "category": "ojos-pdrn", "url": "servicio-pdrn-rejuvenecimiento.html#bolsas-subpalpebrales", "badge": "Descongestión", "price": "$3,200 MXN", "desc": "Protocolo médico con enzimas recombinantes PB Serum para desinflamar bolsas debajo de los ojos y tensar la piel fina periocular sin cirugía.", "keywords": "bolsas subpalpebrales bolsas ojos parpados inflamados enzimas pb serum ojeras periocular"},
    {"title": "Hidratación profunda con ADN de salmón (Pure eyes)", "category": "ojos-pdrn", "url": "servicio-pdrn-rejuvenecimiento.html#pdrn-ojos", "badge": "Contorno de Ojos", "price": "$2,500 MXN", "desc": "ADN de salmón específico para ojeras (Pure Eyes) que hidrata profundamente, atenúa líneas finas e ilumina el contorno ocular.", "keywords": "adn de salmon ojeras pure eyes pdrn ojos contorno ojos hidratacion lineas finas periocular"},

    # --- Dérmicos y Corporales Médicos (11) ---
    {"title": "Verrugas (Plasma pen)", "category": "dermatologia", "url": "servicio-piel-corporal.html#verrugas", "badge": "Dérmicos", "price": "$2,900 MXN", "desc": "Eliminación médica controlada de verrugas, acrocordones y lesiones benignas superficiales con tecnología Plasma Pen sin bisturí ni puntos.", "keywords": "verrugas verruga mezquinos mezquino plasma pen lunares fibromas acrocordones quitar verrugas dermatologia"},
    {"title": "Melasma (New Melan PRO)", "category": "dermatologia", "url": "servicio-piel-corporal.html#melasma", "badge": "Dérmicos", "price": "$5,200 MXN", "desc": "Protocolo médico despigmentante New Melan PRO diseñado para tratar melasma profundo, paño y manchas hormonales resistentes.", "keywords": "melasma new melan pro pano manchas hormonales despigmentante hiperpigmentacion cara"},
    {"title": "Control de acné (Enzimas PB Serum Equilibrium – 5 sesiones)", "category": "dermatologia", "url": "servicio-piel-corporal.html#acne", "badge": "5 Sesiones", "price": "$3,700 MXN", "desc": "Plan médico de 5 sesiones con enzimas PB Serum Equilibrium para controlar brotes activos de acné, desinflamar y afinar textura.", "keywords": "control acne espinillas barros brotes enzimas pb serum equilibrium 5 sesiones piel"},
    {"title": "Control de piel grasa facial (Enzimas PB Serum Multivit – 5 sesiones)", "category": "dermatologia", "url": "servicio-piel-corporal.html#acne", "badge": "5 Sesiones", "price": "$3,700 MXN", "desc": "Protocolo de 5 sesiones con PB Serum Multivit que regula la producción de sebo, cierra poros dilatados y equilibra pieles grasas.", "keywords": "piel grasa facial poros dilatados brillo sebo enzimas pb serum multivit 5 sesiones acne"},
    {"title": "Despigmentante facial (Enzimas PB Serum Radiant – 5 sesiones)", "category": "dermatologia", "url": "servicio-piel-corporal.html#melasma", "badge": "5 Sesiones", "price": "$3,700 MXN", "desc": "Tratamiento de 5 sesiones con enzimas PB Serum Radiant para atenuar manchas solares, marcas postinflamatorias y unificar el tono.", "keywords": "despigmentante facial manchas solares pb serum radiant 5 sesiones aclarante melasma tono"},
    {"title": "Control caída de cabello (Serum – Otesaly)", "category": "dermatologia", "url": "servicio-piel-corporal.html#cuello-manos", "badge": "Capilar", "price": "$1,500 MXN", "desc": "Aplicación médica capilar con Serum Otesaly enfocada en fortalecer el folículo piloso, frenar la caída y estimular densidad.", "keywords": "caida de cabello alopecia pelo capilar serum otesaly mesoterapia capilar fortalecimiento"},
    {"title": "Relleno de glúteos o caderas (AH Otesaly – 2 jeringas de 20 ml c/u)", "category": "dermatologia", "url": "servicio-piel-corporal.html#gluteos", "badge": "Corporal Médico", "price": "$10,300 MXN", "desc": "Aumento y proyección de glúteos o relleno de hip dips sin cirugía con 2 jeringas de 20 ml c/u de ácido hialurónico corporal Otesaly.", "keywords": "relleno gluteos caderas hip dips aumento gluteos sin cirugia pompis acido hialuronico otesaly 20 ml corporal"},
    {"title": "Eliminación de várices", "category": "dermatologia", "url": "servicio-piel-corporal.html#varices", "badge": "Corporal Médico", "price": "$2,100 MXN", "desc": "Procedimiento médico ambulatorio para atenuar y eliminar arañitas vasculares (telangiectasias) devolviendo uniformidad a tus piernas.", "keywords": "eliminacion varices aranitas vasculares piernas telangiectasias escleroterapia"},
    {"title": "Quemador de grasa (Enzimas lipolíticas PB Serum – 1 área)", "category": "dermatologia", "url": "servicio-piel-corporal.html#tirzepatida", "badge": "Corporal Médico", "price": "$3,200 MXN", "desc": "Enzimas lipolíticas recombinantes PB Serum aplicadas en 1 área para reducir adiposidad localizada en papada, abdomen o flancos.", "keywords": "quemador de grasa enzimas lipoliticas pb serum 1 area papada abdomen flancos grasa localizada"},
    {"title": "Péptidos (Quemador de Grasa – Otesaly – 5 sesiones)", "category": "dermatologia", "url": "servicio-piel-corporal.html#peptidos-otesaly", "badge": "5 Sesiones", "price": "$8,500 MXN", "desc": "Protocolo de 5 sesiones con péptidos biomiméticos quemadores de grasa Otesaly para reducir volumen localizado sin cirugía ni incapacidad.", "keywords": "peptidos otesaly quemador de grasa 5 sesiones lipo sin cirugia papada abdomen brazos grasa"},
    {"title": "Control de peso (Inyección de Tirzepatida)", "category": "dermatologia", "url": "servicio-piel-corporal.html#tirzepatida", "badge": "Corporal Médico", "price": "$5,500 MXN", "desc": "Programa médico supervisado con inyección de Tirzepatida orientado a regular el apetito, la saciedad y el control metabólico de peso.", "keywords": "control de peso tirzepatida mounjaro inyeccion bajar de peso adelgazar apetito obesidad"},

    # --- Aparatología y Depilación Láser (16) ---
    {"title": "Láser CO2 fraccionado", "category": "aparatologia", "url": "servicio-aparatologia.html#co2", "badge": "Medicina Estética", "price": "$5,300 MXN", "desc": "Renovación dérmica fraccionada que trata cicatrices de acné, tensa la piel, atenúa arrugas profundas y rejuvenece la textura cutánea.", "keywords": "laser co2 fraccionado cicatrices acne arrugas profundas tensa rejuvenece piel aparatologia"},
    {"title": "Picoláser", "category": "aparatologia", "url": "servicio-aparatologia.html#picolaser", "badge": "Medicina Estética", "price": "$1,000* MXN", "desc": "Tratamiento láser en picosegundos ideal para remoción de tatuajes, manchas y pigmento. Requiere valoración médica previa.", "keywords": "picolaser pico laser tatuajes borrar tatuaje manchas melasma pigmento valoracion"},
    {"title": "Perfilado láser (Endoláser)", "category": "aparatologia", "url": "servicio-aparatologia.html#endolaser", "badge": "Medicina Estética", "price": "$19,000* MXN", "desc": "Endoláser subdérmico mínimamente invasivo diseñado para eliminar grasa localizada, tensar y devolver firmeza a la piel sin cirugía.", "keywords": "perfilado laser endolaser endolift grasa localizada tensado firmeza papada mandibula"},
    {"title": "Cámara hiperbárica", "category": "aparatologia", "url": "servicio-aparatologia.html#camara-hiperbarica", "badge": "Oxigenación", "price": "$1,000 MXN", "pack": "Paq. 5 ses. $4,200 MXN", "desc": "Terapia de oxigenación hiperbárica que favorece la recuperación tisular, reduce inflamación y potencia el bienestar celular.", "keywords": "camara hiperbarica oxigenacion oxigeno hiperbarico recuperacion postoperatorio desinflamacion bienestar"},
    {"title": "HIFU Ultraformer en rostro y papada", "category": "aparatologia", "url": "servicio-aparatologia.html#hifu", "badge": "Cosmetología / Aparatología", "price": "$2,500 MXN", "pack": "Paq. 3 ses. $6,900 MXN", "desc": "Ultrasonido microfocalizado que tensa la piel del rostro y papada y estimula colágeno profundo sin agujas ni tiempo de reposo.", "keywords": "hifu ultraformer rostro papada tensado colageno lifting sin agujas flacidez"},
    {"title": "HIFU Ultraformer corporal", "category": "aparatologia", "url": "servicio-aparatologia.html#hifu", "badge": "Cosmetología / Aparatología", "price": "$3,500 MXN", "pack": "Paq. 3 ses. $9,900 MXN", "desc": "Ultrasonido macrofocalizado para tensar la piel en zonas corporales con flacidez. Requiere valoración previa.", "keywords": "hifu ultraformer corporal abdomen brazos piernas flacidez tensado valoracion"},
    {"title": "Radiofrecuencia facial", "category": "aparatologia", "url": "servicio-aparatologia.html#rf-facial", "badge": "Reafirmante", "price": "$500 MXN", "pack": "Paq. 3 ses. $1,200 MXN", "desc": "Ayuda a producir colágeno y elastina brindando un efecto rejuvenecedor reafirmante e inmediato sin molestias.", "keywords": "radiofrecuencia facial rf colageno elastina rejuvenecedor reafirmante firmeza"},
    {"title": "Radiofrecuencia fraccionada rostro y papada", "category": "aparatologia", "url": "servicio-aparatologia.html#rf-fraccionada", "badge": "Tensado Profundo", "price": "$2,500 MXN", "pack": "Paq. 3 ses. $6,900 MXN", "desc": "Estimula el colágeno profundo, tensa y reafirma la piel de rostro, línea mandibular y papada mientras afina textura y poros.", "keywords": "radiofrecuencia fraccionada rostro papada morpheus colageno tensa reafirma poros"},
    {"title": "Mesoterapia (PDRN de salmón + mascarilla + luz LED)", "category": "aparatologia", "url": "servicio-aparatologia.html#mesoterapia", "badge": "Regeneración", "price": "$2,900 MXN", "desc": "Protocolo revitalizante con ampolleta de PDRN de salmón, mascarilla calmante y fototerapia de luz LED.", "keywords": "mesoterapia ampolleta pdrn salmon mascarilla luz led rejuvenecimiento luminosidad"},
    {"title": "Hollywood Peel", "category": "aparatologia", "url": "servicio-aparatologia.html#hollywood-peel", "badge": "Glass Skin", "price": "$2,200 MXN", "pack": "Paq. 3 ses. $5,700 MXN", "desc": "Peeling láser con carbón activado que ayuda a mejorar luminosidad, textura, poros y apariencia general de la piel sin reposo.", "keywords": "hollywood peel carbon activado laser poros luminosidad textura evento peeling"},
    {"title": "IPL (Luz Pulsada Intensa) – Rostro", "category": "aparatologia", "url": "servicio-aparatologia.html#ipl", "badge": "Fotorrejuvenecimiento", "price": "$3,200 MXN", "pack": "Paq. 3 ses. $8,700 MXN", "desc": "Ayuda a mejorar el tono, manchas solares, rojeces y apariencia general de la piel facial con luz pulsada de grado clínico.", "keywords": "ipl luz pulsada intensa rostro manchas solares rojeces rosacea tono fotorrejuvenecimiento"},
    {"title": "IPL (Luz Pulsada Intensa) – Manos", "category": "aparatologia", "url": "servicio-aparatologia.html#ipl", "badge": "Fotorrejuvenecimiento", "price": "$2,500 MXN", "pack": "Paq. 3 ses. $6,900 MXN", "desc": "Ayuda a mejorar el tono, manchas solares y apariencia rejuvenecida de la piel de las manos.", "keywords": "ipl luz pulsada intensa manos manchas manos rejuvenecimiento manos"},
    {"title": "Microneedling con PDRN de salmón", "category": "aparatologia", "url": "servicio-aparatologia.html#microneedling-pdrn", "badge": "Regeneración", "price": "$3,000 MXN", "desc": "Microcanales dérmicos controlados combinados con ADN de salmón para cerrar poros, mejorar cicatrices y revitalizar la piel.", "keywords": "microneedling dermapen pdrn adn de salmon microagujas poros cicatrices"},
    {"title": "Depilación láser – Cuerpo completo", "category": "aparatologia", "url": "servicio-aparatologia.html#soprano", "badge": "Depilación Láser", "price": "$2,700 MXN", "pack": "Paq. 6 ses. $13,500 MXN", "desc": "Incluye cara, axilas, bikini, espalda, abdomen, brazos y piernas con tecnología láser cómoda y segura (Soprano Titanium).", "keywords": "depilacion laser cuerpo completo soprano titanium tridiodo vello definitivo axilas bikini piernas espalda"},
    {"title": "Depilación láser – Rostro", "category": "aparatologia", "url": "servicio-aparatologia.html#soprano", "badge": "Depilación Láser", "price": "$600 MXN", "pack": "Paq. 6 ses. $3,000 MXN", "desc": "Depilación láser facial para mejillas, patillas, bigote y barbilla con tecnología segura para todo tipo de piel.", "keywords": "depilacion laser rostro cara mejillas patillas bigote barbilla soprano vello"},
    {"title": "Depilación láser – Zona individual", "category": "aparatologia", "url": "servicio-aparatologia.html#soprano", "badge": "Depilación Láser", "price": "$300* MXN", "desc": "Axilas, brazos, medios brazos, línea de ombligo, abdomen, piernas, medias piernas, espalda baja, glúteos, bikini brasileño, barbilla, patillas o bigote.", "keywords": "depilacion laser zona individual axilas bikini brasileno piernas brazos bigote patillas gluteos soprano"},

    # --- Cosmetología Clínica (32) ---
    # Faciales (10)
    {"title": "Limpieza facial básica", "category": "cosmetologia", "url": "servicio-cosmetologia.html#faciales", "badge": "Facial", "price": "$1,300 MXN", "desc": "Extracción profunda de impurezas, alta frecuencia, mascarilla, luz LED y sellado hidratante.", "keywords": "limpieza facial basica extraccion alta frecuencia mascarilla luz led sellado facial cosmetologia"},
    {"title": "Limpieza facial premium", "category": "cosmetologia", "url": "servicio-cosmetologia.html#faciales", "badge": "Facial", "price": "$1,600 MXN", "desc": "Limpieza facial básica completa complementada con dermaplaning para una textura ultrasuave y luminosa.", "keywords": "limpieza facial premium limpieza basica dermaplaning extraccion exfoliacion facial cosmetologia"},
    {"title": "Facial nutritivo", "category": "cosmetologia", "url": "servicio-cosmetologia.html#faciales", "badge": "Facial", "price": "$900 MXN", "desc": "Protocolo cosmiátrico con alta frecuencia y ultrasonido enfocado en nutrir, oxigenar y revitalizar la piel.", "keywords": "facial nutritivo alta frecuencia ultrasonido nutricion facial cosmetologia"},
    {"title": "Facial rejuvenecedor", "category": "cosmetologia", "url": "servicio-cosmetologia.html#faciales", "badge": "Facial", "price": "$900 MXN", "desc": "Combina microdermoabrasión y alta frecuencia para renovar textura, estimular vitalidad y suavizar la piel.", "keywords": "facial rejuvenecedor microdermoabrasion alta frecuencia antiedad cosmetologia"},
    {"title": "Facial luminoso", "category": "cosmetologia", "url": "servicio-cosmetologia.html#faciales", "badge": "Facial", "price": "$1,200 MXN", "desc": "Limpieza, nutrición, ampolleta PDRN, alta frecuencia, mascarilla, serum, sellado y radiofrecuencia para brillo inmediato.", "keywords": "facial luminoso ampolleta pdrn radiofrecuencia glow luminosidad serum cosmetologia"},
    {"title": "Facial despigmentante", "category": "cosmetologia", "url": "servicio-cosmetologia.html#tratamiento-despigmentante", "badge": "Facial", "price": "$900 MXN", "pack": "Paq. 3 ses. $2,500 MXN", "desc": "Microdermoabrasión, peeling suave, mascarilla despigmentante y arco de luz para unificar el tono facial.", "keywords": "facial despigmentante microdermoabrasion peeling mascarilla arco de luz manchas cosmetologia"},
    {"title": "Facial control de acné", "category": "cosmetologia", "url": "servicio-cosmetologia.html#faciales", "badge": "Facial", "price": "$1,000 MXN", "pack": "Paq. 3 ses. $2,700 MXN", "desc": "Extracción cuidadosa, ampolleta reguladora, alta frecuencia, mascarilla calmante y luz LED antibacteriana.", "keywords": "facial control de acne extraccion ampolleta alta frecuencia luz led barros espinillas cosmetologia"},
    {"title": "Facial hidratante", "category": "cosmetologia", "url": "servicio-cosmetologia.html#faciales", "badge": "Facial", "price": "$2,100 MXN", "desc": "Limpieza, exfoliación, nutrición, alta frecuencia, extracción, luz LED, mascarilla, ultrasonido y microdermoabrasión.", "keywords": "facial hidratante hydrafacial ultrasonido microdermoabrasion hidratacion profunda cosmetologia"},
    {"title": "Dermaplaning", "category": "cosmetologia", "url": "servicio-cosmetologia.html#faciales", "badge": "Facial", "price": "$600 MXN", "desc": "Exfoliación precisa de rostro que elimina células muertas y vello fino dejando la piel lisa y luminosa.", "keywords": "dermaplaning exfoliacion rostro celulas muertas vello facial piel suave cosmetologia"},
    {"title": "Limpieza profunda de espalda", "category": "cosmetologia", "url": "servicio-cosmetologia.html#faciales", "badge": "Facial / Corporal", "price": "$900 MXN", "pack": "Paq. 3 ses. $2,400 MXN", "desc": "Exfoliación, limpieza profunda y eliminación de células muertas e impurezas en la zona de la espalda.", "keywords": "limpieza profunda espalda bacne exfoliacion celulas muertas impurezas espalda cosmetologia"},
    # Dérmicos Cosmetología (3) + Terapia Alternativa (1)
    {"title": "Microdermoabrasión", "category": "cosmetologia", "url": "servicio-cosmetologia.html#microdermoabrasion", "badge": "Dérmicos", "price": "$500 MXN", "desc": "Exfoliación mecánica controlada con punta de diamante que retira células muertas, afina poros y suaviza textura.", "keywords": "microdermoabrasion punta de diamante exfoliacion poros textura cosmetologia"},
    {"title": "Tratamiento despigmentante por área", "category": "cosmetologia", "url": "servicio-cosmetologia.html#tratamiento-despigmentante", "badge": "Dérmicos", "price": "$900 MXN", "pack": "Paq. 3 ses. $2,500 MXN", "desc": "Microdermoabrasión, peeling, mascarilla y aro de luz por área: axilas, entrepierna, cara, codos o rodillas.", "keywords": "tratamiento despigmentante area axilas entrepierna codos rodillas cara manchas aclaramiento cosmetologia"},
    {"title": "Ampolleta de PDRN de salmón (Cosmetología)", "category": "cosmetologia", "url": "servicio-cosmetologia.html#faciales", "badge": "Dérmicos", "price": "$300 MXN", "desc": "Adición regenerativa de ampolleta de PDRN de salmón para potenciar hidratación y luminosidad en tu facial.", "keywords": "ampolleta pdrn salmon adicional facial hidratacion cosmetologia"},
    {"title": "Desintoxicación iónica de pies", "category": "cosmetologia", "url": "servicio-cosmetologia.html#desintoxicacion-ionica", "badge": "Terapia Alternativa", "price": "$500 MXN", "desc": "Terapia de baño iónico de pies que favorece la relajación, ligereza y eliminación de toxinas.", "keywords": "desintoxicacion ionica pies detox ionico pediluvio bano de pies terapia alternativa bienestar"},
    # Masajes (11)
    {"title": "Masaje relajante (cuerpo completo)", "category": "cosmetologia", "url": "servicio-cosmetologia.html#masajes", "badge": "Masajes", "price": "$1,300 MXN", "desc": "Masaje de cuerpo completo enfocado en liberar estrés, calmar el sistema nervioso y brindar descanso profundo.", "keywords": "masaje relajante cuerpo completo estres descanso masoterapia spa"},
    {"title": "Masaje craneofacial", "category": "cosmetologia", "url": "servicio-cosmetologia.html#masajes", "badge": "Masajes", "price": "$800 MXN", "desc": "Relajación profunda en cabeza, rostro y cuello para aliviar tensión, dolor de cabeza y fatiga acumulada.", "keywords": "masaje craneofacial cabeza cuello rostro relajacion profunda estres masoterapia"},
    {"title": "Masaje linfático", "category": "cosmetologia", "url": "servicio-cosmetologia.html#masajes", "badge": "Masajes", "price": "$1,300 MXN", "desc": "Drenaje linfático manual que favorece la eliminación de toxinas y reduce la retención de líquidos.", "keywords": "masaje linfatico drenaje linfatico eliminacion toxinas retencion liquidos hinchazon"},
    {"title": "Masaje linfático brasileño", "category": "cosmetologia", "url": "servicio-cosmetologia.html#masajes", "badge": "Masajes", "price": "$1,500 MXN", "desc": "Técnica brasileña de drenaje que favorece el retorno linfático, desinflama y estiliza visualmente el contorno.", "keywords": "masaje linfatico brasileno drenaje brasileno retorno linfatico desinflamar moldeo"},
    {"title": "Masaje con piedras calientes", "category": "cosmetologia", "url": "servicio-cosmetologia.html#masajes", "badge": "Masajes", "price": "$1,300 MXN", "desc": "Terapia térmica con piedras volcánicas que favorece el bienestar físico y emocional y derrite tensiones.", "keywords": "masaje piedras calientes bienestar fisico emocional relajacion spa"},
    {"title": "Masaje sueco", "category": "cosmetologia", "url": "servicio-cosmetologia.html#masajes", "badge": "Masajes", "price": "$1,300 MXN", "desc": "Masaje clásico con estiramiento muscular suave para mejorar la circulación, flexibilidad y alivio general.", "keywords": "masaje sueco estiramiento circulacion relajacion masoterapia"},
    {"title": "Masaje descontracturante", "category": "cosmetologia", "url": "servicio-cosmetologia.html#masajes", "badge": "Masajes", "price": "$1,300 MXN", "desc": "Maniobras firmes enfocadas en liberar la tensión muscular profunda, nudos y sobrecargas en espalda y cuello.", "keywords": "masaje descontracturante tension muscular contracturas espalda cuello dolor masoterapia"},
    {"title": "Masaje deportivo", "category": "cosmetologia", "url": "servicio-cosmetologia.html#masajes", "badge": "Masajes", "price": "$600 MXN", "desc": "Protocolo dirigido a favorecer la recuperación muscular antes o después del entrenamiento físico intenso.", "keywords": "masaje deportivo recuperacion muscular ejercicio gym atletas masoterapia"},
    {"title": "Masaje velo de novia", "category": "cosmetologia", "url": "servicio-cosmetologia.html#masajes", "badge": "Masajes", "price": "$1,500 MXN", "desc": "Ritual corporal con exfoliación profunda y nutrición de seda diseñado especialmente para novias y ocasiones especiales.", "keywords": "masaje velo de novia novias boda exfoliacion profunda piel suave spa"},
    {"title": "Masaje gota de lluvia", "category": "cosmetologia", "url": "servicio-cosmetologia.html#masajes", "badge": "Masajes", "price": "$1,100 MXN", "desc": "Terapia aromática en espalda y pies enfocada en el bienestar integral y descanso muscular profundo.", "keywords": "masaje gota de lluvia aromaterapia aceites esenciales bienestar descanso muscular"},
    {"title": "Masaje post quirúrgico", "category": "cosmetologia", "url": "servicio-cosmetologia.html#masajes", "badge": "Masajes", "price": "$1,300 MXN", "desc": "Drenaje y maniobras especializadas que favorecen la recuperación, desinflamación y comodidad después de cirugía.", "keywords": "masaje post quirurgico postoperatorio cirugia drenaje recuperacion desinflamacion"},
    # Corporales Cosmetología (7)
    {"title": "Cavitación", "category": "cosmetologia", "url": "servicio-cosmetologia.html#cavitacion", "badge": "Corporales", "price": "$500 MXN", "pack": "Paq. 6 ses. $2,500 MXN", "desc": "Ultrasonido estético no invasivo enfocado en eliminar grasa localizada y reducir medidas sin agujas.", "keywords": "cavitacion grasa localizada ultrasonido medidas abdomen cintura piernas corporal"},
    {"title": "Radiofrecuencia corporal", "category": "cosmetologia", "url": "servicio-cosmetologia.html#radiofrecuencia-corporal", "badge": "Corporales", "price": "$500 MXN", "pack": "Paq. 6 ses. $2,500 MXN", "desc": "Ayuda a producir colágeno y elastina con efecto reafirmante en abdomen, brazos, piernas o zonas con flacidez.", "keywords": "radiofrecuencia corporal rf flacidez firmeza colageno elastina reafirmante"},
    {"title": "Masaje reductivo", "category": "cosmetologia", "url": "servicio-cosmetologia.html#masaje-reductivo", "badge": "Corporales", "price": "$1,200 MXN", "pack": "Paq. 6 ses. $6,700 MXN", "desc": "Cavitación, vacumterapia, radiofrecuencia, masaje manual y bombeo linfático para estilizar medidas.", "keywords": "masaje reductivo cavitacion vacumterapia radiofrecuencia bombeo linfatico medidas abdomen cintura"},
    {"title": "Masaje reductivo + levantamiento de glúteos", "category": "cosmetologia", "url": "servicio-cosmetologia.html#levantamiento-gluteos", "badge": "Corporales", "price": "$1,600 MXN", "pack": "Paq. 6 ses. $9,000 MXN", "desc": "Cavitación, vacumterapia, lipoláser, radiofrecuencia, masaje manual y bombeo linfático para moldear y elevar glúteos.", "keywords": "masaje reductivo levantamiento de gluteos lipolaser vacumterapia pompis tonificacion corporal"},
    {"title": "Masaje reductivo + levantamiento de glúteos + Cintura perfecta", "category": "cosmetologia", "url": "servicio-cosmetologia.html#corporales", "badge": "Corporales", "price": "$2,500 MXN", "pack": "Paq. 6 ses. $14,000 MXN", "desc": "Protocolo integral con cavitación, vacumterapia, lipoláser, radiofrecuencia, masaje manual y bombeo linfático.", "keywords": "masaje reductivo levantamiento gluteos cintura perfecta lipolaser combo corporal silueta"},
    {"title": "Levantamiento de glúteo + anti celulítico", "category": "cosmetologia", "url": "servicio-cosmetologia.html#anti-celulitico", "badge": "Corporales", "price": "$1,200 MXN", "pack": "Paq. 6 ses. $6,700 MXN", "desc": "Cavitación, vacumterapia, lipoláser, radiofrecuencia, masaje manual y bombeo linfático contra piel de naranja.", "keywords": "levantamiento gluteo anti celulitico celulitis piel de naranja vacumterapia lipolaser muslos"},
    {"title": "Cintura perfecta", "category": "cosmetologia", "url": "servicio-cosmetologia.html#cintura-perfecta", "badge": "Corporales", "price": "$900 MXN", "pack": "Paq. 6 ses. $4,900 MXN", "desc": "Cavitación, radiofrecuencia, lipoláser, masaje manual, bombeo linfático y vacumterapia para definir la cintura.", "keywords": "cintura perfecta afinar cintura moldeo lipolaser vacumterapia abdomen silueta"},

    # --- Sueroterapia IV (4) ---
    {"title": "Sueroterapia Glutatión", "category": "sueroterapia", "url": "sueroterapia.html#glutation", "badge": "Prevención y Salud", "price": "$1,800 MXN", "desc": "Favorece la desintoxicación del hígado, actúa como potente antioxidante y contribuye al rejuvenecimiento de la piel.", "keywords": "suero glutation sueroterapia iv antioxidante detox higado piel luminosa manchas"},
    {"title": "Megadosis Vitamina C", "category": "sueroterapia", "url": "sueroterapia.html#vitamina-c", "badge": "Prevención y Salud", "price": "$1,900 MXN", "desc": "Fortalece el sistema inmunológico ofreciendo defensa adicional contra enfermedades y virus como potente antioxidante.", "keywords": "megadosis vitamina c suero vitamina c inmunidad defensas colageno antioxidante sueroterapia iv"},
    {"title": "Sueroterapia Power Boost", "category": "sueroterapia", "url": "sueroterapia.html#power-boost", "badge": "Energía", "price": "$1,900 MXN", "desc": "Multivitamínico intravenoso que impulsa tu energía, favorece la regeneración neuronal y ayuda a aliviar alergias.", "keywords": "suero power boost energia multivitaminico cansancio deporte alergias regeneracion neuronal sueroterapia iv"},
    {"title": "Sueroterapia NAD+", "category": "sueroterapia", "url": "sueroterapia.html#nad", "badge": "Longevidad Celular", "price": "$2,300 MXN", "desc": "Mejora la energía y la función cognitiva, favorece la reparación de tejidos y promueve un rejuvenecimiento integral.", "keywords": "suero nad nad+ sueroterapia iv longevidad energia antiedad funcion cognitiva reparacion tejidos"},

    # --- Paquetes Especiales (3) ---
    {"title": "Paquete DUO TENSOR (Ultraformer + Láser CO2 fraccionado)", "category": "paquetes", "url": "servicio-aparatologia.html#hifu", "badge": "Paquete Oficial", "price": "$7,100 MXN", "desc": "Rejuvenecimiento intensivo combinado que ayuda a mejorar la firmeza, textura y apariencia general de la piel.", "keywords": "paquete duo tensor ultraformer hifu laser co2 fraccionado rejuvenecimiento firmeza promocion"},
    {"title": "Paquete POST QUIRÚRGICO (Masaje + Cámara Hiperbárica)", "category": "paquetes", "url": "servicio-aparatologia.html#camara-hiperbarica", "badge": "6 Sesiones", "price": "$12,000 MXN", "desc": "Plan de 6 sesiones diseñado para favorecer el bienestar, disminuir la inflamación y complementar cuidados postoperatorios.", "keywords": "paquete post quirurgico masaje camara hiperbarica 6 sesiones postoperatorio cirugia recuperacion inflamacion"},
    {"title": "Paquete HOLLYWOOD HYDRA GLOW (Hollywood Peel + Hydrafacial)", "category": "paquetes", "url": "servicio-aparatologia.html#hollywood-peel", "badge": "Paquete Oficial", "price": "$3,900 MXN", "desc": "Protocolo combinado enfocado en limpiar, hidratar y revitalizar la piel para lograr una apariencia más luminosa y uniforme.", "keywords": "paquete hollywood hydra glow hollywood peel hydrafacial facial hidratante luminosidad brillo evento"},
]

SITE_PAGES_INDEX = [
    {"title": "Quiénes Somos, Organigrama y Equipo", "url": "conocenos.html", "tag": "Equipo · Clínica", "desc": "Conoce a nuestra directora Lic. Mónica Casillas, Dra. Stephanie Flores (Médico Estético · Céd. 11777648), Sherlyne González, Sherlyn Carballo, Karen Rangel y Sara Aguirre.", "keywords": "doctores doctora doctoras directora organigrama medico medicos especialistas equipo quienes somos conocenos monica casillas stephanie flores sherlyne sherline gonzalez sherlyn carballo karen rangel sara aguirre cosmetologa cosmiatra enfermera masajista masoterapeuta recepcionista cedula 11777648 cofepris historia"},
    {"title": "Nuestras Instalaciones (Consultorio 101)", "url": "conocenos.html#instalaciones", "tag": "Clínica · 7 Fotos", "desc": "Recorrido fotográfico por recepción, sala de espera, consultorio de valoración y nuestras cabinas en Torre Norte, Piso 1.", "keywords": "instalaciones cabinas recepcion consultorio 101 sala de espera fotos clinica torre norte piso 1 sueroterapia masajes cosmetologia"},
    {"title": "Ubicación, Horarios y Contacto", "url": "contacto.html", "tag": "Zona Río · Mapa", "desc": "Torre Norte, Av. Diego Rivera 2351, Piso 1, Consultorio 101, Tijuana. Lun–Vie 9–7, Sáb 9–6. Tel. +52 663 206 1157.", "keywords": "ubicacion direccion consultorio 101 torre norte piso 1 zona rio tijuana horario horarios mapa garita san ysidro otay aeropuerto telefono whatsapp cita agendar contacto como llegar estacionamiento"},
    {"title": "Calculadora de Paquetes y Ahorro", "url": "index.html#calculadora-paquetes", "tag": "Precios · Paquetes", "desc": "Cotiza tu paquete combinado en segundos con precios oficiales MXN y compara tu ahorro frente a San Diego y cirugía.", "keywords": "precios precio costo costos cuanto cuesta paquetes paquete descuento descuentos promociones ahorro calculadora cotizar presupuesto san diego tarifas"},
    {"title": "Simulador Facial Interactivo", "url": "index.html#simulador-facial", "tag": "Interactivo", "desc": "Haz clic en 7 zonas del rostro para descubrir qué tratamiento te conviene, precios oficiales y casos reales.", "keywords": "simulador rostro cara zonas diagnostico interactivo mapa facial que necesito"},
    {"title": "Galería de Antes y Después (55+ Casos)", "url": "antes-y-despues.html", "tag": "Resultados Reales", "desc": "Comparador interactivo deslizable y 7 álbumes completos de casos reales realizados en Nara Med Spa.", "keywords": "antes despues resultados fotos casos galeria albumes evidencia comparador reales"},
    {"title": "Catálogo Completo y Lista de Precios (82)", "url": "servicios.html", "tag": "Lista de Precios", "desc": "Explora los 82 servicios, tarifas oficiales en MXN y paquetes de Medicina Estética, Aparatología, Cosmetología y Sueroterapia.", "keywords": "servicios servicio tratamientos tratamiento catalogo lista de precios precios tarifas lista completa todos menu paquetes"},
    {"title": "Cosmetología Clínica (Subpágina)", "url": "servicio-cosmetologia.html", "tag": "Categoría", "desc": "Faciales, microdermoabrasión, masajes, cavitación, radiofrecuencia corporal y moldeo con Sherlyne González y Sherlyn Carballo.", "keywords": "cosmetologia cosmiatria faciales limpieza facial masajes reductivo cavitacion gluteos cintura celulitis sherlyne sherline sherlyn"},
    {"title": "Aparatología Médica Avanzada (Subpágina)", "url": "servicio-aparatologia.html", "tag": "Categoría", "desc": "Ultraformer HIFU, Láser CO2, Picoláser, Endoláser, Cámara Hiperbárica, RF, Mesoterapia, Hollywood Peel, IPL, Microneedling y Soprano.", "keywords": "aparatologia tecnologia medica equipos laser hifu co2 picolaser endolaser hiperbarica soprano ipl mesoterapia"},
    {"title": "Sueroterapia IV Destacada (4 Fórmulas)", "url": "sueroterapia.html", "tag": "Servicio Estrella", "desc": "Infusiones intravenosas personalizadas de Glutatión ($1,800), Vitamina C ($1,900), Power Boost ($1,900) y NAD+ ($2,300).", "keywords": "sueroterapia sueros suero iv intravenosa vitaminoterapia nad glutation power boost vitamina c karen"},
    {"title": "Blog de Medicina Estética", "url": "blog.html", "tag": "Guías Médicas", "desc": "Artículos educativos sobre ADN de salmón (PDRN), labios con ácido hialurónico, rinomodelación y toxina botulínica.", "keywords": "blog articulos guias informacion aprender preguntas dudas pdrn labios rinomodelacion botox"},
    {"title": "Diagnóstico Técnico y SEO del Sitio Actual", "url": "auditoria.html", "tag": "Auditoría", "desc": "Reporte técnico y de oportunidades de mejora sobre naramedspa.com.", "keywords": "auditoria diagnostico reporte seo tecnico mejoras"},
]

SEARCH_INDEX_PAYLOAD = {
    "treatments": [
        {
            "title": s["title"],
            "url": s["url"],
            "tag": CAT_LABEL_MAP[s["category"]],
            "price": s.get("price", ""),
            "pack": s.get("pack", ""),
            "desc": s["desc"],
            "keywords": f"{s['keywords']} {s['badge']} {CAT_LABEL_MAP[s['category']]} {s.get('price', '')}",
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
                <span class="nara-search-item-desc">${esc(it.desc)}${it.pack ? ' · ' + esc(it.pack) : ''}</span>
              </div>
              <div class="nara-search-item-meta">
                ${it.price ? `<span class="nara-search-item-price">${esc(it.price)}</span>` : ''}
                <span class="nara-search-item-tag">${esc(it.tag)}</span>
              </div>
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
                <li><a class="nara-search-item" href="servicios.html"><div class="nara-search-item-main"><span class="nara-search-item-title">Catálogo Completo y Lista de Precios (82)</span><span class="nara-search-item-desc">Explora y filtra los 82 servicios y tarifas oficiales en MXN.</span></div><span class="nara-search-item-tag">Precios</span></a></li>
                <li><a class="nara-search-item" href="conocenos.html"><div class="nara-search-item-main"><span class="nara-search-item-title">Quiénes Somos, Organigrama y Equipo</span><span class="nara-search-item-desc">Lic. Mónica Casillas (Directora), Dra. Stephanie Flores, especialistas y 7 instalaciones.</span></div><span class="nara-search-item-tag">Equipo</span></a></li>
                <li><a class="nara-search-item" href="index.html#calculadora-paquetes"><div class="nara-search-item-main"><span class="nara-search-item-title">Calculadora de Paquetes y Ahorro</span><span class="nara-search-item-desc">Combina procedimientos con precios oficiales y calcula tu ahorro.</span></div><span class="nara-search-item-tag">Paquetes</span></a></li>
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
                <a href="servicios.html" class="btn btn-outline" style="padding:8px 16px;font-size:0.8rem;">Ver Lista de 82 Servicios</a>
                <a href="${esc(wa)}" target="_blank" rel="noopener" class="btn btn-gold" style="padding:8px 16px;font-size:0.8rem;">Preguntar por WhatsApp →</a>
              </div>
            </div>
          `;
        }

        // Priorizar Páginas / Equipo cuando la búsqueda es claramente de navegación/equipo; si no, Tratamientos primero.
        const qNorm = norm(query);
        const pageFirst = /\b(doctor|doctores|doctora|doctoras|directora|organigrama|medico|medicos|especialista|especialistas|equipo|quienes|conocenos|stephanie|sherlyne|sherline|sherlyn|karen|monica|sara|recepcionista|instalaciones|cabinas|recepcion|ubicacion|direccion|horario|mapa|garita|telefono|cita|agendar|precios|precio|tarifas|costo|paquetes|calculadora|simulador|antes|despues|resultados|fotos|catalogo|servicios)\b/.test(qNorm);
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
              <strong style="display:block;font-size:0.95rem;">Dra. Stephanie Flores · Médico Estético</strong>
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
        <a href="servicios.html" class="btn btn-gold" style="padding: 13px 22px; font-size: 0.86rem; white-space: nowrap;">Ver Lista de Precios y Catálogo (82) →</a>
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
                <span id="fzPriceHint" style="font-size:0.82rem;color:var(--rose-deep);font-weight:700;display:block;margin:2px 0 6px;">Precio oficial: Toxina Botulínica (Otesaly) $3,200 MXN (vs. ~$650 USD en San Diego)</span>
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
            <button type="button" class="btn btn-outline" style="background:rgba(255,255,255,0.08);color:#fff;border-color:rgba(255,255,255,0.3);padding:8px 16px;font-size:0.8rem;" onclick="applyPresetPackage(['labios','mandibula','menton','botox'])">👑 Full Face Armonización 360°</button>
            <button type="button" class="btn btn-outline" style="background:rgba(255,255,255,0.08);color:#fff;border-color:rgba(255,255,255,0.3);padding:8px 16px;font-size:0.8rem;" onclick="applyPresetPackage(['hifu','co2'])">💎 Duo Tensor (HIFU + Láser CO2)</button>
          </div>
        </div>

        <div class="calc-grid">
          <div>
            <h3 style="font-size:1.55rem;margin-bottom:14px;color:#fff;">1. Haz clic en los tratamientos que te gustaría realizarte:</h3>
            <div class="treat-toggle-list" id="calcTreatList">
              <div class="treat-check-card selected" data-id="labios" data-name="Aumento de Labios (1 jeringa)" data-mxn="4200" data-usd="750" data-surg="35000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                  <strong style="font-size:0.93rem;color:#fff;">👄 Aumento de Labios (1 jeringa)</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;white-space:nowrap;">$4,200 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">Ácido hialurónico e.p.t.q. · En San Diego: ~$750 USD</span>
              </div>

              <div class="treat-check-card selected" data-id="rino" data-name="Rinomodelación (1 jeringa)" data-mxn="4200" data-usd="950" data-surg="75000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                  <strong style="font-size:0.93rem;color:#fff;">👃 Rinomodelación (1 jeringa)</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;white-space:nowrap;">$4,200 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">Sin cirugía · Rinoplastia quirúrgica: +$75,000 MXN</span>
              </div>

              <div class="treat-check-card" data-id="botox" data-name="Toxina Botulínica (Otesaly)" data-mxn="3200" data-usd="650" data-surg="45000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                  <strong style="font-size:0.93rem;color:#fff;">✨ Toxina Botulínica (Otesaly)</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;white-space:nowrap;">$3,200 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">En San Diego: ~$650 USD ($12,350 MXN)</span>
              </div>

              <div class="treat-check-card" data-id="mandibula" data-name="Marcaje Mandibular (2 jeringas)" data-mxn="8400" data-usd="1400" data-surg="65000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                  <strong style="font-size:0.93rem;color:#fff;">💎 Marcaje Mandibular (2 jeringas)</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;white-space:nowrap;">$8,400 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">Contorno mandibular AH e.p.t.q. · Cirugía: +$65,000 MXN</span>
              </div>

              <div class="treat-check-card" data-id="menton" data-name="Relleno de Mentón (1 jeringa)" data-mxn="4200" data-usd="750" data-surg="45000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                  <strong style="font-size:0.93rem;color:#fff;">✨ Relleno de Mentón (1 jeringa)</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;white-space:nowrap;">$4,200 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">Proyección inmediata sin implante quirúrgico</span>
              </div>

              <div class="treat-check-card" data-id="pdrn" data-name="ADN de Salmón en Ojeras (Pure Eyes)" data-mxn="2500" data-usd="550" data-surg="40000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                  <strong style="font-size:0.93rem;color:#fff;">🧬 ADN de Salmón en Ojeras (Pure Eyes)</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;white-space:nowrap;">$2,500 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">Hidratación periocular · Blefaroplastia: +$40,000 MXN</span>
              </div>

              <div class="treat-check-card" data-id="hifu" data-name="Ultraformer HIFU (Rostro y Papada)" data-mxn="2500" data-usd="850" data-surg="95000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                  <strong style="font-size:0.93rem;color:#fff;">⚡ Ultraformer HIFU (Rostro y Papada)</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;white-space:nowrap;">$2,500 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">Tensado sin agujas · Paquete 3 ses.: $6,900 MXN</span>
              </div>

              <div class="treat-check-card" data-id="co2" data-name="Láser CO2 Fraccionado" data-mxn="5300" data-usd="1200" data-surg="85000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                  <strong style="font-size:0.93rem;color:#fff;">🔥 Láser CO2 Fraccionado</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;white-space:nowrap;">$5,300 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">Renovación dérmica · En San Diego: ~$1,200 USD</span>
              </div>

              <div class="treat-check-card" data-id="suero" data-name="Sueroterapia NAD+" data-mxn="2300" data-usd="380" data-surg="8000" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                  <strong style="font-size:0.93rem;color:#fff;">💧 Sueroterapia NAD+</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;white-space:nowrap;">$2,300 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">Energía y longevidad · En San Diego IV Lounge: ~$380 USD</span>
              </div>

              <div class="treat-check-card" data-id="facial" data-name="Limpieza Facial Básica" data-mxn="1300" data-usd="220" data-surg="4500" onclick="toggleCalcItem(this)">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                  <strong style="font-size:0.93rem;color:#fff;">🌸 Limpieza Facial Básica</strong>
                  <span style="color:var(--gold-light);font-weight:800;font-size:0.85rem;white-space:nowrap;">$1,300 MXN</span>
                </div>
                <span style="font-size:0.76rem;color:#EAD7D4;">Extracción, alta frecuencia, mascarilla, luz LED y sellado</span>
              </div>
            </div>
          </div>

          <!-- Panel de Resultado Financiero y Beneficio en Tiempo Real -->
          <div class="calc-summary-panel">
            <span style="font-size:0.74rem;text-transform:uppercase;letter-spacing:0.08em;color:var(--gold-light);font-weight:800;">✦ Tu Plan Personalizado en Zona Río</span>
            <h3 class="serif" id="calcCountTitle" style="font-size:1.9rem;margin:4px 0 12px;color:#fff;">2 Tratamientos en Tu Paquete</h3>

            <div id="calcSelectedPills" style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:18px;"></div>

            <div style="background:rgba(0,0,0,0.35);border-radius:16px;padding:18px;margin-bottom:16px;border:1px solid rgba(255,255,255,0.08);">
              <div style="display:flex;justify-content:space-between;font-size:0.86rem;color:#c9bcc0;margin-bottom:6px;">
                <span>Precio Regular Individual:</span>
                <span id="calcRegularMxn" style="text-decoration:line-through;">$8,400 MXN</span>
              </div>
              <div style="display:flex;justify-content:space-between;font-size:0.88rem;color:#6ce09b;font-weight:700;margin-bottom:10px;">
                <span id="calcDiscountLabel">Beneficio Paquete Nara (12% OFF):</span>
                <span id="calcDiscountMxn">-$1,008 MXN</span>
              </div>
              <div style="display:flex;justify-content:space-between;align-items:baseline;padding-top:10px;border-top:1px solid rgba(255,255,255,0.12);">
                <span style="font-weight:700;font-size:0.95rem;">Inversión Estimada Nara:</span>
                <div style="text-align:right;">
                  <strong id="calcFinalMxn" style="font-size:1.75rem;color:var(--gold-light);display:block;line-height:1;">$7,392 MXN</strong>
                  <span id="calcFinalUsd" style="font-size:0.78rem;color:#F1E4E2;">Aprox. ~$389 USD · Valoración médica incluida</span>
                </div>
              </div>
            </div>

            <!-- Comparativa de Ahorro vs San Diego y Cirugía -->
            <div style="background:rgba(46,158,91,0.14);border:1px solid rgba(108,224,155,0.35);border-radius:14px;padding:14px 16px;margin-bottom:18px;">
              <div style="font-size:0.82rem;color:#d9f7e5;margin-bottom:4px;">
                🇺🇸 <strong>En San Diego pagarías:</strong> <span id="calcSdCost">$1,700 USD (~$32,300 MXN)</span>
              </div>
              <div style="font-size:0.88rem;color:#6ce09b;font-weight:800;">
                💰 Te ahorras en Nara Tijuana: <span id="calcSdSavings">$24,908 MXN (77% menos)</span>
              </div>
              <div style="font-size:0.77rem;color:#F1E4E2;margin-top:4px;">
                🏥 Vs. Cirugía plástica (<span id="calcSurgCost">$110,000 MXN</span>): <strong>0 días de hospitalización ni cicatrices</strong>.
              </div>
            </div>

            <a id="calcWaBtn" href="https://api.whatsapp.com/send?phone=526632061157&text=Hola%20Nara%20Med%20Spa,%20arm%C3%A9%20mi%20paquete%20en%20la%20web%20y%20quiero%20agendar" target="_blank" rel="noopener" class="btn btn-gold" style="width:100%;padding:15px;">
              Reservar Este Paquete por WhatsApp →
            </a>
            <a href="servicios.html" style="display:block;text-align:center;font-size:0.82rem;color:var(--gold-light);font-weight:700;margin-top:12px;text-decoration:underline;">Ver Lista Completa de 82 Precios Oficiales y Paquetes →</a>
            <span style="display:block;text-align:center;font-size:0.73rem;color:#E2CFCD;margin-top:6px;">*Precios de lista oficial en MXN sujetos a cambio sin previo aviso y valoración médica personalizada.</span>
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
        title: "Toxina Botulínica (Otesaly · Botox y Baby Botox)",
        desc: "Relaja selectivamente los músculos de la frente, entrecejo y patas de gallo para eliminar arrugas dinámicas conservando tu expresión natural.",
        doIt: "Piel lisa y descansada en 4 a 7 días; previenes que la piel se quiebre y requieres menos unidades a futuro.",
        skipIt: "Las líneas dinámicas fracturan el colágeno dérmico convirtiéndose en surcos profundos permanentes.",
        img: "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Toxina.png",
        price: "Precio oficial: Toxina Botulínica (Otesaly) $3,200 MXN (vs. ~$650 USD en San Diego)",
        album: "toxina",
        page: "servicio-toxina-botulinica.html"
      }},
      ojeras: {{
        badge: "Zona 2 · Contorno Periocular",
        title: "Corrección de Ojeras y ADN de Salmón (Pure Eyes)",
        desc: "Rellena el hundimiento del surco lagrimal con ácido hialurónico Redensity, trata bolsas con PB Serum e hidrata profundamente con ADN de salmón (Pure Eyes).",
        doIt: "Eliminas el aspecto de cansancio crónico al instante e iluminas la mirada sin pasar por blefaroplastia.",
        skipIt: "La piel periocular pierde densidad, acentuando la sombra oscura, las bolsas y las líneas finas.",
        img: "https://naramedspa.com/wp-content/uploads/2024/10/Beforeafter_Relleno-de-ojeras.png",
        price: "Precios oficiales: Pure Eyes (ADN Salmón) $2,500 · Bolsas $3,200 · Relleno Ojeras (Redensity) $4,700 MXN",
        album: "ojeras",
        page: "servicio-pdrn-rejuvenecimiento.html"
      }},
      nariz: {{
        badge: "Zona 3 · Perfil Nasal",
        title: "Rinomodelación sin Cirugía (1 Jeringa)",
        desc: "Rectifica el dorso nasal y eleva la punta en 30 minutos mediante micro-depósitos de ácido hialurónico estructural e.p.t.q.",
        doIt: "Perfil recto y armónico de inmediato en consultorio, sin anestesia general, sin yeso y sin incapacidad.",
        skipIt: "Una rinoplastia quirúrgica cuesta más de $75,000 MXN y requiere semanas de inflamación y reposo.",
        img: "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Rino.png",
        price: "Precio oficial: Rinomodelación (1 jeringa) $4,200 MXN (Ahorras +90% vs. cirugía)",
        album: "rinomodelacion",
        page: "servicio-rinomodelacion.html"
      }},
      pomulos: {{
        badge: "Zona 4 · Tercio Medio y Calidad de Piel",
        title: "Relleno de Pómulos, HIFU y ADN de Salmón",
        desc: "Reposiciona el soporte de las mejillas disminuyendo el surco nasogeniano y bioestimula el colágeno con Ultraformer HIFU, Hilos PDO, Plejuv, Volassom, JuveLook o Pure Pro.",
        doIt: "Efecto lifting inmediato que levanta el rostro y devuelve luminosidad tipo 'glass skin'.",
        skipIt: "La caída de los compartimentos grasos del pómulo profundiza los surcos nasogenianos y marca la flacidez.",
        img: "https://naramedspa.com/wp-content/uploads/2025/12/REJUVENECIMIENTO-ADN-de-salmon.png",
        price: "Precios oficiales: HIFU $2,500 · Pómulos $4,200 · ADN Salmón Facial $4,900 · Bioestimuladores desde $5,600 MXN",
        album: "bioestimulacion",
        page: "servicio-pdrn-rejuvenecimiento.html"
      }},
      labios: {{
        badge: "Zona 5 · Armonía Labial",
        title: "Aumento, Perfilado e Hidratación de Labios (1 Jeringa)",
        desc: "Define el arco de Cupido, corrige asimetrías e hidrata o proyecta el volumen desde un acabado sutil hasta técnica de Labios Rusos.",
        doIt: "Labios jugosos, simétricos y definidos al instante con ácido hialurónico e.p.t.q. biocompatible.",
        skipIt: "Con los años el labio pierde ácido hialurónico natural, adelgazándose y formando líneas verticales ('código de barras').",
        img: "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Labios.png",
        price: "Precio oficial: Aumento de Labios (1 jeringa) $4,200 MXN (vs. ~$750 USD en San Diego)",
        album: "labios",
        page: "servicio-labios.html"
      }},
      mandibula: {{
        badge: "Zona 6 · Tercio Inferior y Masetero",
        title: "Contorno Mandibular, Mentón y Alivio de Bruxismo",
        desc: "Define el ángulo mandibular (2 jeringas) y proyecta el mentón (1 jeringa) con ácido hialurónico e.p.t.q., o relaja el músculo masetero con toxina botulínica.",
        doIt: "Rostro estilizado, perfil equilibrado, ocultamiento visual de papada y alivio del dolor por apretar los dientes.",
        skipIt: "El bruxismo desgasta las piezas dentales e hipertrofia el músculo ensanchando la parte baja del rostro.",
        img: "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Marcaje.png",
        price: "Precios oficiales: Marcaje Mandibular (2 jeringas) $8,400 · Mentón (1 jeringa) $4,200 · Toxina $3,200 MXN",
        album: "armonizacion",
        page: "servicio-armonizacion-facial.html"
      }},
      cuello: {{
        badge: "Zona 7 · Cuello, Papada y Remodelación Corporal",
        title: "Ultraformer HIFU, Enzimas Lipo-reductoras y Corporal",
        desc: "Elimina grasa localizada en papada y cuerpo con enzimas PB Serum o péptidos Otesaly, tensa con HIFU y remodela glúteos sin cirugía.",
        doIt: "Reducción progresiva de grasa localizada y tensado dérmico sin liposucción ni tiempos de reposo.",
        skipIt: "La flacidez submentoniana y del cuello suele delatar la edad incluso cuando el rostro luce joven.",
        img: "https://naramedspa.com/wp-content/uploads/2024/10/HIFU2.png",
        price: "Precios oficiales: HIFU Papada $2,500 · Enzimas Quemador $3,200 · HIFU Corporal $3,500 · Glúteos $10,300 MXN",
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
        price_html = ""
        if st.get("price"):
            pack_pill = f" <small>{st['pack']}</small>" if st.get("pack") else ""
            price_html = f'<div class="subpage-price-pill"><span>{st["price"]}</span>{pack_pill}</div>'
        subs_html += f"""
        <article class="card reveal-up" id="{st['id']}">
          <div class="card-img" style="height:220px;">
            <img src="{st['img']}" alt="{st['name']} en Nara Med Spa Tijuana"{img_style} loading="lazy" />
            <span class="card-badge">{st['badge']}</span>
          </div>
          <div class="card-body">
            <h3>{st['name']}</h3>
            {price_html}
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
        {"id": "perfilado", "name": "Perfilado e Hidratación Labial Natural", "badge": "Sutil y Armónico", "price": "$4,200 MXN", "pack": "1 jeringa AH e.p.t.q.", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Relleno-de-labios-sutil.png", "desc": "Ideal para primera vez: define los bordes labiales, corrige resequedad y aporta jugosidad sin cambiar drásticamente el volumen."},
        {"id": "russian-lips", "name": "Técnica Labios Rusos (Russian Lips)", "badge": "Mayor Proyección", "price": "$4,200 MXN", "pack": "1 jeringa AH e.p.t.q.", "img": "https://naramedspa.com/wp-content/uploads/2025/08/Resultados-labios-1.png", "desc": "Eleva verticalmente el labio y realza el arco de Cupido logrando labios definidos, simétricos y con volumen elegante."},
        {"id": "correccion", "name": "Corrección de Asimetrías y Rejuvenecimiento", "badge": "Armonía Facial", "price": "$4,200 MXN", "pack": "1 jeringa AH e.p.t.q.", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Rellenolabios.png", "desc": "Restaura el soporte perdido en las comisuras y equilibra la proporción entre el labio superior e inferior."},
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
        {"id": "dorso", "name": "Rectificación de Dorso y Giba Nasal", "badge": "Perfil Recto", "price": "$4,200 MXN", "pack": "1 jeringa AH e.p.t.q.", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Rino.png", "desc": "Suaviza visualmente el caballete o giba dorsal alineando el puente nasal para un perfil recto y estilizado."},
        {"id": "punta", "name": "Elevación y Proyección de Punta Nasal", "badge": "Efecto Lifting Nasal", "price": "$4,200 MXN", "pack": "1 jeringa AH e.p.t.q.", "img": "https://naramedspa.com/wp-content/uploads/2025/08/Resultados-Rino.png", "desc": "Soporte estructural en columela y punta nasal para corregir la caída al sonreír y afinar el perfil."},
        {"id": "rino-armonizacion", "name": "Perfiloplastia (Nariz + Mentón + Labios)", "badge": "Armonía 360°", "price": "Desde $4,200 MXN", "pack": "Por jeringa · Cotiza tu plan", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Rino-mujer.png", "desc": "Combina la rinomodelación ($4,200) con proyección de mentón ($4,200) o diseño labial ($4,200) para equilibrar los tres tercios del rostro."},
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
        {"id": "lineas", "name": "Líneas de Expresión (Frente, Entrecejo y Patas de Gallo)", "badge": "Rejuvenecimiento", "price": "$3,200 MXN", "pack": "Toxina Otesaly", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Toxina.png", "desc": "Relaja temporalmente los músculos faciales para evitar que la piel se pliegue, logrando un rostro descansado y luminoso."},
        {"id": "baby-botox", "name": "Baby Botox Preventivo", "badge": "Prevención Joven", "price": "$3,200 MXN", "pack": "Toxina Otesaly", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Toxina-botulinica-resultado.png", "desc": "Micro-dosis estratégicas ideales a partir de los 23-30 años para prevenir que las líneas dinámicas se conviertan en surcos permanentes."},
        {"id": "bruxismo", "name": "Tratamiento de Bruxismo (Músculo Masetero)", "badge": "Alivio + Afinamiento Facial", "price": "$3,200 MXN", "pack": "Según valoración", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Bruxismo2-scaled.jpg", "desc": "Libera la tensión mandibular, evita el desgaste dental y dolores de cabeza, y suaviza el efecto de 'cara cuadrada'."},
        {"id": "sonrisa-gingival", "name": "Corrección de Sonrisa Gingival", "badge": "Armonía al Sonreír", "price": "$3,200 MXN", "pack": "Según valoración", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Sonrisa-gingival-scaled.jpg", "desc": "Disminuye la exposición excesiva de encía superior al sonreír en pocos minutos con resultado natural."},
        {"id": "hiperhidrosis", "name": "Sudoración Excesiva (Hiperhidrosis)", "badge": "Control de Sudor", "price": "$3,200 MXN", "pack": "Según valoración", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Sudoracion-excesiva-scaled.jpg", "desc": "Bloquea temporalmente la hiperactividad de las glándulas sudoríparas en axilas, palmas o plantas de los pies."},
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
        {"id": "mandibula", "name": "Contorno y Marcaje Mandibular", "badge": "Definición y Adiós Papada", "price": "$8,400 MXN", "pack": "2 jeringas AH e.p.t.q.", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Beforeafter_Marcaje.png", "desc": "Define el borde mandibular y el ángulo gonial con 2 jeringas de ácido hialurónico estructural e.p.t.q., disimulando la papada."},
        {"id": "menton", "name": "Relleno y Proyección de Mentón", "badge": "Equilibrio de Perfil", "price": "$4,200 MXN", "pack": "1 jeringa AH e.p.t.q.", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Armonizacion2.png", "desc": "Corrige el mentón retraído y estiliza el tercio inferior del rostro de forma inmediata y natural con 1 jeringa de AH."},
        {"id": "pomulos", "name": "Relleno de Pómulos (Efecto Lifting)", "badge": "Disminuye Surcos", "price": "$4,200 MXN", "pack": "1 jeringa AH e.p.t.q.", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Lifting-hombre.png", "desc": "Restaura el soporte del tercio medio y disminuye notablemente los surcos nasogenianos."},
        {"id": "armonizacion-total", "name": "Armonización Facial Full Face", "badge": "Diseño Integral", "price": "Desde $4,200 MXN", "pack": "Plan personalizado", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Armonizacionfacial2.png", "desc": "Plan personalizado que combina contorno mandibular ($8,400), mentón ($4,200), pómulos ($4,200), nariz ($4,200) y labios ($4,200) en proporción áurea."},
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
        {"id": "pdrn", "name": "ADN de Salmón Facial + Hidratación Profunda (Pure Pro)", "badge": "Regeneración Celular", "price": "$4,900 MXN", "img": "https://naramedspa.com/wp-content/uploads/2025/12/REJUVENECIMIENTO-ADN-de-salmon.png", "desc": "Polinucleótidos de alto poder regenerativo (Pure Pro) que devuelven firmeza, luminosidad, hidratación y elasticidad a la piel."},
        {"id": "ojeras", "name": "Relleno de Ojeras (Ácido Hialurónico – Redensity)", "badge": "Mirada Descansada", "price": "$4,700 MXN", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Beforeafter_Relleno-de-ojeras.png", "desc": "Corrige hundimientos del surco lagrimal y suaviza la sombra del párpado inferior con ácido hialurónico específico Redensity."},
        {"id": "bolsas-subpalpebrales", "name": "Bolsas Subpalpebrales (Enzimas – PB Serum)", "badge": "Descongestión Periocular", "price": "$3,200 MXN", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Relleno-de-ojeras2.png", "desc": "Protocolo médico no quirúrgico con enzimas PB Serum para desinflamar bolsas debajo de los ojos, tensar la piel fina y devolver frescura a la mirada."},
        {"id": "pdrn-ojos", "name": "Hidratación Profunda con ADN de Salmón (Pure Eyes)", "badge": "Contorno de Ojos", "price": "$2,500 MXN", "img": "https://naramedspa.com/wp-content/uploads/2025/12/pure-eyes.png", "desc": "ADN de salmón específico para ojeras (Pure Eyes) que atenúa líneas finas, hidrata en profundidad y unifica el tono del párpado."},
        {"id": "hilos-pdo", "name": "Tensado Facial con 4 Hilos PDO", "badge": "Lifting sin Cirugía", "price": "$5,800 MXN", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Hilos-PDO.png", "desc": "4 hilos espiculados de tracción mecánica reabsorbibles que reposicionan los tejidos para lograr un efecto lifting inmediato sin quirófano."},
        {"id": "hilos-lisos", "name": "Revitalizante Facial con 5 Hilos Lisos", "badge": "Colágeno y Redensificación", "price": "$1,900 MXN", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Hilos-PDO2.png", "desc": "Red de 5 hilos monofilamento reabsorbibles que estimulan la síntesis progresiva de colágeno propio, mejorando firmeza y textura sin volumen extra."},
        {"id": "colageno", "name": "Bioestimuladores de Colágeno y Skin Booster", "badge": "Plejuv · Volassom · JuveLook · AIOR 50", "price": "Desde $2,800 MXN", "pack": "AIOR 50 $2,800 · Volassom $5,600 · Plejuv $5,900 · JuveLook $6,700", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Beforeafter_Sculptra.png", "desc": "Combate la flacidez y nutre la dermis en profundidad con Skin Booster AIOR 50 ($2,800), Volassom ($5,600), Plejuv ($5,900) o JuveLook ($6,700)."},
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
        {"id": "hifu", "name": "Ultraformer (HIFU Facial y Corporal)", "badge": "Ultrasonido Focalizado", "price": "Rostro $2,500 · Corporal $3,500 MXN", "pack": "3 ses.: $6,900 / $9,900 · Duo Tensor $7,100", "img": "https://naramedspa.com/wp-content/uploads/2024/10/PORTADA1HIFU.png", "desc": "Ultrasonido micro y macrofocalizado de alta frecuencia que estimula colágeno y elastina creando un efecto lifting sin agujas."},
        {"id": "co2", "name": "Láser CO2 Fraccionado", "badge": "Renovación de Piel", "price": "$5,300 MXN", "pack": "Paq. Duo Tensor (HIFU + CO2): $7,100", "img": "https://naramedspa.com/wp-content/uploads/2025/08/PORTADA-Laser-co2.png", "desc": "Activa la producción natural de colágeno, suaviza arrugas profundas, cicatrices de acné y mejora la textura y firmeza."},
        {"id": "picolaser", "name": "Picoláser", "badge": "Manchas y Tatuajes", "price": "$1,000* MXN", "pack": "*Precio inicial · Requiere valoración", "img": "https://naramedspa.com/wp-content/uploads/2025/08/Resultados3.png", "desc": "Pulsos ultracortos en picosegundos que fragmentan pigmentos de melasma, manchas solares, marcas post-acné y tatuajes con máxima precisión."},
        {"id": "endolaser", "name": "Perfilado Láser (Endoláser)", "badge": "Tensado Subdérmico", "price": "$19,000* MXN", "pack": "*Precio inicial · Valoración previa", "img": "https://naramedspa.com/wp-content/uploads/2024/10/HIFU2.png", "desc": "Fibra óptica láser mínimamente invasiva que elimina grasa localizada en papada y tercio inferior mientras retrae la piel y estimula colágeno profundo."},
        {"id": "camara-hiperbarica", "name": "Cámara Hiperbárica", "badge": "Oxigenación Celular", "price": "$1,000 MXN", "pack": "Paq. 5 ses.: $4,200 · Post Quirúrgico 6 ses.: $12,000", "img": "assets/img/cabina-medicina-estetica.webp", "img_pos": "center 40%", "desc": "Terapia de oxígeno hiperbárico que potencia la regeneración celular, reduce inflamación y acelera la recuperación post-tratamiento o postoperatoria."},
        {"id": "rf-facial", "name": "Radiofrecuencia Facial", "badge": "Firmeza y Luminosidad", "price": "$500 MXN", "pack": "Paq. 3 ses.: $1,200 MXN", "img": "https://naramedspa.com/wp-content/uploads/2024/10/HIFU1.png", "desc": "Energía térmica dérmica no invasiva que ayuda a producir colágeno y elastina para reafirmar el óvalo facial y aportar luminosidad inmediata."},
        {"id": "rf-fraccionada", "name": "Radiofrecuencia Fraccionada en Rostro y Papada", "badge": "Tensado Profundo", "price": "$2,500 MXN", "pack": "Paq. 3 ses.: $6,900 MXN", "img": "https://naramedspa.com/wp-content/uploads/2025/08/PORTADA-aPARATOLOGIA.png", "desc": "Remodelación térmica fraccionada que combate flacidez en mejillas, línea mandibular y papada, afina poros dilatados y mejora textura."},
        {"id": "mesoterapia", "name": "Mesoterapia (PDRN + Mascarilla + Luz LED)", "badge": "Regeneración Facial", "price": "$2,900 MXN", "img": "https://naramedspa.com/wp-content/uploads/2025/12/REJUVENECIMIENTO-ADN-de-salmon.png", "desc": "Aplicación de ampolleta de PDRN de salmón complementada con mascarilla calmante y fototerapia de luz LED para hidratar y revitalizar."},
        {"id": "hollywood-peel", "name": "Hollywood Peel", "badge": "Efecto Glass Skin", "price": "$2,200 MXN", "pack": "Paq. 3 ses.: $5,700 · Hydra Glow: $3,900", "img": "https://naramedspa.com/wp-content/uploads/2025/08/Resultados2.png", "desc": "Peeling láser con carbón activado que limpia poros a profundidad, regula la grasa, ilumina al instante y deja la piel lista para eventos."},
        {"id": "ipl", "name": "IPL (Luz Pulsada Intensa – Rostro y Manos)", "badge": "Fotorrejuvenecimiento", "price": "Rostro $3,200 · Manos $2,500 MXN", "pack": "3 ses.: $8,700 / $6,900 MXN", "img": "https://naramedspa.com/wp-content/uploads/2025/08/Resultados4.png", "desc": "Fotorrejuvenecimiento médico que atenúa manchas solares, rojeces y daño solar en rostro o manos para recuperar un tono uniforme."},
        {"id": "microneedling-pdrn", "name": "Microneedling con PDRN de Salmón", "badge": "Regeneración Avanzada", "price": "$3,000 MXN", "img": "https://naramedspa.com/wp-content/uploads/2025/12/REJUVENECIMIENTO-ADN-de-salmon-1.png", "desc": "Microcanales dérmicos controlados combinados con polinucleótidos de ADN de salmón (PDRN) para cerrar poros y revitalizar la piel."},
        {"id": "soprano", "name": "Depilación Láser Tridiodo (Soprano Titanium)", "badge": "Elimina 90% del Vello", "price": "Zona $300* · Rostro $600 · Cuerpo $2,700", "pack": "6 ses.: Rostro $3,000 · Cuerpo $13,500", "img": "https://naramedspa.com/wp-content/uploads/2025/08/20250812_144522-scaled.jpg", "desc": "Rápido, cómodo y seguro para todo tipo de piel y vello (cuerpo completo, rostro o zona individual). Previene la foliculitis."},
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
        {"id": "gluteos", "name": "Relleno de Glúteos o Caderas sin Cirugía", "badge": "AH Otesaly · 2 × 20 ml", "price": "$10,300 MXN", "img": "https://naramedspa.com/wp-content/uploads/2024/10/RellenoGluteos2-1.png", "desc": "Aumenta el volumen, mejora la proyección y corrige depresiones ('hip dips') en glúteos y caderas con 2 jeringas de 20 ml c/u sin cirugía."},
        {"id": "tirzepatida", "name": "Control de Peso (Tirzepatida) y Quemador PB Serum", "badge": "Reducción de Tallas", "price": "Tirzepatida $5,500 · Quemador $3,200", "pack": "PB Serum 1 área: $3,200 MXN", "img": "https://naramedspa.com/wp-content/uploads/2025/08/PORTADA-Control-de-peso.png", "desc": "Programa supervisado con inyección de Tirzepatida ($5,500) para regular apetito y glucosa, o enzimas lipolíticas PB Serum ($3,200 por área)."},
        {"id": "peptidos-otesaly", "name": "Péptidos (Quemador de Grasa – Otesaly)", "badge": "5 Sesiones", "price": "$8,500 MXN", "pack": "Plan completo 5 sesiones", "img": "https://naramedspa.com/wp-content/uploads/2025/08/PORTADA-Control-de-peso.png", "desc": "Protocolo médico de 5 sesiones con péptidos biomiméticos quemadores de grasa Otesaly para disolver adiposidad localizada sin cirugía."},
        {"id": "acne", "name": "Control de Acné y Piel Grasa Facial", "badge": "PB Serum · 5 Sesiones", "price": "$3,700 MXN", "pack": "Equilibrium o Multivit (5 ses.)", "img": "https://naramedspa.com/wp-content/uploads/2025/09/Control-de-acne.png", "desc": "Planes de 5 sesiones con Enzimas PB Serum Equilibrium (acné) o Multivit (piel grasa) para controlar brotes, cerrar poros y renovar textura."},
        {"id": "melasma", "name": "Melasma (New Melan PRO) y Despigmentante Facial", "badge": "Protocolo Médico", "price": "Melasma $5,200 · Radiant $3,700", "pack": "PB Serum Radiant: 5 sesiones", "img": "https://naramedspa.com/wp-content/uploads/2025/08/PORTADA-Super-despigmentante.png", "desc": "Trata melasma profundo con New Melan PRO ($5,200) y manchas o pigmentación facial con 5 sesiones de Enzimas PB Serum Radiant ($3,700)."},
        {"id": "verrugas", "name": "Verrugas (Plasma Pen)", "badge": "Remoción Precisa", "price": "$2,900 MXN", "img": "https://naramedspa.com/wp-content/uploads/2025/09/Captura-de-pantalla-2025-09-17-114025.png", "desc": "Eliminación médica controlada de verrugas, acrocordones y lesiones benignas superficiales mediante tecnología Plasma Pen sin bisturí ni puntos."},
        {"id": "varices", "name": "Eliminación de Várices", "badge": "Piernas Impecables", "price": "$2,100 MXN", "img": "https://naramedspa.com/wp-content/uploads/2025/08/PORTADA-varices.png", "desc": "Elimina arañitas vasculares (telangiectasias) en pocas sesiones devolviendo uniformidad y estética a tus piernas."},
        {"id": "cuello-manos", "name": "Control Caída de Cabello (Serum – Otesaly)", "badge": "Capilar y Cuidado Integral", "price": "$1,500 MXN", "img": "https://naramedspa.com/wp-content/uploads/2024/09/Bioestimulacion-manos.png", "desc": "Aplicación capilar médica con Serum Otesaly para fortalecer el folículo, frenar la caída de cabello y revitalizar la densidad capilar."},
    ],
    video_embed="https://player.vimeo.com/video/1027023903?color=C9A46A&title=0&byline=0&portrait=0",
    video_caption="Video clínico real en Nara Med Spa sobre remodelación corporal, relleno de glúteos sin cirugía y protocolo anticelulitis."
)

build_service_subpage(
    "servicio-cosmetologia.html",
    "Cosmetología Clínica: Limpiezas Faciales, Masajes y Moldeo Corporal en Tijuana | Nara Med Spa",
    "Tratamientos cosmetológicos en Zona Río, Tijuana por Cosmetóloga Cosmiatra certificada: limpiezas faciales profundas, microdermoabrasión, cavitación, masajes reductivos y moldeo corporal.",
    "Cosmetología Clínica: Limpiezas Faciales, Masajes y Tratamientos Corporales",
    "Cosmetología Terapéutica · Cosmetóloga Cosmiatra Sherlyne González",
    "En Nara Med Spa la cosmetología clínica potencia y mantiene los resultados de la medicina estética. Todos nuestros faciales y terapias manuales inician con una valoración profesional de tu piel.",
    "piel_corporal",
    [
        {"id": "faciales", "name": "Faciales y Limpiezas (Básica, Premium y Especializados)", "badge": "10 Protocolos Faciales", "price": "Desde $600 · Limpieza Básica $1,300", "pack": "Premium $1,600 · Hidratante $2,100", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Fondo-faciales.png", "desc": "Limpieza básica ($1,300), premium con dermaplaning ($1,600), nutritivo ($900), rejuvenecedor ($900), luminoso ($1,200), acné ($1,000), hidratante ($2,100), dermaplaning ($600) y espalda ($900)."},
        {"id": "microdermoabrasion", "name": "Microdermoabrasión", "badge": "Renovación Cutánea", "price": "$500 MXN", "pack": "Ampolleta PDRN adicional: $300", "img": "assets/img/cabina-cosmetologia.webp", "img_pos": "center 42%", "desc": "Exfoliación mecánica controlada con punta de diamante que retira células muertas, afina poros, suaviza textura y deja la piel luminosa."},
        {"id": "tratamiento-despigmentante", "name": "Tratamiento Despigmentante por Área", "badge": "Tono Uniforme", "price": "$900 MXN", "pack": "Paq. 3 ses.: $2,500 MXN", "img": "https://naramedspa.com/wp-content/uploads/2025/08/PORTADA-Super-despigmentante.png", "desc": "Microdermoabrasión, peeling, mascarilla y aro de luz por área (axilas, entrepierna, cara, codos o rodillas) para aclarar manchas superficiales."},
        {"id": "desintoxicacion-ionica", "name": "Desintoxicación Iónica de Pies", "badge": "Terapia Alternativa", "price": "$500 MXN", "img": "assets/img/sala-espera-confort.webp", "img_pos": "center 55%", "desc": "Terapia relajante de baño iónico de pies que favorece la eliminación de toxinas, sensación de ligereza y bienestar integral."},
        {"id": "masajes", "name": "Masajes Manuales Terapéuticos y Relajantes", "badge": "11 Tipos de Masaje", "price": "Desde $600 · Relajante $1,300", "pack": "Craneofacial $800 · Linfático Brasileño $1,500", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Masajes-fondo.png", "desc": "Relajante ($1,300), craneofacial ($800), linfático ($1,300), brasileño ($1,500), piedras calientes ($1,300), sueco ($1,300), descontracturante ($1,300), deportivo ($600), velo de novia ($1,500), gota de lluvia ($1,100) y post quirúrgico ($1,300)."},
        {"id": "masaje-reductivo", "name": "Masaje Reductivo", "badge": "Moldeo Manual", "price": "$1,200 MXN", "pack": "Paq. 6 ses.: $6,700 MXN", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Masajes-fondo.png", "desc": "Cavitación, vacumterapia, radiofrecuencia, masaje manual y bombeo linfático diseñados para movilizar tejido adiposo y estilizar medidas."},
        {"id": "cavitacion", "name": "Cavitación", "badge": "Reducción sin Agujas", "price": "$500 MXN", "pack": "Paq. 6 ses.: $2,500 MXN", "img": "assets/img/cabina-cosmetologia.webp", "img_pos": "center 42%", "desc": "Ultrasonido estético de baja frecuencia no invasivo enfocado en eliminar grasa localizada en abdomen, cintura, brazos y muslos sin dolor."},
        {"id": "radiofrecuencia-corporal", "name": "Radiofrecuencia Corporal", "badge": "Reafirmación Corporal", "price": "$500 MXN", "pack": "Paq. 6 ses.: $2,500 MXN", "img": "assets/img/cabina-masajes.webp", "img_pos": "center 40%", "desc": "Calor terapéutico controlado que ayuda a producir colágeno y elastina con efecto reafirmante en abdomen, brazos y piernas."},
        {"id": "levantamiento-gluteos", "name": "Masaje Reductivo + Levantamiento de Glúteos", "badge": "Tonificación No Invasiva", "price": "$1,600 MXN", "pack": "Paq. 6 ses.: $9,000 MXN", "img": "https://naramedspa.com/wp-content/uploads/2024/10/RellenoGluteosss.png", "desc": "Cavitación, vacumterapia, lipoláser, radiofrecuencia, masaje manual y bombeo linfático para elevar y moldear el contorno glúteo sin cirugía."},
        {"id": "cintura-perfecta", "name": "Cintura Perfecta", "badge": "Definición de Silueta", "price": "$900 MXN", "pack": "Paq. 6 ses.: $4,900 MXN", "img": "https://naramedspa.com/wp-content/uploads/2024/10/RellenoGluteos2-1.png", "desc": "Cavitación, radiofrecuencia, lipoláser, masaje manual, bombeo linfático y vacumterapia enfocados en afinar y definir la cintura."},
        {"id": "anti-celulitico", "name": "Levantamiento de Glúteo + Anti Celulítico", "badge": "Piel Más Lisa", "price": "$1,200 MXN", "pack": "Paq. 6 ses.: $6,700 MXN", "img": "https://naramedspa.com/wp-content/uploads/2024/10/Celulitis.png", "desc": "Cavitación, vacumterapia, lipoláser, radiofrecuencia, masaje manual y bombeo linfático para atenuar la piel de naranja y tonificar."},
        {"id": "corporales", "name": "Combo Integral: Reductivo + Glúteos + Cintura", "badge": "Sin Agujas ni Cirugía", "price": "$2,500 MXN", "pack": "Paq. 6 ses.: $14,000 MXN", "img": "assets/img/cabina-masajes.webp", "img_pos": "center 40%", "desc": "Protocolo completo con cavitación, vacumterapia, lipoláser, radiofrecuencia, masaje manual y bombeo linfático para transformar tu silueta."},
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
            <div class="subpage-price-pill"><span>$2,300 MXN</span></div>
            <p>Coenzima esencial que impulsa la energía mitocondrial, mejora la claridad mental y función cognitiva, reduce la inflamación sistémica y favorece la reparación celular y del ADN.</p>
            <a href="https://api.whatsapp.com/send?phone=526632061157&text=Hola,%20quiero%20agendar%20Sueroterapia%20NAD+" target="_blank" rel="noopener" class="btn btn-primary">Agendar Suero NAD+ →</a>
          </div>
        </article>

        <article class="card reveal-up" id="glutation">
          <div class="card-img"><img src="https://naramedspa.com/wp-content/uploads/2026/01/closeup-iv-drip-chamber-scaled.jpg" alt="Suero Glutatión en Tijuana" /><span class="card-badge">Detox y Piel Luminosa</span></div>
          <div class="card-body">
            <h3>2. Sueroterapia Glutatión</h3>
            <div class="subpage-price-pill"><span>$1,800 MXN</span></div>
            <p>El antioxidante maestro del organismo: favorece la desintoxicación profunda del hígado, neutraliza radicales libres y contribuye al rejuvenecimiento y aclarado uniforme de la piel.</p>
            <a href="https://api.whatsapp.com/send?phone=526632061157&text=Hola,%20quiero%20agendar%20Sueroterapia%20Glutati%C3%B3n" target="_blank" rel="noopener" class="btn btn-primary">Agendar Suero Glutatión →</a>
          </div>
        </article>

        <article class="card reveal-up" id="power-boost">
          <div class="card-img"><img src="https://naramedspa.com/wp-content/uploads/2026/01/girl-doing-exercise-park-scaled.jpg" alt="Suero Power Boost Energía Tijuana" /><span class="card-badge">Energía y Rendimiento</span></div>
          <div class="card-body">
            <h3>3. Sueroterapia Power Boost</h3>
            <div class="subpage-price-pill"><span>$1,900 MXN</span></div>
            <p>Multivitamínico energético que impulsa tu rendimiento deportivo y laboral, favorece la regeneración neuronal y ayuda a aliviar síntomas de alergias estacionales.</p>
            <a href="https://api.whatsapp.com/send?phone=526632061157&text=Hola,%20quiero%20agendar%20Sueroterapia%20Power%20Boost" target="_blank" rel="noopener" class="btn btn-primary">Agendar Power Boost →</a>
          </div>
        </article>

        <article class="card reveal-up" id="vitamina-c">
          <div class="card-img"><img src="https://naramedspa.com/wp-content/uploads/2026/01/Sueroterapia-tijuana-1.jpg" alt="Megadosis Vitamina C Intravenosa en Tijuana Nara Med Spa" /><span class="card-badge">Inmunidad y Colágeno</span></div>
          <div class="card-body">
            <h3>4. Megadosis Vitamina C</h3>
            <div class="subpage-price-pill"><span>$1,900 MXN</span></div>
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
        <div class="eyebrow">✦ Organigrama y Especialistas Certificadas</div>
        <h2>Conoce al Equipo de Nara Med Spa</h2>
        <p>Un equipo integrado con dirección dedicada, medicina estética certificada, cosmetología, masoterapia, enfermería clínica y recepción cálida en cada visita.</p>
      </div>

      <div class="org-chart-strip reveal-up" aria-label="Organigrama oficial de Nara Med Spa">
        <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px;">
          <span style="font-size:0.74rem;font-weight:800;text-transform:uppercase;letter-spacing:0.08em;color:var(--gold-light);">✦ Organigrama Oficial · Nara Med Spa Tijuana</span>
          <span style="font-size:0.8rem;color:#F1E4E2;">6 integrantes dedicadas a tu cuidado y bienestar</span>
        </div>
        <div class="org-chart-grid">
          <div class="org-node is-director"><span>Dirección General</span><strong>Lic. Mónica Casillas · Directora</strong></div>
          <div class="org-node"><span>Medicina Estética · Céd. 11777648</span><strong>Dra. Stephanie Flores · Médico Estético</strong></div>
          <div class="org-node"><span>Cosmetología Clínica</span><strong>Sherlyne González · Cosmetóloga Cosmiatra</strong></div>
          <div class="org-node"><span>Masoterapia y Corporal</span><strong>Sherlyn Carballo · Masoterapeuta</strong></div>
          <div class="org-node"><span>Cuidados Clínicos y Sueroterapia IV</span><strong>Karen Rangel · Enfermera</strong></div>
          <div class="org-node"><span>Atención al Paciente</span><strong>Sara Aguirre · Recepcionista</strong></div>
        </div>
      </div>

      <div class="grid-3">
        <article class="card reveal-up">
          <div class="card-img portrait-team">
            <img src="assets/img/equipo-monica-casillas.webp" alt="Lic. Mónica Casillas Directora de Nara Med Spa" />
          </div>
          <div class="card-body">
            <span style="font-size:0.74rem;font-weight:800;color:var(--rose-deep);text-transform:uppercase;">Directora</span>
            <h3>Lic. Mónica Casillas</h3>
            <p>Directora de Nara Med Spa. Lidera la visión y experiencia integral de la clínica, brindando atención personalizada para que cada paciente exprese su verdadera esencia mediante protocolos seguros y trato cálido.</p>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img portrait-team">
            <img src="assets/img/equipo-dra-stephanie.webp" alt="Dra. Stephanie Flores Médico Estético en Nara Med Spa" />
          </div>
          <div class="card-body">
            <span style="font-size:0.74rem;font-weight:800;color:var(--rose-deep);text-transform:uppercase;">Médico Estético · CÉD. PROF. 11777648</span>
            <h3>Dra. Stephanie Flores</h3>
            <p>Médico General con Maestría en Medicina Estética y Regenerativa y más de 5 años de experiencia restaurando la belleza y salud con protocolos seguros y trato cálido y humano.</p>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img portrait-team">
            <img src="assets/img/equipo-sherline-gonzalez.webp" alt="Sherlyne González Cosmetóloga Cosmiatra en Nara Med Spa" />
          </div>
          <div class="card-body">
            <span style="font-size:0.74rem;font-weight:800;color:var(--rose-deep);text-transform:uppercase;">Cosmetóloga Cosmiatra</span>
            <h3>Sherlyne González</h3>
            <p>Cosmetóloga Cosmiatra apasionada por la estética, el cuidado de la piel y el bienestar integral. Especialista en tratamientos faciales, corporales y aparatología estética con protocolos personalizados que destacan tu belleza natural.</p>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img portrait-team">
            <img src="assets/img/equipo-sherlyn-carballo.webp" alt="Sherlyn Carballo Masoterapeuta en Nara Med Spa" />
          </div>
          <div class="card-body">
            <span style="font-size:0.74rem;font-weight:800;color:var(--rose-deep);text-transform:uppercase;">Masoterapeuta</span>
            <h3>Sherlyn Carballo</h3>
            <p>Masoterapeuta experta en técnicas de masaje terapéutico, relajante, linfático, post quirúrgico y estético corporal, combinando técnicas manuales y aparatología para liberar tensiones y armonizar tu cuerpo.</p>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img portrait-team">
            <img src="assets/img/equipo-karen-rangel.webp" alt="Karen Rangel Enfermera en Nara Med Spa" />
          </div>
          <div class="card-body">
            <span style="font-size:0.74rem;font-weight:800;color:var(--rose-deep);text-transform:uppercase;">Enfermera · Cuidados Clínicos y Sueroterapia IV</span>
            <h3>Karen Rangel</h3>
            <p>Enfermera especialista en cuidados clínicos y sueroterapia intravenosa. Acompaña procedimientos médicos y terapias de bienestar brindando calidez, seguridad y atención profesional en cada sesión.</p>
          </div>
        </article>

        <article class="card reveal-up">
          <div class="card-img portrait-team">
            <img src="assets/img/equipo-sara-aguirre.webp" alt="Sara Aguirre Recepcionista en Nara Med Spa" />
          </div>
          <div class="card-body">
            <span style="font-size:0.74rem;font-weight:800;color:var(--rose-deep);text-transform:uppercase;">Recepcionista · Atención al Paciente</span>
            <h3>Sara Aguirre</h3>
            <p>Recepcionista con más de 6 años de experiencia en el rubro médico estético. Coordina tu agenda y garantiza que desde tu llegada al Consultorio 101 vivas una experiencia amable, puntual y cálida.</p>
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
# 10. CATÁLOGO COMPLETO Y LISTA DE PRECIOS OFICIAL (servicios.html) — 82 CONCEPTOS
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
            price_str = s.get("price", "")
            pack_str = s.get("pack", "")
            wa_suffix = f" ({price_str})" if price_str else ""
            wa_msg = quote(f"Hola Nara Med Spa, me interesa agendar o cotizar: {s['title']}{wa_suffix}")
            search_blob = html_lib.escape(f"{s['title']} {label} {s['badge']} {price_str} {pack_str} {s['desc']} {s['keywords']}")
            price_block = ""
            if price_str:
                pack_badge = f'<span class="catalog-price-pack">{html_lib.escape(pack_str)}</span>' if pack_str else ""
                price_block = f"""
              <div class="catalog-price-row">
                <span class="catalog-price-main">{html_lib.escape(price_str)}</span>
                {pack_badge}
              </div>"""
            cards_html += f"""
            <article class="catalog-card" data-cat="{key}" data-search="{search_blob}">
              <div class="catalog-card-top">
                <span class="catalog-cat-tag">{html_lib.escape(label)}</span>
                <span style="font-size:0.72rem;font-weight:700;color:var(--text-muted);">{html_lib.escape(s['badge'])}</span>
              </div>
              <h3>{html_lib.escape(s['title'])}</h3>{price_block}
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
            <span class="eyebrow" style="margin-bottom:4px;">✦ {len(items)} Servicios con Precio Oficial</span>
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
      <div class="breadcrumb"><a href="index.html">Inicio</a> / Servicios y Lista de Precios</div>
      <div class="eyebrow" style="background:rgba(201,164,106,0.18);color:var(--gold-light);border-color:rgba(201,164,106,0.45);">✦ {total} Servicios y Paquetes con Precios Oficiales en MXN · Zona Río, Tijuana</div>
      <h1 style="max-width:860px;">Catálogo Completo de Servicios y Lista de Precios</h1>
      <p style="max-width:760px;">
        Consulta nuestra lista oficial de tratamientos de Medicina Estética, Rellenos Faciales (AH e.p.t.q.), Contorno de Ojos, Dérmicos y Corporales, Aparatología, Cosmetología Clínica, Sueroterapia IV y Paquetes Especiales. Filtra por categoría o busca por tratamiento al instante.
      </p>

      <div class="catalog-search-bar">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
        <input type="search" id="catalogSearchInput" placeholder="Buscar tratamiento, precio o síntoma (ej. verrugas, botox, marcaje, limpieza básica, picoláser, suero NAD+)…" autocomplete="off" aria-label="Filtrar catálogo de servicios" />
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
        <p style="margin-bottom:16px;font-size:0.9rem;">Intenta con palabras clave como <em>verrugas, botox, labios, melasma, picoláser, limpieza básica, microdermoabrasión</em> o <em>glutatión</em>.</p>
        <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;">
          <button type="button" id="catalogEmptyReset" class="btn btn-outline" style="padding:10px 20px;font-size:0.84rem;">Ver Todos los {total} Servicios</button>
          <a href="https://api.whatsapp.com/send?phone=526632061157&text=Hola%20Nara%20Med%20Spa,%20necesito%20asesor%C3%ADa%20para%20elegir%20el%20tratamiento%20ideal" target="_blank" rel="noopener" class="btn btn-gold" style="padding:10px 20px;font-size:0.84rem;">Consultar por WhatsApp →</a>
        </div>
      </div>

      <div style="margin-top:36px;padding:18px 22px;background:#fff;border:1px solid var(--border-soft);border-radius:16px;font-size:0.82rem;color:var(--text-muted);display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;">
        <span><strong>*Precios a partir de la cantidad mencionada.</strong> Todos los precios están expresados en pesos mexicanos (MXN) y pueden cambiar sin previo aviso.</span>
        <span>¿Buscas otro tratamiento médico o cosmetológico? <a href="contacto.html#agendar" style="color:var(--rose-deep);font-weight:700;">Pregúntanos aquí →</a></span>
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
write_page("conocenos.html", "Quiénes Somos, Organigrama y Equipo | Lic. Mónica Casillas y Dra. Stephanie Flores — Nara Med Spa Tijuana", "Conoce el organigrama oficial de Nara Med Spa en Zona Río, Tijuana: Lic. Mónica Casillas (Directora), Dra. Stephanie Flores (Médico Estético · Céd. Prof. 11777648), Sherlyne González, Sherlyn Carballo, Karen Rangel, Sara Aguirre y nuestras instalaciones en Torre Norte.", "conocenos", CONOCENOS_BODY)
write_page("blog.html", "Blog de Medicina Estética en Tijuana | PDRN, Labios, Rinomodelación y Botox — Nara Med Spa", "Artículos y guías médicas de Nara Med Spa Tijuana sobre ADN de salmón (PDRN), relleno de labios con ácido hialurónico, rinomodelación sin cirugía y toxina botulínica.", "blog", BLOG_BODY)
write_page("servicios.html", f"Catálogo Completo de Servicios y Lista de Precios ({len(SERVICE_CATALOG)}) | Nara Med Spa Tijuana", f"Lista oficial de precios en MXN y catálogo completo de {len(SERVICE_CATALOG)} tratamientos y paquetes vigentes de Nara Med Spa en Zona Río, Tijuana: medicina estética, rellenos, aparatología, cosmetología clínica y sueroterapia IV.", "servicios", build_servicios_body())

print("Actualizadas exitosamente las 15 paginas (incluyendo servicios.html) en:", OUT_DIR)
