










_ev27=__import__('os').environ.get; _cv27=lambda k,s: eval(_ev27(k,s))
va27=lambda i,a,b: sm(min(1.,max(0.,(i-a)/(b-a))))
@ripresa
def e08_bagno(): Stanza9(_cv27('CAM27B','((106,74,118),(-2,68,12),42,10,(0,62,18))')); return dict(n=1,anim=lambda f:None,camp=10,lastra=52)
def mano_metro27(lato='right'): H=Mano9(lato); H.forma=lastra9(0,6.3,1.8); H.fid='cassa'; H.u0=2.2; H.pa=140; H.vuoto=2.2; return H
@ripresa
def e08_lungo():
    S=Stanza9(_cv27('CAM27L','((60,51,62),(2.4,54.6,16.5),58,9,(3,55,14))')); M=Metro9(); D=mano_metro27(); x,y=4.25,57.4
    def anim(f):
        i=f/1.25; e=1-va27(i,.6,9.)+va27(i,24.5,31.5); p=.06+6*min(1.,e*3); b=p+33.6; g=Vector((22*e,-20*e,26*e)); M.posa(p,b,y,x); Q=W0@Matrix.Translation(g)@W0.inverted(); [setattr(o,'matrix_world',Q@o.matrix_world) for o in M.ga+M.ca]; M.na.matrix_world=Q; c=Vector((x+.1,y,b+3.7))+g; D.piega_braccio=tuple(d9(Vector((.58,-.50,.64)).normalized())); D.presa(v3(*c),d9((0,0,1)),d9((1,0,0)),1.8); allunga9(D); [setattr(o,'hide_render',bool(e>.985)) for o in M.O+D.O]
    return dict(n=40,anim=anim,camp=10,lastra=56,mobili=M.O+D.O,mar=.03,ricalco=False,fuori_no=NO9)
@ripresa
def e08_buco():
    S=Stanza9(_cv27('CAM27U','((40,60,40),(1.2,52.8,3.6),50,9,(1,53,3))')); M=Metro9(); D=mano_metro27(); L=Mano9('left'); X=gx9(90,'X'); xm=1.78; y0=YA9+2.36; yc=46.6
    def anim(f):
        i=f/1.25; ro=6.6*va27(i,7.,12.); S.rosone(ro); e=1-va27(i,13.5,23.)+va27(i,35.,43.); g=Vector((14*e,-22*e,14*e)); T=Matrix.Translation(Vector((xm,0,.55))+g)@X; M.posa(-y0,-yc,0.); M.na.matrix_world=W0@T@W9i
        for o in M.ga+M.ca: o.matrix_world=W0@T@W9i@o.matrix_world
        c=Vector((xm+.1,yc-3.7,.9))+g; D.piega_braccio=tuple(d9(Vector((.70,-.50,.52)).normalized())); D.presa(v3(*c),d9((0,1,0)),d9((1,0,0)),1.8); allunga9(D); [setattr(o,'hide_render',bool(e>.985)) for o in M.O+D.O]
        h=1-va27(i,.6,5.6)+va27(i,13.,19.); k=1-va27(i,5.4,6.6)+va27(i,12.4,13.6); v=Vector((-26*h,-8*h,20*h)); mossa9(L,i,[P9(0,(0,YA9,.95),(0,0,1),ang9(168),3.7,1-.6*k,(-40,34,46),via=.9*k)],piu=tuple(Vector((0,0,ro))+v)); [setattr(o,'hide_render',bool(h>.985)) for o in L.O]
    return dict(n=58,anim=anim,camp=10,lastra=56,mobili=M.O+D.O+L.O+S.Z.oggetti('sifone.rosone'),mar=.03,ricalco=False,fuori_no=NO9)
# ---------- i due rubinetti sotto il lavabo: chiusi finché il buco è aperto, aperti dopo la prova. Il taglio di traverso vuol dire chiuso
def rubinetti27(chiusi=True):
    O=[]
    for x,k in ((-7.5,'arresto_c.comando'),(7.5,'arresto_f.comando')):
        for o in [q for q in bpy.data.objects if q.get('nome')==k and q.type=='MESH']:
            if 'casa27' not in o: o['casa27']=[float(v) for r in o.matrix_world for v in r]
            v=o['casa27']; M=Matrix([list(v[4*j:4*j+4]) for j in range(4)]); T=Matrix.Translation((x,55,0))@gx9(-90 if chiusi else 0,'Z')@Matrix.Translation((-x,-55,0)); o.matrix_world=W0@T@W0.inverted()@M; O.append(o)
    return O
def tubetto27():
    from scipy.interpolate import PchipInterpolator; F=PchipInterpolator((61.8,64,66.5,69.5,73,76.5,79.5,81.6),(0,-3.4,-6.2,-7.6,-8.2,-8.0,-4.2,0)); bpy.context.view_layer.update()
    for o in [q for q in bpy.data.objects if q.type=='MESH' and q.name.split('.')[0]=='flex_c' and q.get('nome')=='flessibile' and not q.get('curvo27')]:
        n=len(o.data.vertices); v=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',v); M=np.array(o.matrix_world); w=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        if np.ptp(w[:,2])/K<12.: continue
        o.data=o.data.copy(); w[:,0]+=F(np.clip(w[:,2]/K,61.8,81.6))*K; o.data.vertices.foreach_set('co',((w-M[:3,3])@np.linalg.inv(M[:3,:3]).T).astype(np.float32).ravel()); o.data.update(); o['curvo27']=1
def con_rubinetti27(fa,aprono=None):
    d=fa(); bpy.context.view_layer.update(); O=rubinetti27(True); an=d['anim']; mo=d['mobili']
    if aprono is None: return d
    def anim(f): an(f); rubinetti27(f/1.25<aprono)
    return dict(d,anim=anim,mobili=(lambda f: list(mo(f))+O) if callable(mo) else list(mo)+O)
_via27,_vuota27,_mette27=e08_via,e08_vuota,e08_mette
@ripresa
def e08_via(): return con_rubinetti27(_via27)
@ripresa
def e08_vuota(): return con_rubinetti27(_vuota27)
@ripresa
def e08_mette(): d=con_rubinetti27(_mette27,64.); tubetto27(); return d
@ripresa
def e08_ottavo(): d=con_rubinetti27(_mette27); tubetto27(); an=d['anim']; return dict(d,n=14,anim=lambda f: an(f+66*1.25))
@ripresa
def e08_gomma(): return e05_gomma()

# >>> MANI ---------- gli aiuti per le mani (gli stessi del riduttore, D12/cambio12_b.py). Una presa Q = (pieghe, dove sta la mano, dove sta il gomito, pieghe da aperta, dove sta da aperta). Tutto in cm: x a destra, y in alto, z verso chi guarda
import json as _js27
if 'Man10' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/dita.py').read(),'dita.py','exec'),globals())
PRE27=__import__('os').environ.get('PRE27','/home/claude/corso/lezioni/E08/prese27.json'); a27=lambda *v: np.array(v,float)
def memo27(nome,fa):
    if not hasattr(memo27,'D'): memo27.D=_js27.load(open(PRE27)) if os.path.exists(PRE27) else {}
    if nome not in memo27.D: g,T=fa(); memo27.D[nome]=[np.round(g,3).tolist(),np.round(T,5).tolist()]; os.environ.get('PRESE_SCRIVI') and (open(PRE27+'.n','w').write(_js27.dumps(memo27.D)),os.replace(PRE27+'.n',PRE27))
    g,T=memo27.D[nome]; return np.array(g),np.array(T)
def scatola27(c,h): c,h=np.array(c,float),np.array(h,float); return lambda P: (lambda q: np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0))(np.abs(P-c)-h)
def presa27(m,nome,ct,D,P,c,sdf,go,ap=1.2,go2=None,T0=None,**q):
    go=np.array(go,float); ct={k:(np.array(a,float),np.array(b,float)/np.linalg.norm(b)) for k,(a,b) in ct.items()}; g,T=memo27(nome,lambda: m.prendi(ct,palmo_a(m,np.array(D,float),np.array(P,float),np.array(c,float)) if T0 is None else T0,sdf,go=go,dice=nome,**{**dict(tt=1.2,fermo=.006,storta=.2),**q}))
    ga,Ta=memo27(nome+'_ap',lambda: m.prendi({k:(a-b*ap,b) for k,(a,b) in ct.items()},T,sdf,go=go,g0=g+APRE10*.7,dice=nome+'_ap',prove=1,tt=1.2,fermo=.05,storta=.6)); return g,T,go if go2 is None else np.array(go2,float),ga,Ta
SP27=np.ones(21); SP27[[0,4,8,12,16,18]]=-1; MS27=np.diag([-1.,1,1,1])
def specchio27(Q,x=0.): g,T,go,ga,Ta=Q; q=lambda M: tra(2*x,0,0)@MS27@M@MS27; return g*SP27,q(T),np.array([2*x-go[0],go[1],go[2]]),ga*SP27,q(Ta)
def va_con27(Q,M,go=None): M=np.array(M,float); return Q[0],M@Q[1],Q[2] if go is None else np.array(go,float),Q[3],M@Q[4]
def misto27(A,B,w): return A[0]*(1-w)+B[0]*w,slerpT(A[1],B[1],w),A[2]*(1-w)+B[2]*w,A[3]*(1-w)+B[3]*w,slerpT(A[4],B[4],w)
def sfila27(m,Q,o,w,v=(0,0,0),L=None,R=5.):
    T=slerpT(Q[1],Q[4],o); d=(np.array(L,float) if L is not None else -(Q[1][:3,:3]@m.H.D))*R*w; v=np.array(v,float); T[:3,3]+=d+v; return Q[0]*(1-o)+Q[3]*o,T,Q[2]+d*.7+v
def entra27(m,Q,i,a,b,v,**k): return sfila27(m,Q,1-va27(i,b-1.2,b),1-va27(i,b-3.,b-.8),np.array(v,float)*(1-va27(i,a,b-1.6)),**k)
def esce27(m,Q,i,a,b,v,**k): return sfila27(m,Q,va27(i,a,a+1.2),va27(i,a+.7,a+3.),np.array(v,float)*va27(i,a+1.8,b)**1.15,**k)
def mano27(m,Q,vede=True):
    if vede: m.posa(*Q[:3])
    [setattr(o,'hide_render',not vede) for o in m.O]
def vivo27(Q,i,s=0.,k=1.): w=np.array([math.sin(i*.23+s+.9*j)*.7+math.sin(i*.11+2*s+1.7*j)*.6 for j in range(21)])*k; w[[0,4,8,12]]*=.3; return (Q[0]+w,Q[1],Q[2]+k*np.array([.45*math.sin(i*.19+s),.40*math.sin(i*.14+1.6*s),.50*math.sin(i*.17+2.3*s)]),*Q[3:])
# ---------- la bacinella: due mani la prendono dal bordo e la fanno scivolare sotto il sifone
def bacinella27(R,L):
    o=.30; bac=unione_(scatola27((o,3.6,24),(12.6,4.0,9.8)),scatola27((14.6+o,7.65,24),(.8,.22,12.0)),lambda P: P[:,1]+.4); u=(-.35,.93,0); Q=presa27(R,'bacinella',dict(t=((14.0+o,7.95,26.0),(.1,-1,0)),i=((14.75+o,7.30,22.6),u),m=((14.75+o,7.30,24.6),u),a=((14.75+o,7.30,26.6),u)),(-.45,-.35,-.82),(-.8,.55,.2),(16.6+o,5.4,29.),bac,(25+o,24,66),storta=.3); Q=va_con27(Q,tra(1.0,.05,0),Q[2]); QL=specchio27(Q)
    def posa(i):
        k=va27(i,.6,17.); d=np.array([0,1.6*math.sin(math.pi*min(1.,max(0.,k*1.2)))*(1-k),58*(1-k)]); M=tra(*d)
        for m,q,s in ((R,Q,1.),(L,QL,-1.)): q=va_con27(q,M,q[2]+d); q=q if i<18.4 else esce27(m,q,i,18.4,27.,(9*s,16,52),L=(.80*s,.55,.2),R=4.5); mano27(m,q,.4<i<26.9)
        return d
    return posa
# <<< MANI
@ripresa
def e08_bacinella():
    Z=bagno_e01(_cv27('CAM27S','((12,65,114),(1.5,25.5,24),38,11,(0,20,24))')); [Z.mostra(k,False) for k in ('sifone.acqua',)]; R_,L_=Man10('right'),Man10('left'); posa=bacinella27(R_,L_); O=[o for o in Z.oggetti('bacinella') if not o.hide_render]
    def anim(f): d=posa(f/1.25); Z.metti('bacinella',Matrix.Translation(tuple(d))@Z.MW['bacinella'])
    return dict(n=38,anim=anim,camp=10,lastra=44,mobili=Z.oggetti('bacinella')[:1]+O+R_.O+L_.O,mar=.03,fuori_no=('mano','bacinella'))
