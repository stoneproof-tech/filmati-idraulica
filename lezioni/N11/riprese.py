
for _p in ('/home/claude/corso/lezioni/N10/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CX1=((90,130,300),(-30,55,20),32,9,(-30,60,40)); CX2=((96,120,220),(4,62,22),38,9,(4,62,26)); TI1=tuple(f'x.tirante_{i}' for i in range(1,9))
def raddrizza11(Z):
    bpy.context.view_layer.update(); mi=[]
    for o in Z.oggetti('x.fissa','x.mobile','x.piastre'):
        if o.type!='MESH': continue
        M=np.array(o.matrix_world); I=np.linalg.inv(M); n=len(o.data.vertices); q=np.empty(n*3); o.data.vertices.foreach_get('co',q); q=q.reshape(-1,3)@M[:3,:3].T+M[:3,3]; c=(q.min(0)+q.max(0))/2; d=q-c
        q=c+np.c_[-d[:,1],-d[:,2],d[:,0]]; q=q@I[:3,:3].T+I[:3,3]; o.data.vertices.foreach_set('co',q.astype(np.float32).ravel()); o.data.update(); mi.append(o)
    return mi
def piastra11(xf=6.35,sporca=1.):
    ny,nz=300,136; Y=np.linspace(20.7,111.3,ny); Zz=np.linspace(3.7,44.3,nz); a,b=np.meshgrid(Y,Zz,indexing='ij'); du=np.minimum(np.clip((a-35.5)/2.,0,1),np.clip((96.5-a)/2.,0,1))*np.clip((17.4-np.abs(b-24))/1.4,0,1); fase=(a+.62*np.abs(b-24))/2.1
    x=xf+.34*du*np.sin(2*math.pi*fase); V=np.stack([x*K,-b*K,a*K],-1).reshape(-1,3); fori=[(30,12),(30,36),(102,12),(102,36)]; F=[]
    ok=np.ones((ny-1,nz-1),bool); ca,cb=(a[:-1,:-1]+a[1:,1:])/2,(b[:-1,:-1]+b[1:,1:])/2
    for y0,z0 in fori: ok&=np.hypot(ca-y0,cb-z0)>5.0
    i,j=np.nonzero(ok); q=i*nz+j; F=np.stack([q,q+1,q+nz+1,q+nz],-1).tolist(); m,n=mat('spina11',c=(.60,.61,.63),m=1.,r=.30); g=n('ShaderNodeNewGeometry'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':.62,'Detail':9.0,'Roughness':.62}); k=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.47,'From Max':.60,'To Min':0.,'To Max':.92*sporca}); t2=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':2.4,'Detail':5.0}); c2=n('ShaderNodeValToRGB',{0:t2.outputs[0]}); e=c2.color_ramp.elements; e[0].position=.36; e[0].color=(.36,.24,.13,1); e[1].position=.60; e[1].color=(.80,.75,.64,1)
    mx=n('ShaderNodeMixRGB',{0:k.outputs[0],1:(.60,.61,.63,1),2:c2.outputs[0]}); n.su('Base Color',mx.outputs[0]); me_=n('ShaderNodeMath',{0:1.,1:k.outputs[0]},operation='SUBTRACT'); n.su('Metallic',me_.outputs[0]); ro=n('ShaderNodeMapRange',{'Value':k.outputs[0],'From Min':0.,'From Max':1.,'To Min':.30,'To Max':.92}); n.su('Roughness',ro.outputs[0]); bu=n('ShaderNodeBump',{'Height':t2.outputs[0],'Strength':.35,'Distance':.03}); n.su('Normal',bu.outputs[0])
    o=oggetto('piastra11',V,F,m); o['nome']='x.sporco'; go,_=mat('gomma11',c=(.022,.022,.024),r=.46); L=[o]
    r=[(22.0,4.9),(110.0,4.9),(110.0,43.1),(22.0,43.1),(22.0,4.9),(23.0,4.9)]; q=tubo([v3(xf+.18,y,z) for y,z in r],.055,10,go,'gomma11'); q['nome']='x.piastre'; L.append(q)
    for y0,z0 in fori: T=np.linspace(0,2*math.pi,41); q=tubo([v3(xf+.18,y0+5.5*math.sin(w),z0+5.5*math.cos(w)) for w in T],.055,10,go,'gomma11'); q['nome']='x.piastre'; L.append(q)
    return L
def sca11(cam=CX1,via=(),mostra=(),xm=0.):
    Z=importa('N11',togli=('cas','telo'),nomi={'muro':'muro_ind','fascia':'muro_ind','pavimento':'pavimento'}); luce_bagno(forza=.8); area('davanti',v3(cam[0][0]+60,cam[0][1]+70,cam[0][2]+40),v3(*cam[1]),(10,10),1100,(1,.98,.95)); [Z.mostra(i,False) for i in ('x.sporco','x.pompa_lav')+tuple(via) if i in Z.P and i not in mostra]; [Z.mostra(i,True) for i in mostra if i in Z.P]; [Z.libera(i) for i in TI1+('x.mobile','x.piastre','x.man_1.lancetta','x.man_2.lancetta','x.v1.leva','x.v2.leva','x.v3.leva','x.v4.leva') if i in Z.P and Z.P[i].parent is not None]; [ago_rosso(Z,i) for i in ('x.man_1.lancetta','x.man_2.lancetta')]; raddrizza11(Z); affila(Z,'x.fissa','x.mobile','x.piastre'); cam_cm(*cam); return Z
@ripresa
def n11_linea(): sca11(); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
CAL,FRE=(.86,.16,.08),(.08,.36,.66)
def canali11(P,n=9,x0=-9.0,p=2.1,alto=5.0,cal=0.):
    T=tinta_taglio; ac=T('acs2',(.62,.64,.67)); C=[]
    for i in range(n): x=x0+i*p; polig(P,[(x-.14,-alto),(x+.14,-alto),(x+.14,alto),(x-.14,alto)],ac,-.004,'piastra9')
    for i in range(n-1): x=x0+i*p; C.append((x+.14,x+p-.14,i%2==0)); polig(P,[(x+.14,-alto),(x+p-.14,-alto),(x+p-.14,alto),(x+.14,alto)],T('cal11',CAL) if i%2==0 else T('fre11',FRE),.004,'canale_c9' if i%2==0 else 'canale_f9')
    return C
@ripresa
def n11_dentro():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; C=canali11(P); S=[]
    for a,b,c in C: x=(a+b)/2; S.append(Sciame(P,[(x,5.0),(x,-5.0)] if c else [(x,-5.0),(x,5.0)],9,.17,T('bic11',(1.,.80,.66)) if c else T('bif11',(.72,.90,1.)),-.006,'canale_c9' if c else 'canale_f9',int(x*7)%9+3,.45))
    [testo_p(P,x,6.2,.80,t,T(n,cc),-.03,'gradi5') for x,t,n,cc in ((-6.0,'CALDA','ro1',(.98,.45,.30)),(5.0,'FREDDA','fre9',(.45,.75,.95)))]
    def anim(f): [s.posa(f/44.) for s in S]
    return dict(n=66,anim=anim,camp=8,lastra=48,mobili=[o for s in S for o in s.o],mar=.03)
@ripresa
def n11_sporco():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; C=canali11(P); rg=np.random.default_rng(3); K_=[]; ys=np.linspace(-5,5,26); R_=[(rg.uniform(.35,1.,26),rg.uniform(.35,1.,26)) for _ in C]
    for u in np.linspace(0,1,9): K_.append([q for (a,b,c),(r1,r2) in zip(C,R_) for q in (striscia(P,[(a,y) for y in ys],[(a+.72*u*r,y) for y,r in zip(ys,r1)],T('clc9',(.80,.74,.62)),.001,'calcare9'),striscia(P,[(b,y) for y in ys],[(b-.72*u*r,y) for y,r in zip(ys,r2)],T('clc9',(.80,.74,.62)),.001,'calcare9'))])
    M=[Mano_s(P,x,5.4,1.35,6) for x in (-11.0,10.9)]
    def anim(f): u=fra1(f,8,56); cambia(K_,min(8,int(u*8.99))); M[0].posa(4.); M[1].posa(3.5-1.1*u)
    return dict(n=66,anim=anim,camp=8,lastra=48,mobili=[o for L in K_ for o in L]+[m.o for m in M],mar=.03)
@ripresa
def n11_lava():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bl,pr,cl=T('ghb',BLU9),T('pro9',(.62,.70,.10)),T('clc9',(.80,.74,.62)); polig(P,[(-1.0,-4.4),(6.6,-4.4),(6.6,4.4),(-1.0,4.4)],bl,.008,'scambiatore9'); polig(P,[(-.4,-3.8),(6.0,-3.8),(6.0,3.8),(-.4,3.8)],pr,.006,'prodotto9'); [polig(P,[(x-.10,-3.4),(x+.10,-3.4),(x+.10,3.4),(x-.10,3.4)],T('acs2',(.62,.64,.67)),.0,'piastra9') for x in np.linspace(.6,5.0,7)]; polig(P,[(-11.4,-6.4),(-5.6,-6.4),(-5.6,-2.2),(-11.4,-2.2)],T('sig',(.95,.78,.12)),.006,'pompa_lav9'); polig(P,[(-11.0,-6.0),(-6.0,-6.0),(-6.0,-3.2),(-11.0,-3.2)],pr,.004,'prodotto9'); L1=curva2([(-7.0,-5.6),(-3.6,-5.6),(-3.6,-3.0),(-.7,-3.0)],.8); L2=curva2([(-.7,3.0),(-9.6,3.0),(-9.6,-2.6)],1.); [nastro_l(P,L,.72,T('trs9',(.72,.76,.70)),.007,'tubo_lav9') for L in (L1,L2)]; [nastro_l(P,L,.48,pr,.005,'prodotto9') for L in (L1,L2)]
    rg=np.random.default_rng(6); Q=[]
    for i in range(70): x=rg.choice(np.linspace(.6,5.0,7))+rg.choice((-.24,.24)); y=rg.uniform(-3.3,3.3); Q.append((rg.uniform(.12,.95),polig(P,[(x+a,y+b) for a,b in cerchio_p(0,0,rg.uniform(.13,.27),8)],cl,-.002,'calcare9')))
    F=Sciame(P,[(-.7,-3.0),(.2,-3.4),(.6,3.4),(-.7,3.0),(-9.6,3.0),(-9.6,-2.4)],24,.13,T('bolle_t',(.86,.93,.97)),-.008,'prodotto9',4,.30); G=Sciame(P,[(-7.0,-5.6),(-3.6,-5.6),(-3.6,-3.0),(-.7,-3.0)],8,.13,T('bolle_t',(.86,.93,.97)),-.008,'prodotto9',5,.14); S=[(polig(P,cerchio_p(-10.6+i*.62,-3.05,.34+.12*math.sin(i*2.1),12),T('bolle_t',(.86,.93,.97)),-.004,'schiuma9'),i) for i in range(8)]
    def anim(f): u=fra1(f,6,72); [setattr(o,'hide_render',u>t) for t,o in Q]; F.posa(f/50.); G.posa(f/24.); [setattr(o,'hide_render',not(.05<u<.97) or (i+f//4)%3==0) for o,i in S]
    return dict(n=84,anim=anim,camp=8,lastra=48,mobili=[o for _,o in Q]+F.o+G.o+[o for o,_ in S],mar=.03)
@ripresa
def n11_misura():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bl,ac=T('ghb',BLU9),T('acs2',(.62,.64,.67)); xL=-5.6; polig(P,[(xL-1.6,-4.6),(xL,-4.6),(xL,4.6),(xL-1.6,4.6)],bl,.0,'testata9'); n=18; pz=[polig(P,[(0,-3.8),(.24,-3.8),(.24,3.8),(0,3.8)],ac if i%2 else T('ac3',(.50,.53,.57)),.001,'piastra9') for i in range(n)]; mo=polig(P,[(0,-4.6),(1.6,-4.6),(1.6,4.6),(0,4.6)],bl,.0,'testata_m9'); tr=[polig(P,[(xL-2.6,y-.22),(8.6,y-.22),(8.6,y+.22),(xL-2.6,y+.22)],T('ot8',(.70,.60,.38)),-.004,'tirante9') for y in (3.0,-3.0)]; da=[quadri_p(P,[[(0,y-.6),(.8,y-.6),(.8,y+.6),(0,y+.6)] for y in (3.0,-3.0)],T('ott1',(.80,.58,.20)),-.006,'dado9')]; M0=[(o,o.matrix_world.copy()) for o in pz+[mo]+da]; Q=quota6(P,(xL,-6.0),(xL+n*.33,-6.0),'312 mm',5.4,0,1.05); L=[testo_p(P,8.4,5.9,.80,t,T(nn,c),-.03,'gradi5') for t,nn,c in (('PRIMA','ge1',(.95,.85,.35)),('APERTO','sc3',(.97,.97,.95)),('RICHIUSO','si9',(.45,.85,.50)))]
    def anim(f):
        u=sm(fra(f,24,44))-sm(fra(f,58,82)); p=.33+.24*u
        for i,(o,m) in enumerate(M0[:n]): o.matrix_world=Matrix.Translation(v3(xL+.03+i*p,0,0))@m
        xm=xL+n*p; M0[n][0].matrix_world=Matrix.Translation(v3(xm,0,0))@M0[n][1]; M0[n+1][0].matrix_world=Matrix.Translation(v3(xm+1.6,0,0))@M0[n+1][1]; [setattr(o,'hide_render',24<f<82) for o in Q]; k=0 if f<24 else 1 if f<82 else 2; [setattr(o,'hide_render',i!=k) for i,o in enumerate(L)]
    return dict(n=92,anim=anim,camp=8,lastra=48,mobili=[o for o,_ in M0]+Q+L,mar=.03)
@ripresa
def n11_numeri():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ac,go,ne=T('acs2',(.62,.64,.67)),T('gomv',(.12,.12,.13)),T('sc4',(.05,.05,.06)); S=[]
    for i in range(5):
        x=-9.6+i*4.8; prima=set(bpy.data.objects); gir=(i==3); polig(P,[(x-1.7,-4.0),(x+1.7,-4.0),(x+1.7,4.0),(x-1.7,4.0)],ac,.0,'piastra9'); nastro_l(P,[(x-1.45,-3.7),(x+1.45,-3.7),(x+1.45,3.7),(x-1.45,3.7),(x-1.45,-3.7),(x-1.44,-3.6)],.18,go,-.002,'gomma_p9'); [polig(P,cerchio_p(x+a,b,.48,20),T('int9',(.10,.12,.14)),-.002,'piastra9') for a in (-.85,.85) for b in (-3.0,3.0)]; s=-1 if (i%2==0)!=gir else 1; [tratti_p(P,[(x-1.1,y-.0*s-.55*s),(x,y+.55*s),(x+1.1,y-.55*s)],.12,T('ac3',(.50,.53,.57)),-.001,'piastra9') for y in np.linspace(-1.7,1.7,5)]; testo_p(P,x,-5.3,1.0,str(i+1),T('sc3',(.97,.97,.95)),-.03,'gradi5'); S.append([o for o in bpy.data.objects if o not in prima])
    X_=quadri_p(P,[[(4.8+e*(-1.6),5.6),(4.8+e*(-1.25),5.9),(4.8+e*1.6,4.5),(4.8+e*1.25,4.2)] for e in (1,-1)],T('no9',(.95,.35,.25)),-.03,'girata9'); t=testo_p(P,4.8,6.5,.80,'GIRATA',T('no9',(.95,.35,.25)),-.03,'girata9')
    def anim(f): [setattr(o,'hide_render',f<3+k*9) for k,L in enumerate(S) for o in L]; X_.hide_render=t.hide_render=f<54
    return dict(n=66,anim=anim,camp=8,lastra=48,mobili=[o for L in S for o in L]+[X_,t],mar=.03)
@ripresa
def n11_manometri():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ro=T('ro11',(.62,.10,.06)); bi=T('bi1',(.95,.95,.93)); [polig(P,[(-1.7+k*.42,-3.6),(-1.45+k*.42,-3.6),(-1.45+k*.42,3.4),(-1.7+k*.42,3.4)],T('acs2',(.62,.64,.67)),.004,'x.piastre') for k in range(8)]
    for x,b,t,i in ((-7.4,4.0,'entrata','x.man_1'),(7.4,2.4,'uscita','x.man_2')): M=Mano_s(P,x,1.0,3.5,6,nome=i); M.posa(b); cartello_p(P,x,-3.9,t,(.08,.30,.58),nome=i); testo_p(P,x,-5.6,1.05,('4 bar' if b==4. else '2,4 bar'),bi,-.03,i)
    nastro_l(P,[(-3.8,-1.2),(-1.9,-1.2)],.8,ro,.010,'tubo_t'); nastro_l(P,[(1.7,-1.2),(3.8,-1.2)],.8,ro,.010,'tubo_t'); cartello_p(P,0,5.2,'ne perde 1,6',(.70,.10,.05)); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def n11_tiranti():
    Z=sca11(CX2); O=(1,8,4,5,2,7,3,6)
    def anim(f):
        for k,i in enumerate(O): u=sm(fra(f,4+k*7,22+k*7)); Z.metti(f'x.tirante_{i}',Matrix.Translation((46*u,0,0))@Z.MW[f'x.tirante_{i}']); [setattr(o,'hide_render',u>=1) for o in Z.oggetti(f'x.tirante_{i}')]
    return dict(n=80,anim=anim,camp=8,lastra=64,mobili=Z.oggetti(*TI1),mar=.03)
@ripresa
def n11_scorre():
    Z=sca11(((104,96,190),(9,64,24),40,9,(9,64,26)),via=TI1); L=piastra11(); bpy.context.view_layer.update(); M0=[o.matrix_world.copy() for o in L]
    def anim(f): s=sm(fra(f,4,46)); Z.metti('x.mobile',Matrix.Translation((29*s,0,0))@Z.MW['x.mobile']); Z.metti('x.piastre',Matrix.Translation((3*s,0,0))@Z.MW['x.piastre']); [setattr(o,'matrix_world',Matrix.Translation((3*s*K,0,0))@m) for o,m in zip(L,M0)]
    return dict(n=56,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('x.mobile','x.piastre')+L,mar=.03)
