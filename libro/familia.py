# Quién es quién. La línea directa de Juan, en una sola lista: de aquí salen los parentescos, los caminos y las anclas
# de toda la web. Cada persona apunta a su hijo; así no hay que escribir a mano «tatarabuelo del abuelo Federico».
#
#   clave | nombre corto | nombre de pila | m o f | hijo | seguridad del parentesco con ese hijo | historia | quién era
#
# Si no se sabe el nombre, el corto empieza por «un» o «una» y no hay nombre de pila.
LISTA='''
juan | Juan | Juan | m | | ok | |
rafaeljose | Rafael José | Rafael José | m | juan | ok | |
evamaria | Eva María | Eva María | f | juan | ok | |
juan_gb | el abuelo Juan | Juan | m | rafaeljose | ok | jaen |
maria_ma | la abuela María | María | f | rafaeljose | ok | jaen |
federico_ne | el abuelo Federico | Federico | m | evamaria | ok | almeria |
mariajesus_lm | la abuela María Jesús | María Jesús | f | evamaria | ok | almeria |

rafael_gb | Rafael Gutiérrez Blanca | Rafael | m | juan_gb | ok | gutierrez | del campo
soledad_bg | Soledad Bares Gay | Soledad | f | juan_gb | ok | gutierrez |
antonio_ge | Antonio Gutiérrez Escribano | Antonio | m | rafael_gb | ok | antonio | labrador
dulce_ba | Dulcenombre Blanca Anguita | Dulcenombre | f | rafael_gb | ok | antonio |
gutierrez0 | un Gutiérrez | | m | antonio_ge | ok | |
escribano0 | una Escribano | | f | antonio_ge | ok | |
blanca0 | un Blanca | | m | dulce_ba | ok | |
anguita0 | una Anguita | | f | dulce_ba | ok | |
bares0 | un Bares, quizá Silvestre o Juan | | m | soledad_bg | ok | soledad |
gay0 | una Gay | | f | soledad_bg | ok | soledad |
juan_bt | Juan Bares Trujillo | Juan | m | bares0 | sup | juanbares | con negocio en la calle Navas
soledad_tg | Soledad Torres González | Soledad | f | bares0 | sup | juanbares |
serafin_bv | Serafín de Bares Varela | Serafín | m | juan_bt | ok | carniceros |
juana_ct | Juana de la Cruz Trujillo | Juana | f | juan_bt | ok | |
diego_bg | Diego de Bares García | Diego | m | serafin_bv | ok | cortador |
ana_vb | Ana Varela Bailén | Ana | f | serafin_bv | ok | |
antoniojose_ba | Antonio José de Bares Acebes | Antonio José | m | diego_bg | ok | cortador | cortador de carne
isabel_gp | Isabel María García Pariente | Isabel María | f | diego_bg | ok | cortador |
diegoa_b | Diego A. de Bares | Diego | m | antoniojose_ba | ok | |
mariaantonia_al | María Antonia de Acebes León | María Antonia | f | antoniojose_ba | ok | |
antonio_b | Antonio de Bares | Antonio | m | diegoa_b | ok | baeza1753 |
juana_ra | Juana R. Ruiz Aguilar | Juana | f | diegoa_b | ok | baeza1753 |
diego_b | Diego de Bares | Diego | m | antonio_b | ok | |
juana_pp | Juana Prados Perales | Juana | f | antonio_b | ok | |
fsimon_b | Francisco Simón de Bares | Francisco Simón | m | diego_b | ok | |
cristina_r | Cristina María Ruiz | Cristina María | f | diego_b | ok | |
fmartin_b | Francisco Martín de Bares | Francisco Martín | m | fsimon_b | ok | |
isabel_o | Isabel de Ortega | Isabel | f | fsimon_b | ok | |

francisco_mb | Francisco Moya Becerra | Francisco | m | maria_ma | ok | tienda | el de la tienda
juana_am | Juana Amor Martos | Juana | f | maria_ma | ok | tienda | la de la tienda
moya0 | un Moya, quizá Francisco | | m | francisco_mb | ok | moya |
tomas_mg | Tomás Moya García | Tomás | m | moya0 | sup | moya |
fernandez0 | una Fernández | | f | moya0 | sup | moya |
moya00 | un Moya | | m | tomas_mg | ok | josemoya |
garcia00 | una García | | f | tomas_mg | ok | |
manuel_my | Manuel de Moya | Manuel | m | moya00 | sup | josemoya |
petronila_md | Petronila Medina | Petronila | f | moya00 | sup | josemoya |
maria_bc | María Becerra Cámara | María | f | francisco_mb | dat | becerra |
pedro_bg | Pedro Becerra Gay | Pedro | m | maria_bc | sup | becerra | estanquero
camara0 | una Cámara | | f | maria_bc | ok | camara |
pedro_bm | Pedro Becerra Murcia | Pedro | m | pedro_bg | dat | becerra | alcalde en 1846
sebastiana_g | Sebastiana, una Gay | Sebastiana | f | pedro_bg | dat | becerra |
julian_b | ¿Pedro Becerra, o Julián? | | m | pedro_bm | sup | becerra |
murcia0 | una Murcia | | f | pedro_bm | ok | murcia |
antonio_mu | Antonio de Murcia | Antonio | m | murcia0 | sup | murcia | alcalde en 1776
isabel_go | Isabel Gómez | Isabel | f | murcia0 | sup | murcia |
pedro_mu | Pedro de Murcia | Pedro | m | antonio_mu | sup | murcia | alcalde en 1751
pedro_mv | Pedro de Murcia | Pedro | m | pedro_mu | sup | murcia | alcalde en 1682
francisco_b | Francisco Becerra | Francisco | m | julian_b | sup | becerra | panadero en 1751
amor0 | un Amor, quizá Francisco o José | | m | juana_am | ok | sancristobal |
carmen_mv | Carmen Martos Vílchez | Carmen | f | juana_am | dat | sancristobal |
martos0 | un Martos | | m | carmen_mv | ok | dolores |
vilchez0 | una Vílchez | | f | carmen_mv | ok | dolores |
jose_ad | José Amor Domínguez | José | m | amor0 | dat | hierro | tendero
benita_ge | Benita González Espartal | Benita | f | amor0 | dat | hierro |
amor00 | un Amor | | m | jose_ad | ok | |
dominguez0 | una Domínguez | | f | jose_ad | ok | dominguez |
jose_do | José Domínguez | José | m | dominguez0 | sup | dominguez | el de los mojones
bonoso | Bonoso de Amor | Bonoso | m | amor00 | sup | bonoso | alcalde en 1818

federico_nc | Federico Navarro Coromina | Federico | m | federico_ne | ok | farmaceutico | farmacéutico
maria_ee | María Estevan Echeverría | María | f | federico_ne | ok | maria-estevan |
joaquin_ns | Joaquín Navarro Saavedra | Joaquín | m | federico_nc | ok | abogado | abogado
victoria_cl | Victoria Coromina López | Victoria | f | federico_nc | ok | abogado |
joaquin_serna | Joaquín Navarro Serna | Joaquín | m | joaquin_ns | ok | magistrado | magistrado
juana_sm | Juana Saavedra y Miguel de Medina | Juana | f | joaquin_ns | ok | juana |
navarro0 | un Navarro | | m | joaquin_serna | ok | |
serna0 | una Serna | | f | joaquin_serna | ok | |
alejo_sr | Alejo Saavedra y Ramírez | Alejo | m | juana_sm | dat | alejo | propietario y alcalde de Purchena
dolores_mm | Dolores Miguel de Medina | Dolores | f | juana_sm | dat | medina |
antonio_mg | Antonio Miguel de Medina y García | Antonio Miguel | m | dolores_mm | sup | medina | hidalgo en 1806
antonio_ms | Antonio Miguel de Medina Sánchez | Antonio Miguel | m | antonio_mg | ok | medina | hidalgo en 1775
casilda_g | Francisca Casilda García | Francisca Casilda | f | antonio_mg | ok | medina |
antonio_mr | Antonio Miguel de Medina Ruiz de las Canales | Antonio Miguel | m | antonio_ms | ok | medina | hidalgo en 1721
leonor_s | Leonor Sánchez | Leonor | f | antonio_ms | ok | medina |
antonio_m1 | Antonio Miguel de Medina | Antonio Miguel | m | antonio_mr | ok | medina | hidalgo en 1701
maria_rc | María Ruiz de las Canales | María | f | antonio_mr | ok | medina |
saavedra0 | un Saavedra | | m | alejo_sr | ok | |
ramirez0 | una Ramírez | | f | alejo_sr | ok | |
federico_cp | Federico Coromina Pujol | Federico | m | victoria_cl | ok | ayudante | ayudante de Obras Públicas
aquilina_ll | Aquilina López López | Aquilina | f | victoria_cl | ok | ayudante |
coromina0 | un Coromina | | m | federico_cp | ok | |
antonia_p | Antonia Pujol | Antonia | f | federico_cp | ok | torrecillas |
david_eg | David Estevan Gómez | David | m | maria_ee | ok | david | secretario del Ayuntamiento y poeta
maria_er | María Echeverría Roncal | María | f | maria_ee | ok | gaspar | pianista
inocencio_er | Inocencio Estevan y Roldán | Inocencio | m | david_eg | ok | inocencio | juez
leonarda_gg | Leonarda Gómez Gil-Pérez | Leonarda | f | david_eg | ok | inocencio |
estevan0 | un Estevan | | m | inocencio_er | ok | |
roldan0 | una Roldán | | f | inocencio_er | ok | |
gomez0 | un Gómez | | m | leonarda_gg | ok | |
gilperez0 | una Gil-Pérez | | f | leonarda_gg | ok | |
gaspar_ep | Gaspar Echeverría Patrullo | Gaspar | m | maria_er | ok | gaspar | propietario
pilar_rb | María del Pilar Roncal Barricarte | Pilar | f | maria_er | ok | gaspar |
manuel_ep | Manuel Echeverría Peralta | Manuel | m | gaspar_ep | ok | manuel | comerciante y diputado
gabriela_pm | Gabriela Patrullo Mills | Gabriela | f | gaspar_ep | ok | manuel |
juanromualdo_et | Juan Romualdo Echeverría Tapis | Juan Romualdo | m | manuel_ep | ok | monreal | escribano
fermina_po | Fermina Peralta Ochoa | Fermina | f | manuel_ep | ok | monreal |
andres_p | Andrés Peralta | Andrés | m | fermina_po | dat | monreal | escribano
ochoa0 | una Ochoa | | f | fermina_po | dat | monreal |
matias_o | Matías Ochoa | Matías | m | ochoa0 | dat | monreal | médico
manuela_a | Manuela de Agorreta | Manuela | f | ochoa0 | dat | monreal |
andres_pz | Andrés Patrullo | Andrés | m | gabriela_pm | ok | patrullo | comerciante en Nueva York
sarah_m | Sarah A. Mills | Sarah | f | gabriela_pm | ok | patrullo |
antonio_pm | Antonio Patrullo Martínez | Antonio | m | andres_pz | dat | |
micaela_zm | Micaela Zunzunegui Muñoa | Micaela | f | andres_pz | dat | |
juanbautista_pl | Juan Bautista Patrullo Labadie | Juan Bautista | m | antonio_pm | ok | |
juana_ml | Juana Pascuala Martínez Lafaya | Juana Pascuala | f | antonio_pm | ok | |
pedro_zg | Pedro Zunzunegui Garagarza | Pedro | m | micaela_zm | ok | |
mignacia_mb | María Ignacia Muñoa Balda | María Ignacia | f | micaela_zm | ok | |
miguel_z | Miguel Zunzunegui | Miguel | m | pedro_zg | dat | |
maria_g | María Garagarza Sasin | María | f | pedro_zg | dat | |
ignacio_z | Ignacio Zunzunegui | Ignacio | m | miguel_z | sup | |
ana_u | Ana de Urretavizcaya | Ana | f | miguel_z | sup | |
martin_u | Martín de Urretavizcaya | Martín | m | ana_u | dat | |
maria_ab | María de Abalibide | María | f | ana_u | dat | |
martin_oa | Martín Ochoa de Abalibide | Martín | m | maria_ab | sup | |
maria_ar | María de Aramburu | María | f | maria_ab | sup | |
martin_g | Martín Garagarza | Martín | m | maria_g | dat | |
catalina_sb | Catalina Sasin Barcelona | Catalina | f | maria_g | dat | |
martin_s | Martín de Sasin | Martín | m | catalina_sb | sup | |
margarita_b | Margarita de Barcelona | Margarita | f | catalina_sb | sup | |
francisco_m | Francisco Muñoa | Francisco | m | mignacia_mb | ok | |
lucia_bg | Lucía Balda Garmendia | Lucía | f | mignacia_mb | ok | |
francisco_by | Francisco Balda Yriarte | Francisco | m | lucia_bg | dat | |
mariana_g | Mariana Garmendia | Mariana | f | lucia_bg | dat | |
pedro_b | Pedro Balda | Pedro | m | francisco_by | sup | |
margarita_y | Margarita Yriarte | Margarita | f | francisco_by | sup | |
fermin_rr | Fermín Roncal y Riezu | Fermín | m | pilar_rb | ok | fermin | concejal de Pamplona
dolores_be | Dolores Barricarte y Echeverría | Dolores | f | pilar_rb | ok | fermin |
roncal0 | un Roncal | | m | fermin_rr | ok | roncal-viejos |
riezu0 | una Riezu | | f | fermin_rr | ok | roncal-viejos |
barricarte0 | un Barricarte | | m | dolores_be | ok | roncal-viejos |
echeverria0 | una Echeverría | | f | dolores_be | ok | |

nicolas_lv | Nicolás López Vivancos | Nicolás | m | mariajesus_lm | ok | nicolas | mecánico
basilisa_m | Basilisa Martínez Navarro | Basilisa | f | mariajesus_lm | ok | basilisa |
guillermo_ll | Guillermo López López | Guillermo | m | nicolas_lv | ok | mazarron | jornalero
soledad_vp | María de la Soledad Vivancos Pérez | María de la Soledad | f | nicolas_lv | ok | mazarron |
nicolas_lp | Nicolás López Picón | Nicolás | m | guillermo_ll | ok | linares1881 | minero
ana_ll | Ana López López | Ana | f | guillermo_ll | ok | linares1881 |
francisco_lo | Francisco López | Francisco | m | nicolas_lp | ok | linares1881 |
antonia_pi | Antonia Picón | Antonia | f | nicolas_lp | ok | linares1881 |
antonio_lo | Antonio López | Antonio | m | ana_ll | ok | linares1881 |
maria_lo | María López | María | f | ana_ll | ok | linares1881 |
juanjose_va | Juan José Vivancos Álvarez | Juan José | m | soledad_vp | ok | vivancos | pescador
vicenta_pm | Vicenta Pérez Meca | Vicenta | f | soledad_vp | ok | vivancos |
pedro_vi | Pedro Vivancos Vera | Pedro | m | juanjose_va | ok | sesenta |
isabel_al | Isabel Álvarez López | Isabel | f | juanjose_va | ok | sesenta |
tomas_pe | Tomás Pérez García | Tomás | m | vicenta_pm | ok | sesenta |
maria_me | Marina de Meca García | Marina | f | vicenta_pm | ok | sesenta |
gines_vi | Ginés Vivancos | Ginés | m | pedro_vi | ok | sesenta |
maria_ve | María de Vera | María | f | pedro_vi | ok | sesenta |
jose_al | José Álvarez | José | m | isabel_al | ok | sesenta |
maria_lz | María López | María | f | isabel_al | ok | sesenta |
pedro_pe | Pedro Pérez | Pedro | m | tomas_pe | ok | sesenta |
antonia_ga | Antonia García | Antonia | f | tomas_pe | ok | sesenta |
alfonso_me | Alfonso de Meca | Alfonso | m | maria_me | ok | sesenta |
lucia_ga | Lucía García | Lucía | f | maria_me | ok | sesenta |
jose_vi | José Vivancos | José | m | gines_vi | dat | sesenta |
ana_vi | Ana Vivancos | Ana | f | gines_vi | dat | sesenta |
pedro_ve | Pedro de Vera | Pedro | m | maria_ve | dat | sesenta |
ana_gz | Ana González | Ana | f | maria_ve | dat | sesenta |
antonio_mb | Antonio Martínez Blázquez | Antonio | m | basilisa_m | ok | carabinero | carabinero
beatriz_ns | Beatriz Navarro Serrano | Beatriz | f | basilisa_m | ok | carabinero |
antonio_mro | Antonio Martínez Rodríguez | Antonio | m | antonio_mb | dat | carrero | carrero
catalina_bp | Catalina Blázquez Ponce | Catalina | f | antonio_mb | dat | carrero |
blazquez_p0 | un Blázquez | | m | catalina_bp | ok | carrero |
magdalena_pm | Magdalena Ponce Murcia | Magdalena | f | catalina_bp | dat | carrero |
navarro_b0 | Juan Navarro | Juan | m | beatriz_ns | sup | navarro-serrano | padre de un quinto de 1911
serrano0 | Antonia Serrano | Antonia | f | beatriz_ns | sup | navarro-serrano |
'''
P={}
for _l in LISTA.strip().split('\n'):
    if not _l.strip(): continue
    _c=[x.strip() for x in _l.split('|')]
    if len(_c)!=8 or _c[0] in P: raise SystemExit('familia.py, línea mal: '+_l)
    P[_c[0]]=dict(zip(('id','corto','pila','sexo','hijo','g','his','era'),_c))
for _p in P.values():
    if _p['hijo'] and _p['hijo'] not in P: raise SystemExit('familia.py, no existe '+_p['hijo'])
# Las fechas que se saben de cada uno. Salen en los títulos y en los trozos de árbol.
FECHAS='''
rafael_gb | hacia 1907 – antes de 2005
soledad_bg | hacia 1911 – 2005
antonio_ge | hacia 1881 – después de 1955
dulce_ba | hacia 1882 – después de 1956
gutierrez0 | casados hacia 1875
juan_bt | vivo en 1890
serafin_bv | hacia 1815 – después de 1887
diego_bg | 1793 – después de 1847
antoniojose_ba | 1771–1846
isabel_gp | 1773–1810
diegoa_b | nacido hacia 1743-1750
antonio_b | nacido hacia 1710-1722
juana_ra | casada en 1742
diego_b | nacido hacia 1680-1695
fsimon_b | nacido hacia 1650-1670
fmartin_b | nacido hacia 1620-1645
francisco_mb | hacia 1910 – después de 1955
juana_am | hacia 1914 – después de 1955
maria_bc | hacia 1872 – después de 1935
tomas_mg | hacia 1836 – después de 1888
manuel_my | casado hacia 1797
pedro_bg | hacia 1838 – después de 1887
pedro_bm | regidor en 1839, muerto antes de 1875
julian_b | en el Ayuntamiento hacia 1800
francisco_b | viudo en 1751
antonio_mu | alcalde en 1776, vivo en 1800
isabel_go | viuda en 1801
pedro_mu | hacia 1697 – después de 1751
pedro_mv | alcalde en 1682
jose_do | vecino en 1801, vivo en 1850
carmen_mv | hacia 1880 – después de 1946
jose_ad | vivo en 1902
bonoso | citado de 1800 a 1824
federico_nc | 1908–1994
maria_ee | hacia 1913 – 2004
joaquin_ns | hacia 1879 – 1935
victoria_cl | muerta en 1938
joaquin_serna | 1840–1930
juana_sm | muerta en 1910
alejo_sr | citado desde 1835, muerto hacia 1885
antonio_mg | menor de edad en 1806
antonio_ms | hidalgo en 1775, muerto antes de 1800
casilda_g | viva en 1806
antonio_mr | hidalgo en 1721
antonio_m1 | hidalgo en 1701
federico_cp | hacia 1840 – 1894
aquilina_ll | muerta en 1889
antonia_p | viva en 1899
david_eg | 1871–1936
maria_er | hacia 1887 – enero de 1960
inocencio_er | hacia 1826 – 1898
leonarda_gg | muerta en 1914
gaspar_ep | hacia 1867 – 1908
pilar_rb | muerta en 1900
manuel_ep | 1826–1887
gabriela_pm | muerta en 1888
juanromualdo_et | casado en 1822
fermina_po | casada en 1822
andres_p | escribano de 1795 a 1833
matias_o | citado de 1778 a 1790
andres_pz | 1800 – entre 1855 y 1856
sarah_m | hacia 1804 – 1884
antonio_pm | nacido hacia 1774
micaela_zm | nacida en 1768
juanbautista_pl | casado en 1770
juana_ml | casada en 1770
pedro_zg | nacido en 1723
mignacia_mb | nacida en 1731
miguel_z | nacido en 1678
maria_g | nacida en 1683
ignacio_z | casado en 1664
ana_u | nacida en 1643
maria_ab | nacida en 1615
martin_oa | con hijos desde 1610
martin_g | casado en 1682
catalina_sb | nacida en 1652
martin_s | casado en 1647
margarita_b | casada en 1647
francisco_m | casado en 1730
lucia_bg | nacida en 1708
francisco_by | nacido en 1684
mariana_g | casada en 1705
pedro_b | con hijos en 1675 y 1684
fermin_rr | muerto en 1902
dolores_be | hacia 1826 – 1910
riezu0 | hacia 1800 – 1884
nicolas_lv | 1900–1988
guillermo_ll | 1873 – después de 1911
soledad_vp | 1871 – después de 1911
nicolas_lp | hacia 1841 – después de 1899
ana_ll | hacia 1844 – después de 1899
juanjose_va | hacia 1830 – 1883
vicenta_pm | hacia 1835 – después de 1892
pedro_vi | hacia 1805 – 1891
isabel_al | hacia 1809 – 1893
tomas_pe | casado en 1813
maria_me | casada en 1813
gines_vi | con hijos entre 1805 y 1810
basilisa_m | hacia 1911 – 1995
antonio_mb | hacia 1890 – 1943
antonio_mro | hacia 1857 – después de 1909
catalina_bp | hacia 1859 – después de 1909
blazquez_p0 | muerto antes de 1905
magdalena_pm | hacia 1834 – después de 1908
beatriz_ns | muerta en 1983
navarro_b0 | tuvo un hijo en 1890
'''
for _l in FECHAS.strip().split('\n'):
    _k,_f=[x.strip() for x in _l.split('|')]; P[_k]['fechas']=_f
for _p in P.values(): _p.setdefault('fechas','')
ABUELOS=('juan_gb','maria_ma','federico_ne','mariajesus_lm')
PEOR={'ok':0,'dat':1,'sup':2}
NUM='cero una dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce'.split()

def linea(k):
    """De la persona a Juan, bajando de hijo en hijo."""
    o=[k]
    while P[o[-1]]['hijo']: o.append(P[o[-1]]['hijo'])
    return o
def abuelo(k):
    return next((x for x in linea(k) if x in ABUELOS),None)
def nivel(k):
    """Generaciones por encima de su abuelo: 1 son los padres, 2 los abuelos…"""
    l=linea(k); return l.index(abuelo(k))
def seguro(k):
    """El eslabón más flojo que hay hasta Juan."""
    return max((P[x]['g'] for x in linea(k)),key=PEOR.get)
def de(t):
    return 'del'+t[2:] if t.startswith('el ') else 'de '+t
PAL={1:('padre','madre','padres'),2:('abuelo','abuela','abuelos'),3:('bisabuelo','bisabuela','bisabuelos'),4:('tatarabuelo','tatarabuela','tatarabuelos')}
def pal(n,s): return PAL[n]['mfp'.index(s)]
def parentesco(ks,duda=True):
    """«tatarabuelo del abuelo Federico», «padres de Gabriela, la tatarabuela del abuelo Federico»… Admite una pareja."""
    if isinstance(ks,str): ks=ks.split()
    k=ks[0]; n=nivel(k); a=P[abuelo(k)]['corto']; s='p' if len(ks)>1 else P[k]['sexo']
    if len(ks)>1 and any(nivel(x)!=n for x in ks): raise SystemExit('no están a la misma altura: '+' '.join(ks))
    if n<=4: t=f'{pal(n,s)} {de(a)}'
    else:
        l=linea(k); ref=next((l[n-m] for m in (4,3,2) if P[l[n-m]]['pila'] and n-m<=4),None)
        if ref:
            m=nivel(ref); art='el' if P[ref]['sexo']=='m' else 'la'
            t=f'{pal(n-m,s)} de {P[ref]["pila"]}, {art} {pal(m,P[ref]["sexo"])} {de(a)}'
        else: t=f'{NUM[n]} generaciones por encima {de(a)}'
    return ('quizá ' if duda and seguro(k)=='sup' else '')+t
def padres(k):
    """Padre y madre de la línea directa, en ese orden."""
    h=[x for x in P.values() if x['hijo']==k]; return [x['id'] for x in sorted(h,key=lambda x:x['sexo']!='m')]

if __name__=='__main__':
    for k in P:
        if abuelo(k) and k not in ABUELOS: print(f'{seguro(k):4}{P[k]["corto"]}: {parentesco(k)}')
