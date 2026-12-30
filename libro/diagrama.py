# El árbol grande de cada familia, dibujado con cajas y líneas. De arriba abajo va la línea que llega hasta Juan, con cada pareja en
# una caja. De cada pareja cuelgan también sus otros hijos: en un ordenador, a la derecha; en el móvil se abren con un botón. Los
# hijos de esos hijos se abren siempre con un botón, que es una casilla y su rótulo. Las personas las lee gente.py.
import re
import familia as F, gente as G
V={'ok':'Probado','dat':'Con algún dato','sup':'Suposición','gap':'Falta'}
def ico(e): return f'<svg class="icon" aria-hidden="true"><use href="#{e}"/></svg>'
def signo(e): return f'<span class="vh">{V[e]}: </span>'
def sin(n): return n.startswith(('Un ','Una ','Su ','Otro ','Otra ','Los ','¿Un '))   # no se sabe el nombre
def nombre(n,f,his=''):
    s=' class="sin"' if sin(G.limpia(n)) or n[:1].islower() else ''; n=f'<a href="{his}">{n}</a>' if his else n
    return f'<b{s}>{n}</b>'+(f' <span>{f}</span>'.replace('† ','†\u00a0') if f else '')
def pareja(x):
    """Las parejas: nombre, fechas, enlace a su historia y clave, si son de la línea directa."""
    for n,fe,c in x['par']:
        p=F.P[c] if c else {'his':'','fechas':''}
        yield n,fe or ('' if x['boda'] and p['fechas'].startswith('casad') else p['fechas']),'#'+p['his'] if p['his'] else '',c or G.CLAVE.get(G.limpia(n),'')
def notas(x):
    """Lo que se cuenta debajo del nombre. «Su historia» sobra: ya es el enlace del nombre. «Los abuelos de Juan» va arriba, de rótulo."""
    t=[re.sub(r' ?<a href="#[^"]+">Su historia</a>\.?','',y).strip() for y in x['tx']]
    if x['boda']: t[:1]=[x['boda']+'. '+(t[0] if t else '')]
    return ''.join(f'<p class="tx">{y}</p>' for y in (re.sub(r'\s*Los (abuelos|padres) de Juan\.\s*',' ',z).strip() for z in t) if y)
botones=[0]
def boton(t,abierto=False):
    botones[0]+=1; return f'<input type="checkbox" class="vh" id="v{botones[0]}"{" checked" if abierto else ""}><label for="v{botones[0]}">{t}</label>'

# ---------- los hermanos, cada uno con su familia ----------
def rama(x,cl='',abierto=False):
    q=''.join('<p><i>y</i> '+nombre(n[0].lower()+n[1:] if sin(n) else n,f,h)+'</p>' for n,f,h,_ in pareja(x)); h=''
    if x['h']: h=boton(G.hijos(x['h'],False),abierto)+'<ul>'+''.join(map(rama,x['h']))+'</ul>'
    return f'<li class="{x["e"]}{cl}"><div class="caja {x["e"]}">{ico(x["e"])}<div><p>{signo(x["e"])}{nombre(x["nom"],x["fe"],x["his"])}</p>{q}{notas(x)}</div></div>{h}</li>'
def hermanos(l,fila):
    """De tres en tres o, si son dos o cuatro, de dos en dos. «p» es el primero de su fila, «u» el último y «f», el primero si hay otra fila debajo."""
    n=len(l); c=2 if n in (1,2,4) else 3
    cl=lambda i:(' p' if i%c==0 else '')+(' u' if i%c==c-1 or i==n-1 else '')+(' f' if i%c==0 and i//c<(n-1)//c else '')
    return f'<ul class="her" style="--c:{c};grid-row:{fila}">'+''.join(rama(x,cl(i)) for i,x in enumerate(l))+'</ul>'

# ---------- la línea que llega hasta Juan ----------
def rotulo(x,primera):
    """De quién es antepasado: «Bisabuelos del abuelo Juan». De los más antiguos, cuántas generaciones hay."""
    k=x['ks'][0]; a=F.abuelo(k)
    if not a or k==a: return G.may(F.pal(2 if a else 1,'p' if x['par'] else F.P[k]['sexo']))+' de Juan'
    n=F.nivel(k); d=' '+F.de(F.P[a]['corto'])
    return G.may(F.pal(n,'p' if len(x['ks'])>1 else F.P[k]['sexo']))+d if n<=4 else G.may(F.NUM[n])+' generaciones antes'+(d if primera else '')
def casa(k,aqui):
    """El enlace al árbol donde están los padres de alguien, si no es este mismo."""
    if k not in G.CASA: return ''
    arbol,i=G.CASA[k]; ir=arbol if arbol!=aqui[0] else f'fam-{k}' if i>aqui[1] else ''
    return f'<p class="ver"><a href="#{ir}">Su familia</a></p>' if ir else ''
def matrimonio(x,primera,aqui):
    k=x['ks'][0]; i=f' id="a-{k}"' if x['ancla'] else ''; p=''.join(f'<div>{nombre(n,f,h)}{casa(c,aqui)}</div>' for n,f,h,c in pareja(x))
    yo=f'<div>{ico(x["e"])}<div>{signo(x["e"])}{nombre(x["nom"],x["fe"],x["his"])}{casa(k,aqui) if primera else ""}</div></div>'
    return f'<div class="caja {x["e"]}{" ab" if k in F.ABUELOS else ""}"{i}><p class="pa">{rotulo(x,primera)}</p><div class="dos">{yo}'+(f'<div>{p}</div>' if p else '')+f'</div>{notas(x)}</div>'
def camino(x,unidos):
    """De los más antiguos hacia abajo, y los otros hijos de cada uno. Se para en quien ya está en un árbol anterior, casado con alguien de aquel."""
    L=[]; H=[]
    while x:
        d=[y for y in x['h'] if y['ks']]; L.append(x); H.append([y for y in x['h'] if not y['ks']])
        if len(d)>1: raise SystemExit(f'{x["n"]}: dos hijos en la línea directa')
        if x['ks'][0] in unidos and not H[-1]: break
        x=d[0] if d else None
    if H[-1]: raise SystemExit(f'{L[-1]["n"]}: sus hijos no están en la línea directa')
    unidos.update(c for x in L for *_,c in x['par'] if c); return L,H
def cadena(L,H,aqui,sitio=lambda i:f'grid-row:{i+1}',cabo=lambda i:'',rep=False):
    # la fila de los hermanos se alarga hasta la siguiente generación que los tiene
    con=[i+1 for i,h in enumerate(H) if h]+[len(L)]; o=''
    for i,x in enumerate(L):
        h=boton(G.hijos(H[i-1],True))+hermanos(H[i-1],f'{i+1}/span {next(j for j in con if j>i)-i}') if i and H[i-1] else ''
        sig=f' s-{L[i+1]["e"]}' if i+1<len(L) else ''; cl=' rep' if rep and i+1==len(L) else ''
        o+=f'<div class="g {x["e"]}{"" if x["par"] else " una"}{cl}">{h}<div class="iz{sig}" style="{sitio(i)}">{matrimonio(x,not i,aqui)}{cabo(i)}</div></div>'
    return f'<div class="cad">{o}</div>'
def titulo(L):
    n=L[-1]['n'].strip('¿?'); n=n[0].lower()+n[1:] if sin(n) else n; return f'<h4 id="fam-{L[-1]["ks"][0]}">La familia de {n}</h4>'
def dibuja(lineas,ancla):
    R=G.ramas(lineas); unidos=set(); otros=[x for x in R if not x['ks']]; C=[(i,*camino(x,unidos)) for i,x in enumerate(R) if x['ks']]
    if len(C)>1 and not any(h for _,_,H in C for h in H): o=juntas(C,ancla)
    else: o=''.join((titulo(L) if i else '')+cadena(L,H,(ancla,i)) for i,L,H in C)
    return f'<div class="dia">{o}'+('<ul class="sue">'+''.join(map(rama,otros))+'</ul>' if otros else '')+'</div>'
def juntas(C,ancla):
    """Si nadie tiene hermanos, en un ordenador van todos en el mismo dibujo: cada familia a la altura de su generación, en la primera columna que
    tenga sitio, y la línea de los padres de ella llega hasta su caja. En el móvil, una debajo de otra, y al final de cada una se repite la boda
    que las une («rep»)."""
    alto=max(F.nivel(L[0]['ks'][0]) for _,L,_ in C); une={L[-1]['ks'][0]:(j,L[-1]['e']) for j,(_,L,_) in enumerate(C) if j}; o=''; col=[]; llenas={}
    for j,(_,L,_) in enumerate(C):
        a=alto-F.nivel(L[0]['ks'][0]); filas=set(range(a,a+len(L)-(j>0))); c=min(j,1)
        while llenas.get(c,set())&filas: c+=1
        llenas.setdefault(c,set()).update(filas); col.append(c)
    for j,(i,L,H) in enumerate(C):
        def cabo(n): return ''.join(f'<i class="cabo {une[c][1]}" style="--j:{col[une[c][0]]-col[j]}"></i>' for *_,c in L[n]['par'] if c in une and L[-1] is not L[n])
        o+=(titulo(L) if j else '')+cadena(L,H,(ancla,i),lambda n:f'grid-area:{alto-F.nivel(L[n]["ks"][0])+1}/{col[j]+1}',cabo,j>0)
    return f'<div class="jun" style="--c:{max(col)+1}">{o}</div>'
def lista(lineas):
    """Una familia suelta, dentro de una historia: se ven todos desde el principio."""
    return '<div class="dia"><ul class="sue una">'+''.join(rama(x,abierto=True) for x in G.ramas(lineas))+'</ul></div>'
