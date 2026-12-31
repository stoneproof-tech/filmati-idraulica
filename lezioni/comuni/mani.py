

import json as _js, struct as _st
class Scheletro:
    def __init__(s,lato='right'):
        b=open(f'/home/claude/corso/mani/{lato}.glb','rb').read(); n=_st.unpack('<I',b[12:16])[0]; j=_js.loads(b[20:20+n]); B=b[20+n+8:]; ty={5120:('b',1),5121:('B',1),5122:('h',2),5123:('H',2),5125:('I',4),5126:('f',4)}; nc={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
        def acc(i):
            a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; c,z=ty[a['componentType']]; k=nc[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride',z*k)
            return np.array([_st.unpack_from('<'+c*k,B,o+q*st) for q in range(a['count'])])
        p=j['meshes'][0]['primitives'][0]; at=p['attributes']; s.V=acc(at['POSITION']).astype(float); s.J=acc(at['JOINTS_0']).astype(int); s.W=acc(at['WEIGHTS_0']).astype(float); s.W=s.W/np.maximum(1e-9,s.W.sum(1,keepdims=True)); s.F=acc(p['indices']).reshape(-1,3).astype(int); sk=j['skins'][0]; s.IB=acc(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1)
        N_=j['nodes']; s.nomi=[N_[q]['name'] for q in sk['joints']]; pa={}
        for i,x in enumerate(N_):
            for c in x.get('children',[]): pa[c]=i
        CAT=('metacarpal','phalanx-proximal','phalanx-intermediate','phalanx-distal','tip'); s.padre=[-1]*len(s.nomi)
        for i,q in enumerate(s.nomi):
            if q=='wrist': continue
            d,c=next((q[:-len(x)-1],x) for x in CAT if q.endswith(x)); k_=CAT.index(c)-1; k_-=1 if k_>=0 and f'{d}-{CAT[k_]}' not in s.nomi else 0; s.padre[i]=s.nomi.index(f'{d}-{CAT[k_]}' if k_>=0 else 'wrist')
        s.B0=np.linalg.inv(s.IB)
        s.L=[(np.linalg.inv(s.B0[s.padre[i]]) if s.padre[i]>=0 else np.eye(4))@s.B0[i] for i in range(len(s.nomi))]; s.ord=sorted(range(len(s.nomi)),key=lambda i: s.prof(i))
        q=np.round(s.V,5); _,ix,inv=np.unique(q,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); s.V,s.J,s.W=s.V[ix],s.J[ix],s.W[ix]; s.F=inv[s.F]; s.F=s.F[(s.F[:,0]!=s.F[:,1])&(s.F[:,1]!=s.F[:,2])&(s.F[:,0]!=s.F[:,2])]
    def prof(s,i):
        n=0
        while s.padre[i]>=0: i=s.padre[i]; n+=1
        return n
    def posa(s,R):
        M=[None]*len(s.nomi)
        for i in s.ord: a=M[s.padre[i]] if s.padre[i]>=0 else np.eye(4); M[i]=a@s.L[i]@R.get(s.nomi[i],np.eye(4))
        return M
    def pelle(s,M): T=np.stack([m@b for m,b in zip(M,s.IB)]); H=np.c_[s.V,np.ones(len(s.V))]; return np.einsum('nk,nkij,nj->ni',s.W,T[s.J],H)[:,:3]
def rot4(ax,g):
    a=math.radians(g); c,s_=math.cos(a),math.sin(a); M=np.eye(4); i,j={'x':(1,2),'y':(2,0),'z':(0,1)}[ax]; M[i,i]=M[j,j]=c; M[i,j]=-s_; M[j,i]=s_; return M

DITA={'index-finger':(.86,.76,.68),'middle-finger':(.90,.80,.70),'ring-finger':(.86,.76,.66),'pinky-finger':(.76,.66,.60)}
class Mano:
    def __init__(s,lato='right',k=.1,colore=(.020,.021,.023),dorso=(.105,.110,.118),manica=(.040,.072,.140),liv=2,nome='mano'):
        import builtins as _b; _b.__dict__.setdefault('MANI_TUTTE',[]).append(s)
        s.S=Scheletro(lato); s.k=k; s.dx=lato=='right'; s.P=np.array([-1.,0,0]) if s.dx else np.array([1.,0,0]); s.D=np.array([0,-1.,0]); s.A=np.array([0,0,1.])
        S=s.S; M=S.posa({}); J={n:m[:3,3]*100 for n,m in zip(S.nomi,M)}; s.J=J; V=S.V*100; z=V@s.A; y=V[:,1]; q=(np.abs(z-1.4)<1.2)&(y>-2.)&(y<1.5); s.palmo=float((V[q]@s.P).max())+.10; s.mcp=float(np.mean([J[f+'-phalanx-proximal'][1] for f in DITA])); s.zc=float(np.mean([J[f+'-phalanx-proximal'][2] for f in DITA]))
        s.mo=s._oggetto(colore,dorso,manica,liv,nome); s.O=[s.mo]
    # ---------- la forma: guanto un po' più largo della mano, polsino a maglia, manica
    def _oggetto(s,col,dor,man,liv,nome):
        S=s.S; V=S.V*100; F=S.F; N=np.zeros_like(V); a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); [np.add.at(N,F[:,i],a) for i in range(3)]; s.seg=1.; N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; c=V.mean(0)
        if ((V-c)*N).sum()<0: N=-N; s.seg=-1.
        a_=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*s.seg; a_/=np.linalg.norm(a_,axis=1)[:,None]+1e-12; ce=V[F].mean(1); F=S.F=F[~((a_[:,1]>.6)&(ce[:,1]>5.5))]
        s.N0=N; E={}
        for f in F:
            for x,y in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])): E[(x,y)]=1
        B=[(x,y) for x,y in E if (y,x) not in E]; nx=dict(B); G=[]; giri=[]
        while nx:
            x0=next(iter(nx)); L=[x0]; x=nx.pop(x0)
            while x!=x0 and x in nx: L.append(x); x=nx.pop(x)
            giri.append(L)
        s.orlo=max(giri,key=len); me=bpy.data.meshes.new(nome); n=len(V); m=len(s.orlo); s.anelli=16; FF=[tuple(int(q) for q in f) for f in F]
        for r in range(s.anelli):
            for i in range(m):
                a=s.orlo[i] if r==0 else n+(r-1)*m+i; b=s.orlo[(i+1)%m] if r==0 else n+(r-1)*m+(i+1)%m; c_=n+r*m+(i+1)%m; d=n+r*m+i; FF.append((int(b),int(a),int(d),int(c_)))
        me.from_pydata([(0,0,0)]*(n+s.anelli*m),[],FF); pal=np.r_[np.clip((N@s.P+.18)/.30,0,1),np.zeros(s.anelli*m)]; pal[:n]=np.where(V[:,1]>2.6,0,pal[:n]); tip=np.zeros(n)
        for f in list(DITA)+['thumb']: q=s.J[f+'-tip']; w=s.J[f+'-phalanx-distal']; d=(w-q)/np.linalg.norm(w-q); tip=np.maximum(tip,np.clip(1.35-((V-q)@d)/1.5,0,1)*(np.linalg.norm(V-q,axis=1)<2.4))
        pal[:n]=np.maximum(pal[:n],np.clip(tip,0,1)); man_=np.r_[np.zeros(n),np.repeat(np.where(np.arange(s.anelli)<4,.2,1.),m)]
        for nm,v in (('palmo',pal),('manica',man_)): a_=me.attributes.new(nm,'FLOAT','POINT'); a_.data.foreach_set('value',v.astype(np.float32))
        me.update(); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.materials.append(s._guanto(col,dor,man)); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']='mano'; sd=o.modifiers.new('s','SUBSURF'); sd.levels=liv; sd.render_levels=liv; return o
    def _guanto(s,col,dor,man):
        m,n=mat('guanto_lav',r=.62); at=lambda k_: n('ShaderNodeAttribute',attribute_name=k_).outputs['Fac']; g=n('ShaderNodeTexCoord').outputs['Object'] if False else n('ShaderNodeNewGeometry').outputs['Position']; k=s.k/.1
        t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':9./k,'Detail':8.,'Roughness':.6}); f=n('ShaderNodeTexNoise',{'Vector':g,'Scale':60./k,'Detail':5.}); uv=n('ShaderNodeTexCoord').outputs['Generated']; w=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':78./k}); w2=n('ShaderNodeTexNoise',{'Vector':g,'Scale':110./k,'Detail':3.})
        c1=n('ShaderNodeMix',{0:t.outputs[0]},data_type='RGBA'); c1.inputs[6].default_value=(*[x*.55 for x in col],1); c1.inputs[7].default_value=(*[x*1.9 for x in col],1); c2=n('ShaderNodeMix',{0:n('ShaderNodeMapRange',{'Value':w.outputs[0],'From Min':0.,'From Max':.75}).outputs[0]},data_type='RGBA'); c2.inputs[6].default_value=(*[x*1.12 for x in dor],1); c2.inputs[7].default_value=(*[x*.72 for x in dor],1); bo=n('ShaderNodeMath',{0:at('palmo'),1:n('ShaderNodeMath',{0:t.outputs[0],1:.36},operation='MULTIPLY').outputs[0]},operation='ADD'); pq=n('ShaderNodeMapRange',{'Value':bo.outputs[0],'From Min':.56,'From Max':.66})
        x=n('ShaderNodeMix',{0:pq.outputs[0]},data_type='RGBA'); n.t.links.new(c2.outputs[2],x.inputs[6]); n.t.links.new(c1.outputs[2],x.inputs[7]); mq=n('ShaderNodeMapRange',{'Value':at('manica'),'From Min':.50,'From Max':.505}); y=n('ShaderNodeMix',{0:mq.outputs[0]},data_type='RGBA'); n.t.links.new(x.outputs[2],y.inputs[6]); c3=n('ShaderNodeMix',{0:w2.outputs[0]},data_type='RGBA'); c3.inputs[6].default_value=(*[x_*.75 for x_ in man],1); c3.inputs[7].default_value=(*[x_*1.2 for x_ in man],1); n.t.links.new(c3.outputs[2],y.inputs[7]); n.su('Base Color',y.outputs[2])
        r=n('ShaderNodeMix',{0:pq.outputs[0],2:.88,3:.40},data_type='FLOAT'); n.su('Roughness',r.outputs[0]); b0=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.42,'Distance':.030*k}); h=n('ShaderNodeMix',{0:pq.outputs[0]},data_type='FLOAT'); n.t.links.new(w.outputs[0],h.inputs[2]); n.t.links.new(f.outputs[0],h.inputs[3]); b1=n('ShaderNodeBump',{'Height':h.outputs[0],'Strength':.40,'Distance':.006*k,'Normal':b0.outputs[0]}); n.su('Normal',b1.outputs[0]); return m
    def scrivi(s,R,T):
        S=s.S; M=S.posa(R); V=S.pelle(M)*100; F=S.F; N=np.zeros_like(V); a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*s.seg; [np.add.at(N,F[:,i],a) for i in range(3)]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; V=V+N*.10
        o=V[s.orlo]; c=o.mean(0); ax=np.array([0,1.,0]); d=o-c; d=d-np.outer(d@ax,ax); L=[V]; lung=(.5,1.6,3.0,4.6,4.7,5.6,7.6,9.4,11.5,13.6,16.,19.,23.,28.,35.,46.); gon=(1.03,1.0,1.02,1.10,1.36,1.44,1.38,1.49,1.42,1.54,1.47,1.60,1.55,1.68,1.72,1.84)
        b_=getattr(s,'piega_braccio',None)
        if b_ is not None: q_=np.linalg.inv(np.array(T)[:3,:3]/s.k)@np.array(b_,float); q_/=np.linalg.norm(q_)
        p_=c.copy(); u0_=0.
        for q,g in zip(lung,gon):
            h=0. if b_ is None else min(1.,max(0.,(q-1.)/9.)); v_=ax*(1-h)+(q_*h if b_ is not None else 0); v_=v_/np.linalg.norm(v_); p_=p_+v_*(q-u0_); u0_=q; th=np.linspace(0,2*math.pi,len(d),endpoint=False); on=np.ones(len(d))+(0 if q<4.65 else .055*np.sin(3*th+q*1.9)+.035*np.sin(5*th-q*2.7+1.)+.02*np.sin(8*th+q)); dd=d*g*on[:,None]; dd=dd-np.outer(dd@v_,v_); L.append(p_+dd+np.outer((0 if q<4.65 else .22)*np.sin(2*th+q*1.3),v_))
        W=np.concatenate(L); W=(np.c_[W,np.ones(len(W))]@np.array(T).T)[:,:3]; s.mo.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); s.mo.data.update(); s.M=M; return M
    # ---------- la presa intorno a un cilindro
    def pieghe(s,r,stretta=1.,u0=None,largo=0.):
        u0=(.9 if r<2.2 else 1.3) if u0 is None else u0; R={}; J=s.J; cy=s.mcp+u0; V=s.S.V*100; w=np.zeros(len(V)); [np.add.at(w,np.arange(len(V)),s.S.W[:,q]*np.isin(s.S.J[:,q],[i for i,n in enumerate(s.S.nomi) if n=='wrist' or ('metacarpal' in n and 'thumb' not in n)])) for q in range(4)]; q=(w>.6)&(np.abs(V[:,1]-cy)<r*.97); cv=float((V[q]@s.P+np.sqrt(np.maximum(0,r*r-(V[q,1]-cy)**2))).max())+.12
        for f,(t1,t2,t3) in DITA.items():
            P=[J[f+x] for x in ('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal','-tip')]; l=[np.linalg.norm(b-a) for a,b in zip(P,P[1:])]; l[2]+=.7; p=np.array([-(P[0][1]),P[0]@s.P]); c=np.array([-cy,cv]); fi=0.; G=[]
            for li,ti,mx in zip(l,(t1,t2,t3),(88,100,66)):
                best=0.
                for g in np.arange(0,mx+1,1.):
                    a=math.radians(fi+g); d=np.array([math.cos(a),math.sin(a)]); u=np.clip((c-p)@d,li*.25,li); di=np.linalg.norm(p+d*u-c)
                    if di<r+ti: break
                    best=g
                G.append(best); fi+=best; a=math.radians(fi); p=p+np.array([math.cos(a),math.sin(a)])*li
            for x,g in zip(('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal'),G): R[f+x]=rot4('x',-(g*stretta+(1-stretta)*min(g,14)))
        s.cil=(cy,cv,r); R.update(s.pollice(r,stretta)); return R
    def pollice(s,r,stretta):
        cy,cv,_=s.cil; key=(round(r,2),round(cy,2)); s._pl=getattr(s,'_pl',{})
        if key not in s._pl:
            rg=np.random.default_rng(3); best=(1e9,None); iP=0 
            def costo(g):
                R={'thumb-metacarpal':rot4('y',g[0])@rot4('x',-g[1])@rot4('z',g[4]),'thumb-phalanx-proximal':rot4('x',-g[2]),'thumb-phalanx-distal':rot4('x',-g[3])}; M=s.S.posa(R); Q=[M[s.S.nomi.index(n)][:3,3]*100 for n in ('thumb-metacarpal','thumb-phalanx-proximal','thumb-phalanx-distal','thumb-tip')]; e=0
                for a,b,t_,w in ((Q[1],Q[2],1.05,.6),(Q[2],Q[3],.95,2.)):
                    for u in (.25,.6,1.): p=a+(b-a)*u; di=math.hypot(p[1]-cy,p@s.P-cv)-(r+t_); e+=w*(di*di if di>0 else 9*di*di)
                p=Q[3]; an=math.degrees(math.atan2(p@s.P-cv,-(p[1]-cy))); e+=.0010*(((an-(-160 if r>2.6 else -150)+180)%360-180)**2)*.25; e+=.10*(p[2]-s.zc+.6)**2; e+=.0004*sum(q*q for q in g); return e
            g=np.array([0.,10.,20.,20.,0.]); c0=costo(g); s_=18.
            for it in range(900):
                q=np.clip(g+rg.normal(0,s_,5),(-45,-25,-10,-10,-40),(45,60,60,70,40)); c1=costo(q)
                if c1<c0: g,c0=q,c1
                if it%150==149: s_*=.6
            s._pl[key]=(g,c0)
        g=s._pl[key][0]; a=g*stretta+(1-stretta)*np.array([g[0]-12,g[1]-14,8,6,g[4]]); return {'thumb-metacarpal':rot4('y',a[0])@rot4('x',-a[1])@rot4('z',a[4]),'thumb-phalanx-proximal':rot4('x',-a[2]),'thumb-phalanx-distal':rot4('x',-a[3])}
    def presa(s,centro,asse,verso,r,stretta=1.,via=0.,u0=None,gira=0.):
        R=s.pieghe(r,stretta,u0); cy,cv,_=s.cil; a=np.array(asse,float); a/=np.linalg.norm(a); v=np.array(verso,float); v=v-a*(v@a); v/=np.linalg.norm(v)
        if gira: g=math.radians(gira); v=v*math.cos(g)+np.cross(a,v)*math.sin(g)
        eA=-a; eP=-v; eD=np.cross(eA,eP)*(1 if s.dx else -1); H=np.c_[s.A,s.P,s.D]; W=np.c_[eA,eP,eD]; Q=W@np.linalg.inv(H); c=s.P*cv+np.array([0,cy,0])+s.A*s.zc; T=np.eye(4); T[:3,:3]=Q*s.k; T[:3,3]=np.array(centro,float)-Q@c*s.k+v*via*s.k; s.scrivi(R,T); return T
if getattr(__import__('builtins'),'VESTI_MANO',None): Mano=__import__('builtins').VESTI_MANO(Mano,globals())
