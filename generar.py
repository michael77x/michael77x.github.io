"""Genera el sitio desde datos.json: python generar.py

Cada idioma de datos.json produce su index.html (es en la raíz, los demás en /<código>/).
Un enlace vacío ("url": "") se muestra como «Muy pronto», sin enlace.
"""
import json
import re
from html import escape
from pathlib import Path
from xml.etree import ElementTree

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

# Incluir el contorno en el HTML evita que la animación se adelante a la descarga del logo.
LOGO = ElementTree.parse(RAIZ / "img/logo-blanco.svg").getroot()
CONTORNO = LOGO.find("{http://www.w3.org/2000/svg}path").attrib["d"]

CSS_FIRMA = """
.perfil{position:relative;width:128px;height:128px;margin:auto}
.foto{display:block}
.firma{width:100%;height:100%;border-radius:50%;border:3px solid var(--acento)}
.sello{position:absolute;right:-3px;bottom:0;width:44px;height:44px;border:3px solid var(--fondo);border-radius:50%}
.firma{display:none}
@media (prefers-reduced-motion:no-preference){
  .perfil{--pausa:.5s;--dibujo:1.8s;--foto:calc(var(--pausa) + var(--dibujo) + .7s)}
  .perfil:not(:has(.sello)) :is(.firma,.firma mask path,.firma rect){animation-play-state:paused}
  .firma{display:block;position:absolute;inset:0;background:var(--texto);pointer-events:none;animation:revelar .6s var(--foto) ease both}
  .firma mask path{stroke-dasharray:1;animation:dibujar var(--dibujo) var(--pausa) ease-in-out both}
  .firma rect{animation:cruce var(--dibujo) var(--pausa) step-end both}
  .sello{animation:aparecer .45s calc(var(--foto) + .15s) ease-out both}
}
@keyframes dibujar{from{stroke-dashoffset:1;opacity:0}1%{opacity:1}to{stroke-dashoffset:0}}
@keyframes cruce{0%{opacity:1}69%,100%{opacity:0}}
@keyframes revelar{from{opacity:1}to{opacity:0}}
@keyframes aparecer{from{opacity:0;transform:scale(.75)}to{opacity:1;transform:scale(1)}}
"""

# Color de cada marca (fondo del botón, letra). Se elige por la palabra que aparece en el texto del botón.
MARCAS = {
    "hotmart": ("#f04e23", "#fff"), "udemy": ("#a435f0", "#fff"), "amazon": ("#ff9900", "#111"),
    "spotify": ("#1db954", "#fff"), "telegram": ("#26a5e4", "#fff"), "youtube": ("#ff0000", "#fff"),
    "tiktok": ("#000", "#fff"), "instagram": ("linear-gradient(45deg,#f09433,#dc2743,#bc1888)", "#fff"),
    "facebook": ("#1877f2", "#fff"), "linkedin": ("#0a66c2", "#fff"), "threads": ("#000", "#fff"),
    "x": ("#000", "#fff"),
    "guía": ("#6f42c1", "#fff"),  # el morado del ícono de GitHub Desktop, para el botón de la guía de GitHub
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
    # "color" en datos.json (fondo, letra) gana sobre MARCAS: para un botón sin marca propia, como el de la guía de IA.
    estilo = f' style="--c:{b["color"][0]};--t:{b["color"][1]}"' if b.get("color") else color(b["texto"])
    return f'<a class="btn" href="{escape(b["url"])}"{estilo} rel="noopener">{escape(b["texto"])}</a>'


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
        "image": SITIO + "/" + D["logo"], "description": L["bio"],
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
    # Guías gratis (solo en español por ahora): /github/, la del reel 22.
    if L.get("guias"):
        secciones += f'<h2>{escape(L["seccion_guias"])}</h2>\n{items(L["guias"], L["pronto"], prefijo)}\n'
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
<meta property="og:image" content="{SITIO}/{D["logo"]}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1024">
<meta property="og:image:height" content="1024">
<meta property="og:image:alt" content="{escape(D["nombre"])}">
<meta name="twitter:card" content="summary">
<meta name="twitter:image" content="{SITIO}/{D["logo"]}">
<meta name="twitter:image:alt" content="{escape(D["nombre"])}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}{CSS_FIRMA}</style>
</head>
<body>
<main>
<header>
<div class="perfil">
<img class="foto" src="{prefijo}{D["foto"]}" alt="{escape(D["nombre"])}" width="128" height="128">
<svg class="firma" aria-hidden="true" viewBox="-24 -18 260 260">
  <defs><path id="logo" d="{CONTORNO}" fill="white"/></defs>
  <mask id="trazo" maskUnits="userSpaceOnUse" x="20" y="28" width="172" height="168" style="mask-type:luminance">
    <path pathLength="1" fill="none" stroke="white" stroke-width="16" stroke-linecap="round"
      d="M36 176 C64 182 94 171 100 154 S110 102 112 84 C116 29 53 34 48 66 S94 84 132 85 Q178 86 176 46"/>
    <!-- Oculta los lados del cruce hasta que llegue el trazo horizontal. -->
    <g fill="black" transform="rotate(5 112 86)">
      <rect x="95" y="77" width="11.5" height="18"/>
      <rect x="117.5" y="77" width="11" height="18"/>
    </g>
  </mask>
  <use href="#logo" mask="url(#trazo)"/>
</svg>
<img class="sello" src="{prefijo}{D["logo"]}" alt="" width="44" height="44">
</div>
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

# Guías paso a paso (solo en español). El contenido está en _guias/<nombre>.html y se escribe en /<nombre>/.
CSS_GUIA = """
/* La guía usa los colores de GitHub (Primer), no la paleta del sitio (Michael, 15/12/2026). */
body.guia{--fondo:#f6f8fa;--tarjeta:#ffffff;--borde:#d0d7de;--texto:#1f2328;--suave:#59636e;--acento:#0969da;background:#eaeef2}
body.guia main{padding-top:12px}
.guia-cabecera{background:#0d1117;color:#fff;border-radius:12px;padding:12px 16px}
.guia-cabecera h1{font-size:1.1rem;line-height:1.3;margin:0 0 2px}
.guia-cabecera p{margin:0;font-size:.85rem;color:#c9d1d9}
.guia-cabecera .importante{margin-top:6px;font-weight:700;color:#ffdf5d}
.paso{scroll-margin-top:16px;background:var(--tarjeta);border:1px solid var(--borde);border-top:5px solid #6f42c1;border-radius:12px;padding:18px;margin-top:20px;box-shadow:0 1px 3px rgba(31,35,40,.08)}
.num{display:inline-block;background:#6f42c1;color:#fff;border-radius:999px;padding:2px 12px;font-size:.8rem;font-weight:600}
.paso h2{font-size:1.2rem;letter-spacing:0;text-transform:none;color:var(--texto);margin:8px 0 6px}
.paso p{margin:0 0 12px;color:var(--suave)}
.paso a{color:var(--texto)}
.boton-nombre{font-weight:700;color:var(--texto);white-space:nowrap}
.ventana{margin:16px 0 6px;border:2px solid #d0d7de;border-radius:12px;overflow:hidden;background:#fff;box-shadow:0 4px 12px rgba(31,35,40,.08)}
.direccion{display:flex;align-items:center;gap:10px;background:#eef1f6;padding:8px 12px;font-size:.78rem;color:var(--suave)}
.puntos{display:flex;gap:5px}.puntos i{width:9px;height:9px;border-radius:50%;background:#c9d1df}
.url{flex:1;background:#fff;border-radius:999px;padding:2px 12px}
.direccion b{color:var(--texto);font-weight:600}
.barra{display:flex;align-items:center;gap:12px;padding:12px 14px 34px;border-bottom:1px solid #e6e9ef}
.gh{font-weight:700;color:#8b93a3;font-size:.95rem}
.opciones{flex:1;display:flex;gap:8px}.opciones i{width:42px;height:8px;background:#e3e7ee;border-radius:4px}
.marcado{outline:3px solid var(--acento);outline-offset:4px;border-radius:6px;animation:latido 1.6s ease-in-out infinite}
@keyframes latido{50%{outline-offset:7px}}
@media (prefers-reduced-motion:reduce){.marcado{animation:none}}
.flecha{position:absolute;right:-2px;top:calc(100% + 12px);font-size:.72rem;font-weight:700;color:var(--acento);white-space:nowrap}
.flecha::before{content:"▲";display:block;text-align:right;margin-right:22px;line-height:1}
.linea{height:14px;background:#cfd5df;border-radius:4px;margin:0 auto 8px}
@media (max-width:420px){.opciones{display:none}}
.registro{display:flex;min-height:220px}
.lado{width:42%;background:#1f2328;opacity:.25;padding:40px 16px}
.lado .linea{background:#fff;width:80%}.lado .corta{width:55%}
.formulario{flex:1;padding:22px 18px 40px}
.linea.titulo{width:45%;margin:0 0 16px;opacity:.5}
.boton-claro{position:relative;display:block;border:1px solid #cfd5df;background:#f6f8fa;border-radius:6px;padding:8px;text-align:center;font-size:.85rem;font-weight:600;color:#1f2328;min-height:36px}
.boton-claro .g{color:#4285f4;margin-right:4px}
.formulario .flecha{right:6px}
.gris{opacity:.35;display:grid;gap:8px;margin-top:40px}
.gris .boton-claro{margin-top:0}
.caja{height:30px;border:1px solid #cfd5df;border-radius:6px}
.verde{height:32px;background:#1f883d;border-radius:6px}
@media (max-width:420px){.lado{display:none}}
.google{padding:14px 16px 40px}
.google-titulo{font-size:.82rem;color:#5f6368;padding-bottom:10px;border-bottom:1px solid #e6e9ef}
.google-cuerpo{display:flex;gap:16px;padding-top:18px}
.lado-g{width:38%;opacity:.35;padding-top:20px}
.lado-g .corta{width:55%;margin-left:0}.lado-g .linea{margin-left:0}
.google-form{flex:1}
.campo-g{position:relative;display:block;border:1px solid #747775;border-radius:4px;padding:10px;font-size:.8rem;color:#5f6368}
.google-botones{display:flex;align-items:center;justify-content:flex-end;gap:12px;margin-top:46px}
.gris-txt{width:60px;height:10px;background:#e3e7ee;border-radius:4px}
.siguiente{position:relative;background:#0b57d0;color:#fff;font-weight:600;font-size:.85rem;padding:7px 16px;border-radius:999px}
.siguiente.marcado{border-radius:999px}
.campo-g .flecha,.siguiente .flecha{right:0}
@media (max-width:420px){.lado-g{display:none}}
.descarga{text-align:center;padding:28px 18px 46px}
.gris-bloque{opacity:.35;margin-bottom:18px}
.boton-verde{position:relative;display:inline-block;background:#1f883d;color:#fff;font-weight:700;font-size:.85rem;padding:8px 16px;border-radius:6px}
.descarga .flecha{right:50%;transform:translateX(50%)}
.descarga .flecha::before{text-align:center;margin:0}
.etiqueta-campo{display:block;font-size:.75rem;font-weight:600;color:#1f2328;margin:14px 0 4px}
.campo-usuario{position:relative;display:block;border:1px solid #1f883d;border-radius:6px;padding:6px 10px;font-size:.85rem;color:#1f2328}
.boton-negro{position:relative;display:block;background:#1f2328;color:#fff;text-align:center;font-weight:700;font-size:.85rem;padding:8px;border-radius:6px;margin-top:10px}
.titulo-app{background:#eef1f6;padding:8px 12px}
.app-cuerpo{display:flex;min-height:190px}
.app-texto{flex:1;padding:18px 16px 46px}
.app-h{margin:0 0 10px!important;font-size:1.05rem;color:#1f2328!important}
.app-botones{display:flex;align-items:center;gap:10px;margin-top:16px}
.boton-azul{position:relative;background:#0969da;color:#fff;font-weight:600;font-size:.8rem;padding:6px 12px;border-radius:6px;white-space:nowrap}
.app-botones .flecha{right:auto;left:0}.app-botones .flecha::before{text-align:left;margin:0 0 0 22px}
.app-dibujo{width:34%;background:#2d3b45;opacity:.35}
.autorizar{text-align:center;padding:20px 18px 46px}
.autorizar .gris{max-width:260px;margin-left:auto;margin-right:auto}
.autorizar-botones{display:flex;justify-content:center;gap:10px;margin-top:14px}
@media (max-width:420px){.app-dibujo{display:none}}
.app-enlace{margin:16px 0 0!important;font-size:.8rem;color:#59636e!important}
.enlace-azul{position:relative;margin-left:8px;color:#0969da;font-weight:600;text-decoration:underline;padding:2px 4px}
.app-enlace .flecha{right:auto;left:0}.app-enlace .flecha::before{text-align:left;margin:0 0 0 30px}
.menu-app{display:flex;gap:4px;background:#eef1f6;padding:6px 8px;font-size:.8rem;color:#8b93a3}
.menu-app span{padding:2px 8px;border-radius:4px}
.menu-activo{background:#d0d7de;color:#1f2328;font-weight:600}
.app-fondo{background:#e3e7ee;padding:14px 14px 18px}
.desplegable{background:#fff;border:1px solid #d0d7de;border-radius:6px;max-width:240px;padding:8px 8px 14px;box-shadow:0 6px 16px rgba(31,35,40,.12)}
.opcion-menu{position:relative;display:block;background:#0969da;color:#fff;font-size:.85rem;font-weight:600;padding:6px 10px;border-radius:4px}
.opcion-menu .flecha{right:auto;left:0}.opcion-menu .flecha::before{text-align:left;margin:0 0 0 22px}
.dialogo{background:#fff;border:1px solid #d0d7de;border-radius:8px;max-width:340px;margin:0 auto;padding:16px 16px 44px;box-shadow:0 6px 16px rgba(31,35,40,.12)}
.dialogo .gris{margin-bottom:12px}
.dialogo-botones{display:flex;gap:10px;margin-top:16px}
.dialogo-botones .flecha{right:auto;left:0}.dialogo-botones .flecha::before{text-align:left;margin:0 0 0 22px}
.casilla{position:relative;display:inline-block;font-size:.85rem;color:#1f2328;padding:2px 6px}
.casilla b{display:inline-block;width:16px;height:16px;line-height:16px;text-align:center;background:#0969da;color:#fff;border-radius:3px;font-size:.7rem;margin-right:4px}
.casilla .flecha{right:auto;left:0}.casilla .flecha::before{text-align:left;margin:0 0 0 10px}
.aviso{margin-top:16px;background:#fff8c5;border:1px solid #d4a72c;border-radius:8px;padding:10px 12px;font-size:.9rem;color:#1f2328}
.dialogo.fila{display:flex;align-items:center;gap:12px;max-width:none;padding-bottom:40px}
.boton-claro-app{position:relative;border:1px solid #8b93a3;background:#fff;color:#1f2328;font-size:.8rem;font-weight:600;padding:5px 10px;border-radius:6px;white-space:nowrap}
.carpeta{padding:12px 14px 44px;font-size:.85rem}
.archivo{padding:4px 8px;color:#1f2328}
.gris-archivo{opacity:.4}
.archivos-marcados{position:relative;display:inline-block;min-width:60%;border-radius:6px}
.archivos-marcados .flecha{right:0}
.panel-cambios{width:62%;border-right:1px solid #e6e9ef;font-size:.85rem}
.pestanas{display:flex;border-bottom:1px solid #e6e9ef}
.pestanas span{flex:1;text-align:center;padding:6px;color:#8b93a3}
.pestanas .pestana-activa{color:#1f2328;font-weight:600;border-bottom:2px solid #0969da}
.lista-archivos{padding:6px 4px 30px;opacity:.8}
.guardar{display:grid;gap:52px;padding:10px 10px 44px;border-top:1px solid #e6e9ef}
.boton-azul.ancho{display:block;text-align:center}
.guardar .flecha{right:0}
.barra-app{display:flex;border-bottom:1px solid #e6e9ef;padding:4px 6px 0}
.panel-derecho{flex:1;padding:16px;opacity:.35}
.seccion-app{position:relative;flex:1;padding:8px 12px;font-size:.85rem;font-weight:600;color:#1f2328;border-right:1px solid #e6e9ef}
.seccion-app small{display:block;font-weight:400;font-size:.7rem;color:#8b93a3}
.gris-seccion{opacity:.4}
.push{display:flex;align-items:center;gap:6px}
.push.marcado{outline-offset:-3px;border-radius:6px}
.push .flecha{right:8px}
@media (max-width:420px){.ocultar-celular,.panel-derecho{display:none}.panel-cambios{width:100%;border-right:0}}
.panel-lista{width:38%;border-right:1px solid #e6e9ef;font-size:.8rem}
.archivo.sel,.cambio.sel{background:#ddf4ff}
.diferencias{flex:1;padding:10px 12px 20px;font-family:ui-monospace,Consolas,monospace;font-size:.8rem}
.nombre-archivo{margin:0 0 8px!important;font-family:system-ui,sans-serif;color:#59636e!important}
.linea-roja{background:#ffebe9;color:#82071e;padding:4px 8px;border-left:3px solid #cf222e}
.linea-verde{background:#dafbe1;color:#116329;padding:4px 8px;border-left:3px solid #1a7f37}
.imagenes{display:flex;justify-content:center;gap:24px;padding:16px}
.imagen-cambio{text-align:center;font-size:.8rem;font-weight:600}
.imagen-cambio small{display:block;font-weight:400;color:#59636e}
.rojo{color:#cf222e}.verde-txt{color:#1a7f37}
.foto-falsa{width:80px;height:110px;margin:6px auto;border-radius:4px;display:flex;align-items:center;justify-content:center;font-size:1.6rem}
.foto-falsa.antes{border:3px solid #cf222e;background:#f6f8fa}
.foto-falsa.ahora{border:3px solid #1a7f37;background:#f6f8fa}
.historial{width:62%}
.cambios-guardados{position:relative;margin:6px 6px 40px;border-radius:6px}
.cambios-guardados .flecha{right:0}
.cambio{padding:6px 8px;font-weight:600;color:#1f2328;border-bottom:1px solid #eef1f6}
.cambio small{display:block;font-weight:400;color:#59636e;font-size:.72rem}
.marcado-texto{color:#0969da!important}
@media (max-width:420px){.historial{width:100%;border-right:0}}
.con-menu{position:relative;padding-bottom:150px}
.menu-contextual{position:absolute;left:30%;top:58px;width:68%;min-width:190px;background:#fff;border:1px solid #d0d7de;border-radius:8px;padding:10px 8px 12px;box-shadow:0 8px 20px rgba(31,35,40,.18)}
.contador{background:#d0d7de;color:#1f2328;border-radius:999px;padding:0 7px;font-size:.72rem}
.cierre{margin-top:24px;background:#0d1117;color:#fff;border-radius:14px;padding:24px 20px;text-align:center}
.cierre-logo{width:56px;height:auto}
.cierre h2{font-size:1.3rem;letter-spacing:0;text-transform:none;color:#fff;margin:8px 0}
.cierre p{margin:0 0 10px;color:#c9d1d9}
.cierre-boton{display:inline-block;margin:8px 0 10px;background:#6f42c1;color:#fff;font-weight:700;padding:10px 26px;border-radius:999px;text-decoration:none}
.cierre-boton:hover,.cierre-boton:focus-visible{filter:brightness(1.1);outline:2px solid #fff;outline-offset:2px}
.cierre .cierre-nota{font-size:.82rem;color:#8b949e;margin:0}
/* Guía de IA (/ia/): aviso «Antes, haz la guía de GitHub» y la elección Claude / Codex */
.antes{margin-top:12px;background:#fff8c5;border:1px solid #d4a72c;border-radius:12px;padding:12px 16px;font-size:.9rem;color:#1f2328}
.antes p{margin:0 0 6px}
.antes a{font-weight:700;color:#6f42c1}
.eleccion{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:12px 0}
.elegir{display:flex;flex-direction:column;gap:6px;text-align:left;font:inherit;color:#1f2328;background:#fff;border:2px solid #d0d7de;border-radius:12px;padding:14px;cursor:pointer}
.elegir:hover{border-color:#8c959f}
.elegir:focus-visible{outline:3px solid #0969da;outline-offset:2px}
.elegir[data-elige="claude"][aria-pressed="true"]{border-color:#d97757;background:#fdf6f2;box-shadow:0 0 0 1px #d97757}
.elegir[data-elige="codex"][aria-pressed="true"]{border-color:#0d0d0d;background:#f6f6f6;box-shadow:0 0 0 1px #0d0d0d}
.elegir-nombre{font-weight:700;font-size:1.05rem}
.elegir-nombre::before{content:"○ ";color:#8c959f}
.elegir[aria-pressed="true"] .elegir-nombre::before{content:"● "}
.elegir[data-elige="claude"][aria-pressed="true"] .elegir-nombre::before{color:#b5532f}
.elegir[data-elige="codex"][aria-pressed="true"] .elegir-nombre::before{color:#0d0d0d}
/* Cada app con su color (Michael, 16/12/2026): Claude, su naranja (#d97757; #b5532f donde lleva texto blanco,
   para que se lea); Codex, el negro de OpenAI. Antes de elegir (o sin JavaScript), el morado de la guía de GitHub. */
body[data-app="claude"] .paso{border-top-color:#d97757}
body[data-app="claude"] .num{background:#b5532f}
body[data-app="codex"] .paso{border-top-color:#0d0d0d}
body[data-app="codex"] .num{background:#0d0d0d}
.elegir-de{font-size:.8rem;color:#59636e}
.elegir-plan{font-size:.85rem}
.boton-centro{display:inline-block;padding:9px 18px;margin:0}
.lateral{display:flex;min-height:180px}
.lateral-col{width:46%;background:#f6f8fa;border-right:1px solid #d0d7de;padding:14px 12px 20px}
.iconos{display:flex;gap:8px}
.icono{position:relative;display:inline-flex;align-items:center;justify-content:center;width:38px;height:32px;border-radius:8px;background:#d0d7de;opacity:.6}
.icono.activo{background:#1f2328;color:#fff;opacity:1}
.icono code{font-family:ui-monospace,Consolas,monospace;font-weight:700;font-size:.85rem;background:none;color:#fff;padding:0}
.lateral-col .flecha{right:auto;left:0}
.menu-nombre{display:inline-block;font-weight:700;font-size:.95rem;color:#1f2328;margin:0 0 8px 4px}
.cuadro-texto{height:44px;background:#fff;border:1px solid #d0d7de;border-radius:10px;opacity:.6}
.fila-app{display:flex;gap:8px;align-items:center;margin-top:10px}
.chip{position:relative;display:inline-block;font-size:.8rem;font-weight:600;color:#1f2328;background:#fff;border:1px solid #d0d7de;border-radius:6px;padding:4px 10px;white-space:nowrap}
.chip.apagado{width:60px;opacity:.4}
.fila-app .flecha{right:auto;left:0}
.fila-carpeta{font-size:.85rem;color:#1f2328;border:1px solid #d0d7de;padding:8px 10px;margin-top:-1px}
.fila-carpeta.apagado{color:#8c959f}
.ejemplos{display:grid;gap:8px;margin:10px 0}
.ejemplo{display:flex;align-items:center;justify-content:space-between;gap:10px;background:#f6f8fa;border:1px solid #d0d7de;border-radius:8px;padding:8px 10px;font-size:.9rem;color:#1f2328}
.copiar{flex:none;font:inherit;font-size:.75rem;font-weight:600;color:#1f2328;background:#fff;border:1px solid #d0d7de;border-radius:6px;padding:4px 10px;cursor:pointer}
.copiar:hover{background:#eaeef2}
.copiar:focus-visible{outline:3px solid #0969da;outline-offset:2px}
.mas{color:#1a7f37;font-weight:700}
.menos{color:#cf222e;font-weight:700}
.chat{padding:14px 14px 48px}
.burbuja{margin-left:auto;width:fit-content;max-width:80%;background:#1f2328;color:#fff;font-size:.8rem;padding:8px 12px;border-radius:12px}
.tarjeta-cambio{position:relative;display:flex;justify-content:space-between;gap:10px;font-size:.8rem;color:#1f2328;background:#fff;border:1px solid #d0d7de;border-radius:8px;padding:8px 10px;margin-top:16px}
.tarjeta-cambio .suave{color:#8c959f}
.tarjeta-cambio .flecha{right:auto;left:0}
.chat-con-panel{display:flex;gap:12px;align-items:flex-start}
.chat-col{flex:1;min-width:0}
.panel-codex{position:relative;flex:none;font-size:.75rem;line-height:1.6;color:#1f2328;background:#fff;border:1px solid #d0d7de;border-radius:8px;padding:8px 10px}
.consejos{margin-top:20px;background:#fff8c5;border:1px solid #d4a72c;border-radius:12px;padding:16px 18px;color:#1f2328}
.consejos h2{font-size:1.1rem;letter-spacing:0;text-transform:none;color:#1f2328;margin:0 0 8px}
.consejos ul{margin:0;padding-left:20px}
.consejos li{margin-bottom:6px}
.consejos .ventana{background:#fff}
.boton-claro-dibujo{position:relative;display:inline-block;background:#fff;color:#1f2328;border:1px solid #d0d7de;font-weight:600;font-size:.8rem;padding:6px 14px;border-radius:999px}
.en-vivo{margin-top:20px;background:#fff;border:2px solid #26a5e4;border-radius:12px;padding:16px 18px;color:#1f2328;text-align:center}
.en-vivo p{margin:0 0 10px}
.en-vivo .en-vivo-titulo{font-weight:700;font-size:1.1rem}
.en-vivo .en-vivo-nota{font-size:.82rem;color:#59636e}
.en-vivo a{display:inline-block;background:#26a5e4;color:#fff;font-weight:700;padding:9px 22px;border-radius:999px;text-decoration:none}
.en-vivo a:hover,.en-vivo a:focus-visible{filter:brightness(1.05);outline:2px solid #26a5e4;outline-offset:2px}
.nivel{margin-top:20px;background:#fff;border:2px solid #0e7490;border-radius:12px;padding:16px 18px;color:#1f2328}
.nivel p{margin:0 0 8px}
.nivel .nivel-titulo{font-weight:700;font-size:1.05rem}
.nivel a{display:inline-block;background:#0e7490;color:#fff;font-weight:700;padding:8px 18px;border-radius:999px;text-decoration:none}
.nivel a:hover,.nivel a:focus-visible{filter:brightness(1.1);outline:2px solid #0e7490;outline-offset:2px}
/* Cada guía con su color en la cabecera y el cierre (Michael, 16/12/2026): GitHub morado, IA azul petróleo.
   Lo que lleva a la otra guía va en el color de esa guía («Siguiente nivel» azul petróleo, «Antes» morado). */
.guia-github .guia-cabecera,.guia-github .cierre{background:#6f42c1}
.guia-github .guia-cabecera p,.guia-github .cierre p{color:#f0e9fb}
.guia-github .cierre .cierre-nota{color:#ddd0f2}
.guia-github .cierre-boton{background:#fff;color:#6f42c1}
.guia-ia .guia-cabecera,.guia-ia .cierre{background:#0e7490}
.guia-ia .guia-cabecera p,.guia-ia .cierre p{color:#e3f4f8}
.guia-ia .guia-cabecera .importante{color:#fff3a0}
.guia-ia .cierre .cierre-nota{color:#d8f0f5}
.guia-ia .cierre-boton{background:#fff;color:#0e7490}
.guia-ia .paso{border-top-color:#0e7490}
.guia-ia .num{background:#0e7490}
body[data-app="claude"] .solo-codex,body[data-app="codex"] .solo-claude{display:none}
@media (max-width:420px){.eleccion{grid-template-columns:1fr}}
.paso .pie{font-size:.78rem;text-align:center;margin:0}
"""

GUIAS = {
    "github": {
        "titulo": "Crea tu primer repositorio gratis en 7 pasos · Michael Rodríguez",
        "descripcion": "Guía para quien nunca programó: crea gratis tu cuenta y tu primer repositorio en GitHub, "
                       "guarda tus archivos y recupera cualquier versión anterior. En 7 pasos, con dibujos.",
        "imagen": "img/compartir-github.jpg",
    },
    "ia": {
        "titulo": "Haz que la IA trabaje contigo en 6 pasos · Michael Rodríguez",
        "descripcion": "El siguiente nivel de la guía de GitHub: con la app de Claude o con Codex, la IA lee y corrige "
                       "los archivos de tu carpeta, y tú decides qué se queda. Para quien nunca programó.",
        "imagen": "img/compartir-ia.jpg",
    },
}


def guia(nombre, G):
    # "imagen" (Michael, 17/12/2026): la vista previa al compartir la guía, 1200×630 en el color de la guía, no la foto.
    url = f"{SITIO}/{nombre}/"
    contenido = (RAIZ / "_guias" / f"{nombre}.html").read_text(encoding="utf-8")
    # En las guías (Michael, 16/12/2026), los enlaces a otros sitios se abren en otra pestaña, para no perder la guía.
    # Los que llevan al sitio de Michael (directo o por su Short.io) siguen en la misma pestaña.
    contenido = re.sub(r'(<a\b[^>]*?\bhref="https?://(?!michael77x\.github\.io|michael7x\.s\.gy)[^"]+")',
                       r'\1 target="_blank" rel="noopener"', contenido)
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(G["titulo"])}</title>
<meta name="description" content="{escape(G["descripcion"])}">
<link rel="canonical" href="{url}">
<link rel="icon" href="../favicon.png">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{escape(D["nombre"])}">
<meta property="og:locale" content="es_LA">
<meta property="og:title" content="{escape(G["titulo"])}">
<meta property="og:description" content="{escape(G["descripcion"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITIO}/{G["imagen"]}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{escape(G["titulo"])}">
<meta name="twitter:card" content="summary_large_image">
<style>{CSS}{CSS_GUIA}</style>
</head>
<body class="guia guia-{nombre}">
<main>
{contenido}
<footer>© {escape(D["nombre"])}</footer>
</main>
</body>
</html>
"""


for nombre, G in GUIAS.items():
    destino = RAIZ / nombre / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(guia(nombre, G), encoding="utf-8")
    urls.append(f"{SITIO}/{nombre}/")
    print("ok", destino.relative_to(RAIZ))

(RAIZ / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
(RAIZ / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITIO}/sitemap.xml\n", encoding="utf-8")
