


exec(compile(open('/home/claude/corso/lezioni/M05/valvola_vera.py').read(),'valvola_vera.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals()) if 'Mano' not in globals() else None
PT5=-5.35
def opaco5():
    for m in bpy.data.materials:
        if m.name.startswith('rovere_d') and m.use_nodes:
            b=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'); [m.node_tree.links.remove(l) for l in list(b.inputs['Roughness'].links)]; b.inputs['Roughness'].default_value=.68; b.inputs['Coat Weight'].default_value=0.; b.inputs['Specular IOR Level'].default_value=.22
def tavolo5(cam,**k): tavolo_vero(cam,tazza=False,**k); opaco5()
def passo5(f,a,b,r=.14):
    u=fra1(f,a,b); v=1/(1-r); return v*u*u/(2*r) if u<r else 1-v*(1-u)**2/(2*r) if u>1-r else v*(u-r/2)
def rz5(g,p=(0,0,0)): c=Vector(v3(*p)); return Matrix.Translation(c)@Matrix.Rotation(-g,4,'Y')@Matrix.Translation(-c)
def rx5(g,p=(0,0,0)): c=Vector(v3(*p)); return Matrix.Translation(c)@Matrix.Rotation(g,4,'X')@Matrix.Translation(-c)
def tra5(x=0.,y=0.,z=0.): return Matrix.Translation(v3(x,y,z))
def tutti5(*O): return [q for o in O for q in (o,*o.children)]
def mette5(o,M): o.matrix_world=M
LB5=31.; PRESA5=.50
def posa_t5():
    g=0.
    for _ in range(40): h=1.95*math.cos(g)-.05*math.sin(g); g+=(5.2-(h+(PX5+LB5)*math.sin(g)+PY5*math.cos(g)))/(PX5+LB5)
    return tra5(0,1.95*math.cos(g)-.05*math.sin(g)+.004,0)@rz5(g),g
def via5(P,*k):
    for q in k: [bpy.data.objects.remove(x) for x in [*P[q].children,P.pop(q)]]
# ---------------------------------------------------------------- sul tavolo: la palla
def palla5(nuova):
    tavolo5(eval(_evm('CAM5T','((9.8,44,56),(10.6,3.2,-2.4),44.5,14,(18,4,-1))'))); D=mats5(); P=pezzi5v(D,LB5,punta=PT5,film=True,presa=PRESA5); via5(P,'parete','rondella','dado','dado_tubo','gomma_tubo','tubo','acqua'); pa=P['palla']; T0,g=posa_t5(); G=tra5(-9.6,0,1.)@Matrix.Rotation(math.radians(4),4,'Z')@T0; [mette5(o,G) for o in P.values()]
    ax=(G.to_3x3()@Vector((1,0,0))).normalized(); cx=PX5+LB5; c=G@Vector(v3(cx,PY5,0)); L=PRESA5; giri=L/.125; Rx=lambda g_: rx5(g_,(cx,PY5,0))
    if nuova: m,n=mat('rame_nuovo5',c=(.78,.40,.24),m=1.,r=.19); pa.data.materials.clear(); pa.data.materials.append(m)
    else:
        bl_=(G.to_3x3().inverted()@Vector((.10,-.80,-.59))).normalized(); bu=cil('buco5',[(.001,0),(.20,0),(.20,.03),(.001,.03)],mat('buio5',c=(.012,.008,.006),r=.9)[0],24); bu.data.transform(Matrix.Translation(Vector(v3(cx,PY5,0))+bl_*((5.2-.012)*K))@bl_.to_track_quat('Z','Y').to_matrix().to_4x4()); bu['nome']='palla_gall9'; bu.parent=pa
        ot=[goccia_mesh('goccia5') for _ in range(7)]; [o.__setitem__('nome','acqua') for o in ot]; pz=cil('pozza5',[(.001,0),(.86,0),(1.0,.03),(.93,.10),(.6,.14),(.001,.15)],mat_pozza5(),48); pz['nome']='acqua'; hb=Vector(v3(cx,PY5,0))+bl_*(5.2*K)
    H=Mano('left',k=K); s_=11.5; pr=G@Vector(v3(PX5+s_,PY5,0)); H.piega_braccio=(-.45,-1.,.30); H.presa(pr,ax,(-.10,-.18,1.),R8,u0=.2)
    H2=Mano('right',k=K); H2.piega_braccio=tuple(v3(.62,-.55,.60)); O2=H2.O
    def tiene(M,via,stretta=1.): [setattr(o,'hide_render',via>19.5) for o in O2]; via>19.5 or H2.presa(M@Vector(v3(cx,PY5,0)),v3(-.50,.86,-.06),v3(.82,.24,.50),5.25,stretta,via)
    a,b=(8,74) if not nuova else (43,109); FC=[122,127,132,137,142,147,152]; pronta=Matrix.Translation(ax*(L*K))@G@Rx(2*math.pi*giri); via=Matrix.Translation(ax*(1.3*K))@pronta
    if nuova: q=(Matrix.Rotation(math.radians(16),4,'Z')@G.to_3x3().to_4x4()@Rx(1.2)).to_3x3().to_4x4(); su_=Matrix.Translation(Vector(v3(26.5,5.204,-13.5))-q@Vector(v3(cx,PY5,0)))@q
    def anim(f):
        if nuova:
            ar=sm(fra(f,15,33)); av=sm(fra(f,33,40)); M=verso5(su_,via,ar,2.6) if ar<1 else Matrix.Translation(ax*(1.3*(1-av)*K))@pronta if av<1 else Matrix.Translation(ax*(L*(1-passo5(f,a,b))*K))@G@Rx(2*math.pi*giri*(1-passo5(f,a,b)))
            tiene(M,20*(1-sm(fra(f,3,13))+sm(fra(f,42,52))),sm(fra(f,11,15))*(1-sm(fra(f,40,43))))
        else:
            u=passo5(f,a,b); w=sm(fra(f,83,99)); sc=math.sin((f-108)*.85)*sm(fra(f,108,112))*(1-sm(fra(f,150,158)))
            M=Matrix.Translation(ax*((L*u+(1.3*min(1.,w*3) if u>=1. else 0.))*K)+Vector(v3(1.0*w,6.6*w,.6*w))+Vector(v3(.12*sc,1.0*sc,.2*sc)))@G@Rx(2*math.pi*giri*u); tiene(M,20*(1-sm(fra(f,69,80))),sm(fra(f,78,82)))
        pa.matrix_world=M
        if not nuova:
            h=M@hb; n=0
            for o,t0 in zip(ot,FC): t=(f-t0)/24.; yy=h.z/K-490*t*t; o.hide_render=not(0<=t and yy>.15); o.location=(h.x,h.y,yy*K); o.scale=(.17*K,.17*K,.24*K); n+=1 if t>0 and yy<=.15 else 0
            q=n/len(FC); pz.hide_render=n==0; pz.matrix_world=Matrix.Translation((h.x,h.y,.012*K))@Matrix.Diagonal((.45+1.5*q**.5,.38+1.25*q**.5,1,1))
    return dict(n=115 if nuova else 164,anim=anim,camp=10,lastra=60,mobili=tutti5(pa)+O2+([] if nuova else [pz]+ot),fuori_no=('palla_gall9','mano'),mar=.03)
@ripresa
def m05_smonta(): return palla5(False)
@ripresa
def m05_palla2(): return palla5(True)
# ---------------------------------------------------------------- la mano: un dito che preme, due dita che prendono una cosa piccola
class Dita5:
    def __init__(s,lato): s.H=Mano(lato,k=K); s.S=s.H.S; s.O=s.H.O; s._p={}
    def polpastrello(s,R,d):
        S=s.S; j=lambda x: S.nomi.index(d+x); M=S.posa(R); a,b=M[j('-phalanx-distal')][:3,3]*100,M[j('-tip')][:3,3]*100; t=(b-a)/np.linalg.norm(b-a); k=d+'-phalanx-distal'; v=S.posa({**R,k:R.get(k,np.eye(4))@rot4('x',-12)})[j('-tip')][:3,3]*100-b; v-=t*(v@t); v/=np.linalg.norm(v); return b-t*.45+v*(.88 if d=='thumb' else .66),t,v
    def metti(s,R,c,n,t,cw,nw,tw,braccio=None):
        def base(n,t): n=np.array(n,float); n/=np.linalg.norm(n); t=np.array(t,float); t=t-n*(t@n); t/=np.linalg.norm(t); return np.c_[n,t,np.cross(n,t)]
        Q=base(nw,tw)@base(n,t).T; T=np.eye(4); T[:3,:3]=Q*K; T[:3,3]=np.array(cw,float)-Q@np.array(c)*K; s.H.piega_braccio=braccio; s.H.scrivi(R,T)
    def pugno(s,g=(62,78,45),pol=(0,0,0,0,0)): R={}; [R.update({f+x:rot4('x',-a) for x,a in zip(('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal'),g)}) for f in DITA]; R.update({'thumb-metacarpal':rot4('y',pol[0])@rot4('x',-pol[1])@rot4('z',pol[4]),'thumb-phalanx-proximal':rot4('x',-pol[2]),'thumb-phalanx-distal':rot4('x',-pol[3])}); return R
    def preme(s,p,verso,dito,braccio,via=(0,0,0),chiuso=(62,78,45),pol=(0,0,0,8,0)):
        R=s.pugno(chiuso,pol); c,t,v=s.polpastrello(R,'thumb'); w=Vector(verso).normalized(); s.metti(R,c,v,t,Vector(p)+v3(*via),w,dito,braccio)
    def due(s,g):
        R=s.pugno((78,82,48),g[:5]); R.update({f+x:rot4('x',-a) for f,q in (('index-finger',g[5:8]),('middle-finger',g[8:11])) for x,a in zip(('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal'),q)}); (a,ta,va),(b,tb,vb),(m,tm,vm)=[s.polpastrello(R,d) for d in ('thumb','index-finger','middle-finger')]; e=b*.6+m*.4; L=np.linalg.norm(e-a); u=(e-a)/L; t=ta+tb+tm; t-=u*(t@u); return R,(a+e)/2,u,t/np.linalg.norm(t),L,(va@u,vb@u,vm@u,(m-b)@u,ta@tb)
    def pizzico(s,r,da=None):
        if round(r,2) in s._p: return s._p[round(r,2)]
        rg=np.random.default_rng(5); lo=np.array([-40,-25,-10,-10,-40,20,8,2,20,8,2.]); hi=np.array([45,60,50,55,40,85,75,45,85,75,45.]); g=np.array([5.,15,15,15,0,52,38,18,54,40,18]) if da is None else da.copy(); g_=g.copy()
        def costo(g): _,_,_,_,L,(a,b,m,k,q)=s.due(g); return 6*(L-2*r)**2+3*(1-a)+2*(1+b)+1*(1+m)+.5*max(0,abs(k)-.1)+.18*(1-abs(q))+.0002*((g-np.clip(g,lo+5,hi-5))**2).sum()+.00006*(g[7]**2+g[3]**2)+(0 if da is None else .0008*((g-g_)**2).sum())
        c0=costo(g); q=22. if da is None else 6.
        for i in range(1500 if da is None else 700):
            h=np.clip(g+rg.normal(0,q,11)*(rg.random(11)<.45),lo,hi); c1=costo(h)
            if c1<c0: g,c0=h,c1
            if i%250==249: q*=.55
        s._p[round(r,2)]=g; print('pizzico',round(r,2),'costo',round(c0,3),'distanza',round(float(s.due(g)[4]),2)); return g
    def prende(s,p,asse,dito,r,braccio,via=(0,0,0),apre=0.):
        g=s.pizzico(r); g=g*(1-apre)+s.pizzico(r+.55,g)*apre if apre>0 else g; R,c,u,t=s.due(g)[:4]; s.metti(R,c,u,t,Vector(p)+v3(*via),asse,Vector(dito).normalized(),braccio)
# ---------------------------------------------------------------- pezzi tagliati a metà, con la faccia del taglio opaca
def tinte5(D):
    m=lambda n,c,me,r: mat(n,c=c,m=me,r=r)[0]; return dict(ot=m('ott_tg5v',(.80,.62,.30),.35,.55),ot2=m('ott_tg5w',(.90,.76,.46),.30,.55),ac=m('acc_tg5v',(.66,.67,.69),.3,.6),go=m('gom_tg5v',(.075,.075,.080),0.,.8),gv=m('gom_tg5w',(.19,.13,.09),0.,.85),ni=m('nic_tg5v',(.70,.69,.66),.3,.6),pl=D['vt'],aq=m('acq_tg5v',(.30,.55,.60),0.,.2))
def taglia5(o,*T):
    L=tutti5(o)
    for i,q in enumerate(L):
        m0=q.data.materials[0]; mt=T[min(i,len(T)-1)]; scava_m(q,[bl('t',-80,80,-60,60,0.,60,mt,0)]); me=q.data; me.materials.clear(); me.materials.append(m0); me.materials.append(mt)
        for p in me.polygons: p.material_index=1 if p.normal.y<-.999 and abs(p.center.y)<2e-4 else 0
    return o
def gomma_vecchia5():
    m=bpy.data.materials.get('gom5v2')
    if m: return m
    m,n=mat('gom5v2',c=(.115,.082,.058),r=.82); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':14.,'Detail':8.,'Roughness':.65}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.35; e[0].color=(.055,.040,.030,1); e[1].position=.68; e[1].color=(.20,.15,.105,1); n.su('Base Color',q.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.02}); n.su('Normal',b.outputs[0]); return m
def disco5(vecchio,nome=None):
    P=[(0,SE5),(.27,SE5+.01),(.35,SE5+.17),(.43,SE5+.28),(.52,SE5+.31),(.60,SE5+.26),(.69,SE5+.07),(.88,SE5+.03),(.995,SE5+.13),(.995,SE5+.60),(0,SE5+.60)] if vecchio else [(0,SE5-.004),(.93,SE5-.004),(.995,SE5+.06),(.995,SE5+.54),(.93,SE5+.60),(0,SE5+.60)]
    return cor5(torn_s(nome or 'guarn9',P,gomma_vecchia5() if vecchio else bpy.data.materials.get('gomma_v9') or mat('gomma_v9',c=(.035,.033,.032),r=.55)[0],n=96))
class Rivolo5:
    def __init__(s,L,r,m,nome='perdita',n=16,q=70):
        P=np.array(L,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u=np.linspace(0,d[-1],q); from scipy.interpolate import PchipInterpolator as I_; s.C=np.c_[[I_(d,P[:,i])(u) for i in range(3)]].T; s.u=u; s.r=r; s.n=n; s.q=q; g=np.gradient(s.C,axis=0); g/=np.linalg.norm(g,axis=1)[:,None]; a=np.cross(g,[0,0,1.]); a/=np.linalg.norm(a,axis=1)[:,None]+1e-9; s.a,s.b=a,np.cross(a,g)
        s.o=oggetto(nome,[(0,0,0)]*(q*n),[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(q-1) for k in range(n)]+[tuple(range(n))[::-1],tuple(range((q-1)*n,q*n))],m); s.o['nome']=nome
    def posa(s,f,k=1.,da=0.,a=1.):
        s.o.hide_render=k<=.03 or a-da<.01
        if s.o.hide_render: return
        ui=np.clip(s.u/s.u[-1],da,a)*s.u[-1]; C_,a_,b_=[np.stack([np.interp(ui,s.u,Y[:,i]) for i in range(3)],-1) for Y in (s.C,s.a,s.b)]
        r=s.r*k**.5*(1+.20*np.sin(s.u*4.2-f*1.15)+.11*np.sin(s.u*9.-f*2.3+1))*np.clip((s.u+.05)/.25,.35,1); th=np.arange(s.n)*2*np.pi/s.n; X=C_[:,None]+(r[:,None]*np.cos(th))[...,None]*a_[:,None]+(r[:,None]*np.sin(th))[...,None]*b_[:,None]; X=X.reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[X[:,0],-X[:,2],X[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
class Mezza5:
    def __init__(s,np_,m,mt,nome='acqua',n=40):
        s.n,s.q=n,np_; F=[(i*np_+j,i*np_+(j+1)%np_,(i+1)*np_+(j+1)%np_,(i+1)*np_+j) for i in range(n) for j in range(np_)]+[tuple(range(np_))[::-1],tuple(n*np_+j for j in range(np_))]; s.o=oggetto(nome,[(0,0,0)]*((n+1)*np_),F,m,False); s.o['nome']=nome; s.o.data.materials.append(mt)
        for p in s.o.data.polygons[-2:]: p.material_index=1
    def posa(s,P,dx=0.): A=np.linspace(math.pi/2,3*math.pi/2,s.n+1); Q=np.array(P,float); X=np.stack([np.repeat((Q[:,1]+dx)[None],s.n+1,0),Q[:,0]*np.sin(A)[:,None],Q[:,0]*np.cos(A)[:,None]-.004],-1).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[X[:,0],-X[:,2],X[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
@ripresa
def m05_guarn():
    luce_tagliato(); cam_cm(*eval(_evm('CAM5G','((0,4.6,58),(0,-.55,-.4),106,16,(0,-.5,0))'))); D=mats5(); C=tinte5(D); bl('sfondo5',-60,60,-40,40,-16,-15,m_spac('sf5',(.30,.31,.32),(.34,.35,.36),.9,.5,.1,.01),0); M=[]
    for X,vecchio in ((-8.3,True),(1.3,False)):
        P=pezzi5v(D,12.,film=True,punta=-.95); via5(P,'palla','copiglia','disco','dado_tubo','gomma_tubo','tubo','acqua','parete','guarnizione','rondella','dado'); P['disco']=disco5(vecchio,'guarn9' if vecchio else 'guarn9n'); scava_m(P['braccio'],[bl('t',7.9,60,-20,20,-20,20,D['ac'],0)]);
        for k_,c in dict(corpo='ot',pistone='ac',disco='gv' if vecchio else 'go',braccio='ac',perno='ac').items(): (taglia5(P[k_],C[c]) if not os.environ.get('INTERA5') else None); mette5(P[k_],tra5(X,0,0))
        aq=Mezza5(9 if not vecchio else 20,D['aq'],C['aq']); aq.posa([(0,-.95),(.67,-.95),(.67,2.13),(.393,2.41),(.393,SE5-.06),(.46,SE5-.004),(.44,SE5-.004),(.40,SE5-.004),(0,SE5-.004)] if not vecchio else [(0,-.95),(.67,-.95),(.67,2.13),(.393,2.41),(.393,SE5-.06),(.46,SE5+.006),(.52,SE5+.006),(.575,SE5-.05),(.63,SE5-.055),(.70,SE5-.03),(.71,SE5+.03),(.685,SE5+.065),(.60,SE5+.25),(.52,SE5+.30),(.44,SE5+.275),(.36,SE5+.17),(.28,SE5+.0),(.2,SE5-.004),(.1,SE5-.004),(0,SE5-.004)],X)
        if vecchio: M=[Rivolo5([(X+2.99,-.60,-.09),(X+2.96,-.78,-.09),(X+2.93,-1.15,-.10),(X+2.97,-1.60,-.11),(X+3.04,-2.20,-.12),(X+3.06,-4.2,-.12),(X+3.06,-9.5,-.12)],.13,D['ge'])]
    def anim(f): [r.posa(f+7*i,1.) for i,r in enumerate(M)]
    return dict(n=52,anim=anim,camp=8,lastra=52,mobili=[r.o for r in M],mar=.03)
def spinge5(a): t=-a; return .06*(1-math.cos(t))-PY5*math.sin(t)
LD5,BD5=17.5,-17.
@ripresa
def m05_dentro():
    luce_tagliato(); cam_cm(*eval(_evm('CAM5N','((-5.4,5.4,17.2),(8.2,-2.7,1.2),29,18,(4,-.5,0))'))); D=mats5(); C=tinte5(D); P=pezzi5v(D,LD5,film=True,presa=PRESA5,na=60); via5(P,'copiglia','disco','parete','acqua'); P['disco']=disco5(False); scava_m(P['perno'],[bl('t',0,12,-6,6,1.24,9,D['ac'],0)]); piega5(tutti5(P['braccio'],P['palla']),1.2,2.4,BD5)
    P['parete']=scava_m(fissa5(bl('serbatoio9',-1.15,-.25,-140,22,-19,3,D['ve'],.0)),[cor5(torn_s('t',[(0,-4),(1.12,-4),(1.12,2),(0,2)],D['ve']))]); bl('serbatoio9',-1.15,240,-140,22,-19.9,-19,D['ve'],0); bl('sfondo5',-90,-1.2,-60,60,-20.5,-20,m_spac('sf5',(.30,.31,.32),(.34,.35,.36),.9,.5,.1,.01),0)
    for k_,c in dict(parete=('pl',),corpo=('ot',),guarnizione=('go',),rondella=('ac',),dado=('ot2',),dado_tubo=('ni',),gomma_tubo=('go',),tubo=('ot','ni','go','ac'),pistone=('ac',),disco=('go',)).items(): taglia5(P[k_],*[C[x] for x in c])

    bpy.context.view_layer.update(); [bpy.data.objects.remove(q) for q in list(P['palla'].children) if max((q.matrix_world@v.co).y for v in q.data.vertices)<1e-5]
    taglia5(P['palla'],mat('rame_t5',c=(.60,.30,.17),r=.55)[0],C['ot'],C['ac'])
    h=XT5; aq=Mezza5(9,D['aq'],C['aq']); aq.posa([(0,h-2.20),(.355,h-2.20),(.355,h-.10),(.45,h-.10),(.45,h),(.67,h),(.67,2.13),(.393,2.41),(.393,SE5)][:0] or [(0,h-2.2),(.355,h-2.2),(.355,h-.1),(.67,h-.1),(.67,2.13),(.393,2.41),(.393,2.6),(.393,SE5-.03),(0,SE5-.03)]); A_=lungo5('acqua',[(h-2.20,0.)]+[(h-2.59-5.*math.sin(q),-5.*(1-math.cos(q))) for q in np.linspace(0,.40,9)],.47,0,D['aq'],36); taglia5(A_,C['aq']); ca=Mezza5(9,D['aq'],C['aq'])
    pc=(PX5,PY5,0); a0=-.40; cp=Vector((PX5+LD5,PY5)); w=scatola('vasca5',(0,0,0),(240.*K,19.*K,1.),D['aq'],0); w['nome']='acqua'; g1,p1=getto5(D,3.05,-.62,.40); bpy.context.view_layer.update(); B=np.array([(P['palla'].matrix_world@v.co)[:] for v in P['palla'].data.vertices]); cb=((B[:,0].min()+B[:,0].max())/2/K,(B[:,2].min()+B[:,2].max())/2/K)
    def anim(f):
        u=sm(fra1(f,10,60)); a=a0*(1-u); d=spinge5(a); k=min(1.,d/.45); mette5(P['pistone'],tra5(d)); mette5(P['disco'],tra5(d)); [mette5(P[q],rz5(a,pc)) for q in ('braccio','palla')]; y=PY5+(cb[0]-PX5)*math.sin(a)+(cb[1]-PY5)*math.cos(a)+.9; w.matrix_world=tra5(120-.25,(y-140)/2,-9.5)@Matrix.Diagonal((1,1,(y+140)*K,1)); p1(f*.6,-1.0,y,k)
        xd=SE5+max(d,.012); ro=.60+(1.205-.60)*min(1.,d/.22); ca.posa([(0,SE5-.03),(.393,SE5-.03),(.46,SE5+.004),(.52,SE5+.004),(.575,SE5-.05),(min(ro,.665),2.47 if ro>.66 else SE5-.05),(ro,2.47 if ro>.66 else SE5-.04),(ro,xd),(0,xd)])
    return dict(n=78,anim=anim,camp=10,lastra=56,mobili=[P['pistone'],P['disco'],*tutti5(P['braccio'],P['palla']),w,g1,ca.o],mar=.03)
# ---------------------------------------------------------------- sul tavolo: quanto è larga la vite
@ripresa
def m05_misura():
    tavolo5(eval(_evm('CAM5I','((3.2,23.5,18.6),(4.3,1.7,1.15),48,13,(2.5,2,0))'))); D=mats5(); P=pezzi5v(D,LB5,punta=PT5,film=True); via5(P,'parete','rondella','dado','dado_tubo','gomma_tubo','tubo','acqua'); T0,g=posa_t5(); G=Matrix.Rotation(math.pi,4,'Z')@T0; G=tra5(-1.2,0,0)@G; [mette5(o,G) for o in P.values()]
    C_=Calibro_b('metro5'); q=G@Vector(v3(PT5+1.7,0,0)); ax=(G.to_3x3()@Vector((-1,0,0))).normalized(); st={}
    R3=Matrix((ax,ax.cross(Vector((0,0,1))).normalized()*-1,Vector((0,0,1)))).transposed(); up=R3.col[0].cross(R3.col[1]).normalized(); B=Matrix((ax,-up,up.cross(ax))).transposed().to_4x4()
    def anim(f):
        t=sm(fra(f,22,42)); d=3.3-(3.3-2*R12)*t; e=1-sm(fra(f,2,18)); C_.apri(d); s=f'{d*10:.1f}'.replace('.',',') if t<1 else '21,0'
        if st.get('s')!=s: st['s']=s; C_.testo(s)
        C_.E.matrix_world=Matrix.Translation(q+ax*((3.35-1.5+9*e)*K)+Vector((0,0,(3.0*e)*K)))@B@Matrix.Translation((0,0,d/2*K))
    return dict(n=62,anim=anim,camp=10,lastra=60,mobili=lambda f: C_.oggetti+([C_.C] if C_.C else []),fuori_no=('metro5',),mar=.03)
# ---------------------------------------------------------------- da vicino: il disco di gomma
def asse5(p,dx,x0,gira=0.): return Matrix.Translation(v3(*p))@Vector((1,0,0)).rotation_difference(Vector(v3(*dx)).normalized()).to_matrix().to_4x4()@Matrix.Rotation(math.radians(gira),4,'X')@tra5(-x0)
class Ammacca5:
    def __init__(s,o,ang,q): s.o=o; n=len(o.data.vertices); V=np.empty(n*3); o.data.vertices.foreach_get('co',V); s.V=V.reshape(-1,3); y,z=s.V[:,1]/K,s.V[:,2]/K; r=np.hypot(y,z); d=np.arctan2(np.sin(np.arctan2(z,y)-ang),np.cos(np.arctan2(z,y)-ang)); s.w=np.exp(-(d/.36)**4)*np.clip((r-.30)/.65,0,1)**1.6*q; s.u=np.c_[0*r,-y/np.maximum(r,1e-6),-z/np.maximum(r,1e-6)]
    def posa(s,k): s.o.data.vertices.foreach_set('co',(s.V+s.u*(s.w*k*K)[:,None]).astype(np.float32).ravel()); s.o.data.update()
@ripresa
def m05_disco():
    tavolo5(eval(_evm('CAM5C','((-5.6,8.6,13.2),(-.9,.9,.1),56,16,(-.6,1,.4))'))); D=mats5(); dx=Vector((.50,0,-.866)); c=Vector((.4,1.19,-.3)); P=pezzi5v(D,LB5,film=True); via5(P,*[k for k in P if k!='pistone']); M0=asse5(tuple(c),tuple(dx),SE5); mette5(P['pistone'],M0); ve,nu=disco5(True),disco5(False,'guarn9n')
    A_,u=attrezzo('cacciavite_taglio'); OC=A_.oggetti('a.cacciavite_taglio'); _freddo5(OC); su=Vector((0,1,0)); r_=(su*.80+su.cross(dx)*(-.60)).normalized(); tg=dx.cross(r_).normalized(); I3=M0.to_3x3().inverted(); q=I3@Vector(v3(*r_)); am=Ammacca5(ve,math.atan2(q.z,q.y),.13); de=.10
    G=asse5((-3.3,.02+.62,1.0),(0,-1,0),SE5,20); N0=asse5((6.5,7.5,9.),tuple(dx),SE5); N1=asse5(tuple(c-dx*2.0),tuple(dx),SE5); T=Dita5('right')
    def anim(f):
        v=1-sm(fra(f,2,10))+sm(fra(f,28,38)); en=sm(fra(f,10,16)); l=sm(fra(f,17,27)); a=math.radians(mix(40,82,l)); dd=(-dx*math.cos(a)+r_*math.sin(a)).normalized(); zz=(r_-dd*r_.dot(dd)).normalized(); xx=dd.cross(zz); fu=c+r_*(1.0-de*.55)-dx*.02; p=fu-dd*(.52*en-.05*(1-en))
        u.matrix_basis=W0@Matrix.Translation(p+dd*(9*v)+Vector((1.5*v,3*v,2*v)))@Matrix((xx,dd,zz)).transposed().to_4x4(); [setattr(o,'hide_render',f>39) for o in OC]
        o_=sm(fra(f,18,29)); g=sm(fra(f,29,43)); am.posa(en*(1-sm(fra(f,20,26)))); M=Matrix.Translation(v3(*(-dx*1.25*o_)))@M0@Matrix.Translation(v3(SE5,0,0))@Matrix.Rotation(math.radians(20*math.sin(math.pi*min(1.,o_))),4,Vector(I3@Vector(v3(*tg))))@Matrix.Translation(-v3(SE5,0,0)); ve.matrix_world=verso5(M,G,g,1.2) if g>0 else M
        a_=sm(fra(f,48,60)); b=sm(fra(f,63,74)); nu.matrix_world=verso5(N0,N1,a_,1.0) if b<=0 else Matrix.Translation(v3(*(-dx*2.0*(1-b))))@M0; nu.hide_render=f<47
        po=sm(fra(f,52,62))*(1-sm(fra(f,76,84))); n_=nu.matrix_world@v3(SE5-.004,0,0); T.preme(n_,Vector(v3(*dx)),v3(-.80,-.40,-.46),v3(1.,.35,.40),via=(13*(1-po),5*(1-po),6*(1-po))); [setattr(o,'hide_render',po<=.01) for o in T.O]
    return dict(n=88,anim=anim,camp=10,lastra=60,mobili=[ve,nu]+OC+T.O,fuori_no=('guarn9','guarn9n','mano'),mar=.03)
# ---------------------------------------------------------------- sul serbatoio: il flessibile
XV5=-53.6+.25
class Capo5:
    def __init__(s,D,copia=None):
        if copia is None: P=pezzi5v(D,LB5,punta=0.,film=True,filo_tubo=.55); s.da,s.go,s.co,s.bu=P['dado_tubo'],P['gomma_tubo'],P['tubo'],P['tubo'].children[0]; s.bu.parent=None; [bpy.data.objects.remove(q) for q in list(s.co.children)]; P.pop('dado_tubo'),P.pop('gomma_tubo'),P.pop('tubo'); via5(P,*list(P))
        else: s.da,s.go,s.co,s.bu=[(lambda q: (bpy.context.scene.collection.objects.link(q),q)[1])(q.copy()) for q in (copia.da,copia.go,copia.co,copia.bu)]
        s.O=[s.da,s.go,s.co,s.bu]
    def posa(s,M,giri=0.): s.da.matrix_world=M@Matrix.Rotation(2*math.pi*giri,4,'X'); [mette5(q,M) for q in (s.go,s.co,s.bu)]
def verso_x5(p,d): return Matrix.Translation(v3(*p))@Vector((1,0,0)).rotation_difference(Vector(v3(*d)).normalized()).to_matrix().to_4x4()
class Corda5:
    def __init__(s,e,te,L): u=np.linspace(0,1,64); s.e,s.te,s.L=np.array(e,float),np.array(te,float),L; s.B=np.stack([math.comb(5,k)*u**k*(1-u)**(5-k) for k in range(6)],1); s.v=None
    def curva(s,v,p,t): return s.B@np.array([s.e,s.e+s.te*abs(v[0]),v[1:4],v[4:7],p-t*abs(v[7]),p])
    def costo(s,v,p,t): X=s.curva(v,p,t); d=np.diff(X,axis=0); l=np.linalg.norm(d,axis=1)+1e-9; k=np.diff(d/l[:,None],axis=0); m=(l[1:]+l[:-1])/2; q=(k**2).sum(1)/m; return q.sum()+.6*(q/m).max()+.2*(X[1:,1]*l).sum()/s.L+30*(l.sum()-s.L)**2+.02*(d[:,2].clip(None,0)**2).sum()
    def passo(s,p,t): from scipy.optimize import minimize; p,t=np.array(p,float),np.array(t,float); v=s.v if s.v is not None else np.r_[6.,s.e*.62+p*.38+[0,1.2,0],s.e*.38+p*.62+[0,-1.2,0],6.]; s.v=minimize(s.costo,v,args=(p,t),method='BFGS',options=dict(maxiter=120,gtol=1e-3)).x; return s.curva(s.v,p,t)
@ripresa
def m05_stacca():
    S=Serb5(eval(_evm('CAM5F','((-102,112.5,124.5),(-70.5,89.4,40),56,11,(-62,93,42))')),coperchio=False,chiuso=True); [bpy.data.objects.remove(o) for o in S.v.C+S.v.B+[S.v.dado]+S.fl.O]; D=S.D; S.livello(64.); S.w['nome']='acqua'; [setattr(o,'hide_render',True) for o in (S.g1,S.g2)]
    P=pezzi5v(D,LB5,w=1.4,punta=PT5,film=True); via5(P,'parete','dado_tubo','gomma_tubo','tubo','acqua'); O_=tra5(XV5,YV5,40); [mette5(o,O_) for o in P.values()]; a=-.36; [mette5(P[k],O_@rz5(a,(PX5,PY5,0))) for k in ('braccio','palla')]; [mette5(P[k],O_@tra5(spinge5(a))) for k in ('pistone','disco')]
    c0=Capo5(D); c1=Capo5(D,c0); tp=Vector((XV5+PT5,YV5,40)); y=YV5; XR=-88.; c1.posa(verso_x5((XR+1.2-.02,y+7,40),(-1,0,0))); tu=flessibile_t([(0,0,0),(1,0,0),(2,0,0)],.71,'flessibile5',q=150)
    A_,u=attrezzo('chiave_rullino'); LF=.55; NG=LF/.1814
    e0=Vector((-86.7,y+7,40)); d1=Vector((-.12,-.36,.925)).normalized(); q1=Vector((-70.8,80.0,46.))
    def capo(f): ind=min(LF+.012,(116/360+(NG+.06-116/360)*passo5(f,50,98))*.1814) if f>50 else min(LF,corse(f,17,2,58.,C=13.)[0]/360*.1814); s=sm(fra(f,98,117)); p=(tp+Vector((-ind,0,0))).lerp(q1,s)+Vector((1.4,-.8,1.))*math.sin(math.pi*s); return p,Vector((1,0,0)).lerp(d1,s).normalized()
    p,d=capo(0); cd=Corda5(e0-Vector((.6,0,0)),(1,0,0),28.8); FO={0:cd.passo(p-d*2.1,d)}
    for q_ in list(range(4,98,8))+list(range(98,118)): p,d=capo(q_); FO[q_]=cd.passo(p-d*2.1,d)
    KF=np.array(sorted(FO)); FO=np.array([FO[q_] for q_ in KF])
    def forma(f): i=int(np.clip(np.searchsorted(KF,f,side='right')-1,0,len(KF)-2)); w=min(1.,max(0.,(f-KF[i])/(KF[i+1]-KF[i]))); return FO[i]*(1-w)+FO[i+1]*w
    dp=(Vector((0,-1,0))+d1*d1.y).normalized(); lab=q1+d1*.58+dp*.93; ri=Rivolo5([tuple(x) for x in (q1-d1*.9+dp*.16,q1-d1*.1+dp*.24,q1+d1*.34+dp*.66,lab,lab+Vector((.02,-.5,.06)),lab+Vector((.03,-2.,.10)),lab+Vector((.03,-8.,.12)),lab+Vector((.03,-20.,.12)))],.27,D['ge'],'acqua',16,110)
    def anim(f):
        e=1-sm(fra(f,3,16)); g,h,al=corse(f,17,2,58.,C=13.); w=sm(fra(f,44,54)); hh=passo5(f,50,98); gi=g/360+(NG+.06-116/360)*hh; ind=min(LF+.012,gi*.1814); s=sm(fra(f,98,117)); posa_chiave(u,(tp.x-.67,y,40),AX5,(-.10,-.42,.90),h-22,via=11*e+13*w,alto=1.5*al+.8*w,entra=(-5*w,2*e,6*e+8*w))
        p,d=capo(f); M=verso_x5(tuple(p),tuple(d)); c0.posa(M,-gi if s<=0 else -(NG+.06))
        tu.posa(forma(f)); ri.posa(f,1-.80*sm(fra(f,131,142)),fra1(f,140,147)**2,fra1(f,121,128)**1.6)
    return dict(n=149,anim=anim,camp=10,lastra=52,mobili=[tu.o,ri.o]+c0.O+A_.oggetti('a.chiave_rullino'),fuori_no=('dado_flex5','guarn_flex5','flessibile5'),mar=.03)
class Veloce5:
    def __init__(s,nome,a,b,m,r0=1.36,r1=1.54):
        mv,n=mat('ott_veloce5',c=(.72,.50,.22),m=1.,r=.34); bs=next(q for q in mv.node_tree.nodes if q.type=='BSDF_PRINCIPLED'); bs.inputs['Alpha'].default_value=.38; f=lambda r,m_,g: cor5(torn_s(nome,[(1.08,a+g),(r-.10,a+g),(r,a+.08),(r,b-.08),(r-.10,b-g),(1.08,b-g)],m_,n=96)); s.O=[f(r0,m,.004),f(r1,mv,0.)]
    def posa(s,M,vede): [(setattr(o,'hide_render',not vede),mette5(o,M)) for o in s.O]
@ripresa
def m05_dado2():
    S=Serb5(eval(_evm('CAM5Q','((-67,107.5,97),(-56.2,91.0,40),49,11,(-57,93,42))')),coperchio=False,chiuso=True); [bpy.data.objects.remove(o) for o in S.v.C+S.v.B+[S.v.dado]+S.fl.O]; D=S.D; S.livello(64.); S.w['nome']='acqua'; [setattr(o,'hide_render',True) for o in (S.g1,S.g2)]
    P=pezzi5v(D,LB5,w=1.4,punta=PT5,film=True); via5(P,'parete','dado_tubo','gomma_tubo','tubo','acqua'); a=-.36; y=YV5; VA=[(P[k],Matrix.Identity(4)) for k in ('corpo','guarnizione','perno','copiglia')]+[(P[k],rz5(a,(PX5,PY5,0))) for k in ('braccio','palla')]+[(P[k],tra5(spinge5(a))) for k in ('pistone','disco')]
    c0=Capo5(D); c1=Capo5(D,c0); e0=Vector((-86.7,y+7,40)); c1.posa(verso_x5((-86.82,y+7,40),(-1,0,0))); d1=Vector((-.12,-.36,.925)).normalized(); q1=Vector((-70.8,80.0,46.)); tp=Vector((XV5+PT5,y,40)); cd=Corda5(e0-Vector((.6,0,0)),(1,0,0),28.8)
    for s in (0,.25,.5,.75,1.): d=Vector((1,0,0)).lerp(d1,s).normalized(); X_=cd.passo(tp.lerp(q1,s)+Vector((1.4,-.8,1.))*math.sin(math.pi*s)-d*2.1,d)
    flessibile_t([(0,0,0),(1,0,0),(2,0,0)],.71,'flessibile5',q=150).posa(X_); c0.posa(verso_x5(tuple(q1),tuple(d1)))
    A_,u=attrezzo('chiave_rullino'); ve=Veloce5('dado_carico',-2.61,-1.83,D['ot']); tot=(5.35-1.83+.012)/.1814*360-116
    v_=np.array([8.,16.]+[24.]*8+[0.]*17+[24.]*12+[16.,8.]); v_[10:27]=(tot-v_.sum())/17; gr=np.r_[0,np.cumsum(v_)]
    H=Mano('left',k=K); H.piega_braccio=(.25,-.35,1.); F0=50.
    def anim(f):
        e=1-sm(fra(f,3,16)); g,h,al=corse(f,17,2,58.,C=13.); w=sm(fra(f,44,54)); k=max(0.,min(41.,(f-F0)/1.25)); gi=(g+float(np.interp(k,np.arange(42),gr)))/360; ind=gi*.1814; posa_chiave(u,(XV5-2.22-min(ind,.06),y,40),AX5,(-.10,-.42,.90),h-22,via=11*e+13*w,alto=1.5*al+.8*w,entra=(-5*w,2*e,6*e+8*w)); svelto=10<k<27
        z=sm(fra(f,102,114)); O_=tra5(XV5,y,40); Mn=tra5(-1.6*min(1.,z*3)-3.0*z,-24*z**1.6,6*z)@O_@tra5(-ind); mette5(P['dado'],Mn@Matrix.Rotation(-2*math.pi*gi,4,'X')); P['dado'].hide_render=svelto; ve.posa(Mn,svelto)
        z1=sm(fra(f,108,117)); z2=sm(fra(f,115,126)); mette5(P['rondella'],tra5(-3.9*z1-2.*z2,-24*z2**1.6,6*z2)@O_@Matrix.Rotation(.5*z1,4,'X'))
        kv=sm(fra(f,126,144)); Mv=tra5(6.6*kv,.25*math.sin(math.pi*kv),0)@O_; [mette5(o,Mv@M) for o,M in VA]
        ar=1-sm(fra(f,2,14)); [setattr(o,'hide_render',ar>.97) for o in H.O]
        if ar<=.97: H.presa(v3(XV5+5.0+6.6*kv,y+.25*math.sin(math.pi*kv)+20*ar,40+5*ar),(-1,0,0),(0,-1,0),1.45,1-.8*sm(fra1(ar,0.,.25)),0.,.6)
    return dict(n=151,anim=anim,camp=10,lastra=52,mobili=[q for o,_ in VA for q in tutti5(o)]+[P['dado'],P['rondella']]+ve.O+H.O+A_.oggetti('a.chiave_rullino'),fuori_no=('dado_carico','rondella5','valvola_gall9','braccio9','palla_gall9','pistone9','guarn9','guarnizione_parete','perno5','copiglia5','mano'),mar=.03)
# ---------------------------------------------------------------- sul tavolo: la valvola si smonta
IW5=W0.inverted()
def sc5(M): return W0@M@IW5
def base5(p,x,y): y=Vector(y).normalized(); x=Vector(x); x=(x-y*x.dot(y)).normalized(); return Matrix.Translation(Vector(p))@Matrix((x,y,x.cross(y))).transposed().to_4x4()
def fra5(A,B,u,su=(0,0,0)): a,q,_=A.decompose(); b,r,_=B.decompose(); q.dot(r)<0 and r.negate(); return Matrix.Translation(a.lerp(b,u)+Vector(su)*math.sin(math.pi*u))@q.slerp(r,u).to_matrix().to_4x4()
class Pinza5:
    def __init__(s): s.A,s.u=attrezzo('pinza_becchi'); s.O=s.A.oggetti('a.pinza_becchi'); bpy.context.view_layer.update(); s.L=[o.matrix_local.copy() for o in s.O]
    def posa(s,M,mezzo): s.u.matrix_basis=W0@M; g=math.asin((mezzo-.12)/6.2); C=Matrix.Translation((0,6.2,0)); [setattr(o,'matrix_local',C@Matrix.Rotation(-g if i<3 else g if i<6 else 0,4,'Z')@C.inverted()@L) for i,(o,L) in enumerate(zip(s.O,s.L))]
class Gambe5:
    def __init__(s,o): s.o=o; s.K=np.linspace(0,1,41); s.X=np.array([np.interp(.70,*np.array([(-y,x) for x,y in s.gamba(k)[::-1]]).T) for k in s.K])+.085
    def gamba(s,k):
        P=[(.085,.38),(.085,0),(.085,-.33)]
        for l,a in ((.106,19.3),(.135,48.),(.212,45.),(.227,41.4)): x,y=P[-1]; a=math.radians(a*(1-k)); P.append((x+l*math.sin(a),y-l*math.cos(a)))
        return P[::-1]
    def stretta(s,h): return float(np.interp(-h,-s.X,s.K))
    def posa(s,k):
        g=s.gamba(k); C=np.array([(PX5-x,PY5+y) for x,y in g]+[(PX5+.22*math.cos(q),PY5+.64+.22*math.sin(q)) for q in np.linspace(math.radians(247),math.radians(-67),22)]+[(PX5+x,PY5+y) for x,y in g[::-1]]); n=len(C); t=C[np.minimum(np.arange(n)+1,n-1)]-C[np.maximum(np.arange(n)-1,0)]; t/=np.linalg.norm(t,axis=1)[:,None]; f=np.arange(12)*2*np.pi/12; X=C[:,None,0]-t[:,None,1]*.08*np.cos(f); Y=C[:,None,1]+t[:,None,0]*.08*np.cos(f); Z=1.77+.08*np.sin(f)[None]+0*X; s.o.data.vertices.foreach_set('co',(np.stack([X,-Z,Y],-1)*K).reshape(-1,3).astype(np.float32).ravel()); s.o.data.update()
ESP5=(0,67,129,174)
def smonta5(nuovo=False):
    tavolo5(eval(_evm('CAM5E2','((1.0,31,36),(1.0,.6,-1.0),62,18,(1,1.5,2))'))); D=mats5(); P=pezzi5v(D,LB5,punta=PT5,film=True,presa=PRESA5); via5(P,'parete','dado_tubo','gomma_tubo','tubo','acqua','disco'); P['disco']=disco5(not nuovo,'guarn9'); ps=math.radians(32.); X0,Z0=-5.5,1.5
    gi=lambda t: Matrix.Translation((X0,1.95*math.cos(t)-.05*math.sin(t)+.004,Z0))@Matrix.Rotation(ps,4,'Y')@Matrix.Rotation(t,4,'Z'); g0=posa_t5()[1]; g1=.0730; G=gi(g0); a_=G.to_3x3()@Vector((1,0,0)); av=Vector((a_.x,0,a_.z)).normalized(); b_=(G.to_3x3()@Vector((0,0,1))).normalized(); y_=(G.to_3x3()@Vector((0,1,0))).normalized(); co_=(PX5,PY5,1.77)
    piano=lambda x,h,z,x0,gira: asse5((x,h,z),(0,1,0),x0,gira); mette5(P['dado'],piano(-4.3,.394,6.2,-1.72,12)); mette5(P['rondella'],piano(-.5,.094,6.3,-1.24,0))

    Z=Pinza5(); Cg=Gambe5(P['copiglia']); e=math.radians(15); A1=base5(G@Vector((PX5,PY5-.70,1.77-.22)),-a_,b_*math.cos(e)+y_*math.sin(e)); R2=Matrix.Translation((PX5,PY5+.64+.10,1.77))@Matrix(((0,.42,0),(0,.91,0),(1,0,0))).to_4x4(); rel=base5((PX5+.02,PY5+.72,1.77),(0,0,1),(.46,.89,0)); A2=G@rel
    ti=Matrix.Translation(y_*1.65)@G; w2=Vector((.66,.52,.54)).normalized(); n2=(Vector((0,1,0))-w2*w2.y).normalized(); rel3=rel.to_3x3(); Mb=Matrix((n2,w2,n2.cross(w2))).transposed(); Rp=(Mb@rel3.inverted()).to_4x4(); oc=Vector((PX5,PY5+.64,1.77)); C1=Vector((3.7,1.02,5.6)); po=Matrix.Translation(C1)@Rp@Matrix.Translation(-oc)
    d_=(Rp.to_3x3()@Vector((0,1,0))); ey=Vector((d_.x,0,d_.z)).normalized(); sg=1. if (Rp.to_3x3()@Vector((0,0,1))).y>0 else -1.; zz=Vector((0,sg,0)); Pi=Matrix.Translation(Vector((C1.x-d_.x*.0,.085,C1.z)))@Matrix((ey.cross(zz),ey,zz)).transposed().to_4x4()@Matrix.Translation(-oc)

    dp=Vector((-.42,0,.91)).normalized(); tp=.072; zp=(dp*math.cos(tp)-Vector((0,1,0))*math.sin(tp)).normalized(); xp=Vector((0,1,0)).cross(zp).normalized(); Pp=Matrix.Translation((6.0,.56+.004-1.57*math.sin(tp)*.0,5.2))@Matrix((xp,zp.cross(xp),zp)).transposed().to_4x4()@Matrix.Translation((-PX5,-PY5,1.57)); Pp=Matrix.Translation(-dp*1.8)@Pp
    t2=math.asin((5.2-1.20)/LB5); Ba=Matrix.Translation((5.6,1.20,-8.6))@Matrix.Rotation(math.radians(13),4,'Y')@Matrix.Rotation(t2,4,'Z')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Translation((-PX5,-PY5,0))

    H=Dita5('right'); G1=gi(g1); fp=Vector((-.40,0,.917)).normalized(); xf=Vector((0,1,0)); pf=Matrix.Translation((9.6,1.194,3.4))@Matrix((-fp,xf,(-fp).cross(xf))).transposed().to_4x4()@Matrix.Translation((-SE5-1.6,0,0)); hp=.50; rp_=math.sqrt(1.19**2-hp**2)
    def anim(f):
        s=sm(fra(f,15,23)); h=mix(.86,Cg.X[-1],s); k=Cg.stretta(h); Cg.posa(k); su=.10*k; O_=(1-sm(fra(f,4,15))); v=sm(fra(f,25,38)); ap=sm(fra(f,24,28)); st=sm(fra(f,38,42)); ti_=sm(fra(f,42,52)); cr=sm(fra(f,52,66)); la=sm(fra(f,66,69)); ex=sm(fra(f,68,80))
        Mc=Matrix.Translation(y_*(su+(1.65-.10)*ti_))@G
        if cr>0: Mc=fra5(Matrix.Translation(y_*1.65)@G,po,cr,(0,1.2,.6))
        Mz=(Matrix.Translation(A1.to_3x3()@Vector((0,1,0))*(17*O_)+Vector((0,1.5*O_,0)))@A1) if v<=0 else fra5(A1,Matrix.Translation(y_*.10)@A2,v,(3.2,2.6,2.2)) if st<=0 else Mc@rel
        mz=h if v<=0 and ap<=0 else mix(h,.55,ap) if v<=0 else mix(.55,.40,v) if st<=0 else mix(.40,.08,st)
        if ex>0 or la>0: Mz=Matrix.Translation(w2*(16*ex)+Vector((0,1.2*ex,0)))@po@rel; mz=mix(.08,.45,la)
        Z.posa(Mz,mz); [setattr(o,'hide_render',f<3 or f>81) for o in Z.O]
        if la>0: u=la*la; Mc=fra5(po,Pi,u)
        mette5(P['copiglia'],sc5(Mc))
        p1=passo5(f,90,104); p2=sm(fra(f,104,120)); Mp=Matrix.Translation(-b_*(4.3*p1))@G@Matrix.Translation((PX5,PY5,0))@Matrix.Rotation(.9*p1,4,'Z')@Matrix.Translation((-PX5,-PY5,0)); mette5(P['perno'],sc5(Mp if p2<=0 else fra5(Mp,Pp,p2,(0,5.2,0))))
        q1=sm(fra(f,130,140)); q2=sm(fra(f,139,154)); Mb_=Matrix.Translation(av*(2.6*q1))@G; Mb_=Mb_ if q2<=0 else fra5(Mb_,Ba,q2,(0,.9,0)); [mette5(P[x],sc5(Mb_)) for x in ('braccio','palla')]
        as_=sm(fra(f,139,146)); Gt=gi(mix(g0,g1,as_)); [mette5(P[x],sc5(Gt)) for x in ('corpo','guarnizione')]
        r1=sm(fra(f,176,189)); r2=sm(fra(f,189,204)); Mq=Gt@Matrix.Translation((4.6*r1,0,0)); Mq=Mq if r2<=0 else fra5(Mq,pf,r2,(0,1.2,0)); [mette5(P[x],sc5(Mq)) for x in ('pistone','disco')]
        w=1-sm(fra(f,166,174))+sm(fra(f,206,215)); ap2=max(1-sm(fra(f,172,176)),sm(fra(f,204,207))); [setattr(o,'hide_render',not(165<f<216)) for o in H.O]
        if 165<f<216: S_=sc5(Mq); H.prende(S_@Vector(v3(XP5-.42,hp,0)),S_.to_3x3()@Vector(v3(0,0,-1)),S_.to_3x3()@Vector(v3(-.80,-.60,0)),rp_,v3(1.,.42,.50),via=(13*w,6*w,3*w),apre=ap2)
    return dict(n=219,anim=anim,camp=10,lastra=60,mobili=[q for k_ in ('copiglia','perno','braccio','palla','corpo','guarnizione','pistone','disco') for q in tutti5(P[k_])]+Z.O+H.O,fuori_no=('copiglia5','perno5','braccio9','palla_gall9','pistone9','guarn9','valvola_gall9','guarnizione_parete','dado_carico','rondella5','mano'),mar=.03)
@ripresa
def m05_esploso(): return smonta5()
@ripresa
def m05_rimonta(): return smonta5(True)
exec(compile(open('/home/claude/corso/lezioni/M05/valvola_mani.py').read(),'valvola_mani.py','exec'),globals())
