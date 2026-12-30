# El árbol completo del final. Sale de familia.py (la línea directa) y de los árboles de los capítulos (hermanos, parejas e hijos).
# En un ordenador cada generación es una columna y los padres van a la derecha. En el móvil, arbol.js enseña una persona cada vez,
# con sus padres y sus abuelos encima; sin JavaScript se ve la lista, con los padres debajo y un poco más adentro.
import re
import familia as F, gente as G
V={'ok':'Probado','dat':'Con algún dato','sup':'Suposición','gap':'Falta'}
def ico(e): return f'<svg class="icon" aria-hidden="true"><use href="#{e}"/></svg><span class="vh">{V[e]}: </span>'
def y(n): return n[:1].lower()+n[1:] if n.startswith(('Un ','Una ')) else n
total=set()
# En los árboles de cada familia el signo mira hacia arriba, al padre. Aquí es entre hermanos, y a veces se sabe más de eso.
HERMANOS={'Segunda Becerra Cámara':'dat'}
def cuenta(n):
    """Una línea puede juntar a varios hermanos: «Luisa y Carmen Bares Torres»."""
    if n.startswith(('Un ','Una ','Otra ','Su ','Los ')): return
    m=re.match(r'^((?:[^,]+, )*[^,]+?) (?:y|e) (\S+(?: \S+)?) (\S+ \S+)$',n) if ', ' in n or re.match(r'^\S+(?: \S+)? (y|e) \S+(?: \S+)? \S+ \S+$',n) else None
    if m and ' de ' not in n:
        for x in m[1].split(', ')+[m[2]]: total.add(x+' '+m[3])
    else: total.add(n)
def hermanos(k):
    """Los otros hijos de los mismos padres, en cualquiera de los árboles en que sale."""
    o=[]; ya=set()
    for x in G.NODOS:
        if x['ks'] and x['ks'][0]==k and x['pa'] and x['pa']['pa'] is not None:
            for h in x['pa']['h']:
                if not h['ks'] and h['n'] not in ya: ya.add(h['n']); o.append(h)
    return o
def nombre(k): return 'Juan Gutiérrez Navarro' if k=='juan' else G.DE[k]['n'] if k in G.DE and F.linea(k).index('juan') in (1,2) else G.may(F.P[k]['corto'])
def otras(k):
    """Las otras parejas que tuvo alguien de la línea directa."""
    o=[]; ya={nombre(x) for x in F.padres(F.P[k]['hijo'])}
    for x in G.NODOS:
        if x['ks'] and x['ks'][0]==k:
            for n,fe,c in x['par']:
                n=G.limpia(n)
                if not c and n not in ya and not n.startswith('Su '): ya.add(n); o.append((n,G.anos(fe)))
    return o
def fe(t): return f' <span>{t}</span>'.replace('† ','†\u00a0') if t else ''
def lado(x):
    """Un hermano, un tío o un primo, con su pareja y sus hijos."""
    n=x['n']; cuenta(n); q=f'<a href="{x["his"]}">{n}</a>' if x['his'] else n
    t=f'<b>{q}</b>'+fe(G.anos(x['fe']))
    for p,f,_ in x['par']:
        p=G.limpia(p)
        if p.startswith('Su '): continue
        cuenta(p.split(',')[0]); t+=f' <i>y</i> <b>{y(p.split(",")[0])}</b>'+fe(G.anos(f))
    m=re.search(r'(primer|segundo) matrimonio',' '.join(x['tx']))
    if m: t+=f' <span>del {m[0]}</span>'
    return f'<li>{ico(HERMANOS.get(n,x["e"]))}<div><p>{t}</p>'+('<ul>'+''.join(map(lado,x['h']))+'</ul>' if x['h'] else '')+'</div></li>'
GRADO={1:('Padre','Madre'),2:('Abuelo','Abuela'),3:('Bisabuelo','Bisabuela'),4:('Tatarabuelo','Tatarabuela')}
def rotulo(k,n):
    """Lo que en el móvil dice de quién es padre o madre."""
    if not n: return ''
    p=F.P[k]; h=F.P[p['hijo']]; s=p['sexo']=='f'; de=('madre' if s else 'padre')+' de '+quien(h)
    if n==1: return GRADO[1][s]
    return GRADO[n][s]+', '+de if n<=4 else G.may(de)
hondo=[0]
def quien(h):
    """Cómo se nombra a alguien del que solo queda el apellido: «ese Bares»."""
    return h['pila'] or (('esa ' if h['sexo']=='f' else 'ese ')+h['corto'].split()[1].strip(',') if h['corto'].startswith('un') else 'esa mujer' if h['sexo']=='f' else 'él')
def persona(k,n=0):
    p=F.P[k]; hondo[0]=max(hondo[0],n); pa=F.padres(k); her=hermanos(k); nom=nombre(k)
    if p['pila']: total.add(nom)
    q=f'<a href="#{p["his"]}">{nom}</a>' if p['his'] else nom
    t=f'<p class="g">{rotulo(k,n)}</p>' if n else ''
    t+=f'<p class="nm">{ico(p["g"])}<b>{q}</b></p>'+(f'<p class="fe">{p["fechas"]}</p>' if p['fechas'] else '')
    for o,f in otras(k): cuenta(o); t+=f'<p class="ot">{"También casada" if p["sexo"]=="f" else "También casado"} con {o}{fe(f)}</p>'
    h=f'<div class="her"><p>{"Hermanos" if len(her)>1 or re.search(", | y ",her[0]["n"]) else "Su hermana" if her[0]["n"].split()[0][-1]=="a" else "Su hermano"}</p><ul>{"".join(map(lado,her))}</ul></div>' if her else ''
    # unos padres de los que solo quedan los apellidos van en una sola tarjeta
    if len(pa)==2 and all(not F.P[x]['pila'] and not F.padres(x) and not hermanos(x) for x in pa):
        a,b=(F.P[x] for x in pa); hondo[0]=max(hondo[0],n+1); w=max((a['g'],b['g']),key=F.PEOR.get); fch=a['fechas'] or b['fechas']; his=a['his'] or b['his']
        nn=G.may(a['corto'])+(', y ' if ',' in a['corto'] else ' y ')+b['corto']; nn=f'<a href="#{his}">{nn}</a>' if his else nn
        sub=f'<ul class="pad"><li class="n {w} sin"><div class="yo"><div class="t"><p class="g">{("Padres","Abuelos","Bisabuelos","Tatarabuelos")[n]+", padres de "+quien(p) if n<4 else "Padres de "+quien(p)}</p><p class="nm">{ico(w)}<b>{nn}</b></p>{f"<p class=fe>{fch}</p>" if fch else ""}</div></div></li></ul>'
    else: sub='<ul class="pad">'+''.join(persona(x,n+1) for x in pa)+'</ul>' if pa else ''
    v=f' v-{F.P[pa[1]]["g"]}' if len(pa)>1 else ''
    return f'<li class="n {p["g"]}{" con" if pa else ""}{"" if p["pila"] else " sin"}{v}"><div class="yo" id="t-{k}" data-n="{p["pila"] or p["corto"].split(",")[0]}"><div class="t">{t}</div>{h}</div>{sub}</li>'
IR=[('Gutiérrez','rafael_gb'),('Bares','soledad_bg'),('Moya','francisco_mb'),('Becerra','maria_bc'),('Amor','juana_am'),('Navarro','federico_nc'),('Saavedra','juana_sm'),('Medina','dolores_mm'),('Coromina','victoria_cl'),('Estevan','maria_ee'),
 ('Echeverría','maria_er'),('Patrullo','gabriela_pm'),('Gaintza','micaela_zm'),('Roncal','pilar_rb'),('López','nicolas_lv'),('Vivancos','soledad_vp'),('Martínez','basilisa_m')]
def dibuja():
    t=persona('juan'); g=['Juan','Padres','Abuelos','Bisabuelos','Tatarabuelos']+[f'{i} generaciones atrás' for i in range(5,hondo[0]+1)]
    return '<p class="ir"><span>Ir a los</span> '+' '.join(f'<a href="#t-{k}">{a}</a>' for a,k in IR)+'</p><div class="pasea"></div>'+\
     '<div class="marco"><div class="mando"><button type="button" data-z="1.2" aria-label="Más grande">+</button><button type="button" data-z=".8333" aria-label="Más pequeño">−</button><button type="button" data-p>Ver en grande</button></div>'+\
     f'<div class="todos" tabindex="0" role="region" aria-label="El árbol completo"><div class="lienzo"><p class="gens" aria-hidden="true">{"".join(f"<span>{x}</span>" for x in g)}</p><ul class="t0">{t}</ul></div></div></div>'
if __name__=='__main__':
    h=dibuja(); print(len(h),len(total),hondo); print(sorted(total))
