# Manual de Identidad de Marca, Paleta de Color, Voz y Tono — Nara Med Spa (`naramedspa.com`)

Este documento concentra el ADN visual y verbal extraído directamente del código CSS (`post-8.css`, `post-7.css`), recursos gráficos y textos publicados en el sitio actual de **Nara Med Spa** (`https://naramedspa.com/`).

---

## 1. Paleta de Colores Oficial (Extraída del CSS y Activos Gráficos)

### Colores Primarios de Marca
| Rol en el Sitio Actual | Nombre del Tono | Código HEX | RGB | Dónde lo usan actualmente |
| :--- | :--- | :--- | :--- | :--- |
| **Primario de Marca (Fondo / Identidad)** | **Rosa Viejo / Malva Empolvado** | `#BF8A8E` | `rgb(191, 138, 142)` | Fondos principales de secciones, menú lateral (*off-canvas*), bloques de bienvenida y texturas de marca. |
| **Acento Principal / Vino Terracota** | **Terracota / Rosa Quemado** | `#BC5D54` | `rgb(188, 93, 84)` | Bordes, acentos de encabezados, líneas divisorias y elementos destacados. |
| **Acento Secundario / Malva Profundo** | **Malva Oscuro** | `#9C6868` | `rgb(156, 104, 104)` | Sombras de bloques, fondos secundarios y contraste sobre rosa claro. |
| **Fondo Cálido / Botones** | **Arena / Beige Cálido** | `#E4E3D3` | `rgb(228, 227, 211)` | Fondo de los botones de tratamientos (`.png`), plecas suaves y fondos de transición. |

### Colores Secundarios y de Apoyo
| Rol | Nombre del Tono | Código HEX | RGB | Uso detectado |
| :--- | :--- | :--- | :--- | :--- |
| **Rosa Pastel / Luz** | **Blush / Rosa Suave** | `#FFE5E5` | `rgb(255, 229, 229)` | Fondos suaves y detalles femeninos. |
| **Rosa Medio** | **Coral Rosado** | `#DA8181` | `rgb(218, 129, 129)` | Gradientes y detalles gráficos en banners. |
| **Rosa Intenso** | **Magenta Suave** | `#CC6991` | `rgb(204, 105, 145)` | Acentos puntuales en gráficos promocionales. |
| **Metálico de Marca** | **Oro / Champagne Dorado** | `#C9A46A` *(en PNGs)* | `rgb(201, 164, 106)` | Logotipo oficial (`Nara_logo_horizontal_gold.png`), sello circular y botón dorado de *"Agenda tu cita"*. |

### Colores Neutros y Tipográficos
| Rol | Nombre del Tono | Código HEX | Uso detectado |
| :--- | :--- | :--- | :--- |
| **Neutro Cálido / Topo** | **Gris Topo (Taupe)** | `#847C74` | Subtítulos, bordes suaves y textos secundarios. |
| **Texto Cuerpo** | **Gris Carbón Medio** | `#707070` / `#7A7A7A` | Párrafos descriptivos de tratamientos. |
| **Texto Oscuro / Fondo Footer** | **Negro Cálido / Carbón** | `#101010` / `#000000` | Títulos oscuros y contraste fuerte. |
| **Blanco Puro** | **Blanco** | `#FFFFFF` | Títulos sobre fondos `#BF8A8E` y tarjetas. |

---

## 2. Tipografía y Sistema Editorial

En sus hojas de estilo de Google Fonts y Elementor utilizan dos familias principales que definen su personalidad:

1. **Tipografía Principal (Títulos, Navegación y Cuerpo): `Montserrat`**
   * **Pesos usados:** `400 (Regular)`, `500 (Medium)`, `600 (SemiBold)` y `700 (Bold)`.
   * **Estilo:** Sans-serif geométrica, limpia, moderna y femenina. La usan con espaciado entre letras amplio (`letter-spacing`) y mayúsculas sostenidas en categorías como `MEDICINA ESTÉTICA`, `APARATOLOGÍA`, `COSMETOLOGÍA` y `SUEROTERAPIA`.
2. **Tipografía Decorativa / Emocional (Acentos y Frases): `Moon Dance`**
   * **Estilo:** Script / Caligráfica manuscrita suave.
   * **Uso:** Para dar el toque de *"boutique spa"*, cercanía femenina y firmas o frases cortas emocionales.
3. *(Nota técnica: en partes sin configurar del tema Astra/Elementor se les escapó `Roboto` y `Roboto Slab`, que son fuentes por defecto del constructor y no de la marca).*

---

## 3. Diseño de Marca e Identidad Visual

### Logotipo y Símbolos
* **Nombre de marca:** Usan indistintamente **`NARA MED SPA`** y **`Nara Medical Spa`**.
* **Símbolo / Isotipo:** Una **flor de loto / silueta botánica minimalista de líneas finas** que representa renovación, armonía, pureza y belleza natural, acompañada de la palabra **NARA** en tipografía serif/sans estilizada de trazo fino y el descriptor `MEDICAL SPA` debajo.
* **Variantes del logo en su servidor:**
  1. **Versión Horizontal Dorada:** `Nara_logo_horizontal_gold.png` (la más elegante y representativa).
  2. **Versión Horizontal Blanca:** Para fondos oscuros o sobre el fondo rosa viejo `#BF8A8E`.
  3. **Sello Circular:** Emblema redondo con el isotipo al centro para marcas de agua en fotos de Antes y Después.

### Estilo Fotográfico y Dirección de Arte
* **Fotografía de Equipo humano y real:** Evitan las fotos de stock genéricas en su portada; muestran a la **Dra. Stephanie Flores** y a todo su equipo real (Leticia, Mónica y Sarita) uniformadas en tonos clínicos (blanco, negro y acentos sobrios) dentro de las instalaciones reales de Torre Norte.
* **Evidencia clínica directa (Antes y Después):** Fotografías cuadradas (`1:1`) con fondo oscuro o neutro, encuadres cerrados en la zona tratada (labios, perfil nasal, tercio superior, mandíbula, ojeras) y el sello de Nara.
* **Texturas:** Usan fondos con textura tipo **papel suave / estuco / mármol rosado y beige** (`Nara-texture-scaled.jpg`) para evitar que la clínica se sienta fría u hospitalaria, buscando que se sienta como un **spa médico cálido y acogedor**.

---

## 4. Voz, Tono y Personalidad Verbal de la Marca

### Arquetipo de Marca
* **El Cuidador + El Esteta (Cálido, Médico-Confiable y Accesible):**
  Nara Med Spa no habla como un hospital frío ni como una clínica inalcanzable o elitista; habla como **una doctora joven, experta y súper cálida que te acompaña como amiga y especialista**.

### Atributos de la Voz
1. **Cálida y Hospitalaria:** Repiten constantemente los conceptos de *"atención cálida"*, *"trato humano"*, *"armonía"*, *"tranquilidad"* y *"sentirte en confianza"*.
2. **Empoderadora desde lo Natural (De adentro hacia afuera):** Su filosofía central no es "cambiarte la cara", sino **"Exteriorizar tu belleza interior"** y **"expresar nuestra verdadera esencia"** sin necesidad de cirugía.
3. **Didáctica y Transparente:** Explican cada procedimiento sin tecnicismos intimidantes (ej. explican qué es la toxina botulínica o el ácido hialurónico en palabras sencillas para pacientes que van por primera vez).
4. **Respaldada pero Accesible en Precio:** Subrayan dos pilares de confianza racional:
   * **Seguridad médica:** *"Médico estético certificado (Céd. Prof. 11777648)"*, *"Cosmetóloga licenciada"*, *"Productos certificados por la Secretaría de Salud – COFEPRIS"*.
   * **Accesibilidad económica:** *"Los mejores precios del rubro médico en Tijuana"* / *"calidez, calidad y sobre todo, un excelente precio"*.

### Tono de Comunicación
* **Cercano y en segunda persona (`Tú`):** Hablan directamente al paciente (*"Tu belleza en manos expertas"*, *"¡Coméntanos tus objetivos de belleza! Queremos acompañarte en todo momento"*, *"Obtén el tipo de labios que tú deseas"*).
* **Entusiasta y positivo:** Usan signos de exclamación frecuentes para invitar a perder el miedo a los procedimientos estéticos (*"¡Resultados sin cirugías!"*, *"¡Conoce más sobre estos procedimientos y mira los resultados de nuestros pacientes!"*, *"¡Siéntete en confianza!"*).
* **Inclusivo (Mujeres y Hombres):** Aunque la estética visual es suave y femenina (rosa malva y beige), en los textos de tratamientos (como mentón, marcaje mandibular, lifting, toxina y control de cabello) especifican explícitamente que son **tanto para hombres como para mujeres**.

---

## 5. Frases Clave y Eslóganes Reales de Nara Med Spa (Copy Bank)

* **Eslogan Principal:** *"Tu belleza en manos expertas"*
* **Manifiesto / Subtítulo:** *"Exterioriza tu belleza interior"*
* **Promesa Comercial:** *"¡Resultados sin cirugías!"*
* **Propuesta de Valor Integral:** *"Te ofrecemos un servicio completo; donde la medicina estética y cosmetología se complementan para obtener los resultados que tú deseas."*
* **Filosofía Nara:** *"Nara Medical Spa se encarga de brindarte un servicio con calidez, calidad y sobre todo, un excelente precio."*
* **Llamado a la Confianza:** *"¡Coméntanos tus objetivos de belleza! Queremos acompañarte en todo momento."*
