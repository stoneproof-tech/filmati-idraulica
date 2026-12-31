

import re
N=[
(r'nipplo',r'nipplo|filetto','nipplo, vite doppia','Un nipplo da mezzo pollice, in ottone.'),
(r'bocchettone',r'bocchettone','bocchettone, tre pezzi','Un bocchettone maschio femmina, da tre quarti.'),
(r'manicotto ottone',r'filetto femmina|manicotto','manicotto, manicotto femmina femmina','Un manicotto da mezzo pollice, in ottone.'),
(r'raccordo compressione polietilene',r'raccordo','bigiunto, manicotto a compressione per polietilene','Un bigiunto da venticinque, per tubo nero.'),
(r'aeratore',r'^aeratore','rompigetto, frangigetto, filtrino','Un rompigetto maschio ventiquattro. Porto il vecchio.'),
(r'sottolavabo',r'rubinetto','rubinetto sottolavabo, rubinetto a squadra, filtrino','Un sottolavabo mezzo per tre ottavi, con il filtro.'),
(r'valvola a sfera',r'valvola','rubinetto a sfera, sfera','Una sfera da tre quarti, femmina femmina, con la leva.'),
(r'guarnizion\w* 3/8|guarnizioni piane|guarnizione piatta',r'gomma|guarnizion','guarnizione piatta; quella dura si chiama fibra','Dieci guarnizioni da tre ottavi, di gomma.'),
(r'flessibile (acqua|lavabo|rubinetto|3/8|inox|m10)',r'^flessibil|^tubo','flessibile, treccia; quello del miscelatore è il «maschio dieci»','Due flessibili da quaranta, maschio dieci per tre ottavi.'),
(r'sifone bottiglia',r'^sifone|corpo del sifone','sifone a bottiglia, sifone a bicchiere','Un sifone a bottiglia da un pollice e un quarto, uscita trentadue.'),
(r'sifone lavello',r'^sifone','sifone per lavello, a una o due vie','Un sifone per lavello a due vasche, con l’attacco lavastoviglie.'),
(r'canotto|prolunga sifone',r'scende|canotto','canotto, prolunga','Un canotto da un pollice e un quarto.'),
(r'piletta lavabo',r'^scarico|^piletta','piletta, scarico; con l’asta si chiama salterello, a pressione si chiama click clack','Una piletta click clack, da un pollice e un quarto.'),
(r'piletta lavello',r'^scarico|^piletta','piletta a cestello, basket','Una piletta basket da tre e mezzo.'),
(r'piletta doccia',r'^corpo|^piletta','piletta sifonata','Una piletta sifonata da novanta, per il piatto doccia.'),
(r'guarnizione conica',r'gomma|guarnizione','conica, guarnizione a cono','Una conica da trentadue.'),
(r'morsetto gomma|guarnizione scarico',r'gomma|guarnizione','morsetto, gommino','Un morsetto da quaranta per trentadue.'),
(r'o-ring',r'^anello','OR, anello OR','Un OR uguale a questo. Porto il vecchio.'),
(r'vitone',r'^vitone','vitone; quello moderno è il vitone ceramico','Un vitone da mezzo pollice, di gomma. Porto il vecchio.'),
(r'cartuccia miscelatore',r'^cartucc','cartuccia, cartuccia ceramica','Una cartuccia da trentacinque, con i piedini. Porto la vecchia.'),
(r'cartuccia termostatica',r'^cartucc','cartuccia termostatica','La cartuccia termostatica di questo modello. Porto la vecchia.'),
(r'batteria cassetta|valvola scarico cassetta',r'guarnizione','guarnizione della batteria, guarnizione della campana','La guarnizione per la batteria di questa cassetta. Porto la vecchia.'),
(r'galleggiante cassetta|galleggiante wc',r'^galleggiante|valvola di carico','galleggiante, rubinetto a galleggiante','Un galleggiante silenzioso, da tre ottavi, attacco di lato.'),
(r'manicotto wc',r'guarnizione|manicotto|tubo','manicotto per WC; quello storto è l’eccentrico','Un manicotto per WC da centodieci.'),
(r'eccentrici',r'eccentric','eccentrici, raccordi a esse','Una coppia di eccentrici, mezzo per tre quarti, con i rosoni.'),
(r'doccetta',r'^doccetta','doccetta, telefono','Una doccetta anticalcare, attacco da mezzo pollice.'),
(r'ogiva',r'ogiva|raccordo','raccordo a ogiva, a compressione; l’anello si chiama anche bicono','Un raccordo a ogiva per rame da diciotto.'),
(r'multistrato.*stringere|stringere.*multistrato|a stringere',r'raccord','raccordo a stringere, a compressione','Un diritto a stringere, per multistrato da venti.'),
(r'multistrato.*pressare|pressare.*multistrato',r'raccord','raccordo a pressare, press','Un diritto a pressare, per multistrato da venti.'),
(r'riparazione telescopico',r'raccord','telescopico, raccordo di riparazione','Un telescopico di riparazione, multistrato da venti.'),
(r'ritegno',r'^valvola|ritegno','valvola di non ritorno; a molla si chiama Europa, a battente si chiama clapet','Una valvola di non ritorno a molla, da tre quarti.'),
(r'gruppo sicurezza boiler|valvola di sicurezza boiler',r'gruppo|valvola di sicurezza','valvola di sicurezza del boiler, gruppo di sicurezza','Un gruppo di sicurezza per boiler, da mezzo pollice.'),
(r'vaso.*espansione',r'vaso','vaso di espansione; quello dell’autoclave lo chiamano polmone','Un vaso di espansione da otto litri, per la caldaia.'),
(r'membrana autoclave',r'palloncino','palloncino, membrana','Un palloncino per autoclave da ventiquattro litri.'),
(r'testa termostatica',r'^testa','testina, testa termostatica','Una testina termostatica, trenta per uno e mezzo.'),
(r'testina elettrotermica',r'testina','testina elettrica, attuatore','Una testina elettrica normalmente chiusa, trenta per uno e mezzo.'),
(r'rosone',r'rosone','rosone, rosetta','Un rosone cromato da trentadue.'),
(r'^canapa|canapa idraulic(a|o)( pasta kit)?$',r'^canapa','canapa, stoppa','Una matassa di canapa, e la pasta.'),
(r'pasta',r'pasta','pasta verde, pasta per canapa','Un barattolo di pasta verde, per acqua da bere.'),
(r'teflon|ptfe',r'teflon|nastro','teflon, PTFE','Un rotolo di teflon, dodici millimetri.'),
(r'anaerobico',r'sigillante|liquido','sigillante anaerobico, liquido frena e sigilla','Un sigillante anaerobico per raccordi, per acqua da bere.'),
(r'chiave.*rullino',r'chiave','chiave a rullino, chiave inglese','Una chiave a rullino da duecentocinquanta.'),
(r'giratubi',r'.','giratubi, stringitubo','Un giratubi da un pollice.'),
(r'pinza regolabile|pappagallo',r'.','pappagallo, pinza a pappagallo','Una pinza a pappagallo da duecentocinquanta.'),
(r'cesoia|forbice tagliatubi',r'.','cesoia, forbice per tubi','Una cesoia per multistrato e plastica, fino a quarantadue.'),
(r'filiera',r'^filiera','filiera','Una filiera a cricchetto, da mezzo a un pollice.'),
(r'tassell[oi]',r'.','tassello; molti dicono Fischer, che è una marca','Tasselli da otto, con la vite.'),
(r'collare riparazione',r'.','collare di riparazione','Un collare di riparazione, per tubo da diciotto.'),
(r'collar[ei]',r'^collar','collare, collarino','Dieci collari con la gomma, per tubo da diciotto, vite da otto.'),
(r'smerigliatrice',r'.','flessibile, frullino, flex','Un disco da centoquindici, per piastrelle.'),
(r'mazzetta',r'.','mazzetta, mazzuola','Una mazzetta da un chilo.'),
(r'cassetta incasso',r'cassetta','cassetta a incasso; molti dicono la marca: Geberit, Pucci, Valsir','Il ricambio per una cassetta a incasso. Ho la foto della marca.'),
(r'placca comando',r'placca','placca, pulsantiera','La placca per questa cassetta. Ho la foto dentro.'),
(r'tubo scarico',r'^scarico|^tubo','tubo in PP a innesto, tubo grigio','Un metro di tubo a innesto da quaranta.'),
(r'curva scarico',r'curv','curva, gomito','Due curve a quarantacinque, da quaranta.'),
(r'raccordo t ',r'.','ti, tee','Un ti da venti, a pressare.'),
(r'sonda sturatubi',r'^sonda','sonda, molla sturatubi','Una sonda da cinque metri, con la manovella.'),
(r'ventosa sturalavandini',r'.','ventosa, sturalavandini','Una ventosa per lavandino.'),
(r'fascetta',r'.','fascetta, stringitubo','Due fascette inox, da sedici a ventisette.'),
(r'portagomma',r'rubinetto','rubinetto portagomma','Un portagomma da mezzo pollice, a sfera.'),
(r'riduttore',r'^riduttore','riduttore, riduttore di pressione','Un riduttore di pressione da tre quarti, con il manometro.'),
(r'detentore',r'.','detentore','Un detentore da mezzo pollice, a squadra.'),
(r'anodo',r'.','anodo di magnesio','Un anodo per questo boiler. Porto il vecchio.'),
(r'giunto compressione tubo ferro',r'.','giunto per ferro; molti dicono Gebo, che è una marca','Un giunto a stringere per tubo di ferro da mezzo pollice.'),
(r'giunto dielettrico',r'^giunto','giunto dielettrico, giunto isolante','Due giunti dielettrici da mezzo pollice.'),
(r'stucco fughe',r'stucco','stucco per fughe, riempifughe','Due chili di stucco per fughe, bianco.'),
(r'frattazzo',r'.','frattazzo, fratazzo','Un frattazzo di plastica, e uno di gomma per le fughe.'),
(r'malta bastarda',r'.','malta bastarda, malta per intonaco','Un sacco di malta pronta da venticinque chili.'),
(r'tubo multistrato',r'multistrato|^tubo','multistrato','Dieci metri di multistrato da venti, per acqua da bere.'),
(r'tubo ppr|manicotto ppr',r'ppr|verde','PPR, tubo verde','Una verga di PPR da venticinque.'),
(r'tubo polietilene',r'polietilene','polietilene, tubo nero con la riga blu','Dieci metri di polietilene da trentadue, per acqua da bere.'),
(r'tubo rame',r'rame','rame, tubo di rame','Un metro di rame da diciotto per uno.'),
(r'pressostato',r'^pressostato','pressostato; quello elettronico è il presscontrol','Un pressostato da un quarto, per autoclave.'),
(r'saracinesca',r'.','saracinesca','Una saracinesca flangiata da ottanta.'),
(r'silicone (sanitario|neutro)',r'^silicone','silicone sanitario','Una cartuccia di silicone neutro antimuffa, bianco.'),
]

COMUNI=[('Nipplo','nipplo'),('Bocchettone',''),('Manicotto',''),('Raccordo del tubo nero',''),('Aeratore','aeratore'),('Rubinetto d’arresto','rubinetto_arresto'),('Valvola a sfera','valvola_sfera'),('Guarnizione piatta','guarnizione'),('Tubo flessibile','flessibile'),('Sifone del lavabo','sifone'),('Sifone del lavello',''),
('Tubo che scende nel sifone',''),('Scarico del lavabo','piletta'),('Scarico del lavello','cestello'),('Scarico della doccia',''),('Gomma a cono',''),('Gomma nel muro',''),('Anello di gomma','oring'),('Vitone',''),('Cartuccia del miscelatore','cartuccia'),('Cartuccia termostatica',''),('Guarnizione della valvola di scarico',''),('Valvola di carico della cassetta','carico_wc'),('Manicotto del WC',''),
('Eccentrici della doccia',''),('Doccetta','doccetta'),('Raccordo con l’ogiva','ogiva'),('Raccordo a stringere','multistrato'),('Raccordo a pressare',''),('Raccordo di riparazione',''),('Valvola di ritegno','ritegno'),('Valvola di sicurezza dello scaldabagno','valv_sicurezza'),('Vaso di espansione','vaso_espansione'),('Palloncino dell’autoclave',''),('Testa termostatica','valvola_termo'),('Testina elettrica',''),
('Rosone',''),('Canapa',''),('Pasta per la canapa',''),('Nastro di teflon','teflon'),('Liquido che sigilla',''),('Chiave a rullino','chiave_rullino'),('Giratubi','giratubi'),('Pinza regolabile','pappagallo'),('Forbice per tubi',''),('Filiera',''),('Tassello',''),('Fascia che ripara il tubo',''),('Collare','collare'),('Smerigliatrice','smerigliatrice'),('Mazzetta','scalpello'),('Cassetta nel muro',''),('Placca dei pulsanti','placca'),
('Tubo di scarico','scarico_pp'),('Curva dello scarico',''),('Raccordo a T',''),('Sonda','sonda'),('Ventosa','ventosa'),('Fascetta',''),('Rubinetto del giardino','tubo_giardino'),('Riduttore di pressione','riduttore'),('Detentore',''),('Anodo','anodo'),('Giunto per tubo di ferro',''),('Giunto isolante',''),('Stucco per le fughe',''),('Frattazzo','frattazzo'),('Malta','malta_sacchi'),
('Tubo multistrato','multistrato'),('Tubo verde','ppr'),('Tubo nero',''),('Tubo di rame','saldatura'),('Pressostato','pressostato'),('Saracinesca','saracinesca'),('Silicone','silicone')]
assert len(COMUNI)==len(N)
_R=[(re.compile(r),re.compile(n),a,b) for r,n,a,b in N]
def nomi(nome,cerca):
    t=(cerca or '').lower()
    for r,n,a,b in _R:
        if t and r.search(t) and n.search((nome or '').lower()): return a,b
    return None
def riga(nome,cerca):
    t=(cerca or '').lower()
    return next((i for i,(r,n,a,b) in enumerate(_R) if t and r.search(t) and n.search((nome or '').lower())),None)

_POL=[(r'3 1/2','tre e mezzo'),(r'1 1/4','un pollice e un quarto'),(r'1 1/2','un pollice e mezzo'),(r'3/4','tre quarti'),(r'3/8','tre ottavi'),(r'(?<![0-9] )1/2','mezzo pollice'),(r'1/4','un quarto')]
_MM={12:'dodici',14:'quattordici',15:'quindici',16:'sedici',18:'diciotto',20:'venti',22:'ventidue',25:'venticinque',26:'ventisei',28:'ventotto',30:'trenta',32:'trentadue',35:'trentacinque',40:'quaranta',50:'cinquanta',63:'sessantatré',75:'settantacinque',80:'ottanta',90:'novanta',100:'cento',110:'centodieci',125:'centoventicinque'}
_CON={
'Un bocchettone maschio femmina, da tre quarti.':'Un bocchettone maschio femmina, da {P}.','Un nipplo da mezzo pollice, in ottone.':'Un nipplo da {P}, in ottone.','Un manicotto da mezzo pollice, in ottone.':'Un manicotto da {P}, in ottone.',
'Una sfera da tre quarti, femmina femmina, con la leva.':'Una sfera da {P}, femmina femmina, con la leva.','Dieci guarnizioni da tre ottavi, di gomma.':'Dieci guarnizioni da {P}, di gomma.','Una conica da trentadue.':'Una conica da {M}.',
'Un diritto a stringere, per multistrato da venti.':'Un diritto a stringere, per multistrato da {M}.','Un diritto a pressare, per multistrato da venti.':'Un diritto a pressare, per multistrato da {M}.','Un telescopico di riparazione, multistrato da venti.':'Un telescopico di riparazione, multistrato da {M}.',
'Un raccordo a ogiva per rame da diciotto.':'Un raccordo a ogiva per rame da {M}.','Una valvola di non ritorno a molla, da tre quarti.':'Una valvola di non ritorno a molla, da {P}.','Un gruppo di sicurezza per boiler, da mezzo pollice.':'Un gruppo di sicurezza per boiler, da {P}.',
'Un riduttore di pressione da tre quarti, con il manometro.':'Un riduttore di pressione da {P}, con il manometro.','Un detentore da mezzo pollice, a squadra.':'Un detentore da {P}, a squadra.','Una saracinesca flangiata da ottanta.':'Una saracinesca flangiata da {M}.',
'Dieci metri di multistrato da venti, per acqua da bere.':'Dieci metri di multistrato da {M}, per acqua da bere.','Un metro di rame da diciotto per uno.':'Un metro di rame da {M} per uno.','Un rosone cromato da trentadue.':'Un rosone cromato da {M}.','Una piletta click clack, da un pollice e un quarto.':'Una piletta click clack, da {P}.',
'Un metro di tubo a innesto da quaranta.':'Un metro di tubo a innesto da {M}.','Dieci metri di polietilene da trentadue, per acqua da bere.':'Dieci metri di polietilene da {M}, per acqua da bere.','Una verga di PPR da venticinque.':'Una verga di PPR da {M}.','Un giunto a stringere per tubo di ferro da mezzo pollice.':'Un giunto a stringere per tubo di ferro da {P}.','Due giunti dielettrici da mezzo pollice.':'Due giunti dielettrici da {P}.','Un portagomma da mezzo pollice, a sfera.':'Un portagomma da {P}, a sfera.'}
def giusta(q,nome,cerca):
    a,b=q; t=' '+(cerca or '').lower()+' '; n_=(nome or '').lower(); P=next((w for r,w in _POL if re.search(r,t)),None); M=next((_MM[int(x)] for x in re.findall(r'(?<![\d/,.])(\d{2,3})(?![\d/,])',re.sub(r'pn ?\d+|\d+ cm','',t)) if int(x) in _MM),None); L=re.search(r'(\d+) ?cm',t); L=_MM.get(int(L[1])) if L else None
    if 'maschio dieci per tre ottavi' in b:
        if 'cassetta' in t: return 'flessibile, treccia','Un flessibile da tre ottavi, per la cassetta del water.'
        if '1/2' in t and '3/8' not in t: return 'flessibile, treccia','Un flessibile da mezzo pollice, femmina femmina, per acqua da bere.'
        return a,b.replace('quaranta',L or 'quaranta')
    if b=='Un canotto da un pollice e un quarto.': return (('canotto del water','Un canotto per il water, con la sua guarnizione.') if 'wc' in t else (a,'Un canotto da trentadue, per il sifone.' if M=='trentadue' else b))
    if b=='Un metro di tubo a innesto da quaranta.':
        if 'cromat' in t: return 'canotto cromato, uscita del sifone','Un canotto cromato da trentadue, con il rosone.'
        if 'pvc' in t: a='tubo in PVC, tubo arancio'; return a,'Un metro di tubo in PVC da %s.'%(M or 'centodieci')
    if b=='Una mazzetta da un chilo.' and 'scalpello' in t: return 'mazzetta, mazzuola','Una mazzetta da un chilo, e uno scalpello da muratore.'
    c=_CON.get(b)
    if c and '{P}' in c and P: return a,c.replace('{P}',P)
    if c and '{M}' in c and M: return a,c.replace('{M}',M)
    return a,b
def con_negozio(S):
    for k,v in list(S.items()):
        if v and len(v)>3 and v[3]:
            q=nomi(v[0],v[3])
            if q: S[k]=tuple(v[:4])+(list(giusta(q,v[0],v[3])),)
    return S
if __name__=='__main__':
    import runpy,glob,io,contextlib,collections; C='/home/claude/corso/lezioni/'; Z=collections.defaultdict(set); Q=set()
    for p in sorted(glob.glob(C+'[A-O][0-9][0-9]/scaletta.py')):
        with contextlib.redirect_stdout(io.StringIO()):
            try: G=runpy.run_path(p)
            except Exception: continue
        for k,v in G['SCHEDE'].items():
            if v[3]:
                q=nomi(v[0],v[3]); (Z[q[0]].add(v[0]+' = '+v[3]) if q else Q.add(v[3]))
    for a,b in Z.items(): print('##',a,'<-',' · '.join(sorted(b))[:260])
    print(len(Z),'nomi usati su',len(N),'; ricerche senza nome da negozio',len(Q))
