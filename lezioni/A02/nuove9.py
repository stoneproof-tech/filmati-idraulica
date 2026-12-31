

if 'TesterDue' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/tester_due.py').read(),'tester_due.py','exec'),globals())
_ev9=lambda n,d: eval(__import__('os').environ.get(n,d))
MANI9=('mano','manico_luci','manico_due','punta_due','anello_due','luci_due','cavo_due')
def cucina9(cam,luce=1.):
    luce_stanza('apartment',330,.70,[('finestra',(-8,-14,20),(0,0,11.4),(6,6),1500*luce,(1,.985,.95)),('riempi',(11,-12,14),(0,0,11.4),(6,6),520*luce,(.95,.975,1))]); mattonelle(-75,75,100.2,175,0,15,smalto_s((.62,.63,.58),'smalto_a2'),.3,1.,'piastrelle',True,0.); bl('muro',-80,80,60,180,-6,-1.0,M_PARETE()); pi=bl('piano_a2',-80,80,96,100,-.5,62,m_spac('piano_a2',(.36,.25,.16),(.46,.33,.21),.38,.5,.12,.01),.35); pi['nome']='piano_a2'; cam_cm(*cam)
DUE9=dict(cam=((1,152,60),(1.5,100.5,31.5),50,10,(1,101,28)),A=((-2.,101.52,14.),(.45,0,.893)),B=((-15.5,101.30,19.),(.45,0,.893)),F=((15.5,100.72,15.5),(.45,0,.893)),m=[(12.6,100.27,42.4),(7.6,100.27,45.4),(1.,100.27,44.6),(-4.0,100.27,41.4)],da=(0,.86,.50),marg=(.05,.05))
@ripresa
def a02_due():
    G=DUE9; cucina9(G['cam']); T=TesterDue()
    def anim(f): T.metti(0,*G['A'],(0,1,0)); T.metti(1,*G['B'],(0,1,0)); T.tira_cavo(mezzo=G['m'],dritto=2.2); T.accendi(0)
    anim(0); cercafase2(*G['F'],(0,1,0)); v=lambda p,d,l: Vector(p)+Vector(d).normalized()*l; inquadra([v(*G['A'],0),v(*G['A'],26),v(*G['B'],0),v(*G['B'],20)+Vector((-3,0,0)),v(*G['B'],6)+Vector((-2.2,0,0)),v(*G['F'],0),v(*G['F'],13.5)+Vector((1.,0,0)),(5,100.3,46.)],G['da'],marg=G['marg'],f=11,fuoco=(2,101.5,26)); return dict(n=1,anim=anim,camp=20,lastra=92,mobili=T.O,mio=dict(T=T))
def presa9(X,Y):
    O=presa2(X,Y); n_=bpy.data.materials['presa_n2']
    for k in (-1,0,1):
        for j in (1.3,0,-1.3): nome={(0,1.3):'foro_su',(0,-1.3):'foro_giu'}.get((k,j),'presa'); q=tubo_s([(X+k*2.36,Y+j,.60),(X+k*2.36,Y+j,1.02)],.249,.1,n_,nome,cavo=False,n=28); q['nome']=nome; O.append(q)
    return O
CAM9P=_ev9('CAM9P','((-9,160,45),(1.8,114,10.5),52,10,(1,116,6))')
PRESA9=dict(d0=(.27,.13,.95),d1=(-.27,-.13,.95),bR=(.3,.9,0),bL=(-.3,.9,0),gR=(17,103,66),gL=(-22,102,62),obl=50.,via=4.)
@ripresa
def a02_presa():
    X,Y=0.,116.; cucina9(CAM9P); presa9(X,Y); T=TesterDue(); R_,L_=Mano('right',k=K),Mano('left',k=K); P0,P1=Vector((X,Y+1.3,-.15)),Vector((X,Y-1.3,-.15)); cam=Vector(CAM9P[0]); G=PRESA9
    def anim(f):
        i=f/1.25; a=1-sm(fra(i,2,11)); b=1-sm(fra(i,14,21)); s=1.55*b+G['via']*a; w=Vector((1.2,.6,0))*a
        for k,P,d,q in ((0,P0,G['d0'],1),(1,P1,G['d1'],-1)): d=Vector(d).normalized(); p=P+d*s+w*q; T.metti(k,p,d,cam-(p+d*10))
        T.accendi(sum(1 for t in (24,25,26,27,28) if i>=t-.01)); T.tira_cavo(quanto=15,giu=(.1,-1,.35))
        T.mano(R_,0,G['bR'],G['gR'],obl=G['obl']); T.mano(L_,1,G['bL'],G['gL'],obl=G['obl'])
    return dict(n=46,anim=anim,camp=10,lastra=76,mobili=T.O+R_.O+L_.O,mar=.03,fuori_no=MANI9,mio=dict(T=T,R_=R_,L_=L_))
# ---------- lo scaldabagno senza calotta: i fili di prima, ma il blu sta a sinistra e il marrone a destra (così le tre misure si fanno muovendo una mano per volta, senza incrociare le braccia), e la terra ha una vite con il taglio
def fili9(Z):
    S1,S2,L=fili_boiler2(Z,P2T); m_=lambda o,m: o.data.materials.__setitem__(0,m); fm,fb=[next(q.data.materials[0] for q in L if q.get('nome')==n) for n in ('filo_fase','filo_neutro')]
    for q in L:
        if q.get('nome')=='filo_fase': q['x9']='filo_neutro'
        elif q.get('nome')=='filo_neutro': q['x9']='filo_fase'
    for q in L:
        if q.get('x9'): q['nome']=q['x9']; m_(q,fb if q['x9']=='filo_neutro' else fm)
    for q in L[1:4]: q['nome']='vite_neutro'
    for q in L[6:9]: q['nome']='vite_fase'
    d=next(q for q in L if q.name.startswith('dado2')); L.remove(d); bpy.data.objects.remove(d); ST=Vector((-5.3,109.24,30.8)); zi=mat('zinc_v9',c=(.60,.61,.62),m=1.,r=.30)[0]; bu=bpy.data.materials['buio_v2']
    v=cil('vite_t9',[(.001,0),(.46,0),(.56,.06),(.60,.14),(.60,.38),(.74,.40),(.74,.48),(.001,.48)],zi,44); v.matrix_world=Matrix.Translation(v3(*ST)); t=scatola('taglio_t9',(0,0,0),(.96*K,.12*K,.07*K),bu,.0); t.matrix_world=W0@Matrix.Translation(ST+Vector((0,.018,0)))@Matrix.Rotation(.5,4,'Y')@W0.inverted()
    for q in (v,t): q['nome']='vite_terra'; L.append(q)
    for q in L:
        if q.name.startswith('occhiello2'): q['nome']='vite_terra'
    ca=next(q for q in L if q.get('nome')=='cavo_boil'); gr=ca.data.materials[0]; L.remove(ca); bpy.data.objects.remove(ca); G=(-2.4,P2T[1]-1.1,33.0)
    q=CavoV([(-25,109.6,4),(-17,109.2,16),(-12.0,108.6,26.9),(-8.1,107.6,27.6),(-5.7,106.75,30.5),(-4.3,107.0,32.4),G],.40,gr,'cavo_boil',n=20,q=130).o; q['nome']='cavo_boil'; q.data.polygons.foreach_set('use_smooth',[True]*len(q.data.polygons)); L.append(q)
    te=next(q for q in L if q.get('nome')=='filo_terra' and q.name.startswith('filo_terra')); gm=te.data.materials[0]; L.remove(te); bpy.data.objects.remove(te); q=CavoV([(-3.2,G[1],G[2]+.16),(-2.3,G[1]+.25,G[2]+.35),(-3.1,108.75,33.2),(-4.4,109.35,32.4),(-5.3,109.66,31.6)],.155,gm,'filo_terra',n=14,q=70).o; q['nome']='filo_terra'; q.data.polygons.foreach_set('use_smooth',[True]*len(q.data.polygons)); L.append(q)
    return S1,S2,ST,L
CAM9T=_ev9('CAM9T','((12,84,80),(.6,102.8,29.5),53,12,(3,106,31))')
TES9=dict(d0=(.25,-.88,.40),d1=(-.26,-.87,.42),d2=(-.38,-.85,.37),bR=(.5,0,.85),bL=(-.5,0,.85),gR=(22,64,66),gL=(-20,68,64),obl=48.)
class Misura9:
    def __init__(s,cam):
        s.Z=boiler2(cam); s.blu,s.mar,s.ter,s.N=fili9(s.Z); s.T=TesterDue(); s.R,s.L=Mano('right',k=K),Mano('left',k=K); s.cam=Vector(cam[0]); s.O=s.T.O+s.R.O+s.L.O
    def posa(s,p0,d0,p1,d1):
        G=TES9; T=s.T; d0,d1=Vector(d0).normalized(),Vector(d1).normalized(); T.metti(0,p0,d0,s.cam-(Vector(p0)+d0*10)); T.metti(1,p1,d1,s.cam-(Vector(p1)+d1*10)); T.tira_cavo(quanto=18); a,b=Vector(p0)-s.mar,Vector(p1)-s.blu; T.mano(s.R,0,G['bR'],Vector(G['gR'])+a*.6,obl=G['obl']); T.mano(s.L,1,G['bL'],Vector(G['gL'])+b*.6,obl=G['obl'])
@ripresa
def a02_tester():
    M=Misura9(CAM9T); G=TES9; d0,d1=Vector(G['d0']).normalized(),Vector(G['d1']).normalized(); su=Vector((0,.03,0))
    def anim(f): i=f/1.25; a,b=1-sm(fra(i,1.5,14)),1-sm(fra(i,14.5,27)); M.posa(M.mar+su+d0*3.2*min(1.,a*3)+Vector((9,-24,9))*a**1.25,G['d0'],M.blu+su+d1*3.2*min(1.,b*3)+Vector((-11,-24,9))*b**1.25,G['d1'])
    return dict(n=45,anim=anim,camp=10,lastra=76,mobili=M.O,mar=.03,fuori_no=MANI9,mio=dict(M=M))
@ripresa
def a02_terra():
    M=Misura9(CAM9T); G=TES9; su=Vector((0,.03,0)); D=lambda q: Vector(q).normalized()
    def passa(a,b,da,db,u,via,av):
        d=(D(da)*(1-sm(u))+D(db)*sm(u)).normalized(); w=min(1.,max(0.,math.sin(math.pi*u))**.6); return a.lerp(b,sm(min(1.,max(0.,(u-.12)/.76))))+d*via*w+Vector((0,0,av*w)),tuple(d)
    def anim(f):
        i=f/1.25; p1,d1=passa(M.blu,M.ter,G['d1'],G['d2'],fra1(i,2.5,20),2.8,2.2); p0,d0=passa(M.mar,M.blu,G['d0'],G['d0'],fra1(i,28,43),1.7,.8); M.posa(p0+su,d0,p1+su,d1)
    return dict(n=63,anim=anim,camp=10,lastra=76,mobili=M.O,mar=.03,fuori_no=MANI9,mio=dict(M=M))
def palmo9(H,centro,dita,su=(0,1,0),pieghe=(4,6,4),poll=(18,-6,10,6,0),avanti=1.5,gomito=None):
    S=H.S; R={}; [R.__setitem__(f+x,rot4('x',-g)) for f in DITA for x,g in zip(('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal'),pieghe)]; a=poll; R.update({'thumb-metacarpal':rot4('y',a[0])@rot4('x',-a[1])@rot4('z',a[4]),'thumb-phalanx-proximal':rot4('x',-a[2]),'thumb-phalanx-distal':rot4('x',-a[3])})
    eP=Vector(su).normalized(); eD=Vector(dita); eD=(eD-eP*eD.dot(eP)).normalized(); eA=eD.cross(eP)*(-1 if H.dx else 1); W=np.c_[np.array(dir2(eA)),np.array(dir2(eP)),np.array(dir2(eD))]; Q=W@np.linalg.inv(np.c_[H.A,H.P,H.D]); c_=H.P*H.palmo+np.array([0,H.mcp-avanti,0])+H.A*H.zc; T=np.eye(4); T[:3,:3]=Q*H.k; T[:3,3]=np.array(v3(*centro))-Q@c_*H.k
    H.piega_braccio=tuple(dir2((Vector(gomito)-Vector(centro)).normalized())) if gomito is not None else None; H.scrivi(R,T); allunga2(H); V=np.empty(len(H.mo.data.vertices)*3,np.float32); H.mo.data.vertices.foreach_get('co',V); V=V.reshape(-1,3)[:len(S.V)]/K; return np.c_[V[:,0],V[:,2],-V[:,1]]
CAL9=dict(centro=(-7.1,101.95,27.),dita=(.30,0,-1.),gomito=(-17,66,72),pieghe=(4,6,4),poll=(18,-6,10,6,0),avanti=1.5)
@ripresa
def a02_calotta():
    Z=boiler2(CAM9T,aperto=False); NF=fili9(Z)[3]; Z.libera('boil.vite_calotta'); c=Vector(in_cm(Z.centro('boil.vite_calotta'))); A_,u=attrezzo('cacciavite_croce'); H=Mano('left',k=K); G=CAL9; y0=[None]
    def anim(f):
        i=f/1.25; m=1-sm(fra(i,1,9)); e=1-sm(fra(i,8,14)); t=fra1(i,15,29); v=sm(fra(i,30,37)); s=sm(fra(i,39,64)); giu=Vector((-3*s,-31*s,5*s))
        u.matrix_basis=W0@Matrix.Translation(c+Vector((3*e+28*v,-.6-.8*t-14*e-14*v,3*e+22*v)))@Matrix.Rotation(math.pi,4,'X')@Matrix.Rotation(t*2*math.pi*2,4,'Y'); M=Matrix.Translation(c+Vector((14*v,-.8*t-30*v,10*v)))@Matrix.Rotation(-t*2*math.pi*2,4,'Y')@Matrix.Translation(-c)@Z.MW['boil.vite_calotta']; Z.metti('boil.vite_calotta',M); [setattr(o,'hide_render',v>.98) for o in Z.oggetti('boil.vite_calotta')]
        Z.metti('boil.calotta',Matrix.Translation(giu)@Z.MW['boil.calotta']); w=Vector((-12,-26,12))*m**1.2
        if y0[0] is None: V=palmo9(H,G['centro'],G['dita'],pieghe=G['pieghe'],poll=G['poll'],avanti=G['avanti'],gomito=G['gomito']); q=np.hypot(V[:,0],V[:,2]-25)<7.9; y0[0]=float(V[q,1].max()-101.99); print('la mano si abbassa di',round(y0[0],2),'cm: adesso tocca la calotta senza entrarci',flush=True)
        palmo9(H,Vector(G['centro'])-Vector((0,y0[0],0))+giu+w,G['dita'],pieghe=G['pieghe'],poll=G['poll'],avanti=G['avanti'],gomito=Vector(G['gomito'])+giu*.6+w*.6)
    return dict(n=86,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('boil.calotta','boil.vite_calotta')+A_.oggetti('a.cacciavite_croce')+H.O,mar=.03,fuori_no=('mano','boil.calotta','boil.vite_calotta','cacciavite_croce'),mio=dict(H=H,Z=Z,y0=y0))
# ---------- dove si mette il rilevatore di monossido: la cucina intera, dal piano dei fornelli al soffitto. Muro z=0, soffitto a 270, caldaia in x=0; il rilevatore va a due metri dal suo fianco
XR9,YR9=222.,246.
def finestra9(x0,x1,y0,y1):
    bi=mat('inf9',c=(.80,.79,.76),r=.34,coat=.25)[0]; f_=Figura('fuori9b',900,1200); f_.metti(fuori9().crop((200,0,1000,1067))); m=bpy.data.materials.new('fuori_m9'); n=N(m); n.su('Base Color',(0,0,0,1)); n.su('Roughness',1.); t=f_.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Emission Color',t.outputs[0]); n.su('Emission Strength',1.5); o=oggetto('cielo_f9',[tuple(v3(x,y,.5)) for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,1,2,3)],m,False); o['nome']='finestra'; u=o.data.uv_layers.new(name='UV'); [setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]
    xm=(x0+x1)/2
    for a in ((x0-5,x0+3,y0-5,y1+5,0,5),(x1-3,x1+5,y0-5,y1+5,0,5),(x0-4.9,x1+4.9,y0-5,y0+3,0,4.9),(x0-4.9,x1+4.9,y1-3,y1+5,0,4.9),(xm-4.5,xm+4.5,y0+2,y1-2,1,6.2),(x0+2,x0+8,y0+2,y1-2,1,5.6),(x1-8,x1-2,y0+2,y1-2,1,5.6),(x0+2,x1-2,y0+2,y0+9,1,5.5),(x0+2,x1-2,y1-9,y1-2,1,5.5)): scat('finestra',*a,bi,.3)
    scat('finestra',xm-1.1,xm+1.1,(y0+y1)/2-7,(y0+y1)/2+7,6,8.4,mat('man9',c=(.55,.55,.57),m=1.,r=.28)[0],.4); scat('davanzale',x0-9,x1+9,y0-8,y0-5,0,8.5,bi,.5)
def tenda9(x0,x1,y0,y1,z=14.5):
    te,n=mat('tenda_m9',c=(.34,.47,.56),r=.92,sss=.10); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':7.,'Detail':5.}); b=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.25,'Distance':.03}); n.su('Normal',b.outputs[0]); X=np.linspace(0,1,150); Y=np.linspace(0,1,40); V=[]
    for v in Y:
        for u in X: k=1+.10*v; q=u*(x1-x0)*k; V.append(tuple(v3(x0+q-(x1-x0)*.05*v,y1-v*(y1-y0),z+(1.5+.9*v)*math.sin(2*math.pi*u*7.3+.5*math.sin(3*v))+.7*math.sin(2*math.pi*u*3.1+2*v)))) 
    F=[(j*150+i,j*150+i+1,(j+1)*150+i+1,(j+1)*150+i) for j in range(39) for i in range(149)]; o=oggetto('tenda',V,F,te); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.02; o['nome']='tenda6'
    le=legno_c('bast9',(.20,.11,.055),(.40,.25,.14),0); q=cil('bastone9',[(.001,0),(1.3,0),(1.3,1.),(1.3,127),(.001,127)],le,28); q.matrix_world=Matrix.Translation(v3(x1+7,y1+1.5,z))@Matrix.Rotation(math.pi,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y'); q['nome']='tenda6'
def fornelli9(x,z=30.,y=90.):
    ac=mat('pia9',c=(.60,.60,.60),m=1.,r=.24)[0]; gh=mat('ghi9',c=(.018,.018,.02),r=.55)[0]; mo=mat('mob9',c=(.70,.68,.62),r=.45)[0]; ne=mat('fes9',c=(.05,.05,.05),r=.9)[0]; O=[]
    scat('mobile9',x-55,x+75,8,y-4,1,56,mo,.3); [scat('mobile9',a-.25,a+.25,9,y-5,55.7,56.15,ne,.0) for a in (x-12,x+31)]; scat('piano_a2',x-57,x+77,y-4,y,0,60,legno_c('pia_l9',(.30,.19,.11),(.50,.33,.20),0),.4)
    O.append(scat('fornelli9',x-30,x+30,y-.2,y+.9,z-25,z+25,ac,.4))
    def giro9(P,px,pz,m,n=40): q=cil('fuoco9',P,m,n); q.matrix_world=Matrix.Translation(v3(px,y,pz)); O.append(q); return q
    for i,(a,b,r) in enumerate(((-14,-11,4.6),(-14,11,3.4),(9,-11,3.4),(9,11,4.6))):
        px,pz=x+a,z+b; giro9([(.001,.8),(r,.8),(r,2.),(r*.86,2.7),(.001,2.8)],px,pz,gh)
        for g in range(2): O.append(scat('griglia9',px-9 if g==0 else px-.4,px+9 if g==0 else px+.4,y+3.2,y+4.2,pz-.4 if g==0 else pz-9,pz+.4 if g==0 else pz+9,gh,.15))
        for s,w in ((-9,0),(9,0),(0,-9),(0,9)): O.append(scat('griglia9',px+s-.4,px+s+.4,y+.8,y+4.1,pz+w-.4,pz+w+.4,gh,.1))
    for k in range(4): giro9([(.001,.8),(1.7,.8),(1.5,3.),(.001,3.1)],x+25,z-15+k*10,gh)
    px,pz=x-14,z-11; giro9([(.001,4.2),(10.6,4.2),(11,4.7),(11,17.6),(11.4,17.9),(11.4,18.3),(.001,18.3)],px,pz,mat('pen9',c=(.66,.66,.67),m=1.,r=.18)[0],64); giro9([(.001,18.4),(11.2,18.3),(9.5,19.6),(3,20.7),(1.2,20.8),(1.1,21.8),(2.,22.4),(1.8,23.3),(.001,23.5)],px,pz,mat('pen9b',c=(.60,.60,.61),m=1.,r=.22)[0],64)
    for s in (-1,1): O.append(scat('manico9',px+s*11.2-1.6,px+s*11.2+1.6,y+13.6,y+14.8,pz-2.6,pz+2.6,gh,.4))
    bl_,n=mat('fiamma9',c=(.02,.06,.30),r=.5); n.su('Emission Color',(.06,.22,1.,1)); n.su('Emission Strength',9.)
    for k in range(18): a=2*math.pi*k/18; q=cil('fiamma9',[(.001,0),(.42,.1),(.34,.9),(.001,1.9)],bl_,8); q.matrix_world=Matrix.Translation(v3(px+5.6*math.cos(a),y+2.4,pz+5.6*math.sin(a))); O.append(q)
    [o.__setitem__('nome','fornelli9') for o in O]; return O
DOV9=dict(cam=((84,170,520),(60,180,0),50,14,(60,170,10)),luci=(8200,3400,1900),amb=.42)
@ripresa
def a02_dove():
    G=DOV9; Z=importa('I09',togli=('telo','muro','muro_lato','pavimento')); Z.mostra('cald.mantello',True); a,b,c=G['luci']; luce_stanza('apartment',330,G['amb'],[('finestra',v3(-230,215,330),v3(60,150,0),(12,10),a,(1,.985,.96)),('riempi',v3(330,190,430),v3(80,160,0),(10,10),b,(.97,.98,1)),('sopra',v3(80,255,190),v3(90,170,0),(20,4),c,(1,.97,.93))])
    bl('muro',-160,330,200,272,-6,0,M_PARETE((.66,.62,.55)),.0); mattonelle(-160,330,0,200,0,20,smalto_s((.66,.66,.61),'smalto_d9'),.3,1.,'piastrelle',True,0.); so=bl('soffitto9',-170,340,270,280,-6,330,m_spac('soffitto9',(.80,.79,.76),(.84,.83,.80),.92,1.5,.15,.01),.0); so['nome']='soffitto9'; scat('pavimento',-170,340,-3,0,-1,420,m_spac('pav9',(.42,.34,.27),(.50,.42,.34),.5,.4,.1,.01),.0)
    finestra9(-118,-46,112,226); tenda9(-76,-40,92,236); fornelli9(88.); cam_cm(*G['cam'])
    R_=Rilevatore9(XR9,YR9); q=next(o for o in R_.O if o.name.startswith('ril_lcd')); J=Image.new('RGB',(900,460),(150,166,140)); d=ImageDraw.Draw(J); [d.line((0,y_,900,y_),fill=(int(158-14*y_/460),int(174-14*y_/460),int(146-12*y_/460))) for y_ in range(460)]; cifra7(d,380,70,180,320,'0',(26,32,30)); d.text((640,300),'ppm',font=car('uib',96),fill=(26,32,30)); F=Figura('lcd9z',900,460); F.metti(J); [F.nodo(x) for x in q.material_slots[0].material.node_tree.nodes if x.type=='TEX_IMAGE']
    def anim(f): i=f/1.25; u=sm(fra(i,3,26)); w=1-sm(fra(i,22,29)); R_.p.matrix_world=Matrix.Translation(v3(XR9,YR9-190*(1-u),9*w))@Matrix.Rotation(math.pi/2,4,'X'); R_.spia(0.)
    return dict(n=46,anim=anim,camp=10,lastra=72,mobili=list(R_.O),mar=.04,fuori_no=('rilevatore',),mio=dict(Z=Z,R_=R_))
