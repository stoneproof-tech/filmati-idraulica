



import math, os
import numpy as np, bpy
from scipy import sparse
GIALLI=('guanto_giallo','guanto_gom','guanto_g27','guanto_g4','guanto9','guanto_gomma')

def _loop(n,F):
    F=np.asarray(F,int); E={}
    for t,(a,b,c) in enumerate(F):
        for x,y,z in ((a,b,c),(b,c,a),(c,a,b)): E.setdefault((min(x,y),max(x,y)),[]).append(z)
    K=list(E); ix={k:n+i for i,k in enumerate(K)}; R,C,W=[],[],[]; vic=[set() for _ in range(n)]; bor=[[] for _ in range(n)]
    for (a,b),z in E.items():
        r=ix[(a,b)]; vic[a].add(b); vic[b].add(a)
        if len(z)==2: L=((a,.375),(b,.375),(z[0],.125),(z[1],.125))
        else:
            L=((a,.5),(b,.5))
            if len(z)==1: bor[a].append(b); bor[b].append(a)
        for c,w in L: R.append(r); C.append(c); W.append(w)
    for v in range(n):
        if len(bor[v])==2: L=[(v,.75),(bor[v][0],.125),(bor[v][1],.125)]
        elif bor[v] or not vic[v]: L=[(v,1.)]
        else: k=len(vic[v]); be=3/16 if k==3 else 3/(8*k); L=[(v,1-k*be)]+[(u,be) for u in vic[v]]
        for c,w in L: R.append(v); C.append(c); W.append(w)
    e=lambda x,y: ix[(min(x,y),max(x,y))]; G=[]
    for a,b,c in F: x,y,z=e(a,b),e(b,c),e(c,a); G+=[(a,x,z),(x,b,y),(z,y,c),(x,y,z)]
    return sparse.csr_matrix((W,(R,C)),shape=(n+len(K),n)),np.array(G,int)
def _orlo(F):
    E={}
    for a,b,c in F:
        for x,y in ((a,b),(b,c),(c,a)): E[(x,y)]=1
    nx={x:y for x,y in E if (y,x) not in E}; giri=[]
    while nx:
        x0=next(iter(nx)); L=[x0]; x=nx.pop(x0)
        while x!=x0 and x in nx: L.append(x); x=nx.pop(x)
        giri.append(L)
    return max(giri,key=len)
def _rumore(P,seme=0):
    P=np.asarray(P,float); I=np.floor(P).astype(np.int64); f=P-I; u=f*f*f*(f*(f*6-15)+10); o=np.zeros(len(P))
    def h(i,j,k): z=(i*374761393+j*668265263+k*2147483647+seme*974711)&0xffffffff; z=((z^(z>>13))*1274126177)&0xffffffff; return ((z^(z>>16))&0xffff)/32767.5-1.
    for a in (0,1):
        for b in (0,1):
            for c in (0,1): o+=(u[:,0] if a else 1-u[:,0])*(u[:,1] if b else 1-u[:,1])*(u[:,2] if c else 1-u[:,2])*h(I[:,0]+a,I[:,1]+b,I[:,2]+c)
    return o
def _onde(P,seme=0,ott=3): return sum(.5**k*_rumore(P*2**k,seme+k*17) for k in range(ott))
def _cresta(x): return 1-np.abs(np.sin(np.pi*x))**.75*2
def _nor(V,F): a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); N=np.zeros_like(V); [np.add.at(N,F[:,i],a) for i in range(3)]; return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
_sm=lambda x: (lambda t: t*t*(3-2*t))(np.clip(x,0.,1.))
_CASSA={}
def _base(H):
    k=(H.dx,len(H.S.V),len(H.S.F))
    if k in _CASSA: return _CASSA[k]
    S=H.S; n=len(S.V); L=sparse.identity(n,format='csr'); F=S.F
    for _ in range(int(os.environ.get('GOMMA_LIV','2'))): A,F=_loop(L.shape[0],F); L=A@L
    F=F[:,::-1] if H.seg<0 else F; V=L@(S.V*100); N=_nor(V,F); O=np.array(_orlo(F)); nm=S.nomi; w=np.zeros((n,len(nm))); [np.add.at(w,(np.arange(n),S.J[:,q]),S.W[:,q]) for q in range(S.J.shape[1])]; w=L@w; J={a:m[:3,3]*100 for a,m in zip(nm,S.posa({}))}
    ix=lambda a: nm.index(a); LU5=('metacarpal','phalanx-proximal','phalanx-intermediate','phalanx-distal','tip'); dita=[(f+'-finger',LU5) for f in ('index','middle','ring','pinky')]+[('thumb',('metacarpal','phalanx-proximal','phalanx-distal','tip'))]
    PI=[]; punta=np.zeros(len(V)); verso=np.zeros_like(V); dito=np.zeros(len(V)); lungo=np.zeros(len(V))
    for f,P in dita:
        P=[q for q in P if f'{f}-{q}' in nm]; fal=[ix(f'{f}-{q}') for q in P if q!='metacarpal']; dw=w[:,fal].sum(1); dito=np.maximum(dito,dw)
        for a,b,c in zip(P,P[1:],P[2:]):
            A,B,C=J[f'{f}-{a}'],J[f'{f}-{b}'],J[f'{f}-{c}']; d=(C-B)/np.linalg.norm(C-B); t=(V-B)@d; wa,wb=w[:,ix(f'{f}-{a}')],w[:,ix(f'{f}-{b}')]+(w[:,ix(f'{f}-{c}')] if c!='tip' or f'{f}-{c}' in nm else 0); r=np.linalg.norm((V-B)-np.outer(t,d),axis=1); z=np.exp(-(t/.85)**2)*np.clip((1.75-r)/.45,0,1)*np.clip(3*np.minimum(1,dw+(.6 if b=='phalanx-proximal' else 0)),0,1); PI.append((ix(f'{f}-{a}'),ix(f'{f}-{b}'),ix(f'{f}-{c}'),z,t,b))
        T,D_=J[f'{f}-tip'],J[f'{f}-{P[-2]}']; d=(T-D_)/np.linalg.norm(T-D_); q=np.clip(((V-T)@d+1.1)/1.1,0,1.2)*(w[:,fal[-2:]].sum(1)>.5)*(np.linalg.norm(V-T,axis=1)<1.9); punta=np.maximum(punta,q); verso[q>0]=d
    palmo=np.clip((N@H.P+.12)/.35,0,1)*np.clip((5.2-V[:,1])/1.2,0,1); base=np.clip((V[:,1]-1.0)/4.5,0,1)
    g=V.copy(); g+=.45*np.c_[_onde(V*.55,3),_onde(V*.55,5),_onde(V*.55,7)]
    lar=.105*_onde(V*.42,11,2)+.050*_onde(V*1.05,13,2)
    tra=_cresta(g[:,1]/1.15+.25*_rumore(V*.6,21))*_sm((_rumore(V*.42,23)+.15)/.45)
    obl=_cresta((g[:,1]*.62+g[:,2]*.78)/1.30)*_sm((_rumore(V*.36,29)+.05)/.40)
    ferma=lar*(.40+.60*(1-dito))-.060*tra*(.40+.9*base)*(1-.50*dito)-.062*obl*(1-dito)
    b=dict(palmo_n=N@H.P,L=L,F=F,O=O,V=V,N=N,PI=PI,punta=punta,verso=verso,palmo=np.maximum(palmo,np.clip(punta*1.4,0,1)),ferma=ferma,dito=dito,n=len(V),J=J); _CASSA[k]=b; return b
class GuantoVero:
    QU=np.r_[np.arange(.10,14.21,.115)]
    def __init__(s,H,o=None):
        s.H=H; b=s.b=_base(H); me0=H.mo.data; n=len(H.S.V); m=len(H.orlo); s.n0,s.m0=n,m; s.nr=(len(me0.vertices)-n)//m

        nf=len(me0.polygons); mi=np.zeros(nf,np.int32); me0.polygons.foreach_get('material_index',mi); g=None
        for a in ('manica27','manica4','manica'):
            if a in me0.attributes and me0.attributes[a].domain=='POINT' and len(me0.materials)<2: v=np.zeros(len(me0.vertices),np.float32); me0.attributes[a].data.foreach_get('value',v); g=int((v[n:].reshape(s.nr,m).mean(1)<.5).sum()); break
        if g is None: r_=mi[nf-s.nr*m:].reshape(s.nr,m)[:,0] if nf>=s.nr*m else np.zeros(s.nr); g=int((np.cumprod(r_==r_[0])).sum())
        s.gr=max(3,min(s.nr-2,g)); s.k=H.k

        t=np.arange(nf); tieni=t>=nf-(s.nr-s.gr-1)*m; import bmesh; bm=bmesh.new(); bm.from_mesh(me0); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in t[~tieni]],context='FACES_ONLY'); bm.to_mesh(me0); bm.free(); me0.update()
        s.mc=len(b['O']); s.nq=None; s.o=o or bpy.data.objects.new('guanto_vero',bpy.data.meshes.new('guanto_vero'))
        if s.o.name not in bpy.context.scene.collection.all_objects: bpy.context.scene.collection.objects.link(s.o)
        s.o['nome']=H.mo.get('nome','mano'); s.o.hide_render=H.mo.hide_render; s.pronto=False
    def _rete(s,lung):
        b=s.b; s.Q=np.r_[np.arange(.10,min(lung,5.),.115),np.arange(max(5.,.10),lung+.001,.20)] if lung>5.3 else np.arange(.10,lung,.115); K=len(s.Q); mc=s.mc; s.lab=8; s.den=9; T=K+s.lab+s.den; n=b['n']; me=s.o.data; me.clear_geometry(); F=[tuple(int(x) for x in f) for f in b['F']]; O=b['O']; mi=[0]*len(F)
        giu=[int(x) for x in O]
        for r in range(T):
            su=[n+r*mc+i for i in range(mc)]
            for i in range(mc): j=(i+1)%mc; F.append((giu[j],giu[i],su[i],su[j])); mi.append(0 if r<K+s.lab-1 else 1)
            giu=su
        me.from_pydata([(0,0,0)]*(n+T*mc),[],F); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.clear(); me.materials.append(gomma_gialla(s.k)); me.materials.append(fodera(s.k)); me.polygons.foreach_set('material_index',np.array(mi,np.int32)); s.T=T; s.Kq=K
        V=b['V']; c=V[O].mean(0); d=V[O]-c; q=np.r_[s.Q,np.full(s.lab,lung+.2),lung-np.linspace(.3,3.2,s.den)]; rip=np.concatenate([V]+[c+d*1.2+np.array([0,x,0]) for x in q]); A=lambda nm,ti,v: me.attributes.new(nm,ti,'POINT').data.foreach_set('vector' if ti=='FLOAT_VECTOR' else 'value',np.asarray(v,np.float32).ravel())
        A('rip_gv','FLOAT_VECTOR',rip); A('palmo_gv','FLOAT',np.r_[b['palmo'],np.zeros(T*mc)]); A('solco_gv','FLOAT',np.zeros(n+T*mc)); s.lung=lung; s.dd=d; s.th=np.unwrap(np.arctan2(d@s.H.A,d@s.H.P)); s.pronto=True; me.update()
    def _via(s,c,ax,ve,Q):
        h=_sm((Q-.2)/3.4)[:,None]; D=ax*(1-h)+ve*h; D/=np.linalg.norm(D,axis=1)[:,None]; q=np.r_[0,Q]; st=np.diff(q)[:,None]; P=c+np.cumsum(D*st,0); return P,D
    def posa(s,*_):
        H,b=s.H,s.b; s.o.hide_render=bool(H.mo.hide_render); s.o.matrix_world=H.mo.matrix_world
        if s.o.hide_render: return
        me0=H.mo.data; W=np.empty(len(me0.vertices)*3,np.float32); me0.vertices.foreach_get('co',W); W=W.reshape(-1,3).astype(float); k=s.k; n,m=s.n0,s.m0
        if hasattr(s,'_io') and np.array_equal(s._io,W): return
        X=W/k; V=b['L']@X[:n]; F=b['F']; N=_nor(V,F); R=X[n:].reshape(s.nr,m,3); C=R.mean(1); c0=X[H.orlo].mean(0); q0=np.r_[np.linalg.norm(C[0]-c0),np.linalg.norm(np.diff(C,axis=0),axis=1)].cumsum(); lung=float(q0[s.gr-1])+1.1
        if not s.pronto: s._rete(lung)
        # ---------- la mano: più larga, con le pieghe
        M=getattr(H,'M',None); h=b['ferma'].copy(); es=np.zeros(len(V))
        if M is not None:
            for a,g,c,z,t,che in b['PI']:
                pa,pb,pc=(np.array(M[i])[:3,3] for i in (a,g,c)); u,v=pb-pa,pc-pb; an=math.degrees(math.acos(float(np.clip(u@v/(np.linalg.norm(u)*np.linalg.norm(v)+1e-9),-1,1)))); fl=min(1.,max(0.,(an-6.)/62.)); pal=np.clip(b['palmo_n']+.15,0,1)
                h-=z*pal*fl*.095*_cresta(t/.50+.5); h+=z*pal*fl*.05; h-=z*(1-pal)*.030*(1-fl)*_cresta(t/.46+.5)
        gros=.055+.045*(1-b['dito'])+.030*_sm(b['punta']); V=V+N*(gros+h)[:,None]
        if M is not None:
            D=_dirpunte(H,M,b); V=V+D*(.20*_sm((b['punta']-.25)/.75))[:,None]*1.
        solco=np.clip(-h/.07,0,1)
        # ---------- il polsino
        O=b['O']; c=V[O].mean(0); ax=_asse(H,X,b); e=V[O]-c; ax=ax if (C[0]-c)@ax>0 else -ax; g1=min(s.gr+1,s.nr-1); ve=C[g1]-C[g1-1]; ve/=np.linalg.norm(ve); P,D=s._via(c,ax,ve,s.Q); rg=np.linalg.norm(e-np.outer(e@ax,ax),axis=1); rm=rg.mean(); e0=e-np.outer(e@ax,ax); pie=ve-ax*(ve@ax); sp=np.linalg.norm(pie); Z=[]; Hs=[]
        th=s.th; nq=len(s.Q); L_=s.lung
        for i,q in enumerate(s.Q):
            v=D[i]; f=e0-np.outer(e0@v,v); f*=(rg/(np.linalg.norm(f,axis=1)+1e-9))[:,None]; to=_sm(q/2.2); ra=f/(np.linalg.norm(f,axis=1)[:,None]+1e-9); tondo=ra*(rg*(1-.75*to)+rm*.75*to)[:,None]; al=float(np.interp(q/L_,(0,.06,.16,.30,.55,.80,1.),(1.0,1.03,1.05,1.10,1.22,1.36,1.47))); dent=np.clip(ra@(pie/(sp+1e-9)),-1,1)*min(1.,sp*1.6)
            zz=np.c_[np.cos(th)*rm*al,np.full(len(th),q),np.sin(th)*rm*al]; w=q+.55*_onde(zz*.30,41,2)*2+.35*np.sin(th+q*.4); fo=_sm((_rumore(zz*np.array([.26,.42,.26]),43)+.42)/.5); am=(.21*math.exp(-((q-2.1)/2.1)**2)*(1+1.3*np.clip(dent,0,1))+.085*_sm(q/3.)*(1-.55*_sm((q-L_*.6)/(L_*.35))))*fo; cr=_cresta(w/(1.12+.030*q)); hh=-am*cr+.09*_onde(zz*.33,47,2)*_sm(q/3.)-.10*np.clip(-dent,0,1)*math.exp(-((q-2.)/1.8)**2)
            Z.append(P[i]+tondo*al+ra*hh[:,None]); Hs.append(np.clip(am*cr/.12,0,1))

        v=D[-1]; ce=P[-1]; u=Z[-1]-ce; ru=np.linalg.norm(u-np.outer(u@v,v),axis=1)[:,None]; ra=(u-np.outer(u@v,v))/ru; r_=.17
        for a in np.linspace(0,1,s.lab+1)[1:]: g=math.radians(-35+295*a); Z.append(ce+ra*(ru+r_*.35-r_+r_*(1-math.cos(g))*.0+r_*math.cos(g)+r_*.65)+v*(r_*.8+r_*math.sin(g))+0*ra); Hs.append(np.zeros(len(ra)))
        for x in np.linspace(.3,3.2,s.den): i=int(np.argmin(np.abs(s.Q-(s.lung-x)))); z_=Z[i]; ci=P[i]; w_=z_-ci; Z.append(ci+w_*(1-(.15+.02*x)/(np.linalg.norm(w_,axis=1)[:,None]+1e-9))); Hs.append(np.full(len(ra),.0))
        co=np.concatenate([V]+Z)*k; me=s.o.data; me.vertices.foreach_set('co',co.astype(np.float32).ravel()); me.attributes['solco_gv'].data.foreach_set('value',np.r_[solco,np.concatenate(Hs)].astype(np.float32)); me.update()
        # ---------- il braccio di prima segue la strada nuova
        P2,_d=s._via(c,ax,ve,np.arange(.1,max(q0[-1],1.)+.2,.1)); qq=np.arange(.1,max(q0[-1],1.)+.2,.1); W2=W.copy(); B=W2[n:].reshape(s.nr,m,3)
        for r in range(s.gr,s.nr):
            if r<=g1: p=np.array([np.interp(q0[r],qq,P2[:,i]) for i in range(3)]); sp_=p-C[r]
            if r==s.gr or q0[r]<L_-.3:
                qi=min(q0[r],L_-2.4) if r==s.gr else q0[r]; pi=np.array([np.interp(qi,qq,P2[:,i]) for i in range(3)]); w_=R[r]-C[r]; m_=.80*rm*float(np.interp(qi/L_,(0,.06,.16,.30,.55,.80,1.),(1.0,1.03,1.05,1.10,1.22,1.36,1.47))); B[r]=(pi+w_*np.minimum(1.,m_/(np.linalg.norm(w_,axis=1)[:,None]+1e-9)))*k
            else: B[r]+=sp_*k
        W2[n:]=B.reshape(-1,3); me0.vertices.foreach_set('co',W2.astype(np.float32).ravel()); me0.update(); s._io=W2.astype(np.float32).astype(float)
def _asse(H,X,b):
    M=getattr(H,'M',None); O=X[H.orlo]; c=O.mean(0); n_=np.linalg.svd(O-c)[2][2]; p=X[:len(H.S.V)].mean(0); return n_ if n_@(c-p)>0 else -n_
def _dirpunte(H,M,b):
    if 'mia' not in b:
        L=[('index-finger','phalanx-distal'),('middle-finger','phalanx-distal'),('ring-finger','phalanx-distal'),('pinky-finger','phalanx-distal'),('thumb','phalanx-distal')]; T=np.array([b['J'][f+'-tip'] for f,_ in L]); b['mia']=np.argmin(np.linalg.norm(b['V'][:,None]-T[None],axis=2),axis=1); b['nomi']=L
    nm=H.S.nomi; me0=H.mo.data; G=[]

    Vh=H.S.pelle(M)*100; W=np.empty(len(me0.vertices)*3,np.float32); me0.vertices.foreach_get('co',W); W=W.reshape(-1,3)[:len(Vh)].astype(float)/H.k; a,c=Vh-Vh.mean(0),W-W.mean(0); U,_,Vt=np.linalg.svd(a.T@c); R=(U@Vt).T; R=R if np.linalg.det(R)>0 else (U@np.diag([1,1,-1])@Vt).T
    for f,p in b['nomi']: d=np.array(M[nm.index(f+'-tip')])[:3,3]-np.array(M[nm.index(f'{f}-{p}')])[:3,3]; d=R@d; G.append(d/np.linalg.norm(d))
    return np.array(G)[b['mia']]*(b['punta']>0)[:,None]
def _nodi(nome):
    m=bpy.data.materials.new(nome); m.use_nodes=True; t=m.node_tree; [t.nodes.remove(x) for x in list(t.nodes)]
    def n(tipo,ins=None,**k):
        x=t.nodes.new('ShaderNode'+tipo); [setattr(x,a,b) for a,b in k.items()]
        for a,b in (ins or {}).items():
            if hasattr(b,'is_output'): t.links.new(b,x.inputs[a])
            else: x.inputs[a].default_value=b
        return x
    return m,t,n
def gomma_gialla(k=.1):
    m=bpy.data.materials.get('gomma_vera')
    if m: return m
    m,t,n=_nodi('gomma_vera'); at=lambda q: n('Attribute',attribute_name=q); g=at('rip_gv').outputs['Vector']; so=at('solco_gv').outputs['Fac']; pa=at('palmo_gv').outputs['Fac']; ma=lambda op,a,b=0.,c=0.: n('Math',{0:a,1:b,2:c},operation=op).outputs[0]; no=lambda sc,de=4.,r=.55,w=0.: n('TexNoise',{'Vector':g,'Scale':sc,'Detail':de,'Roughness':r,'W':w},noise_dimensions='4D').outputs[0]; ra=lambda v,a,b,A=0.,B=1.: n('MapRange',{'Value':v,'From Min':a,'From Max':b,'To Min':A,'To Max':B}).outputs[0]
    mx=lambda f,a,b: n('Mix',{0:f,6:a if hasattr(a,'is_output') else (*a,1),7:b if hasattr(b,'is_output') else (*b,1)},data_type='RGBA').outputs[2]; col=eval(os.environ.get('GOMMA_COL','(.80,.485,.045)')); sc=lambda q: tuple(c*q for c in col)
    c=mx(ra(no(.55,5.),.30,.70),sc(.86),(min(1,col[0]*1.05),col[1]*1.12,col[2]*1.5)); c=mx(ma('MULTIPLY',so,.55),c,(col[0]*.62,col[1]*.50,col[2]*.55)); c=mx(ma('MULTIPLY',ra(no(1.3,6.,.65,3.),.56,.74),.38),c,(.36,.235,.085)); c=mx(ma('MULTIPLY',ra(no(9.,3.,.5,8.),.66,.70),.35),c,(.20,.13,.06))

    s_=n('SeparateXYZ',{0:g}); y,z=s_.outputs[1],s_.outputs[2]; f1=ma('ABSOLUTE',ma('SINE',ma('MULTIPLY',ma('ADD',y,z),7.4))); f2=ma('ABSOLUTE',ma('SINE',ma('MULTIPLY',ma('SUBTRACT',y,z),7.4))); ro=ma('MULTIPLY',ra(ma('MINIMUM',f1,f2),.10,.42),pa)
    b0=n('Bump',{'Height':no(.9,5.,.6,5.),'Strength':.55,'Distance':.060*k*1.}); b1=n('Bump',{'Height':ro,'Strength':.75,'Distance':.020*k,'Normal':b0.outputs[0]}); b2=n('Bump',{'Height':no(34.,3.,.6,2.),'Strength':.22,'Distance':.006*k,'Normal':b1.outputs[0]})
    ru=ra(no(1.6,5.,.6,7.),.30,.72,.34,.56); ru=ma('ADD',ru,ma('MULTIPLY',so,.10)); p=n('BsdfPrincipled',{'Base Color':c,'Roughness':ru,'Normal':b2.outputs[0],'IOR':1.50,'Specular IOR Level':.46,'Subsurface Weight':.42,'Subsurface Scale':.42*k,'Coat Weight':.10,'Coat Roughness':.28}); p.inputs['Subsurface Radius'].default_value=(1.,.42,.09); t.links.new(p.outputs[0],n('OutputMaterial').inputs[0]); return m
def fodera(k=.1):
    m=bpy.data.materials.get('fodera_vera')
    if m: return m
    m,t,n=_nodi('fodera_vera'); p=n('BsdfPrincipled',{'Base Color':(.62,.50,.27,1),'Roughness':.95,'Sheen Weight':.3}); t.links.new(p.outputs[0],n('OutputMaterial').inputs[0]); return m
def gialla(H):
    if getattr(H,'gialla',False): return True
    try: M=[x.material.name for x in H.mo.material_slots if x.material]
    except ReferenceError: return False
    return bool(M) and any(M[0].startswith(q) for q in GIALLI)
def metti_gomma(d,mani):
    G=[]
    for H in mani:
        try:
            if gialla(H) and not getattr(H,'_gv',None) and H.mo.name in bpy.context.scene.objects: H._gv=GuantoVero(H); G.append(H._gv)
        except ReferenceError: pass
    if not G or not callable(d.get('anim')): return len(G)
    a0=d['anim']
    def anim(f): a0(f); [g.posa() for g in G]
    d['anim']=anim; mo=d.get('mobili')
    if mo is not None:
        def con(L): L=list(L); return L+[g.o for g in G if any(q is g.H.mo for q in L) or any(getattr(q,'name','')==g.H.mo.name for q in L)]
        d['mobili']=(lambda f: con(mo(f))) if callable(mo) else con(mo)
    anim(0); return len(G)
