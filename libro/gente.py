# Toda la gente de la web. Lee los árboles (@arbol … @fin) de los capítulos y une a cada persona con sus padres, sus parejas,
# sus hijos y sus hermanos. De aquí salen el trozo de árbol de cada historia y el árbol completo del final.
import glob, os, re
import familia as F
AQUI=os.path.dirname(os.path.abspath(__file__))+'/'
def limpia(x): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',re.sub(r'\{\{\w ?[^|}]*\|(.*?)\}\}',r'\1',x))).strip()
def may(t): return t[:1].upper()+t[1:]
LINEA=re.compile(r'^( *)- (ok|dat|sup|gap)(?:([*~])([\w+]+))? (.+)$')

def persona(texto):
    """«Nombre | fechas | × Pareja ; fechas ; boda | texto» → nombre, fechas, parejas [(nombre, fechas, clave)], boda y textos."""
    c=[y.strip() for y in texto.split('|')] if '{{' not in texto and '[[' not in texto else [y.strip() for y in re.split(r'\|(?![^{]*\}\})',texto)]
    nom=c.pop(0); fe=boda=''; par=[]; q=limpia(c[0]) if c else ''
    if q and len(q)<76 and not q.startswith('×') and re.match(r'^(\?|†|\d|[a-záéíóúñ]|[A-ZÁÉÍÓÚ][\wáéíóúñ ]{2,22}, (hacia |[a-z]+ de )?\d)',q): fe=c.pop(0)
    if c and c[0].startswith('×'):
        for y in re.split(r'(?:^|\s)× ',c.pop(0))[1:]:
            n,f,b=([z.strip() for z in re.split(r';(?![^<]*>)',y)]+['',''])[:3]; par.append([n,f,'']); boda='. '.join(z.rstrip('.') for z in (boda,b) if z)
    return nom,fe,par,boda,[y for y in c if y]
def ramas(lineas):
    """Las líneas de un árbol, colgadas unas de otras según el sangrado. Devuelve las que no cuelgan de nadie."""
    raiz={'h':[],'pa':None}; pila=[(-1,raiz)]
    for l in lineas:
        if not l.strip(): continue
        q=LINEA.match(l)
        if not q: pila[-1][1]['t']+=' '+l.strip(); continue
        n=len(q[1]); nodo={'e':q[2],'ks':q[4].split('+') if q[3] else [],'ancla':q[3]=='*','t':q[5].strip(),'h':[]}
        while pila[-1][0]>=n: pila.pop()
        nodo['pa']=pila[-1][1]; pila[-1][1]['h'].append(nodo); pila.append((n,nodo))
    def lee(x):
        x['nom'],x['fe'],x['par'],x['boda'],x['tx']=persona(x['t']); x['n']=limpia(x['nom'])
        # a la pareja de la línea directa se le pone su clave
        suyas=list(x['ks'][1:]) if x['par'] else []
        for p in x['par']:
            k=next((z for z in suyas if may(F.P[z]['corto'].split(',')[0])==limpia(p[0]).split(',')[0]),None)
            if k: suyas.remove(k); p[2]=k
        if suyas: raise SystemExit(f'{x["n"]}: no veo a su pareja, {F.P[suyas[0]]["corto"]}')
        m=re.search(r'<a href="(#[^"]+)">Su historia</a>\.?',' '.join(x['tx'])); x['his']=m[1] if m else ''
        for y in x['h']: lee(y)
    for x in raiz['h']: lee(x)
    return raiz['h']

NODOS=[]; DE={}   # todos, y el de cada persona de la línea directa
def carga():
    for f in sorted(glob.glob(AQUI+'c*_*.html')):
        for m in re.finditer(r'^@arbol [^\n]*\n[^\n]*\n(.*?)\n@fin',open(f,encoding='utf-8').read(),re.S|re.M):
            def mete(x):
                NODOS.append(x)
                if x['ks'] and (x['ancla'] or x['ks'][0] not in DE): DE[x['ks'][0]]=x
                for y in x['h']: mete(y)
            for x in ramas(m[1].split('\n')): mete(x)
carga()
def hermanos(k):
    """Los otros hijos de los mismos padres que salen en el árbol de su familia."""
    x=DE.get(k)
    return [y for y in x['pa']['h'] if y is not x] if x and x['pa'] and x['pa']['pa'] is not None else []
def busca(nombre):
    l=[x for x in NODOS if x['n']==nombre and not x['ks']]
    if not l: raise SystemExit('no está en ningún árbol: '+nombre)
    return l[0]
def cuantos(n):
    """Una línea puede juntar a varios hermanos: «Luisa y Carmen Bares Torres»."""
    m=re.match(r'^(.+?) (?:y|e) (\S+ \S+ .+)$',n)
    return m[1].count(', ')+2 if m and m[2]!='Miguel de Medina' and not n.startswith(('Un ','Una ','Los ')) else 1
MUJER={'Carmen','Pilar','Concepción','Purificación','Araceli','Isabel','Dolores','Mercedes','Rosario','Soledad','Inés','Práxedes','Piedad','Milagros','Asunción'}
def hijos(l,mas):
    """«7 hijos más», «1 hija»: lo que se lee en el móvil antes de abrirlos."""
    n=sum(cuantos(x['n']) for x in l); p=l[0]['n'].split()[0]
    return (f'{n} hijos' if n>1 else '1 hij'+('a' if p[-1]=='a' or p in MUJER else 'o'))+(' más' if mas else '')
def anos(fe):
    """Las fechas en corto, sin días ni lugares: «Almería, 9 de julio de 1906 – Cartagena, 1995» → «1906–1995»."""
    fe=limpia(fe)
    if not fe or fe=='sin fecha': return ''
    ano=r'(?=(?:hacia |antes de |después de |entre )?\d{4})'
    t=re.sub(r'\b(?:\d{1,2} de )?(?:enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre|primavera|verano|otoño|invierno) de (?=\d{4})','',fe)
    sitio=re.match(r'[A-ZÁÉÍÓÚ][^;–†\d]*, '+ano,t)
    t=re.sub(r'(^|– |† )[A-ZÁÉÍÓÚ][^;–†\d]*, '+ano,r'\1',t)
    t=re.sub(r'^de [A-Z][^;]*; (?=†)','',t)
    t=re.sub(r'^(?:bautizad[oa]|n\.) (?:en [^\d]*?)?el (?=\d{4})','n. en ',t)
    t=re.sub(r'^(casad[oa]) en [^\d]*? el (?=\d{4})',r'\1 en ',t)
    if sitio and re.fullmatch(r'(hacia )?\d{4}',t): t='n. '+('' if t.startswith('hacia') else 'en ')+t
    return re.sub(r'^(\d{4}) – (\d{4})$',r'\1–\2',t)
