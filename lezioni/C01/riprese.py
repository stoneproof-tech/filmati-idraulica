
for _p in ('/home/claude/corso/lezioni/D14/riprese.py','/home/claude/corso/lezioni/comuni/parete.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
C1_T=((15,80,214),(1,54,0),38,9,(0,50,0)); C1_M=((9,66,104),(-3,50,0),40,8,(-3,50,0)); C1_B=((10,72,72),(-1,60,-3),38,7,(-3,60,-3)); UM1=.62
def presa1(x,y,z=0.):
    b,_=mat('presa_b',c=(.84,.84,.82),r=.30,coat=.2); d,_=mat('presa_d',c=(.72,.72,.70),r=.35); n_,_=mat('presa_n',c=(.012,.012,.012),r=.7); O=[scatola('presa1',v3(x,y,z+.45),(1.22,.09,.82),b,.035),scatola('presa1',v3(x,y,z+.95),(.72,.03,.50),d,.02)]
    for k in (-1,0,1):
        O.append(scatola('presa1',v3(x+k*2.25,y,z+1.08),(.215,.02,.46),b,.012))
        for j in (-1.3,0,1.3): V,F=tornio([(.001,.0),(.026,.0),(.030,.004)],20); q=oggetto('presa1',[(a,-c,e) for a,e,c in V],F,n_); q.location=v3(x+k*2.25,y+j,z+1.21); O.append(q)
    for o in O: o['nome']='presa1'
    return O
def scritta1(t,h,M,m=None,nome='scritta1'): return testo12(t,h,m or mat('inch1',c=(.02,.03,.12),r=.6)[0],M,nome)
# ---------- la macchia ----------
def pozza1(r): w=Pozza((-4,.05,7),3,forma=(1.5,.62,.05),alto=.22); w.posa(r); return w
@ripresa
def c01_muro(): P=Parete(C1_T,umido=UM1); presa1(34,27); pozza1(15); return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
@ripresa
def c01_cresce():
    P=Parete(C1_T,umido=.2); presa1(34,27); w=pozza1(1); M=Macchia(v3(-3,42,0),2.9,.05,4.0); M.bound_box=[(i*2.9,j*.05,k*4.0) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
    def anim(f): t=fra(min(52,max(0,f)),0,52); P.um.metti(.18+(UM1-.18)*t); w.posa(15*max(0,t-.35)/.65)
    return dict(n=56,anim=anim,camp=8,lastra=44,mobili=[M,w.o],mar=.0)
@ripresa
def c01_presa(): P=Parete(((44,40,62),(27,30,0),46,7,(30,28,0)),umido=.80); presa1(34,27); return dict(n=1,anim=lambda f:None,camp=14,lastra=64)
def carta1():
    m,n=mat('carta1',c=(.88,.88,.86),r=.9,sss=.1); tc=n('ShaderNodeTexCoord'); v=n('ShaderNodeTexVoronoi',{'Vector':tc.outputs['Object'],'Scale':6.0}); b=n('ShaderNodeBump',{'Height':v.outputs[0],'Strength':.5,'Distance':.03}); n.su('Normal',b.outputs[0]); no=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':3.5,'Detail':4.0}); d=n('ShaderNodeVectorMath',{0:tc.outputs['Object']},operation='LENGTH'); q=n('ShaderNodeMath',{0:no.outputs[0],1:.45},operation='MULTIPLY'); a=n('ShaderNodeMath',{0:d.outputs['Value'],1:q.outputs[0]},operation='ADD'); R_=n('ShaderNodeValue'); R_.outputs[0].default_value=-1; s=n('ShaderNodeMath',{0:R_.outputs[0],1:a.outputs[0]},operation='SUBTRACT'); w=n('ShaderNodeMapRange',{'Value':s.outputs[0],'From Min':-.02,'From Max':.05}); x=n('ShaderNodeMix',{0:w.outputs[0]},data_type='RGBA'); x.inputs[6].default_value=(.88,.88,.86,1); x.inputs[7].default_value=(.42,.40,.34,1); n.su('Base Color',x.outputs[2]); ro=n('ShaderNodeMapRange',{'Value':w.outputs[0],'To Min':.9,'To Max':.3}); n.su('Roughness',ro.outputs[0])
    nx,ny=30,30; V=[]; rg=np.random.default_rng(4)
    for l in (0,1):
        for j in range(ny):
            for i in range(nx): u,v=(i/(nx-1)-.5),(j/(ny-1)-.5); V.append((u*1.25,(-.045 if l else .0)-.025*math.sin(u*7+1)*math.cos(v*6)-.05*(abs(u)**3+abs(v)**3)*8*(.4+.6*(u+v>0)),v*1.35))
    F=[(l*nx*ny+j*nx+i,l*nx*ny+j*nx+i+1,l*nx*ny+(j+1)*nx+i+1,l*nx*ny+(j+1)*nx+i) for l in (0,1) for j in range(ny-1) for i in range(nx-1)]; o=oggetto('carta1',V,F,m); o['nome']='carta'; return o,lambda r:setattr(R_.outputs[0],'default_value',r)
@ripresa
def c01_carta():
    P=Parete(((10,72,140),(-3,60,0),40,8,(-3,60,0)),umido=UM1); o,bagna_=carta1(); T=[(-4,33),(-3,84)]
    def anim(f):
        k=0 if f<60 else 1; g=f-60*k; e=sm(fra(f if k==0 else g,3,16)); u=sm(fra(g,36,54)); q=1-e+u; x,y=T[k]; pr=math.sin(math.pi*min(1,max(0,fra(g,16,34)))); o.location=v3(x+16*q*(1 if k==0 else .6),y-(10 if k==0 else -6)*q,.35-.12*pr+17*q); o.rotation_euler=(-.35*q,.15*q,.22*q*(1 if k==0 else -1)); bagna_((.02+.62*sm(fra(g,18,34))) if k==0 else -1.)
    return dict(n=116,anim=anim,camp=8,lastra=44,mobili=[o],mar=.03)
def bordo1(P,t,n=150):
    import cv2; A=(P.um.A<.76*t-.02).astype(np.uint8); A[:int(6/160*640)]=0; C,_=cv2.findContours(A,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(C,key=len)[:,0,:].astype(float); k=np.r_[c[-40:],c,c[:40]]; g=np.ones(41)/41; c=np.stack([np.convolve(k[:,j],g,'valid') for j in (0,1)],1)[20:-20]; L=c[np.linspace(0,len(c)-1,n).astype(int)]; L=np.stack([L[:,0]/639*160-80,L[:,1]/639*160],1); i=int(np.argmax(L[:,1])); return np.roll(L,-i,0)
def nastro1():
    na,_=mat('nastro_c',c=(.86,.80,.58),r=.7); w=scatola('nastro1',v3(29,73,.05),(2.55,.006,.72),na,.002); w['nome']='ora1'; B=Matrix.Translation(v3(29,73,.10))@Matrix.Rotation(math.pi/2,4,'X'); return w,scritta1('24/12  ore 9:00',.30,B,nome='ora1')
def linea1(P): L=bordo1(P,UM1); L=[(x,y,.03) for x,y in np.vstack([L,L[:1]])]; return Linea(L,.013,mat('grafite',c=(.030,.030,.035),r=.5)[0],'segno1')
@ripresa
def c01_matita():
    P=Parete(((8,64,118),(-2,50,0),40,8,(-3,50,0)),umido=UM1); S=linea1(P); A_,c=attrezzo('matita'); w,q=nastro1()
    def anim(f):
        t=fra(min(82,max(10,f)),10,82); a=S.dove(t); v=1-sm(fra(f,1,10))+sm(fra(f,83,95)); c.matrix_basis=W0@asse_y((a[0]+9*v,a[1]-6*v,.06+16*v),(.45,-.35,.82)); S.metti(t); [setattr(z,'hide_render',bool(f<98)) for z in (w,q)]
    return dict(n=106,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.matita')+[S.o,w,q],mar=.03)
@ripresa
def c01_domani():
    P=Parete(((8,64,118),(-2,50,0),40,8,(-3,50,0)),umido=UM1); linea1(P); nastro1(); M=Macchia(v3(-3,42,0),3,.05,4.2)
    def anim(f): P.um.metti(UM1+.27*sm(fra(f,2,44)))
    return dict(n=48,anim=anim,camp=8,lastra=48,mobili=[M],mar=.0)
# ---------- il contatore ----------
class Contatore1:
    def __init__(s,c=(-9,96.4,-6.4),num='00347',lit='812',r=4.1):
        s.B=B=Matrix.Translation(v3(*c))@Matrix.Rotation(math.pi/2,4,'X'); bi,_=mat('quad1',c=(.88,.88,.85),r=.35,coat=.3); ne,_=mat('nero1',c=(.015,.015,.015),r=.5); ro,_=mat('rosso1',c=(.72,.04,.03),r=.45); bl,_=mat('blu1',c=(.03,.13,.42),r=.35,coat=.2); ot,_=mat('ottone_c',c=(.62,.45,.18),m=1.,r=.36); s.O=O=[]; g=lambda nome,V,F,m,z=0.,li=True: (lambda o:(setattr(o,'matrix_world',B@Matrix.Translation((0,0,z))),o.__setitem__('nome','contatore'),O.append(o),o)[-1])(oggetto(nome,V,F,m,li))
        g('ghiera1',*tornio([(r*.98*K,-.10),(r*1.16*K,-.10),(r*1.16*K,.05),(r*1.12*K,.075),(r*1.02*K,.075),(r*.98*K,.045)],72,True),bl); g('corpo1',*tornio([(r*1.12*K,-.10),(r*1.22*K,-.14),(r*1.22*K,-.62),(r*.9*K,-.72)],64),ot); g('quad1',*tornio([(r*1.0*K,0),(.001,0)],72),bi)
        V,F=tornio([(r*1.12*K,0),(r*1.12*K,.05),(r*1.02*K,.08),(.001,.09)],64); q=oggetto('copri1',V,F,bl); q.matrix_world=B@Matrix.Translation((0,r*1.15*K,.05))@Matrix.Rotation(math.radians(76),4,'X')@Matrix.Translation((0,r*1.12*K,0)); q['nome']='contatore'; O.append(q)
        s.w=w=.58; s.h=h=.86; n=len(num)+len(lit); s.y0=1.25; s.R=[]; self_x=lambda k:(k-(n-1)/2)*w*1.06
        for k,ch in enumerate(num+lit):
            red=k>=len(num); x=self_x(k); T=[]; seq=[int(ch)] if k<n-1 else [(int(ch)+j)%10 for j in range(-1,6)]
            for j,d in enumerate(seq): t=testo12(d,.080,bi if red else ne,B,'contatore'); T.append((t,x,(j-(1 if k==n-1 else 0))*h))
            s.R.append(T); b=scatola('casella',(0,0,0),(w*K*.98,h*K*.98,.002),ro if red else mat('casella1',c=(.80,.80,.77),r=.5)[0]); b.matrix_world=B@Matrix.Translation((x*K,s.y0*K,.004)); b['nome']='contatore'; O.append(b)
        for dy in (1,-1): b=scatola('masch',(0,0,0),((n*w*1.06+.5)*K,h*1.02*K,.002),bi); b.matrix_world=B@Matrix.Translation((0,(s.y0+dy*h*1.03)*K,.016)); b['nome']='contatore'; O.append(b)
        for (a,b_,c_,d_) in ((-(n*w*.53+.09),s.y0,.06,h*1.12),((n*w*.53+.09),s.y0,.06,h*1.12),(0,s.y0+h*.545,n*w*1.06+.24,.05),(0,s.y0-h*.545,n*w*1.06+.24,.05)): q=scatola('bordo1',(0,0,0),(c_*K,d_*K,.004),ne); q.matrix_world=B@Matrix.Translation((a*K,b_*K,.018)); q['nome']='contatore'; O.append(q)
        for t,x,y,hh,mm in (('m³',-1.05,2.75,.055,ne),('litri',1.75,2.75,.045,ro)): O.append(testo12(t,hh,mm,B@Matrix.Translation((x*K,y*K,.02)),'contatore'))
        V=[(0,0,.01)]+[((.62 if i%2==0 else .27)*K*math.cos(math.pi*i/8),(.62 if i%2==0 else .27)*K*math.sin(math.pi*i/8),.0) for i in range(16)]; s.st=oggetto('stella',V,[(0,1+i,1+(i+1)%16) for i in range(16)],ro,False); s.st['nome']='rotellina'; s.pa=(0,-.55); a,_=mat('anello1',c=(.05,.05,.05),r=.4)
        for (x,y) in ((-1.95,-1.25),(1.95,-1.25)):
            for k in range(10): t=math.radians(90-36*k); q=scatola('tacca1',(0,0,0),(.018,.004,.002),ne); q.matrix_world=B@Matrix.Translation(((x+.72*math.cos(t))*K,(y+.72*math.sin(t))*K,.006))@Matrix.Rotation(t,4,'Z'); q['nome']='contatore'; O.append(q)
        s.L=[]
        for (x,y),k in (((-1.95,-1.25),1),((1.95,-1.25),10)): q=oggetto('lanc1',[(-.02,-.006,0),(.062,-.003,0),(.062,.003,0),(-.02,.006,0)],[(0,1,2,3)],ro,False); q['nome']='contatore'; s.L.append((q,x,y,k))
        O.append(testo12('Qn 1,5   DN 15',.030,ne,B@Matrix.Translation((0,-2.85*K,.006)),'contatore')); s.metti(0,0)
    def metti(s,litri,giri):
        for k,T in enumerate(s.R):
            for t,x,dy in T: v=dy-(s.h*(int(litri)+sm((litri-int(litri)-.6)/.4)) if k==len(s.R)-1 else 0); t.matrix_world=s.B@Matrix.Translation((x*K,(s.y0+v)*K,.009)); t.hide_render=bool(abs(v)>s.h*1.05)
        s.st.matrix_world=s.B@Matrix.Translation((s.pa[0]*K,s.pa[1]*K,.012))@Matrix.Rotation(-giri*2*math.pi,4,'Z')
        for q,x,y,k in s.L: q.matrix_world=s.B@Matrix.Translation((x*K,y*K,.014))@Matrix.Rotation(math.radians(90)-2*math.pi*litri*k/10,4,'Z')
C1_C=((-4.5,101.5,15.5),(-8.9,97.2,-8.8),52,9,(-9,96.2,-8.7))
def conta1(gira):
    if 'Contatore9' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/contatore.py').read(),'contatore.py','exec'),globals())
    Z=nicchia('D13',C1_C,('contatore','rotellina'),x=-8.); C=Contatore9(-9,96,-11,-90,900,'00347',812.,'rotellina')
    def anim(f): t=fra(min(66,max(0,f)),0,66) if gira else 0; C.metti(3*t,3.2*t)
    return dict(n=72 if gira else 1,anim=anim,camp=10,lastra=64,mobili=[C.st,C.q],mar=.02)
@ripresa
def c01_contatore(): return conta1(True)
@ripresa
def c01_fermo(): return conta1(False)
# ---------- lo scarico, la condensa ----------
def tubi1(P,via=()):
    O=[]
    for x,c,n_ in ((PX_F,(.045,.16,.42),'tubo_freddo'),(PX_C,(.50,.045,.03),'tubo_caldo')): O+=posa_t([guaina(20,115,c,nome=n_)]+multistrato(19,116,n_),x)
    return O
@ripresa
def c01_scarico():
    P=Parete(C1_B,aperta=2,umido=.8); g,_=mat('pp_grigio',c=(.30,.31,.33),r=.38,coat=.1); go,_=mat('gomma_n2',c=(.02,.02,.02),r=.55); D=[cil('scarico1',[(1.8,58),(2.0,58),(2.0,120),(1.8,120)],g,56,True),cil('scarico1',[(1.8,0),(2.0,0),(2.0,56.5),(2.52,57.4),(2.52,60.2),(2.72,60.5),(2.72,61.6),(2.52,61.9),(2.45,62.6),(2.06,62.6)],g,56)]; posa_t(D,-1.0,0,-4.4); T=bvh_di(D); L=[]
    for y in np.linspace(62.5,41,26): h=T.ray_cast(v3(-.2,y,6),Vector((0,1,0)),3)[0]; L.append((-.2+.25*math.sin(y*.5),y,(-h.y/K if h else -2.4)+.04))
    ac=acqua(sporca=.60,nome='sporca1',tinta=(.46,.40,.27)); r=Rivolo(L,None,.62,.20,m=ac,norm=(0,0,1),onde=.8,nome='perdita',seme=3); r2=Rivolo([(x-1.5,y,z-.30) for x,y,z in L],None,.42,.16,m=ac,norm=(-.4,0,1),onde=.9,nome='perdita',seme=8); G=[goccia_mesh('perdita') for _ in range(6)]; [g.__setitem__('nome','perdita') for g in G]
    def anim(f):
        t=sm(fra(f,8,34)); r.posa(f*.7,t); r2.posa(f*.7,sm(fra(f,16,46)))
        for i,g in enumerate(G): u=((f-18-i*5)%30)/24; y=60.2-490*u*u; g.hide_render=bool(f<18+i*5 or y<36); g.location=v3(-1.0+(i%3-1)*1.7,y,-1.55); g.scale=(.026,.026,.034)
    return dict(n=64,anim=anim,camp=8,lastra=48,mobili=[r.o,r2.o]+G,mar=.03)
@ripresa
def c01_condensa():
    import cv2; N_=1024; X,Y=np.meshgrid(np.arange(N_)/N_,np.arange(N_)/N_); bi,_=mat('soff1',c=(.84,.83,.80),r=.95)
    for q,Q in ((5,[(0,0,0),(0,0,120),(0,120,120),(0,120,0)]),(11,[(0,0,0),(120,0,0),(120,120,0),(0,120,0)])):
        rg=np.random.default_rng(q); A=np.zeros((N_,N_),np.float32); C_=rg.uniform(0,.55,(26,2))**1.5
        for _ in range(7600):
            if rg.random()<.62: u=rg.exponential(.075); v=rg.exponential(.15); u,v=(v*1.3,u*.8) if rg.random()<.5 else (u,v)
            else: c=C_[int(rg.integers(26))]; u,v=abs(c[0]+rg.normal(0,.035)),abs(c[1]+rg.normal(0,.05))
            if u<1 and v<1 and rg.random()<math.exp(-(u*2.0+v*1.8)): cv2.circle(A,(int(u*N_),int((1-v)*N_)),int(1+4.0*rg.random()**2.6),float(rg.uniform(.35,.95)),-1,cv2.LINE_AA)
        A=np.clip(cv2.GaussianBlur(A,(0,0),1.1)*.9+.62*cv2.GaussianBlur(A,(0,0),10),0,1); al=np.exp(-(X*3.4+(1-Y)*3.0))*(.55+.7*rum2(X*100,Y*100,14,q)); im=mappa(f'muffa{q}',A); ia=mappa(f'alone{q}',np.clip(al,0,1)); m,n=mat(f'muro_m{q}',c=(.80,.79,.76),r=.9); uv=n('ShaderNodeUVMap'); t=n('ShaderNodeTexImage',{'Vector':uv.outputs[0]},image=im,extension='EXTEND'); t2=n('ShaderNodeTexImage',{'Vector':uv.outputs[0]},image=ia,extension='EXTEND'); a=n('ShaderNodeMix',{0:t2.outputs[0]},data_type='RGBA'); a.inputs[6].default_value=(.80,.79,.76,1); a.inputs[7].default_value=(.45,.42,.34,1); b=n('ShaderNodeMix',{0:t.outputs[0]},data_type='RGBA'); n.t.links.new(a.outputs[2],b.inputs[6]); b.inputs[7].default_value=(.025,.030,.024,1); n.su('Base Color',b.outputs[2]); g=n('ShaderNodeNewGeometry'); w=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':9.0,'Detail':5.0}); bu=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.25,'Distance':.02}); n.su('Normal',bu.outputs[0]); o=oggetto('muffa1',[v3(*p) for p in Q],[(0,1,2,3)],m,False); l=o.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',np.array([(0,0),(1,0),(1,1),(0,1)],np.float32).ravel()); o['nome']='muffa1'
    o=scatola('soff',v3(60,121,-60+60),(13,13,.2),bi); o['nome']='muro'
    luce_stanza('apartment',330,.6,[('f',v3(110,60,130),v3(10,100,-8),(6,6),900,(1,.985,.96)),('s',v3(60,20,120),v3(10,110,0),(5,5),320,(.95,.97,1))]); cam_cm((84,66,96),(17,99,6),38,9,(8,102,4)); return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
@ripresa
def c01_stagnola():
    m,n=mat('muro_l1',c=(.80,.79,.75),r=.93); g=n('ShaderNodeNewGeometry'); w=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':7.,'Detail':6.}); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.16,'Distance':.03}); n.su('Normal',b.outputs[0]); q=n('ShaderNodeValToRGB',{0:n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':.55,'Detail':5.}).outputs[0]}); e=q.color_ramp.elements; e[0].position=.34; e[0].color=(.60,.58,.51,1); e[1].position=.62; e[1].color=(.80,.79,.75,1); n.su('Base Color',q.outputs[0])
    o=scatola('muro',v3(0,70,-1.5),(26,.3,18),m,.0); o['nome']='muro'; rg=np.random.default_rng(5); N_=230; X=np.linspace(-16.2,16.2,N_); Y=np.linspace(-15.2,15.2,N_); XX,YY=np.meshgrid(X,Y); H=np.zeros_like(XX)
    WX=XX+1.6*np.sin(YY*.31+1)+.8*np.sin(XX*.7+YY*.4); WY=YY+1.6*np.sin(XX*.27+2)+.8*np.sin(YY*.8-XX*.3)
    for i in range(34): a=rg.uniform(0,math.pi); f=rg.uniform(.05,.30); H+=(.05/f)*np.abs(((WX*math.cos(a)+WY*math.sin(a))*f+rg.uniform(0,1))%1.-.5)
    H=(H-H.min())/(H.max()-H.min())*1.9; w_=np.clip(np.minimum(16.2-np.abs(XX),15.2-np.abs(YY))/2.6,0,1)**.7; H=H*w_+1.66*(1-w_); al,_=mat('stagnola1',c=(.80,.81,.84),m=1.,r=.17); V=[v3(x,70+y,.18+h) for x,y,h in zip(XX.ravel(),YY.ravel(),H.ravel())]; F=[(j*N_+i,j*N_+i+1,(j+1)*N_+i+1,(j+1)*N_+i) for j in range(N_-1) for i in range(N_-1)]; o=oggetto('stagnola',V,F,al,True); o['nome']='stagnola1'
    na,_=mat('nastro_c1',c=(.80,.70,.42),r=.75)
    for x,y,l,v in ((0,85,35,0),(0,55,35,0),(-16,70,31,1),(16,70,31,1)): s=scatola('nastro1',v3(x,y,1.96 if not v else 1.90),((l*K,.008,.30) if not v else (.30,.008,l*K)),na,.002); s['nome']='nastro9'
    scritta1('24/12   ore 9:00',.15,Matrix.Translation(v3(-7,85,2.02))@Matrix.Rotation(math.pi/2,4,'X'),nome='nastro9'); ac=lucida_acqua() if 'lucida_acqua' in globals() else acqua(sporca=.02,nome='acqua_st'); ac=ac[0] if isinstance(ac,tuple) else ac
    P=[]
    for _ in range(9000):
        if len(P)>=520: break
        x,y=rg.uniform(-14.6,14.6),rg.uniform(-13.6,12.6); r=.09+.46*rg.random()**2.6
        if rg.random()<.35+.65*(1-(y+13.6)/26.2) and all((x-a)**2+(y-b_)**2>(r+c)**2*1.15 for a,b_,c in P): P.append((x,y,r))
    fr=lambda x,y: float(H[int(np.clip((y+15.2)/30.4*(N_-1),0,N_-1)),int(np.clip((x+16.2)/32.4*(N_-1),0,N_-1))])
    V0,F0=tornio([(1.,0.),(.93,.34),(.72,.62),(.40,.80),(.001,.86)],22); VV=[]; FF=[]
    for x,y,r in P: b_=len(VV); VV+=[tuple(v3(x+vx*r,70+y+vy*r*1.12,.19+fr(x,y)+vz*r*.95)) for vx,vy,vz in V0]; FF+=[tuple(i+b_ for i in f) for f in F0]
    o=oggetto('gocce1',VV,FF,ac,True); o['nome']='gocce9'
    luce_stanza('apartment',330,.7,[('f',v3(-90,130,120),v3(0,70,0),(5,5),1050,(1,.985,.96)),('s',v3(90,60,120),v3(0,70,0),(6,6),240,(.95,.97,1))]); cam_cm((30,86,96),(0,69,0),50,9,(0,69,2)); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
# ---------- il rilevatore ----------
@ripresa
def c01_rileva():
    P=Parete(((12,104,96),(1,92,0),40,8,(1,92,0)),umido=UM1); A_,c=attrezzo('cercatubi'); ve,n=mat('led_v1',c=(.02,.5,.05),r=.3); n.su('Emission Color',(.05,1,.1,1)); n.b.inputs['Emission Strength'].default_value=5; rs,n2=mat('led_r1',c=(.6,.02,.01),r=.3); n2.su('Emission Color',(1,.05,.02,1)); n2.b.inputs['Emission Strength'].default_value=9; L=[]
    for m in (ve,rs): V,F=tornio([(.001,.03),(.05,.025),(.075,0)],24); q=oggetto('led',V,F,m); q['nome']='cercatubi'; L.append(q)
    S=[]; bn,_=mat('nastro_b1',c=(.05,.20,.60),r=.6); rn,_=mat('nastro_r1',c=(.62,.05,.03),r=.6)
    for x,m in ((PX_F,bn),(PX_C,rn)):
        for a in (45,-45): q=scatola('segno_x',v3(x,82,.06+.0008*a),(.42,.006,.10),m,.001,(0,math.radians(a),0)); q['nome']='segno_x'; S.append((q,x))
    def anim(f):
        t=fra(min(112,max(8,f)),8,112); x=-22+44*t; e=sm(fra(f,0,8)); u=sm(fra(f,112,124)); v=1-e+u; y=93; c.matrix_basis=W0@Matrix.Translation((x,y-4*v,.1+14*v))@Matrix.Rotation(math.radians(90),4,'X'); su=min(abs(x-PX_F),abs(x-PX_C))<2.2
        for q,on in zip(L,(not su,su)): q.location=v3(x,y+5.2-4*v,7.05+14*v); q.rotation_euler=(math.pi/2,0,0); q.hide_render=not on
        for q,px in S: q.hide_render=bool(x<px+3.5)
    return dict(n=126,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.cercatubi')+L+[q for q,_ in S],mar=.03)
@ripresa
def c01_dietro():
    P=Parete(C1_B,aperta=2,umido=UM1); O=tubi1(P); T_=[]
    for (i,j),k in CENTRO.items(): o=scatola_uv(f'piastrella.{k}',i*20+.15,i*20+19.85,j*20+.15,j*20+19.85,-.8,0,P.sm); o['nome']=f'piastrella.{k}'; T_.append(o)
    q=scatola('stucco2',v3(0,60,-.66),(4.02,.05,4.02),P.st); q['nome']='fughe'; T_.append(q); S=Svanisce(T_); bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); h=cil('foro',[(.16,.0),(.001,.0)],bu,20); h.matrix_world=Matrix.Translation(v3(PX_F+.4,65,PZ+1.72))@Matrix.Rotation(math.radians(90),4,'X'); wa=acqua(sporca=.42,nome='getto_i',tinta=(.86,.88,.88)); G=bvh_di(O); L=[(PX_F+.4,65,PZ+1.75),(PX_F+.4,65.1,PZ+2.5),(PX_F+.42,64.6,PZ+3.1),(PX_F+.44,63.4,PZ+3.4),(PX_F+.45,60.5,PZ+3.55),(PX_F+.45,54,PZ+3.65),(PX_F+.45,46,PZ+3.7),(PX_F+.45,39,PZ+3.7)]; r=Rivolo(L,None,.34,.30,m=wa,norm=(0,0,1),onde=.7,nome='perdita',seme=4); L2=[]
    for y in np.linspace(64.6,40,24): p=G.ray_cast(v3(PX_F-.5,y,6),Vector((0,1,0)),3)[0]; L2.append((PX_F-.5+.2*math.sin(y*.6),y,(-p.y/K if p else -3.3)+.03))
    r2=Rivolo(L2,None,.46,.15,m=wa,norm=(0,0,1),onde=.8,nome='perdita',seme=9)
    def anim(f): S.metti(1-sm(fra(f,6,30))); r.posa(f*.9,1.); r2.posa(f*.7,1.)
    M=Macchia(v3(0,60,-3),2.1,.4,2.1); return dict(n=58,anim=anim,camp=8,lastra=52,mobili=lambda f:[M] if f<34 else [r.o,r2.o],mar=.02)
