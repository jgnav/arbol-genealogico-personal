# Dibuja el árbol de cinco generaciones de la portada.
# Las tarjetas van en el orden en que se leen en el móvil: cada persona y, debajo y más adentro, sus padres.
V={'ok':'Probado: ','dat':'Con algún dato: ','sup':'Suposición: ','gap':'Falta: '}
def ico(e): return f'<svg class="icon" aria-hidden="true"><use href="#{e}"/></svg>'
def card(gen,fila,n,e,rel,nombre,nota='',his='',datos=()):
    """gen, de 1 (Juan) a 5 (tatarabuelos); fila y n, las filas que ocupa en la cuadrícula; e, la seguridad."""
    t=f'<a href="#{his}">{nombre}</a>' if his else nombre
    h=f'<p class="rel">{rel}</p>' if rel else ''
    h+=f'<p class="name">{ico(e)}<span><span class="vh">{V[e]}</span>{t}</span></p>'
    for d in datos: h+=f'<p class="nota">{d}</p>'
    if nota: h+=f'<p class="nota">{nota}</p>'
    return f'<div class="cell g{gen}" style="grid-area:{fila}/{gen*2-1}/span {n}"><div class="card {e}">{h}</div></div>\n'
def link(col,fila,n,cl=''): return f'<i class="link{cl}" style="grid-area:{fila}/{col}/span {n}"></i>\n'
def arbol():
    o='<div class="tree">\n'
    for i,t in ((3,'Padres'),(5,'Abuelos'),(7,'Bisabuelos'),(9,'Tatarabuelos')): o+=f'<p class="gen" aria-hidden="true" style="grid-area:1/{i}">{t}</p>\n'
    o+='<hr class="split" style="grid-area:6/3/auto/span 7">\n'
    o+=card(1,2,8,'ok','','Juan Gutiérrez Navarro','Nació en Jaén')
    o+=card(2,2,4,'ok','Padre','Rafael José Gutiérrez Moya',datos=['De Jaén','Su hermana es María Soledad'])
    o+=card(3,2,2,'ok','Abuelo paterno','Juan Gutiérrez Bares',his='abuelo-juan',datos=['De Villardompardo (Jaén)','Su hermano es Antonio'])
    o+=card(4,2,1,'ok','Padre del abuelo Juan','Rafael Gutiérrez Blanca','Del campo, nacido hacia 1907','gutierrez')
    o+=card(5,2,1,'dat','Los padres de Rafael','Antonio Gutiérrez Escribano y Dulcenombre Blanca Anguita','Vivían en la calle José García','antonio')
    o+=card(4,3,1,'ok','Madre del abuelo Juan','Soledad Bares Gay','Nacida hacia 1912','soledad')
    o+=card(5,3,1,'gap','Los padres de Soledad','Un Bares y una Gay','Él, quizá Juan, de Torredonjimeno','juanbares')
    o+=card(3,4,2,'ok','Abuela paterna','María Moya Amor',his='abuela-maria',datos=['De Villardompardo (Jaén)','Su hermano es Jesús'])
    o+=card(4,4,1,'dat','Padre de la abuela María','Francisco Moya Becerra','El de la tienda, nacido hacia 1910','tienda')
    o+=card(5,4,1,'dat','Los padres de Francisco','Un Moya y una Becerra','Ella, quizá Segunda Becerra Cámara','becerra')
    o+=card(4,5,1,'dat','Madre de la abuela María','Juana Amor Martos','La de la tienda, nacida hacia 1914','tienda')
    o+=card(5,5,1,'dat','Los padres de Juana','Un Amor y Carmen Martos Vílchez','Él, quizá Francisco o José Amor González','sancristobal')
    o+=card(2,6,4,'ok','Madre','Eva María Navarro López','Nació en Almería')
    o+=card(3,6,2,'ok','Abuelo materno','Federico Navarro Esteban',his='abuelo-federico',datos=['De Almería'])
    o+=card(4,6,1,'dat','Padre del abuelo Federico','Federico Navarro Coromina','Farmacéutico, nacido en 1908','farmaceutico')
    o+=card(5,6,1,'dat','Los padres del farmacéutico','Joaquín Navarro Saavedra y Victoria Coromina López','Él era abogado','abogado')
    o+=card(4,7,1,'dat','Madre del abuelo Federico','María Estevan Echeverría','Hija del secretario del Ayuntamiento','maria-estevan')
    o+=card(5,7,1,'dat','Los padres de María','David Estevan Gómez y María Echeverría Roncal','Él era poeta y ella, pianista','david')
    o+=card(3,8,2,'ok','Abuela materna','María Jesús López Martínez',his='abuela-maria-jesus',datos=['De Rodalquilar (Almería)','Sus hermanos: Guillermo, Daniel y Basilisa'])
    o+=card(4,8,1,'ok','Padre de la abuela María Jesús','Nicolás López Vivancos','Mecánico, nacido hacia 1903','nicolas')
    o+=card(5,8,1,'gap','Los padres de Nicolás','Un López y una Vivancos','Faltan los nombres','vivancos')
    o+=card(4,9,1,'ok','Madre de la abuela María Jesús','Basilisa Martínez','Una de sus hijas llevó su nombre','basilisa')
    o+=card(5,9,1,'gap','Los padres de Basilisa','Un Martínez, que desapareció, y su mujer','Faltan los nombres','basilisa')
    # las líneas que los unen, solo en pantalla ancha
    o+=link(2,2,8)+link(4,2,4)+link(4,6,4)
    for f,c in ((2,''),(4,' dat'),(6,' dat'),(8,'')): o+=link(6,f,2,c)
    for f in range(2,10): o+=link(8,f,1,' recto '+('ok' if f in (3,8,9) else 'dat'))
    return o+'</div>\n'
