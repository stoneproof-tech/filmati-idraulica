
if 'chat_mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mano_telefono.py').read(),'mano_telefono.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/O04/indica27.py').read(),'indica27.py','exec'),globals())
def tr27(x,y=0.,z=0.): return Matrix.Translation(Vector((x,y,z)) if not hasattr(x,'__len__') else Vector(x))
def va27(i,a,b): return sm(min(1.,max(0.,(i-a)/(b-a))))
def foto27(nome,i):
    import glob
    for d in ('fot','fot_bozza'):
        L=sorted(glob.glob('/home/claude/corso/blender_prova/%s/%s/[0-9][0-9][0-9][0-9].jpg'%(d,nome))); q=[x for x in L if x.endswith('%04d.jpg'%i)]
        if q or L: return (q or L)[0]
    return '/home/claude/corso/foto_vere/cartuccia.jpg'
# ---------- gli attrezzi: sei, e il dito li indica. Il sacchetto è vuoto: il pezzo vecchio non è ancora uscito ----------
def sacchetto27():
    L=chiaro('busta18',(.93,.96,.97),.10,.05); W_,H_,nx,ny=11.,14.5,26,30; V=[]
    for l in (0,1):
        for j in range(ny):
            for i in range(nx): u,v=i/(nx-1)*2-1,j/(ny-1)*2-1; V.append(v3(u*W_/2,.05 if l==0 else .10+.42*(1-u**4)*(1-v**4)*(.6+.4*rum(u*1.7,v*1.9,5.,3))+.05*(rum(u*2.6,v*3.,3.,3)+.6),v*H_/2))
    F=[(l*nx*ny+j*nx+i,l*nx*ny+j*nx+i+1,l*nx*ny+(j+1)*nx+i+1,l*nx*ny+(j+1)*nx+i)[::(-1 if l==0 else 1)] for l in (0,1) for j in range(ny-1) for i in range(nx-1)]; o=oggetto('busta18',V,F,L); o.visible_shadow=False; ro,_=mat('zip18',c=(.55,.03,.02),r=.4); scatola('zip18',v3(0,.34,-H_/2+.45),(W_*K,.20*K,.14*K),ro,.004); bi,_=mat('eti18',c=(.90,.90,.87),r=.6); scatola('eti18',v3(0,.62,-4.6),(8.6*K,2.4*K,.02*K),bi,.0)
indica_fila('o05_attrezzi',['calibro','metro','telefono','pennarello','cacciavite_taglio',('sacchetto9',sacchetto27,dict(dritto=True))],dove='tavolo')
# ---------- il calibro in mano: la stessa ripresa di prima (stessi tempi), ma il numero è sempre quello: 35,1. E poi l'altra cartuccia: 40,1. E il filetto: 20,9 ----------
STORTO27=13.4
def _calibro27(D,W,r,mostra,tempi,cam=((5.2,16.5,33),(2.5,5.7,.4),49,13,(1.5,4,1)),zc=.4,yf=.36,su=4.2,apre=None,storta=True,n=64):
    tavolo_vero(cam,tazza=False); mostra(); C=Calibro18(); PD=Pugno18('right',1.05); PS=Pizzico18('left'); a0,a1,s0,s1,c0,c1=tempi; ap_=apre or D+.7
    def anim(f):
        i=f/1.25; st=STORTO27*(va27(i,34.8,40.5)-va27(i,42.5,48.5)) if storta else 0.; th=math.radians(st); d=ap_*va27(i,a0,a1) if i<s0 else ap_+(D-ap_)*va27(i,c0,c1); d=(D+W*math.sin(th))/math.cos(th) if i>=c1+.5 else d; y=yf+su*(1-va27(i,s0+.8,s1)); C.posa(d,0.,y,zc,-st); G=Matrix.Rotation(math.radians(-st),3,'Y')
        c=C.punto(12.9,0.,-2.6); as_=G@Vector((-1,0,0)); ve=G@Vector((0,.70,.72)); R=PD.pollice(c,as_,ve,C.punto(6.5,.30,-1.02),G@Vector((-.15,.86,-.48)),'p'); PD.tiene(c,as_,ve,(.30,-.66,.72),R,60.)
        p=C.punto(-3.55,0.,-2.6,False); a_=G@Vector((0,0,-1)); PS.tieni(p,a_,dita18(a_,G@Vector((-.86,-.62,.30)),False),.24,Vector((-.80,-.52,.42)),lungo=45.)
    return dict(n=n,anim=anim,camp=12,lastra=56,mobili=lambda f: C.tutti()+PD.O+PS.O,mar=.02,fuori_no=('mano','calibro'))
@ripresa
def o05_calibro(): return _calibro27(3.51,.40,1.75,lambda: cartuccia9().metti((-.02,1.765,1.6),0,-90),(2,11,12,23,24.5,33))
@ripresa
def o05_calibro2(): return _calibro27(4.01,.45,2.0,lambda: cartuccia9(k=40/35.).metti((-.02,2.015,1.75),0,-90),(-30,-20,.6,11,12.5,21),apre=4.9,storta=False,n=32)
def _nip27(): altra18('A06')['nipplo6']('1/2',-.02,-.62,90,False,0.,'raccordo55')
@ripresa
def o05_filetto(): return _calibro27(2.09,.30,1.05,_nip27,(-30,-20,.6,10,11.5,20),yf=.12,su=3.6,apre=2.9,storta=False,n=31,cam=((4.4,13.2,26),(1.6,4.6,.2),50,13,(.6,2,1)))
# ---------- due cartucce vicine, sul foglio: con il pennarello si scrive la misura accanto a ognuna ----------
class Penna27:
    def __init__(s,col=(.02,.02,.024),nome='pennarello'):
        bi,_=mat('pen27b',c=(.80,.80,.78),r=.35,coat=.2); ne,_=mat('pen27n',c=col,r=.40); fe,_=mat('pen27f',c=(.025,.025,.03),r=.9); q=lambda P,m: (lambda VF: oggetto('pen27',VF[0],VF[1],m))(tornio([(r*K,y*K) for r,y in P],40)); s.O=[q([(.001,0),(.11,.03),(.15,.18),(.17,.62)],fe),q([(.17,.60),(.30,.72),(.36,1.35),(.44,1.62)],ne),q([(.44,1.60),(.47,1.75),(.47,2.9),(.52,3.05)],ne),q([(.52,3.03),(.58,3.2),(.58,11.4),(.52,11.6)],bi),q([(.52,11.55),(.56,11.7),(.56,12.7),(.44,12.9),(.001,12.92)],ne)]
        s.p=bpy.data.objects.new('penna',None); bpy.context.scene.collection.objects.link(s.p); [(setattr(o,'parent',s.p),o.__setitem__('nome',nome)) for o in s.O]
def _con_pennarello27(fa):
    g=scrive.__globals__; v=g['Penna']; Penna27.posa=v.posa; Penna27.giu=v.giu; g['Penna']=Penna27
    try: return fa()
    finally: g['Penna']=v
def vecchia27(S):
    m,n=mat('plast_v27',c=(.115,.075,.050),r=.55); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':9.,'Detail':6.}); r=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=r.color_ramp.elements; e[0].position=.35; e[0].color=(.085,.055,.036,1); e[1].position=.70; e[1].color=(.165,.115,.080,1); n.su('Base Color',r.outputs[0])
    for o in S.O:
        for q in o.material_slots:
            c=q.material.name.split('.')[0]
            if q.material and max(tuple(getattr(q.material,'diffuse_color',(0,0,0)))[:3] or (0,))>=0 and any(k in c for k in ('plast','cart','blu','corpo')): q.link='OBJECT'; q.material=m
    return S
@ripresa
def o05_cartucce():
    C,B=quaderno(tazza=False); A,D=vecchia27(cartuccia9()),cartuccia9('cartuccia40',k=40/35.); a,d=C.dove(6.2*48,6.4*48),C.dove(15.0*48,6.4*48); A.metti((a.x,.07,a.z),14); D.metti((d.x,.07,d.z),-18); ne=(24,28,34)
    G=[W_(6*1.25,13*1.25,4.7,9.9,'35',2.6,ne,'manob'),W_(17*1.25,24*1.25,13.4,9.9,'40',2.6,ne,'manob')]; k=dict(zona=(2.2,2.0,18.4,13.0),anche=[(p.x+q,7.4,p.z-1.2) for p in (a,d) for q in (-2.4,2.4)],da=(.03,.76,.65)); zona9(C,'misura35',4.2,9.6,8.6,12.9); zona9(C,'misura40',12.9,9.6,17.4,12.9)
    return _con_pennarello27(lambda: scrive_mano18(46,C,B,G,k,_M18['Mano']('right',k=K),(.4,5.6),(25.4,33.4),dist=4.4))
# ---------- le due cartucce in mano: si girano insieme, e si guarda sotto ----------
CAM_GIR27=((1.6,15.6,30.),(0,6.1,.6),52,7,(0,5,1.5))
@ripresa
def o05_gira():
    tavolo_vero(((0,30,40),(0,0,0),50,9,(0,0,0)),tazza=False); D=altra18('D02'); A,B=D['due_cartucce'](); cam_cm(*eval(os.environ.get('CAMG27','CAM_GIR27'))); N='mix.cartuccia'; H=[Pizzico18('left'),Pizzico18('right')]
    def anim(f):
        i=f/1.25; t=va27(i,4.,20.)
        for Z,h,s in ((A,H[0],-1),(B,H[1],1)):
            M=Matrix.Translation((s*3.5,2.6+2.5*t,-.4+1.0*t))@Matrix.Rotation(math.radians(-72*t),4,'X')@Matrix.Rotation(math.radians(-12*s),4,'Y'); Z.metti(N,M); m=Matrix.Translation((s*3.5,2.6+2.5*t,-.4+1.0*t))@Matrix.Rotation(math.radians(-72*t),4,'X'); g=m.to_3x3(); as_=g@Vector((-.96*s,0,.28)); h.tieni(m@Vector((0,YST27,0)),as_,g@Vector((-.10*s,-1,.10)),.44,Vector((.52*s,.70,.48)).lerp(Vector((.90*s,.30,-.16)),t),lungo=60.); h.H.mo.hide_render=False
    return dict(n=32,anim=anim,camp=12,lastra=64,mobili=A.oggetti(N)+B.oggetti(N)+H[0].O+H[1].O,mar=.03,fuori_no=('mano','cartuccia_vecchia','cartuccia_nuova'))
YST27=5.1
# ---------- il flessibile vecchio, steso: due punte diverse. E poi il metro, da una punta all'altra ----------
CAM_FLE27=((3.6,43.,40.),(4.2,.6,2.2),46,9,(3,1,1)); XF27=15.
def fless27(x0,x1,z,nome='treccia5',curvo=.35):
    P=[(x,1.0+.10*math.sin(x*.4),z+curvo*math.sin((x-x0)/(x1-x0)*math.pi*1.7)) for x in np.linspace(x0+3.2,x1-2.6,14)]; flessibile_t(P,.56,nome); ot=mat('dado18v',c=(.52,.44,.30),m=1.,r=.36)[0]; ac=mat('bussola18v',c=(.50,.51,.52),m=1.,r=.36)[0]; go=mat('oring27',c=(.02,.02,.02),r=.5)[0]
    def tond(x,s_,L,n,m,chi,liscio=True): V,F=tornio([(max(r,.001)*K,y*K) for r,y in L],n); o=oggetto(chi,V,F,m,liscio); o['nome']=chi; o.matrix_world=Matrix.Translation(v3(x,1.0,z+curvo*math.sin((x-x0)/(x1-x0)*math.pi*1.7)*.4))@Matrix.Rotation(s_*math.pi/2,4,'Y'); return o
    tond(x0+3.0,-1,[(.57,-.7),(.76,-.55),(.78,.55),(.60,.70),(.60,.72)],40,ac,nome); tond(x0+3.0,-1,[(.60,.70),(.86,.76),(.90,.84),(.90,1.46),(.86,1.54),(.60,1.56)],6,ot,'codolo27',False); tond(x0+3.0,-1,[(.40,1.5),(.50,1.56)]+[(.50-.065*(j%2),1.60+.082*j) for j in range(16)]+[(.42,2.88),(.30,2.96),(.001,2.97)],48,ot,'codolo27')
    tond(x1-2.5,1,[(.57,-.7),(.76,-.55),(.78,.45),(.60,.55),(.60,.6)],40,ac,nome); tond(x1-2.5,1,[(.60,.50),(1.02,.56),(1.09,.66),(1.09,2.40),(1.02,2.5),(.83,2.5),(.83,1.1),(.001,1.1)],6,ot,'dado27',False)
@ripresa
def o05_flex():
    if 'metro_v' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/banco.py').read(),'banco.py','exec'),globals())
    tavolo_vero(((0,30,40),(0,0,0),50,9,(0,0,0)),tazza=False); cam_cm(*eval(os.environ.get('CAMF27','CAM_FLE27'))); fless27(-XF27,XF27,-.2); L=36.; ZM=4.3; O,E=metro_v(L,cassa=True,nome='metro',al=2.4); na=next(o for o in O if o.name.startswith('metro_v')); n=len(na.data.vertices); V0=np.empty(n*3,np.float32); na.data.vertices.foreach_get('co',V0); V0=V0.reshape(-1,3); ca=[(o,o.matrix_basis.copy()) for o in O if o is not na and not o.name.startswith('gancio')]
    H1=Pizzico18('left'); D=_DITA27(); R_=D['Man10']('right'); xc=3.7; sc=_scat27((xc,3.1,0),(3.45,3.2,1.65)); g,T=presa27('cassa_metro',lambda: R_.prendi({'t':((xc-1.2,3.6,1.65),(0,0,-1)),'i':((xc-2.0,4.3,-1.65),(0,0,1)),'m':((xc-.1,4.0,-1.65),(0,0,1)),'a':((xc+1.7,4.2,-1.65),(0,0,1))},D['palmo_a'](R_,(-.42,-.62,-.66),(-.30,-.62,.72),(xc+1.6,8.2,.6)),lambda P: np.minimum(sc(P),P[:,1]+.0),go=(xc+34,26,40),dice='la cassa del metro',polso=50.))
    def tira(s_):
        V=V0.copy(); V[:,0]=np.minimum(V[:,0],(s_+.6)*K); na.data.vertices.foreach_set('co',V.ravel()); na.data.update(); [setattr(o,'matrix_basis',Matrix.Translation(v3(s_-L,0,0))@b) for o,b in ca]
    def anim(f):
        i=f/1.25; v=1-va27(i,.8,8.); s_=5.4+(33.4-5.4)*va27(i,9.,23.); tira(s_); q=Vector((-XF27+30*v,.02+15*v,ZM+34*v)); E.matrix_world=Matrix.Translation(v3(*q))@Matrix.Rotation(-math.pi/2,4,'X'); X=np.eye(4); X[:3,3]=(q.x+s_+.25,q.y,q.z); R_.posa(g,X@T,(q.x+s_+34,q.y+26,q.z+40)); as_=Vector((0,.10,-1)); H1.tieni(q+Vector((.5,.45,0)),as_,Vector((.93,-.34,.12)),1.22,(-.86,.30,.42),lungo=60.); fu=v>.985; H1.H.mo.hide_render=fu; [setattr(o,'hide_render',fu) for o in O+R_.O]
    return dict(n=36,anim=anim,camp=12,lastra=60,mobili=O+H1.O+R_.O,mar=.02,fuori_no=('mano','metro'))
def _DITA27():
    g=globals(); k='_D27_'
    if k not in g: d={a:b for a,b in g.items() if not a.startswith('_')}; exec(compile(open('/home/claude/corso/lezioni/comuni/dita.py').read(),'dita.py','exec'),d); g[k]=d
    return g[k]
def _scat27(c,h):
    c,h=np.array(c,float),np.array(h,float); return lambda P: (lambda q: np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0))(np.abs(P-c)-h)
def presa27(nome,fa):
    import json as J; f='/home/claude/corso/lezioni/O05/prese27.json'; D=J.load(open(f)) if os.path.exists(f) else {}
    if nome not in D: g,T=fa(); D[nome]=[np.round(np.array(g,float),3).tolist(),np.round(np.array(T,float),5).tolist()]; J.dump(D,open(f+'.n','w')); os.replace(f+'.n',f)
    return np.array(D[nome][0]),np.array(D[nome][1])
# ---------- al banco: ogni pezzo con il suo nome da negozio, scritto dietro; il dito lo indica ----------
def cartello27(testo,z,w,h=2.5,s=.150):
    bi=mat('cart27',c=(.86,.83,.72),r=.7)[0]; o=scatola('cart27',v3(0,.06,z),(w*K,h*K,.07*K),bi,.006); o['nome']='cartellino9'; testo12(testo,s,mat('nero27t',c=(.02,.022,.03),r=.6)[0],Matrix.Translation(v3(0,.105,z)),'cartellino9')
def _con_nome27(fa,testo,z,w):
    def f(): fa(); cartello27(testo,-z,w)
    return f
_P27=lambda n,fa,t,z,w,**k: (n,_con_nome27(fa,t,z,w),dict(dritto=True,**k))
def due27(fa,dx,dz=0.,g=0.):
    def f():
        for k in (-1,1):
            prima=set(bpy.data.objects); fa(); bpy.context.view_layer.update(); r=[]
            for o in [o for o in bpy.data.objects if o not in prima]:
                q=o
                while q.parent is not None: q=q.parent
                q not in r and r.append(q)
            for q in r: q.matrix_world=Matrix.Translation(v3(k*dx,0,k*dz))@Matrix.Rotation(math.radians(k*g),4,'Z')@q.matrix_world
    return f
indica_fila('o05_banco',[_P27('guarnizioni9',guarn18,'guarnizioni 3/8',3.9,12.6),_P27('cartuccia5',cart18,'cartuccia 35',8.4,10.4),_P27('arresto9',arresto18,'d’arresto 1/2 × 3/8',8.6,15.4),_P27('treccia5',fless18,'flessibile M10 × 3/8',7.8,16.4),_P27('raccordo55',nipplo18,'nipplo 1/2',4.3,9.4),_P27('teflon55',teflon18,'teflon',5.0,6.4),_P27('tappo55',tappo18,'tappo 1/2',4.3,8.4)],dove='tavolo',aria=2.4,tocca={0:(.6,2.2),1:(.9,6.4,.9),2:(1.4,7.2,.9),3:(5.0,5.6),4:(.6,1.9),5:(.8,2.6),6:(.4,1.9)})
# ---------- la scorta: gli stessi pezzi del banco, quanti ne servono in borsa ----------
def scatola27():
    pl,_=mat('scat9',c=(.030,.10,.22),r=.38,coat=.25); LX,LZ=17.,11.6; scatola('scat9',v3(0,.18,0),(LX*K,LZ*K,.36*K),pl,.01)
    for x,z,w,d_ in ((-LX/2,0,.24,LZ),(LX/2,0,.24,LZ),(0,-LZ/2,LX,.24),(0,LZ/2,LX,.24),(-LX/6,0,.16,LZ),(LX/6,0,.16,LZ),(0,0,LX,.16)): scatola('scat9',v3(x,1.1,z),(w*K,d_*K,2.*K),pl,.006)
    rg=np.random.default_rng(2)
    for i in range(3):
        for j in range(2):
            r=(.55,.75,1.0,1.2,1.4,1.65)[i+j*3]; q_=((.030,.030,.032),(.030,.030,.032),(.34,.055,.03),(.030,.030,.032),(.72,.70,.62),(.030,.030,.032))[i+j*3]
            for k in range((13,9,6,5,4,3)[i+j*3]): q=gomma9(r,r*.17,c=q_); q.matrix_world=Matrix.Translation(v3((i-1)*LX/3+rg.uniform(-1,1)*(2.6-r)*.9,.42+.10*k,(j-.5)*LZ/2+rg.uniform(-1,1)*(2.7-r)*.9))@Matrix.Rotation(math.radians(rg.uniform(-9,9)),4,'X')@Matrix.Rotation(math.radians(rg.uniform(-9,9)),4,'Y')
def cartucce27(): cartuccia9().metti((-2.6,.05,0),14); cartuccia9('cartucce9',k=40/35.).metti((2.8,.05,.2),-18)
def stringere27(): raccordo9(-2.2,-1.4,16); raccordo9(1.6,1.8,-14)
indica_fila('o05_scorta',[_P27('scatola9',scatola27,'guarnizioni',9.0,11.4),_P27('cartucce9',cartucce27,'cartucce 35 e 40',8.6,14.),_P27('raccordi9',stringere27,'2 a stringere, da 20',5.8,16.6),_P27('arresto9',arresto18,'d’arresto 1/2 × 3/8',8.6,15.4),_P27('treccia5',due27(fless18,1.1,1.0),'2 flessibili M10 × 3/8',8.6,17.6),_P27('teflon55',teflon18,'teflon',5.0,6.4),_P27('tappo55',due27(tappo18,2.1,.3,9.),'2 tappi 1/2',4.5,9.6)],dove='tavolo',aria=2.4,tocca={0:(.4,6.),1:(.6,6.8,.9),2:(1.6,3.2),3:(1.4,7.2,.9),4:(5.4,6.),5:(.8,2.6),6:(2.4,2.)})
# ---------- il foglio da fotografare: riempie il quadro, ed è scritto grande. La penna, in mano, segna due pezzi usati ----------
RF27=(('Guarnizioni piatte','3/8, 1/2, 3/4: dieci per misura'),('O-ring','le gomme tonde, assortite'),('2 cartucce','una da 35, una da 40'),('2 flessibili','M10 da una parte, 3/8 dall’altra'),('1 rubinetto d’arresto','1/2 per 3/8'),('2 raccordi a stringere','per tubo multistrato da 20'),('2 tappi','1/2 maschio'),('Teflon','due rotoli')); YR27=[3.15+1.62*i for i in range(8)]
def carta_foglio27(I,W):
    d=ImageDraw.Draw(I); ne,gr,bl_,li=(20,24,30),(84,90,98),(18,66,130),(150,156,162); T=lambda x,y,t,f,h,c=ne,a='lt': d.text((x*W,y*W),t,font=car(f,h*W),fill=c,anchor=a)
    T(1.3,1.0,'LA SCORTA, SEMPRE IN BORSA','stb',1.12); d.line((1.3*W,2.6*W,16.6*W,2.6*W),fill=li,width=3); T(18.2,1.0,'I POLLICI','stb',1.12); d.line((18.2*W,2.6*W,28.4*W,2.6*W),fill=li,width=3)
    for (a,b),y in zip(RF27,YR27): d.rounded_rectangle((1.4*W,(y+.12)*W,2.4*W,(y+1.12)*W),6,outline=(60,66,72),width=4); T(3.1,y-.10,a,'stb',1.0); T(3.1,y+.86,b,'st',.66,gr)
    T(18.4,2.95,'misuri fuori','st',.70,gr); T(24.4,2.95,'e chiedi','st',.70,gr)
    for i,(a,b) in enumerate((('17 mm','3/8'),('21 mm','1/2'),('26 mm','3/4'),('33 mm','1 pollice'))): y=3.95+i*1.62; d.rounded_rectangle((18.0*W,y*W,28.5*W,(y+1.42)*W),14,fill=(236,241,246) if i%2==0 else (252,251,246)); T(18.6,y+.71,a,'stb',1.12,ne,'lm'); T(24.4,y+.71,b,'stb',1.12,bl_,'lm'); d.line((22.2*W,(y+.71)*W,23.6*W,(y+.71)*W),fill=li,width=4); d.polygon([(23.85*W,(y+.71)*W),(23.4*W,(y+.47)*W),(23.4*W,(y+.95)*W)],fill=li)
    T(18.2,11.0,'AL BANCO DICI','stb',.98); d.line((18.2*W,12.3*W,28.4*W,12.3*W),fill=li,width=3); [T(18.2,12.65+i*1.18,t,'st',.92) for i,t in enumerate(('1. che pezzo è','2. che misura ha','3. dove va'))]; return I
@ripresa
def o05_foglio():
    tavolo_vero(C_DOC,tazza=False); C=Foglio(29.7,21.,0,0,0,.05,7,'foglio55',62,.4); W=C.ppc; B=carta_foglio27(C.vuoto((252,251,246)),W); ro=(176,28,22); G=[spunta18(6*1.25,9*1.25,1.52,YR27[3]+.32,.80,ro),spunta18(13*1.25,16*1.25,1.52,YR27[7]+.32,.80,ro)]; zona9(C,'scorta55',1.1,.7,17.0,16.3); zona9(C,'pollici55',17.8,.7,28.8,10.6); zona9(C,'banco55',17.8,10.7,28.8,16.4)
    return dict(scrive_mano18(35,C,B,G,dict(zona=(.75,.75,28.9,15.75),da=(.02,.90,.43),marg=(.012,.012)),_M18['Mano']('right',k=K),(.4,5.6),(17.6,25.4)),vero='superfici')
# ---------- il telefono in mano: la foto al negozio (di fianco, da sotto, con il marchio), e il messaggio al cliente ----------
@ripresa
def o05_foto(): return chat_mano(92,'Negozio di idraulica',((4,'dx','img:'+foto27('o05_gira',0)+'|.10,.24,.48,.86'),(9,'dx','img:'+foto27('o05_gira',24)+'|.10,.24,.48,.86'),(45,'dx','Marchio Onda, misura 35. L’avete?'),(60,'sx','Tre buchi e due piedini: sì, ce l’ho. Gliela tengo da parte.')),((14,44,'Marchio Onda, misura 35. L’avete?',0),))
@ripresa
def o05_messaggio(): return chat_mano(72,'Signor Bruno',((44,'dx','Vado a prendere il pezzo, torno alle 11. L’acqua in casa c’è. Non aprite i due rubinetti sotto il lavabo.'),(56,'sx','Va bene, grazie.')),((5,43,'Vado a prendere il pezzo, torno alle 11. L’acqua in casa c’è. Non aprite i due rubinetti sotto il lavabo.',0),))
# ---------- i tre posti dove si compra: la scena è quella di O01/vere2.py; ci sono un disegno sullo schermo e tre cartellini da leggere, quindi la luce resta uguale dappertutto (lezioni/comuni/VERO.md) ----------
_dove27=R['o05_dove']
@ripresa
def o05_dove(): d=_dove27(); d.setdefault('vero','superfici'); return d
