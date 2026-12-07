# michael77x.github.io

Libros y cursos de Michael Rodríguez: https://michael77x.github.io

Página de enlaces propia (en lugar de Linktree) para la biografía de todas las redes. Sin JavaScript, liviana,
responsive y con SEO (canonical, hreflang, Open Graph, JSON-LD, sitemap).

## Cómo se actualiza

1. Se cambia `datos.json` (cursos, libros, redes, textos de cada idioma).
2. `python generar.py` rehace `index.html` (y la carpeta de cada idioma), `sitemap.xml` y `robots.txt`.
3. Commit y push con GitHub Desktop: GitHub Pages lo publica en uno o dos minutos.

Un enlace vacío (`"url": ""`) se muestra en gris como «pronto», sin enlace.

## Archivos

| Archivo | Qué es |
|---|---|
| `datos.json` | Todo el contenido: redes, la lista de los 8 idiomas y, por idioma, sus textos, cursos y libros |
| `generar.py` | Genera las páginas desde `datos.json` (no se editan a mano) |
| `img/` | Foto de Michael (del reel 13), portada del curso (el iceberg) y portada de *El Despertar* |
| `favicon.png` | El ícono de la marca |
