

_N5={**globals()}; exec(compile(open('/home/claude/corso/lezioni/M05/mani5.py').read(),'mani5.py','exec'),_N5)
Man5,tronco5,unione5,palmo5,slerp5,passa5,APRE5,sn5,ruota5,sposta5,MOLLE5=[_N5[k] for k in ('Man10','tronco_','unione_','palmo_a','slerpT','passa10','APRE10','sn10','rot','tra','G_MOLLE')]
cresce5=lambda i,a,b: sm(max(0.,min(1.,(i-a)/(b-a))))
MT5=np.array(W0.inverted()); MW5=np.array(W0)
def cm5(M): return MT5@np.array(M)@MW5
def memo5(nome,fa):
    import json; p=os.environ.get('PRESE5','/home/claude/corso/lezioni/M05/prese5.json'); J=json.load(open(p)) if os.path.exists(p) else {}
    if nome not in J: g,T=fa(); J=json.load(open(p)) if os.path.exists(p) else {}; J[nome]=[np.round(g,3).tolist(),np.round(T,5).tolist()]; q=p+f'.{os.getpid()}'; json.dump(J,open(q,'w')); os.replace(q,p)
    return np.array(J[nome][0]),np.array(J[nome][1])
def palla_sdf5(r): return lambda P: np.linalg.norm(P,axis=1)-r

RP5=5.2; GOP5=np.array([26.,-9.,15.])
def presa_palla5(m):
    q=lambda t,x: np.array([x,0,0])+sn5(t)*math.sqrt(RP5**2-x*x); d=lambda t,x: -q(t,x)/RP5; A=dict(t=(66,1.2),i=(140,-.2),m=(176,-.6),a=(212,-.2),p=(244,1.0)); ct={k:(q(*v),d(*v)) for k,v in A.items()}; D=np.array([-.90,.10,-.30]); P=np.array([0,.15,1.])
    z,T=memo5('palla',lambda: m.prendi(ct,palmo5(m,D,P,np.array([6.2,.6,-3.4])),palla_sdf5(RP5),go=GOP5,dice='palla',tt=1.2)); C=[]
    def onda(p): p%=1.; return (-22+88*p,0.) if p<.5 else (22-88*(p-.5),.7*math.sin(math.pi*(p-.5)*2))
    for j in range(8):
        c={}
        for k,v in A.items(): a,l=onda(j/8+(0 if k in 'ia' else .5)); c[k]=(q(v[0]-a,v[1])*(1+l/RP5),d(v[0]-a,v[1]))
        C.append(memo5(f'palla{j}',lambda: m.prendi(c,T,palla_sdf5(RP5),go=GOP5,g0=z,ferma=True,prove=1,dita=.8))[0])
    return z,T,C
def riprese5(i,i0,tp,tr,DA,nc,rv,tot,ultima=0.):
    a=0.; ib=i0+nc*(tp+tr); corre=(tot-nc*DA-ultima)/rv; ie=ib+corre
    if i<i0: return 0.,-1.,0.,0.,0.
    for k in range(nc):
        x=i0+k*(tp+tr); y,z=x+tp,x+tp+tr
        if i<=y: u=cresce5(i,x,y); return a+DA*u,-1+2*u,0.,0.,0.
        a+=DA
        if i<z: u=cresce5(i,y,z); return a,1-(2 if k<nc-1 else 1)*u,math.sin(math.pi*u),0.,0.
    if i<=ie: return a+rv*(i-ib),0.,0.,cresce5(i,ib,ib+1.4)*(1-cresce5(i,ie-1.4,ie)),((i-ib)/4.)%1.
    a=tot-ultima
    if ultima<=0: return tot,0.,0.,0.,0.
    u=cresce5(i,ie,ie+1.8); v=cresce5(i,ie+2.,ie+6.8); return a+ultima*v,-u+2*v*ultima/DA,math.sin(math.pi*u),0.,0.
PRV5=.425
def palla5m(nuova):
    tavolo5(eval(_evm('CAM5T','((10.6,44,56),(11.5,2.3,-2.4),43,14,(18,4,-1))'))); D=mats5(); P=pezzi5v(D,LB5,punta=PT5,film=True,presa=PRV5); via5(P,'parete','rondella','dado','dado_tubo','gomma_tubo','tubo','acqua'); pa=P['palla']; T0,g=posa_t5(); G=tra5(-9.6,0,1.)@Matrix.Rotation(math.radians(4),4,'Z')@T0; [mette5(o,G) for o in P.values()]
    ax=(G.to_3x3()@Vector((1,0,0))).normalized(); cx=PX5+LB5; L=PRV5; giri=L/.125; Rx=lambda g_: rx5(g_,(cx,PY5,0)); CL=Matrix.Translation(v3(cx,PY5,0))
    if nuova: m,n=mat('rame_nuovo5',c=(.78,.40,.24),m=1.,r=.19); pa.data.materials.clear(); pa.data.materials.append(m)
    else:
        bl_=(G.to_3x3().inverted()@Vector((.10,-.80,-.59))).normalized(); bl_=(Rx(-2*math.pi*(giri%1)).to_3x3()@bl_).normalized(); bu=cil('buco5',[(.001,0),(.20,0),(.20,.03),(.001,.03)],mat('buio5',c=(.012,.008,.006),r=.9)[0],24); bu.data.transform(Matrix.Translation(Vector(v3(cx,PY5,0))+bl_*((5.2-.012)*K))@bl_.to_track_quat('Z','Y').to_matrix().to_4x4()); bu['nome']='palla_gall9'; bu.parent=pa
        ot=[goccia_mesh('goccia5') for _ in range(7)]; [o.__setitem__('nome','acqua') for o in ot]; pz=cil('pozza5',[(.001,0),(.86,0),(1.0,.03),(.93,.10),(.6,.14),(.001,.15)],mat_pozza5(),48); pz['nome']='acqua'; hb=Vector(v3(cx,PY5,0))+bl_*(5.2*K)
    H=Mano('left',k=K); s_=11.5; pr=G@Vector(v3(PX5+s_,PY5,0)); H.piega_braccio=(-.45,-1.,.30); H.presa(pr,ax,(-.10,-.18,1.),R8,u0=.2); R=Man5('right'); z,TL,C=presa_palla5(R)
    FC=[122,127,132,137,142,147,152]; pronta=Matrix.Translation(ax*(L*K))@G@Rx(2*math.pi*giri); via=Matrix.Translation(ax*(1.3*K))@pronta; q=(Matrix.Rotation(math.radians(16),4,'Z')@G.to_3x3().to_4x4()@Rx(1.2)).to_3x3().to_4x4(); su_=Matrix.Translation(Vector(v3(26.5,5.204,-13.5))-q@Vector(v3(cx,PY5,0)))@q
    def mano(M,m,ap,k,fa,lon=(0,0,0)):
        Mc=cm5(M@CL); x=Mc[:3,0]/np.linalg.norm(Mc[:3,0]); y=np.array([0,1.,0])-x*x[1]; y/=np.linalg.norm(y); B=np.eye(4); B[:3,:3]=np.c_[x,y,np.cross(x,y)]; B[:3,3]=Mc[:3,3]; g_=z.copy()
        if k>0: j=int(fa*8)%8; w=fa*8%1; g_=z*(1-k)+(C[j]*(1-w)+C[(j+1)%8]*w)*k
        T=B@ruota5((1,0,0),m+7*math.sin(2*math.pi*fa)*k)@TL; o=T[:3,:3]@R.H.P; d=T[:3,:3]@R.H.D; T[:3,3]+=np.array(lon,float)-o*.7*ap-d*1.6*ap; go=B[:3,3]+GOP5+np.array(lon,float)*1.25+np.array([0,-.03*m,-.05*m]); R.posa(g_+APRE5*ap,T,go)
    def anim(f):
        i=f/1.25; gt=360*giri
        if nuova:
            a,s,ap,k,fa=riprese5(i,34.,4.4,2.4,100.,3,28.,gt,112.); ar=cresce5(i,12,27); av=cresce5(i,27,32.5); u=1-a/gt; M=verso5(su_,via,ar,2.6) if ar<1 else Matrix.Translation(ax*(1.3*(1-av)*K))@pronta if av<1 else Matrix.Translation(ax*(L*u*K))@G@Rx(math.radians(gt-a))
            e=1-cresce5(i,1,9.6); m=50*cresce5(i,13,31) if i<34 else -50*s; ap=max(ap,1-cresce5(i,9,12)) if i<34 else ap; mano(M,m,ap,k,fa,np.array([20.,3.,10.])*e); [setattr(o,'hide_render',e>.985) for o in R.O]
        else:
            a,s,ap,k,fa=riprese5(i,8.,4.4,2.4,100.,3,27.5,gt); w=sm(fra(f,83,99)); sc=math.sin((f-108)*.85)*sm(fra(f,108,112))*(1-sm(fra(f,150,158))); M=Matrix.Translation(ax*((L*a/gt+(1.3*min(1.,w*3) if a>=gt else 0.))*K)+Vector(v3(1.0*w,6.6*w,.6*w))+Vector(v3(.12*sc,1.0*sc,.2*sc)))@G@Rx(math.radians(a))
            e=1-cresce5(i,.6,7.2); ap=max(ap,1-cresce5(i,6,8.)) if i<8 else ap; mano(M,50*s,ap,k,fa,np.array([20.,3.,10.])*e); [setattr(o,'hide_render',e>.985) for o in R.O]
        pa.matrix_world=M
        if not nuova:
            h=M@hb; n=0
            for o,t0 in zip(ot,FC): t=(f-t0)/24.; yy=h.z/K-490*t*t; o.hide_render=not(0<=t and yy>.15); o.location=(h.x,h.y,yy*K); o.scale=(.17*K,.17*K,.24*K); n+=1 if t>0 and yy<=.15 else 0
            q_=n/len(FC); pz.hide_render=n==0; pz.matrix_world=Matrix.Translation((h.x,h.y,.012*K))@Matrix.Diagonal((.45+1.5*q_**.5,.38+1.25*q_**.5,1,1))
    return dict(n=115 if nuova else 164,anim=anim,camp=10,lastra=60,mobili=tutti5(pa)+R.O+([] if nuova else [pz]+ot),fuori_no=('palla_gall9','mano'),mar=.03)
@ripresa
def m05_smonta(): return palla5m(False)
@ripresa
def m05_palla2(): return palla5m(True)
# ---------------------------------------------------------------- sul serbatoio: il flessibile
def telaio5(p,d):
    x=np.array(d,float); x/=np.linalg.norm(x); y=np.array([0,1.,0])-x*x[1]; y/=np.linalg.norm(y); B=np.eye(4); B[:3,:3]=np.c_[x,y,np.cross(x,y)]; B[:3,3]=p; return B
def presa_x5(m,nome,po,im,me,r,xs,sdf,D,go,dist=8.4,indietro=1.2,al=(0,0,0),g0=None,**k):
    ct={d:(np.array([x,0,0])+sn5(t)*r,-sn5(t)) for d,t,x in zip('tim',(po,im,me),xs)}; P=sn5(po)-sn5((im+me)/2); P/=np.linalg.norm(P); D=np.array(D,float); D/=np.linalg.norm(D); gm=MOLLE5.copy(); gm[8:16]=[0,50,70,36,0,54,72,38]
    return memo5(nome,lambda: m.prendi(ct,palmo5(m,D,P,np.array(al,float)-D*dist-P*indietro),sdf,go=np.array(go,float),dice=nome,g0=gm if g0 is None else g0,**k))
def corsa5(m,nome,z,T,tt,ti,tm,r,xs,sdf,go,verso,amp=30.,su=.9):
    C=[]
    def onda(p): p%=1.; return (verso*(-amp+4*amp*p),0.) if p<.5 else (verso*(amp-4*amp*(p-.5)),su*math.sin(math.pi*(p-.5)*2))
    for j in range(8):
        (a,la),(b,lb)=onda(j/8),onda(j/8+.5); ct={d:(np.array([x,0,0])+sn5(t+s)*(r+l),-sn5(t+s)) for d,t,x,s,l in zip('tim',(tt,ti,tm),xs,(b,a,a),(lb,la,la))}; C.append(memo5(f'{nome}{j}',lambda: m.prendi(ct,T,sdf,go=np.array(go,float),g0=z,ferma=True,prove=1,dita=.8))[0])
    return C
def dita5(z,C,k,fa): j=int(fa*8)%8; w=fa*8%1; return z*(1-k)+(C[j]*(1-w)+C[(j+1)%8]*w)*k if k>0 else z.copy()
class Impugna5:
    def __init__(s,m,A_,tipo,c,ax,dist,sopra=1,r=.92,go=(-24,-6,16),fuori=0.):
        s.m=m; s.o=[o for o in A_.oggetti('a.'+tipo) if o.type=='MESH'][0]; bpy.context.view_layer.update(); V=np.empty(len(s.o.data.vertices)*3); s.o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3)[::7]; V=(np.c_[V,np.ones(len(V))]@cm5b(s.o).T)[:,:3]
        c=np.array(c,float); ax=np.array(ax,float); q=V-c; q=q-np.outer(q@ax,ax); l=np.linalg.norm(q,axis=1); far=V[l>l.max()-1.2].mean(0)-c; far=far-ax*(far@ax); h=far/np.linalg.norm(far); u=np.cross(ax,h); s.h=h; s.lungo=float(l.max()); e=V[(np.abs(V@h-c@h-dist)<.7)]; ce=c+h*dist+ax*float((e.mean(0)-c)@ax)+u*float((e.mean(0)-c)@u) if len(e)>4 else c+h*dist
        z,T=m.pugno(ce,-h*(1 if sopra else -1),u*(1 if sopra else -1),r,u0=.7); T[:3,3]+=ax*fuori; s.z=z; s.rel=np.linalg.inv(cm5b(s.o))@T; s.go=np.array(go,float); s.ce=np.linalg.inv(T)@np.r_[ce,1]
    def posa(s,apre=0.): bpy.context.view_layer.update(); T=cm5b(s.o)@s.rel; T[:3,:3]/=np.cbrt(np.linalg.det(T[:3,:3])); s.m.posa(s.z+APRE5*apre,T,(T@s.ce)[:3]+s.go)
def cm5b(o): return MT5@np.array(o.matrix_world)
LF5=.40
class Capo6(Capo5):
    def __init__(s,D,copia=None):
        if copia is not None: super().__init__(D,copia); return
        P=pezzi5v(D,LB5,punta=0.,film=True,filo_tubo=LF5); s.da,s.go,s.co,s.bu=P['dado_tubo'],P['gomma_tubo'],P['tubo'],P['tubo'].children[0]; s.bu.parent=None; [bpy.data.objects.remove(q) for q in list(s.co.children)]; [P.pop(k) for k in ('dado_tubo','gomma_tubo','tubo')]; via5(P,*list(P)); s.O=[s.da,s.go,s.co,s.bu]
@ripresa
def m05_stacca():
    S=Serb5(eval(_evm('CAM5F','((-102,112.5,124.5),(-70.5,89.4,40),56,11,(-62,93,42))')),coperchio=False,chiuso=True); [bpy.data.objects.remove(o) for o in S.v.C+S.v.B+[S.v.dado]+S.fl.O]; D=S.D; S.livello(64.); S.w['nome']='acqua'; [setattr(o,'hide_render',True) for o in (S.g1,S.g2)]
    P=pezzi5v(D,LB5,w=1.4,punta=PT5,film=True); via5(P,'parete','dado_tubo','gomma_tubo','tubo','acqua'); O_=tra5(XV5,YV5,40); [mette5(o,O_) for o in P.values()]; a=-.36; [mette5(P[k],O_@rz5(a,(PX5,PY5,0))) for k in ('braccio','palla')]; [mette5(P[k],O_@tra5(spinge5(a))) for k in ('pistone','disco')]
    c0=Capo6(D); c1=Capo6(D,c0); tp=Vector((XV5+PT5,YV5,40)); y=YV5; XR=-88.; c1.posa(verso_x5((XR+1.2-.02,y+7,40),(-1,0,0))); tu=flessibile_t([(0,0,0),(1,0,0),(2,0,0)],.71,'flessibile5',q=150); A_,u=attrezzo('chiave_rullino')
    e0=Vector((-86.7,y+7,40)); d1=Vector((-.12,-.36,.925)).normalized(); q1=Vector((-70.8,80.0,46.)); TOT=(LF5/.1814+.06)*360-116; I0,I1,I2=46.,82.2,94.4
    def giro(i): return 116/360 if i<=I0 else (116+riprese5(i,I0,4.,2.,92.,3,26.,TOT)[0])/360
    def capo(i): gi=corse(i*1.25,17,2,58.,C=13.)[0]/360 if i<36 else giro(i); s=cresce5(i,I1,I2); return (tp+Vector((-min(LF5+.012,gi*.1814),0,0))).lerp(q1,s)+Vector((1.4,-.8,1.))*math.sin(math.pi*s),Vector((1,0,0)).lerp(d1,s).normalized()
    p,d=capo(0); cd=Corda5(e0-Vector((.6,0,0)),(1,0,0),28.8); FO={0:cd.passo(p-d*2.1,d)}
    for q_ in list(range(4,int(I1),7))+[I1+j*.8 for j in range(18)]: p,d=capo(q_); FO[q_]=cd.passo(p-d*2.1,d)
    KF=np.array(sorted(FO)); FO=np.array([FO[q_] for q_ in KF])
    def forma(i): j=int(np.clip(np.searchsorted(KF,i,side='right')-1,0,len(KF)-2)); w=min(1.,max(0.,(i-KF[j])/(KF[j+1]-KF[j]))); return FO[j]*(1-w)+FO[j+1]*w
    dp=(Vector((0,-1,0))+d1*d1.y).normalized(); lab=q1+d1*(LF5+.03)+dp*.93; ri=Rivolo5([tuple(x) for x in (q1-d1*.9+dp*.16,q1-d1*.1+dp*.24,q1+d1*.28+dp*.66,lab,lab+Vector((.02,-.5,.06)),lab+Vector((.03,-2.,.10)),lab+Vector((.03,-8.,.12)),lab+Vector((.03,-20.,.12)))],.27,D['ge'],'acqua',16,110)

    R=Man5('right'); posa_chiave(u,(tp.x-.67,y,40),AX5,(-.10,-.42,.90),0.); fist=Impugna5(R,A_,'chiave_rullino',(tp.x-.67,y,40),(-1,0,0),13.,0,go=(-22,-8,16))
    xd=(-.63+LF5-.01)/2; tubo_=tronco5((0,0,0),(1,0,0),.93,-30,-.5); dado_=tronco5((0,0,0),(1,0,0),1.36,xd-.54,xd+.54); fuori_=unione5(tronco5((0,0,0),(1,0,0),1.05,.2,3.),tronco5((0,0,0),(1,0,0),1.8,2.6,3.7)); muro=lambda Q: 3.6-Q[:,0]; sd=lambda Q: np.minimum(unione5(dado_,tubo_,fuori_)(Q),muro(Q)); GO=(-22.,-15.,8.); GF=np.array([-12.,-18.,-12.]); DD=(.9,.35,-.2); xs=(-.35,-.25,-.35); FO_=dict(tt=4.,fermo=.006,storta=.15,indietro=1.6)
    z,TN=presa_x5(R,'flexR',60,270,230,1.36,xs,sd,DD,GO,**FO_); C=corsa5(R,'flexRc',z,TN,60,270,230,1.36,xs,sd,GO,1)
    zb,TB=presa_x5(R,'boccolaR',60,270,230,.92,(-1.9,-1.8,-2.2),lambda Q: unione5(dado_,tubo_)(Q),DD,GO,g0=z,**FO_)
    def anim(f):
        i=f/1.25; e=1-sm(fra(f,3,16)); g,h,al=corse(f,17,2,58.,C=13.); w=sm(fra(f,43.5,53)); gi=g/360 if i<36 else giro(i); posa_chiave(u,(tp.x-.67,y,40),AX5,(-.10,-.42,.90),h-22,via=8*e+14*w,alto=1.5*al+.8*w,entra=(-3*e-7*w,-24*e-30*w,15*e+18*w)); ch=A_.oggetti('a.chiave_rullino'); via=i<1.4 or i>41.2; [setattr(o,'hide_render',via) for o in ch+R.O]
        if not via: fist.posa()
        p,d=capo(i); M=verso_x5(tuple(p),tuple(d)); c0.posa(M,-gi); tu.posa(forma(i)); ri.posa(f,1-.80*sm(fra(f,131,142)),fra1(f,140,147)**2,fra1(f,121,128)**1.6)
        ar=1-cresce5(i,41.2,I0-.3)
        if i>41.2 and ar<=.985:
            [setattr(o,'hide_render',False) for o in R.O]; _,s,ap,k,fa=riprese5(i,I0,4.,2.,92.,3,26.,TOT); ap=max(ap,1-cresce5(i,I0-1.6,I0)) if i<I0 else ap; F=telaio5(tuple(p),tuple(d)); b=cresce5(i,I1-2.2,I1-.1); G=dita5(z,C,k,fa); T=F@ruota5((1,0,0),-43*s-6*math.sin(2*math.pi*fa)*k)@TN; o=T[:3,:3]@R.H.P; q=T[:3,:3]@R.H.D; T[:3,3]-=o*.5*ap+q*1.2*ap; sf=cresce5(i,I1,I2); go=(F@np.array([*GO,1.]))[:3]*(1-sf)+(F[:3,3]+GF)*sf
            if b>0: TB_=F@TB; T=slerp5(T,TB_,b); G=G*(1-b)+zb*b+APRE5*.5*math.sin(math.pi*b)
            lon=np.array([-15.,-19.,13.])*ar; T[:3,3]+=lon; R.posa(G+APRE5*ap,T,go+lon*1.2)
    return dict(n=149,anim=anim,camp=10,lastra=52,mobili=[tu.o,ri.o]+c0.O+R.O+A_.oggetti('a.chiave_rullino'),fuori_no=('dado_flex5','guarn_flex5','flessibile5','chiave_rullino','mano'),mar=.03)
# ---------------------------------------------------------------- sul serbatoio: il dado grande
@ripresa
def m05_dado2():
    S=Serb5(eval(_evm('CAM5Q','((-55.2,107.5,97),(-57.0,91.2,40),49,11,(-56,93,42))')),coperchio=False,chiuso=True); [bpy.data.objects.remove(o) for o in S.v.C+S.v.B+[S.v.dado]+S.fl.O]; D=S.D; S.livello(64.); S.w['nome']='acqua'; [setattr(o,'hide_render',True) for o in (S.g1,S.g2)]
    P=pezzi5v(D,LB5,w=1.4,punta=PT5,film=True); via5(P,'parete','dado_tubo','gomma_tubo','tubo','acqua'); a=-.36; y=YV5; VA=[(P[k],Matrix.Identity(4)) for k in ('corpo','guarnizione','perno','copiglia')]+[(P[k],rz5(a,(PX5,PY5,0))) for k in ('braccio','palla')]+[(P[k],tra5(spinge5(a))) for k in ('pistone','disco')]; O_=tra5(XV5,y,40); [mette5(o,O_@M) for o,M in VA]; mette5(P['dado'],O_)
    c0=Capo6(D); c1=Capo6(D,c0); e0=Vector((-86.7,y+7,40)); c1.posa(verso_x5((-86.82,y+7,40),(-1,0,0))); d1=Vector((-.12,-.36,.925)).normalized(); q1=Vector((-70.8,80.0,46.)); tp=Vector((XV5+PT5,y,40)); cd=Corda5(e0-Vector((.6,0,0)),(1,0,0),28.8)
    for s in (0,.25,.5,.75,1.): d=Vector((1,0,0)).lerp(d1,s).normalized(); X_=cd.passo(tp.lerp(q1,s)+Vector((1.4,-.8,1.))*math.sin(math.pi*s)-d*2.1,d)
    flessibile_t([(0,0,0),(1,0,0),(2,0,0)],.71,'flessibile5',q=150).posa(X_); c0.posa(verso_x5(tuple(q1),tuple(d1)))
    A_,u=attrezzo('chiave_rullino'); NC=-2.22; CH=(XV5-2.45,y,40); L=Man5('left'); R=Man5('right'); posa_chiave(u,CH,AX5,(-.10,-.42,.90),0.); fist=Impugna5(R,A_,'chiave_rullino',CH,(-1,0,0),13.,0,go=(-22,-8,16),fuori=.75)
    I0,IB,I1,I2,IE=51.,69.,75.,89.,99.; TOT=(5.35-1.83+.012)/.1814*360; GX=[0,IB,I1,I2,IE]; GY=[0,386,386+156,386+156+14*445,TOT]
    def giro(i): return corse(i*1.25,17,2,58.,C=13.)[0] if i<=36 else 116+riprese5(i,I0,4.,2.,90.,3,26.,9999.)[0] if i<=IB else float(np.interp(i,GX,GY))
    xs=(-2.55,-2.6,-2.6); GL=np.array([6.,28.,8.]); sl=lambda Q: np.minimum(unione5(tronco5((0,0,0),(1,0,0),1.95,-.2,.4),tronco5((0,0,0),(1,0,0),1.44,.3,5.3),tronco5((5.9,-.8,0),(0,0,1),1.35,-1.5,1.5),tronco5((6.5,-1.78,0),(1,-.36,0),.45,0,30))(Q),Q[:,0]+.2); cl={d:(np.array([x,0,0])+sn5(t)*1.44,-sn5(t)) for d,t,x in zip('tima',(8,184,190,196),(4.2,5.0,3.2,1.5))}
    zl,TL=memo5('dentro',lambda: L.prendi(cl,palmo5(L,np.array([0,-.995,.1]),np.array([0,0,1.]),np.array([3.6,7.6,-1.96])),sl,go=GL,dice='dentro',g0=MOLLE5.copy(),tt=3.,fermo=.006,storta=.15))
    GO=np.array([-24.,-12.,10.])
    sd=lambda Q: np.minimum(unione5(tronco5((0,0,0),(1,0,0),1.06,-5.4,-2.5),tronco5((0,0,0),(1,0,0),1.5,NC-.39,NC+.39),tronco5((0,0,0),(1,0,0),1.75,-1.85,-1.6))(Q),-1.68-Q[:,0]); Pd=np.array([0,1,.3])/math.hypot(1,.3); Dd=np.array([.95,.2,-.1]); Dd/=np.linalg.norm(Dd); gm=MOLLE5.copy(); gm[8:16]=[0,50,70,36,0,54,72,38]
    ct={d:(np.array([x,0,0])+sn5(t)*1.5,-sn5(t)) for d,t,x in zip('tim',(75,285,245),xs)}; z,TN=memo5('grande',lambda: R.prendi(ct,palmo5(R,Dd,Pd,np.array([NC,0,0])-Dd*8.4-Pd*1.6),sd,go=GO,dice='grande',g0=gm,tt=4.,fermo=.006,storta=.15)); C=corsa5(R,'grandec',z,TN,75,285,245,1.5,xs,sd,GO,1)
    OR=np.array([XV5,y,40.])
    def anim(f):
        i=f/1.25; e=1-sm(fra(f,5,16)); g,h,al=corse(f,17,2,58.,C=13.); w=sm(fra(f,43.5,53)); gi=giro(i)/360; ind=gi*.1814; posa_chiave(u,(CH[0]-min(ind,.06),y,40),AX5,(-.10,-.42,.90),h-22,via=8*e+14*w,alto=1.5*al+.8*w,entra=(-3*e-7*w,-24*e-30*w,15*e+18*w)); t_=math.radians(-25-22+h); u.matrix_basis=Matrix(MW5@ruota5(np.cross([0,math.sin(t_),math.cos(t_)],[1.,0,0]),-5.,np.array(CH))@MT5)@u.matrix_basis; ch=A_.oggetti('a.chiave_rullino'); via=i<2.8 or i>41.2;
        [setattr(o,'hide_render',via) for o in ch]
        kv=cresce5(i,129.5,142.8); su=.25*math.sin(math.pi*kv); Mv=tra5(6.6*kv,su,0)@O_; [mette5(o,Mv@M) for o,M in VA]

        al_=1-cresce5(i,1.2,9.5); [setattr(o,'hide_render',al_>.985) for o in L.O]
        if al_<=.985: T=TL.copy(); T[:3,3]+=OR+np.array([6.6*kv,su,0])+np.array([2.,27.,5.])*al_; L.posa(zl+APRE5*min(1.,al_*5)*1.3,T,OR+np.array([6.6*kv,0,0])+GL+np.array([2.,30.,5.])*al_)

        n1,n2=cresce5(i,100,108.5),cresce5(i,120,127.); r1=cresce5(i,115.5,120.); VIA=np.array([-13.,-17.,15.]); no=np.array([-1.0*min(1.,n1*4),0,0])+VIA*n1**1.4; Q1=ruota5((0,1,0),52*cresce5(i,101,107),OR+np.array([NC-ind,0,0])+no); Mn=Matrix(MW5@Q1@MT5)@tra5(*no)@O_@tra5(-ind);
        mette5(P['dado'],Mn@Matrix.Rotation(-2*math.pi*gi,4,'X'))
        ro=np.array([-3.95*r1,0,0])+VIA*n2**1.4; Q2=ruota5((0,1,0),62*cresce5(i,118.6,123.5),OR+np.array([-1.74,0,0])+ro); mette5(P['rondella'],Matrix(MW5@Q2@MT5)@tra5(*ro)@O_@Matrix.Rotation(.4*r1,4,'X'))
        if i<44.8: [setattr(o,'hide_render',via) for o in R.O]; via or fist.posa(); return
        LON=np.array([-15.,-19.,13.]); a0=1-cresce5(i,44.8,I0-.3) if i<I0 else 0.; b=cresce5(i,108.5,114.4)
        if i<108.5: _,s,ap,k,fa=riprese5(i,I0,4.,2.,90.,3,26.,1e5); s=0. if i>IB+.01 else s; k=k*(1-cresce5(i,IE-1.5,IE)) if i>IB else 0.; pos=OR+np.array([-ind,0,0])+no+LON*a0; ap=max(ap,min(1.,a0*4))
        else: s=0.; k=0.; fa=0.; ap=(1-cresce5(i,113.6,115.4))*.9+.10; pos=OR+np.array([.42,0,0])+ro+np.array([-13.5,-17.,15.])*(1-b)
        T=ruota5((1,0,0),-43*s-6*math.sin(2*math.pi*fa)*k)@TN; o=T[:3,:3]@R.H.P; q=T[:3,:3]@R.H.D; T[:3,3]+=pos-o*.5*ap-q*1.2*ap; [setattr(o_,'hide_render',i>127.5) for o_ in R.O]; go=pos+GO; Qx=Q1 if i<108.5 else Q2; gq=(Qx@np.r_[go,1])[:3]; R.posa(dita5(z,C,k,fa)+APRE5*ap,Qx@T,go*.45+gq*.55)
    return dict(n=182,anim=anim,camp=10,lastra=52,mobili=[q for o,_ in VA for q in tutti5(o)]+[P['dado'],P['rondella']]+L.O+R.O+A_.oggetti('a.chiave_rullino'),fuori_no=('dado_carico','rondella5','valvola_gall9','braccio9','palla_gall9','pistone9','guarn9','guarnizione_parete','perno5','copiglia5','mano','chiave_rullino'),mar=.03)
# ---------------------------------------------------------------- la stessa valvola anche nelle altre riprese: la carta, la regolazione, il serbatoio sano
YG5=80.4
def vera_in5(S,flessibile=False,fuori=True,na=1):
    [bpy.data.objects.remove(o) for o in S.v.C+S.v.B+[S.v.dado]+(S.fl.O if flessibile else [])]; S.w['nome']='acqua'; P=pezzi5v(S.D,LB5,w=1.4,punta=PT5,film=True,na=na); via5(P,'parete','dado_tubo','gomma_tubo','tubo','acqua',*(() if fuori else ('dado','rondella'))); return P
class Braccio5:
    def __init__(s,P,da=8.,lungo=6.): bpy.context.view_layer.update(); s.o,s.pa,s.da,s.l=P['braccio'],P['palla'],da,lungo; V=np.empty(len(s.o.data.vertices)*3); s.o.data.vertices.foreach_get('co',V); s.V=V.reshape(-1,3)/K; s.g=None
    def centro(s,gradi): b=math.radians(gradi); R=s.l/b; L=LB5-s.da-s.l; return s.da+R*math.sin(b)+L*math.cos(b),-R*(1-math.cos(b))-L*math.sin(b)
    def posa(s,M,gradi):
        b=math.radians(gradi); R=s.l/b; x0=PX5+s.da
        if s.g is None or abs(gradi-s.g)>1e-4: x=s.V[:,0]-x0; y=s.V[:,2]-PY5; f=b*np.clip(x/s.l,0,1); d=np.maximum(0,x-s.l); q=x>0; X=np.where(q,x0+R*np.sin(f)+d*math.cos(b)+y*np.sin(f),s.V[:,0]); Y=np.where(q,PY5-R*(1-np.cos(f))-d*math.sin(b)+y*np.cos(f),s.V[:,2]); s.o.data.vertices.foreach_set('co',(np.c_[X,s.V[:,1],Y]*K).astype(np.float32).ravel()); s.o.data.update(); s.g=gradi
        mette5(s.o,M); mette5(s.pa,M@tra5(x0+R*math.sin(b),PY5-R*(1-math.cos(b)))@rz5(-b)@tra5(-(x0+s.l),-PY5))
@ripresa
def m05_giusto():
    S=Serb5(C5M); P=vera_in5(S,fuori=False,na=60); O_=tra5(XV5,YV5,40); [mette5(P[k],O_) for k in ('corpo','guarnizione','perno','copiglia')]; B=Braccio5(P); PG=36.; bx,by=B.centro(PG); R=math.hypot(bx,by); g0=math.atan2(by,bx); yp=YV5+PY5
    def anim(f):
        t=min(14.,max(0.,f-50.)); u=max(0.,min(f,50.)-4.+t-t*t/28.)/53.; q=max(0.,1-t/14.); y=mix(67.,YG5,u); a=math.asin(max(-1.,min(1.,(y-yp)/R)))-g0; S.livello(y); B.posa(O_@rz5(a,(PX5,PY5,0)),PG); [mette5(P[k],O_@tra5(spinge5(a))) for k in ('pistone','disco')]; S.flusso(f,q if q>.03 else 0,0)
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=[S.w,S.g1,S.g2,P['braccio'],P['pistone'],P['disco']]+tutti5(P['palla']),fuori_no=('palla_gall9','braccio9','pistone9','guarn9'),mar=.03)
@ripresa
def m05_regola():
    S=Serb5(eval(_evm('CAM5G','((6,120,140),(-26,86,40),50,11,(-28,88,40))')),coperchio=False,chiuso=True); S.livello(64.); [setattr(o,'hide_render',True) for o in (S.g1,S.g2)]; P=vera_in5(S,fuori=False,na=60); O_=tra5(XV5,YV5,40); [mette5(P[k],O_) for k in ('corpo','guarnizione','perno','copiglia','pistone','disco')]; B=Braccio5(P); L=Man5('left'); R=Man5('right'); pv=np.array([XV5+PX5,YV5+PY5,40.]); GS=np.array([-2.,28.,10.]); GD=np.array([14.,26.,10.])
    cs={d:(np.array([x,0,0])+sn5(t)*.40,-sn5(t)) for d,t,x in zip('tima',(40,225,230,235),(5.6,6.3,4.5,2.8))}; ss=lambda Q: unione5(tronco5((0,0,0),(1,0,0),.40,-1,30),tronco5((-6.5,1.78,0),(1,0,0),1.44,0,5.3),tronco5((-.6,.9,0),(0,0,1),1.3,-1.55,1.55))(Q); zs,TS=memo5('regolaS',lambda: L.prendi(cs,palmo5(L,np.array([0,-1,-.15])/math.hypot(1,.15),np.array([0,0,1.]),np.array([5.,5.6,-1.6])),ss,go=GS,dice='regolaS',g0=MOLLE5.copy(),tt=3.,fermo=.006,storta=.15))
    q=lambda az,la: np.array([math.cos(math.radians(la))*math.sin(math.radians(az)),math.sin(math.radians(la)),math.cos(math.radians(la))*math.cos(math.radians(az))]); cd={d:(q(*v)*RP5,-q(*v)) for d,v in dict(t=(328,14),i=(243,14),m=(221,16),a=(200,18),p=(181,24)).items()}; sp=lambda Q: np.minimum(np.linalg.norm(Q,axis=1)-RP5,tronco5((0,0,0),(-.883,.469,0),.95,3,14)(Q)); Dd=np.array([-.8,-.3,-.5]); zd,TD=memo5('regolaD',lambda: R.prendi(cd,palmo5(R,Dd/np.linalg.norm(Dd),np.array([-.2,-1,-.1]),np.array([2.2,5.6,1.6])),sp,go=GD,dice='regolaD',tt=1.2))
    def anim(f): b=20+16*sm(fra(f,8,44)); B.posa(O_,b); x,y=B.centro(b); c=pv+np.array([x,y,0]); L.posa(zs,sposta5(*pv)@TS,pv+GS); R.posa(zd,sposta5(*c)@ruota5((0,0,1),-(b-20)*.6)@TD,c+GD)
    return dict(n=54,anim=anim,camp=10,lastra=60,mobili=[P['braccio']]+tutti5(P['palla'])+L.O+R.O,fuori_no=('mano','palla_gall9','braccio9'),mar=.03)
@ripresa
def m05_carta():
    S=Serb5(eval(_evm('CAM5P','((-84,103,108),(-60.5,87,40),64,9,(-58,88,40))')),coperchio=False,chiuso=False); D=S.D; S.livello(64.); [setattr(o,'hide_render',True) for o in (S.g1,S.g2)]; P=vera_in5(S,flessibile=True); O_=tra5(XV5,YV5,40); [mette5(o,O_) for o in P.values()]; a=-.36; [mette5(P[k],O_@rz5(a,(PX5,PY5,0))) for k in ('braccio','palla')]; [mette5(P[k],O_@tra5(spinge5(a))) for k in ('pistone','disco')]
    c0=Capo6(D); c1=Capo6(D,c0); y=YV5; tp=Vector((XV5+PT5,y,40)); c0.posa(verso_x5(tuple(tp),(1,0,0))); c1.posa(verso_x5((-86.82,y+7,40),(-1,0,0))); flessibile_t([(0,0,0),(1,0,0),(2,0,0)],.71,'flessibile5',q=150).posa(Corda5(Vector((-87.3,y+7,40)),(1,0,0),28.8).passo(tp-Vector((2.1,0,0)),(1,0,0)))
    A_,ca=attrezzo('carta'); OC=A_.oggetti('a.carta'); [o.__setitem__('nome','carta') for o in OC]; R=Man5('right'); tp=np.array(tp); GO=np.array([-16.,-9.,22.]); GF=np.array([-8.,-24.,8.]); su=np.array([0,1.,0]); Dc=np.array([.45,.1,-.88]); Dc/=np.linalg.norm(Dc); foglio=lambda r,p,ti=0.: sposta5(*p)@ruota5((1,0,0),r)@ruota5((0,0,1),ti)
    sd=lambda Q: np.minimum(np.minimum(tronco5((0,1.85,-.7),(1,0,0),1.6,-1.6,3.7)(Q),3.72-Q[:,0]),np.r_[-.26-Q[:40,1],scatola5((0,-1.5,0),(3.75,1.60,4.5))(Q[40:])] if len(Q)==50 else scatola5((0,0,0),(3.75,.2,4.5))(Q)); gm=MOLLE5.copy(); gm[8:16]=[0,26,34,18,0,30,38,20]; z,TC=memo5('carta',lambda: R.prendi(dict(t=(np.array([2.4,.10,3.8]),-su),i=(np.array([2.5,-.26,0.]),su),m=(np.array([.8,-.26,-.2]),su)),palmo5(R,Dc,su,np.array([.4,-2.2,7.2])),sd,go=GO,dice='carta',g0=gm,tt=3.,fermo=.006,storta=.12))
    def anim(f):
        e=sm(fra(f,2,16)); g=sm(fra(f,20,40)); v=sm(fra(f,44,58)); p=np.array([-.10-2.75*g,-1.94+.35*g-.55*math.sin(math.pi*g),.7])*(1-v)+np.array([-2.7,-8.7,10.])*v+np.array([-6.,-27.,14.])*(1-e); M=sposta5(*tp)@foglio(2+64*v,p,3.5*g*(1-v)); ca.matrix_basis=W0@Matrix(M@sposta5(0,.12,0))@Matrix.Rotation(math.radians(-3),4,'Y')@Matrix.Diagonal((.86,.8,.81,1))
        via=e<.012; [setattr(o,'hide_render',via) for o in OC+R.O]; via or R.posa(z,M@TC,tp+p+GO*(1-v)+GF*v)
    return dict(n=66,anim=anim,camp=12,lastra=56,mobili=OC+R.O,fuori_no=('carta','mano'),mar=.03)
def scatola5(c,h): c,h=np.array(c,float),np.array(h,float); return lambda P: (lambda q: np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0))(np.abs(P-c)-h)
