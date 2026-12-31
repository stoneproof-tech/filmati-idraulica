
exec(compile(open('/home/claude/corso/lezioni/comuni/spaccato.py').read(),'spaccato.py','exec'),globals())
XP=-5.; YT=-6.6; RT=2.0; YB=-12.2; YM=-12.6; HL=-8.42

yt=lambda x: YT-(x-XP)*.016
def tubo_arco(P,r,sp,m,nome,a0,a1,n=28):
    A,B=Vector(P[0]),Vector(P[1]); t=(B-A).normalized(); a=t.cross(Vector((0,0,1))).normalized(); b=a.cross(t).normalized(); V=[]; an=[math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]
    for c in (A,B):
        for rr in (r,r-sp): V+=[tuple(v3(*(c+a*(rr*math.cos(q))+b*(rr*math.sin(q))))) for q in an]
    k=n+1; F=[]
    for i in range(n): F+=[(i,i+1,2*k+i+1,2*k+i),(k+i,3*k+i,3*k+i+1,k+i+1),(i,k+i,k+i+1,i+1),(2*k+i,2*k+i+1,3*k+i+1,3*k+i)]
    F+=[(0,2*k,3*k,k),(n,k+n,3*k+n,2*k+n)]; o=oggetto(nome,V,F,m); o['nome']=nome; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); [setattr(e,'smooth',e.calc_face_angle(0)<.7) for e in bm.edges]; bm.to_mesh(o.data); bm.free(); return o
def mats10():
    D={}; D['pp']=mat('pp10',c=(.33,.345,.36),r=.36)[0]; D['pps']=mat('pp10s',c=(.52,.545,.57),r=.42)[0]; D['br']=mat('bianco10',c=(.80,.80,.79),r=.40)[0]; D['ac']=mat('acc10',c=(.62,.63,.64),m=1.,r=.20)[0]; D['go']=mat('gom10',c=(.022,.022,.024),r=.55)[0]; D['pi']=mat('piatto10',c=(.84,.84,.82),r=.22,coat=.4)[0]; D['cr']=mat('cro10',c=(.80,.81,.82),m=1.,r=.10)[0]
    m,n=mat('acq10',c=(.16,.42,.52),r=.05,spec=.6); n.su('Alpha',.62); D['aq']=m; m,n=mat('get10',c=(.55,.78,.86),r=.03,spec=.8); n.su('Alpha',.55); D['ge']=m; D['ner']=mat('scarico10',c=(.44,.20,.075),r=.42)[0]; return D
def piatto10(m,intero=False):
    nx,nz=110,112 if intero else 56; X=np.linspace(-45,35,nx); Z=np.linspace(-40.5,40.5 if intero else -.02,nz); V=[]; F=[]
    def alto(x,z): b=min(x+45,35-x,z+41.,41.-z if intero else 99); q=np.clip(b/3.2,0,1); q=q*q*(3-2*q); d=math.hypot(x-XP,z); return 1.5*(1-q)+q*(-.95+.95*min(1,d/42)**1.0)
    for y in (None,-3.4):
        for z in Z:
            for x in X: V.append(tuple(v3(x,alto(x,z) if y is None else y,z)))
    N_=nx*nz; I=lambda i,j,k: k*N_+j*nx+i
    for j in range(nz-1):
        for i in range(nx-1): F+=[(I(i,j,0),I(i,j+1,0),I(i+1,j+1,0),I(i+1,j,0)),(I(i,j,1),I(i+1,j,1),I(i+1,j+1,1),I(i,j+1,1))]
    for i in range(nx-1): F+=[(I(i,nz-1,0),I(i,nz-1,1),I(i+1,nz-1,1),I(i+1,nz-1,0)),(I(i,0,0),I(i+1,0,0),I(i+1,0,1),I(i,0,1))]
    for j in range(nz-1): F+=[(I(0,j,0),I(0,j,1),I(0,j+1,1),I(0,j+1,0)),(I(nx-1,j,0),I(nx-1,j+1,0),I(nx-1,j+1,1),I(nx-1,j,1))]
    o=oggetto('piatto',V,F,m); o['nome']='piatto'; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); [setattr(e,'smooth',e.calc_face_angle(0)<.6) for e in bm.edges]; bm.to_mesh(o.data); bm.free()
    return scava(o,[torn_s('t',[(0,-6),(4.7,-6),(4.7,4),(0,4)],m,(XP,0,0))])
def piletta10(D,taglio=True):
    a=dict(da=0.,a=math.pi) if taglio else {}; c=(XP,0,0); O={}
    O['corpo']=scava(torn_s('piletta',[(4.75,-3.45),(6.9,-3.45),(6.9,-4.1),(5.65,-4.1),(5.65,YB),(0,YB),(0,YB+.35),(5.3,YB+.35),(5.3,-4.0),(4.75,-4.0)],D['pp'],c,**a),[tubo_s([(XP+1,YT,0),(XP+14,yt(XP+14),0)],RT-.2,.1,D['pp'],'t',cavo=False)])
    O['guarnizione']=torn_s('guarnizione10',[(4.8,-3.42),(6.8,-3.42),(6.8,-3.36),(4.8,-3.36)],D['go'],c,**a)
    O['ghiera']=torn_s('ghiera10',[(4.55,-3.9),(4.72,-3.9),(4.72,-.80),(5.75,-.72),(5.75,-.50),(4.30,-.55),(4.30,-3.9)],D['ac'],c,**a)
    O['bicchiere']=torn_s('bicchiere',[(3.45,-11.3),(3.70,-11.3),(3.70,-1.6),(4.22,-1.5),(4.22,-1.2),(3.3,-1.25),(3.45,-1.6)],D['br'],c,**a)
    O['griglia']=torn_s('griglia',[(0,-.42),(5.55,-.42),(5.55,-.12),(5.3,.02),(0,.02)],D['cr'],c,**a)
    O['acqua']=torn_s('acqua_sif',[(0,YB+.38),(5.27,YB+.38),(5.27,HL),(0,HL)],D['aq'],c,**a); return O
FORI10=[]
def casa10(cam=None,via=(),doccia=True,sotto=True):
    luce_stanza('apartment',330,.55,[('finestra',(-9,-26,15),(0,-2,0),(9,9),3000,(1,.985,.95)),('riempi',(16,-22,5),(1,0,-2),(9,9),1500,(.95,.975,1)),('salotto',(3,-17,-6),(1,10,-7),(7,3),620,(1,.93,.84)),('dietro',(2,-5,11),(1,3,3),(6,3),500,(1,1,1))]); D=mats10(); L=M_LAT(); FORI10.clear()
    # --- sopra: il bagno del vicino
    mattonelle(-82,98,0,112,0,20,smalto_s((.40,.56,.60),'smalto10'),.3,1.,'piastrelle',True,-41.) if True else None; bl('muro',-82,98,0,112,-54,-42,M_PARETE()); mattonelle(35.4,98,-41,0,0,20.7,smalto_s((.52,.50,.47),'pavim10'),.35,1.1,'pavimento'); mattonelle(-82,-45.4,-41,0,0,18.2,smalto_s((.52,.50,.47),'pavim10b'),.35,1.1,'pavimento')
    pi=piatto10(D['pi']); P=piletta10(D); s_=mat('sil10',c=(.80,.80,.78),r=.3)[0]
    for x in (-45.2,35.2): tubo_s([(x,.15,-41),(x,.15,-.1)],.45,.1,s_,'silicone',cavo=False,n=14)
    tubo_s([(-45,1.6,-40.7),(35,1.6,-40.7)],.45,.1,s_,'silicone',cavo=False,n=14)
    # --- il massetto con dentro il tubo dello scarico
    ma=bl('massetto',-82,98,YM,-1.1,-54,0,M_MAS(),.0); X1=108.
    scava(ma,[torn_s('t',[(0,YB-.1),(5.95,YB-.1),(5.95,-3.9),(7.1,-3.9),(7.1,3),(0,3)],L,(XP,0,0)),bl('t',-45.3,35.3,-3.45,2,-60,3,L,0),tubo_s([(XP,YT,0),(120,yt(120),0)],RT+.12,.1,L,'t',cavo=False),tubo_s([(XP+5,YT,0),(XP+11.0,yt(XP+11.0),0)],RT+1.42,.1,L,'t',cavo=False)])
    tu=tubo_arco([(XP+8.2,yt(XP+8.2),0),(X1,yt(X1),0)],RT,.18,D['pps'],'tubo_scarico',180,360); gi,go=P['dado'],P['gomma_tubo']
    # --- il solaio, e l'intonaco del soffitto
    c=M_CEM(); bl('solaio',-82,107,-16.7,YM-.05,-140,0,c); x=-82.
    while x<107:
        bl('solaio',x,min(107,x+10),-32.6,-16.6,-140,-.02,c); a,b=x+10,min(107,x+50)
        if b-a>6:
            n=max(1,round((b-a)/10)); pignatta(a,b,-32.6,-16.7,-90,-.01,n,2,1.1,L,'solaio'); w=(b-a-1.1)/n; h=(15.9-1.1)/2; FORI10.extend([(a+i*w+1.1,a+(i+1)*w,-32.6+j*h+1.1,-32.6+(j+1)*h) for i in range(n) for j in range(2)])
        x+=50
    bl('intonaco',-82,107,-34.1,-32.6,-140,0,M_INT())
    # --- il muro a destra, con la colonna
    for y0,y1 in ((0,112),(-122,-34.1)): bl('intonaco2',98,99.3,y0,y1,-41 if y0==0 else -140,0,M_INT()); pignatta(99.3,107.,y0,y1,-41 if y0==0 else -140,-.02,1,max(2,round((y1-y0)/11)),1.0,L,'muro')
    bl('cavedio',107,124,-122,112,-26,-22,M_MALTA()); bl('muro',122,130,-122,112,-60,-.05,M_MALTA()); tubo_s([(114.5,112,-9),(114.5,-122,-9)],5.5,.32,D['ner'],'colonna',cavo=True); tubo_s([(114.5,1,-9),(114.5,-24,-9)],6.3,.8,D['ner'],'colonna',cavo=True); tubo_s([(X1-3,yt(X1),-.6),(X1+3,yt(X1)-.4,-3.5),(114.5,yt(X1)-6,-9)],2.6,.3,D['ner'],'colonna',2.5,cavo=True)
    if sotto:                                                # --- sotto: il salotto
        bl('parete',-82,98,-122,-34.1,-141,-139,M_PARETE((.80,.74,.62)),0); bl('parete',-84,-82,-122,-34.1,-141,0,M_PARETE((.80,.74,.62)),0); bl('pavimento2',-82,107,-124,-122,-141,0,m_spac('parquet10',(.42,.29,.17),(.50,.36,.22),.45,.5,.1,.01),0)
        fi=mat('filo10b',c=(.03,.03,.03),r=.6)[0]; tubo_s([(-36,-34,-70),(-36,-66,-70)],.25,.1,fi,'lampada',cavo=False,n=12); torn_s('lampada',[(1.5,-66),(3.2,-66.5),(17,-79),(16.6,-79.3),(3,-67.2),(1.5,-67)],mat('para10',c=(.03,.16,.17),r=.35,coat=.4)[0],(-36,0,-70)); e,_=mat('bulbo10',c=(1,.93,.8),r=.3,em=3.); e.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.86,.66,1); torn_s('lampada',[(0,-77.5),(3.4,-76.5),(4.6,-73.6),(3.6,-70.6),(1.4,-68.4),(0,-68)],e,(-36,0,-70))
        bl('quadro10',34,74,-84,-54,-138.9,-137,mat('corn10',c=(.05,.04,.035),r=.4)[0],.2); bl('quadro10',36.2,71.8,-81.8,-56.2,-137.4,-136.8,m_spac('tela10',(.30,.42,.46),(.72,.60,.38),.8,.6,.1,.01),.0)
    if doccia:                                               # --- la colonna della doccia, dietro
        tubo_s([(-24,30,-37),(-24,112,-37)],1.1,.2,D['cr'],'doccia10',cavo=True); torn_s('doccia10',[(0,0),(2.6,0),(2.6,1.2),(0,1.2)],D['cr'],(-24,34,-38.5)); bl('doccia10',-33,-15,40,44.5,-40,-34,D['cr'],1.4)
    if cam: cam_cm(*cam)
    from types import SimpleNamespace; S=SimpleNamespace(D=D,P=P,piatto=pi,tubo=tu,giunto=gi,gomma=go); return S
C10A=((96,60,240),(13,-10,-14),42,13,(4,-8,0)); C10B=((70,34,164),(17,-15,-6),44,13,(8,-10,0))
STR10=[(XP+7.4,-9.4),(3.4,-12.4),(28.0,-12.9),(28.6,-16.7),(28.7,-32.7),(28.7,-34.1)]
def velo10(): F=[(a,b,c,d) for a,b,c,d in FORI10]; V=Velo(-14,72,-34.1,-1.2,.05,.16,buchi=F); V.ok[(V.X>XP+5.4)&(np.abs(V.Y-(YT-(V.X-XP)*.016))<RT+.12)]=0; V.ok[(np.abs(V.X-XP)<5.7)&(V.Y>YB-.1)]=0; V.ok[(V.X>XP+5.5)&(V.X<XP+10.9)&(np.abs(V.Y-(YT-(V.X-XP)*.016))<RT+1.38)]=0; V.ok[(V.Y>-3.5)&(V.X<35.3)]=0; return V
def acqua_tubo(D,liv=.7):
    r=RT-.19; h=liv; V=[]; F=[]; X=np.linspace(XP+5.2,107.5,60); w=math.sqrt(max(.01,r*r-(r-h)**2)); pr=[(-w,-r+h)]+[(-r*math.sin(q),-r*math.cos(q)) for q in np.linspace(math.acos((r-h)/r),0,8)]
    for x in X: V+=[tuple(v3(x,yt(x)+y,z)) for z,y in pr]+[tuple(v3(x,yt(x)-r+h,-.02))]
    k=len(pr)+1
    for i in range(len(X)-1): F+=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for j in range(k)]
    o=oggetto('acqua_tubo',V,F,D['aq']); o['nome']='acqua'; return o
def getto10(D,x=XP,z=-1.2,alto=42.,basso=-2.0,r=.75,nome='acqua'):
    n=20; Y=np.linspace(alto,basso,46); o=oggetto('getto10',[(0,0,0)]*(len(Y)*n),[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(Y)-1) for k in range(n)],D['ge']); o['nome']=nome
    def posa(f):
        V=[]
        for i,y in enumerate(Y):
            q=(alto-y)/(alto-basso); R=r*(1-.38*q)*(1+.10*math.sin(y*.55+f*1.9)+.06*math.sin(y*1.3+f*2.7)); a=.18*q*math.sin(y*.21+f*.8)
            V+=[tuple(v3(x+a+R*math.cos(2*math.pi*k/n)*(1+.10*math.sin(3*2*math.pi*k/n+y*.3+f)),y,z+R*math.sin(2*math.pi*k/n))) for k in range(n)]
        o.data.vertices.foreach_set('co',np.asarray(V,np.float32).ravel()); o.data.update()
    posa(0); return o,posa
def gocce10(n=5,seme=2): return [goccia_mesh() for _ in range(n)]
@ripresa
def e10_casa():
    casa10(C10A); print('ZONE',{k:dove_s(*p) for k,p in dict(bagno=(62,70,-30),massetto=(62,-4,0),solaio=(66,-22,0),salotto=(20,-95,-60),colonna=(114,60,0),tubo=(45,yt(45),0),piletta=(XP,-7,0)).items()}); return dict(n=1,anim=lambda f:None,camp=26,lastra=110)
MASCHERE10={}
def omografia(x0,x1,y0,y1,z=.05): return [dove_s(x,y,z) for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))]
def bagnato10(V,strada,k,largo=3.0,q=0.):
    A=V.lungo(strada,k,largo) if k>0 else np.zeros((V.h,V.w),np.float32)
    if q>0: A=np.maximum(A,np.clip(1.15-np.hypot((V.X-28.7)/(3+13*q),(V.Y+33.5)/(1.0+1.3*q))+V.N*.12,0,1)*(V.Y<-32.5))
    return A
def fermo10(cam,strada=None,k=1.,largo=3.0,q=0.,forza=1.,**kw):
    S=casa10(cam,**kw); V=velo10()
    if strada is None: V.o.hide_render=True
    else: V.metti(bagnato10(V,strada,k,largo,q))
    return S,V
@ripresa
def e10_asc_b(): fermo10(C10B); print('OMO',omografia(-14,72,-34.1,-1.2)); return dict(n=1,anim=lambda f:None,camp=26,lastra=120)
@ripresa
def e10_bag_b(): fermo10(C10B,STR10,1.,3.0,1.); return dict(n=1,anim=lambda f:None,camp=26,lastra=120)
# ---------- le tre prove: una sola cosa alla volta ----------
C10C=((58,30,124),(13,-7,-5),46,12,(4,-6,0))
def goccioline10(D,box,n,seme=3,lunga=1.):
    rg=np.random.default_rng(seme); G=[]
    for i in range(n): g=goccia_mesh(); g['nome']='acqua'; g.scale=(.030,.030,.13*lunga); G.append((g,rg.uniform(box[0],box[1]),rg.uniform(box[2],box[3]),rg.uniform(0,60)))
    def cade(f): [setattr(g,'location',v3(x,60-((y0+f*7.5)%61),z)) for g,x,z,y0 in G]
    return [g for g,*_ in G],cade
ST3=[(35.8,-1.0),(35.9,-3.6),(36.6,-12.6),(29.2,-13.2),(28.7,-32.7)]
@ripresa
def e10_asc_c(): fermo10(C10C,doccia=False,sotto=False); print('OMO',omografia(-14,72,-34.1,-1.2)); return dict(n=1,anim=lambda f:None,camp=26,lastra=120)
@ripresa
def e10_bag_c(): fermo10(C10C,STR10,.62,3.0,doccia=False,sotto=False); return dict(n=1,anim=lambda f:None,camp=26,lastra=120)
@ripresa
def e10_bag_c3():
    S=casa10(C10C,doccia=False,sotto=False); V=velo10(); V.ok[(V.X>35.25)&(V.X<37.5)&(V.Y>-3.6)]=1; V.metti(bagnato10(V,ST3,.66,2.3)); return dict(n=1,anim=lambda f:None,camp=26,lastra=120)
@ripresa
def e10_prova1():
    S=casa10(C10C,doccia=False,sotto=False); S.P['griglia'].hide_render=True; o,posa=getto10(S.D,XP-.2,-1.6,46.,-7.,.95); A=acqua_tubo(S.D,.85); al=torn_s('acqua_sif',[(3.72,HL-.2),(5.27,HL-.2),(5.27,HL+.75),(3.72,HL+.75)],S.D['aq'],(XP,0,0),da=0.,a=math.pi)
    def anim(f): posa(f)
    return dict(n=30,anim=anim,camp=10,lastra=96,mobili=[o],mar=.02)
@ripresa
def e10_prova2():
    S=casa10(C10C,doccia=False,sotto=False); T=torn_s('tappo10',[(0,-.35),(5.0,-.35),(5.6,.15),(5.4,.55),(1.1,.75),(0,.75)],mat('tappo10',c=(.03,.03,.032),r=.5)[0],(XP,0,0),da=0.,a=math.pi); X=np.linspace(-44.2,34.2,60); Z=np.linspace(-40.2,-.03,30); liv=.62
    def alto(x,z): b=min(x+45,35-x,z+41.); q=np.clip(b/3.2,0,1); q=q*q*(3-2*q); d=math.hypot(x-XP,z); return 1.5*(1-q)+q*(-.95+.95*min(1,d/42))
    x0,x1=-43.3,33.3; V=[tuple(v3(x,liv,z)) for z in (-39.4,-.04) for x in (x0,x1)]; F=[(0,1,3,2)]; XX=np.linspace(x0,x1,90); k=len(V); V+=[tuple(v3(x,liv,-.03)) for x in XX]+[tuple(v3(x,min(liv,alto(x,-.03)+.02),-.03)) for x in XX]; F+=[(k+i,k+i+1,k+90+i+1,k+90+i) for i in range(89)]; w=oggetto('acqua',V,F,S.D['aq'],False); w['nome']='acqua'
    n_=bl('nastro10',35.2,35.5,-.2,1.6,-41,-40.4,S.D['go'],0); n_.hide_render=True; S.P['griglia'].hide_render=True; return dict(n=1,anim=lambda f:None,camp=22,lastra=96)
@ripresa
def e10_prova3():
    S=casa10(C10C,doccia=False,sotto=False); G,cade=goccioline10(S.D,(24,43,-26,-1),60)
    def anim(f): cade(f)
    return dict(n=30,anim=anim,camp=8,lastra=96,mobili=G,mar=.02)
# ---------- la piletta esplosa: tutti i pezzi, in ordine ----------
def pezzi10(D):
    c=(0,0,0); O={}; O['griglia']=torn_s('griglia',[(0,-.42),(5.55,-.42),(5.55,-.12),(5.3,.02),(0,.02)],D['cr'],c); O['bicchiere']=torn_s('bicchiere',[(3.45,-11.3),(3.70,-11.3),(3.70,-1.6),(4.22,-1.5),(4.22,-1.2),(3.45,-1.2),(0,-1.2),(0,-1.5),(3.45,-1.5)],D['br'],c)
    ma=torn_s('bicchiere',[(.35,-1.2),(1.7,-1.2),(1.7,-1.0),(.35,-1.0)],D['br'],c); ma.parent=O['bicchiere']
    P=[(4.55,-3.6)]; y=-3.6
    while y<-1.05: P+=[(4.62,y),(4.80,y+.11),(4.62,y+.22)]; y+=.24
    O['ghiera']=torn_s('ghiera10',P+[(4.66,-.80),(5.75,-.72),(5.75,-.50),(4.30,-.55),(4.30,-3.6)],D['ac'],c); scava(O['ghiera'],[bl('t',a-.5,a+.5,-1.2,0,-6,6,D['ac'],0) for a in (0,)]) if False else None
    O['gomma_su']=torn_s('guarnizione_su',[(4.75,-.95),(5.65,-.95),(5.72,-.80),(5.65,-.66),(4.75,-.66)],D['go'],c); pz=bl('piatto',-13,13,-3.2,-.95,-13,13,D['pi'],.25); O['piatto']=scava(pz,[torn_s('t',[(0,-6),(4.75,-6),(4.75,4),(0,4)],D['pi'],c)])
    O['gomma_giu']=torn_s('guarnizione10',[(4.8,-3.75),(6.8,-3.75),(6.8,-3.35),(4.8,-3.35)],D['go'],c)
    co=torn_s('piletta',[(4.75,-3.80),(6.9,-3.80),(6.9,-4.45),(5.65,-4.45),(5.65,YB),(0,YB),(0,YB+.35),(5.3,YB+.35),(5.3,-4.2),(4.75,-4.2)],D['pp'],c); scava(co,[tubo_s([(4,YT,0),(9,YT-.05,0)],RT,.1,D['pp'],'t',cavo=False)]); us=tubo_s([(5.2,YT,0),(9.8,YT-.05,0)],RT+.42,.42,D['pp'],'piletta',cavo=True); O['corpo']=co; us.parent=co; Q=[(RT+.30,-1.35)]; y=-1.35
    while y<1.2: Q+=[(RT+.44,y),(RT+.66,y+.13),(RT+.44,y+.26)]; y+=.30
    fi=torn_s('piletta',Q+[(RT+.30,1.3)],D['pp'],c); fi.matrix_world=Matrix.Translation(v3(8.3,YT-.03,0))@Matrix.Rotation(math.radians(90),4,'Y'); fi.parent=co
    da=torn_s('giunto10',[(RT+.05,-1.5),(RT+.55,-1.5),(RT+1.15,-1.3),(RT+1.15,1.3),(RT+.72,1.3),(RT+.72,-.9),(RT+.05,-.9)],D['pps'],c,liscio=True); [setattr(q,'parent',da) for q in [scatola('giunto10',(math.cos(k*math.pi/12)*(RT+1.17)*K,math.sin(k*math.pi/12)*(RT+1.17)*K,0),(.16*K,.34*K,2.3*K),D['pps'],.05*K,rot=(0,0,k*math.pi/12)) for k in range(24)] if q.__setitem__('nome','giunto10') is None]; ro=Matrix.Translation(v3(10.2,YT-.05,0))@Matrix.Rotation(math.radians(90),4,'Y'); da.matrix_world=ro; O['dado']=da
    go=torn_s('gomma10',[(RT+.02,-.5),(RT+.25,-.5),(RT+.75,.35),(RT+.75,.5),(RT+.02,.5)],D['go'],c); go.matrix_world=Matrix.Translation(v3(9.9,YT-.05,0))@Matrix.Rotation(math.radians(90),4,'Y'); O['gomma_tubo']=go; O['tubo']=tubo_s([(8.2,YT-.03,0),(26,YT-.33,0)],RT,.18,D['pps'],'tubo_scarico',cavo=True); return O
ESP10=dict(griglia=(0,22.5,0),bicchiere=(0,20.0,0),ghiera=(0,6.6,0),gomma_su=(0,3.4,0),piatto=(0,0,0),gomma_giu=(0,-2.2,0),corpo=(0,-6.6,0),dado=(6.0,-6.6,0),gomma_tubo=(10.2,-6.6,0),tubo=(14.0,-6.6,0))
@ripresa
def e10_esploso():
    luce_stanza('apartment',330,.62,[('finestra',(-5,-9,8),(0,0,0),(5,5),720,(1,.985,.95)),('riempi',(7,-8,3),(0,0,0),(5,5),380,(.95,.975,1)),('dietro',(1,7,6),(0,0,0),(5,3),420,(1,1,1))]); D=mats10(); O=pezzi10(D); f_=bl('fondo10',-190,190,-38,-37,-190,80,m_spac('tavolo10',(.30,.32,.335),(.34,.36,.375),.75,.5,.1,.01),0); M0={k:o.matrix_world.copy() for k,o in O.items()}; bpy.context.view_layer.update(); M0={k:o.matrix_world.copy() for k,o in O.items()}
    cam_cm((44,33,118),(7.2,1.6,0),50,16,(0,-2,3))
    def anim(f):
        k=sm(fra(f,4,64))
        for n_,o in O.items(): d=ESP10[n_]; o.matrix_world=Matrix.Translation(v3(d[0]*k,d[1]*k,d[2]*k))@M0[n_]
    return dict(n=74,anim=anim,camp=10,lastra=60,mobili=[x for o in O.values() for x in [o]+list(o.children)],fuori_no=tuple(o['nome'] for o in O.values()),mar=.03)
# ---------- visto da sopra: il piatto intero, la piletta si apre con le mani ----------
def piatto_intero10(m): return piatto10(m,True)
def capelli10(P,m=None,nome='capelli',r=.028):
    m=m or mat('capelli10',c=(.030,.018,.010),r=.28,coat=.5)[0]; return [tubo_s(p,r,.01,m,nome,1.2,6,cavo=False) for p in P]
def ciocche10(L,seme=3,nome='capelli',m=None):
    m=m or mat('capelli10b',c=(.022,.013,.008),r=.24,coat=.6)[0]; rg=np.random.default_rng(seme); O=[]
    for a0,giro,giu,nf,la in L:
        V,F=[],[]; ph=rg.uniform(0,6.28,3); nk=30; lf=5
        for j in range(nf):
            o1,o2,o3=rg.normal(0,la*.5),rg.uniform(0,.24),rg.uniform(0,6.28); am=rg.uniform(.02,.09); fi=rg.uniform(.82,1.12); r_=rg.uniform(.011,.019); P=[]
            for i in range(nk):
                u=i/(nk-1)*fi; y=-1.75-(9.55+giu)*u; q=min(1,max(0,(-11.3-y)/max(.1,giu))); str_=(1-.35*u)*(1-.55*q)*(1+.5*math.sin(4.4*u+ph[2])**2); a=a0+giro*u+(o1*str_+am*math.sin(7*u*6.28/4+o3))/3.8+.13*math.sin(6.5*u+ph[0]); r=3.76+o2*(1-.3*q)-.35*q+.06*math.sin(5*u+ph[1]); P.append(np.array((r*math.sin(a)+.55*q*math.sin(4*u+ph[2])+.3*q*o1,y,r*math.cos(a)+.4*q*math.cos(3*u+ph[1]))))
            P=np.array(P); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; b=len(V)
            for i in range(nk):
                e=np.cross(T[i],(0.,0.,1.)); e/=max(1e-6,np.linalg.norm(e)); w=np.cross(T[i],e); rr=r_*(1 if i<nk-3 else (nk-1-i)/3+.15)
                for k in range(lf): V.append(tuple(v3(*(P[i]+rr*(math.cos(2*math.pi*k/lf)*e+math.sin(2*math.pi*k/lf)*w)))))
            F+=[(b+i*lf+k,b+i*lf+(k+1)%lf,b+(i+1)*lf+(k+1)%lf,b+(i+1)*lf+k) for i in range(nk-1) for k in range(lf)]
        o=oggetto(nome,V,F,m); o['nome']=nome; O.append(o)
    return O
def bagno_sopra(cam,gomma='vecchia'):
    luce_stanza('apartment',330,.60,[('finestra',(-9,-14,16),(0,0,0),(7,7),2100,(1,.985,.95)),('riempi',(12,-12,10),(0,0,0),(8,8),900,(.95,.975,1))]); D=mats10()
    mattonelle(-60,60,0,60,0,20,smalto_s((.40,.56,.60),'smalto10'),.3,1.,'piastrelle',True,-41.); mattonelle(35.4,98,-41,62,0,20.7,smalto_s((.52,.50,.47),'pavim10'),.35,1.1,'pavimento'); mattonelle(-100,-45.4,-41,62,0,18.2,smalto_s((.52,.50,.47),'pavim10b'),.35,1.1,'pavimento'); mattonelle(-45.2,35.2,41.2,62,0,20.1,smalto_s((.52,.50,.47),'pavim10c'),.35,1.1,'pavimento'); piatto_intero10(D['pi']); s_=mat('sil10',c=(.80,.80,.78),r=.3)[0]
    for x in (-45.2,35.2): tubo_s([(x,.15,-41),(x,.15,41)],.45,.1,s_,'silicone',cavo=False,n=14)
    tubo_s([(-45,1.6,-40.7),(35,1.6,-40.7)],.45,.1,s_,'silicone',cavo=False,n=14); tubo_s([(-45,.15,41.0),(35,.15,41.0)],.45,.1,s_,'silicone',cavo=False,n=14); O=pezzi10(D); [bpy.data.objects.remove(q) for k in ('piatto','tubo','dado','gomma_tubo') for q in [*O[k].children,O.pop(k)]]

    g=O['ghiera']; vg=mat('gomma_v10',c=(.12,.095,.07),r=.85)[0]
    if gomma=='vecchia': q=O['gomma_su']; q.data.materials.clear(); q.data.materials.append(vg); W=np.array([v.co for v in q.data.vertices]); a=np.arctan2(W[:,1],W[:,0]); W[:,2]=-.95*K+(W[:,2]+.95*K)*(1.+.20*np.sin(3*a+1)+.12*np.sin(8*a)); W[:,:2]*=(1+.006*np.sin(5*a)+.004*np.sin(9*a+1))[:,None]; q.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); q.data.update()
    ac=torn_s('acqua',[(0,HL),(5.25,HL),(5.25,HL-.2),(0,HL-.2)],mat('acqs10',c=(.10,.12,.10),r=.04)[0]); bpy.context.view_layer.update()
    for o in list(O.values())+[ac]: o.matrix_world=Matrix.Translation(v3(XP,0,0))@o.matrix_world
    bpy.context.view_layer.update(); cam_cm(*cam); O['_D']=D; O['_Mg']=O['gomma_su'].matrix_world.copy(); preme10(O,0.); return O
def preme10(O,k,M=None):
    s=.46+.54*k; z=-.95*K; O['gomma_su'].matrix_world=(M or O['_Mg'])@Matrix.Translation((0,0,z))@Matrix.Diagonal((1,1,s,1))@Matrix.Translation((0,0,-z))
C10S=((9,45,56),(-2.5,-.6,-4.5),42,13,(XP,0,2))
def sporco10(y0=-5.9):
    m,bs=mat('bicchiere_usato',c=(.80,.79,.75),r=.34); bs=bs.b; nt=m.node_tree; N=lambda t_: nt.nodes.new('ShaderNode'+t_); L=nt.links.new
    tc=N('TexCoord'); sx=N('SeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0])
    def rum(s,d=5.,sch=(1,1,1)): mp=N('Mapping'); mp.inputs['Scale'].default_value=sch; L(tc.outputs['Object'],mp.inputs[0]); q=N('TexNoise'); q.inputs['Scale'].default_value=s; q.inputs['Detail'].default_value=d; q.inputs['Roughness'].default_value=.62; L(mp.outputs[0],q.inputs['Vector']); return q.outputs[0]
    def mt(op,x,y=None,z=None):
        q=N('Math'); q.operation=op
        for i,v in enumerate((x,y,z)):
            if v is None: continue
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: L(v,q.inputs[i])
        return q.outputs[0]
    onda=mt('MULTIPLY',mt('SUBTRACT',rum(1.6/K/10),.5),1.1*K); zz=mt('ADD',sx.outputs[2],onda)
    def scala(v,a_,b_): q=N('MapRange'); q.interpolation_type='SMOOTHSTEP'; q.inputs['From Min'].default_value=a_; q.inputs['From Max'].default_value=b_; L(v,q.inputs['Value']); return q.outputs[0]
    sotto=scala(zz,(y0+.25)*K,(y0-.5)*K); riga=mt('MULTIPLY',scala(zz,(y0+.42)*K,(y0+.08)*K),scala(zz,(y0-.75)*K,(y0-.2)*K)); gr=scala(rum(9/K/10,8.),.40,.66); col=scala(rum(3.2/K/10,6.,(1,1,.16)),.42,.70)
    f1=mt('MULTIPLY',sotto,mt('ADD',.30,mt('MULTIPLY',col,.42))); f2=mt('MULTIPLY',riga,mt('ADD',.18,mt('MULTIPLY',gr,.80)))
    def mix(fa,x,c):
        q=N('Mix'); q.data_type='RGBA'; L(fa,q.inputs[0]); q.inputs[7].default_value=(*c,1)
        if isinstance(x,tuple): q.inputs[6].default_value=(*x,1)
        else: L(x,q.inputs[6])
        return q.outputs[2]
    L(mix(f2,mix(f1,(.80,.79,.75),(.33,.27,.17)),(.045,.034,.022)),bs.inputs['Base Color']); L(mt('SUBTRACT',.36,mt('MULTIPLY',sotto,.20)),bs.inputs['Roughness']); return m
@ripresa
def e10_apri():
    O=bagno_sopra(C10S); g,b=O['griglia'],O['bicchiere']; b.data=b.data.copy(); b.data.materials.clear(); b.data.materials.append(sporco10())
    Mg,Mb=g.matrix_world.copy(),b.matrix_world.copy()
    def anim(f):
        a=sm(fra(f,3,16)); c=sm(fra(f,14,30)); g.matrix_world=Matrix.Translation(v3(26*c,4*a+3*c-6.2*sm(fra(f,26,34)),6*c))@Mg@Matrix.Rotation(math.radians(-14*a*(1-c)),4,'X')
        u=sm(fra(f,34,60)); w=sm(fra(f,55,73)); q=sm(fra(f,69,83)); b.matrix_world=Matrix.Translation(v3(-15.5*w,15*u-3.55*q,4*w))
        b.matrix_world=b.matrix_world@Mb@Matrix.Rotation(math.radians(38*sm(fra(f,32,46))),4,'Z')
    return dict(n=88,anim=anim,camp=8,lastra=60,mobili=[g,b],fuori_no=('griglia','bicchiere'),mar=.03)
def chiave10(m):
    a=scatola('chiave10',(0,0,.0),(9.6*K,.42*K,2.6*K),m,.05*K); b=scatola('chiave10',(0,0,3.6*K),(1.5*K,.9*K,5.2*K),m,.2*K); c=scatola('chiave10',(0,0,6.6*K),(11.5*K,1.5*K,1.5*K),mat('manico10',c=(.62,.045,.03),r=.42,coat=.2)[0],.5*K); b.parent=a; c.parent=a; [q.__setitem__('nome','chiave10') for q in (a,b,c)]; return a
def svita10(gomma):
    O=bagno_sopra(C10S,gomma); [setattr(q,'hide_render',True) for q in (O['griglia'],O['bicchiere'],*O['bicchiere'].children)]; g,go=O['ghiera'],O['gomma_su']; k=chiave10(O['_D']['ac']); Mg,Mo=g.matrix_world.copy(),go.matrix_world.copy(); B=Matrix.Translation(v3(XP,.25,0))
    def anim(f):
        e=sm(fra(f,0,14)); q=sm(fra(f,16,58)); a=2*math.pi*2.2*q; h=.9*q; v=sm(fra(f,60,82)); R=Matrix.Rotation(a,4,'Z')
        k.matrix_world=Matrix.Translation(v3(0,14*(1-e)+h+11*v,0))@B@R; g.matrix_world=Matrix.Translation(v3(0,h+11*v,0))@Mg@R
        w=sm(fra(f,80,98)); g.matrix_world=Matrix.Translation(v3(24*w,0,4*w))@g.matrix_world; k.matrix_world=Matrix.Translation(v3(24*w,0,4*w))@k.matrix_world
        z=sm(fra(f,98,122)); preme10(O,sm(fra(f,18,44)),Matrix.Translation(v3(-3*z,7.5*z,6*z))@O['_Mg']@Matrix.Rotation(math.radians(55*z),4,'X'))
    return dict(n=130,anim=anim,camp=8,lastra=60,mobili=[g,go,k]+list(k.children),fuori_no=('ghiera10','guarnizione_su','chiave10'),mar=.03)
@ripresa
def e10_ghiera(): return svita10('vecchia')
@ripresa
def e10_nuova(): return svita10('nuova')

# ---------- il pavimento aperto: il piatto non c'è più, il massetto è rotto intorno al tubo ----------
def rum10(X,Y,g,seme=1):
    rg=np.random.default_rng(seme); h,w=X.shape; r=abs(X[0,1]-X[0,0]); return cv2.resize(rg.normal(0,1,(max(3,int(h*r/g)+2),max(3,int(w*r/g)+2))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def aperto10(cam,tutto=True):
    luce_stanza('apartment',330,.55,[('finestra',(-8,-13,17),(1,0,0),(6,6),2300,(1,.985,.95)),('riempi',(13,-12,9),(1,0,0),(8,8),760,(.95,.975,1))]); D=mats10(); GR=smalto_s((.52,.50,.47),'pavim10')
    mattonelle(-100,120,0,60,0,20,smalto_s((.40,.56,.60),'smalto10'),.3,1.,'piastrelle',True,-41.)
    for x0,x1,z0,z1 in ((56.2,118,-41,62),(35.4,56.1,20.8,62),(35.4,56.1,-41,-20.8),(-100,-45.4,-41,62)): mattonelle(x0,x1,z0,z1,0,20.7,GR,.35,1.1,'pavimento')
    mattonelle(-45.2,35.2,41.2,62,0,20.1,smalto_s((.52,.50,.47),'pavim10c'),.35,1.1,'pavimento')
    r=.42; xs=np.arange(-52,66,r); zs=np.arange(-42.2,47,r); X,Z=np.meshgrid(xs,zs); n1,n2,n3=rum10(X,Z,7,3),rum10(X,Z,2.2,4),rum10(X,Z,.9,5); base=np.where(X<35.4,-3.5,-1.5)+.10*n2+.07*n3; d=np.where(X>XP,np.abs(Z),np.hypot(X-XP,Z)); lar=8.2+5.2*np.exp(-((X-XP)/9.)**2)-1.0*np.clip((X-30)/20,0,1); q=(d+1.5*n1+.6*n2-lar)/1.6; k=np.clip(.5+q*.5,0,1); k=k*k*(3-2*k); fondo=-12.4+.35*n1+.22*n2+.12*n3; H=fondo*(1-k)+base*k; W=np.maximum.reduce([X-57.0,np.zeros_like(X)]); H=np.where((X>35.4)&(np.abs(Z)>20.4+.5*n2),-1.2,H); u=np.clip((X-55.6-.5*n2)/1.2,0,1); H=H*(1-u)-1.2*u; H=np.where((X<-45.3)|(Z>41.2),-1.2,H)
    ny,nx=X.shape; V=np.stack([X*K,-Z*K,H*K],-1).reshape(-1,3); I=np.arange(ny*nx).reshape(ny,nx); F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4); m=m_spac('massetto_r',(.47,.45,.415),(.58,.56,.52),.96,3.2,.9,.04,((.42,.40,.36),(.68,.66,.62)),7.); o=oggetto('massetto',V.tolist(),F.tolist(),m); o['nome']='massetto'

    rg=np.random.default_rng(8); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1.); me=bpy.data.meshes.new('calc'); bm.to_mesh(me); bm.free()
    for i in range(70):
        a=rg.uniform(0,1); x,z=(rg.uniform(-40,54),rg.choice([-1,1])*rg.uniform(11,24)) if a<.75 else (rg.uniform(-18,50),rg.uniform(-7,7)); s=rg.uniform(.35,1.7)*(1 if a<.75 else .6); q=bpy.data.objects.new('calcinacci',me.copy()); W_=np.array([v.co for v in q.data.vertices]); W_*=(1+rg.normal(0,.16,len(W_)))[:,None]; q.data.vertices.foreach_set('co',W_.astype(np.float32).ravel()); q.data.materials.append(m); bpy.context.scene.collection.objects.link(q); y=float(H[min(ny-1,max(0,int((z+42.2)/r))),min(nx-1,max(0,int((x+52)/r)))]); q.location=v3(x,y+s*.35,z); q.scale=(s*K,s*K*rg.uniform(.6,1),s*K*rg.uniform(.45,.8)); q.rotation_euler=tuple(rg.uniform(0,6,3)); q['nome']='calcinacci'
    O=pezzi10(D); [bpy.data.objects.remove(q) for k_ in ('piatto','griglia','bicchiere','ghiera','gomma_su') for q in [*O[k_].children,O.pop(k_)]]; bpy.data.objects.remove(O.pop('tubo')); O['tubo']=tubo_s([(8.0,YT-.03,0),(76,YT-1.1,0)],RT,.18,D['pps'],'tubo_scarico',cavo=True); bpy.context.view_layer.update()
    for q in O.values(): q.matrix_world=Matrix.Translation(v3(XP,0,0))@q.matrix_world
    bpy.context.view_layer.update(); cam_cm(*cam); O['_D']=D; O['_M']=(o,X,Z,H,base); return O
C10T=((26,74,92),(9,-6,3),42,13,(6,-6,0)); C10U=((20,34,44),(7.5,-7,0),46,12,(6,-6,0))
@ripresa
def e10_aperto():
    aperto10(C10T); a,o=attrezzo('mazzetta'); o.matrix_basis=W0@Matrix.Translation((-14,-.4,31))@Matrix.Rotation(math.radians(12),4,'Y')@Matrix.Rotation(math.radians(-90),4,'X'); return dict(n=1,anim=lambda f:None,camp=24,lastra=110)
def giunto10(nuova):
    O=aperto10(C10U); d,g,t=O['dado'],O['gomma_tubo'],O['tubo']; Md,Mg,Mt=[q.matrix_world.copy() for q in (d,g,t)]; g.data.materials.clear(); g.data.materials.append(O['_D']['go'] if nuova else mat('gomma_v10b',c=(.13,.10,.07),r=.85)[0])
    if not nuova: W=np.array([v.co for v in g.data.vertices]); a=np.arctan2(W[:,1],W[:,0]); W[:,2]+=.045*np.exp(-((a-1.0)/.5)**2)+.012*np.sin(6*a); g.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); g.data.update()
    def anim(f):
        q=sm(fra(f,6,44)); v=2.6*q; e=sm(fra(f,42,62)); d.matrix_world=Matrix.Translation(v3(v+8.0*e,0,0))@Matrix.Translation(Md.translation)@Matrix.Rotation(-2*math.pi*2.4*q,4,'X')@Matrix.Translation(-Md.translation)@Md
        s=sm(fra(f,60,80)); t.matrix_world=Matrix.Translation(v3(7.6*s,0,0))@Mt; d.matrix_world=Matrix.Translation(v3(4.2*s,0,0))@d.matrix_world; g.matrix_world=Matrix.Translation(v3(1.2*e+4.4*s,0,0))@Mg; z=sm(fra(f,80,104)); g.matrix_world=Matrix.Translation(v3(-2.0*z,9.5*z,8*z))@g.matrix_world@Matrix.Rotation(math.radians(-50*z),4,'Y')
    return dict(n=112,anim=anim,camp=8,lastra=64,mobili=[d,g,t]+list(d.children),fuori_no=('giunto10','gomma10','tubo_scarico'),mar=.03)
@ripresa
def e10_giunto(): return giunto10(False)
@ripresa
def e10_giunto2(): return giunto10(True)
@ripresa
def e10_asciutto():
    O=aperto10(C10U); D=O['_D']; ca=m_spac('carta10',(.86,.86,.84),(.93,.93,.92),.95,8.,.5,.01); nx,nz=84,60; X,Z=np.meshgrid(np.linspace(3.5,20.5,nx),np.linspace(-5.2,7.6,nz)); bpy.context.view_layer.update(); te=[q for q in bpy.context.scene.objects if q.get('nome')=='massetto'][0]
    for q in list(bpy.context.scene.objects):
        if q.get('nome')=='calcinacci' and 2.5<q.location.x/K<21.5 and -6.5<-q.location.y/K<9: bpy.data.objects.remove(q)
    HT=np.array([[(lambda r: r[1].z/K if r[0] else -12.)(te.ray_cast(Vector((x*K,-z*K,5.)),Vector((0,0,-1)))) for x in X[0]] for z in Z[:,0]],np.float32); HT=np.clip(HT,-13.,-3.); GI=lambda q,s: cv2.GaussianBlur(q,(0,0),s); H=np.maximum(GI(cv2.dilate(HT,np.ones((5,5),np.uint8)),6.)+.10,cv2.dilate(HT,np.ones((3,3),np.uint8))+.10); H=GI(H,1.6)+.12+.07*np.sin(X*1.3+Z*.7)+.05*np.sin(X*.6-Z*1.9); I=np.arange(nx*nz).reshape(nz,nx); w=oggetto('carta',np.stack([X*K,-Z*K,H*K],-1).reshape(-1,3).tolist(),np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),ca); w['nome']='carta'; mg,ng=mat('get10b',c=(.82,.90,.92),r=.02,spec=.8); ng.su('Alpha',.40); o,posa=getto10({**D,'ge':mg},XP,0.,40.,-8.,.62); s_=torn_s('acqua',[(0,HL+.3),(5.25,HL+.3),(5.25,HL),(0,HL)],mat('acqs10',c=(.10,.12,.10),r=.04)[0],(XP,0,0))
    def anim(f): posa(f)
    return dict(n=30,anim=anim,camp=8,lastra=64,mobili=[o],mar=.02)
@ripresa
def e10_amianto():
    casa10(((150,58,170),(66,16,-20),44,13,(114,20,0))); m=m_spac('amianto10',(.36,.37,.36),(.50,.51,.49),.98,2.6,1.,.05,((.30,.31,.30),(.60,.60,.58)),5.)
    for o in bpy.data.objects:
        if o.get('nome')=='colonna' and o.type=='MESH': o.data.materials.clear(); o.data.materials.append(m)
    return dict(n=1,anim=lambda f:None,camp=24,lastra=110)
