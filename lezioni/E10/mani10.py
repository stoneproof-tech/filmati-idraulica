


exec(compile(open('/home/claude/corso/lezioni/comuni/dita.py').read(),'dita.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/comuni/posa_mano.py').read(),'posa_mano.py','exec'),globals())
# ---------- il giunto del tubo: la sinistra tiene la piletta, la destra gira il dado a scatti, poi tira il tubo ----------
sn10=lambda t: np.array([0,math.sin(math.radians(t)),math.cos(math.radians(t))])
cresce=lambda i,a,b: sm((i-a)/(b-a))
def bordo10(y0=-3.2):
    r_=lambda P: np.hypot(P[:,0]-XP,P[:,2]); return unione_(lambda P: np.maximum(np.maximum(r_(P)-6.9,4.74-r_(P)),np.maximum(-4.25-P[:,1],P[:,1]-y0)),lambda P: np.maximum(np.maximum(r_(P)-5.65,5.3-r_(P)),np.maximum(YB-P[:,1],P[:,1]+4.2)))
def tiene10(L,al=180,go=(-27,40,32),yf=-6.6,sp=(16,1,-14,-30),inc=.45):
    c=lambda a,r,y: np.array([XP+r*math.cos(math.radians(a)),y,r*math.sin(math.radians(a))]); o=lambda a: np.array([math.cos(math.radians(a)),0,math.sin(math.radians(a))]); ct={k:(c(al-d,5.3,yf+(.9 if k=='p' else .2 if k=='i' else 0)),o(al-d)) for k,d in zip('imap',sp)}; ct['t']=(c(al-2,6.9,-3.9),-o(al-2)); b=np.array(go,float)-c(al,4,5); b/=np.linalg.norm(b)
    return L.prendi(ct,palmo_a(L,-np.array([0,1.,0])-b*inc,o(al),c(al,2.8,1.5)),bordo10(),go=go,dice='tiene la piletta')
def cerca10(m,be,ro,ti,tm,tt,go,xc,r,sdf,y=YT,dist=8.6,larghi=(-.4,.9,.1),nome='',**k):
    b,q=math.radians(be),math.radians(ro); D=-np.array([math.cos(b),math.sin(b)*math.sin(q),math.sin(b)*math.cos(q)]); P=(sn10(tt)-sn10(ti))*r; ct={d:(np.array([xc+dx,y,0])+sn10(t)*r,-sn10(t)) for d,t,dx in zip('imt',(ti,tm,tt),larghi) if t is not None}
    return m.prendi(ct,palmo_a(m,D,P,np.array([xc+.3,y,0])-D*dist-(P/np.linalg.norm(P))*1.0),sdf,go=go,dice=nome,**k)
_PG={}; GO10=np.array([46.,18.,36.])
def prese_giunto10(R_):
    if _PG: return _PG
    XD,ax=XP+9.55,(1,0,0); terra=lambda P: np.where(np.abs(P[:,2])>9.5,P[:,1]+3.2,P[:,1]+11.8); tubo=tronco_((0,YT,0),ax,2.0,XP+8.2,80); forma=lambda *F: (lambda P: np.minimum(unione_(*F)(P),terra(P))); da=forma(tronco_((0,YT,0),ax,3.30,XP+8.45,XP+10.65),tubo,tronco_((0,YT,0),ax,2.7,XP+5.3,XP+9.8)); P=_PG
    P['dado']=cerca10(R_,35,40,105,115,-30,GO10,XD,3.30,da,nome='dado'); g,T=P['dado']; P['cammina']=[]
    def onda(p): p%=1.; return (35.6-142.4*p,0.) if p<.5 else (-35.6+142.4*(p-.5),1.0*math.sin(math.pi*(p-.5)*2))
    for j in range(8): (a,la),(b,lb)=onda(j/8),onda(j/8+.5); ct={'i':(np.array([XD-.4,YT,0])+sn10(105+a)*(3.30+la),-sn10(105+a)),'m':(np.array([XD+.9,YT,0])+sn10(115+a)*(3.30+la),-sn10(115+a)),'t':(np.array([XD+.1,YT,0])+sn10(-30+b)*(3.30+lb),-sn10(-30+b))}; P['cammina'].append(R_.prendi(ct,T,da,go=GO10,g0=g,ferma=True,prove=1,dita=.8)[0])
    P['tubo']=cerca10(R_,42,40,108,112,-40,GO10+np.array([2,0,2]),0.,2.0,forma(tronco_((0,YT,0),ax,2.0,-60,80)),larghi=(-1.2,.6,-.6),dist=7.6,nome='tubo')
    gm=G_MOLLE.copy(); gm[8:16]=[0,62,88,40,0,64,90,44]
    P['gomma']=cerca10(R_,84,82,165,172,8,(34,26,34),0.,2.62,forma(tronco_((0,YT,0),ax,2.62,-.4,.4),tronco_((0,YT,0),ax,2.0,-3,60),tronco_((0,YT,0),ax,3.4,4.2,6.6)),larghi=(-.1,.35,0),dist=8.4,nome='gomma',g0=gm); return P
C10G=eval(_ev('CAM10G','((17.5,34.5,45.5),(5.0,-7,0),44,12,(3.5,-6,0))')); LUNGA10=5.8
def allunga_buca10(O):
    o,X,Z,H,b=O['_M']; xs=X[0]; q=np.clip((XP-2.-xs)/12.,0,1); x2=xs+LUNGA10*q*q*(3-2*q); H2=np.stack([np.interp(x2,xs,r) for r in H]); quota10(o,X,Z,H2); O['_M']=(o,X,Z,H2,b)
    [bpy.data.objects.remove(s) for s in list(bpy.context.scene.objects) if s.get('nome')=='calcinacci' and -18.5<s.location.x/K<1. and abs(s.location.y/K)<7.4]
    for s in bpy.context.scene.objects:
        if s.get('nome')=='calcinacci' and s.location.x/K<XP-2: x,z=s.location.x/K,-s.location.y/K; s.location.z=(float(H2[int(np.clip(np.rint(np.interp(z,Z[:,0],np.arange(len(Z)))),0,len(Z)-1)),int(np.clip(np.rint(np.interp(x,xs,np.arange(len(xs)))),0,len(xs)-1))])+.35*s.scale.x/K)*K
def giunto_m10(nuova):
    O=aperto10(C10G); allunga_buca10(O); d,g,t=O['dado'],O['gomma_tubo'],O['tubo']; Md,Mg,Mt=[q.matrix_world.copy() for q in (d,g,t)]; g.data.materials.clear(); g.data.materials.append(O['_D']['go'] if nuova else mat('gomma_v10b',c=(.13,.10,.07),r=.85)[0]); GD=3.7; PEN=-.01574; YD=YT
    if not nuova: W=np.array([v.co for v in g.data.vertices]); a=np.arctan2(W[:,1],W[:,0]); W[:,2]+=.045*np.exp(-((a-1.0)/.5)**2)+.012*np.sin(6*a); g.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); g.data.update()
    L=Man10('left'); R_=Man10('right'); gL,TL=tiene10(L); GL=np.array([-27.,40.,32.]); co,gi=O['corpo'],O['gomma_giu']; Mc,Mi=co.matrix_world.copy(),gi.matrix_world.copy(); P=prese_giunto10(R_); gd,Td=P['dado']; gt,Tt=P['tubo']; gg,Tg=P['gomma']; A,B_,DA=50.,-42.,92.
    q3=[(1.6,5.6,7.4),(7.4,11.4,13.2),(13.2,17.2,18.8)] if not nuova else [(2.,6.4,8.4),(8.4,12.8,14.8),(14.8,19.2,20.8)]; ib=q3[-1][2]; ie=ib+(360*GD-3*DA)/35.6; s0,s1=(ie+.2,ie+4.6) if not nuova else (ie+.2,57.4)
    r0,r1,p0,p1=(s1+.1,57.7,58.8,72.4) if not nuova else (58.8,62.4,62.6,73.2); SL,TI=5.5,4.6; XT=XP+9.55+1.11+SL+3.4+1.6
    k0,k1,k2,k3=74.2,80.2,84.6,93.2
    def giri(i):
        a=0.
        for k,(x,y,z) in enumerate(q3):
            if i<x: return a,A,0.
            if i<=y: u=cresce(i,x,y); return a+DA*u,A-DA*u,0.
            a+=DA
            if i<z: u=cresce(i,y,z); return a,B_+(A-B_ if k<2 else 4-B_)*u,math.sin(math.pi*u)
        return min(360*GD,3*DA+35.6*(i-ib)),4.,0.
    def anim(f):
        i=f/1.25; a,mano,ap=giri(i); s=cresce(i,s0,s1); u=cresce(i,p0,p1); giro=4*math.sin(2*math.pi*1.5*u)*math.sin(math.pi*u) if nuova else 0.; x=.30*a/360+SL*s; asse=(0,YD+PEN*3,0); d.matrix_world=Matrix.Translation(v3(x,PEN*max(0,x-1.11),0))@Md@Matrix.Rotation(math.radians(a),4,'Z'); VIA=tra(-TI*u,0,0)@rot((1,0,0),giro,(0,YD,0)); co.matrix_world=nel(VIA)@Mc; gi.matrix_world=nel(VIA)@Mi; L.posa(gL,VIA@TL,GL+np.array([-TI*u*.9,0,0])); go=GO10.copy()
        xg=1.0*cresce(i,s0,s0+3); c0=np.array([XP+9.76,YT,0]); q,z=cresce(i,k1,k2),cresce(i,k2-.6,k3); cg=np.array([xg-3.7*q,PEN*xg,0])+z*np.array([3.4,10.9,8.2]); H_=tra(*(c0+cg))@rot((1,0,0),-30*z)@rot((0,1,0),58*z)@tra(*-c0); g.matrix_world=Matrix(W0N@H_@np.linalg.inv(W0N))@Mg
        N_=tra(.30*a/360+SL*s,PEN*SL*s,0)
        if i<=ib: G=gd+APRE10*ap; T=N_@rot((1,0,0),-mano,(0,YD,0))@Td; T[:3,3]-=(T[:3,:3]@R_.H.P)*.4*ap+(T[:3,:3]@R_.H.D)*1.0*ap; go=go+np.array([0,.06*mano,-.25*mano])
        elif i<s0:
            k=cresce(i,ib,ib+1.6)*(1-cresce(i,ie-1.4,ie)); p=(((i-ib)/4.)%1.)*8; j=int(p)%8; c=P['cammina']; G=gd*(1-k)+(c[j]*(1-p%1)+c[(j+1)%8]*(p%1))*k; T=N_@rot((1,0,0),-4+15*math.sin(2*math.pi*(i-ib)/4.)*k,(0,YD,0))@Td
        elif i<r0: G=gd; T=N_@rot((1,0,0),-4,(0,YD,0))@Td
        else:
            TT=tra(XT,PEN*(XT-3),0)@Tt; go=go+np.array([2,0,2]); Tn=N_@rot((1,0,0),-4,(0,YD,0))@Td
            if i<r1: k=cresce(i,r0,r1); G=gd*(1-k)+gt*k+APRE10*math.sin(math.pi*k)*.9; T=slerpT(Tn,TT,k); T[:3,3]+=np.array([0,2.6,1.4])*math.sin(math.pi*k)
            elif i<k0: G=gt; T=TT
            else:
                k=cresce(i,k0,k1-.8); c=cresce(i,k1-1.2,k1); TG=H_@tra(c0[0],0,0)@Tg; TG0=tra(c0[0]+xg,PEN*xg,0)@Tg; T=slerpT(TT,TG0 if i<k1 else TG,k); T[:3,3]+=np.array([.8,5.2,2.0])*math.sin(math.pi*k**.8); G=gt*(1-k)+gg*k+APRE10*(math.sin(math.pi*min(1,k*1.2)*.8)*(1-c)); go=go*(1-k)+np.array([36,27,30])*k
        R_.posa(G,T,go)
    return dict(n=124,anim=anim,camp=8,lastra=64,mobili=[d,g,co,gi]+list(d.children)+list(co.children)+L.O+R_.O,fuori_no=('giunto10','gomma10','piletta','guarnizione10','mano'),mar=.03,ricalco=False)
@ripresa
def e10_giunto(): return giunto_m10(False)
@ripresa
def e10_giunto2(): return giunto_m10(True)
# ---------- l'uncino di filo di ferro e lo spago ----------
class Spago10:
    def __init__(s,nome='spago10',r=.15,q=150,n=10):
        m,nd=mat('spago10',c=(.78,.20,.025),r=.80); o_=nd('ShaderNodeTexCoord').outputs['Object']; t=nd('ShaderNodeTexNoise',{'Vector':o_,'Scale':30.,'Detail':5.}); c=nd('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.32; e[0].color=(.50,.105,.012,1); e[1].position=.66; e[1].color=(.92,.30,.05,1); nd.su('Base Color',c.outputs[0]); b=nd('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.006}); nd.su('Normal',b.outputs[0]); s.m=m
        s.r,s.q,s.n=r,q,n; F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(q-1) for k in range(n)]+[tuple(range(n))[::-1],tuple((q-1)*n+k for k in range(n))]; s.o=oggetto(nome,[(0,0,0)]*(q*n),F,m); s.o['nome']=nome
    def posa(s,P):
        P=np.asarray(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; k=np.r_[True,np.diff(d)>1e-6]; P,d=P[k],d[k]; u=np.linspace(0,d[-1],s.q); C=np.c_[[np.interp(u,d,P[:,i]) for i in range(3)]].T; T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; up=np.cross(T[0],(0,0,1.) if abs(T[0][2])<.9 else (1.,0,0)); O_=[]; a=np.arange(s.n)*2*np.pi/s.n
        for i,(c,e) in enumerate(zip(C,T)): up=up-e*(up@e); up/=np.linalg.norm(up)+1e-9; w=np.cross(e,up); rr=s.r*(1+.17*np.cos(2*(a-u[i]*4.2))); O_.append(c+(rr*np.cos(a))[:,None]*up+(rr*np.sin(a))[:,None]*w)
        V=np.concatenate(O_); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
def coda10(p,d,L,giu=1.6,verso=(0,0,0)):
    P=[np.array(p,float)]; d=np.array(d,float); d/=np.linalg.norm(d); n=26
    for i in range(n): k=min(1.,(i+1)/n*L/giu/2.2); e=d*(1-k)+(np.array([0,-1.,0])+np.array(verso,float))*k; e/=np.linalg.norm(e)+1e-9; P.append(P[-1]+e*L/n)
    return P[1:]
UN10=[(0,-2.95,0),(0,-3.6,0),(0,-4.3,0),(.12,-4.75,0),(.5,-4.98,0),(1.4,-5.0,0),(4.1,-4.98,0),(4.8,-4.86,0),(5.4,-4.72,0),(6.45,-4.66,0)]
def uncino10(z=-.45):
    fe=mat('ferro_un10',c=(.050,.050,.055),m=.6,r=.42)[0]; oc=[(.30*math.sin(a),-2.62-.30*math.cos(a),0) for a in np.linspace(-5.6,0,16)]; o=tubo_s([(x,y,z) for x,y,_ in oc+UN10],.10,.05,fe,'uncino10',.06,12,cavo=False); return o
# ---------- la ghiera: la sinistra tiene tirato lo spago, la destra gira: prima la chiave, poi due dita ----------
AZ=lambda a,r=1.,y=0.: np.array([r*math.cos(math.radians(a)),y,-r*math.sin(math.radians(a))])
CPI=np.array([XP,0.,0.]); FL10=CPI+np.array([-15.7,14.9,6.8]); GOL=np.array([-48.,26.,30.]); H0_=CPI+np.array([0,-2.6,-.45]); SG10=(FL10-H0_)/np.linalg.norm(FL10-H0_); YG10=lambda a,c=CPI: rot((0,1,0),a,c)
_PH={}
def prese_ghiera10(L,R_):
    if _PH: return _PH
    P=_PH; g,T=L.pugno(FL10,-SG10,(.1,.5,.85),.55,u0=.7); P['spago']=(g,T,GOL)
    b=R_.pugno(CPI+np.array([0,6.72,0]),(-1,0,0),(0,1,.1),.82,u0=.9); b[0][[0,4,8,12]]=(7,6,-7,-7); P['chiave']=(b[0],YG10(22)@b[1],np.array([30.,34.,10.]))
    r_=lambda Q: np.hypot(Q[:,0]-XP,Q[:,2]); fl=lambda Q: np.maximum(np.maximum(r_(Q)-5.78,4.6-r_(Q)),np.maximum(-.80-Q[:,1],Q[:,1]+.50)); sd=lambda Q: np.minimum(fl(Q),np.where(r_(Q)<4.6,9.,Q[:,1]+.72)); go=np.array([30.,30.,16.]); ai,am,aa,at=138,110,82,268
    q=lambda x,l=0.: CPI+AZ(x,5.80+.5*l,.10+.8*l); D=np.array([0,-.75,0])+AZ(145,.66); giro_=su_giro_y(5.80,.0,.2,XP); ct={'i':(q(ai),-AZ(ai),giro_),'m':(q(am),-AZ(am),giro_),'t':(q(at),-AZ(at),giro_)}; g2=G_MOLLE.copy(); g2[8:16]=[0,56,78,40,0,58,82,42]; P['dita']=R_.prendi(ct,palmo_a(R_,D,AZ(285),CPI+np.array([1.8,6.6,0.])),sd,go=go,g0=g2,dice='ghiera',tt=1.5)+(go,)
    P['cammina']=[]; g,T,_=P['dita']
    def onda(p): p%=1.; return (-35.6+142.4*p,0.) if p<.5 else (35.6-142.4*(p-.5),.9*math.sin(math.pi*(p-.5)*2))
    for j in range(8): (a,la),(b_,lb)=onda(j/8),onda(j/8+.5); P['cammina'].append(R_.prendi({'i':(q(ai+a,la),-AZ(ai+a)),'m':(q(am+a,la),-AZ(am+a)),'t':(q(at+b_,lb),-AZ(at+b_))},T,sd,go=go,g0=g,ferma=True,prove=1,dita=.8)[0])

    g,T,_=P['spago']; Pw=T[:3,:3]@L.H.P; n=SG10*math.cos(.45)+Pw*math.sin(.45); n/=np.linalg.norm(n); C0=FL10-SG10*5.2; e=np.cross(n,(0,1,0)); e/=np.linalg.norm(e); u=-np.cross(n,e); Rg=np.c_[u,n,np.cross(u,n)]; M=np.eye(4); M[:3,:3]=Rg; M[:3,3]=C0; P['su']=M@tra(*-CPI)
    def anello(Q,C=C0,n=n): a=(Q-C)@n; r=np.linalg.norm((Q-C)-np.outer(a,n),axis=1); return np.minimum(np.maximum(np.maximum(r-5.78,4.6-r),np.maximum(-.80-a,a+.50)),np.maximum(np.maximum(r-4.62,4.15-r),np.maximum(-4.5-a,a+.5)))
    pg=np.ones(21); pg[4:16]=60.; g1=g.copy(); g1[0:4]=(-8,25,40,30); g1[16:21]=(20,15,0,10,0); P['tiene']=L.prendi({'t':(C0+u*4.15-n*2.6,u),'i':(C0+u*4.64-n*2.2,-u)},T,anello,go=None,g0=g1,ferma=True,pg=pg,prove=1,nn=.5)[0]
    gm=G_MOLLE.copy(); gm[8:16]=[0,48,60,34,0,52,66,36]; go2=np.array([29.,27.,22.]); pt=lambda a,r,y=-.84: CPI+AZ(a,r,y); tav=lambda Q: np.where((np.hypot(Q[:,0]-XP,Q[:,2])<4.7),9.,Q[:,1]+.80); ct={'t':(pt(-14,4.72,-.55),AZ(-14)),'i':(pt(-6,5.70,.08),-AZ(-6)),'m':(pt(-26,5.70,.08),-AZ(-26))}; P['gomma']=R_.prendi(ct,palmo_a(R_,np.array([-.42,-.88,-.24]),-AZ(-14),CPI+AZ(-14,5.2)+np.array([3.8,8.0,2.0])),tav,go=go2,g0=gm,dice='gomma di sopra',fermo=.01,storta=.35,prove=4,tt=2.)+(go2,)

    cf_=tronco_(C0,-n,4.62,.5,4.5); cf=lambda Q: np.minimum(cf_(Q),Q[:,1]+.75); go3=np.array([31.,31.,24.]); best=None; uR=np.array([1.,0,0])-n*n[0]; uR/=np.linalg.norm(uR); t1=np.cross(uR,n); t1=t1*np.sign(t1[2])
    for ang in (90,72):
        pu=lambda a,y: (C0+n*y+4.64*(uR*math.cos(math.radians(a))+t1*math.sin(math.radians(a))),-(uR*math.cos(math.radians(a))+t1*math.sin(math.radians(a)))); ct={'t':pu(ang-8,-2.6),'i':pu(-ang,-1.7),'m':pu(-ang-6,-3.5)}; o=R_.prendi(ct,palmo_a(R_,-uR,t1,C0-2.6*n+uR*7.6),cf,go=go3,g0=gm,dice=f'porge {ang}',prove=3); e_=sum(float(np.linalg.norm(R_.punti(*o)[0][k]-ct[k][0])) for k in 'tim')
        if best is None or e_<best[0]: best=(e_,o)
    P['porge']=best[1]+(go3,); return P
def ghiera_m10(gomma):
    nuova=gomma=='nuova'; O=bagno_sopra(C10S,gomma); [setattr(q,'hide_render',True) for q in (O['griglia'],O['bicchiere'],*O['bicchiere'].children)]; g_,go_=O['ghiera'],O['gomma_su']; k_=chiave10(O['_D']['ac']); MG=nel(YG10(40))@g_.matrix_world; MO=O['_Mg'].copy(); B=Matrix.Translation(v3(XP,.12,0)); L,R_=Man10('left'),Man10('right'); P=prese_ghiera10(L,R_); un=uncino10(); S=Spago10(q=460); _,_,coda_=griglia_a_terra10(O['_D'],XP-15.,13.5,75.); MU=Matrix.Translation(v3(XP,0,0)); Pk,Pd,Pg,Ps=P['chiave'],P['dita'],P['gomma'],P['spago']; TOT=1080.
    T=dict(e0=1.,e1=10.,s0=13.,s1=20.,q=75.,v1=28.,d0=31.5,tw=6.,l0=70.6,l1=78.,m1=80.,g0=88.5,g1=91.,g2=104.) if not nuova else dict(e0=-.6,e1=8.6,s0=9.,s1=14.6,q=90.,v1=19.9,d0=24.,tw=6.2,l0=63.4,l1=73.,m1=75.5,g0=86.,g1=90.,g2=104.)
    ia=T['d0']+3*T['tw']; LK=tra(17.2,.40,6.6)@rot((0,1,0),-22)@rot((1,0,0),-90)@tra(-XP,-6.72,0); EK=(LK@np.r_[CPI+np.array([0,-1.18,0]),1])[:3]; EK[1]=-.15; bK=LK[:3,:3]@np.array([1.,0,0]); coricata=lambda g: rot(tuple(bK),g,tuple(EK))@LK
    VIA=tra(0,9.,0)
    def giri(i):
        if i<T['s0']: return 0.,0.,0.
        if i<=T['s1']: return T['q']*cresce(i,T['s0'],T['s1']),0.,0.
        a=T['q']
        for n in range(3):
            x=T['d0']+n*T['tw']; y,z=x+T['tw']*.66,x+T['tw']
            if i<x: return a,-45.,0.
            if i<=y: u=cresce(i,x,y); return a+90*u,-45+90*u,0.
            a+=90.
            if i<z: u=cresce(i,y,z); return a,45-(90 if n<2 else 45)*u,math.sin(math.pi*u)
        return min(TOT,a+35.6*(i-ia)),0.,0.
    ie=ia+(TOT-T['q']-270)/35.6
    def anim(f):
        i=f/1.25; a,mano,ap=giri(i); h=.24*a/360; RG=tra(0,h,0)@YG10(a); lu=cresce(i,T['l0'],T['l1']); gi_=P['su']@YG10(a+40); A0=RG@YG10(40)
        lm=T['l0']+(T['l1']-T['l0'])*.42; Mm=tra(-2.2,6.2-h,1.0)@A0; l1_=cresce(i,T['l0'],lm); l2_=cresce(i,lm-.4,T['l1'])
        if i>T['l0']: ce_=lambda Q: (Q@np.r_[CPI,1])[:3]; M=slerpT(Mm,gi_,l2_); pa_=ce_(A0)*(1-l1_)+ce_(Mm)*l1_; lx=max(0.,min(1.,(pa_[1]-3.9)/2.3)); pa_[[0,2]]=ce_(A0)[[0,2]]*(1-lx)+ce_(Mm)[[0,2]]*lx; p=pa_*(1-l2_)+ce_(gi_)*l2_; M[:3,3]=p-M[:3,:3]@CPI
        else: M=A0
        g_.matrix_world=nel(M@YG10(-40))@MG

        e=1-cresce(i,T['e0'],T['e1']); aq=min(a,T['q'])+40; kv=cresce(i,T['s1']+.4,T['v1']-1.2); KM=tra(0,(9. if not nuova else 0.)*e+h*(i<=T['s1'])+.24*T['q']/360*(i>T['s1']),0)@YG10(aq)
        if nuova: KM=tra(50*e,20*e+3*math.sin(math.pi*e),12*e)@KM
        MC=CPI+np.array([0,6.72,0]); KT=coricata(46.)
        if kv>0:
            K1=KM; pa=(K1@np.r_[MC,1])[:3]; pb=(KT@np.r_[MC,1])[:3]; w=cresce(kv,.22,.95); KM=slerpT(K1,KT,cresce(kv,.45,1.)); p=pa*(1-w)+pb*w; p[1]=pa[1]*(1-cresce(kv,.62,1.))+pb[1]*cresce(kv,.62,1.)+5.2*math.sin(math.pi*min(1.,kv/.96))**.8; KM[:3,3]=p-KM[:3,:3]@MC
        ca=fra1(i,T['v1']-1.,T['v1']+.2)
        if ca>0: KM=coricata(46.*(1-ca*ca))
        k_.matrix_world=nel(KM)@B

        z=cresce(i,T['g1'],T['g2']); HG=tra(-2.6*z,4.9*z,1.6*z)@rot((1,0,0),44*z,CPI)@rot((0,0,1),-10*math.sin(math.pi*z),CPI); preme10(O,min(1.,h/.12),nel(HG)@MO)

        if nuova and i<9.4: v=1-cresce(i,-.8,5.6); d=1-cresce(i,5.0,8.0); tir=cresce(i,7.4,9.2); H=np.array([-3.2*d-26*v,-1.0*(1-tir)+34*v,-.2*d+9*v]); FM=FL10+H*np.array([1.,1.,1.]); molle=(1-tir)*(1-v)*1.6
        else: H=np.zeros(3); FM=FL10; molle=0.
        un.matrix_world=nel(tra(*H))@MU; a0=H0_+H; m=(a0+FM)/2+np.array([0,-molle,0]); fune=[a0*(1-t)**2+2*m*t*(1-t)+FM*t*t for t in np.linspace(0,1,24)]
        if i>T['l0']-1.:
            nu=M[:3,:3]@np.array([0,1.,0]); ct_=(M@np.r_[CPI+np.array([0,-.62,0]),1])[:3]; d_=FM-a0; Q_=a0+d_*(((ct_-a0)@nu)/(d_@nu)); v_=Q_-ct_; rv=np.linalg.norm(v_)
            if rv>4.3: E_=ct_+v_/rv*4.3; fune=[a0*(1-t)+E_*t for t in np.linspace(0,1,14)]+[E_*(1-t)+FM*t for t in np.linspace(.04,1,14)]
        S.posa(fune+coda_(FM+SG10*3.4,SG10))
        tl=cresce(i,T['l1']-4.4,T['l1']-1.2); G=Ps[0]*(1-tl)+P['tiene']*tl; G=G+np.r_[APRE10[:4]*1.6,np.zeros(12),APRE10[16:]]*math.sin(math.pi*tl)*.8; L.posa(G,tra(*(FM-FL10))@Ps[1],Ps[2]+(FM-FL10))

        KH=KM if i<T['v1']-1. else KT; mk=lambda: (Pk[0],KH@Pk[1],Pk[2]+(KH@np.r_[CPI,1])[:3]*np.array([.6,.6,.6])-CPI*.6); md=lambda an: (Pd[0],RG0@YG10(an)@Pd[1],Pd[2]); RG0=tra(0,h,0); iv=T['v1']-1.
        if i<=iv: X=mk()
        elif i<T['d0']:
            q=(i-iv)/(T['d0']-iv); PO=(G_MOLLE,palmo_a(R_,(-.80,-.52,-.30),(-.45,-.85,.35),CPI+np.array([12.5,10.5,5.5])),np.array([33.,31.,17.])); X=passa10(q/.52,mk(),PO,(0,1.5,0),1.) if q<.52 else passa10((q-.52)/.48,PO,md(-45.),(0,.8,0),.3)
        elif i<ia: G,TT,go=md(mano); TT=TT.copy(); TT[:3,3]+=np.array([0,1.1,0])*ap; X=(G+APRE10*.7*ap,TT,go)
        elif i<T['l0']:
            q=cresce(i,ia,ia+1.4)*(1-cresce(i,ie-1.2,ie)); p=(((i-ia)/4.)%1.)*8; j=int(p)%8; c=P['cammina']; X=(Pd[0]*(1-q)+(c[j]*(1-p%1)+c[(j+1)%8]*(p%1))*q,RG0@YG10(-15*math.sin(2*math.pi*(i-ia)/4.)*q)@Pd[1],Pd[2])
        elif i<=lm: X=(Pd[0],M@np.linalg.inv(A0)@RG0@Pd[1],Pd[2])
        elif i<=T['l1']: X=passa10(cresce(i,lm,T['l1']-.3),(Pd[0],Mm@np.linalg.inv(A0)@RG0@Pd[1],Pd[2]),P['porge'],(3.2,2.0,3.0),1.0)
        else:
            a_=P['porge']; b_=(Pg[0],HG@Pg[1],Pg[2]+np.array([0,3.,0])*z)
            X=passa10((i-T['l1']-.3)/(T['g0']-T['l1']-.3),a_,b_,(3.5,2.2,2.),1.1) if i<T['g0'] else (Pg[0]+APRE10*.5*(1-cresce(i,T['g0'],T['g1']-.4)),b_[1],b_[2])
        R_.posa(*X)
    return dict(n=142,anim=anim,camp=8,lastra=60,mobili=[g_,go_,k_,un,S.o]+list(k_.children)+L.O+R_.O,fuori_no=('ghiera10','guarnizione_su','chiave10','mano','spago10','uncino10'),mar=.03,ricalco=False)
@ripresa
def e10_ghiera(): return ghiera_m10('vecchia')
@ripresa
def e10_nuova(): return ghiera_m10('nuova')
# ---------- dentro il pavimento tagliato: l'uncino che aggancia il corpo, e la gomma grossa che si cambia dal buco ----------
C10L=eval(_ev('CAM10L','((15,21,57),(-2.5,1.2,-3),42,13,(-5,-2,1))'))
YS10=-2.0
def accorcia10(o,q=-9.4):
    o.data=o.data.copy(); M=o.matrix_world; mi=M.inverted()
    for v in o.data.vertices:
        p=M@v.co
        if p.z/K<q: p.z-=YS10*K; v.co=mi@p
    o.data.update()
def taglio_m10(intero=False):
    S=casa10(C10L,doccia=False,sotto=False); P=S.P; via=[P['griglia'],P['bicchiere'],*P['bicchiere'].children]+([P[k] for k in ('corpo','gomma_giu','ghiera','gomma_su','dado','gomma_tubo')]+list(P['corpo'].children)+[S.tubo] if intero else []); [bpy.data.objects.remove(o) for o in via]; [accorcia10(o) for o in ([P['acqua']] if intero else [P['corpo'],P['acqua']])]

    x0,x1=XP+16.8,107.; f0,f1=yt(x0)-RT-1.45,yt(x1)-RT-.2; V=[tuple(v3(x,y,z)) for z in (-RT-.25,3.) for x,y in ((x0,yt(x0)),(x0,f0),(x1,f1),(x1,yt(x1)))]; t=oggetto('t',V,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],M_MAS(),False); bm=bmesh.new(); bm.from_mesh(t.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(t.data); bm.free(); ma=[o for o in bpy.context.scene.objects if o.get('nome')=='massetto'][0]; scava(ma,[t]+([] if 'nicchia18' in globals() else [bl('t',XP-9.5,XP+17.,YM-.6,-3.45,-9.5,3.,M_MAS(),0)]))
    if intero:
        O=pezzi10(S.D); [bpy.data.objects.remove(q) for k_ in ('griglia','bicchiere','ghiera','gomma_su','gomma_giu','piatto','tubo') for q in [*O[k_].children,O.pop(k_)]]; bpy.context.view_layer.update()
        for o in O.values(): o.matrix_world=Matrix.Translation(v3(XP,0,0))@o.matrix_world
        bpy.context.view_layer.update(); accorcia10(O['corpo']); S.O=O; S.tubo=tubo_s([(XP+8.2,yt(XP+8.2),0),(107.,yt(107.),0)],RT,.18,S.D['pps'],'tubo_scarico',cavo=True); bpy.context.view_layer.update()
    return S
def arrivo10(a0,FM,molle):
    m=(a0+FM)/2+np.array([0,-2.*molle,0]); return [a0*(1-t)**2+2*m*t*(1-t)+FM*t*t for t in np.linspace(0,1,30)]
FL2=CPI+np.array([-8.4,14.0,.6]); H2_=CPI+np.array([0,-2.6,-.45]); SG2=(FL2-H2_)/np.linalg.norm(FL2-H2_); GOL2=np.array([-44.,20.,20.])
_PL={}
def prese_lega10(L,R_):
    if _PL: return _PL
    P=_PL; P['spago']=L.pugno(FL2,-SG2,(-.25,.45,.85),.55,u0=.7)+(GOL2,); go=np.array([27.,33.,24.]); c=H2_+np.array([0,-.25,0]); gm=G_MOLLE.copy(); gm[4:16]=[0,62,84,42,0,66,90,46,0,68,92,48]
    sez=lambda Q: np.where(Q[:,2]<.05,np.maximum(np.maximum(-4.4-Q[:,1],Q[:,1]+.45),4.15-np.hypot(Q[:,0]-XP,Q[:,2])),9.); gm[0:4]=(0,24,12,6); gm[16:21]=(6,12,0,6,5); m_=np.array([0,0,-.14])
    P['uncino']=R_.prendi({'t':(c-m_,m_),'i':(c+m_,-m_)},palmo_a(R_,(-.36,-.92,-.12),(0,-.12,1),c+np.array([3.9,10.4,.9])),sez,go=go,g0=gm,dice='uncino',dita=4.,storta=.5,prove=4)+(go,); return P
@ripresa
def e10_lega():
    S=taglio_m10(); L,R_=Man10('left'),Man10('right'); P=prese_lega10(L,R_); un=uncino10(); Sp=Spago10(); MU=Matrix.Translation(v3(XP,0,0)); g,T,go=P['spago']; gu,Tu,gou=P['uncino']
    def anim(f):
        i=f/1.25; giu=cresce(i,1.5,9.5); la=cresce(i,9.,13.5); su=cresce(i,16.,20.5); lascia=cresce(i,13.8,20.)
        H=np.array([-2.3*(1-la),9.4*(1-giu)-1.15*(1-su),0.]); un.matrix_world=nel(tra(*H))@MU; a0=H2_+H; FM=FL2+np.array([0,-1.15*(1-su)-.0,0]); Sp.posa(arrivo10(a0,FM,1.3*(1-su)*(.35+.65*giu)+.0)+coda10(FM+SG2*3.4,SG2,7.5,1.7,(-.15,0,.2))); L.posa(g,tra(*(FM-FL2))@T,go)
        w=lascia; R_.posa(gu+APRE10*.9*min(1.,w*4),tra(*(H*(1-w)+np.array([1.5,0,0])*w))@tra(*(np.array([44.,22.,16.])*w**1.5+np.array([0,3.5,0])*math.sin(math.pi*min(1.,w*1.2))*(w<.84)))@Tu,gou+np.array([44.,22.,16.])*w)
    return dict(n=25*1.25,anim=anim,camp=10,lastra=64,mobili=[un,Sp.o]+L.O+R_.O,fuori_no=('mano','spago10','uncino10'),mar=.03,ricalco=False)
# ---------- la gomma grossa: si piega, passa dal buco, e si riapre ----------
class Gomma10:
    def __init__(s,m,nf=132,nome='guarnizione10'):
        s.nf=nf; P=[]
        for x,y,a0 in ((1-.10,.5,0),(-1+.10,.5,1),(-1+.10,-.5,2),(1-.10,-.5,3)): P+=[(x+.10*math.cos(math.radians(a0*90+d)),y,math.sin(math.radians(a0*90+d))) for d in (0,45,90)]
        s.P=P; k=s.k=len(P); F=[(i*k+j,i*k+(j+1)%k,((i+1)%nf)*k+(j+1)%k,((i+1)%nf)*k+j) for i in range(nf) for j in range(k)]; s.o=oggetto(nome,[(0,0,0)]*(nf*k),F,m); s.o['nome']=nome; s.fi=np.arange(nf)*2*np.pi/nf
    def posa(s,C,E,sp=.4,largo=1.0):
        T=np.roll(C,-1,0)-np.roll(C,1,0); T/=np.linalg.norm(T,axis=1)[:,None]; E=E-T*(E*T).sum(1)[:,None]; E/=np.linalg.norm(E,axis=1)[:,None]; N_=np.cross(E,T); N_*=np.sign((N_*np.array([0,1.,0])).sum(1).mean()+1e-9) if abs((N_[:,1]).mean())>.2 else 1.; r=.10
        V=np.stack([C+E*x*largo+N_*(y*(sp-2*r)+r*q) for x,y,q in s.P],1).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update(); s.C,s.E,s.N=C,E,N_
def _pc(w,W,Y): from scipy.interpolate import PchipInterpolator; return PchipInterpolator(W,Y)(np.clip(w,0,1))
def strada_gomma10(fi,u,ys,yf=5.3,de=.8,rp=3.95,xf=-1.0,tilt=0.):
    dh=(1-np.cos(fi))/2; w=np.clip(u*(1+de)-de*dh,0,1); W_=(0,.16,.34,.56,.78,1.); r=_pc(w,W_,(5.8,5.35,rp,rp,4.9,5.8)); fz=(fi+np.pi)%(2*np.pi)-np.pi; r=r-1.0*np.exp(-(fz/.62)**2)*_pc(w,(0,.20,.34,.58,.80,1.),(0,.35,1.,1.,.3,0)); y=_pc(w,W_,(ys,ys+.25,-3.6,-.4,2.6,yf)); th=np.radians(_pc(w,(0,.12,.32,.60,.92,1.),(0,16,90,90,4,0))); x0=_pc(w,(0,.5,1.),(0,0,xf)); c,s_=np.cos(fi),np.sin(fi)
    C=np.c_[x0+r*c,y,r*s_]; E=np.c_[c*np.cos(th),-np.sin(th),s_*np.cos(th)]
    if tilt: M=rot((1,0,0),tilt,(xf,yf,0)); C=C@M[:3,:3].T+M[:3,3]; E=E@M[:3,:3].T
    return C+CPI,E,w
YT_=-3.40
def prese_sotto10(L,R_):
    if 'spinge' in _PL: return _PL
    P=prese_lega10(L,R_); go=np.array([26.,34.,18.]); gm=G_MOLLE.copy(); gm[8:16]=[0,44,64,36,0,48,66,38]
    c=CPI+np.array([0,-3.65,0]); sopra=lambda Q: Q[:,1]+.80; buco=lambda Q: np.where(Q[:,1]>YT_-.3,np.where(Q[:,1]<-.95,4.7-np.hypot(Q[:,0]-XP,Q[:,2]),9.),np.where(Q[:,1]>-3.6,9.,4.6-np.hypot(Q[:,0]-XP,Q[:,2]))); ct={'i':(c+AZ(12,3.75),(0.35,-1,0)),'m':(c+AZ(-16,3.75),(.35,-1,0)),'t':(c+AZ(188,3.75),(-.35,-1,0))}
    P['spinge']=R_.prendi(ct,palmo_a(R_,(-.30,-.93,-.12),(-1,-.1,.2),c+np.array([3.0,8.6,.8])),buco,go=go,g0=gm,dice='spinge il corpo',nn=.3)+(go,)

    def pizzico(q,e,n,D,Pa,nome,st=.3): q=np.array(q,float); e=np.array(e,float); n=np.array(n,float); ct={'t':(q-n*.20,n),'i':(q+n*.20+np.array([0,0,-.9]),-n),'m':(q+n*.20+np.array([0,0,.9]),-n)}; return R_.prendi(ct,palmo_a(R_,D,Pa,q-np.array(D)*8.6),sopra if q[1]>2 else None,go=go,g0=gm,dice=nome,prove=4,storta=st)+(go,)
    lastra=lambda Q: np.maximum(np.maximum(-3.4-Q[:,1],Q[:,1]+.95),4.72-np.hypot(Q[:,0]-XP,Q[:,2])); gc=G_MOLLE.copy(); gc[0:8]=[0,34,10,6,0,36,10,6]; gc[8:16]=[0,66,88,46,0,70,92,48]; pb=np.ones(21); pb[[2,3,6,7]]=5.; qb=CPI+np.array([2.85,-2.5,0]); ct={'t':(qb+(-.2,0,.1),(1,0,0)),'i':(qb+(.2,0,-.7),(-1,0,0)),'m':(qb+(.2,.1,.8),(-1,0,0))}; P['piz_b']=R_.prendi(ct,palmo_a(R_,(-.45,-.88,-.10),(-1,0,.12),qb+np.array([6.0,7.4,1.4])),lastra,go=np.array([31.,33.,22.]),g0=gc,dice='gomma nel buco',storta=.6,prove=4,pg=pb)+(np.array([31.,33.,22.]),)
    P['piz_v']=pizzico(CPI+np.array([3.95,0.,0]),(0,-1,0),(1,0,0),(-.25,-.95,-.1),(-1,.2,0),'gomma dritta'); P['piz_o']=pizzico(CPI+np.array([5.8-2.0,5.2,0]),(1,0,0),(0,1,0),(-.84,-.52,-.14),(-.35,.85,.1),'gomma in piano',.7); return P
@ripresa
def e10_sotto():
    S=taglio_m10(True); L,R_=Man10('left'),Man10('right'); P=prese_sotto10(L,R_); un=uncino10(); Sp=Spago10(q=460); _,_,coda_=griglia_a_terra10(S.D,XP-15.5,-9.5,-25.); MU=Matrix.Translation(v3(XP,0,0)); O=S.O; M0={k:o.matrix_world.copy() for k,o in O.items()}; Ma=S.P['acqua'].matrix_world.copy(); Mt=S.tubo.matrix_world.copy(); gv=mat('gomma_v10',c=(.12,.095,.07),r=.85)[0]; V_=Gomma10(gv); N_=Gomma10(S.D['go']); rg=np.random.default_rng(5); on=.05*np.sin(3*V_.fi+1)+.03*np.sin(7*V_.fi)
    g,T,go=P['spago']; TM=[]; [TM.extend([o]+list(o.children)) for o in O.values()]
    def corpo(i): return -.10-1.20*cresce(i,2.,10.)+1.20*cresce(i,78.5,91.5)
    def anim(f):
        i=f/1.25; yb=corpo(i); D_=tra(0,yb,0)
        for k,o in O.items(): o.matrix_world=nel(D_)@M0[k]
        S.P['acqua'].matrix_world=nel(D_)@Ma; un.matrix_world=nel(D_)@MU; pf=(107.,yt(107.),0); S.tubo.matrix_world=nel(rot((0,0,1),math.degrees(-yb/(107.-XP-8.2)),pf))@Mt
        fl=-3.60+yb; sp=min(.40,max(.28,YT_-fl)); vecchia=i<42
        if vecchia: u=min(1.,max(0.,(i-12.)/22.)); u=.35*u+.65*sm(u); ti=34*cresce(i,33.,38.5); ox=0.
        else: u=.82*(1-sm(min(1.,max(0.,(i-45.)/21.)))*.93)-.0574*cresce(i,64.,70.5); u=max(0.,u); ti=0.; ox=.30*(1-cresce(i,70.6,72.6))
        G=V_ if vecchia else N_; C,E,w=strada_gomma10(G.fi,u,fl+sp/2,tilt=ti); C=C+np.array([ox*(1-min(1.,u*3)),0,0])
        if vecchia: C[:,1]+=on*np.clip(w*3,0,1)
        G.posa(C,E,sp); V_.o.hide_render=not vecchia; N_.o.hide_render=vecchia

        lo=cresce(i,1.5,9.)*(1-cresce(i,76.5,79.5)); FM=FL2+np.array([0,yb+.10-.75*lo,0]); a0=H2_+np.array([0,yb,0]); Sp.posa(arrivo10(a0,FM,1.1*lo)+coda_(FM+SG2*3.4,SG2)); L.posa(g,tra(*(FM-FL2))@T,go)

        q=G.C[0]; wv=float(w[0]); th=math.degrees(math.atan2(-E[0,1],E[0,0])); a=min(1.,max(0.,th/90.)); pv,po=P['piz_v'],P['piz_o']
        def alla_gomma():
            qv,qo=CPI+np.array([3.95,0.,0]),CPI+np.array([3.8,5.2,0]); Tv=tra(*(q-qv))@pv[1]; To=tra(*(q-qo))@po[1]; al=a if wv>.45 else 1.; X=slerpT(To,Tv,al); X[:3,3]=To[:3,3]*(1-al)+Tv[:3,3]*al; g_=po[0]*(1-al)+pv[0]*al; go_=pv[2]+np.array([0,.45*max(0,q[1]),0])
            pb=P['piz_b']; orlo=G.C[0]-G.E[0]*.75; orlo=np.array([min(orlo[0],XP+2.85+max(0,orlo[1]+.4)),orlo[1],orlo[2]]); Tb=tra(*(orlo-(CPI+np.array([2.85,-2.5,0]))))@pb[1]; be=cresce(wv,.50,.72); k=1-be
            if k>0: Y=slerpT(X,Tb,k); Y[:3,3]=X[:3,3]*(1-k)+Tb[:3,3]*k+np.array([-.5,1.2,.5])*math.sin(math.pi*k); X=Y; g_=g_*(1-k)+pb[0]*k; go_=go_*(1-k)+pb[2]*k
            return (g_,X,go_)
        sg=P['spinge']; A_=(sg[0],D_@tra(0,.10,0)@sg[1],sg[2]); via=(G_MOLLE,tra(48,24,12)@sg[1],sg[2]+np.array([48,24,12]))
        if i<=10.2: X=A_
        elif i<13.: X=passa10((i-10.2)/2.8,A_,alla_gomma(),(0,1.2,0),.5)
        elif i<66.: X=alla_gomma()
        elif i<71.: X=passa10((i-66.)/5.,alla_gomma(),(sg[0],D_@tra(.3,.1,0)@sg[1],sg[2]),(-.7,2.2,1.2),.4)
        elif i<72.8: X=(sg[0],D_@tra(.3+ox-.3,.1,0)@sg[1],sg[2])
        else: X=passa10((i-72.8)/5.6,(sg[0],D_@tra(0,.1,0)@sg[1],sg[2]),via,(0,3.,0),.6)
        R_.posa(*X)
    return dict(n=95*1.25,anim=anim,camp=10,lastra=64,mobili=[un,Sp.o,V_.o,N_.o,S.tubo,S.P['acqua']]+TM+L.O+R_.O,fuori_no=('mano','spago10','uncino10','guarnizione10','piletta'),mar=.03,ricalco=False)
# ---------- il panno intorno al buco, e poi il dito sotto il bordo ----------
CI10=lambda a,r,y=0.: np.array([r*math.cos(math.radians(a)),y,r*math.sin(math.radians(a))])
SUP10=lambda x,z: -.95+.95*np.minimum(1,np.hypot(np.asarray(x,float)-XP,np.asarray(z,float))/42)
def ditale10(m,g,T,mo):
    M=m.giunti(g); q=lambda n: M[m.ix['index-finger'+n]]; t=q('-tip'); p0=t[:3,3]*100; av=-t[:3,2]; P=np.array([p0+av*.98,p0,q('-phalanx-distal')[:3,3]*100,q('-phalanx-intermediate')[:3,3]*100,q('-phalanx-proximal')[:3,3]*100*.45+q('-phalanx-intermediate')[:3,3]*100*.55]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    from scipy.interpolate import PchipInterpolator as _P; ns,nk=54,90; s=np.linspace(0,5.4,ns); C=np.c_[[_P(d,P[:,k])(np.minimum(s,d[-1])) for k in range(3)]].T; tg=np.gradient(C,axis=0); tg/=np.linalg.norm(tg,axis=1)[:,None]+1e-9; up=t[:3,1].copy(); V=[]; f=np.arange(nk)*2*np.pi/nk; rg=np.random.default_rng(8)
    for i in range(ns):
        e=tg[i]; up=up-e*(up@e); up/=np.linalg.norm(up); w=np.cross(e,up); k=s[i]; r=.80*math.sqrt(max(0.,1-(1-min(1.,k/.85))**2)) if k<.85 else .80+.10*(k-.85)/2.2 if k<3.05 else .90+max(0.,k-3.6)**1.35*.60; a=.012+.05*sm((k-.9)/1.6)+.20*sm((k-3.4)/2.0); on=1+a*(np.cos(5*f+1.1+.25*k)+.55*np.cos(9*f-.7+.4*k)+.3*np.cos(14*f+2.)); V.append(C[i]+(r*on*np.cos(f))[:,None]*up+(r*on*np.sin(f))[:,None]*w-e*(.35*max(0.,k-3.6)*np.cos(3*f+.6))[:,None])
    V=np.concatenate(V); I=np.arange(ns*nk).reshape(ns,nk); F=np.stack([I[:-1],np.roll(I[:-1],-1,1),np.roll(I[1:],-1,1),I[1:]],-1).reshape(-1,4); o=oggetto('panno_dito',np.c_[V[:,0],V[:,1],V[:,2]].tolist(),F.tolist(),mo); o['nome']='panno'; s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=.10; s_.offset=1
    sp=mat('resto_panno10',c=(.075,.062,.045),r=.85)[0]; o.data.materials.append(sp); y=s.repeat(nk); lato=((V-C.repeat(nk,0))@(-t[:3,1])); q_=(y<1.7)&(lato>-.1+.35*np.sin(9*np.tile(f,ns)+3*y)); L=[p.index for p in o.data.polygons if q_[list(p.vertices)].mean()>.5]; return o,L
_PN={}
def prese_panno10(R_):
    if _PN: return _PN
    P=_PN; go=np.array([25.,20.,17.]); g0=np.array([-5,30,16,8, 0,32,16,8, 4,32,18,9, 8,30,20,10, 14,16,0,14,10],float); ct={k:(np.array(p),(0,-1,0)) for k,p in dict(i=(-2.3,.80,-1.7),m=(-2.9,.80,.1),a=(-2.6,.80,1.9),p=(-1.5,.75,3.4),t=(1.0,.75,-2.9)).items()}
    P['panno']=R_.prendi(ct,palmo_a(R_,(-.90,-.38,-.20),(-.38,-.92,.05),np.array([5.6,4.3,1.6])),lambda Q: Q[:,1]-.02,go=go,g0=g0,dice='panno',prove=4,tt=1.2)+(go,)
    lastra=lambda Q: np.maximum(np.maximum(-3.4-Q[:,1],Q[:,1]-SUP10(Q[:,0],Q[:,2])),4.72-np.hypot(Q[:,0]-XP,Q[:,2])); corpo=lambda Q: np.maximum(np.maximum(Q[:,1]+5.1,-5.75-Q[:,1]),np.maximum(4.74-np.hypot(Q[:,0]-XP,Q[:,2]),np.hypot(Q[:,0]-XP,Q[:,2])-6.9))
    go2=np.array([20.,34.,5.]); g1=G_MOLLE.copy(); g1[0:4]=(0,14,42,40); g1[4:16]=[0,74,86,44,0,78,90,48,0,80,92,50]; g1[16:21]=(20,24,0,26,26); pg=np.ones(21); pg[4:16]=4.; P['sotto']=R_.prendi({'i':(CPI+np.array([6.0,-3.52,.3]),(0,1,0))},palmo_a(R_,(-.42,-.90,.02),(.90,-.42,0),CPI+np.array([5.6,5.0,-.6])),lambda Q: np.minimum(lastra(Q),corpo(Q)),go=go2,g0=g1,dice='dito sotto',prove=5,pg=pg,storta=.7)+(go2,); return P
@ripresa
def e10_pulisce():
    O=bagno_sopra(C10S,'nuova'); [setattr(q,'hide_render',True) for k in ('griglia','bicchiere','ghiera','gomma_su','gomma_giu') for q in (O[k],*O[k].children)]; giu=nel(tra(0,-1.5,0)); O['corpo'].matrix_world=giu@O['corpo'].matrix_world
    for q in bpy.context.scene.objects:
        if q.get('nome')=='acqua': q.matrix_world=giu@q.matrix_world
    un=uncino10(); un.matrix_world=giu@Matrix.Translation(v3(XP,0,0)); Sp=Spago10(q=460); AS=165.; e_=CPI+CI10(AS,4.72);
    cg=CPI+CI10(AS,17.); _,Mg_,_=griglia_a_terra10(O['_D'],cg[0],cg[2],180.-AS)
    Sp.posa(legata10(Mg_,[H0_+np.array([0,-1.5,0]),H0_+np.array([-1.6,-.6,.4]),e_+np.array([.25,-.75,0]),e_+np.array([.10,-.02,0]),e_+np.array([-.35,.17,.05])]+[e_+CI10(AS,1.6)+np.array([0,.12,0])]))
    A_,p=attrezzo('panno'); OP=A_.oggetti('a.panno'); rg=np.random.default_rng(6); m=[mat('resto10%d'%i,c=c,r=.7)[0] for i,c in enumerate(((.16,.13,.09),(.36,.31,.22),(.07,.06,.05)))]; RS=[]
    for i in range(100):
        a=(AS+25+rg.uniform(0,308))%360; r=5.15+abs(rg.normal(0,.75)); n=rg.integers(3,7); L=[(lambda x,z: (x,float(SUP10(x,z))+.02,z))(*(CPI+CI10(a+rg.normal(0,2.),r+rg.normal(0,.16)))[[0,2]]) for _ in range(n)]; o=palline([tuple(v3(*q)) for q in L],[rg.uniform(.05,.17)*K for _ in L],m[i%3],'sporco10',8,6); RS.append(((a-AS)%360,o))
    R_=Man10('right'); P=prese_panno10(R_); gp,Tp,gop=P['panno']; gd,Td,god=P['sotto']; D_,LS=ditale10(R_,gd,Td,OP[0].material_slots[0].material); spalla=np.array([XP+44.,0,30.]); RB_=6.3
    def anim(f):
        i=f/1.25; t=fra1(i,9.,42.); a=51+274*(t+.012*math.sin(2*math.pi*3*t)); en=1-cresce(i,2.6,8.6); us=cresce(i,42.6,48.6); c=CPI+CI10(AS+a,RB_); c[1]=float(SUP10(c[0],c[2]))+.03; h=lambda w: math.degrees(math.atan2(-(w[2]-c[2]),w[0]-c[0])); yaw=.75*(h(spalla)-math.degrees(math.atan2(-30.,44.))); via=np.array([46.,17.,12.])*en+np.array([48.,20.,12.])*us+np.array([0,3.4,0])*(math.sin(math.pi*min(1,en))+math.sin(math.pi*min(1,us))); U=tra(*(c+via))@rot((0,1,0),yaw)
        strofina=.30*math.sin(2*math.pi*i/3.2)*(9<i<42); U=U@tra(strofina,0,0); p.matrix_basis=W0@Matrix(U@tra(-.6,.03,.6))@Matrix.Rotation(math.radians(28),4,'Y')@Matrix.Diagonal((.56,.20,.56,1.)); fase2=i>48.4
        [setattr(o,'hide_render',a>=b-9 and i>8.6) for b,o in RS]; [setattr(o,'hide_render',fase2 or i<2.6) for o in OP]; D_.hide_render=not fase2 or i>73.4
        if not fase2: R_.posa(gp+APRE10*.0,U@Tp,(U@np.r_[gop,1])[:3]*np.array([1,0,1])+np.array([0,c[1]+via[1]+gop[1],0])); R_.mo.hide_render=i<2.6; return
        e2=1-cresce(i,48.6,53.2); g2=cresce(i,51.6,55.4); u2=cresce(i,65.8,69.0); o2=cresce(i,68.,73.4); th=6-34*math.cos(2*math.pi*fra1(i,55.4,65.8)); su=(1-g2)+u2; vv=np.array([46.,18.,12.])*e2+np.array([48.,20.,12.])*o2; ent=np.array([-2.9*min(1.,su*1.6),5.6*su,0])
        W_=tra(*vv)@YG10(th)@tra(*ent); R_.posa(gd,W_@Td,(W_@np.r_[god,1])[:3]); R_.mo.hide_render=False; D_.matrix_world=Matrix(W0N@W_@Td)
        for q in LS: D_.data.polygons[q].material_index=1 if i>60 else 0
        D_.data.update()
    return dict(n=92,anim=anim,camp=8,lastra=60,mobili=OP+[D_]+[o for _,o in RS]+R_.O,mar=.03,ricalco=False,fuori_no=('mano','panno'))
# ---------- il piatto si alza in due: quattro mani, una persona per lato ----------
def alto_p10(x,z): b=np.minimum(np.minimum(x+45,35-x),np.minimum(z+41.,41.-z)); q=np.clip(b/3.2,0,1); q=q*q*(3-2*q); return 1.5*(1-q)+q*(-.95+.95*np.minimum(1,np.hypot(x-XP,z)/42))
def forma_p10(P): x,y,z=P[:,0],P[:,1],P[:,2]; return np.maximum.reduce([-3.4-y,(y-alto_p10(np.clip(x,-45,35),np.clip(z,-41,41)))*.9,np.abs(x+5)-40.,np.abs(z)-41.])
_PV={}; ZD10=(14.,-8.)
def prese_piatto10(S1,D1,S2,D2):
    if _PV: return _PV
    g0=np.array([0,10,14,8]*4+[6,18,0,16,12],float); piana=np.array([-3,6,8,5, 0,6,8,5, 3,7,9,6, 6,9,10,7, 18,6,0,8,8],float)
    def sotto(m,l,z,go,nome,den,st=.3):
        az=l*(1 if m.dx else -1); ex=35. if l>0 else -45.; ct={k:(np.array([ex-l*(den-dd),-3.42,z+az*dz]),(0,1,0)) for k,dz,dd in (('i',-2.4,.4),('m',-.5,0.),('a',1.4,.1),('p',3.2,.8))}; zt=z-3.0*az; xt=ex-l*min(2.6,den+.2); ct['t']=(np.array([xt,float(alto_p10(np.array([xt]),np.array([zt]))[0])+.02,zt]),(-l*.35,-1,0)); return m.prendi(ct,palmo_a(m,np.array([-l*1.,.10,0]),np.array([l*.12,1.,0]),np.array([ex+l*(6.7-den),-4.3,z])),forma_p10,go=go,g0=g0,dice=nome,storta=st)+(go,)
    pav=lambda x,z: np.where((x>35.4)&(np.abs(z)<20.5),np.where((x<38.0)&(np.minimum(np.abs(z-ZD10[0]),np.abs(z-ZD10[1]))<5.2),-6.0,-1.45),np.where((x<35.4)&(x>-45.3)&(np.abs(z)<41.2),-9.,.02))
    def uncino(m,l,z,go,nome):
        az=l*(1 if m.dx else -1); ex=35.; ct={k:(np.array([ex-l*.20,-3.44,z+az*dz]),(-l*.55,.83,0)) for k,dz in (('i',-2.7),('m',-.7),('a',1.3),('p',3.2))}; zt=z-3.2*az; ct['t']=(np.array([ex-l*2.0,float(alto_p10(np.array([ex-l*2.0]),np.array([zt]))[0])+.02,zt]),(-l*.25,-1,0)); gu=np.array([0,14,24,34]*4+[4,20,0,18,14],float); return m.prendi(ct,palmo_a(m,np.array([-l*.16,-.98,0]),np.array([-l*.98,.16,0]),np.array([ex+l*3.0,5.0,z])),lambda Q: np.minimum(forma_p10(Q),Q[:,1]-pav(Q[:,0],Q[:,2])),go=go,g0=gu,dice=nome,storta=.3,prove=5)+(go,)
    P=_PV; P['D1']=sotto(D1,-1,29.,np.array([-88.,-8.,52.]),'sinistra, vicina',5.9); P['S1']=sotto(S1,-1,-3.,np.array([-94.,-6.,4.]),'sinistra, lontana',5.9); P['S2']=sotto(S2,1,22.,np.array([80.,-8.,44.]),'destra, vicina',5.9); P['D2']=sotto(D2,1,-4.,np.array([86.,-6.,3.]),'destra, lontana',5.9); P['pS2']=uncino(S2,1,ZD10[0],np.array([62.,30.,30.]),'destra, vicina, di fianco'); P['pD2']=uncino(D2,1,ZD10[1],np.array([66.,30.,-3.]),'destra, lontana, di fianco')
    for k,m,z,go in (('pD1',D1,27.,np.array([-80.,26.,44.])),('pS1',S1,-3.,np.array([-84.,26.,4.]))):
        T0=palmo_a(m,np.array([.96,-.10,-.14 if k=='pD1' else .06]),np.array([0,-1.,0]),np.array([-38.5,float(alto_p10(np.array([-38.5]),np.array([z]))[0])+1.6,z])); Q=m.punti(piana,T0)[0]; ct={d:(np.array([q[0],float(alto_p10(q[:1],q[2:])[0])+.02,q[2]]),(0,-1,0)) for d,q in Q.items()}; P[k]=m.prendi(ct,T0,forma_p10,go=go,g0=piana,dice=k,storta=.3,tt=.6)+(go,)
    return P
from scipy.interpolate import PchipInterpolator as _PI
def passa_sotto10(u,m,A,B):
    u=min(1.,max(0.,u)); e=u*u*(3-2*u); t=[0,.34,.62,1.]; r=float(_PI(t,[0,.30,.92,1.])(u)); o=min(1.,u/.15)*min(1.,(1-u)/.15); g=A[0]*(1-e)+B[0]*e-np.array([0,6,8,4]*4+[14,8,0,4,4],float)*.6*o
    a,b=m.punti(A[0],A[1])[0]['m'],m.punti(B[0],B[1])[0]['m']; W=np.array([a,[-48.4,3.4,a[2]*.7+b[2]*.3],[-49.2,-3.8,b[2]],b]); w=np.array([float(_PI(t,W[:,q])(u)) for q in range(3)]); T=rot((0,0,1),-15*cresce(u,.12,.45)*(1-cresce(u,.70,1.)))@slerpT(A[1],B[1],r); T[:3,3]+=w-m.punti(g,T)[0]['m']; return g,T
@ripresa
def e10_via_piatto():
    O=aperto10(C10W); o,X,Z,H,b=O['_M']; I=intero10(O['_M']); via_calcinacci(); n1=rum10(X,Z,1.3,51)
    for z in ZD10: w=np.clip(1.3-np.maximum(np.abs(X-36.5+.12*n1)/2.7,np.abs(Z-z+.25*n1)/5.3),0,.3)/.3; w=w*w*(3-2*w); I=np.minimum(I,I*(1-w)+(-6.9+.15*n1)*w)
    quota10(o,X,Z,I); D=O['_D']; P=piatto_intero10(D['pi']); bpy.context.view_layer.update(); P0=P.matrix_world.copy(); S1,D1,S2,D2=Man10('left',60.),Man10('right',60.),Man10('left',60.),Man10('right',90.); G=prese_piatto10(S1,D1,S2,D2); MA=dict(S1=S1,D1=D1,S2=S2,D2=D2); c=(0,0,-40.6)
    def alza(i):
        return 1.6*cresce(i,2.6,4.6)+1.5*cresce(i,5.4,7.3)+1.5*cresce(i,8.1,10.)+6.4*cresce(i,12.8,16.4)+43.*cresce(i,19.6,36.)
    def anim(f):
        i=f/1.25; a=alza(i); w=fra1(i,46.4,58.); v=w*w*(1.55-.55*w); PM=tra(-12*v,98*v,30*v)@rot((1,0,0),-a-14*v,c); P.matrix_world=nel(PM)@P0; P.hide_render=v>.985
        for k,m in MA.items():
            g,T,go=G[k]; l=-1 if k in ('S1','D1') else 1; e=(PM@np.r_[go,1])[:3]; al=min(1.,a/54.); X_=(g,PM@T,np.array([e[0],(e[1]-98*v)*.55+98*v+9.+6*(1-al),e[2]])); t0=dict(D1=10.2,S1=15.2,S2=15.9,D2=19.6)[k]; u=fra1(i,t0,t0+(4.8 if l<0 else 3.6)); q=G['p'+k]
            if u<1: A_=(q[0],PM@q[1],(PM@np.r_[q[2],1])[:3]); X_=A_ if u<=0 else passa10(u,A_,X_,(9.,2.4,1.5),.5) if l>0 else (lambda gT,h: (gT[0],PM@gT[1],A_[2]*(1-h)+X_[2]*h))(passa_sotto10(u,m,q,(g,T)),u*u*(3-2*u))
            m.posa(*X_); m.mo.hide_render=v>.985
    return dict(n=74,anim=anim,camp=10,lastra=64,mobili=[P]+[q for m in MA.values() for q in m.O],mar=.02,ricalco=False,fuori_no=('mano','piatto'))
# ---------- la malta: la mano tiene la cazzuola per il manico, spinge sotto il tubo con la punta, e poi liscia quasi in piano ----------
TL10=[(12.6,-13.8,10.,12,19,-3.0,'p'),(15.4,-13.2,2.6,12,21,-4.6,'s'),(17.4,-15.4,8.5,10,18,-2.9,'p'),(20.,-15.4,-1.,10,20,-4.4,'s'),(22.4,-17.6,6.,10,9,-3.40,'l'),(27.,-17.8,-7.5,8,9,-3.40,'l'),
      (30.2,-11.6,-8.4,8,23,-2.7,'p'),(32.6,-10.6,-11.9,10,25,-4.2,'s'),(35.,-4.2,-8.8,14,23,-2.7,'p'),(37.4,-3.2,-12.,16,25,-4.2,'s'),(39.8,3.6,-6.2,20,27,-2.4,'p'),(42.,4.2,-9.2,20,27,-3.7,'s'),
      (45.,4.2,12.5,16,19,-3.0,'p'),(47.6,3.4,7.6,16,21,-4.6,'s'),(49.4,-4.4,13.,14,19,-3.0,'p'),(52.,-4.4,8.2,14,21,-4.6,'s'),(54.6,-11.,8.6,8,9,-3.40,'l'),(60.,3.8,8.6,16,9,-3.40,'l')]
for _k,_x in enumerate((9.6,21.,32.5,43.8)): _t=62.+_k*10.3; TL10+=[(_t+.6,_x+1.4,11.5,15,18,-2.9 if _x<33 else -1.4,'p'),(_t+3.2,_x+1.,3.3,14,23,-5.1,'s'),(_t+5.2,_x-4.2,-6.8,12,8,-3.40 if _x<35 else -2.4,'l'),(_t+9.4,_x+6.6,-6.8,12,8,-3.40 if _x+6<35 else -1.6,'l')]
TL10=[(9.6,2.,17.,26,24,8.,'v')]+TL10+[(106.,66.,20.,24,26,12.,'v'),(112.,98.,38.,24,26,26.,'v')]
def cazzuola10(i):
    if i<=TL10[0][0]: k=TL10[0]; u=1-cresce(i,3.5,9.6); return np.array([k[1]+46*u,k[5]+20*u,k[2]+34*u]),k[3],k[4],'v'
    for a,b_ in zip(TL10,TL10[1:]):
        if a[0]<=i<=b_[0]:
            u=(i-a[0])/(b_[0]-a[0]); m='l' if a[6]==b_[6]=='l' else 's' if a[6]=='p' and b_[6]=='s' else 'v'; e=u if m=='l' else sm(u); p=np.array([a[1],a[5],a[2]])*(1-e)+np.array([b_[1],b_[5],b_[2]])*e; d=math.hypot(b_[1]-a[1],b_[2]-a[2]); return p+np.array([0,min(3.4,.8+.24*d)*math.sin(math.pi*e) if m=='v' else 0.,0]),a[3]+(b_[3]-a[3])*e,a[4]+(b_[4]-a[4])*e,m
    k=TL10[-1]; return np.array([k[1],k[5],k[2]]),k[3],k[4],'v'
def posa_caz10(p,h,t):
    h,t=math.radians(h),math.radians(t); Y=np.array([math.sin(h)*math.cos(t),math.sin(t),math.cos(h)*math.cos(t)]); N_=np.array([-math.sin(h)*math.sin(t),math.cos(t),-math.cos(h)*math.sin(t)]); M=np.eye(4); M[:3,0],M[:3,1],M[:3,2]=np.cross(Y,N_),Y,N_; M[:3,3]=np.array(p,float)-Y*.27; return M
@ripresa
def e10_malta():
    O=aperto10(C10R); o,X,Z,H,b=O['_M']; via_calcinacci(); n1,n2,n3=rum10(X,Z,6,31),rum10(X,Z,1.6,32),rum10(X,Z,.8,33); gr=H<b-.12; r_=np.hypot(X-XP,Z); H1=b+.08*n1+.05*n2+.05*np.sin(X*1.1+Z*.35); H1=np.maximum(H1,-3.24+.04*n2-2.*np.clip(np.maximum(np.abs(X-XP-9.55)-1.3,np.abs(Z)-1.1),0,1)); H1=np.where(gr,H1,H-.35)
    e=np.where(X>XP+6.,np.minimum(np.abs(Z)-2.3,np.maximum(r_-7.3,-9)),r_-7.3); e=np.where((X>XP+6)&(X<XP+11.2),np.minimum(e,np.abs(Z)-3.5),e); w=np.clip((e-.3+.35*n2)/2.1,0,1); w=w*w*(3-2*w); mu=np.clip(1-((e-4.2+.8*n1)/3.6)**2,0,1); cu=-3.7+(1.15+.75*n1+.42*n2+.2*n3)*mu**.6; H0=np.where(gr|(mu>.05),np.maximum(H-.5,(-10.6+.5*n2)*(1-w)+cu*w),H-.6); H0=np.where(X>57.,H-.6,H0); H2=np.minimum(H0,b+.55+.25*n2); H2=np.where(gr,np.maximum(H2,-4.15+.25*n1+.2*n2),H2)
    T1=np.full_like(X,103.); T2=np.full_like(X,103.)
    for i in np.arange(11.,103.,.2):
        p,h,t,q=cazzuola10(i); h=math.radians(h); s=(X-p[0])*math.sin(h)+(Z-p[2])*math.cos(h); l=(X-p[0])*math.cos(h)-(Z-p[2])*math.sin(h)
        if q=='s': T1=np.where((np.hypot(s-.8,l*.85)<5.4+.7*n1)&(T1>i),i,T1)
        if q=='l' and t<16: T2=np.where((np.abs(l)<6.6)&(s>-1.2)&(s<15.8)&(T2>i),i,T2)
    T1=np.minimum(T1,T2); m,_=mat('malta_f10',c=(.235,.225,.205),r=.42,coat=.25); F=[]; ny,nx=X.shape; I=np.arange(ny*nx).reshape(ny,nx); g_=cv2.dilate((gr&(X<57.4)).astype(np.uint8),np.ones((9,9),np.uint8))>0; k_=g_[:-1,:-1]|g_[1:,1:]|g_[1:,:-1]|g_[:-1,1:]; F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1)[k_]; M=oggetto('malta10',np.stack([X*K,-Z*K,(H-.5)*K],-1).reshape(-1,3).tolist(),F.tolist(),m); M['nome']='malta10'; A_,c=attrezzo('cazzuola'); OC=A_.oggetti('a.cazzuola'); torn_s('tappo10',[(0,-.35),(5.0,-.35),(5.6,.15),(5.4,.55),(1.1,.75),(0,.75)],mat('tappo10',c=(.03,.03,.032),r=.5)[0],(XP,-2.6,0))
    R_=Man10('right'); tq,fq=math.radians(46),math.radians(66); g,T=R_.pugno((0,25.3,3.6),(-math.sin(fq)*math.sin(tq),-math.cos(tq),math.cos(fq)*math.sin(tq)),(-math.cos(fq),0,-math.sin(fq)),1.46,u0=.8); dolce=lambda q: np.clip(q,0,1)**2*(3-2*np.clip(q,0,1))
    def anim(f):
        i=f/1.25; k1=dolce((i-T1+.3)/2.2); k2=dolce((i-T2+.3)/1.0); y=H0*(1-k1)+H2*k1; quota10(M,X,Z,y*(1-k2)+H1*k2); p,h,t,_=cazzuola10(i); C=posa_caz10(p,h,t); c.matrix_basis=W0@Matrix(C); q=(C@np.r_[(0,25.3,3.6),1])[:3]; R_.posa(g,C@T,q+np.array([25.,11.,15.]))
    return dict(n=148,anim=anim,camp=8,lastra=56,mobili=OC+[M]+R_.O,mar=.02,ricalco=False,fuori_no=('mano','cazzuola','malta10'))
# ---------- il tappo sullo scarico: una mano lo porta, lo appoggia, lo preme, e se ne va prima dell'acqua ----------
def _tappa_mano():
    v=R['e10_tappa']; v=getattr(v,'_senza',v)
    def r():
        d=v(); a0=d['anim']; R_=Man10('right'); go=CPI+np.array([30.,25.,3.]); gm=G_MOLLE.copy(); gm[8:16]=[4,30,34,18,8,34,38,20]; giro=su_giro_y(5.55,.05,.35,XP); q=lambda a: CPI+AZ(a,5.55,.2); top=lambda Q: np.maximum(np.maximum(np.hypot(Q[:,0]-XP,Q[:,2])-5.6,Q[:,1]-.62),-.4-Q[:,1])
        g,T=R_.prendi({'i':(q(142),-AZ(142),giro),'m':(q(162),-AZ(162),giro),'t':(q(8),-AZ(8),giro)},palmo_a(R_,(-.86,-.42,-.26),(-.36,-.93,.05),CPI+np.array([2.6,5.6,-1.6])),top,go=go,g0=gm,dice='tappo',prove=5)
        def anim(f):
            a0(f); i=f/1.25; u=1-sm(fra(f,4,20)); of=np.array([-6*u*u,15*u-.0,0]); v_=cresce(i,17.2,21.2); w=np.array([40.,20.,24.])*v_; R_.posa(g+APRE10*1.1*min(1.,v_*4),tra(*(of+w+np.array([0,.0,0])))@T,go+of+w); R_.mo.hide_render=v_>.985
        d['anim']=anim; d['mobili']=list(d['mobili'])+R_.O; d['ricalco']=False; d['fuori_no']=('mano',); return d
    r.__name__='e10_tappa'; r._senza=v; R['e10_tappa']=r
_tappa_mano()
# ---------- si apre: la destra alza la griglia per le unghie, la sinistra sfila il bicchiere dalla croce ----------
UG10=AZ(-12); _PA={}; PGCH10=np.ones(21); PGCH10[4:16]=5.
def disco_sdf10(C,r,y0,y1): return lambda Q: np.where((np.hypot(Q[:,0]-C[0],Q[:,2]-C[2])<r)|((Q[:,1]>y0)&(Q[:,1]<y1)),np.maximum(np.hypot(Q[:,0]-C[0],Q[:,2]-C[2])-r,np.maximum(y0-Q[:,1],Q[:,1]-y1)),np.hypot(np.hypot(Q[:,0]-C[0],Q[:,2]-C[2])-r,np.maximum(y0-Q[:,1],Q[:,1]-y1)))
def presa_griglia10(R_):
    q=lambda a,r,y: CPI+AZ(a,r,y); d=lambda a: -AZ(a)*.95+np.array([0,.30,0]); ct={'i':(q(-3,5.55,-.12),d(-3)),'m':(q(-21,5.55,-.12),d(-21)),'t':(q(-10,3.3,.02),(-UG10*.10+np.array([0,-1,0])))}
    r_=lambda Q: np.hypot(Q[:,0]-XP,Q[:,2]); gr=disco_sdf10(CPI,5.55,-.42,.02); sd=lambda Q: np.minimum(gr(Q),np.where(r_(Q)>5.6,Q[:,1]+1.25,9.))
    g=np.array([2,56,40,18, 0,58,42,20, -2,62,48,24, -6,66,54,28, 30,20,6,14,10],float); return presa10(R_,'griglia',ct,g,sd,CPI+UG10*33+np.array([0,30.,2.]),C=CPI+UG10*10.2+np.array([0,5.4,0]),P=-UG10*.78+np.array([0,-.35,0]),D=-UG10*.50+np.array([0,-.86,0]),w=(2,1,3),storta=.4,fermo=.02,prove=4)
def presa_croce10(L):
    c=CPI+np.array([0,-.64,0]); z=np.array([0,0,1.]); ct={'t':(c+z*.16+np.array([-.1,0,0]),-z),'i':(c-z*.16+np.array([.1,0,0]),z)}; r_=lambda Q: np.hypot(Q[:,0]-XP,Q[:,2])
    ponte=tronco_(CPI+np.array([0,-.78,0]),(1,0,0),.14,-.95,.95); fondo=lambda Q: np.where(r_(Q)<4.2,Q[:,1]+1.55,np.where(r_(Q)<5.8,Q[:,1]+.5,Q[:,1]+.95)); sd=lambda Q: np.minimum(ponte(Q),fondo(Q))
    g=G_MOLLE.copy(); g[0:4]=(0,40,22,12); g[4:16]=[0,66,86,44,0,70,92,48,0,72,94,50]; g[16:21]=(14,16,0,14,10); return presa10(L,'croce',ct,g,sd,CPI+np.array([-30.,24.,20.]),C=c+np.array([-5.6,8.6,1.6]),P=(.30,-.18,.60),D=(.52,-.84,-.20),w=(2,1,3),storta=.4,fermo=.02,prove=5,pg=PGCH10)
def prese_apri10(L,R_):
    if not _PA: _PA['griglia']=presa_griglia10(R_); _PA['croce']=presa_croce10(L)
    return _PA
@ripresa
def e10_apri():
    O=bagno_sopra(C10S); g,b=O['griglia'],O['bicchiere']; b.data=b.data.copy(); b.data.materials.clear(); b.data.materials.append(sporco10()); Mg,Mb=g.matrix_world.copy(),b.matrix_world.copy(); L,R_=Man10('left'),Man10('right'); P=prese_apri10(L,R_); XG,XB=P['griglia'],P['croce']
    pg=CPI+np.array([23.,0,6.5]); yg=altop10_(pg[0],pg[2])+.42; pb=CPI+np.array([-15.5,0,4.]); yb=altop10_(pb[0],pb[2])+11.3; bo=CPI-UG10*5.55+np.array([0,-.42,0]); ax=np.cross(UG10,(0,1.,0)); via_d=np.array([30.,15.,7.]); via_s=np.array([-30.,15.,11.])
    def anim(f):
        i=f/1.25; a=cresce(i,9.2,13.2); v=cresce(i,12.4,21.6); gi=cresce(i,20.2,23.); su=4.6*math.sin(math.pi*v)**.8+yg*v+.8*fra1(i,11.5,13.5)*(1-v); tilt=12.*a*(1-.35*math.sin(math.pi*v))*(1-gi); Mv=tra(23*v,su,6.5*v)@rot(tuple(ax),tilt,tuple(bo)); g.matrix_world=nel(Mv)@Mg
        if .3<i<26.8:
            e=1-cresce(i,.4,8.2) if i<9 else cresce(i,23.2,26.7); Q=con10(Mv if i<23 else tra(23,yg,6.5),XG); R_.posa(*arriva10(Q,e,via_d if i<9 else via_d*np.array([1.05,.9,1.3])))
        else: R_.via()
        s=cresce(i,35.2,50.); w=cresce(i,47.,58.6); q=cresce(i,55.5,62.4); r=38*cresce(i,35.4,45.); Mu=tra(-15.5*w,15*s*(1-q)+yb*q,4*w)@rot((0,1,0),r,tuple(CPI)); b.matrix_world=nel(Mu)@Mb
        if 27.2<i<69.8: e=1-cresce(i,27.4,34.2) if i<35 else cresce(i,63.,69.7); L.posa(*arriva10(con10(Mu,XB),e,via_s if i<35 else np.array([-26.,17.,9.])))
        else: L.via()
    return dict(n=88,anim=anim,camp=8,lastra=60,mobili=[g,b,*b.children]+L.O+R_.O,fuori_no=('griglia','bicchiere','anello10','mano'),mar=.03,ricalco=False)
# ---------- lo spago si lega alla griglia: un giro intorno, e un nodo sopra. La griglia è più larga del buco: messa di traverso sul bordo, tiene su il corpo da sola ----------
def griglia_sola10(D): return torn_s('griglia',[(0,-.42),(5.55,-.42),(5.55,-.12),(5.3,.02),(0,.02)],D['cr'],(0,0,0))
def liscia10(P,r=.22):
    P=[np.array(p,float) for p in P]; O=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        u,v=a-b,c-b; lu,lv=np.linalg.norm(u),np.linalg.norm(v)
        if lu<1e-6 or lv<1e-6: continue
        p,q=b+u/lu*min(r,lu*.45),b+v/lv*min(r,lv*.45); O+=[p*(1-t)**2+2*b*t*(1-t)+q*t*t for t in (0,.25,.5,.75,1.)]
    return O+[P[-1]]
X1L=-1.4; ROL=math.sqrt(5.55**2-X1L**2); GL_=np.array([-4.02,0,4.07]); KL_=np.array([X1L,.36,.4]); RS=.17
GIROS10=[(X1L,-.42-RS,-ROL+.12),(X1L,-.2,-ROL-RS),(X1L,.02+RS,-ROL+.38),(X1L,.02+RS,ROL-.38),(X1L,-.2,ROL+RS),(X1L,-.42-RS,ROL-.12)]
def risale10(G=GL_): n=G/np.linalg.norm(G); return [n*5.45+[0,-.42-RS,0],n*(5.55+RS)+[0,-.2,0],n*5.2+[0,.02+RS,0]]
def nodo10(): a=np.radians(np.linspace(215,655,30)); return [KL_+np.array([.31*math.cos(t),.31*math.sin(t),.24-.48*k/29]) for k,t in enumerate(a)]
PUNTAS10=[np.array(p) for p in ((X1L+.9,.19,.25),(X1L+2.0,.19,.42),(X1L+3.2,.19,1.0),(X1L+4.2,.19,1.75),(X1L+4.9,.19,2.55))]
SOPRA10=[(X1L,.19,-1.3),(X1L,.36,-.35),(X1L,.36,1.0),(X1L,.19,1.9)]
def legata10(M,capo):
    t=lambda L: [dopo10(M,p) for p in L]; return liscia10(list(capo)+t(GIROS10[:3]+SOPRA10+GIROS10[3:]+risale10()),.22)+t(nodo10())+liscia10(t([nodo10()[-1]]+PUNTAS10),.5)[1:]
C10L2=eval(_ev('CAM10L2','((11.,23.,66.),(-4.4,4.4,-3.),40,14,(-5.,1.5,0.))'))
_PPZ={}
def pizzico10(m):
    k='s' if not m.dx else 'd'
    if k not in _PPZ:
        s=1 if m.dx else -1; z=np.array([0,0,1.]); g=G_MOLLE.copy(); g[0:4]=(0,40,22,12); g[4:16]=[0,66,86,44,0,70,92,48,0,72,94,50]; g[16:21]=(14,16,0,14,10); pg=np.ones(21); pg[4:16]=5.; _PPZ[k]=presa10(m,'pizzico '+k,{'t':(z*.13,-z),'i':(-z*.13,z)},g,None,(30.*s,24.,20.),C=(5.6*s,8.6,1.6),P=(-.30*s,-.18,.60),D=(-.52*s,-.84,-.20),w=(2,1,3),storta=.4,fermo=.02,prove=5,pg=pg)
    return _PPZ[k]
def in10(X,p,giro=0.,ax=(0,1,0)): return con10(tra(*np.array(p,float))@rot(ax,giro),X)
def strada10(K,i):
    from scipy.interpolate import PchipInterpolator; A=np.array(K,float); return PchipInterpolator(A[:,0],A[:,1:])(min(A[-1,0],max(A[0,0],i)))
@ripresa
def e10_lega():
    S=taglio_m10(); SC=bpy.context.scene; CA=SC.camera; cam_cm(*C10L2); CB=SC.camera; SC.camera=CA; L,R_=Man10('left'),Man10('right'); P=prese_lega10(L,R_); un=uncino10(); Sp=Spago10(q=460); MU=Matrix.Translation(v3(XP,0,0)); g,T,go=P['spago']; gu,Tu,gou=P['uncino']; gr=griglia_sola10(S.D); XG=presa_griglia10(R_); XL,XR=pizzico10(L),pizzico10(R_)
    bo=tubo_s([(XP+5.27,YT+2.17*math.sin(t),2.17*math.cos(t)) for t in np.radians(np.linspace(92,268,40))],.115,.05,S.D['pp'],'buco10',.05,10,cavo=False)
    pg=CPI+np.array([17.5,0,-9.5]); pg[1]=altop10_(pg[0],pg[2])+.43; E_=CPI+np.array([0,-2.32,-.45]); C1=CPI+np.array([1.0,7.4,-1.0]); C2=CPI+np.array([.6,.27,-2.6]); RE=CPI+np.array([-.4,-.30,-4.42])
    CG=[(28,*(CPI+[9.6,7.0,-1.2]),30),(29,*(CPI+[9.5,7.0,-1.2]),30),(33,*C1,25),(42.6,*C1,24),(49,*C2,0),(70,*C2,0)]
    HL_=[(28,-7.8,11.4,1.4),(29,-7.8,11.5,1.0),(31,-6.0,12.8,-7.0),(33,-1.4,13.4,-11.6),(34.4,-1.0,14.2,-6.),(36.2,-1.0,12.4,4.5),(38.2,-1.5,7.4,10.2),(40.4,-3.8,2.5,9.6),(43,-9.8,2.4,3.6),(46,-13.4,3.8,-1.2),(48.9,-14.6,4.8,-3.4),(50.4,-10.5,4.4,-2.6),(52.3,-2.4,.95,-2.1),(53.5,-2.4,.95,-2.1),(54.9,-3.9,.82,-3.6),(57.3,-3.9,.80,-3.6),(63.3,-36.,18.,9.)]
    HR_=[(52.6,1.0,.95,-2.05),(53.7,1.0,.95,-2.05),(57.2,9.2,6.0,1.4),(57.8,9.2,6.0,1.4),(63.4,40.,22.,14.)]
    def prima(i):
        giu=cresce(i,1.5,9.5); la=cresce(i,9.,13.5); su=cresce(i,16.,20.5); lascia=cresce(i,13.8,20.); H=np.array([-2.3*(1-la),9.4*(1-giu)-1.15*(1-su),0.]); un.matrix_world=nel(tra(*H))@MU; a0=H2_+H; FM=FL2+np.array([0,-1.15*(1-su)-.0,0]); Sp.posa(arrivo10(a0,FM,1.3*(1-su)*(.35+.65*giu)+.0)+coda10(FM+SG2*3.4,SG2,7.5,1.7,(-.15,0,.2))); L.posa(g,tra(*(FM-FL2))@T,go)
        w=lascia; R_.posa(gu+APRE10*.9*min(1.,w*4),tra(*(H*(1-w)+np.array([1.5,0,0])*w))@tra(*(np.array([44.,22.,16.])*w**1.5+np.array([0,3.5,0])*math.sin(math.pi*min(1.,w*1.2))*(w<.84)))@Tu,gou+np.array([44.,22.,16.])*w); gr.matrix_world=nel(tra(*pg))
    def dopo(i):
        un.matrix_world=MU; c=strada10(CG,i); M=tra(*c[:3])@rot((1,0,0),c[3]); Mi=np.linalg.inv(M); gr.matrix_world=nel(M); h=CPI+strada10(HL_,i); lo=dopo10(Mi,h); t=lambda Q: [dopo10(M,p) for p in Q]; zy=lambda p: np.array([p[2],p[1]]); X=[lambda a,b,c: (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])][0]

        A=[E_]; V=[np.array(q) for q in GIROS10]; k=0; el=zy(dopo10(Mi,E_))
        if i>32.4 and X(el,zy(V[1]),zy(lo))<0:
            k=2
            while k<6 and X(zy(V[k-1]),zy(V[k]),zy(lo))<0 and (k<4 or i>38): k+=1
        if i>40.6: k=6
        sc=cresce(i,44.,48.4)
        if sc>0: A.append(E_*(1-sc)+RE*sc if False else (E_+(dopo10(M,V[0])-E_)*.52)*(1-sc)+RE*sc)
        fatto=i>53.6; B=t(V[:3]+([np.array(q) for q in SOPRA10] if fatto else [])+V[3:k]) if k>2 else t(V[:k])
        if k==6 and (lo[1]>-.55 or i>46.5):
            d=lo-V[5]; q=np.linspace(0,1,200); r=np.hypot(V[5][0]+d[0]*q,V[5][2]+d[2]*q); j=int(np.argmax(r>5.62)); G=np.array([V[5][0]+d[0]*q[j],0,V[5][2]+d[2]*q[j]]); w=cresce(i,46.,50.); G=G*(1-w)+GL_*w; Z=risale10(G); B+=t(Z if i>50.6 else Z[:2])
        if not fatto:
            C=liscia10(A+B+[h],.22); u=uni10(h-(A+B)[-1]); z=cresce(i,51.2,52.4)
            if z<=0: C+=coda10(h+u*.05,u,6.5,1.5,(-.1,0,.15))
            else: q=CPI+np.array([1.0,.95,-2.05]); C+=liscia10([h,CPI+np.array([-.8,.62,-2.15]),q,q+np.array([1.6,.9,.2]),q+np.array([2.6,.6,.7])],.4)[1:] if z>.5 else coda10(h+u*.05,u,6.5*(1-z)+3.,1.5,(.1,0,.1))
        else:
            q=CPI+strada10(HR_,i); N=t(nodo10()); m_=cresce(i,57.8,61.2); n0=N[-1]; te=[n0+(q-n0)*s for s in np.linspace(.05,1,14)]+[q+uni10(q-n0)*s+np.array([0,-.35*s*s,0]) for s in np.linspace(.2,2.2,6)]
            if i>57.8: q=CPI+np.array([9.2,6.0,1.4]); te=[n0+(q-n0)*s for s in np.linspace(.05,1,14)]+[q+uni10(q-n0)*s+np.array([0,-.35*s*s,0]) for s in np.linspace(.2,2.2,6)]
            fe=liscia10([n0]+t(PUNTAS10),.5)[1:]; W=lambda Q: np.c_[[np.interp(np.linspace(0,1,30),np.linspace(0,1,len(Q)),np.array(Q)[:,x]) for x in range(3)]].T; te,fe=W(te),W(fe); C=liscia10(A+B,.22)+N+list(te*(1-m_)+fe*m_-np.array([0,1.,0])*0)
        Sp.posa(C)

        be=float(np.interp(i,(28,30,33,35,38.5,42,48,52,63),(0,-22,-28,-4,30,24,8,0,0))); ap=fra1(i,53.3,54.2)*.45*(1-fra1(i,56,57.2)*0); X_=in10(XL,h,be); L.posa(X_[0]+APRE10*ap*np.r_[np.ones(4),np.zeros(12),np.ones(5)],X_[1],X_[2]+np.array([-9.,0,2.]))

        GA=con10(M@tra(*-CPI)@YG10(6),XG); GB=in10(XR,CPI+strada10(HR_,i)); w=(i-48.4)/4.1
        if w<=0: R_.posa(*GA)
        elif w<1: R_.posa(*passa10(w,GA,GB,(1.5,3.4,1.2),.8))
        else: v=cresce(i,57.4,58.2); R_.posa(GB[0]+APRE10*.8*v,GB[1],GB[2])
        if i>63.45: L.via(); R_.via()
    tutti=[o for o in SC.objects if o.type=='MESH']
    def anim(f):
        i=f/1.25; SC.camera=CA if i<25.5 else CB; L.mo.hide_render=R_.mo.hide_render=False; (prima if i<25.5 else dopo)(i)
    return dict(n=81,anim=anim,camp=10,lastra=64,mobili=lambda f: tutti if 25.4<f/1.25<27.6 else [un,Sp.o,gr]+L.O+R_.O,fuori_no=('mano','spago10','uncino10','griglia','buco10'),mar=.03,ricalco=False)
def griglia_a_terra10(D,x,z,ang,alto=.52):
    gr=griglia_sola10(D); M=tra(x,float(SUP10(x,z))+alto,z)@YG10(ang-90,(0,0,0)); gr.matrix_world=nel(M); q=dopo10(M,(X1L,0,-ROL-2.6)); q[1]=float(SUP10(q[0],q[2]))+RS; o=q-dopo10(M,(X1L,0,0)); o[1]=0; o=uni10(o)
    def coda(p0,d0,a=5.,b=4.5):
        p0=np.array(p0,float); A,B_=p0+uni10(d0)*a,q+o*b+np.array([0,.2,0]); t=np.linspace(0,1,44)[:,None]; C=p0*(1-t)**3+3*A*t*(1-t)**2+3*B_*t*t*(1-t)+q*t**3; C[:,1]=np.maximum(C[:,1],SUP10(C[:,0],C[:,2])+RS); return legata10(M,list(C))
    return gr,M,coda
# ---------- il grasso sull'anello: la sinistra tiene il bicchiere, l'indice della destra gira intorno all'anello e lascia un velo lucido ----------
UB10=uni10((.92,.31,-.24)); CB10=CPI+np.array([3.2,19.,13.])
def base_b10(cam):
    v=np.array(cam,float)-CB10; z=uni10(v-UB10*(v@UB10)); x=np.cross(UB10,z); M=np.eye(4); M[:3,:3]=np.c_[x,UB10,z]; M[:3,3]=CB10; return M
def verso_b10(t): t=math.radians(t); return np.array([-math.sin(t),0,math.cos(t)])
_PGR={}
def prese_grasso10(L,R_,F):
    if _PGR: return _PGR
    P=_PGR; a=UB10; w=uni10((-.30,-.80,.42)); w=uni10(w-a*(w@a)); g,T=L.pugno(CB10-a*5.7,a,np.cross(w,a),3.74); P['tiene']=(g,T,CB10-a*5.7+w*8+np.array([-13.,-24.,13.]))
    t0=60.; n=verso_b10(t0); c=n*4.13; ay=np.array([0,1.,0]); bic=lambda Q: np.minimum(np.where(Q[:,1]<.5,np.hypot(Q[:,0],Q[:,2])-3.72,9.),tronco_((0,.5,0),(0,1,0),4.45,0.,.3)(Q))
    g0=np.array([0,34,18,10, 0,66,80,42, 0,72,86,46, 0,74,88,48, 14,22,0,26,20],float); D=uni10(-ay*.90-n*.36); Fi=np.linalg.inv(F); el=dopo10(Fi,CB10+a*33.+np.array([3.,2.,13.])); el=el-n*0
    P['dito']=presa10(R_,'grasso',{'i':(c,-n)},g0,bic,el,C=c+n*2.6+ay*8.6,P=-n*.95-ay*.2,D=D,w=(3,2,3),storta=.5,fermo=.02,prove=4)+(t0,); return P
@ripresa
def e10_grasso():
    CG=((XP+1.,38.,55.),tuple(CB10+np.array([.2,-.5,0])),74,12,tuple(CB10+np.array([0,0,3.]))); O=bagno_sopra(CG); D=O['_D']; O['griglia'].matrix_world=nel(tra(26.,altop10_(XP+26.,6.)+.42,6.))@O['griglia'].matrix_world; b=O['bicchiere']; Mb=b.matrix_world.copy(); F=base_b10(CG[0]); L,R_=Man10('left'),Man10('right'); P=prese_grasso10(L,R_,F); g,T,go=P['tiene']; gd,Td,god,t0=P['dito']; Fi=np.linalg.inv(F)
    m,n=mat('grasso10',c=(.86,.88,.88),r=.06,coat=.8); n.b.inputs['Alpha'].default_value=.45; NS,NK=160,12; FA=[(i*NK+k,i*NK+(k+1)%NK,((i+1)%NS)*NK+(k+1)%NK,((i+1)%NS)*NK+k) for i in range(NS) for k in range(NK)]; vo=oggetto('grasso10',[(0,0,0)]*(NS*NK),FA,m); vo['nome']='grasso10'; ph=np.linspace(-95,265,NS,endpoint=False); ka=np.arange(NK)*2*np.pi/NK; rg=np.random.default_rng(4); ond=.5+.5*np.sin(ph/360*2*np.pi*9+1.)*np.sin(ph/360*2*np.pi*23)
    gc=torn_s('grasso10',[(0,-.30),(.26,-.22),(.36,0),(.26,.22),(0,.30)],m,(0,0,0))
    def anim(f):
        i=f/1.25; s=cresce(i,6.4,33.); th=215-250*(.12*fra1(i,6.4,33.)+.88*s); rho=-50+110*s; rel=th-rho; MB=F@rot((0,1,0),-rho)@tra(0,2.0,0)@tra(*-CPI); b.matrix_world=nel(MB)@Mb; Q=F@rot((0,1,0),-rho)@np.linalg.inv(F); L.posa(g,Q@T,go)
        rr=np.where((ph>=rel+2.)&(i>6.),.228+.012*ond,.14); V=[]
        for p,r in zip(ph,rr): d=verso_b10(p); V.append(d*3.93+np.outer(np.cos(ka)*r,d)+np.outer(np.sin(ka)*r,(0,1.,0)))
        V=np.concatenate(V)@(F@rot((0,1,0),-rho))[:3,:3].T+CB10; vo.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); vo.data.update()
        e=1-cresce(i,.6,6.2) if i<7 else cresce(i,33.2,39.4)
        if .5<i<39.6:
            G=F@rot((0,1,0),-(th-t0)); X=(gd,G@Td,CB10+(dopo10(F,god)-CB10)*.75+(dopo10(G,god)-CB10)*.25); X=arriva10(X,e,np.array([30.,10.,9.]) if i<7 else np.array([31.,13.,12.]),.0); R_.posa(*X); pi,ni=R_.punti(X[0],X[1])[:2]; q=pi['i']; nn=ni['i']; k=.62*(1-.75*s); Z=np.eye(4); Z[:3,:3]=np.array(Vector((0,1,0)).rotation_difference(Vector(nn)).to_matrix())*k; Z[:3,3]=q-nn*.02; gc.matrix_world=nel(Z); gc.hide_render=i>33.
        else: R_.via(); gc.hide_render=True
    return dict(n=51,anim=anim,camp=12,lastra=64,mobili=[b,*b.children,vo,gc]+L.O+R_.O,fuori_no=('bicchiere','anello10','grasso10','mano'),mar=.03,ricalco=False)
# ---------- la terza prova: la doccetta bassa, a un palmo dal silicone: si bagna solo il bordo, piano, lungo il lato ----------
@ripresa
def e10_prova3():
    S=casa10(C10C,doccia=False,sotto=False); d=a_parte18('doccia10','comuni/doccia.py'); Z=importa('G01',solo=('doccetta',)); Z.mostra('doccetta.calcare',False); c,n,_,_,R0=d['faccia_ugelli'](Z); ax=np.array([0,-.9135,-.4067]); c,n=np.array(c,float),np.array(n,float); e1=ax; e2=uni10(n-ax*(n@ax)); e3=np.cross(e1,e2); H1=uni10((.80,.06,.60)); H2=np.array([-.12,-1.,-.06]); H2=uni10(H2-H1*(H2@H1)); H3=np.cross(H1,H2); Q=np.c_[H1,H2,H3]@np.c_[e1,e2,e3].T; CF=np.array([34.4,9.6,0.]); T0=np.eye(4); T0[:3,:3]=Q; T0[:3,3]=CF-Q@c
    C0=np.array([22.,176.12,9.31]); fine=dopo10(T0,C0+ax*1.4); presa=dopo10(T0,C0-ax*7.4); OD=[o for o in Z.oggetti('doccetta') if o.type=='MESH']; bpy.context.view_layer.update(); MD=[o.matrix_world.copy() for o in OD]
    cr=S.D['cr']; q=[fine-H1*1.2,fine+H1*2.5,fine+H1*7.+np.array([0,-1.4,0]),fine+np.array([14.,-6.5,12.]),fine+np.array([20.,-14.,24.]),fine+np.array([34.,-20.,40.])]; tu=tubo_s([tuple(p) for p in q],.72,.1,cr,'tubo_doccia',6.,18,cavo=False); da=torn_s('tubo_doccia',[(.8,-1.3),(1.25,-1.3),(1.36,-.9),(1.36,.9),(1.2,1.2),(.8,1.2)],cr,(0,0,0),n=40); da.matrix_world=Matrix.Translation(v3(*fine))@Vector((0,0,1)).rotation_difference(v3(*(-H1))).to_matrix().to_4x4(); OT=[tu,da]; bpy.context.view_layer.update(); MT=[o.matrix_world.copy() for o in OT]
    R_=Man10('right',70.); a=-H1; w=np.array([.70,.34,.45]); w=uni10(w-a*(w@a)); g,T=R_.pugno(presa,a,np.cross(a,w),1.40); go=presa+w*30.+np.array([4.,4.,2.])
    P0=[]; rg=np.random.default_rng(5); X1,Z1=H1,H3
    for q_,k in ((0.,1),(.30,6),(.58,11),(.86,16)):
        for j in range(k): t=2*math.pi*(j+.5*(k%2==0))/k; P0.append(CF+(X1*math.cos(t)+Z1*math.sin(t))*q_*4.2+H2*.3)
    P0=np.array(P0); VV=np.array([H2*rg.uniform(165,190)+(p-CF)*rg.uniform(3.,6.) for p in P0]); J=d['GettiD'](P0,VV,[rg.uniform(.065,.095) for _ in P0],fondo=.25,n=26,k=7,seme=3,rompi=.72)
    N=70; gc=[goccia_mesh() for _ in range(N)]; [o.__setitem__('nome','acqua') for o in gc]; vx=rg.normal(0,26,N); vz=rg.normal(0,26,N); vy=rg.uniform(38,88,N); ph=rg.uniform(0,1,N); px=rg.normal(0,2.2,N); pz=rg.normal(0,2.6,N)
    ve=oggetto('acqua_bordo',[(0,0,0)]*400,[(i_,i_+1,i_+201,i_+200) for i_ in range(199)],S.D['aq'],False); ve['nome']='acqua'; ZV=np.linspace(-40.5,-.2,200); lar=1.5+.5*np.sin(ZV*.5)+.3*np.sin(ZV*1.3+1)
    zp=lambda i: -31.+24.*(.15*fra1(i,2.,57.)+.85*(.5*fra1(i,2.,57.)+.5*cresce(i,2.,57.)))
    def anim(f):
        i=f/1.25; z=zp(i); D_=np.array([.25*math.sin(i*.33),.3*math.sin(i*.21+1.),z]); M=tra(*D_)
        for o,m in zip(OD,MD): o.matrix_world=nel(M@T0)@m
        for o,m in zip(OT,MT): o.matrix_world=nel(M)@m
        R_.posa(g,M@T,go+D_*np.array([1.,1.,.8])); J.P=P0+D_; J.posa(f+30.,1.)
        for j,o in enumerate(gc): t=((ph[j]+i*.115)%1.)*.17; o.location=v3(CF[0]+px[j]+vx[j]*t,max(.12,.3+vy[j]*t-490*t*t),min(-.1,z+pz[j]+vz[j]*t)); o.scale=(.022,.022,.022)
        zz=np.minimum(ZV,z+4.5); V=np.concatenate([np.c_[35.2-lar,-zz,np.full(200,.36)],np.c_[35.2+.6*lar,-zz,np.full(200,.30)]])*K; ve.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); ve.data.update()
    return dict(n=75,anim=anim,camp=10,lastra=96,mobili=OD+OT+R_.O+[J.o,ve]+gc,fuori_no=('doccetta','tubo_doccia','mano','acqua'),mar=.03,ricalco=False)
_d2={a:b for a,b in globals().items()}
for _q in ('comuni/doccia.py','G02/cartuccia2.py','G02/mani2.py'): exec(compile(open('/home/claude/corso/lezioni/'+_q).read(),_q,'exec'),_d2)
