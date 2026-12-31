
_N5=dict(globals()); exec(compile(open('/home/claude/corso/lezioni/comuni/dita.py').read(),'dita.py','exec'),_N5); _N5['PRESE10']='/home/claude/corso/lezioni/E05/prese27.json'; Man105,palmo5,tronco5,unione5=[_N5[k] for k in ('Man10','palmo_a','tronco_','unione_')]
va5=lambda i,a,b: max(0.,min(1.,(i-a)/(b-a))); h5=lambda i,a,b: sm(va5(i,a,b)); CO5=('arresto_c.comando','arresto_f.comando')
def scrivi5(o,P): P=np.asarray(P,float).reshape(-1,3); o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); o.data.update()
def chiusi5(Z,si=True): [Z.muovi(k,giri=-.25 if si else 0.) for k in CO5]; return Z
# ---------- le pose: ogni chiave può essere legata al sifone (lega=1) o ferma. I polsi: destra n = verso x asse, sinistra n = asse x verso (misurati)
def K5(i,c,asse,verso,r,st,el,lega=0,arco=(0,0,0),via=0.,piz=None,pz=None): return dict(i=i,c=Vector(c),q=quat9(asse,verso),r=r,s=st,el=Vector(el).normalized(),l=lega,arco=Vector(arco),via=via,piz=piz,pz=pz)
def muove5(H,i,KE,Mf=None,lungo=40.,mx=62.):
    if i<=KE[0]['i']: a=b=KE[0]; e=0.
    elif i>=KE[-1]['i']: a=b=KE[-1]; e=0.
    else: a,b=next((x,y) for x,y in zip(KE,KE[1:]) if x['i']<=i<=y['i']); e=sm((i-a['i'])/max(1e-6,b['i']-a['i']))
    M=Mf(i) if Mf else Matrix.Identity(4); Q=M.to_quaternion(); P=lambda k: ((M@k['c'],Q@k['q'],Q@k['el']) if k['l'] else (k['c'],k['q'],k['el'])); (c0,q0,g0),(c1,q1,g1)=P(a),P(b); c=c0.lerp(c1,e)+b['arco']*math.sin(math.pi*e); q=q0.slerp(q1,e); el=g0.lerp(g1,e).normalized(); m=a if e<.5 else b; H.pizzico=m['piz']; H.pz=m['pz']; r=m['r']; st=a['s']+(b['s']-a['s'])*e; via=a['via']+(b['via']-a['via'])*e; asse,ve=q@Vector((1,0,0)),q@Vector((0,1,0))
    H.piega_braccio=None; T=H.presa(v3(*c),d9(asse),d9(ve),r,st,via=via); n=Vector(T[:3,:3]@np.array([0,1.,0])).normalized(); d=Vector(d9(el)).normalized(); an=n.angle(d); d=d if an<=math.radians(mx) else Matrix.Rotation(math.radians(mx),3,n.cross(d).normalized())@n; H.piega_braccio=tuple(d); H.presa(v3(*c),d9(asse),d9(ve),r,st,via=via); allunga9(H,lungo); return c,asse,ve
def vedi5(O,si): [setattr(o,'hide_render',not si) for o in O]
def piano5(P,n=(0,0,1),z=0.): return (P@np.array(n,float))-z
class Dita5:
    def __init__(s,lato): s.m=Man105(lato,manica=44.); s.O=s.m.O; s.q=None
    def cerca(s,ct,D,P,c,go,sdf=None,**k): go=np.array(go,float); g,T=s.m.prendi(ct,palmo5(s.m,D,P,c),sdf,go=go,**k); return g,T,go
    def posa(s,q,M=None,apre=0.,segue=1.): g,T,go=q; M=np.eye(4) if M is None else np.array(M,float); g_=(M@np.r_[go,1.])[:3]*segue+go*(1-segue); s.m.posa(g+_N5['APRE10']*apre,M@T,g_)
def fra_q5(a,b,e): g=a[0]*(1-e)+b[0]*e; return g,_N5['slerpT'](a[1],b[1],e),a[2]*(1-e)+b[2]*e
def specchio5(q): g,T,go=q; sp=np.ones(21); sp[[0,4,8,12,16,18]]=-1; X=np.diag([-1.,1,1,1]); return g*sp,X@T@X,go*np.array([-1.,1,1])
DITO5=np.array([0,8,16,8, 2,58,66,34, 2,64,70,36, 2,66,70,36, 22,26,0,22,22],float)
def indice5(H,p,n,D,P,go,ost,dice): p=np.array(list(p),float); D=np.array(D,float); D/=np.linalg.norm(D); return H.cerca({'i':(p,tuple(n))},tuple(D),P,tuple(p-D*10.4),p+np.array(go,float),ost,g0=DITO5,dice=dice,polso=50.,prove=2,fermo=.06)
def gira5(p,q,g,ax=(0,0,1)): return tra5(*q)@_N5['rot'](ax,g)@tra5(*[-x for x in p])
tra5=lambda *v: np.array([[1,0,0,v[0]],[0,1,0,v[1]],[0,0,1,v[2]],[0,0,0,1.]])
# ---------- la schiuma di acqua e detersivo: bollicine che restano dove è passato il dito
class Schiuma5:
    def __init__(s,P,N,r=(.10,.27),seme=4):
        rg=np.random.default_rng(seme); m=mat('schiuma5',c=(.93,.94,.95),r=.18,sss=.25,coat=.4)[0]; s.L=[]
        for p,n in zip(P,N): o=goccia_mesh('acqua'); o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(m); o['nome']='schiuma5'; s.L.append((o,Vector(p)+Vector(n)*.02,rg.uniform(*r)))
        s.O=[o for o,_,_ in s.L]
    def posa(s,q,M=None):
        n=len(s.L)
        for k,(o,p,r) in enumerate(s.L): t=max(0.,min(1.,q*n-k)); o.hide_render=t<=0; o.location=v3(*(p if M is None else M@p)); o.scale=(r*K*t,)*3
# ---------- 1. LA GOMMA NUOVA: si bagna, si guarda da che parte va, si spinge con i pollici tutto intorno ----------
CN5=eval(_os.environ.get('CAMN5','((13,55,47),(.6,50.4,4),52,13,(0,53,3))'))
@ripresa
def e05_nuova():
    Z=chiusi5(bagno_e02(CN5)); Z.mostra('sifone.acqua',False); [Z.mostra(k,False) for k in PZ18]; buco18(Z); torcia_luce((-15,56,52),(0,53,0),16); G=Gomma18(False); L=Mano9('left'); D=Dita5('right'); PL=dict(r=.20,indice=(34,0,30,12),medio=(42,0,36,16),zb=.5); TL,TD=Dita5('left'),Dita5('right')
    val=lambda x: unione5(tronco5((x,55,0),(0,0,1),1.75,0,6.3),tronco5((x,50,2.6),(0,1,0),1.0,4.,30.)); ost=unione5(lambda P: piano5(P),val(-7.5),val(7.5),tronco5((0,YA18,0),(0,0,1),3.05,-1,.36))
    def pollice(H,dx,a,D_,P_,c,go,dice): r=2.35; p=(r*math.cos(math.radians(a)),YA18+r*math.sin(math.radians(a)),.38); return H.cerca({'t':(p,(0,0,-1))},D_,P_,c,go,ost,dice=dice,polso=55.,prove=4,fermo=.05)
    q0=pollice(TL,0,208,(-.30,.62,-.72),(.72,-.30,-.62),(-6.2,46.2,6.4),(-26,26,40),'pollice sinistro, sotto'); PO=[(np.array([2.35*math.cos(math.radians(a)),YA18+2.35*math.sin(math.radians(a)),0.]),g) for a,g in ((208,0),(165,0),(120,14))]
    def spinge(k,e): (a,g0),(b,g1)=PO[k],PO[min(2,k+1)]; return gira5(PO[0][0],a*(1-e)+b*e,g0*(1-e)+g1*e)
    TS=((51.,55.6),(58.4,63.),(66,70.8)); FU=(1.30,.82,.36,0.)

    MA=Matrix.Translation((-1.0,53.6,14.5))@gx9(26,'Y')@gx9(-16,'X')@gx9(10,'Z'); MB=Matrix.Translation((0,YA18,FU[0]))
    rg=np.random.default_rng(7); an=np.radians(np.linspace(112,-100,90)); zz=rg.uniform(-1.7,-.2,90); PS=np.c_[2.62*np.cos(an),2.62*np.sin(an),zz]; NS=np.c_[np.cos(an),np.sin(an),0*an]; S=Schiuma5(PS,NS)
    pi0=(2.64*math.cos(math.radians(20)),2.64*math.sin(math.radians(20)),-.9); R_a=MA.to_3x3(); qi=indice5(D,MA@Vector(pi0),R_a@Vector((-math.cos(math.radians(20)),-math.sin(math.radians(20)),0)),(-.50,.62,-.60),(-.80,-.05,.60),(18,-26,20),lambda P: tronco5((0,0,0),(0,0,1),2.60,-2.1,.3)((np.c_[P,np.ones(len(P))]@np.linalg.inv(np.array(MA)).T)[:,:3]),'indice sulla gomma')
    def posto(i): e=h5(i,32,39.5); return MI18(MA,Matrix.Translation((0,YA18,3.4)),e) if i<39.5 else Matrix.Translation((0,YA18,mix(3.4,FU[0],h5(i,39.5,42.5))-sum((x-y)*h5(i,a+.8,b-.6) for (a,b),x,y in zip(TS,FU,FU[1:]))))
    def anim(f):
        i=f/1.25; M=posto(i); X=np.array(M); q=G.R; P=np.stack([q*np.cos(G.A),q*np.sin(G.A),-G.W],-1).reshape(-1,3)
        st=max(0.,min(1.,(M.translation.z)/2.)) if i>39 else 1.; r_=np.hypot(P[:,0],P[:,1]); W=P@X[:3,:3].T+X[:3,3]
        if i>39: d=np.hypot(W[:,0],W[:,1]-YA18); k=np.where((W[:,2]<-.02)&(d>2.60),2.60/np.maximum(d,1e-6),1.); W[:,0]*=k; W[:,1]=YA18+(W[:,1]-YA18)*k
        scrivi5(G.o,W+np.array([0,0,.05*(1-st)])); S.posa(va5(i,6.,25.) if i<41 else 0.,M)

        if i<46.6:
            v=(M.to_3x3()@Vector((-.94,-.34,0))).normalized(); z=(M.to_3x3()@Vector((0,0,1))).normalized(); c=M@Vector((-2.70,-.98,.17)); vi=lon5(c,(-20,-16,18),h5(i,42.7,46.6),1.0); L.pizzico=PL; L.piega_braccio=None; as_=v.cross(z).normalized(); el=Vector((-.62,-.52,.58)); L.presa(v3(*(c+Vector((-20,-16,18))*vi)),d9(as_),d9(v),0.,1-.7*h5(i,42.2,42.9)); L.piega_braccio=tuple(d9(el.normalized())); L.presa(v3(*(c+Vector((-20,-16,18))*vi)),d9(as_),d9(v),0.,1-.7*h5(i,42.2,42.9)); allunga9(L,44.)
        vedi5(L.O,i<46.4)
        if .5<i<31.8:
            a=112-212*va5(i,6.,25.); u=lon5(MA@Vector((2.64*math.cos(math.radians(a)),2.64*math.sin(math.radians(a)),-.9)),(20,-20,12),1-h5(i,.4,6.) if i<15 else h5(i,25.4,31.8),1.2); D.posa(qi,tra5(20*u,-20*u,12*u)@np.array(MA)@gira5(pi0,(2.64*math.cos(math.radians(a)),2.64*math.sin(math.radians(a)),-.9),.55*(a-20))@np.linalg.inv(np.array(MA)),.15*min(1.,u),segue=.6)
        vedi5(D.O,.6<i<31.7)

        vis=46.5<i<80.; vedi5(TL.O+TD.O,vis)
        if vis:
            k,e=(0,h5(i,56.,58.2)) if i<60.5 else (1,h5(i,63.4,65.8)); su=1.4*(math.sin(math.pi*va5(i,55.8,58.4))+math.sin(math.pi*va5(i,63.2,66.))); v=lon5([(0,YA18,M.translation.z),(-7,46,9)],(-20,-22,14),1-h5(i,46.,51.) if i<60 else h5(i,71.4,79.8),1.15); ML=tra5(-20*v,-22*v,M.translation.z+su+14*v)@spinge(k,e); X_=np.diag([-1.,1,1,1]); ap=.45*max(min(1.,v),.6*min(1.,su)); TL.posa(q0,ML,ap); TD.posa(specchio5(q0),X_@ML@X_,ap)
    return dict(n=101.25,anim=anim,camp=8,lastra=48,mobili=[G.o]+S.O+L.O+D.O+TL.O+TD.O,mar=.03,fuori_no=('mano','gomma_nuova_m','schiuma5'))
# ---------- 2. I PEZZI E LA TORCIA: due dita tolgono i pezzi rimasti; poi, sul bordo pulito, si guarda dentro con la torcia ----------
def torcia5(c0=1.):
    A_,c=attrezzo('torcia'); O=[o for o in A_.oggetti('a.torcia') if o.type=='MESH']; l=torcia_luce((0,60,0),(0,0,0),1.); l=l or bpy.data.objects.new('l5',bpy.data.lights.new('l5','SPOT')); l.data.spot_size=math.radians(34); l.data.shadow_soft_size=.08
    def posa(p,verso,forza=1.):
        p=Vector(p); y=-(Vector(verso)-p).normalized(); x=Vector((0,1,0)).cross(y).normalized(); M=Matrix((x,y,x.cross(y))).transposed().to_4x4(); c.matrix_basis=W0@Matrix.Translation(p-y*6.)@M; q=p-y*.8; l.location=v3(*q); l.rotation_euler=(v3(*verso)-v3(*q)).to_track_quat('-Z','Y').to_euler(); l.data.energy=max(.001,forza); return p+y*8.2,-y
    return O,posa
@ripresa
def e05_dentro():
    Z=chiusi5(bagno_e02(CG18)); Z.mostra('sifone.acqua',False); [Z.mostra(k,False) for k in PZ18]; buco18(Z); lu=torcia_luce((-15,56,52),(0,53,0),16) or bpy.data.objects.new('l5b',bpy.data.lights.new('l5b','SPOT')); RE=resti18(); D=Mano9('right'); D2=Mano9('right'); OT,po=torcia5(); PZ=dict(r=.16,indice=(34,0,32,14),medio=(44,0,40,18),zb=.5); TO=((3.,9.,10.6,16.5,248),(18.,24.,25.6,32.,62))
    E0=lu.data.energy; B={a:o.matrix_world.copy() for o,a in RE}; AL=np.array([a for _,a in RE])
    def anim(f):
        i=f/1.25; pul=i>33.; vis=False
        for o,a in RE: o.hide_render=pul; o.matrix_world=B[a]
        for t0,t1,t2,t3,a in TO:
            if not t0<i<t3: continue
            vis=True; g=math.radians(a); rv=Vector((math.cos(g),math.sin(g),0)); p=AV18+rv*2.55+Vector((0,0,.03)); k=h5(i,t1+.6,t3); u=1-h5(i,t0,t1)+k; vi=Vector((15,-20,24)); c=p+vi*u+Vector((0,0,1.2))*math.sin(math.pi*min(1.,k*3))*(k>0); ve=(Vector((0,0,.86))+Vector((.36,-.36,0))).normalized(); tv=Vector((-math.sin(g),math.cos(g),0)); as_=(tv-ve*tv.dot(ve)).normalized(); el=Vector((.44,-.74,.50)).normalized(); st=.35+.65*h5(i,t1-.4,t1+.8)
            as_=as_ if (ve.cross(as_)).dot(el)>0 else -as_; D.pizzico=PZ; D.piega_braccio=None; D.presa(v3(*c),d9(as_),d9(ve),0.,st); D.piega_braccio=tuple(d9(el)); D.presa(v3(*c),d9(as_),d9(ve),0.,st); allunga9(D,44.)
            for o,b in RE:
                if b==a and i>t1+.6: o.matrix_world=Matrix.Translation(v3(*(c-p)))@B[a]
        for t0,t1,t2,t3,a in TO:
            for o,b in RE:
                if b==a and i>=t3: o.hide_render=True
        vedi5(D.O,vis); v=1-h5(i,35.5,45.5); m=AV18+Vector((.9*math.sin(va5(i,46,60)*2*math.pi),.7*math.sin(va5(i,46,60)*4*math.pi),-4.5)); p=Vector((-3.6,48.3,8.4))+Vector((-14,-24,16))*v; c,ax=po(p,m,60*(1-v)); lu.data.energy=E0*(1. if not pul else .35)
        D2.pizzico=None; D2.piega_braccio=None; el=Vector((-.10,-.88,.46)).normalized(); ve=ax.cross((el-ax*el.dot(ax)).normalized()).normalized(); D2.presa(v3(*c),d9(ax),d9(ve),1.55,1.); D2.piega_braccio=tuple(d9(el)); D2.presa(v3(*c),d9(ax),d9(ve),1.55,1.); allunga9(D2,44.); vedi5(D2.O+OT,pul and v<.98)
    return dict(n=76.25,anim=anim,camp=8,lastra=48,mobili=[o for o,_ in RE]+D.O+D2.O+OT,mar=.03,fuori_no=('mano','torcia','resti5'))
