
if 'Mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals())
# ---------- LE MANI DI QUESTE SCENE: presa a palla (dall'alto) e presa con la punta delle dita (una leva piatta). Si parte da Mano (mani.py): qui si cercano le pieghe che appoggiano le dita al pezzo senza entrarci
from scipy.optimize import least_squares as _ls_sb
_FA_SB=('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal','-tip'); _dB_sb=lambda a: Vector((a[0],-a[2],a[1]))
def pieghe_sb(H,q):
    s=1 if H.dx else -1; R={}
    for f,v in q.items():
        if f=='thumb': R['thumb-metacarpal']=rot4('y',s*v[0])@rot4('x',-v[1])@rot4('z',s*v[2]); R['thumb-phalanx-proximal']=rot4('x',-v[3]); R['thumb-phalanx-distal']=rot4('x',-v[4])
        else: R[f+_FA_SB[0]]=rot4('y',s*v[0])@rot4('x',-v[1]); R[f+_FA_SB[1]]=rot4('x',-v[2]); R[f+_FA_SB[2]]=rot4('x',-v[3])
    return R
def _punti_sb(H,q): M=H.S.posa(pieghe_sb(H,q)); N_=H.S.nomi; return lambda n: M[N_.index(n)][:3,3]*100
def mescola_sb(a,b,k): return {f:tuple(x*(1-k)+y*k for x,y in zip(a[f],b[f])) for f in a}
def _pelle_sb(H,q):
    S=H.S; V=S.pelle(S.posa(pieghe_sb(H,q)))*100; F=S.F; N_=np.zeros_like(V); a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*H.seg; [np.add.at(N_,F[:,i],a) for i in range(3)]; N_/=np.linalg.norm(N_,axis=1)[:,None]+1e-9; j=S.J[np.arange(len(V)),S.W.argmax(1)]; g=np.array([next((f for f in list(DITA)+['thumb'] if n.startswith(f) and ('metacarpal' not in n)),'palmo') for n in S.nomi])[j]; return V+N_*.06,g
def palla_sb(H,r,u0=.6,w0=0.,apre=(9.,2.,-5.,-12.),pol=None,giri=5):
    S=H.S; V=S.V*100; cy,cz=H.mcp+u0,H.zc+w0; w=np.zeros(len(V))
    for k in range(4): np.add.at(w,np.arange(len(V)),S.W[:,k]*np.isin(S.J[:,k],[i for i,n in enumerate(S.nomi) if n=='wrist' or ('metacarpal' in n and 'thumb' not in n)]))
    d2=r*r-(V[:,1]-cy)**2-(V[:,2]-cz)**2; ok=(w>.6)&(d2>0); cv=float((V[ok]@H.P+np.sqrt(d2[ok])).max())+.12; Q={}; piu={f:0. for f in list(DITA)+['thumb']}; tv=np.array(pol if pol is not None else H.P*.35-H.A*.9+np.array([0,-.25,0]),float); tv/=np.linalg.norm(tv)
    for giro in range(giri):
        c=H.P*cv+np.array([0,cy,0])+H.A*cz
        def res(P,T_,pesi):
            L=[]
            for a,b,t,w_ in zip(P,P[1:],T_,pesi):
                for u in (.25,.6,.95): e=float(np.linalg.norm(a+(b-a)*u-c)-(r+t)); L.append(w_*e if e>0 else 5.*e)
            return L
        for f,a0 in zip(DITA,apre):
            T_=[t+piu[f] for t in DITA[f]]; fun=lambda g,f=f,a0=a0,T_=T_: (lambda J: res([J(f+x) for x in _FA_SB],T_,(.12,.8,1.2)))(_punti_sb(H,{f:g}))+[.03*(g[0]-a0),.006*(g[1]-g[2]),.012*(g[3]-.55*g[2])]
            Q[f]=tuple(_ls_sb(fun,Q.get(f,(a0,35.,35.,18.)),bounds=((a0-14,-10,0,0),(a0+14,88,100,62))).x)
        tp=piu['thumb']
        def fp(g): J=_punti_sb(H,{'thumb':g}); P=[J(n) for n in ('thumb-metacarpal','thumb-phalanx-proximal','thumb-phalanx-distal','thumb-tip')]; d=P[3]-c; return res(P[1:],(1.05+tp,.95+tp),(.5,1.3))+res(P[:2],(1.35,),(.0,))+list(1.1*(d/np.linalg.norm(d)-tv))+[.006*v for v in g]
        Q['thumb']=tuple(min((_ls_sb(fp,g0,bounds=((-50,-30,-45,-10,-12),(50,62,45,62,72))) for g0 in ([Q['thumb']] if giro else ((0,10,0,20,20),(20,20,10,20,20),(-20,20,-10,20,20),(10,40,0,10,10)))),key=lambda z:z.cost).x)
        X,g_=_pelle_sb(H,Q); e=np.linalg.norm(X-c,axis=1)-r; m={f:float(e[g_==f].min()) for f in piu}; mp=float(e[g_=='palmo'].min())
        for f in piu: piu[f]+=np.clip(-.05-m[f],-.4,.4)*.8
        cv+=max(-.3,-.05-mp)*.9 if giro<giri-1 else 0.
    H.misura=(mp,m); return c,Q
APERTA_SB={'index-finger':(6,12,14,8),'middle-finger':(1,10,14,8),'ring-finger':(-5,12,16,9),'pinky-finger':(-11,14,18,10),'thumb':(0,-6,0,6,6)}
def mano_sb(lato,gomma=None):
    H=Mano(lato,**(dict(colore=gomma,dorso=gomma) if gomma else {})); H.gialla=bool(gomma);
    if gomma: at=H.mo.data.attributes['manica']; A_=np.empty(len(at.data),np.float32); at.data.foreach_get('value',A_); m=len(H.orlo); A_[len(H.S.V):len(H.S.V)+10*m]=.2; at.data.foreach_set('value',A_)
    H.piega_braccio=None; H.scrivi({},np.diag([H.k,H.k,H.k,1.])); me=H.mo.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); at=me.attributes.new('riposo5','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',V); H.gia=None
    for m in me.materials:
        t=m.node_tree; n=t.nodes.new('ShaderNodeAttribute'); n.attribute_name='riposo5'
        for l in [l for l in t.links if l.from_node.type=='NEW_GEOMETRY' and l.from_socket.name=='Position']: q=l.to_socket; t.links.remove(l); t.links.new(n.outputs['Vector'],q)
        if gomma:
            for x in t.nodes:
                if x.type=='BUMP': x.inputs['Strength'].default_value*=.22
            r=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED'); [t.links.remove(l) for l in list(r.inputs['Roughness'].links)]; r.inputs['Roughness'].default_value=.34
    return H
def _posa_sb(H,q,ch,E,M,braccio,cm=40.):
    b=None if braccio is None else (M.to_3x3().inverted()@_dB_sb(Vector(braccio).normalized())); k=(cm,id(q['R']) if 'R' in q else tuple(sorted((f,tuple(round(x,3) for x in v)) for f,v in q.items())),None if b is None else tuple(round(x,3) for x in b))
    if k!=H.gia:
        Q_=np.linalg.inv(E); T=np.eye(4); T[:3,:3]=Q_*H.k; T[:3,3]=-Q_@np.array(ch)*H.k; H.piega_braccio=None if b is None else tuple(b); H.scrivi(q['R'] if 'R' in q else pieghe_sb(H,q),T); H.gia=k
        me=H.mo.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); m=len(H.S.orlo) if hasattr(H.S,'orlo') else len(H.orlo); x,y=V[-2*m:-m].mean(0),V[-m:].mean(0); d=(y-x)/np.linalg.norm(y-x); V[-m:]+=d*cm*K; me.vertices.foreach_set('co',V.ravel()); me.update()
    H.mo.matrix_world=M
def metti_sb(H,q,ch,cs,dita,palmo,braccio=None):
    p=Vector(palmo).normalized(); d=Vector(dita); d=(d-p*d.dot(p)).normalized(); a=p.cross(d) if H.dx else d.cross(p); M=Matrix([_dB_sb(v) for v in (a,p,d)]).transposed().to_4x4(); M.translation=v3(*cs)
    if M.to_3x3().determinant()<0: M=Matrix([_dB_sb(v) for v in (-a,p,d)]).transposed().to_4x4(); M.translation=v3(*cs); return _posa_sb(H,q,ch,np.c_[-H.A,H.P,H.D],M,braccio)
    return _posa_sb(H,q,ch,np.c_[H.A,H.P,H.D],M,braccio)
def posa_presa_sb(H,q,ch,centro,asse,verso,braccio=None,cm=40.):
    a=-Vector(asse).normalized(); p=-Vector(verso); p=(p-a*p.dot(a)).normalized(); d=a.cross(p) if H.dx else p.cross(a); M=Matrix([_dB_sb(v) for v in (a,p,d)]).transposed().to_4x4(); E=np.c_[H.A,H.P,H.D]
    if M.to_3x3().determinant()<0: M=Matrix([_dB_sb(v) for v in (-a,p,d)]).transposed().to_4x4(); E=np.c_[-H.A,H.P,H.D]
    M.translation=v3(*centro); H.mo.hide_render=False; k={'R':q}; _posa_sb(H,k,ch,E,M,braccio,cm)
def pizzico_sb(H,largo=2.2,uscita=0.,piega=(28.,0.,0.),passo=2.05,tocca=.0,foglio=0.):

    B=np.c_[-H.P,H.A,-H.D]; w=largo/2; t_={'index-finger':.66,'middle-finger':.68,'thumb':.86}; g0=dict(i=(2.,42.,42.,24.),m=(0.,45.,44.,25.),t=(0.,14.,0.,14.,20.))
    def rot(v): v=np.array(v,float); a=np.linalg.norm(v); return np.eye(3) if a<1e-9 else np.array(Matrix.Rotation(a,3,Vector(v/a)))
    r0=np.radians(piega)
    def scomponi(x): return x[:4],x[4:8],x[8:13],x[13:16],rot(np.array(r0)+x[16:19])@B
    def fun(x):
        gi,gm,gt,O,E=scomponi(x); J=_punti_sb(H,{'index-finger':gi,'middle-finger':gm,'thumb':gt}); L=[]
        for n,lato,e2 in (('index-finger',1,-passo/2),('middle-finger',1,passo/2),('thumb',-1,-.25)):
            t=t_[n]; a,b=J(n+'-phalanx-distal'),J(n+'-tip'); p=a+(b-a)*(.62 if lato>0 else .55); q=(p-O)@E; L+=[3*(q[0]-lato*(w+t)),1.2*(q[1]-e2),2*(q[2]-uscita)]; d=((b-a)@E)/np.linalg.norm(b-a); L+=[.5*max(0.,d[2]+.25)]
            e=(b-O)@E; L.append((9 if foglio else 3)*min(0.,lato*e[0]-w-t*(1. if foglio else .8)))
        return L+list(.020*(gi-g0['i']))+list(.020*(gm-g0['m']))+list(.022*(gt-g0['t']))+list(.35*x[16:19])
    x=np.r_[g0['i'],g0['m'],g0['t'],H.P*4.2+np.array([0,H.mcp-5.,0])+H.A*(H.zc-1.6),0,0,0]
    x=_ls_sb(fun,x,max_nfev=200).x; gi,gm,gt,O,E=scomponi(x); q={'index-finger':tuple(gi),'middle-finger':tuple(gm),'thumb':tuple(gt),'ring-finger':(-3.,gm[1]+6,gm[2]+8,gm[3]+4),'pinky-finger':(-7.,gm[1]+8,gm[2]+10,gm[3]+4)}; m={}
    def quanto(f,lato,g): X,g_=_pelle_sb(H,{**q,f:tuple(g)}); Y=(X-O)@E; Y=Y[g_==f]; z=np.exp(-(Y[:,2]/.35)**2); z=np.where((Y[:,2]<0)&(Y[:,2]>-foglio),1.,z); d=lato*Y[:,0]-w; return float((d+1.2*(1-z)).min())
    for f,lato in (('index-finger',1),('middle-finger',1),('thumb',-1)):
        g0_=np.array(q[f]); p0=_punti_sb(H,q)(f+'-tip'); r=_ls_sb(lambda g: [6*(quanto(f,lato,g)-tocca)]+list(.8*((_punti_sb(H,{**q,f:tuple(g)})(f+'-tip')-p0)@E)[1:])+list(.03*(g-g0_)),g0_,diff_step=.02,x_scale=10.,max_nfev=40); q[f]=tuple(r.x); m[f]=quanto(f,lato,r.x)
    H.misura=m; return O,E,q
def metti_lama_sb(H,q,O,E,cs,e1,e2,e3,braccio=None,cm=40.):
    g=-1. if H.dx else 1.; M=Matrix([_dB_sb(Vector(v).normalized()) for v in (g*Vector(e1),e2,e3)]).transposed().to_4x4(); M.translation=v3(*cs); _posa_sb(H,q,O,np.c_[g*E[:,0],E[:,1],E[:,2]],M,braccio,cm)
# ---------- 1. Il rubinetto del serbatoio: la leva rossa prima del flessibile
def leva_rub_sb(S,aperta=1.):
    [bpy.data.objects.remove(o) for o in [o for o in bpy.context.scene.objects if o.get('nome')=='rubinetto_t' and o.name.startswith('leva')]]
    e=bpy.data.objects.new('perno_r5',None); bpy.context.scene.collection.objects.link(e); e.matrix_world=Matrix.Translation(v3(*PL_SB)); l=leva_sb('rubinetto_t'); [setattr(o,'parent',e) for o in l]
    gira=lambda k: setattr(e,'rotation_euler',(0,0,-math.pi/2*(1-k))); gira(aperta); return l,gira
PL_SB=(-92.,YV5+12.2,40.); PS_SB=(63.2,14.8,40.)
def leva_sb(nome):
    l=scatola('leva',(4.4*K,0,0),(1.05,.22,.045),mat('leva_r9',c=(.52,.03,.025),r=.38,coat=.3)[0],.02); l['nome']=nome; d=cil('leva_d',[(.001,.2),(.62,.2),(.72,.28),(.72,.62),(.62,.70),(.001,.70)],mat('acc_l5',c=(.60,.61,.62),m=1.,r=.30)[0],6); d['nome']=nome; return [l,d]
class ManoLevaSB:
    def __init__(s,p,presa=7.5,lato='right',chiuse=False):
        s.p=Vector(p); s.r=presa; s.H=mano_sb(lato); s.pO,s.E,s.q=pizzico_sb(s.H); s.q.update({'ring-finger':(-1.,72.,84.,46.),'pinky-finger':(-3.,74.,86.,46.)} if chiuse else {}); s.a={k:tuple(x+y for x,y in zip(v,dict(thumb=(-4,-16,0,-6,-6)).get(k,(2,-16,-10,-6)))) for k,v in s.q.items()}; s.O=s.H.O
    def posa(s,k,via=0.,apre=0.,b=(.16,.90,.34),da=(.34,.86,.36),b1=None,cm=40.):
        s.H.mo.hide_render=bool(via>95.)
        t=math.pi/2*(1-k); u=Vector((math.cos(t),0,math.sin(t))); w=Vector((math.sin(t),0,-math.cos(t))); b=Matrix.Rotation(-t,3,'Y')@Vector(b) if b1 is None else Vector(b).lerp(Vector(b1),1-k); c=s.p+u*s.r+Vector(da).normalized()*via; metti_lama_sb(s.H,mescola_sb(s.q,s.a,apre),s.pO,s.E,tuple(c),w,u if s.H.dx else -u,(0,1,0),b,cm)
CRU_SB=eval(_evm('CAM5RU','((-96.9,154.8,92.6),(-82.6,99.7,39.3),50,20,(-88,105,42))'))
def tempi_sb(f,T):
    a0,a1,s_,g0,g1,l_,v=T; return sm(fra(f,g0,g1)),1-sm(fra(f,a0,a1))+sm(fra(f,l_,v)),1-sm(fra(f,a1-2,s_))+sm(fra(f,g1+1,l_+2))
@ripresa
def m05_rubinetto():
    S=Serb5(CRU_SB,coperchio=False); S.livello(YC5); S.w.hide_render=True; S.flusso(0,0,0); S.v.braccio(S.v.su_acqua(YC5)); L,gira=leva_rub_sb(S); H=ManoLevaSB(PL_SB)
    def anim(f): g,v,a=tempi_sb(f,(0,11,13,14,32,34,43)); gira(1-g); H.posa(1-g,110*v,a)
    return dict(n=52,anim=anim,camp=12,lastra=64,mobili=L+H.O,mar=.02,fuori_no=('mano','rubinetto_t'))
# ---------- 2. La prova: si spinge giù la palla, e dalla valvola non esce niente
def becco_sb(S):
    o=next(q for q in S.v.C if q.name.startswith('becco9')); V,F=tornio([(r*K,y*K) for r,y in ((.60,-1.95),(.80,-1.95),(.85,-1.90),(.85,-1.55),(.80,-1.48),(.80,.6),(.60,.6))],48,True); me=o.data; m=me.materials[0]; o.data=bpy.data.meshes.new('becco9'); o.data.from_pydata(V,[],F); o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(F)); o.data.set_sharp_from_angle(angle=.7); o.data.update()
class OndeSB:
    def __init__(s,S,n=3): s.S=S; a=48; b=6; s.a,s.b=a,b; s.O=[oggetto('onda',[(0,0,0)]*(a*b),[(i*b+j,i*b+(j+1)%b,((i+1)%a)*b+(j+1)%b,((i+1)%a)*b+j) for i in range(a) for j in range(b)],S.D['ge']) for _ in range(n)]; [o.__setitem__('nome','acqua') for o in s.O]
    def posa(s,f,k,x=XV+3.3,z=40.):
        n=len(s.O); t=np.linspace(0,2*math.pi,s.a,endpoint=False)[:,None]; q=np.linspace(0,2*math.pi,s.b,endpoint=False)[None]
        for i,o in enumerate(s.O):
            u=(f/15.+i/n)%1.; o.hide_render=bool(k<=.05); R_=.9+4.6*u; r=.17*(1-u)**.8*min(1.,k*1.3); X=x+(R_+r*np.cos(q))*np.cos(t); Z=z+(R_+r*np.cos(q))*np.sin(t); y=np.broadcast_to(s.S.y+.6*r*np.sin(q),X.shape); o.data.vertices.foreach_set('co',(np.stack([X,-Z,y],-1)*K).astype(np.float32).ravel()); o.data.update()
class ManoPallaSB:
    def __init__(s,V,lato,sopra=False):
        s.V=V; H=s.H=mano_sb(lato); s.c,s.q=palla_sb(H,RP,.4 if sopra else 1.0,pol=H.P*.42-H.A*.72+np.array([0,.42,0]) if sopra else H.P*.5-H.A*.8+np.array([0,.1,0])); s.O=H.O
        if sopra: s.q.update({'index-finger':(5,14,24,12),'middle-finger':(1,17,27,14),'ring-finger':(-4,17,27,14),'pinky-finger':(-10,14,24,12)})
        s.a=mescola_sb(s.q,APERTA_SB,.85)
    def posa(s,a,N,D,b,sposta=(0,0,0),apre=0.):
        px,py,pz=s.V.p; w=Vector(sposta); s.H.mo.hide_render=bool(w.length>95.); c=Vector((px+LB*math.cos(a),py+LB*math.sin(a),pz))+w; metti_sb(s.H,mescola_sb(s.q,s.a,apre),s.c,tuple(c),D,-Vector(N),b)
CGI_SB=eval(_evm('CAM5GI','((-19,121,146),(-43,87,40),50,13,(-42,90,41))'))
@ripresa
def m05_giu():
    S=Serb5(CGI_SB,coperchio=False,chiuso=True); becco_sb(S); y=85.6; S.livello(y); S.flusso(0,0,0); a0=S.v.su_acqua(y); a1=-.80; H=ManoPallaSB(S.v,'right',True); N=(math.sin(math.radians(22)),math.cos(math.radians(22)),.05)
    def anim(f):
        u=sm(fra(f,19,43)); v=1-sm(fra(f,3,17)); a=a0+(a1-a0)*u; S.v.braccio(a); H.posa(a,N,(-1,.40,-.25),(.64,.74,.22),Vector((.60,.78,.12))*(110*v))
    return dict(n=62,anim=anim,camp=10,lastra=56,mobili=S.v.B+H.O,mar=.03,fuori_no=('mano','palla_gall9','braccio9'))
# ---------- 3. La prova con la mano: si alza la palla
CAL_SB=eval(_evm('CAM5AL','((60,134,236),(-11,84,38),50.5,11,(-20,86,44))'))
def _alza_sb(S,H,a0,u,v,ap):
    a=a0+(.06-a0)*u; S.v.braccio(a); h=math.radians(-8+22*u); H.posa(a,(math.cos(h),math.sin(h),.10),tuple(Matrix.Rotation(math.radians(22*u),3,'Z')@Vector((-.15,-1,-.12))),tuple(Matrix.Rotation(math.radians(10*u),3,'Z')@Vector((.34,.66,.67))),Vector((.30,.86,.42))*(112*v)+Vector((3.6*ap,-.6*ap,0)),ap)
@ripresa
def m05_alza():
    S=Serb5(CAL_SB); becco_sb(S); C0=[o.matrix_world.copy() for o in S.CO]; y=74.; S.livello(y); a0=S.v.su_acqua(y); H=ManoPallaSB(S.v,'left'); W_=OndeSB(S)
    def anim(f):
        c=sm(fra(f,3,22)); M=Matrix.Translation(v3(-30*c*c,70*c,0)); [setattr(o,'matrix_world',M@m) for o,m in zip(S.CO,C0)]; [setattr(o,'hide_render',bool(c>.985)) for o in S.CO]; u=sm(fra(f,34,57)); _alza_sb(S,H,a0,u,1-sm(fra(f,17,29)),1-sm(fra(f,28,34))); k=1.15*max(0,1-u*1.15); S.flusso(f,k,0); W_.posa(f,k)
    return dict(n=70,anim=anim,camp=8,lastra=48,mobili=S.v.B+[S.g1]+W_.O+S.CO+H.O,mar=.03,fuori_no=('mano','palla_gall9','braccio9','coperchio9'))
@ripresa
def m05_alza2():
    S=Serb5(CAL_SB,coperchio=False); becco_sb(S); y=74.; S.livello(y); a0=S.v.su_acqua(y); H=ManoPallaSB(S.v,'left'); W_=OndeSB(S)
    def anim(f): u=sm(fra(f,11,28)); _alza_sb(S,H,a0,u,1-sm(fra(f,.5,8)),1-sm(fra(f,7,11))); k=1.15-.30*u; S.flusso(f,k,0); W_.posa(f,k)
    return dict(n=38,anim=anim,camp=8,lastra=48,mobili=S.v.B+[S.g1]+W_.O+H.O,mar=.03,fuori_no=('mano','palla_gall9','braccio9'))
# ---------- 4. La candeggina: si versa a metà, mentre il serbatoio si riempie: l'acqua che entra la mescola. Rubinetto aperto, bottiglia senza tappo, tenuta in mano
def uscita_sb(chiusa=True):
    for o in bpy.context.scene.objects:
        if o.get('nome')=='uscita5' and o.name.startswith('leva') and o.parent: o.parent.rotation_euler=(0,0,-math.pi/2 if chiusa else 0.)
class FiloSB:
    def __init__(s,m,nome,r=.5,n=36,k=14,apre=.58,mosso=.13): s.r,s.n,s.k,s.ap,s.mo=r,n,k,apre,mosso; s.o=oggetto('filo_sb',[(0,0,0)]*(n*k),[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)],m); s.o['nome']=nome
    def posa(s,f,p,v,fino,forza,testa=1.,coda=0.):
        s.o.hide_render=bool(forza<=.03 or testa-coda<.03)
        if s.o.hide_render: return
        T=(v[1]+math.sqrt(max(0.,v[1]**2+1960*(p[1]-fino))))/980.; t=np.linspace(coda*T,testa*T,s.n)[:,None]; q=np.linspace(0,1,s.n); P=np.array(p,float)+np.array(v,float)*t+np.array([0,-490.,0])*t*t; d=np.array(v,float)+np.array([0,-980.,0])*t; d/=np.linalg.norm(d,axis=1)[:,None]; n1=np.cross(d,(0.,0.,1.) if abs(v[2])<abs(v[1])+abs(v[0]) else (1.,0.,0.)); n1/=np.linalg.norm(n1,axis=1)[:,None]; n2=np.cross(d,n1); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
        R_=s.r*forza**.5*(1+(s.ap-1)*q**.7)*(1+s.mo*np.sin(L*.42-f*1.5)+.55*s.mo*np.sin(L*.95-f*2.7+1)); th=np.arange(s.k)*2*math.pi/s.k; w=1+.8*s.mo*np.sin(3*th[None]+L[:,None]*.3-f*.9); V=P[:,None]+(R_[:,None]*w)[...,None]*(np.cos(th)[None,:,None]*n1[:,None]+np.sin(th)[None,:,None]*n2[:,None]); V=V.reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
CCA_SB=eval(_evm('CAM5CA','((60,142,236),(-11,91,38),50.5,11,(-10,96,42))'))
@ripresa
def m05_candeggina():
    S=Serb5(CCA_SB,coperchio=False); becco_sb(S); S.livello(66.); S.flusso(0,1.,0); S.v.braccio(S.v.su_acqua(66.)); Z=importa('A09',solo=('cas.candeggina',)); O=[o for o in Z.oggetti('cas.candeggina') if o.type=='MESH']
    for o in [o for o in O if o.material_slots and 'blu' in (o.material_slots[0].material.name if o.material_slots[0].material else '')]: o.hide_render=True; O.remove(o)
    bpy.context.view_layer.update(); I=W0.inverted(); c=Vector((1.0,40.6,44.0)); bi=mat('collo_cg',c=(.86,.86,.84),r=.34,coat=.15)[0]; bu=mat('buio_cg',c=(.02,.02,.018),r=.9)[0]
    co=cil('collo_cg',[(1.22,38.7),(1.52,38.7),(1.52,39.0),(1.66,39.15),(1.66,39.32),(1.52,39.45),(1.52,39.75),(1.66,39.9),(1.66,40.05),(1.52,40.2),(1.52,40.5),(1.46,40.6),(1.26,40.6),(1.22,40.5)],bi,48,True); fo=cil('foro_cg',[(.001,39.0),(1.24,39.0)],bu,40); [setattr(o,'matrix_world',Matrix.Translation(v3(c.x,0,c.z))) for o in (co,fo)]; O+=[co,fo]; bpy.context.view_layer.update(); W={o.name:o.matrix_world.copy() for o in O}; [o.__setitem__('nome','candeggina5') for o in O]
    L=FiloSB(S.D['ge'],'candeggina5',.62); H=mano_sb('right',(.78,.50,.03)); q=H.pieghe(4.45,1.,.9); cy,cv,_=H.cil; ch=H.P*cv+np.array([0,cy,0])+H.A*H.zc; W_=OndeSB(S); W2=OndeSB(S)
    def anim(f):
        y=66.+2.*f/78.; S.livello(y); S.v.braccio(S.v.su_acqua(y)); S.flusso(f,1.,0); W2.posa(f,1.); v=1-sm(fra(f,2,13))+sm(fra(f,61,75)); a=math.radians(112)*sm(fra(f,15,27))*(1-sm(fra(f,50,60))); Q=Matrix.Rotation(-a,3,'Z'); b=Vector((-15-26*v,105.6+76*v,41))-Q@Vector((-1.45,-13.4,0)); R_=Matrix.Translation(b)@Q.to_4x4()@Matrix.Translation(-c)
        for o in O: o.matrix_world=W0@R_@I@W[o.name]
        g=R_@Vector((c.x-1.45,27.2,c.z)); posa_presa_sb(H,q,ch,tuple(g),Q@Vector((0,-1,0)),Q@Vector((-1,0,.10)),Vector((-.62,.72,.30)).lerp(Vector((-.10,.95,.28)),min(1.,a/1.6)))
        d=Q@Vector((0,1,0)); lip=b+d*.1+Vector((-abs(d.y)*0-.35,-1.05,0)); on=sm(fra(f,25,28))*(1-sm(fra(f,49,52))); L.posa(f,tuple(lip),(24*d.x,-6,0),y,.95*on,min(1.,max(0.,(f-24.5)/4.)),min(1.,max(0.,(f-50)/4.))); W_.posa(f,on,x=lip.x+4.9,z=41)
    return dict(n=78,anim=anim,camp=8,lastra=48,mobili=O+[L.o,S.g1,S.w]+S.v.B+W_.O+W2.O+H.O,mar=.03,fuori_no=('mano','candeggina5'))
# ---------- 5. La spazzola: cinque passate, da destra a sinistra, sempre dall'alto in basso. Sta lontana dalla palla e dalle pareti di fianco
COL_SB=[(33.,1.5),(15.,.5),(-3.,-.5),(-21.,-2.),(-39.,-4.)]; SU_SB,GIU_SB=57.,13.2
def passata_sb(f,a,b):
    n=len(COL_SB); T=(b-a+5.4)/n; k=min(n-1,max(0,int((f-a)/T))); u=(f-a)/T-k; g=.635
    if u<=g or k==n-1: q=sm(min(1.,max(0.,u/g))) if f>a else 0.; return COL_SB[k][0],SU_SB+(GIU_SB-SU_SB)*(.35*min(1.,max(0.,u/g))+.65*q),0.,COL_SB[k][1],k
    w=(u-g)/(1-g); e=sm(w); (x0,r0),(x1,r1)=COL_SB[k],COL_SB[k+1]; return x0+(x1-x0)*e,GIU_SB+(SU_SB-GIU_SB)*e,4.2*math.sin(math.pi*min(1.,w))**.7,r0+(r1-r0)*e,k
def spazzola_sb():
    O,e=spazzola5(); m=O[2].data.materials[0]; bpy.data.objects.remove(O[2]); t=tubo([v3(0,0,5.4),v3(0,3.2,6.6),v3(0,9,8.2),v3(0,150,31)],.115,20,m,'spz_m'); t['nome']='spazzola5'; t.parent=e; b=cil('spz_b',[(.001,0),(1.9,0),(1.9,2.4),(1.45,3.6),(.001,3.6)],O[0].data.materials[0],28); b['nome']='spazzola5'; b.parent=e; b.matrix_parent_inverse=Matrix.Identity(4); b.matrix_basis=Matrix.Translation(v3(0,.2,4.4))@Vector((0,0,1)).rotation_difference(Vector(v3(0,3.2,1.6)).normalized()).to_matrix().to_4x4(); return [O[0],O[1],t,b],e
class ColaSB:
    def __init__(s,M,a,b):
        s.M=M; s.fs=(a,b); s.T=(b-a+5.4)/len(COL_SB); s.H0=M.H.copy(); X,Y=M.Xp,M.Yp; s.r=np.clip((rum2(X,Y*.10,1.9,21,4)-.40)/.22,0,1)*(.45+.55*rum2(X,Y,3.,22)); s.n=.35+1.25*np.clip(rum2(M.X,M.Z*2.2,4.6,23,4)-.18,0,1); s.sporco=[float(M.A[np.abs(X-x)<12.5].mean()) for x,_ in COL_SB]
        s.piede=np.exp(-np.maximum(0,(M.Z-12.4))/2.3)
    def posa(s,f):
        M=s.M; a,b=s.fs; X,Y=M.Xp,M.Yp; H=s.H0.copy(); m=max(s.sporco)
        for k,(xc,_) in enumerate(COL_SB): t=a+(k+.635)*s.T; q=sm(fra(f,t-4,t+2)); H=H+q*(.5+.9*s.sporco[k]/m)*1.35*s.n*s.piede*np.clip((13.4-np.abs(M.X-xc))/2.,0,1) if q>0 else H
        M.H=H; M.posa(f); x,y,via,g,k=passata_sb(min(f,b),a,b); u=(f-a)/s.T-k
        if a<f<=b and via<.05 and u<=.66:
            d=y-3.0-Y; w=np.clip((12.6-np.abs(X-x))/1.2,0,1)*(d>0)*np.exp(-np.maximum(0,d)/(5.+13.*u))*min(1.,u*4.); q=np.clip((f-M.TP)/2.5,0,1); base=M.A*(1-q); r=np.clip(.35*np.exp(-np.maximum(0,d)/2.2)+s.r*(.55+.6*s.sporco[k]/m),0,1)*w; M.a.data.foreach_set('value',np.clip(base+(1-base)*r,0,1).astype(np.float32).ravel()); M.p.data.update()
CMA_SB=eval(_evm('CAM5MA','((92,146,330),(3,70,38),43,11,(0,64,42))'))
class DueManiSB:
    def __init__(s,r=1.15,s1=50.,s2=72.):
        s.r=[]
        for lato,q,k in (('left',-1,s1),('right',1,s2)): H=mano_sb(lato); g=H.pieghe(r); cy,cv,_=H.cil; s.r.append((H,q,k,g,H.P*cv+np.array([0,cy,0])+H.A*H.zc))
        s.O=[o for H,*_ in s.r for o in H.O]
    def posa(s,p,d,via=False):
        d=Vector(d).normalized()
        for H,q,k,g,ch in s.r:
            posa_presa_sb(H,g,ch,tuple(Vector(p)+d*k),d,(q*.50,.10,-.86),(q*.44,.78,.44),95.); H.mo.hide_render=via
@ripresa
def m05_spazzola():
    a,b=10,84; S=Serb5(CMA_SB,coperchio=False,chiuso=True); S.rs[1](1.); uscita_sb(); S.livello(7.7); S.w.hide_render=True; S.flusso(0,0,0); S.v.braccio(-.80)
    def TP(X,Y):
        T=np.full_like(X,1e9); on=.7*np.sin(X*1.7)+.4*np.sin(X*3.9); bo=.7*np.sin(Y*.55)+.45*np.sin(Y*1.9+1)
        for f in np.arange(a,b+.1,.4):
            x,y,via,g,k=passata_sb(f,a,b)
            if via<.4: r=math.radians(g); u,w=(X-x)*math.cos(r)-(Y-y)*math.sin(r),(Y-y)*math.cos(r)+(X-x)*math.sin(r); T=np.where((u>-12.6+bo)&(u<(12.7-bo if k else 30.))&(np.abs(w)<2.7+.5*on),np.minimum(T,f),T)
        return T
    M=Melma5(TP=TP); O,e=spazzola_sb(); q,liv=acqua_sporca5(S,.62); D=ColaSB(M,a,b); DM=DueManiSB()
    def anim(f):
        v=1-sm(fra(f,1,10)); w=sm(fra(f,85,98)); x,y,via,g,_=passata_sb(min(f,b),a,b); tr=.7*math.sin(f*1.9)*(1 if a<f<b and via<.1 else 0); e.matrix_world=Matrix.Translation(v3(x+.25*tr+2.5*w,y+104*v+110*w,11.75+via+5*min(1.,6*(v+w))))@Matrix.Rotation(math.radians(g),4,'Y'); D.posa(f); liv(9.0+1.3*fra1(f,a,b)); no=bool(v>.985 or w>.985); [setattr(o,'hide_render',no) for o in O]; bpy.context.view_layer.update(); p0,p1=[Vector(in_cm(e.matrix_world@v3(*z))) for z in ((0,9,8.2),(0,150,31))]; DM.posa(p0,p1-p0,no)
    return dict(n=100,anim=anim,camp=8,lastra=48,mobili=O+M.oggetti()+[q]+DM.O,mar=.03,fuori_no=('mano','spazzola5','melma5'))
@ripresa
def m05_aspira():
    a,b=12,70; S=Serb5(CMA_SB,coperchio=False,chiuso=True); S.rs[1](1.); uscita_sb(); S.livello(7.7); S.w.hide_render=True; S.flusso(0,0,0); S.v.braccio(-.80); px=lambda f: -40+84*fra1(f,a,b); TF=lambda X,Z: a+(X+40+3*np.sin(Z*.4))/84*(b-a); M=Melma5(1.15,0.,TF=TF); q,liv=acqua_sporca5(S,.70); ne=mat('asp_n',c=(.03,.03,.033),r=.45)[0]; gr=mat('asp_g',c=(.23,.24,.25),r=.5)[0]; cr=mat('asp_t',c=(.62,.63,.65),m=1.,r=.24)[0]
    B=[scatola('bocca5',(0,0,0),(1.0,3.1,.42),ne,.05),scatola('gomma5a',(.40,0,-.23),(.10,3.1,.10),mat('asp_r',c=(.35,.05,.03),r=.6)[0],.01)]; e=bpy.data.objects.new('asp_c',None); bpy.context.scene.collection.objects.link(e); [setattr(o,'parent',e) or o.__setitem__('nome','tubo_asp5') for o in B]; LT=100.
    t=cil('tubo_r5',[(.001,0),(1.75,0),(1.75,9.),(1.62,9.2),(1.62,48.),(1.95,48.2),(1.95,52.),(1.62,52.2),(1.62,LT-7),(1.95,LT-6.8),(1.95,LT),(.001,LT)],cr,40); t['nome']='tubo_asp5'; T=CavoV([(0,0,0),(1,10,0),(4,30,0),(10,60,5)],1.95,gr,'tubo_asp5',n=24,q=110); T.o['nome']='tubo_asp5'; k_=T.o.data.vertices; w=np.array([1+.10*(1 if (i%3)==0 else 0) for i in range(110)]); DM=DueManiSB(1.72,58.,80.)
    def anim(f):
        v=1-sm(fra(f,2,11))+sm(fra(f,72,84)); x=px(f); u=Vector((0,100*v,0)); p0=Vector((x,11.,35.))+u; d=(Vector((x*.60+3+1.2*math.sin(f*.2),108,55))-Vector((x,11.,35.))).normalized(); e.matrix_world=Matrix.Translation(v3(x,9.9+u.y,35)); t.matrix_world=Matrix.Translation(v3(*(p0-d*1.)))@Vector((0,0,1)).rotation_difference(_dB_sb(d)).to_matrix().to_4x4(); DM.posa(p0,d,bool(v>.985)); c=p0+d*(LT-3)
        T.posa([tuple(c),tuple(c+d*9),tuple(c+d*24+Vector((4,3,2))),tuple(c+Vector((16,62,6)))]); V=np.empty(len(k_)*3,np.float32); k_.foreach_get('co',V); V=V.reshape(110,24,3); m_=V.mean(1,keepdims=True); V=m_+(V-m_)*w[:,None,None]; k_.foreach_set('co',V.ravel().astype(np.float32)); T.o.data.update(); [setattr(o,'hide_render',bool(v>.985)) for o in B+[t,T.o]]; M.posa(f,.02); liv(9.3-1.8*fra1(f,a,b))
    return dict(n=88,anim=anim,camp=8,lastra=48,mobili=B+[t,T.o]+M.oggetti()+[q]+DM.O,mar=.03,fuori_no=('mano','tubo_asp5','melma5'))
# ---------- 6. Si sciacqua: la melma l'ha già presa l'aspiraliquidi. Resta un velo leggero, e il getto lo porta via
class VeloFSB:
    def __init__(s,M,forza,TF):
        xs,zs=np.linspace(-53.4,53.4,140),np.linspace(11.7,ZTA-.3,60); X,Z=np.meshgrid(xs,zs); s.A=forza*np.clip((rum2(X,Z,8.,31,5)-.36)/.30,0,1)*(.55+.6*rum2(X,Z,2.6,32,3)); s.T=TF(X,Z); nz,nx=X.shape; s.o=oggetto('velo_f',[(x*K,-z*K,7.67*K) for x,z in zip(X.ravel(),Z.ravel())],[(j*nx+i,(j+1)*nx+i,(j+1)*nx+i+1,j*nx+i+1) for j in range(nz-1) for i in range(nx-1)],M.p.data.materials[0]); s.o['nome']='melma5'; s.a=s.o.data.attributes.new('copre','FLOAT','POINT'); s.posa(0)
    def posa(s,f): s.a.data.foreach_set('value',(s.A*(1-np.clip((f-s.T)/3.,0,1))).astype(np.float32).ravel()); s.o.data.update()
def presa_acqua_sb(S):
    D=S.D; x,y,z=-108.,YV5+7,9.; o=lungo_(cil('ti_sb',[(1.3,0),(1.95,0),(2.05,.3),(2.05,1.0),(1.8,1.3),(1.8,3.9),(2.05,4.2),(2.05,4.9),(1.95,5.2),(1.3,5.2)],D['ot'],40,True),(x,y,z-2.6),(x,y,z)); g=lungo_(cil('ti_sb',[(.001,0),(1.75,0),(1.85,.3),(1.85,1.2),(1.75,1.5),(.001,1.5)],D['ot'],40),(x,y-1.2,z),(x,y-2.2,z)); t=lungo_(cil('calata_sb',[(.001,0),(1.1,0),(1.1,21.),(.001,21.)],D['zi'],36),(x,y-2.4,z),(x,y-3,z)); t['nome']='tubo_t'; h=lungo_(cil('gomito_sb',[(.001,0),(1.65,0),(1.75,.3),(1.75,3.4),(1.6,3.8),(.001,3.8)],D['ot'],40),(x,y-22.6,z),(x,y-23,z)); [q.__setitem__('nome','rubinetto_g5') for q in (o,g,h)]
    Z=importa('D11',solo=('e.rub','e.vitone','e.manopola')); R0=[q for i in ('e.rub','e.vitone','e.manopola') for q in Z.oggetti(i) if q.type=='MESH']; bpy.context.view_layer.update(); W=[(q,q.matrix_world.copy()) for q in R0]; T=Matrix.Translation(v3(x,y-24.6-62.,z+1.2)); [(setattr(q,'parent',None),setattr(q,'matrix_world',T@m),q.__setitem__('nome','rubinetto_g5')) for q,m in W]; return Vector((x,y-24.6-5.0,z+1.2+11.3))
CSQ_SB=eval(_evm('CAM5SQ','((86,150,350),(-4,60,38),41,11,(-6,60,45))'))
@ripresa
def m05_sciacqua():
    S=Serb5(CSQ_SB,coperchio=False,chiuso=True); S.rs[1](1.); uscita_sb(); S.livello(7.7); S.w.hide_render=True; S.flusso(0,0,0); S.v.braccio(-.80); r0=presa_acqua_sb(S); scarico_sb(S,1.); q,liv=acqua_sporca5(S,.30); e,pe=esce5(S.D,True); e2,pe2=esce5(S.D)
    J=FiloSB(acqua(sporca=.34,nome='getto_sb',tinta=(.88,.94,.96)),'acqua',.50,n=60,apre=1.9,mosso=.10); sp=Spruzzi(46,5,(.10,.26)); ve=mat('gomma_v5',c=(.03,.22,.08),r=.42)[0]; gi=mat('ugello5',c=(.62,.40,.03),r=.4)[0]
    U=cil('ugello5',[(.001,0),(.62,0),(.78,.25),(.86,2.2),(1.18,2.9),(1.30,3.4),(1.30,12.4),(1.12,13.2),(.001,13.2)],gi,36); T=CavoV([(0,0,0),(0,10,5),(5,40,20),(10,60,30)],1.05,ve,'tubo_g5',n=18,q=170); [o.__setitem__('nome','tubo_g5') for o in (U,T.o)]; H=mano_sb('right'); hq=H.pieghe(1.42); cy,cv,_=H.cil; ch=H.P*cv+np.array([0,cy,0])+H.A*H.zc
    def anim(f):
        k=fra1(f,8,76); v=1-sm(fra(f,1,9))+sm(fra(f,78,89)); x=-50+96*k; p=Vector((2+27*sm((k-.5)/.5),92+46*v,56+6*v)); b=30-9*math.sin(k*math.pi*8); d=Vector((x,b,11.8))-p; t=d.length/430.; w=d/t+Vector((0,490*t,0)); on=1. if 9<f<77 else 0.; J.posa(f,tuple(p),tuple(w),b,on,min(1.,max(.05,(f-9)/2.)),min(1.,max(0.,(f-75)/2.))); sp.posa(f,(x,b,13.),on,6.); r=w.normalized(); U.matrix_world=Matrix.Translation(v3(*(p-r*.4)))@Vector((0,0,1)).rotation_difference(_dB_sb(-r)).to_matrix().to_4x4()
        g=p-r*8.2; posa_presa_sb(H,hq,ch,tuple(g),r,(.85,.45,.25),(.42,.80,.42)); e_=p-r*13.2; sg=max(1.5,11-.16*(e_.x+46)-.35*(e_.y-100)); m_=Vector(((e_.x-46)*.5,(e_.y+104.6)*.5-sg,(e_.z+52)*.5)); T.posa([tuple(r0+Vector((0,.8,0))),tuple(r0+Vector((0,-7,.2))),(-104.5,55.5,27),(-95,50.5,37),(-81,60,46),(-66,85,50.5),(-57.6,101.6,51),(-54.3,105.3,51),(-47.5,104.6,52),tuple(m_),tuple(e_-r*11.5+Vector((-6.5,3.2,5))),tuple(e_-r*6.5+Vector((0,-.4,1.5))),tuple(e_)]); c=sm(fra(f,44,56)); h=.75*sm(fra(f,11,20))*(1-.6*sm(fra(f,77,90))); liv(7.6+h if c<.5 else 7.6); S.livello(7.65+h); S.w.hide_render=bool(c<.5); fo=.58*sm(fra(f,13,21))*(1-.35*sm(fra(f,80,91))); pe(f,fo*(1-c)); pe2(f,fo*c)
    return dict(n=92,anim=anim,camp=8,lastra=48,mobili=[J.o,U,T.o,e,e2,q,S.w]+sp.o+H.O,mar=.03,fuori_no=('mano','tubo_g5','melma5'))
# ---------- 7. L'aspiraliquidi: due ganci, la testa con il motore, e il sacco di carta che si toglie prima di aspirare acqua. Misure di uno da venti litri
def carta_sb():
    m,n=mat('carta_sb',c=(.47,.35,.21),r=.88); g=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':1.1,'Detail':7.,'Roughness':.62}); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.32; e[0].color=(.33,.24,.145,1); e[1].position=.66; e[1].color=(.56,.43,.27,1); n.su('Base Color',c.outputs[0]); f=n('ShaderNodeTexNoise',{'Vector':g,'Scale':38.,'Detail':4.}); b=n('ShaderNodeBump',{'Height':f.outputs[0],'Strength':.22,'Distance':.008}); n.su('Normal',b.outputs[0]); return m
def sacco_sb(m,mc,bu):
    nv,nu=64,120; V=[]; vs=np.linspace(0,1,nv); th=np.linspace(0,2*math.pi,nu,endpoint=False); rg=np.random.default_rng(8); X=np.cos(th); Z=np.sin(th); G=[(rg.normal(0,1,3),rg.uniform(0,6.3)) for _ in range(9)]
    for v in vs:
        a=11.5*(.93+.07*math.sin(math.pi*min(1,v*1.25)))*(1-.10*max(0,1-v/.10)**2); c=.30+7.0*sm(v/.22)*(1-sm((v-.55)/.34))*(1.06-.25*v); e=2/2.7; x=a*np.sign(X)*np.abs(X)**e; z=c*np.sign(Z)*np.abs(Z)**e; y=19.*v+0*x
        p=np.stack([x,y,z],-1); d=sum(np.abs(np.sin(p@(k/np.linalg.norm(k))*w+o))*q for (k,o),w,q in zip(G,(.45,.52,.63,.75,.85,.95,1.2,1.4,1.7),(.34,.30,.26,.22,.19,.16,.12,.10,.08)))-1.05; s_=min(1.,c/5.); n_=np.stack([X*.8,0*X,Z],-1); p=p+n_*(d*.95*s_)[:,None]; V.append(p)
    V=np.array(V).reshape(-1,3); F=[(i*nu+j,(i+1)*nu+j,(i+1)*nu+(j+1)%nu,i*nu+(j+1)%nu) for i in range(nv-1) for j in range(nu)]+[tuple(range(nu)),tuple(range((nv-1)*nu,nv*nu))[::-1]]; o=oggetto('sacco',[tuple(v3(*p)) for p in V],F,m); o.data.set_sharp_from_angle(angle=.32); zf=float(V[(np.abs(V[:,0])<4)&(np.abs(V[:,1]-11.5)<4)][:,2].max())
    k=bl('collare_sb',-5.4,5.4,6.8,16.2,zf-.1,zf+.30,mc,.08); g=cil('gomma_sb',[(2.05,0),(2.75,0),(2.75,.22),(2.05,.22)],mat('gomma_v9',c=(.035,.033,.032),r=.55)[0],40,True); lungo_(g,(0,11.5,zf+.28),(0,11.5,zf+1)); h=cil('foro_sb',[(.001,0),(2.1,0)],bu,36); lungo_(h,(0,11.5,zf+.32),(0,11.5,zf+1)); L=[o,k,g,h]; [q.__setitem__('nome','sacco_asp5') for q in L]; return L,zf
class AspiraSB:
    HX,HY,YB=18.3,27.8,18.5
    def __init__(s,x,z):
        ne,n=mat('asp_b',c=(.030,.031,.034),r=.40,spec=.45); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':40.,'Detail':3.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.10,'Distance':.006}); n.su('Normal',b.outputs[0]); gi=mat('asp_gi',c=(.80,.50,.012),r=.33,coat=.2)[0]; gr=mat('asp_gab',c=(.52,.53,.54),r=.5)[0]; bu=mat('buio_asp',c=(.008,.008,.009),r=1.)[0]; go=mat('gomma_v9',c=(.035,.033,.032),r=.55)[0]; s.x,s.z=x,z; V=lambda nome,L: [o.__setitem__('nome',nome) for o in L]
        def giro(nome,P,m,n=96,**k): return cil(nome,P,m,n,**k)
        B=[giro('bidone_sb',[(.001,4.6),(13.4,4.6),(14.5,5.2),(15.0,6.2),(15.5,14.),(15.8,14.2),(15.85,15.),(15.62,15.2),(16.1,25.2),(16.38,25.4),(16.42,26.2),(16.2,26.4),(16.4,29.3),(17.2,29.5),(17.35,29.8),(17.35,31.),(17.15,31.3),(16.5,31.3),(16.25,30.9),(15.5,15.),(14.5,6.8),(13.6,5.7),(.001,5.7)],ne)]
        for i in range(4):
            a=math.radians(45+90*i); r=14.3; c_,s_=math.cos(a),math.sin(a); B.append(scatola('piede_sb',v3(r*c_,3.5,r*s_),(.60,.42,.30),gi,.07,(0,0,-a))); w=giro('ruota_sb',[(.001,-.85),(2.0,-.85),(2.25,-.6),(2.25,.6),(2.0,.85),(.001,.85)],go,36); lungo_(w,(r*1.16*c_,2.25,r*1.16*s_),(r*1.16*c_-s_,2.25,r*1.16*s_+c_)); B.append(w); B.append(scatola('forca_sb',v3(r*1.10*c_,4.75,r*1.10*s_),(.44,.30,.12),ne,.03,(0,0,-a)))
        o=giro('bocca_sb',[(2.45,-.2),(4.5,-.2),(4.6,.3),(4.4,.75),(3.35,.9),(3.2,1.2),(3.2,3.4),(3.05,3.7),(2.45,3.7)],ne,64,chiuso=True); lungo_(o,(0,s.YB,15.7),(0,s.YB,16.7)); d=giro('buco_sb',[(.001,0),(2.46,0)],bu,40); lungo_(d,(0,s.YB,16.6),(0,s.YB,17.6)); i_=giro('attacco_sb',[(1.75,0),(2.0,0),(2.0,2.9),(1.75,2.9)],ne,48,chiuso=True); lungo_(i_,(0,s.YB,15.5),(0,s.YB,14.5)); p=giro('tappo_sb',[(.001,0),(1.9,0),(2.0,.2),(2.0,1.2),(1.8,1.4),(.001,1.4)],ne,10); lungo_(p,(0,8.6,14.9),(0,8.6,15.9)); B+=[o,d,i_,p]
        for q in (1,-1): B+=[bl('orecchio_sb',q*16.1,q*18.9,26.5,28.9,z0,z0+.55,ne,.10) for z0 in (2.45,-3.0)]
        V('bidone_asp5',B); E=lambda: (lambda e: bpy.context.scene.collection.objects.link(e) or e)(bpy.data.objects.new('e_sb',None)); s.eB,s.eT,s.eS=E(),E(),E()
        T=[giro('testa_sb',[(.001,31.6),(17.5,31.6),(17.5,30.3),(17.65,30.1),(17.95,30.1),(18.1,30.35),(18.1,33.),(17.7,34.),(16.6,34.6),(15.9,35.8),(15.3,39.4),(14.0,42.2),(11.2,44.2),(6.,45.2),(.001,45.5)],ne),giro('anello_sb',[(15.75,36.6),(15.95,36.6),(15.90,37.5),(15.68,37.5)],gi,96,chiuso=True)]
        for q in (0,180):
            for i in range(-4,5): a=math.radians(q+i*7.5); T.append(scatola('fessura_sb',v3(14.72*math.cos(a),40.3,14.72*math.sin(a)),(.10,.075,.24),bu,.02,(0,.30,-a)))
        m_=tubo(curva([v3(-7.6,43.2,0),v3(-7.4,49.6,0),v3(-5.6,51.6,0),v3(5.6,51.6,0),v3(7.4,49.6,0),v3(7.6,43.2,0)],.06,.22),.125,28,gi,'manico_sb'); T.append(m_); T.append(scatola('tasto_sb',v3(0,42.6,12.4),(.36,.20,.14),gi,.05,(-.95,0,0)))
        T+=[giro('gabbia_sb',[(6.2,31.6),(7.0,31.6),(7.0,30.9),(6.2,30.9)],gr,64,chiuso=True),giro('gabbia_sb',[(.001,26.8),(6.6,26.8),(6.8,27.0),(6.8,27.5),(.001,27.5)],gr,64),giro('filtro_sb',[(.001,27.4),(5.9,27.4),(5.9,31.7),(.001,31.7)],mat('spugna_sb',c=(.07,.072,.075),r=.95)[0],64)]+[(lambda a: (lambda o: lungo_(o,(6.55*math.cos(a),27.2,6.55*math.sin(a)),(6.55*math.cos(a),28,6.55*math.sin(a))))(giro('gabbia_sb',[(.001,0),(.26,0),(.26,4.2),(.001,4.2)],gr,10)))(2*math.pi*i/18) for i in range(18)]; V('testa_asp5',T)
        P=[(17.75,27.2),(18.3,26.9),(18.9,27.2),(19.15,28.2),(19.15,32.8),(19.6,33.9),(20.4,34.9),(20.2,35.35),(19.5,35.1),(18.7,35.05),(17.7,35.35),(16.95,35.15),(16.95,34.7),(17.75,34.5),(18.35,33.9),(18.4,32.8),(18.4,29.0),(17.8,28.4)]; s.eG=[]; G=[]
        for q in (1,-1): L=[(q*(a-s.HX),b-s.HY) for a,b in P]; L=L if q>0 else L[::-1]; g=estrudi('gancio_sb',L,-2.35,2.35,gi,.05); g.matrix_basis=Matrix.Rotation(-math.pi/2,4,'X'); h=giro('perno_sb',[(.001,-2.95),(.32,-2.95),(.32,2.95),(.001,2.95)],mat('acc_l5',c=(.60,.61,.62),m=1.,r=.30)[0],20); lungo_(h,(0,0,0),(0,0,1)); e=E(); [setattr(o,'parent',e) for o in (g,h)]; s.eG.append(e); G+=[g,h]
        V('ganci_asp5',G); s.S,s.zf=sacco_sb(carta_sb(),mat('cartone_sb',c=(.60,.47,.29),r=.85)[0],bu); bpy.context.view_layer.update()
        for L,e in ((B,s.eB),(T,s.eT),(s.S,s.eS)): [setattr(o,'parent',e) for o in L]
        s.B,s.T,s.G=B,T,G; s.eB.matrix_world=Matrix.Translation(v3(x,0,z)); s.sacco0=(x,s.YB-11.5,z+12.9-s.zf-.3); s.posa()
    def posa(s,g1=0.,g2=0.,testa=(0,0,0),pende=0.,sacco=(0,0,0),lean=0.):
        for e,q,g in zip(s.eG,(1,-1),(g1,g2)): e.matrix_world=Matrix.Translation(v3(s.x+q*s.HX,s.HY,s.z))@Matrix.Rotation(q*math.radians(158*g),4,'Y')
        s.eT.matrix_world=Matrix.Translation(v3(s.x+testa[0],testa[1],s.z+testa[2]))@Matrix.Translation(v3(0,51.6,0))@Matrix.Rotation(math.radians(pende),4,'Y')@Matrix.Translation(-v3(0,51.6,0)); a,b,c=s.sacco0; s.eS.matrix_world=Matrix.Translation(v3(a+sacco[0],b+sacco[1],c+sacco[2]))@Matrix.Rotation(math.radians(lean),4,'X')
CSA_SB=eval(_evm('CAM5SA','((36,132,210),(2,29,85),50,13,(0,28,92))'))
_GAN_SB=dict(g=[1.9, 17.0, 44.9, 39.0, -0.8, 20.5, 48.9, 37.2, -11.5, 49.5, 50.1, 21.1, -8.6, 36.0, 47.7, 26.5, 15.0, 22.4, 12.1, 24.2, 18.3],T=[[-0.0218, 0.9994, -0.0253, 24.8357], [0.9786, 0.0265, 0.2042, 37.6017], [0.2047, -0.0203, -0.9786, 0.0462], [0.0, 0.0, 0.0, 1.0]],go=[56.0, 42.0, 6.0])
def _gancio_sb(A_,q,th):
    g,T,go=np.array(_GAN_SB['g'],float),np.array(_GAN_SB['T'],float),np.array(_GAN_SB['go'],float)+np.array([-6,-30,6.])*th/52; a=math.radians(th); R=np.eye(4); R[:2,:2]=[[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]]; p=np.array([A_.HX,A_.HY,0]); R[:3,3]=p-R[:3,:3]@p; T=R@T
    if q<0: m=np.diag([-1.,1,1,1]); T=m@T@m; go=go*[-1,1,1]
    d=np.array([A_.x,0,A_.z]); T[:3,3]+=d; return g,T,go+d
@ripresa
def m05_sacco():
    cantina(CSA_SB); A_=AspiraSB(-17.,84.); N5=_spazio_chiave(); H1=grana5n(N5['Man10']('left',60.)); H3=grana5n(N5['Man10']('right',60.)); apri=N5['APRE10']; cm=np.array([A_.x,51.6,A_.z]); g1_,T1_=H1.pugno(cm,(1,0,0),(-.10,.80,-.60),1.28); PM_=(g1_,T1_,cm+np.array([-.42,.70,.58])*40); H2=mano_sb('right'); pO,E2,q2=pizzico_sb(H2,.62,foglio=4.); a2={k:tuple(x+y for x,y in zip(v,dict(thumb=(-4,-16,0,-6,-6)).get(k,(2,-16,-10,-6)))) for k,v in q2.items()}; x0,y0,z0=A_.sacco0
    def ang(f): return 52*sm(fra(f,8.6,13.6)),52*sm(fra(f,8.6,13.6))+106*min(1.,max(0.,(f-13.3)/4.4))**1.7
    def anim(f):
        t=sm(fra(f,21,31)); u=sm(fra(f,27,41)); T=(-66*u,14*t+46*u,3*u)
        for H,q,r in ((H3,1,0.),(H1,-1,.7)):
            v=1-sm(fra(f-r,.6,7.4)); k=fra1(f,14.2,20.6) if q<0 else 0.; g,M,go=_gancio_sb(A_,q,ang(f-r)[0]); g=g+apri*.9*(1-sm(fra(f-r,6.4,8.6)))
            if q>0: w=sm(fra(f,14,23)); g=g+apri*.9*sm(fra(f,13,14.6)); v+=w; d=np.array([.80,.42,.42])*74*v
            else: d=np.array([-.80,.42,.42])*74*v
            if k>0: g,M,go=N5['passa10'](k,(g,M,go),PM_,arco=(-4.,6.,7.)); d=np.array(T,float)
            M=M.copy(); M[:3,3]+=d; H.posa(g,M,go+d); via=bool(v>.96 or (q<0 and u>.97)); [setattr(o,'hide_render',via) for o in H.O]
        S=(38*sm(fra(f,53,65)),28*sm(fra(f,47,56))-35*sm(fra(f,61,71)),-3.*sm(fra(f,44,48))-6*sm(fra(f,55,68))); A_.posa(min(1.,ang(f)[1]/158),min(1.,ang(f-.7)[1]/158),T,0.,S,0.); v=1-sm(fra(f,33,42))+sm(fra(f,73,81)); ap=1-sm(fra(f,40,44))+sm(fra(f,71,74)); p=Vector((x0+S[0]+.3,y0+S[1]+17.9,z0+S[2]))+Vector((.36,.80,.40))*(112*v); H2.mo.hide_render=bool(v>.9); metti_lama_sb(H2,mescola_sb(q2,a2,ap),pO,E2,tuple(p),(0,0,-1),(1,0,0),(0,1,0),(.30,.84,.42))
    return dict(n=90,anim=anim,camp=10,lastra=60,mobili=A_.T+A_.G+A_.S+H1.O+H2.O+H3.O,mar=.02,fuori_no=('mano','testa_asp5','ganci_asp5','sacco_asp5'))
# ---------- 8. Lo scarico, la vuotata, e l'acqua che se ne va in casa
def leva_corta_sb(nome,lunga):
    L=leva_sb(nome); m=L[0].data.materials[0]; bpy.data.objects.remove(L[0]); l=scatola('leva',((lunga/2-.85)*K,0,0),(lunga*K,.22,.045),m,.02); l['nome']=nome; return [l,L[1]]
def scarico_sb(S,aperta):
    l,_=S.rs; e=l.parent; bpy.data.objects.remove(l); L=leva_corta_sb('scarico5',8.3); [setattr(o,'parent',e) for o in L]; gira=lambda k: setattr(e,'rotation_euler',(0,0,-math.pi/2*(1-k))); gira(aperta); S.rs=(L[0],gira)
    [bpy.data.objects.remove(o) for o in [o for o in bpy.context.scene.objects if o.get('nome')=='scarico_t']]; gh=mat('ghisa_v9',c=(.10,.10,.105),m=.7,r=.50)[0]; bu=mat('buio_sc',c=(.006,.006,.006),r=1.)[0]; x0,x1,z0,z1=65.,83.,31.,49.
    G=[bl('scarico_t',a,b,.12,1.0,c,d,gh,.12) for a,b,c,d in ((x0,x1,z0,z0+1.5),(x0,x1,z1-1.5,z1),(x0,x0+1.5,z0,z1),(x1-1.5,x1,z0,z1),(73.4,74.6,z0,z1))]+[bl('scarico_t',x0+.6,x1-.6,.2,.92,z0+1.5+i*1.84+.62,z0+1.5+i*1.84+1.62,gh,.10) for i in range(8)]+[bl('scarico_t',x0+.5,x1-.5,.02,.14,z0+.5,z1-.5,bu,0)]; [o.__setitem__('nome','scarico_t') for o in G]; h=lungo_(cil('bocca_sc',[(.001,0),(.92,0)],bu,36),(69.53,9.6,40),(70,9.6,40)); h['nome']='scarico5'; return L,gira
def acqua_limpida5():
    m,n=mat('acq5l',c=(.34,.58,.62),r=.05,spec=.6); n.su('Alpha',.14); n.su('Emission Color',(.16,.38,.44,1)); n.b.inputs['Emission Strength'].default_value=.03; return m
@ripresa
def m05_svuota():
    S=Serb5(C5X,coperchio=False,chiuso=True); L,gira=scarico_sb(S,0.); uscita_sb(); M=Melma5(1.2); e,pe=esce5(S.D); S.livello(YC5); S.flusso(0,0,0); S.w.data.materials[0]=acqua_limpida5(); H=ManoLevaSB(PS_SB,5.0,'right',True)
    def anim(f):
        g,v,a=tempi_sb(f,(.5,7.,8.5,9.,17.5,19.,27.)); gira(g); H.posa(g,110*v,a,b=(.12,.88,.46),da=(.22,.84,.50),b1=(.10,.92,.38),cm=110.); k=fra1(f,13,80); y=mix(YC5,8.6,1-(1-k)**1.45); S.livello(y); S.v.braccio(S.v.su_acqua(y)); pe(f,sm(fra(f,11,19))*(1-.75*sm(fra(f,62,85)))); S.w.hide_render=bool(y<8.0)
    return dict(n=90,anim=anim,camp=8,lastra=48,mobili=[S.w,e]+L+S.v.B+M.oggetti()+H.O,mar=.03,fuori_no=('mano','scarico5','palla_gall9','braccio9','melma5'))
CSC_SB=eval(_evm('CAM5SC','((107,64,95),(66.4,11.6,41.2),60,18,(66,14,42))'))
@ripresa
def m05_scarico():
    S=Serb5(CSC_SB,coperchio=False,chiuso=True); L,gira=scarico_sb(S,1.); uscita_sb(); S.livello(7.7); S.w.hide_render=True; S.flusso(0,0,0); S.v.braccio(-.80); e,pe=esce5(S.D); H=ManoLevaSB(PS_SB,5.0,'right',True); area('luce_sc',v3(150,150,165),v3(66,12,42),(6,5),1150,(1,.97,.92))
    def anim(f): g,v,a=tempi_sb(f,(0,10,12,13,30,32,41)); gira(1-g); H.posa(1-g,110*v,a,b=(.12,.88,.46),da=(.22,.84,.50),b1=(.10,.92,.38)); pe(f,.34*(1-sm(fra(f,14,26))))
    return dict(n=50,anim=anim,camp=10,lastra=60,mobili=[e]+L+H.O,mar=.02,fuori_no=('mano','scarico5'))
PALMO_SB=27.6
@ripresa
def m05_cala():
    S=Serb5(C5M,coperchio=False,chiuso=True); S.livello(YC5); S.flusso(0,0,0)
    def anim(f): k=fra1(f,4,60); y=mix(YC5,PALMO_SB,.18*k+.82*sm(k)); S.livello(y); S.v.braccio(S.v.su_acqua(y))
    return dict(n=74,anim=anim,camp=8,lastra=48,mobili=[S.w]+S.v.B,mar=.03,fuori_no=('palla_gall9','braccio9'))
# ---------- 9. Il coperchio con due mani: dritto in su
def stringi_sb(H,q,O,E,fuori,dita=('index-finger','middle-finger','ring-finger','pinky-finger','thumb')):
    m={}
    for f in dita:
        def quanto(g): X,g_=_pelle_sb(H,{**q,f:tuple(g)}); return float(fuori(((X-O)@E)[g_==f]).min())
        g0=np.array(q[f],float); p0=_punti_sb(H,q)(f+'-tip'); r=_ls_sb(lambda g: [8*(quanto(g)-.03)]+list(.5*((_punti_sb(H,{**q,f:tuple(g)})(f+'-tip')-p0)@E)[1:])+list(.03*(g-g0)),g0,diff_step=.02,x_scale=10.,max_nfev=60); x=np.array(r.x)
        if abs(quanto(x)-.03)>.04:
            e_=np.eye(len(x))[1]; F=lambda t: quanto(x+t*e_)-.03; c=[(abs(t),t,t+d) for d in (1,-1) for t in range(0,28*d,d) if F(t)*F(t+d)<=0]
            if c:
                _,t0,t1=min(c); u=F(t0)
                for _ in range(8): tm=(t0+t1)/2; t0,t1=(tm,t1) if F(tm)*u>0 else (t0,tm)
                x=x+(t0+t1)/2*e_
        q[f]=tuple(x); m[f]=round(quanto(x),3)
    X,g_=_pelle_sb(H,q); m['palmo']=round(float(fuori(((X-O)@E)[g_=='palmo']).min()),3); H.misura=m; return q
def scatola_sb(a,b):
    return np.where((a<0)&(b<0),np.maximum(a,b),np.hypot(np.maximum(a,0),np.maximum(b,0)))
def presa_c_sb(H,h,muro=-2.43,sotto=1.6,giri=7,apre=.8):
    w=h/2; N4=('index-finger','middle-finger','ring-finger','pinky-finger'); t_=dict(zip(N4,(.72,.74,.70,.62)),thumb=.92); e2_=dict(zip(N4,(-3.0,-1.0,1.0,2.8)),thumb=-1.6); piu={f:0. for f in t_}; B=np.c_[-H.P,H.A,-H.D]
    def rot(v): v=np.array(v,float); a=np.linalg.norm(v); return np.eye(3) if a<1e-9 else np.array(Matrix.Rotation(a,3,Vector(v/a)))
    def solido(Y): return np.minimum(scatola_sb(np.abs(Y[:,0])-w,Y[:,2]),scatola_sb(sotto-Y[:,0],Y[:,2]-muro))
    def apri(x): q={f:(s_,x[3*i],x[3*i+1],x[3*i+2]) for i,(f,s_) in enumerate(zip(N4,(4.,1.,-3.,-8.)))}; q['thumb']=tuple(x[12:17]); return q,x[17:20],rot(x[20:23])@B
    nat=np.array([25,48,24]*4+[25,10,0,16,22],float); x0=np.r_[nat,H.P*4.+np.array([0,H.mcp-5.5,0])+H.A*H.zc,0,0,-.87]
    def fun(x):
        q,O,E=apri(x); J=_punti_sb(H,q); L=[]
        for f in N4+('thumb',):
            la=-1 if f=='thumb' else 1; r=t_[f]+piu[f]; P=[(J(f+s_)-O)@E for s_ in (('-metacarpal','-phalanx-proximal','-phalanx-distal','-tip') if f=='thumb' else _FA_SB)]; a,b=P[-2:]; p=a+(b-a)*.62; d=(b-a)/np.linalg.norm(b-a); Q=np.array([u*(1-k)+v*k for u,v in zip(P,P[1:]) for k in (.25,.6,.95)]); L+=[3*(p[0]-la*(w+r)),1.2*(p[1]-e2_[f]),1.6*(p[2]+(.95 if la>0 else 1.1))]+list(4*np.minimum(0,solido(Q)-r))+[.8*min(0.,-d[2]-.35)]
        return L+list(.016*(x[:17]-nat))+list(.25*(x[20:23]-x0[20:23]))
    x=_ls_sb(fun,x0,max_nfev=200).x
    for g in range(giri):
        q,O,E=apri(x); X,g_=_pelle_sb(H,q); D=solido((X-O)@E); m={f:round(float(D[g_==f].min()),3) for f in list(t_)+['palmo']}
        if g<giri-1: piu={f:piu[f]+float(np.clip(.03-m[f],-.4,.4))*.8 for f in t_}; x=_ls_sb(fun,x,max_nfev=60).x
    H.misura=m; J=_punti_sb(H,q); a={}
    for f in t_:
        la=-1 if f=='thumb' else 1; k0=[(J(f+s_)-O)@E for s_ in ('-phalanx-distal','-tip')]; a[f]=tuple(_ls_sb(lambda g: list(np.concatenate([((_punti_sb(H,{**q,f:tuple(g)})(f+s_)-O)@E-k-np.array([la*apre,0,.1])) for s_,k in zip(('-phalanx-distal','-tip'),k0)]))+list(.01*(g-np.array(q[f]))),np.array(q[f])).x)
    X,g_=_pelle_sb(H,a); D=solido((X-O)@E); H.aperta_c={f:round(float(D[g_==f].min()),2) for f in t_}; H.punte={f[:3]:[round(float(v),1) for v in (J(f+'-tip')-O)@E] for f in t_}; return O,E,q,a
CCO_SB=eval(_evm('CAM5CO','((78,142,312),(0,76,36),50.5,11,(0,80,45))'))
@ripresa
def m05_coperchio():
    S=Serb5(CCO_SB); becco_sb(S); C0=[o.matrix_world.copy() for o in S.CO]; y=74.; S.livello(y); S.v.braccio(S.v.su_acqua(y)); W_=OndeSB(S); HH=[]
    HR=mano_sb('right'); O,E,g,a=presa_c_sb(HR,6.24); sp_=np.array([-1.,1,1]); HH=[(mano_sb('left'),-1,O*sp_,np.diag(sp_)@E),(HR,1,O,E)]
    def anim(f):
        c=sm(fra(f,16,43)); u=66*c; [setattr(o,'matrix_world',Matrix.Translation(v3(0,u,0))@m) for o,m in zip(S.CO,C0)]; [setattr(o,'hide_render',bool(c>.985)) for o in S.CO]; v=1-sm(fra(f,1,9)); w=1-sm(fra(f,7,12)); ap=1-sm(fra(f,11,15)); S.flusso(f,1.15,0); W_.posa(f,1.15)
        for H,q,O,E in HH: p=Vector((q*57.5,105.6+u,46 if q<0 else 42))+Vector((q*(6.5*w+62*v),18*v,52*v)); H.mo.hide_render=bool(v>.97 or c>.985); metti_lama_sb(H,mescola_sb(g,a,ap),O,E,tuple(p),(0,-1,0),(0,0,1),(q,0,0),(q*.70,.30,.65))
    return dict(n=56,anim=anim,camp=8,lastra=48,mobili=S.CO+[S.g1]+W_.O+HH[0][0].O+HH[1][0].O,mar=.03,fuori_no=('mano','coperchio9'))
# ---------- 10. La retina è stretta? Una mano prova a girarla: le dita scivolano, e lei non si muove
C5RT_SB=eval(_evm('CAM5RT','((88,31,116),(77.2,14.2,41),86,16,(74,15,42.5))'))
@ripresa
def m05_retina2():
    S=Serb5(C5RT_SB); S.livello(YC5); S.flusso(0,0,0); S.v.braccio(S.v.su_acqua(YC5)); area('luce_sc',v3(150,150,165),v3(66,12,42),(6,5),1150,(1,.97,.92)); re5=mat('rete5',c=(.66,.67,.68),m=1.,r=.30)[0]; fa=mat('fasc5',c=(.60,.61,.62),m=1.,r=.28)[0]; F5,gf5,_,_=fascetta5n(131.,fa); gf5(285.); O=[rete_tubo5(2.62,3.2,re5)]+F5; e=bpy.data.objects.new('rete_c',None); bpy.context.scene.collection.objects.link(e); [setattr(o,'parent',e) for o in O if o.parent is None]; [o.__setitem__('nome','retina5') for o in O if o.type=='MESH']; e.matrix_world=Matrix.Translation(v3(74,13.4,40)); scarico_sb(S,0.)
    H=mano_sb('right'); pO,E,q=pizzico_sb(H,5.5,piega=(20.,0.,0.)); q=stringi_sb(H,q,pO,E,lambda Y: np.hypot(Y[:,0],Y[:,2])-np.where(Y[:,1]>.72,-9.,np.where((Y[:,1]<-.55)&(Y[:,1]>-1.65),2.76,np.where(Y[:,1]>-2.6,2.68,2.52))),('index-finger','middle-finger','thumb')); q.update({'ring-finger':(-1.,60.,74.,40.),'pinky-finger':(-3.,62.,78.,42.)}); a={k:tuple(x+y for x,y in zip(v,dict(thumb=(-4,-15,0,-6,-6)).get(k,(2,-15,-10,-6)))) for k,v in q.items()}
    def anim(f):
        v=1-sm(fra(f,1,11))+sm(fra(f,42,52)); ap=1-sm(fra(f,10,14))+sm(fra(f,39,43)); g=math.radians(-11*sm(fra(f,15,21))+22*sm(fra(f,22,30))-11*sm(fra(f,31,37))); R_=Matrix.Rotation(g,3,'Y'); H.mo.hide_render=bool(v>.97); metti_lama_sb(H,mescola_sb(q,a,ap),pO,E,tuple(Vector((74,14.1,40))+Vector((.86,.22,.46))*(60*v)),R_@Vector((0,0,-1)),(0,-1,0),R_@Vector((1,0,0)),R_@Vector((.84,.22,.50)))
    return dict(n=62,anim=anim,camp=10,lastra=60,mobili=H.O,mar=.03,fuori_no=('mano',))
# ---------- 11. Il bidone pieno si svuota nella griglia per terra: due mani lo inclinano, e l'acqua sporca cade fra le fessure
class PienoSB:
    def __init__(s,M,n,V0,m,giri=((13.65,5.75),(14.6,6.8),(15.54,15.),(16.3,31.))):
        k=96; a=np.arange(k)*2*math.pi/k; N_=len(giri); s.P=np.concatenate([np.c_[r*np.cos(a),np.full(k,y),r*np.sin(a)] for r,y in giri]); s.F=[tuple(range(k)),tuple(range((N_-1)*k,N_*k))[::-1]]+[(j*k+i,(j+1)*k+i,(j+1)*k+(i+1)%k,j*k+(i+1)%k) for j in range(N_-1) for i in range(k)]; s.M=M; s.k=k; s.o=bpy.data.objects.new('pieno_sb',bpy.data.meshes.new('pieno_sb')); bpy.context.scene.collection.objects.link(s.o); s.o['nome']='acqua_sp5'; s.o.data.materials.append(m); s.t=np.arange(0,n+1.,1.); s.v=[]; v=V0
        for f in s.t: v=min(v,s.volume(f,s.labbro(f))); s.v.append(v)
        s.v=np.array(s.v); s.q=np.maximum(0,-np.gradient(s.v)); s.qm=max(1e-6,float(s.q.max()))
    def punti(s,f): return np.array([tuple(s.M(f)@Vector(p)) for p in s.P])
    def labbro(s,f): return float(s.punti(f)[-s.k:,1].min())+.25
    def taglia(s,f,h):
        bm=bmesh.new(); V=[bm.verts.new((p[0],-p[2],p[1])) for p in s.punti(f)]; [bm.faces.new([V[i] for i in q]) for q in s.F]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces); r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,h),plane_no=(0,0,1),clear_outer=True); ed=[e for e in r['geom_cut'] if isinstance(e,bmesh.types.BMEdge)]
        if ed: bmesh.ops.holes_fill(bm,edges=ed,sides=0)
        return bm
    def volume(s,f,h): bm=s.taglia(f,h); v=abs(bm.calc_volume()) if len(bm.faces)>3 else 0.; bm.free(); return v
    def posa(s,f):
        v=float(np.interp(f,s.t,s.v)); Y=s.punti(f)[:,1]; a,b=float(Y.min()),min(float(Y.max()),s.labbro(f))
        for _ in range(16): c=(a+b)/2; a,b=(c,b) if s.volume(f,c)<v else (a,c)
        bm=s.taglia(f,(a+b)/2); [setattr(w,'co',w.co*K) for w in bm.verts]; bm.to_mesh(s.o.data); bm.free(); s.o.data.update(); s.o.hide_render=bool(v<60 or len(s.o.data.polygons)<4); return float(np.interp(f,s.t,s.q))/s.qm
def fascia_sb(H,r,u0=2.6,apre=(5.,1.,-4.,-10.),giri=5):
    S=H.S; V=S.V*100; cy=H.mcp+u0; w=np.zeros(len(V))
    for k in range(4): np.add.at(w,np.arange(len(V)),S.W[:,k]*np.isin(S.J[:,k],[i for i,n in enumerate(S.nomi) if n=='wrist' or ('metacarpal' in n and 'thumb' not in n)]))
    d2=r*r-(V[:,1]-cy)**2; ok=(w>.6)&(d2>0)&(np.abs(V[:,1]-cy)<6.); cv=float((V[ok]@H.P+np.sqrt(d2[ok])).max())+.12; Q={}; piu={f:0. for f in list(DITA)+['thumb']}; di=lambda p: math.hypot(float(p@H.P)-cv,p[1]-cy)
    for giro in range(giri):
        def res(P,T_,pesi):
            L=[]
            for a,b,t,w_ in zip(P,P[1:],T_,pesi):
                for u in (.3,.65,1.): e=di(a+(b-a)*u)-(r+t); L.append(w_*e if e>0 else 4.*e)
            return L
        for f,a0 in zip(DITA,apre):
            T_=[t+piu[f] for t in DITA[f]]; fun=lambda g,f=f,a0=a0,T_=T_: (lambda J: res([J(f+x) for x in _FA_SB],T_,(.3,.8,1.2)))(_punti_sb(H,{f:g}))+[.05*(g[0]-a0),.02*(g[1]-g[2]),.03*(g[3]-.6*g[2])]
            Q[f]=tuple(_ls_sb(fun,Q.get(f,(a0,12.,12.,7.)),bounds=((a0-6,-12,0,0),(a0+6,50,60,40))).x)
        tp=piu['thumb']
        def fp(g): J=_punti_sb(H,{'thumb':g}); P=[J(n) for n in ('thumb-metacarpal','thumb-phalanx-proximal','thumb-phalanx-distal','thumb-tip')]; d=P[3]-P[1]; d=d/np.linalg.norm(d); return res(P[1:],(1.05+tp,.95+tp),(.5,1.3))+list(1.5*(d-np.array(H.P*.1-H.A*.80+H.D*.55)/.976))+[.010*v for v in g]
        Q['thumb']=tuple(min((_ls_sb(fp,g0,bounds=((-50,-30,-45,-10,-12),(50,62,45,45,50))) for g0 in ([Q['thumb']] if giro else ((0,0,0,8,8),(20,10,0,10,10),(-20,10,0,10,10)))),key=lambda z:z.cost).x)
        X,g_=_pelle_sb(H,Q); e=np.hypot(X@H.P-cv,X[:,1]-cy)-r; m={f:float(e[g_==f].min()) for f in piu}; mp=float(e[g_=='palmo'].min())
        for f in piu: piu[f]+=np.clip(-.04-m[f],-.4,.4)*.8
        cv+=max(-.3,-.04-mp)*.9 if giro<giri-1 else 0.
    H.misura=(mp,m); return H.P*(cv-r)+np.array([0,cy,0])+H.A*H.zc,Q
def metti_l_sb(H,q,ch,cs,dita,palmo,braccio,cm):
    p=Vector(palmo).normalized(); d=Vector(dita); d=(d-p*d.dot(p)).normalized(); a=p.cross(d) if H.dx else d.cross(p); M=Matrix([_dB_sb(v) for v in (a,p,d)]).transposed().to_4x4(); E=np.c_[H.A,H.P,H.D]
    if M.to_3x3().determinant()<0: M=Matrix([_dB_sb(v) for v in (-a,p,d)]).transposed().to_4x4(); E=np.c_[-H.A,H.P,H.D]
    M.translation=v3(*cs); _posa_sb(H,q,ch,E,M,braccio,cm)
CBI_SB=eval(_evm('CAM5BI','((22,119,206),(85,24.5,46),55.5,13,(80,20,46))'))
@ripresa
def m05_bidone():
    S=Serb5(CBI_SB,coperchio=False,chiuso=True); scarico_sb(S,1.); uscita_sb(); S.livello(7.7); S.w.hide_render=True; S.flusso(0,0,0); S.v.braccio(-.80); area('luce_sc',v3(150,150,165),v3(76,12,42),(6,5),1000,(1,.97,.92)); A_=AspiraSB(0.,0.); [bpy.data.objects.remove(o) for o in A_.T+A_.S]
    for e,q in zip(A_.eG,(1,-1)): e.matrix_world=Matrix.Translation(v3(q*A_.HX,A_.HY,0))@Matrix.Rotation(q*math.radians(48),4,'Y')
    bpy.context.view_layer.update(); O=A_.B+A_.G; giro_=Matrix.Rotation(math.pi/2,4,'Z'); W={o.name:giro_@o.matrix_world.copy() for o in O}; [setattr(o,'parent',None) for o in O]
    LA=Vector((-16.6,31.3,0)); t_=np.arange(-20,120,.25); g_=np.interp(t_,(9,25,44,58,69),(14,43,67,83,91)); p_=np.exp(-(np.arange(-24,25)*.25/2.2)**2); g_=np.convolve(np.r_[np.full(24,14.),g_,np.full(24,91.)],p_/p_.sum(),'valid'); ang=lambda f: float(np.interp(f,t_,g_)); 
    giu_=np.array([(r*math.cos(b),y,0.) for r,y in ((18.9,2.25),(18.6,.7),(17.6,0.),(14.8,0.),(17.4,4.4),(15.,6.2),(13.4,4.6)) for b in np.radians((180,225-180,135))]+[(-11.8-2.3*math.sin(b),2.25-2.3*math.cos(b),0.) for b in np.linspace(-1.6,1.6,9)]+[(-15.2,6.2,0.),(-13.4,4.6,0.)])-np.array(LA)
    def basso(f): a=math.radians(ang(f)); return float((giu_[:,0]*math.sin(a)+giu_[:,1]*math.cos(a)).min())
    def dove(f): k=1-sm(fra(f,2,17)); y=.2-basso(f); return Vector((80.6+7.4*k,21.5+math.log(1+math.exp((y-21.5)*1.2))/1.2,46.6+1.9*k))
    def Mf(f): return Matrix.Translation(dove(f))@Matrix.Rotation(math.radians(ang(f)),4,'Z')@Matrix.Translation(-LA)
    m=mat('sporca_bi',c=(.185,.135,.072),r=.05,spec=.7,coat=.5)[0]; mv=mat('sporca_bv',c=(.27,.205,.12),r=.06,spec=.8)[0]; mv.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.90; P=PienoSB(Mf,78,7300.,m)
    Mv=Mf(46.); al=np.radians(np.linspace(-12.5,12.5,15)); V=VeloD([tuple(Mv@Vector((-16.75*math.cos(a),31.25,16.75*math.sin(a)))) for a in al],[(-36*math.cos(a),3,-42*math.sin(a)) for a in al],mv,fondo=.95,nu=40,nv=26,sp=1.5,stringe=.05,nome='acqua_sp5'); sp=Spruzzi(26,6,(.10,.24),'acqua_sp5')
    HL=mano_sb('left'); cl,ql=fascia_sb(HL,15.85); HR=mano_sb('right'); cr,qr=fascia_sb(HR,2500.); D3=lambda M,v: M.to_3x3()@Vector(v); R_=lambda y: 15.86
    def anim(f):
        M=Mf(f); T=W0@M@W0.inverted()
        for o in O: o.matrix_world=T@W[o.name]
        q=float(P.posa(f)); k=min(1.,q*1.25)**.6 if q>.012 else 0.; V.posa(f,k,20.); sp.posa(f,(72.3,1.2,46.6),k*.9,7.); u=sm(fra(f,20,66)); a=math.radians(84.); y=14.4
        be=math.radians(2.9); n_=(math.cos(a)*math.cos(be),-math.sin(be),math.sin(a)*math.cos(be)); metti_l_sb(HL,ql,cl,tuple(M@Vector((R_(y)*math.cos(a),y,R_(y)*math.sin(a)))),D3(M,(-math.sin(a),0,math.cos(a))),D3(M,tuple(-x for x in n_)),Vector((.88,.06,.46)).lerp(Vector((.66,.62,.44)),u),55.)
        metti_l_sb(HR,qr,cr,tuple(M@Vector((2.,4.6,0.))),D3(M,(-1,0,.04)),D3(M,(0,1,0)),Vector((.97,.20,.02)).lerp(Vector((.60,.80,.02)),u),75.)
    return dict(n=78,anim=anim,camp=10,lastra=56,mobili=O+[P.o,V.o]+sp.o+HR.O+HL.O,mar=.03,fuori_no=('mano','bidone_asp5','ganci_asp5','acqua_sp5'))
