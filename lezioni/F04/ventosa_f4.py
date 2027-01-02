# LA VENTOSA NEL WATER con le mani nuove e un corpo solo (mani/mh/gesti_f4.py, corpo_f4.py), vista dagli occhi di chi lavora, tutta di seguito. 24 fotogrammi al secondo.
# CHE=V SOLI=0,40,90 NOME=… CAMPI=30 RIS=1280x720 VERO=1 CONSEGNATA=1 python3 giri.py E13 esegui /home/claude/corso/lezioni/F04/ventosa_f4.py
exec(compile(open('/home/claude/corso/lezioni/E13/mh13.py').read(),'mh13.py','exec'),_U4)
_VF='''
import glob as _gl, gesti_f4 as GF, gesti_a4 as GA, prese_a4 as PA4; from scipy.interpolate import interp1d as _i1
CHEF=os.environ.get('CHE','V'); POSEF=f'/home/claude/corso/mani/mh/posef4_{CHEF}.npz'; CAMF=eval(os.environ.get('CAMF') or '((-5.5,128,67),(-3.4,37,45.5),31.,9,(0,45,46))')
s5_,fr_=GF.s5,GF.fr_
def _lezF04():
    g=globals(); d={a:b for a,b in g.items()}; d['R']=r=type('R_',(dict,),{'__missing__':lambda s_,k_: g['R'][k_]})(); d['ripresa']=lambda f: (r.__setitem__(f.__name__,f),f)[1]; exec(compile(open('/home/claude/corso/lezioni/F04/riprese.py').read(),'F04','exec'),d); return d
class TrattiF:                                             # le maniche calcolate a tratti
    def __init__(s,lato): s.f=sorted(_gl.glob(f'/home/claude/corso/lezioni/F04/manicaf{CHEF}_{lato}_*.npz')); s.k=[int(x[-8:-4]) for x in s.f]; s.c={}; s.N=[int(np.load(f)['nf']) for f in s.f]
    def _v(s,j,k):
        if j not in s.c: Z=np.load(s.f[j]); [s.c.pop(q) for q in list(s.c)[:-1]]; s.c[j]=(np.cumsum(Z['I'].astype(np.int64),axis=0)%65536).astype(np.uint16),{q:Z[q] for q in ('mi','ma','F','rip','n','nt')}
        I,Z=s.c[j]; return I[min(len(I)-1,max(0,k-s.k[j]))]/65535.*(Z['ma']-Z['mi'])+Z['mi'],Z
    def dai(s,k,W):
        L=[j for j,a in enumerate(s.k) if a<=k]
        if not L: return None
        j=L[-1]; V,Z=s._v(j,k); a=s.k[j]; b=s.k[j-1]+s.N[j-1] if j else a
        if b>a: e=min(1.,max(0.,(k-a-10)/max(1.,b-a-11))); e=e*e*(3-2*e); V=V*e+s._v(j-1,k)[0]*(1-e)
        return V+np.asarray(W),Z['F'],Z['rip'],int(Z['n']),int(Z['nt'])
class PeloWC:                                              # l'acqua del water: il bordo lo dà la ceramica vera a ogni altezza; sopra corrono le onde
    NA,RG=144,np.r_[0,np.linspace(.04,1.,26)]
    def __init__(s,S,Z,m,liv):
        from mathutils.bvhtree import BVHTree
        bpy.context.view_layer.update(); V=[];F=[]
        for o in [S.dentro]: M=np.array(o.matrix_world); b=len(V); V+=[tuple(p) for p in np.array([v.co[:] for v in o.data.vertices])@M[:3,:3].T+M[:3,3]]; F+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
        T=BVHTree.FromPolygons(V,F); s.LV=np.arange(21.,38.01,.5); C=S.c.C; a=np.arange(s.NA)*2*math.pi/s.NA; s.D=np.c_[np.cos(a),np.sin(a)]; s.B=np.zeros((len(s.LV),s.NA)); s.CE=np.zeros((len(s.LV),2))
        for i,l in enumerate(s.LV):
            j=np.where(C[:,1]>l)[0]; cz=float(C[j[-1] if len(j) else 0,0]); k=int(np.argmin(np.abs(C[:int(len(C)*.45),1]-l))); cz=float(C[k,0]); s.CE[i]=(0,cz)
            for q,d in enumerate(s.D): h=T.ray_cast(v3(0,l,cz),Vector((d[0],-d[1],0)),30)[0]; s.B[i,q]=(h-v3(0,l,cz)).length*10+.05 if h else 30.
        bad=s.B>29; s.B[bad]=np.nan
        for i in range(len(s.LV)): x=s.B[i]; n=np.isnan(x); x[n]=np.interp(np.where(n)[0],np.where(~n)[0],x[~n],period=s.NA) if (~n).any() else 3.
        s.n=(len(s.RG)-1)*s.NA+1; r=len(s.RG)-1; F=[(0,1+(i+1)%s.NA,1+i) for i in range(s.NA)]+[(1+j*s.NA+i,1+j*s.NA+(i+1)%s.NA,1+(j+1)*s.NA+(i+1)%s.NA,1+(j+1)*s.NA+i) for j in range(r-1) for i in range(s.NA)]; s.o=oggetto('acqua_f4',[(0,0,0)]*s.n,F,m); s.o['nome']='acqua'; [setattr(p,'use_smooth',True) for p in s.o.data.polygons]
        s.dx=.40; s.X=np.arange(-20,20.01,s.dx); s.Zg=np.arange(10,62.01,s.dx); s.gx,s.gz=np.meshgrid(s.X,s.Zg,indexing='ij'); s.h=np.zeros(s.gx.shape); s.v=s.h*0; s.liv=liv
    def bordo(s,l):
        i=min(len(s.LV)-1.001,max(0,(l-s.LV[0])/.5)); j=int(i); f=i-j; return s.B[j]*(1-f)+s.B[j+1]*f,s.CE[j]*(1-f)+s.CE[j+1]*f
    def passo(s,dt,FO,liv):                                # FO: (x,z,raggio,spinta cm/s)
        s.liv=liv; b,c=s.bordo(liv); dx,dz=s.gx-c[0],s.gz-c[1]; an=(np.degrees(np.arctan2(dz,dx))/360*s.NA)%s.NA; i=an.astype(int)%s.NA; f=an-an.astype(int); R_=b[i]*(1-f)+b[(i+1)%s.NA]*f; M=np.hypot(dx,dz)<R_; s.M=M; c2=32.**2; n=10; d=dt/n
        for x,z,r,q in FO: s.v+=q*np.exp(-((s.gx-x)**2+(s.gz-z)**2)/(r*r))*M
        for _ in range(n):
            L=np.zeros_like(s.h)
            for ax in (0,1):
                for sg in (1,-1): q=np.roll(s.h,sg,ax); mm=np.roll(M,sg,ax); L+=np.where(mm,q-s.h,0)
            s.v=(s.v+c2*L/(s.dx*s.dx)*d)*(1-2.1*d); s.h=(s.h+s.v*d)*M
        s.h-=(s.h[M].mean() if M.any() else 0)*M; s.h=np.clip(s.h,-2.2,2.2)
    def punti(s,X,Z_):                                     # altezza dell'onda
        from scipy.ndimage import map_coordinates; return map_coordinates(s.h,[(X-s.X[0])/s.dx,(Z_-s.Zg[0])/s.dx],order=1,mode='nearest')
    def posa(s,gorgo=0.,giro=0.,ce=(0.,33.4)):
        b,c=s.bordo(s.liv); P=np.concatenate([[c]]+[c+s.D*(b*r)[:,None] for r in s.RG[1:]]); rr=np.r_[0,np.repeat(s.RG[1:],s.NA)]; y=s.punti(P[:,0],P[:,1])*np.clip((1-rr)*12,.35,1)
        if gorgo>0: d=P-np.array(ce); r=np.hypot(d[:,0],d[:,1]); th=np.arctan2(d[:,1],d[:,0]); y+=-gorgo*(3.2*np.exp(-(r/1.5)**2)+1.2*np.exp(-(r/4.5)**2))+gorgo*.22*np.sin(2*th+giro-r*.9)*np.exp(-(r/7.)**2)*np.clip(r/2,0,1)
        Y=s.liv+y; s.o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,1],Y]*K).astype(np.float32).ravel()); s.o.data.update()
class VentosaPiena:                                        # la ventosa intera: la gomma si schiaccia, il manico scende
    def __init__(s,D):
        import sys as _s; _s.path.insert(0,'/home/claude/corso/blender_prova'); s.E=D['VWC_E']+D['VWC_I']; s.N=96; V,F=tornio(s.E,s.N,True); g=gomma(); g.name='gomma_f4'; n=N(g); [n.t.links.remove(l) for l in list(n.b.inputs['Base Color'].links)]; n.su('Base Color',(.30,.055,.030,1)); n.su('Subsurface Weight',0); n.su('Roughness',.40); s.o=oggetto('coppa_f4',V,F,g); s.o['nome']='ventosa_wc'; s.V=np.array(V); s.th=None
        V,F=tornio([(.001,.70),(.11,.70),(.112,.9),(.112,4.62),(.108,4.72),(.085,4.79),(.045,4.82),(.001,4.825)],48); s.h=oggetto('manico_f4',V,F,legno('manico_f4','#b98a55')); s.h['nome']='ventosa_wc'; s.Kb=np.array([[1.,0,0],[0,0,-1],[0,1,0]])
    def posa(s,t):
        Ka,b,dz,g=GF.asta(t); via=t<GF.T1['ent']-.03 or t>GF.T1['fuori']+.03; s.o.hide_render=s.h.hide_render=via
        V=s.V; z=V[:,2]; t_=np.clip(z/.66,0,1); bo=np.where((z>0)&(z<.66),np.sin(t_*math.pi),0)*max(0,g)*.16-np.where((z>0)&(z<.66),np.sin(t_*math.pi),0)*max(0,-g)*.06; zz=np.where(z<.66,np.where(z>0,z*(1-.42*g*t_**.6),z),z-.66*.42*g); s.o.data.vertices.foreach_set('co',np.c_[V[:,0]*(1+bo),V[:,1]*(1+bo),zz].astype(np.float32).ravel()); s.o.data.update()
        A=s.Kb@Ka@s.Kb.T; M=np.eye(4); M[:3,:3]=A; M[:3,3]=s.Kb@b*.1; s.o.matrix_world=Matrix(M.tolist()); M2=M.copy(); M2[:3,3]=M[:3,3]+A@np.array([0,0,dz*.1]); s.h.matrix_world=Matrix(M2.tolist()); return Ka,b,dz,g
CV_=((-5.5,128.,67.),(-3.4,37.,45.5),31.,(0,45,46)); CAM_A=[(0.,((0.,134.,90.),(0.,8.,79.),27.,(0,20,90))),(4.0,((0.,134.,90.),(0.,8.,79.),27.,(0,20,90))),(6.3,((-9.,131.,80.),(-11.,30.,54.),27.,(-5,38,52))),(22.3,((-9.,131.,80.),(-11.,30.,54.),27.,(-5,38,52))),(24.2,CV_)]
def occhi_f4(t,L):                                         # la telecamera: gli occhi si spostano piano da un posto all'altro, con l'orizzonte dritto
    i=max([j for j,(a,_) in enumerate(L) if a<=t] or [0]); A=L[i][1]; B=L[min(i+1,len(L)-1)][1]; a=L[i][0]; b=L[min(i+1,len(L)-1)][0]; u=GF.s5((t-a)/max(b-a,1e-6)) if b>a else 0.
    P,M,F=[np.array(A[j],float)*(1-u)+np.array(B[j],float)*u for j in (0,1,3)]; le=A[2]*(1-u)+B[2]*u; c=bpy.context.scene.camera; P,M,F=v3(*P),v3(*M),v3(*F); z=(P-M).normalized(); x=Vector((0,1,0)).cross(z).normalized(); y=z.cross(x); c.parent=None; [c.constraints.remove(q) for q in list(c.constraints)]; R3=Matrix((x,y,z)).transposed().to_4x4(); R3.translation=P; c.matrix_world=R3; c.data.lens=le; c.data.dof.focus_object=None; c.data.dof.focus_distance=max(.1,(P-F).dot(z))
class TeloF:                                               # l'asciugamano (mani/mh/telo_a4.py)
    def __init__(s):
        Z_=np.load('/home/claude/corso/mani/mh/telo_a4.npz'); s.F=Z_['F']; s.k0=int(Z_['k0']); n,m=int(Z_['nx']),int(Z_['nz']); F=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(n-1) for j in range(m-1)]
        a=tela('#c9c6ba',30); b=tela('#2f7f86',30); [N(q).su('Roughness',.92) for q in (a,b)]; o=s.o=oggetto('telo_f4',np.zeros((n*m,3)),F,a); o.data.materials.append(b); o['nome']='asciugamano'; uv=o.data.uv_layers.new(name='UV')
        for p in o.data.polygons:
            p.use_smooth=True; j=p.index%(m-1); p.material_index=1 if (4<=j<7 or 8<=j<9 or m-8<=j<m-5 or m-10<=j<m-9) else 0
        for l in o.data.loops: i=l.vertex_index; uv.data[l.index].uv=(i//m/(n-1)*1.4,i%m/(m-1))
        q=o.modifiers.new('l','SMOOTH'); q.factor=.5; q.iterations=3; h=o.modifiers.new('s','SOLIDIFY'); h.thickness=.055; h.offset=0; u=o.modifiers.new('u','SUBSURF'); u.levels=u.render_levels=2; t=bpy.data.textures.new('spugna_f4','CLOUDS'); t.noise_scale=.045; t.noise_depth=3; d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=.030; d.mid_level=.5; d.texture_coords='GLOBAL'
        rg=np.random.default_rng(3); xs=np.linspace(0,70,n); zs=np.linspace(0,50,m); X,Y=np.meshgrid(xs,zs,indexing='ij'); s.r=sum(rg.uniform(.10,.30)*np.sin(X*rg.uniform(.05,.28)+Y*rg.uniform(-.28,.28)+rg.uniform(0,6)) for _ in range(7)).ravel()
    def posa(s,k):
        j=k-s.k0; s.o.hide_render=j<0
        if j<0: return
        P=s.F[min(j,len(s.F)-1)].astype(float); w=np.clip((3.-P[:,1])/2.,0,1); P[:,1]+=w*np.maximum(0,s.r+.25); s.o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
class SecchioF:                                            # il secchio, con il manico che si alza e cade
    def __init__(s,col='#2f6fb0'):
        s.o=secchio(col); s.L=[s.o]
        for c in list(s.o.children_recursive): bpy.data.objects.remove(c,do_unlink=True)
        f=mat('ferro_sf4',c=(.62,.63,.64),m=1.,r=.28)[0]; g=mat('plast_sf4',c=(.035,.036,.04),r=.45)[0]; R_=1.385; h=GA.BAIL*.1+.12; th=np.linspace(0,math.pi,70); C=[(R_*math.cos(a)*(1. if abs(math.cos(a))>.45 else 1.),0.,h*min(1.,math.sin(a)*1.0)**.80) for a in th]; C=[(-1.385,0,0)]+[(x,0,z) for x,_,z in C[::-1]][1:-1]+[(1.385,0,0)]
        s.m=tubo(C,.026,14,f,'manico_sf4'); I=[p for p in C if abs(p[0])<.56]; s.g=tubo(I,.112,24,g,'impugnatura_sf4'); [o.__setitem__('nome','secchio') for o in (s.m,s.g)]; s.zt=h
    def posa(s,p,gradi):                                   # p = centro del fondo (cm); gradi: 0 manico in piedi, 90 caduto verso il muro
        T=Matrix.Translation(v3(*p)); s.o.matrix_world=T; M=T@Matrix.Translation((0,0,2.48))@Matrix.Rotation(math.radians(-gradi),4,'X'); s.m.matrix_world=M; s.g.matrix_world=M
class BroccaF:
    def __init__(s):
        m,_=mat('brocca_f4',c=(.90,.93,.95),r=.20,tr=.22,sss=.2); H=GA.HBR*.1; r=lambda z: GA.RBR(z*10)*.1; V,F=tornio([(.001,0),(r(0)-.05,0),(r(0),.04),(r(H),H),(r(H)+.045,H+.02),(r(H)+.02,H+.045),(r(H)-.03,H+.01),(r(.1)-.03,.07),(.001,.05)],80); V=np.array(V); k=(V[:,2]>H-.42)&(V[:,0]<-.25); V[k,0]-=.17*((V[k,2]-(H-.42))/.45)*np.clip((-V[k,0]-.25)/.3,0,1)*np.exp(-(V[k,1]/.20)**2); s.o=oggetto('brocca_f4',V,F,m); x=GA.MAN[0]*.1; s.h=tubo(curva([(r(1.63)-.04,0,1.63),(x-.20,0,1.66),(x-.01,0,1.55),(x,0,1.38),(x,0,1.0),(x,0,.62),(x-.01,0,.44),(x-.20,0,.34),(r(.35)-.04,0,.35)]),.088,20,m,'manico_bf4'); [o.__setitem__('nome','brocca') for o in (s.o,s.h)]
        g=np.linspace(-6.6,6.6,20); G_=np.array([(a,y,b) for a in g for b in g for y in np.linspace(.6,GA.HBR-.1,34)]); s.G=G_[s.dentro(G_)]; s.VT=math.pi*5.52**2*(GA.HBR-.5)
    def dentro(s,Q): return (np.hypot(Q[:,0],Q[:,2])<GA.RBR(np.clip(Q[:,1],0,GA.HBR))-.30)&(Q[:,1]>.55)&(Q[:,1]<GA.HBR-.02)
    def acqua(s,m,n=96): s.n=n; F=[(0,1+(i+1)%n,1+i) for i in range(n)]+[(1+j*n+i,1+j*n+(i+1)%n,1+(j+1)*n+(i+1)%n,1+(j+1)*n+i) for j in range(3) for i in range(n)]; s.w=oggetto('acqua_bf4',[(0,0,0)]*(1+4*n),F,m); s.w['nome']='acqua'; return s
    def posa(s,t):
        R_,p=GA.M_brocca(t); M=np.eye(4); M[:3,:3]=R_; M[:3,3]=p; W=np.array(W0)@M@np.linalg.inv(np.array(W0)); M4=Matrix(W.tolist()) if False else None; Kb=np.array([[1.,0,0],[0,0,-1],[0,1,0]]); B=np.eye(4); B[:3,:3]=Kb@R_@Kb.T; B[:3,3]=Kb@p*.1; [setattr(o,'matrix_world',Matrix(B.tolist())) for o in (s.o,s.h)]; via=t<GA.TA['b_ent']-.05 or t>GA.TA['fuori']+.05; s.o.hide_render=s.h.hide_render=via; return R_,p
    def posa_acqua(s,t,litri):                             # il piano dell'acqua dentro la brocca inclinata
        R_,p=GA.M_brocca(t); y=np.sort((s.G@R_.T+p)[:,1]); q=litri*1000./s.VT; s.w.hide_render=q<.02
        if q<.02: return
        le=float(y[min(len(y)-1,int(q*len(y)))]); lip=(p+R_@np.array([-GA.RBR(GA.HBR),GA.HBR,0]))[1]; le=min(le,lip-.05); W=s.G@R_.T+p; J=np.abs(W[:,1]-le)<.8
        if J.sum()<3: s.w.hide_render=True; return
        c=W[J].mean(0); c[1]=le; f=lambda P: s.dentro((P-p)@R_)
        if not f(c[None])[0]: c=W[J][int(np.argmin(np.abs(W[J][:,1]-le)))].copy(); c[1]=le
        th=np.arange(s.n)*2*math.pi/s.n; D=np.c_[np.cos(th),0*th,np.sin(th)]; a,b=np.zeros(s.n),np.full(s.n,30.)
        for _ in range(20): m_=(a+b)/2; ok=f(c+D*m_[:,None]); a=np.where(ok,m_,a); b=np.where(ok,b,m_)
        P=np.concatenate([[c]]+[c+D*(a*r)[:,None] for r in (.3,.6,.85,1.)]); s.w.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); s.w.data.update()
def ventosa_f4():
    D=_lezF04(); Z,S=D['bagno_f04']('intero',CAMF); m=D['grigia']('acqua_f4',float(os.environ.get('SPF','.46'))); w=PeloWC(S,Z,m,GF.LIVP); os.environ.get('MISURE') and np.savez('/home/claude/corso/mani/mh/wc_bordo.npz',LV=w.LV,B=w.B,CE=w.CE); V=VentosaPiena(globals()); CA=D['CARTE']; CS=[x for x in CA]; G=D['carte_su'](GF.LIVP); S0=[o.scale.copy() for o in G]
    A_=CHEF=='A'; TL=TeloF(); SE=SecchioF(); ma_=D['grigia']('acqua_sf4',.40); WS=AcquaQ('f04_brog',ma_) if False else AcquaQ('f04_broq',ma_); BR=BroccaF().acqua(D['grigia']('acqua_bf4',.42)) if A_ else None; KB=int((GA.TA['b0']+3.25)*24); NB=int(GA.TA['fine']*24)+2-KB
    PO=np.load(POSEF); NT=len(PO['t']); H=[ManoPezzo('right'),ManoPezzo('left')]; ST=[TrattiF('right'),TrattiF('left')]; T=GA.TA if A_ else GF.T1; st=dict(k=-1); rg=np.random.default_rng(5)
    C0_='/home/claude/corso/mani/mh/carta_a4.npz'; PC0=np.array([[x*.80,40.5+(z-42)*.66] for x,z,r,k in CA]) if A_ else np.load(C0_)['P']; PC=PC0.copy(); PV=PC*0; RC=np.array([r for x,z,r,k in CA])*.5; LI={}
    vb,_q=mat('bolla_f4',c=(.9,.92,.9),r=.04); nb=N(vb); nb.su('Transmission Weight',1.); nb.su('IOR',1.12); BO=[]
    for j in range(16):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1.); o=bpy.context.object; o.name=f'bolla_f4_{j}'; o['nome']='bolla'; o.data.materials.append(vb); [setattr(p,'use_smooth',True) for p in o.data.polygons]; BO.append((o,GF.T1['acq']+.15+j*.055+rg.uniform(0,.05),rg.uniform(-1,1),rg.uniform(.16,.42)))
    def livello(t):
        if A_: return GA.livello(t)
        e=fr_(t,T['rotto'],T['rotto']+.5); e=min(1,max(0,e)); l=GF.LIVP-.9*e*e; u=max(0.,t-T['via0']-.35); tot=GF.LIVP-.9-GF.LIVG; x=min(1.,u/3.0); return l-tot*(x*x*(3-2*x)*.45+.55*(1-(1-x)**1.6))
    def gorgo(t):
        if A_: return 0.
        u=t-T['via0']-.35; return s5_(u/.7)*(1-s5_((u-2.2)/.75))
    def conto(k):                                          # un fotogramma d'acqua e di carta
        t=k/24.; t1=t-1/24; l=livello(t); FO=[]; Ka,b,dz,g=GF.asta(0. if A_ else t); K1,b1,d1,g1=GF.asta(0. if A_ else t1); ax=Ka@np.array([0,1.,0]); q=b+ax*(l-b[1])/max(.3,ax[1]); dg=(g-g1)*24; vy=(b[1]-b1[1])*24; f=15.*t
        if A_:                                             # la brocca che entra, si riempie ed esce; le gocce
            Rb_,p=GA.M_brocca(t); R1,p1=GA.M_brocca(t1); bo_=p+Rb_@np.array([0,13.,0]); b1_=p1+R1@np.array([0,13.,0]); v_=(bo_-b1_)*24; fo_=(p+Rb_@np.array([-6.,2.,0]))[1]; q=np.array([bo_[0],l,bo_[2]])
            if min(fo_,(p+Rb_@np.array([-6.5,18.,0]))[1])<l+.3 and abs(bo_[0])<16: FO+= [(bo_[0],bo_[2],5.,-.10*v_[1]),(bo_[0]+3*math.cos(f*1.3),bo_[2]+3*math.sin(f*1.7),1.8,.10*np.hypot(*v_[:2])*math.cos(f*1.9))]
            elif abs(p[0])<14 and p[1]<l+14 and k%5==0 and t>T['b0']: FO.append((p[0]+rg.uniform(-4,4),p[2]+rg.uniform(-3,3),.7,-8.))
        elif T['acq']-.25<t<T['via1']+.6 and b[1]<l+1.5:
            if abs(dg)>.15: FO.append((q[0],q[2]-1.5,4.2,2.3*dg)); FO.append((q[0]+2*math.cos(f),q[2]+2*math.sin(f*1.3),1.6,.9*dg*math.cos(f*2.1)))
            if abs(vy)>1.5: FO.append((q[0],q[2],4.0,-.22*vy)); FO.append((q[0]+1.5*math.cos(f*1.7),q[2]+1.5*math.sin(f),1.4,.12*vy*math.cos(f*1.9)))
        for o,t0,a_,r_ in ([] if A_ else BO):
            if abs(t-(t0+.34))<.5/24: FO.append((q[0]+a_*4.,q[2]-2.2+a_*a_*3,.9,-5.))
        if not A_ and t>T['via1']+.7 and t<T['fer']+.8 and k%9==0: FO.append((b[0]+rg.uniform(-1.5,1.5),b[2]+rg.uniform(-1.5,1.5),.7,-7.))      # le gocce che cadono dalla gomma
        w.passo(1/24,FO,l); go=gorgo(t); ce=np.array([0.,33.4]); bo,c=w.bordo(l)
        for i in range(len(PC)):                           # la carta: galleggia, si sposta coi colpi, poi gira e va giù
            a=np.array([0.,0.]); d=PC[i]-np.array([q[0],q[2]]); r=np.hypot(*d)
            rr_=(7.4 if min(fo_,(p+Rb_@np.array([-6.5,18.,0]))[1])<l+.3 else 0.) if A_ else (2.6 if b[1]<l else 0.)
            if rr_ and r<RC[i]+rr_ and go<.1: a+=d/max(r,.1)*(RC[i]+rr_-r)*60
            e=.3; gx=(w.punti(PC[i][:1]+e,PC[i][1:])-w.punti(PC[i][:1]-e,PC[i][1:]))[0]/(2*e); gz=(w.punti(PC[i][:1],PC[i][1:]+e)-w.punti(PC[i][:1],PC[i][1:]-e))[0]/(2*e); a-=np.array([gx,gz])*170
            d2=PC[i]-ce; r2=max(.5,np.hypot(*d2))
            if go>0: PV[i]+=(np.array([-d2[1],d2[0]])/r2*(22./(r2*.25+1))-d2/r2*13.-PV[i])*min(1,go*.22)
            an=(math.degrees(math.atan2(PC[i][1]-c[1],PC[i][0]-c[0]))/360*w.NA)%w.NA; R_=bo[int(an)]-RC[i]*.8; rc=np.hypot(*(PC[i]-c))
            if rc>R_ and R_>0: a-=(PC[i]-c)/rc*(rc-R_)*80; PC[i]=c+(PC[i]-c)/rc*min(rc,R_+.6)
            PV[i]=(PV[i]+a/24)*(.90 if go<.05 else .985); PC[i]+=PV[i]/24
        LI[k]=(l,go,PC.copy(),w.h.copy())
    def mano(h,k):
        if k>=NT or PO['fuori'][h][k]: H[h].togli(); return
        t=k/24.; q=dict(R=PO['R'][h][k],W=PO['W'][h][k],p=_ang13(PO['v'][h][k],PO['po'][h][k]),E=PO['E'][h][k],Sp=PO['Sp'][h][k]); s_=np.array([1. if h==0 else -1.,1,1])
        if not A_: Ka,b,dz,_=GF.asta(t); ax=Ka@np.array([0,1.,0]); f=PG.cilindro(1.12,7.,GF.LF,tuple(ax*s_),tuple((b+ax*dz)*s_))
        elif h==0 and t>T['b_ent']-.1: R_,p=GA.M_brocca(t); mn=PG.unione(PG.cilindro(.88,3.4,16.4,(0,1,0),(GA.MAN[0],0,0)),PA4.BROCCA); f=lambda P,R_=R_,p=p,mn=mn: mn((np.asarray(P)-p)@R_)
        elif h==1 and t>T['s_ent']-.1 and t<T['s_via']+.1: p=GA.secchio_p(t)*s_; f=PG.cilindro(1.12,-5.6,5.6,(1.,0,0),tuple(p+np.array([0,24.8+SE.zt*10*math.cos(math.radians(GA.bail(t))),-SE.zt*10*math.sin(math.radians(GA.bail(t)))])))
        else: f=None
        m_=False if os.environ.get('SENZA_MANICA') else ST[h].dai(k,q['W']); H[h].metti(q,f,m_)
        if os.environ.get('MISURE'): print('MANO',k,('destra','sinistra')[h],H[h].mis if f else '',flush=True)
    YC=[CA[i][3]*3. for i in range(len(CA))]; giu=[None]*len(CA)
    def anim(k):
        k=int(round(k)); t=k/24.
        if k<st['k']: st['k']=-1; w.h[:]=0; w.v[:]=0; PV[:]=0; PC[:]=PC0
        while st['k']<k: st['k']+=1; conto(st['k'])
        l,go,P_,h_=LI[k]; w.h=h_.copy(); w.liv=l; w.posa(go,t*13.)
        occhi_f4(t,CAM_A if A_ else [(0.,CV_)]) if not os.environ.get('CAMF') else None; TL.posa(k if A_ else 9999)
        if A_:
            V.o.hide_render=V.h.hide_render=True; Ka,b,dz,g=GF.asta(0.); SE.posa(GA.secchio_p(t) if t>T['s_ent']-.05 else (0,-300,0),GA.bail(t)); BR.posa(t); n_,ve_=GA.versa(t); ce_=GA.ss(fr_(t,T['b0']+n_*T['ciclo']+1.55,T['b0']+n_*T['ciclo']+1.75)); BR.posa_acqua(t,.82*ce_*(1-.97*ve_) if t>T['b_ent'] and t<T['fuori'] else 0.); WS.posa(k-KB)
            if k<KB: WS.o.hide_render=True
            if os.environ.get('MISURE'):
                Pj=np.array([tuple(BR.o.matrix_world@v.co) for v in BR.o.data.vertices])*10; Pj=np.c_[Pj[:,0],Pj[:,2],-Pj[:,1]]; q_=Pj[(Pj[:,1]<39.)&(Pj[:,1]>21.5)&(np.abs(Pj[:,0])<20)]; mi_=9.
                for l_ in np.arange(22.,39.,1.): r_=q_[np.abs(q_[:,1]-l_)<.5]; b_,c_=w.bordo(l_); mi_=min([mi_]+[float(b_[int((math.degrees(math.atan2(z_-c_[1],x_-c_[0]))/360*w.NA)%w.NA)]-math.hypot(x_-c_[0],z_-c_[1])) for x_,_,z_ in r_])
                print('BROCCA',k,'dal bordo del water (cm)',round(mi_,2),flush=True)
        else: Ka,b,dz,g=V.posa(t); SE.posa(GA.SEC,100.); WS.posa(NB-1)
       
        for i,(o,(x,z,r,q)) in enumerate(zip(G,CA)):
            d=P_[i]-np.array([0,33.4]); r2=np.hypot(*d); sotto=max(0.,(2.6-r2)/2.6)*go*6+(0. if A_ else 3.5*s5_((t-T['via0']-1.9-i*.12)/.5)); y=l+w.punti(P_[i][:1],P_[i][1:])[0]-r*.5*.42*.5-sotto*1.6-go*1.2*math.exp(-(r2/4.5)**2); o.location=v3(P_[i][0],y,P_[i][1]); o.scale=S0[i]*.5; o.rotation_euler=(.12*math.sin(q)+go*.5,.12*math.cos(q)+go*.3,q*3+(0. if A_ else (t-T['via0'])*2.2*(t>T['via0'])*go)); o.hide_render=bool(not A_ and t>T['via0']+3.1+.05*i)
        for o,t0,a_,r_ in BO:
            u=(t-t0)/.34; o.hide_render=A_ or not(0<=u<1.3); ax=Ka@np.array([0,1.,0]); q=b+ax*(l-b[1])/max(.3,ax[1]); xx,zz=q[0]+a_*4.,q[2]-2.2+a_*a_*3; yy=l-4.5*(1-min(1,u))+(.28*r_*10*.3 if u>1 else 0); o.location=v3(xx+.3*math.sin(u*8+a_*9),yy,zz+.3*math.cos(u*7)); sc=r_*.1*(1 if u<1 else 1.25); o.scale=(sc,sc,sc*(.85 if u<1 else .6))
        if A_ and os.environ.get('SALVA_CARTA') and k>=int(T['fine']*24)-2: np.savez(C0_,P=PC); print('carta salvata',PC.round(1).tolist(),flush=True)
        bpy.context.view_layer.update(); mano(0,k); mano(1,k)
    return dict(n=int(T['fine']*24),anim=anim,camp=8)
R['ventosa_f4']=ventosa_f4
'''
exec(compile(_VF,'ventosa_f4_dentro','exec'),_U4); R['ventosa_f4']=_U4['R']['ventosa_f4']; avvolgi_vero(R,'F04')
_s=open('/home/claude/corso/lezioni/E13/gira13.py').read(); _s=_s[_s.index('import time'):].replace("prendi('e13_mh')","prendi('ventosa_f4')").replace("'SIFONE fotogramma'","'WATER fotogramma'"); exec(compile(_s,'gira_w','exec'))
