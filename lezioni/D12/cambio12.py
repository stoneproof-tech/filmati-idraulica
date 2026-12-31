





import json as _js12
_N12={**globals()}
for _q in ('viti.py','mani.py','dita.py'): exec(compile(open('/home/claude/corso/lezioni/comuni/'+_q).read(),_q,'exec'),_N12)
vite12,fila12,tra12,rot12,slerp12,APRE12,MOLLE12=[_N12[k] for k in ('vite_s','fila','tra','rot','slerpT','APRE10','G_MOLLE')]
MW12=np.array(W0); MT12=np.array(W0.inverted()); NS12,ND12=np.array([1.,0,1.])/2**.5,np.array([-1.,0,1.])/2**.5; DL12,DR12=8.,14.
ANG12=-DL12*NS12-DR12*ND12
GAS12=dict(passo=.2309,alto=.148); RC12=1.662; RF12=RC12-.148+.03; YS12,YI12,RB12=17.,-14.,2.6
def mw12(M): return Matrix(MW12@np.array(M,float)@MT12)
def cm12(o): return MT12@np.array(o.matrix_world)@MW12
def mette12(o,M): o.matrix_world=mw12(M)
def liscio12(me,ang=.6):
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); [setattr(e,'smooth',len(e.link_faces)==2 and e.calc_face_angle(0)<ang) for e in bm.edges]; [setattr(f,'smooth',True) for f in bm.faces]; bm.to_mesh(me); bm.free()
def pezzo12(nome,V,F,m,id=None,ang=.6): o=oggetto(nome,[tuple(v3(*p)) for p in V],F,m); o['nome']=id or nome; liscio12(o.data,ang); return o
def basi12(d): d=np.array(d,float); d/=np.linalg.norm(d); a=np.cross(d,[0,1.,0] if abs(d[1])<.9 else [0,0,1.]); a/=np.linalg.norm(a); return d,a,np.cross(d,a)
def giro12(nome,P,m,p=(0,0,0),d=(0,1,0),n=72,id=None,lati=6,gira=0.,ap=None,rug=None,ang=.6):
    d,a,b=basi12(d); p=np.array(p,float); V=[]; q=len(P)
    for i in range(n):
        t=2*math.pi*i/n; c=a*math.cos(t)+b*math.sin(t)
        for e in P:
            r=e[0]
            if len(e)>2: w=((t+gira)%(2*math.pi/lati))-math.pi/lati; r=min(r,(ap if ap else r*.9)/math.cos(w)*(r/P[0][0] if False else 1.))
            if rug and r>1e-6: r+=rug(t,e[1])
            V.append(p+d*e[1]+c*r)
    F=[(i*q+j,i*q+(j+1)%q,((i+1)%n)*q+(j+1)%q,((i+1)%n)*q+j) for i in range(n) for j in range(q)]; return pezzo12(nome,V,F,m,id,ang)
def lungo12(nome,C,R,m,id=None,n=48,ang=.5,rug=None):
    C=np.array(C,float); k=len(C); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; u=np.cross(T[0],[0,1.,0]); u=u if np.linalg.norm(u)>.1 else np.cross(T[0],[1.,0,0]); u/=np.linalg.norm(u); V=[]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]
    for i in range(k):
        u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); w=np.cross(T[i],u)
        for j in range(n): t=2*math.pi*j/n; r=R[i]+(rug(t,L[i]) if rug else 0.); V.append(C[i]+(u*math.cos(t)+w*math.sin(t))*r)
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]+[tuple(range(n))[::-1],tuple(range((k-1)*n,k*n))]; return pezzo12(nome,V,F,m,id,ang)
def fondi12(o,piu=(),meno=()):
    T=list(piu)+list(meno)
    for i,t in enumerate(T): q=o.modifiers.new('b','BOOLEAN'); q.operation='UNION' if i<len(piu) else 'DIFFERENCE'; q.object=t; q.solver='MANIFOLD'; t.hide_render=True
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); assert len(me.polygons)>5,('vuoto',o.name); o.modifiers.clear(); o.data=me; [bpy.data.objects.remove(t) for t in T]; bm=bmesh.new(); bm.from_mesh(me); [setattr(e,'smooth',len(e.link_faces)==2 and e.calc_face_angle(0)<.55) for e in bm.edges]; [setattr(f,'smooth',True) for f in bm.faces]; bm.to_mesh(me); bm.free(); return o
def onda12(seme,k=5): r=np.random.default_rng(seme); A=[(r.uniform(.4,1)/(1+i*.4),r.integers(2,9)+i*3,r.uniform(0,6.28),r.uniform(-2.5,2.5)) for i in range(k)]; s=sum(a for a,*_ in A); return lambda t,l: sum(a*math.sin(n*t+f+g*l) for a,n,f,g in A)/s
# ---------------------------------------------------------------- i materiali: tutto è vecchio, tranne il corpo nuovo
def mx12(n,k,a,b):
    x=n('ShaderNodeMix',{0:k},data_type='RGBA'); [setattr(x.inputs[z],'default_value',(*v,1)) if isinstance(v,tuple) else n.t.links.new(v,x.inputs[z]) for z,v in ((6,a),(7,b))]; return x.outputs[2]
def mf12(n,k,a,b): x=n('ShaderNodeMix',{0:k},data_type='FLOAT'); [setattr(x.inputs[z],'default_value',v) if isinstance(v,(int,float)) else n.t.links.new(v,x.inputs[z]) for z,v in ((2,a),(3,b))]; return x.outputs[0]
def ra12(n,v,a,b,A=0.,B=1.): return n('ShaderNodeMapRange',{'Value':v,'From Min':a,'From Max':b,'To Min':A,'To Max':B}).outputs[0]
def nz12(n,v,s,d=6.,r=.6,seme=0.): return n('ShaderNodeTexNoise',{'Vector':v,'Scale':s,'Detail':d,'Roughness':r,'W':seme},noise_dimensions='4D').outputs[0]
def mate12(nome,fa):
    m=bpy.data.materials.get(nome)
    if m: return m
    m,n=mat(nome,r=.5); g=n('ShaderNodeTexCoord').outputs['Object']; fa(n,g); return m
def rame12(calcare=False):
    def fa(n,g):
        M_=lambda s_: n('ShaderNodeMapping',{'Vector':g,'Scale':s_}).outputs[0]; a,b,c=nz12(n,g,2.6,5.,.62),nz12(n,g,8.,8.,.68,3.),nz12(n,g,46.,4.,.6,7.); st=nz12(n,M_((14.,14.,1.6)),1.,6.,.62,5.); k=mx12(n,ra12(n,a,.36,.66),(.066,.033,.022),(.165,.080,.050)); k=mx12(n,ra12(n,st,.52,.72,0,.65),k,(.265,.140,.092)); k=mx12(n,ra12(n,b,.58,.76,0,.60),k,(.300,.158,.102)); k=mx12(n,ra12(n,b,.44,.27,0,.92),k,(.030,.019,.015)); k=mx12(n,ra12(n,st,.42,.26,0,.70),k,(.040,.028,.022))
        v=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':21.}); s=ra12(n,v.outputs[0],.20,.13); s=n('ShaderNodeMath',{0:s,1:ra12(n,nz12(n,g,3.0,2.,.5,11.),.60,.63)},operation='MULTIPLY').outputs[0]; col=mx12(n,s,k,(.44,.425,.39)); me_=mf12(n,s,.80,0.); ru=mf12(n,ra12(n,b,.3,.7),.70,.44); h=mf12(n,s,c,1.5)
        if calcare:
            x,y,z=n('ShaderNodeSeparateXYZ',{0:g}).outputs[:3]; m2=lambda op,a_,b_: n('ShaderNodeMath',{0:a_,1:b_},operation=op).outputs[0]; e=m2('ADD',m2('MULTIPLY',nz12(n,g,7.,8.,.72,21.),.26),m2('MULTIPLY',nz12(n,M_((9.,9.,2.)),1.,4.,.6,23.),.16)); su=ra12(n,m2('ADD',z,e),-.765,-.785); giu=ra12(n,m2('ADD',m2('ADD',z,e),m2('MULTIPLY',x,-1.35)),-1.045,-1.020); q=m2('MULTIPLY',su,giu); w_=nz12(n,g,20.,7.,.7,25.); q=m2('MULTIPLY',q,ra12(n,w_,.28,.42)); sg=nz12(n,M_((24.,24.,2.6)),1.,5.,.65,27.); q=m2('MULTIPLY',q,ra12(n,m2('ADD',sg,m2('MULTIPLY',w_,.35)),.50,.68,.22,1.)); col=mx12(n,q,col,mx12(n,ra12(n,m2('ADD',m2('MULTIPLY',w_,.5),m2('MULTIPLY',sg,.5)),.38,.64),(.36,.35,.325),(.72,.715,.685))); me_=mf12(n,q,me_,0.); ru=mf12(n,q,ru,.93); h=m2('ADD',m2('MULTIPLY',h,.45),m2('MULTIPLY',q,m2('ADD',.9,m2('MULTIPLY',w_,1.1))))
        n.su('Base Color',col); n.su('Metallic',me_); n.su('Roughness',ru); n.su('Normal',n('ShaderNodeBump',{'Height':h,'Strength':.55 if calcare else .32,'Distance':.016 if calcare else .010}).outputs[0])
    return mate12('rame12c' if calcare else 'rame12',fa)
def stagno12():
    def fa(n,g): a=nz12(n,g,14.,5.,.6); n.su('Base Color',mx12(n,ra12(n,a,.35,.65),(.17,.168,.16),(.47,.465,.45))); n.su('Metallic',.85); n.su('Roughness',mf12(n,a,.30,.62)); n.su('Normal',n('ShaderNodeBump',{'Height':a,'Strength':.6,'Distance':.02}).outputs[0])
    return mate12('stagno12',fa)
def bruno12(nome='bruno12',a=(.026,.022,.017),b=(.070,.059,.043),c=(.175,.143,.092),ru=(.46,.72)):
    def fa(n,g):
        u,v,w=nz12(n,g,3.2,6.,.6),nz12(n,g,11.,7.,.66,4.),nz12(n,g,60.,3.,.6,8.); e=n('ShaderNodeNewGeometry').outputs['Pointiness']; k=mx12(n,ra12(n,u,.33,.68),a,b); k=mx12(n,ra12(n,e,.515,.56,0,.85),k,c); k=mx12(n,ra12(n,v,.60,.76,0,.55),k,c); k=mx12(n,ra12(n,v,.36,.24,0,.9),k,(.022,.018,.014)); d=ra12(n,nz12(n,g,5.5,8.,.7,15.),.60,.72,0,.55); k=mx12(n,d,k,(.30,.285,.255))
        n.su('Base Color',k); n.su('Metallic',mf12(n,d,.88,.10)); n.su('Roughness',mf12(n,ra12(n,v,.3,.7),ru[1],ru[0])); n.su('Normal',n('ShaderNodeBump',{'Height':mf12(n,.45,w,v),'Strength':.42,'Distance':.014}).outputs[0])
    return mate12(nome,fa)
def chiaro12(nome='ottone12',fuso=True):
    def fa(n,g):
        a,b=nz12(n,g,4.,3.,.5),nz12(n,g,95. if fuso else 30.,3.,.6,5.); n.su('Base Color',mx12(n,ra12(n,a,.3,.7),(.40,.305,.165),(.55,.435,.250)) if fuso else (.72,.53,.24,1)); n.su('Metallic',1.); n.su('Roughness',mf12(n,b,.40,.56) if fuso else .22); n.su('Normal',n('ShaderNodeBump',{'Height':b,'Strength':.38 if fuso else .05,'Distance':.008}).outputs[0])
    return mate12(nome,fa)
def nero12(nome,vecchio):
    def fa(n,g): a,b=nz12(n,g,5.,6.,.65),nz12(n,g,70.,3.,.6,2.); n.su('Base Color',mx12(n,ra12(n,a,.45,.72),(.017,.017,.017),(.070,.064,.055)) if vecchio else (.017,.018,.022,1)); n.su('Roughness',mf12(n,a,.55,.85) if vecchio else mf12(n,a,.27,.40)); n.su('Specular IOR Level',.35 if vecchio else .5); n.su('Normal',n('ShaderNodeBump',{'Height':b,'Strength':.25,'Distance':.006}).outputs[0])
    return mate12(nome,fa)
def gomma12(vecchia): return mate12('gommav12' if vecchia else 'gomman12',lambda n,g: (n.su('Base Color',mx12(n,ra12(n,nz12(n,g,22.,7.,.7),.56,.72,0,.75),(.0125,.0120,.0115),(.095,.075,.055)) if vecchia else (.016,.016,.017,1)),n.su('Roughness',.66 if vecchia else .52),n.su('Normal',n('ShaderNodeBump',{'Height':nz12(n,g,30.,6.,.7),'Strength':.6 if vecchia else .1,'Distance':.02}).outputs[0])))
def tinta12(nome,c,r=.5,m=0.,macchie=0.): return mate12(nome,lambda n,g: (n.su('Base Color',mx12(n,ra12(n,nz12(n,g,9.,7.,.7),.52,.72,0,macchie),tuple(c),(.10,.075,.05)) if macchie else (*c,1)),n.su('Roughness',r),n.su('Metallic',m),n.su('Normal',n('ShaderNodeBump',{'Height':nz12(n,g,22.,5.,.6),'Strength':.2,'Distance':.01}).outputs[0])))
def calce12(): return mate12('calce12',lambda n,g: (n.su('Base Color',mx12(n,ra12(n,nz12(n,g,8.,6.,.7),.3,.7),(.58,.575,.55),(.86,.86,.84))),n.su('Roughness',.92),n.su('Normal',n('ShaderNodeBump',{'Height':nz12(n,g,26.,7.,.7),'Strength':.9,'Distance':.03}).outputs[0])))
# ---------------------------------------------------------------- i muri: intonaco bianco tirato male, con gobbe, colpi di frattazzo, crepe, colature, macchie nere e l'angolo sporco
PX12=24; LU12,V012,V112=50.,-31.,31.
def _rum12(h,w,cel,r,ax=1.,ay=1.): gh,gw=max(2,int(h/(cel*PX12*ay))+3),max(2,int(w/(cel*PX12*ax))+3); return cv2.resize(r.normal(0,1,(gh,gw)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def disegno12(quale,buchi):
    r=np.random.default_rng(12 if quale=='sx' else 31); w,h=int(LU12*PX12),int((V112-V012)*PX12); U,V=np.meshgrid((np.arange(w)+.5)/PX12,V012+(np.arange(h)+.5)/PX12); H=.30*_rum12(h,w,17,r)+.15*_rum12(h,w,7.5,r)+.036*_rum12(h,w,3.2,r)+.006*_rum12(h,w,1.2,r); z=np.zeros((h,w),np.float32)
    for _ in range(6): a=r.uniform(-35,55); q=max(h,w)*3//2; n_=_rum12(q,q,1.,r,15.,2.6); M=cv2.getRotationMatrix2D((q/2,q/2),a,1.); n_=cv2.warpAffine(n_,M,(q,q),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)[(q-h)//2:(q-h)//2+h,(q-w)//2:(q-w)//2+w]; ma=np.clip(_rum12(h,w,8,r)*1.3-.35,0,1); z+=(np.exp(-(n_/.055)**2)+.35*np.clip(n_*3,0,1))*ma
    H+=.015*z; gr=r.normal(0,1,(h,w)).astype(np.float32); H+=.0030*cv2.GaussianBlur(gr,(0,0),1.1)*2.2+.0060*_rum12(h,w,.15,r)+.0050*_rum12(h,w,.32,r); a=_rum12(h,w,13,r); b=_rum12(h,w,4,r); C=np.stack([np.full((h,w),c,np.float32) for c in (.735,.725,.690)],-1); C*=(1+.050*np.clip(a,-2,2)+.022*np.clip(b,-2,2))[...,None]; gi=np.clip(_rum12(h,w,16,r)-.3,0,1.5)[...,None]; C*=1-gi*np.array([.05,.075,.15],np.float32); so=np.clip(z,-1.2,1.6)[...,None]*.016; C*=1+so
    L=np.zeros((h,w),np.float32); D=np.zeros((h,w),np.float32); pt=lambda u,v: (int(u*PX12*8),int((v-V012)*PX12*8))
    def riga(I,P,s,c): cv2.polylines(I,[np.array([pt(*p) for p in P],np.int32)],False,float(c),s,cv2.LINE_AA,3)
    def storta(u,v,g,l,k=.22,p=.45): P=[(u,v)]; [P.append((P[-1][0]+math.cos(g)*p,P[-1][1]+math.sin(g)*p)) or (g:=g+r.normal(0,k)) for _ in range(int(l/p))]; return P
    for _ in range(13): riga(D,storta(r.uniform(1,LU12-4),r.uniform(-24,28),math.pi/2*r.choice([-1,1])+r.normal(0,.3),r.uniform(2,11)),1,r.uniform(.35,1.))
    for _ in range(20): riga(L,storta(r.uniform(1,LU12-4),r.uniform(-28,28),r.uniform(0,6.28),r.uniform(1,7),.05),1,r.uniform(.3,1.))
    for _ in range(9): u=r.uniform(2,LU12-6); v=r.uniform(-8,26); l=r.uniform(3,12); riga(L,[(u+.05*math.sin(q*2.1),v-l*q/8) for q in range(9)],int(r.integers(2,5)),.8)
    BU=np.zeros((h,w),np.float32); [cv2.circle(BU,(int(r.uniform(0,w)),int(r.uniform(0,h))),int(r.choice([1,1,2,2,3])),float(r.uniform(.3,1)),-1,cv2.LINE_AA) for _ in range(260)]; H-=.050*cv2.GaussianBlur(BU,(0,0),.9); C*=(1-.30*cv2.GaussianBlur(BU,(0,0),.8))[...,None]
    D=cv2.GaussianBlur(D,(0,0),.7); L=cv2.GaussianBlur(L,(0,0),.9); H+=-.055*D+.045*L; C*=(1-.55*D+.05*L)[...,None]; S=np.zeros((h,w),np.float32)
    for cu,cv_,n_,sp in (((9.5,-14.5,16,1.1),(15.5,-9.5,9,.8),(21.,-17.5,14,1.6),(12.5,7.,5,1.0),(27.,3.,6,1.5)) if quale=='dx' else ((12.,-19.,12,1.5),(24.,-6.,7,1.4),(33.,10.,8,1.8))):
        for _ in range(n_): u,v=cu+r.normal(0,sp),cv_+r.normal(0,sp); cv2.ellipse(S,(pt(u,v),(2*r.uniform(.03,.24)*PX12*8*np.array([1,.45+.5*r.random()])).tolist(),r.uniform(0,180)) if False else (pt(u,v)[0]//8,pt(u,v)[1]//8),(max(1,int(r.uniform(.04,.26)*PX12)),max(1,int(r.uniform(.03,.13)*PX12))),r.uniform(0,180),0,360,float(r.uniform(.5,1)),-1,cv2.LINE_AA)
    for mu,mv,mr in (((17.5,-13.2,.62),(11.8,-17.6,.42),(26.,-15.5,.5),(8.6,11.5,.30)) if quale=='dx' else ((17.,-16.5,.45),(29.,-19.,.55))):
        for _ in range(26): cv2.ellipse(S,(pt(mu+r.normal(0,mr*.75),mv+r.normal(0,mr*.6))[0]//8,pt(mu,mv+r.normal(0,mr*.6))[1]//8),(max(1,int(mr*r.uniform(.10,.5)*PX12)),max(1,int(mr*r.uniform(.05,.24)*PX12))),r.uniform(0,180),0,360,float(r.uniform(.35,.95)),-1,cv2.LINE_AA)
    for _ in range(150): cv2.circle(S,(int(r.uniform(0,w)),int(r.uniform(0,h))),int(r.choice([1,1,1,2])),float(r.uniform(.25,.8)),-1,cv2.LINE_AA)
    S=cv2.GaussianBlur(S,(0,0),.9)*(.72+.28*np.clip(_rum12(h,w,.3,r)+.4,0,1)); C=C*(1-S[...,None]*.93)+np.array([.030,.026,.022],np.float32)*S[...,None]*.93; H-=.03*S
    rv=lambda c: cv2.resize(r.normal(0,1,(int((V112-V012)/c)+3,1)).astype(np.float32),(1,h),interpolation=cv2.INTER_CUBIC); la=np.clip(.26+.15*rv(1.1)+.09*rv(.35),.03,.7); sp=np.clip(1.25-U/la,0,1); pu=np.clip(rv(.42)*1.7-.45,0,1)*np.clip(1.4-U/np.clip(.26+.13*rv(.5),.06,.7),0,1); C=C*(1-sp[...,None]*np.array([.46,.53,.64],np.float32)); C=C*(1-pu[...,None]*.92)+np.array([.028,.023,.018],np.float32)*pu[...,None]*.92; H+=.10*np.clip(1-U/.8,0,1)*rv(.8)-.10*pu; al=np.clip(1-U/7.,0,1)[...,None]**2*(.5+.5*np.clip(_rum12(h,w,6,r),0,1))[...,None]; C*=1-al*np.array([.10,.13,.20],np.float32)
    fo=np.clip((-13.-V)/14.,0,1)[...,None]*(.6+.4*np.clip(_rum12(h,w,8,r),0,1))[...,None]; C*=1-fo*np.array([.14,.17,.25],np.float32)
    for (bu,bv,rb,col) in buchi:
        d=np.hypot(U-bu,V-bv); an=np.arctan2(V-bv,U-bu); o1=onda12(int(bv*3)+70,6); bo=rb*(1+.16*np.vectorize(o1)(an,0*an)) if False else rb*(1+.15*np.sin(3*an+1)+.09*np.sin(7*an+2.)+.05*np.sin(13*an)); k=np.clip((bo-d)/.22,0,1); f=np.clip(1-(d-bo)/1.5,0,1)*(d>bo); H+=-.75*k+.10*f*(1+.8*_rum12(h,w,.5,r)); C=C*(1-k[...,None]*.80); q=np.clip(1-np.abs(d-bo-.12)/.22,0,1)*np.clip(_rum12(h,w,.35,r)+.7,0,1); C=C*(1-q[...,None]*.7)+np.array([.86,.855,.83],np.float32)*q[...,None]*.7
        if col is not None: q=np.clip(1-np.abs(d-bo+.1)/.55,0,1)*np.clip(_rum12(h,w,.45,r)*1.2+.35,0,1); C=C*(1-q[...,None]*.8)+np.array(col,np.float32)*q[...,None]*.8
    return np.clip(C,.012,.92).astype(np.float32),H.astype(np.float32)
_MU12={}
def muro12(quale,buchi=()):
    if quale not in _MU12: _MU12[quale]=disegno12(quale,buchi)
    C,H=_MU12[quale]; h,w=H.shape; du,nn=(ND12,NS12) if quale=='sx' else (NS12,ND12); nu,nv=int(LU12/.25),int((V112-V012)/.25); Hb=cv2.GaussianBlur(H,(0,0),PX12*.16)*np.clip((np.arange(w)+.5)/PX12/1.6,0,1)[None]**.7; uu=np.linspace(0,LU12,nu+1); vv=np.linspace(V012,V112,nv+1); iu=np.clip((uu*PX12).astype(int),0,w-1); iv=np.clip(((vv-V012)*PX12).astype(int),0,h-1); X=ANG12+np.where(uu<.01,-.25,uu)[None,:,None]*du+vv[:,None,None]*np.array([0,1.,0])+Hb[iv][:,iu][...,None]*nn; V=X.reshape(-1,3); I=np.arange((nu+1)*(nv+1)).reshape(nv+1,nu+1); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); F=F if quale=='sx' and False else F
    me=bpy.data.meshes.new('muro12'+quale); me.from_pydata((np.c_[V[:,0],-V[:,2],V[:,1]]*K).tolist(),[],F.tolist()); me.update(); o=bpy.data.objects.new('muro12'+quale,me); bpy.context.scene.collection.objects.link(o); o['nome']='muro'; me.polygons.foreach_set('use_smooth',[True]*len(F)); n0=np.array(me.polygons[len(F)//2].normal); nw=np.array([nn[0],-nn[2],nn[1]]); n0@nw<0 and me.flip_normals(); L=me.uv_layers.new(name='UVMap'); li=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',li); uv=np.stack(np.meshgrid(uu/LU12,(vv-V012)/(V112-V012)),-1).reshape(-1,2)[li]; L.data.foreach_set('uv',uv.astype(np.float32).ravel())
    def img(nome,A,col): i=bpy.data.images.new(nome,w,h,float_buffer=True); i.colorspace_settings.name='Linear Rec.709' if col else 'Non-Color'; B=np.ones((h,w,4),np.float32); B[...,:3]=A if col else A[...,None]; i.pixels.foreach_set(B.ravel()); i.update(); i.pack(); return i
    fi=H-Hb; m,n=mat('muro12'+quale,r=.82,spec=.25); t=n('ShaderNodeTexCoord').outputs['UV']; c=n('ShaderNodeTexImage',{'Vector':t}); c.image=img('col12'+quale,C,True); c.interpolation='Cubic'; b=n('ShaderNodeTexImage',{'Vector':t}); b.image=img('alt12'+quale,np.clip(fi*2+.5,0,1),False); b.interpolation='Cubic'; n.su('Base Color',c.outputs[0]); n.su('Normal',n('ShaderNodeBump',{'Height':b.outputs[0],'Strength':1.,'Distance':.05}).outputs[0]); me.materials.append(m); return o
# ---------------------------------------------------------------- la scena
CAM12=((3.0,1.0,80),(1.6,-1.1,0),40.2)
LUCE12=((-27,27,58),(3,-2,-4))
class Cambio12:
    def __init__(s,vecchio=True,nuovo=False,cam=None):
        s.G={}; s.fissi=[]; cu,st,br,gr=rame12(),stagno12(),bruno12(),bruno12('codolo12',(.150,.108,.044),(.330,.240,.100),(.52,.40,.19),(.30,.52)); s.stanza(cam); par=lambda y: -DL12*NS12+np.array([0,y,0.]); uv=lambda p: float((np.array(p)-ANG12)@ND12)
        s.fissi+=[muro12('sx',((uv(par(YS12)),YS12,1.62,None),(uv(par(YI12)),YI12,1.95,(.42,.13,.10)))),muro12('dx')]

        su=np.array([0,1.,0]); Y=lambda y: np.array([0,y,0.]); arco=lambda c,a,b: [c+RB12*(-a*math.cos(t)-b*math.sin(t))+RB12*(a+b) if False else c+a*RB12*(1-math.sin(t))+b*RB12*(1-math.cos(t)) for t in np.linspace(0,math.pi/2,20)]
        def filo(P,r=1.1,g=1.215,bic=1.5):
            C=[]; R=[]
            for a,b,q in P: n_=max(2,int(np.linalg.norm(b-a)/.5)+1); C+=[a+(b-a)*k for k in np.linspace(0,1,n_)]; R+=[q]*n_
            return C,R
        def gomito(O,a,b,La,Lb,r=1.1,g=1.215,bic=1.5,crosta=None):
            e=.004; C,R=filo([(O+a*La,O+a*(RB12+bic+e),r),(O+a*(RB12+bic),O+a*(RB12+e),g)]); q=arco(O,a,b); C+=q; R+=[g-.012]*len(q); c2,r2=filo([(O+b*(RB12+e),O+b*(RB12+bic),g),(O+b*(RB12+bic+e),O+b*Lb,r)]); C+=c2; R+=r2; return C,R
        C,R=gomito(Y(YS12),-NS12,-su,DL12+1.5,YS12-5.02); s.fissi.append(lungo12('rame12',C,R,cu,'rame'))
        C,R=gomito(Y(YI12),su,-NS12,-YI12-5.02,DL12-3.7); s.fissi.append(lungo12('rame12',C,R,rame12(True),'rame',64))
        for i,(p,d,r0) in enumerate(((Y(YS12)-NS12*(RB12+1.5),-NS12,1.215),(Y(YS12-RB12-1.5),-su,1.215),(Y(6.30),su,1.275),(Y(YI12+RB12+1.5),su,1.215),(Y(-6.30),-su,1.275))): o_=onda12(40+i); s.fissi.append(giro12('stagno12',[(1.02,-.07),(r0-.02,-.07),(r0+.012,-.02),(r0+.005,.03),(1.10+(r0-1.10)*.55,.10),(1.118,.19),(1.105,.26),(1.02,.26)],st,p,d,72,'saldatura',rug=lambda t,l,o_=o_,r0=r0: .020*o_(t,l*3)*min(1.,max(0.,(l+.05)/.12)) if l<.25 else 0.))

        for k in (1,-1): s.fissi.append(giro12('codolo12',[(.95,4.35),(1.46,4.35),(1.50,4.39),(1.50,4.61),(1.46,4.65),(1.30,4.67),(1.275,4.72),(1.275,6.26),(1.25,6.30),(1.106,6.30),(1.106,5.0),(.95,5.0)],gr if k>0 else bruno12('codolob12',(.12,.085,.04),(.27,.19,.085),(.45,.33,.15),(.34,.6)),(0,0,0),(0,k,0),80,'codolo'))

        va=bruno12('valvola12',(.040,.025,.018),(.110,.066,.042),(.250,.170,.092),(.5,.8)); W_=Y(YI12)-NS12*DL12; o_=onda12(77); s.fissi.append(giro12('valvola12',[(0,-1.2),(1.52,-1.2),(1.52,.35),(1.80,.40),(1.98,.52,'e'),(1.98,1.28,'e'),(1.80,1.36),(1.94,1.6),(2.04,2.0),(1.94,2.42),(1.80,2.66),(1.92,2.74,'e'),(1.92,3.62,'e'),(1.78,3.72),(1.36,3.76),(1.30,3.98),(0,3.98)],va,W_,NS12,84,'valvola_sfera',gira=.35,ap=1.80,rug=lambda t,l: .020*o_(t,l*1.4))); s.PL=W_+NS12*2.0; pl=s.PL; s.fissi.append(giro12('stelo12',[(0,1.5),(.86,1.5),(.86,2.55),(.78,2.62),(.74,2.66,'e'),(.74,3.12,'e'),(.40,3.16),(.40,3.34),(0,3.34)],va,pl,(0,-1,0),48,'valvola_sfera',ap=.66))
        ac,gi=tinta12('acciaiol12',(.27,.255,.235),.46,.9,.6),tinta12('giallo12',(.86,.50,.012),.42,0.,.45); P=[(-.9,-3.22),(2.5,-3.22),(3.7,-4.55),(4.6,-4.75),(10.4,-4.75)]; so=[]
        for a_,b_,sp,m_,x0,x1,bo in ((.80,.80,.10,ac,-.9,5.2,.12),(.98,.86,.30,gi,4.55,10.75,.30)):
            X_=np.linspace(x0,x1,40); Yq=np.interp(X_,[p[0] for p in P]+[11.],[p[1] for p in P]+[-4.75]); V=[]; ns=24
            for i,(x,y) in enumerate(zip(X_,Yq)):
                k=min(1.,(x-x0)/bo+.02,(x1-x)/bo+.02); k=math.sqrt(max(0.,1-(1-k)**2)) if k<1 else 1.; la=(a_+(b_-a_)*i/39)*(.55+.45*k); h=sp*(.35+.65*k); V+=[(x,y+h*np.sign(math.sin(t))*abs(math.sin(t))**.55,la*np.sign(math.cos(t))*abs(math.cos(t))**.40) for t in np.linspace(0,2*math.pi,ns,endpoint=False)]
            F=[(i*ns+j,i*ns+(j+1)%ns,(i+1)*ns+(j+1)%ns,(i+1)*ns+j) for i in range(39) for j in range(ns)]+[tuple(range(ns))[::-1],tuple(range(39*ns,40*ns))]; so.append(pezzo12('leva12',V,F,m_,'leva_gialla',.7))
        so.append(giro12('leva12',[(0,3.30),(.62,3.32,'e'),(.62,3.70,'e'),(.30,3.74),(.30,3.92),(0,3.92)],ac,(0,0,0),(0,-1,0),40,'leva_gialla',ap=.55)); s.G['leva']=so; s.leva(0.)

        an=bruno12('dado12',(.021,.017,.013),(.054,.043,.032),(.160,.128,.086),(.42,.66)); s.D={}
        for nome,k in (('sopra',1),('sotto',-1)): f=[(r,k*y,'f') for r,y,_ in fila12(3.06,4.34,RF12,GAS12['passo'])]; pr=[(1.325,k*4.68),(1.325,k*4.92),(1.80,k*4.92),(2.12,k*4.80),(2.12,k*3.12),(1.80,k*3.0),(1.70,k*3.0)]+f+[(1.70,k*4.40),(1.70,k*4.64)]; d_=vite12('dado12',pr,an,dict(GAS12,dentro=True,fase=.5),96); d_['nome']='dado_'+nome; s.spigola(d_,1.85,min(k*3.0,k*4.92),max(k*3.0,k*4.92)); liscio12(d_.data,.5); s.D[nome]=d_; s.dado(nome)
        s.B={}; vecchio and s.riduttore('vecchio'); nuovo and s.riduttore('nuovo'); bpy.context.view_layer.update()
    def spigola(s,o,ap,y0,y1):
        for v in o.data.vertices:
            r=math.hypot(v.co.x,v.co.y)/K
            if r>ap*.985 and y0-1e-3<v.co.z/K<y1+1e-3: t=math.atan2(v.co.y,v.co.x); q=min(r,ap/math.cos(((t+math.pi/6)%(math.pi/3))-math.pi/6))/r; v.co.x*=q; v.co.y*=q
        o.data.update()
    def stanza(s,cam):
        luce_stanza('apartment',330,float(os.environ.get('RIE12','.045')),[]); p,q=LUCE12; l=bpy.data.lights.new('torcia12','SPOT'); l.energy=float(os.environ.get('TOR12','4500')); l.color=(1.,.965,.90); l.shadow_soft_size=.11; l.spot_size=math.radians(66); l.spot_blend=1.; o=bpy.data.objects.new('torcia12',l); o.location=v3(*p); o.rotation_euler=(Vector(v3(*q))-Vector(v3(*p))).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); a,b,c=cam or eval(os.environ.get('CAMT12','CAM12')); cam_cm(a,b,c,9,(0,0,1.))
    def riduttore(s,quale):
        v=quale=='vecchio'; co=bruno12('corpov12',(.031,.027,.020),(.080,.068,.048),(.190,.157,.102),(.48,.72)) if v else chiaro12(); to=co if v else chiaro12('tornito12',False); pa=GAS12['passo']; f0=[(r,y,'f') for r,y,_ in fila12(-4.10,-2.98,RC12,pa)]; f1=[(r,y,'f') for r,y,_ in fila12(2.98,4.10,RC12,pa)]; o=vite12('corpo12',[(.95,-4.15),(1.50,-4.15)]+f0+[(1.50,-2.92),(1.50,-2.74),(1.62,-2.66),(1.66,-2.58),(1.66,-1.80),(1.74,-1.58),(1.90,-1.28),(1.98,-.85),(2.0,0.),(1.98,.85),(1.90,1.28),(1.74,1.58),(1.66,1.80),(1.66,2.58),(1.62,2.66),(1.50,2.74),(1.50,2.92)]+f1+[(1.50,4.15),(.95,4.15)],co,GAS12,96)
        R_=[giro12('t',[(0,.2),(1.42,.2),(1.42,1.55),(1.55,2.0),(2.10,2.75),(2.52,3.02),(2.72,3.16),(2.80,3.30),(2.80,3.86),(2.72,3.98),(2.40,4.02),(0,4.02)],co,(0,0,0),(1,0,0),96),giro12('t',[(0,.3),(1.22,.3),(1.22,2.12),(1.14,2.22),(1.02,2.24),(1.02,2.34),(1.02,2.62,'e'),(.94,2.70),(.42,2.70),(.42,2.50),(0,2.50)],co,(0,-.05,0),(-.88,0,.475),60,ap=.93)]
        A=[(.18+.96*x,1.10*y) for x,y in ((0,1.25),(.62,.45),(.25,.45),(.25,-1.15),(-.25,-1.15),(-.25,.45),(-.62,.45))]; n=len(A); V=[(x,y,z) for z in (1.5,2.085) for x,y in A]; F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]; R_.append(pezzo12('t',V,F,co)); fondi12(o,R_,[giro12('t',[(0,-4.6),(.95,-4.6),(.95,4.6),(0,4.6)],co,(0,0,0),(0,1,0),60)]); o['nome']='riduttore_'+quale; T=[o]
        if not v: me=o.data; me.materials.append(to); [setattr(p,'material_index',1) for p in me.polygons if (abs(p.center.z)/K>2.70 and math.hypot(p.center.x,p.center.y)/K>.9)]
        pl=nero12('calotta'+quale,v); T.append(giro12('calotta12',[(0,4.0),(2.42,4.0),(2.46,4.05),(2.46,4.42),(2.40,4.50),(2.32,4.54),(2.31,4.60,'e'),(2.30,6.2,'e'),(2.27,8.45,'e'),(2.18,8.70,'e'),(1.80,9.62,'e'),(1.66,9.80),(1.05,10.0),(0,10.0)],pl,(0,0,0),(1,0,0),144,'calotta_'+quale,gira=.30,ap=1.97,ang=.42)); T.append(giro12('vite12',[(0,9.8),(.62,10.0,'e'),(.62,10.34,'e'),(.33,10.38),(.33,10.92),(.50,10.94,'e'),(.50,11.38,'e'),(.42,11.44),(0,11.44)],tinta12('ferrov12',(.20,.17,.145),.62,.7,.7) if v else tinta12('ferron12',(.62,.63,.64),.22,1.),(0,0,0),(1,0,0),48,'vite_riduttore',ap=.46))
        go=gomma12(v); o_=onda12(90); T+=[giro12('guarn12',[(.99,4.155),(1.46,4.155),(1.48,4.18),(1.48,4.325),(1.46,4.345),(.99,4.345)],go,(0,0,0),(0,k,0),72,'guarn_'+quale,rug=(lambda t,l: .022*o_(t,l)) if v else None) for k in (1,-1)]; s.B[quale]=T
        if not v: s.cart=s.cartellino(); s.LEG=np.array([10.65,0,0.])
        s.corpo(quale)
    def cartellino(s):
        n,q=5,26; L_=8.6; V=[]
        for z_ in (.012,-.012):
            for i in range(q): y=-1.7-L_*i/(q-1); c=.35*math.sin(i/q*2.6)+.10*math.sin(i*.7); V+=[((j/(n-1)-.5)*2.7,y,c+z_+.10*((j/(n-1)-.5)*2)**2) for j in range(n)]
        m_=q*n; F=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(q-1) for j in range(n-1)]; F+=[tuple(m_+k for k in f[::-1]) for f in F]; b=[*range(n),*[i*n+n-1 for i in range(1,q)],*[(q-1)*n+j for j in range(n-2,-1,-1)],*[i*n for i in range(q-2,0,-1)]]; F+=[(b[i],m_+b[i],m_+b[(i+1)%len(b)],b[(i+1)%len(b)]) for i in range(len(b))]; me_=mate12('carta12',lambda n_,g: None); 
        if not me_.get('fatta'):
            nt=me_.node_tree; me_['fatta']=1; m2,n_=mat('carta12b',r=.7); g=n_('ShaderNodeTexCoord').outputs['Object']; se=n_('ShaderNodeSeparateXYZ',{0:g}); w=n_('ShaderNodeMath',{0:n_('ShaderNodeMath',{0:se.outputs[2],1:38.},operation='MULTIPLY').outputs[0]},operation='FRACT').outputs[0]; r1=ra12(n_,w,.55,.60); no=ra12(n_,nz12(n_,g,46.,2.,.5),.44,.47); k=n_('ShaderNodeMath',{0:r1,1:no},operation='MULTIPLY').outputs[0]; ax=n_('ShaderNodeMath',{0:se.outputs[0]},operation='ABSOLUTE').outputs[0]; k=n_('ShaderNodeMath',{0:k,1:ra12(n_,ax,.112,.106)},operation='MULTIPLY').outputs[0]; n_.su('Base Color',mx12(n_,k,(.70,.735,.68),(.10,.34,.20))); n_.su('Subsurface Weight',.0); me_=m2
        o=pezzo12('cartellino12',V,F,me_,'cartellino',.9); fi=mate12('filo12',lambda n_,g: (n_.su('Base Color',(.75,.74,.70,1)),n_.su('Roughness',.8))); c=lungo12('filoc12',[(0,.36,0),(.30,.20,.10),(.36,-.20,.12),(.12,-.95,.10),(.02,-1.95,.22),(-.12,-1.0,.0),(-.36,-.2,-.10),(-.30,.22,-.06),(0,.37,.0)],[.035]*9,fi,'cartellino',8); return [o,c]
    # ---------- muovere i pezzi
    def faccia(s,quale,giri=0.,m=0): return (1 if quale=='sopra' else -1)*360*giri+60*m
    def leva(s,gradi): a=math.degrees(math.atan2(-NS12[2],NS12[0]))+gradi; M=tra12(*s.PL)@rot12((0,1,0),a); [mette12(o,M) for o in s.G['leva']]; s.gl=gradi; s.ML=M
    def dado(s,quale,giri=0.,quota=None):
        k=1 if quale=='sopra' else -1; q=giri*GAS12['passo'] if quota is None else quota; R=rot12((0,1,0),k*360*giri); M=tra12(0,k*q,0)@R; yl=k*(4.80+q)
        if k<0 and yl<YI12+RB12: M=s._sul_gomito(q)@R
        mette12(s.D[quale],M); return M
    def _sul_gomito(s,q):
        l=(YI12+RB12)-(-4.80-q); a=min(1.15,l/RB12); Oc=np.array([0,YI12+RB12,0.])-NS12*RB12; p=Oc+RB12*(NS12*math.cos(a)-np.array([0,1.,0])*math.sin(a)); l2=l-1.55; b=max(0.,l2/RB12); p2=Oc+RB12*(NS12*math.cos(b)-np.array([0,1.,0])*math.sin(b)) if l2>0 else np.array([0,YI12+RB12-l2,0.]); y=p2-p; y/=np.linalg.norm(y); z=np.cross([1.,0,0],y); z/=np.linalg.norm(z); x=np.cross(y,z); M=np.eye(4); M[:3,:3]=np.c_[x,y,z]; M[:3,3]=p-M[:3,:3]@np.array([0,-4.80,0.]); return M
    FONDO=7.3
    def corpo(s,quale,M=None,dondola=(0.,0.)):
        T=s.B[quale]; via=M is False; M=np.eye(4) if M is None or via else np.array(M,float); [setattr(o,'hide_render',via) for o in T]; [mette12(o,M) for o in T]; s.M=M
        if quale=='nuovo': p=(M@np.r_[s.LEG,1])[:3]; [setattr(o,'hide_render',via) for o in s.cart]; [mette12(o,tra12(*p)@rot12((0,0,1),dondola[0])@rot12((1,0,0),dondola[1])@rot12((0,1,0),18)) for o in s.cart]
    def oggetti(s): return [o for L in s.B.values() for o in L]+(s.cart if 'nuovo' in s.B else [])+list(s.D.values())+s.G['leva']
# ---------------------------------------------------------------- i guanti: maglia nera, palmo gommato, bordo elastico bianco, e sotto l'avambraccio di pelle
class Mano12(_N12['Mano']):
    LUN=(.6,1.7,2.9,4.05,4.20,4.72,4.86,4.92,6.2,7.7,9.8,12.6,16.4,21.,26.,34.); GON=(1.01,.965,.985,1.03,1.115,1.115,1.05,.885,.880,.905,.955,1.03,1.12,1.21,1.27,1.31); NP=1900
    def __init__(s,lato='right',k=.1,**q):
        super().__init__(lato,k,**q); me=s.mo.data; n=len(s.S.V); m=len(s.orlo); A=np.r_[np.zeros(n),np.repeat([.2]*4+[.5]*3+[1.]*9,m)]; me.attributes['manica'].data.foreach_set('value',A.astype(np.float32)); s.piega_braccio=None; s._peli(m); s.scrivi({},np.diag([s.k,s.k,s.k,1.])); V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); me.attributes.new('riposo12','FLOAT_VECTOR','POINT').data.foreach_set('vector',V); lu=np.r_[np.clip((s.S.V[:,1]*100-3.)/3.,0,1)*0,np.repeat(s.LUN,m)]; me.attributes.new('lungo12','FLOAT','POINT').data.foreach_set('value',lu.astype(np.float32)); lat=np.zeros(len(V)//3); lat[n:]=np.tile(s.fi/math.pi,s.anelli); me.attributes.new('giro12','FLOAT','POINT').data.foreach_set('value',np.abs(lat).astype(np.float32))
    def _forma(s,q):
        b=lambda a,w: np.exp(-((((np.degrees(s.fi)-a+180)%360)-180)/w)**2); e=lambda c,w: math.exp(-((q-c)/w)**2); u=lambda a,l: (lambda x: x*x*(3-2*x))(min(1.,max(0.,(q-a)/l)))
        return 1+.105*e(7.4,1.5)*b(128,30)+.040*e(6.4,2.4)*(b(-12,13)+.7*b(16,12))-.030*e(6.6,2.)*b(-60,22)+.115*u(9,9)*b(-78,44)+.080*u(10,9)*b(38,42)+.050*u(11,9)*b(165,42)-.045*u(9,9)*b(118,26)+.008*np.sin(5*s.fi+q)
    def _peli(s,m):
        e=s.S.V[s.orlo]*100; e=e-e.mean(0); e[:,1]=0; e/=np.linalg.norm(e,axis=1)[:,None]; s.fi=np.arctan2(e@s.A,e@s.P); g=np.random.default_rng(12 if s.dx else 21); N=60 if 'RIP' in os.environ else s.NP; q=g.uniform(5.05,33.,N*5); i=g.uniform(0,m,N*5); f=np.interp(i,np.arange(m+1),np.unwrap(np.r_[s.fi,s.fi[0]])); a=np.degrees(np.abs((f+math.pi)%(2*math.pi)-math.pi)); d=.05+.95*np.clip((a-48)/70,0,1)**1.3; d*=.35+.65*np.clip((q-5.)/4.,0,1); ok=np.where(g.random(N*5)<d)[0][:N]; q,i=q[ok],i[ok]; n=len(q); s.ph=dict(q=q,i=i,l=g.uniform(.55,1.55,n),el=np.radians(g.uniform(14,40,n)),lat=g.normal(.35,.30,n),cur=g.normal(0,.28,n),r=g.uniform(.0052,.0088,n)); nt,ns=5,3; V=[(0,0,0)]*(n*nt*ns); b=(np.arange(n)*nt*ns)[:,None]; F=np.concatenate([np.c_[b+t_*ns+j_,b+t_*ns+(j_+1)%ns,b+(t_+1)*ns+(j_+1)%ns,b+(t_+1)*ns+j_] for t_ in range(nt-1) for j_ in range(ns)]); me=bpy.data.meshes.new('peli12'); me.from_pydata(V,[],F.tolist()); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.materials.append(mate12('peli12',lambda n_,g_: (n_.su('Base Color',(.030,.017,.010,1)),n_.su('Roughness',.42),n_.su('Specular IOR Level',.35)))); o=bpy.data.objects.new('peli12',me); bpy.context.scene.collection.objects.link(o); o['nome']='mano'; s.pe=o; s.O.append(o)
    def _pettina(s,C,D_,Tm):
        h=s.ph; Lu=np.array(s.LUN); r=np.clip(np.searchsorted(Lu,h['q'],side='right')-1,0,len(Lu)-2); w=((h['q']-Lu[r])/(Lu[r+1]-Lu[r]))[:,None]; m=D_.shape[1]; i0=np.floor(h['i']).astype(int)%m; i1=(i0+1)%m; v=(h['i']-np.floor(h['i']))[:,None]; X=C[:,None]+D_; P0=(X[r,i0]*(1-v)+X[r,i1]*v)*(1-w)+(X[r+1,i0]*(1-v)+X[r+1,i1]*v)*w; ax=C[r+1]-C[r]; ax/=np.linalg.norm(ax,axis=1)[:,None]; tg=(X[r,i1]-X[r,i0])*(1-w)+(X[r+1,i1]-X[r+1,i0])*w; tg-=ax*(tg*ax).sum(1)[:,None]; tg/=np.linalg.norm(tg,axis=1)[:,None]; no=np.cross(tg,ax); ce=C[r]*(1-w)+C[r+1]*w; no*=np.sign((no*(P0-ce)).sum(1))[:,None]; ul=tg*np.sign((tg@s.A))[:,None]; a=-ax+ul*h['lat'][:,None]; a/=np.linalg.norm(a,axis=1)[:,None]; bi=np.cross(no,a); t=np.linspace(0,1,5)[None,:,None]; l,el=h['l'][:,None,None],h['el'][:,None,None]; Q=P0[:,None]-no[:,None]*.03+a[:,None]*l*np.cos(el)*t+no[:,None]*l*np.sin(el)*(t-.62*t*t)+bi[:,None]*l*h['cur'][:,None,None]*t*t; rr=(h['r'][:,None]*np.array([1.,1.,.9,.65,.25])[None])[:,:,None,None]; an=np.arange(3)*2*math.pi/3; U=bi[:,None,None]*np.cos(an)[None,None,:,None]+no[:,None,None]*np.sin(an)[None,None,:,None]; Z=(Q[:,:,None]+U*rr).reshape(-1,3); Z=(np.c_[Z,np.ones(len(Z))]@Tm.T)[:,:3]; s.pe.data.vertices.foreach_set('co',Z.astype(np.float32).ravel()); s.pe.data.update()
    def _guanto(s,*a):
        m=bpy.data.materials.get('guanto12')
        if m: return m
        m,n=mat('guanto12',r=.7); at=lambda q: n('ShaderNodeAttribute',attribute_name=q).outputs['Fac']; g=n('ShaderNodeAttribute',attribute_name='riposo12').outputs['Vector']; ma=at('manica'); pa=at('palmo'); k=s.k/.1; no=lambda sc,d=5.,r=.6,w=0.: nz12(n,g,sc/k,d,r,w); vo=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':95./k}).outputs[0]; c1=no(9.); c2=no(70.,4.)
        pq=ra12(n,n('ShaderNodeMath',{0:pa,1:n('ShaderNodeMath',{0:c1,1:.30},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0],.58,.66); wa=n('ShaderNodeTexWave',{'Vector':g,'Scale':17./k,'Distortion':.6,'Detail':1.},bands_direction='Z').outputs[1]
        mg=mx12(n,ra12(n,vo,.0,.7),(.0150,.0150,.0165),(.0055,.0055,.0062)); gm=mx12(n,c1,(.0085,.0085,.009),(.019,.019,.020)); gu=mx12(n,pq,mg,gm); bi=mx12(n,no(60.,3.),(.52,.51,.49),(.80,.79,.77)); t,f,w=no(5.5,6.),n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':58./k}).outputs[0],no(26.,5.); pe=mx12(n,ra12(n,t,.30,.70),(.345,.172,.110),(.480,.268,.182)); pe=mx12(n,ra12(n,no(2.2,3.,.5,9.),.42,.75,0,.55),pe,(.40,.158,.108)); pe=mx12(n,ra12(n,no(34.,4.,.6,2.),.50,.72,0,.40),pe,(.30,.130,.080)); la=at('giro12'); pe=mx12(n,ra12(n,la,.42,.12,0,.45),pe,(.56,.335,.245))
        gs=n('ShaderNodeVectorMath',{0:n('ShaderNodeVectorMath',{0:g,1:(1.,.30,1.)},operation='MULTIPLY').outputs[0],1:n('ShaderNodeVectorMath',{0:n('ShaderNodeTexNoise',{'Vector':g,'Scale':5.5/k,'Detail':2.}).outputs[1],1:(.16*k,.05*k,.16*k)},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0]; ve=n('ShaderNodeMapRange',{'Value':n('ShaderNodeTexVoronoi',{'Vector':gs,'Scale':4.0/k},feature='DISTANCE_TO_EDGE').outputs[0],'From Min':.150,'From Max':.0},interpolation_type='SMOOTHERSTEP').outputs[0]; ve=n('ShaderNodeMath',{0:ve,1:n('ShaderNodeMapRange',{'Value':no(3.1,2.,.5,4.),'From Min':.42,'From Max':.66},interpolation_type='SMOOTHERSTEP').outputs[0]},operation='MULTIPLY').outputs[0]; pe=mx12(n,n('ShaderNodeMath',{0:ve,1:.30},operation='MULTIPLY').outputs[0],pe,(.235,.165,.150)); vl=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':11./k}); le=n('ShaderNodeMath',{0:ra12(n,vl.outputs[0],.085,.055),1:ra12(n,n('ShaderNodeSeparateColor',{0:vl.outputs[1]}).outputs[0],.70,.72)},operation='MULTIPLY').outputs[0]; pe=mx12(n,n('ShaderNodeMath',{0:le,1:.62},operation='MULTIPLY').outputs[0],pe,(.16,.070,.042)); q1,q2=ra12(n,ma,.34,.36),ra12(n,ma,.74,.76); n.su('Base Color',mx12(n,q2,mx12(n,q1,gu,bi),pe))
        n.su('Roughness',mf12(n,q2,mf12(n,q1,mf12(n,pq,.93,ra12(n,no(13.,5.,.6,5.),.35,.70,.50,.70)),.9),ra12(n,no(7.,4.,.6,3.),.35,.65,.47,.62))); n.su('Subsurface Weight',mf12(n,q2,0.,.16)); n.su('Subsurface Radius',(.10,.035,.018)); n.su('Sheen Weight',mf12(n,q2,mf12(n,pq,.035,0.),0.)); n.su('Specular IOR Level',mf12(n,q2,mf12(n,pq,.22,.36),.33))
        hm=mf12(n,ra12(n,ma,.08,.16),vo,wa); hg=mf12(n,.45,mf12(n,.5,c1,no(27.,6.,.65,8.)),c2); hp=n('ShaderNodeMath',{0:n('ShaderNodeMath',{0:mf12(n,.5,f,w),1:.30},operation='MULTIPLY').outputs[0],1:n('ShaderNodeMath',{0:ve,1:.44},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0]; b0=n('ShaderNodeBump',{'Height':mf12(n,q2,mf12(n,q1,mf12(n,pq,hm,hg),wa),hp),'Strength':.55,'Distance':.0105*k}); b1=n('ShaderNodeBump',{'Height':no(3.6,4.,.55,3.),'Strength':mf12(n,q2,.5,.10),'Distance':.030*k,'Normal':b0.outputs[0]}); n.su('Normal',b1.outputs[0]); return m
    def scrivi(s,R,T):
        S=s.S; M=S.posa(R); V=S.pelle(M)*100; F=S.F; N=np.zeros_like(V); a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*s.seg; [np.add.at(N,F[:,i],a) for i in range(3)]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; V=V+N*.10; o=V[s.orlo]; c=o.mean(0); ax=np.array([0,1.,0]); d=o-c; d=d-np.outer(d@ax,ax); L=[V]; b_=getattr(s,'piega_braccio',None)
        if b_ is not None: q_=np.linalg.inv(np.array(T)[:3,:3]/s.k)@np.array(b_,float); q_/=np.linalg.norm(q_)
        p_=c.copy(); u0=0.; C_,R_=[],[]; th=np.linspace(0,2*math.pi,len(d),endpoint=False)
        for q,g in zip(s.LUN,s.GON): h=0. if b_ is None else min(1.,max(0.,(q-1.)/9.)); v_=ax*(1-h)+(q_*h if b_ is not None else 0); v_=v_/np.linalg.norm(v_); p_=p_+v_*(q-u0); u0=q; on=s._forma(q) if q>5 else 1+.012*np.sin(5*th+q*3); dd=d*(g*on)[:,None]; dd=dd-np.outer(dd@v_,v_); L.append(p_+dd); C_.append(p_.copy()); R_.append(dd)
        W=np.concatenate(L); W=(np.c_[W,np.ones(len(W))]@np.array(T).T)[:,:3]; s.mo.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); s.mo.data.update(); s._pettina(np.array(C_),np.array(R_),np.array(T,float)); s.M=M; return M
if not getattr(__import__('builtins'),'VESTI_MANO',None): _N12['Mano']=Mano12
def guanto12(lato):
    m=_N12['Man10'](lato,30.); m.via=lambda: [setattr(o,'hide_render',True) for o in m.O]; return m
# ---------------------------------------------------------------- la pinza a pappagallo: ganasce piatte e parallele, che stringono due facce del dado; manici rossi
class Pinza12:
    PE=np.array([3.35,0.,0.])
    def __init__(s):
        cr=tinta12('cromo12',(.36,.36,.365),.27,1.,.45); ro=mate12('manico12',lambda n,g: (n.su('Base Color',mx12(n,ra12(n,nz12(n,g,34.,5.,.7,2.),.52,.74,0,.7),mx12(n,ra12(n,nz12(n,g,7.,5.,.6),.36,.66),(.300,.010,.010),(.105,.006,.006)),(.030,.012,.010))),n.su('Roughness',ra12(n,nz12(n,g,16.,4.,.6),.35,.65,.44,.68)),n.su('Normal',n('ShaderNodeBump',{'Height':nz12(n,g,60.,3.,.6),'Strength':.12,'Distance':.006}).outputs[0]))); fe=tinta12('perno12',(.16,.16,.165),.42,1.,.4); s.A=[]; s.B=[]
        P=[(-2.12,1.865),(-2.16,1.95),(-2.14,2.20),(-1.75,2.55),(-1.0,2.88),(0,3.02),(1.1,2.98),(2.0,2.66),(2.9,1.90),(3.75,.98),(4.6,.12),(5.5,-.52),(6.9,-.98),(6.9,-1.86),(5.6,-1.62),(4.5,-1.02),(3.5,-.22),(2.75,.52),(2.28,1.16),(2.10,1.62),(2.02,1.865)]
        for k,L in ((1,s.A),(-1,s.B)):
            Q=[(a,b*k) for a,b in P]; Q=Q if k>0 else Q[::-1]; n=len(Q); ce=np.mean(Q,0); V=[]; h0,h1=(-.06,.60) if k>0 else (-.60,.06)
            for y,r in ((h0,.0),(h0+.0,.0),(h1,.0),(h1,.0)): pass
            def giro(y,dentro): A_=np.array(Q); d1=np.roll(A_,-1,0)-A_; d0=A_-np.roll(A_,1,0); n1=np.c_[d1[:,1],-d1[:,0]]/np.linalg.norm(d1,axis=1)[:,None]; n0=np.c_[d0[:,1],-d0[:,0]]/np.linalg.norm(d0,axis=1)[:,None]; m_=n1+n0; m_/=np.maximum(np.linalg.norm(m_,axis=1)[:,None],.3); ar=.5*np.sum(A_[:,0]*np.roll(A_[:,1],-1)-np.roll(A_[:,0],-1)*A_[:,1]); m_=m_ if ar>0 else -m_; W_=A_-m_*dentro; return [(a,y,-b) for a,b in W_]
            V=giro(h0,.07)+giro(h0+.07,0.)+giro(h1-.07,0.)+giro(h1,.07); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(3) for j in range(n)]+[tuple(range(n))[::-1],tuple(range(3*n,4*n))]; L.append(pezzo12('pinza12',V,F,cr,'pinza',.5))
            gw=[(-1.95,1.86),(-1.95,2.12),(2.0,2.40),(2.0,1.86)]; gw=[(a,b*k) for a,b in gw]; gw=gw if k>0 else gw[::-1]; oh=(-.58,-.05) if k>0 else (.05,.58); L.append(pezzo12('pinza12',[(a,y,-b) for y in oh for a,b in gw],[(j,(j+1)%4,4+(j+1)%4,4+j) for j in range(4)]+[(3,2,1,0),(4,5,6,7)],cr,'pinza',.4))
            C=np.array([(a,b*k) for a,b in ((6.35,-1.38),(7.4,-1.62),(8.6,-1.86),(10.2,-2.06),(12.2,-2.14),(14.2,-2.03),(16.0,-1.84),(17.2,-1.70),(17.65,-1.66))]); u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; uu=np.linspace(0,u[-1],46); from scipy.interpolate import PchipInterpolator as I_; X=np.c_[I_(u,C[:,0])(uu),I_(u,C[:,1])(uu)]; T=np.gradient(X,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; V=[]; ns=28
            for i,(x,t) in enumerate(zip(X,T)): q=uu[i]/u[-1]; r=(.60+.10*math.exp(-((q-.05)/.05)**2)*1.9-.03*math.sin(q*9))*(math.sqrt(max(0.,1-((q-.955)/.045)**2)) if q>.955 else 1.)*(min(1.,.72+q/.03*.28)); V+=[(x[0]-t[1]*r*.86*math.cos(w),r*1.10*math.sin(w),-(x[1]+t[0]*r*.86*math.cos(w))) for w in np.linspace(0,2*math.pi,ns,endpoint=False)]
            F=[(i*ns+j,i*ns+(j+1)%ns,(i+1)*ns+(j+1)%ns,(i+1)*ns+j) for i in range(45) for j in range(ns)]+[tuple(range(ns))[::-1],tuple(range(45*ns,46*ns))]; L.append(pezzo12('pinza12',V,F,ro,'pinza',.9))
        s.N=[giro12('pinza12',[(0,-.78),(.52,-.78),(.62,-.70),(.62,.70),(.52,.78),(0,.78)],fe,tuple(s.PE),(0,1,0),40,'pinza')]; s.O=s.A+s.B+s.N; s.M=np.eye(4)
    def posa(s,quale,gradi,quota=0.,apre=0.,via=0.,alto=0.,entra=(0,0,0)):
        t=math.radians(gradi); k=1 if quale=='sopra' else -1; a=np.array([math.sin(t),0,math.cos(t)]); y=np.array([0,1.,0]); M=np.eye(4); M[:3,:3]=np.c_[a,y,np.cross(a,y)]; M[:3,3]=np.array([0,k*(3.96+quota)+alto,0])+a*via+np.array(entra,float); return s.metti(M,apre)
    def metti(s,M,apre=0.): s.M=np.array(M,float); Ra,Rb=rot12((0,1,0),-apre,s.PE),rot12((0,1,0),apre,s.PE); [mette12(o,s.M@Ra) for o in s.A]; [mette12(o,s.M@Rb) for o in s.B]; [mette12(o,s.M) for o in s.N]; return s.M
    def manico(s,l=12.5): return (s.M@np.array([l,0,0,1.]))[:3],s.M[:3,0].copy(),s.M[:3,1].copy()
