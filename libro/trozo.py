# El trozo de árbol que va al principio de cada historia: arriba, los más antiguos; abajo, el abuelo o la abuela que ya se conoce;
# y marcados, aquellos de los que se habla.
import html
import familia as F, gente as G
def caja(nom,fe,col,padre,e,marcada=False,his='',abuelo='',sin=False):
    return dict(nom=nom,fe=fe,col=col,pa=padre,e=e,m=marcada,his=his,ab=abuelo,sin=sin)
def directa(k,col,padre,marcadas,propia):
    """Alguien de la línea directa. «padre» dice de dónde cuelga en la fila de arriba: la pareja, una columna o nada."""
    p=F.P[k]; ab={'m':'Abuelo','f':'Abuela'}[p['sexo']] if k in F.ABUELOS else ''; hp=F.padres(k)
    return caja(G.DE[k]['n'] if ab else G.may(p['corto']),p['fechas'],col,padre,max((F.P[x]['g'] for x in hp),key=F.PEOR.get,default='ok'),
        k in marcadas,p['his'] if p['his']!=propia else '',ab,not p['pila'])
def filas(de,propia):
    """«de» dice a quién se marca: claves de la línea directa o nombres de los árboles («Nombre=rótulo»), separados por «;».
    «solo clave» deja en la fila de arriba a uno de los dos padres: es para los medio hermanos."""
    marcadas=[]; lados=[]; solo=''
    for t in de.split(';'):
        t=t.strip()
        if t.startswith('solo '): solo=t[5:]
        elif all(x in F.P for x in t.split()): marcadas+=t.split()
        else:
            n,_,r=t.partition('='); x=G.busca(n.strip()); via=[x]
            while not via[-1]['pa']['ks']: via.append(via[-1]['pa'])
            lados.append((via[::-1],r.strip()))
    if not lados: # solo antepasados: cada fila es una pareja
        top=max(marcadas,key=F.nivel); l=F.linea(top); l=l[:l.index(F.abuelo(top))+1]; R=[]
        for i,z in enumerate(l[:-1]):
            par=F.padres(l[i+1]); R.append((len(par),[directa(y,c,'par' if i and y==z else None,marcadas,propia) for c,y in enumerate(par)]))
        return R+[(1,[directa(l[-1],0,'par',marcadas,propia)])]
    # hermanos, tíos o primos: arriba, los padres comunes; en la primera columna baja la línea directa y en las otras, los demás
    com=max((v[0]['pa'] for v,_ in lados),key=lambda x:F.nivel(x['ks'][0])); k=next(y['ks'][0] for y in com['h'] if y['ks']); l=F.linea(k); l=l[:l.index(F.abuelo(k))+1]
    arriba=[solo] if solo else sorted(com['ks'],key=lambda z:F.P[z]['sexo']!='m'); top=F.nivel(com['ks'][0]); n=len(lados)+1
    R=[(len(arriba),[directa(z,c,None,marcadas,propia) for c,z in enumerate(arriba)])]+[(n,[directa(z,0,0 if i else 'par',marcadas,propia)]) for i,z in enumerate(l)]
    for c,(v,r) in enumerate(lados,1):
        i=top-F.nivel(v[0]['pa']['ks'][0])+1
        for j,x in enumerate(v):
            fin=j+1==len(v); varios=fin and (' y ' in r or ',' in r)
            R[i+j][1].append(caja(r if fin and r else x['n'],'' if varios else G.anos(x['fe']),c,c if j else 'par' if i==1 else 0,x['e'],fin,x['his'].lstrip('#') if x['his']!='#'+propia else '',sin=x['n'].startswith(('Un ','Una '))))
    return R
def recoge(R):
    """Si hay demasiadas generaciones, las de en medio se quedan en una línea."""
    a=max(1,max(i for i,(_,f) in enumerate(R) if any(c['m'] for c in f)))+1; b=len(R)-2
    return R[:a]+[b-a]+R[b:] if len(R)>6 and b-a>1 else R
def dibuja(de,propia=''):
    o=''; ant=None; x=lambda c,n:100*(c+.5)/n
    for f in recoge(filas(de,propia)):
        if isinstance(f,int): # el hueco sigue colgando de la misma columna
            i=x(0,ant[0]) if ant[0]>1 and not ant[2] else 50
            o+=f'<p class="mas" style="--x:{i:.4g}%"><span>{F.NUM[f]} generaciones más</span></p>'; ant=(ant[0],i,ant[2]); hueco=True; continue
        n,cs=f; s=''
        for c in cs:
            if ant is None or c['pa'] is None: continue
            x0=ant[1] if isinstance(ant[1],float) or ant[1]==50 else 50 if c['pa']=='par' else x(c['pa'],ant[0]); x1=x(c['col'],n)
            s+=f'<path class="{c["e"]}" d="M{x0:.4g} 0V8H{x1:.4g}V16"/>'
        if ant: o+=f'<svg viewBox="0 0 100 16" preserveAspectRatio="none" aria-hidden="true">{s}</svg>'
        pareja=len(cs)==2 and sum(c['pa'] is None for c in cs)>=1
        o+=f'<div class="f{" pareja" if pareja else ""}" style="--c:{n}">'
        for c in cs:
            q=html.escape(c['nom'],False); q=f'<a href="#{c["his"]}">{q}</a>' if c['his'] else q
            cl=' '.join(z for z,y in (('m',c['m']),('ab',c['ab']),('sin',c['sin'] and not c['m'])) if y)
            o+=f'<p{" class="+chr(34)+cl+chr(34) if cl else ""} style="grid-column:{c["col"]+1}">'+(f'<i>{c["ab"]}</i>' if c['ab'] else '')+f'<b>{q}</b>'+(f'<span>{c["fe"]}</span>' if c['fe'] else '')+'</p>'
        o+='</div>'; ant=(n,None,pareja or n==1)
    return f'<div class="trozo" role="group" aria-label="Dónde está en el árbol">{o}</div>'
def alto(de):
    """Lo que ocupa en la columna de la derecha, en píxeles."""
    return sum(38 if isinstance(f,int) else 16+max(-(-len(c['nom'])//(26 if f[0]<3 else 16))*18+(16 if c['fe'] else 0)+(15 if c['ab'] else 0)+15 for c in f[1]) for f in recoge(filas(de,'')))
