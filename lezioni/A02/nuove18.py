

if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
# ---------- gli attrezzi per la corrente, in fila sul telo (quelli per il muro sono in e10_attrezzi, già girata)
def uno18(tipo): return lambda: attrezzo(tipo)[1].__setattr__('matrix_basis',W0.copy())
def cartello18():
    Q=type('Q18',(),{})(); Q.L=[(None,v3(0,0,0),'',None)]; B=Blocco_q(Q,0); [bpy.data.objects.remove(o) for g,L in B.G[:2] for o in L]; globals()['CART18']=(B.G[2][1][0],B.F)
def nastro18():
    ne,n=mat('nastro_i18',c=(.020,.020,.022),r=.34,coat=.25); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':22.,'Detail':3.}); b=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.12,'Distance':.01}); n.su('Normal',b.outputs[0]); ca=mat('cartone18',c=(.46,.33,.20),r=.9)[0]; ra=np.linspace(2.02,3.28,25)
    cil('nastro_i18',[(1.98,0),(3.30,0),(3.30,1.88)]+[(r,1.90 if k%2 else 1.875) for k,r in enumerate(ra[::-1])]+[(1.98,1.88)],ne,96,True); cil('anima_i18',[(1.80,.04),(1.985,.04),(1.985,1.86),(1.80,1.86)],ca,72,True)
    P=[(3.31*math.cos(a),3.31*math.sin(a)) for a in np.linspace(-2.1,-1.45,8)]; x,z=P[-1]; P+=[(x+1.9*t,z-.10*t+.55*t*t) for t in np.linspace(.12,1.,9)]; m=len(P); o=oggetto('punta_i18',[tuple(v3(a,y,b)) for y in (0.,1.90) for a,b in P],[(k,k+1,m+k+1,m+k) for k in range(m-1)],ne); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.003; s.offset=0
def due18():
    T=TesterDue(); T.metti(0,(-3.4,1.52,-13.),(-.02,0,1),(0,1,0)); T.metti(1,(3.6,1.32,-10.5),(.05,0,1),(0,1,0)); T.accendi(0); T.tira_cavo(mezzo=[(-3.2,.28,17.6),(-.4,.28,20.2),(3.2,.28,19.2),(4.9,.28,14.8)],dritto=1.7)
fila_attrezzi('a02_attrezzi',[('blocco_q',uno18('blocco9'),dict(lato='z',scala=1.25)),('lucchetto',uno18('lucch9'),dict(lato='z',scala=1.25)),('cartello_q',cartello18,dict(lato='z')),('nastro_isolante',nastro18,dict(dritto=True)),'cacciavite_croce','torcia',('tester',due18,dict(dritto=True))],dove='tavolo',telo=(.56,.55,.51))
def bozza18(o,F,img=None): return dict(schermo=dict(o=o,f=F,img=img or (lambda f: foto18(F)))) if globals().get('CHE')=='esegui' else {}
def foto18(F): a=np.empty(F.w*F.h*4,np.float32); F.im.pixels.foreach_get(a); return Image.fromarray((np.clip(a.reshape(F.h,F.w,4)[::-1,:,:3],0,1)*255).astype(np.uint8))
def due_luci18(nome,spenta,accesa,luce,forza):
    a=mat(nome+'_giu',c=spenta,r=.16,coat=.6)[0]; b,k=mat(nome+'_su',c=accesa,r=.16,coat=.6); k.su('Emission Color',(*luce,1)); k.su('Emission Strength',forza); return a,b
if globals().get('CHE')=='esegui':
    _fila18=R['a02_attrezzi']
    def _attrezzi18(): d=_fila18(); return {**d,**bozza18(*CART18)}
    R['a02_attrezzi']=_attrezzi18
# ---------- la lucina dello scaldabagno: sta sul fondo di ferro, davanti. Accesa quando arriva la corrente
class Lucina18:
    def __init__(s,Z,p=(8.3,60.,43.3),r=.80):
        T=bvh_mondo([o for o in Z.oggetti('boiler') if not o.hide_render]); h=T.ray_cast(v3(*p),Vector((0,0,1)),60); q,n=h[0],h[1]; n=n if n.z<0 else -n; s.p=Vector(in_cm(q)); s.n=Vector((n.x,n.z,-n.y)); M=Matrix.Translation(q)@n.to_track_quat('Z','Y').to_matrix().to_4x4()
        ne=mat('ghiera_l18',c=(.10,.10,.105),m=.9,r=.28)[0]; s.mm=due_luci18('vetro_l18',(.060,.007,.004),(1.,.22,.04),(1.,.150,.018),4.0); a=cil('ghiera_l18',[(r,-.10),(r+.26,-.10),(r+.26,.16),(r+.17,.25),(r,.25)],ne,48,True); b=cil('vetro_l18',[(.001,-.1),(r,-.1),(r,.22),(r*.93,.35),(r*.72,.47),(r*.40,.55),(.001,.57)],s.mm[0],40)
        for o in (a,b): o.matrix_world=M; o['nome']='lucina9'
        s.l=luce_p(tuple(s.p+s.n*2.6),0.,(1,.22,.05),.05); s.O=[a,b]; s.accendi(0)
    def accendi(s,k): s.O[1].material_slots[0].material=s.mm[1 if k>0 else 0]; s.l.data.energy=2.6*k; s.l.hide_render=k<=0
def mira18(C,P,uv,mm):
    C,P=Vector(C),Vector(P); T=P.copy()
    for _ in range(30): w=(T-C).normalized(); r=w.cross(Vector((0,1,0))).normalized(); u=r.cross(w); d=(P-C).dot(w)*36./mm; T=P-r*((uv[0]-.5)*d)-u*((.5-uv[1])*d*9/16)
    return tuple(T)
LUC9=dict(C=(13,92,124),P=(1.5,111.,34),uv=(.755,.50),mm=50,D=58.,largo=17.,centro=(3.55,149.7,0.),luce=22.)
def meta18(D,largo,centro):
    bpy.context.view_layer.update(); c=bpy.context.scene.camera; w=36./c.data.lens; s=.494*w*D/largo; G=c.matrix_world@Matrix.Translation((-.253*w*D*K,0,-D*K))@Matrix.Scale(s,4)@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Translation(-v3(*centro))
    m,n=mat('muro_m18',c=(.66,.62,.55),r=.9); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':16.,'Detail':6.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.14,'Distance':.02}); n.su('Normal',b.outputs[0])
    prima=set(bpy.data.objects); Q=Quadro(); mu=bl('muro',centro[0]-largo/2,centro[0]+largo/2,centro[1]-largo*.60,centro[1]+largo*.60,-1.,0.,m,.0); g=bpy.data.objects.new('meta18',None); bpy.context.scene.collection.objects.link(g); bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o not in prima and o is not g and o.parent is None]: o.parent=g; o.matrix_parent_inverse=Matrix.Identity(4)
    g.matrix_world=G; mu.visible_shadow=False; bi,q=mat('riga18',c=(.9,.9,.9),r=.8); q.su('Emission Color',(1,1,1,1)); q.su('Emission Strength',.55); d=(D-9.*s)*K; r=scatola('riga18',(0,0,0),(.0125*w*d,w*d,.004),bi,.0); r.matrix_world=c.matrix_world@Matrix.Translation((0,0,-d)); r.visible_shadow=False; return Q,g,r
@ripresa
def a02_lucina():
    G=LUC9; Z=boiler2((G['C'],mira18(G['C'],G['P'],G['uv'],G['mm']),G['mm'],12,G['P']),aperto=False); S=Lucina18(Z); Q,g,_=meta18(G['D'],G['largo'],G['centro'])
    for o in list(Q.O):
        if o.name.startswith('testo') and o.get('nome')=='etichetta_q': Q.O.remove(o); bpy.data.objects.remove(o)
        elif str(o.get('nome','')).startswith('inter_'): o['nome']='inter_vuoto'
    area('meta_l18',g.matrix_world@v3(-30,195,85),g.matrix_world@v3(*G['centro']),(3.,3.),G['luce'],(1,.985,.95))
    def anim(f): i=f/1.25; Q.leva(3,1-sm(fra(i,4,10))+sm(fra(i,17,22))); Q.leva(4,1-sm(fra(i,26,32))); S.accendi(1. if i<30.5 else 0.)
    return dict(n=58,anim=anim,camp=10,lastra=76,mobili=[Q.L[3][3],Q.L[4][3]]+S.O,mar=.05,mio=dict(Q=Q,S=S,Z=Z,g=g))
# ---------- non si trova l'interruttore giusto: si abbassa il generale, e il fermo, il lucchetto e il cartello si spostano lì
OB18=((0,-.60,1.42),(0,-2.37,1.87),(-.95,-12.2,2.75))
def posa18(B,k,p):
    g,L=B.G[k]; M=Matrix.Translation(Vector(p)+Vector(OB18[k]))
    if k==2: g.matrix_world=Matrix.Translation(v3(*M.translation))
    else: g.matrix_basis=W0@M
@ripresa
def a02_generale():
    muro_q(((8,151,66),(-.6,143.6,7),46,9,(0,146,9)),1.35); Q=Quadro(); Q.leva(4,0); B=Blocco_q(Q,4); a,b=Vector(B.p),Vector(in_cm(Q.L[0][1])); corpo=[(o,o.matrix_basis.copy()) for o in B.G[1][1] if not o.material_slots[0].material.name.startswith('acciaio9')]
    def passa(u,fuori,giu):
        w=min(sm(min(1,u/.30)),sm(min(1,(1-u)/.30))); return a.lerp(b,sm(min(1,max(0,(u-.24)/.52))))+Vector((0,-giu*w,fuori*w))
    def anim(f):
        i=f/1.25; Q.leva(0,1-sm(fra(i,4,11))); posa18(B,0,passa(fra1(i,22,37),5.5,0.)); u=fra1(i,17,43); [posa18(B,k,passa(u,9.,1.5)) for k in (1,2)]; q=1.1*sm(fra(i,14.5,16.5))*(1-sm(fra(i,43,45))); [setattr(o,'matrix_basis',Matrix.Translation((0,-q,0))@m) for o,m in corpo]
    return dict(n=66,anim=anim,camp=10,lastra=72,mobili=B.oggetti+[Q.L[0][3]],mar=.03,fuori_no=('blocco_q','lucchetto','cartello_q'),mio=dict(Q=Q,B=B),**bozza18(B.G[2][1][0],B.F))
@ripresa
def a02_fermo():
    muro_q(((8,151,66),(-.6,143.6,7),46,9,(0,146,9)),1.35); Q=Quadro(); B=Blocco_q(Q,0); p=Vector(B.p); corpo=[(o,o.matrix_basis.copy()) for o in B.G[1][1] if not o.material_slots[0].material.name.startswith('acciaio9')]
    def sale(u,d,z): return p+Vector(d)*(1-sm(min(1.,u/.74)))+Vector((0,0,z))*(1-sm(min(1.,max(0.,(u-.70)/.30))))
    def anim(f):
        i=f/1.25; Q.leva(0,1-sm(fra(i,4,11))); posa18(B,0,sale(fra1(i,13,25),(4.,-38.,14.),5.5)); v=sale(fra1(i,27,41),(5.,-40.,12.),8.); [posa18(B,k,v) for k in (1,2)]; q=1.1*(1-sm(fra(i,41,43))); [setattr(o,'matrix_basis',Matrix.Translation((0,-q,0))@m) for o,m in corpo]
    return dict(n=58,anim=anim,camp=10,lastra=72,mobili=B.oggetti+[Q.L[0][3]],mar=.03,fuori_no=('blocco_q','lucchetto','cartello_q'),mio=dict(Q=Q,B=B),**bozza18(B.G[2][1][0],B.F))
# ---------- il rilevatore di monossido: lo schermo cambia, il tasto di prova si preme
def schermo18(n):
    J=Image.new('RGB',(900,460),(150,166,140)); d=ImageDraw.Draw(J); [d.line((0,y,900,y),fill=(int(158-14*y/460),int(174-14*y/460),int(146-12*y/460))) for y in range(460)]; t=str(n).rjust(2); [cifra7(d,150+k*230,70,180,320,c,(26,32,30)) for k,c in enumerate(t) if c!=' ']; d.text((640,300),'ppm',font=car('uib',96),fill=(26,32,30))
    if int(n)>=50: d.polygon([(690,90),(770,230),(610,230)],outline=(26,32,30),width=12); d.text((690,170),'!',font=car('uib',84),fill=(26,32,30),anchor='mm')
    return J
class Ril18(Rilevatore9):
    def __init__(s,x=0.,y=150.,n='0'):
        super().__init__(x,y); q=next(o for o in s.O if o.name.startswith('ril_lcd')); s.F=Figura('lcd18',900,460); s.F.metti(schermo18(n),n); [s.F.nodo(t) for t in q.material_slots[0].material.node_tree.nodes if t.type=='TEX_IMAGE']; s.lcd=q; s.mm=due_luci18('spi18',(.16,.010,.008),(1.,.05,.03),(1.,.035,.015),7.8); s.t=[(o,o.location.copy()) for o in s.O if o.name.startswith('ril_tasto') or (abs(o.location.x-.365)<.01 and abs(o.location.z-.2905)<.01)]; s.l=luce_p((x+5.25,y+1.9,6.5),0.,(1,.10,.05),.05); s.suona(0.)
        for o,_ in s.t: o['nome']='tasto9'
    def segna(s,n): s.F.metti(schermo18(n),str(n))
    def suona(s,k): s.sp[0].material_slots[0].material=s.mm[1 if k>0 else 0]; s.l.data.energy=1.2*k
    def premi(s,q): [setattr(o,'location',p-Vector((0,0,q*K))) for o,p in s.t]
CAM18R=((5.5,152.4,31),(.1,149.9,0),50,9,(0,150,2.6))
@ripresa
def a02_co():
    muro_q(CAM18R); R_=Ril18(); P=((0,0),(8,9),(10,23),(12,41),(14,62),(16,78),(18,85))
    num=lambda f: next(n for t,n in P[::-1] if f/1.25>=t-.01)
    def anim(f): i=f/1.25; R_.segna(num(f)); R_.suona(1. if i>=17.9 and (i-18+.01)%10<5.5 else 0.)
    return dict(n=48,anim=anim,camp=10,lastra=64,mobili=[R_.sp[0],R_.lcd],mar=.10,ricalco=False,mio=dict(R_=R_),**bozza18(R_.lcd,R_.F,lambda f: schermo18(num(f))))
def indice18(H,p,dito,braccio,r=.68,via=(0,0,0),pieghe=(4,10,8)):
    S=H.S; R={f+x:rot4('x',-g) for f in DITA for x,g in zip(('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal'),pieghe if f=='index-finger' else (68,86,50))}; R.update({'thumb-metacarpal':rot4('y',18)@rot4('x',-34)@rot4('z',8),'thumb-phalanx-proximal':rot4('x',-34),'thumb-phalanx-distal':rot4('x',-42)}); j=lambda x: S.nomi.index('index-finger'+x); M=S.posa(R); a,b=M[j('-phalanx-distal')][:3,3]*100,M[j('-tip')][:3,3]*100; t=(b-a)/np.linalg.norm(b-a); k='index-finger-phalanx-distal'; v=S.posa({**R,k:R[k]@rot4('x',-12)})[j('-tip')][:3,3]*100-b; v-=t*(v@t); v/=np.linalg.norm(v)
    d=Vector(dito).normalized(); w=Vector((0,0,-1)); w=(w-d*w.dot(d)).normalized(); B0=np.c_[t,v,np.cross(t,v)]; e,q=np.array(dir2(d)),np.array(dir2(w)); Q=np.c_[e,q,np.cross(e,q)]@B0.T; c=b-t*.55; T=np.eye(4); T[:3,:3]=Q*H.k; T[:3,3]=np.array(v3(*(Vector(p)+Vector((0,0,r))+Vector(via))))-Q@c*H.k; H.piega_braccio=tuple(dir2(Vector(braccio).normalized())); H.scrivi(R,T); allunga2(H)
PRO18=dict(dito=(-.40,.52,-.75),braccio=(.62,-.62,.48),via=(9.,-15.,12.))
@ripresa
def a02_prova():
    muro_q(CAM18R); R_=Ril18(); H=Mano('right',k=K); G=PRO18; p=Vector((3.65,147.55,2.89))
    def anim(f):
        i=f/1.25; m=1-sm(fra(i,2,12))+sm(fra(i,34,42)); q=.14*(sm(fra(i,12,14))-sm(fra(i,32,34))); R_.premi(q); R_.suona(1. if 14<=i<32 and (i-14)%6<3.6 else 0.); indice18(H,p-Vector((0,0,q-.01)),G['dito'],G['braccio'],via=Vector(G['via'])*m**1.15+Vector((0,0,1.4))*min(1.,m*6))
    return dict(n=53,anim=anim,camp=10,lastra=64,mobili=[R_.sp[0]]+[o for o,_ in R_.t]+H.O,mar=.10,ricalco=False,fuori_no=('mano',),mio=dict(R_=R_,H=H),**bozza18(R_.lcd,R_.F))
# ---------- le due fiamme: due caldaie uguali. A sinistra la fiamma è blu; a destra è gialla, e c'è il nero di fumo
def nero18(nome,x0,x1,y0,y1,z,seme=1,forte=.92,stretto=.45):
    W_,H_=384,int(384*(y1-y0)/(x1-x0)); rg=np.random.default_rng(seme); X,Y=np.meshgrid(np.linspace(-1,1,W_),np.linspace(0,1,H_)); q=sum(cv2.resize(rg.normal(0,1,(g,g)).astype(np.float32),(W_,H_),interpolation=cv2.INTER_CUBIC)/g**.55 for g in (3,6,12,24,48,96)); q=(q-q.min())/(q.max()-q.min()); l=stretto+(.96-stretto)*Y**.7; a=np.clip(1-np.abs(X)/l,0,1)**.8*np.clip(1-Y,0,1)**1.1*np.clip(Y/.02,0,1); a=np.clip(a*(.50+1.1*q)*forte*1.25,0,forte); P=np.ones((H_,W_,4),np.float32); P[...,:3]=(.012,.010,.009); P[...,3]=a; im=bpy.data.images.new(nome,W_,H_,alpha=True); im.pixels.foreach_set(P.ravel()); im.update()
    m,n=mat('nero_m18',c=(.012,.010,.009),r=.95); t=n('ShaderNodeTexImage',extension='EXTEND'); t.image=im; n.su('Alpha',t.outputs[1]); o=oggetto(nome,[tuple(v3(x,y,z)) for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,1,2,3)],m,False); u=o.data.uv_layers.new(name='UV'); [setattr(u.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; o['nome']='nero9'; o.visible_shadow=False; return o
def lingua18(nome,x,y,z,r,h,c1,c2,f1,f2,seme,storta=0.):
    rg=np.random.default_rng(seme); O=[]
    for R,L,c,f,p in ((r,h,c1,f1,1.2),(r*.52,h*(.46 if storta==0 else .66),c2,f2,.8)):
        P=[(max(.001,R*(math.sin(math.pi*min(1,t*.86+.14))**.75)*(1-t**3)**.6),L*t) for t in np.linspace(0,1,24)]; m=m_fiamma('fia18',c,f,L*K,p); m.name='fia18_%.2f_%.2f_%.2f'%c; q=m.node_tree.nodes.new('ShaderNodeBsdfPrincipled'); q.inputs['Base Color'].default_value=(*c,1); o=cil(nome,P,m,28); a,b=rg.uniform(-1,1,2)*storta
        for v in o.data.vertices: t=v.co.z/(L*K); v.co.x+=(a*t*t+.35*b*math.sin(3.2*t))*K; v.co.y*=.8
        o.matrix_world=Matrix.Translation(v3(x,y,z)); o['nome']=nome; o.visible_shadow=False; O.append(o)
    return O
Y18=120.
def caldaia18(cx,buona):
    y=Y18; bi=mat('smalto_c18',c=(.80,.80,.77),r=.28,coat=.35)[0]; ne=mat('telaio_c18',c=(.022,.022,.024),r=.42)[0]; bu=mat('camera_c18',c=(.055,.050,.048),r=.75)[0]; ac=mat('rampa_c18',c=(.42,.40,.38),m=1.,r=.36)[0]; al=mat('canna_c18',c=(.66,.67,.68),m=1.,r=.34)[0]
    q=bl('cald18',cx-20,cx+20,y-34,y+25,0,28,bi,1.3); scava(q,[bl('t',cx-8.5,cx+8.5,y-3.6,y+5.4,9.,40.,bu,.3)]); q['nome']='cald'
    for a in ((cx-8.52,cx+8.52,y-3.62,y+5.42,8.9,9.3),(cx-8.52,cx-8.34,y-3.6,y+5.4,9.,27.8),(cx+8.34,cx+8.52,y-3.6,y+5.4,9.,27.8),(cx-8.5,cx+8.5,y+5.22,y+5.42,9.,27.8),(cx-8.5,cx+8.5,y-3.62,y-3.42,9.,27.8)): scat('cald',*a,bu,.0)
    for a in ((cx-10,cx-8.4,y-5.1,y+6.9),(cx+8.4,cx+10,y-5.1,y+6.9),(cx-9.9,cx+9.9,y+5.3,y+6.85),(cx-9.9,cx+9.9,y-5.05,y-3.5)): scat('cald',*a,27.4,29.0,ne,.35)
    for k in range(9): scat('cald',cx-7.7+k*1.92-.42,cx-7.7+k*1.92+.42,y-3.5,y-2.1,11.,26.,ac,.12)
    scat('tasto_cald',cx+12.6,cx+17.2,y-1.6,y+3.4,27.6,28.35,ne,.3); q=scatola('tasto_cald',v3(cx+14.9,y+.9,28.5),(3.3*K,.9*K,3.7*K),mat('tasto_c18',c=(.055,.056,.060),r=.35,coat=.2)[0],.03); q['nome']='tasto_cald'; q.rotation_euler=(math.radians(9),0,0)
    for s_,dy in (('1',.95),('0',-.95)): testo12(s_,.115,mat('num_c18',c=(.90,.90,.88),r=.5)[0],Matrix.Translation(v3(cx+14.9,y+.83+dy*.988,28.965+.156*dy))@Matrix.Rotation(math.pi/2+math.radians(9),4,'X'),'tasto_cald')
    nome='fiamma_ok' if buona else 'fiamma_male'; rg=np.random.default_rng(3 if buona else 8)
    for k in range(9):
        for j,z in enumerate((14.,18.5,23.)):
            x=cx-7.7+k*1.92
            if buona: lingua18(nome,x,y-2.1,z,.66,rg.uniform(2.8,3.2),(.05,.20,1.),(.34,.72,1.),5.,15.,k*7+j)
            elif rg.random()<.86: lingua18(nome,x+rg.uniform(-.25,.25),y-2.1,z,rg.uniform(.85,1.15),rg.uniform(4.6,7.0),(1.,.33,.02),(1.,.72,.20),4.5,9.,k*7+j,.75)
    luce_p((cx,y+1.5,22.),1.6 if buona else 7.,(.25,.45,1.) if buona else (1.,.52,.12),.35)
    c=cil('canna18',[(.001,0),(6.6,0),(6.6,2.0),(5.6,2.2),(5.6,40),(.001,40)],al,64); c.matrix_world=Matrix.Translation(v3(cx,y+25,13)); c['nome']='cald'
    if not buona: nero18('nero_a18',cx-13,cx+13,y+6.6,y+24.4,28.06,2,.90,.52); nero18('nero_b18',cx-24,cx+24,y+20,y+56,.06,5,.94,.50)
@ripresa
def a02_fiamma():
    luce_stanza('apartment',330,.42,[('finestra',(-11,-24,20),(0,-1,13),(7,7),1500,(1,.985,.95)),('riempi',(13,-22,16),(0,-1,13),(7,7),500,(.95,.975,1))]); bl('muro',-120,120,60,220,-6,0,M_PARETE((.70,.67,.60)),.0); caldaia18(-24.,True); caldaia18(24.,False); cam_cm((2,Y18+20,178),(0,Y18+14.5,16),52,12,(0,Y18,26)); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
# ---------- il dietro del rilevatore, con l'etichetta della scadenza
def etichetta18():
    W_,H_=1500,760; I=Image.new('RGB',(W_,H_),(247,247,243)); d=ImageDraw.Draw(I); n=(24,26,28); d.rounded_rectangle((12,12,W_-12,H_-12),34,outline=(150,152,154),width=5); d.text((60,52),'RILEVATORE DI MONOSSIDO DI CARBONIO',font=car('uib',56),fill=n); d.text((60,134),'EN 50291-1      3 pile AA da 1,5 V',font=car('ui',50),fill=n); d.text((60,206),'prodotto: 05/2026',font=car('ui',50),fill=n)
    d.rounded_rectangle((52,304,W_-52,H_-56),26,fill=(255,255,255),outline=(190,26,20),width=13); d.text((W_/2,404),'SOSTITUIRE ENTRO',font=car('uib',104),fill=(190,26,20),anchor='mm'); d.text((W_/2,572),'05 / 2033',font=car('uib',190),fill=n,anchor='mm'); return I
@ripresa
def a02_scade():
    tavolo_vero(((1.2,24,17),(0,2,0),50,9,(0,2.7,0)),tazza=True); bi=mat('ril18',c=(.80,.80,.78),r=.36,coat=.2)[0]; gr=mat('ril18b',c=(.70,.70,.68),r=.46)[0]; bu=mat('ril18c',c=(.02,.02,.02),r=.8)[0]; L=[lastra_tonda('ril_c18',12.9,8.5,2.6,1.5,bi,.55,0.,'rilevatore'),lastra_tonda('ril_d18',11.9,7.5,.10,1.1,gr,.05,2.56,'rilevatore')]
    q=lastra_tonda('ril_p18',7.0,2.35,.12,.35,bi,.05,2.66,'sportello9'); q.location=v3(-1.9,0,2.3); L.append(q)
    for k in range(5): r=scat('sportello9',-4.6+k*.42,-4.45+k*.42,2.77,2.83,1.6,3.0,gr,.02); L.append(r)
    for x in (-4.55,4.55):
        for w,h,dz in ((1.0,1.0,.0),(.48,1.5,-.75)): r=lastra_tonda('ril_a18',w,h,.012,.499 if w>.9 else .23,bu,.002,2.655,'rilevatore'); r.location=v3(x,0,-2.15+dz*.55); L.append(r)
    F=Figura('eti18',1500,760); F.metti(etichetta18()); m,n=mat('eti_m18',r=.42,coat=.15); t=F.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Base Color',t.outputs[0]); e=piano_foto('etichetta9',6.6,3.34,.15,2.668,m,'etichetta9'); e.location=v3(0,0,-.72); p=bpy.data.objects.new('ril18',None); bpy.context.scene.collection.objects.link(p); [setattr(o,'parent',p) for o in L+[e]]; p.matrix_world=Matrix.Rotation(math.radians(5.),4,'Z'); C,_=inquadra([(x,2.6,z) for x in (-7.2,7.2) for z in (-4.9,4.9)],(.05,.86,.50),marg=(.10,.06)); return dict(n=1,anim=lambda f:None,camp=20,lastra=92,**bozza18(e,F))
