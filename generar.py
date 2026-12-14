"""Genera el sitio desde datos.json: python generar.py

Cada idioma de datos.json produce su index.html (es en la raíz, los demás en /<código>/).
Un enlace vacío ("url": "") se muestra como «Muy pronto», sin enlace.
"""
import json
from html import escape
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).parent
D = json.loads((RAIZ / "datos.json").read_text(encoding="utf-8"))
SITIO = D["sitio"]

CSS = """
:root{--fondo:#f4f6fa;--tarjeta:#ffffff;--borde:#dde3ee;--texto:#14213d;--suave:#5b6780;--acento:#b8892b}
*{box-sizing:border-box}
body{margin:0;background:var(--fondo);color:var(--texto);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main{max-width:560px;margin:0 auto;padding:32px 16px 48px}
header{text-align:center}
.foto{width:128px;height:128px;border-radius:50%;border:3px solid var(--acento);object-fit:cover}
h1{font-size:1.6rem;margin:12px 0 4px}
.bio{margin:0}
.marca{margin:6px 0 0;color:var(--acento);font-weight:600;font-size:.95rem}
h2{font-size:.85rem;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);margin:36px 0 12px}
.item{scroll-margin-top:16px;display:flex;gap:16px;background:var(--tarjeta);border:1px solid var(--borde);border-radius:14px;padding:14px;margin-bottom:12px}
.item img{width:96px;height:auto;border-radius:8px;flex:none;align-self:flex-start}
.item>div{min-width:0}
.item h3{margin:0 0 4px;font-size:1.05rem;line-height:1.3}
.item p{margin:0 0 10px;color:var(--suave);font-size:.92rem}
.botones{display:flex;flex-wrap:wrap;gap:8px}
.btn{display:inline-block;padding:8px 14px;border-radius:999px;background:var(--c,var(--acento));color:var(--t,#fff);text-decoration:none;font-weight:600;font-size:.9rem}
.btn:hover,.btn:focus-visible{filter:brightness(1.08);outline:2px solid var(--texto);outline-offset:2px}
.pronto{display:inline-block;padding:8px 14px;border-radius:999px;border:1px dashed var(--borde);color:var(--suave);font-size:.9rem}
.redes{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}
.redes .btn,.redes .pronto{text-align:center}
.idiomas{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;margin:8px 0 12px}
.idioma{padding:3px 10px;border-radius:999px;border:1px solid var(--borde);font-size:.8rem;color:var(--texto);text-decoration:none;background:var(--tarjeta)}
a.idioma:hover{border-color:var(--acento)}
.idioma.actual{background:#14213d;border-color:#14213d;color:#fff;font-weight:600}
.pronto-idioma{color:#9aa3b5;border-style:dashed;background:transparent}
footer{text-align:center;color:var(--suave);font-size:.8rem;margin-top:24px}
@media (max-width:420px){.item img{width:80px}}
"""

# Color de cada marca (fondo del botón, letra). Se elige por la palabra que aparece en el texto del botón.
MARCAS = {
    "hotmart": ("#f04e23", "#fff"), "udemy": ("#a435f0", "#fff"), "amazon": ("#ff9900", "#111"),
    "spotify": ("#1db954", "#fff"), "telegram": ("#26a5e4", "#fff"), "youtube": ("#ff0000", "#fff"),
    "tiktok": ("#000", "#fff"), "instagram": ("linear-gradient(45deg,#f09433,#dc2743,#bc1888)", "#fff"),
    "facebook": ("#1877f2", "#fff"), "linkedin": ("#0a66c2", "#fff"), "threads": ("#000", "#fff"),
    "x": ("#000", "#fff"),
}


def color(texto):
    palabras = texto.lower().split()
    for marca, (c, t) in MARCAS.items():
        if marca in palabras:
            return f' style="--c:{c};--t:{t}"'
    return ""


def boton(b, pronto):
    if not b["url"]:
        return f'<span class="pronto">{escape(b["texto"])} · {escape(pronto)}</span>'
    return f'<a class="btn" href="{escape(b["url"])}"{color(b["texto"])} rel="noopener">{escape(b["texto"])}</a>'


def alto(imagen, ancho):
    """Alto de la imagen mostrada a `ancho` px (para que la página no salte mientras carga)."""
    w, h = Image.open(RAIZ / imagen).size
    return round(ancho * h / w)


def items(lista, pronto, prefijo):
    out = []
    for it in lista:
        botones = "".join(boton(b, pronto) for b in it["botones"])
        # El ancla (p. ej. "curso", "despertar", "angustia") deja enlazar a la tarjeta: michael7x.s.gy/links#despertar
        ancla = f' id="{escape(it["ancla"])}"' if it.get("ancla") else ""
        out.append(
            f'<article class="item"{ancla}><img src="{prefijo}{it["imagen"]}" alt="{escape(it["titulo"])}" '
            f'width="96" height="{alto(it["imagen"], 96)}" loading="lazy"><div><h3>{escape(it["titulo"])}</h3><p>{escape(it["texto"])}</p>'
            f'<div class="botones">{botones}</div></div></article>')
    return "\n".join(out)


def pagina(cod, L):
    prefijo = "" if L["ruta"] == "/" else "../"
    url = SITIO + L["ruta"]
    alternos = "\n".join(
        f'<link rel="alternate" hreflang="{c}" href="{SITIO}{x["ruta"]}">' for c, x in D["idiomas"].items())
    alternos += f'\n<link rel="alternate" hreflang="x-default" href="{SITIO}/">'
    redes = "".join(boton({"texto": r["nombre"], "url": r["url"]}, L["pronto"]) for r in D["redes"])
    # Los 8 idiomas siempre visibles; los que aún no tienen página salen en gris, sin enlace.
    chips = []
    for c, nombre in D["lista_idiomas"]:
        if c == cod:
            chips.append(f'<span class="idioma actual" lang="{c}" aria-current="page">{nombre}</span>')
        elif c in D["idiomas"]:
            chips.append(f'<a class="idioma" href="{prefijo}{D["idiomas"][c]["ruta"].lstrip("/")}" hreflang="{c}" lang="{c}">{nombre}</a>')
        else:
            chips.append(f'<span class="idioma pronto-idioma" lang="{c}">{nombre}</span>')
    selector = f'<nav class="idiomas" aria-label="{escape(L.get("etiqueta_idiomas", "Idiomas"))}">' + "".join(chips) + "</nav>"
    # Datos para Google: Michael (Person), sus libros (Book, en workExample: no dice que sea el único autor)
    # y sus cursos (Course). La url de cada libro o curso es la de su primer botón.
    def primera_url(it):
        return next((b["url"] for b in it["botones"] if b["url"]), url)
    persona = {
        "@type": "Person", "@id": SITIO + "/#michael", "name": D["nombre"], "url": url,
        "image": SITIO + "/" + D["foto"], "description": L["bio"],
        "sameAs": [r["url"] for r in D["redes"] if r["url"]],
        "workExample": [
            {"@type": "Book", "name": it["titulo"], "description": it["texto"], "inLanguage": cod,
             "image": SITIO + "/" + it["imagen"], "url": primera_url(it)}
            for it in L.get("libros", [])],
    }
    cursos = [
        {"@type": "Course", "name": it["titulo"], "description": it["texto"], "inLanguage": cod,
         "image": SITIO + "/" + it["imagen"], "url": primera_url(it),
         "provider": {"@type": "Person", "@id": SITIO + "/#michael", "name": D["nombre"]}}
        for it in L.get("cursos", [])]
    podcasts = [
        {"@type": "PodcastSeries", "name": it["titulo"], "description": it["texto"], "inLanguage": cod,
         "image": SITIO + "/" + it["imagen"], "url": primera_url(it),
         "author": {"@type": "Person", "@id": SITIO + "/#michael", "name": D["nombre"]}}
        for it in L.get("podcasts", [])]
    ld = {"@context": "https://schema.org", "@graph": [persona] + cursos + podcasts}
    otros_locales = "".join(
        f'\n<meta property="og:locale:alternate" content="{x["locale"]}">' for c, x in D["idiomas"].items() if c != cod)
    # La frase de marca es opcional (quitada en español el 06/12/2026).
    marca = f'<p class="marca">{escape(L["marca"])}</p>\n' if L.get("marca") else ""
    secciones = ""
    if L.get("cursos"):
        secciones += f'<h2>{escape(L["seccion_cursos"])}</h2>\n{items(L["cursos"], L["pronto"], prefijo)}\n'
    if L.get("libros"):
        secciones += f'<h2>{escape(L["seccion_libros"])}</h2>\n{items(L["libros"], L["pronto"], prefijo)}\n'
    if L.get("podcasts"):
        secciones += f'<h2>{escape(L["seccion_podcast"])}</h2>\n{items(L["podcasts"], L["pronto"], prefijo)}\n'
    return f"""<!doctype html>
<html lang="{cod}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(L["titulo"])}</title>
<meta name="description" content="{escape(L["descripcion"])}">
<link rel="canonical" href="{url}">
{alternos}
<link rel="icon" href="{prefijo}favicon.png">
<link rel="apple-touch-icon" href="{prefijo}apple-touch-icon.png">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="{escape(D["nombre"])}">
<meta property="og:locale" content="{L["locale"]}">{otros_locales}
<meta property="og:title" content="{escape(L["titulo"])}">
<meta property="og:description" content="{escape(L["descripcion"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITIO}/{D["foto"]}">
<meta property="og:image:alt" content="{escape(D["nombre"])}">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<main>
<header>
<img class="foto" src="{prefijo}{D["foto"]}" alt="{escape(D["nombre"])}" width="128" height="128">
<h1>{escape(D["nombre"])}</h1>
{selector}
<p class="bio">{escape(L["bio"])}</p>
{marca}</header>
{secciones}<h2>{escape(L["seccion_redes"])}</h2>
<div class="redes">{redes}</div>
<footer>© {escape(D["nombre"])}</footer>
</main>
</body>
</html>
"""


urls = []
for cod, L in D["idiomas"].items():
    destino = RAIZ / L["ruta"].strip("/") / "index.html" if L["ruta"] != "/" else RAIZ / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(pagina(cod, L), encoding="utf-8")
    urls.append(SITIO + L["ruta"])
    print("ok", destino.relative_to(RAIZ))

(RAIZ / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
(RAIZ / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITIO}/sitemap.xml\n", encoding="utf-8")
