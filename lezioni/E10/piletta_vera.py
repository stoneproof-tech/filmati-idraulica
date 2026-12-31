

exec(compile(open('/home/claude/corso/lezioni/comuni/viti.py').read(),'viti.py','exec'),globals())
F10=dict(passo=.24,alto=.14); F10D=dict(passo=.30,alto=.16)
def pezzi10(D):
    c=(0,0,0); O={}; G90=lambda x,y=YT: Matrix.Translation(v3(x,y,0))@Matrix.Rotation(math.radians(90),4,'Y')
    O['griglia']=torn_s('griglia',[(0,-.42),(5.55,-.42),(5.55,-.12),(5.3,.02),(0,.02)],D['cr'],c)
    b=torn_s('bicchiere',[(3.45,-11.3),(3.70,-11.3),(3.70,-2.6),(3.72,-2.24),(3.72,-1.76),(3.92,-1.70),(3.92,-1.5),(4.45,-1.5),(4.45,-1.2),(3.45,-1.2)],D['br'],c)
    ar=tubo_s([(-.95,-1.2,0),(-.95,-.78,0),(.95,-.78,0),(.95,-1.2,0)],.16,.1,D['br'],'bicchiere',.35,14,cavo=False); bz=lambda x0,x1,z0,z1: bl('bicchiere',x0,x1,-1.5,-1.2,z0,z1,D['br'],0); unisci(b,bz(-3.43,3.43,-.42,.42),bz(-.42,.42,.42,3.42),bz(-.42,.42,-3.42,-.42),ar); O['bicchiere']=b
    an=torn_s('anello10',[(3.93+.20*math.cos(t),-2.0+.20*math.sin(t)) for t in [2*math.pi*k/14 for k in range(14)]],D['go'],c); an.parent=b
    g=vite_s('ghiera10',[(4.15,-4.50),(4.44,-4.50)]+fila(-4.42,-1.10,4.62,.24)+[(4.62,-.95),(4.66,-.80),(5.72,-.80),(5.78,-.70),(5.72,-.50),(4.62,-.50),(4.50,-.62),(4.50,-1.5),(4.15,-1.5)],D['ac'],F10); O['ghiera']=scava_m(g,[bl('t',4.0,5.15,-1.2,0,-.42,.42,D['ac'],0),bl('t',-5.15,-4.0,-1.2,0,-.42,.42,D['ac'],0)])
    O['gomma_su']=torn_s('guarnizione_su',[(4.75,-.95),(5.62,-.95),(5.68,-.875),(5.62,-.80),(4.75,-.80)],D['go'],c); pz=bl('piatto',-13,13,-3.2,-.95,-13,13,D['pi'],.25); O['piatto']=scava(pz,[torn_s('t',[(0,-6),(4.75,-6),(4.75,4),(0,4)],D['pi'],c)])
    O['gomma_giu']=torn_s('guarnizione10',[(4.8,-3.60),(6.8,-3.60),(6.8,-3.20),(4.8,-3.20)],D['go'],c)
    co=vite_s('piletta',[(4.74,-3.60),(6.9,-3.60),(6.9,-4.25),(5.65,-4.25),(5.65,YB),(0,YB),(0,YB+.35),(5.3,YB+.35),(5.3,-4.75),(4.80,-4.52)]+fila(-4.50,-3.70,4.52,.24),D['pp'],dict(F10,dentro=True,fase=.5)); scava_m(co,[tubo_s([(4,YT,0),(9,YT,0)],2.42,.1,D['pp'],'t',n=72,cavo=False)])
    s=lambda x: x-5.32; us=vite_s('piletta',[(2.06,0),(2.42,0),(2.42,s(6.9))]+fila(s(7.0),s(9.66),2.66,.30)+[(2.50,s(9.80)),(2.36,s(9.80)),(2.06,s(9.28))],D['pp'],F10D,72); us.matrix_world=G90(5.32); us.parent=co; O['corpo']=co
    x0=8.45; da=vite_s('giunto10',[(2.72,0),(3.0,0),(3.12,.12),(3.12,2.05),(3.0,2.20),(2.10,2.20),(2.10,1.70),(2.74,1.70),(2.74,1.62)]+fila(1.58,.10,2.54,.30),D['pps'],dict(F10D,dentro=True,fase=(x0-5.32)/.30+.5),72)
    unisci(da,*[scatola('giunto10',(math.cos(k*math.pi/12)*3.195*K,math.sin(k*math.pi/12)*3.195*K,1.1*K),(.16*K,.34*K,1.7*K),D['pps'],.05*K,rot=(0,0,k*math.pi/12)) for k in range(24)]); da.matrix_world=G90(x0); O['dado']=da
    go=torn_s('gomma10',[(2.01,0),(2.13,0),(2.38,.44),(2.58,.56),(2.62,.79),(2.01,.79)],D['go'],c); go.matrix_world=G90(9.36); O['gomma_tubo']=go; O['tubo']=tubo_s([(8.2,YT,0),(26,YT,0)],RT,.18,D['pps'],'tubo_scarico',cavo=True); bpy.context.view_layer.update(); return O

def piletta10(D,taglio=True):
    P=pezzi10(D); [bpy.data.objects.remove(q) for k_ in ('piatto','tubo') for q in [*P[k_].children,P.pop(k_)]]; L=[q for o in P.values() for q in (o,*o.children)]
    if taglio: [scava_m(q,[bl('t',-40,40,-40,20,0.,40,D['pp'],0)]) for q in L]
    for o in P.values(): o.matrix_world=Matrix.Translation(v3(XP,0,0))@o.matrix_world
    a=dict(da=0.,a=math.pi) if taglio else {}; P['guarnizione']=P['gomma_giu']; P['acqua']=torn_s('acqua_sif',[(0,YB+.38),(5.27,YB+.38),(5.27,HL),(0,HL)],D['aq'],(XP,0,0),**a); bpy.context.view_layer.update(); return P
def preme10(O,k,M=None):
    s=1.+.8*k; z=-.95*K; O['gomma_su'].matrix_world=(M or O['_Mg'])@Matrix.Translation((0,0,z))@Matrix.Diagonal((1,1,s,1))@Matrix.Translation((0,0,-z))
ESP10=dict(griglia=(0,21.5,0),bicchiere=(0,18.4,0),ghiera=(0,6.0,0),gomma_su=(0,2.6,0),piatto=(0,0,0),gomma_giu=(0,-2.6,0),corpo=(0,-6.6,0),dado=(8.0,-6.6,0),gomma_tubo=(4.4,-6.6,0),tubo=(12.4,-6.6,0))
@ripresa
def e10_esploso():
    luce_stanza('apartment',330,.62,[('finestra',(-5,-9,8),(0,0,0),(5,5),720,(1,.985,.95)),('riempi',(7,-8,3),(0,0,0),(5,5),380,(.95,.975,1)),('dietro',(1,7,6),(0,0,0),(5,3),420,(1,1,1))]); D=mats10(); O=pezzi10(D); bl('fondo10',-190,190,-38,-37,-190,80,m_spac('tavolo10',(.30,.32,.335),(.34,.36,.375),.75,.5,.1,.01),0); M0={k:o.matrix_world.copy() for k,o in O.items()}
    cam_cm((44,33,118),(7.2,1.6,0),50,16,(0,-2,3)); GH,GD=3.33,3.7
    def anim(f):
        V=dict(griglia=sm(fra(f,4,26)),bicchiere=sm(fra(f,14,40)),gomma_su=sm(fra(f,96,112)),gomma_giu=sm(fra(f,112,132)),corpo=sm(fra(f,112,132))); q1,q2=sm(fra(f,38,84)),sm(fra(f,78,98)); d1,d2=sm(fra(f,114,160)),sm(fra(f,156,170)); g=sm(fra(f,160,176)); t=sm(fra(f,158,176)); giu=ESP10['corpo'][1]*V['corpo']
        for n_ in ('griglia','bicchiere','gomma_su','gomma_giu','corpo'): d=ESP10[n_]; o=O[n_]; o.matrix_world=Matrix.Translation(v3(*[x*V[n_] for x in d]))@M0[n_]
        O['ghiera'].matrix_world=Matrix.Translation(v3(0,GH*.24*q1+(ESP10['ghiera'][1]-GH*.24)*q2,0))@M0['ghiera']@Matrix.Rotation(2*math.pi*GH*q1,4,'Z')
        O['dado'].matrix_world=Matrix.Translation(v3(GD*.30*d1+(ESP10['dado'][0]-GD*.30)*d2,giu,0))@M0['dado']@Matrix.Rotation(2*math.pi*GD*d1,4,'Z')
        O['gomma_tubo'].matrix_world=Matrix.Translation(v3(ESP10['gomma_tubo'][0]*g,giu,0))@M0['gomma_tubo']; O['tubo'].matrix_world=Matrix.Translation(v3(ESP10['tubo'][0]*t,giu,0))@M0['tubo']
    return dict(n=184,anim=anim,camp=10,lastra=60,mobili=[x for o in O.values() for x in [o]+list(o.children)],fuori_no=tuple(o['nome'] for o in O.values()),mar=.03)
@ripresa
def e10_apri():
    O=bagno_sopra(C10S); g,b=O['griglia'],O['bicchiere']; b.data=b.data.copy(); b.data.materials.clear(); b.data.materials.append(sporco10()); Mg,Mb=g.matrix_world.copy(),b.matrix_world.copy()
    def anim(f):
        a=sm(fra(f,3,16)); c=sm(fra(f,14,30)); g.matrix_world=Matrix.Translation(v3(26*c,4*a+3*c-6.2*sm(fra(f,26,34)),6*c))@Mg@Matrix.Rotation(math.radians(-14*a*(1-c)),4,'X')
        u=sm(fra(f,34,60)); w=sm(fra(f,55,73)); q=sm(fra(f,69,83)); b.matrix_world=Matrix.Translation(v3(-15.5*w,15*u-3.55*q,4*w))@Mb@Matrix.Rotation(math.radians(38*sm(fra(f,32,46))),4,'Z')
    return dict(n=88,anim=anim,camp=8,lastra=60,mobili=[g,b,*b.children],fuori_no=('griglia','bicchiere','anello10'),mar=.03)
def svita10(gomma):
    O=bagno_sopra(C10S,gomma); [setattr(q,'hide_render',True) for q in (O['griglia'],O['bicchiere'],*O['bicchiere'].children)]; g,go=O['ghiera'],O['gomma_su']; k=chiave10(O['_D']['ac']); Mg=g.matrix_world.copy(); B=Matrix.Translation(v3(XP,.12,0)); GH=3.33
    def anim(f):
        e=sm(fra(f,0,14)); q=sm(fra(f,16,72)); h=GH*.24*q; v=sm(fra(f,72,94)); R=Matrix.Rotation(2*math.pi*GH*q,4,'Z'); k.matrix_world=Matrix.Translation(v3(0,14*(1-e)+h+11*v,0))@B@R; g.matrix_world=Matrix.Translation(v3(0,h+11*v,0))@Mg@R
        w=sm(fra(f,92,110)); [setattr(x,'matrix_world',Matrix.Translation(v3(24*w,0,4*w))@x.matrix_world) for x in (g,k)]; z=sm(fra(f,110,134)); preme10(O,sm(fra(f,18,60)),Matrix.Translation(v3(-3*z,7.5*z,6*z))@O['_Mg']@Matrix.Rotation(math.radians(55*z),4,'X'))
    return dict(n=142,anim=anim,camp=8,lastra=60,mobili=[g,go,k]+list(k.children),fuori_no=('ghiera10','guarnizione_su','chiave10'),mar=.03)
@ripresa
def e10_ghiera(): return svita10('vecchia')
@ripresa
def e10_nuova(): return svita10('nuova')
def giunto10(nuova):
    O=aperto10(C10U); d,g,t=O['dado'],O['gomma_tubo'],O['tubo']; Md,Mg,Mt=[q.matrix_world.copy() for q in (d,g,t)]; g.data.materials.clear(); g.data.materials.append(O['_D']['go'] if nuova else mat('gomma_v10b',c=(.13,.10,.07),r=.85)[0]); GD=3.7
    if not nuova: W=np.array([v.co for v in g.data.vertices]); a=np.arctan2(W[:,1],W[:,0]); W[:,2]+=.045*np.exp(-((a-1.0)/.5)**2)+.012*np.sin(6*a); g.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); g.data.update()
    def anim(f):
        q=sm(fra(f,6,56)); e=sm(fra(f,54,72)); s=sm(fra(f,72,92)); d.matrix_world=Matrix.Translation(v3(GD*.30*q+8.4*e+4.2*s,0,0))@Md@Matrix.Rotation(2*math.pi*GD*q,4,'Z')
        t.matrix_world=Matrix.Translation(v3(7.6*s,0,0))@Mt; z=sm(fra(f,92,116)); g.matrix_world=Matrix.Translation(v3(1.0*e+4.6*s-2.0*z,9.5*z,8*z))@Mg@Matrix.Rotation(math.radians(-50*z),4,'Y')
    return dict(n=124,anim=anim,camp=8,lastra=64,mobili=[d,g,t]+list(d.children),fuori_no=('giunto10','gomma10','tubo_scarico'),mar=.03)
@ripresa
def e10_giunto(): return giunto10(False)
@ripresa
def e10_giunto2(): return giunto10(True)
