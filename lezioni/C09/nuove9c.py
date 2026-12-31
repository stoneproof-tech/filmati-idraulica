
if 'pignatta' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/spaccato.py').read(),'spaccato.py','exec'),globals())
def strato9e(nome,x0,x1,y0,y1,z0,su,col,passo,m,bordo=.35,seme=5,tieni=None):
    X,Y=np.meshgrid(np.linspace(x0,x1,int(round((x1-x0)/passo))+1),np.linspace(y0,y1,int(round((y1-y0)/passo))+1)); H,C=su(X,Y),col(X,Y); ny,nx=X.shape
    r=lambda A,s: (rum2(A,A*0+s*7.3,1.5,seme+s,4)-.5)*2*bordo; X2=X+r(Y,1)*np.exp(-(X-x0)/.9)+r(Y,2)*np.exp(-(x1-X)/.9); Y2=Y+r(X,3)*np.exp(-(y1-Y)/.9)
    V=np.stack([X2,-H,Y2],-1).reshape(-1,3)*K; I=np.arange(nx*ny).reshape(ny,nx); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4).tolist(); B=np.r_[I[0,:],I[1:,-1],I[-1,-2::-1],I[-2:0:-1,0]]; n0=len(V); W_=V[B].copy(); W_[:,1]=-z0*K; V=np.r_[V,W_]; q=len(B)
    F+=[(int(B[i]),n0+i,n0+(i+1)%q,int(B[(i+1)%q])) for i in range(q)]+[tuple(n0+i for i in range(q))[::-1]]; me=bpy.data.meshes.new(nome); me.from_pydata(V.tolist(),[],[f if tieni is None or True else f for f in F]); me.materials.append(m); a=me.color_attributes.new('strato','FLOAT_COLOR','POINT'); k=np.concatenate([C.reshape(-1,3),C.reshape(-1,3)[B]*.86]); a.data.foreach_set('color',np.concatenate([np.clip(k,0,1),np.ones((len(k),1))],1).astype(np.float32).ravel())
    me.polygons.foreach_set('use_smooth',[i<(nx-1)*(ny-1) for i in range(len(me.polygons))]); me.update(); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; return o
def forato9e(xa,xb,ya,yb,za,zb,m,nome='mattone9',s=.95):
    hy=(yb-ya-s)/3; hz=(zb-za-s)/2; O=[bl(nome,xa,xb,ya+i*hy,ya+i*hy+s,za+.05,zb-.5,m,.12) for i in range(4)]+[bl(nome,xa+.03,xb-.03,ya+.1,yb-.1,za+j*hz,za+j*hz+s-(.42 if j==2 else 0),m,.12) for j in range(3)]
    if xb-xa>1.2: O.append(strato9e(nome,xa,xb,ya,yb,zb-.55,lambda X,Y: zb-.02-.20*np.clip((np.abs((((Y-ya)*.62)%1)-.5)*2-.62)/.16,0,1)+.05*(rum2(X,Y,1.6,9,3)-.5),lambda X,Y: np.array((.56,.225,.105))*(1+.40*(rum2(X,Y,6.,4,4)-.5)+.22*(rum2(X,Y,.8,6,3)-.5))[...,None],.33,mat_strati('later9e',.93,30.,.5),.12,3))
    return O
def muro9e(L=50.,H=49.2,tr=(6.,13.5)):
    m=M_LAT(); ma=M_MALTA(); O=[]
    for j in range(4):
        y0=j*12.3; x=0. if j%2==0 else -12.9
        while x<L:
            a,b=max(0,x),min(L,x+25.); T=[(a,b)] if b<=tr[0] or a>=tr[1] else [q for q in ((a,tr[0]),(tr[1],b)) if q[1]-q[0]>.6]
            for c,d in T: O+=forato9e(c,d,y0,y0+11.5,-8.,0.,m)
            if T!=[(a,b)]: e0,e1=max(a,tr[0]),min(b,tr[1]); O+=[bl('mattone9',e0,e1,y0,y0+11.5,-8.,-7.05,m,.1)]+[bl('mattone9',e0,e1,y0+i*3.517,y0+i*3.517+.95,-7.2,-5.3-.35*math.sin(i*2.1+j),m,.12) for i in range(4)]
            if b<L: O.append(bl('malta_g9',b,min(L,b+.8),y0+.05,y0+11.45,-7.7,-.25 if not(tr[0]-1<b<tr[1]) else -5.,ma,.05))
            x+=25.8
        if j<3: O+=[bl('malta_g9',0.05,tr[0],y0+11.5,y0+12.3,-7.7,-.25,ma,.05),bl('malta_g9',tr[1],L-.05,y0+11.5,y0+12.3,-7.7,-.25,ma,.05),bl('malta_g9',tr[0],tr[1],y0+11.5,y0+12.3,-7.7,-5.2,ma,.05)]
    xt=(tr[0]+tr[1])/2; T=multistrato(.4,58.,'tubo9',1.3)+[guaina(.4,53.5,r=1.95,ri=1.32,nome='guaina_t9')]; posa_t(T,xt,0.,-2.75); return O,T
@ripresa
def c09_esploso():
    L,H=50.,49.2; luce_stanza('apartment',330,.62,[('finestra',v3(-120,170,150),v3(25,20,20),(8,8),3000,(1,.985,.96)),('riempi',v3(150,90,170),v3(25,20,20),(8,8),1000,(.97,.98,1))]); cartone2(-160,200,-90,190)
    bl('asse9',-7,57,.62,3.6,-14,101,legno_c('asse9',(.46,.32,.19),(.64,.48,.30),1,.6,.0),.25); O,T=muro9e(); base=[*O,*T]
    n1=lambda X,Y: rum2(X,Y,5.,3,5)-.5; n2=lambda X,Y: rum2(X,Y,1.3,7,4)-.5; ms=mat_strati('strati9e',.93,46.,.45)
    def graffi(X,Y): q=n1(X,Y); a=np.abs(np.sin((X*.62+Y*.78+1.2*q)*.62)); b=np.abs(np.sin((X*.62-Y*.78+1.2*q)*.62)); return np.minimum(a,b)<.09
    MA=strato9e('malta9e',0,L,0,H,.0,lambda X,Y: 1.42+.22*n1(X,Y)+.10*n2(X,Y)-.30*graffi(X,Y),lambda X,Y: np.array(COL_S)*(.86+.24*n2(X,Y)-.28*graffi(X,Y))[...,None],.22,ms,.55,5)
    FI=strato9e('fino9e',0,L,0,H,1.40,lambda X,Y: 1.98+.05*n1(X,Y),lambda X,Y: np.array((.74,.70,.60))*(1+.10*n1(X,Y)+.05*n2(X,Y))[...,None],.4,ms,.22,8)
    ri=lambda X,Y: np.clip((np.abs(((Y*.95+.10*n1(X,Y))%1)-.5)*2-.32)/.30,0,1)
    CO=strato9e('colla9e',0,L,0,H,1.98,lambda X,Y: 2.04+.36*ri(X,Y)+.03*n2(X,Y),lambda X,Y: np.array((.80,.80,.775))*(1-.14*(1-ri(X,Y)))[...,None],.20,ms,.25,11)
    P_=smalto_s(AZZ,'azz9'); PI=[]; st=mat('stu9e',c=(.60,.575,.52),r=.9)[0]; PI.append(bl('stucco9e',.1,L-.1,.1,H-.1,2.52,3.10,st,.02))
    for x0,x1 in ((0,9.85),(10.15,29.85),(30.15,50)):
        for y0,y1 in ((0,19.85),(20.15,39.85),(40.15,H)): t=bl('piastrella9',x0,x1,y0,y1,2.44,3.24,P_,.10); PI.append(t); r=bl('piastrella9',x0+.06,x1-.06,y0+.06,y1-.06,2.42,2.80,mat('bisc9',c=(.52,.235,.12),r=.9)[0],.05); PI.append(r)
    for o in [*base,MA,FI,CO,*PI]: o.location.z+=3.62*K
    bpy.context.view_layer.update(); S=[(PI,73.,8,34),([CO],56.,16,42),([FI],40.,24,50),([MA],24.,32,58)]; M0={o:o.matrix_world.copy() for G,*_ in S for o in G}
    cam_cm((-90,60,170),(25,24,25),50,16); pt=[(x,y+3.6,z) for x in (0,L) for y in (0,H) for z in (-8,76)]+[(9.7,61.6,-2.7)]; inquadra(pt,(-.62,.36,.80),marg=(.05,.06),mm=50,f=16)
    def anim(f):
        for G,d,a,b in S:
            q=d*sm(fra(f,a,b))
            for o in G: o.matrix_world=Matrix.Translation(v3(0,0,q))@M0[o]
    return dict(n=66,anim=anim,camp=10,lastra=70,mobili=[o for G,*_ in S for o in G],mar=.03)
