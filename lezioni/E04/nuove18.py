


if 'Mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals())
if 'sifone04' not in globals(): exec(compile(open('/home/claude/corso/lezioni/E04/sifone_vero.py').read(),'sifone_vero04.py','exec'),globals())
PASSO4,GIRI4=.036,3.
ZE4=Q['esce']
T4=Matrix.Translation((0,0,ZE4))
# ---------- il sifone vero al posto di quello di prima. Restano dov'erano la ghiera di sopra, i tubi e il resto: qui non si toccano
def solchi4(o,m,r0,r1,z0,z1,dentro=False):
    q=solco6(m,r0,r1,k=.42,dentro=dentro); o.data.materials.append(q); k=len(o.data.materials)-1
    for p in o.data.polygons:
        c=p.center; r=math.hypot(c.x,c.y)
        if z0<c.z<z1 and r0-.012<r<r1+.012: p.material_index=k
def grasso_dentro4(b):
    g,n=mat('grasso_d',c=(.10,.075,.04),r=.25,coat=.6); tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':6.0,'Detail':7.0,'Roughness':.65}); q=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.40,'From Max':.62}); x=n('ShaderNodeMix',{0:q.outputs[0]},data_type='RGBA'); x.inputs[6].default_value=(.42,.36,.24,1); x.inputs[7].default_value=(.055,.040,.022,1); n.su('Base Color',x.outputs[2]); u=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.5,'Distance':.04}); n.su('Normal',u.outputs[0])
    b.data.materials.append(g); k=len(b.data.materials)-1
    for p in b.data.polygons:
        c=p.center; r=math.hypot(c.x,c.y)
        if c.z<-.795 and r<.326 and (p.normal.x*c.x+p.normal.y*c.y<-.004 or p.normal.z>.3): p.material_index=k
def sotto_v4(bac=None,sporco=False):
    S=sotto_n(bac=bac,bic=False); [bpy.data.objects.remove(o) for o in S.O['sifone']+[o for o in bpy.data.objects if o.name.startswith('corpo_f')]]
    D=mats04(); p=S.pp; D['pp']=D['pg']=p; g=globals(); pv=g['pezzo_v']; g['pezzo_v']=lambda nome,P,m,n=72,coste=.14,esag=False,dis=(0,0,1,1): pv(nome,P,m,174,.10,esag,dis) if nome=='bicchiere' else pv(nome,P,m,n,coste,esag,dis)
    try: O=sifone04(D,contorno=False,acqua_=False)
    finally: g['pezzo_v']=pv
    [bpy.data.objects.remove(O.pop(k)) for k in ('guarn_su','ghiera_su','tubo','rosone','gomma_lato','ghiera_lato')]
    for o in (O['corpo'],O['guarnizione'],O['bicchiere']): o.matrix_world=T4@o.matrix_world
    solchi4(O['corpo'],p,.347,.366,-.731,-.620); solchi4(O['bicchiere'],p,.356,.370,-.735,-.616,True)
    if sporco: grasso_dentro4(O['bicchiere'])
    for o in O['corpo'].children:
        if o['nome']=='segno': o['nome']='sifone'
    for o in O['bicchiere'].children: o['nome']='bicchiere'
    bpy.context.view_layer.update(); g_=O['guarnizione']; g_.parent=O['bicchiere']; g_.matrix_parent_inverse=O['bicchiere'].matrix_world.inverted(); S.corpo,S.bic,S.gua,S.V=O['corpo'],O['bicchiere'],g_,O; return S
# ---------- IL GUANTO SI SCHIACCIA: tocca i pezzi duri e non ci entra mai. Chi è dentro viene portato sulla superficie, e la pelle vicina lo segue
def molle4(H,su,giri=8):
    if getattr(H,'_E',None) is None: e=np.empty(len(H.mo.data.edges)*2,np.int32); H.mo.data.edges.foreach_get('vertices',e); e=e.reshape(-1,2); H._E=np.r_[e,e[:,::-1]]; H._g=np.maximum(1,np.bincount(H._E[:,0],minlength=len(su)))
    E=H._E; D=su.copy()
    for _ in range(giri): D=np.maximum(su,.35*D+.65*np.bincount(E[:,0],D[E[:,1]],len(su))/H._g)
    return D
def contorno4(O,M=None,lato=None):
    L=[]; dz=.004
    for o in O:
        me=o.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); m=np.array(o.matrix_world if M is None else M); V=V.reshape(-1,3).astype(float)@m[:3,:3].T+m[:3,3]; E=np.empty(len(me.edges)*2,np.int32); me.edges.foreach_get('vertices',E); a,b=V[E[::2]],V[E[1::2]]; k=(np.linalg.norm(b-a,axis=1)/dz*1.4).astype(int)+2; q=np.repeat(np.arange(len(k)),k); u=(np.arange(k.sum())-np.repeat(np.cumsum(k)-k,k))/(k[q]-1); P=a[q]+(b[q]-a[q])*u[:,None]; P=P[lato(P)] if lato else P; L.append(np.c_[np.hypot(P[:,0],P[:,1]),P[:,2]])
    L=np.concatenate(L); z0=L[:,1].min(); r=np.zeros(int((L[:,1].max()-z0)/dz)+2); np.maximum.at(r,((L[:,1]-z0)/dz).astype(int),L[:,0]); return z0,dz,r
def raggio4(pr,z): z0,dz,r=pr; k=(z-z0)/dz; return np.where((k>=0)&(k<len(r)),r[np.clip(k,0,len(r)-1).astype(int)],0.)
def tondo4(H,W,pr,M,mg=.012):
    M=np.array(M); Mi=np.linalg.inv(M); Q_=W@Mi[:3,:3].T+Mi[:3,3]; r=np.hypot(Q_[:,0],Q_[:,1])+1e-9; Rz=raggio4(pr,Q_[:,2]); su=np.where(Rz>0,np.maximum(0,Rz+mg-r),0.)
    if su.max()<=0: return W
    Q_[:,:2]*=(1+molle4(H,su)/r)[:,None]; return Q_@M[:3,:3].T+M[:3,3]
def fianco4(H,W):
    su=np.maximum(0,W[:,0]-np.where(W[:,1]>-2.52,2.645,2.725))
    if su.max()>0: W=W.copy(); W[:,0]-=molle4(H,su,3)
    return W
def raggi4(H):
    from mathutils.bvhtree import BVHTree
    if getattr(H,'_F',None) is None: H._F=[tuple(p.vertices) for p in H.mo.data.polygons]
    return BVHTree.FromPolygons(H.W.tolist(),H._F)
# ---------- LE MANI: guanti di gomma gialli e lunghi, come dice la voce e come nella foto vera. La forma e le pieghe vengono da mani.py
MANI4=[]
class Mano4(Mano):
    cuff=13.6; ANE=(.5,1.6,3.0,4.6,6.2,7.8,9.6,11.6,13.6); ANR=(1.03,1.0,1.02,1.05,1.08,1.11,1.15,1.20,1.28)
    def __init__(s,lato,gomito,k=.095,peli=True):
        s.piega_braccio=None; s.rp=None; s.lb=9.; s.duri=[]; s.pe4=None; Mano.__init__(s,lato,k=k,colore=(.020,.021,.023)); s.g=Vector(gomito); me=s.mo.data; n=len(s.S.V); m=len(s.orlo); e=s.S.V[s.orlo]*100; e=e-e.mean(0); e[:,1]=0; e/=np.linalg.norm(e,axis=1)[:,None]; s.fi4=np.arctan2(e@s.A,e@s.P)
        a=me.attributes.new('giro4','FLOAT','POINT'); a.data.foreach_set('value',np.r_[np.zeros(n),np.tile(np.abs(s.fi4)/math.pi,s.anelli)].astype(np.float32))
        s.scrivi({},np.diag([s.k,s.k,s.k,1.])); V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); s.rip4=V.reshape(-1,3).copy(); a=me.attributes.new('riposo4','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',V); me.materials.clear(); [me.materials.append(q) for q in s.materiali4()]; me.polygons.foreach_set('material_index',np.r_[np.zeros(len(me.polygons)-s.anelli*m),np.repeat([0]*10+[1]*2+[2]*(s.anelli-12),m)].astype(np.int32)); me.update(); MANI4.append(s); peli and s._peli4()
    def materiali4(s):
        k=s.k/.1; c4=lambda *q: (*q,1.); O=[]
        def nodi(m,n):
            g=n('ShaderNodeAttribute',attribute_name='riposo4').outputs['Vector']; mx=lambda w,a,b: n('ShaderNodeMix',{0:w,6:a,7:b},data_type='RGBA').outputs[2]; mf=lambda w,a,b: n('ShaderNodeMix',{0:w,2:a,3:b},data_type='FLOAT').outputs[0]; mt=lambda op,a,b=0.: n('ShaderNodeMath',{0:a,1:b},operation=op).outputs[0]; no=lambda sc,de=5.,r=.6,w=0.: n('ShaderNodeTexNoise',{'Vector':g,'Scale':sc/k,'Detail':de,'Roughness':r,'W':w},noise_dimensions='4D').outputs[0]; ra=lambda v,a,b,A=0.,B=1.: n('ShaderNodeMapRange',{'Value':v,'From Min':a,'From Max':b,'To Min':A,'To Max':B}).outputs[0]
            bu=lambda h,f,d,nn=None: n('ShaderNodeBump',{'Height':h,'Strength':f,'Distance':d*k,**({'Normal':nn} if nn is not None else {})}).outputs[0]; return g,mx,mf,mt,no,ra,bu
        m=bpy.data.materials.get('guanto_giallo4')
        if not m:
            m,n=mat('guanto_giallo4',r=.42,sss=.05,coat=.12); g,mx,mf,mt,no,ra,bu=nodi(m,n); t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':5.,'Detail':6.}); f=n('ShaderNodeTexNoise',{'Vector':g,'Scale':70.,'Detail':3.}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.30; e[0].color=(.60,.36,.016,1); e[1].position=.70; e[1].color=(.76,.50,.030,1); n.su('Base Color',q.outputs[0]); n.su('Normal',bu(f.outputs[0],.22,.0063,bu(t.outputs[0],.30,.0316)))
        O.append(m); m=bpy.data.materials.get('pelle4')
        if not m:
            m,n=mat('pelle4',r=.55,sss=.16,spec=.33); g,mx,mf,mt,no,ra,bu=nodi(m,n); la=n('ShaderNodeAttribute',attribute_name='giro4').outputs['Fac']; pv=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':58./k}).outputs[0]; pe=mx(ra(no(5.5,6.),.30,.70),c4(.345,.172,.110),c4(.480,.268,.182)); pe=mx(ra(no(2.2,3.,.5,9.),.42,.75,0,.55),pe,c4(.40,.158,.108)); pe=mx(ra(no(34.,4.,.6,2.),.50,.72,0,.40),pe,c4(.30,.130,.080)); pe=mx(ra(la,.42,.12,0,.45),pe,c4(.56,.335,.245))
            gs=n('ShaderNodeVectorMath',{0:n('ShaderNodeVectorMath',{0:g,1:(1.,.30,1.)},operation='MULTIPLY').outputs[0],1:n('ShaderNodeVectorMath',{0:n('ShaderNodeTexNoise',{'Vector':g,'Scale':5.5/k,'Detail':2.}).outputs[1],1:(.16*k,.05*k,.16*k)},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0]; ve=n('ShaderNodeMapRange',{'Value':n('ShaderNodeTexVoronoi',{'Vector':gs,'Scale':4.0/k},feature='DISTANCE_TO_EDGE').outputs[0],'From Min':.150,'From Max':.0},interpolation_type='SMOOTHERSTEP').outputs[0]; ve=mt('MULTIPLY',ve,ra(no(3.1,2.,.5,4.),.42,.66)); n.su('Base Color',mx(mt('MULTIPLY',ve,.30),pe,c4(.235,.165,.150)))
            n.su('Roughness',ra(no(7.,4.,.6,3.),.35,.65,.47,.62)); n.su('Subsurface Radius',(.10,.035,.018)); n.su('Normal',bu(no(3.6,4.,.55,3.),.10,.030,bu(mt('ADD',mt('MULTIPLY',mf(.5,pv,no(26.,5.)),.30),mt('MULTIPLY',ve,.44)),.55,.0105)))
        O.append(m); m=bpy.data.materials.get('guanto_manica4')
        if not m:
            m,n=mat('guanto_manica4',r=.94,spec=.18); g,mx,mf,mt,no,ra,bu=nodi(m,n); tr=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':120./k}).outputs[0]; n.su('Base Color',mx(ra(no(3.,6.,.65,5.),.32,.70),c4(.026,.034,.052),c4(.058,.074,.104))); n.su('Normal',bu(no(3.6,4.,.55,3.),.5,.030,bu(mt('ADD',mt('MULTIPLY',tr,.50),mt('MULTIPLY',no(4.,4.,.6,7.),1.6)),.55,.0105)))
        O.append(m); return O
    def _forma4(s,q):
        b=lambda a,w: np.exp(-((((np.degrees(s.fi4)-a+180)%360)-180)/w)**2); e=lambda c,w: math.exp(-((q-c)/w)**2); u=lambda a,l: (lambda x: x*x*(3-2*x))(min(1.,max(0.,(q-a)/l))); return 1+.105*e(7.4,1.5)*b(128,30)+.040*e(6.4,2.4)*(b(-12,13)+.7*b(16,12))-.030*e(6.6,2.)*b(-60,22)+.115*u(9,9)*b(-78,44)+.080*u(10,9)*b(38,42)+.050*u(11,9)*b(165,42)-.045*u(9,9)*b(118,26)+.006*np.sin(5*s.fi4+q)
    def _giri4(s,c,d,q_):
        cu=s.cuff; gr=min(1.,max(0.,(13.6-cu)/9.)); ax=np.array([0,1.,0]); th=np.linspace(0,2*math.pi,len(d),endpoint=False); pel=lambda q: float(np.interp(q,(0,3,6,8,10,12.6,16.4,21.,27.),(.90,.88,.88,.905,.955,1.03,1.12,1.21,1.27)))
        lung=list(s.ANE) if gr<=0 else [.5+(cu-.5)*k/8 for k in range(9)]; gon=list(s.ANR) if gr<=0 else [float(np.interp(q,s.ANE,s.ANR))*(1+gr*(.10*(k%2)+.05*(k>5))) for k,q in enumerate(lung)]; me=max(17.,(cu+22.5)/2) if gr<=0 else (cu+22.5)/2; lung+=[cu+(.1 if gr<=0 else .05),me,22.5,22.6,24.4,27.,80.]; gon+=[pel(lung[9]),pel(me),pel(22.5),1.37,1.47,1.41,1.75]; 
        if getattr(s,'corto',False): lung[-4:]=[22.6,22.8,23.,23.2]; gon[-4:]=[pel(22.6),1.15,.8,.25]
        p_=c.copy(); u0=0.; C,D_,L=[],[],[]
        for k,(q,g) in enumerate(zip(lung,gon)):
            h=0. if q_ is None else min(1.,max(0.,(q-1.)/s.lb)); v_=ax*(1-h)+(q_*h if q_ is not None else 0); v_=v_/np.linalg.norm(v_); p_=p_+v_*(q-u0); u0=q
            if k<9: w=.012+.030*gr; on=1+w*np.sin(3*th+q*1.9)+.6*w*np.sin(5*th-q*2.7+1.)
            elif k<12: on=s._forma4(q)
            else: on=1+.040*np.sin(3*th+q*1.9)+.026*np.sin(5*th-q*2.7+1.)+.014*np.sin(9*th+q)
            w3=np.cross(ax,v_); X=np.array([[0,-w3[2],w3[1]],[w3[2],0,-w3[0]],[-w3[1],w3[0],0]]); dd=(d*g*on[:,None])@(np.eye(3)+X+X@X/(1+max(-.9,ax@v_))).T; L.append(p_+dd); C.append(p_.copy()); D_.append(dd); k==8 and setattr(s,'_bo4',(p_.copy(),v_.copy()))
        return L,np.array(C),np.array(D_),np.array(lung)
    def scrivi(s,R,T):
        S=s.S; M=S.posa(R); V=S.pelle(M)*100; F=S.F; N_=np.zeros_like(V); a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*s.seg; [np.add.at(N_,F[:,i],a) for i in range(3)]; N_/=np.linalg.norm(N_,axis=1)[:,None]+1e-9; V=V+N_*.10
        o=V[s.orlo]; c=o.mean(0); ax=np.array([0,1.,0]); d=o-c; d=d-np.outer(d@ax,ax); b_=s.piega_braccio; q_=None; T_=np.array(T,float)
        if b_ is not None: q_=np.linalg.inv(T_[:3,:3]/s.k)@np.array(b_,float); q_/=np.linalg.norm(q_)
        L,C,D_,lu=s._giri4(c,d,q_); W=np.concatenate([V]+L); W=(np.c_[W,np.ones(len(W))]@T_.T)[:,:3]; s.bordo=(T_@np.r_[s._bo4[0],1])[:3],T_[:3,:3]@s._bo4[1]/s.k
        for q in s.duri: W=q(W)
        s.W=W; s.mo.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); s.mo.data.update(); s.M=M
        if s.pe4 is not None: s._pettina4(C,D_,lu,T_)
        if abs(s.cuff-getattr(s,'_cr4',13.6))>1e-6 and 'riposo4' in s.mo.data.attributes: Z=s.rip4.copy(); L0,_,_,_=s._giri4(c,d,None); Z[len(V):]=np.concatenate(L0)*s.k; s.mo.data.attributes['riposo4'].data.foreach_set('vector',Z.astype(np.float32).ravel()); s._cr4=s.cuff
        return M
    def _peli4(s):
        g=np.random.default_rng(12 if s.dx else 21); m=len(s.fi4); N_=60 if 'RIP' in os.environ else 1000; q=g.uniform(5.2,22.3,N_*5); i=g.uniform(0,m,N_*5); f=np.interp(i,np.arange(m+1),np.unwrap(np.r_[s.fi4,s.fi4[0]])); a=np.degrees(np.abs((f+math.pi)%(2*math.pi)-math.pi)); d=.05+.95*np.clip((a-48)/70,0,1)**1.3; d*=.35+.65*np.clip((q-5.)/4.,0,1); ok=np.where(g.random(N_*5)<d)[0][:N_]; q,i=q[ok],i[ok]; n=len(q); s.ph4=dict(q=q,i=i,l=g.uniform(.55,1.55,n),el=np.radians(g.uniform(14,40,n)),lat=g.normal(.35,.30,n),cur=g.normal(0,.28,n),r=g.uniform(.0052,.0088,n))
        b=(np.arange(n)*15)[:,None]; F=np.concatenate([np.c_[b+t_*3+j_,b+t_*3+(j_+1)%3,b+(t_+1)*3+(j_+1)%3,b+(t_+1)*3+j_] for t_ in range(4) for j_ in range(3)]); me=bpy.data.meshes.new('peli4'); me.from_pydata([(0,0,0)]*(n*15),[],F.tolist()); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.materials.append(bpy.data.materials.get('peli4') or mat('peli4',c=(.030,.017,.010),r=.42,spec=.35)[0]); o=bpy.data.objects.new('peli4',me); bpy.context.scene.collection.objects.link(o); o['nome']='mano'; s.pe4=o; s.O.append(o)
    def _pettina4(s,C,D_,lu,Tm):
        h=s.ph4; r=np.clip(np.searchsorted(lu,h['q'],side='right')-1,9,10); w=np.clip((h['q']-lu[r])/(lu[r+1]-lu[r]),0,1)[:,None]; m=D_.shape[1]; i0=np.floor(h['i']).astype(int)%m; i1=(i0+1)%m; v=(h['i']-np.floor(h['i']))[:,None]; X=C[:,None]+D_; P0=(X[r,i0]*(1-v)+X[r,i1]*v)*(1-w)+(X[r+1,i0]*(1-v)+X[r+1,i1]*v)*w; ax=C[r+1]-C[r]; ax/=np.linalg.norm(ax,axis=1)[:,None]; tg=(X[r,i1]-X[r,i0])*(1-w)+(X[r+1,i1]-X[r+1,i0])*w; tg-=ax*(tg*ax).sum(1)[:,None]; tg/=np.linalg.norm(tg,axis=1)[:,None]; no=np.cross(tg,ax); ce=C[r]*(1-w)+C[r+1]*w; no*=np.sign((no*(P0-ce)).sum(1))[:,None]; ul=tg*np.sign((tg@s.A))[:,None]; a=-ax+ul*h['lat'][:,None]; a/=np.linalg.norm(a,axis=1)[:,None]; bi=np.cross(no,a); vi=(h['q']>s.cuff+.35)*1.
        t=np.linspace(0,1,5)[None,:,None]; l,el=(h['l']*vi)[:,None,None],h['el'][:,None,None]; Q_=P0[:,None]-no[:,None]*(.03+.4*(1-vi))[:,None,None]+a[:,None]*l*np.cos(el)*t+no[:,None]*l*np.sin(el)*(t-.62*t*t)+bi[:,None]*l*h['cur'][:,None,None]*t*t; rr=((h['r']*vi)[:,None]*np.array([1.,1.,.9,.65,.25])[None])[:,:,None,None]; an=np.arange(3)*2*math.pi/3; U=bi[:,None,None]*np.cos(an)[None,None,:,None]+no[:,None,None]*np.sin(an)[None,None,:,None]; Z=(Q_[:,:,None]+U*rr).reshape(-1,3); Z=(np.c_[Z,np.ones(len(Z))]@Tm.T)[:,:3]; s.pe4.data.vertices.foreach_set('co',Z.astype(np.float32).ravel()); s.pe4.data.update()
    def pollice(s,r,stretta):
        cy,cv,_=s.cil; r=max(r,(s.rp or 0)*.1/s.k); key=(round(r,2),round(cy,2)); s._pl=getattr(s,'_pl',{}); q=1 if s.dx else -1; P_=lambda g: {'thumb-metacarpal':rot4('y',q*g[0])@rot4('x',-g[1])@rot4('z',q*g[4]),'thumb-phalanx-proximal':rot4('x',-g[2]),'thumb-phalanx-distal':rot4('x',-g[3])}
        if key not in s._pl:
            rg=np.random.default_rng(3); ix=[s.S.nomi.index(n) for n in ('thumb-metacarpal','thumb-phalanx-proximal','thumb-phalanx-distal','thumb-tip')]
            def costo(g):
                M=s.S.posa(P_(g)); Q_=[M[i][:3,3]*100 for i in ix]; e=0
                for a,b,t_,w in ((Q_[1],Q_[2],1.05,.6),(Q_[2],Q_[3],.95,2.)):
                    for u in (.25,.6,1.): p=a+(b-a)*u; di=math.hypot(p[1]-cy,p@s.P-cv)-(r+t_); e+=w*(di*di if di>0 else 9*di*di)
                p=Q_[3]; an=math.degrees(math.atan2(p@s.P-cv,-(p[1]-cy))); return e+.0012*(((an+155+180)%360-180)**2)+.10*(p[2]-s.zc+2.)**2+.0004*sum(x*x for x in g)
            g=np.array([42.,-10.,45.,50.,-30.]); c0=costo(g); s_=9.
            for it in range(600):
                x=np.clip(g+rg.normal(0,s_,5),(-20,-48,-10,-10,-62),(62,40,66,75,20)); c1=costo(x)
                if c1<c0: g,c0=x,c1
                if it%150==149: s_*=.6
            s._pl[key]=g
        g=s._pl[key]; return P_(g*stretta+(1-stretta)*np.array([g[0]-12,g[1]-14,8,6,g[4]]))
    def stringe(s,centro,asse,verso,r,stretta=1.,via=0.,u0=None):
        c=Vector(centro); v=Vector(verso); a=Vector(asse).normalized(); v=(v-a*v.dot(a)).normalized(); w=c+v*(r+via+2.)*.1; s.piega_braccio=tuple((s.g-w).normalized()); return s.presa(tuple(c),tuple(a),tuple(v),r*.1/s.k,stretta,via,u0)
giro4=lambda g: Vector((math.cos(math.radians(g)),math.sin(math.radians(g)),0))
def colpi4(T,i0=0.):
    P=[]; t=i0; G=0.
    for k,(a,b,n,m) in enumerate(T): P.append((t,t+n,t+n+m,G,a,b,T[k+1][0] if k+1<len(T) else b)); t+=n+m; G+=abs(b-a)
    def q(i):
        for k,(t0,t1,t2,G0,a,b,c) in enumerate(P):
            if i<t2 or k==len(P)-1:
                if i<=t1 or t2<=t1: u=min(1.,max(0.,(i-t0)/(t1-t0))); u=.35*u+.65*sm(u); return G0+abs(b-a)*u,a+(b-a)*u,0.
                w=min(1.,(i-t1)/(t2-t1)); return G0+abs(b-a),b+(c-b)*sm(w),math.sin(math.pi*w)**.6
    q.fine=t; q.gradi=G; return q
class Bagna4:
    def __init__(s): s.w=FX.AcquaF('svita',acqua_grigia()); s.o=s.w.o; s.C={}
    def posa(s,k,giu=0.,fronte=None,su=0.,attorno=None):
        k=int(max(0,min(113,k))); d=np.load(FX.D+'svita/p%04d.npz'%k); V=d['V'].astype(np.float64).copy(); F=d['F'][:,::-1].astype(np.int32); V[:,0]*=-1; V[:,2]-=giu*np.clip((V[:,2]+6.9)/1.7,0,1)
        if su: V[:,2]+=su*np.clip((V[:,2]-attorno[2]+.25)/.25,0,1)*(1-np.clip((np.hypot(V[:,0]-attorno[0],V[:,1]-attorno[1])-.52)/.15,0,1))
        if fronte is not None: F=F[V[F][:,:,2].min(1)>fronte]
        s.o.hide_render=len(F)==0
        if len(F)==0: return
        me=bpy.data.meshes.new('acqua_f'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); v=s.o.data; me.materials.append(v.materials[0]); s.o.data=me; bpy.data.meshes.remove(v)
def conto4(k):
    p,_=posa_bic(k*1.25); f=k*1.25; return Vector((-p[0],p[1],0)),(Q['testa1']+.10)-p[2],112.*sm(fra(f,86,100))
AS4=(math.cos(math.radians(-18)),math.sin(math.radians(-18)))
def tazza4(S,H,giri,p=(0,0,0),ro=0.,gradi=0.,aperta=0.,zc=-4.93,mano=True,obl=0.):
    c=Vector((0,0,ZE4-.50)); I=Matrix.Translation(Vector(p)+Vector((0,0,-PASSO4*giri)))@Matrix.Translation(c)@Matrix.Rotation(math.radians(ro),4,Vector((*AS4,0)))@Matrix.Translation(-c); S.bic.matrix_world=I@Matrix.Rotation(-2*math.pi*giri,4,'Z')@T4
    if mano: R3=I.to_3x3(); H.MT=np.array(I@T4); v=R3@giro4(gradi); H.stringe(I@Vector((0,0,zc)),Matrix.Rotation(math.radians(-obl),3,v)@(R3@Vector((0,0,1))),v,3.56,1-.45*aperta,1.1*aperta)
def mani_sifone4(S):
    bpy.context.view_layer.update(); L=Mano4('left',(-3.4,-4.5,-4.25)); D=Mano4('right',(1.9,-5.0,-3.3)); D.rp=4.56; D.MT=np.array(T4); pb=contorno4([S.bic],np.eye(4)); D.duri=[lambda W: tondo4(D,W,pb,D.MT),lambda W: fianco4(D,W)]
    cen=lambda o: sum((o.matrix_world@Vector(q) for q in o.bound_box),Vector())/8; SU=[o for o in bpy.data.objects if o.type=='MESH' and o.get('nome') in ('ghiera','tubo') and math.hypot(*cen(o)[:2])<.06 and -4.4<cen(o).z<-2.9]; pa,pg=contorno4([S.corpo],None,lambda P: P[:,0]<.03),(contorno4(SU) if SU else None); L.duri=[lambda W: tondo4(L,W,pa,np.eye(4))]+([lambda W: tondo4(L,W,pg,np.eye(4))] if SU else [])
    LT=[o for o in bpy.data.objects if o.type=='MESH' and o.get('nome') in ('ghiera','tubo') and -1.2<cen(o).x<-.35 and -3.6<cen(o).z<-2.6]; MX=Matrix.Translation((0,0,-3.05))@Matrix.Rotation(math.pi/2,4,'Y')
    if LT: px=[contorno4([o],MX.inverted()@o.matrix_world) for o in LT]; L.duri+=[(lambda W,q=q: tondo4(L,W,q,MX)) for q in px]
    L.stringe((0,0,-3.81),(0,0,1),giro4(178),3.60); return L,D
GIRA4=[(52,-28,6,2),(92,-28,6,3),(92,-28,6,2),(92,-28,5,2),(92,-28,5,2),(92,-28,4,2),(92,-28,4,2),(92,-28,4,2),(92,-28,4,2),(92,52,3,0)]
@ripresa
def n_svita():
    S=sotto_v4(bac=BAC,sporco=True); anta(S); cam_bac(); L,D=mani_sifone4(S); w=Bagna4(); w.o['nome']='acqua_bacinella'; q=colpi4(GIRA4); PB4=[(r,z-.50) for r,z in PB]; g1=gocce_su(PB4,46,3,r=(.005,.016)); g1.matrix_world=T4.copy(); bpy.context.view_layer.update(); g1.parent=S.bic; g1.matrix_parent_inverse=S.bic.matrix_world.inverted(); g3=gocce_su([(.352,Q['testa1']+.55),(.359,Q['testa1']+.20),(.359,Q['testa1']+.02)],18,5,r=(.005,.015)); g4=gocce_su([(.192,Q['testa1']-.16),(.192,Q['pesca']+.02)],26,6,r=(.008,.022)); K1=22.
    def anim(f):
        i=f/1.25
        if i<=66:
            G,a,ap=q(i); tazza4(S,D,G/360.,gradi=a,aperta=ap); k=max(0.,(i-30)*K1/36.); w.posa(k,PASSO4*G/360.-conto4(round(k))[1],None if i>=33.5 else (-4.30,-4.60,-5.70,-6.90)[int(max(0,min(3,i-30)))]) if i>=30 else setattr(w.o,'hide_render',True)
        else:
            j=i-66; k=K1+2*j if j<=13 else 48+(j-13) if j<=45 else 80+2*(j-45); p,z,ro=conto4(k); z=float(z); su=.34*z*(1-sm(fra(i,98,107))); D.lb=9.-4.*ro/112.; u=sm(fra(i,82,97)); D.g=Vector((1.9-.4*u,-5.,-3.3+.5*u)); tazza4(S,D,3.,(p.x,p.y,-(z-3*PASSO4)+su),ro,52.,obl=26*sm(fra(i,74,88))); w.posa(k,su=su,attorno=(p.x,p.y,Q['fondo']-z))
        v=sm(fra(i,72,88)); L.mo.hide_render=bool(v>.995)
        if v>0 and v<=.995: L.stringe(Vector((0,0,-3.78))+Vector((-3.2,-3.0,.1))*v,(0,0,1),giro4(178),3.60,1-.5*sm(fra(i,70,75)),1.5*sm(fra(i,70,75)))
        g1.hide_render=i<38; g3.hide_render=i<62; g4.hide_render=i<112
    return dict(n=159,anim=anim,camp=8,mobili=lambda f:[S.bic]+list(S.bic.children)+D.O+[g3,g4,w.o]+(L.O if f>69*1.25 else []),mar=.03,fuori_no=('mano','bicchiere','guarnizione','acqua','acqua_bacinella'))
AVV4=[(52,92,3,2)]+[(-28,92,4,2)]*7+[(-28,82,4,3),(-8,-8,1,0)]
@ripresa
def n_avvita():
    S=sotto_v4(bac=BAC); anta(S); cam_bac(); L,D=mani_sifone4(S); rett_acqua(None); q=colpi4(AVV4,16.)
    def anim(f):
        i=f/1.25; u=sm(fra(i,2,15)); v=sm(fra(i,2,11)); D.g=Vector((1.9-.4*(1-u),-5.,-3.3+.5*(1-u))); p=Vector((.62*(1-v),-.55*(1-v),-(1.05*(1-u)+0.)))
        if i<=70: G,a,ap=q(i)
        else: t=min(1.,max(0.,(i-71)/11.)); t=.3*t+.7*sm(t); G=990+90*t; a=-8+90*t; ap=0.
        tazza4(S,D,3.-G/360.,p if i<=16 else (0,0,0),0.,a,ap,obl=26*(1-sm(fra(i,2,15))))
    return dict(n=107,anim=anim,camp=8,lastra=36,mobili=[S.bic]+list(S.bic.children)+D.O,mar=.035,fuori_no=('mano','bicchiere','guarnizione'))
# ---------- SOPRA IL LAVELLO: una mano sul manico della ventosa, l'altra sullo straccio nell'altro scarico
def metti4(H,R,ch,cs,dita,palmo,gomito):
    p=Vector(palmo).normalized(); d=Vector(dita); d=(d-p*d.dot(p)).normalized(); a=p.cross(d) if H.dx else d.cross(p); Q_=np.array((a,p,d)).T@np.linalg.inv(np.c_[H.A,H.P,H.D]); T=np.eye(4); T[:3,:3]=Q_*H.k; T[:3,3]=np.array(cs,float)-Q_@np.array(ch,float)*H.k; w=Vector(T[:3,:3]@H.J['wrist']+T[:3,3]); H.piega_braccio=tuple((Vector(gomito)-w).normalized()); H.scrivi(R,T); return T
def preme4(H,z,x=-3.9,y=.02,gomito=(-5.8,-2.4,3.3)):
    q=1 if H.dx else -1; R={}
    for f,(l,a,b,c) in {'index-finger':(5,16,24,12),'middle-finger':(1,14,24,12),'ring-finger':(-4,16,26,14),'pinky-finger':(-10,18,28,16)}.items(): R[f+'-phalanx-proximal']=rot4('y',q*l)@rot4('x',-a); R[f+'-phalanx-intermediate']=rot4('x',-b); R[f+'-phalanx-distal']=rot4('x',-c)
    R['thumb-metacarpal']=rot4('y',q*10)@rot4('x',4)@rot4('z',-q*8); R['thumb-phalanx-proximal']=rot4('x',-10); R['thumb-phalanx-distal']=rot4('x',-16)
    H.lb=5.; metti4(H,R,H.P*H.palmo+np.array([0,H.mcp+2.2,0])+H.A*H.zc,(x,y,z),(.55,.76,-.35),(.20,.28,-.94),gomito)
class Straccio4:
    def __init__(s,B): s.t=B.blu; s.V=np.array([v.co[:] for v in s.t.data.vertices]); s.z=s.t.location.z
    def schiaccia(s,z,r=.60,largo=.45,H=None):
        V=s.V.copy(); q=np.hypot(V[:,0],V[:,1]); w=1-np.clip((q-r)/largo,0,1); w=w*w*(3-2*w); t=np.minimum(V[:,2],z-s.z-.012*np.sin(V[:,0]*9)*np.cos(V[:,1]*8)-.012); V[:,2]=V[:,2]*(1-w)+t*w
        if H is not None:
            T=raggi4(H); a=np.array(s.t.location); lo,hi=H.W.min(0),H.W.max(0); G=V+a
            for j in np.nonzero((G[:,0]>lo[0])&(G[:,0]<hi[0])&(G[:,1]>lo[1])&(G[:,1]<hi[1]))[0]:
                h=T.ray_cast(Vector((G[j,0],G[j,1],-2.6)),Vector((0,0,1)))
                if h[0] is not None and h[0].z-.022<G[j,2]: V[j,2]=h[0].z-.022-a[2]
        s.t.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); s.t.data.update()
C4M=eval(os.environ.get('CAM4M','((-2.2,-7.6,8.3),(-1.85,.05,-.15),37)'))
def lavello4(cam,ventosa=True,extra=()):
    B=cucina_piena(cesti=(False,True),extra=((con_ventosa_n,) if ventosa else ())+(stracci_messi,)+tuple(extra)); luce_cucina_n(); gocce_piano(150,4); camera(cam[0],cam[1],cam[2],5,(cam[1][0],cam[1][1],-.6)); B.st=Straccio4(B); return B
def fondo4(H,x0=-5.3,x1=-2.4,y0=-1.35,y1=1.35,d=.05,mg=.050):
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); X=np.arange(x0,x1+d,d); Y=np.arange(y0,y1+d,d); Z=np.full((len(X),len(Y)),-9.)
    for o in bpy.data.objects:
        if o.type=='MESH' and o.get('nome')=='vasca' and not o.hide_render:
            T=BVHTree.FromObject(o,dg); I=o.matrix_world.inverted(); R3=I.to_3x3()
            for a,x in enumerate(X):
                for b,y in enumerate(Y):
                    h=T.ray_cast(I@Vector((x,y,-.6)),R3@Vector((0,0,-1)))
                    if h[0] is not None: Z[a,b]=max(Z[a,b],(o.matrix_world@h[0]).z)
    def f(W):
        a=np.clip(np.round((W[:,0]-x0)/d).astype(int),0,len(X)-1); b=np.clip(np.round((W[:,1]-y0)/d).astype(int),0,len(Y)-1); z=Z[a,b]; su=np.where((z>-2.2)&(z<-1.45)&(W[:,2]<-.9)&(W[:,0]>x0)&(W[:,0]<x1)&(W[:,1]>y0)&(W[:,1]<y1),np.maximum(0,z+mg-W[:,2]),0.)
        if su.max()>0: W=W.copy(); W[:,2]+=molle4(H,su)
        return W
    return f
ZP4=-1.60
@ripresa
def e04_mani():
    M={}
    def mani(B): M['L']=Mano4('left',(-5.8,-2.4,3.3)); M['D']=Mano4('right',(2.3,-3.6,2.2))
    B=lavello4(C4M,True,(mani,)); L,D=M['L'],M['D']; L.duri=[fondo4(L)]; preme4(L,ZP4); B.st.schiaccia(ZP4,H=L); pm=contorno4([B.h],np.eye(4)); D.duri=[lambda W: tondo4(D,W,pm,Matrix.Translation((0,0,APP_Z))@Matrix.Diagonal((1.1,1.1,1.1,1))@Matrix.Translation(B.h.location))]; v=B.V[0]; B.p.location=(0,0,APP_Z); g0=[0.]; corsa=lambda i: sm(fra(i,1,18))-1.95*sm(fra(i,21,28))+.95*sm(fra(i,31,37))
    def onda(g): dg=g-g0[0]; g0[0]=g; v.passo(1/FPS,[(0,0,.30,-dg*150),(0,0,.75,dg*40)])
    [onda(corsa(i)) for _ in range(3) for i in range(37)]; g0[0]=0.
    def anim(f):
        i=f/1.25; g=corsa(i); schiaccia_n(B,g); onda(g); [w.posa(LIV) for w in B.V.values()]; galleggia(B.S,B.V,LIV); D.stringe((0,0,1.02+B.h.location.z*1.1),(0,0,1),giro4(34),1.32)
    return dict(n=47,anim=anim,camp=8,lastra=36,mobili=[B.c,B.h,v.o]+D.O+[q[0] for q in B.S if q[1]==0],mar=.03,fuori_no=('mano','ventosa','acqua','straccio'))
def pentola4(piena=True):
    m,_=mat('acc_p4',c=(.62,.63,.64),m=1.,r=.20); R_,H_=1.00,2.00; V,F=tornio([(.001,0),(R_-.08,0),(R_-.02,.03),(R_,.09),(R_,H_-.03),(R_+.045,H_-.012),(R_+.05,H_),(R_+.02,H_+.008),(R_-.025,H_-.02),(R_-.03,.10),(R_-.07,.05),(.001,.045)],112); p=oggetto('pentola',V,F,m); O=[p]
    for s in (1,-1): h=tubo(curva([(s*(R_-.02),-.30,H_-.27),(s*(R_+.33),-.24,H_-.22),(s*(R_+.33),.24,H_-.22),(s*(R_-.02),.30,H_-.27)],.03,.14),.045,14,m,'manico_p'); O.append(h)
    if piena:
        V,F=tornio([(.001,H_-.17),(R_-.045,H_-.17)],80); a=oggetto('acqua_p4',V,F,acqua(sporca=float(os.environ.get('ACQP','.42')),nome='acqua_p4',tinta=(.60,.66,.68))); O.append(a); V,F=tornio([(.001,H_-.62),(R_-.04,H_-.62)],80); O.append(oggetto('fondo_p4',V,F,m))
    e=bpy.data.objects.new('perno_p4',None); bpy.context.scene.collection.objects.link(e)
    for o in O: o.parent=e; o['nome']='pentola'
    return e,O
def v4(da,verso,mm): return (da,verso,mm)
C4P=eval(os.environ.get('CAM4P','((-3.05,-5.7,6.6),(-3.85,.05,-.62),42)'))
@ripresa
def e04_preme():
    M={}
    def mani(B): M['L']=Mano4('left',(-5.8,-2.4,3.3)); M['P'],M['O']=pentola4()
    B=lavello4(C4P,False,(mani,)); L,P_,O=M['L'],M['P'],M['O']; L.duri=[fondo4(L)]; v=B.V[-3.9]; X=-3.90
    def anim(f):
        i=f/1.25; a=sm(fra(i,0,8)); b=sm(fra(i,8,14)); c=sm(fra(i,18,23)); e=sm(fra(i,19.5,28)); z=ZP4+.10+1.9*(1-a)-.10*b; L.mo.hide_render=bool(e>.99)
        if e<=.99: preme4(L,z+2.6*c+.6*e,-3.9-3.7*e,-.06-2.0*e,(-5.8-3.4*e,-2.4-1.4*e,3.3+.6*e))
        d=sm(fra(i,22,38)); zp=-1.50+5.0*(1-d)-.10*sm(fra(i,36,41)); P_.location=(X,.0,zp); [setattr(q,'hide_render',bool(i<22)) for q in O]; im=max(0.,min(1.,(LIV-zp)/.65)) if i>=22 else 0.
        B.st.schiaccia(min(ZP4+.30,zp-.005) if i>30 else ZP4+.10*(1-b) if c<=0 else ZP4+.09*c,1.10 if i>30 else .60,.25 if i>30 else .45,L if 6<i<22 else None); F=[]
        if 1<i<9: F=[(-.0,-.3,.5,7*math.sin(f*1.1))]
        if 19<i<25: F=[(-.2,-.6,.5,6*math.cos(f*1.2))]
        if 29<i<40: F=[(.0,.0,1.25,5*math.sin(f*.9))]
        v.passo(1/FPS,F); v.posa(LIV+.16*im); B.V[0].posa(LIV); galleggia([q for q in B.S if q[1]!=0],B.V,LIV+.16*im); galleggia([q for q in B.S if q[1]==0],B.V,LIV)
        for q in B.S:
            if q[1]!=0 and i>30: q[0].hide_render=math.hypot(q[0].location.x-X,q[0].location.y)<1.27
    return dict(n=54,anim=anim,camp=8,lastra=36,mobili=lambda f:[B.blu,v.o]+L.O+O+[q[0] for q in B.S if q[1]!=0],mar=.03,fuori_no=('mano','pentola','acqua','straccio'))
# ---------- IL QUADRO: si abbassa la leva «cucina» (la stessa scena della lezione A02)
def testo4(t,h,m,M,nome):
    cu=bpy.data.curves.new('t','FONT'); cu.body=str(t); cu.size=h; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.0006; o=bpy.data.objects.new('t',cu); bpy.context.scene.collection.objects.link(o); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); q=bpy.data.objects.new('testo',me); me.materials.clear(); me.materials.append(m); bpy.context.scene.collection.objects.link(q); q.matrix_world=M; q['nome']=nome; return q
@ripresa
def e04_corrente():
    d={a:b for a,b in globals().items()}; d['testo12']=testo4; exec(compile(open('/home/claude/corso/lezioni/comuni/quadro.py').read(),'quadro.py','exec'),d); d['muro_q'](eval(os.environ.get('CAM4Q','((11,155,44),(.5,151.2,6),58,9,(0,150,7))')),1.35); q=d['Quadro']()
    def anim(f): q.leva(3,1-sm(fra(f,8,20)))
    return dict(n=34,anim=anim,camp=10,lastra=72,mobili=[q.L[3][3]],mar=.03)
# ---------- LO STRACCIO CALDO attorno al bicchiere: una tasca di stoffa bagnata, tenuta con la mano
def tasca4():
    P=np.array([(.02,-5.235),(.10,-5.23),(.17,-5.215),(.24,-5.17),(.305,-5.09),(.345,-4.98),(.368,-4.86),(.374,-4.74),(.380,-4.62),(.405,-4.54),(.452,-4.48),(.466,-4.38),(.470,-4.28),(.474,-4.20),(.492,-4.14),(.525,-4.10)]); s_=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; m_,n=46,216; u=np.linspace(0,s_[-1],m_); R1,Z1=np.interp(u,s_,P[:,0]),np.interp(u,s_,P[:,1]); V=[]; fa=np.random.default_rng(5).uniform(0,6.28,6)
    for k in range(m_):
        a=k/(m_-1); w=min(1.,a*1.5)**1.4; l=max(0.,(a-.70)/.30)
        for i in range(n):
            t=2*math.pi*i/n; o=.5+.5*math.sin(7*t+fa[0]+1.5*math.sin(2*t+fa[4])+2.4*a); g=.5+.5*math.sin(16*t+fa[1]-3.5*a+math.sin(3*t)); c=1-abs(rum(math.cos(t)*1.7+3,math.sin(t)*1.7,Z1[k]*2.4,3)); q=R1[k]+w*(.060*o**3+.018*g**2)+.026*min(1.,a*3)*max(0.,c)**5+l*.035*math.sin(3*t+fa[5])**2
            V.append((q*math.cos(t),q*math.sin(t),Z1[k]+l*(.070*math.sin(3*t-1.6)+.035*math.sin(7*t-1.2))))
    F=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(m_-1) for i in range(n)]+[tuple(reversed(range(n)))]; o=oggetto('panno_caldo',V,F,tela('#2a6fab',34)); o['nome']='straccio'; uv=o.data.uv_layers.new(name='UV')
    for l in o.data.loops: v=V[l.vertex_index]; uv.data[l.index].uv=(math.atan2(v[1],v[0])/6.283*1.4+.5,v[2]*.45)
    s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.022; s.offset=1; N(o.data.materials[0]).su('Roughness',.60); return o
@ripresa
def e04_caldo():
    S=sotto_v4(bac=BAC); anta(S); cam_bac(); bpy.context.view_layer.update(); D=Mano4('right',(1.9,-5.0,-3.3)); D.rp=4.95; pb=contorno4([S.bic],np.eye(4)); D.duri=[lambda W: tondo4(D,W,pb,T4,.045),lambda W: fianco4(D,W)]; t=tasca4(); V0=np.array([v.co[:] for v in t.data.vertices]); r0=np.hypot(V0[:,0],V0[:,1]); G=gocce_su([(.40,-5.0),(.36,-5.15),(.25,-5.225)],16,9,r=(.008,.02)); G.parent=t
    def anim(f):
        i=f/1.25; a=sm(fra(i,0,9)); st=sm(fra(i,14,22)); s_=1-sm(fra(i,6,17)); p=Vector((.60*(1-a),-.55*(1-a),-1.12*s_)); t.location=p; D.g=Vector((1.9-.4*s_,-5.,-3.3+.5*s_)); v=giro4(48); D.stringe(p+Vector((0,0,-4.90)),Matrix.Rotation(math.radians(-26*s_),3,v)@Vector((0,0,1)),v,4.02,.93+.07*st,.14*(1-st))
        V=V0.copy(); T=raggi4(D); mi=np.maximum(.30,raggio4(pb,V[:,2]+p.z-ZE4)+.006) if p.xy.length<.05 else np.full(len(V),.30)
        su=np.zeros(len(V))
        for j in np.nonzero(r0>.2)[0]:
            h=T.ray_cast(Vector((p.x,p.y,V[j,2]+p.z)),Vector((V[j,0]/r0[j],V[j,1]/r0[j],0)),1.2)
            if h[0] is not None and h[3]-.030<r0[j]: su[j]=r0[j]-h[3]+.030
        su=su.reshape(46,-1); q=su
        for _ in range(10): a_=np.r_[q[:1],q,q[-1:]]; q=np.maximum(su,.3*q+.175*(np.roll(q,1,1)+np.roll(q,-1,1)+a_[:-2]+a_[2:]))
        r1=np.maximum(r0-q.ravel(),np.minimum(mi,r0)); V[:,:2]*=(r1/r0)[:,None]
        t.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); t.data.update()
    return dict(n=33,anim=anim,camp=8,lastra=36,mobili=[t,G]+D.O,mar=.03,fuori_no=('mano','straccio','acqua'))
# ---------- IL BICCHIERE CREPATO: una immagine sola
@ripresa
def e04_crepa():
    S=sotto_v4(bac=BAC); anta(S); camera((.62,-3.1,-3.62),(.02,-.10,-4.50),58,6,(0,-.42,-4.42)); b=S.bic; A_=math.radians(-78); L=[(.000,-4.165),(.020,-4.225),(-.022,-4.290),(.016,-4.352),(-.014,-4.420),(.012,-4.500),(-.006,-4.590),(.010,-4.680),(.004,-4.760)]
    def nastro(nome,r0,r1,largo,m):
        V=[]; F=[]; n=len(L)
        for r in (r0,r1):
            for j,(x,z) in enumerate(L):
                h=largo*(1-(j/(n-1))**1.6)/2+.0008
                for s in (-1,1): t=A_+(x+s*h)/.44; V.append((r*math.cos(t),r*math.sin(t),z))
        for j in range(n-1): a=2*j; F+=[(a,a+1,a+3,a+2),(2*n+a,2*n+a+2,2*n+a+3,2*n+a+1),(a,a+2,2*n+a+2,2*n+a),(a+1,2*n+a+1,2*n+a+3,a+3)]
        F+=[(0,2*n,2*n+1,1),(2*n-2,2*n-1,4*n-1,4*n-2)]; o=oggetto(nome,V,F,m,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
    sc,_=mat('crepa4',c=(.030,.024,.016),r=.7); scava_m(b,[nastro('t',.30,.60,.030,sc)]); k=nastro('crepa',.352,.405,.046,sc); k['nome']='crepa'
    g,_=mat('goccia_v',c=(.62,.72,.74),r=.05,tr=.7,ior=1.33,spec=.8)
    for r,z,q in ((.443,-4.47,.030),(.362,-4.70,.026),(.300,-5.06,.036)):
        me=bpy.data.meshes.new('gv'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=20,v_segments=14,radius=1)
        for v in bm.verts:
            if v.co.z>0: w=1-.55*v.co.z**1.5; v.co.x*=w; v.co.y*=w; v.co.z*=1.6
        bm.to_mesh(me); bm.free(); me.materials.append(g); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('goccia',me); bpy.context.scene.collection.objects.link(o); o['nome']='goccia'; o.location=(r*math.cos(A_),r*math.sin(A_),z); o.scale=(q,q,q)
    return dict(n=1,anim=lambda f:None,bordo=(.3,.6,.3,.6),camp=8,lastra=48)
# ---------- GLI ATTREZZI IN FILA (lezioni/comuni/fila.py), con i pezzi di queste riprese: la stessa ventosa, gli stessi stracci, la stessa brocca
if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
def fila_guanti4():
    for s,x in (('left',-1.),('right',1.)):
        H=Mano4(s,(0,-9,0),peli=False); q=1 if H.dx else -1; R={}
        for f,l in (('index-finger',5),('middle-finger',1),('ring-finger',-3),('pinky-finger',-8)): R[f+'-phalanx-proximal']=rot4('y',q*l)@rot4('x',-9); R[f+'-phalanx-intermediate']=rot4('x',-12); R[f+'-phalanx-distal']=rot4('x',-8)
        R['thumb-metacarpal']=rot4('y',q*8); metti4(H,R,H.P*0+np.array([0,H.mcp,0]),(x*.95,0,.4),(-x*.10,1,0),(0,0,-1),(x*.95+x*.30,-40,.4)); o=H.mo; me=o.data; n=len(H.S.V); m=len(H.orlo); bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index>=n+9*m],context='VERTS'); bm.to_mesh(me); bm.free(); V=np.array([v.co[:] for v in me.vertices]); V[:,2]*=.55; me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.update(); o.modifiers.clear(); s_=o.modifiers.new('g','SOLIDIFY'); s_.thickness=.012; s_.offset=-1; u=o.modifiers.new('s','SUBSURF'); u.levels=1; u.render_levels=2
def fila_ventosa4(): B=Banco(); con_ventosa_n(B)
def fila_straccio4(col):
    D=np.load(QUI+'panno.npz'); z0=float(D['zf']); t,_,_=panno_ogg(col); q=D['P'][30].copy(); q[:,2]=np.maximum(q[:,2],z0+.03)-z0; forma(t,[q],0)
def fila_brocca4(): b,a=brocca_ogg(); bpy.data.objects.remove(a)
fila_attrezzi('e04_attrezzi',[('guanti',fila_guanti4,dict(dritto=True)),'occhiali',('ventosa',fila_ventosa4),('straccio',lambda: fila_straccio4('#2f79b8'),dict(dritto=True,scala=.8)),('straccio2',lambda: fila_straccio4('#c8452f'),dict(dritto=True,scala=.8)),('pentola',lambda: pentola4(False),dict(dritto=True,scala=.8)),('brocca',fila_brocca4,dict(dritto=True,gira=-20)),('secchio',lambda: secchio(),dict(dritto=True,scala=.8,tilt=-5)),('bacinella',lambda: bacinella(),dict(dritto=True,scala=.8)),'spatola','scovolino','carta'],dove='tavolo')
