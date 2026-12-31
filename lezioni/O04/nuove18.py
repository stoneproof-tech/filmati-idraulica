

exec(compile(open('/home/claude/corso/lezioni/O04/mani18.py').read(),'mani18.py','exec'),globals())
def altra18(lez):
    g=globals(); k='_L18_'+lez
    if k not in g: d={a:b for a,b in g.items() if not a.startswith('_L18_')}; d['ripresa']=lambda f: f; p=f'/home/claude/corso/lezioni/{lez}/riprese.py'; exec(compile(open(p).read(),p,'exec'),d); g[k]=d
    return g[k]
# ---------- carta e telefono: il cliente è sempre il signor Bruno ----------
@ripresa
def o04_danno(): return chat(68,'Signor Bruno',((4,'dx','img:'+foto_di('o04_piastrella',44)+'|.30,.28,.86,.94'),(22,'dx','Ho rotto una piastrella. Mi scusi. La cambio io.'),(50,'sx','Grazie per avermelo detto.')),((8,21,'Ho rotto una piastrella. Mi scusi. La cambio io.',0),))
@ripresa
def o04_messaggio(): return chat(44,'Signor Bruno',((22,'dx','Buongiorno! Tutto a posto con il rubinetto? Nessuna goccia?'),(36,'sx','Tutto perfetto, grazie!')),((3,21,'Buongiorno! Tutto a posto con il rubinetto? Nessuna goccia?',0),),sotto='tre giorni dopo')
@ripresa
def o04_goccia(): return chat(60,'Signor Bruno',((-40,'dx','Buongiorno! Tutto a posto con il rubinetto? Nessuna goccia?'),(-20,'sx','C’è una goccia sotto la leva.'),(38,'dx','Passo domani. E non paga niente.'),(52,'sx','Grazie mille!')),((5,37,'Passo domani. E non paga niente.',0),),sotto='tre giorni dopo')
@ripresa
def o04_fine():
    return lista_spunte(84,'PRIMA DI ANDARE VIA','Signor Bruno',(('Pulisco','meglio di come ho trovato'),('Prova lui','apre e chiude il rubinetto'),('Spiego','che cosa si era rotto'),('Fra 7 giorni','che cosa deve guardare'),('La valvola','dove si chiude l’acqua'),('Il foglio e il conto','quello che avevamo scritto')),nome='lista9')
# ---------- i copriscarpe, sullo zerbino: la plastica e' calcolata (fabbrica: pbd18), lo scarpone ha le misure vere ----------
def _dati18(n):
    g=globals(); k='_D18_'+n
    if k not in g: g[k]=dict(np.load('/home/claude/corso/lezioni/O04/'+n))
    return g[k]
def rovere18(nome,doga): g=globals(); return (g.get('rovere_doghe') or _spazio_fila('tavolo.py')['rovere_doghe'])(nome,doga)
def scarpone18(D,lato=1,nome='scarpe9'):
    fl=lambda V: [(x,y,z*lato) for x,y,z in np.asarray(V,float)]; gf=lambda F: [tuple(int(q) for q in (f if lato>0 else f[::-1])) for f in F]; O=[]
    cu,n=mat('cuoio18',c=(.105,.060,.034),r=.58,coat=.10); g=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':.55,'Detail':6.}); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.30; e[0].color=(.060,.033,.019,1); e[1].position=.72; e[1].color=(.17,.105,.062,1); n.su('Base Color',c.outputs[0]); v=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':5.5}); b=n('ShaderNodeBump',{'Height':v.outputs[0],'Strength':.30,'Distance':.03}); n.su('Normal',b.outputs[0])
    go,n=mat('gomma18',c=(.026,.026,.029),r=.78); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':3.,'Detail':5.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.05}); n.su('Normal',b.outputs[0])
    la,_=mat('laccio18',c=(.34,.28,.17),r=.9); te,n=mat('calzone18',c=(.040,.055,.095),r=.94); g=n('ShaderNodeTexCoord').outputs['Object']; w=n('ShaderNodeTexWave',{'Vector':g,'Scale':4.2,'Distortion':.4},bands_direction='DIAGONAL'); t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':.16,'Detail':5.}); r=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=r.color_ramp.elements; e[0].position=.32; e[0].color=(.026,.037,.068,1); e[1].position=.70; e[1].color=(.060,.080,.130,1); n.su('Base Color',r.outputs[0]); b=n('ShaderNodeBump',{'Height':w.outputs[1],'Strength':.25,'Distance':.03}); n.su('Normal',b.outputs[0])
    O+=[oggetto('scarpa18',fl(D['Va']),gf(D['Fa']),cu),oggetto('suola18',fl(D['Vs']),gf(D['Fs']),go)]
    for L in D['lacci']: O.append(tubo([Vector(p) for p in fl(L)],.21,8,la,'laccio18'))
    q=0
    for k in D['capi']: O.append(tubo([Vector(p) for p in fl(D['fiocco'][q:q+int(k)])],.17,8,la,'laccio18')); q+=int(k)
    nu,H_=96,np.r_[np.linspace(12.6,30,30),np.linspace(31.5,88,26)]; V=[]
    for j,h in enumerate(H_):
        k=(h-12.6)/75.; pie=1.15*math.exp(-(h-12.6)/11.); cx=-8.1+2.2*k
        for i in range(nu): a=2*math.pi*i/nu; r=1+.040*rum(math.cos(a)*1.7+3,math.sin(a)*1.7,h*.09,3)+.055*pie*math.sin(h*1.15+2.2*math.sin(a+.6)+1.1*math.sin(2*a)); V.append((cx+(7.7+2.0*k)*r*math.cos(a),h+.9*math.cos(a-2.6)*math.exp(-(h-12.6)/5.),lato*(6.7+2.2*k)*r*math.sin(a)))
    ff=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i)[::lato] for j in range(len(H_)-1) for i in range(nu)]; c=oggetto('calzone18',V,ff,te); so=c.modifiers.new('s','SOLIDIFY'); so.thickness=.25; O.append(c); [o.__setitem__('nome',nome) for o in O]; return O
def zerbino18(x0,x1,z0,z1,h=1.0,nome='zerbino9'):
    go,_=mat('zer_gomma',c=(.022,.022,.022),r=.8); b=scatola('zerbino18',v3((x0+x1)/2,h*.30,(z0+z1)/2),((x1-x0)*K,(z1-z0)*K,h*.6*K),go,.02); m,n=mat('cocco18',c=(.20,.13,.065),r=.97); g=n('ShaderNodeNewGeometry').outputs['Position']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':14.,'Detail':8.,'Roughness':.75}); r=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=r.color_ramp.elements; e[0].position=.36; e[0].color=(.060,.036,.017,1); e[1].position=.66; e[1].color=(.36,.245,.130,1); n.su('Base Color',r.outputs[0]); bu=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':1.,'Distance':.05}); n.su('Normal',bu.outputs[0]); rg=np.random.default_rng(6); nx,nz=int((x1-x0-3)/.8),int((z1-z0-3)/.8); X,Z=np.meshgrid(np.linspace(x0+1.5,x1-1.5,nx),np.linspace(z0+1.5,z1-1.5,nz)); Y=h-.16+rg.uniform(-.16,.14,X.shape); Y[0]=Y[-1]=Y[:,0]=Y[:,-1]=h*.55; I=np.arange(nx*nz).reshape(nz,nx); o=oggetto('zerbino18',np.stack([X*K,-Z*K,Y*K],-1).reshape(-1,3).tolist(),np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),m); O=[b,o]; [q.__setitem__('nome',nome) for q in O]; return O
def ingresso18():
    B=lambda no,x0,x1,y0,y1,z0,z1,m,sm_=.1: nm18([scatola(no,v3((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)*K,(z1-z0)*K,(y1-y0)*K),m,sm_*K)],no)
    gr,n=mat('graniglia18',c=(.42,.40,.37),r=.20,coat=.15); g=n('ShaderNodeNewGeometry').outputs['Position']; v=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':10.}); r=n('ShaderNodeValToRGB',{0:n('ShaderNodeSeparateColor',{0:v.outputs['Color']}).outputs[0]}); e=r.color_ramp.elements; e[0].position=.12; e[0].color=(.17,.15,.14,1); e[1].position=.34; e[1].color=(.44,.42,.385,1); q=e.new(.85); q.color=(.60,.58,.54,1); n.su('Base Color',r.outputs[0]); st=mat('fuga18',c=(.26,.25,.23),r=.9)[0]; mu,n=mat('intonaco18',c=(.66,.62,.54),r=.92); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':3.,'Detail':6.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.15,'Distance':.04}); n.su('Normal',b.outputs[0]); le=rovere18('noce18',30.); ma,_=mat('soglia18',c=(.62,.60,.57),r=.14,coat=.3)
    B('fughe',-170,170,-2.2,-.25,-40,170,st); L=39.7
    for i in range(-4,4):
        for j in range(0,5): B('pavimento',i*40+6,i*40+6+L,-1.4,0,-39.8+j*40,-39.8+j*40+L,gr,.08)
    B('soglia',-46,48,-1.4,.9,-54,-37,ma,.3); pq=B('parquet',-190,190,-1.4,.6,-330,-54,rovere18('rovere18',15.),.0); B('muro',-190,-46,0,250,-54,-40,mu,.2); B('muro',48,190,0,250,-54,-40,mu,.2); B('muro',-190,190,0,250,-342,-330,mu,.0)
    for a,b_ in ((-52,-44),(46,54)): B('telaio9',a,b_,0,214,-55,-38.4,le,.25)
    B('porta9',-45.5,-41,1.2,210,-142,-54,le,.2); B('battiscopa',-190,190,.6,8,-330,-328.6,le,.1); return zerbino18(-44,46,-29,35)
@ripresa
def o04_scarpe():
    D=_dati18('scarpe18.npz'); luce_stanza('apartment',325,.75,[('finestra',(-22,-10,20),(0,0,0),(12,12),5600,(1,.985,.95)),('riempi',(20,-20,16),(0,0,0),(14,14),1800,(.95,.97,1)),('casa',(3,24,16),(0,2,0),(16,8),1800,(1,.96,.90))]); ingresso18(); YB=1.0; X0=11.; Z0=2.; F_=D['copri'].astype(float); nv=int(D['nv']); nu=F_.shape[1]//nv
    base=lambda x0: Matrix(((0,0,K,x0*K),(K,0,0,-Z0*K),(0,K,0,YB*K),(0,0,0,1))); az,n=mat('pe_azz18',c=(.045,.22,.56),r=.28,coat=.35,sss=.15); I=np.arange(nv*nu).reshape(nv,nu); J=np.roll(I,-1,1); Q=np.stack([I[:-1],J[:-1],J[1:],I[1:]],-1).reshape(-1,4)
    def copri(lato): V=F_[-1]*[1,1,lato]; o=oggetto('copriscarpe18',V.tolist(),(Q if lato>0 else Q[:,::-1]).tolist()+[tuple(int(q) for q in I[0][::-lato])],az); o['nome']='copriscarpe9'; so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.05; su_=o.modifiers.new('d','SUBSURF'); su_.levels=1; su_.render_levels=1; return o
    fermo=Matrix.Identity(4); fermo.translation=Vector(D['t'][-1]); S1=scarpone18(D,1); S2=scarpone18(D,-1); [setattr(o,'matrix_world',base(-X0)@Matrix.Translation((1.5,0,0))@fermo) for o in S2]; c1,c2=copri(1),copri(-1); c1.matrix_world=base(X0); c2.matrix_world=base(-X0)@Matrix.Translation((1.5,0,0)); H=[Pizzico18('right'),Pizzico18('left')]; cam_cm((94,54,70),(4,10.5,6),44,9,(8,8,8)); N=len(F_)
    def anim(f):
        i=min(f/1.25,N-1.001); a=int(i); u=i-a; me=c1.data; me.vertices.foreach_set('co',(F_[a]*(1-u)+F_[a+1]*u).astype(np.float32).ravel()); me.update(); M=Matrix.Identity(4); R_=D['R'][a]*(1-u)+D['R'][a+1]*u; t_=D['t'][a]*(1-u)+D['t'][a+1]*u
        for r in range(3):
            for c in range(3): M[r][c]=float(R_[r][c])
            M[r][3]=float(t_[r])
        for o in S1: o.matrix_world=base(X0)@M
        h=lambda k: (D['H'][k][a]*(1-u)+D['H'][k][a+1]*u); p1,p2=h(0),h(1); e=sm(fra(i,20.6,23)); via=1-sm(fra(i,3,9))+sm(fra(i,35.2,43)); ap=(1-sm(fra(i,8,9.3)))+sm(fra(i,20.2,20.9))*(1-sm(fra(i,22.3,23.1)))+sm(fra(i,34.4,35.4)); p=p1*(1-e)+p2*e; q=sm(fra(i,27,33.5))
        for m,s in zip(H,(1,-1)):
            c=Vector((X0+s*(float(p[2])+5.5*math.sin(math.pi*e)),float(p[1])+YB+1.0*math.sin(math.pi*e),Z0-float(p[0]))); as1=Vector((-s,0,0)); as2=Vector((-.62*s,0,-.78)); as_=as1.lerp(as2,e).normalized(); po=Vector((.30*s,1,-.05)).lerp(Vector((.85*s,.30,.50)),e).lerp(Vector((.34*s,1,.10)),sm(fra(i,24.2,28.5)))
            m.tieni(c,as_,dita18(as_,po,s>0),.24,Vector((.24*s,1,-.12)),via=Vector((7*s,46,-10))*via,apre=min(1.,ap)); m.H.mo.hide_render=bool(via>.985)
    return dict(n=60,anim=anim,camp=10,lastra=40,mobili=S1+[c1]+H[0].O+H[1].O,mar=.03,fuori_no=('mano',),ombra=(.05,.05,.06,.02))
# ---------- il telo: si apre, ci va la borsa, e alla fine si chiude con lo sporco dentro. Le pieghe sono calcolate (telo18.npz) ----------
TT18=.42; T18X,T18Z0,T18M,T18Z1=66.,5.,50.,95.
_POSTO18={1:lambda x,w: (-22+x,T18Z0+w),2:lambda x,w: (22-x,T18Z0+w),3:lambda x,w: (-T18X+w,T18M-x),4:lambda x,w: (22+x,T18Z0+w),5:lambda x,w: (-22-x,T18Z0+w),6:lambda x,w: (-22+w,T18M+x)}
_VERSO18={1:-1,2:1,3:-1,4:1,5:-1,6:-1}; _LUN18={1:(44.,45.),2:(44.,45.),3:(45.,132.),4:(44.,90.),5:(44.,90.),6:(45.,44.)}; _QUANTI18={1:10,2:10,3:11,4:9,5:9,6:8}
_QUANDO18={1:(4.5,14.5),2:(13.,23.),3:(26.5,37.5),4:(62.,71.),5:(71.,80.),6:(83.,91.)}
def tempo18(k,i): a,b=_QUANDO18[k]; d=_QUANTI18[k]; return (i-a)*d/(b-a) if i<=b else d+(i-b)
def pagina18(k,t):
    D=_dati18('telo18.npz')['p%d'%k]; t=min(max(t,0.),len(D)-1.001); a=int(t); P=D[a].astype(float)*(1-(t-a))+D[a+1].astype(float)*(t-a); X,Z=_POSTO18[k](P[...,0],P[...,2]); Q=np.stack([X,P[...,1],Z],-1); n=np.cross(np.gradient(Q,axis=0),np.gradient(Q,axis=1))*_VERSO18[k]; return Q,n/(np.linalg.norm(n,axis=-1,keepdims=True)+1e-9)
def su18(k,PN,w,s,alto):
    L,W=_LUN18[k]; P,N_=PN; a=np.clip(np.asarray(w,float)/W*(P.shape[0]-1),0,P.shape[0]-1.001); b=np.clip(np.asarray(s,float)/L*(P.shape[1]-1),0,P.shape[1]-1.001); i,j=a.astype(int),b.astype(int); u,v=(a-i)[...,None],(b-j)[...,None]; q=lambda G: (G[i,j]*(1-u)+G[i+1,j]*u)*(1-v)+(G[i,j+1]*(1-u)+G[i+1,j+1]*u)*v; return q(P)+q(N_)*np.asarray(alto,float)[...,None]
def feltro18():
    m,n=mat('feltro18',c=(.30,.32,.345),r=.96); g=n('ShaderNodeNewGeometry').outputs['Position']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':7.,'Detail':9.,'Roughness':.75}); r=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=r.color_ramp.elements; e[0].position=.34; e[0].color=(.13,.14,.16,1); e[1].position=.64; e[1].color=(.46,.48,.50,1); n.su('Base Color',r.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.55,'Distance':.03}); n.su('Normal',b.outputs[0])
    p,n=mat('pellicola18',c=(.70,.715,.72),r=.42,coat=.1); g=n('ShaderNodeNewGeometry').outputs['Position']; t=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':9.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.02}); n.su('Normal',b.outputs[0]); return m,p
class Panno18:
    def __init__(s,nw,ns,verso,m,nome,sp=TT18*.86,dove=1.):
        I=np.arange(nw*ns).reshape(nw,ns); F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4); s.o=oggetto(nome,[(i*.01,j*.01,0) for i in range(nw) for j in range(ns)],(F if verso>0 else F[:,::-1]).tolist(),m[0]); s.o.data.materials.append(m[1]); s.o['nome']=nome; q=s.o.modifiers.new('s','SOLIDIFY'); q.thickness=sp*K; q.offset=dove; q.material_offset=1; q.material_offset_rim=1
    def metti(s,P): P=np.asarray(P,float).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
def sporco18(L,nome='sporco9',seme=5):
    rg=np.random.default_rng(seme); M=[mat('spo_a18',c=(.70,.68,.63),r=.95)[0],mat('spo_b18',c=(.42,.20,.12),r=.95)[0],mat('spo_c18',c=(.33,.31,.28),r=.95)[0]]; VV=[[],[],[]]; FF=[[],[],[]]; PZ=[]; ic=np.array([(0,1,1.618),(0,-1,1.618),(0,1,-1.618),(0,-1,-1.618),(1,1.618,0),(-1,1.618,0),(1,-1.618,0),(-1,-1.618,0),(1.618,0,1),(-1.618,0,1),(1.618,0,-1),(-1.618,0,-1)])/1.9; fa=[(0,1,8),(0,8,4),(0,4,5),(0,5,9),(0,9,1),(1,9,7),(1,7,6),(1,6,8),(8,6,10),(8,10,4),(4,10,2),(4,2,5),(5,2,11),(5,11,9),(9,11,7),(3,2,10),(3,10,6),(3,6,7),(3,7,11),(3,11,2)]
    for x,y,z,r in L:
        k=int(rg.choice(3,p=(.62,.16,.22))); A=ic*rg.uniform(.6,1.15,(12,1))*r*np.array([1,rg.uniform(.45,.8),1])*rg.uniform(.75,1.2,3); a=rg.uniform(0,6.28); c,s_=math.cos(a),math.sin(a); A=np.c_[A[:,0]*c-A[:,2]*s_,A[:,1],A[:,0]*s_+A[:,2]*c]; A[:,1]-=A[:,1].min(); b=len(VV[k]); PZ.append((k,b,x,z)); VV[k]+=[v3(x+p[0],y+p[1],z+p[2]) for p in A]; FF[k]+=[tuple(b+i for i in f) for f in fa]
    O=[oggetto(nome,V,F,m,False) if V else None for V,F,m in zip(VV,FF,M)]; [o.__setitem__('nome',nome) for o in O if o]; sporco18.pezzi=PZ; sporco18.tutti=O; sporco18.V=[np.array(V,np.float32).reshape(-1,3) for V in VV]; return [o for o in O if o]
def presa_pag18(H,k,i,quale,apre=0.,r=.30,su=0.):
    D=_dati18('telo18.npz')['h%d'%k]; T_=_QUANTI18[k]; t=min(max(tempo18(k,i),0.),T_+0.); a=min(int(t),len(D)-2); h=(D[a]*(1-(t-a))+D[a+1]*(t-a)).astype(float)[quale]; th=min(math.pi*sm(t/T_),1.80); X,Z=_POSTO18[k](h[0],h[2]); O_=np.array(_POSTO18[k](0.,h[2])); e=np.array(_POSTO18[k](1.,h[2]))-O_; as_=Vector((e[0]*math.sin(th),-math.cos(th),e[1]*math.sin(th))); p=Vector((float(X),float(h[1])+.25+su,float(Z))); z=1. if H.H.dx else -1.; S=Vector((36.*z,56.,170.)); po=(S-p).normalized(); pol={3:Vector((.80*z,.40,.45)),6:Vector((.45*z,.40,.80))}.get(k,po); return dict(H.calcola(p,as_,dita18(as_,pol,H.H.dx),r,po,apre),lungo=(S-p).length+10)
def mano_telo18(H,i,PR,entra,esce):
    pr=lambda n_,i,ap,su=0.: presa_pag18(H,PR[n_][0],i,PR[n_][1],ap,su=su); via0=Vector((46 if H.H.dx else -46,40,150)); Q=[(_QUANDO18[k][0],_QUANDO18[k][0]+.80*(_QUANDO18[k][1]-_QUANDO18[k][0])) for k,_ in PR]
    if i<=entra[0] or i>=esce[1]: H.H.mo.hide_render=True; return
    for n_,(a,b) in enumerate(Q):
        if i<=b+.6:
            if i>=a-1.0 or n_==0: v=1-sm(fra(i,*entra)) if n_==0 else 0.; u=sm(fra(i,b-.2,b+.6)); A_=pr(n_,i,max(1-sm(fra(i,a-.8,a+.2)),u),7*u); H.metti_fra(A_,A_,0,via=via0*v,lungo=A_['lungo']); H.H.mo.hide_render=False; return
            b0=Q[n_-1][1]+.6; A_,B_=pr(n_-1,b0,1.,7.),pr(n_,a,1.); e=sm((i-b0)/(a-1.0-b0)); return H.metti_fra(A_,B_,e,arco=(0,11,7),lungo=A_['lungo']*(1-e)+B_['lungo']*e)
    A_=pr(len(Q)-1,Q[-1][1]+.6,1.,7.); H.metti_fra(A_,A_,0,via=via0*sm(fra(i,*esce)),lungo=A_['lungo']); H.H.mo.hide_render=False
@ripresa
def o04_telo():
    if 'borsa' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/borsa.py').read(),'borsa.py','exec'),globals())
    Z=altra18('E01')['bagno_e01'](); Z.mostra('bacinella',False); cam_cm(*CAM_TELO18); m=feltro18(); rov=(m[1],m[0]); T=TT18; on=lambda X,Z_: .05+.06*(np.sin(X*.21+Z_*.13)*np.sin(Z_*.27-X*.08)+1)*.5; gr=lambda x0,x1,nx,z0,z1,nz: np.meshgrid(np.linspace(z0,z1,nz),np.linspace(x0,x1,nx))[::-1]

    rX,rZ=gr(-22,22,19,T18Z0,T18M,20); rc=Panno18(19,20,-1,m,'telo9'); rc.metti(np.stack([rX,on(rX,rZ),rZ],-1)); r1=Panno18(20,19,-1,m,'telo9'); r2=Panno18(20,19,1,m,'telo9'); da=Panno18(56,20,-1,m,'telo9'); do=Panno18(56,13,-1,rov,'telo_doppio9',.22); wd,sd=np.meshgrid(np.linspace(0,132,56),np.linspace(0,45,20),indexing='ij'); xd=wd-T18X; doX,doZ=gr(-T18X,T18X,56,T18Z0,33.,13); APRE=[rc,r1,r2,da,do]; al=np.where(sd>17,1.15,.81)

    cX,cZ=gr(-22,22,19,T18Z0,T18Z1,39); cB=Panno18(19,39,-1,m,'telo9'); cC=Panno18(39,19,1,m,'telo9'); cA=Panno18(39,19,-1,m,'telo9'); d2=Panno18(56,13,-1,rov,'telo_doppio9',.22); wf,sf=np.meshgrid(np.linspace(0,90,39),np.linspace(0,44,19),indexing='ij'); CHIUDE=[cB,cC,cA,d2]
    rg=np.random.default_rng(8); L=[]
    for q in range(170): x,z=rg.normal(0,8.5),T18Z0+5+rg.gamma(2.,7.); abs(x)<18 and z<45 and L.append((x,T*(1.95 if z<33 else 1.0)+.10,z,abs(rg.normal(0,.42))+.12))
    SP=sporco18(L); O,g=borsa(0,0,0); T9=ordinata(1.2); bpy.context.view_layer.update(); RD=[]
    for o in T9:
        q=o
        while q.parent is not None: q=q.parent
        q not in RD and q is not g and RD.append(q)
    for q in RD: q.parent=g; q.matrix_parent_inverse=Matrix.Identity(4)
    BS=[o for o in O+T9 if o.type in('MESH','CURVE')]; [o.__setitem__('nome','borsa') for o in BS]; H=[Pizzico18('right'),Pizzico18('left')]; HB=mano_sb('right'); q_=HB.pieghe(1.55); cb=HB.P*HB.cil[1]+np.array([0,HB.cil[0],0])+HB.A*HB.zc
    lati=lambda X,Q0,k1,k2,P1,P2,w,alto: np.where((X>22.01)[...,None],su18(k2,P2,w,np.maximum(X-22,0),alto),np.where((X<-22.01)[...,None],su18(k1,P1,w,np.maximum(-X-22,0),alto),Q0))
    def anim(f):
        i=f/1.25; ap=i<58.5; [setattr(p.o,'hide_render',not ap) for p in APRE]; do.o.hide_render=not 25.5<i<58.5; [setattr(p.o,'hide_render',ap) for p in CHIUDE]; [setattr(o,'hide_render',ap or i>=70.9) for o in SP]
        if ap:
            p1,p2,p3=[pagina18(k,tempo18(k,i)) for k in (1,2,3)]; r1.metti(p1[0]); r2.metti(p2[0]); e=sm(fra(i,23.6,26.4)); q=lati(xd,p3[0],1,2,p1,p2,T18M-T18Z0-sd,al); da.metti(q*(1-e)+p3[0]*e); do.metti(lati(doX,np.stack([doX,on(doX,doZ)+T,doZ],-1),1,2,p1,p2,doZ-T18Z0,np.full(doX.shape,T)))
        else:
            p4,p5,p6=[pagina18(k,tempo18(k,i)) for k in (4,5,6)]; e=sm(fra(i,81.,83.)); av=cZ>T18M+.01; cB.metti(np.where(av[...,None],su18(6,p6,cX+22,np.maximum(cZ-T18M,0),np.zeros(cX.shape)),np.stack([cX,on(cX,cZ),cZ],-1)))
            for o,p,w5,q in ((cC,p4,44-sf,.81),(cA,p5,sf,1.24)): Q=su18(6,p6,w5,np.maximum(wf-45,0),np.full(wf.shape,q)); u=e*np.clip((wf-45)/4.,0,1)[...,None]; o.metti(p[0]*(1-u)+Q*u)
            d2.metti(lati(doX,np.stack([doX,on(doX,doZ)+T,doZ],-1),5,4,p5,p4,doZ-T18Z0,np.full(doX.shape,T)))
        b=1-(1-min(1.,max(0.,fra(i,42.3,53.4))))**2.1; g.matrix_world=Matrix.Translation(v3(33+104*(1-b)**1.15,1.0+58*(1-b)**1.25,66+66*(1-b)))@Matrix.Rotation(math.radians(-14-22*(1-b)),4,'Z'); [setattr(o,'hide_render',not 42.4<i<58.5) for o in BS]
        M=W0.inverted()@g.matrix_world@W0; v=min(1.,max(0.,fra(i,53.5,56.6)))**1.8; cc=M@Vector((0,37.,0)); ax=M.to_3x3()@Vector((1,0,0)); posa_presa_sb(HB,q_ if v<=0 else HB.pieghe(1.55,1-min(1.,v*4)),cb,tuple(cc+Vector((40,120,80))*v),tuple(-ax),(0,1,0),(.10,.80,.72),170.); HB.mo.hide_render=not 42.4<i<57.
        if i<43: mano_telo18(H[0],i,[(2,0),(3,1)],(7.5,12.2),(36.,41.)); mano_telo18(H[1],i,[(1,0),(3,0)],(.6,4.),(36.,41.))
        elif i>59: mano_telo18(H[0],i,[(4,0)],(60.2,61.6),(69.8,73.6)) if i<74 else mano_telo18(H[0],i,[(6,1)],(78.6,81.8),(90.2,96.)); mano_telo18(H[1],i,[(5,0),(6,0)],(65.,70.4),(90.2,96.))
        else: H[0].H.mo.hide_render=H[1].H.mo.hide_render=True
    return dict(n=124,anim=anim,camp=10,lastra=48,mobili=lambda f: [p.o for p in APRE+CHIUDE]+(BS+HB.O if 53<f<74 else [])+(SP if f>72 else [])+(H[0].O+H[1].O if f<53 or f>74 else []),mar=.03,fuori_no=('mano','borsa','sporco9'),ombra=(.04,.04,.05,.02))
CAM_TELO18=((24,132,215),(3,27,44),30,10,(0,4,50))
# ---------- l'aspiratutto lungo il muro, poi lo straccio a strisce ----------
def microfibra18(c,nome):
    m,n=mat(nome,c=c,r=.97,sss=.04); g=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':26.,'Detail':5.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.75,'Distance':.02}); n.su('Normal',b.outputs[0]); h=n('ShaderNodeHueSaturation',{'Color':(*c,1),'Value':1.}); q=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.72,'To Max':1.22}); n.t.links.new(q.outputs[0],h.inputs['Value']); n.su('Base Color',h.outputs[0]); return m
def piegato18(lx,lz,strati,sp,m,nome,seme=1,ns=26):
    P=[]; r=sp*.5; rg=np.random.default_rng(seme)
    for j in range(strati):
        y=sp*.5+j*sp; d=lz/2-r-rg.uniform(0,.35); q=np.linspace(-d,d,14); P+=[(z,y) for z in (q if j%2==0 else q[::-1])]
        if j<strati-1: s=1 if j%2==0 else -1; P+=[(s*(d+r*math.sin(a)),y+r-r*math.cos(a)) for a in np.linspace(0,math.pi,7)[1:-1]]
    P=np.array(P); X=np.linspace(-lx/2,lx/2,ns); G=np.stack([np.broadcast_to(X,(len(P),ns)),np.repeat(P[:,1:],ns,1),np.repeat(P[:,:1],ns,1)],-1).copy(); G[...,1]+=.10*sp*np.sin(X*.55+seme)[None]*(P[:,1:]/(sp*strati)); G[...,0]+=.18*np.sin(P[:,1]*5.)[:,None]*np.sign(X)[None]*(np.abs(X)>lx*.45); k=Panno18(len(P),ns,1,m if isinstance(m,tuple) else (m,m),nome,sp*.86,0.); k.metti(G); return k.o
def bocca18(i):
    P=((0,-50,0,4.),(2.5,-50,0,2.7),(14.5,41,0,2.7),(16.4,17,1.6,4.5),(17,17,0,4.5),(20.4,17,0,53),(22.2,-5,3.,5.),(22.8,-5,0,4.5),(26,-5,0,53),(27.8,-27,3.,5.),(28.4,-27,0,4.5),(31.4,-27,0,53),(35,10,46,120)); a,b=next(((a,b) for a,b in zip(P,P[1:]) if a[0]<=i<=b[0]),(P[-1],P[-1])); e=0. if a is b else sm((i-a[0])/(b[0]-a[0])) if b[0]-a[0]<4 else (lambda u: u*.5+sm(u)*.5)((i-a[0])/(b[0]-a[0])); return tuple(x+(y-x)*e for x,y in zip(a[1:],b[1:]))
def panno_dove18(i):
    P=((36,-36,12),(40,-36,12),(48.5,36,12),(50.5,36,28),(59,-36,28),(61,-36,44),(69.5,36,44),(99,36,44)); a,b=next(((a,b) for a,b in zip(P,P[1:]) if a[0]<=i<=b[0]),(P[0],P[0])); u=0. if a is b else (i-a[0])/(b[0]-a[0]); e=sm(u); return a[1]+(b[1]-a[1])*e+(7*math.sin(math.pi*u)*(1 if a[1]>0 else -1) if a[1]==b[1] and a[2]!=b[2] else 0),a[2]+(b[2]-a[2])*e
@ripresa
def o04_pulisce():
    Z=altra18('E01')['bagno_e01'](); Z.mostra('bacinella',False); cam_cm((18,98,152),(-1,7,27),37,10,(0,2,24)); rg=np.random.default_rng(12); L=[]
    for _ in range(230): L.append((rg.uniform(-41,41),.03,.9+abs(rg.normal(0,1.7)),abs(rg.normal(0,.30))+.07))
    for _ in range(110): L.append((float(np.clip(rg.normal(-4,16),-37,27)),.03,rg.uniform(5,48),abs(rg.normal(0,.26))+.06))
    SP=sporco18(L); PZ,TU,V0=sporco18.pezzi,sporco18.tutti,sporco18.V; t_=np.full(len(PZ),99.); xz=np.array([(x,z) for _,_,x,z in PZ])
    for q in np.arange(0,32,.1): x,y,z=bocca18(q); k=(t_>98)&(np.abs(xz[:,0]-x)<11.3)&(np.abs(xz[:,1]-z)<2.6)&(y<1.); t_[k]=q
    A_,c=attrezzo('aspiraliquidi'); AS=A_.oggetti('a.aspiraliquidi'); [setattr(o,'hide_render',True) for o in AS if o.material_slots[0].material.name.startswith('guaina')]; AS=[o for o in AS if not o.hide_render]; cr=next(o.material_slots[0].material for o in AS if o.material_slots[0].material.name.startswith('cromo')); TB=tubo([v3(.1,51.0,18.5),v3(.1,83,52.)],.176,32,cr,'aspiratutto9'); nm18(AS+[TB],'aspiratutto9')
    ST=piegato18(24,16,4,.46,microfibra18((.045,.17,.38),'microfibra18'),'straccio',3); gx,gz=np.meshgrid(np.linspace(-51,51,103),np.linspace(1,56,56)); I=np.arange(gx.size).reshape(gx.shape); BG=oggetto('bagnato9',np.stack([gx*K,-gz*K,np.full(gx.shape,.012*K)],-1).reshape(-1,3).tolist(),np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),None); BG['nome']='bagnato9'; at=BG.data.attributes.new('umido','FLOAT','POINT'); m,n=mat('umido18',c=(.035,.04,.045),r=.05,spec=.7); q=n('ShaderNodeMath',{0:n('ShaderNodeAttribute',attribute_name='umido').outputs['Fac'],1:.20},operation='MULTIPLY'); n.su('Alpha',q.outputs[0]); BG.data.materials.append(m)
    tw=np.full(gx.size,199.); X_,Z_=gx.ravel(),gz.ravel(); bo=rg.normal(0,.5,gx.size)
    for q in np.arange(40,69.6,.1): x,z=panno_dove18(q); k=(tw>198)&(np.abs(X_-x)<11.6+bo)&(np.abs(Z_-z)<9.5+bo); tw[k]=q
    HP=mano_sb('right')
    def anim(f):
        i=f/1.25; asp=i<34.6; [setattr(o,'hide_render',not asp) for o in AS+[TB]+SP]; [setattr(o,'hide_render',asp) for o in (ST,HP.mo,BG)]
        if asp:
            x,y,z=bocca18(i); c.matrix_basis=W0@Matrix.Translation((x,y+.02,z)); TB.matrix_world=Matrix.Translation(v3(x,y+.02,z))
            for k,o in enumerate(TU):
                if o is None: continue
                V=V0[k].copy()
                for (kk,b,_,_),t in zip(PZ,t_):
                    if kk==k and i>=t: V[b:b+12,2]=-.3
                o.data.vertices.foreach_set('co',V.ravel()); o.data.update()
        else:
            x,z=panno_dove18(i); ST.matrix_world=Matrix.Translation(v3(x,.03,z))@Matrix.Rotation(math.radians(4*math.sin(i*.5)),4,'Z'); u=np.clip((i-tw)/.8,0,1).astype(np.float32); BG.data.attributes['umido'].data.foreach_set('value',u); co=np.c_[X_*K,-Z_*K,np.where(u>0,.012,-.4)*K]; BG.data.vertices.foreach_set('co',co.astype(np.float32).ravel()); BG.data.update(); ve=(1-min(1.,max(0.,fra(i,36.3,40.1))))**2.; v=ve+sm(fra(i,70.2,74)); p=Vector((x+1.,1.95,z+1.5)); S2=Vector((46.,66.,190.)); piatta18(HP,tuple(p+Vector((30,34,124))*ve+Vector((26,40,86))*(v-ve)),(-.38,0,-.92),(0,-1,0),tuple((S2-p).normalized()),(S2-p).length); HP.mo.hide_render=bool(i<36.4 or v-ve>.985)
    return dict(n=94,anim=anim,camp=10,lastra=48,mobili=lambda f: (AS+[TB]+SP if f<43.5 else [])+([ST,HP.mo] if f>42.5 else []),mar=.03,fuori_no=('mano','aspiratutto9','sporco9'),ombra=(.05,.05,.06,.03))
# ---------- gli attrezzi in fila, uno per uno ----------
if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
def copri_fila18():
    for x,s in ((-6.8,1),(6.8,4)): o=copriscarpa(x,0,90,s); o.matrix_world=Matrix.Scale(.70,4,(0,0,1))@o.matrix_world
def telo_fila18(): piegato18(36,27,8,.46,feltro18(),'telo9',2)
def stracci_fila18():
    a=piegato18(20,14,4,.40,microfibra18((.045,.17,.38),'microfibra18'),'straccio',3); b=piegato18(20,14,4,.40,microfibra18((.62,.50,.10),'microfibra18g'),'straccio',5); a.matrix_world=Matrix.Translation(v3(-3.2,0,-2.5)); b.matrix_world=Matrix.Translation(v3(3.2,1.75,2.5))@Matrix.Rotation(math.radians(9),4,'Z')
def sacchi_fila18():
    m,n=mat('sacco18',c=(.60,.61,.60),r=.36,coat=.2,sss=.08); g=n('ShaderNodeTexCoord').outputs['Object']; w=n('ShaderNodeTexNoise',{'Vector':g,'Scale':5.,'Detail':6.}); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.5,'Distance':.05}); n.su('Normal',b.outputs[0]); bu=mat('buio_r18',c=(.05,.05,.05),r=.9)[0]; fa=mat('fascia18',c=(.03,.13,.36),r=.45)[0]; bi=mat('bianco18',c=(.85,.85,.83),r=.6)[0]; R=4.4
    tubo([v3(-17,R,0),v3(17,R,0)],R*K,56,m,'sacco9'); tubo([v3(-5.8,R,0),v3(5.8,R,0)],(R+.06)*K,56,fa,'sacco9')
    for s in (-1,1): tubo([v3(s*16.95,R,0),v3(s*17.03,R,0)],1.5*K,24,bu,'sacco9')
    nx,ns=30,16; P=[(x+.12*math.sin(j*1.3),.10+.22*math.sin(j*.9+x*.35)**2*(j>2),1.0+j*.85) for j in range(ns) for x in np.linspace(-16.6,16.6,nx)]; o=oggetto('sacco9',[v3(*q) for q in P],[(j*nx+i,(j+1)*nx+i,(j+1)*nx+i+1,j*nx+i+1) for j in range(ns-1) for i in range(nx-1)],m); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.012
    cu=bpy.data.curves.new('scritta18','FONT'); cu.body='SACCHI\nMACERIE'; cu.size=.30; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.0015; cu.materials.append(bi); t=bpy.data.objects.new('scritta18',cu); bpy.context.scene.collection.objects.link(t); t.location=v3(0,2*R+.10,0)
def aspiratutto18():
    gr,n=mat('asp_gri18',c=(.040,.043,.049),r=.46); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':40.,'Detail':2.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.16,'Distance':.01}); n.su('Normal',b.outputs[0]); gi=mat('asp_gia18',c=(.66,.33,.015),r=.36,coat=.2)[0]; ne=mat('tubo_asp18',c=(.03,.031,.034),r=.5)[0]; C=lambda P,m: nm18([cil('aspiratutto9',P,m,64)],'aspiratutto9')
    C([(.001,3),(14.2,3),(15.0,3.8),(16.0,27.2),(16.9,27.5),(16.9,29.4),(.001,29.4)],gr); C([(.001,29.4),(16.6,29.4),(16.8,31.6),(15.9,34),(13.4,38.2),(11.0,40.2),(.001,41.)],gi); C([(.001,40.6),(8.2,40.6),(8.2,42.4),(7.4,43.),(.001,43.2)],gr)
    tubo(curva([v3(-9.5,38.,0),v3(-9.5,48.,0),v3(9.5,48.,0),v3(9.5,38.,0)],.1,.35),.135,18,gr,'aspiratutto9'); nm18([scatola('aspiratutto9',v3(s*16.9,28.6,0),(1.6*K,5.4*K,6.4*K),gi,.03) for s in (-1,1)]+[scatola('aspiratutto9',v3(0,43.6,3.2),(2.6*K,3.6*K,1.*K),mat('asp_ros18',c=(.55,.03,.02),r=.35)[0],.02)],'aspiratutto9'); tubo([v3(0,17,14.6),v3(0,17,19.4)],.27,28,gr,'aspiratutto9')
    for x in (-10,10):
        for z in (-10,10): tubo([v3(x-1.2,1.7,z),v3(x+1.2,1.7,z)],.17,20,ne,'aspiratutto9')
    P=np.array(dolce_cm([(0,17,19),(4,17,23.5),(14,18.5,22),(22,22,10),(21.5,25.5,-8),(10,28,-20),(-8,30,-20.5),(-20.5,31,-9),(-20,31,7),(-15,31,17)],16)); tubo([v3(*q) for q in P],[(1.72+.24*(k%2))*K for k in range(len(P))],14,ne,'aspiratutto9'); tubo([v3(*P[-1]),v3(-10.5,30.8,22.5)],.19,20,gr,'aspiratutto9')
fila_attrezzi('o04_attrezzi',[('copriscarpe9',copri_fila18,dict(dritto=True)),('telo9',telo_fila18,dict(dritto=True)),('aspiratutto9',aspiratutto18,dict(dritto=True,scala=.62)),('straccio',stracci_fila18,dict(dritto=True)),('sacco9',sacchi_fila18,dict(dritto=True)),'carta'],telo=(.50,.52,.50))
# ---------- la prova del cliente: è la sua mano che apre e chiude ----------
def nm18(O,n): [o.__setitem__('nome',n) for o in O]; return O
@ripresa
def o04_prova():
    D=altra18('D02'); Z=importa('D02',togli=('asciugamano','lavabo.acqua','lavabo.mulinello')); luce_bagno(); cam_cm((-27,121,63),(-.5,88.5,12),44,6,(0,92,14)); J=D['getto_vasca'](); H=Pizzico18('right',True); nm18(H.O,'mano_cliente9'); I_=W0.inverted(); M0=Z.MW['mix.leva'].copy()
    def anim(f):
        t=sm(fra(f,3,14))*(1-sm(fra(f,46,56))); D['leva_alza'](Z,t); fo=sm(fra(f,9,12)) if f<54 else 1; D['getto_vasca_posa'](J,f,fo if f<58 else 0,testa=min(1,max(.03,fra(f,9,12))),coda=0 if f<54 else sm(fra(f,54,57.5)))
        bpy.context.view_layer.update(); T=(I_@Z.P['mix.leva'].matrix_world)@M0.inverted(); R=T.to_3x3(); H.tieni(T@Vector((.15,99.42,13.9)),R@Vector((0,-1,-.16)),R@Vector((-1,.02,-.30)),.58,Vector((.80,-.10,.60)))
    return dict(n=72,anim=anim,camp=10,lastra=48,mobili=lambda f:(Z.oggetti('mix.leva')+H.O if f<17 or f>44 else [])+[J[0][0]]+J[1],mar=.025,fuori_no=('mano_cliente9',))
# ---------- la valvola generale: la gira lui ----------
@ripresa
def o04_valvola():
    S=altra18('D06')['generale'](cam=((23,113,98),(4.0,95.0,4),48,8,(0,98,6))); H=Pizzico18('right',True); nm18(H.O,'mano_cliente9')
    def anim(f):
        i=f/1.25; g=sm(fra(i,15,29)); v=1-sm(fra(i,3,12))+sm(fra(i,33,42)); ap=1-sm(fra(i,11,15))+sm(fra(i,29,33)); S.posa(g); S.gir.rotation_euler=(math.pi/2,min(i,15)*.36+(min(max(i,15),29)-15)*.36*.5,0); t=math.pi/2*g; u=Vector((math.sin(t),math.cos(t),0))
        H.tieni(Vector((0,98,9.30))+u*(9.2-.6*g),(0,0,-1),Vector((-.96,-.28,-.05)).lerp(Vector((-.93,.36,-.05)),g),.74,Vector((.62,-.74,.50)).lerp(Vector((.50,-.80,.50)),g),via=Vector((34,-10+2*g,10))*v,apre=ap); H.H.mo.hide_render=bool(v>.985)
    return dict(n=57.5,anim=anim,camp=8,lastra=48,mobili=[S.leva,S.gir]+H.O,mar=.03,fuori_no=('mano_cliente9','leva_generale'))
