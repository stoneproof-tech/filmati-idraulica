
for _p in ('/home/claude/corso/lezioni/A10/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
TUT9=('cas.candeggina','cas.spray','cas.straccio','cas.patate','cas.scatola','cas.sacco','cas.blatta','cas.blatta2','cas.secchio'); C9A=((18,82,196),(2,40,28),37,9,(6,34,40)); C9B=((44,46,112),(18,34,32),44,8,(20,34,34)); C9G=((40,52,86),(19.4,60.5,31),52,8,(20,61,34))
def cucina9a(cam=C9A,via=(),pozze=True,fondo=True,torcia=(30,70,130)):
    Z=importa('A09',togli=('telo','cassettone','bacinella','tubo_doccetta','contrappeso'),nomi={'sif_c.corpo':'sifone','sif_c.bicchiere':'sifone','sif_c':'sifone'}); luce_bagno(); [Z.mostra(i,False) for i in via if i in Z.P]
    if not pozze: [Z.mostra(i,False) for i in ('cas.pozza','cas.pozza2')]
    if not fondo: Z.mostra('cas.fondo',False)
    if 'cas.patate' in Z.P: patate_vere(Z.oggetti('cas.patate'))
    torcia and torcia_luce(torcia,(12,30,20),52); cam_cm(*cam); return Z
@ripresa
def a09_casino(): cucina9a(); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a09_secchio(): cucina9a(((36,58,104),(20,24,32),46,8,(20,28,34))); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a09_via():
    Z=cucina9a(); O=[('cas.secchio',2,24),('cas.candeggina',18,38),('cas.spray',28,48),('cas.sacco',40,62),('cas.patate',54,74),('cas.straccio',66,84),('cas.scatola',76,98)]
    def anim(f):
        for i,a,b in O: t=sm(fra(f,a,b)); Z.metti(i,Matrix.Translation((10*t,(7 if 'secchio' in i else 11)*math.sin(math.pi*min(1,t*1.15))+2*t,120*t*t))@Z.MW[i]); Z.mostra(i,t<.985)
    return dict(n=104,anim=anim,camp=8,lastra=64,mobili=Z.oggetti(*[q[0] for q in O]),mar=.04)
@ripresa
def a09_patate(): cucina9a(((6,44,92),(-14,17,44),50,8,(-13,17,46)),('cas.candeggina','cas.spray','cas.secchio')); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a09_ora():
    Z=cucina9a(((40,62,120),(16,32,34),44,8,(20,30,34)),TUT9,False); s=secchio9(); O=Orologio(3.5,35,58,7.4,8.)
    def anim(f): O.ore(10+sm(fra(f,8,52)))
    return dict(n=62,anim=anim,camp=8,lastra=64,mobili=O.h,mar=.03)
def secchio9(x=20,y=16.9,z=33,r=9.5,h=17,acqua_=0.):
    bl,_=mat('sec9',c=(.03,.20,.52),r=.35,coat=.2); bi,_=mat('sec9b',c=(.80,.80,.78),r=.45); O=[cil('secchio',[(.001,0),(r*.78,0),(r*.80,.2),(r,h),(r+.5,h+.1),(r+.5,h+.7),(r-.1,h+.7)],bl,64),cil('secchio',[(r-.12,h+.6),(r*.78,.4),(.001,.4)],bi,64)]
    for o in O: o.matrix_world=Matrix.Translation(v3(x,y,z)); o['nome']='secchio'
    return O
@ripresa
def a09_asciutto():
    cucina9a(((26,74,62),(20,22,33),46,8,(20,18,33)),TUT9,False); secchio9(); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
def corre9(sotto=True):
    Z=cucina9a(C9G,TUT9,False,torcia=(46,62,70)); G=[goccia_mesh() for _ in range(5)]; m=filo_acqua() if 'filo_acqua' in globals() else acqua(sporca=.1,nome='acqua_v'); T=bvh_mondo([o for o in Z.oggetti('scar.d2','sif_c.corpo','sif_c.bicchiere') if not o.hide_render]); R_=Rivolo([(21.6,61.6,36.2),(21.7,60.4,36.4),(21.4,59.2,36.0),(21.6,57.6,36.2)],T,.26,.13,m=m,nome='acqua',verso=(24,60,42),onde=1.2)
    def anim(f):
        R_.posa(f*.6,testa=min(1,max(0,(f-8)/16.)))
        for k,o in enumerate(G): u=(f-22-k*6)%30; ok=f>22+k*6; y=57.2-490*(u/24.)**2; o.hide_render=not(ok and y>18); o.location=v3(21.6,y,36.4); o.scale=(.036,.036,.046)
    return dict(n=68,anim=anim,camp=10,lastra=64,mobili=[R_.o]+G,mar=.04)
@ripresa
def a09_corre(): d=corre9(); return dict(n=68,anim=d['anim'],camp=10,lastra=64,mobili=d['mobili'],mar=.04)
@ripresa
def a09_svita():
    Z=cucina9a(C9G,TUT9,False,torcia=(46,62,70))
    def anim(f): t=min(1,max(0,fra(f,4,44))); Z.muovi('scar.d2',giri=2.6*t,lungo=1.6*t)
    return dict(n=52,anim=anim,camp=8,lastra=60,mobili=Z.oggetti('scar.d2'),mar=.03)
@ripresa
def a09_cono():
    sala_sez(((0,0,23.5),(0,0,0),56,11,(0,0,0)),(.62,.60,.57)); T=tinta_taglio; gr,sc,go,aq=T('pvc9',(.44,.45,.47)),T('gh9',(.70,.71,.72)),T('gua6',(.72,.07,.05)),T('acq1',(.16,.42,.52)); M=[]
    for x0,ok in ((-3.7,True),(3.7,False)):
        P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); 
        for s_ in (1,-1):
            q=lambda L: [(x0+s_*a*.72,b*.72) for a,b in L]; polig(P,q([(1.55,4.6),(1.55,-4.6),(1.85,-4.6),(1.85,4.6)]),gr,0.,'tubo_b'); polig(P,q([(2.0,4.6),(2.0,1.6),(2.75,.35),(3.0,.35),(3.0,4.6)]),gr,0.,'bicchiere9')
            gh=polig(P,q([(1.95,-2.2),(3.75,-2.2),(3.75,2.6),(3.15,2.6),(3.15,-1.05),(1.95,-1.05)]),sc,-.004,'ghiera9'); G=polig(P,q([(1.88,1.35),(1.88,-.95),(2.72,-.95),(2.72,.25),(2.06,1.35)] if ok else [(1.88,.20),(1.88,-.95),(2.02,-.95),(2.72,.05),(2.72,.20)]),go,-.008,'guarnizione9'); M+=[(gh,gh.matrix_world.copy(),0),(G,G.matrix_world.copy(),0)]
        polig(P,[(x0-1.55*.72,3.3),(x0+1.55*.72,3.3),(x0+1.55*.72,-3.3),(x0-1.55*.72,-3.3)],aq,.03,'acqua')
        if not ok: polig(P,[(x0+.72*1.88,2.6),(x0+.72*1.97,2.6),(x0+.72*1.97,.2*.72),(x0+.72*2.78,.2*.72),(x0+.72*3.1,.10),(x0+.72*3.1,-.76),(x0+.72*2.8,-.76),(x0+.72*2.8,.0),(x0+.72*1.88,.0)],aq,-.002,'perdita')
    def anim(f): d=-1.9*(1-sm(fra(f,6,44))); [setattr(o,'matrix_world',Matrix.Translation(v3(0,d,0))@m0) for o,m0,_ in M]; [setattr(o,'hide_render',f<46) for o in bpy.data.objects if o.get('nome')=='perdita']
    return dict(n=56,anim=anim,camp=8,lastra=48,mobili=[m_[0] for m_ in M]+[o for o in bpy.data.objects if o.get('nome')=='perdita'],mar=.03)
@ripresa
def a09_riavvita():
    Z=cucina9a(C9G,TUT9,False,torcia=(46,62,70))
    def anim(f): t=1-min(1,max(0,fra(f,4,48))); Z.muovi('scar.d2',giri=2.6*t,lungo=1.6*t)
    return dict(n=56,anim=anim,camp=8,lastra=60,mobili=Z.oggetti('scar.d2'),mar=.03)
@ripresa
def a09_foglio():
    cucina9a(((36,60,112),(16,30,32),44,8,(20,20,36)),TUT9,False,fondo=False); fo=scat('fondo_nuovo',-52,52,13.2,14.6,4,55,legno_c('legno_n9',(.62,.52,.38),(.74,.64,.50),0,.5,.05),.1); w,n=mat('carta9',c=(.90,.90,.88),r=.85,sss=.1); a=scatola('foglio9',v3(20,14.72,34),(2.97,2.10,.006),w,.0); a.rotation_euler=(0,0,.12); a['nome']='foglio9'; return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
exec(compile(open('/home/claude/corso/lezioni/A09/vere.py').read(),'A09/vere.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/A09/nuove9.py').read(),'/home/claude/corso/lezioni/A09/nuove9.py','exec'),globals())
