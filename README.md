# michael77x.github.io

Libros y cursos de Michael Rodríguez: https://michael77x.github.io

Página de enlaces propia (en lugar de Linktree) para la biografía de todas las redes. Sin JavaScript, liviana,
responsive y con SEO (canonical, hreflang, Open Graph con idioma, JSON-LD con Person, Book y Course, sitemap).

## Cómo se actualiza

1. Se cambia `datos.json` (cursos, libros, redes, textos de cada idioma).
2. `python generar.py` (necesita Pillow: `pip install pillow`, para medir las portadas) rehace `index.html` (y la carpeta de cada idioma), `sitemap.xml` y `robots.txt`.
3. Commit y push con GitHub Desktop: GitHub Pages lo publica en uno o dos minutos.

Un enlace vacío (`"url": ""`) se muestra en gris como «pronto», sin enlace.

Cada curso o libro puede llevar `"ancla"` (por ejemplo `"despertar"`): queda como `id` de su tarjeta, así que
`https://michael77x.github.io/#despertar` (o `michael7x.s.gy/links#despertar`) abre la página en esa tarjeta.

## Paleta: «azul marino y dorado»

Está en `CSS`, en `generar.py`.

| Color | Código | Dónde se usa |
|---|---|---|
| Fondo claro | `#f4f6fa` | Fondo de la página; trazo del ícono |
| Azul marino | `#14213d` | Textos, idioma marcado, fondo del ícono |
| Dorado | `#b8892b` | Solo para lo de Michael: el borde de la foto |
| Blanco | `#ffffff` | Tarjetas del curso y de los libros |
| Gris azulado | `#5b6780` | Textos secundarios: descripciones y títulos de sección |
| Borde suave | `#dde3ee` | Borde de las tarjetas y de los idiomas |
| Gris claro | `#9aa3b5` | Idiomas que aún no tienen página |

Los botones no siguen la paleta: cada uno lleva el color de su marca (`MARCAS` en `generar.py`).

## Archivos

| Archivo | Qué es |
|---|---|
| `datos.json` | Todo el contenido: redes, la lista de los 8 idiomas y, por idioma, sus textos, cursos, libros y podcasts |
| `generar.py` | Genera las páginas desde `datos.json` (no se editan a mano) |
| `img/` | Foto de Michael del primer reel (`michael-reel-01.jpg`), logo para compartir (`logo-michael.png`), foto anterior del reel 13 (`michael.jpg`), portada del curso (el iceberg) y portadas de *El Despertar* en los 8 idiomas (320×480). `logo-blanco.svg` es la «g» de `habilidades_blandas/marca/logo/logo-oscuro.svg` en blanco (cierre de la guía de GitHub) |
| `_guias/github.html` | Contenido de la guía https://michael77x.github.io/github/ (se edita a mano; `generar.py` la arma en `github/index.html`). La carpeta con «_» no la publica GitHub Pages |
| `favicon.png` | El ícono de la marca (la «g» de `habilidades_blandas/marca/logo/icono-perfil.png`) en la paleta de la página: blanco (#f4f6fa) sobre azul marino (#14213d), 64×64 |
| `apple-touch-icon.png` | El mismo ícono, cuadrado de 180×180, para cuando guardan la página en el iPhone |
