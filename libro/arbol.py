# Dibuja el árbol de cinco generaciones de la portada.
# En un ordenador, cada generación es una columna y crece hacia la derecha. En el móvil Juan queda en medio: la familia de su padre
# sube por encima y la de su madre baja por debajo. Las dos cosas las coloca estilo.css con --g, --f y --n.
import familia as F
V={'ok':'Probado: ','dat':'Con algún dato: ','sup':'Suposición: ','gap':'Falta: '}
def ico(e): return f'<svg class="icon" aria-hidden="true"><use href="#{e}"/></svg>'
def card(gen,fila,n,e,rel,nombre,nota='',his='',datos=(),k=''):
    """gen, de 1 (Juan) a 5 (tatarabuelos); fila y n, las filas que ocupa en la cuadrícula; e, la seguridad; k, su clave en familia.py."""
    nombre=nombre.replace('Dulcenombre','Dulce\u00adnombre').replace('Echeverría','Eche\u00adverría')
    t=f'<a href="#{his}">{nombre}</a>' if his else nombre
    h=f'<p class="rel">{rel}</p>' if rel else ''
    h+=f'<p class="name">{ico(e)}<span><span class="vh">{V[e]}</span>{t}</span></p>'
    for d in datos: h+=f'<p class="nota">{d}</p>'
    if nota: h+=f'<p class="nota">{nota}</p>'
    if k: h+=f'<p class="corta" aria-hidden="true">{F.P[k]["fechas"].split(" – después")[0]}</p>'
    lado='' if gen==1 else ' pa' if fila<6 else ' ma'
    return f'<div class="cell g{gen}{lado} {e}" style="--g:{gen};--f:{fila};--n:{n}"><div class="card {e}">{h}</div></div>\n'
def link(col,fila,n,cl=''): return f'<i class="link{cl}" style="grid-area:{fila}/{col}/span {n}"></i>\n'
def arbol():
    o='<div class="tree">\n'
    for i,t in ((3,'Padres'),(5,'Abuelos'),(7,'Bisabuelos'),(9,'Tatarabuelos')): o+=f'<p class="gen" aria-hidden="true" style="grid-area:1/{i}">{t}</p>\n'
    for l,q in (('pa',('Padre','Abuelos','Bisabuelos','Tatarabuelos')),('ma',('Madre','Abuelos','Bisabuelos','Tatarabuelos'))):
        for g,t in enumerate(q,2): o+=f'<p class="lomo {l}" aria-hidden="true" style="--g:{g}">{t}</p>\n'
    o+='<hr class="split" style="grid-area:6/3/auto/span 7">\n'
    o+=card(1,2,8,'ok','','Juan Gutiérrez Navarro','Nació en Jaén')
    o+=card(2,2,4,'ok','Padre','Rafael José Gutiérrez Moya',datos=['De Jaén','Su hermana es María Soledad'])
    o+=card(3,2,2,'ok','Abuelo paterno','Juan Gutiérrez Bares',his='jaen',datos=['De Villardompardo (Jaén)','Sus hermanos: Antonio y Francisco'])
    o+=card(4,2,1,'ok','Padre del abuelo Juan','Rafael Gutiérrez Blanca','Del campo, nacido hacia 1907','gutierrez',k='rafael_gb')
    o+=card(5,2,1,'ok','Los padres de Rafael','Antonio Gutiérrez Escribano y Dulcenombre Blanca Anguita','Vivían en la calle José García','antonio')
    o+=card(4,3,1,'ok','Madre del abuelo Juan','Soledad Bares Gay','Murió en Granada con 93 años','soledad',k='soledad_bg')
    o+=card(5,3,1,'sup','Los padres de Soledad','Un Bares y una Gay','Él, quizá Silvestre o Juan, de Torredonjimeno','juanbares')
    o+=card(3,4,2,'ok','Abuela paterna','María Moya Amor',his='jaen',datos=['De Villardompardo (Jaén)','Su hermano es Jesús'])
    o+=card(4,4,1,'ok','Padre de la abuela María','Francisco Moya Becerra','El de la tienda, nacido hacia 1910','tienda',k='francisco_mb')
    o+=card(5,4,1,'sup','Los padres de Francisco','Un Moya y una Becerra','Quizá Francisco Moya Fernández y María Becerra Cámara','becerra')
    o+=card(4,5,1,'ok','Madre de la abuela María','Juana Amor Martos','La de la tienda, nacida hacia 1914','tienda',k='juana_am')
    o+=card(5,5,1,'dat','Los padres de Juana','Un Amor y Carmen Martos Vílchez','Él, quizá Francisco o José Amor González','sancristobal')
    o+=card(2,6,4,'ok','Madre','Eva María Navarro López','Nació en Almería')
    o+=card(3,6,2,'ok','Abuelo materno','Federico Navarro Esteban',his='almeria',datos=['De Almería'])
    o+=card(4,6,1,'ok','Padre del abuelo Federico','Federico Navarro Coromina','Farmacéutico, nacido en 1908','farmaceutico',k='federico_nc')
    o+=card(5,6,1,'ok','Los padres del farmacéutico','Joaquín Navarro Saavedra y Victoria Coromina López','Él era abogado','abogado')
    o+=card(4,7,1,'ok','Madre del abuelo Federico','María Estevan Echeverría','Nacida hacia 1913','maria-estevan',k='maria_ee')
    o+=card(5,7,1,'ok','Los padres de María','David Estevan Gómez y María Echeverría Roncal','Él era poeta y ella, pianista','david')
    o+=card(3,8,2,'ok','Abuela materna','María Jesús López Martínez',his='almeria',datos=['De Rodalquilar (Almería)','Sus hermanos: Soledad, Guillermo, Daniel y Basilisa'])
    o+=card(4,8,1,'ok','Padre de la abuela María Jesús','Nicolás López Vivancos','Mecánico, nacido en Mazarrón en 1900','nicolas',k='nicolas_lv')
    o+=card(5,8,1,'ok','Los padres de Nicolás','Guillermo López López y María de la Soledad Vivancos Pérez','Se casaron en Mazarrón en 1899','mazarron')
    o+=card(4,9,1,'ok','Madre de la abuela María Jesús','Basilisa Martínez Navarro','Una de sus hijas llevó su nombre','basilisa',k='basilisa_m')
    o+=card(5,9,1,'ok','Los padres de Basilisa','Antonio Martínez Blázquez y Beatriz Navarro Serrano','Él era carabinero','carabinero')
    # las líneas que los unen, solo en pantalla ancha
    o+=link(2,2,8)+link(4,2,4)+link(4,6,4)
    for f,c in ((2,''),(4,''),(6,''),(8,'')): o+=link(6,f,2,c)
    for f in range(2,10): o+=link(8,f,1,' recto '+('dat' if f==5 else 'ok'))
    return o+'</div>\n'
