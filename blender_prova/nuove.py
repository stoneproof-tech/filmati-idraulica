
def disco_acqua(r,m,nome='acqua_s',n=56):
    V=[];F=[]; k=14
    for i in range(k+1):
        for j in range(n): a=2*math.pi*j/n; q=r*i/k; V.append((q*math.cos(a),q*math.sin(a),0))
    for i in range(k):
        for j in range(n): b=(j+1)%n; F.append((i*n+j,(i+1)*n+j,(i+1)*n+b,i*n+b))
    o=nm(oggetto(nome,V,F,m),'acqua_secchio'); return o,np.array(V)
def disco_posa(o,V,r,z,f,onda):
    P=V.copy(); q=np.hypot(V[:,0],V[:,1])/max(1e-6,np.hypot(V[-1,0],V[-1,1])); P[:,:2]*=r/max(1e-6,np.hypot(V[-1,0],V[-1,1])); P[:,2]=z+onda*(np.cos(q*17-f*1.1)*np.exp(-q*2.2)*.055+.012*np.sin(P[:,0]*9+f*.7)*np.cos(P[:,1]*8-f*.5)); o.data.vertices.foreach_set('co',P.ravel().astype(np.float32)); o.data.update()
SEC=(4.15,-.15,0)
def raggio_secchio(z): return float(np.interp(z,[.06,2.46],[.925,1.23]))
def cucina_brocca(liv=LIV):
    S={}
    def ex(B): S['b'],S['a']=brocca_ogg(); S['s']=secchio(); S['s'].location=SEC; S['s'].rotation_euler=(0,0,.9)
    B=cucina_piena(cesti=(False,False),liv=liv,extra=(ex,)); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.split('.')[0]=='spugna']
    for o in bpy.data.objects:
        if o.name.split('.')[0] in('flacone','tappo'): o.location.x-=.55; o.location.y+=.15
    pm=bpy.data.materials['piano']; oggetto('piano',[(7.99,-3.1,0),(16,-3.1,0),(16,3.05,0),(7.99,3.05,0),(7.99,-3.1,-.4),(16,-3.1,-.4)],[(0,1,2,3),(0,4,5,1)],pm,False)['nome']='piano'; bpy.data.objects['muro'].scale.x=2.2
    for r in range(7):
        for c in range(5): o=bpy.data.objects.new('piastrella',bpy.data.meshes['piastrella']); o.location=(11+c*2+(1 if r%2 else 0),3.05,.53+r*1.0); bpy.context.scene.collection.objects.link(o); o['nome']='piastrelle'
    camera((1.75,-7.9,12.6),(1.72,.10,1.12),40,7,(1.8,-.2,.6)); m=acqua(sporca=.62,nome='getto',tinta=(.40,.36,.24)); g=tubo([(0,0,-j*.1) for j in range(24)],.05,14,m,'getto'); nm(g,'acqua'); S['g']=g; S['gV']=np.array([q.co[:] for q in g.data.vertices]); am=acqua(sporca=.80,nome='acqua_s',tinta=(.40,.36,.24)); S['w'],S['wV']=disco_acqua(1.0,am); return B,S
def brocca_giro(B,S,u,f,liv,pieno0,pieno1,basso=False):

    b,a=S['b'],S['a']; G=math.radians(84 if basso else 72); P=np.array([
        (0,.35,2.35,0),(.10,-.45,.35,G*.55),(.18,-.78,-1.16 if basso else -1.22,G),(.27,-.72,-1.16 if basso else -1.20,G),(.35,-.45,-.45,G*.35),(.42,.05,1.2,.02),(.52,1.7,3.75,.0),(.60,2.72,4.02,.10),(.68,2.86,4.05,math.radians(84)),(.80,2.90,4.10,math.radians(112)),(.86,2.90,4.10,math.radians(112)),(.93,2.3,3.9,.4),(1.0,.35,2.35,0)])
    def s(k):
        i=min(len(P)-2,int(np.searchsorted(P[:,0],u,side='right')-1)); t=(u-P[i,0])/(P[i+1,0]-P[i,0]); p0=P[max(0,i-1),k]; p1,p2=P[i,k],P[i+1,k]; p3=P[min(len(P)-1,i+2),k]; h0=(p2-p0)/2 if 0<i else 0; h1=(p3-p1)/2 if i<len(P)-2 else 0
        if (p2-p1)*(h0)<=0: h0=0
        if (p2-p1)*(h1)<=0: h1=0
        return (2*t**3-3*t*t+1)*p1+(t**3-2*t*t+t)*h0+(-2*t**3+3*t*t)*p2+(t**3-t*t)*h1
    x,z,an=s(1),s(2),s(3); b.location=(x,-.15,z); b.rotation_euler=(0,an,0); versa=sm(fra(u,.655,.70))*(1-sm(fra(u,.80,.845))); uscito=sm(fra(u,.665,.83)); a.hide_render=not(.33<u<.80 and abs(an)<.24); a.location=(.0,0,0); a.rotation_euler=(0,-an,0); a.scale=(.93,.93,1)
    g=S['g']; g.hide_render=versa<.08; zs=mix(pieno0,pieno1,sm(fra(u,.70,.90))); 
    if not g.hide_render:
        p0=b.matrix_basis@Vector((.80,0,1.50)); V=S['gV'].copy(); k=14; n=len(V)//k; testa=min(1,max(.05,fra(u,.655,.705))); coda=sm(fra(u,.80,.845))
        for j in range(n): t=j/(n-1); t=coda*.98+(testa-coda*.98)*t if testa>coda else testa; th=np.linspace(0,2*math.pi,k,endpoint=False); w=.19*versa*(1-.40*t)*(1+.14*math.sin(f*1.5+t*9)); V[j*k:(j+1)*k]=np.c_[p0.x-.03+.36*t**.55+w*np.cos(th)*.75,p0.y+w*1.35*np.sin(th),np.full(k,p0.z-(p0.z-zs)*t*t*.55-(p0.z-zs)*t*.45)]
        g.data.vertices.foreach_set('co',V.ravel().astype(np.float32)); g.data.update()
    w=S['w']; w.hide_render=zs<.09; w.location=(SEC[0],SEC[1],0); disco_posa(w,S['wV'],raggio_secchio(max(.07,zs))-.012,max(.07,zs),f,.25+1.4*sm(fra(u,.68,.74))*(1-sm(fra(u,.86,1.0)))); return (x,z)
def spinte_brocca(u,x,f):
    F=[]
    if .10<u<.20: F=[(x+.6,-.15,.5,26*math.sin(f*1.1))]
    if .27<u<.36: F=[(x+.7,-.15,.45,20*math.cos(f*1.0))]
    if .36<=u<.46: F=[(x+.8+.1*math.sin(f*2),-.15+.1*math.cos(f*3),.10,24*math.sin(f*2.3))]
    return F
@ripresa
def brocca():
    B,S=cucina_brocca(); v=B.V[0]
    def anim(f):
        u=min(1,max(0,fra(f,3,104))); liv=LIV-.09*sm(fra(u,.17,.34)); x,z=brocca_giro(B,S,u,f,liv,.07,.30); v.passo(1/FPS,spinte_brocca(u,x,f)); B.V[-3.9].passo(1/FPS,[]); [w.posa(liv) for w in B.V.values()]; galleggia(B.S,B.V,liv)
    return dict(n=106,anim=anim,bordo=(.10,.97,.06,1.0),camp=6)
@ripresa
def brocche():
    B,S=cucina_brocca(LIV-.09); v=B.V[0]; T=27; K=4; L=[LIV-.09,-1.27,-1.48,-1.64,-1.745]; Z=[.30,.80,1.30,1.75,2.10]
    def anim(f):
        c=min(K-1,int(f//T)); u=min(1,(f-c*T)/T); liv=mix(L[c],L[c+1],sm(fra(u,.17,.36))); x,z=brocca_giro(B,S,u if f<K*T else 1,f,liv,Z[c],Z[c+1],c>=2); v.passo(1/FPS,[(a,b,r,q*(1.0 if liv<-1.5 else 1.6)*max(.25,min(1,(liv+1.86)/.5))) for a,b,r,q in spinte_brocca(u,x,f)]); B.V[-3.9].passo(1/FPS,[]); v.h*=.97; [w.posa(liv) for w in B.V.values()]; galleggia(B.S,B.V,liv)
        if f>=(K-.62)*T and f>=(K-1)*T+.93*T: S['b'].location=(.35,-.15,2.35)
    def mob(f):
        c=min(K-1,int(f//T)); u=min(1,(f-c*T)/T); L=[S['b']]+list(S['b'].children)
        if u<.52: L=L+[B.V[0].o,B.V[-3.9].o]
        if u>.50 or u<.06: L=L+[S['g'],S['w'],S['s']]
        return L
    return dict(n=K*T+4,anim=anim,camp=7,lastra=32,mobili=mob,mar=.03,svelti=[(int((c*T+q)/PASSO),int((c*T+z)/PASSO)+1) for c in range(K) for q,z in ((0,5),(9,17),(23,27))])
# ---------- in sezione: il sifone aperto con le vasche piene ----------
def cam_alta_bassa(): return camera((-1.55,-18.4,.9),(-1.55,0,-3.70),50,22,(0,0,-3))
def fondo_mobile(S):
    mel,_=mat('melamina_s',c=(.52,.49,.45),r=.5); nm(scatola('fondo_m',(-3.45,1.5,-7.45),(12.06,3.0,.18),mel),'mobile'); S.pozza=nm(oggetto('acqua_p',*pozza_geo(),S.acq),'pozza'); S.pozza.location=(.05,.35,-7.352)
def pozza_geo(n=72):
    V=[(0,0,.035)];F=[]
    for k,(q,z) in enumerate(((.5,.035),(.9,.032),(.97,.022),(1.0,.002))):
        for i in range(n): a=2*math.pi*i/n; w=q*(1+.10*math.sin(3*a+1)+.06*math.sin(5*a)+.03*math.sin(9*a+2)); V.append((w*math.cos(a),max(-.36/1.0,w*math.sin(a)*.5) if False else w*math.sin(a)*.5,z))
    F=[(0,1+i,1+(i+1)%n) for i in range(n)]
    for k in range(3): F+=[(1+k*n+i,1+(k+1)*n+i,1+(k+1)*n+(i+1)%n,1+k*n+(i+1)%n) for i in range(n)]
    return V,F
def schizzi(S,m,n=60,seme=8):
    me=bpy.data.meshes.new('sz'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=10,v_segments=6,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); rg=np.random.default_rng(seme); S.sz=[]
    for i in range(n): o=bpy.data.objects.new('goccia',me); bpy.context.scene.collection.objects.link(o); o.hide_render=True; S.sz.append((o,rg.uniform(0,9),rg.normal()*.14,rg.uniform(.16,.34),rg.uniform(.02,.055),rg.uniform(-.2,.5)))
def schizzi_posa(S,f,su,x0,z0):
    for o,t0,vx,vz,r,y in S.sz:
        a=(f+t0)%9; z=z0+vz*a-.045*a*a; o.hide_render=bool(su<.3 or z<z0-.02); 
        if not o.hide_render: o.location=(x0+vx*a*1.2,.05+y*.4,z); o.scale=(r*su,r*su,r*su)
@ripresa
def sez_cade():
    S=sezione(coppa=False,grasso=False); cam_alta_bassa(); fondo_mobile(S); [setattr(o,'location',(-1.75,0,-2.13)) for o in list(bpy.data.objects) if o.get('nome')=='bicchiere']; co=S.tubi[2]; co.hide_render=True; m=S.acq; g=mezzo_tornio('acqua_c',[(.001,0),(.165,0),(.165,-.35),(.15,-1.2),(.135,-2.0),(.13,-2.55),(.001,-2.55)],m,None,28); nm(g,'acqua'); g.location=(0,.012,-4.80); gc,_=mat('goccia_s',c=(.55,.72,.75),r=.08,spec=.8); schizzi(S,gc); particelle(S,60)
    def anim(f):
        su=sm(fra(f,3,6)); g.hide_render=f<3; g.scale=(su*(1+.03*math.sin(f*1.7)),su,min(1,max(.02,fra(f,3,8)))); t=max(0,fra(f,7,60)); r=.25+3.4*min(1,t)**.6; S.pozza.scale=(r,min(1.6,r*.62),1); S.pozza.hide_render=f<7; schizzi_posa(S,f,sm(fra(f,7,12)),0,-7.33); [sez_livello(S,cx,LIV-.42*max(0,fra(f,4,60)),lambda x:.012*math.sin(x*6-f*.6)) for cx in CX]; part_posa(S,{'d':f*.22,'s':f*.16},True); [setattr(q[0],'hide_render',True) for q in S.pt if q[0].location.z<-4.7 or q[0].location.x>.2]
    return dict(n=60,anim=anim,bordo=(.06,.94,.0,.97),camp=8)
