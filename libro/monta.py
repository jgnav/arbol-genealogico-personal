# Monta la web de la familia: junta los capítulos de libro/, cambia las marcas por HTML y deja en docs/ las tres páginas
# (la portada, la rama de Jaén y la de Almería), el estilo y las imágenes.
#   python3 libro/monta.py
# Cómo se escribe un capítulo está explicado en README.md.
import datetime, functools, hashlib, html, io, itertools, json, math, os, re, sys
sys.dont_write_bytecode=True
from html.parser import HTMLParser
from PIL import Image
AQUI=os.path.dirname(os.path.abspath(__file__))+'/'; RAIZ=os.path.dirname(AQUI[:-1])+'/'
sys.path.insert(0,AQUI)
from arbol import arbol
import familia as F, gente as G, todos, trozo
WEB=RAIZ+'docs/'; URL='https://jgnav.github.io/arbol-genealogico-personal/'
FICHAS=json.load(open(AQUI+'fichas.json',encoding='utf-8')); COM=json.load(open(AQUI+'commons.json',encoding='utf-8'))
IMG=[RAIZ+'material/fotos/',RAIZ+'material/recortes/']
MESES='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
HOY=datetime.date.today(); FECHA=f'{HOY.day} de {MESES[HOY.month-1]} de {HOY.year}'
usadas=[]; vistos={}; enlazados={}; puestas=set()

# ---------- imágenes ----------
def busca(k):
    for d in IMG:
        for e in ('.jpg','.png'):
            if os.path.exists(d+k+e): return d+k+e
    # Los originales no se suben: en otro ordenador se usan las imágenes que ya están en la web
    import glob
    h=sorted(glob.glob(WEB+f'img/{k}-*.*'),key=lambda p:-os.path.getsize(p))
    if h: return h[0]
    raise SystemExit('falta la imagen '+k)
TIPOS=AQUI+'imagenes.json'
SON_REC=set(json.load(open(TIPOS,encoding='utf-8'))) if os.path.exists(TIPOS) else set()
def ES_REC(p): return '/recortes/' in p or re.sub(r'-\d+\.\w+$','',os.path.basename(p)) in SON_REC and WEB in p
CACHE=RAIZ+'material/cache/'; os.makedirs(CACHE,exist_ok=True)
def imagen(k,ancho,calidad=74,foto=False):
    """Deja la imagen reducida en docs/img/ y devuelve su dirección y su tamaño."""
    p=busca(k)
    if ES_REC(p): SON_REC.add(k)
    c=CACHE+hashlib.sha1(open(p,'rb').read()+f'{ancho}/{calidad}/{ES_REC(p) and not foto}'.encode()).hexdigest()
    if not os.path.exists(c):
        if p.startswith(WEB): b=open(p,'rb').read(); z=Image.open(p).size; t='png' if p.endswith('.png') else 'jpeg'
        else: t,z,b=codifica(p,ancho,calidad,foto)
        open(c+'.t','wb').write(f'{t} {z[0]} {z[1]}\n'.encode()+b); os.replace(c+'.t',c)
    cab,_,b=open(c,'rb').read().partition(b'\n'); t,w,h=cab.decode().split(); z=(int(w),int(h))
    usadas.append((k,z,len(b)))
    n=f'img/{k}-{w}.'+{'jpeg':'jpg','png':'png'}[t]; d=WEB+n
    if not os.path.exists(d) or open(d,'rb').read()!=b: open(d,'wb').write(b)
    puestas.add(n); return n,z
def codifica(p,ancho,calidad,foto=False):
    im=Image.open(p); rec=ES_REC(p) and not foto   # un retrato sacado del periódico se guarda como foto
    if im.mode in ('RGBA','P','LA'):
        im=im.convert('RGBA'); f=Image.new('RGB',im.size,(255,255,255)); f.paste(im,mask=im.split()[-1]); im=f
    if im.size[0]>ancho: im=im.resize((ancho,round(im.size[1]*ancho/im.size[0])),Image.LANCZOS)
    b=io.BytesIO()
    if rec:
        g=im.convert('L').quantize(6); g.save(b,'PNG',optimize=True); t='png'
        c=io.BytesIO(); im.convert('L').save(c,'JPEG',quality=58,optimize=True)
        if len(c.getvalue())<len(b.getvalue()): b=c; t='jpeg'
    else: im.convert('RGB').save(b,'JPEG',quality=calidad,optimize=True,progressive=True); t='jpeg'
    return t,im.size,b.getvalue()
def img(src,a,b,alt,estilo='',ya=False):
    """Cada imagen se carga cuando se llega a ella, salvo las de arriba del todo."""
    lz=' loading="lazy" decoding="async"' if not ya else ''
    return f'<img src="{src}" width="{a}" height="{b}" alt="{alt}"{estilo}{lz}>'

# ---------- marcas ----------
ICO={'ok':'Probado','dat':'Con algún dato','sup':'Suposición','gap':'Falta'}
def ico(e): return f'<svg class="icon" aria-hidden="true"><use href="#{e}"/></svg>'
def may(t): return t[:1].upper()+t[1:]
def limpia(x): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',x)).strip()
def tag(c,t,x): return f'<p class="tag {c}">{ico(c)}<span><b>{t}</b> {x}</span></p>'
def fig(k,cl,alt,pie,cred='',ir=''):
    """«ir», si lo lleva, es la página a la que lleva la foto."""
    cl,_,pos=cl.partition('@'); cl=cl.strip(); tipo=cl.split(' ')[0]
    w={'abre':1280,'lamina':1100}.get(tipo,840); src,(a,b)=imagen(k,w); rec=ES_REC(busca(k))
    lz=f' style="object-position:{pos}"' if pos else f' style="max-width:{round(a*1.15)+14}px"' if rec and tipo!='media' else ''
    cr=f' <span class="cred">{cred}</span>' if cred else ''
    im=img(src,a,b,html.escape(alt),lz,tipo in ("lado","abre"))
    if ir: im=f'<a href="{ir}" tabindex="-1" aria-hidden="true">{im}</a>'
    return f'<figure class="fig {cl}{" rec" if rec else ""}">{im}<figcaption>{pie}{cr}</figcaption></figure>'
def rec(k,pie,cl='',orden=''):
    """Recorte de un documento: el periódico, la fecha y el enlace salen de su ficha. Los acabados en _c están acortados."""
    b=k.removesuffix('_c'); fuente,url=FICHAS[b]; per,_,fecha=fuente.partition(', '); vistos[b]=vistos.get(b,0)+1
    src,(a,b)=imagen(k,1100 if 'ancho' in cl else 620,foto='retrato' in cl)
    u=html.escape(url); alt=html.escape(f'Recorte de {fuente}. '+limpia(pie))
    lz=f' style="max-width:{round(a*1.1)}px"' if a<620 and 'ancho' not in cl and 'media' not in cl else ''
    fecha=fecha.replace(', p. ',',\u00a0p.\u00a0'); f=f'<a class="fuente" href="{u}"><i>{per}</i>, {fecha}</a>'
    orden=f' style="order:{orden}"' if orden else ''
    return f'<figure class="fig rec {cl}"{orden}><figcaption>{pie} {f}</figcaption><a href="{u}" tabindex="-1" aria-hidden="true">{img(src,a,b,alt,lz)}</a></figure>'
def tiras(k,pie,n,abrir):
    """Un recorte entero que en el periódico es una columna muy larga: la cabecera (k_0) y n tiras (k_1, k_2…), una al lado
    de otra. En el móvil van seguidas y se ve el principio; el botón «abrir» enseña el resto."""
    fuente,url=FICHAS[k]; per,_,fecha=fuente.partition(', '); vistos[k]=vistos.get(k,0)+1; u=html.escape(url); o=''
    for i in range(int(n)+1):
        src,(a,b)=imagen(f'{k}_{i}',900 if i==0 else 440); al=f'Titular en {fuente}' if i==0 else f'{fuente}, parte {i} de {n}'
        o+=img(src,a,b,html.escape(al))
    fecha=fecha.replace(', p. ',',\u00a0p.\u00a0')
    return f'<figure class="fig rec tiras"><figcaption>{pie} <a class="fuente" href="{u}"><i>{per}</i>, {fecha}</a></figcaption><input type="checkbox" class="vh" id="ver-{k}"><div>{o}</div><label for="ver-{k}">{abrir}</label></figure>'
def cara(k,nombre,estado,rel,texto):
    src,(a,b)=imagen(k,400,80)
    return f'<li>{img(src,a,b,"Retrato de "+html.escape(limpia(nombre)))}<b>{nombre}</b><p class="tag {estado}">{ico(estado)}<span>{rel}</span></p><p>{texto}</p></li>'
def marca(m):
    p=[x.strip() for x in m[1].split('|')]; c,_,r=p[0].partition(' ')
    f={'fig':fig,'tag':tag,'rec':rec,'tiras':tiras,'cara':cara}.get(c)
    if not f: raise SystemExit('marca desconocida: '+m[0][:80])
    return f(r.strip(),*p[1:])
def enl(u,t,titulo=''): return f'<a href="{html.escape(html.unescape(u))}"'+(f' title="{html.escape(titulo)}"' if titulo else '')+f'>{t}</a>'
def bne(r):
    """«frase + palabra/desde/hasta»: la búsqueda en la Hemeroteca de la Biblioteca Nacional. De los periódicos con derechos
    solo se ven unas líneas, y así se llega a ellas. Las fechas, como 1967-08-13; si solo va una, es ese día."""
    from urllib.parse import quote_plus as q
    f,_,d=r.partition('/'); a,_,b=[x.strip() for x in f.partition('+')]; d,_,h=d.partition('/'); h=h or d
    w='&f=text&o={}&w={}'
    return 'https://hemerotecadigital.bne.es/hd/es/results?o=&w='+q(f'"{a}"')+w.format('' if b else 'o',q(b))+w.format('n','')+w.format('','')+w.format('o','')+w.format('n','')+\
        f'&f=text&p=0%7E0%7E0%7E0&g=p&g=o&g=drs&g=eld&g=spd&d=date&d={d}&d={h}&l=50&t=date-asc&g=e&x=&upload='
def enlace(m):
    p=[x.strip() for x in m[1].split('|')]; c,_,r=p[0].partition(' '); r=r.strip(); i,_,n=r.partition('/')
    if c in 'kK' and len(p)==1: t=F.parentesco(r); return may(t) if c=='K' else t
    if len(p)!=2: raise SystemExit('enlace mal: '+m[0][:90])
    if c=='a': return enl(r,p[1])
    if c=='f': enlazados[r]=enlazados.get(r,0)+1; return enl(FICHAS[r][1],p[1],FICHAS[r][0])
    if c=='d': return enl(f'https://app.dipalme.org/pandora/viewer.vm?id={i}&page={n}',p[1])
    if c=='b': return enl(f'https://bophistorico.dipujaen.es/viewer.vm?id={i}&page={n}&lang=es&view=bop',p[1])
    if c=='p': # el número del ejemplar y la página
        if not n.isdigit() or int(n)>99: raise SystemExit('página de la prensa histórica: '+m[0][:80])
        return enl(f'https://prensahistorica.mcu.es/es/catalogo_imagenes/grupo.do?path={i}&presentacion=pagina&posicion={n}',p[1])
    if c=='j': return enl(f'https://ws096.juntadeandalucia.es/archivaWeb/documento/{r}',p[1])
    if c=='c': return enl(f'https://archivo.dipujaen.es/viewer.vm?id=000{i}&page={n}&lang=es&view=ap',p[1])
    if c=='h': return enl(bne(r),p[1])
    if c=='v': return enl(f'https://hemerotecadigital.bne.es/hd/es/viewer?id={i}&page={n}',p[1])
    if c=='n': return enl(f'https://navarra.archivoabierto.es/portalArchivo/registro?id={r}',p[1])
    raise SystemExit('enlace desconocido: '+m[0][:80])

# ---------- el reparto de los recortes ----------
# Cada recorte va al lado del párrafo que lo cuenta. Si no caben todos a la altura del texto, el que sobra se pone
# debajo de su párrafo, y si son varios, en una fila al acabar ese trozo de la historia. Las medidas son las de estilo.css en un ordenador.
LADO,FILA,DENTRO,TODO=415,374,520,1168
@functools.lru_cache(None)
def tam(k): return Image.open(busca(k)).size
def alto_fig(k,pie,ancho,cl='',es_rec=True):
    a,b=tam(k); w=ancho
    if es_rec: b=b*min(a,620)/a; a=min(a,620); w=min(ancho,a*1.1) if a<620 else ancho
    if 'media' in cl: w=min(w,300)
    h=w*2/3 if 'bajo' in cl else (w-14)*b/a+14
    return h+math.ceil(len(limpia(pie))*7.1/ancho)*20.3+(26 if es_rec else 8)+28
def alto_txt(t):
    """Lo que ocupa un párrafo, un título o una lista en la columna del texto (697 píxeles)."""
    t=re.sub(r'\{\{\w ?[^|}]*\|(.*?)\}\}',r'\1',t,flags=re.S)
    if t.startswith('<ul'): return sum(math.ceil((len(limpia(x))+3)/78)*27.5+8 for x in re.findall(r'<li\b.*?</li>',t,re.S))+17
    n=len(limpia(re.sub(r'^\[\[tag \w+\||\]\]$','',t)))
    if t.startswith('[[tag'): return math.ceil(n/92)*21+14
    if t.startswith('<h'): return math.ceil(n/50)*30+18
    return math.ceil(n/81)*27.5+17
def columnas(L):
    """Reparte los recortes de una fila en columnas parecidas de altas, sin perder el orden."""
    n=min(3,len(L)); C=[[] for _ in range(n)]; H=[0]*n
    for x in L: i=H.index(min(H)); C[i].append(x); H[i]+=x['fila']
    return C,H
def reparte(T,resto,final):
    """T: los trozos de un apartado. resto: lo que asoman por abajo las imágenes del apartado anterior.
    Prueba todas las maneras: al lado del texto, uno debajo de su párrafo o varios en fila, y se queda con la más recogida."""
    R=[i for i,x in enumerate(T) if x['c']=='rec' and not x['fija']]; mejor=None
    for n in range(min(len(R),8)+1):
        for S in itertools.combinations(R,n):
            y=0; fy=resto; lejos=0; debajo=0
            for i,x in enumerate(T):
                if x['c']=='txt': y+=x['alto']+debajo; debajo=0
                elif i not in S: p=max(y,fy); lejos+=max(0,p-y-60)*.25; fy=p+x['lado']
                elif n==1: debajo=x['dentro']
            asoma=max(0,fy-y); coste=max(y,fy)+lejos+asoma*(.6 if final or n>1 else .2); queda=asoma
            if n==1: coste+=80
            if n>1: C,H=columnas([T[i] for i in S]); m=max(H); coste+=m+60+max(0,y-fy)*.35+sum(m-h for h in H)*FILA/TODO*.5; queda=0
            if mejor is None or coste<mejor[0]-1e-6: mejor=(coste,S,queda)
    return mejor[1],mejor[2]
MARCA=r'\[\[(?:rec|fig|tiras) (?:(?!\]\]).)*\]\]'
PIEZA=re.compile(r'((?:\[\[fig \S+\|[^|]*\bmedio\b(?:(?!\]\]).)*\]\]\s*){2}|'+MARCA+r'|\[\[tag (?:(?!\]\]).)*\]\]|<div class="album.*?</div>|<(p|ul|h3|h4)\b[^>]*>.*?</\2>|@(?:ramaje|plano)\b.*?\n@fin)\s*',re.S)
def coloca(t,resto=0):
    """Pone cada imagen junto a su párrafo, o en la fila del final de su apartado."""
    i=0; P=[]
    for m in PIEZA.finditer(t):
        if t[i:m.start()].strip(): raise SystemExit('no sé colocar: '+t[i:m.start()].strip()[:120])
        i=m.end(); x=m[1].strip(); d={'h':x,'c':'txt'}
        if x.startswith('[['):
            p=[y.strip() for y in x[2:-2].split('|')]; c,_,k=p[0].partition(' ')
            if c=='tag': d['alto']=alto_txt(x)
            elif c=='tiras' or re.search(r'\|(ancho\]\]|lamina[ |@])',x): d['c']='ancho'
            elif c=='rec': cl=p[2] if len(p)>2 else ''; d|={'c':'rec','fija':'fija' in cl,'lado':alto_fig(k,p[1],LADO,cl),'fila':alto_fig(k,p[1],FILA),'dentro':alto_fig(k,p[1],DENTRO)}
            elif x.count('[[fig ')==2: d|={'c':'fig','lado':250+90,'h':f'<div class="fig par">{x}</div>'}
            else: d|={'c':'fig','lado':alto_fig(k,p[3]+' '+(p[4] if len(p)>4 else ''),LADO,p[1],False)}
        elif x[0]=='@' or x.startswith('<div'): d['c']='ancho'
        else: d['alto']=alto_txt(x)
        P.append(d)
    if t[i:].strip(): raise SystemExit('no sé colocar: '+t[i:].strip()[:120])
    # apartados: de subtítulo a subtítulo, o de imagen ancha a imagen ancha
    A=[[]]
    for x in P:
        if x['h'].startswith('<h4') or x['c']=='ancho': A.append([])
        A[-1].append(x)
        if x['c']=='ancho': A.append([])
    A=[a for a in A if a]; o=''
    for n,a in enumerate(A):
        if a[0]['c']=='ancho': o+=a[0]['h']+'\n'; resto=0; continue
        fin=n+1==len(A) or A[n+1][0]['c']=='ancho'; S,resto=reparte(a,resto,fin); junto=debajo=''
        for i,x in enumerate(a):
            if x['c']=='txt':
                if junto and re.match(r'<(p|ul)',x['h']): o+=f'<div class="junto">{junto}{x["h"]}</div>\n'; junto=''
                else: o+=x['h']+'\n'
                if re.match(r'<(p|ul)',x['h']): o+=debajo; debajo=''
            elif i not in S: junto+=x['h']
            elif len(S)==1: debajo=x['h'].replace(']]','|dentro]]')+'\n'
        if junto: raise SystemExit('imagen sin párrafo detrás: '+junto[:90])
        if len(S)>1:
            L=[a[i] for i in S]; C,_=columnas(L); num={id(x):i for i,x in enumerate(L)}
            o+=f'<div class="album recs n{len(C)}">'+''.join('<div>'+''.join(x['h'].replace(']]',f'|{num[id(x)]}]]') if x['h'].count('|')>1 else x['h'].replace(']]',f'||{num[id(x)]}]]') for x in c)+'</div>' for c in C)+'</div>\n'
    return o

# ---------- dónde estamos ----------
def barra(rama,corto,arbol_de):
    """El renglón de encima de cada familia. Se queda arriba mientras se lee, para saber siempre en qué rama estamos."""
    if ' y los ' in corto: corto=corto.replace('Los ','').replace(' y los ',' y ')
    a=f'<a href="#{arbol_de}">Árbol</a>' if arbol_de else ''
    return f'<div class="aqui"><p><a href="#{rama[0]}"><span class="ab">Rama de </span>{rama[1]}</a><i>›</i><b>{corto}</b></p><p>{a}<a href="#familias">Familias</a></p></div>'
def titulos(s):
    """«<h3>Título | 1908–1993</h3>»: los años van en el mismo título, más finos."""
    return re.sub(r'(<h[1-4]\b[^>]*>)([^<|]*(?:<i>.*?</i>[^<|]*)*) \| ([^<|]+)(</h[1-4]>)',r'\1\2 <span class="anos">\3</span>\4',s)
def historia(m):
    """Una historia. Debajo del título, de quién habla, con sus fechas: «Nombre | fechas // Nombre | fechas».
    Cada recorte o foto va escrito justo antes del párrafo al que acompaña."""
    t=m[2]
    def personas(q):
        o=''
        for x in q[1].split(' // '): n,_,f=x.partition(' | '); o+=f'<span><b>{n}</b>'+(f' {f}' if f else '')+'</span>'
        return '<p class="quien">'+o.replace('† ','†\u00a0')+'</p>'
    t=re.sub(r'<p class="quien">(.*?)</p>',personas,t,flags=re.S)
    de=re.search(r' de="([^"]*)"',m[1])
    if not de: return f'<article {m[1]}>{coloca(t)}</article>'
    propia=re.search(r'id="([^"]+)"',m[1])[1]; t=coloca(t,trozo.alto(de[1])+32)
    return f'<article {m[1].replace(de[0],"")}>'+re.sub(r'^\s*(<h3\b.*?</h3>\s*(?:<p class="quien">.*?</p>)?)',lambda q:f'<header class="cab">{trozo.dibuja(de[1],propia)}{q[1]}</header>',t,count=1,flags=re.S)+'</article>'

# ---------- árboles hacia los lados ----------
def corta(ks,nom,de_quien):
    """El parentesco en una palabra. El primero de cada árbol dice además de quién: «Abuelo del abuelo Federico»."""
    k=ks[0]; n=F.nivel(k)
    if n==0: return ''
    t=F.pal(n,'p' if len(ks)>1 else F.P[k]['sexo']) if n<=4 else f'{F.NUM[n]} generaciones antes'
    if de_quien: t+=' '+F.de(F.P[F.abuelo(k)]['corto']); de_quien.clear()
    return t
botones=[0]
def ramaje(lineas):
    """Cada persona, una línea «- ok*clave Nombre | fechas | × Pareja ; fechas ; boda | texto». El sangrado de dos espacios dice
    de quién es hijo; * o ~ marcan la línea directa (con ~ cuando esa persona ya tiene su sitio en otro árbol). La pareja se
    pinta igual que la persona; si hubo más de una, van seguidas, cada una con su ×. Un solo hijo va en columna, sin sangrar,
    cuando los dos son de la línea directa. Las líneas las lee gente.py. En el móvil solo se ve la línea directa, una persona debajo
    de otra, y los demás hijos se abren con un botón: es la casilla y su rótulo, que en un ordenador no se enseñan."""
    primero=[1]
    def uno(n,f): return f'<b>{n}</b>'+(f' <span class="fe">{f}</span>'.replace('† ','†\u00a0') if f else '')
    def pinta(x):
        nom=x['nom']; pa=corta(x['ks'],x['n'],primero) if x['ks'] and F.abuelo(x['ks'][0]) else ''; k=''
        if x['his']: nom=f'<a href="{x["his"]}">{nom}</a>'
        for n,fe,c in x['par']:
            p=F.P[c] if c else {'his':'','fechas':''}; fe=fe or ('' if x['boda'] and p['fechas'].startswith('casad') else p['fechas'])
            k+='<p class="nm"><i>y</i> '+uno(f'<a href="#{p["his"]}">{n}</a>' if p['his'] else n,fe)+'</p>'
        tx=[re.sub(r' ?<a href="#[^"]+">Su historia</a>\.?','',y).strip() for y in x['tx']]
        if x['boda']: tx[:1]=[x['boda']+'. '+(tx[0] if tx else '')]
        t=''.join(f'<p>{y}</p>' for y in tx if y)
        otros=[y for y in x['h'] if not y['ks']]; sigue=len(otros)<len(x['h']); ver=''
        d=(' dir' if x['ks'] else '')+(' baja' if x['h'] else '')+(' tr' if sigue else '')
        if otros: botones[0]+=1; ver=f'<input type="checkbox" class="vh" id="v{botones[0]}"><label for="v{botones[0]}">{G.hijos(otros,sigue)}</label>'
        i=f' id="a-{x["ks"][0]}"' if x['ancla'] else ''; pa=f'<p class="pa">{may(pa)}</p>' if pa else ''
        h=('<ul class="uno">' if len(x['h'])==1 and x['ks'] and x['h'][0]['ks'] else '<ul>')+''.join(map(pinta,x['h']))+'</ul>' if x['h'] else ''
        return f'<li class="{x["e"]}{d}"{i}><div class="yo">{ico(x["e"])}<div>{pa}<p class="nm"><span class="vh">{ICO[x["e"]]}: </span>{uno(nom,x["fe"])}</p>{k}{t}</div></div>{ver}{h}</li>'
    return '<ul class="ramaje">'+''.join(map(pinta,G.ramas(lineas)))+'</ul>'
def arbolito(m):
    """@arbol ancla | Título, una línea de explicación (puede ir vacía) y las personas, hasta @fin."""
    anc,tit=[x.strip() for x in m[1].split('|')]; nota,*l=m[2].split('\n')
    nota=f'<p class="entre">{nota.strip()}</p>' if nota.strip() else ''
    return f'<section class="arbolito" id="{anc}"><h3>{tit}</h3>{nota}{ramaje(l)}</section>'

# ---------- hasta dónde llega cada rama ----------
def regla(m):
    """Hasta dónde llega cada rama. Cada línea: «Rama | ancla | tramos año-año:grado,… | puntos año:grado,… | rótulo»."""
    A,B=1570,2030; x=lambda a:(a-A)*100/(B-A); o=''
    for l in m[1].strip().split('\n'):
        rama,anc,tr,pt,rot=[y.strip() for y in l.split('|')]; b=''
        for t in tr.split(','):
            r,e=t.strip().split(':'); a1,a2=map(int,r.split('-')); b+=f'<i class="tr {e}" style="left:{x(a1):.2f}%;width:{x(a2)-x(a1):.2f}%"></i>'
        for t in pt.split(','):
            a,e=t.strip().split(':'); b+=f'<i class="pt {e}" style="left:{x(int(a)):.2f}%"></i>'
        o+=f'<li><a href="#{anc}">{rama}</a><div class="via" aria-hidden="true">{b}</div><p>{rot}</p></li>'
    ej=''.join(f'<i style="left:{x(a):.2f}%"><span>{a}</span></i>' for a in (1600,1700,1800,1900,2000))
    return f'<div class="regla"><div class="eje" aria-hidden="true"><div>{ej}</div></div><ul>{o}</ul></div>'

# ---------- las páginas ----------
# Las dos ramas de Juan y, dentro, sus familias, de la más cercana a la más lejana. Cada rama es una página
PARTES=[(('jaen','Jaén','Los Gutiérrez Moya'),'p1_jaen',['c1_gutierrez','c2_bares','c3_moya','c4_amor','c5_pueblo'],'c17_jaen'),
 (('almeria','Almería','Los Navarro López'),'p2_almeria',['c6_navarro','c7_saavedra','c8_coromina','c9_estevan','c10_echeverria','c11_roncal','c12_patrullo','c13_gaintza','c14_lopez','c15_martinez','c16_rodalquilar'],'c17_almeria')]
TIT='La familia de Juan Gutiérrez Navarro'
MENU=[('./','Inicio'),('jaen.html','Jaén'),('almeria.html','Almería'),('./#todos','Árbol completo')]
def fuente(n): return open(AQUI+n,encoding='utf-8').read()
def lee(n,rama=None):
    s=fuente(n+'.html')
    s=re.sub(r'<article (class="his[^>]*)>(.*?)</article>',historia,titulos(s),flags=re.S)
    s=re.sub(r'\{\{(.+?)\}\}',enlace,s,flags=re.S)
    cap=re.search(r'<section class="cap" id="([^"]+)" corto="([^"]+)" mapa="[^"]+">',s); arb=re.search(r'@arbol (\S+)',s)
    s=re.sub(r'@arbol (.*?)\n(.*?)\n@fin',arbolito,s,flags=re.S)
    s=re.sub(r'@ramaje\n(.*?)\n@fin',lambda m:ramaje(m[1].split('\n')),s,flags=re.S); s=re.sub(r'@regla\n(.*?)\n@fin',regla,s,flags=re.S)
    s=re.sub(r'\[\[(.+?)\]\]',marca,s,flags=re.S)
    return s.replace(cap[0],f'<section class="cap" id="{cap[1]}">'+barra(rama,cap[2],arb[1] if arb else ''),1) if cap else s
def lista(caps):
    """Las familias de una rama, con sus años."""
    l=''
    for c in caps:
        t=fuente(c+'.html'); q=re.search(r'id="([^"]+)" corto="[^"]+" mapa="([^"]+)"',t); h=re.search(r'<h2>(.*?) \| (.*?)</h2>',t)
        l+=f'<li><p><a href="#{q[1]}">{h[1]}</a> <span class="anos">{h[2]}</span></p><p>{q[2]}</p></li>'
    return f'<ul>{l}</ul>'
def familias(): return ''.join(f'<div><h3><a href="{r[0]}.html">La rama de {r[1]}</a></h3><p class="fam">{r[2]}</p>{lista(caps)}</div>' for r,_,caps,_ in PARTES)
def rama(r,suyo,caps,fin):
    otra=next(x[0] for x in PARTES if x[0]!=r)
    return f'<section class="parte" id="{r[0]}">\n'+lee(suyo)+f'</section>\n<section class="familias" id="familias">\n<h2>Sus familias</h2>\n<div class="ramas una">{lista(caps)}</div>\n@@LEYENDA@@\n</section>\n'+\
        '\n'.join(lee(c,r) for c in caps)+lee(fin)+f'<nav class="seguir" aria-label="Seguir"><a href="{otra[0]}.html">La rama de {otra[1]}</a><a href="./#todos">El árbol completo</a></nav>\n'
def menu(pag):
    return '<nav class="menu" aria-label="Páginas"><p>'+''.join(f'<a href="{u}"'+(' aria-current="page"' if u==(pag if pag!='index.html' else './') else '')+f'>{t}</a>' for u,t in MENU)+'</p></nav>'
LIC={'CC BY-SA 2.0':'by-sa/2.0','CC BY-SA 3.0':'by-sa/3.0','CC BY-SA 4.0':'by-sa/4.0','CC BY 2.0':'by/2.0','CC BY 4.0':'by/4.0'}
def creditos(suyas):
    """Las fotos de Wikimedia Commons que hay en una página."""
    from urllib.parse import quote
    o=[]; ya=set()
    for k,_,_ in suyas:
        if ES_REC(busca(k)) or k not in COM or COM[k][0] in ya: continue
        f,t,a,l=COM[k]; ya.add(f)
        lic='<a href="https://creativecommons.org/licenses/%s/">%s</a>'%(LIC[l],l) if l in LIC else ('<a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a>' if l=='CC0' else l)
        o.append('<li><a href="https://commons.wikimedia.org/wiki/File:%s">%s</a>. %s, %s.</li>'%(quote(f.replace(' ','_'),safe="(),'"),t,a,lic))
    return '<ul class="creditos">'+''.join(o)+'</ul>'
# La web la puede ver cualquiera que tenga el enlace; esto pide a los buscadores que no la enseñen
CABEZA='''<meta name="description" content="{des}">
<meta name="robots" content="noindex, nofollow, noimageindex">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:title" content="{tit}">
<meta property="og:description" content="{des}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{foto}">
</head>'''
class Cierre(HTMLParser):
    """Para el montaje si una etiqueta se queda abierta o se cierra donde no toca."""
    SUELTAS={'area','base','br','col','hr','img','input','link','meta','source','wbr','use','path','circle','line','rect','polyline'}
    def __init__(self): super().__init__(); self.pila=[]
    def handle_starttag(self,e,at):
        if e not in self.SUELTAS: self.pila.append((e,self.getpos(),dict(at).get('class') or dict(at).get('id') or ''))
    def handle_startendtag(self,e,at): pass
    def handle_endtag(self,e):
        if e in self.SUELTAS: return
        if not self.pila or self.pila[-1][0]!=e: raise SystemExit(f'etiqueta mal cerrada: </{e}> en {self.getpos()}; abiertas: {self.pila[-3:]}')
        self.pila.pop()
def huella(t): return hashlib.sha1(t.encode()).hexdigest()[:8]
def pagina(pag,tit,des,cuerpo,css,guion=''):
    n=len(usadas); cuerpo=cuerpo()
    d=fuente('marco.html').replace('@@CUERPO@@',cuerpo).replace('@@MENU@@',menu(pag)).replace('@@TITULO@@',tit).replace('@@VERSION@@',huella(css))
    for k,f in (('@@LEYENDA@@',lambda:fuente('leyenda.html').strip()),('@@ARBOL@@',arbol),('@@FAMILIAS@@',familias),('@@FECHA@@',lambda:FECHA),('@@CREDITOS@@',lambda:creditos(usadas[n:])),('@@TODOS@@',todos.dibuja),('@@CUANTOS@@',lambda:str(round(len(todos.total),-1)))):
        if k in d: d=d.replace(k,f())
    d=d.replace('</head>',CABEZA.format(des=html.escape(des),tit=tit,url=URL+pag.replace('index.html',''),foto=URL+re.search(r'<img src="(img/[^"]+)"',d)[1]),1)
    sob=re.findall(r'@@\w+@@|\[\[|\{\{|@arbol|@ramaje|@regla|@fin',d.replace('@@GUION@@',''))
    if sob: raise SystemExit(f'{pag}: quedan marcas: {sob[:5]}')
    d=d.replace('@@GUION@@',f'<script>\n{guion}</script>' if guion else '')
    c=Cierre(); c.feed(d); c.close()
    if c.pila: raise SystemExit(f'{pag}: etiquetas sin cerrar: {c.pila[-3:]}')
    return d
def monta():
    """Las tres páginas. Un enlace «#sitio» puede ir a cualquiera de ellas: aquí se le pone delante la página en la que está."""
    css=fuente('estilo.css')
    W={'index.html':pagina('index.html',TIT,'Todas las ramas, hasta donde llegan los papeles, con los recortes y las fotos de donde sale cada cosa.',
        lambda:lee('c0_inicio')+lee('c19_fuentes')+lee('c18_todos'),css,fuente('arbol.js'))}
    for p in PARTES:
        r=p[0]; W[r[0]+'.html']=pagina(r[0]+'.html',f'La rama de {r[1]} · {TIT}',f'{r[2]}: las familias de la rama de {r[1]}, con los recortes y las fotos de donde sale cada cosa.',lambda:rama(*p),css)
    IDS={}
    for k,d in W.items():
        ids=re.findall(r'\sid="([^"]+)"',d); rep={i for i in ids if ids.count(i)>1}; IDS[k]=set(ids)
        if rep: raise SystemExit(f'{k}: nombres repetidos: {rep}')
    for k in W:
        def lleva(m):
            i=m[1]
            if i in IDS[k]: return m[0]
            if i+'.html' in W: return f'href="{i}.html"'
            en=[x for x in W if i in IDS[x]]
            if len(en)!=1: raise SystemExit(f'{k}: el enlace #{i} está en {en or "ninguna página"}')
            return f'href="{en[0] if en[0]!="index.html" else "./"}#{i}"'
        W[k]=re.sub(r'href="#([^"]+)"',lleva,W[k])
        for p,i in re.findall(r'href="(\./|\w+\.html)(?:#([^"]+))?"',W[k]):
            p=p if p!='./' else 'index.html'
            if p not in W or i and i not in IDS[p]: raise SystemExit(f'{k}: no existe {p}#{i}')
    # los enlaces de cuando todo era una sola página
    sitios={k[:-5]:sorted(i for i in IDS[k]-IDS['index.html'] if not re.match(r'(a-|ver-|v\d)',i)) for k in W if k!='index.html'}
    W['index.html']=W['index.html'].replace('@@SITIOS@@',json.dumps(sitios,ensure_ascii=False,separators=(',',':')))
    return W|{'estilo.css':css}
if __name__=='__main__':
    os.makedirs(WEB+'img',exist_ok=True); open(WEB+'.nojekyll','w').close()
    W=monta()
    for k,d in W.items(): open(WEB+k,'w',encoding='utf-8').write(d)
    for f in os.listdir(WEB+'img'):
        if 'img/'+f not in puestas: os.remove(WEB+'img/'+f)
    json.dump(sorted(x for x in SON_REC if any(k==x for k,_,_ in usadas)),open(TIPOS,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
    doble=[k for k,n in vistos.items() if n>1]; sin=[k for k in vistos if k not in enlazados]
    print(', '.join(f'{k} {len(d.encode())//1000} KB' for k,d in W.items())+f'; {len(puestas)} imágenes, {sum(os.path.getsize(WEB+i) for i in puestas)/1e6:.1f} MB; {len(vistos)} recortes a la vista y {len(enlazados)} enlazados en el texto; repetidos: {doble}; a la vista sin enlace en el texto: {sin}')
