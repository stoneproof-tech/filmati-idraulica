
exec(compile(open('/home/claude/corso/lezioni/D13/riprese.py').read(),'/home/claude/corso/lezioni/D13/riprese.py','exec'),globals())
C14=((82,90,47),(58.6,73.6,4),52,8,(58,74,5)); C14_L=((46,118,214),(8,52,42),36,10,(20,60,40)); CAS14=('cas.corrente','cas.calzino','cas.scatola','cas.straccio','cas.detersivo','cas.lanugine','cas.blatta','cas.polvere')
def lavanderia(cam=None,cas=False,via=(),ariete=False):
    Z=importa('D14',togli=('telo','lav.sporco')+(() if cas else ('cas',)),nomi={'muro':'piastrelle','muro_lato':'muro_casa','pavimento':'pavimento'}); luce_bagno(); area('davanti',v3(40,190,190),v3(10,50,30),(6,6),520,(1,.98,.95)); [Z.mostra(i,False) for i in ('bacinella','secchio','tubo_carico_libero')+via if i in Z.P]; Z.mostra('rub_lav.ariete',ariete); Z.libera('tubo_carico.dado','rub_lav.ariete')
    if cam: cam_cm(*cam)
    return Z
@ripresa
def d14_botto():
    Z=lavanderia(C14_L)
    def anim(f):
        t=f-12; a=0 if t<0 else math.exp(-t*.075); s=a*math.sin(t*1.9); c=a*math.cos(t*2.3); M=Matrix.Translation((.9*s,1.5*s,.8*c*(t>=0))); Z.metti('tubo_carico',M@Z.MW['tubo_carico']); Z.metti('tubo_carico.dado',Matrix.Translation((.10*s,.16*s,.1*c*(t>=0)))@Z.MW['tubo_carico.dado']); Z.metti('rub_lav',Matrix.Translation((.06*s,.10*s,0))@Z.MW['rub_lav'])
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('tubo_carico','tubo_carico.dado','rub_lav'),mar=.02)
@ripresa
def d14_corrente():
    Z=lavanderia(((44,66,104),(14,4,20),42,8,(16,4,20)),True); torcia_luce((50,90,90),(14,4,18),60); return dict(n=1,anim=lambda f:None,camp=12,lastra=60)
@ripresa
def d14_via():
    Z=lavanderia(((66,84,150),(58,18,18),40,8,(58,20,20)),True,('cas.corrente','cas.blatta')); V=[('cas.scatola',2,20),('cas.calzino',12,30),('cas.straccio',22,40),('cas.detersivo',32,50)]; SA,st=attrezzo('straccio'); SO=SA.oggetti('a.straccio'); Z.libera('cas.pozza')
    def anim(f):
        for i,a,b in V: t=sm(fra(f,a,b)); Z.metti(i,Matrix.Translation((14*t,10*math.sin(math.pi*t),110*t))@Z.MW[i]); Z.mostra(i,bool(t<.98))
        e=sm(fra(f,52,60)); u=sm(fra(f,96,106)); t=fra(min(96,max(60,f)),60,96); k=1-t; st.matrix_basis=W0@Matrix.Translation((50+26*math.sin(t*15)*(1-.5*t)+50*(1-e)+60*u,.4+24*(1-e)+26*u,34+10*math.cos(t*9)*(1-.6*t)+80*(1-e)+90*u))@Matrix.Rotation(.6*math.sin(t*15),4,'Y'); [setattr(o,'hide_render',bool(e<.004 or u>.995)) for o in SO]; Z.metti('cas.pozza',Matrix.Translation((50,0,34))@Matrix.Diagonal((max(.001,k**.8),1,max(.001,k**.8),1))@Matrix.Translation((-50,0,-34))@Z.MW['cas.pozza']); Z.mostra('cas.pozza',bool(k>.02)); [Z.mostra(q_,bool(k>.42)) for q_ in ('cas.lanugine','cas.polvere')]
    return dict(n=112,anim=anim,camp=8,lastra=48,mobili=Z.oggetti(*[q[0] for q in V])+Z.oggetti('cas.pozza','cas.lanugine','cas.polvere')+SO,mar=.03)
@ripresa
def d14_chiudi():
    Z=lavanderia(C14)
    def anim(f): Z.muovi('rub_lav.comando',giri=-1.5*sm(fra(f,4,42)))
    return dict(n=50,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('rub_lav.comando'),mar=.03)
@ripresa
def d14_spina():
    Z=lavanderia(((52,122,48),(27.5,108.6,2),50,8,(28,110,2)))
    bpy.context.view_layer.update(); vc=next(o for o in bpy.data.objects if o.name=='lav_cavo'); M_=np.array(vc.matrix_world); q=np.empty(len(vc.data.vertices)*3); vc.data.vertices.foreach_get('co',q); q=q.reshape(-1,3)@M_[:3,:3].T+M_[:3,3]; C=np.c_[q[:,0]/K,q[:,2]/K,-q[:,1]/K]; n_=next(k for k in (10,19,5,38) if len(C)%k==0 and np.ptp(C[:k],axis=0).max()<1.6); A=C.reshape(-1,n_,3).mean(1); A=A if A[0][1]>A[-1][1] else A[::-1]; A[0]=(25.95,107.7,4.1); L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(A,axis=0),axis=1))]; w_=np.clip(1-L_/34.,0,1)**1.4; vc.hide_render=True; cv=CavoV([tuple(p) for p in A],.30,vc.material_slots[0].material if vc.material_slots else mat('cavo14',c=(.55,.56,.58),r=.5)[0],'lav.cavo',n=14,q=110); cv.o.data.polygons.foreach_set('use_smooth',[True]*len(cv.o.data.polygons))
    def anim(f): s=sm(fra(f,4,30)); d=np.array((-1.2*s,-2.4*s*s,8.5*s)); M=Matrix.Translation(tuple(d)); Z.libera('lav.spina') if Z.P['lav.spina'].parent is not None else None; Z.metti('lav.spina',M@Z.MW['lav.spina']); cv.posa([tuple(p+d*w) for p,w in zip(A,w_)])
    return dict(n=38,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('lav.spina')+[cv.o],mar=.03)
def tubo14(Z,M): Z.metti('tubo_carico',M@Z.MW['tubo_carico'])
def base14(p): return Matrix.Translation(p)
def piega14(Z,dy,dz=0.,dx=0.):
    for o,B in Z.T14: A=B.copy(); w=np.clip((A[:,0]-3.2)/2.2,0,1)*np.clip((6.6-(-A[:,1]))/5.4,0,1)*np.clip((A[:,2]-1.2)/4.8,0,1); w=w*w*(3-2*w); A[:,0]+=w*dx*K; A[:,2]+=w*dy*K; A[:,1]-=w*dz*K; q=(np.c_[A,np.ones(len(A))]@np.array(o.matrix_world.inverted()).T)[:,:3]; o.data.vertices.foreach_set('co',q.astype(np.float32).ravel()); o.data.update()
def prepara14(Z):
    bpy.context.view_layer.update(); Z.T14=[]
    for o in Z.O['tubo_carico']: M=np.array(o.matrix_world); q=np.array([v.co[:] for v in o.data.vertices]); o.data=o.data.copy(); Z.T14.append((o,q@M[:3,:3].T+M[:3,3]))
@ripresa
def d14_dado():
    Z=lavanderia(((86,92,58),(59.5,68.5,6),46,8,(58,72,5))); Z.mostra('bacinella'); prepara14(Z)
    def anim(f): t=min(1,max(0,fra(f,3,34))); s=sm(fra(f,36,58)); y=-1.5*t-9*s; Z.metti('tubo_carico.dado',Matrix.Translation((2*s,y,5*s))@Z.MW['tubo_carico.dado']@Matrix.Rotation(-t*2*math.pi*2.4,4,'Y')); piega14(Z,y,5*s,2*s)
    return dict(n=62,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('tubo_carico.dado','tubo_carico'),mar=.03)
@ripresa
def d14_ariete():
    Z=lavanderia(C14,ariete=True); prepara14(Z); piega14(Z,-10.5,5,2); Z.metti('tubo_carico.dado',Matrix.Translation((2,-10.5,5))@Z.MW['tubo_carico.dado']); A14=(58,72.2,4.4); an=next(o for o in Z.oggetti('rub_lav.ariete') if o.name=='rub_lav_ariete'); an0=an.matrix_basis.copy(); pl=Z.MW['rub_lav.ariete'].inverted()@Vector(A14)
    def anim(f): a=1-sm(fra(f,2,20)); t=1-min(1,max(0,fra(f,20,48))); Z.metti('rub_lav.ariete',Matrix.Translation((7*a,-1.4*t-7*a,12*a))@Z.MW['rub_lav.ariete']); an.matrix_basis=Matrix.Translation(pl)@Matrix.Rotation(-t*2*math.pi*2,4,'Y')@Matrix.Translation(-pl)@an0
    return dict(n=54,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('rub_lav.ariete'),mar=.03)
@ripresa
def d14_riattacca():
    Z=lavanderia(C14,ariete=True); prepara14(Z)
    def anim(f): s=1-sm(fra(f,3,22)); t=1-min(1,max(0,fra(f,22,48))); y=-3.4-1.4*t-5.6*s; Z.metti('tubo_carico.dado',Matrix.Translation((2*s,y,5*s))@Z.MW['tubo_carico.dado']@Matrix.Rotation(-t*2*math.pi*2.2,4,'Y')); piega14(Z,y,5*s,2*s)
    return dict(n=54,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('tubo_carico.dado','tubo_carico'),mar=.03)
@ripresa
def d14_apri():
    Z=lavanderia(C14,ariete=True); prepara14(Z); piega14(Z,-3.4); Z.metti('tubo_carico.dado',Matrix.Translation((0,-3.4,0))@Z.MW['tubo_carico.dado'])
    def anim(f): Z.muovi('rub_lav.comando',giri=-1.5*(1-sm(fra(f,4,46))))
    return dict(n=54,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('rub_lav.comando'),mar=.03)
@ripresa
def d14_dopo():
    Z=lavanderia(C14,ariete=True); prepara14(Z); piega14(Z,-3.4); Z.metti('tubo_carico.dado',Matrix.Translation((0,-3.4,0))@Z.MW['tubo_carico.dado']); return dict(n=1,anim=lambda f:None,camp=14,lastra=64)
# ---------- perché batte ----------
@ripresa
def d14_dentro():
    sala_sez(((.4,1.2,37),(.4,.2,0),62,12,(0,0,0))); T=tinta_taglio; to=T('tg_ott',(.80,.58,.20)); m,_=mat('ottone_o',c=(.40,.27,.10),m=.7,r=.55); W=[]; bo,n=mat('bol1',c=(.95,.95,.95),r=.1); n.su('Emission Color',(.9,.95,1,1)); n.b.inputs['Emission Strength'].default_value=.25; gs,_=mat('gomma_2',c=(.03,.03,.032),r=.55); ac,_=mat('acciaio12',c=(.62,.63,.65),m=1.,r=.25); me=bpy.data.meshes.new('b14'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(bo); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); rg=np.random.default_rng(3)
    for r,(y0,am) in enumerate(((3.6,False),(-4.4,True))):
        P=Piano((0,y0,0),(1,0,0),(0,1,0),(0,0,-1)); O=[]; add=lambda Q,n='tubo14': O.append(polig(P,Q,to,0,n)); add([(-9.6,-1.3),(8.8,-1.3),(8.8,-.85),(-9.6,-.85)])
        if not am: add([(-9.6,.85),(5.55,.85),(5.55,1.3),(-9.6,1.3)]); O.append(polig(P,[(-9.6,-1.3),(8.8,-1.3),(8.8,1.3),(-9.6,1.3)],m,.8,'tubo14'))
        else: add([(-9.6,.85),(2.2,.85),(2.2,4.9),(1.75,4.9),(1.75,1.3),(-9.6,1.3)]); add([(3.8,.85),(5.55,.85),(5.55,1.3),(4.25,1.3),(4.25,4.9),(3.8,4.9)]); add([(1.75,4.9),(4.25,4.9),(4.25,5.35),(1.75,5.35)]); O.append(polig(P,[(-9.6,-1.3),(8.8,-1.3),(8.8,1.3),(4.25,1.3),(4.25,5.35),(1.75,5.35),(1.75,1.3),(-9.6,1.3)],m,.8,'tubo14'))
        add([(6.05,.85),(8.8,.85),(8.8,1.3),(6.05,1.3)]); va=polig(P,[(5.6,-.85),(6.0,-.85),(6.0,2.3),(5.6,2.3)],T('tg_val',(.42,.44,.47)),-.02,'valvola14'); F=Faccia(P,-9.6,8.8,-.9,4.9,.03); z=F.zona([np.array([(-9.6,-.84),(8.8,-.84),(8.8,.84),(-9.6,.84)])]+([np.array([(2.22,.8),(3.78,.8),(3.78,2.4),(2.22,2.4)])] if am else [])); F.mostra(F.livello(z,9)); ro=acqua_tagliata_l('acqua_rossa',1.5,(.42,.03,.02),(.93,.36,.28)); R_=Faccia(P,-9.6,5.6,-.9,1.0,.03,ro,d=-.05,nome='colpo'); pi=mo=None
        if am: pi=giro(P,[(.001,0),(.76,0),(.76,.38),(.001,.38)],3.0,2.4,0,gs,T('tg_gom',TG['gom']),'pistone14',40); mo=Molla([P(3.0,2.85+2.0*k/8,.45) for k in range(9)],r=.052,filo=.012,passo=.036,nome='molla14',m=ac); mo.punta(1.); mo.o['nome']='molla14'
        B=[]
        for i in range(34): q=bpy.data.objects.new('bol14',me); q['nome']='acqua'; bpy.context.scene.collection.objects.link(q); B.append((q,rg.uniform(0,1),rg.uniform(-.7,.7),rg.uniform(.007,.014)))
        W.append((P,am,va,va.matrix_world.copy(),F,z,R_,R_.zona([np.array([(-9.6,-.84),(5.58,-.84),(5.58,.84),(-9.6,.84)])]),pi,pi.matrix_world.copy() if pi else None,mo,B,O,[o.matrix_world.copy() for o in O]))
    def corsa(f): T_=22; return min(f,T_)*.62+(0 if f<T_ else 0)
    def anim(f):
        for P,am,va,Mv,F,z,R_,zr,pi,Mp,mo,B,O,Mo in W:
            c=sm(fra(f,21,23)); t=f-23; va.matrix_world=Matrix.Translation(P.asse(P.v)*(.165*(1-c)))@Mv; k=.18 if am else 1.; a=0 if t<0 else math.exp(-t*.05)*k; s=a*math.sin(t*1.7); S_=Matrix.Translation(P.asse(P.v)*(.022*s)+P.asse(P.u)*(.012*a*math.cos(t*1.3)*(t>=0)))
            for o,m0 in zip(O,Mo): o.matrix_world=S_@m0
            for q,x0,v0,r in B: u=-9.4+((x0*18+corsa(f))%18); q.location=P(u,v0,-.08); q.scale=(r,r,r); 
            if t<0: R_.mostra(R_.livello(zr,-9))
            else:
                L=15.2; w=(t*1.15)%(2*L); w=w if w<L else 2*L-w; u=R_.u0+(np.arange(R_.w)+.5)*R_.r; x=5.58-w if not am else 5.58-min(w,2.2)*math.exp(-t*.06); M=(u>x).astype(np.float32); M=np.convolve(np.pad(M,7,mode='edge'),np.ones(15)/15,'valid')[:R_.w]; R_.mostra((zr/255.*M[None,:]*min(1,a*1.25+(.0 if am else .12))).astype(np.float32))
            if am: h=.95*(1-math.exp(-max(0,t)*.5))*(.35+.65*math.exp(-max(0,t)*.045)*abs(math.cos(t*.22))) if t>0 else 0; pi.matrix_world=Matrix.Translation(P.asse(P.v)*(h*K))@Mp; b0=P(3.0,4.9,.45); mo.o.matrix_world=Matrix.Translation(b0)@Matrix.Diagonal((1,1,(2.05-h)/2.05,1))@Matrix.Translation(-b0); z2=F.zona([np.array([(-9.6,-.84),(8.8,-.84),(8.8,.84),(-9.6,.84)]),np.array([(2.22,.8),(3.78,.8),(3.78,2.4+h),(2.22,2.4+h)])]); F.mostra(F.livello(z2,9))
    return dict(n=80,anim=anim,camp=8,lastra=40,mobili=[o for w in W for o in [w[2],w[4].o,w[6].o]+[q for q,*_ in w[11]]+w[12]+([w[8],w[10].o] if w[1] else [])],mar=.02)
