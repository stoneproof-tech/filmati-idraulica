
for _p in ('/home/claude/corso/lezioni/H01/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CH2=((78,86,40),(58.6,73.4,4.4),54,8,(58,73.5,5.5))
@ripresa
def h02_goccia():
    Z=lavanderia(CH2); g=goccia_mesh(); q=goccia_mesh(); p0=(58.9,71.2,6.1)
    def anim(f): u=f%30; r=.15+.30*min(1,u/23.); g.location=v3(p0[0],p0[1]-r*.8,p0[2]); g.scale=(r*K,)*3; g.hide_render=u>23; w=(u-23)/24.; y=p0[1]-.5-490*w*w; q.hide_render=not(w>=0 and y>55); q.location=v3(p0[0],y,p0[2]); q.scale=(.044,.044,.056)
    return dict(n=60,anim=anim,camp=10,lastra=64,mobili=[g,q],mar=.03)
@ripresa
def h02_sezione():
    sala_sez(((0,.1,22),(0,.1,0),56,11,(0,0,0)),(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; ot,bl,gr,aq=T('ott1',(.80,.58,.20)),T('dad2',(.10,.26,.62)),T('pvc9',(.44,.45,.47)),T('acq1',(.16,.42,.52)); L=[]
    for x0,ok in ((-3.7,False),(3.7,True)):
        q=lambda Q: [(x0+a,b) for a,b in Q]; polig(P,q([(-1.05,-.62 if ok else -.5),(1.05,-.62 if ok else -.5),(1.05,5),(-1.05,5)]),aq,.02,'acqua'); polig(P,q([(-.75,-5),(.75,-5),(.75,-.49),(-.75,-.49)]),aq,.02,'acqua')
        for s_ in (1,-1):
            z=lambda Q: [(x0+s_*a,b) for a,b in Q]; polig(P,z([(1.05,0),(1.55,0)]+[(1.55+(.12 if k%2 else 0),.15+k*.17) for k in range(16)]+[(1.55,2.9),(1.55,5),(1.05,5)]),ot,0.,'rub_lav'); polig(P,z([(.75,-.62),(1.72,-.62),(1.72,-1.0),(1.15,-1.1),(1.15,-5),(.75,-5)]),gr,-.002,'tubo_carico'); polig(P,z([(1.20,-1.75),(2.5,-1.75),(2.5,2.4),(1.72,2.4)]+[(1.72-(.0 if k%2 else .0),2.4-k*.17) for k in range(1,14)]+[(1.76,-1.04),(1.20,-1.14)]),bl,-.004,'tubo_carico.dado')
            polig(P,z([(.80,-.60),(1.68,-.60),(1.68,-.03),(.80,-.03)] if ok else ([(.80,-.60),(1.68,-.60),(1.68,-.22),(1.35,-.30),(1.15,-.12),(.80,-.16)] if s_>0 else [(.80,-.60),(1.68,-.60),(1.68,-.10),(.80,-.05)])),T('gua6',(.72,.07,.05)) if ok else T('gomv',(.24,.17,.14)),-.006,'guarnizione2')
        if not ok:
            for y in np.linspace(.2,4.4,10): L.append(polig(P,[(x0+1.02,-.02),(x0+1.60,-.02),(x0+1.74,.05),(x0+1.74,-1.02),(x0+1.24,-1.12),(x0+1.18,-1.2),(x0+1.18,-1.2-y*.85),(x0+1.42,-1.2-y*.85) if y>.6 else (x0+1.3,-1.3),(x0+1.36,-1.2),(x0+1.80,-1.05),(x0+1.80,.10),(x0+1.5,.0),(x0+1.30,-.22),(x0+1.12,-.10),(x0+1.02,-.14)],aq,-.010,'perdita'))
    def anim(f): j=int(sm(fra(f,6,44))*9); [setattr(o,'hide_render',f<6 or i!=j) for i,o in enumerate(L)]
    return dict(n=52,anim=anim,camp=8,lastra=48,mobili=L,mar=.03)
def dado2(aperto=True):
    bl,n=mat('dado2',c=(.03,.12,.50),r=.40,coat=.15); gr,_=mat('tub2',c=(.42,.43,.44),r=.5); bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); O=[]; nu=20; P_=[]
    a=cil('tubo_carico.dado',[(1.38,-.2),(1.38,2.6),(1.62,2.7),(1.95,2.6),(2.0,2.4),(2.0,-.6),(1.8,-.9),(1.2,-.9),(1.2,-.2)],bl,72,True); O.append(a)
    for k in range(18): t=2*math.pi*k/18; q=scatola('tubo_carico.dado',(2.02*K*math.cos(t),2.02*K*math.sin(t),.9*K),(.05,.05,.30),bl,.012); q.rotation_euler=(0,0,t); O.append(q)
    O.append(filetto_b('tubo_carico.dado',2.5,.4,1.36,bl,passo=.18,prof=.10,cono=0.,dentro=True,smusso=False)); O.append(cil('tubo_carico',[(.70,0),(1.30,0),(1.30,-.35),(.95,-.5),(.95,-7),(.70,-7)],gr,56,True)); O.append(cil('tubo_carico',[(.70,-1.),(.001,-1.)][::-1],bu,40)); g=gruppo_t(O,None); [o.__setitem__('nome',o.name.split('.0')[0] if False else ('tubo_carico' if o.name.startswith('tubo_carico') and not o.name.startswith('tubo_carico.dado') else 'tubo_carico.dado')) for o in O]; return g,O
def coda2(Q):
    gr,_=mat('tub2',c=(.42,.43,.44),r=.5); g=lambda *p: in_cm(Q@(Vector(p)*K)); A=g(0,0,.1); B=g(0,0,-.5); C=g(0,0,-2.6); d=Vector(C)-Vector(B); d.normalize(); y0=Y_BANCO+1.02
    L=[A,B,C,(C[0]+d[0]*2.2,max(y0,C[1]+d[1]*1.2),C[2]+d[2]*2.6),(C[0]-1.2,y0,C[2]-6.),(C[0]-4.5,y0,C[2]-14.),(C[0]-13,y0,C[2]-26.),(C[0]-28,y0,C[2]-34.)]; P_=curva([v3(*q) for q in L],.05,.55); o=tubo(P_,.95*K,40,gr,'tubo_carico'); o['nome']='tubo_carico'; return o
@ripresa
def h02_guarn():
    banco_b(((2.4,8.6,15.4),(.2,-5.5,-.7),52,10,(0,-5,0)),False); g,O=dado2(); g.matrix_world=Matrix.Translation(v3(0,-6.7,0))@Matrix.Rotation(math.radians(30),4,'X')@Matrix.Rotation(math.radians(10),4,'Y'); Q=g.matrix_world.copy(); bpy.context.view_layer.update(); [setattr(o,'hide_render',True) for o in O if o.get('nome')=='tubo_carico' and len(o.data.vertices)>0 and min(v.co.z for v in o.data.vertices)<-3*K]; coda2(Q); ve,_=mat('gomv2',c=(.09,.075,.06),r=.9); nu_,_=mat('gomn2',c=(.45,.04,.025),r=.5); a=cil('guarnizione2',[(.75,0),(1.28,0),(1.28,.26),(.75,.22)],ve,56,True); b=cil('guarnizione2n',[(.75,0),(1.30,0),(1.30,.34),(.75,.34)],nu_,56,True); a['nome']='guarnizione2'; b['nome']='guarnizione2n'
    def anim(f):
        t=sm(fra(f,4,20)); u=sm(fra(f,18,32)); a.matrix_world=Matrix.Translation(v3(-15*u,2*u,2*u))@Q@Matrix.Translation((0,0,(.02+5.5*t)*K))@Matrix.Rotation(.5*u,4,'X'); a.hide_render=u>.985
        w=1-sm(fra(f,34,50)); s=1-sm(fra(f,48,66)); b.matrix_world=Matrix.Translation(v3(15*w,2*w,2*w))@Q@Matrix.Translation((0,0,(.02+5.5*s)*K))@Matrix.Rotation(.5*w,4,'X'); b.hide_render=f<34
    return dict(n=74,anim=anim,camp=8,lastra=64,mobili=[a,b],mar=.04)
@ripresa
def h02_trabocca():
    Z=lavanderia(((108,96,74),(80,66,5),46,8,(80,68,6))); c=in_cm(Z.centro('scarico_lav')); bpy.context.view_layer.update(); V=np.concatenate([np.array([v.co[:] for v in o.data.vertices])@np.array(o.matrix_world)[:3,:3].T+np.array(o.matrix_world)[:3,3] for o in Z.oggetti('scarico_lav')]); top=V[:,2].max()/K; m=acqua(sporca=.42,nome='grigia2b',tinta=(.70,.75,.76)); T=V[V[:,2]>(top-1.)*K]; cx,cz=T[:,0].mean()/K,-T[:,1].mean()/K; r=max(1.6,(T[:,0].max()-T[:,0].min())/K/2); P=[(cx+(r+.10)*math.cos(a),top+.18,cz+(r+.10)*math.sin(a)) for a in np.linspace(-.25,math.pi+.25,17)]; J=GettiD(P,[((p[0]-cx)*(2.2+.9*math.sin(i*2.1)),-2,(p[2]-cz)*(2.2+.9*math.sin(i*2.1))) for i,p in enumerate(P)],[.24+.10*math.sin(i*1.7) for i in range(len(P))],m=m,fondo=1.,n=30,k=9,seme=3,rompi=.75); ca_=cil('acqua',[(.001,.55),(r*.5,.52),(r,.30),(r+.35,-.1)],m,48); ca_.matrix_world=Matrix.Translation(v3(cx,top,cz)); ca_['nome']='acqua'
    n1,n2=72,60; R0=r+.32; TT=np.linspace(0,2*np.pi,n1,endpoint=False); YY=np.linspace(0,1,n2); ve=bpy.data.meshes.new('velo2'); L_=26.; vx=np.zeros((n1*n2,3)); ve.from_pydata([tuple(v) for v in vx],[],[(j*n1+i,j*n1+(i+1)%n1,(j+1)*n1+(i+1)%n1,(j+1)*n1+i) for j in range(n2-1) for i in range(n1)]); ve.materials.append(m); ve.polygons.foreach_set('use_smooth',[True]*len(ve.polygons)); vo=bpy.data.objects.new('acqua',ve); bpy.context.scene.collection.objects.link(vo); vo['nome']='acqua'
    def velo(f,k):
        g=max(.02,k); T,Y=np.meshgrid(TT,YY*L_*g); t=f/24.; h=.20*np.sin(3*T+.55*Y-t*11.)+.16*np.sin(4*T-.75*Y+t*15.+1.3)+.15*np.sin(2*T+1.35*Y-t*27.)+.07*np.sin(7*T+.9*Y-t*19.); R=np.maximum(R0+.04,R0+.24+h*np.clip(Y/1.5,0,1)+.03*Y*(.5+.5*np.sin(3*T+2))); R=np.where(YY[:,None]>.96,R*.97,R); X=np.stack([(cx+R*np.cos(T))*K,-(cz+R*np.sin(T))*K,(top+.30-Y)*K],-1).reshape(-1,3); ve.vertices.foreach_set('co',X.astype(np.float32).ravel()); ve.update()
    def anim(f): J.posa(f,.55*sm(fra(f,12,26)),da=12); k=sm(fra(f,2,12)); ca_.hide_render=k<.05; ca_.scale=(1,1,max(.05,k)*(1+.12*math.sin(f*1.3))); velo(f,fra1(f,7,24)); vo.hide_render=f<8
    return dict(n=64,anim=anim,camp=8,lastra=64,mobili=[J.o,ca_,vo],mar=.03)
@ripresa
def h02_carta():
    Z=lavanderia(CH2); A_,c=attrezzo('carta_avvolta'); E_=Esce((58,72.6,4.4),(1,-.7),7,(1,0,7))
    def anim(f): e=1-sm(fra(f,2,24)); c.matrix_basis=W0@Matrix.Translation(Vector((58,72.6,4.4))+E_(e))@Matrix.Scale(1.25,4)
    return dict(n=40,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.carta_avvolta'),mar=.03)
# ---------- quanto entra il tubo della macchina nel tubo a muro (disegnato) ----------
_B2=dict(globals()); exec(compile(open('/home/claude/corso/lezioni/comuni/boiler.py').read(),'boiler.py','exec'),_B2); exec(compile(open('/home/claude/corso/lezioni/comuni/radiatore.py').read(),'radiatore.py','exec'),_B2); SCIAMI=_B2['SCIAMI']; sciami_avvio=_B2['sciami_avvio']
@ripresa
def h02_infila():
    nastro_l,testo_p,freccia_p,Sciame=[_B2[k] for k in ('nastro_l','testo_p','freccia_p','Sciame')]; sala_sez(((0,0,44),(0,0,0),56,11,(0,0,0)),(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; gr,in_,aq,tb,bi,ve,ro,ge=T('pvc9',(.44,.45,.47)),T('int9',(.10,.12,.14)),T('acq1',(.16,.42,.52)),T('tub_m',(.80,.81,.82)),T('sc3',(.97,.97,.95)),T('ver3',(.42,.80,.46)),T('ros3',(.92,.30,.22)),T('ge1',(.95,.85,.35))
    cu=lambda L,r=.9: [(v.x,v.y) for v in curva([Vector((x,y,0)) for x,y in L],.12,r)]; ST=[]; SW=[]; MIS=[]; NO=[]; RIM=3.4; LIV=-3.3
    for x0,ok in ((-9.2,True),(4.6,False)):
        L=cu([(x0,RIM),(x0,-4.1),(x0+1.35,-5.7),(x0+2.7,-4.1),(x0+2.7,-2.4),(x0+6.4,-2.4)]); nastro_l(P,L,2.5,gr,.014,'scarico_lav'); nastro_l(P,L,1.96,in_,.012,'scarico_lav'); i0=next(i for i,q in enumerate(L) if q[1]<=LIV); i1=max(i for i,q in enumerate(L) if q[1]<=LIV and q[0]<x0+4); nastro_l(P,L[i0:i1+1],1.96,aq,.010,'acqua'); polig(P,[(x0+6.4,-7.4),(x0+7.0,-7.4),(x0+7.0,7.4),(x0+6.4,7.4)],T('mur2',(.62,.60,.56)),.016,'muro9')
        fine=RIM-3.0 if ok else -4.5; S=[]
        for u in np.linspace(0,1,16): ye=mix(RIM+1.0,fine,u); dy=1.9*(1-u); S.append(nastro_l(P,cu([(x0-3.4,-8.6),(x0-3.4,RIM+.4+dy),(x0-1.7,RIM+2.3+dy),(x0,RIM+.4+dy),(x0,ye)],1.5),1.25,tb,-.004,'tubo_scarico_lav'))
        ST.append(S); G=cu([(x0-3.4,-8.6),(x0-3.4,RIM+.4),(x0-1.7,RIM+2.3),(x0,RIM+.4),(x0,fine)],1.5); G=G+[(x0,-3.6),(x0+.3,-5.0),(x0+1.35,-5.7),(x0+2.4,-5.0),(x0+2.7,-3.0),(x0+3.4,-2.4),(x0+6.3,-2.4)] if ok else G[::-1]; SW.append(Sciame(P,G,34 if ok else 24,.17,aq if ok else T('acq1c',(.30,.62,.74)),-.010,'acqua',5,.16))
        testo_p(P,x0+3.0,6.75,.86,'GIUSTO' if ok else 'TROPPO DENTRO',ve if ok else ro,-.02,'scritta2')
        if ok: MIS+=freccia_p(P,[(x0+2.0,(RIM+fine)/2),(x0+2.0,RIM)],.14,ge,-.02,'misura2',4.)+freccia_p(P,[(x0+2.0,(RIM+fine)/2),(x0+2.0,fine)],.14,ge,-.02,'misura2',4.)+[polig(P,[(x0-1.0,fine-.05),(x0+2.4,fine-.05),(x0+2.4,fine+.05),(x0-1.0,fine+.05)],ge,-.018,'misura2'),testo_p(P,x0+4.2,(RIM+fine)/2,.80,'10-15 cm',ge,-.02,'misura2')]
        else: NO+=[testo_p(P,x0+4.0,1.9,.74,'risucchia',ro,-.02,'risucchia2')]
    def anim(f):
        j=int(round(sm(fra(f,4,34))*15)); [setattr(o,'hide_render',i!=j) for S in ST for i,o in enumerate(S)]; SW[0].posa(f/40.,f>=44); SW[1].posa(f/34.,f>=44); [setattr(o,'hide_render',f<36) for o in MIS]; [setattr(o,'hide_render',f<46) for o in NO]
    return dict(n=100,anim=anim,camp=8,lastra=48,mobili=[o for S in ST for o in S]+SW[0].o+SW[1].o+MIS+NO,mar=.03)
