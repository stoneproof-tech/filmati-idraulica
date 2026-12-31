


import math, os, sys
import numpy as np, bpy
'/home/claude/corso/lezioni/comuni' in sys.path or sys.path.append('/home/claude/corso/lezioni/comuni')
import gomma_vera as GV
from gomma_vera import _nor,_onde,_rumore,_cresta,_sm,_asse,_dirpunte,_nodi,GuantoVero
LUNGO=5.4
def nitrile(k=.1):
    m=bpy.data.materials.get('guanto_nitrile')
    if m: return m
    m,t,n=_nodi('guanto_nitrile'); g=n('Attribute',attribute_name='rip_gv').outputs['Vector']; so=n('Attribute',attribute_name='solco_gv').outputs['Fac']; pa=n('Attribute',attribute_name='palmo_gv').outputs['Fac']; ma=lambda op,a,b=0.,c=0.: n('Math',{0:a,1:b,2:c},operation=op).outputs[0]; no=lambda sc,de=4.,r=.55,w=0.,v=g: n('TexNoise',{'Vector':v,'Scale':sc,'Detail':de,'Roughness':r,'W':w},noise_dimensions='4D').outputs[0]; ra=lambda v,a,b,A=0.,B=1.: n('MapRange',{'Value':v,'From Min':a,'From Max':b,'To Min':A,'To Max':B}).outputs[0]
    mx=lambda f,a,b: n('Mix',{0:f,6:a if hasattr(a,'is_output') else (*a,1),7:b if hasattr(b,'is_output') else (*b,1)},data_type='RGBA').outputs[2]; col=eval(os.environ.get('NITRILE_COL','(.050,.285,.440)')); q=lambda x: tuple(min(1.,c*x) for c in col)
    c=mx(ra(no(.6,4.),.32,.68),q(.88),q(1.16)); c=mx(ma('MULTIPLY',so,.45),c,q(.55)); c=mx(ma('MULTIPLY',ra(no(1.5,6.,.65,3.),.60,.80),.30),c,(.10,.105,.085))

    sv=n('VectorMath',{0:g,1:(1.,3.4,1.)},operation='MULTIPLY').outputs[0]; gr=no(2.6,5.,.62,5.,sv); f2=ra(n('TexVoronoi',{'Vector':n('VectorMath',{0:g,1:(1.,2.2,1.)},operation='MULTIPLY').outputs[0],'Scale':1.7},feature='DISTANCE_TO_EDGE').outputs[0],.0,.10)
    b0=n('Bump',{'Height':gr,'Strength':.38,'Distance':.045*k}); b1=n('Bump',{'Height':f2,'Strength':ma('MULTIPLY',ra(no(.8,2.,.5,9.),.40,.66),.30),'Distance':.020*k,'Normal':b0.outputs[0]}); b2=n('Bump',{'Height':no(62.,2.,.5,2.),'Strength':ma('ADD',.10,ma('MULTIPLY',pa,.16)),'Distance':.004*k,'Normal':b1.outputs[0]})
    ru=ma('ADD',ra(no(1.8,5.,.6,7.),.30,.72,.36,.52),ma('MULTIPLY',so,.10)); p=n('BsdfPrincipled',{'Base Color':c,'Roughness':ru,'Normal':b2.outputs[0],'IOR':1.50,'Specular IOR Level':.42,'Subsurface Weight':.10,'Subsurface Scale':.25*k}); p.inputs['Subsurface Radius'].default_value=(.3,.8,1.); t.links.new(p.outputs[0],n('OutputMaterial').inputs[0]); return m
class GuantoN(GuantoVero):
    def __init__(s,H,o=None):
        me=H.mo.data; m=len(H.orlo); nr=(len(me.vertices)-len(H.S.V))//m; nf=len(me.polygons); mi=np.zeros(nf,np.int32); me.polygons.foreach_get('material_index',mi)
        if len(me.materials)>1 and nf>=nr*m: q=mi[nf-nr*m:].reshape(nr,m); k=int(np.cumprod(q[:,0]==q[0,0]).sum()); q[max(1,k-1),:]=q[min(k,nr-1),0]; mi[nf-nr*m:]=q.ravel(); me.polygons.foreach_set('material_index',mi)
        super().__init__(H,o or bpy.data.objects.new('guanto_nitrile',bpy.data.meshes.new('guanto_nitrile'))); s.o['nome']='mano'

    def _rete(s,lung):
        super()._rete(LUNGO); me=s.o.data; m=nitrile(s.k); me.materials[0]=m; me.materials[1]=m
    def posa(s,*_):
        H,b=s.H,s.b; s.o.hide_render=bool(H.mo.hide_render); s.o.matrix_world=H.mo.matrix_world
        if s.o.hide_render: return
        me0=H.mo.data; W=np.empty(len(me0.vertices)*3,np.float32); me0.vertices.foreach_get('co',W); W=W.reshape(-1,3).astype(float); k=s.k; n,m=s.n0,s.m0
        if hasattr(s,'_io') and np.array_equal(s._io,W): return
        X=W/k; V=b['L']@X[:n]; F=b['F']; N=_nor(V,F); R=X[n:].reshape(s.nr,m,3); C=R.mean(1); c0=X[H.orlo].mean(0); q0=np.r_[np.linalg.norm(C[0]-c0),np.linalg.norm(np.diff(C,axis=0),axis=1)].cumsum()
        if not s.pronto: s._rete(LUNGO)
        M=getattr(H,'M',None); h=b['ferma']*.16
        if M is not None:
            for a,g,c,z,t,che in b['PI']:
                pa,pb,pc=(np.array(M[i])[:3,3] for i in (a,g,c)); u,v=pb-pa,pc-pb; an=math.degrees(math.acos(float(np.clip(u@v/(np.linalg.norm(u)*np.linalg.norm(v)+1e-9),-1,1)))); fl=min(1.,max(0.,(an-8.)/62.)); pal=np.clip(b['palmo_n']+.15,0,1); h-=z*pal*fl*.036*_cresta(t/.30+.5); h-=z*(1-pal)*.010*(1-fl)*_cresta(t/.34+.5)
        V=V+N*(.020+.010*(1-b['dito'])+h)[:,None]
        if M is not None: V=V+_dirpunte(H,M,b)*(.06*_sm((b['punta']-.25)/.75))[:,None]
        solco=np.clip(-h/.035,0,1)
        O=b['O']; c=V[O].mean(0); ax=_asse(H,X,b); e=V[O]-c; ax=ax if (C[0]-c)@ax>0 else -ax; g1=min(s.gr+1,s.nr-1); ve=C[g1]-C[g1-1]; ve/=np.linalg.norm(ve); P,D=s._via(c,ax,ve,s.Q); rg=np.linalg.norm(e-np.outer(e@ax,ax),axis=1); rm=rg.mean(); e0=e-np.outer(e@ax,ax); pie=ve-ax*(ve@ax); sp=np.linalg.norm(pie); Z=[]; Hs=[]; th=s.th; L_=s.lung
        for i,q in enumerate(s.Q):
            v=D[i]; f=e0-np.outer(e0@v,v); f*=(rg/(np.linalg.norm(f,axis=1)+1e-9))[:,None]; to=_sm(q/2.2); ra=f/(np.linalg.norm(f,axis=1)[:,None]+1e-9); tondo=ra*(rg*(1-.45*to)+rm*.45*to)[:,None]; al=float(np.interp(q,(0,1.2,2.6,4.0,5.0,LUNGO),(1.0,.975,.955,.965,1.0,1.035))); dent=np.clip(ra@(pie/(sp+1e-9)),-1,1)*min(1.,sp*1.6)
            zz=np.c_[np.cos(th)*rm*al,np.full(len(th),q),np.sin(th)*rm*al]; w=q+.40*_onde(zz*.42,41,2)*2+.25*np.sin(th+q*.4); fo=_sm((_rumore(zz*np.array([.36,.55,.36]),43)+.35)/.5); am=(.070*math.exp(-((q-1.9)/1.6)**2)*(.35+1.5*np.clip(dent,0,1))+.030*_sm(q/2.))*fo; cr=_cresta(w/.62); hh=-am*cr+.025*_onde(zz*.5,47,2)*_sm(q/2.); Z.append(P[i]+tondo*al+ra*hh[:,None]); Hs.append(np.clip(am*cr/.05,0,1))
        v=D[-1]; ce=P[-1]; u=Z[-1]-ce; ru=np.linalg.norm(u-np.outer(u@v,v),axis=1)[:,None]; ra=(u-np.outer(u@v,v))/ru; r_=.075
        for a in np.linspace(0,1,s.lab+1)[1:]: g=math.radians(-35+295*a); Z.append(ce+ra*(ru+r_*math.cos(g))+v*(r_*.8+r_*math.sin(g))); Hs.append(np.zeros(len(ra)))
        for x in np.linspace(.3,3.2,s.den): i=int(np.argmin(np.abs(s.Q-(s.lung-x)))); z_=Z[i]; w_=z_-P[i]; Z.append(P[i]+w_*(1-(.05+.01*x)/(np.linalg.norm(w_,axis=1)[:,None]+1e-9))); Hs.append(np.zeros(len(ra)))
        co=np.concatenate([V]+Z)*k; me=s.o.data; me.vertices.foreach_set('co',co.astype(np.float32).ravel()); me.attributes['solco_gv'].data.foreach_set('value',np.r_[solco,np.concatenate(Hs)].astype(np.float32)); me.update()

        qq=np.arange(.1,max(q0[-1],1.)+.2,.1); P2,_d=s._via(c,ax,ve,qq); W2=W.copy(); B=W2[n:].reshape(s.nr,m,3); sp_=np.zeros(3)
        for r in range(s.nr):
            if q0[r]<=LUNGO+3.4 or r<=g1: sp_=np.array([np.interp(q0[r],qq,P2[:,i]) for i in range(3)])-C[r]
            w_=R[r]-C[r]; pi=C[r]+sp_
            if q0[r]<LUNGO+.4: al=float(np.interp(q0[r],(0,1.2,2.6,4.0,5.0,LUNGO,LUNGO+.4),(1.0,.975,.955,.965,1.0,1.035,1.06))); m_=.93*rm*al; w_=w_*np.minimum(1.,m_/(np.linalg.norm(w_,axis=1)[:,None]+1e-9))
            B[r]=(pi+w_)*k
        W2[n:]=B.reshape(-1,3); me0.vertices.foreach_set('co',W2.astype(np.float32).ravel()); me0.update(); s._io=W2.astype(np.float32).astype(float)
def metti_nitrile(d,mani):
    G=[]
    for H in mani:
        if getattr(H,'_gv',None) is None: H._gv=GuantoN(H); G.append(H._gv)
    if not G or not callable(d.get('anim')): return G
    a0=d['anim']
    def anim(f): a0(f); [g.posa() for g in G]
    d['anim']=anim; mo=d.get('mobili')
    if mo is not None:
        def con(L): L=list(L); return L+[g.o for g in G if any(getattr(q,'name','')==g.H.mo.name for q in L)]
        d['mobili']=(lambda f: con(mo(f))) if callable(mo) else con(mo)
    anim(0); return G
