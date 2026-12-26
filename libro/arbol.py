# Dibuja el árbol de cinco generaciones de la portada.
import json, os
V={'ok':'Probado: ','dat':'Con algún dato: ','sup':'Suposición: ','gap':'Falta: '}
def ico(e): return f'<svg class="icon" aria-hidden="true"><use href="#{e}"/></svg>'
def nom(e,t): return f'{ico(e)}<span><span class="vh">{V[e]}</span>{t}</span>'
def card(col,fila,n,e,rel,nombres,datos=(),nota=''):
    cl='' if e=='ok' else ' '+e; h=''
    if rel: h+=f'<p class="rel">{rel}</p>'
    for x in nombres: h+=f'<h4 class="name">{nom(*x)}</h4>'
    if datos: h+='<ul class="facts">'+''.join(f'<li>{nom(*d)}</li>' for d in datos)+'</ul>'
    if nota: h+=f'<p class="nota">{nota}</p>'
    return f'<div class="cell" style="grid-area:{fila}/{col}/span {n}"><article class="card{cl}">{h}</article></div>\n'
def link(col,fila,n,cl=''): return f'<i class="link{cl}" style="grid-area:{fila}/{col}/span {n}"></i>\n'
def gen(col,t): return f'<h3 class="gen" style="grid-area:1/{col}">{t}</h3>\n'

def arbol(web):
    """La web la puede ver cualquiera: la fecha completa de Juan solo sale en el libro y está en un archivo que no se sube."""
    f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','material','privado.json')
    nac='Nació en Jaén' if web or not os.path.exists(f) else json.load(open(f,encoding='utf-8'))['juan']
    o='<section class="tree" aria-label="Árbol, desde Juan hasta sus tatarabuelos">\n'
    o+='<p class="rama" style="grid-area:2/1/span 2"><b>Familia del padre</b>Villardompardo y Jaén</p>\n'
    o+=card(1,2,8,'ok','',[('ok','Juan Gutiérrez Navarro')],[('ok',nac)])
    o+='<p class="rama materna" style="grid-area:8/1/span 2"><b>Familia de la madre</b>Almería y Rodalquilar</p>\n'+link(2,2,8)
    o+=gen(3,'Padres')+'<hr class="split" style="grid-area:6/3/auto/span 7">\n'
    o+=card(3,2,4,'ok','Padre',[('ok','Rafael José Gutiérrez Moya')],[('ok','De Jaén'),('ok','Hermana: María Soledad')])
    o+=card(3,6,4,'ok','Madre',[('ok','Eva María Navarro López')],[('ok','Nació en Almería')])
    o+=link(4,2,4)+link(4,6,4)
    o+=gen(5,'Abuelos')
    o+=card(5,2,2,'ok','Abuelo paterno',[('ok','Juan Gutiérrez Bares')],[('ok','De Villardompardo (Jaén)'),('ok','Hermano: Antonio')])
    o+=card(5,4,2,'ok','Abuela paterna',[('ok','María Moya Amor')],[('ok','De Villardompardo (Jaén)'),('ok','Hermano: Jesús')])
    o+=card(5,6,2,'ok','Abuelo materno',[('ok','Federico Navarro Esteban')],[('ok','De Almería'),('dat','Hermanos: Joaquín David, David y María Victoria')])
    o+=card(5,8,2,'ok','Abuela materna',[('ok','María Jesús López Martínez')],[('ok','De Rodalquilar (Almería)'),('ok','Hermanos: Guillermo, Daniel y Basilisa')])
    for f,c in ((2,''),(4,' dat'),(6,' dat'),(8,'')): o+=link(6,f,2,c)
    o+=gen(7,'Bisabuelos')
    o+=card(7,2,1,'ok','Padre del abuelo Juan',[('ok','Rafael Gutiérrez Blanca')],nota='Del campo, nacido hacia 1907')
    o+=card(7,3,1,'ok','Madre del abuelo Juan',[('ok','Soledad Bares Gay')],nota='Nacida hacia 1912')
    o+=card(7,4,1,'dat','Padre de la abuela María',[('dat','Francisco Moya Becerra')],nota='El de la tienda, nacido hacia 1910')
    o+=card(7,5,1,'dat','Madre de la abuela María',[('dat','Juana Amor Martos')],nota='La de la tienda, nacida hacia 1914')
    o+=card(7,6,1,'dat','Padre del abuelo Federico',[('dat','Federico Navarro Coromina')],nota='Farmacéutico, nacido en 1908')
    o+=card(7,7,1,'dat','Madre del abuelo Federico',[('dat','Una hija de David Estevan')],nota='Falta saber cuál de las cuatro')
    o+=card(7,8,1,'ok','Padre de la abuela María Jesús',[('ok','Nicolás López Vivancos')],nota='Mecánico, nacido hacia 1903')
    o+=card(7,9,1,'ok','Madre de la abuela María Jesús',[('ok','Basilisa Martínez')],nota='Una de sus hijas llevó su nombre')
    for f in range(2,10): o+=link(8,f,1,' recto '+('ok' if f in (3,8,9) else 'dat'))
    o+=gen(9,'Tatarabuelos')
    o+=card(9,2,1,'dat','',[('dat','Antonio Gutiérrez Escribano y Dulcenombre Blanca Anguita')],nota='Vivían en la calle José García')
    o+=card(9,3,1,'gap','',[('gap','Un Bares y una Gay; faltan los nombres')],nota='Él, quizá Juan, de Torredonjimeno')
    o+=card(9,4,1,'dat','',[('dat','Un Moya y una Becerra')],nota='Ella, quizá Segunda Becerra Cámara')
    o+=card(9,5,1,'dat','',[('dat','Un Amor y Carmen Martos Vílchez')],nota='Él, quizá Francisco o José Amor González')
    o+=card(9,6,1,'dat','',[('dat','Joaquín Navarro Saavedra y Victoria Coromina López')],nota='Probado: padres del farmacéutico')
    o+=card(9,7,1,'dat','',[('dat','David Estevan Gómez y María Echeverría Roncal')],nota='Dos hermanos del abuelo se llamaron David')
    o+=card(9,8,1,'gap','',[('gap','Un López y una Vivancos; faltan los nombres')])
    o+=card(9,9,1,'gap','',[('gap','Un Martínez, que desapareció, y su mujer')],nota='Faltan los nombres')
    return o+'</section>\n'
