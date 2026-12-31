

PX_F,PX_C,PZ=-4.,9.,-5.
_rum=IM._rum
def rum2(X,Y,sc,seme=0,ott=4):
    from scipy.ndimage import map_coordinates; R=np.zeros(np.shape(X)); a=1.; t=0
    for k in range(ott): G=np.random.default_rng(seme*31+k).uniform(0,1,(64,64)); u=(np.asarray(X)/sc*2**k+7.3*k)%64; v=(np.asarray(Y)/sc*2**k+3.1*k)%64; R=R+a*map_coordinates(G,[v,u],order=3,mode='grid-wrap'); t+=a; a*=.5
    return np.clip(R/t,0,1)
def mappa(nome,A):
    h,w=A.shape; i=bpy.data.images.new(nome,w,h,alpha=False,float_buffer=True); i.colorspace_settings.name='Non-Color'; p=np.ones((h,w,4),np.float32); p[...,:3]=np.asarray(A,np.float32)[...,None]; i.pixels.foreach_set(p.ravel()); i.update(); return i
def legno_c(nome='legno_c',c0=(.20,.11,.055),c1=(.42,.26,.145),asse=0,r=.42,coat=.15):
    m=bpy.data.materials.get(nome)
    if m: return m
    m,n=mat(nome,c=c1,r=r,coat=coat); tc=n('ShaderNodeTexCoord'); mp=n('ShaderNodeMapping',{'Vector':tc.outputs['Object']}); k=[2.4,2.4,2.4]; k[asse]=.28; mp.inputs['Scale'].default_value=k; w=n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':3.2,'Detail':8.0,'Roughness':.60,'Distortion':.8}); c=n('ShaderNodeValToRGB',{0:w.outputs[0]}); e=c.color_ramp.elements; e[0].position=.32; e[0].color=(*c0,1); e[1].position=.66; e[1].color=(*c1,1); n.su('Base Color',c.outputs[0]); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.12,'Distance':.02}); n.su('Normal',b.outputs[0]); return m
class Campo:
    def __init__(s,x0,x1,y0,y1,passo,m,nome='muro'):
        s.x=np.linspace(x0,x1,int(round((x1-x0)/passo))+1); s.y=np.linspace(y0,y1,int(round((y1-y0)/passo))+1); s.X,s.Y=np.meshgrid(s.x,s.y); nx,ny=len(s.x),len(s.y); I=np.arange(nx*ny).reshape(ny,nx); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); me=bpy.data.meshes.new(nome); me.vertices.add(nx*ny); me.loops.add(len(F)*4); me.loops.foreach_set('vertex_index',F.ravel().astype('i4')); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype='i4')); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update(calc_edges=True); me.materials.append(m); s.col=me.color_attributes.new('strato','FLOAT_COLOR','POINT'); s.o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(s.o); s.o['nome']=nome; s.metti(np.zeros_like(s.X))
    def metti(s,H,C=None):
        s.H=H; s.o.data.vertices.foreach_set('co',(np.stack([s.X,-H,s.Y],-1)*K).astype(np.float32).ravel())
        if C is not None: s.col.data.foreach_set('color',np.concatenate([C,np.ones(C.shape[:2]+(1,))],-1).astype(np.float32).ravel())
        s.o.data.update()
def mat_strati(nome='strati',r=.95,sc=9.,forza=.5):
    m=bpy.data.materials.get(nome)
    if m: return m
    m,n=mat(nome,c=(.5,.5,.5),r=r); a=n('ShaderNodeAttribute',attribute_name='strato'); g=n('ShaderNodeNewGeometry'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':sc,'Detail':6.0,'Roughness':.62}); q=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.70,'To Max':1.20}); mx=n('ShaderNodeVectorMath',{0:a.outputs['Color'],1:q.outputs[0]},operation='MULTIPLY'); n.su('Base Color',mx.outputs[0]); t2=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':sc*3.2,'Detail':5.0}); b=n('ShaderNodeBump',{'Height':t2.outputs[0],'Strength':forza,'Distance':.03}); n.su('Normal',b.outputs[0]); return m
COL_INT,COL_COL,COL_LAT,COL_MAL=np.array((.52,.49,.44)),np.array((.60,.58,.55)),np.array((.50,.185,.085)),np.array((.42,.40,.37))
# ---------- la macchia: quando arriva l'acqua in ogni posto (0 = subito, 1 = alla fine) ----------
def arrivo_macchia(X,Y,cx=-3.5,alto=70.,larg=24.,seme=4):
    n1=rum2(X,Y,17,seme,5)-.5; n2=rum2(X,Y,5.,seme+9,4)-.5; n3=rum2(X,Y,34,seme+3,3)-.5; d=np.clip((alto-Y)/alto,0,1); w=larg*(.36+.80*d**.62)*(1+.5*n3); lato=np.abs(X-cx-5*n3)/w; su=np.hypot(X-cx,(Y-alto)*.95)/(larg*.46); A1=.20*d+.80*lato**1.25; A1=np.where(Y>alto,9.,A1); A2=.06+.80*su**1.2; k=.10; h=np.clip(.5+.5*(A2-A1)/k,0,1); A=A2*(1-h)+np.minimum(A1,4)*h-k*h*(1-h); return np.clip(A+.42*n1+.16*n2,0,1.6)/1.6
class Umido:
    def __init__(s,**k):
        s.v=[]; x=np.linspace(-80,80,640); y=np.linspace(0,160,640); X,Y=np.meshgrid(x,y); s.A=arrivo_macchia(X,Y,**k); rg=np.random.default_rng(3); P=rg.uniform(-.014,.014,(8,8)); ix=np.clip(((X+80)//20).astype(int),0,7); iy=np.clip((Y//20).astype(int),0,7); s.im=mappa('um_p',s.A+P[iy,ix]); s.ig=mappa('um_g',np.clip(s.A-.045+.05*(rum2(X,Y,6,8)-.5),0,1))
    def presa(s,n,im,vec=None,largo=.075):
        if vec is None: g=n('ShaderNodeNewGeometry'); se=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); a=n('ShaderNodeMapRange',{'Value':se.outputs[0],'From Min':-80*K,'From Max':80*K}); b=n('ShaderNodeMapRange',{'Value':se.outputs[2],'From Min':0.,'From Max':160*K}); vec=n('ShaderNodeCombineXYZ',{0:a.outputs[0],1:b.outputs[0]}).outputs[0]
        t=n('ShaderNodeTexImage',{'Vector':vec},image=im,extension='EXTEND',interpolation='Cubic'); v=n('ShaderNodeValue'); s.v.append(v); v.outputs[0].default_value=0; q=n('ShaderNodeMath',{0:v.outputs[0],1:t.outputs[0]},operation='SUBTRACT'); return n('ShaderNodeMapRange',{'Value':q.outputs[0],'From Min':0.,'From Max':largo},interpolation_type='SMOOTHSTEP').outputs[0],q.outputs[0]
    def metti(s,t): [setattr(v.outputs[0],'default_value',.76*t) for v in s.v]
def bagna(n,um,base,scuro,bordo,ruv,ruv2,im,vec=None,largo=.075):
    w,q=um.presa(n,im,vec,largo); a=n('ShaderNodeMix',{0:w},data_type='RGBA'); n.t.links.new(base,a.inputs[6]) if hasattr(base,'node') else setattr(a.inputs[6],'default_value',(*base,1)); a.inputs[7].default_value=(*scuro,1); o=n('ShaderNodeMapRange',{'Value':q,'From Min':-.012,'From Max':.012,'To Min':0.,'To Max':1.}); o2=n('ShaderNodeMapRange',{'Value':q,'From Min':.012,'From Max':.05,'To Min':1.,'To Max':0.}); k=n('ShaderNodeMath',{0:o.outputs[0],1:o2.outputs[0]},operation='MULTIPLY'); k2=n('ShaderNodeMath',{0:k.outputs[0],1:.55},operation='MULTIPLY'); b=n('ShaderNodeMix',{0:k2.outputs[0]},data_type='RGBA'); n.t.links.new(a.outputs[2],b.inputs[6]); b.inputs[7].default_value=(*bordo,1); n.su('Base Color',b.outputs[2]); r=n('ShaderNodeMapRange',{'Value':w,'To Min':ruv,'To Max':ruv2}); n.su('Roughness',r.outputs[0]); return w
AZZ=(.37,.545,.575)
def smalto(um=None,c=AZZ,nome='smalto'):
    m,n=mat(nome,c=c,r=.10,coat=.35,spec=.5); n.su('Coat Roughness',.05); oi=n('ShaderNodeObjectInfo'); q=n('ShaderNodeMapRange',{'Value':oi.outputs['Random'],'To Min':.95,'To Max':1.04}); tc=n('ShaderNodeTexCoord'); t0=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':14.0,'Detail':3.0}); q0=n('ShaderNodeMapRange',{'Value':t0.outputs[0],'From Min':.3,'From Max':.7,'To Min':.97,'To Max':1.03}); mm=n('ShaderNodeMath',{0:q.outputs[0],1:q0.outputs[0]},operation='MULTIPLY'); cc=n('ShaderNodeVectorMath',{0:c,1:mm.outputs[0]},operation='MULTIPLY')
    n.su('Base Color',cc.outputs[0]); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':1.6,'Detail':2.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.10,'Distance':.05}); n.su('Normal',b.outputs[0])
    if um: uv=n('ShaderNodeUVMap'); bagna(n,um,cc.outputs[0],tuple(np.array(c)*(.44,.42,.40)),tuple(np.array(c)*(.92,.80,.62)),.10,.09,um.im,uv.outputs[0],.15)
    return m
def m_stucco(um=None,c=(.60,.575,.52)):
    m,n=mat('stucco_p',c=c,r=.92); g=n('ShaderNodeNewGeometry'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':22.0,'Detail':5.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.4,'Distance':.02}); n.su('Normal',b.outputs[0]); um and bagna(n,um,c,(.17,.15,.12),(.30,.24,.15),.92,.35,um.ig); return m
def m_intonaco(um=None,c=(.70,.68,.63),nome='intonaco_p'):
    m,n=mat(nome,c=c,r=.95); g=n('ShaderNodeNewGeometry'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':11.0,'Detail':6.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.18,'Distance':.03}); n.su('Normal',b.outputs[0]); um and bagna(n,um,c,(.40,.36,.29),(.52,.40,.22),.95,.6,um.ig); return m
def scatola_uv(nome,x0,x1,y0,y1,z0,z1,m,sm=.05):
    o=scatola(nome,v3((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)*K,(z1-z0)*K,(y1-y0)*K),m,sm*K); me=o.data; bpy.context.view_layer.update(); uv=me.uv_layers.get('UVMap') or me.uv_layers.new(name='UVMap'); M=o.matrix_world; V=[M@v.co for v in me.vertices]; uv.data.foreach_set('uv',np.array([((V[l.vertex_index].x/K+80)/160,(V[l.vertex_index].z/K)/160) for l in me.loops],np.float32).ravel()); return o
CENTRO={(-1,3):1,(0,3):2,(-1,2):3,(0,2):4}
class Parete:
    def __init__(s,cam=None,aperta=0,umido=None,mobile=True,calda=True,righe=7,luce=1.,attacchi=True,c=AZZ,stanza=True):
        s.um=um=Umido() if umido is not None else None; s.sm=smalto(um,c); s.st=m_stucco(um); s.T={}
        for i in range(-5,5):
            for j in range(righe):
                k=CENTRO.get((i,j)); 
                if k and aperta: continue
                o=scatola_uv(f'piastrella.{k}' if k else 'piastrelle',i*20+.15,i*20+19.85,j*20+.15,j*20+19.85,-.8,0,s.sm); o['nome']=f'piastrella.{k}' if k else 'piastrelle'; s.T[i,j]=o
        s.fondo(aperta); y1=righe*20
        if aperta<1: q=scatola('stucco',v3(0,y1/2,-.62),(20,.08,y1*K),s.st); q['nome']='fughe'
        else:
            for a,b,c_,d in ((-100,-20.05,0,y1),(20.05,100,0,y1),(-20.05,20.05,0,40),(-20.05,20.05,80,y1)): q=scatola('stucco',v3((a+b)/2,(c_+d)/2,-.62),((b-a)*K,.08,(d-c_)*K),s.st); q['nome']='fughe'
        q=scatola('intonaco',v3(0,y1+40,-.7),(20,.14,8),m_intonaco(um)); q['nome']='muro'
        P=importa('C01',solo=('pavimento','rubinetto_m') if attacchi else ('pavimento',),nomi={'rubinetto_m':'attacchi'}); s.Z=P
        if mobile: s.mobile()
        if stanza: luce_stanza('apartment',330,.70,[('finestra',v3(-110,190,150),v3(0,58,0),(10,10),2300*luce,(1,.985,.96)),('riempi',v3(130,120,150),v3(0,58,0),(7,7),560*luce,(.97,.98,1)),('basso',v3(-10,40,170),v3(0,58,-4),(4,3),130*luce,(1,.98,.95))])
        for o in bpy.data.objects:
            if o.type=='LIGHT' and o.name.split('.')[0] in ('basso','riempi'): o.visible_glossy=False
        if cam: cam_cm(*cam)
        um and um.metti(umido)
    def mobile(s):
        b,_=mat('mob_b',c=(.74,.75,.74),r=.35,coat=.2); p=legno_c('mob_p'); ac,_=mat('mob_a',c=(.6,.6,.6),m=1.,r=.3); z,_=mat('mob_z',c=(.10,.10,.11),r=.6)
        for (x0,x1,y0,y1,z0,z1,mm,sm) in ((-118,-61,10,86,6,62,b,.1),(-117.6,-61.4,10.4,85.4,62,64,b,.25),(-121,-60,86,90,3,67,p,.3),(-117,-63,0,10,8,56,z,.05)): o=scatola('mobile',v3((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)*K,(z1-z0)*K,(y1-y0)*K),mm,sm*K); o['nome']='mobile_c'
        o=tubo([v3(-67,72,64),v3(-67,72,67),v3(-67,56,67),v3(-67,56,64)],.05,12,ac,'man'); o['nome']='mobile_c'
    def fondo(s,aperta):
        s.C=C=Campo(-20.2,20.2,39.8,80.2,.22,mat_strati(),'muro'); X,Y=C.X,C.Y; s.b=b=np.minimum(np.minimum(X+20.2,20.2-X),np.minimum(Y-39.8,80.2-Y)); n1=rum2(X,Y,5,2,5)-.5; n2=rum2(X,Y,1.6,5,4)-.5; n3=rum2(X,Y,9,7,4); righe=np.sin(Y*2*math.pi/.95+.3*np.sin(X*.4))*.05
        s.H1=-1.02+righe*(n3>.42)+.10*n1+.05*n2; canale=(Y-40)/5.; u=canale-np.floor(canale); costa=np.clip(1-np.abs(u-.5)/.5*1.0,0,1); cos2=np.exp(-((u-.02)**2)/.0065)+np.exp(-((u-.98)**2)/.0065); rotta=.35+.65*rum2(X,np.floor(canale+.5)*50.,7,11,3); s.H2=-7.4+1.0*np.abs(u-.5)**2.2*4+1.9*np.clip(cos2,0,1)*rotta+.35*n1+.22*n2
        w=np.clip((b+2.4*n1-1.25)/.9,0,1); w2=np.clip((b+3.2*n1-2.3)/1.6,0,1); s.Hf=np.where(w<=0,s.H1,s.H1*(1-w)+w*(-2.9))*(1-w2)+w2*s.H2; mal=(rum2(X,Y,6,21,4)>.60)&(w2>.5); s.Hf=np.where(mal,np.maximum(s.Hf,-6.6+.5*n1+.4*n2),s.Hf)
        for px in (PX_F,PX_C): d=np.abs(X-px); s.Hf=np.where((d<2.6)&(w2>.4),np.minimum(s.Hf,-7.0+.3*n2),s.Hf)
        s.mal=mal; s.n=(n1,n2,n3); C.metti(s.Hf if aperta==2 else s.H1,s.colori(s.Hf if aperta==2 else s.H1)); C.o.hide_render=aperta==0
    def colori(s,H,fresca=None):
        n1,n2,n3=s.n; k=np.clip((-1.35-H+.3*n2)/.25,0,1)[...,None]; j=np.clip((-2.75-H+.5*n1)/.35,0,1)[...,None]; C=COL_COL*(1-k)+COL_INT*k; C=C*(1-j)+(COL_LAT*(.80+.45*n3[...,None]))*j; C=np.where(s.mal[...,None]&(j>.5),COL_MAL,C); return C*(1+.25*n2[...,None])
# ---------- tubi e raccordi (raggi in cm). L'origine è l'asse del tubo; si costruiscono dritti in alto da y0 a y1 ----------
def cil(nome,P,m,n=48,chiuso=False,liscio=True):
    V,F=tornio([(max(r,.001)*K,y*K) for r,y in P],n,chiuso); o=oggetto(nome,V,F,m,liscio); o['nome']=nome; return o
def posa_t(O,x,y=0.,z=PZ,rot=None):
    M=Matrix.Translation(v3(x,y,z)); M=M@rot if rot is not None else M
    for o in (O if isinstance(O,(list,tuple)) else [O]): o.matrix_world=M
    return O
def mats_tubo():
    D={}; D['bianco'],n=mat('multi_b',c=(.80,.81,.81),r=.33,coat=.15,sss=.1); D['alu'],_=mat('multi_a',c=(.62,.63,.64),m=1.,r=.35); D['nich'],_=mat('nichel',c=(.62,.58,.50),m=1.,r=.22); D['inox'],n=mat('inox_p',c=(.56,.57,.58),m=1.,r=.24); t=_rum(n,None,5.,.05,.02); D['nero'],_=mat('plast_n',c=(.03,.03,.032),r=.45); D['buio'],_=mat('buio_p',c=(.006,.006,.006),r=1.); D['gom'],_=mat('gomma_n2',c=(.02,.02,.02),r=.55); D['trasp'],_=mat('anello_t',c=(.86,.88,.90),r=.25,tr=.5,ior=1.45); return D
def multistrato(y0,y1,nome='tubo.sotto',r=1.0):
    D=mats_tubo(); a=cil(nome,[(r*.80,y0),(r-.02,y0),(r,y0+.02),(r,y1-.02),(r-.02,y1),(r*.80,y1)],D['bianco'],56,True); L=[a]
    for y,s in ((y0,-1),(y1,1)): V,F=tornio([(r*.885*K,(y+.004*s)*K),(r*.925*K,(y+.004*s)*K)],56); L.append(nm(oggetto('alu',V,F if s<0 else [tuple(reversed(f)) for f in F],D['alu']),nome))
    b=cil(nome,[(.001,y0+.4),(r*.80,y0+.4)],D['buio'],32); c=cil(nome,[(r*.80,y1-.4),(.001,y1-.4)],D['buio'],32); return L+[b,c]
def guaina(y0,y1,c=(.045,.16,.42),r=1.75,ri=1.04,nome='tubo.isolante'):
    m,n=mat('guaina_%d'%int(c[0]*999),c=c,r=.8,sss=.05); tc=n('ShaderNodeTexCoord'); v=n('ShaderNodeTexVoronoi',{'Vector':tc.outputs['Object'],'Scale':26.0}); b=n('ShaderNodeBump',{'Height':v.outputs[0],'Strength':.35,'Distance':.02}); n.su('Normal',b.outputs[0]); return cil(nome,[(ri,y0),(r-.1,y0),(r,y0+.1),(r,y1-.1),(r-.1,y1),(ri,y1)],m,56,True)
def manicotto_t(nome,L=8.8,r=1.0,pressato=(0,0),corpo='nich'):
    D=mats_tubo(); O=[]; h=L/2; O.append(cil(nome,[(r+.03,-.62),(r+.24,-.62),(r+.33,-.52),(r+.33,.52),(r+.24,.62),(r+.03,.62)],D[corpo],56,True))
    for s,pr in ((1,pressato[0]),(-1,pressato[1])):
        O.append(cil(nome,[(r+.02,s*.64),(r+.34,s*.64),(r+.34,s*1.06),(r+.02,s*1.06)][::s],D['nero'],56,True)); y0,y1=1.08,h; P=[(r+.03,y0),(r+.20,y0)]
        if pr: 
            for yc in (y0+.62,y0+1.95): P+=[(r+.20,yc-.34),(r+.09,yc-.24),(r+.09,yc+.24),(r+.20,yc+.34)]
        P+=[(r+.20,y1-.30),(r+.27,y1-.20),(r+.27,y1-.06),(r+.22,y1),(r+.03,y1)]; O.append(cil(nome,[(a,s*b) for a,b in P][::s],D['inox'],56,True))
        for k in range(3): a=2*math.pi*k/3+.5; q=scatola('spia',(0,0,0),(.05*1.6,.012,.028),D['trasp'],.003); q.parent=O[0]; q.matrix_local=Matrix.Translation((math.sin(a)*(r+.345)*K,-math.cos(a)*(r+.345)*K,s*.85*K))@Matrix.Rotation(a,4,'Z'); q['nome']=nome
    return O
def segno_t(y,r=1.0,m=None,nome='segni'):
    n_,_=mat('inch_p',c=(.012,.012,.02),r=.5); return cil(nome,[(r+.006,y-.06),(r+.010,y-.03),(r+.010,y+.03),(r+.006,y+.06)],m or n_,56)
# ---------- schegge che cadono ----------
class Schegge:
    def __init__(s,n,dove,t0,t1,r=(.15,.75),seme=2,fondo=1.0,colori=((.50,.19,.09),(.55,.52,.47)),nome='macerie',vz=(18,70),restano=True):
        rg=np.random.default_rng(seme); s.L=[]; MM=[mat(f'sch_{i}_{seme}',c=c,r=.95)[0] for i,c in enumerate(colori)]; ME=[]
        for k in range(8):
            bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1)
            for v in bm.verts: q=.62+.5*rg.random(); v.co*=q; v.co.z*=.62
            for mm in MM: me=bpy.data.meshes.new('sch'); bm.to_mesh(me); me.materials.append(mm); ME.append(me)
            bm.free()
        for i in range(n): t=rg.uniform(t0,t1); p=dove(t); me=ME[int(rg.integers(len(ME)))]; o=bpy.data.objects.new('scheggia',me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; u=rg.uniform(0,1)**2.2; q=(r[0]+(r[1]-r[0])*u)*K; o.scale=(q*rg.uniform(.8,1.5),q,q*rg.uniform(.6,1.)); s.L.append((o,t,(p[0]+rg.normal(0,.9),p[1]+rg.normal(0,.9),p[2]+rg.uniform(.2,.9)),(rg.normal(0,26),rg.uniform(-10,46),rg.uniform(*vz)),rg.uniform(-9,9,3)))
        s.fondo=fondo; s.oggetti=[o for o,*_ in s.L]; s.restano=restano
    def metti(s,f,fps=24.):
        for o,t,p,v,w in s.L:
            a=(f-t)/fps; o.hide_render=bool(a<0)
            if a<0: continue
            T=(v[1]+math.sqrt(max(0,v[1]**2+1960*(p[1]-s.fondo))))/980; b=min(a,T); o.location=v3(p[0]+v[0]*b,p[1]+v[1]*b-490*b*b,p[2]+v[2]*b); o.rotation_euler=tuple(w*b)
            if a>T+.4 and not s.restano: o.hide_render=True
# ---------- cocci di piastrella, getto da un buco, martello separato dallo scalpello ----------
def asse_y(p,d,g=0.):
    R_=Vector((0,1,0)).rotation_difference(Vector(d).normalized()).to_matrix().to_4x4(); return Matrix.Translation(p)@R_@Matrix.Rotation(math.radians(g),4,'Y')
def cocci(x0,x1,y0,y1,z0,z1,m,p0=None,n=16,seme=1,nome='piastrella.1',retro=None):
    from scipy.spatial import Voronoi; rg=np.random.default_rng(seme); P=[]
    while len(P)<n:
        q=np.array([rg.uniform(x0,x1),rg.uniform(y0,y1)])
        if p0 is not None and rg.random()<.62: q=np.clip(np.array(p0)+rg.normal(0,(x1-x0)*.20,2),(x0+.3,y0+.3),(x1-.3,y1-.3))
        P.append(q)
    P=np.array(P); T=np.vstack([P]+[np.c_[2*a-P[:,0],P[:,1]] for a in (x0,x1)]+[np.c_[P[:,0],2*a-P[:,1]] for a in (y0,y1)]); vo=Voronoi(T); O=[]
    rt=retro or mat('retro_p',c=(.62,.40,.27),r=.9)[0]
    for i in range(n):
        R_=[k for k in vo.regions[vo.point_region[i]] if k>=0]; G=vo.vertices[R_]; c=G.mean(0); a=np.argsort(np.arctan2(G[:,1]-c[1],G[:,0]-c[0])); G=G[a]; k=len(G); q=lambda s,z: [((x-c[0])*s,(y-c[1])*s,z) for x,y in G]; L=q(.992,z0)+q(.992,z1-.05)+q(.985,z1); V=[(x*K,-z*K,y*K) for x,y,z in L]; F=[tuple(range(k))[::-1],tuple(range(2*k,3*k))]+[(b*k+j,b*k+(j+1)%k,(b+1)*k+(j+1)%k,(b+1)*k+j) for b in (0,1) for j in range(k)]; o=oggetto(nome,V,F,m,False); o.data.materials.append(rt); o.data.polygons.foreach_set('material_index',[1,0]+[1]*k+[0]*k); o['nome']=nome; o.location=v3(c[0],c[1],0); l=o.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',np.array([((V[w.vertex_index][0]/K+c[0]+80)/160,(V[w.vertex_index][2]/K+c[1])/160) for w in o.data.loops],np.float32).ravel()); O.append((o,c))
    return O
class Cade:
    def __init__(s,L,fondo=.8,fps=24.): s.L=L; s.fondo=fondo; s.fps=fps; s.B=[o.matrix_world.copy() for o,*_ in L]
    def metti(s,f):
        for (o,p,t,v,w),B in zip(s.L,s.B):
            a=max(0,(f-t)/s.fps); T=(v[1]+math.sqrt(max(0,v[1]**2+1960*max(0,p[1]-s.fondo))))/980; b=min(a,T); o.location=v3(p[0]+v[0]*b,p[1]+v[1]*b-490*b*b,p[2]+v[2]*b); o.rotation_euler=tuple(w*b)
class Zampillo:
    def __init__(s,p,v,r=.12,T=.16,n=70,nome='getto',gocce=26,m=None,apre=1.6,seme=2):
        s.p,s.v=np.array(p,float),np.array(v,float); s.r,s.T,s.n,s.apre=r,T,n,apre; k=12; s.k=k; F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]; m=m or acqua(sporca=.42,nome='getto_i',tinta=(.86,.88,.88)); s.o=oggetto('zamp',[(0,0,0)]*(n*k),F,m); s.o['nome']=nome; rg=np.random.default_rng(seme); s.G=[]
        for i in range(gocce): g=goccia_mesh(nome); g['nome']=nome; g.scale=(.02,)*3; s.G.append((g,rg.uniform(0,1),rg.normal(0,1,3),rg.uniform(.35,1.)))
        s.oggetti=[s.o]+[g for g,*_ in s.G]
    def dove(s,t): return s.p+s.v*t+np.array([0,-490*t*t,0])
    def posa(s,f,forza=1.,testa=1.):
        on=forza>.03 and testa>.02
        for o in s.oggetti: o.hide_render=not on
        if not on: return
        V=[]; v=s.v*max(.12,forza)
        for i in range(s.n):
            t=i/(s.n-1)*s.T*testa; q=s.p+v*t+np.array([0,-490*t*t,0]); d=v+np.array([0,-980*t,0]); d/=np.linalg.norm(d); a=np.cross(d,(0,1,0) if abs(d[1])<.9 else (1,0,0)); a/=np.linalg.norm(a); b=np.cross(a,d); u=i/(s.n-1); r=s.r*(.55+.45*min(1,forza*1.4))*(1+(s.apre-1)*u)*(1+.22*u**.5*math.sin(i*.9-f*2.3)+.12*u**.5*math.sin(i*2.1-f*3.1))*(1 if i<s.n-3 or testa>=1 else .5); w=.10*u*np.array([math.sin(i*.5-f*1.7),math.cos(i*.43-f*1.3)])
            for j in range(s.k): th=2*math.pi*j/s.k; c=q+a*(r*math.cos(th)+w[0])+b*(r*math.sin(th)+w[1]); V.append((c[0]*K,-c[2]*K,c[1]*K))
        s.o.data.vertices.foreach_set('co',np.array(V,np.float32).ravel()); s.o.data.update()
        for g,u,e,h in s.G: t=((u+f/24/s.T*.55)%1)*s.T*testa; q=s.p+v*t+np.array([0,-490*t*t,0])+e*(.15+9*t)*.55; g.location=v3(*q); g.scale=(.012*h*1.6,)*3
def mazza_sc():
    A_,c=attrezzo('mazzetta'); O=A_.oggetti('a.mazzetta'); H=[o for o in O if (o.material_slots[0].material.name.split('.')[0] in ('acciaio_scuro','legno'))]; E=bpy.data.objects.new('martello',None); bpy.context.scene.collection.objects.link(E); E.parent=c; E.matrix_parent_inverse=Matrix.Identity(4)
    for h in H: b=h.matrix_basis.copy(); h.parent=E; h.matrix_parent_inverse=Matrix.Identity(4); h.matrix_basis=b
    [o.__setitem__('nome','mazzetta' if o in H else 'scalpello') for o in O]; P_=Vector((-28,24.4,0))
    def alza(g,q=0.): E.matrix_basis=Matrix.Translation((-10*q,14*q,8*q))@Matrix.Translation(P_)@Matrix.Rotation(math.radians(g),4,'Z')@Matrix.Translation(-P_)
    alza(0); return A_,c,alza,O
def colpi(f,T,alto=26.,su=7):
    g=0.
    for t in T:
        if t-su<=f<=t: x=(f-(t-su))/su; g=max(g,alto*(math.sin(math.pi*.5*min(1,x/.62)) if x<.62 else 1-((x-.62)/.38)**2))
    return g

class Linea:
    def __init__(s,L,r=.012,m=None,nome='segno',passo=.6,z=None,n=6):
        P=[np.array(p,float) for p in L]; C=[P[0]]
        for a,b in zip(P,P[1:]): q=max(1,int(np.linalg.norm(b-a)/passo)); C+=[a+(b-a)*(i+1)/q for i in range(q)]
        s.C=np.array(C); s.n=n; s.r=r; N_=len(C); T=np.gradient(s.C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; A=np.cross(T,(0,0,1.)); A/=np.linalg.norm(A,axis=1)[:,None]+1e-9; B=np.cross(A,T); s.V=np.concatenate([s.C[:,None]+(r/K)*(math.cos(2*math.pi*j/n)*A[:,None]+math.sin(2*math.pi*j/n)*B[:,None]) for j in range(n)],1); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(N_-1) for j in range(n)]; s.o=oggetto('linea',[(0,0,0)]*(N_*n),F,m); s.o['nome']=nome; s.metti(1.)
    def dove(s,k): i=min(len(s.C)-1,max(0,k*(len(s.C)-1))); a=int(i); return s.C[a]+(s.C[min(len(s.C)-1,a+1)]-s.C[a])*(i-a)
    def metti(s,k):
        i=int(max(0,min(1,k))*(len(s.C)-1)); V=s.V.copy(); V[i+1:]=s.C[i]; V=V.reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=k<=0
