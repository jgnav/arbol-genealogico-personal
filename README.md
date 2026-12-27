# La familia de Juan Gutiérrez Navarro

La historia de la familia, rama por rama, con los recortes y las fotos de donde sale cada cosa.

**La web:** https://jgnav.github.io/arbol-genealogico-personal/

- `docs/` es la web publicada: una sola página y sus imágenes.
- `libro/` tiene los textos y el programa que monta la web.

Para montarla otra vez después de cambiar un texto hace falta Python con Pillow:

    python3 libro/monta.py

De quienes pueden seguir vivos solo se dice el nombre, el parentesco y lo que ya era público.

## Cómo está hecha

La página tiene dos ramas, la de Jaén y la de Almería, y dentro de cada una van sus familias, de la más cercana a la más lejana. El orden está en `PARTES`, en `libro/monta.py`.

| Archivo de `libro/` | Qué tiene |
| --- | --- |
| `c0_inicio.html` | La portada, el árbol, el índice de familias y los retratos |
| `p1_jaen.html`, `p2_almeria.html` | La presentación de cada rama |
| `c1_…` a `c16_…` | Las familias, cada una con su árbol y sus historias |
| `c17_cierre.html` | Hasta dónde llega cada rama, lo que falta y los créditos |
| `c18_todos.html` | El árbol completo del final y los parientes sin sitio seguro |
| `familia.py` | Quién es hijo de quién en la línea directa. De aquí salen todos los parentescos |
| `gente.py` | Lee los árboles de las familias y une a cada persona con sus padres, parejas, hermanos e hijos |
| `trozo.py` | El trozo de árbol que va al principio de cada historia |
| `todos.py` | El árbol completo. Se hace solo, con lo que hay en los árboles de las familias |
| `fichas.json` | De qué periódico o archivo es cada recorte, con su enlace |
| `commons.json` | Autor y licencia de cada foto |

## Las historias

Cada historia es un `<article class="his" id="…" de="…">`.

- El título lleva los años: `<h3>Título | 1840–1930</h3>`.
- Debajo, de quién habla: `<p class="quien">Nombre | fechas // Nombre | fechas</p>`.
- `de` dice a quién se marca en el trozo de árbol. Puede ser la clave de `familia.py` o el nombre tal como sale en un árbol, con otro rótulo si hace falta: `Nombre=rótulo`. Varios se separan con `;`. Con `solo clave` sale uno solo de los padres.

En los textos se usan unas marcas cortas que el programa cambia por HTML.

| Marca | Qué hace |
| --- | --- |
| `[[rec clave\|pie\|clase]]` | Un recorte. Va escrito justo antes del párrafo al que acompaña |
| `[[tiras clave\|pie\|n\|botón]]` | Un recorte muy largo, cortado en `n` tiras |
| `[[fig clave\|clase\|descripción\|pie\|autor y licencia]]` | Una foto |
| `[[tag ok\|Probado:\|por qué]]` | El grado de certeza: `ok`, `dat`, `sup` o `gap` |
| `{{k persona}}` | El parentesco con su abuelo, calculado con `familia.py` |

El programa coloca cada recorte al lado de su párrafo. Si no cabe, lo pone debajo, y si sobran varios, en una fila. Las clases son `ancho`, `media`, `medio`, `retrato` y `fija`, que lo obliga a ir al lado.

## Los enlaces a las fuentes

| Marca | Adónde lleva |
| --- | --- |
| `{{f clave\|texto}}` | A la fuente de un recorte |
| `{{a dirección\|texto}}` | A cualquier página |
| `{{p ejemplar/página\|texto}}` | A la Biblioteca Virtual de Prensa Histórica |
| `{{v ejemplar/página\|texto}}` | A la Hemeroteca Digital de la Biblioteca Nacional |
| `{{h frase + palabra/fecha/fecha\|texto}}` | A una búsqueda en la misma hemeroteca, para los periódicos con derechos |
| `{{d boletín/página\|texto}}` | A los boletines y periódicos de la Diputación de Almería |
| `{{b boletín/página\|texto}}` | Al boletín de la provincia de Jaén |
| `{{c libro/página\|texto}}` | A los censos del archivo de la Diputación de Jaén |
| `{{j ficha\|texto}}` | A los archivos de la Junta de Andalucía |
| `{{n ficha\|texto}}` | Al Archivo de Navarra |

## Los árboles

Un árbol empieza con `@arbol ancla | Título`, sigue con una línea de explicación, que puede ir vacía, y acaba con `@fin`. Va una persona por línea, con dos espacios más por generación:

    - ok*clave+clave2 Nombre | fechas | × Pareja ; fechas ; boda | texto

El grado es lo segura que está esa persona de ser hija de la de arriba. La clave solo la llevan los de la línea directa; `~` en vez de `*` dice que esa persona ya tiene su sitio en otro árbol. Quien se añade a uno de estos árboles sale también en el del final.

Los originales de las imágenes no están en este repositorio. Si faltan, el programa usa las que ya hay en `docs/img/`.
