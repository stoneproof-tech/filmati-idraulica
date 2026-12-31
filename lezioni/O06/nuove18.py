

exec(compile(open('/home/claude/corso/lezioni/O04/mani18.py').read(),'mani18.py','exec'),globals())
if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
def altra18(lez):
    g=globals(); k='_L18_'+lez
    if k not in g: d={a:b for a,b in g.items() if not a.startswith('_L18_')}; d['ripresa']=lambda f: f; p=f'/home/claude/corso/lezioni/{lez}/riprese.py'; exec(compile(open(p).read(),p,'exec'),d); g[k]=d
    return g[k]
def nm18(O,n): [o.__setitem__('nome',n) for o in O]; return O
CAM_GHI18=((-17,121,50),(-.5,93.2,8.5),46,8,(0,95,8))
@ripresa
def o06_ghiera():
    D=altra18('D02'); Z=D['lavabo_scena'](CAM_GHI18,via=3); A,c=attrezzo('chiave_rullino'); H_=95.65; R_=Pugno18('right',1.15); L_=D['Mano9']('left'); PA=D['PASSO18']
    def anim(f):
        i=f/1.25; a=sm(fra(i,2,14)); b=sm(fra(i,14.4,19.8)); d=sm(fra(i,20.2,28)); an=55+90*a-60*b*(i>14)+60*d; giri=.25*a+d/6.; su=1.6*math.sin(math.pi*min(1,max(0,fra(i,14.4,19.8)))); y=H_+PA*giri+su; c.matrix_basis=W0@Matrix.Translation((0,y,5))@Matrix.Rotation(math.radians(an),4,'Y'); Z.svita('mix.ghiera',1,giri=giri+D['G18']/360.,corsa=PA*giri)
        t=math.radians(an); h=Vector((-math.cos(t),0,math.sin(t))); p=Vector((0,y,5))+h*16.6; ve=Vector((0,.93,.0))+Vector((h.z,0,-h.x))*.36; R_.tiene(p,h,ve,D['chiave18'](an),lungo=70.); D['corpo18'](L_)
    return dict(n=38,anim=anim,camp=10,lastra=48,mobili=A.oggetti('a.chiave_rullino')+Z.oggetti('mix.ghiera')+R_.O+[L_.mo],mar=.03,fuori_no=('mano','chiave_rullino'))
# ---------- gli attrezzi di tutta la giornata: due per volta ----------
def gruppo18(*L,aria=2.4):
    def f():
        P=[Pezzo_fila(a) for a in L]; x=-(sum(p.w for p in P)+aria*(len(P)-1))/2
        for p in P: p.x=x+p.w/2; x+=p.w+aria; p.z=0.; p.y=0.; p.alza(0.)
    return f
_GR18=lambda n,*L,**k: (n,gruppo18(*L),dict(dritto=True,tilt=14,**k))
fila_attrezzi('o06_attrezzi',[_GR18('ferri66','cacciavite_taglio','brugola'),_GR18('chiavi66','chiave_rullino','calibro'),_GR18('sifone66','bacinella','scovolino','pinza_becchi'),_GR18('prove66',('colorante',lambda: boccetta() and None,dict(lato='-y',dritto=True)),'carta'),_GR18('puliti66',('aceto',lambda: altra18('F01')['aceto18'](),dict(dritto=True,gira=0)),'spugna','straccio'),_GR18('guanti66',('guanti',lambda: altra18('F01')['guanti_gom18'](),dict(dritto=True,gira=0)),'occhiali')])
# ---------- carta e telefono ----------
@ripresa
def o06_prezzo(): return chat(60,'Signor Bruno',((27,'dx','Le ho mandato il foglio: rubinetto, lavabo e water, ognuno con il suo prezzo.'),(39,'dx','Va bene? Comincio?'),(52,'sx','Sì, va bene. Cominci pure.')),((3,26,'Le ho mandato il foglio: rubinetto, lavabo e water, ognuno con il suo prezzo.',0),(30,38,'Va bene? Comincio?',0)))
@ripresa
def o06_elenco():
    return su_foglio(56,C_DOC,'Per il negozio',(),gesti=[W_(5,16,2.4,5.9,'1 cartuccia da 35 mm',1.35),W_(20,34,2.4,8.6,'1 guarnizione della batteria',1.35),W_(38,48,2.4,11.6,'uguali alle vecchie',1.35)],giu=14.)
