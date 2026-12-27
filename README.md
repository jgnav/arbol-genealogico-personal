# La familia de Juan Gutiérrez Navarro

La historia de la familia, rama por rama, con los recortes y las fotos de donde sale cada cosa.

**La web:** https://jgnav.github.io/arbol-genealogico-personal/

- `docs/` es la web publicada: una sola página y sus imágenes.
- `libro/` tiene los textos y el programa que monta la web.

Para montarla otra vez después de cambiar un texto hace falta Python con Pillow:

    python3 libro/monta.py

De quienes pueden seguir vivos solo se dice el nombre, el parentesco y lo que ya era público.

## Cómo está hecha

La página va por los cuatro abuelos y, dentro de cada uno, por familias. El orden está en `PARTES`, en `libro/monta.py`.

| Archivo de `libro/` | Qué tiene |
| --- | --- |
| `c0_inicio.html` | La portada, el árbol, el índice de familias y los retratos |
| `p1_…` a `p4_…` | La presentación de cada abuelo |
| `c1_…` a `c16_…` | Las familias, cada una con su árbol y sus historias |
| `c17_cierre.html` | Hasta dónde llega cada rama, lo que falta y los créditos |
| `familia.py` | Quién es hijo de quién en la línea directa. De aquí salen todos los parentescos |
| `fichas.json` | De qué periódico o archivo es cada recorte, con su enlace |
| `commons.json` | Autor y licencia de cada foto |

En los textos se usan unas marcas cortas que el programa cambia por HTML:

| Marca | Qué hace |
| --- | --- |
| `[[rec clave\|pie]]` | Un recorte, junto al párrafo que viene después |
| `[[fig clave\|\|descripción\|pie\|autor y licencia]]` | Una foto |
| `[[tag ok\|Probado:\|por qué]]` | El grado de certeza: `ok`, `dat`, `sup` o `gap` |
| `{{f clave\|texto}}` | Un enlace a la fuente, sin enseñar el recorte |
| `{{a dirección\|texto}}` | Un enlace cualquiera |
| `{{k persona}}` | El parentesco con su abuelo, calculado con `familia.py` |
| `@arbol ancla \| Título` … `@fin` | El árbol de una familia, una persona por línea |

Los originales de las imágenes no están en este repositorio. Si faltan, el programa usa las que ya hay en `docs/img/`.
