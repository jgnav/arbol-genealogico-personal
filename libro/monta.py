# Monta el libro de la familia. Junta los capítulos, cambia las marcas por HTML y pone las imágenes.
#   python3 libro/monta.py                 -> la web, docs/index.html, con las imágenes en docs/img/
#   python3 libro/monta.py --libro A.html  -> además, el mismo libro en un solo archivo, con las imágenes dentro
import base64, datetime, hashlib, html, io, json, os, re, sys
sys.dont_write_bytecode=True
from PIL import Image
AQUI=os.path.dirname(os.path.abspath(__file__))+'/'; RAIZ=os.path.dirname(AQUI[:-1])+'/'
sys.path.insert(0,AQUI)
from arbol import arbol
WEB=RAIZ+'docs/'; URL='https://jgnav.github.io/arbol-genealogico-personal/'
FICHAS=json.load(open(AQUI+'fichas.json',encoding='utf-8'))
IMG=[RAIZ+'material/fotos/',RAIZ+'material/recortes/']
MESES='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
HOY=datetime.date.today(); FECHA=f'{HOY.day} de {MESES[HOY.month-1]} de {HOY.year}'
web=False; usadas=[]; vistos={}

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
def imagen(k,ancho,calidad=74):
    """Devuelve la dirección de la imagen ya reducida: un archivo en la web, o la propia imagen metida en el libro."""
    p=busca(k)
    if ES_REC(p): SON_REC.add(k)
    c=CACHE+hashlib.sha1(open(p,'rb').read()+f'{ancho}/{calidad}/{ES_REC(p)}'.encode()).hexdigest()
    if not os.path.exists(c):
        if p.startswith(WEB): b=open(p,'rb').read(); z=Image.open(p).size; t='png' if p.endswith('.png') else 'jpeg'
        else: t,z,b=codifica(p,ancho,calidad)
        open(c+'.t','wb').write(f'{t} {z[0]} {z[1]}\n'.encode()+b); os.replace(c+'.t',c)
    cab,_,b=open(c,'rb').read().partition(b'\n'); t,w,h=cab.decode().split(); z=(int(w),int(h))
    usadas.append((k,z,len(b)))
    if not web: return f'data:image/{t};base64,'+base64.b64encode(b).decode(), z
    n=f'img/{k}-{w}.'+{'jpeg':'jpg','png':'png'}[t]; d=WEB+n
    if not os.path.exists(d) or open(d,'rb').read()!=b: open(d,'wb').write(b)
    puestas.add(n); return n,z
def codifica(p,ancho,calidad):
    im=Image.open(p); rec=ES_REC(p)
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
    """En la web cada imagen se carga cuando se llega a ella, salvo las de arriba del todo."""
    lz=' loading="lazy" decoding="async"' if web and not ya else ''
    return f'<img src="{src}" width="{a}" height="{b}" alt="{alt}"{estilo}{lz}>'

# ---------- marcas ----------
ICO={'ok':'Probado','dat':'Con algún dato','sup':'Suposición','gap':'Falta'}
def tag(c,t,x):
    return f'<p class="tag {c}"><svg aria-hidden="true"><use href="#{c}"/></svg><span><b>{t}</b> {x}</span></p>'
def fig(k,cl,alt,pie,cred=''):
    tipo=re.split(r'[ @]',cl)[0] if cl else ''
    w={'abre':1280,'ancha':1200,'lamina':1100}.get(tipo,840)
    src,(a,b)=imagen(k,w); rec=' rec' if ES_REC(busca(k)) else ''
    cr=f' <span class="cred">{cred}</span>' if cred else ''
    cl,_,pos=cl.partition('@'); cl=cl.strip()
    lz=f' style="object-position:{pos}"' if pos else ''
    if rec and 'media' not in cl: lz=f' style="max-width:{round(a*1.15)+14}px"'
    return f'<figure class="fig {cl}{rec}">{img(src,a,b,html.escape(alt),lz,tipo in ("abre","lado"))}<figcaption>{pie}{cr}</figcaption></figure>'
def limpia(x): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',re.sub(r'\{\{\S+ [^|]*\|([^}]*)\}\}',r'\1',x))).strip()
def rec(k,pie,cl=''):
    """Recorte de un documento: pie, periódico, fecha y enlace salen de su ficha."""
    fuente,url=FICHAS[k]; per,_,fecha=fuente.partition(', '); vistos[k]=vistos.get(k,0)+1
    src,(a,b)=imagen(k,1100 if 'ancho' in cl else 620)
    u=html.escape(url); alt=html.escape(f'Recorte de {fuente}. '+limpia(pie))
    lz=f' style="max-width:{round(a*1.1)}px"' if a<620 and 'ancho' not in cl else ''
    fecha=fecha.replace(', p. ',',\u00a0p.\u00a0'); f=f'<a class="fuente" href="{u}"><i>{per}</i>, {fecha}</a>'
    return f'<figure class="fig rec {cl}"><figcaption>{pie} {f}</figcaption><a href="{u}" tabindex="-1" aria-hidden="true">{img(src,a,b,alt,lz)}</a></figure>'
def cara(k,nombre,estado,rel,texto):
    src,(a,b)=imagen(k,400,80)
    return f'<li>{img(src,a,b,"Retrato de "+html.escape(limpia(nombre)))}<b>{nombre}</b><p class="tag {estado}"><svg aria-hidden="true"><use href="#{estado}"/></svg><span>{rel}</span></p><p>{texto}</p></li>'
def enl(u,t): return f'<a href="{html.escape(html.unescape(u))}">{t}</a>'
def marca(m):
    p=[x.strip() for x in m.group(1).split('|')]; c,_,r=p[0].partition(' ')
    f={'fig':fig,'tag':tag,'rec':rec,'cara':cara}.get(c)
    if not f: raise SystemExit('marca desconocida: '+m.group(0)[:80])
    return f(r.strip(),*p[1:])
def enlace(m):
    p=[x.strip() for x in m.group(1).split('|')]; c,_,r=p[0].partition(' ')
    if len(p)!=2: raise SystemExit('enlace mal: '+m.group(0)[:90])
    if c=='a': return enl(r.strip(),p[1])
    if c=='d': i,_,n=r.strip().partition('/'); return enl(f'https://app.dipalme.org/pandora/viewer.vm?id={i}&page={n}',p[1])
    if c=='b': i,_,n=r.strip().partition('/'); return enl(f'https://bophistorico.dipujaen.es/viewer.vm?id={i}&page={n}&lang=es&view=bop',p[1])
    if c=='p': i,_,n=r.strip().partition('/'); return enl(f'https://prensahistorica.mcu.es/es/catalogo_imagenes/grupo.do?path={i}&idImagen={n}',p[1])
    if c=='j': return enl(f'https://ws096.juntadeandalucia.es/archivaWeb/documento/{r.strip()}',p[1])
    if c=='c': i,_,n=r.strip().partition('/'); return enl(f'https://archivo.dipujaen.es/viewer.vm?id=000{i}&page={n}&lang=es&view=ap',p[1])
    raise SystemExit('enlace desconocido: '+m.group(0)[:80])
def ico(e): return f'<svg class="icon" aria-hidden="true"><use href="#{e}"/></svg>'
def ramaje(m):
    """Árbol hacia los lados. Cada persona, una línea «- ok* Nombre | fechas | × cónyuge | texto»; el sangrado de dos espacios dice de quién es hijo; * marca la línea directa."""
    cl=m.group(1).strip(); raiz={'h':[]}; pila=[(-1,raiz)]
    for l in m.group(2).split('\n'):
        if not l.strip(): continue
        g=re.match(r'^( *)- (ok|dat|sup|gap)(\*?) (.+)$',l)
        if not g: pila[-1][1]['t'].append(l.strip()); continue
        n=len(g[1]); nodo={'e':g[2],'dir':bool(g[3]),'t':[g[4].strip()],'h':[]}
        while pila[-1][0]>=n: pila.pop()
        pila[-1][1]['h'].append(nodo); pila.append((n,nodo))
    def pinta(x):
        c=[y.strip() for y in ' '.join(x['t']).split('|')]; nom=c.pop(0); f=''; k=''
        q=re.sub(r'<[^>]+>','',c[0]) if c else ''
        if q and len(q)<76 and not q.startswith('×') and re.match(r'^(\?|†|\d|[a-záéíóúñ]|[A-ZÁÉÍÓÚ][\wáéíóúñ ]{2,22}, (hacia )?\d)',q): f=f' <span class="fe">{c.pop(0)}</span>'
        if c and c[0].startswith('×'): k=f'<p class="con">{c.pop(0)}</p>'
        t=''.join(f'<p>{y}</p>' for y in c if y)
        d=(' dir' if x['dir'] else '')+(' baja' if x['h'] else ''); h=('<ul class="uno">' if len(x['h'])==1 else '<ul>')+''.join(map(pinta,x['h']))+'</ul>' if x['h'] else ''
        return f'<li class="{x["e"]}{d}"><div class="yo">{ico(x["e"])}<div><p class="nm"><span class="vh">{ICO[x["e"]]}: </span><b>{nom}</b>{f}</p>{k}{t}</div></div>{h}</li>'
    return f'<ul class="ramaje {cl}">'+''.join(map(pinta,raiz['h']))+'</ul>'
def regla(m):
    """Hasta dónde llega cada rama. Cada línea: «Rama | ancla | tramos año-año:grado,… | puntos año:grado,… | rótulo»."""
    A,B=1570,2030; x=lambda a:(a-A)*100/(B-A); o=''
    for l in m.group(1).strip().split('\n'):
        rama,anc,tr,pt,rot=[y.strip() for y in l.split('|')]; b=''
        for t in tr.split(','):
            r,e=t.strip().split(':'); a1,a2=map(int,r.split('-')); b+=f'<i class="tr {e}" style="left:{x(a1):.2f}%;width:{x(a2)-x(a1):.2f}%"></i>'
        for t in pt.split(','):
            a,e=t.strip().split(':'); b+=f'<i class="pt {e}" style="left:{x(int(a)):.2f}%"></i>'
        o+=f'<li><a href="#{anc}">{rama}</a><div class="via" aria-hidden="true">{b}</div><p>{rot}</p></li>'
    ej=''.join(f'<i style="left:{x(a):.2f}%"><span>{a}</span></i>' for a in (1600,1700,1800,1900,2000))
    return f'<div class="regla"><div class="eje" aria-hidden="true"><div>{ej}</div></div><ul>{o}</ul></div>'
def lee(n):
    s=open(AQUI+n,encoding='utf-8').read()
    s=re.sub(r'\{\{(.+?)\}\}',enlace,s,flags=re.S)
    s=re.sub(r'@ramaje(.*?)\n(.*?)\n@fin',ramaje,s,flags=re.S); s=re.sub(r'@regla\n(.*?)\n@fin',regla,s,flags=re.S)
    return re.sub(r'\[\[(.+?)\]\]',marca,s,flags=re.S)

# ---------- créditos de las fotos ----------
COM={
'monreal':('Vista de Monreal (Navarra).jpg','Monreal','Jialxv','CC BY-SA 4.0'),
'palacio':('Pamplona - Palacio Navarro Tafalla.jpg','Palacio Navarro Tafalla, Pamplona','Zarateman','CC0'),
'lubrin':('Lubrín, en Almería (España).jpg','Lubrín','emiliogranero','CC BY-SA 4.0'),
'cacarajicara':('Combat of Cacarajícara - Spanish attack on the fort of the rebels, 1896.jpg','Combate de Cacarajícara, 1896','Joan Serra y Pausas, La Ilustración Ibérica','dominio público'),
'almeria1935':('Vista general de Almería (16891241387).jpg','Vista de Almería, 1935','Biblioteca de la Facultad de Empresa y Gestión Pública, Universidad de Zaragoza','CC BY-SA 2.0'),
'puerto1935':('Puerto natural de Almería (17072864816).jpg','Puerto de Almería, 1935','Biblioteca de la Facultad de Empresa y Gestión Pública, Universidad de Zaragoza','CC BY-SA 2.0'),
'paseo1909':('Paseo del Principe 1909.png','Paseo del Príncipe, 1909','José Orihuela Calvo','dominio público'),
'uva1908':('Embarque con barriles de uva.png','Embarque de barriles de uva','Isidro García Sempere','dominio público'),
'navarrovalls':('Navarrovalls (cropped).jpg','Joaquín Navarro-Valls, 2014','Medol','CC BY-SA 4.0'),
'purchena':('Vistas Purchena.jpg','Purchena','Eduardo Milla','CC BY-SA 4.0'),
'lucar':('Lúcar, en Almería (España).jpg','Lúcar','19Tarrestnom65','CC BY-SA 4.0'),
'rafael':('RafaelNavarroValls 20120214.jpg','Rafael Navarro-Valls, 2012','Manuel Castells','CC BY-SA 2.0'),
'cara_rafael':('RafaelNavarroValls 20120214.jpg','Rafael Navarro-Valls, 2012','Manuel Castells','CC BY-SA 2.0'),
'cara_navarrovalls':('Navarrovalls (cropped).jpg','Joaquín Navarro-Valls, 2014','Medol','CC BY-SA 4.0'),
'rod_casas':("Old Miner's Houses in Rodalquilar - panoramio.jpg",'Casas de mineros en Rodalquilar','agracier','CC BY-SA 3.0'),
'rod_casas2':("20081028 Rodalquilar ruins of former mining workers' homes.jpg",'Ruinas de las casas de los mineros','Wikinaut','CC BY-SA 3.0'),
'rod_denver':('20081029 Rodalquilar Planta Denver.jpg','Planta Denver','Wikinaut','CC BY-SA 3.0'),
'rod_iglesia':('20081029 Rodalquilar church.jpg','Iglesia de Rodalquilar','Wikinaut','CC BY-SA 3.0'),
'rod_mina':('Mina Rodalquilar.JPG','Minas de Rodalquilar','Schumi4ever','CC BY-SA 3.0'),
'rod_valle':('Atardecer Rodalquilar.jpg','Atardecer en Rodalquilar','Eduardo Milla','CC BY-SA 4.0'),
'villar_vista':('Villardompardo.jpg','Villardompardo','Veinticuatro de Jahén','CC BY-SA 4.0'),
'villar_detalle':('Villardompardo (Jaén, España).jpg','Villardompardo, detalle','Veinticuatro de Jahén','CC BY-SA 4.0'),
'villar_pilar':('Pilar de Villardompardo 24J 01.jpg','El Pilar de Villardompardo','Veinticuatro de Jahén','CC BY-SA 4.0'),
'villar_olivos':('Villardompardo 24J 03.jpg','Villardompardo entre olivos','Veinticuatro de Jahén','CC BY-SA 4.0'),
'villar_2025':('Villadompardo.jpg','Villardompardo, 2025','Juancarruiz','CC BY 4.0'),
'tdj_estacion':('Estación de Torredonjimeno 24J 02.jpg','Estación de Torredonjimeno','Veinticuatro de Jahén','CC BY-SA 4.0'),
'tdj_castillo':('Castillo Torredonjimeno.jpg','Castillo de Torredonjimeno','Fernandoramos57','CC BY-SA 4.0'),
'tdj_torreon':('Torreón Torredonjimeno.jpg','Torreón de Torredonjimeno','Francisco Martos Alba','CC BY-SA 4.0'),
'tdj_sanpedro':('Iglesia de San Pedro desde el castillo.jpg','San Pedro desde el castillo','Francisco Martos Alba','CC BY-SA 4.0'),
'jaen_ildefonso':('Jaén - Basílica de San Ildefonso, exterior 07.jpg','San Ildefonso de Jaén','Zarateman','CC0'),
'ifni_cabos':('Corporals in Sidi Ifni (34594850845).jpg','Cabos en Sidi Ifni, 1958','Cassowary Colorizations','CC BY 2.0'),
'ifni_desembarco':('Spanish soldiers disembarking in Sidi Ifni (34594848635).jpg','Soldados en Sidi Ifni, 1957','Cassowary Colorizations','CC BY 2.0'),
'ifni_mapa':('Mapa-Territorio-Ifni-57-58.svg','Mapa de Ifni','Pablovazram','CC BY-SA 4.0'),
'pobla_1':('La Pobla del Duc octubre 2024 01.jpg','La Pobla del Duc','19Tarrestnom65','CC BY-SA 4.0'),
'pobla_3':('La Pobla del Duc octubre 2024 03.jpg','La Pobla del Duc','19Tarrestnom65','CC BY-SA 4.0'),
'pobla_ayto':('Ayuntamiento de la Pobla del Duc 01.jpg','Ayuntamiento de La Pobla del Duc','19Tarrestnom65','CC BY-SA 4.0')}
LIC={'CC BY-SA 2.0':'by-sa/2.0','CC BY-SA 3.0':'by-sa/3.0','CC BY-SA 4.0':'by-sa/4.0','CC BY 2.0':'by/2.0','CC BY 4.0':'by/4.0'}
LIC={'CC BY-SA 2.0':'by-sa/2.0','CC BY-SA 3.0':'by-sa/3.0','CC BY-SA 4.0':'by-sa/4.0','CC BY 2.0':'by/2.0','CC BY 4.0':'by/4.0'}
def creditos():
    from urllib.parse import quote
    o=[]; ya=set()
    for k,_,_ in usadas:
        if k in ya or ES_REC(busca(k)) or k not in COM: continue
        ya.add(k); f,t,a,l=COM[k]
        if f in ya: continue
        ya.add(f)
        lic='<a href="https://creativecommons.org/licenses/%s/">%s</a>'%(LIC[l],l) if l in LIC else ('<a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a>' if l=='CC0' else l)
        o.append('<li><a href="https://commons.wikimedia.org/wiki/File:%s">%s</a>. %s, %s.</li>'%(quote(f.replace(' ','_'),safe="(),'"),t,a,lic))
    return '<ul class="creditos">'+''.join(o)+'</ul>'

# ---------- el libro ----------
CAPS=['c0_inicio','c1_villar','c2_bares','c4a_navarro','c4b_serna','c4c_coromina','c4d_estevan','c4e_echeverria','c6_lopez','c7_cierre']
TIT='La familia de Juan Gutiérrez Navarro'
DES='Todas las ramas, hasta donde llegan los papeles, con los recortes y las fotos de donde sale cada cosa.'
# La web la puede ver cualquiera que tenga el enlace; esto pide a los buscadores que no la enseñen
CABEZA=f'''<meta name="description" content="{DES}">
<meta name="robots" content="noindex, nofollow, noimageindex">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:title" content="{TIT}">
<meta property="og:description" content="{DES}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}@@FOTO@@">
</head>'''
puestas=set()
def monta(para_web):
    global web; web=para_web; usadas.clear(); vistos.clear(); puestas.clear()
    cuerpo='\n'.join(lee(c+'.html') for c in CAPS)
    d=lee('marco.html').replace('@@CSS@@',open(AQUI+'estilo.css',encoding='utf-8').read()).replace('@@CUERPO@@',cuerpo)
    d=d.replace('@@ARBOL@@',arbol(web)).replace('@@FECHA@@',FECHA).replace('@@CREDITOS@@',creditos())
    if web: d=d.replace('</head>',CABEZA.replace('@@FOTO@@',re.search(r'<img src="(img/[^"]+)"',d)[1]),1)
    sob=re.findall(r'@@\w+@@|\[\[|\{\{|@ramaje|@regla|@fin',d)
    if sob: raise SystemExit('quedan marcas: '+str(sob[:5]))
    ids=re.findall(r'\sid="([^"]+)"',d); rep={i for i in ids if ids.count(i)>1}; rotas=set(re.findall(r'href="#([^"]+)"',d))-set(ids)
    if rep or rotas: raise SystemExit(f'nombres repetidos: {rep}; enlaces a sitios que no existen: {rotas}')
    return d
def haz_web():
    os.makedirs(WEB+'img',exist_ok=True); open(WEB+'.nojekyll','w').close()
    open(WEB+'index.html','w',encoding='utf-8').write(monta(True))
    for f in os.listdir(WEB+'img'):
        if 'img/'+f not in puestas: os.remove(WEB+'img/'+f)
    json.dump(sorted(x for x in SON_REC if any(k==x for k,_,_ in usadas)),open(TIPOS,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
    print('docs/index.html y',len(puestas),'imágenes,',round(sum(os.path.getsize(WEB+i) for i in puestas)/1e6,1),'MB')
def haz_libro(sal):
    d=monta(False); open(sal,'w',encoding='utf-8').write(d)
    print(sal,round(len(d.encode())/1e6,2),'MB;',len(usadas),'imágenes;',len(vistos),'recortes; repetidos:',[k for k,n in vistos.items() if n>1])
if __name__=='__main__':
    haz_web()
    if '--libro' in sys.argv: haz_libro(sys.argv[sys.argv.index('--libro')+1])
