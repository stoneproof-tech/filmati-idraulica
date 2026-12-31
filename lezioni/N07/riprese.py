
for _p in ('/home/claude/corso/lezioni/N06/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CP7=((66,104,150),(4,64,28),40,9,(6,64,32)); LP7=('p.motore','p.tenuta','p.giunto','p.grano','p.carter','p.valv_a.leva','p.valv_m.leva','p.man_a.lancetta','p.man_m.lancetta','p.sfiato','p.sezionatore','p.lucchetto')
def pompa7(cam=CP7,via=(),mostra=()):
    Z=importa('N07',togli=('cas','telo'),nomi={'muro':'muro_ind','fascia':'muro_ind','pavimento':'pavimento'}); luce_bagno(forza=.8); area('davanti',v3(cam[0][0]+60,cam[0][1]+70,cam[0][2]+40),v3(*cam[1]),(9,9),1000,(1,.98,.95)); [Z.mostra(i,False) for i in ('p.lucchetto',)+tuple(via) if i in Z.P and i not in mostra]; [Z.mostra(i,True) for i in mostra if i in Z.P]; [Z.libera(i) for i in LP7 if i in Z.P and Z.P[i].parent is not None]; cam_cm(*cam); return Z
@ripresa
def n07_pompa(): pompa7(((120,170,320),(14,88,0),32,9,(14,88,10))); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def n07_goccia():
    Z=pompa7(((12,51,84),(1.0,54.6,30),54,8,(0,57,31))); g=goccia_mesh(); q=goccia_mesh(); bpy.context.view_layer.update(); T=bvh_mondo([o for o in Z.oggetti('p.tenuta') if o.type=='MESH']); V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in Z.oggetti('p.tenuta') if o.type=='MESH' and len(o.data.vertices)])/K; xt=float(V[:,0].min()+1.3); zt=float(-(V[:,1].min()+V[:,1].max())/2); h=T.ray_cast(v3(xt,20,zt),Vector((0,0,1)),60)[0]; y0=(h.z/K if h else 57.); p0=(xt,y0,zt)
    def anim(f): u=f%22; r=.18+.34*min(1,u/16.); g.location=v3(p0[0],p0[1]-r*.8,p0[2]); g.scale=(r*K,)*3; g.hide_render=u>16; w=(u-16)/24.; y=p0[1]-.4-490*w*w; q.hide_render=not(w>=0 and y>p0[1]-22); q.location=v3(p0[0],y,p0[2]); q.scale=(.050,.050,.064)
    return dict(n=44,anim=anim,camp=10,lastra=72,mobili=[g,q],mar=.03)
@ripresa
def n07_sezionatore():
    Z=pompa7(((104,140,50),(119,127,-34),50,8,(120,128,-27)),mostra=('p.lucchetto',)); c=(120,130,-26.6)
    def anim(f): gira_p(Z,'p.sezionatore',c,(0,0,1),math.radians(90)*sm(fra(f,6,24))); s=1-sm(fra(f,34,56)); Z.metti('p.lucchetto',Matrix.Translation((5*s,-6*s,16*s))@Z.MW['p.lucchetto'])
    return dict(n=64,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('p.sezionatore','p.lucchetto'),mar=.03)
@ripresa
def n07_valvole():
    Z=pompa7(((40,150,210),(-44,96,26),40,9,(-46,96,34)))
    def anim(f): gira_p(Z,'p.valv_a.leva',(-70,73.2,30),(0,1,0),-math.radians(90)*sm(fra(f,6,28))); gira_p(Z,'p.valv_m.leva',(-26,140,49.2),(0,0,1),math.radians(90)*sm(fra(f,36,58))) if False else gira_p(Z,'p.valv_m.leva',(-26,140,49.2),(0,0,1),math.radians(90)*sm(fra(f,36,58)))
    return dict(n=66,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('p.valv_a.leva','p.valv_m.leva'),mar=.03)
@ripresa
def n07_carter():
    Z=pompa7()
    def anim(f): s=sm(fra(f,4,44)); Z.metti('p.carter',Matrix.Translation((0,30*s,10*s*s))@Z.MW['p.carter'])
    return dict(n=52,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('p.carter'),mar=.03)
@ripresa
def n07_giunto():
    Z=pompa7(via=('p.carter',)); A_,u=attrezzo('brugola'); c=Vector((15.6,68.2,30))
    def anim(f):
        e=1-sm(fra(f,2,14))+sm(fra(f,34,44)); g=2*math.pi*1.2*fra1(f,16,34); u.matrix_basis=W0@Matrix.Translation(c+Vector((0,.2+14*e,8*e)))@Matrix.Rotation(g,4,'Y'); s=sm(fra(f,46,66)); m=sm(fra(f,66,88)); Z.metti('p.motore',Matrix.Translation((16*s,0,0))@Z.MW['p.motore']); [Z.metti(i,Matrix.Translation((9*s+2*m,18*m,10*m))@Z.MW[i]) for i in ('p.giunto','p.grano')]
    return dict(n=94,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.brugola')+Z.oggetti('p.motore','p.giunto','p.grano'),mar=.03)
@ripresa
def n07_tenuta():
    Z=pompa7(((44,92,104),(2,63,28),50,8,(4,64,31)),via=('p.carter','p.giunto','p.grano')); Z.metti('p.motore',Matrix.Translation((18,0,0))@Z.MW['p.motore'])
    def anim(f): s=sm(fra(f,4,30)); m=sm(fra(f,30,56)); Z.metti('p.tenuta',Matrix.Translation((11*s,12*m,16*m))@Z.MW['p.tenuta'])
    return dict(n=62,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('p.tenuta'),mar=.03)
@ripresa
def n07_dentro():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ac,bl,aq,ca,ce,go,mo=T('acs2',(.62,.64,.67)),T('ghb',BLU9),T('acq1',(.16,.42,.52)),T('car9',(.08,.08,.09)),T('cer9',(.78,.74,.66)),T('gomv',(.12,.12,.13)),T('mol8',(.70,.72,.75)); wa=[polig(P,[(-11,e*1.3),(1.35,e*1.3),(1.35,e*5.6),(-11,e*5.6)],aq,.010,'acqua') for e in (1,-1)]; [polig(P,[(-11,e*5.6),(3.4,e*5.6),(3.4,e*6.6),(-11,e*6.6)],bl,.004,'corpo9p') for e in (1,-1)]; [polig(P,[(1.35,e*3.6),(3.4,e*3.6),(3.4,e*5.6),(1.35,e*5.6)],bl,.004,'corpo9p') for e in (1,-1)]; polig(P,[(-11,-1.3),(11,-1.3),(11,1.3),(-11,1.3)],ac,.0,'albero9')
    fe=[[polig(P,[(1.0,e*1.75),(2.2,e*1.75),(2.2,e*3.6),(1.0,e*3.6)],ce,-.002,'anello_fermo9') for e in (1,-1)],[polig(P,[(2.0,e*3.25),(2.6,e*3.25),(2.6,e*3.75),(2.0,e*3.75)],go,-.003,'oring9') for e in (1,-1)]]; gi=[polig(P,[(-.62,e*1.55),(.92,e*1.55),(.92,e*3.2),(.35,e*3.2),(.35,e*3.6),(-.62,e*3.6)],ca,-.002,'anello_gira9') for e in (1,-1)]; [polig(P,[(-6.2,e*1.35),(-5.3,e*1.35),(-5.3,e*3.7),(-6.2,e*3.7)],ac,-.002,'fermo_molla9') for e in (1,-1)]; [tratti_p(P,[(-5.3+i*.52,e*(2.0 if i%2 else 3.3)) for i in range(10)],.20,mo,-.001,'molla9') for e in (1,-1)]
    vl=[[polig(P,[(.90,e*1.75),(1.02,e*1.75),(1.02,e*3.2),(.90,e*3.2)],m,-.004,'velo9') for e in (1,-1)] for m in (T('sil2',(.24,.60,.82)),T('cal7',(1.,.36,.08)))]; cr=[tratti_p(P,[(1.0+.1*i,e*(1.9+.35*i)),(1.5+.1*i,e*(2.05+.35*i)),(1.9,e*(1.95+.38*i))],.09,T('sc4',(.05,.05,.06)),-.005,'crepe9') for e in (1,-1) for i in range(4)]; J=Sciame(P,[(-.2,-4.4),(.96,-3.4),(.98,-1.65),(2.6,-1.55),(3.9,-1.6),(4.1,-3.4),(4.2,-6.6)],14,.17,T('sil2',(.24,.60,.82)),-.012,'perdita',4,.12); gr=nastro_l(P,[(6.6+.9*math.cos(t),0+2.1*math.sin(t)) for t in np.linspace(-1.9,1.9,24)],.22,T('ge1',(.95,.85,.35)),-.02,'gira9'); L=[testo_p(P,7.0,4.6,.85,t,T('sc3',(.97,.97,.95)),-.03,'gradi5') for t in ('CON ACQUA',"SENZ'ACQUA",'PERDE')]
    def anim(f): a=f<30; b=30<=f<60; c=f>=60; [setattr(o,'hide_render',b) for o in wa]; [setattr(o,'hide_render',not(a or c)) for o in vl[0]]; [setattr(o,'hide_render',not b or f%6<2) for o in vl[1]]; [setattr(o,'hide_render',f<50) for o in cr]; J.posa(f/20.,c); [setattr(o,'hide_render',i!=(0 if a else 1 if b else 2)) for i,o in enumerate(L)]
    return dict(n=88,anim=anim,camp=8,lastra=48,mobili=wa+[o for v in vl for o in v]+cr+J.o+L,mar=.03)
@ripresa
def n07_facce():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ce,ne=T('cer9',(.78,.74,.66)),T('sc4',(.05,.05,.06)); S=[]
    for i,(x,t,n,c) in enumerate(((-8.2,'NUOVA','si9',(.45,.85,.50)),(0,'A SECCO','no9',(.95,.35,.25)),(8.2,'STORTA','no9',(.95,.35,.25)))):
        prima=set(bpy.data.objects); y=1.2; polig(P,cerchio_p(x,y,3.3,56),ce if i!=1 else T('bru9',(.16,.12,.10)),.0,'faccia9',[cerchio_p(x,y,1.55,40)]); 
        if i==1: [tratti_p(P,[(x+1.65*math.cos(a),y+1.65*math.sin(a)),(x+2.4*math.cos(a+.06),y+2.4*math.sin(a+.06)),(x+3.2*math.cos(a-.02),y+3.2*math.sin(a-.02))],.11,T('cal8',(.75,.40,.20)),-.004,'crepe9') for a in np.linspace(0,2*math.pi,15)[:-1]]
        if i==2: polig(P,cerchio_p(x+.35,y,2.75,48),T('tra9',(.36,.33,.30)),-.002,'traccia9',[cerchio_p(x,y,1.95,40)])
        if i==0: nastro_l(P,[(x+2.45*math.cos(a),y+2.45*math.sin(a)) for a in np.linspace(1.9,2.8,14)],.28,T('luc9',(.97,.96,.93)),-.002,'faccia9')
        testo_p(P,x,-4.2,.90,t,T(n,c),-.03,'gradi5'); S.append([o for o in bpy.data.objects if o not in prima])
    def anim(f): [setattr(o,'hide_render',f<3+k*16) for k,L in enumerate(S) for o in L]
    return dict(n=52,anim=anim,camp=8,lastra=48,mobili=[o for L in S for o in L],mar=.03)
@ripresa
def n07_allinea():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ac,gg,bl=T('acs2',(.62,.64,.67)),T('gi2',(.86,.62,.10)),T('ghb',BLU9); mz=[]
    polig(P,[(-11.5,-.7),(-1.9,-.7),(-1.9,.7),(-11.5,.7)],ac,.002,'albero9'); polig(P,[(-2.0,-3.0),(-.15,-3.0),(-.15,3.0),(-2.0,3.0)],gg,.0,'giunto9'); polig(P,[(-12.6,-2.6),(-8.2,-2.6),(-8.2,2.6),(-12.6,2.6)],bl,-.001,'pompa_t'); mz=[polig(P,[(2.0,-.7),(9.0,-.7),(9.0,.7),(2.0,.7)],ac,.002,'albero9'),polig(P,[(.15,-3.0),(2.0,-3.0),(2.0,3.0),(.15,3.0)],gg,.0,'giunto9'),polig(P,[(7.4,-2.6),(12.6,-2.6),(12.6,2.6),(7.4,2.6)],T('ghi9',GHI9),-.001,'motore9')]; M0=[o.matrix_world.copy() for o in mz]; ri=polig(P,[(-2.0,3.06),(2.0,3.06),(2.0,3.36),(-2.0,3.36)],T('rig9',(.90,.90,.92)),-.004,'riga9'); L=[testo_p(P,0,-5.6,.95,t,T(n,c),-.03,'gradi5') for t,n,c in (('SPOSTATI','no9',(.95,.35,.25)),('STORTI','no9',(.95,.35,.25)),('DRITTI','si9',(.45,.85,.50)))]
    def anim(f): u=1-sm(fra(f,20,34)); s=sm(fra(f,38,50))-sm(fra(f,66,80)); k=0 if f<34 else (1 if f<74 else 2); c=v3(1.1,0,0); X=Matrix.Translation(v3(0,-.75*u,0))@Matrix.Translation(c)@Matrix.Rotation(math.radians(-5.5*s),4,'Y')@Matrix.Translation(-c); [setattr(o,'matrix_world',X@m) for o,m in zip(mz,M0)]; [setattr(o,'hide_render',i!=k) for i,o in enumerate(L)]
    return dict(n=92,anim=anim,camp=8,lastra=48,mobili=mz+L,mar=.03)
@ripresa
def n07_verso():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; D=[]
    for x,ok in ((-6.8,False),(6.8,True)):
        polig(P,cerchio_p(x,1.0,4.4,56),T('ghi9',GHI9),.004,'motore9'); g=quadri_p(P,[[(x+math.cos(a-.10)*.8,1.0+math.sin(a-.10)*.8),(x+math.cos(a-.22)*3.8,1.0+math.sin(a-.22)*3.8),(x+math.cos(a+.22)*3.8,1.0+math.sin(a+.22)*3.8),(x+math.cos(a+.10)*.8,1.0+math.sin(a+.10)*.8)] for a in np.linspace(0,2*math.pi,8)[:-1]],T('ve9',(.80,.80,.82)),.0,'ventola9'); polig(P,cerchio_p(x,1.0,.95,24),T('sis',(.20,.22,.25)),-.002,'ventola9'); A=[(x+5.2*math.cos(a),1.0+5.2*math.sin(a)) for a in np.linspace(2.4,.7,16)]; freccia_p(P,A,.30,T('ge1',(.95,.85,.35)),-.01,'freccia9m'); W=[(x-1.5+i*1.5) for i in range(3)]; co=((.45,.24,.12),(.05,.05,.06),(.50,.50,.52)); od=(0,1,2) if not ok else (1,0,2); [nastro_l(P,[(x-1.5+j*1.5,-3.6),(x-1.5+j*1.5,-6.4)],.42,T('fil%d'%i,co[i]),.0,'fili9') for j,i in enumerate(od)]; D.append((ok,x,g,g.matrix_world.copy()))
    def anim(f):
        t=max(0,f-8); w=t if t<20 else 20+18*(1-math.exp(-(t-20)/18.))
        for ok,x,g,m in D: c=v3(x,1.0,0); g.matrix_world=Matrix.Translation(c)@Matrix.Rotation((1 if ok else -1)*w*.33,4,'Y')@Matrix.Translation(-c)@m
    return dict(n=70,anim=anim,camp=8,lastra=48,mobili=[d[2] for d in D],mar=.03)
