

import os
if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
if 'Telefono' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals())
# ---------- il messaggio: il giorno prima (0-30 niente acqua, 30-68 la candeggina nei tubi), e quando l'acqua si può bere di nuovo (69-102). Gli orari sono quelli del lavoro: si comincia alle otto, si finisce a mezzogiorno del giorno dopo
MA6='Domani alle 8 chiudo l’acqua: pulisco il serbatoio. Stasera riempite bottiglie e secchi.'; MB6='Poi nei tubi c’è la candeggina. Non usate l’acqua finché non vi scrivo io: dopodomani a mezzogiorno.'; MC6='Fatto! L’acqua si può bere. Serbatoio pulito il 12 marzo.'
MES6=((28,'dx',MA6),(70,'dx',MB6),(77,'sx','Va bene, aspettiamo te.'),(113,'dx',MC6),(120,'sx','Perfetto!')); SCR6=((8,27,MA6,0),(47,69,MB6,0),(94,112,MC6,0))
def schermo6(f): return schermo_chat('Casa Verdi',MES6,f,SCR6,'Anna, Luca, Marta, tu',ora='18:05' if f<38 else '18:06' if f<85.6 else '12:10')
if 'telefono_mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mano_telefono.py').read(),'mano_telefono.py','exec'),globals())
@ripresa
def m06_avviso():
    def img(f): I=schermo6(f); tastiera(ImageDraw.Draw(I),686,940,1470,''); return I
    return telefono_mano(130,img,scrive=SCR6)
# ---------- i due conti, a mano sul quaderno
INK6=(18,40,120)
AZ6=(150,196,222)
def linea6(d,W,P,c=INK6,g=.09,tratti=False):
    P=[(a*W,b*W) for a,b in P]
    for (a,b),(e,h) in zip(P,P[1:]):
        L=math.dist((a,b),(e,h)); n=max(2,int(L/(.35*W))); Q=[(a+(e-a)*i/n+.012*W*math.sin(i*1.7+a),b+(h-b)*i/n+.012*W*math.sin(i*2.3+b)) for i in range(n+1)]
        if tratti: [d.line(Q[i:i+2],fill=c,width=max(2,int(g*.6*W))) for i in range(0,n,2)]
        else: d.line(Q,fill=c,width=max(2,int(g*W)),joint='curve')
def foglio6(disegno):
    tavolo_vero(((3,44,28),(.3,0,-3.4),50,9,(0,.4,-3)),tazza=True); C=Foglio(21,24,0,0,2,y=.06,ppc=56,seme=5,nome='quaderno9',ruga=.6); B=C.vuoto((252,251,247)); quadretti(B,C.ppc); disegno(ImageDraw.Draw(B,'RGBA'),C.ppc); return C,B
def vasca6(d,W):
    x0,y0,w,h,a,b=4.1,3.4,8.8,6.0,3.4,-1.9; q=.85
    A,B_,C_,D_=(x0,y0+h),(x0+w,y0+h),(x0+w,y0+h-q*h),(x0,y0+h-q*h); I=lambda p: (p[0]+a,p[1]+b); f=lambda P,c: d.polygon([(s*W,t*W) for s,t in P],fill=c)
    f([A,B_,C_,D_],(*AZ6,120)); f([B_,I(B_),I(C_),C_],(*AZ6,150)); f([D_,C_,I(C_),I(D_)],(*AZ6,190))
    linea6(d,W,[(x0,y0),(x0,y0+h),(x0+w,y0+h),(x0+w,y0),(x0,y0)]); linea6(d,W,[(x0+w,y0+h),(x0+w+a,y0+h+b),(x0+w+a,y0+b),(x0+w,y0)]); linea6(d,W,[(x0,y0),(x0+a,y0+b),(x0+w+a,y0+b)]); linea6(d,W,[D_,C_,I(C_)],g=.06); linea6(d,W,[I(A),A],tratti=True); linea6(d,W,[I(A),I(B_)],tratti=True); linea6(d,W,[I(A),(x0+a,y0+b)],tratti=True)
def tondo6(d,W):
    cx,y0,r,s,h,q=7.6,2.0,4.2,1.05,6.6,.88; E=lambda y,a0=0.,a1=360.: [(cx+r*math.cos(math.radians(a)),y+s*math.sin(math.radians(a))) for a in np.linspace(a0,a1,60)]; y1=y0+h; yq=y1-q*h; f=lambda P,c: d.polygon([(a*W,b*W) for a,b in P],fill=c)
    f(E(yq,180,360)[::-1]+E(y1,0,180)[::-1],(*AZ6,120)); f(E(yq),(*AZ6,190)); linea6(d,W,E(y0)); linea6(d,W,[(cx-r,y0),(cx-r,y1)]); linea6(d,W,[(cx+r,y0),(cx+r,y1)]); linea6(d,W,E(y1,0,180)); linea6(d,W,E(yq,0,180),g=.06); linea6(d,W,E(yq,180,360),g=.05); linea6(d,W,E(y1,180,360),tratti=True)
def scrive_mano6(n,C,B,G,F,x=18.9,y=18.7,**k):
    N=_altra6('N16'); k.setdefault('vero','superfici'); return N['mano_sulla_penna18'](scrive(n,C,B,N['posa_penna18'](N['inchiostro18'](G,INK6),F,x,y),**k))
if 'fai_penna' in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mano_penna.py').read(),'mano_penna.py','exec'),globals())
g6=lambda a,b: (a*1.25,b*1.25)
CONTO6=[W_(*g6(4.6,8.4),7.2,9.35,'1,10',1.25,INK6,'manob'),W_(*g6(10.6,14.6),15.3,7.9,'0,60',1.25,INK6,'manob'),L_(*g6(16,17.2),(3.55,9.3),(3.55,4.35),c=INK6),W_(*g6(18.2,21.6),1.1,6.1,'0,75',1.15,INK6,'manob'),W_(*g6(34.6,45),1.5,12.4,'1,10 x 0,60 x 0,75 = 0,495 m³',1.35,INK6,'manob'),W_(*g6(55.6,66),1.5,15.4,'0,495 x 1000 = 495 litri',1.35,INK6,'manob'),O_(*g6(67.4,70.6),13.15,16.42,2.75,1.02,c=INK6)]
@ripresa
def m06_conto():
    C,B=foglio6(vasca6); return scrive_mano6(99,C,B,CONTO6,(0,30,51,78),zona=(1.0,1.2,18.2,17.6),da=(.05,.86,.51),marg=(.05,.05))
TONDO6=[W_(*g6(4.6,7.6),12.3,1.3,'metà',1.2,INK6,'manob'),L_(*g6(9,11),(12.0,2.0),(7.6,2.0),c=INK6),W_(*g6(13.4,26),1.5,10.4,'metà x metà x 3,14 x altezza',1.25,INK6,'manob'),W_(*g6(36.4,47),1.5,13.1,'0,50 x 0,50 x 3,14 x 1,00 = 0,785 m³',1.2,INK6,'manob'),W_(*g6(48.6,57),1.5,15.7,'0,785 x 1000 = 785 litri',1.2,INK6,'manob'),O_(*g6(58.4,61.2),11.95,16.6,2.5,.98,c=INK6)]
@ripresa
def m06_tondo():
    C,B=foglio6(tondo6); return scrive_mano6(85,C,B,TONDO6,(0,32,67),zona=(1.0,.6,18.6,17.6),da=(.05,.86,.51),marg=(.05,.05))
# ---------- gli attrezzi in fila: quelli grandi, e quelli per la candeggina. Il pezzo numero k (da 0) si alza da 12k a 12k+12, e a 12k+6 sta fermo in alto
def spazzola6():
    LM=104.; O,e=spazzola_sb(); m=O[2].data.materials[0]; bpy.data.objects.remove(O[2]); q=(LM-9)/141.; t=tubo([v3(0,0,5.4),v3(0,3.2,6.6),v3(0,9,8.2),v3(0,LM,8.2+22.8*q)],.115,20,m,'spz_m'); t['nome']='spazzola5'; t.parent=e; ne=mat('gomma_sp6',c=(.03,.031,.034),r=.6)[0]; p0=np.array([0,9,8.2]); h=np.array([0,LM,8.2+22.8*q])-p0; h/=np.linalg.norm(h)
    for a,b,r in ((LM-24.,LM-8.4,1.42),(52.,57.,1.55)): g=tubo([v3(*(p0+h*a)),v3(*(p0+h*b))],r*K,24,ne,'spz_g'); g['nome']='spazzola5'; g.parent=e
    su=np.array([0,0,-1.])-h*(-h[2]); su/=np.linalg.norm(su); M=np.eye(4); M[:3,:3]=np.stack([h,su,np.cross(h,su)]); M[:3,3]=[0,1.56-(M[:3,:3]@p0)[1],0]; W=np.array(W0); e.matrix_world=Matrix(W@M@np.linalg.inv(W))
def matassa6():
    ve=mat('gomma_v6',c=(.03,.22,.08),r=.42)[0]; gi=mat('ugello6',c=(.62,.40,.03),r=.4)[0]; P=[]; n=5.35
    for i in range(int(n*40)+1): a=2*math.pi*i/40; g=i/40.; P.append((( 17.5+1.1*math.sin(g*2.1)-.5*(int(g)%2))*math.cos(a),1.05+2.02*min(3.,g*.62)+.25*math.sin(a*2+g),(17.5+1.1*math.sin(g*2.1)-.5*(int(g)%2))*math.sin(a)))
    x,y,z=P[-1]; a=2*math.pi*n; t=np.array([-math.sin(a),0,math.cos(a)]); f=[tuple(np.array([x,y,z])+t*s+np.array([0,.5*s/9.,0])-np.array([math.cos(a),0,math.sin(a)])*s*s*.020) for s in (4.,8.,12.)]; o=tubo(curva([v3(*p) for p in P+f],.05,.2),.105,20,ve,'tubo_g6'); o['nome']='tubo_g5'
    p0,p1=np.array(f[-2]),np.array(f[-1]); d=(p1-p0)/np.linalg.norm(p1-p0); u=lungo_(cil('ugello6',[(.001,0),(1.45,0),(1.45,2.6),(1.05,3.0),(.78,3.8),(.86,6.),(1.18,6.7),(1.30,7.2),(1.30,14.2),(1.12,15.),(.62,15.2),(.001,15.2)],gi,36),tuple(p1-d*2.2),tuple(p1+d*13.)); u['nome']='tubo_g5'
def tubo_asp6():
    gr=mat('asp_g',c=(.23,.24,.25),r=.5)[0]; cr=mat('asp_t',c=(.62,.63,.65),m=1.,r=.24)[0]; ne=ne6(); P=[]
    for i in range(0,85): a=2*math.pi*i/40; r=15.6+.9*(i/40.); P.append((r*math.cos(a),2.0+3.9*min(1.,max(0.,(i-26)/18.)),r*math.sin(a)-17.))
    T=CavoV(P[::3],1.95,gr,'tubo_asp5',n=22,q=230); costole6(T,22,230); a,b=np.array(P[-3]),np.array(P[-1]); d=(b-a)/np.linalg.norm(b-a); o,M=raccordo6(); lungo_(o,tuple(b+d*8.6),tuple(b))
    for k,(x0,z) in enumerate(((-27.,6.5),(-24.,12.))): t=cil('tubo_asp5',[(.001,0),(1.75,0),(1.75,8.8),(1.62,9.),(1.62,46.),(1.95,46.2),(1.95,50.),(.001,50.)],cr,36); lungo_(t,(x0,2.,z),(x0+1,2.,z))
    scatola('tubo_asp5',v3(-31.5,1.7,12.),(1.0,3.1,.42),ne,.05); scatola('tubo_asp5',v3(-31.5,1.0,12.),(.30,3.0,.16),mat('asp_r',c=(.35,.05,.03),r=.6)[0],.01)
fila_attrezzi('m06_attrezzi',[('spazzola5',spazzola6,dict(lato='y',gira=0,tilt=9)),('aspiraliquidi',lambda: AspiraSB(0.,0.) and None,dict(dritto=True,gira=-18)),('tubo_asp5',tubo_asp6,dict(lato='y',gira=0,tilt=14)),('tubo_g5',matassa6,dict(lato='y',gira=0)),('secchio',lambda: secchio('#5b8fb8') and None,dict(dritto=True))],aria=5.)
def guanti6():
    for x,g,s_ in ((-8.8,5.,1),(8.8,-5.,-1)):
        A_,c=attrezzo('guanto9'); c.matrix_basis=W0@Matrix.Translation((x,0,0))@Matrix.Rotation(math.radians(g),4,'Y')@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Diagonal((s_,1,1,1)); L=[o for o in A_.oggetti('a.guanto9') if o.type=='MESH']; P=[]
        for o in L: o.data=o.data.copy(); V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); M=np.array(o.matrix_basis); P.append((o,V.reshape(-1,3)@M[:3,:3].T+M[:3,3],M))
        a,b=min(q[:,1].min() for _,q,_ in P),max(q[:,1].max() for _,q,_ in P); w=a+.27*(b-a)
        for o,q,M in P: t=np.clip((w-q[:,1])/(w-a),0,1); q[:,1]-=t*11.; cx=(q[:,0].max()+q[:,0].min())/2; q[:,0]=cx+(q[:,0]-cx)*(1+.22*t); Mi=np.linalg.inv(M); o.data.vertices.foreach_set('co',(q@Mi[:3,:3].T+Mi[:3,3]).astype(np.float32).ravel()); o.data.update()
def lucchetto6(): _altra6('A02')['lucch27']()
def scrivi_cartello6(B,a='NON ACCENDERE',b='pulizia del serbatoio'):
    I=Image.new('RGB',(1100,820),(247,246,241)); d=ImageDraw.Draw(I)
    def T(y,t,h,c,f='uib',largo=930):
        while d.textlength(t,font=car(f,h))>largo: h-=2
        d.text((550,y),t,font=car(f,h),fill=c,anchor='mm')
    d.rounded_rectangle((18,18,1082,802),46,outline=(24,24,26),width=9); d.rounded_rectangle((46,150,1054,452),26,fill=(186,24,18)); T(300,a,132,(252,251,247)); T(545,b,96,(24,24,26),largo=900); T(690,'Idraulica Rossi   tel. 000 000 000',50,(70,74,80),'ui'); d.ellipse((502,46,598,142),fill=(126,128,130)); d.ellipse((526,70,574,118),fill=(20,20,22)); B.F.metti(I,'c6'); return B
def cartello6():
    Q=type('Q6',(),{})(); Q.L=[(None,v3(0,0,0),'',None)]; B=scrivi_cartello6(Blocco_q(Q,0)); [bpy.data.objects.remove(o) for g,L in B.G[:2] for o in L]
fila_attrezzi('m06_attrezzi2',['guanti',('guanti6',guanti6,dict(dritto=True,gira=0)),'occhiali',('candeggina5',lambda: bottiglia_c6(True) and None,dict(dritto=True)),('bicchiere6',lambda: bicchiere_c6() and None,dict(dritto=True)),'metro'])
def blocco6(): attrezzo('blocco9')[1].matrix_basis=W0.copy()
fila_attrezzi('m06_attrezzi3',[('blocco_q',blocco6,dict(lato='z',scala=1.25)),('lucchetto',lucchetto6,dict(lato='z',scala=1.25)),('cartello_q',cartello6,dict(lato='z')),'cacciavite_taglio'],dove='tavolo')
# ---------- il rubinetto prima del serbatoio: ripresa ferma. Il serbatoio è chiuso, il tubo dell'acquedotto scende lì, e la leva rossa viene dopo
@ripresa
def m06_prima():
    S=Serb5(((-58,128,196),(-84,88,26),52,14,(-100,88,24)),coperchio=True); S.livello(YC5); S.flusso(0,0,0); S.v.braccio(S.v.su_acqua(YC5)); leva_rub_sb(S,1.); presa_acqua_sb(S); return dict(n=1,anim=lambda f: None,camp=14,lastra=64)
# ---------- il lucchetto e il cartello sull'interruttore della pompa: ripresa ferma
@ripresa
def m06_cartello():
    muro_q(((16.5,150,54),(6.0,144.1,7),44.5,10,(8.5,146,9)),1.35); Q=Quadro(nomi=('GENERALE','SCALE','CITOFONO','CANCELLO','POMPA')); Q.leva(4,0); B=scrivi_cartello6(Blocco_q(Q,4)); B.posa(1,1,1); return dict(n=1,anim=lambda f: None,camp=16,lastra=72)
# ---------- la leva in basso, sul tubo che va alla pompa: la mano sinistra la gira di traverso. All'indietro si riapre
class ManoLeva6(ManoLevaSB):
    def __init__(s,p,presa=7.5):
        ManoLevaSB.__init__(s,p,presa,'right'); q,a,O,E=s.q,s.a,np.array(s.pO,float),np.array(s.E,float); [bpy.data.objects.remove(o) for o in s.H.O]; s.H=mano_sb('left'); s.O=s.H.O; s.q,s.a=q,a; s.pO=O*[-1,1,1]+np.array([.18,.02,-.10]); s.E=np.diag([-1.,1.,1.])@E
    def posa(s,k,via=0.,apre=0.,b=(-.26,.80,.54),da=(-.36,.74,.56),cm=40.):
        s.H.mo.hide_render=bool(via>95.); t=math.pi/2*(1-k); u=Vector((-math.cos(t),0,-math.sin(t))); w=Vector((math.sin(t),0,-math.cos(t))); b=Matrix.Rotation(-t*.30,3,'Y')@Vector(b); c=s.p+u*s.r+Vector(da).normalized()*via; metti_lama_sb(s.H,mescola_sb(s.q,s.a,apre),s.pO,s.E,tuple(c),w,u,(0,1,0),b,cm)
@ripresa
def m06_uscita():
    S=Serb5(((-112,82,112),(-80,19,40),58,16,(-78,20,42)),coperchio=False,chiuso=True); S.livello(YC5); S.flusso(0,0,0); S.v.braccio(S.v.su_acqua(YC5)); [bpy.data.objects.remove(o) for o in [o for o in bpy.context.scene.objects if o.get('nome')=='uscita5' and o.name.startswith('leva')]]; e=bpy.data.objects.new('perno_u6',None); bpy.context.scene.collection.objects.link(e); PU=(-76.,21.7,40.); e.matrix_world=Matrix.Translation(v3(*PU)); L=leva_sb('uscita5'); [setattr(o,'parent',e) for o in L]; gira=lambda k: setattr(e,'rotation_euler',(0,0,math.pi-math.pi/2*(1-k))); H=ManoLeva6(PU)
    def anim(f): g,v,a=tempi_sb(f,(0,11,13,14,32,34,43)); gira(1-g); H.posa(1-g,110*v,a)
    return dict(n=52,anim=anim,camp=12,lastra=64,mobili=L+H.O,mar=.02,fuori_no=('mano','uscita5'))
# ---------- lo scarico si apre: la mano porta la leva lungo il tubo, e l'acqua scende nella griglia. (m05_scarico all'indietro farebbe salire l'acqua)
@ripresa
def m06_apre():
    S=Serb5(CSC_SB,coperchio=False,chiuso=True); L,gira=scarico_sb(S,0.); uscita_sb(); S.livello(7.7); S.w.hide_render=True; S.flusso(0,0,0); S.v.braccio(-.80); e,pe=esce5(S.D); H=ManoLevaSB(PS_SB,5.0,'right',True); area('luce_sc',v3(150,150,165),v3(66,12,42),(6,5),1150,(1,.97,.92))
    def anim(f): g,v,a=tempi_sb(f,(0,10,12,13,30,32,41)); gira(g); H.posa(g,110*v,a,b=(.12,.88,.46),da=(.22,.84,.50),b1=(.10,.92,.38)); pe(f,.62*sm(fra(f,17,34)))
    return dict(n=50,anim=anim,camp=10,lastra=60,mobili=[e]+L+H.O,mar=.02,fuori_no=('mano','scarico5'))
# ---------- il coperchio, con due mani, e l'acqua ferma: in avanti si toglie, all'indietro si rimette. Il rubinetto non si vede: così vale con la leva chiusa e con la leva aperta
@ripresa
def m06_coperchio():
    S=Serb5(((106,156,312),(28,99,36),50.5,11,(24,84,45)),chiuso=True); becco_sb(S); C0=[o.matrix_world.copy() for o in S.CO]; S.livello(YC5); S.flusso(0,0,0); S.v.braccio(S.v.su_acqua(YC5)); HR=mano_sb('right'); O,E,g,a=presa_c_sb(HR,6.24); sp_=np.array([-1.,1,1]); HH=[(mano_sb('left'),-1,O*sp_,np.diag(sp_)@E),(HR,1,O,E)]
    def anim(f):
        c=sm(fra(f,16,43)); u=66*c; [setattr(o,'matrix_world',Matrix.Translation(v3(0,u,0))@m) for o,m in zip(S.CO,C0)]; [setattr(o,'hide_render',bool(c>.985)) for o in S.CO]; v=1-sm(fra(f,1,9)); w=1-sm(fra(f,7,12)); ap=1-sm(fra(f,11,15))
        for H,q,O,E in HH: p=Vector((q*57.5,105.6+u,46 if q<0 else 42))+Vector((q*(6.5*w+62*v),18*v,52*v)); H.mo.hide_render=bool(v>.97 or c>.985); metti_lama_sb(H,mescola_sb(g,a,ap),O,E,tuple(p),(0,-1,0),(0,0,1),(q,0,0),(q*.70,.30,.65))
    return dict(n=56,anim=anim,camp=8,lastra=48,mobili=S.CO+HH[0][0].O+HH[1][0].O,mar=.03,fuori_no=('mano','coperchio9'))
# ---------- il giorno prima: le bottiglie sono già piene, e nella vasca si riempie il secondo secchio
if 'Vasca' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/doccia.py').read(),'doccia.py','exec'),globals())
def bottiglia6(x,z,m):
    pe,aq,ta=m; P=[(.001,.55),(2.2,.55),(3.1,.0),(3.7,.12),(4.15,.9),(4.2,1.6)]
    for y in (4.,7.,10.): P+=[(4.2,y),(4.02,y+.45),(4.2,y+.9)]
    P+=[(4.2,14.),(3.95,14.6),(3.95,20.),(4.2,20.6),(4.2,22.),(3.6,25.2),(2.3,28.2),(1.45,29.8),(1.32,30.4),(1.32,31.6),(1.75,31.7),(1.75,32.0),(1.30,32.1),(1.30,32.9)]; a=cil('bottiglia6',P,pe,64); b=cil('acqua_b6',[(.001,.75)]+[(max(.001,r-.16),max(.75,y)) for r,y in P[2:] if y<28.4]+[(2.05,28.5),(.001,28.5)],aq,64); c=cil('tappo_b6',[(1.36,31.95),(1.62,31.95),(1.66,32.1),(1.66,33.5),(1.55,33.7),(.001,33.7)],ta,40); O=[a,b,c]; [(o.__setitem__('nome','bottiglia6'),setattr(o,'matrix_world',Matrix.Translation(v3(x,0,z))@Matrix.Rotation(x*.7,4,'Z'))) for o in O]; return O
class AcquaSecchio6:
    def __init__(s,x,y,z,m,dx=0.,dz=0.): s.p=(x,y,z); s.c=(dx,dz); s.n,s.k=72,34; s.a=np.arange(s.n)*2*math.pi/s.n; s.o=oggetto('acqua_s6',[(0,0,0)]*(s.n*s.k+1),[(j*s.n+i,j*s.n+(i+1)%s.n,(j+1)*s.n+(i+1)%s.n,(j+1)*s.n+i) for j in range(s.k-1) for i in range(s.n)]+[(s.n*s.k,(i+1)%s.n,i) for i in range(s.n)],m); s.o['nome']='acqua'
    def livello(s,y,f=0.,forza=1.):
        R=9.3+3.1*(y-.6)/25.-.05; r=np.linspace(.03,1,s.k)[:,None]*R; X=r*np.cos(s.a)[None]; Z=r*np.sin(s.a)[None]; d=np.hypot(X-s.c[0],Z-s.c[1]); Y=forza*(.16*np.sin(d*1.9-f*1.1)*np.exp(-d/5.5)-.25*np.exp(-(d/1.3)**2)); V=np.stack([X+s.p[0],Y+s.p[1]+y,Z+s.p[2]],-1).reshape(-1,3); V=np.r_[V,[[s.p[0],s.p[1]+y+float(Y[0].mean()),s.p[2]]]]; s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
_BOT6=dict(g=[13.7, 18.1, 59.5, 21.3, -8.8, 32.4, 65.9, 26.5, -6.2, 31.2, 39.8, 22.1, -7.4, 38.5, 44.3, 26.2, 17.8, 29.0, 10.5, 10.8, -5.9],T=[[-0.1901, 0.34, 0.921, 54.2512], [0.978, -0.0168, 0.2081, 84.5429], [0.0863, 0.9403, -0.3293, 13.0815], [0.0, 0.0, 0.0, 1.0]],go=[66.0, 112.0, 46.0])
@ripresa
def m06_bottiglie():
    bagno3(((6,172,236),(17,46.5,50),31.5,12,(20,30,70))); Vasca(); bx,by,bz=rubinetto3(); m=(chiaro('pet6',(.86,.93,.97),.14,.03),chiaro('acqua6',(.70,.86,.94),.05,.02),mat('tappo6',c=(.05,.22,.60),r=.38)[0]); w=mat('acqua_s6',c=(.24,.44,.52),r=.05,spec=.6)[0]
    for i in range(6): bottiglia6(-36.+10.6*i,81.+(i%2)*1.2,m)
    s1=secchio('#5b8fb8'); s1.location=v3(46,0,87); s1.rotation_euler=(0,0,.5); AcquaSecchio6(46,0,87,w).livello(22.5,0,0.)
    s2=secchio('#5b8fb8'); s2.location=v3(bx-2.,14.5,36.); s2.rotation_euler=(0,0,-.3); A2=AcquaSecchio6(bx-2.,14.5,36.,w,2.,0.); F=FiloSB(acqua(sporca=.30,nome='getto6',tinta=(.80,.90,.94)),'acqua',.62,n=46,apre=.66,mosso=.10)
    le=min((o for o in bpy.context.scene.objects if o.get('nome')=='rubinetto3'),key=lambda o: abs(o.location.z-81.6*K)); bpy.context.view_layer.update(); L0=le.matrix_world.copy(); H=grana5n(_spazio_chiave()['Man10']('right',90.)); g0,T0,go=[np.array(_BOT6[k],float) for k in ('g','T','go')]; pe=np.array([52.,81.2,1.6]); apri=_spazio_chiave()['APRE10']
    def anim(f):
        k=1-sm(fra(f,36,41.5)); a=math.radians(24*k); R_=np.eye(4); R_[1:3,1:3]=[[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]]; R_[:3,3]=pe-R_[:3,:3]@pe; le.matrix_world=Matrix(np.array(W0)@R_@np.linalg.inv(np.array(W0)))@L0
        y=4.+19.*sm(fra1(f,-12.,42.)); A2.livello(y,f,1-sm(fra(f,41,50))); F.posa(f,(bx,by,bz),(0,-46.,64.),14.5+y,max(.10,k)**.7,1.,sm(fra(f,40.5,44.5)))
        v=1-sm(fra(f,27,35))+sm(fra(f,42.5,51)); ap=1-sm(fra(f,33.5,36))+sm(fra(f,41.5,43.5)); d=np.array([.72,.52,.46])*62*v; T=R_@T0; T[:3,3]+=d; H.posa(g0+apri*.9*ap,T,go+d); H.mo.hide_render=bool(v>.985)
    return dict(n=58,anim=anim,camp=10,lastra=60,mobili=[A2.o,F.o,le]+H.O,mar=.03,fuori_no=('acqua','mano'))
