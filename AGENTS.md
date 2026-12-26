# Instrucciones del proyecto para Codex, Claude Code y OpenCode

`AGENTS.md` es el archivo maestro. Codex y OpenCode lo leen directamente. Mantén `CLAUDE.md`
como una sola línea de importación para Claude Code (`@AGENTS.md`). Las mismas reglas de trabajo
se aplican a todos los asistentes. Actualiza el contexto compartido únicamente en `AGENTS.md`.
Las referencias históricas y las menciones de productos en las guías conservan su significado original.

## Continuidad entre asistentes

- **Al comenzar o retomar cada tarea**, aunque el chat siga abierto, vuelve a leer este archivo
  desde el disco y consulta `README.md`, `git status --short --branch`, `git diff`, `git diff --cached`
  y `git log -5 --oneline`. Revisa también los archivos nuevos pertinentes. Contrasta el estado
  registrado con los archivos relevantes. Respeta el trabajo sin confirmar de Michael y de otros asistentes.
- **Durante el trabajo y antes de terminar o cambiar de asistente**, actualiza aquí el contexto
  en cuanto haya novedades, sin esperar que Michael lo pida. Registra con fecha las decisiones
  de Michael, su motivo y las reglas nuevas en la sección correspondiente. Conserva el historial
  y señala qué decisión reemplaza a cuál.
- **Para retomar**, actualiza «Estado actual» con lo realizado, archivos afectados, comprobaciones
  y resultados, bloqueos, aprobaciones pendientes y el siguiente paso, según corresponda. Marca los
  pendientes resueltos con fecha y solo cuando estén comprobados. Distingue lo local de lo publicado.
- **Antes de guardar**, relee las secciones que vas a cambiar e integra las novedades de otros
  asistentes sin sobrescribirlas. Si no cambió nada relevante, evita entradas repetidas.
  **Antes de responder**, verifica en disco que el estado y los pendientes reflejen el trabajo
  y revisa el diff. Si la sesión anterior se interrumpió, reconstruye lo verificable a partir
  de los archivos y Git. Identifica cualquier decisión que aún necesite confirmación.
- Guarda en el repositorio lo necesario para continuar sin el chat ni la memoria privada de una app.
  Para otros repositorios, deja solo la referencia al archivo y la sección. Omite secretos y borradores.
  Si Michael pide solo lectura o no puedes guardar, entrega en el chat la actualización pendiente
  para la próxima sesión y explica el motivo.

## Estado actual

- **25/12/2026 · Ritmo de la firma**. Michael aprobó reemplazar los 2 s de `e877fbd` por
  3,6 s para apreciar el trazo al abrir la página. El círculo espera 0,5 s, la «g» se dibuja
  en 1,8 s, permanece completa 0,7 s y da paso a la foto en 0,6 s. `generar.py` incorpora el
  contorno de `img/logo-blanco.svg` en los ocho HTML y espera a que se complete el marcado de
  la cabecera antes de animar. Sin JavaScript. En Edge se verificaron los tiempos, la pausa
  con entrega lenta del HTML y el modo de movimiento reducido. Pendiente de publicación.
- **25/12/2026 · Cabecera, opción 1**. Michael eligió presentar la «g» como en el cierre del reel 24
  y dejar visibles su rostro y su marca. En los ocho idiomas, `generar.py` dibuja `img/logo-blanco.svg`
  sobre azul marino y da paso a la foto del primer reel con el logo abajo a la derecha.
  Dura 2 segundos por carga, sin sonido, repetición ni JavaScript. Con movimiento reducido se ve
  directamente el resultado final. Verificado en Edge con anchos de celular y computadora.
  Cambios locales pendientes de publicación. Las guías mantienen sus propias cabeceras.
- **25/12/2026 · Foto y vista previa**. Michael eligió la sonrisa del primer reel para la página
  y pidió mostrar su logo al compartir el enlace. En `datos.json`, `foto` apunta al fotograma inicial
  (`img/michael-reel-01.jpg`, 400×400) y `logo` a la «g» blanca sobre azul marino
  (`img/logo-michael.png`, 1024×1024). `generar.py` usa el logo en Open Graph, X y la imagen de
  Person en JSON-LD. Se regeneraron y verificaron localmente los ocho idiomas. Las dos guías
  conservan sus portadas. Tras publicar, comprobar la vista previa de `michael7x.s.gy/links` en X.
- **21/12/2026 · Auditoría local**. Se unificaron en `AGENTS.md` las reglas de Git y memoria y se
  añadió la verificación del contexto al retomar y cerrar tareas. Se verificaron la línea de
  importación en `CLAUDE.md` y el historial frente a `d367a31`. La compatibilidad se revisó
  con la documentación de los tres asistentes, sin probar el cambio de sesión entre aplicaciones.
  La próxima sesión debe revisar los cambios locales y los pendientes del 07/12/2026.
- **21/12/2026**. Se migraron las instrucciones de Claude Code a `AGENTS.md` y se dejó la importación
  en `CLAUDE.md`. Solo cambió la documentación. Los pendientes del 07/12/2026 siguen sin confirmar.
- El sitio tiene ocho idiomas y dos guías en español. Para cambiar contenido, edita `datos.json`
  o las fuentes de `_guias/`. Para cambiar plantillas y estilos, revisa `generar.py`. Cuando corresponda,
  ejecuta `python generar.py` con Pillow y revisa los cambios generados. Los archivos `index.html`,
  `sitemap.xml` y `robots.txt` se generan automáticamente.
- En `datos.json` están los textos y las tarjetas por idioma. Las guías en español se editan en
  `_guias/github.html` y `_guias/ia.html`. Esta última incluye JavaScript para elegir la aplicación
  y copiar instrucciones. La descripción «Sin JavaScript» del README corresponde a la página de enlaces.

## Contexto del proyecto

Este repositorio es la página de enlaces de Michael Rodríguez (https://michael77x.github.io). El curso está en
`C:\Users\micha\OneDrive\cursos\habilidades_blandas`; los reels y las redes, en el repositorio **contenido**
(`C:\Users\micha\OneDrive\cursos\contenido`). Ahí, en `REDES.md`, sección **«Short.io (enlaces cortos)»**, está el
plan de los enlaces que llevan a esta página. Lo que se decida aquí se anota en este repositorio
(`README.md` o este archivo), no solo en la memoria.

## Reglas de Michael

- Español latino (Ecuador): «ustedes», «video», «computadora»; nada peninsular.
- Solo Michael hace commit y push con **GitHub Desktop**. Ningún asistente hace commit ni push.
  El asistente le da el comentario del commit en **una sola línea**, sin `Co-Authored-By`.
- Las pruebas y los borradores van en la carpeta temporal (scratchpad), no en el repositorio.
- No cambiar textos que Michael ya aprobó sin mostrarle el cambio y esperar su sí.
- Comprobar los datos antes de usarlos (cifras, citas, enlaces) y decirle el resultado.
- Las claves y tokens nunca van en el chat ni en el repositorio.
- **No copiar lo que vive en el otro repo** (07/12/2026): lo de `habilidades_blandas` (el curso) y lo de `contenido`
  (los reels, las redes, Short.io) no se copia aquí ni en la memoria de ningún asistente. Se escribe la regla y el archivo donde
  se lee (p. ej. «los enlaces cortos: `../contenido/REDES.md`, sección «Short.io»»).

## Decisiones de la página (hasta el 06/12/2026)

- **Paleta 1, «azul marino y dorado»:** fondo claro (#f4f6fa), texto azul marino (#14213d), dorado (#b8892b) solo para lo
  de Michael (el borde de la foto). Lo de antes (naranja sobre oscuro) se descartó
  por parecerse a Claude. **Ícono (favicon y el de iPhone, 06/12/2026): la «g» del logo en blanco (#f4f6fa) sobre azul
  marino**, no en el naranja del logo original.
- **El sitio tiene su propia paleta** (Michael, 07/12/2026): la de arriba, en `:root` de `generar.py`, es solo de esta
  página. Los reels (`../contenido`) y el curso (`habilidades_blandas`) tienen cada uno la suya y se manejan allá. Hoy
  los reels usan colores parecidos, pero **cambiar la paleta del sitio no obliga a cambiar la de los otros repos, ni
  hace falta avisar.**
- **Cada botón lleva el color de su marca** (Hotmart naranja, Udemy morado, Amazon amarillo, Spotify verde, Telegram
  celeste, YouTube rojo, Instagram su degradado, Facebook y LinkedIn azul, TikTok, X y Threads negro): `MARCAS` en
  `generar.py`.
- **Los 8 idiomas, visibles debajo del nombre**, cada uno en su idioma: Español, English, Português, Français,
  Deutsch, Italiano, 日本語, Nederlands. El actual va marcado; los que aún no tienen página, en gris y sin enlace.
- **Los enlaces se abren en la misma pestaña** (sin `target="_blank"`): casi todos entran desde el celular, por el
  navegador interno de Instagram, TikTok o Facebook, y vuelven con «atrás».
- **Se arma poco a poco:** primero el español (`/`: el curso en Hotmart y Udemy, *El Despertar* con el libro y el
  audiolibro, las redes y Telegram); después el inglés (`/en/`: *Awakening*, libro y audiolibro, y Telegram); después
  los otros seis (`/pt/`, `/fr/`, `/de/`, `/it/`, `/ja/`, `/nl/`: el libro y Telegram). Más adelante, *Angustia*.
  Sin redirección automática por idioma (mala para el SEO).
- **El inglés tiene que estar listo antes del reel 15** (*The Awakening*, el primer reel en inglés). Ya está
  (`/en/`, 06/12/2026).
- **No se nombra a Xavier Moreno** como autor en los textos de promoción, pero tampoco se dice que el libro es solo de
  Michael. Por eso, en el JSON-LD los libros van como `workExample` de Michael, sin `author`.
- **Bio (Michael, 06/12/2026): «Creador digital: libros, audiolibros y cursos»** (inglés: «Digital creator: books and
  audiobooks»). «Creador digital» porque también crea contenido (reels y videos, por eso las redes van abajo); sin
  atarse a las habilidades blandas (algún día hará un curso para crear libros y audiolibros). La misma frase abre el
  título de la pestaña y la descripción para Google. **Desde el 13/12/2026, en español: «Creador digital: libros,
  audiolibros, cursos y podcast»**, y el título de la pestaña es más corto, **«Michael Rodríguez · Libros, cursos y
  podcast»** (44 caracteres), para que Google no lo corte (corta en unos 55–60). Se quitó la frase en dorado «Lo que la IA no puede programar»
  (`marca` es opcional en `datos.json`). **Donde no hay curso** (inglés y los otros seis, por ahora), la bio no los
  nombra; cuando haya curso en ese idioma, se suman.
- **Los enlaces cortos que llevan a esta página y la biografía de las redes** se leen en `../contenido/REDES.md`,
  sección «Short.io (enlaces cortos)».
- **Anclas:** cada tarjeta lleva `"ancla"` en `datos.json` y `generar.py` la pone como `id` del `<article>`, con
  `scroll-margin-top` para que no quede pegada al borde. Los mismos ids en todos los idiomas donde exista la tarjeta:
  `curso` y `podcast` (solo en español) y `despertar` (en los 8). Un libro nuevo lleva su propia `"ancla"` (p. ej. `"angustia"`).
  Si la tarjeta está al final de una página corta, el navegador baja todo lo que puede y la tarjeta queda visible, pero
  no arriba del todo (pasa con `#despertar` y `#podcast`). **Se deja así** (Michael, 06/12/2026): no se agrega espacio vacío al final.
- **Las anclas `#curso` y `#despertar` ya están publicadas** (07/12/2026) en enlaces cortos
  (`michael7x.s.gy/links#curso` y `#despertar`), en descripciones de YouTube, guiones y textos de las redes: **no se
  renombran ni se quitan.** Si alguna vez hace falta, primero se cambian en `../contenido/REDES.md` («Short.io») y en
  lo publicado.

## Guía de GitHub (`/github/`, para el reel 22; 15/12/2026)

- Paso a paso para quien nunca programó. El contenido está en `_guias/github.html` (se edita a mano; la carpeta
  con «_» no la publica GitHub Pages) y `generar.py` (`GUIAS`, `CSS_GUIA`) arma `github/index.html`. Solo en español.
- **Usa los colores de GitHub, no la paleta del sitio** (Michael): gris claro, morado #6f42c1 en la cabecera y el cierre (Michael, 16/12/2026: «es el color predominante de esa guía»), morado
  #6f42c1 (el del ícono de GitHub Desktop; Michael, 16/12/2026) en los pasos y en el botón del cierre, verde #1f883d solo en los botones dibujados que GitHub muestra así y azul #0969da para marcar el botón.
- **En las guías, los enlaces a otros sitios se abren en otra pestaña** (Michael, 16/12/2026), para no perder la
  guía: `generar.py` les pone `target="_blank"` solo. Los que llevan al sitio de Michael (directo o por
  `michael7x.s.gy`) siguen en la misma pestaña, igual que en la página principal.
- **Todo en la computadora**: «haz clic», no «toca». **Directo al paso 1**: sin el nombre de Michael arriba y con
  una cabecera chica.
- **Título (Michael):** «Crea tu primer repositorio gratis en solo 7 pasos», con «Un repositorio es tu carpeta en
  GitHub» y «💻 Importante: hazlo en tu computadora». Se dice **«repositorio»** (explicado arriba), no «proyecto».
- **Orden** (Michael): 1) instalar GitHub Desktop, 2) crear la cuenta desde su bienvenida («Create your free
  account» → Continue with Google), 3) entrar con «Sign in to GitHub.com», 4) a 7) el proyecto «mi-libro».
  Referencia de las pantallas: un video de YouTube del 21/12/2025 que Michael tiene en Descargas (no se publica).
- **Poco texto.** Pantallas **dibujadas en HTML/CSS, no capturas**, solo con lo necesario: el botón del paso
  marcado, y lo demás en gris y sin texto, para que sirvan aunque GitHub cambie su página. Los botones van en inglés,
  como se ven de verdad, y el texto en español dice qué significan.

- **Cierre (Michael, versión «B»):** recuadro oscuro con el logo («g» blanca, `img/logo-blanco.svg`, no la foto),
  «Gracias por llegar hasta el final 🙌», «…la mejor forma de agradecerme es visitar mi página y saludarme», botón
  «Visita mi página →» a **`https://michael7x.s.gy/links`** (el enlace principal, no uno nuevo) y la nota con Telegram,
  redes, libros, audiolibros, cursos y podcast (sin «mis libros»; 16/12/2026).
- Los botones y pantallas se comprobaron con el video y con capturas de Michael en un repositorio de prueba
  «mi-libro» (15/12/2026).

- **Tarjeta en la página en español (16/12/2026):** sección «Guías gratis» (`guias` y `seccion_guias` en
  `datos.json`), después de «Podcast», con el ancla `#guias`, la imagen `img/guia-github.jpg` (el logo de GitHub,
  el «mark-github» de Primer Octicons, en blanco, y «GitHub en 7 pasos» sobre el morado #6f42c1, 320×320) y el botón «Ver la guía» en el morado del ícono de GitHub Desktop, #6f42c1 (`"guía"` en `MARCAS`).
  Una guía nueva se suma como otra tarjeta en `guias`.

- **Imagen para compartir de cada guía** (Michael, 17/12/2026: en Threads salía su foto recortada): 1200×630, en el
  color de la guía, con el logo, «Guía gratis», el título y «Michael Rodríguez» abajo: `img/compartir-github.jpg` y
  `img/compartir-ia.jpg` (`"imagen"` en `GUIAS`). La página principal usó la foto hasta el cambio al logo del 25/12/2026. Las redes guardan la vista
  previa al publicar: lo ya publicado no cambia.

## Guía de IA (`/ia/`, para el reel 23; en armado desde el 16/12/2026)

- El siguiente nivel de la guía de GitHub: Claude (pestaña Code) o Codex (en la app de ChatGPT) trabajando en la
  carpeta «mi-libro». Contenido en `_guias/ia.html`, mismas reglas que la de GitHub (dibujos, botones en inglés,
  «haz clic»). Los datos comprobados (planes, Git para Windows, Codex en el menú y no en «Work») están en el
  comentario del principio de `_guias/ia.html`.
- **6 pasos y un recuadro de consejos** (Michael: «menos pasos mejor, pero que enseñen en verdad»). No hay regla de 7.
- **Botones «Uso Claude» / «Uso Codex»** en el paso 1: lo que es de una sola app va en `solo-claude` o `solo-codex`.
- **Color de la guía: azul petróleo #0e7490** (Michael, 16/12/2026) en la cabecera, el cierre (con el botón blanco)
  y la tarjeta. **Lo que lleva a la otra guía va en el color de esa guía** (Michael): «Siguiente nivel» de la guía
  de GitHub en azul petróleo; el enlace de «Antes» de esta, en morado. Cada guía tiene su clase en el `<body>` (`guia-github`, `guia-ia`).
- **Cada app con su color** (Michael), en los pasos: Claude su naranja (#d97757; #b5532f con texto blanco), Codex negro (#0d0d0d).
  Antes de elegir, el morado de la guía de GitHub.
- **Al final:** recuadro «Consejos» (con el aviso real de Codex «Allow ChatGPT to use Bloc de notas?» y Deny marcado)
  y el mismo cierre «B» de la guía de GitHub. Antes del cierre, un bloque sencillo (Michael: «si desea que le enseñe,
  que me contacte y podemos acordar»): «¿Prefieres que te enseñe en vivo?» y el botón «Escríbeme por Telegram»
  (https://t.me/michael77x), con la nota «Es una sesión pagada, de 1 hora por videollamada. El precio y el día los
  vemos por Telegram». Sin precio en la página.
- **La guía de GitHub termina con «🚀 Siguiente nivel»**, que lleva a `/ia/`.
- **Tarjeta en la página en español:** la segunda de «Guías gratis», ancla `#guia-ia`, imagen `img/guia-ia.jpg`
  («IA · Claude o Codex · en 6 pasos» en blanco sobre azul petróleo, sin logos de las marcas) y botón azul petróleo #0e7490 (`"color"` en `datos.json`,
  que gana sobre `MARCAS`).

## Enlaces que ya están

- Curso en Hotmart: https://go.hotmart.com/E108277765H
- Curso en Udemy: https://www.udemy.com/course/habilidades-blandas-para-desarrolladores-en-la-era-de-la-ia/
- *El Despertar* en Amazon: español https://www.amazon.com/dp/B0GS4JXDPN · inglés (*Awakening*)
  https://www.amazon.com/dp/B0GHPF631P
- Audiolibro de *El Despertar* en Spotify (español): https://open.spotify.com/show/5lhch31ZPm8MqvJhCrq1UL
- Audiolibro de *Awakening* en Spotify (inglés): https://open.spotify.com/show/71pAfDkgS1WhuRM6AoUtTM
- Podcast *Soñador despierto* en Spotify (español, 13/12/2026): https://open.spotify.com/show/6hw7lfiezhQ01RGpoodHA5.
  Va solo en la página en español, en su sección «Podcast» (`podcasts` en `datos.json`), después de «Libros», con el
  ancla `#podcast`. Portada: `../contenido/podcast/portada.png`, achicada a 320×320 en `img/sonador-despierto.jpg`.
- Telegram: https://t.me/michael77x, el perfil personal de Michael y no un canal (decidió que lo contacten por ahí;
  para lo personal usa WhatsApp).
- Redes: las de `datos.json`.

- *El Despertar* en los otros seis idiomas, cada uno en la Amazon de su país (Michael, 06/12/2026: el Kindle se compra
  en la tienda del país de cada cuenta). Español e inglés se quedan en amazon.com.
  - Português, *O Despertar*: https://www.amazon.com.br/dp/B0GXCGF3BH
  - Français, *L'Éveil*: https://www.amazon.fr/dp/B0GY6893DR
  - Deutsch, *Das Erwachen*: https://www.amazon.de/dp/B0GXS8TNW3
  - Italiano, *Il Risveglio*: https://www.amazon.it/dp/B0GY5X4JJR
  - 日本語, *覚醒*: https://www.amazon.co.jp/dp/B0H25CHDBM
  - Nederlands, *Het Ontwaken*: https://www.amazon.nl/dp/B0H4F972JZ

Títulos, subtítulos y líneas de la saga de cada idioma:
`C:\Users\micha\visual-studio-code\el_despertar_esp\libro_1\docs_md\inventario_cambio_titulo.md`. Los seis idiomas
sin audiolibro ni curso dicen solo «Creador digital: libros» en su idioma.

**Pendientes (07/12/2026):**
- [ ] **Google Search Console** (Michael): registrar https://michael77x.github.io y enviar `sitemap.xml`.
- [ ] **Probar las anclas en el celular** (Michael): `michael7x.s.gy/links#despertar`, desde el navegador interno de
  Instagram o TikTok.
- **Propuesta reemplazada el 25/12/2026**. La idea opcional de compartir una imagen de 1200×630
  con foto, nombre y bio para WhatsApp, Facebook o LinkedIn se descartó al elegir el logo cuadrado.
- [ ] **Revisión de las traducciones** por alguien nativo (pt, fr, de, it, ja, nl): las hizo Claude. Solo si se da.
- **Textos:** nunca «mis libros» ni «mi libro»; el nombre siempre «Michael Rodríguez», con tilde (Michael, 13/12/2026).
- Más adelante: *Angustia* (con `"ancla": "angustia"`) y los audiolibros o cursos que salgan en otros idiomas.

**Portadas de *El Despertar* en los 8 idiomas** (1600×2400):
`C:\Users\micha\visual-studio-code\el_despertar_esp\libro_1\portadas\v3-amazon\portada_<eng|esp|por|fra|ger|ita|jpn|nld>.jpg`.
En `img/` van reducidas a 320×480 (como `img/awakening.jpg`).
