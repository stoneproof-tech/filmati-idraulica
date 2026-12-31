


PRESE10='/home/claude/corso/lezioni/E11/prese11.json'
_prese.D={}
for _q in ('/home/claude/corso/lezioni/E10/prese10.json',PRESE10):
    try: _prese.D.update(_js.load(open(_q)))
    except Exception: pass
nome19=lambda n: [o for o in bpy.context.scene.objects if o.get('nome')==n]
def via19(*N): [setattr(o,'hide_render',True) for n in N for o in nome19(n)]
def pp19(): return mat('pil_nuova19',c=(.80,.815,.81),r=.30,coat=.18)[0]
# ---------- la buca aperta, con la piletta vecchia o quella nuova ----------
SEG19=(15.0,22.5)
def righe19(O,k1=1.,k2=1.):
    F=Fondo11(O); m=mat('grafite19',c=(.030,.031,.036),r=.5)[0]; L=[]
    for s in (1,-1): z=np.arange(SEG19[0],SEG19[1]+6.,.3)*s; x=np.full_like(z,XP+1.42)+.05*rumf(z,z*0,2.,401); y=F.alto(x,z); q=int(np.argmax(y>-3.74)); z,x,y=[v[q:q+26] for v in (z,x,y+.05)]; L.append(Linea([tuple(p) for p in np.c_[x,y,z]],.0125,m,'riga11',.3))
    L[0].metti(k1); L[1].metti(k2); return L
def fondo19(O):
    o,X,Z,H,b=O['_M']; d=np.hypot(X-np.clip(X,XP-4.6,XP),Z); H=np.where(d<6.3,np.minimum(H,YB-.20+.03*rumf(X,Z,1.4,471)),H); quota10(o,X,Z,H); O['_M']=(o,X,Z,H,b); return O
class Letto19:
    def __init__(s,O,c=(-7.2,0.),R=9.4):
        o,X,Z,H,b=O['_M']; xs,zs=np.arange(-19.5,6.01,.3),np.arange(-12.,12.01,.3); s.X,s.Z=X_,Z_=np.meshgrid(xs,zs); F=Fondo11(O); s.G=F.alto(X_,Z_); s.r=np.hypot((X_-c[0])*.86,Z_)+1.1*rumf(X_,Z_,3.4,411)+.35*rumf(X_,Z_,1.1,412); s.R=R; s.A=-11.72+.16*rumf(X_,Z_,2.6,413)+.09*rumf(X_,Z_,.8,414)
        ny,nx=X_.shape; I=np.arange(ny*nx).reshape(ny,nx); m,n=mat('malta_f19',c=(.235,.228,.21),r=.40,coat=.28); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':11.,'Detail':7.}); bu=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.6,'Distance':.04}); n.su('Normal',bu.outputs[0]); s.m=m; s.o=oggetto('malta19',np.zeros((nx*ny,3)).tolist(),np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),m); s.o['nome']='malta10'; s.metti(1.,corpo=(XP-4.6,XP,YB-.06))
    def metti(s,k,onda=None,corpo=None):
        k=max(0.,k); e=np.clip((s.R*min(1.,k)-s.r)/1.5,0,1); e=e*e*(3-2*e); H=s.G-.25+(np.maximum(s.A,s.G+.12)-s.G+.25)*e
        if onda is not None: d=np.hypot(s.X-onda[0],s.Z-onda[1]); H=H+e*(.55*np.exp(-((d-3.4)/1.0)**2)-.18*np.exp(-(d/2.4)**2))
        if corpo is not None: d=np.hypot(s.X-np.clip(s.X,corpo[0],corpo[1]),s.Z); qui=np.hypot(s.X-corpo[1],s.Z)<5.95; H=np.where(d<5.95,np.where(qui,np.minimum(H,corpo[2]),np.minimum(H,np.maximum(s.G+.14,corpo[2]+.30+.5*(s.A-s.A.mean())))),H+.42*np.exp(-((d-6.9)/.8)**2)*(H>corpo[2]-.02)*min(1.,max(0.,(s.A.mean()-corpo[2])*2)))
        s.o.data.vertices.foreach_set('co',(np.stack([s.X,-s.Z,H],-1)*K).reshape(-1,3).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=k<=0
def nuova19(O):
    m=pp19(); L=[O['corpo'],*O['corpo'].children]
    if 'dado' in O: L+=[O['dado'],*O['dado'].children]
    for o in L:
        for w in o.material_slots: w.material=m
class Buca19:
    def __init__(s,cam=None,nuova=False,letto=False,righe=True,pil=True):
        s.O=O=aperto10(cam or C10G); corta19(O); allunga_buca10(O); fondo19(O); bpy.context.view_layer.update(); O['gomma_giu'].hide_render=True; s.F=Fondo11(O); s.righe=righe19(O) if righe else []; s.letto=Letto19(O) if letto else None; s.co=O['corpo']; s.Mc=s.co.matrix_world.copy(); s.da=O['dado']; s.Md=s.da.matrix_world.copy(); s.go=O['gomma_tubo']; s.Mg=s.go.matrix_world.copy()
        if nuova: nuova19(O)
        s.PIL=[s.co,*s.co.children]; s.DADO=[s.da,*s.da.children]
        if not pil: [setattr(q,'hide_render',True) for q in s.PIL]
    def pil(s,M): s.co.matrix_world=nel(M)@s.Mc
    def dado(s,x,a=0.): s.da.matrix_world=Matrix.Translation(v3(x,-.01574*max(0,x-1.11),0))@s.Md@Matrix.Rotation(math.radians(a),4,'Z')
    def gomma(s,x): s.go.matrix_world=Matrix.Translation(v3(x,-.01574*x,0))@s.Mg
# ---------- il giunto: la vecchia si apre, la nuova si chiude (le mani sono quelle di mani10.py) ----------
def giunto19(nuova):
    d=giunto_m10(nuova); via19('guarnizione10'); O=dict(_M=nome19('massetto')[0]); X0=np.arange(-52,66,.42)
    o=nome19('massetto')[0]; V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3)/K; nx=len(X0); ny=len(V)//nx; O['_M']=(o,V[:,0].reshape(ny,nx),-V[:,1].reshape(ny,nx),V[:,2].reshape(ny,nx),None); fondo19(O); righe19(O)
    LT=Letto19(O) if nuova else None; co=next(q for q in nome19('piletta') if q.parent is None); bpy.context.view_layer.update(); xc0=co.matrix_world.translation.x/K
    if nuova: m=pp19(); [setattr(w,'material',m) for q in nome19('piletta')+nome19('giunto10') for w in q.material_slots]
    an=d['anim']
    def anim(f):
        an(f); via19('guarnizione10')
        if LT: LT.metti(1.,corpo=(XP-4.6,min(XP,max(XP-4.6,XP+(co.matrix_basis.translation.x/K-xc0 if co.parent is None else 0.))),YB-.06))
    d['anim']=anim
    if LT: d['mobili']=list(d['mobili'])+[LT.o]
    return d
@ripresa
def e11_giunto(): return giunto19(False)
@ripresa
def e11_giunto2(): return giunto19(True)
# ---------- lo straccio si toglie: finito di battere ----------
@ripresa
def e11_straccio():
    B=Buca19(righe=False); s=straccio10(); bpy.context.view_layer.update(); S0=s.matrix_world.copy(); s.parent=None; s.matrix_world=S0; R_=Man10('right'); c=np.array([XP+.6,-1.7,.6]); go=np.array([34.,34.,30.]); g0=G_MOLLE.copy(); g0[8:16]=[0,44,58,32,0,50,64,36]
    g,T=R_.prendi({'t':(c+np.array([.6,-.55,1.0]),(-.35,0,-1)),'i':(c+np.array([.35,-.5,-1.1]),(-.2,0,1)),'m':(c+np.array([-1.0,-.55,-1.0]),(.2,0,1))},palmo_a(R_,(-.52,-.80,-.10),(-.25,-.10,-1),c+np.array([4.6,6.6,.9])),None,go=go,g0=g0,dice='straccio',prove=4)
    def anim(f):
        i=DI(f); e=1-cresce(i,.8,7.); su=cresce(i,10.,24.); v=np.array([18*su*su,30*su,16*su*su]); w=np.array([16*e,15*e,14*e]); ap=1-cresce(i,6.6,9.6); s.matrix_world=nel(tra(*v)@rot((0,0,1),-10*su,tuple(c)))@S0; s.hide_render=su>.97; R_.posa(g+APRE10*.9*ap,tra(*(v+w))@T,go+v+w); R_.mo.hide_render=su>.97
    return dict(n=34,anim=anim,camp=8,lastra=64,mobili=[s]+R_.O,mar=.03,ricalco=False,fuori_no=('mano','straccio'))
# ---------- la piletta vecchia esce, e con lei il dado vecchio ----------
@ripresa
def e11_esce():
    B=Buca19(); B.go.hide_render=True; L,R_=Man10('left'),Man10('right'); gL,TL=tiene10(L); GL=np.array([-27.,40.,32.]); P=prese_giunto10(R_); gd,Td=P['dado']; XD_=.30*3.7+5.5
    def anim(f):
        i=DI(f); u=cresce(i,3.,22.); k=cresce(i,3.,11.); M=tra(-4.6-12*u*u,3.5*k+22*u*u+3*u,15*u*u)@rot((0,0,1),16*u,(XP,-6,0)); B.pil(M); [setattr(q,'hide_render',u>.98) for q in B.PIL]; L.posa(gL,M@TL,GL+M[:3,3]*np.array([1,.8,1])); L.mo.hide_render=u>.98
        e=1-cresce(i,23.,30.5); s=cresce(i,32.,46.); x=XD_-13.5*min(1.,s*1.5)-6*s*s; al=max(0.,s*1.5-1.)*2; w=np.array([20*e+0*s,13*e+10*al,24*e+14*al]); ap=1-cresce(i,29.6,31.6); y=-.01574*max(0,x-1.11); B.da.matrix_world=Matrix.Translation(v3(x,y+10*al,14*al))@B.Md@Matrix.Rotation(math.radians(1332-70*s),4,'Z'); [setattr(q,'hide_render',al>.98*1.) for q in B.DADO]
        T=tra(x,y,0)@rot((1,0,0),-4,(0,YT,0))@Td; T[:3,3]+=w; R_.posa(gd+APRE10*.9*ap,T,GO10+np.array([x*.4,0,0])+w); R_.mo.hide_render=i<23.2 or al>.98
    return dict(n=60,anim=anim,camp=8,lastra=64,mobili=B.PIL+B.DADO+L.O+R_.O,mar=.03,ricalco=False,fuori_no=('mano','piletta','giunto10'))
# ---------- si pulisce il posto: la spazzola sul tubo, poi sul fondo ----------
def crosta19(P,r0,r1,m,seme,nome='sporco10'):
    rg=np.random.default_rng(seme); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1.); U=np.array([v.co[:] for v in bm.verts]); F=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); L=[]
    for p in P: W=U*(1+.17*rg.normal(0,1,len(U)))[:,None]*np.array([1.,rg.uniform(.7,1),rg.uniform(.45,.7)])*rg.uniform(r0,r1)*K; o=oggetto(nome,W.tolist(),F,m,False); o['nome']=nome; o.matrix_world=Matrix.Translation(v3(*p))@Euler(tuple(rg.uniform(0,6,3)),'XYZ').to_matrix().to_4x4(); L.append((o,np.array(p,float)))
    return L
def spazzola19(): D=mats_fila(); e=vuoto_cm('spazzola'); return e,spazzola_cm(D,e)
def presa_spazzola19(R_,go,D=(-.10,-.52,-.85),dice='spazzola'):
    bx=lambda Q: np.max(np.abs(Q-np.array([0,2.5,0]))-np.array([9.2,2.5,2.05]),1); g0=G_MOLLE.copy(); g0[[1,5,9,13]]=[44,48,50,52]; return R_.prendi({'i':((-1.2,3.9,-2.07),(0,0,1)),'m':((.9,3.7,-2.07),(0,0,1)),'a':((3.0,3.9,-2.07),(0,0,1)),'t':((.2,3.8,2.07),(0,0,-1))},palmo_a(R_,np.array(D),np.array([0,-.86,.5]),np.array([.9,8.3,1.4])),bx,go=go,g0=g0,dice=dice,tt=1.2)
@ripresa
def e11_pulisce():
    B=Buca19(pil=False); [setattr(q,'hide_render',True) for q in B.DADO+[B.go]]; R_=Man10('right'); e,OS=spazzola19(); GO=np.array([22.,20.,46.]); g,T=presa_spazzola19(R_,GO); ce=B.O['_M'][0].material_slots[0].material; rg=np.random.default_rng(9); yc=lambda x: YT-.03-(x-3.)*.01574
    P=[]
    for _ in range(54): x=rg.uniform(3.5,13.5); a=math.radians(rg.uniform(-10,185)); P.append((x,yc(x)+2.03*math.sin(a),2.03*math.cos(a)))
    C=crosta19(P,.10,.34,ce,3); S_=[]
    for _ in range(17): x,z=rg.uniform(-15.,1.5),rg.uniform(-7.,7.); r=rg.uniform(.35,.95); S_.append((x,float(B.F.alto(np.array([x]),np.array([z]))[0])+.35*r,z))
    S_=[c for p in S_ for c in crosta19([p],.4,.95,ce,int(abs(p[0]*100))+1,'calcinacci')]; ft=[8.+17.*(abs(p[2])*.12+.75*((p[0]-3.5)/10)*.5+rg.uniform(0,.5)) for _,p in C]
    def anim(f):
        i=DI(f); en=1-cresce(i,.8,7.); w=cresce(i,46.,53.); q=min(1.,max(0.,(i-7)/18.)); am=2.6*math.sin(2*math.pi*5*q)*min(1.,min(q,1-q)*8); gi=cresce(i,25.,30.); sp=cresce(i,30.5,45.); an=26*math.sin(math.pi*1.5*q)*(1-gi)
        A=tra(9.2+am,yc(9.2)+2.0,0)@rot((1,0,0),an,(0,-2.0,0)); B_=tra(2.5-14.5*sp,-12.25+.25*math.sin(9*sp),.3)@rot((0,1,0),90); M=slerpT(A,B_,gi); M[:3,3]+=np.array([0,7.5*math.sin(math.pi*gi),2*math.sin(math.pi*gi)])+np.array([16,13,34])*en+np.array([6,24,40])*w; e.matrix_basis=W0@Matrix(M); of=np.array([12.8,24.6,46.])*(1-gi)+np.array([46.,24.6,-12.8])*gi+np.array([0,6*math.sin(math.pi*gi),0]); R_.posa(g,M@T,M[:3,3]+of); fu=en>.99 or w>.985; [setattr(x,'hide_render',fu) for x in OS+R_.O]
        for (o,p),t0 in zip(C,ft): t=(i-t0)/10.; o.hide_render=bool(t>.45); o.location=v3(*(p+np.array([0,-120*t*t if t>0 else 0,(1 if p[2]>0 else -1)*(5*t if t>0 else 0)])))
        for (o,p) in S_: x=min(p[0],2.5-14.5*sp-2.6-.8*(p[2]*7%1.)) if i>30 else p[0]; x=max(x,-12.6-3.4*((p[0]*7.3+p[2]*3.1)%1.)); z=p[2]*(1-.16*min(1.,max(0.,(p[0]-x)/9.)))+.9*math.sin(p[0]*5.)*min(1.,max(0.,(p[0]-x)/5.)); y=float(B.F.alto(np.array([x]),np.array([z]))[0])+.3; o.location=v3(x,y,z); o.rotation_euler[1]=(x-p[0])*.9
    return dict(n=68,anim=anim,camp=8,lastra=64,mobili=OS+R_.O+[o for o,_ in C]+[o for o,_ in S_],mar=.03,ricalco=False,fuori_no=('mano','spazzola','sporco10','calcinacci'))
@ripresa
def e11_filetto():
    B=Buca19(); L,R_=Man10('left'),Man10('right'); gL,TL=tiene10(L); L.posa(gL,TL,np.array([-27.,40.,32.])); e,OS=spazzola19(); GO=np.array([30.,28.,46.]); g,T=presa_spazzola19(R_,GO,D=(-.30,-.52,-.80),dice='spazzola sul filetto'); ce=B.O['_M'][0].material_slots[0].material; rg=np.random.default_rng(12); P=[]
    for _ in range(70): x=XP+rg.uniform(6.0,11.6); a=math.radians(rg.uniform(-20,190)); r=2.62 if x<XP+8.6 else 3.18; P.append((x,YT+r*math.sin(a),r*math.cos(a)))
    C=crosta19(P,.10,.32,ce,13); ft=[8.+16.*(.30*(abs(p[2])/3.2)+.7*rg.uniform(0,1)) for _,p in C]
    def anim(f):
        i=DI(f); en=1-cresce(i,.8,7.); w=cresce(i,25.,32.); q=min(1.,max(0.,(i-7)/18.)); am=3.4*math.sin(2*math.pi*5*q)*min(1.,min(q,1-q)*8); an=20*math.sin(math.pi*1.5*q); M=tra(XP+9.0,YT+3.05,am)@rot((1,0,0),an,(0,-3.0,0))@rot((0,1,0),62); M[:3,3]+=np.array([18,14,32])*(en+w); e.matrix_basis=W0@Matrix(M); R_.posa(g,M@T,GO+M[:3,3]-np.array([XP+9,YT+3,0])); fu=en>.99 or w>.985; [setattr(x,'hide_render',fu) for x in OS+R_.O]
        for (o,p),t0 in zip(C,ft): t=(i-t0)/10.; o.hide_render=bool(t>.45); o.location=v3(*(p+np.array([0,-120*t*t if t>0 else 0,(1 if p[2]>0 else -1)*(5*t if t>0 else 0)])))
    return dict(n=43,anim=anim,camp=8,lastra=64,mobili=OS+R_.O+[o for o,_ in C],mar=.03,ricalco=False,fuori_no=('mano','spazzola','sporco10'))
# ---------- la piletta nuova entra: prima il dado sul tubo, poi giù sul letto di malta ----------
@ripresa
def e11_entra():
    B=Buca19(nuova=True,letto=True); B.go.hide_render=True; L,R_=Man10('left'),Man10('right'); gL,TL=tiene10(L); GL=np.array([-27.,40.,32.]); P=prese_giunto10(R_); gd,Td=P['dado']; XD_=.30*3.7+5.5
    def anim(f):
        i=DI(f); en=1-cresce(i,.6,7.); s=cresce(i,7.,16.5); v=cresce(i,17.4,22.5); x=-6.9+(XD_+6.9)*s; y=-.01574*max(0,x-1.11); w=np.array([4*en,15*en,26*en]); B.da.matrix_world=Matrix.Translation(v3(x+w[0],y+w[1],w[2]))@B.Md@Matrix.Rotation(math.radians(1290+42*s),4,'Z'); [setattr(q,'hide_render',en>.985) for q in B.DADO]
        vv=np.array([18*v,14*v,26*v]); ap=cresce(i,16.6,18.); T=tra(x,y,0)@rot((1,0,0),-4,(0,YT,0))@Td; T[:3,3]+=w+vv; R_.posa(gd+APRE10*.9*ap,T,GO10+np.array([x*.4,0,0])+w+vv); R_.mo.hide_render=en>.985 or v>.985
        u=1-cresce(i,22.,40.5); k=1-cresce(i,33.,40.5); pr=.32*(1-cresce(i,41.,43.)*.55-cresce(i,44.4,46.4)*.45); M=tra(-4.6-11*u*u,pr+3.5*k*(u>0)+21*u*u+3*u,15*u*u)@rot((0,0,1),16*u,(XP,-6,0)); B.pil(M); [setattr(q,'hide_render',u>.985) for q in B.PIL]; L.posa(gL,M@TL,GL+M[:3,3]*np.array([1,.8,1])); L.mo.hide_render=u>.985; B.letto.metti(1.,corpo=(XP-4.6,XP-4.6,YB-.06+pr) if i>39.5 else None)
    return dict(n=64,anim=anim,camp=8,lastra=64,mobili=B.PIL+B.DADO+L.O+R_.O+[B.letto.o],mar=.03,ricalco=False,fuori_no=('mano','piletta','giunto10'))
# ---------- la gomma a cono, da vicino: da una parte è stretta, dall'altra è larga ----------
C19G=eval(_ev('CAM19G','((8.2,10.3,28.2),(5.35,4.75,8.2),52,16,(5.35,4,8.4))'))
@ripresa
def e11_gomma():
    B=Buca19(cam=C19G,nuova=True,letto=True); B.pil(tra(-4.6,0,0)); B.dado(6.61,1332); R_=Man10('right'); gg,Tg=prese_giunto10(R_)['gomma']; c0=np.array([XP+9.76,YT,0]); cg=np.array([1.0-3.7+3.4,10.9,8.2])
    def anim(f):
        i=DI(f); u=cresce(i,5.,20.); H_=tra(*(c0+cg))@rot((1,0,0),-30+22*u)@rot((0,1,0),58-60*u)@tra(*-c0); B.go.matrix_world=nel(H_)@B.Mg; R_.posa(gg,H_@tra(c0[0],0,0)@Tg,np.array([36.,27.,30.])+np.array([4*u,-4*u,10*u]))
    return dict(n=39,anim=anim,camp=10,lastra=72,mobili=[B.go]+R_.O,mar=.03,ricalco=False,fuori_no=('mano','gomma10'))
# ---------- l'altezza: la livella appoggiata sul cemento, sopra il centro della piletta ----------
C19A=eval(_ev('CAM19A','((27,43,60),(-2.5,-5,-.5),44,13,(-4,-4,2))'))
def livella19():
    A_,c=attrezzo('livella'); return A_.oggetti('a.livella'),c
def presa_livella19(L,x0=-13.,go=(-52.,34.,-16.)):
    bx=lambda Q: np.max(np.abs(Q-np.array([0,2.5,0]))-np.array([20.3,2.6,1.25]),1); g0=G_MOLLE.copy(); g0[[1,5,9,13]]=[48,52,54,56]; ML=rot((0,1,0),-90); I=np.linalg.inv(ML); return L.prendi({'i':((x0+1.9,3.4,-1.27),(0,0,1)),'m':((x0,3.0,-1.27),(0,0,1)),'a':((x0-1.9,3.3,-1.27),(0,0,1)),'t':((x0+.9,3.2,1.27),(0,0,-1))},palmo_a(L,np.array([.10,-.42,-.89]),np.array([0,-.90,.43]),np.array([x0,7.7,1.0])),bx,go=(I@np.r_[np.array(go,float)-np.array([XP,-3.4,0]),1])[:3],g0=g0,dice='livella ferma',tt=1.2)
@ripresa
def e11_altezza():
    B=Buca19(cam=C19A); L=Man10('left',60.); R_=Mano('right',k=K); OL,lv=livella19(); GO=np.array([-46.,38.,2.]); g,T=presa_livella19(L,-8.5,tuple(GO)); ML0=tra(XP,-3.40,0)@rot((0,1,0),-90); A_,ma=attrezzo('matita'); OM=A_.oggetti('a.matita'); L1,L2=B.righe
    def anim(f):
        i=DI(f); e=1-cresce(i,.8,9.); v=cresce(i,43.6,52.); w=np.array([-26.,16.,-5.])*e+np.array([-30.,20.,-4.])*v; ML=tra(*w)@ML0; lv.matrix_basis=W0@Matrix(ML); L.posa(g,ML@T,GO+w); fu=e>.985 or v>.985; [setattr(q,'hide_render',fu) for q in OL]; L.mo.hide_render=fu
        k1,k2=min(1.,max(0.,(i-17)/6.)),min(1.,max(0.,(i-29)/6.)); L1.metti(k1); L2.metti(k2); a=Vector(L1.dove(k1)); b=Vector(L2.dove(k2)); u=cresce(i,23.,29.); p=a.lerp(b,u)+Vector((12.*math.sin(math.pi*u),9.*math.sin(math.pi*u),0)); d=Vector((.76,.62,-.16)).lerp(Vector((.72,.66,-.20)),u).normalized(); q=1-cresce(i,10.8,17.)+cresce(i,35.,41.5); go=Vector((54.,30.,18.+.4*p.z)).lerp(Vector((52.,32.,-2.+.4*p.z)),u); p=p+Vector((34*q,12*q,20*q)); ma.matrix_basis=W0@asse10(tuple(p),d,1.45); R_.piega_braccio=tuple(dB((go+Vector((34*q,12*q,20*q))-p).normalized())); scrive10(R_,p,d,(.15,-1,.25)); [setattr(o,'hide_render',q>.985) for o in OM+R_.O]
    return dict(n=68,anim=anim,camp=8,lastra=64,mobili=OL+L.O+OM+R_.O+[L1.o,L2.o],mar=.03,ricalco=False,fuori_no=('mano','livella','matita','riga11'))
@ripresa
def e11_altezza2():
    B=Buca19(cam=C19A,nuova=True,letto=True); B.dado(6.61,1332); B.gomma(1.0); L,R_=Man10('left',60.),Man10('right',60.); OL,lv=livella19(); g,T=presa_livella19(L); GO=np.array([-52.,34.,-16.]);

    GR=np.array([38.,36.,16.]); gr=np.array([11.4,10.8,0,0, 13.7,-12.,40.8,0, 16.,-4.1,.3,.1, 15.,24.,30.,14., 18.,14.,0,14.,12.]); Tr=np.array([[-.1259,.9007,.4158,10.6056],[.8681,.3029,-.3933,-1.5034],[-.4801,.3114,-.82,5.3154],[0,0,0,1.]])
    def anim(f):
        i=DI(f); e=1-cresce(i,.8,9.); al=.42*(1-.4*cresce(i,18.6,20.4)-.35*cresce(i,23.,24.8)-.25*cresce(i,27.4,29.2)); M=tra(0,al,0)@rot((0,0,1),1.6*al,(XP,-3.6,0)); B.pil(M); bat=sum(math.sin(math.pi*min(1.,max(0.,(i-t)/4.4))) for t in (16.6,21.,25.4)); bat=.9*(1-min(1.,bat))*(16.6<i<30)
        w=np.array([-26.,16.,-5.])*e; ML=tra(*(w+np.array([0,max(0.,al-.17)*1.0,0])))@tra(XP,-3.40,0)@rot((0,0,1),1.2*al)@rot((0,1,0),-90); lv.matrix_basis=W0@Matrix(ML); L.posa(g,ML@T,GO+w); fu=e>.985; [setattr(o,'hide_render',fu) for o in OL]; L.mo.hide_render=fu
        z=1-cresce(i,11.5,17.6)+cresce(i,31.,37.5); wr=np.array([26*z,14*z+bat+al,26*z]); R_.posa(gr+APRE10*.5*min(1.,z*3),tra(*wr)@Tr,GR+wr); R_.mo.hide_render=z>.985
    return dict(n=54,anim=anim,camp=8,lastra=64,mobili=B.PIL+OL+L.O+R_.O,mar=.03,ricalco=False,fuori_no=('mano','livella','piletta'))
# ---------- il piatto provato a secco: il suo buco cade sopra la piletta? ----------
C19P=eval(_ev('CAM19P','((-4.4,60,6.5),(-4.9,-1.5,-.3),52,14,(-5,-2,0))'))
@ripresa
def e11_provapiatto():
    B=Buca19(cam=C19P,nuova=True,letto=True,righe=False); D=B.O['_D']; P=piatto_intero10(D['pi']); bpy.context.view_layer.update(); P0=P.matrix_world.copy()
    for q in LEG19: o,o0=legnetto19(); o.matrix_world=nel(tra(*q))@o0
    def anim(f): P.matrix_world=nel(tra(0,3.95,0) if DI(f)<10 else tra(2.9,3.95,1.3))@P0
    return dict(n=26,anim=anim,camp=20,lastra=88,mobili=[P],mar=.03,ricalco=False)
# ---------- la prova con la carta: la stessa di nuove18.py, ma con la piletta nuova, senza la gomma grossa, e vuota finché non si versa l'acqua ----------
C19K=eval(_ev('CAM19K','((17.5,37,49.5),(3.6,-3.0,0),40,12,(3.5,-6,0))'))
class Tubo19:
    def __init__(s,y=4.4,x=None,z=0.,go=(-40.,30.,14.),via=(-20.,22.,-10.)):
        x=XP if x is None else x; d=a_parte18('doccia19','comuni/parete.py','comuni/borsa.py'); P=[(x-22,y+44,z-24),(x-12.5,y+27,z-13),(x-5.0,y+14.5,z-4.2),(x-.7,y+6.2,z-.6),(x,y,z)]; s.T=d['tubetto_flex'](P,'tubo_doccia'); [o.__setitem__('nome','tubo_doccia') for o in s.T]; bpy.context.view_layer.update(); s.M=[o.matrix_world.copy() for o in s.T]; s.L=Man10('left',60.); s.go=np.array(go,float)+np.array([x-XP,y-4.4,z]); s.g,s.H=presa_dritta19(s.L,(x-.35,y+4.2,z-.3),.80,[(np.eye(4),s.go)],dice='tubo della doccia'); s.v=np.array(via,float); s.O=s.T+s.L.O; s.y=y-1.25
    def posa(s,w): q=s.v*w; [(setattr(o,'matrix_world',nel(tra(*q))@M),setattr(o,'hide_render',w>.985)) for o,M in zip(s.T,s.M)]; s.L.posa(s.g,tra(*q)@s.H,s.go+q); s.L.mo.hide_render=w>.985
def carta_cucina19(o,x0=1.3,x1=14.3,z0=-5.6,z1=7.6,nx=72,nz=72):
    X,Z=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(z0,z1,nz)); me=o.data; uv=me.uv_layers.new(name='UVMap'); ix=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',ix); uv.data.foreach_set('uv',np.c_[X.ravel()[ix],Z.ravel()[ix]].astype(np.float32).ravel())
    m,n=mat('carta19',c=(.96,.96,.95),r=.95); u=n('ShaderNodeUVMap').outputs[0]; mp=lambda s_: n('ShaderNodeMapping',{'Vector':u,'Rotation':(0,0,math.radians(45)),'Scale':(1/s_,1/s_,1.)}).outputs[0]; v=n('ShaderNodeTexVoronoi',{'Vector':mp(1.75),'Scale':1.,'Randomness':0.}); k=n('ShaderNodeMapRange',{'Value':v.outputs['Distance'],'From Min':.135,'From Max':.115}).outputs[0]
    a=n('ShaderNodeMix',{0:k},data_type='RGBA'); a.inputs[6].default_value=(.96,.96,.95,1); n.t.links.new(n('ShaderNodeCombineXYZ',{0:.10,1:.30,2:.68}).outputs[0],a.inputs[7]); n.su('Base Color',a.outputs[2]); w=n('ShaderNodeTexVoronoi',{'Vector':mp(.44),'Scale':1.,'Randomness':0.}); b=n('ShaderNodeBump',{'Height':w.outputs['Distance'],'Strength':.55,'Distance':.012}); n.su('Normal',b.outputs[0]); me.materials.clear(); me.materials.append(m)
@ripresa
def e11_carta():
    G=globals(); v,cg=G['getto11'],G['CG11']; G['CG11']=C19K; G['getto11']=lambda D_,i0,i1,**k: v(D_,i0,i1,alto=3.15,basso=-8.,r=.50)
    try: d=carta18()
    finally: G['getto11'],G['CG11']=v,cg
    TD=Tubo19(4.4); carta_cucina19(nome19('carta')[0])
    via19('guarnizione10'); m=pp19(); [setattr(w,'material',m) for q in nome19('piletta')+nome19('giunto10') for w in q.material_slots]; o=nome19('massetto')[0]; V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3)/K; nx=len(np.arange(-52,66,.42)); ny=len(V)//nx; O=dict(_M=(o,V[:,0].reshape(ny,nx),-V[:,1].reshape(ny,nx),V[:,2].reshape(ny,nx),None)); fondo19(O); righe19(O); Letto19(O,R=8.6)
    w=nome19('acqua')[0]; w0=w.matrix_world.copy(); an=d['anim']
    def anim(f):
        i=DI(f); an(f); k=min(1.,max(0.,(i-26.)/14.)); w.hide_render=k<=0; w.matrix_world=Matrix.Translation(v3(0,-3.2*(1-k),0))@w0; via19('guarnizione10'); TD.posa(1-cresce(i,16.6,22.)+cresce(i,50.8,57.))
    d['anim']=anim; d['mobili']=d['mobili']+[w]+TD.O; return d
# ---------- il disegno in sezione: dove finisce il piatto, quanto cemento c'è, dove comincia il tubo ----------
C19S=eval(_ev('CAM19S','((17,13,78),(14,-4.2,-2),50,18,(14,-4,0))'))
def righello19(y,x0,x1,m,z=.25,t=.07):
    x=x0; L=[]
    while x<x1: L.append(bl('quota19',x,min(x1,x+1.5),y-t,y+t,z,z+.05,m,0)); x+=2.4
    return L
@ripresa
def e11_sezione():
    casa10(C19S,doccia=False,sotto=False,vuoto=False); murata18(); m,n=mat('quota19',c=(.75,.05,.02),r=.6); n.su('Emission Color',(.9,.06,.02,1)); n.su('Emission Strength',.5); righello19(0.,-7.,52.,m); return dict(n=1,anim=lambda f:None,camp=26,lastra=120)
# ---------- quanto cemento c'è sopra il tubo: il metro nella piletta, con il piatto già tolto ----------
C19M=eval(_ev('CAM19M','((22,30,66),(1.2,-.6,-3),66,14,(-2,-4,0))'))
@ripresa
def e11_misura():
    S=casa10(C19M,doccia=False,sotto=False,vuoto=False); murata18(); P=S.P; [setattr(q,'hide_render',True) for k in ('griglia','bicchiere','ghiera','gomma_su') if k in P for q in (P[k],*P[k].children_recursive)]; via19('piatto','silicone','guarnizione_su','guarnizione10','ghiera10'); b=torn_s('buco10',[(2.03,0),(2.20,0),(2.20,.10),(2.03,.10)],mat('orlo11',c=(.60,.62,.64),r=.35)[0],da=0.,a=math.pi); b.matrix_world=Matrix.Translation(v3(XP+5.22,YT,0))@Matrix.Rotation(math.radians(90),4,'Y')
    OM,c=metro11(19.); L=Man10('left'); xm,yt_,zm=XP+3.2,-4.54,-1.0; sc=lambda Q: np.max(np.abs(Q-np.array([xm,yt_+10.,zm-3.2]))-np.array([1.62,3.42,3.32]),1); sdf=lambda Q: np.where((np.abs(Q[:,0]-xm)<1.62),sc(Q),np.linalg.norm(np.maximum(0,np.abs(Q-np.array([xm,yt_+10.,zm-3.2]))-np.array([1.62,3.42,3.32])),axis=1)+np.minimum(0,sc(Q))); go=np.array([-36.,45.,46.]); ce=np.array([xm,yt_+10.6,zm-3.4]); DD=np.array([.06,-.60,-.80])
    g,T=L.prendi({'t':(ce+np.array([1.66,1.2,.8]),(-1,0,0)),'i':(ce+np.array([-1.66,1.4,-.9]),(1,0,0)),'m':(ce+np.array([-1.66,-.4,-.7]),(1,0,0)),'a':(ce+np.array([-1.66,-2.1,-.3]),(1,0,0))},palmo_a(L,DD,np.array([1.,0,0]),ce-DD/np.linalg.norm(DD)*7.4+np.array([-.9,0,0])),sdf,go=go,dice='metro')
    def anim(f): i=DI(f); e=1-cresce(i,1.,14.); v=cresce(i,26.,33.); of=np.array([-9.5*e-30*v,10.*e+26*v,7.*e+20*v]); c.matrix_basis=W0@Matrix.Translation((xm+of[0],yt_+of[1],zm+of[2]))@Matrix.Rotation(math.radians(-90),4,'X'); L.posa(g,tra(*of)@T,go+of); [setattr(q,'hide_render',v>.99) for q in OM+L.O]
    return dict(n=43,anim=anim,camp=8,lastra=88,mobili=OM+L.O,mar=.02,ricalco=False,fuori_no=('mano','metro'))
# ---------- dove passano i tubi: la freccia dello scarico, la riga del tubo trovato, e la striscia che non si tocca ----------
XL19,XS19=XR10,(58.3,77.7)
def pen19(): return mat('pennar19',c=(.012,.012,.017),r=.35)[0]
FRE19=[[(59.6,-4.),(66.3,-4.)],[(64.1,-6.2),(66.3,-4.),(64.1,-1.8)]]
LET19=[[(70.0,12.6),(75.6,12.6)],[(72.8,12.6),(72.8,20.4)],[(77.0-.0,12.6),(77.0,17.8),(78.2,20.0),(80.2,20.4),(81.6,18.6),(81.8,12.6)]]
def lettere19(x0=69.0,z0=9.,h=3.0,p=2.02):
    q=lambda k,L: [(x0+p*k+x*h*.62,z0+z*h) for x,z in L]
    return [q(0,[(0,0),(1,0)]),q(0,[(.5,0),(.5,1)]),q(1,[(0,0),(0,.70),(.18,.95),(.5,1.02),(.82,.95),(1,.70),(1,0)]),q(2,[(0,1),(0,0),(.62,.03),(.80,.22),(.62,.45),(0,.47),(.72,.50),(.96,.74),(.76,.98),(0,1)]),q(3,[(.5,0),(.12,.18),(0,.5),(.12,.82),(.5,1.),(.88,.82),(1,.5),(.88,.18),(.5,0)])]
class Segni19:
    def __init__(s,z0=-20.2,z1=46.):
        m=pen19(); y=.022; f=lambda L,r=.017: [Linea([(x+.006*(z-z0),y,z) for x,z in q],r,m,'riga11',.25) for q in L]; s.freccia=f(FRE19,.019); s.riga=f([[(XL19,z0),(XL19,z1)]],.024); s.punta=f([[(XL19-2.4,z1-3.),(XL19,z1),(XL19+2.4,z1-3.)]],.020); s.testo=f(lettere19(),.015); s.bordi=[f([[(x,q),(x,min(z1,q+3.2))] for q in np.arange(z0,z1-1,5.4)],.013) for x in XS19]
        s.segni=[f([[(XL19-.35,z),(XL19+.35,z)]],.034) for z in (17.,-8.)]; [l.o.__setitem__('nome','freccia11') for l in s.freccia]
    @property
    def L(s): return s.freccia+s.segni[0]+s.segni[1]+s.riga+s.punta+s.testo+s.bordi[0]+s.bordi[1]
    def metti(s,quali,k):
        n=np.array([len(l.C) for l in quali],float); c=np.r_[0,np.cumsum(n)]/n.sum()
        for l,a,b in zip(quali,c,c[1:]): l.metti(float((k-a)/(b-a)))
    def dove(s,quali,k):
        n=np.array([len(l.C) for l in quali],float); c=np.r_[0,np.cumsum(n)]/n.sum(); j=int(min(len(quali)-1,max(0,np.searchsorted(c,k,'right')-1))); return Vector(quali[j].dove(min(1.,max(0.,(k-c[j])/(c[j+1]-c[j])))))
def segni19(): return [l.o for l in Segni19().L]
def penna19(tempi,S,fine):
    def f(i):
        a0=tempi[0][1]; p=None
        for k,(L,a,b) in enumerate(tempi):
            if i<a:
                if k==0: p=S.dove(L,0.); break
                q,b0=S.dove(tempi[k-1][0],1.),tempi[k-1][2]; u=cresce(i,b0,a); p=q.lerp(S.dove(L,0.),u)+Vector((0,min(4.,.8+.1*(q-S.dove(L,0.)).length)*math.sin(math.pi*u),0)); break
            if i<=b: p=S.dove(L,(i-a)/(b-a)); break
        if p is None: p=S.dove(tempi[-1][0],1.)
        return p,1-cresce(i,a0-6.5,a0-.3)+cresce(i,tempi[-1][2]+.4,fine)
    return f
# ---------- la griglia e il bicchiere si tolgono con le mani: la destra toglie la griglia, la sinistra sfila il bicchiere (gli stessi tempi di e10_apri: la può sostituire) ----------
def prese_apri19(L,R_):
    r_=lambda Q: np.hypot(Q[:,0]-XP,Q[:,2]); suolo=lambda Q: np.where(r_(Q)<5.8,Q[:,1]+.50,Q[:,1]+.72); gr=lambda Q: np.maximum(r_(Q)-5.55,np.maximum(-.42-Q[:,1],Q[:,1]-.02)); q=lambda x: CPI+AZ(x,5.57,-.18); go=np.array([30.,30.,16.]); g2=G_MOLLE.copy(); g2[8:16]=[0,56,78,40,0,58,82,42]
    A=R_.prendi({'i':(q(138),-AZ(138)),'m':(q(110),-AZ(110)),'t':(q(268),-AZ(268))},palmo_a(R_,np.array([0,-.75,0])+AZ(145,.66),AZ(285),CPI+np.array([1.8,7.05,0.])),lambda Q: np.minimum(gr(Q),suolo(Q)),go=go,g0=g2,dice='griglia',tt=1.5)+(go,)
    def bic(Q):
        X=Q-CPI; b=lambda hx,hz: np.maximum(np.maximum(np.abs(X[:,0])-hx,np.abs(X[:,2])-hz),np.maximum(-1.5-X[:,1],X[:,1]+1.2)); r=r_(Q); return np.minimum.reduce([b(3.43,.42),b(.42,3.42),np.maximum(np.maximum(3.45-r,r-4.45),np.maximum(-11.3-X[:,1],X[:,1]+1.2)),np.where(r>4.15,Q[:,1]+.50,9.)])
    k=CPI+np.array([-1.35,-1.34,0]); D=np.array([.55,-.80,-.20]); D/=np.linalg.norm(D); g3=G_MOLLE.copy(); g3[8:16]=[0,48,60,34,0,52,66,36]; gb=np.array([-44.,30.,26.])
    B=L.prendi({'t':(k+np.array([0,0,.42]),(0,0,-1)),'i':(k+np.array([0,0,-.42]),(0,0,1))},palmo_a(L,D,np.array([0,-.08,1.]),k-D*8.6+np.array([0,0,-.6])),bic,go=gb,g0=g3,dice='bicchiere',tt=1.2,prove=4)+(gb,)
    return A,B
@ripresa
def e11_apri():
    O=bagno_sopra(C10S); g_,b_=O['griglia'],O['bicchiere']; b_.data=b_.data.copy(); b_.data.materials.clear(); b_.data.materials.append(sporco10()); Mg,Mb=g_.matrix_world.copy(),b_.matrix_world.copy(); L,R_=Man10('left',60.),Man10('right',60.); (gA,TA,oA),(gB,TB,oB)=prese_apri19(L,R_)
    arrivo=lambda e,x,y,z: np.array([x*max(0.,(e-.18)/.82),5.*min(1.,e/.22)+y*e,z*max(0.,(e-.18)/.82)])
    def anim(f):
        i=DI(f); a,c,q=cresce(i,7.2,12.4),cresce(i,10.4,18.8),cresce(i,15.8,20.4); W=np.array([26*c,4*a+3*c-6.2*q,6*c]); g_.matrix_world=nel(tra(*W))@Mg
        e,v=1-cresce(i,.4,5.8),cresce(i,21.4,27.); ap=max(1-cresce(i,5.6,7.1),cresce(i,20.4,21.8)); w=arrivo(e,28.,8.,10.)+arrivo(v,28.,9.,10.); R_.posa(gA+APRE10*.6*ap,tra(*(W+w))@TA,oA+W*np.array([.8,1,.8])+w); R_.mo.hide_render=e>.985 or v>.985
        u,z,s=cresce(i,35.4,50.),cresce(i,48.,60.4),cresce(i,56.6,62.4); Z=np.array([-15.5*z,15*u-3.55*s,4*z]); b_.matrix_world=nel(tra(*Z))@Mb
        e,v=1-cresce(i,27.2,33.8),cresce(i,63.6,69.4); ap=max(1-cresce(i,33.6,35.2),cresce(i,62.4,64.)); w=arrivo(e,-26.,9.,8.)+arrivo(v,-26.,9.,8.); L.posa(gB+APRE10*.5*ap,tra(*(Z+w))@TB,oB+Z*np.array([.7,1,.7])+w); L.mo.hide_render=e>.985 or v>.985
    return dict(n=88,anim=anim,camp=8,lastra=60,mobili=[g_,b_,*b_.children]+L.O+R_.O,mar=.03,ricalco=False,fuori_no=('griglia','bicchiere','mano'))
C19F=eval(_ev('CAM19F','((60,58,96),(38,-1,-8),48,14,(56,0,-6))'))
@ripresa
def e11_freccia():
    S=casa10(C19F,doccia=False,sotto=False,vuoto=False); murata18(); P=S.P; [setattr(q,'hide_render',True) for k in ('griglia','bicchiere') for q in (P[k],*P[k].children_recursive)]; g=torn_s('griglia',[(0,-.42),(5.55,-.42),(5.55,-.12),(5.3,.02),(0,.02)],S.D['cr'],(17.,.25,-21.)); b=torn_s('buco10',[(2.03,0),(2.20,0),(2.20,.10),(2.03,.10)],mat('orlo11',c=(.60,.62,.64),r=.35)[0],da=0.,a=math.pi); b.matrix_world=Matrix.Translation(v3(XP+5.22,YT,0))@Matrix.Rotation(math.radians(90),4,'Y')
    SE=Segni19(); [setattr(l.o,'hide_render',True) for l in SE.L]; B_,pe=attrezzo('pennarello'); OP=B_.oggetti('a.pennarello'); R_=Mano('right',k=K); d=Vector((.60,.74,.30)).normalized(); pf=penna19([(SE.freccia[:1],8.,14.),(SE.freccia[1:],15.6,20.)],SE,27.)
    def anim(f):
        i=DI(f); SE.metti(SE.freccia[:1],(i-8)/6.); SE.metti(SE.freccia[1:],(i-15.6)/4.4); [setattr(l.o,'hide_render',True) for l in SE.L if l not in SE.freccia]; p,w=pf(i); p=p+Vector((20*w,11*w,46*w)); pe.matrix_basis=W0@asse10(tuple(p),d,1.); R_.piega_braccio=tuple(dB((Vector((p.x*.5+58,30,76))-p).normalized())); scrive10(R_,p,d,(.15,-1,.25),5.6,.62); [setattr(q,'hide_render',w>.985) for q in OP+R_.O]
    return dict(n=36,anim=anim,camp=8,lastra=88,mobili=[l.o for l in SE.freccia]+OP+R_.O,mar=.02,ricalco=False,fuori_no=('mano','pennarello','freccia11'))
def led19(luce): 
    ve,n=mat('led_v10',c=(.03,.55,.10),r=.3); n.su('Emission Color',(.03,1.,.10,1)); n.su('Emission Strength',.9); ro,n=mat('led_r10',c=(.55,.008,.004),r=.3); n.su('Emission Color',(1.,.010,.004,1)); n.su('Emission Strength',2.4); luce.material_slots[0].link='OBJECT'; return ve,ro
class Cerca19:
    def __init__(s):
        s.A,s.c=attrezzo('cercatubi'); s.O=s.A.oggetti('a.cercatubi'); s.lu=next(o for o in s.O if any('led' in (w.material.name if w.material else '') for w in o.material_slots)); s.ve,s.ro=led19(s.lu); [setattr(q,'visible_shadow',True) for q in s.O]; s.H=Mano('left',k=K); s.G=Matrix.Rotation(math.radians(-90),4,'Y'); s.tutto=s.O+s.H.O
    def posa(s,p,rosso,go=(-13,25,74),via=0.):
        p=Vector(p); s.c.matrix_basis=W0@Matrix.Translation(p)@s.G; s.lu.material_slots[0].material=s.ro if rosso else s.ve; q=p+Vector((-2.7,6.15,0)); s.H.piega_braccio=tuple(dB((Vector((q.x+go[0],go[1],go[2]))-q).normalized())); s.H.presa(v3(*q),dB((1,0,0)),dB((0,1,.28)),1.0,u0=.7); allunga10(s.H); [setattr(o,'hide_render',via>.985) for o in s.tutto]
@ripresa
def e11_cerca():
    O=stanza_m10(C10D,vetro=True); cam_m10(C10D); [setattr(l.o,'hide_render',True) for l in Segni19().L if l.o.get('nome')!='freccia11']; C=Cerca19(); x1=XR10-3.6; zA,zB=17.,-8.
    def anim(f):
        i=DI(f); v=1-cresce(i,.5,5.); w=cresce(i,56.6,62.6); a=fra1(i,6,23); a=a*a*(3-2*a)*.5+a*.5; b=cresce(i,36.,42.); a2=fra1(i,42.,48.6); a2=a2*a2*(3-2*a2)*.5+a2*.5; x=42.+(x1-42.)*a if i<36 else x1+(50.-x1)*b if i<42 else 50.+(x1-50.)*a2; z=zA+(zB-zA)*b; y=5.*math.sin(math.pi*b)
        C.posa((x-16*v-20*w,y+7*v+11*w,z+46*v+50*w),abs(x+3.6-XR10)<1.5 and y<1.,via=max(v,w)); k=max(cresce(i,25,28.5)*(1-cresce(i,33.,36.)),cresce(i,50.4,52.4)*(1-cresce(i,55.,57.))); [setattr(q,'default_value',k) for q in O['k']]; [q.__setitem__('traspare',k) for q in O['vetro']]
    return dict(n=80,anim=anim,camp=8,lastra=60,mobili=C.tutto+O['vetro'],mar=.02,fuori_no=('mano','cercatubi','piastrelle','fughe'))
C19R=eval(_ev('CAM19R','((71,82,96),(67.5,-3,12),42,13,(68,0,14))'))
def piatta19(m,p,D=(0,-.06,-1.)): g=np.array([-3,3,5,4, 0,3,5,4, 3,3,5,4, 7,4,6,5, 34,6,0,6,6],float); return g,palmo_a(m,np.array(D,float),np.array([0,-1.,0]),np.array(p,float))
@ripresa
def e11_riga():
    O=stanza_m10(C19R); cam_cm(*C19R); SE=Segni19(); B_,pe=attrezzo('pennarello'); OP=B_.oggetti('a.pennarello'); R_=Mano('right',k=K); L=Man10('left'); d=Vector((.60,.74,.30)).normalized(); RI=[(SE.segni[0],7.,8.),(SE.segni[1],11.,12.),(SE.riga,14.,25.),(SE.punta,26.,29.),(SE.testo,30.6,43.),(SE.bordi[0],50.,57.),(SE.bordi[1],64.,71.)]; pf=penna19(RI,SE,78.)
    gA,TA=piatta19(L,(63.2,1.25,12.)); gB,TB=piatta19(L,(72.8,1.25,12.)); GO=np.array([24.,20.,80.])
    def anim(f):
        i=DI(f)
        for q,a,b in RI: SE.metti(q,(i-a)/(b-a))
        p,w=pf(i); at=math.sin(math.pi*min(1.,max(0.,(i-43.4)/6.4))); p=p+Vector((22*w+9*at,11*w+6*at,48*w+12*at)); pe.matrix_basis=W0@asse10(tuple(p),d,1.); R_.piega_braccio=tuple(dB((Vector((p.x*.5+62,30,62+.5*p.z))-p).normalized())); scrive10(R_,p,d,(.15,-1,.25),5.6,.62); [setattr(q,'hide_render',w>.985) for q in OP+R_.O]
        e=1-cresce(i,42.5,49.); s=cresce(i,57.4,63.); v=cresce(i,71.6,78.); q=np.array([-14*e-10*v,9*e+10*v+5*math.sin(math.pi*s),36*e+42*v]); T=TA*(1-s)+TB*s; L.posa(gA,tra(*q)@T,GO+np.array([9.6*s,0,0])+q*.9); L.mo.hide_render=e>.985 or v>.985
    return dict(n=99,anim=anim,camp=8,lastra=64,mobili=[l.o for l in SE.L]+OP+R_.O+L.O,mar=.02,ricalco=False,fuori_no=('mano','pennarello','riga11'))
def senza_gomma19(fa):
    def f():
        d=fa(); via19('guarnizione10'); an=d['anim']; d['anim']=lambda q: (an(q),via19('guarnizione10')); return d
    f.__name__='e11_'+fa.__name__.split('_',1)[1]; return ripresa(f)
def _toglie19():
    import re as _re
    s=_re.search(r'def e10_toglie\(.*?\n(?=\S|\Z)',open('/home/claude/corso/lezioni/E10/rottura10.py').read(),_re.S)[0]
    for a,b in (("(3,-3.2,1.1,-24),(9,-2.0,-.9,20)","(3,-3.2,1.1,-42),(9,-2.0,-.9,-36)"),("go=Vector((p.x*.35+16,27,74)).lerp(Vector((p.x+25,25,46)),k)","go=Vector((p.x+31,max(34.,p.y+16),p.z+43)).lerp(Vector((p.x+25,25,46)),k)")): assert s.count(a)==1,a; s=s.replace(a,b)
    exec(compile(s,'toglie19','exec'),globals()); return globals()['e10_toglie']
for _f in (e10_segna,e10_solco,e10_rompe,_toglie19(),e10_libera): senza_gomma19(_f)
def grigio19(m): n=next((q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'),None); s_=n.inputs['Base Color']; [m.node_tree.links.remove(l) for l in list(s_.links)]; s_.default_value=(.47,.455,.43,1)
def con_segni19(fa):
    def f():
        G=globals(); v=G['croce_m10']; G['croce_m10']=lambda *a,**k: (segni19(),None,None)
        try: d=fa(); [grigio19(m) for m in list(bpy.data.materials) if m.name.startswith('biscotto_m10')]; return d
        finally: G['croce_m10']=v
    f.__name__='e11_'+fa.__name__.split('_',1)[1]; return ripresa(f)
con_segni19(e10_fuga); con_segni19(e10_mattonella)
# ---------- il posto del piatto, senza il piatto: il cemento ancora chiuso, la piletta murata, e le mattonelle tolte dalle due parti ----------
def sinistra19(O):
    for o in list(bpy.context.scene.objects):
        if o.type=='MESH' and o.get('nome') in ('pavimento','fughe'):
            x=[(o.matrix_world@Vector(c)) for c in o.bound_box]
            if max(p.x for p in x)/K<-45.2 and max(p.z for p in x)/K<.2: bpy.data.objects.remove(o)
    GR=smalto_s((.52,.50,.47),'pavim10'); st=mat('fuga_s',c=(.62,.60,.56),r=.9)[0]; z_=lambda *a: [o.__setitem__('nome','pavimento') for o in zona_m10(*a,GR,st) if o.get('nome')=='piastrelle']; z_(-100,-58.6,-41,62.5); z_(-58.6,-45.4,-41,-20.3); z_(-58.6,-45.4,21.1,62.5); o,X,Z,H,b=O['_M']; H=np.where((X<-45.3)&(Z>-20.2)&(Z<21.),-1.5+.05*rumf(X,Z,.8,74),H); O['_M']=(o,X,Z,H,b); bl('massetto',-59.,-51.8,-4.,-1.5,-20.6,21.4,M_MAS(),0)
def colla19():
    m,n=mat('colla_r19',c=(.55,.545,.53),r=.95); L=[]; rg=np.random.default_rng(5)
    for x0,x1,z0,z1 in ((35.8,55.8,-20.4,20.4),(-58.3,-45.7,-19.9,20.7)):
        xs,zs=np.arange(x0,x1,.28),np.arange(z0,z1,.28); X,Z=np.meshgrid(xs,zs); u=Z*.96-X*.28+.16*rumf(X,Z,3.2,71); w=np.abs((u%1.05)-.52); r=np.clip((.32-w)/.14,0,1)*(1-.8*np.clip((rumf(X,Z,2.6,73)-.4)/.3,0,1)); H=-1.52+.05*rumf(X,Z,.8,74)+.30*r; ny,nx=X.shape; I=np.arange(ny*nx).reshape(ny,nx); o=oggetto('colla',np.stack([X*K,-Z*K,H*K],-1).reshape(-1,3).tolist(),np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),m); o['nome']='colla'; L.append(o)
    return L
def buca19(X,Z): return (X>-21.5)&(X<34.5)&(np.abs(Z)<15.)
def terra19(X,Z,Y,m,nome='massetto',solo=None,r=6.98):
    rr=np.hypot(X-XP,Z); ny,nx=X.shape; J=np.arange(ny*nx).reshape(ny,nx); Q=np.stack([J[:-1,:-1],J[1:,:-1],J[1:,1:],J[:-1,1:]],-1).reshape(-1,4); R=rr.ravel()[Q].min(1); tieni=R>r-.30; T=np.ones(len(Q),bool) if solo is None else solo.ravel(); bo=np.zeros(ny*nx,bool); bo[np.unique(Q[~tieni])]=True; be=np.zeros(ny*nx,bool); be[np.unique(Q[tieni])]=True; bo&=be; k=np.where(bo,r/np.maximum(rr.ravel(),1e-6),1.); x=XP+(X.ravel()-XP)*k; z=Z.ravel()*k; y=np.where(bo,np.minimum(Y.ravel(),-3.51),Y.ravel()); F=Q[tieni&T]; o=oggetto(nome,(np.stack([x,-z,y],-1)*K).tolist(),F.tolist(),m); o['nome']=nome; return o
def sala19(cam,gomma=True,segni=True,aperta=False,toppa=False,colla=False):
    O=aperto10(cam); corta19(O); sinistra19(O); o,X,Z,H,b=O['_M']; rr=np.hypot(X-XP,Z); q=H if aperta else np.where((rr>6.5)&(X<35.),b+(np.maximum(H,b)-b)*(H>=b),intero10((o,X,Z,H,b))); q=np.where((X<-45.3)&(np.abs(Z)<20.9),H,q); quota10(o,X,Z,q); O['_M']=(o,X,Z,q,b); via_calcinacci(); colla19() if colla else None; O['gomma_giu'].hide_render=not gomma; segni19() if segni else None
    if not aperta: [setattr(q_,'hide_render',True) for k in ('dado','gomma_tubo','tubo') for q_ in (O[k],*O[k].children)]; o.hide_render=True; mt=o.material_slots[0].material; torn_s('massetto',[(6.98,-4.5),(7.25,-4.5),(7.25,-3.56),(6.98,-3.52)],mt,(XP,0,0))['nome']='massetto'
    if toppa:
        gr=(H<b-.12)&buca19(X,Z); q2=np.where(gr,b+.05*rum10(X,Z,6,31)+.03*rum10(X,Z,1.6,32),q); O['_M']=(o,X,Z,q2,b); terra19(X,Z,np.where(gr,q2-.05,q),mt); k_=gr[:-1,:-1]&gr[1:,1:]&gr[1:,:-1]&gr[:-1,1:]; terra19(X,Z,q2+.02,m_spac('malta_s11',(.36,.35,.33),(.44,.43,.40),.94,3.,.7,.03),'malta10',k_)
    elif not aperta: terra19(X,Z,q,mt)
    return O
def corta19(O):
    o,X,Z,H,b=O['_M']; k=np.clip((X-29.6-1.1*rumf(X,Z,2.6,431))/1.1,0,1)*(X<35.4)+(X>=35.4); k=np.where((X>=35.4)&(np.abs(Z)<=20.4),1.,k); H=np.where(H<b-.05,H*(1-k)+b*k,H); quota10(o,X,Z,H); O['_M']=(o,X,Z,H,b)
@ripresa
def e11_cerca2():
    O=sala19(C10K,gomma=False); C=Cerca19()
    def anim(f): i=DI(f); v=1-cresce(i,.5,6.); w=cresce(i,48.,54.); a,b,c=fra1(i,6.,24.),cresce(i,24.,30.),fra1(i,30.,48.); e=lambda t: t*t*(3-2*t)*.4+t*.6; x=-24.+50.*e(a)-46.*e(c); z=11.5-22.5*b; C.posa((x-14*v-10*w,-3.42+5.*math.sin(math.pi*b)+8*v+12*w,z+48*v+56*w),False,go=(-13,25,70),via=max(v,w))
    return dict(n=69,anim=anim,camp=8,lastra=60,mobili=C.tutto,mar=.02,ricalco=False,fuori_no=('mano','cercatubi'))
C19V=eval(_ev('CAM19V','((15,40,52),(-3.5,-3.2,-.5),46,13,(-4,-3,2))'))
def gomma19(nuova=False):
    O=sala19(C19V,toppa=nuova,segni=not nuova); nuova19(O) if nuova else None; g_=O['gomma_giu']; g_.hide_render=False; g_.data.materials.clear(); g_.data.materials.append(O['_D']['go'] if nuova else mat('gomma_v19',c=(.055,.045,.036),r=.85)[0]); M0=g_.matrix_world.copy(); R_=Man10('right'); GO=np.array([34.,30.,28.]); q=lambda a,r,y: np.array([XP+r*math.cos(math.radians(a)),y,r*math.sin(math.radians(a))]); u=lambda a: np.array([math.cos(math.radians(a)),0,math.sin(math.radians(a))]); g0=G_MOLLE.copy(); g0[8:16]=[0,46,58,32,0,52,64,36]
    g,T=R_.prendi({'t':(q(14,4.8,-3.40),u(14)),'i':(q(6,6.8,-3.36),-u(6)),'m':(q(24,6.8,-3.36),-u(24))},palmo_a(R_,(-.46,-.86,-.20),(-.80,.42,-.42),q(14,6.,-3.4)+np.array([4.2,7.6,2.2])),lambda Q: np.where(np.hypot(Q[:,0]-XP,Q[:,2])<4.7,9.,Q[:,1]+3.62),go=GO,g0=g0,dice='gomma grossa',prove=4)
    def anim(f): i=DI(f); e=1-cresce(i,.8,7.); a=cresce(i,10.,17.); v=cresce(i,16.4,27.); M=tra(20*v*v,16*v+6*v*v,18*v*v)@rot((0,0,1),24*a+16*v,(XP-6.8,-3.5,0)); g_.matrix_world=nel(M)@M0; g_.hide_render=v>.985; w=np.array([15*e,14*e,14*e]); R_.posa(g+APRE10*.8*(1-cresce(i,6.4,9.4)),tra(*w)@M@T,(M@np.r_[GO,1])[:3]*np.array([1,.8,1])+w); R_.mo.hide_render=v>.985
    return dict(n=42,anim=anim,camp=8,lastra=64,mobili=[g_]+R_.O,mar=.03,ricalco=False,fuori_no=('mano','guarnizione10'))
@ripresa
def e11_viagomma(): return gomma19()
# ---------- il piatto si alza in due: le ventose lo staccano, i legnetti lo tengono su, e poi entrano le dita ----------
def ventosa19():
    e=vuoto_cm('ventosa19'); e.matrix_basis=W0.copy(); go=mat('ven_go19',c=(.022,.022,.024),r=.55)[0]; gi=mat('ven_gi19',c=(.78,.46,.015),r=.34,coat=.25)[0]; ne=mat('ven_ne19',c=(.035,.036,.04),r=.5)[0]; RX=Matrix.Rotation(math.radians(-90),4,'X'); L=[]
    def giro(P,m,x): o=torn_s('ventosa19',P,m,(0,0,0)); o.parent=e; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=Matrix.Translation((x,0,0))@RX; o.data.transform(Matrix.Scale(1/K,4)); o['nome']='ventosa19'; L.append(o)
    for x in (-8.4,8.4): giro([(0,.05),(5.5,.05),(6.0,.02),(6.05,.16),(5.8,.45),(4.7,.85),(4.5,1.2),(0,1.2)],go,x); giro([(0,1.1),(4.4,1.1),(4.35,1.9),(3.4,2.5),(1.9,2.9),(0,2.9)],gi,x)
    L+=[scatola_cm('ven_leva',(q*11.2,2.75,0),(4.4,.55,2.5),ne,'ventosa19',.18,e) for q in (-1,1)]
    P=np.array(dolce_cm([(-8.4,2.4,0),(-7.9,4.6,0),(-6.4,6.4,0),(-3.5,6.9,0),(0,6.95,0),(3.5,6.9,0),(6.4,6.4,0),(7.9,4.6,0),(8.4,2.4,0)],8)); l=np.abs(P[:,0]); r=np.interp(l,(0,4.6,6.4,7.9,8.4),(1.32,1.32,1.15,1.35,1.75)); o=tubo([Vector(p) for p in P],list(r),28,gi,'ven_manico'); o['nome']='ventosa19'; o.parent=e; o.matrix_parent_inverse=Matrix.Identity(4); L.append(o); Q=P[l<4.7]; g=tubo([Vector(p) for p in Q],[1.40]*len(Q),28,ne,'ven_gomma'); g['nome']='ventosa19'; g.parent=e; g.matrix_parent_inverse=Matrix.Identity(4); L.append(g); [w.data.polygons.foreach_set('use_smooth',[True]*len(w.data.polygons)) for w in (o,g)]; return e,L
def legnetto19(): le=(globals().get('legno_c') or _spazio_fila('parete.py')['legno_c'])('legno_l19',(.52,.36,.20),(.72,.54,.33),0,.5,.12); o=bl('legnetto19',-2,2,0,4,-15,15,le,.12); bpy.context.view_layer.update(); return o,o.matrix_world.copy()
LEG19=((25.,-3.47,0.),(-35.,-3.47,0.))
_PS={}
def suolo19(P): x=P[:,0]; return P[:,1]-np.where((x>-45.)&(x<35.),-7.45,np.where((x<56.1)&(x>-58.6),-5.5,-3.95))
def prese19(S1,D1,S2,D2):
    if _PS: return _PS
    g0=np.array([0,-6,10,6]*4+[6,18,0,16,12],float); sd=lambda Q: np.minimum(forma_piatto(Q),suolo19(Q))
    def fianco(m,l,z,go,nome): az=l*(1 if m.dx else -1); ex=35. if l>0 else -45.; ct={k:(np.array([ex-l*(4.9-dd),-3.42,z+az*dz]),(0,1,0)) for k,dz,dd in (('i',-2.4,.6),('m',-.5,0.),('a',1.4,.2),('p',3.2,1.2))}; zt=z-3.4*az; ct['t']=(np.array([ex-l*1.6,float(alto_piatto(np.array([ex-l*1.6]),np.array([zt]))[0])+.02,zt]),(-l*.35,-1,0)); return m.prendi(ct,palmo_a(m,np.array([-l*1.,-.24,0]),np.array([-l*.24,1.,0]),np.array([ex+l*1.8,-3.7,z])),sd,go=go,g0=g0,dice=nome)+(go,)
    _PS['D1']=fianco(D1,-1,11.,np.array([-84.,14.,34.]),'sinistra, vicina'); _PS['S1']=fianco(S1,-1,-11.,np.array([-90.,15.,-4.]),'sinistra, lontana'); _PS['S2']=fianco(S2,1,11.,np.array([75.,14.,34.]),'destra, vicina'); _PS['D2']=fianco(D2,1,-11.,np.array([81.,15.,-4.]),'destra, lontana'); return _PS
def quattro19(): return Man10('left',60.),Man10('right',60.),Man10('left',60.),Man10('right',90.)
VEN19=((21.,13.),(-31.,13.))
def presa_ventosa19(m): return m.pugno((0,6.95,0),(1,0,0),(0,1,0),1.42,u0=.75)
def presa_legno19(m,l,go):
    bx=lambda Q: np.max(np.abs(Q-np.array([0,2.,0]))-np.array([2.,2.,15.]),1); return m.prendi({'i':((.5*l,4.,2.4),(0,-1,0)),'m':((.1*l,4.,.1),(0,-1,0)),'a':((.5*l,4.,-2.2),(0,-1,0)),'t':((2.02*l,1.9,3.0),(-l,0,0))},palmo_a(m,np.array([-l*.80,-.60,0]),np.array([-l*.42,-.90,0]),np.array([l*6.2,6.4,.4])),bx,go=go,dice=f'legnetto {l}',tt=1.4)
def ventose19(letto=False):
    O=posto19(letto); D=O['_D']; P=piatto_intero10(D['pi']); bpy.context.view_layer.update(); P0=P.matrix_world.copy(); LT=Letto12() if letto else None; S1,D1,S2,D2=quattro19(); VE=[ventosa19() for _ in VEN19]; LE=[legnetto19() for _ in LEG19]; ys=[float(alto_piatto(np.array([x]),np.array([z]))[0]) for x,z in VEN19]; R90=rot((0,1,0),90)
    GV=[(S2,)+presa_ventosa19(S2)+(np.array([82.,40.,46.]),),(D1,)+presa_ventosa19(D1)+(np.array([-92.,40.,46.]),)]; g1=np.array([50.,22.,-6.]); g2=np.array([-54.,22.,-6.]); GL=[(D2,)+presa_legno19(D2,1,g1)+(g1,),(S1,)+presa_legno19(S1,-1,g2)+(g2,)]; c=(0,-3.4,-40.6)
    def anim(f):
        i=DI(f); a=2.6*cresce(i,14.,21.)*(1-cresce(i,20.,28.)); su=7.2*cresce(i,20.,28.)-3.25*cresce(i,43.,47.); M=tra(0,su,0)@rot((1,0,0),-a,c); P.matrix_world=nel(M)@P0; LT.schiaccia(a,su) if LT else None
        for (e,OV),(m,g,T,go),(x,z),y,l in zip(VE,GV,VEN19,ys,(1,-1)):
            u=1-cresce(i,.8,8.); v=cresce(i,47.6,55.); w=np.array([l*(26*u+30*v),24*u+26*v,30*u+26*v]); sc=.42*(1-cresce(i,8.6,12.))*(i<20)+.42*cresce(i,46.6,47.6); X=tra(*w)@M@tra(x,y+sc,z)@R90; e.matrix_basis=W0@Matrix(X); m.posa(g,X@T,go+w+np.array([0,M[1,3]*.6,0])); fu=u>.985 or v>.985; [setattr(o,'hide_render',fu) for o in OV+[m.mo]]
        for (o,o0),(m,g,T,go),q,l in zip(LE,GL,LEG19,(1,-1)):
            t=0. if l>0 else 6.; u=1-cresce(i,22.+t,29.+t); s=1-cresce(i,28.6+t,35.+t); v=cresce(i,36.4+t,42.6+t); p=np.array([q[0]+l*(17.*s+26*u),q[1]+2.35*min(1.,s*3.)+19*u,q[2]+10*u]); X=tra(*p); o.matrix_world=nel(X)@o0; w=np.array([l*30*v,15*v+3*math.sin(math.pi*v),8*v]); m.posa(g+APRE10*.7*cresce(i,35.6+t,37.4+t),tra(*w)@X@T,go+p+w); fu=u>.985; o.hide_render=fu; m.mo.hide_render=fu or v>.985
    return dict(n=71,anim=anim,camp=8,lastra=72,mobili=lambda f: tutto11() if f==0 else [P]+([LT.o] if LT else [])+[o for _,L in VE for o in L]+[o for o,_ in LE]+[q for m in (S1,D1,S2,D2) for q in m.O],mar=.02,ricalco=False,fuori_no=('mano','ventosa19','legnetto19','piatto'))
@ripresa
def e11_ventose(): return ventose19()
def posto19(letto,prova=False):
    if prova: O=sala19(C10W,gomma=False,aperta=True); fondo19(O); nuova19(O); Letto19(O); righe19(O); return O
    O=sala19(C10W,toppa=letto,segni=not letto); O['gomma_giu'].data.materials.clear(); O['gomma_giu'].data.materials.append(O['_D']['go'] if letto else mat('gomma_v19',c=(.055,.045,.036),r=.85)[0]); nuova19(O) if letto else None; return O
def piatto19(letto=False,prova=False):
    O=posto19(letto,prova); D=O['_D']; P=piatto_intero10(D['pi']); bpy.context.view_layer.update(); P0=P.matrix_world.copy(); LT=Letto12() if letto else None; MA=dict(zip(('S1','D1','S2','D2'),quattro19())); G=prese19(*MA.values())
    for q in LEG19: o,o0=legnetto19(); o.matrix_world=nel(tra(*q))@o0
    def anim(f):
        i=DI(f); u=cresce(i,9.,22.); v=cresce(i,20.,38.); M=tra(4*v,3.95+28*u-6*v,150*v*v)@rot((1,0,0),2.2*math.sin(math.pi*u)); P.matrix_world=nel(M)@P0; P.hide_render=v>.985
        for k,m in MA.items():
            g,T,go=G[k]; l=-1 if k in ('S1','D1') else 1; e=1-cresce(i,.8,8.); w=np.array([l*34*e,15*max(0.,(e-.24)/.76)**1.2,(8 if k in ('D1','S2') else -4)*e]); m.posa(g+np.array([0,-4,-8,-5]*4+[-6,-16,0,-14,-10],float)*min(1.,e*3),tra(*w)@M@T,go+M[:3,3]*np.array([1,.80,1])+w); m.mo.hide_render=e>.985 or v>.985
    return dict(n=54,anim=anim,camp=8,lastra=72,mobili=lambda f: tutto11() if f==0 else [P]+[q for m in MA.values() for q in m.O],mar=.02,ricalco=False,fuori_no=('mano','piatto'))
@ripresa
def e11_posaprova(): return piatto19(prova=True)
@ripresa
def e11_piatto(): return piatto19()
# ---------- intorno alla piletta, e sotto: il pezzo che mancava fra «i pezzi nel secchio» e «lo scalpello sdraiato» ----------
C19I=eval(_ev('CAM19I','((4,58,66),(-3.5,-6,-1),47,13,(-6,-6,3))'))
INT19=[(128.,(8,12)),(172.,(19,23)),(222.,(30,34)),(78.,(41,45)),(268.,(52,56))]
@ripresa
def e11_intorno():
    O,T=scena10(C19I); O['gomma_giu'].hide_render=True; spacca10(T); X,Z=T.X,T.Z; U=Attrezzi10(); H0=aperta10(T,False); H9=aperta10(T,True); an=(np.degrees(np.arctan2(Z,X-XP))+1.2*rumf(X,Z,1.6,421)*4)%360; q=np.stack([np.abs((an-a+180)%360-180) for a,_ in INT19]); posto=np.where((H9<H0-.05),q.argmin(0),-1); mezzo=np.maximum(H9,H0-3.4+.45*rumf(X,Z,2.2,96)+.3*rumf(X,Z,.9,97)); PO=[]; L=[]
    def terra(f):
        H=H0
        for k,(_,(a,b)) in enumerate(INT19):
            if f>=b*1.25-.01: H=np.where(posto==k,H9,H)
            elif f>=a*1.25-.01: H=np.where(posto==k,mezzo,H)
        return H
    for a,c in INT19:
        u=np.array([math.cos(math.radians(a)),0,math.sin(math.radians(a))]); p=np.array([XP,-7.0,0])+u*9.0; PO.append(((c[0]-2.6)*1.25,(c[1]+1.6)*1.25,tuple(p)))
        for j,t in enumerate(c): H=terra(t*1.25); L+=[(t*1.25,tuple(p+u*w_+np.array([0,.5,0])),n,r,tuple(u*34+np.array([0,92,0])),26.,H) for w_ in (.5,2.2) for n,r in ((6,(.25,1.0)),(9,(.08,.4)))]
    B=Briciole10(T,L,19); TT=[t*1.25 for _,c in INT19 for t in c]
    def anim(f):
        i=f/1.25; p,v,w=giro10(f,PO,1.0,63*1.25,3.4); pen=0.
        for (a,c),(x,y,_) in zip(INT19,PO):
            if x<=f<=y: pen=sum((.8,1.0)[j]*min(1.,max(0.,(f-t*1.25+.01)/1.3)) for j,t in enumerate(c) if f>=t*1.25-.01)
        e=Vector((6*v,8*v,56*v)); u=Vector((p.x-XP,0,p.z)); u.normalize(); d=(Vector((0,1,0))-u*.42+Vector((0,0,.12))).normalized(); P0=p-d*(.05+pen)+e; GL=Vector((p.x-31,19,50))+e; gl=GL-(P0+d*(9.9+LS10)); wr=(gl-d*gl.dot(d)).normalized(); U.posa(P0,d,b=(-u.z,0,u.x),h=(.62,.10,.78),g=max(colpi(f,TT,14,4.8),6*w+10*v),vl=tuple(wr.cross(d)),gomL=GL,gomR=Vector((p.x*.6+42,24,68))+e); M=terra(f); T.metti(M); B.metti(f,M)
    return dict(n=81,anim=anim,camp=8,lastra=56,mobili=U.O+[T.o,B.o],mar=.02,ricalco=False,fuori_no=('mano','mazzetta','scalpello','massetto','calcinacci'))
# ---------- spunta un altro tubo, o un filo ----------
C19X=eval(_ev('CAM19X','((25,45,54),(14.2,-4.8,-.3),50,14,(17,-4,1))'))
@ripresa
def e11_altro():
    O,T=scena10(C19X); O['gomma_giu'].hide_render=True; spacca10(T); H=aperta10(T); ra=mat('rame_v19',c=(.42,.20,.10),m=.85,r=.42)[0]; gu,n=mat('guaina19',c=(.030,.032,.037),r=.5); X,Z=T.X,T.Z; xr=lambda z: 12.6+.018*z; xg=lambda z: 20.6-.03*z
    for f_,y,r in ((xr,-4.20,.62),(xg,-4.25,.70)): d=np.abs(X-f_(Z)); gr=(np.abs(Z)<10.5); tet=np.where(d<r+.35,np.minimum(H,y-.55*r-.35*np.clip((r+.35-d),0,1)),H); H=np.where(gr&(H<-4.3+.0),tet,H)
    T.metti(H); z=np.linspace(-13.,13.,60); o=tubo_s([(float(xr(t)),-4.20,t) for t in z],.62,.1,ra,'altro_tubo19',cavo=False); z=np.linspace(-13.,13.,160); P=[(float(xg(t)),-4.25,t) for t in z]; g=tubo([v3(*p) for p in P],[(.62+.08*(1 if int(j/2)%2 else 0))*K for j in range(len(P))],20,gu,'altro_filo19'); g['nome']='altro_filo19'
    taglio=bl('t',19.0,22.2,-4.0,-2.,.6,4.0,gu,0); scava_m(g,[taglio]) if 'scava_m' in globals() else None
    for dx,c in ((-.27,(.30,.13,.05)),(.0,(.05,.16,.45)),(.27,(.55,.52,.05))): w=tubo_s([(float(xg(t))+dx+.04*math.sin(t+dx*9),-4.12+.04*math.cos(1.3*t+dx*4),t) for t in np.linspace(.2,4.4,20)],.125,.05,mat('filo19%d'%int(dx*100),c=c,r=.4)[0],'altro_filo19',cavo=False)
    return dict(n=1,anim=lambda f:None,camp=24,lastra=100)
# ---------- la ghiera in E11: la piletta è murata, e lo spago non serve ----------
def ghiera19(gomma,l0):
    d=ghiera_m10(gomma); an=d['anim']; M=d['mobili']; mL,mR=M[-2],M[-1]; via=[M[3],M[4],mL]; g_,go_=M[0],M[1]
    def anim(f):
        i=DI(f); an(min(f,l0*1.25)); u=cresce(i,l0+.3,l0+13.); W=Matrix.Translation(v3(22*u*u,19*u+4*u*u,22*u*u)); mR.matrix_world=W
        if i>l0: g_.matrix_world=W@g_.matrix_world; go_.matrix_world=W@go_.matrix_world
        [setattr(o,'hide_render',True) for o in via]; [setattr(o,'hide_render',u>.985) for o in (g_,go_,mR)]
    d.update(n=int((l0+15)*1.25)+1,anim=anim,mobili=[o for o in M if o not in via]); return d
@ripresa
def e11_ghiera(): return ghiera19('vecchia',70.4)
@ripresa
def e11_ghiera2(): return ghiera19('nuova',63.2)
# ---------- la cazzuola con la mano, e il letto di malta sul fondo della buca ----------
def mat19(X,Y,Z,p): M=np.eye(4); M[:3,0],M[:3,1],M[:3,2],M[:3,3]=X,Y,Z,p; return M
def cazz19(p,d,n):
    d=np.array(d,float); d/=np.linalg.norm(d); n=np.array(n,float); n=n-d*(n@d); n/=np.linalg.norm(n); return mat19(np.cross(d,n),d,n,np.array(p,float))
def presa_cazzuola19(m,verso=(-.80,0,.60)): return m.pugno((0,25.4,3.6),(0,-1,0),(verso[0]*(1 if m.dx else -1),verso[1],verso[2]),1.55,u0=.7)
def malta_m19(): return next((m for m in bpy.data.materials if m.name.startswith('malta_f19')),None) or mat('malta_f19',c=(.235,.228,.21),r=.40,coat=.28)[0]
class Mucchio19:
    def __init__(s,a=5.6,b=4.0,h=2.6,seme=3):
        na,nr=90,30; A,R=np.meshgrid(np.linspace(0,2*np.pi,na,endpoint=False),np.linspace(0,1,nr)); bo=1+.10*np.sin(3*A+.6)+.06*np.sin(7*A+2.)+.03*np.sin(13*A); s.X=R*bo*np.cos(A)*b; s.Y=R*bo*np.sin(A)*a; s.Z=np.clip(1-R**2.2,0,1)**.62*h*(1+.35*rumf(s.X*1.,s.Y,2.3,seme)+.15*rumf(s.X,s.Y,.8,seme+1))-.05*R**6; F=[(q*na+k,q*na+(k+1)%na,(q+1)*na+(k+1)%na,(q+1)*na+k) for q in range(nr-1) for k in range(na)]; s.o=oggetto('mucchio19',np.zeros((na*nr,3)).tolist(),F,malta_m19()); s.o['nome']='malta10'; s.posa(np.eye(4),1.)
    def posa(s,M,k=1.,c=(0,8.4,.12)): q=k**(1/3.); P=np.stack([c[0]+s.X*q,c[1]+s.Y*q,c[2]+s.Z*q],-1).reshape(-1,3)@M[:3,:3].T+M[:3,3]; s.o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=k<=.01
CB19=np.array([-7.2,-11.2,0.])
def moto_letto19(i):
    e=1-cresce(i,.8,9.); ro=cresce(i,9.,12.6)*(1-cresce(i,14.6,17.6)); w=cresce(i,38.,45.); st=cresce(i,14.6,18.); a=2*math.pi*2.4*fra1(i,17.6,37.)+.6; r=1.5+5.6*fra1(i,17.6,37.); giu=CB19+np.array([r*math.cos(a)-3.6,.35,r*math.sin(a)*.68-1.7]); p=(CB19+np.array([-3.0,7.6,-2.]))*(1-st)+giu*st+np.array([30*e+28*w,16*e+18*w,10*e+12*w])
    el=max(math.radians(27.4),math.atan2(-3.9-giu[1],max(.5,(2.9-giu[0])/.969))+math.radians(3)); d=np.array([.84,.40,.36])*(1-st)+np.array([.969*math.cos(el),math.sin(el),.248*math.cos(el)])*st
    return cazz19(p,d,np.array([-.26,.95,-.10]))@rot((0,1,0),-128*ro,(0,0,1.8)),p
@ripresa
def e11_letto():
    B=Buca19(pil=False,letto=True); [setattr(q,'hide_render',True) for q in B.DADO+[B.go]]; R_=Man10('right',60.); A_,c=attrezzo('cazzuola'); OC=A_.oggetti('a.cazzuola'); MU=Mucchio19(); GO=np.array([24.,32.,14.]); ma_=lambda M: (M@np.array([0,25.4,3.6,1.]))[:3]
    g,T=presa_sbieca19(R_,(0,25.4,3.6),1.55,[(M,ma_(M)+GO) for M in (moto_letto19(i)[0] for i in (9.,14.,18.,21.,24.5,26.,29.,33.,34.5,37.))],dice='cazzuola del letto',obl=(42,50))
    def anim(f):
        i=DI(f); M,p=moto_letto19(i); w=cresce(i,38.,45.); k=.42*cresce(i,12.2,15.)+.62*cresce(i,17.6,37.); c.matrix_basis=W0@Matrix(M); fu=i<1.6 or w>.985; [setattr(q,'hide_render',fu) for q in OC]; R_.posa(g,M@T,ma_(M)+GO); R_.mo.hide_render=fu
        ca=fra1(i,11.6,13.8); Q=M.copy(); Q[1,3]-=ca*ca*(p[1]-CB19[1]-.5); MU.posa(Q,(1-cresce(i,12.8,14.6)) if i<14.7 else 0.); q=(M@np.array([0,6.,0,1.]))[:3]; B.letto.metti(k,(q[0],q[2]) if 17.6<i<37.5 else None)
    return dict(n=61,anim=anim,camp=8,lastra=64,mobili=OC+R_.O+[MU.o,B.letto.o],mar=.03,ricalco=False,fuori_no=('mano','cazzuola','malta10'))
# ---------- la leva dell'acqua, il rubinetto, l'interruttore generale: con la mano ----------
_PL19={}
def presa_leva19(R_,S,t=.5):
    bpy.context.view_layer.update(); S.posa(t); bpy.context.view_layer.update(); V=np.array([tuple(S.leva.matrix_world@v.co) for v in S.leva.data.vertices])/K; V=np.c_[V[:,0],V[:,2],-V[:,1]]; c=np.array([0,98.,0.]); a=math.radians(90*t); u=np.array([math.sin(a),math.cos(a),0.]); w=np.array([math.cos(a),-math.sin(a),0.]); q=(V-c)@u; m=q>6.5; z0,z1=V[m][:,2].min(),V[m][:,2].max(); la=np.abs((V[m]-c)@w).max(); fine=q.max(); print('leva',round(fine,2),'z',z0.round(2),z1.round(2),'mezza',la.round(2),flush=True)
    zc=(z0+z1)/2; P=lambda s_,l: c+u*s_+w*l+np.array([0,0,zc]); bx=lambda Q: np.maximum.reduce([np.abs((Q-c)@u-(fine+4)/2)-(fine-4)/2,np.abs((Q-c)@w)-la,np.abs(Q[:,2]-zc)-(z1-z0)/2]); g0=G_MOLLE.copy(); g0[8:16]=[0,60,80,42,0,64,84,44]; go=np.array([30.,66.,44.]); k=min(fine-1.4,9.6)
    g,T=R_.prendi({'i':(P(k,la),-w),'m':(P(k-1.9,la),-w),'t':(P(k-.6,-la),w)},palmo_a(R_,np.array([-.52,.30,-.80]),np.array([-.45,.35,.82]),P(k,0)+np.array([4.6,-3.4,6.4])),lambda Q: np.minimum(bx(Q),Q[:,2]-1.2),go=go,g0=g0,dice='leva',tt=2.0,prove=4); return g,T,go,t,c,k
@ripresa
def e11_leva():
    d=a_parte18('d06','D06/riprese.py'); S=d['generale'](); R_=Man10('right'); g,T,go,t0,c,k=presa_leva19(R_,S)
    def anim(f):
        i=DI(f); t=cresce(i,7.,22.); S.posa(t); S.gir.rotation_euler=(math.pi/2,min(i,17)*.37,0); e=1-cresce(i,.8,6.6); v=cresce(i,22.6,29.); a=(t-t0)*90; q=lambda x: c+k*np.array([math.sin(math.radians(90*x)),math.cos(math.radians(90*x)),0]); de=q(t)-q(t0); ap=max(1-cresce(i,5.6,7.4),cresce(i,21.8,23.6)); w=np.array([16*e+20*v,-9*e-8*v,22*e+22*v]); X=tra(*(de+w))@rot((0,0,1),-a*.62,tuple(q(t0)+np.array([0,0,8.])))@T; R_.posa(g+APRE10*.8*ap,X,go+de*.6+w); R_.mo.hide_render=e>.985 or v>.985
    return dict(n=38,anim=anim,camp=8,lastra=56,mobili=[S.leva,S.gir]+R_.O,mar=.03,ricalco=False,fuori_no=('mano','leva_generale'))
@ripresa
def e11_richiudi():
    d=a_parte18('d02','D02/riprese.py')['d02_scarica'](); an=d['anim']; ac=list(d['mobili'](1000))
    def anim(f): i=DI(f); an((19.2-min(18.,i))*1.25); [setattr(o,'hide_render',True) for o in ac]
    m=d['mobili']; d.update(n=26,anim=anim,mobili=lambda f: [o for o in (m(2) if callable(m) else m) if o not in ac]); d.pop('svelti',None); return d
@ripresa
def e11_generale():
    d=a_parte18('quadro','comuni/quadro.py',funzioni=(('D12/riprese.py','testo12'),)); d['muro_q'](((7,156,44),(-2.4,149.2,6),47,9,(-6,150,8)),1.35); Q=d['Quadro'](); H=Mano('right',k=K); LV=Q.L[0][3]; bpy.context.view_layer.update()
    def cima(): V=np.array([tuple(LV.matrix_world@v.co) for v in LV.data.vertices])/K; V=np.c_[V[:,0],V[:,2],-V[:,1]]; z=V[:,2].max(); q=V[V[:,2]>z-.35]; return np.array([q[:,0].mean(),q[:,1].mean(),z])
    PO=[]
    for t in np.linspace(0,1,7): Q.leva(0,1-t); bpy.context.view_layer.update(); PO.append(cima())
    PO=np.array(PO); print('leva generale',PO[0].round(2),PO[-1].round(2),flush=True); Q.leva(0,1.)
    def anim(f):
        i=DI(f); t=cresce(i,7.4,14.4); Q.leva(0,1-t); p=np.array([np.interp(t*6,np.arange(7),PO[:,j]) for j in range(3)]); e=1-cresce(i,.8,7.)+cresce(i,15.4,22.); H.mo.hide_render=e>.985; indice11(H,Vector(p+np.array([0,.42*(1-t)+.10,-.30])),via=Vector((13.,-12.,20.))*e)
    return dict(n=29,anim=anim,camp=10,lastra=72,mobili=[LV]+H.O,mar=.03,ricalco=False,fuori_no=('mano','generale_q'))
# ---------- occhiali e mascherina si mettono: visti con gli occhi di chi li indossa ----------
@ripresa
def e11_indossa():
    E=np.array([0,58.,44.]); L_=np.array([0,3.,-4.]); f_=(L_-E)/np.linalg.norm(L_-E); r_=np.array([1.,0,0]); u_=np.cross(-f_,r_); luce_stanza('apartment',330,.60,[('finestra',(-8,-7,14),(0,0,0),(6,6),1900,(1,.985,.95)),('riempi',(11,-9,9),(0,0,0),(8,8),700,(.95,.975,1))]); mattonelle(-104,104,-104,62,0,20.7,smalto_s((.52,.50,.47),'pavim10'),.35,1.1,'pavimento'); t=_telo_fila(-34,34,-22,18,_tela_fila((.60,.565,.49))); t.location=(0,0,.02*K); cam_cm(tuple(E),tuple(L_),34,12,(0,3,-3))
    oc=_dpi_fila('occhiali_dpi')(); ma=_dpi_fila('maschera_dpi')(); figli=lambda e: [o for o in e.children_recursive if o.type=='MESH']; OO,MM=figli(oc),figli(ma); [o.__setitem__('nome','occhiali') for o in OO]; [o.__setitem__('nome','mascherina') for o in MM]
    A0=tra(-13.,.35,-3.)@rot((0,1,0),180); A1=mat19(-r_,u_,f_,(0,0,0)); A1[:3,3]=E-A1[:3,:3]@np.array([0,3.3,-1.2]); B0=tra(12.5,.35,-2.); B1=mat19(-r_,f_,-u_,E-8.6*u_+1.6*f_)
    H=dict(d=Man10('right',60.),s=Man10('left',60.)); G={}; I0=np.linalg.inv(A0)
    for k,s in (('d',-1.),('s',1.)):
        ba=lambda Q,s=s: np.maximum.reduce([np.abs(Q[:,0]-7.35*s)-.32,np.abs(Q[:,1]-4.3)-.32,np.abs(Q[:,2]+5.)-9.]); go=(I0@np.r_[(26. if k=='d' else -34.,16.,62.),1])[:3]
        G[k]=H[k].prendi({'t':((7.35*s,4.64,-.9),(0,-1,0)),'i':((7.45*s,3.96,.1),(0,1,0)),'m':((7.5*s,3.94,-1.8),(0,1,0))},palmo_a(H[k],np.array([-.10*s,.12,.99]),np.array([-s,0,0]),np.array([9.0*s,3.2,-7.4])),lambda Q,ba=ba: np.minimum(ba(Q),Q[:,1]+.0),go=go,dice='occhiali '+k,prove=4)
    c_=lambda Q: np.where(Q[:,1]<0,9.,np.sqrt((Q[:,0]/6.2)**2+(Q[:,2]/6.8)**2+(Q[:,1]/5.4)**2)*5.6-5.6); gom=np.array([14.,18.,58.]); gm,Tm=H['d'].prendi({'t':((-5.45,2.5,1.4),(1,0,-.2)),'i':((3.3,2.6,-4.7),(-.55,0,.83)),'m':((4.9,2.6,-2.6),(-.88,0,.47)),'a':((5.5,2.5,-.2),(-1,0,0))},palmo_a(H['d'],np.array([-.10,-.86,-.50]),np.array([-.1,-.5,.86]),np.array([1.0,8.6,4.4])),lambda Q: np.minimum(c_(Q),Q[:,1]+.1),go=gom,dice='mascherina',prove=4)
    porta=lambda A,B,s: (lambda M: (M.__setitem__((slice(0,3),3),A[:3,3]*(1-s)+B[:3,3]*s+np.array([0,7.,3.])*math.sin(math.pi*s)*(1-s)),M)[1])(slerpT(A,B,cresce(s,.15,.92)))
    def anim(f):
        i=DI(f); s=cresce(i,11.,27.); M=porta(A0,A1,s); oc.matrix_world=nel(M); [setattr(o,'hide_render',s>.985) for o in OO]; z=cresce(i,39.,54.); N_=porta(B0,B1,z); ma.matrix_world=nel(N_); [setattr(o,'hide_render',z>.985) for o in MM]
        for k,l in (('d',1.),('s',-1.)):
            g,T=G[k]; e=1-cresce(i,.8,7.6); ap=1-cresce(i,7.,10.); via=cresce(i,26.4,31.); w=np.array([l*14*e,9*e,34*e]); goA=np.array([26. if k=='d' else -34.,16.,62.])*(1-s)+(E+np.array([30.*l,-22.,18.]))*s; X=(g+APRE10*.8*ap,tra(*w)@M@T,goA+w)
            if k=='s': H[k].posa(X[0],tra(-14*via,-24*via,6*via)@X[1],X[2]+np.array([-14*via,-24*via,6*via])); H[k].mo.hide_render=e>.985 or via>.985
            else:
                q=cresce(i,28.,37.); Y=(gm+APRE10*.7*(1-cresce(i,36.,38.6)),N_@Tm,gom*(1-z)+(E+np.array([24.,-34.,-6.]))*z); 
                if i>27.: q=min(1.,max(0.,(i-27.)/10.)); X=passa10(q,(X[0],tra(10,-6,2)@X[1],X[2]),Y,(5.,3.,4.),.8) if q<1 else Y
                H[k].posa(*X); H[k].mo.hide_render=e>.985 or z>.985
    return dict(n=72,anim=anim,camp=10,lastra=72,mobili=OO+MM+H['d'].O+H['s'].O,mar=.04,ricalco=False,fuori_no=('mano','occhiali','mascherina'))
# ---------- la spesa per aprire e cambiare: la piletta nuova, la malta per riempire, le mattonelle uguali ----------
def in19(dx,dy,dz,fa,gira=0.):
    pr=set(bpy.data.objects); fa(); bpy.context.view_layer.update(); N_=[o for o in bpy.data.objects if o not in pr]; M=Matrix.Translation(v3(dx,dy,dz))@Matrix.Rotation(math.radians(gira),4,'Z')
    for o in N_:
        if o.parent is None: o.matrix_world=M@o.matrix_world
    return [o for o in N_ if o.type=='MESH']
def pila19(n=5):
    g=smalto_s((.52,.50,.47),'pavim10'); L=[]
    for k in range(n-1): o=bl('mattonella19',-10.1,10.1,1.08*k,1.08*k+1.05,-10.1,10.1,g,.09); o.matrix_world=Matrix.Rotation(math.radians((3,-2,1.5,-4)[k%4]),4,'Z')@o.matrix_world; L.append(o)
    o=bl('mattonella19',-10.1,10.1,0,20.2,-.52,.52,g,.09); o.matrix_world=Matrix.Translation(v3(3.,.2,-14.4))@Matrix.Rotation(math.radians(9),4,'X')@o.matrix_world; L.append(o); [q.__setitem__('nome','mattonella19') for q in L]; return L
def spesa19(): return a_parte18('c09','C09/riprese.py')
E_MAS19=lambda d: d['etichetta9'](38,58,(196,186,168),(178,62,34),'MALTA PER|MASSETTI','per riempire buche e rifare fondi','25 kg',('Aggiungi solo acqua','Spessore: da 2 a 10 cm','Lotto 7730     Da usare entro: 05/2027'))
def bianca19(L): m=pp19(); [setattr(w,'material',m) for o in L if o.get('nome') in ('piletta','giunto10') for w in o.material_slots]; [o.__setitem__('nome','piletta11') for o in L]
@ripresa
def e11_spesa():
    d=spesa19(); d['terra9'](((4,90,156),(-1,23.5,2),43,14,(0,14,8))); d['sacco9']('sacco_malta',38,56,15,E_MAS19(d),25,.6,-16,-9,12,3); bianca19(in19(-31.,13.0,10.,piletta11,-24)); in19(-2.,.6,18.,pila19,14); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
# ---------- gli attrezzi che servono solo qui: per il piatto e per la piletta nuova ----------
fila_attrezzi('e11_fila',['cutter','cacciavite_croce',('chiave10',lambda: chiave10(mats10()['ac']),{}),('ventosa19',lambda: ventosa19(),dict(dritto=True,gira=78)),('legnetto19',lambda: due_legnetti19(),dict(dritto=True)),('livella',None,dict(lato='z')),'cazzuola',('torcia11',torcia11,dict(dritto=True,gira=20))])
def due_legnetti19():
    for x in (-3.4,3.4): o,o0=legnetto19(); o.matrix_world=nel(tra(x,0,0))@o0
@ripresa
def e11_cliente():
    d=a_parte18('telefono19','comuni/mano_telefono.py')
    T='Due giorni di rumore, una settimana senza doccia. 1.400 euro, tutto compreso. Ha mattonelle uguali?'; return d['chat_mano'](80,'Signor Piero',((-20,'sx','La macchia è tornata. Che cosa si fa?'),(47,'dx',T),(61,'sx','Sì, cinque in cantina. Me lo manda scritto?')),((4,46,T,0),))
# ---------- la colla vecchia si raschia: lo scalpello piccolo, quasi sdraiato ----------
def presa_dritta19(m,c,r,POSE,assi=(1,-1),u0=.7,dice=''):
    best=None
    for s_ in assi:
        for a in range(0,360,15):
            g,T=m.pugno(c,(0,s_,0),(math.cos(math.radians(a)),0,math.sin(math.radians(a))),r,u0=u0); w=[]
            for M,go in POSE: X_=np.array(M)@T; b=m.gomito(X_,go); w.append(math.degrees(math.acos(max(-1,min(1,float(X_[:3,1]@b))))))
            if best is None or max(w)<best[0]: best=(max(w),g,T,s_,a,[round(x) for x in w])
    print('pugno',dice,'polso',best[5],'pollice',best[3],'verso',best[4],flush=True); return best[1],best[2]
def presa_sbieca19(m,c,r,POSE,s_=-1,u0=.7,dice='',obl=(0,15,30,42,-15,-30,-42)):
    best=None
    for ob in obl:
        for a in range(0,360,15):
            v=np.array([math.cos(math.radians(a)),0,math.sin(math.radians(a))]); g,T=m.pugno(c,tuple(rot(tuple(v),ob)[:3,:3]@np.array([0,float(s_),0])),tuple(v),r*(1+.22*abs(ob)/42.),u0=u0); w=[]
            for M,go in POSE: X_=np.array(M)@T; b=m.gomito(X_,go); w.append(math.degrees(math.acos(max(-1,min(1,float(X_[:3,1]@b))))))
            k=max(w)+.30*abs(ob)
            if best is None or k<best[0]: best=(k,g,T,ob,a,[round(x) for x in w])
    print('pugno di sbieco',dice,'polso',best[5],'sbieco',best[3],'verso',best[4],flush=True); return best[1],best[2]
@ripresa
def e11_raschia():
    stanza_m10(C10M,intera=False,stucco=False,fondo=-1.55); cam_m10(C10M); segni19(); D=mats_fila(); co,(X,Z,H)=colla_m10(D); e_=vuoto_cm('scalpello_r'); OS=scalpello_piccolo_cm(D,e_); R_=Man10('right',60.); d=np.array([.86,.44,.26]); d/=np.linalg.norm(d); b=np.array([-.29,0,.957]); b=b-d*(b@d); b/=np.linalg.norm(b); z_=np.cross(b,d); ZP=[18.5,14.3,10.1,5.9,2.0]; XA_,XB_=37.0,55.0;
    GO=np.array([9.,21.,46.]);
    g,T=presa_dritta19(R_,(0,12.6,0),1.10,[(mat19(b,d,z_,(46.,-1.5,z)),np.array([46.,0,z])+GO) for z in (18.,10.,2.)],dice='scalpello che raschia')
    n1=rumf(X,Z,1.1,461); Tc=np.full_like(X,9.)
    for j,z in enumerate(ZP): m=np.abs(Z-z+.25*n1)<2.35; Tc=np.where(m,np.minimum(Tc,j+np.clip((XB_-X)/(XB_-XA_),0,1.02)+.03*n1),Tc)
    Tc=np.where(X>55.2,np.minimum(Tc,np.round(np.clip((18.5-Z)/4.15,0,4))),Tc); H1=np.where(X<36.2,H,-1.495+.012*rumf(X,Z,.7,462)+.05*np.clip(rumf(X,Z,1.6,463)-.9,0,1)); at=co.data.attributes['riga']; r0=np.empty(X.size,np.float32); at.data.foreach_get('value',r0); rg=np.random.default_rng(14); P=[(rg.uniform(37.5,55.),-1.35,rg.uniform(.8,19.8)) for _ in range(120)]; C=crosta19(P,.10,.30,mat('colla_br19',c=(.60,.60,.59),r=.95)[0],15,'colla'); dx=rg.uniform(-.9,1.4,len(C)); dz=rg.uniform(-.8,.8,len(C)); dy=rg.uniform(0,.5,len(C))
    def dove(i):
        t=min(4.999,max(0.,(i-7.)/9.4)); j=int(t); u=t-j
        if u<=.74 or j==4: return j,min(1.,u/.74),0.,ZP[j]
        k=(u-.74)/.26; k=k*k*(3-2*k); return j,1-k,2.6*math.sin(math.pi*k),ZP[j]*(1-k)+ZP[j+1]*k
    def anim(f):
        i=DI(f); j,u,su,z=dove(i); t=min(4.999,max(0.,(i-7.)/9.4)); fatto=(j+(u if t-j<=.74 or j==4 else 1.)) if i>7 else -1.; k=(Tc<=fatto); co.data.vertices.foreach_set('co',(np.stack([X,-Z,np.where(k,H1,H)],-1)*K).reshape(-1,3).astype(np.float32).ravel()); at.data.foreach_set('value',np.where(k.ravel(),.12,r0).astype(np.float32)); co.data.update()
        w=1-cresce(i,.8,7.)+cresce(i,54.,60.); x=XB_+(XA_-XB_)*u; p=np.array([x,-1.50+su,z])+np.array([24,13,26])*w; M=mat19(b,d,z_,p); e_.matrix_basis=W0@Matrix(M); fu=w>.985; [setattr(o,'hide_render',fu) for o in OS]; R_.posa(g,M@T,p+GO); R_.mo.hide_render=fu
        for (o,q),a,b_,c in zip(C,dx,dz,dy):
            jj=int(np.argmin([abs(q[2]-h) for h in ZP])); uu=(XB_-q[0])/(XB_-XA_); v=min(1.,max(0.,(fatto-jj-uu)/max(.05,1-uu))) if fatto>jj+uu else 0.; o.hide_render=bool(fatto<=jj+uu); o.location=v3(q[0]+(XA_-.3+a-q[0])*v,-1.36+c*v*.8,q[2]+b_*v)
    return dict(n=79,anim=anim,camp=8,lastra=60,mobili=OS+R_.O+[co]+[o for o,_ in C],mar=.02,ricalco=False,fuori_no=('mano','scalpello_piccolo','colla'))
