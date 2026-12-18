"""Copia del sitio para publicar como Artefacto de Claude.
El visor de artefactos bloquea imágenes externas e iframes: este script
descarga las fotos de naramedspa.com (comprimidas a WebP), reescribe las
rutas y cambia los iframes (YouTube, Vimeo, mapa) por tarjetas que abren
el contenido en otra pestaña. No toca los HTML originales."""
import re, glob, os, io, hashlib, shutil, urllib.request
from PIL import Image
OUT = '_artefacto'; IMG = os.path.join(OUT, 'img'); os.makedirs(IMG, exist_ok=True)
local_webp = sorted(glob.glob(os.path.join('assets', 'img', '*.webp')))
if local_webp:
    LOCAL_IMG = os.path.join(OUT, 'assets', 'img')
    os.makedirs(LOCAL_IMG, exist_ok=True)
    for src_webp in local_webp:
        shutil.copy2(src_webp, os.path.join(LOCAL_IMG, os.path.basename(src_webp)))
# Solo las 14 páginas del sitio + auditoría (hay otros HTML en la carpeta que no son del sitio).
pages = ['index.html', 'auditoria.html', 'antes-y-despues.html', 'sueroterapia.html', 'conocenos.html',
         'blog.html', 'contacto.html'] + sorted(glob.glob('servicio-*.html'))
urls = set()
for f in pages:
    urls |= set(re.findall(r'https://naramedspa\.com/wp-content/[^"\'\\\s)]+', open(f, encoding='utf-8').read()))
mapa = {}
for u in sorted(urls):
    name = hashlib.md5(u.encode()).hexdigest()[:10] + '.webp'
    dest = os.path.join(IMG, name)
    if not os.path.exists(dest):
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
            im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=30).read()))
            im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
            im.thumbnail((1400, 1400)); im.save(dest, 'WEBP', quality=80)
        except Exception as e:
            print('FALLO', u, e); continue
    mapa[u] = 'img/' + name

def tarjeta(src):
    if 'openstreetmap' in src:
        href, txt = 'https://www.google.com/maps/search/?api=1&query=Torre+Norte+Av+Diego+Rivera+2368+Zona+Rio+Tijuana', 'Abrir mapa de Torre Norte, Consultorio 505'
    elif 'vimeo' in src:
        href, txt = 'https://vimeo.com/' + re.search(r'video/(\d+)', src).group(1), 'Ver video en Vimeo'
    else:
        href, txt = 'https://www.youtube.com/watch?v=' + src.rsplit('/', 1)[-1].split('?')[0], 'Ver video en YouTube'
    return ('<a href="%s" target="_blank" rel="noopener" style="display:flex;align-items:center;justify-content:center;'
            'gap:12px;width:100%%;height:100%%;min-height:220px;background:linear-gradient(135deg,#6B4346,#9C6868);'
            'color:#e9d3a6;font:600 15px/1.3 \'Plus Jakarta Sans\',sans-serif;text-decoration:none;border-radius:inherit">'
            '<span style="font-size:34px">&#9654;</span>%s</a>' % (href, txt))

for f in pages:
    t = open(f, encoding='utf-8').read()
    for u, p in mapa.items(): t = t.replace(u, p)
    t = re.sub(r'<iframe[^>]+src="([^"]+)"[^>]*>\s*</iframe>', lambda m: tarjeta(m.group(1)), t)
    # Video del hero: el iframe se arma al hacer clic; en el artefacto abre Vimeo en otra pestaña.
    t = re.sub(r"""onclick="this\.innerHTML='<iframe src=\\'https://player\.vimeo\.com/video/(\d+)[^"]*</iframe>'\"""",
               lambda m: """onclick="var a=document.createElement('a');a.href='https://vimeo.com/%s';a.target='_blank';a.rel='noopener';a.click()\"""" % m.group(1), t)
    open(os.path.join(OUT, f), 'w', encoding='utf-8').write(t)
tot = sum(os.path.getsize(os.path.join(IMG, x)) for x in os.listdir(IMG))
print(len(mapa), 'imagenes,', round(tot/1e6, 1), 'MB; iframes restantes:',
      sum(open(os.path.join(OUT, f), encoding='utf-8').read().count('<iframe') for f in pages))

# En el artefacto, el enlace a la auditoría abre el diagnóstico publicado aparte.
DIAG = 'https://claude.ai/artifact/Y8wd8th7ZQWSSneXJQ2iMS'
for f in pages:
    p = os.path.join(OUT, f); t = open(p, encoding='utf-8').read()
    t = t.replace('href="auditoria.html"', 'href="%s" target="_blank" rel="noopener"' % DIAG)
    open(p, 'w', encoding='utf-8').write(t)
# window.open falla para quien no es de la organización; se usa un enlace con clic.
for f in pages:
    p = os.path.join(OUT, f); t = open(p, encoding='utf-8').read()
    t = t.replace("window.open(`", "(u=>{const a=document.createElement('a');a.href=u;a.target='_blank';a.rel='noopener';a.click()})(`")
    open(p, 'w', encoding='utf-8').write(t)
