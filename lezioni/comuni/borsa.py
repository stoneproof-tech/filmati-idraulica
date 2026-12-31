
BL,BW,BH=52.,27.,22.
def m_tela(nome='tela_b',c=(.022,.024,.030)):
    m,n=mat(nome,c=c,r=.82); g=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave',{'Vector':g.outputs['Object'],'Scale':38.0},wave_type='BANDS',bands_direction='X'); w2=n('ShaderNodeTexWave',{'Vector':g.outputs['Object'],'Scale':38.0},wave_type='BANDS',bands_direction='Z'); a=n('ShaderNodeMath',{0:w.outputs[1] if len(w.outputs)>1 else w.outputs[0],1:w2.outputs[1] if len(w2.outputs)>1 else w2.outputs[0]},operation='MAXIMUM'); b=n('ShaderNodeBump',{'Height':a.outputs[0],'Strength':.35,'Distance':.012}); n.su('Normal',b.outputs[0]); return m
def parete_tela(nome,A,B,H,m,sp=.5,pancia=.6,seme=1,n1=34,n2=12):
    rg=np.random.default_rng(seme); A,B=np.array(A,float),np.array(B,float); d=(B-A)/np.linalg.norm(B-A); nn=np.array([d[1],-d[0]]); f1,f2=rg.uniform(0,6,2); V=[]
    for s_ in (-1,1):
        for i in range(n1):
            for j in range(n2): u,v=i/(n1-1),j/(n2-1); p=A+(B-A)*u+nn*(s_*sp/2+pancia*math.sin(math.pi*u)*v*(.6+.4*math.sin(u*7+f1))+.18*math.sin(u*23+f2)*v); V.append(v3(p[0],H*v,p[1]))
    k=n1*n2; F=[(q*k+i*n2+j,q*k+(i+1)*n2+j,q*k+(i+1)*n2+j+1,q*k+i*n2+j+1)[::(1 if q else -1)] for q in (0,1) for i in range(n1-1) for j in range(n2-1)]; F+=[(i*n2+n2-1,(i+1)*n2+n2-1,k+(i+1)*n2+n2-1,k+i*n2+n2-1) for i in range(n1-1)]; F+=[(j,j+1,k+j+1,k+j) for j in range(n2-1)]+[(k-n2+j,2*k-n2+j,2*k-n2+j+1,k-n2+j+1) for j in range(n2-1)]; o=oggetto(nome,V,F,m); o['nome']='borsa'
    orlo=tubo([Vector(((A+(B-A)*u+nn*(pancia*math.sin(math.pi*u)*(.6+.4*math.sin(u*7+f1))+.18*math.sin(u*23+f2)))[0]*K,-(A+(B-A)*u+nn*(pancia*math.sin(math.pi*u)*(.6+.4*math.sin(u*7+f1))+.18*math.sin(u*23+f2)))[1]*K,H*K)) for u in np.linspace(0,1,40)],.060,10,mat('orlo_b',c=(.75,.24,.02),r=.7)[0],'borsa'); orlo['nome']='borsa'; return [o,orlo]
def m_nylon(nome='nylon_b',c=(.034,.036,.041)):
    m=bpy.data.materials.get(nome)
    if m: return m
    m,n=mat(nome,c=c,r=.62); g=n('ShaderNodeTexCoord'); W=[n('ShaderNodeTexWave',{'Vector':g.outputs['UV'],'Scale':1.0,'Distortion':.25,'Detail':1.},wave_type='BANDS',bands_direction=d) for d in 'XY']; a=n('ShaderNodeMath',{0:W[0].outputs[1],1:W[1].outputs[1]},operation='MULTIPLY'); b=n('ShaderNodeBump',{'Height':a.outputs[0],'Strength':.40,'Distance':.008}); n.su('Normal',b.outputs[0]); r=n('ShaderNodeMapRange',{'Value':a.outputs[0],'To Min':.86,'To Max':1.18}); h=n('ShaderNodeHueSaturation',{'Color':(*c,1),'Value':1.}); n.t.links.new(r.outputs[0],h.inputs['Value']); n.su('Base Color',h.outputs[0]); n.su('Sheen Weight',.25) if 'Sheen Weight' in n.b.inputs else None; return m
def pannello_b(nome,C,H,m,sp=.55,y0=0.,gonfia=None,n2=14,orlo=True,cuci=True,filo=(.78,.24,.03)):
    C=np.array(C,float); d=np.gradient(C,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; N_=np.c_[d[:,1],-d[:,0]]; n1=len(C); u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; L=u[-1]; U=u/L; H=np.array([H(q) if callable(H) else H for q in U],float); v=np.linspace(0,1,n2); G=np.array([[gonfia(a,b) if gonfia else 0. for b in v] for a in U]); O=[]
    def pelle(s): P=C[:,None,:]+N_[:,None,:]*(G+s)[...,None]; Y=y0+(H-y0)[:,None]*v[None,:]; return np.stack([P[...,0],Y,P[...,1]],-1)
    A,B=pelle(-sp/2),pelle(sp/2); V=[v3(*q) for q in A.reshape(-1,3)]+[v3(*q) for q in B.reshape(-1,3)]; k=n1*n2; F=[tuple((q*k+i*n2+j,q*k+(i+1)*n2+j,q*k+(i+1)*n2+j+1,q*k+i*n2+j+1)[::(-1 if q else 1)]) for q in (0,1) for i in range(n1-1) for j in range(n2-1)]+[(i*n2+n2-1,(i+1)*n2+n2-1,k+(i+1)*n2+n2-1,k+i*n2+n2-1) for i in range(n1-1)]+[(j,j+1,k+j+1,k+j) for j in range(n2-1)]+[(k-n2+j,2*k-n2+j,2*k-n2+j+1,k-n2+j+1) for j in range(n2-1)]
    o=oggetto(nome,V,F,m); uv=o.data.uv_layers.new(name='UVMap'); Q=np.concatenate([np.stack([np.repeat(u,n2)*3.2,np.tile(v,n1)*np.repeat(H-y0,n2)*3.2],-1)]*2); l=np.empty(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',l); uv.data.foreach_set('uv',Q[l].astype(np.float32).ravel()); O.append(o)
    if orlo:
        fe=m_nylon('fettuccia_b',(.050,.052,.058)); top=np.stack([C[:,0]+N_[:,0]*G[:,-1],H,C[:,1]+N_[:,1]*G[:,-1]],-1); pr=[(-sp/2-.13,-1.7),(-sp/2-.16,-.2),(-sp/2+.05,.16),(sp/2-.05,.16),(sp/2+.16,-.2),(sp/2+.13,-1.7)]; V=[v3(q[0]+N_[i,0]*a,q[1]+b,q[2]+N_[i,1]*a) for i,q in enumerate(top) for a,b in pr]; z=len(pr); F=[(i*z+j,i*z+j+1,(i+1)*z+j+1,(i+1)*z+j) for i in range(n1-1) for j in range(z-1)]; e=oggetto(nome,V,F,fe); uv=e.data.uv_layers.new(name='UVMap'); Q=np.array([(u[i]*5,j*1.6) for i in range(n1) for j in range(z)]); l=np.empty(len(e.data.loops),int); e.data.loops.foreach_get('vertex_index',l); uv.data.foreach_set('uv',Q[l].astype(np.float32).ravel()); O.append(e)
        if cuci:
            fm=mat('filo_b',c=filo,r=.6)[0]; q=0.; VV=[]; FF=[]
            while q<L-.5:
                for s_ in (1,-1):
                    a,b=[np.array([np.interp(w,u,top[:,k_]) for k_ in range(3)]) for w in (q,q+.42)]; nn=np.array([np.interp(q,u,N_[:,0]),0,np.interp(q,u,N_[:,1])])*(sp/2+.17)*s_; k0=len(VV); VV+=[v3(*(w+nn+np.array([0,h_,0]))) for w in (a,b) for h_ in (-1.38,-1.26)]; VV+=[v3(*(w+nn*1.25+np.array([0,h_,0]))) for w in (a,b) for h_ in (-1.36,-1.28)]; FF+=[(k0+4,k0+6,k0+7,k0+5),(k0,k0+4,k0+5,k0+1),(k0+2,k0+3,k0+7,k0+6),(k0,k0+2,k0+6,k0+4),(k0+1,k0+5,k0+7,k0+3)]
                q+=.66
            O.append(oggetto(nome,VV,FF,fm,False))
    for o in O: o['nome']='borsa'
    return O
def dritta(A,B,n=60): return [tuple(np.array(A,float)+(np.array(B,float)-np.array(A,float))*t) for t in np.linspace(0,1,n)]
def tasche(z,X,H,m,verso=1.,x0=-25.2,x1=25.2,pancia=1.5,y0=1.2,n=150):
    X=sorted(X); S=[x0]+[(a+b)/2 for a,b in zip(X,X[1:])]+[x1]
    def g(u,v): x=x0+(x1-x0)*u; k=max(0,min(len(X)-1,int(np.searchsorted(S,x))-1)); a,b=S[k],S[k+1]; q=math.sin(math.pi*min(1,max(0,(x-a)/(b-a)))); return verso*(-1.0+(pancia+1.0)*q**.7*(.55+.45*v))
    O=pannello_b('borsa',dritta((x0,z),(x1,z),n),H,m,.35,y0,g,12)
    return O
def borsa(x=0.,z=0.,y=0.,divisori=True):
    te=m_nylon(); pl,n=mat('plast_b',c=(.022,.023,.025),r=.46); t0=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':60.,'Detail':2.}); b0=n('ShaderNodeBump',{'Height':t0.outputs[0],'Strength':.18,'Distance':.01}); n.su('Normal',b0.outputs[0]); ac,_=mat('manico_b',c=(.60,.61,.63),m=1.,r=.24); sp_,n=mat('spugna_b',c=(.028,.028,.030),r=.92); t0=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':40.,'Detail':3.}); b0=n('ShaderNodeBump',{'Height':t0.outputs[0],'Strength':.4,'Distance':.02}); n.su('Normal',b0.outputs[0]); O=[]; a,b=BL/2,BW/2

    q=scatola('borsa',v3(0,.75,0),((BL+1.6)*K,(BW+1.6)*K,1.5*K),pl,.55*K); O.append(q); R=2.6; pts=[]
    for cx,cz,a0 in ((a-R+.8,b-R+.8,0),(-a+R-.8,b-R+.8,90),(-a+R-.8,-b+R-.8,180),(a-R+.8,-b+R-.8,270)): pts+=[(cx+R*math.cos(math.radians(a0+g)),cz+R*math.sin(math.radians(a0+g))) for g in range(0,91,10)]
    pts.append(pts[0]); D=[]
    for p,q in zip(pts,pts[1:]): k=max(1,int(math.dist(p,q)/1.2)); D+=[(p[0]+(q[0]-p[0])*i/k,p[1]+(q[1]-p[1])*i/k) for i in range(k)]
    D.append(pts[0]); O+=pannello_b('borsa',D,6.4,pl,.42,.6,None,5,False); u=0
    for i in range(0,len(D)-1,3): p,q=D[i],D[i+1]; an=math.atan2(q[1]-p[1],q[0]-p[0]); s_=scatola('borsa',(0,0,0),(.55*K,.40*K,4.6*K),pl,.12*K); s_.matrix_world=Matrix.Translation(v3((p[0]+q[0])/2+.28*math.sin(an),3.5,(p[1]+q[1])/2-.28*math.cos(an)))@Matrix.Rotation(-an,4,'Z'); O.append(s_)
    for sx in (-1,1):
        for sz in (-1,1): O.append(scatola('borsa',v3(sx*(a-4),-.1,sz*(b-3.4)),(4*K,3*K,.6*K),pl,.2*K))

    pan=lambda u,v: .75*math.sin(math.pi*min(1,v*1.1))*abs(math.sin(math.pi*2*u))**.6+.16*math.sin(u*41+1.3)*v
    alto=lambda u: BH+1.6+.9*math.cos(4*math.pi*u)*-1+.10*math.sin(u*37)
    D2=[(px*.982,pz*.965) for px,pz in D]; O+=pannello_b('borsa',D2,alto,te,.65,1.,pan,16)

    for x0,x1 in ((-22.5,-3.),(3.,22.5)): O+=pannello_b('borsa',dritta((x1,b+1.35),(x0,b+1.35),40),lambda u: 15.6,te,.4,5.2,lambda u,v: 1.9*math.sin(math.pi*u)**.6*(.45+.55*v)-.25,10)

    for s_ in (-1,1):
        O.append(tubo([v3(s_*(a+.4),8,0),v3(s_*(a+.4),BH+15,0)],.095,20,ac,'borsa')); O.append(scatola('borsa',v3(s_*(a+.9),13.5,0),(.5*K,5.4*K,9.5*K),pl,.15*K)); O.append(cil('borsa',[(0,-1.),(1.35,-1.),(1.55,-.7),(1.55,.7),(1.35,1.),(0,1.)],pl,28)); O[-1].matrix_world=Matrix.Translation(v3(s_*(a+.4),BH+15,0))@Matrix.Rotation(math.pi/2,4,'Y')
        for yy in (10.4,16.6):
            for zz in (-1.7,1.7): r=cil('borsa',[(0,-.05),(.55,-.05),(.50,.16),(0,.24)],ac,20); r.matrix_world=Matrix.Translation(v3(s_*(a+1.15),yy,zz))@Matrix.Rotation(s_*math.pi/2,4,'Y'); O.append(r)
    O.append(tubo([v3(-a-1.2,BH+15,0),v3(a+1.2,BH+15,0)],.115,24,ac,'borsa')); G=[(1.15,-8.2),(1.75,-8.0)]
    for k in range(16): G+=[(1.92,-7.8+k),(1.92,-7.25+k),(1.78,-7.15+k),(1.78,-6.9+k)]
    g_=cil('borsa',G+[(1.75,8.0),(1.15,8.2)],sp_,40); g_.matrix_world=Matrix.Translation(v3(0,BH+15,0))@Matrix.Rotation(math.pi/2,4,'Y'); O.append(g_)
    if divisori:
        O+=pannello_b('borsa',dritta((a-.9,-4.4),(-a+.9,-4.4),50),BH-1.,te,.5,1.2,lambda u,v: .25*math.sin(u*9),10); O+=tasche(-6.6,(-21,-14.5,-8,-1.5,5.5,12.5,19.5),16.5,te,1.,pancia=.9); O+=tasche(2.2,(-21,-17.5,-13.5,-9.5,-5,-.2,5.5,11.5,17,21.5),12.5,te,1.,pancia=1.2)
    g=gruppo_t(O,None); [o.__setitem__('nome','borsa') for o in O]; g.matrix_world=Matrix.Translation(v3(x,y,z)); return O,g
SU_Z=Matrix.Rotation(math.radians(90),4,'Z')
def in_borsa(tipo,x,y,z,ry=0.,tip='su',rx=0.,rz=0.,k=1.):
    A_,c=attrezzo(tipo); M=Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Rotation(math.radians(rz),4,'Z'); c.matrix_basis=W0@Matrix.Translation((x,y,z))@M@(SU_Z if tip=='su' else Matrix.Identity(4))@Matrix.Scale(k,4); return A_.oggetti('a.'+tipo)
def tubetto_flex(P,nome='flessibili'):
    t=flessibile_t(P,.60,nome,q=150); o=t.o; ni,_=mat('nichel4',c=(.66,.64,.60),m=1.,r=.24); bu,_=mat('bussola4',c=(.62,.63,.64),m=1.,r=.30); O=[o]; W=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',W); C=W.reshape(-1,20,3).mean(1) if len(W)//60*60==len(W) else W.reshape(-1,3)[:len(W)//60*20].reshape(-1,20,3).mean(1)
    for a,b in ((C[0],C[3]),(C[-1],C[-4])):
        d=Vector(a-b).normalized(); M=Matrix.Translation(Vector(a))@d.to_track_quat('Z','Y').to_matrix().to_4x4()
        for g,m,k in (([(.60,-2.0),(.70,-1.95),(.70,-1.35),(.655,-1.28),(.655,-1.08),(.70,-1.0),(.70,-.35),(.62,-.30),(.60,-.30)],bu,40),([(.50,-.30),(.66,-.30),(.66,.0),(.50,.0)],bu,40),([(.62,-.12),(.94,-.12),(1.04,.02),(1.04,1.12),(.96,1.24),(.64,1.24),(.64,.2)],ni,6)): e=cil(nome,g,m,k,True,k!=6); e.matrix_world=M; e['nome']=nome; O.append(e)
    return O
def scatoletta(x,y,z,w,h,d,testo,c=(.10,.25,.55),nome='scatoletta',ry=0.,sopra=False,lato=0):
    m,n=mat('sca_'+testo,c=c,r=.35,coat=.2); et,_=mat('eti7',c=(.90,.89,.84),r=.6); ne,_=mat('nero12',c=(.02,.02,.02),r=.5); a=scatola(nome,(0,0,0),(w*K,d*K,h*K),m,.03); b=scatola(nome,(0,-(d/2+.05)*K,0),(w*K*.8,.008,h*K*.5),et,.0); t=testo12(testo,min(h*.30,w*1.15/max(3,len(testo)))*K,ne,Matrix.Translation((0,-(d/2+.12)*K,0))@Matrix.Rotation(math.pi/2,4,'X'),nome); L=[a,b,t]
    if sopra: L+=[scatola(nome,(0,0,(h/2+.04)*K),(w*K*.86,d*K*.46,.008),et,.0),testo12(testo,min(d*.24,w*1.18/max(3,len(testo)))*K,ne,Matrix.Translation((0,0,(h/2+.10)*K)),nome)]
    if lato: L+=[scatola(nome,((w/2+.05)*K*lato,0,0),(.008,d*K*.8,h*K*.5),et,.0),testo12(testo,min(h*.28,d*1.1/max(3,len(testo)))*K,ne,Matrix.Translation(((w/2+.12)*K*lato,0,0))@Matrix.Rotation(math.pi/2*lato,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'),nome)]
    g=gruppo_t(L,None); [o.__setitem__('nome',nome) for o in L]; g.matrix_world=Matrix.Translation(v3(x,y+h/2,z))@Matrix.Rotation(math.radians(ry),4,'Z'); return L
def ordinata(y=0.):
    O=[]; q=lambda *a,**k: O.extend(in_borsa(*a,**k))
    for t,x,h in (('giratubi',-21,28.5),('pappagallo',-14.5,24.5),('chiave_rullino',-8,26.5),('chiave_fissa',-1.5,26.),('forbice_tubi',5.5,25.),('tagliatubi',12.5,24.)): q(t,x,y+h,-8.6,ry=90)
    q('chiave_lavabo',19.5,y+3,-8.6,ry=0,tip='giu')
    for t,x in (('cacciavite_taglio',-21),('cacciavite_croce',-17.5),('cacciavite',-13.5),('cutter',-9.5),('pinza_becchi',-5),('matita',-1.5),('pennarello',1.),('spatola',5.5),('pennello',11.5)): q(t,x,y+(9 if t in('matita','pennarello') else 6.),0,ry=0 if t!='pinza_becchi' else 0,tip='giu')
    q('torcia',17.,y+2.,0,tip='giu'); q('calibro',21.5,y+22,0,ry=0,tip='libero',rz=-90)
    O+=scatoletta(-20,y+12.3,8.2,9.5,9,7.4,'O-RING',(.55,.08,.03),sopra=True); O+=scatoletta(-9.6,y+12.3,8.2,9.5,9,7.4,'GUARNIZIONI',(.06,.22,.50),sopra=True); O+=scatoletta(.8,y+12.3,8.2,9.5,9,7.4,'TEFLON',(.75,.42,.03),sopra=True); O+=scatoletta(11.2,y+12.3,8.2,9.5,9,7.4,'CANAPA',(.10,.34,.12),sopra=True); O+=scatoletta(20.8,y+12.3,8.2,7.6,9,7.4,'PASTA',(.30,.30,.32),sopra=True); return O
def rinfusa(y=0.,seme=5):
    rg=np.random.default_rng(seme); O=[]; q=lambda *a,**k: O.extend(in_borsa(*a,**k)); H=y+9.
    for i,(t,x,z,ry,rz,rx,h) in enumerate((('giratubi',14,-5,24,-38,20,9.),('seghetto',10,2,-14,26,-8,12.),('pappagallo',4,-1,-20,-16,12,12.),('chiave_rullino',-6,-6,-32,-24,60,12.),('cacciavite_taglio',-14,4,60,-64,0,8.),('cacciavite_croce',-3,-3,-40,-55,0,13.),('metro',-9,-4,96,8,20,16.),('forbice_tubi',5.5,0,186,-14,70,15.),('livella',0,-6,12,24,-30,19.),('cutter',6,-1,130,-72,0,16.),('spatola',-20,0,20,-40,30,11.),('teflon_rotolo',-9,8,40,60,40,15.),('torcia',-18,-6,0,-76,30,11.),('sbavatore',2,-3,0,40,-60,18.),('canapa_ciuffo',9,7,20,30,10,17.),('straccio',-16,5,30,10,18,17.),('carta_palla',20,-2,0,0,0,18.))): q(t,x,y+h,z,ry=ry,rx=rx,rz=rz,tip='libero')
    O+=tubetto_flex([(-22,y+20,6),(-14,y+27,2),(-4,y+24,8),(4,y+30,0),(14,y+22,6),(20,y+19,-4)]); pv,_=mat('pas_v7',c=(.05,.22,.09),r=.35,coat=.3); c_=cil('pasta7',[(.001,0),(2.6,0),(2.7,.1),(2.7,3.6),(2.4,3.6),(2.3,2.6),(.001,2.5)],pv,48); c_.matrix_world=Matrix.Translation(v3(12,y+20,8))@Matrix.Rotation(1.1,4,'X')@Matrix.Rotation(.5,4,'Y'); c_['nome']='pasta7'; O.append(c_); return O
# ---------- IL FURGONE visto da dietro, con le porte aperte: vano largo 168, alto 176, profondo 260 (cm). Il piano di carico è a y=0, la soglia a z=0, il fondo a z=-260
def furgone(cam=((26,118,300),(0,84,-60),33,10,(0,70,-60)),luce=1.):
    luce_stanza('apartment',150,.75,[('fuori',v3(-150,330,320),v3(0,60,0),(16,16),9000*luce,(1,.98,.95)),('dentro',v3(0,170,-110),v3(0,0,-110),(12,18),900*luce,(.98,.99,1)),('riempi',v3(200,200,300),v3(0,60,-60),(12,12),2600*luce,(.95,.97,1))])
    bi,_=mat('car_b',c=(.80,.81,.82),r=.18,coat=.8); la,_=mat('lam_i',c=(.58,.59,.60),r=.45); go,n=mat('gom_f',c=(.055,.056,.060),r=.75); g=n('ShaderNodeTexCoord'); v=n('ShaderNodeTexVoronoi',{'Vector':g.outputs['Object'],'Scale':8.0}); b=n('ShaderNodeBump',{'Height':v.outputs[0],'Strength':.4,'Distance':.03}); n.su('Normal',b.outputs[0]); ne,_=mat('par_f',c=(.03,.03,.033),r=.5); ro,_=mat('fan_f',c=(.60,.02,.015),r=.15,coat=.8); O=[]; S=lambda nome,x0,x1,y0,y1,z0,z1,m,sm_=.4: O.append(scat(nome,x0,x1,y0,y1,z0,z1,m,sm_))
    S('furgone',-86,86,-3,0,-262,0,go,.0); S('furgone',-88,-85,0,178,-262,0,la,.3); S('furgone',85,88,0,178,-262,0,la,.3); S('furgone',-88,88,178,181,-262,0,la,.3); S('furgone',-88,88,0,181,-265,-262,la,.3)
    for z in (-40,-100,-160,-220): S('furgone',-85,-83,0,178,z-3,z+3,la,.5); S('furgone',83,85,0,178,z-3,z+3,la,.5)
    S('furgone',-101,-88,-22,192,-20,4,bi,2.5); S('furgone',88,101,-22,192,-20,4,bi,2.5); S('furgone',-101,101,181,194,-20,4,bi,2.5); S('furgone',-103,103,-26,-4,-10,9,ne,2.5); [S('furgone',a,a+7,22,66,2,6,ro,1.0) for a in (-98.5,91.5)]
    for s_ in (-1,1):
        d=scatola('porta_f',(0,0,0),(8.2,.55,18.4),bi,.12); e=scatola('porta_f',(0,.32,0),(7.2,.05,17.0),la,.05); w=scatola('porta_f',(0,.36,4.2),(5.4,.03,6.0),mat('vet_f',c=(.05,.07,.08),r=.05,coat=.6)[0],.08); g_=gruppo_t([d,e,w],None); [q.__setitem__('nome','porta_f') for q in (d,e,w)]; g_.matrix_world=Matrix.Translation(v3(s_*100,86,4))@Matrix.Rotation(-s_*math.radians(68),4,'Z')@Matrix.Translation((s_*4.2,0,0)); O+=[d,e,w]
    te=scat('strada',-600,600,-62,-60,-200,900,mat('asf_f',c=(.10,.10,.105),r=.9)[0],.0); cam_cm(*cam); return O
def scaffale_f(lato,ripiani=(6,58,108),z0=-246,z1=-34,prof=36):
    la,_=mat('sca_f',c=(.20,.22,.25),r=.42,m=.5); O=[]; x0,x1=(-84,-84+prof) if lato<0 else (84-prof,84)
    for y in ripiani: O.append(scat('scaffale',x0,x1,y,y+1.6,z0,z1,la,.2)); O.append(scat('scaffale',(x1-1 if lato<0 else x0),(x1 if lato<0 else x0+1),y+1.6,y+5,z0,z1,la,.2))
    for z in (z0,(z0+z1)/2,z1-3): O.append(scat('scaffale',x1-3 if lato<0 else x0,x1 if lato<0 else x0+3,0,150,z,z+3,la,.2))
    return O
CASS=(('RACCORDI 16',(.10,.25,.55)),('RACCORDI 20',(.10,.25,.55)),('RAME',(.62,.22,.06)),('SCARICHI 40',(.30,.30,.32)),('SCARICHI 50',(.30,.30,.32)),('FLESSIBILI',(.55,.08,.03)),('VALVOLE',(.55,.08,.03)),('GUARNIZIONI',(.10,.34,.12)),('SIFONI',(.30,.30,.32)),('SILICONE',(.75,.42,.03)),('COLLARI',(.10,.34,.12)),('STRACCI',(.40,.36,.26)))
def cassetta_f(testo,c,nome='cassetta_f',w=40.,h=24.,d=30.,lato=0): O=scatoletta(0,0,0,w,h,d,testo,c,nome,lato=lato); return O,O[0].parent
def tubi_f(L,nome='tubi_f'):
    O=[]
    for i,(p,q,r,k) in enumerate(L): m={'b':mats_tubo()['bianco'],'r':m_rame(False),'g':mat('pp4',c=(.36,.37,.38),r=.45)[0],'a':mat('pvc_ar',c=(.60,.20,.04),r=.4)[0]}[k]; o=tubo([v3(*p),v3(*q)],r*K,18,m,nome); o['nome']=nome; O.append(o)
    return O
def carico_ordinato():
    O=scaffale_f(-1)+scaffale_f(1); k=0
    for lato in (-1,1):
        for y in (60,110):
            for j in range(3): t,c=CASS[k%12]; k+=1; L,g=cassetta_f(t,c,w=52,h=30 if y==60 else 26,d=31,lato=lato*(1 if j==0 else 0)*-1*-1); g.matrix_world=Matrix.Translation(v3(lato*66,y+15,-66-j*62))@Matrix.Rotation(math.radians(-lato*90)*-1*-1,4,'Z'); O+=L
    for x,z,w,h,d,t,c in ((-66,-52,30,24,40,'PRESSATRICE',(.10,.105,.11)),(-66,-100,30,30,44,'TRAPANO',(.05,.20,.24)),(66,-54,30,30,42,'POMPA PROVA',(.50,.045,.02)),(66,-104,30,24,44,'CEMENTO',(.32,.31,.29))): L,g=cassetta_f(t,c,w=w,h=h,d=d); g.matrix_world=Matrix.Translation(v3(x,8+h/2,z)); O+=L
    O+=tubi_f([((-30+i*7,162-(i%2)*4,-250),(-30+i*7,162-(i%2)*4,-14),r,c) for i,(r,c) in enumerate(((2,'g'),(2.5,'g'),(1.0,'b'),(1.0,'b'),(.9,'r'),(1.1,'r'),(2,'g'),(5.5,'a')))]); la,_=mat('sca_f',c=(.20,.22,.25),r=.42,m=.5); ci,_=mat('cin_f',c=(.80,.45,.02),r=.7); O+=[scat('scaffale',-40,34,152,154,z,z+3,la,.2) for z in (-236,-130,-24)]+[scat('cinghie',-38,32,166.5,167.1,z,z+4,ci,.1) for z in (-128,-22)]; return O
def carico_disordinato(seme=3):
    rg=np.random.default_rng(seme); O=scaffale_f(-1)+scaffale_f(1)
    for k,(x,y,z,a,b,c) in enumerate(((-52,16,-60,24,8,14),(8,14,-46,-38,0,0),(44,18,-74,70,16,-22),(-14,40,-96,12,20,16),(26,42,-120,-50,-12,24),(-48,46,-130,96,10,-14),(2,64,-150,30,26,8),(52,52,-150,-14,8,10),(-66,74,-200,80,0,0),(66,124,-180,-84,0,12),(-20,14,-24,-70,90,0),(60,12,-28,-100,0,0))): t,co=CASS[k]; L,g=cassetta_f(t,co,w=44,h=26,d=30); g.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(a),4,'Z')@Matrix.Rotation(math.radians(b),4,'X')@Matrix.Rotation(math.radians(c),4,'Y'); O+=L
    O+=tubi_f([((-70,60,-230),(38,10,10),2,'g'),((-20,96,-250),(-58,8,26),1,'b'),((60,110,-240),(-6,30,20),2.5,'g'),((10,120,-250),(70,28,-10),.9,'r'),((-40,130,-250),(22,22,34),1,'b'),((40,90,-250),(-70,60,-20),5.5,'a')]); O+=tubetto_flex([(-30,30,-20),(-10,44,-10),(14,28,-6),(30,36,-30),(44,24,-14)]); return O
