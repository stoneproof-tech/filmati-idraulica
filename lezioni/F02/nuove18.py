




# ---------- conti (senza Blender) ----------
def traF2(x,y=0,z=0): M=np.eye(4); M[:3,3]=(x,y,z) if np.isscalar(x) else x; return M
def rodrF2(v):
    v=np.array(v,float); a=np.linalg.norm(v)
    if a<1e-9: return np.eye(3)
    k=v/a; Q=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); return np.eye(3)+math.sin(a)*Q+(1-math.cos(a))*Q@Q
def rotF2(ax,g,c=(0,0,0)): ax=np.array(ax,float); M=np.eye(4); M[:3,:3]=rodrF2(ax/np.linalg.norm(ax)*math.radians(g)); return traF2(*c)@M@traF2(*[-q for q in c])
def smF2(u): u=min(1.,max(0.,u)); return u*u*(3-2*u)
cresceF2=lambda q,a,b: smF2((q-a)/(b-a))
linF2=lambda q,a,b: min(1.,max(0.,(q-a)/(b-a)))
def voltaF2(a,b,u=1.):
    a,b=np.array(a,float),np.array(b,float); a/=np.linalg.norm(a); b/=np.linalg.norm(b); v=np.cross(a,b); s=np.linalg.norm(v); M=np.eye(4)
    if s>1e-9: M[:3,:3]=rodrF2(v/s*math.atan2(s,a@b)*u)
    return M
def slerpF2(A,B,u):
    R=B[:3,:3]@A[:3,:3].T; c=max(-1.,min(1.,(np.trace(R)-1)/2)); a=math.acos(c); T=np.eye(4)
    w=np.array([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]]); w=w/(2*math.sin(a))*a if 1e-6<a<math.pi-1e-4 else np.zeros(3); T[:3,:3]=rodrF2(w*u)@A[:3,:3]; T[:3,3]=A[:3,3]*(1-u)+B[:3,3]*u; return T
AZF2=lambda a,r=1.,y=0.: np.array([r*math.cos(math.radians(a)),y,-r*math.sin(math.radians(a))])
def tornF2(P,n=64,chiuso=False):
    P=np.array(P,float); t=np.arange(n)*2*math.pi/n; V=np.array([(r*math.cos(a),y,r*math.sin(a)) for r,y in P for a in t]); m=len(P); F=[(i*n+j,((i+1)%m)*n+j,((i+1)%m)*n+(j+1)%n,i*n+(j+1)%n) for i in range(m if chiuso else m-1) for j in range(n)]; return V,F
def filoF2(P,r,n=14):
    P=np.array(P,float); r=np.broadcast_to(np.array(r,float),(len(P),)); g=np.gradient(P,axis=0); g/=np.maximum(np.linalg.norm(g,axis=1),1e-9)[:,None]; up=np.cross(g[0],[0.,0.,1.]) if abs(g[0][2])<.9 else np.cross(g[0],[1.,0.,0.]); V=[]; x=np.arange(n)*2*math.pi/n
    for a,e,q in zip(P,g,r): up=up-e*up.dot(e); up/=max(np.linalg.norm(up),1e-9); w=np.cross(e,up); V.append(a+q*(np.cos(x)[:,None]*up+np.sin(x)[:,None]*w))
    m=len(P); return np.concatenate(V),[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((m-1)*n+j for j in range(n))]
def unisciF2(*L):
    V=[];F=[];k=0
    for v,f in L: V.append(np.array(v,float)); F+=[tuple(i+k for i in q) for q in f]; k+=len(v)
    return np.concatenate(V),F
def spostaF2(M,VF): return VF[0]@M[:3,:3].T+M[:3,3],VF[1]
def presaF2(nome): return [np.array(x) for x in json.load(open('/home/claude/corso/lezioni/F02/prese18.json'))[nome]]
APREF2=np.array([0,-13,-14,-6]*4+[-8,-12,0,-6,-6],float)
def correF2(G,p): p=(p%1.)*8; j=int(p)%8; return G[j]*(1-p%1)+G[(j+1)%8]*(p%1)
def chiaveMF2(c,asse,verso,gradi=0.,via=0.,entra=(0,0,0)):
    a=np.array(asse,float); a/=np.linalg.norm(a); v=np.array(verso,float); v=v-a*(v@a); v/=np.linalg.norm(v); x=-v; B=np.eye(4); B[:3,:3]=np.c_[x,a,np.cross(x,a)]; R=rotF2(a,gradi); return traF2(np.array(c,float)+(R[:3,:3]@v)*via+np.array(entra,float))@R@B
def tuboF2(r,lib,B,A=None,passo=.25,storto=2.5,gobba=(1.,.5,4.)):
    P=np.array(FX0 if A is None else A,float)*(1-lib)+np.array(B,float)*lib; k=len(P); w=np.maximum(0,(np.arange(k)-k+4)/3.)[:,None]; P=P+np.array([-passo*r*(1-lib),0,0])*w+np.array(gobba)*4*lib*(1-lib)*(np.arange(k)[:,None]/(k-1.))**2; e=P[-1]-P[-2]; e/=np.linalg.norm(e); u=min(1,lib*storto); e=np.array([1.,0,0])*(1-u)+e*u; e/=np.linalg.norm(e); c=P[-1]+e*1.05; return P,traF2(c)@voltaF2((1,0,0),e)
CDF2=np.array([63.95,72.,8.]); CSF2=(49.,42.,21.)
VERSO2=(0,-.42,.91)
FX3F2=[(58,76.7,3.6),(58,79.3,3.8),(57.2,81.2,5.0),(55.4,81.6,6.6),(53.0,80.2,8.4),(50.8,77.2,10.2),(49.2,73.4,11.8),(48.4,69.8,12.8),(48.1,66.2,13.4)]
FNF2=('mano','chiave_f02','cacciavite_taglio','pinza_becchi','calibro','secchio','tacche','sgabello','straccio','dado_flex','dado_su','flessibile_wc','dado_carico','bicchiere','acqua','guarnizione_vecchia','guarnizione_flex','retina','filtro','sabbia','membrana','membrana_g','comando_wc')
# ---------- gli attori (in Blender) ----------
if 'Mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals())
W0NF2=np.array(W0); nelF2=lambda M: Matrix(W0NF2@M@np.linalg.inv(W0NF2))
DTF2=('index-finger','middle-finger','ring-finger','pinky-finger')
def gomma_guantoF2():
    m,n=mat('guanto_gomF2',r=.40,spec=.42,sss=.12); n.su('Subsurface Radius',(.6,.34,.05)); n.su('Subsurface Scale',.05); P=n('ShaderNodeAttribute',attribute_name='riposoF2').outputs['Vector']; s=n('ShaderNodeAttribute',attribute_name='manica').outputs['Fac']
    w=n('ShaderNodeTexNoise',{'Vector':P,'Scale':7.,'Detail':3.,'Distortion':1.6}).outputs[0]; g=n('ShaderNodeTexNoise',{'Vector':P,'Scale':70.,'Detail':3.}).outputs[0]; t=n('ShaderNodeTexNoise',{'Vector':P,'Scale':110.,'Detail':3.}).outputs[0]; c=n('ShaderNodeMix',{0:w},data_type='RGBA'); c.inputs[6].default_value=(.60,.315,.006,1); c.inputs[7].default_value=(.86,.53,.022,1); st=n('ShaderNodeMix',{0:t},data_type='RGBA'); st.inputs[6].default_value=(.030,.054,.105,1); st.inputs[7].default_value=(.048,.086,.168,1)
    k=n('ShaderNodeMapRange',{'Value':s,'From Min':.50,'From Max':.505}).outputs[0]; x=n('ShaderNodeMix',{0:k},data_type='RGBA'); n.t.links.new(c.outputs[2],x.inputs[6]); n.t.links.new(st.outputs[2],x.inputs[7]); n.su('Base Color',x.outputs[2]); r=n('ShaderNodeMix',{0:k,2:.40,3:.90},data_type='FLOAT'); n.su('Roughness',r.outputs[0]); b0=n('ShaderNodeBump',{'Height':w,'Strength':.34,'Distance':.05}); b1=n('ShaderNodeBump',{'Height':g,'Strength':.10,'Distance':.006,'Normal':b0.outputs[0]}); n.su('Normal',b1.outputs[0]); return m
class ManoGF2(Mano):
    LU=(.5,1.6,3.0,4.6,6.4,8.4,10.4,12.0,12.55,12.7,14.,17.,21.,27.,35.,46.); GO=(1.03,1.0,1.02,1.07,1.15,1.25,1.34,1.44,1.40,1.14,1.18,1.25,1.33,1.43,1.54,1.66)
    def __init__(s,lato='right',**k):
        super().__init__(lato,**k); me=s.mo.data; n=len(s.S.V); m=len(s.orlo); me.attributes['manica'].data.foreach_set('value',np.r_[np.zeros(n),np.repeat(np.where(np.arange(s.anelli)<9,.2,1.),m)].astype(np.float32)); me.materials.clear(); me.materials.append(gomma_guantoF2()); s.piega_braccio=None; s.scrivi({},np.diag([s.k,s.k,s.k,1.])); V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); me.attributes.new('riposoF2','FLOAT_VECTOR','POINT').data.foreach_set('vector',V)
    def scrivi(s,R,T):
        S=s.S; M=S.posa(R); V=S.pelle(M)*100; F=S.F; N=np.zeros_like(V); a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*s.seg; [np.add.at(N,F[:,i],a) for i in range(3)]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; V=V+N*.12; o=V[s.orlo]; c=o.mean(0); ax=np.array([0,1.,0]); d=o-c; d=d-np.outer(d@ax,ax); L=[V]; b_=s.piega_braccio
        if b_ is not None: q_=np.linalg.inv(np.array(T)[:3,:3]/s.k)@np.array(b_,float); q_/=np.linalg.norm(q_)
        p_=c.copy(); u0_=0.
        for q,g in zip(s.LU,s.GO):
            h=0. if b_ is None else min(1.,max(0.,(q-1.)/9.)); v_=ax*(1-h)+(q_*h if b_ is not None else 0); v_=v_/np.linalg.norm(v_); p_=p_+v_*(q-u0_); u0_=q; th=np.linspace(0,2*math.pi,len(d),endpoint=False); w=0. if q<3.5 else .30 if q<12.6 else 1.; on=np.ones(len(d))+w*(.055*np.sin(3*th+q*1.9)+.035*np.sin(5*th-q*2.7+1.)+.02*np.sin(8*th+q)); dd=d*g*on[:,None]; dd=dd-np.outer(dd@v_,v_); L.append(p_+dd+np.outer(.22*w*np.sin(2*th+q*1.3),v_))
        W=np.concatenate(L); W=(np.c_[W,np.ones(len(W))]@np.array(T).T)[:,:3]; s.mo.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); s.mo.data.update(); s.M=M; return M
def piegheF2(g):
    R={}
    for i,f in enumerate(DTF2): a,b,c,d=g[4*i:4*i+4]; R[f+'-phalanx-proximal']=rot4('y',a)@rot4('x',-b); R[f+'-phalanx-intermediate']=rot4('x',-c); R[f+'-phalanx-distal']=rot4('x',-d)
    y,x,z,c,d=g[16:21]; R['thumb-metacarpal']=rot4('y',y)@rot4('x',-x)@rot4('z',z); R['thumb-phalanx-proximal']=rot4('x',-c); R['thumb-phalanx-distal']=rot4('x',-d); return R
class ManF2:
    def __init__(s,lato,manica=34.): s.H=ManoGF2(lato,k=K); s.O=s.H.O; s.mo=s.H.mo; s.dx=lato=='right'; s.manica=manica; s.gia=None
    def posa(s,g,T,go):
        T=np.array(T,float); g=np.round(np.array(g,float),2); p=T[:3,:3]@np.array([3.9*(1 if s.dx else -1),5.6,.9])+T[:3,3]; b=np.array(go,float)-p; b=np.round(T[:3,:3].T@(b/np.linalg.norm(b)),2); k=(tuple(g),tuple(b)); s.via(False)
        if k!=s.gia:
            s.H.piega_braccio=tuple(b); s.H.scrivi(piegheF2(g),np.diag([K,K,K,1.])); s.gia=k; me=s.mo.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); m=len(s.H.orlo); a,b=V[-2*m:-m].mean(0),V[-m:].mean(0); V[-m:]+=(b-a)/np.linalg.norm(b-a)*s.manica*K; me.vertices.foreach_set('co',V.ravel()); me.update()
        s.mo.matrix_world=Matrix(W0NF2@T@np.diag([1/K,1/K,1/K,1.]))
    def via(s,si=True): s.mo.hide_render=bool(si)
class NuovoF2:
    def __init__(s,nome,VF,m,M=None,ang=35):
        V,F=VF; o=oggetto(nome,[tuple(map(float,q)) for q in V],F,m); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.set_sharp_from_angle(angle=math.radians(ang)); o['nome']=nome; s.o=o; s.O=[o]; s.metti(np.eye(4) if M is None else M)
    def metti(s,M): s.o.matrix_basis=Matrix(W0NF2@np.array(M,float))
    def forma(s,V): s.o.data.vertices.foreach_set('co',np.array(V,np.float32).ravel()); s.o.data.update()
    def via(s,si=True): s.o.hide_render=bool(si)
class AttrezzoF2:
    def __init__(s,t,fa=None): s.A,s.u=(fa or attrezzo)(t) if fa is None else fa(); s.O=s.A.oggetti('a.'+t)
    def metti(s,M): s.u.matrix_basis=Matrix(W0NF2@np.array(M,float))
    def via(s,si=True): [setattr(o,'hide_render',bool(si)) for o in s.O]
class PezzoF2:
    def __init__(s,Z,n): s.Z,s.n=Z,n; Z.libera(n); s.O=Z.oggetti(n)
    def metti(s,M): s.Z.metti(s.n,Matrix(np.array(M,float))@s.Z.MW[s.n])
    def via(s,si=True): [setattr(o,'hide_render',bool(si)) for o in s.O]
class TuboF2(Fless2):
    def metti(s,r,lib,B=None,**k): P,s.Q=tuboF2(r,lib,FX2 if B is None else B,**k); s.linea(P,s.Q@rotF2((-1,0,0),r*360)); return s.Q
    def linea(s,P,M): s.t.posa([tuple(map(float,p)) for p in P]); s.d.matrix_basis=W0@Matrix(np.array(M,float))@Matrix.Rotation(-math.pi/2,4,'Z')@Matrix.Translation(-s.c0)@s.M0
    def via(s,si=True): [setattr(o,'hide_render',bool(si)) for o in s.o]
    @property
    def O(s): return s.o
class ChiaveF2:
    def __init__(s,af=2.08):
        s.A,s.u=attrezzo('chiave_rullino'); t=list(s.A.oggetti('a.chiave_rullino')); s.O=[o for o in t if not o.name.endswith('.003')]; [bpy.data.objects.remove(o) for o in t if o not in s.O]; s.f=s.O[0]; s.b=s.f.matrix_basis.copy(); s.e=[]; dd=max(0.,4.12-af*1.04); big=max(1.,af*1.04/4.12)
        for o in s.O: o.matrix_basis=Matrix.Scale(big,4)@Matrix.Translation((0,0,dd/2-(dd if o.name.endswith('.001') else 0.)))@o.matrix_basis; o['nome']='chiave_f02'
        for fine in ('.001','.002'): o=next(q for q in s.O if q.name.endswith(fine)); e=bpy.data.objects.new('perno_ch',None); bpy.context.scene.collection.objects.link(e); e.parent=s.u; e.matrix_parent_inverse=Matrix.Identity(4); o.parent=e; s.e.append(e)
    def metti(s,M,k=0.):
        s.u.matrix_basis=Matrix(W0NF2@np.array(M,float)); J=s.f.matrix_basis@s.b.inverted(); I=J.inverted(); T=Matrix.Translation((-3.26,0,0)); s.e[0].matrix_basis=J@Matrix.Translation((0,0,k))@I; s.e[1].matrix_basis=J@T@Matrix.Rotation(k/.22*2*math.pi,4,'Z')@T.inverted()@I
    def via(s,si=True): [setattr(o,'hide_render',bool(si)) for o in s.O]
def scenaF2(cam,secchio_=True,togli=(),**k):
    Z,_=bagno_wc(cam,coperchio=False,pulsante=False,togli=togli,**k); senza_acqua(Z); Z.muovi('arresto_wc.comando',giri=-.25); Z.S=secchioF2() if secchio_ else None; return Z
def numeroF2(t,h=1.7):
    k=bpy.data.curves.new('num','FONT'); k.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf',check_existing=True); k.body=t; k.size=h; k.align_x='CENTER'; k.align_y='CENTER'; k.extrude=.02; q=bpy.data.objects.new('num',k); bpy.context.scene.collection.objects.link(q); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get())); V=np.array([v.co[:] for v in me.vertices]); F=[tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(q); return V,F
class PinzaF2:
    def __init__(s): s.A,s.u=attrezzo('pinza_becchi'); s.O=s.A.oggetti('a.pinza_becchi'); s.b=[(o,o.matrix_basis.copy(),0 if o.name.split('.')[-1] in ('006','007') else -1 if o.name.split('.')[-1] in ('003','004','005') else 1) for o in s.O]
    def metti(s,M,ap=0.): s.u.matrix_basis=Matrix(W0NF2@np.array(M,float)); P=Matrix.Translation((0,6.2,0)); [setattr(o,'matrix_basis',P@Matrix.Rotation(math.radians(-ap*k),4,'Z')@P.inverted()@b) for o,b,k in s.b]
    def via(s,si=True): [setattr(o,'hide_render',bool(si)) for o in s.O]
class CalibroF2:
    MO=('002','005','006','008','009','010')
    def __init__(s,V_): s.A,s.u=attrezzo('calibro'); s.O=s.A.oggetti('a.calibro'); [setattr(o,'hide_render',True) for o in s.O if o.name.endswith('.007')]; s.O=[o for o in s.O if not o.name.endswith('.007')]; s.b=[(o,o.matrix_basis.copy()) for o in s.O if o.name.split('.')[-1] in s.MO]; m=mF2('cifre_f2',c=(.012,.013,.012),r=.5); s.N={v:NuovoF2('calibro',numeroF2('%.1f'%v,.82),m) for v in V_}; s.O=s.O+[n.o for n in s.N.values()]
    def metti(s,M,d=0.,v=None): s.u.matrix_basis=Matrix(W0NF2@np.array(M,float)); [setattr(o,'matrix_basis',Matrix.Translation((-d,0,0))@b) for o,b in s.b]; [(n.metti(np.array(M,float)@traF2(3.95-d,.735,-2.64)@rotF2((1,0,0),-90)),n.via(k!=v)) for k,n in s.N.items()]
    def via(s,si=True): [setattr(o,'hide_render',bool(si)) for o in s.O]
class SpazzF2:
    def __init__(s): s.u,s.O=spazzolino()
    def metti(s,M): s.u.matrix_basis=nelF2(M)
    def via(s,si=True): [setattr(o,'hide_render',bool(si)) for o in s.O]
def scenaLivF2(cam,y):
    Z,_=bagno_wc(cam,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); C.livello(y); P=Z.P['wc.carico']; bpy.context.view_layer.update(); W_=P.matrix_world.copy()
    def mossa(g,d,w): Z.muovi('wc.vite_livello',giri=g); Z.muovi('wc.galleggiante',su=(0,-w,0)); Z.fermo.matrix_basis=W_.inverted()@Matrix.Translation((0,0,-d*K))@W_@Z.fermo0
    return Z,C,mossa,[Z.fermo,C.F.o,C.o]+Z.oggetti('wc.vite_livello','wc.galleggiante')
def scenaCF2(cam): return bagno_wc(cam)[0]
def stringi_vasoF2(Z):
    bpy.context.view_layer.update(); I=np.linalg.inv(W0NF2)
    for o in [q for q in bpy.data.objects if q.type=='MESH' and q.get('nome')=='vaso']:
        o.data=o.data.copy(); M=I@np.array(o.matrix_world); V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); C=np.c_[V.reshape(-1,3),np.ones(len(V)//3)]@M.T; k=np.clip((C[:,2]-17)/9.,0,1); k=k*k*(3-2*k); C[:,0]=85+(C[:,0]-85)*(.56+.44*k); o.data.vertices.foreach_set('co',(C@np.linalg.inv(M).T)[:,:3].astype(np.float32).ravel()); o.data.update()
def bancoF2(cam): banco_panno(cam)
def nascondiF2(Z,n,p):
    bpy.context.view_layer.update(); I=np.linalg.inv(W0NF2)
    for o in Z.oggetti(n):
        q=(I@np.array(o.matrix_world))@np.r_[np.array([v[:] for v in o.bound_box]).mean(0),1.]
        if np.linalg.norm(q[:3]-np.array(p))<.7: o.hide_render=True; o['nome']='x_'
class DadoSuF2:
    def __init__(s,Z,Fl): s.o=next(o for o in Z.oggetti('flex_wc') if o.type=='MESH' and 'dado' in o.name and o is not Fl.d); s.o['nome']='dado_su'; bpy.context.view_layer.update(); s.M0=s.o.matrix_world.copy(); s.O=[s.o]
    def metti(s,M): s.o.matrix_world=nelF2(np.array(M,float))@s.M0
    def via(s,si=True): s.o.hide_render=bool(si)
class SecchioF2:
    def __init__(s,c,sgab): s.s=secchio('#3d79a8'); s.s.rotation_euler=(0,0,.9); s.O=[s.s]+list(s.s.children_recursive); s.sg=sgabello(c) if sgab else None; s.metti(c)
    def metti(s,c): s.s.location=v3(*[float(q) for q in c])
    def via(s,si=True): [setattr(o,'hide_render',bool(si)) for o in s.O]
def straccioMF2(): return cotone_bagnato()
mF2=lambda nome,**k: mat(nome,**k)[0]
def acquaF2(nome='acqua',sporca=.25,tinta=(.90,.94,.96)): return acqua(sporca=sporca,nome='a_'+nome,tinta=tinta)

def tacche_secchioF2(az=66.):
    L=[]
    for i,h in enumerate((4.1,7.35,10.35,13.15,15.8)):
        r=9.25+(h-.6)*.124-.02; L.append(filoF2([AZF2(a,r,h) for a in np.linspace(az-15,az+15,15)],.16,8)); n=AZF2(az-23,1.); L.append(spostaF2(np.array([[-n[2],0,-n[0],AZF2(az-23,r-.05)[0]],[0,1,0,h],[n[0],0,-n[2],AZF2(az-23,r-.05)[2]],[0,0,0,1]],float),numeroF2(str(i+1),3.0)))
    return unisciF2(*L)
class secchioF2:
    def __init__(s,c=CSF2,sgab=True,az=66.): s.a=SecchioF2(c,sgab); s.t=NuovoF2('tacche',tacche_secchioF2(az),mF2('tacche',c=(.90,.90,.88),r=.5)); s.O=s.a.O+s.t.O; s.metti(c)
    def metti(s,c): s.a.metti(c); s.t.metti(traF2(*c))
    def via(s,si=True): [setattr(o,'hide_render',bool(si)) for o in s.O if hasattr(o,'hide_render')]; s.a.via(si); s.t.via(si)
GOVF2=np.array([88.,108.,54.])
GODF2=np.array([24.,100.,50.])
VMF2=lambda h: rotF2((-1,0,0),h)[:3,:3]@np.array([0,-.42,.9075])
def corseF2(q,t):
    a,b=cresceF2(q,t,t+8),cresceF2(q,t+15,t+27); return (30*a+60*b)/360,24.8+30*a-60*cresceF2(q,t+10,t+13.4)+60*b,4.6*(cresceF2(q,t+7.8,t+10.6)-cresceF2(q,t+12.6,t+15.2))
def rotellaF2(q,t,n=4,d=4.):
    k=min(n-1,max(0,int((q-t)/d))); u=(q-t-k*d)/d
    if q<t: return .5,0.,0.
    if q>=t+n*d: return .5*(1-cresceF2(q,t+n*d,t+n*d+2))*0+.5,0.,float(n)
    a=cresceF2(u,.0,.62); b=cresceF2(u,.62,1.); return (a*(1-b),math.sin(math.pi*b)*(1. if k<n-1 else .0),k+a) if k<n-1 else (a*(1-.5*b),0.,k+a)
def impugnaF2(L,h,V=(0,0,0),poll=.5,su=0.,c=CDF2):
    g,T=presaF2('rotella'); P=presaF2('rotella_pollice')[0]; a=P[0]*(1-2*poll)+P[1]*2*poll if poll<.5 else P[1]*(2-2*poll)+P[2]*(2*poll-1); V=np.array(V,float)+np.array(c)-CDF2; d=h-24.8
    e=np.array([32.,104.,56.])-CDF2; L.posa(a*(1-su)+P[3]*su,traF2(V)@rotF2((-1,0,0),d,CDF2)@T,CDF2+V+rotF2((-1,0,0),d*.45)[:3,:3]@e)
@ripresa
def f02_stacca():

    Z=scenaF2(CAMSF2); Fl=TuboF2(Z); C=ChiaveF2(); R_,L=ManF2('right'),ManF2('left'); gv,Tv=presaF2('valvola2'); g,T=presaF2('dado4'); G=presaF2('dado4_passi')[0]; st=NuovoF2('straccio',straccioF2(),straccioMF2(),ang=80)
    def anim(f):
        q=f/PASSO; fermo=q>139.5; r0,h,s=corseF2(q,28); r=0. if fermo else r0+3.8*linF2(q,70,120); lib=0. if fermo else cresceF2(q,120,135); Q=Fl.metti(r,lib,FX2)
        k=1. if q<139.6 else cresceF2(q,141,150); V=np.array([13.,31.,20.])*(1-k); s1=1. if q<139.6 else cresceF2(q,149,153); R_.posa(gv+APREF2*.45*(1-s1),traF2(V)@Tv,GOVF2+V); R_.via(139.6<q<140.9)
        a=1-cresceF2(q,0,8.6); po,su,n=rotellaF2(q,9); s+=5.*cresceF2(q,55,58.6); E=np.array([-5.,-7.,30.])*a+VMF2(h)*s+np.array([-6.,-20.,26.])*cresceF2(q,57.6,63); c=CDF2-np.array([.25*min(r,.25),0,0]); C.metti(chiaveMF2(c,(-1,0,0),VERSO2,h,entra=E),.26*(1-n/4.)+.12*cresceF2(q,54.8,56)); C.via(q>62.9 or q<.1)
        if q<63.2: impugnaF2(L,h,E,po,su,c); L.via(q>62.9 or q<.1)
        else:
            V=np.array([-20.,-3.,26.])*(1-cresceF2(q,63.5,68.5))+np.array([-22.,14.,16.])*cresceF2(q,135,139); w=cresceF2(q,70,71.5)*(1-cresceF2(q,119,120.5)); ap=min(1.,(1-cresceF2(q,68,70))+cresceF2(q,134,136)); W_=np.eye(4); W_[:3,:3]=voltaF2((1,0,0),Q[:3,0],.30)[:3,:3]; M=traF2(Q[:3,3])@W_@traF2(-CDF2)
            L.posa(g*(1-w)+correF2(G,(r-.25)*360/142.4)*w+APREF2*.6*ap,traF2(V)@M@T,GODF2+V+np.array([-8.,-4.,4.])*lib); L.via(q>138.8)
        st.via(not 139.6<q<140.4)
    def mob(f): q=f/PASSO; return C.O+Fl.O+L.O+st.O+(R_.O if q<.5 or q>138.4 else [])
    return dict(n=192,anim=anim,camp=8,lastra=44,mobili=mob,mar=.03,ricalco=False,fuori_no=FNF2)
CAMSF2=((48,122,56),(64.9,73.4,9.4),58,8,(64,72,9))
def straccioF2(x0=62.3,x1=65.75,seme=4):
    nu,nv=170,56; u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(-1,1,nv),indexing='ij'); th=u*2*math.pi*1.72+.9; x=(x0+x1)/2+v*(x1-x0)/2*(1+.05*np.sin(4*th))+.07*np.sin(2*th+v*3); rampa=lambda a,b: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); sotto=.70+.60*rampa(62.6,63.05)+.34*rampa(64.45,64.8)
    w=.16*np.sin(3.1*th+v*2.)*(.4+.6*np.abs(v))+.12*np.sin(5.3*th-v*4.+1.)+.10*np.cos(6.6*v+th*.7)+.05*np.sin(11*th+v*7.); r=sotto+.07+.50*u+.42*(w+.40)
    k=np.clip((u-.86)/.14,0,1)**1.4; y=72+r*np.sin(th); z=8+r*np.cos(th); y=y*(1-k)+(y-2.6*k-.5)*k; return np.c_[x.ravel(),y.ravel(),z.ravel()],[(i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]
@ripresa
def f02_fuori():

    Z=scenaF2(CAMSF2); Fl=TuboF2(Z); Fl.metti(3.7,1.,FX3F2); D=PezzoF2(Z,'wc.dado_carico'); C=ChiaveF2(2.6); R_,L=ManF2('right'),ManF2('left'); gv,Tv=presaF2('valvola2'); g,T=presaF2('bianco4'); G=presaF2('bianco4_passi')[0]; c0=np.array([65.4,72.,8.])
    def anim(f):
        q=f/PASSO; r0,h,s=corseF2(q,8); r=r0+.55*linF2(q,47,55) if q<55.5 else 3.0+.75*linF2(q,56,66); x=.25*r+1.9*cresceF2(q,66,70.5); z=1.6*cresceF2(q,68.5,72); D.metti(traF2(-x,0,z)@rotF2((-1,0,0),r*360,c0)); R_.posa(gv,Tv,GOVF2)
        a=1-cresceF2(q,0,7.4); s+=5.*cresceF2(q,35,38.4); E=np.array([-5.,-7.,30.])*a+VMF2(h)*s+np.array([-6.,-20.,26.])*cresceF2(q,37.4,42); c=c0-np.array([.2+.25*min(r,.25),0,0]); C.metti(chiaveMF2(c,(-1,0,0),VERSO2,h,entra=E),.04+.12*cresceF2(q,34.8,36)); C.via(q>41.9 or q<.1)
        if q<42.2: impugnaF2(L,h,E,.5,0.,c); L.via(q>41.9 or q<.1)
        else: e=1-cresceF2(q,42.3,46.5); w=cresceF2(q,47,48)*(1-cresceF2(q,65,66.5)); V=np.array([-20.,-3.,26.])*e+np.array([-x,0,z]); L.posa(g*(1-w)+correF2(G,r*360/142.4)*w+APREF2*.6*(1-cresceF2(q,45.5,47)),traF2(V)@T,GODF2+V)
    return dict(n=91,anim=anim,camp=8,lastra=44,mobili=lambda f: C.O+D.O+L.O,mar=.03,ricalco=False,fuori_no=FNF2)
def esceF2(q,a,b,v,poi): u=a+(b-a)*.42; return np.array(v,float)*5.5*cresceF2(q,a,u+1)+np.array(poi,float)*cresceF2(q,u,b)
CAMBF2=((34,121,62),(57.5,75.5,8.0),56,8,(58,75,6)); C0F2=np.array([58.,76.3,3.6]); CMF2=(52.2,42.,13.8)
FX4F2=np.array([(58,76.7,3.6),(57.95,79.3,3.5),(57.2,81.6,3.2),(55.6,82.6,2.8),(53.7,81.8,2.5),(52.2,79.4,2.3),(51.4,76.2,2.2),(51.0,72.8,2.1),(50.9,69.6,2.1)])
rinF2=lambda h: 9.25+max(0.,h-.6)*.124
def zampilloF2(x,z,y0,y1,r,q,c=CMF2,n=26,testa=1.,coda=0.,fase=0.):
    u=np.linspace(coda,max(testa,coda+.01),n); y=y0+(y1-y0)*u**1.5; d=np.hypot(x-c[0],z-c[2])+1e-9; k=np.array([min(d,rinF2(max(0.,a-c[1]))-.18) if a<c[1]+26 else d for a in y])/d; w=.05*np.sin(y*1.7+q*2.1+fase)*u; rr=r*(1.-.42*u)*(1+.16*np.sin(y*1.3+q*2.9+fase*2)); return filoF2(np.c_[c[0]+(x-c[0])*k+w,y,c[2]+(z-c[2])*k-w],np.maximum(rr,.02),10)[0]
def bicchiereF2(M): return NuovoF2('bicchiere',tornF2([(2.88,0),(3.0,0),(2.98,.55),(2.36,10.25),(2.2,10.45),(.01,10.45),(.01,10.30),(2.1,10.30),(2.88,0)],64),mF2('plastica_bic',c=(.72,.85,.92),r=.22,tr=.55,ior=1.12),M)
@ripresa
def f02_bicchiere():

    Z=scenaF2(CAMBF2,False); Fl=TuboF2(Z); D=DadoSuF2(Z,Fl); C=ChiaveF2(); A_=AttrezzoF2('cacciavite_taglio'); L,R_=ManF2('left'),ManF2('right'); S=secchioF2(CMF2); gr,Tr=presaF2('rubinetto'); gm,Tm=presaF2('manicoY'); gs,Ts=presaF2('sopra'); G=presaF2('sopra_passi')[0]; gb,Tb=presaF2('bicchiere'); gc,Tc=presaF2('cacciavite')
    B=bicchiereF2(traF2(58,74.95,3.6)); ma=acquaF2('getto'); FI=[(AZF2(a,2.86),k) for k,a in enumerate((172.,200.,228.,248.,302.))]; W=[NuovoF2('acqua',filoF2(np.c_[np.zeros(26),np.linspace(1,0,26),np.zeros(26)],.1,10),ma,ang=180) for _ in FI]; P=NuovoF2('acqua',tornF2([(.98,0),(.001,0)],48),acquaF2('pelo',sporca=.10))
    def anim(f):
        q=f/PASSO; uno=q<50.5; r=.2*cresceF2(q,10,17)+.55*linF2(q,26,34) if q<34.5 else 3.2+.6*linF2(q,35,43); U=cresceF2(q,43.3,50); V=np.array([-1.5*U,.25*r+7.*U,8.*U]); D.metti(traF2(V)@rotF2((0,1,0),r*360,C0F2)); H=FX4F2+V*np.linspace(1,.75,9)[:,None]; e=H[-1]-H[-2]; e/=np.linalg.norm(e); Fl.linea(H,traF2(H[-1]+e*1.05)@voltaF2((1,0,0),e)); D.via(not uno); Fl.via(not uno)
        h=-150+72*cresceF2(q,10,17); E=AZF2(h)*5.*(1-cresceF2(q,3.5,7.5))+np.array([30.,12.,26.])*(1-cresceF2(q,.6,6.2))+esceF2(q,17.2,21,AZF2(h),(36.,17.,28.))+np.array([0,.05*min(1.,r/.2),0]); C.metti(chiaveMF2(C0F2,(0,1,0),(1,0,0),h,entra=E),.04+.12*cresceF2(q,16.8,18)); C.via(q<.8 or q>20.9)
        if uno:
            v=np.array([-15.,-17.,14.])*(1-cresceF2(q,0,5.5)); L.posa(gr+APREF2*.6*(1-cresceF2(q,4,6.5)),traF2(v)@Tr,np.array([30.,60.,46.])+v)
            if q<21.2: R_.posa(gm,traF2(E)@rotF2((0,1,0),h,C0F2)@Tm,np.array([80.,92.,58.])+E); R_.via(q<.8 or q>20.9)
            else: k=1-cresceF2(q,21.3,25.5); w=cresceF2(q,26,27)*(1-cresceF2(q,42,43.5)); R_.posa(gs*(1-w)+correF2(G,r*360/142.4)*w+APREF2*.6*(1-cresceF2(q,24.5,26.5)),traF2(np.array([22.,10.,18.])*k+V)@Ts,np.array([92.,102.,30.])+np.array([22.,10.,18.])*k+V)
        else:
            v=np.array([-3.,9.,5.])*(1-cresceF2(q,51,57)); B.metti(traF2(v+np.array([58.,74.95,3.6]))); L.posa(gb,traF2(v)@Tb,np.array([28.,112.,44.])+v)
            k=1-cresceF2(q,51,58); ap=cresceF2(q,59,66)-cresceF2(q,76,83); v=np.array([3.,-1.,17.])*k; M=traF2(v)@rotF2((0,0,1),90*ap,(58,72,0)); A_.metti(M@np.array([[1,0,0,58],[0,0,-1,72],[0,1,0,5.75],[0,0,0,1]],float)); R_.posa(gc,traF2(v)@rotF2((0,0,1),-25+90*ap,(58,72,0))@Tc,np.array([86.,74.,62.])+v); Z.muovi('arresto_wc.comando',giri=-.25+.25*ap)
        if uno: Z.muovi('arresto_wc.comando',giri=-.25)
        [x.via(uno) for x in (B,A_,P)+tuple(W)]; S.via(uno); acc=cresceF2(q,60.5,64)*(1-.85*cresceF2(q,78,83)); y=42+1.2+3.4*linF2(q,62,84); P.metti(traF2(CMF2[0],y,CMF2[2])@np.diag([rinF2(y-42),1,rinF2(y-42),1])); P.via(uno or q<61)
        for (p,k),w in zip(FI,W): w.forma(zampilloF2(58+p[0],3.6+p[2],75.0,y,(.34,.42,.40,.36,.30)[k]*(.25+.75*acc),q,testa=linF2(q,60.5+.3*k,62.6+.3*k),coda=linF2(q,81.6+.2*k,83.8),fase=k*1.7)); w.via(uno or q<60.6+.3*k or q>83.6)
    return dict(n=111,anim=anim,camp=10,lastra=44,mobili=lambda f: C.O+D.O+Fl.O+A_.O+L.O+R_.O+S.O+B.O+P.O+sum([w.O for w in W],[]),mar=.03,ricalco=False,fuori_no=FNF2)
XF2=np.array([[0,1.,0,0],[-1.,0,0,0],[0,0,1.,0],[0,0,0,1.]])
def filtroF2():
    L=[tornF2([(.50,-.16),(.84,-.16),(.88,-.12),(.88,-.03),(.85,0),(.62,0),(.60,.10),(.50,.10)],56,True),tornF2([(.001,1.36),(.54,1.36),(.58,1.40),(.58,1.46),(.50,1.52),(.001,1.52)],40)]
    for i in range(26): a=2*math.pi*i/26; L.append(filoF2([(.555*math.cos(a),.05,.555*math.sin(a)),(.555*math.cos(a),1.40,.555*math.sin(a))],.018,6))
    for y in np.linspace(.17,1.29,13): L.append(tornF2([(.555+.016*math.cos(t),y+.016*math.sin(t)) for t in np.arange(5)*2*math.pi/5],40,True))
    return spostaF2(XF2,unisciF2(*L))
def sabbiaF2(n,seme,zona):
    rg=np.random.default_rng(seme); L=[]; O_=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float); T_=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]
    for _ in range(n): L.append(((O_*rg.uniform(.6,1.2,(6,1)))@rodrF2(rg.normal(0,1.5,3)).T*rg.uniform(.034,.074)+np.array(zona(rg)),T_))
    return unisciF2(*L)
def pinzaMF2(p,d,apre):
    d=np.array(d,float); d/=np.linalg.norm(d); x=np.array(apre,float); x=x-d*(x@d); x/=np.linalg.norm(x); M=np.eye(4); M[:3,:3]=np.c_[x,d,np.cross(x,d)]; M[:3,3]=p; return M
CAMFF2=((43,83,38),(60.7,72.9,8.5),76,10,(62.5,72,8.5)); DPF2=(-.93,.36,.04)
@ripresa
def f02_filtro():

    Z=scenaF2(CAMFF2,False); Fl=TuboF2(Z); e=FX4F2[-1]-FX4F2[-2]; e/=np.linalg.norm(e); Fl.linea(FX4F2,traF2(FX4F2[-1]+e*1.05)@voltaF2((1,0,0),e)); F=NuovoF2('filtro',filtroF2(),mF2('plast_f18',c=(.76,.77,.74),r=.35)); FS=NuovoF2('filtro',filtroF2(),mF2('plast_s18',c=(.60,.555,.45),r=.6)); giro_=lambda g,r: np.array([math.cos(a:=g.uniform(0,6.28)),math.sin(a)])*r
    S=[NuovoF2('sabbia',sabbiaF2(150,3,lambda g: (g.uniform(.10,1.36),)+tuple(giro_(g,g.uniform(.565,.60)))),mF2('sabbia18',c=(.47,.30,.135),r=.85),ang=1),NuovoF2('sabbia',sabbiaF2(95,5,lambda g: (g.uniform(.10,1.36),)+tuple(giro_(g,g.uniform(.565,.60)))),mF2('calcare18',c=(.68,.63,.54),r=.85),ang=1),NuovoF2('sabbia',sabbiaF2(34,8,lambda g: (g.uniform(-.185,-.165),)+tuple(giro_(g,g.uniform(.54,.80)))),mF2('sabbia19',c=(.47,.30,.135),r=.85),ang=1)]
    P=PinzaF2(); L=ManF2('left'); g,T=presaF2('pinza'); b0=np.array([63.70,72.,8.])
    GOPF2=np.linalg.inv(pinzaMF2(b0+np.array([-.03,.69,.06]),DPF2,(0,1,.05)))@np.array([26.,98.,34.,1.])
    def anim(f):
        q=f/PASSO; uno=q<40.5; t=3.6*cresceF2(q,12,27) if uno else 3.6*(1-cresceF2(q,43,60)); w=cresceF2(q,28,38) if uno else 0.; W_=traF2(-t-1.5*w,.9*w,4.2*w); tr=W_@rotF2((0,1,0),-20*w,b0)@rotF2((0,0,1),8*w,b0); F.metti(tr@traF2(*b0)); F.via(uno); [s.metti(tr@traF2(*b0)) for s in S+[FS]]; [s.via(not uno) for s in S+[FS]]
        k=(1-cresceF2(q,0,8)) if uno else cresceF2(q,65,74); ap=.8+2.4*(1-cresceF2(q,8,11) if uno else cresceF2(q,61,64)); V=np.array([-13.,8.5,3.])*k+np.array([-1.6,.5,.1])*((1-cresceF2(q,5,8.5)) if uno else cresceF2(q,63.5,66)); M=traF2(V)@tr@pinzaMF2(b0+np.array([-.03,.69,.06]),DPF2,(0,1,.05)); P.metti(M,ap); P.via(uno and q<.3)
        L.posa(g,M@T,(M@GOPF2)[:3]); L.via(uno and q<.3)
    return dict(n=94,anim=anim,camp=10,lastra=48,mobili=F.O+FS.O+P.O+L.O+S[0].O+S[1].O+S[2].O,mar=.03,fuori_no=FNF2)
membranaF2=lambda: spostaF2(XF2,tornF2([(.001,-.17),(.10,-.17),(.12,-.24),(.90,-.24),(.96,-.21),(.97,-.12),(.96,-.02),(.92,0),(.84,0),(.78,-.05),(.40,-.07),(.27,-.03),(.23,.05),(.21,.36),(.17,.40),(.045,.40),(.035,.36),(.035,.10),(.001,.10)],56))
CAMMF2=((101,97,31),(72.2,72.8,8.4),82,9,(71.5,72,8)); BMF2=np.array([71.3,72.,8.]); GOMF2=np.array([96.,110.,40.])
def filettoxF2(x0,x1,r,h=.07,p=.25,n=56):
    L=[(r-h,x0)]; x=x0+.04
    while x<x1-.05: L+=[(r-h,x),(r,x+p*.35),(r,x+p*.5),(r-h,x+p*.85)]; x+=p
    return L+[(r-h,x1)]
@ripresa
def f02_membrana():

    Z=scenaF2(CAMMF2,False); nascondiF2(Z,'wc.carico',(69.,72.,8.)); nascondiF2(Z,'wc.carico',(70.5,60.5,8.)); bi=mF2('plastica_v18',c=(.84,.82,.77),r=.38); ve=mF2('verde_v18',c=(.03,.25,.07),r=.42); A=PezzoF2(Z,'wc.membrana'); B0=traF2(*BMF2)
    NuovoF2('carico',spostaF2(XF2,tornF2([(.001,-4.55),(1.58,-4.55),(1.7,-4.43),(1.7,-.66),(1.62,-.56),(1.14,-.56)]+filettoxF2(-.54,-.10,1.19)+[(1.10,-.08),(.99,-.08),(.98,-.12),(.98,-.25),(.72,-.25),(.70,-.29),(.70,-.62),(.001,-.62)],64)),bi,B0); NuovoF2('carico',tornF2([(.001,49.5),(1.1,49.5),(1.1,70.42),(1.05,70.47),(.001,70.47)],48),bi,traF2(70.5,0,8)); NuovoF2('ugello',spostaF2(XF2,tornF2([(.34,-.62),(.30,-.34),(.24,-.28),(.12,-.28),(.10,-.34),(.10,-.60),(.001,-.60)],32)),bi,B0)
    M_=NuovoF2('membrana_g',membranaF2(),mF2('gomma_m18',c=(.045,.045,.05),r=.55)); G_=NuovoF2('membrana',spostaF2(XF2,tornF2([(1.45,-.50),(1.45,.02),(1.22,.02),(1.22,-.50)],64,True)),ve)
    L,R_=ManF2('left'),ManF2('right'); g1,T1=presaF2('testa_dx'); P1=presaF2('testa_dx_passi')[0]; g2,T2=presaF2('gommino_dx'); g0,T0=presaF2('tiene_corpo'); L.posa(g0,T0,np.array([42.,110.,42.]))
    def anim(f):
        q=f/PASSO; r=1.5*linF2(q,6,26); x=.25*r+.2*cresceF2(q,26,29); u=cresceF2(q,28.5,36); D=np.array([x+8.5*u,18.*u,11.*u]); H=traF2(D)@rotF2((1,0,0),r*360,(0,72,8)); A.metti(H); G_.metti(H@B0); [v.via(q>38.2) for v in (A,G_)]
        t=.55*cresceF2(q,48.3,56); w=cresceF2(q,54.5,72); E=np.array([t+3.4*w*w,5.6*w,3.6*w]); N_=traF2(E)@rotF2((.2,1.,-.3),-28*w,BMF2); M_.metti(N_@B0)
        if q<38.5: k=1-cresceF2(q,0,5); c=cresceF2(q,6,7)*(1-cresceF2(q,25,26.5)); V=np.array([7.,17.,9.])*k; R_.posa(g1*(1-c)+correF2(P1,r*360/142.4)*c+APREF2*.35*(1-cresceF2(q,3.8,6)),traF2(V+D)@T1,GOMF2+V+D*.8); R_.via(q>36.3)
        else: k=1-cresceF2(q,40,45.5); V=np.array([7.,16.,9.])*k; R_.posa(g2+APREF2*.3*(1-cresceF2(q,45,48)),traF2(V)@N_@T2,GOMF2+V+E*.8); R_.via(q<40.1)
    return dict(n=93,anim=anim,camp=10,lastra=48,mobili=lambda f: A.O+G_.O+M_.O+R_.O,mar=.03,ricalco=False,fuori_no=FNF2)
def dadoF2(af=2.08,h=1.45,rb=.82,fondo=.72,foro=.40,n=72):
    t=np.arange(n)*2*math.pi/n; ex=af/2/np.cos((t%(math.pi/3))-math.pi/6); fuori=[(1.04,-.02,0),(1.0,-.10,1),(1.0,-h+.10,1),(1.0,-h,0),(.60,-h-.02,0)]; V=[]
    for k,y,sp in fuori: r=np.minimum(ex,1.165 if sp else 1.075)*(k if k<1 else 1.); V+=[(a*math.cos(b),y,a*math.sin(b)) for a,b in zip(r if k>.7 else np.full(n,k),t)]
    D=[(foro,-h-.02),(foro,-fondo-.02),(foro+.02,-fondo),(rb-.02,-fondo)]; y=-fondo+.12
    while y<-.16: D+=[(rb,y),(rb-.06,y+.09),(rb-.06,y+.11),(rb,y+.18)]; y+=.25
    D+=[(rb,-.06),(rb+.06,0),(.98,0)]
    for r,y in D: V+=[(r*math.cos(b),y,r*math.sin(b)) for b in t]
    m=len(fuori)+len(D); ord_=list(range(len(fuori)))+[len(fuori)+i for i in range(len(D))]; F=[(ord_[i]*n+j,ord_[(i+1)%m]*n+j,ord_[(i+1)%m]*n+(j+1)%n,ord_[i]*n+(j+1)%n) for i in range(m) for j in range(n)]; return np.array(V),F
anelloF2=lambda re,ri,h,c=.03,n=64: tornF2([(ri,c),(ri+c,0),(re-c,0),(re,c),(re,h-c),(re-c,h),(ri+c,h),(ri,h-c)],n,True)
def retinaF2():
    L=[]
    for i in range(12): a=2*math.pi*i/12; L.append(filoF2([(.44*math.cos(b)*math.cos(a),.12+.40*math.sin(b),.44*math.cos(b)*math.sin(a)) for b in np.linspace(0,math.pi/2*.96,8)],.012,5))
    for b in np.linspace(.12,1.35,6): L.append(tornF2([(.44*math.cos(b)+.012*math.cos(t),.12+.40*math.sin(b)+.012*math.sin(t)) for t in np.arange(5)*2*math.pi/5],36,True))
    return unisciF2(*L)
FXGF2=np.array([(58,76.7,3.6),(58,79.5,3.8),(57.4,81.8,5.2),(56.0,82.4,7.6),(54.6,80.8,9.9),(53.8,78.2,11.7),(53.4,76.2,13.9),(53.2,75.6,16.5),(53.1,76.1,19.0)]); CAMGF2=((48.5,92,45),(53.6,76.2,20.2),78,10,(53.1,76.4,20.6))
def _boccaF2(): e=FXGF2[-1]-FXGF2[-2]; e/=np.linalg.norm(e); return FXGF2[-1]+e*1.55,e
BGF2,UGF2=_boccaF2(); NGF2=traF2(*BGF2)@voltaF2((0,1,0),UGF2)
@ripresa
def f02_gomma():


    Z=scenaF2(CAMGF2); Fl=TuboF2(Z); Fl.linea(FXGF2,traF2(0,-400,0)); D=NuovoF2('dado_flex',dadoF2(),mF2('dado_g18',c=(.72,.70,.66),m=1.,r=.26),NGF2,ang=28); ve=NuovoF2('guarnizione_vecchia',anelloF2(.76,.42,.17),mF2('gomma_v18',c=(.16,.155,.145),r=.85)); nu=NuovoF2('guarnizione_flex',anelloF2(.765,.40,.22),mF2('gomma_n18',c=(.42,.055,.030),r=.5)); re=NuovoF2('retina',retinaF2(),mF2('retina_18',c=(.78,.79,.80),m=.6,r=.35)); A_=AttrezzoF2('cacciavite_taglio'); L,R_=ManF2('left'),ManF2('right'); gl,Tl=presaF2('tubo'); gb,Tb=presaF2('spinge'); ga,Ta=presaF2('asta'); FO=-.70
    L.posa(gl,Tl,np.array([26.,86.,44.]))
    def anim(f):
        q=f/PASSO; le=cresceF2(q,6,9); sa=cresceF2(q,8,11); ca=max(0.,(q-10.5)/10.); T=NGF2@traF2(.10*le+.5*sa,FO+.12*le+1.25*sa,.0)@rotF2((0,0,1),24*le+38*sa+260*ca); T=traF2(1.5*ca,-34*ca*ca+2.*ca,5.*ca)@T; ve.metti(T); ve.via(q>15.5)
        k=(1-cresceF2(q,0,5.5))+cresceF2(q,10.5,15); d=np.array([.55,.72,.42]); d/=np.linalg.norm(d); M=np.eye(4); x=np.cross(d,[0,0,1.]); x/=np.linalg.norm(x); M[:3,:3]=np.c_[x,d,np.cross(x,d)]; M[:3,3]=(-.30,FO+.10,-.05); tool=lambda k_,le_: NGF2@traF2(*(d*16.*k_))@rotF2((0,0,1),-13*le_,(-.3,FO+.2,0))@M; Ma=tool(k,le*(1-cresceF2(q,10,12))); A_.metti(Ma); A_.via(q<.2 or q>14.9)
        k=1-cresceF2(q,16.6,27); y=.10+(FO-.10)*cresceF2(q,28.5,34.5); W_=np.array([6.5,2.5,8.])*k; H=traF2(W_)@rotF2((.3,1.,0),-30*k,BGF2+UGF2*y); nu.metti(H@NGF2@traF2(0,y,0)); nu.via(q<16.8)
        v=np.array([5.5,3.,9.])*cresceF2(q,35.2,40); X=traF2(v)@H@traF2(UGF2*(y-FO)); 
        if q<15.5: R_.posa(ga,Ma@Ta,(Ma@np.linalg.inv(tool(0,1.))@np.array([84.,76.,60.,1.]))[:3]); R_.via(q<.2 or q>14.9)
        else: R_.posa(gb,X@Tb,(X@np.array([82.,84.,58.,1.]))[:3]); R_.via(q<16.8 or q>39.9)
        if q>40.5: [x.via() for x in (ve,A_,R_)]; nu.metti(NGF2@traF2(0,FO,0)); nu.via(False)
        re.metti(NGF2@traF2(0,FO,0)); re.via(q<40.5)
    return dict(n=52,anim=anim,camp=10,lastra=48,mobili=ve.O+nu.O+re.O+A_.O+R_.O,mar=.03,fuori_no=FNF2)
CAMSEF2=((24,137,74),(54,67,12),50,9,(54,68,12))
@ripresa
def f02_secchio():

    Z=scenaF2(CAMSEF2,False,togli=('portarotolo',)); S=secchioF2(CSF2,az=58.); Fl=TuboF2(Z); Q=Fl.metti(3.7,1.,FX2,gobba=(0,0,0)); e=Q[:3,0]; b0=Q[:3,3]+e*.68; A_=AttrezzoF2('cacciavite_taglio'); L,R_=ManF2('left'),ManF2('right'); gt,Tt=presaF2('insieme'); gc,Tc=presaF2('cacciavite'); go_,To=presaF2('orlo_secchio'); L.posa(gt,Tt,np.array([22.,102.,26.])); ma=acquaF2('getto_s'); J=NuovoF2('acqua',filoF2(np.c_[np.zeros(24),np.linspace(1,0,24),np.zeros(24)],.1,14),ma,ang=180); P=NuovoF2('acqua',tornF2([(.98,0),(.001,0)],48),acquaF2('pelo_s',sporca=.10)); rg=np.random.default_rng(3); GO=[(rg.uniform(0,6.28),rg.uniform(2.,6.5),rg.uniform(0,1),rg.uniform(.07,.17)) for _ in range(34)]; g1=tornF2([(.001,-1),(.7,-.7),(1,0),(.7,.7),(.001,1)],8); G=NuovoF2('acqua',unisciF2(*[g1 for _ in GO]),ma,ang=180)
    def anim(f):
        q=f/PASSO; prima=q>52.5; k=1-cresceF2(q,53.3,64) if prima else 0.; D=np.array([10.,13.*min(1.,3*k),52.])*k; S.metti(np.array(CSF2)+D); Fl.metti(*((0.,0.,FX2) if prima else (3.7,1.,FX2)),gobba=(0,0,0)); L.posa(gt,Tt,np.array([22.,102.,26.])); L.via(prima); ap=cresceF2(q,2.5,7)-cresceF2(q,32,36.2); r=cresceF2(q,6.4,9.6)*(1-cresceF2(q,32.6,36.9)); y=42.6+3.55*linF2(q,7,24)+1.2*linF2(q,24,36); te=linF2(q,6.3,7.6); u=np.linspace(0,max(te,.02),24); H=b0[1]-y; X=np.array([b0+np.array([e[0]*3.2*a,-H*a**1.25,e[2]*3.2*a]) for a in u]); X[:,0]+=.10*np.sin(u*9+q*2.3)*u; X[:,2]+=.10*np.cos(u*8-q*2.)*u; J.forma(filoF2(X,(.10+.42*r)*(1-.22*u)*(1+.07*np.sin(u*17-q*3.1)),14)[0]); J.via(r<.03 or prima)
        P.metti(traF2(CSF2[0],y,CSF2[2])@np.diag([rinF2(y-42),1,rinF2(y-42),1])); P.via(q<7 or prima); c=X[-1]; V=[]
        for a,v,p,k in GO: t=(q*.9+p*9)%7/19.; w=np.array([c[0]+v*t*3.2*math.cos(a),y+34*v/4*t-245*t*t*.9,c[2]+v*t*3.2*math.sin(a)]); V.append(g1[0]*k*min(1.,r*1.4)*(1. if w[1]>y-.1 else .001)+(w if w[1]>y-.1 else np.array([c[0],y-.5,c[2]])))
        G.forma(np.concatenate(V)); G.via(r<.12 or q<8 or prima); A_.via(prima)
        if prima: a=cresceF2(q,63.6,65.6); v=D+np.array([20.,14.,34.])*cresceF2(q,65,70)+np.array([0,1.6*a,0]); R_.posa(go_+APREF2*.5*a,traF2(v)@To,np.array([88.,94.,78.])+v)
        else: k=cresceF2(q,38,50); v=np.array([6.,3.,26.])*k; A_.metti(traF2(v)@rotF2((0,0,1),90*ap,(58,72,0))@np.array([[1,0,0,58],[0,0,-1,72],[0,1,0,5.75],[0,0,0,1]],float)); R_.posa(gc,traF2(v)@rotF2((0,0,1),-25+90*ap,(58,72,0))@Tc,np.array([86.,74.,62.])+v)
        Z.muovi('arresto_wc.comando',giri=-.25+.25*ap)
    return dict(n=88,anim=anim,camp=8,lastra=40,mobili=lambda f: J.O+P.O+G.O+A_.O+R_.O+Z.oggetti('arresto_wc.comando')+(S.O+L.O+Fl.O if f<1 or f/PASSO>51.4 else []),mar=.02,ricalco=False,fuori_no=FNF2)
CAMMIF2=((-7.5,22,21),(1.7,1.3,-1.0),54,9,(.6,1.7,-1.6))
@ripresa
def f02_misura():

    bancoF2(CAMMIF2); VB=np.array([[0,1.,0,0],[0,0,1.,1.70],[1.,0,0,-2.0],[0,0,0,1]]); bi=mF2('plastica_m18',c=(.84,.82,.77),r=.38)
    NuovoF2('filetto_c',spostaF2(XF2,tornF2([(.60,.05),(.66,0),(.76,0)]+[(r,x) for r,x in filettoxF2(.05,2.9,.835,.07)]+[(.80,3.0),(.60,3.0)],64,True)),bi,VB); NuovoF2('guarnizione_carico',spostaF2(XF2,anelloF2(1.55,.84,.24)),mF2('gomma_mi18',c=(.05,.05,.055),r=.55),VB@traF2(2.8,0,0)); NuovoF2('carico',spostaF2(XF2,tornF2([(.001,3.05),(1.58,3.05),(1.7,3.17),(1.7,7.4),(1.58,7.52),(.001,7.52)],64)),bi,VB); NuovoF2('membrana',spostaF2(XF2,tornF2([(.72,7.56),(1.36,7.56),(1.45,7.66),(1.45,8.45),(1.36,8.56),(.72,8.56)],64,True)),mF2('verde_m18',c=(.03,.25,.07),r=.42),VB); NuovoF2('carico',tornF2([(.001,-24.),(1.1,-24.),(1.1,-1.2),(.001,-1.2)],48),bi,VB@traF2(6.8,0,0)); NuovoF2('galleggiante',tornF2([(1.25,-20.),(2.7,-20.),(2.9,-19.8),(2.9,-13.8),(2.7,-13.6),(1.25,-13.6)],64,True),mF2('blu_m18',c=(.012,.10,.46),r=.4),VB@traF2(6.8,0,0))
    val=lambda q: round(30.4-13.7*cresceF2(round(q),8,14),1); C=CalibroF2(sorted({val(q) for q in range(17)}))
    R_,L=ManF2('right'),ManF2('left'); gc,Tc=presaF2('calibro_mano'); gv,Tv=presaF2('misura_valvola'); L.posa(gv,Tv,np.array([-24.,16.,22.])); GCM=np.linalg.inv(traF2(.685-1.37,1.70,-2.9))@np.array([32.,14.,8.,1.])
    def anim(f): q=f/PASSO; a=1-cresceF2(q,0,7); k=1.37*cresceF2(q,8,14); M=traF2(.685+3.*a,1.70+13.*a,-2.9-3.*a)@rotF2((1,0,0),14*a); C.via(False); C.metti(M,k,val(q)); S=M@traF2(-k,0,0); R_.posa(gc,S@Tc,(S@GCM)[:3]); R_.via(q<.2); C.via() if q<.2 else None
    return dict(n=21,anim=anim,camp=10,lastra=48,mobili=C.O+R_.O,mar=.03,fuori_no=FNF2)
# ---------- gli attrezzi in fila (fila.py): 12 fotogrammi ciascuno, nell'ordine della voce ----------
if 'bpy' in globals() and 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
def guantiF2():
    for x,g,s_ in ((-7.9,7.,1),(7.9,-7.,-1)): _,c=attrezzo('guanto9'); c.matrix_basis=W0@Matrix.Translation((x,0,0))@Matrix.Rotation(math.radians(g),4,'Y')@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Diagonal((s_,1,1,1))
def acetoF2(B=None):
    from PIL import Image,ImageDraw,ImageFont
    ve,n=mat('aceto_vF2',c=(.86,.87,.74),r=.10,spec=.6); n.su('Transmission Weight',.45); ta=mF2('aceto_tF2',c=(.05,.26,.12),r=.40); NuovoF2('aceto',tornF2([(.001,0),(2.75,0),(3.05,.12),(3.20,.45),(3.20,12.4),(3.05,13.6),(2.55,15.1),(1.85,16.7),(1.45,18.0),(1.32,19.2),(1.32,20.2),(.001,20.2)],64),ve,B); NuovoF2('aceto',tornF2([(.001,20.0),(1.50,20.0),(1.55,20.15),(1.55,21.75),(1.42,21.95),(.001,21.95)],48),ta,B)
    a0,a1,y0,y1,r=198,342,3.0,10.6,3.225; h=640; w=int(h*r*math.radians(a1-a0)/(y1-y0)); I=Image.new('RGB',(w,h),(246,244,236)); d=ImageDraw.Draw(I); d.rectangle((0,0,w,h*.13),fill=(24,92,48)); d.rectangle((0,h*.87,w,h),fill=(24,92,48)); [d.text((w/2,h*y),t,font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',int(h*k)),fill=c,anchor='mm') for t,k,y,c in (('ACETO',.27,.36,(24,92,48)),('BIANCO',.19,.64,(40,44,42)))]
    A=np.ones((h,w,4),np.float32); A[...,:3]=np.asarray(I,np.float32)[::-1]/255.; im=bpy.data.images.new('aceto_eF2',w,h); im.colorspace_settings.name='sRGB'; im.pixels.foreach_set(A.ravel()); im.update(); m,n=mat('aceto_eF2',c=(.9,.9,.86),r=.5); t=n('ShaderNodeTexImage',{'Vector':n('ShaderNodeTexCoord').outputs['UV']}); t.image=im; n.su('Base Color',t.outputs[0]); q=41; V=[];U=[]
    for y,v in ((y0,0.),(y1,1.)):
        for i in range(q): a=math.radians(a0+(a1-a0)*i/(q-1)); V.append((r*math.cos(a),y,-r*math.sin(a))); U.append((i/(q-1),v))
    o=NuovoF2('aceto',(np.array(V),[(i,i+1,q+i+1,q+i) for i in range(q-1)]),m,B).o; J=np.empty(len(o.data.loops),np.int32); o.data.loops.foreach_get('vertex_index',J); uv=o.data.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',np.array(U,np.float32)[J].ravel())
def rullinoF2(): A,c=attrezzo('chiave_rullino'); c.matrix_basis=W0; [bpy.data.objects.remove(o) for o in list(A.oggetti('a.chiave_rullino')) if o.name.endswith('.003')]
def guarnizioniF2():
    NuovoF2('guarnizione_flex',(np.array([(x,y,z) for y in (0,.08) for x,z in ((-4.8,-2.9),(4.8,-2.9),(4.8,2.9),(-4.8,2.9))],float),[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]),mF2('cartone_g18',c=(.80,.79,.74),r=.8)); g=mF2('gomma_f18',c=(.42,.055,.030),r=.5); n=mF2('scritta_g18',c=(.03,.035,.05),r=.7)
    for x,re,ri,t in ((-2.35,.76,.42,'3/8'),(2.35,.96,.62,'1/2')): NuovoF2('guarnizione_flex',anelloF2(re,ri,.22),g,traF2(x,.08,-.95)); NuovoF2('guarnizione_flex',numeroF2(t,2.15),n,traF2(x,.10,1.50)@rotF2((1,0,0),-90))
if 'bpy' in globals():
    fila_attrezzi('f02_attrezzi',[('guanti_gomma',guantiF2,dict(dritto=True,gira=0)),'occhiali','cacciavite_taglio',('chiave_rullino',rullinoF2),'pinza_becchi',('asciugamano',lambda: asciugamano18(0,0,23.,16.5,4,1.1) and None,dict(dritto=True,gira=0)),'straccio',('secchio',lambda: secchioF2((0.,0.,0.),False,90.) and None,dict(dritto=True,gira=0)),('sgabello',lambda: sgabello((0.,38.,0.)) and None,dict(dritto=True,gira=0,scala=.72))],dove='tavolo')
    fila_attrezzi('f02_attrezzi2',[('spazzolino',lambda: spazzolino() and None,dict(dritto=True,gira=-90)),('aceto',acetoF2,dict(dritto=True,gira=0)),('bicchiere',lambda: bicchiereF2(traF2(0,10.45,0)@rotF2((1,0,0),180)) and None,dict(dritto=True,gira=0)),'telefono','spugna','carta',('guarnizione_flex',guarnizioniF2,dict(dritto=True,gira=0,tilt=32)),'calibro'],dove='tavolo')
# ---------- la valvola esce ed entra, con la mano. La cassetta è tagliata davanti ----------
CAMVF2=((60,74,112),(70.5,66.0,8),62,9,(70,66,9)); VUOF2=np.array([102.,108.,22.])
PEZZIVF2=('wc.carico','wc.membrana','wc.vite_livello','wc.galleggiante')
class ValvolaF2:
    def __init__(s,Z): s.P=[PezzoF2(Z,n) for n in PEZZIVF2]; s.O=sum([p.O for p in s.P],[])
    def metti(s,M,giu=3.2): [p.metti(np.array(M,float)@(traF2(0,-giu,0) if p is s.P[3] else np.eye(4))) for p in s.P]
@ripresa
def f02_valvola():

    Z=scenaF2(CAMVF2,True,taglio='fronte'); Fl=TuboF2(Z); Fl.metti(3.7,1.,FX3F2); D=PezzoF2(Z,'wc.dado_carico'); W_=ValvolaF2(Z); G=NuovoF2('guarnizione_carico',spostaF2(XF2,anelloF2(1.62,.96,.32)),mF2('gomma_va18',c=(.42,.055,.030),r=.5)); R_,L=ManF2('right'),ManF2('left'); gv,Tv=presaF2('valvola_su'); Tv=traF2(0,.30,.06)@Tv; gn,Tn=presaF2('dado_mano'); PD=np.array([61.6,71.9,11.6])-np.array([65.4,72.,8.])
    def anim(f):
        q=f/PASSO; vecchia=q<21.5
        if vecchia: x=4.4*cresceF2(q,7,13); u=cresceF2(q,12,21); V=np.array([x+2.*u,46.*u,2.*u]); rz=-7*u
        else: x=4.6*(1-cresceF2(q,25,35)); V=np.array([x,1.2*math.sin(math.pi*min(1.,x/4.6))*.6,0]); rz=0.
        M=traF2(V)@rotF2((0,0,1),rz,(70,72,8)); W_.metti(M); G.metti(M@traF2(66.42,72,8)); G.via(vecchia)
        e=1-cresceF2(q,0,5) if vecchia else 0.; w=np.array([12.,36.,6.])*e; R_.posa(gv+APREF2*.45*(1-cresceF2(q,4.4,6.6) if vecchia else 0.),traF2(w)@M@Tv,VUOF2+w+V)
        D.metti(traF2(*PD)); D.via(vecchia); L.posa(gn,Tn,np.array([24.,86.,34.])); L.via(vecchia)
    return dict(n=46,anim=anim,camp=8,lastra=44,mobili=lambda f: W_.O+G.O+R_.O+D.O+L.O,mar=.03,ricalco=False,fuori_no=FNF2+PEZZI_FNF2)
PEZZI_FNF2=('carico','membrana','vite_livello','galleggiante','guarnizione_carico')
# ---------- la valvola è girata: il galleggiante tocca la parete di dietro. Vista dall'alto ----------
CAMTF2=((90,152,12),(68.4,61,9.5),68,9,(69,60,8)); GIRF2=10.8
@ripresa
def f02_tocca():

    Z=scenaF2(CAMTF2,False); Fl=TuboF2(Z); D=PezzoF2(Z,'wc.dado_carico'); W_=ValvolaF2(Z); C=ChiaveF2(2.6); R_,L=ManF2('right'),ManF2('left'); gv,Tv=presaF2('valvola2'); c0=np.array([65.4,72.,8.]); AX=(0,72,8)
    def anim(f):
        q=f/PASSO; att=q>44.5; a=GIRF2*(1-cresceF2(q,18,27)) if not att else GIRF2; M=rotF2((1,0,0),a,AX); W_.metti(M); Fl.metti(*((0.,0.,FX2) if att else (3.7,1.,FX3F2)))
        k=30*(cresceF2(q,10,17)-cresceF2(q,28,35)); h=24.8+k; D.metti(traF2(-.25*k/360)@rotF2((-1,0,0),k,c0)); e=1-cresceF2(q,2,9)+cresceF2(q,37.5,43.5); s=5.*(1-cresceF2(q,6.5,9.8)+cresceF2(q,35.4,38.6)); E=np.array([-9.,4.,26.])*e+VMF2(h)*s; c=c0-np.array([.2,0,0]); C.metti(chiaveMF2(c,(-1,0,0),VERSO2,h,entra=E),.04+.12*(1-cresceF2(q,9,10)+cresceF2(q,35,36))); C.via(att or q<.1 or q>43.4); impugnaF2(L,h,E,.5,0.,c); L.via(att or q<.1 or q>43.4)
        e=1-cresceF2(q,.4,6)+cresceF2(q,37,43.5); V=np.array([4.*e,24.*min(1.,5.*e),46.*e]); s1=cresceF2(q,5.4,7.6)*(1-cresceF2(q,35.6,37.6)); R_.posa(gv+APREF2*.45*(1-s1),traF2(V)@rotF2((1,0,0),a-GIRF2*.5,AX)@Tv,GOVF2+V); R_.via(att or q<.1 or q>43.4)
    return dict(n=57,anim=anim,camp=8,lastra=44,mobili=lambda f: W_.O+D.O+C.O+L.O+R_.O+(Fl.O if f<1 or f/PASSO>43.4 else []),mar=.03,ricalco=False,fuori_no=FNF2+PEZZI_FNF2)
# ---------- lo spazzolino, con le mani: grandezza vera, sul panno scuro ----------
CAMLF2=((1.6,16.5,15.5),(1.6,1.1,.4),58,9,(.6,1.2,.3)); FLF2=traF2(0,.88,0)@rotF2((0,0,1),-11.8)
def spazzMF2(p,h,b): h=np.array(h,float); h/=np.linalg.norm(h); y=-np.array(b,float); y=y-h*(y@h); y/=np.linalg.norm(y); M=np.eye(4); M[:3,:3]=np.c_[h,y,np.cross(h,y)]; M[:3,3]=p; return M
def filtriF2(M):
    F=NuovoF2('filtro',filtroF2(),mF2('plast_f18',c=(.76,.77,.74),r=.35),M); FS=NuovoF2('filtro',filtroF2(),mF2('plast_s18',c=(.60,.555,.45),r=.6),M); return F,FS
@ripresa
def f02_lava():

    bancoF2(CAMLF2); giro_=lambda g,r: np.array([math.cos(a:=g.uniform(0,6.28)),math.sin(a)])*r; F,FS=filtriF2(FLF2); so,ca=mF2('sabbia18',c=(.47,.30,.135),r=.85),mF2('calcare18',c=(.68,.63,.54),r=.85); S=[]; SM=[]
    for k in range(8): x0=.10+k*.158; f=lambda g,x0=x0: (g.uniform(x0,x0+.158),)+tuple(giro_(g,g.uniform(.565,.60))); S+=[(NuovoF2('sabbia',sabbiaF2(20,30+k,f),so,FLF2,ang=1),14+2.3*k),(NuovoF2('sabbia',sabbiaF2(12,50+k,f),ca,FLF2,ang=1),17+2.*k)]
    S.append((NuovoF2('sabbia',sabbiaF2(34,8,lambda g: (g.uniform(-.185,-.165),)+tuple(giro_(g,g.uniform(.54,.80)))),so,FLF2,ang=1),30))
    n=np.array([.12,.80,.58]); n/=np.linalg.norm(n); C=np.array([.35,1.75,.1]); MM=traF2(*C)@voltaF2((1,0,0),n); MG=traF2(2.75,.245,-2.9)@voltaF2((1,0,0),(0,1,0)); FG=traF2(2.1,0,-3.1)@rotF2((0,1,0),-24)@FLF2; M_=NuovoF2('membrana_g',membranaF2(),mF2('gomma_m18',c=(.045,.045,.05),r=.55))
    for k in range(6): f=lambda g,k=k: (g.uniform(-.05,.02),)+tuple((lambda a,r: np.array([math.cos(a),math.sin(a)])*r)(g.uniform(k*60,k*60+60)*math.pi/180,g.uniform(.27,.90))); SM.append((NuovoF2('sabbia',sabbiaF2(16,70+k,f),so if k%2 else ca,ang=1),53+2.1*k))
    P=SpazzF2(); L,R_=ManF2('left'),ManF2('right'); g1,T1=presaF2('lava_filtro'); g2,T2=presaF2('lava_membrana'); g3,T3=presaF2('spazzolino'); S0=spazzMF2((.95,1.36,.05),(.80,.20,.56),(0,-1,-.1)); ax=n; e1=np.array([0,0,1.])-n*n[2]; e1/=np.linalg.norm(e1); e2=np.cross(e1,n); S1=spazzMF2(C+n*.05+e2*.35,(.80,.12,.50),-n); GR=np.linalg.inv(S0)@np.array([26.,16.,8.,1.]); GR1=np.linalg.inv(S1)@np.array([27.,15.,8.,1.])
    def anim(f):
        q=f/PASSO; uno=q<42.5; F.metti(FLF2 if uno else FG); FS.metti(FLF2); FS.via(q>25.5); F.via(q<=25.5); [s.via(q>t) for s,t in S]; M_.metti(MG if uno else MM); [(s.metti(MG if uno else MM),s.via(q>t)) for s,t in SM]
        if uno: k=1-cresceF2(q,.3,6)+cresceF2(q,36,41.5); V=np.array([-13.,4.5,3.])*k; L.posa(g1,traF2(V)@T1,np.array([-26.,9.,8.])+V); L.via(q<.2 or q>41.3)
        else: L.posa(g2,T2,np.array([-26.,5.,12.]))
        a,b,c,d=(3,10,34,41.5) if uno else (43,49,67,73.5); t=min(c,max(b,q))-b; k=1-cresceF2(q,a,b)+cresceF2(q,c,d); u=t/(c-b); B=S0 if uno else S1; h=B[:3,0]; X=h*(-.62*math.sin(2*math.pi*t/4.)*(1. if 0<t<c-b else 0.))+(np.array([-.30+.62*u,0,0]) if uno else e1*(.32-.60*u))+B[:3,1]*(.10*max(0.,math.cos(2*math.pi*t/4.))*(1. if 0<t<c-b else 0.)); V=X+np.array([10.,7.,5.])*k; M=traF2(V)@B; P.metti(M); P.via(q<a+.1 if uno else q>73.3)
        R_.posa(g3,M@T3,(M@(GR if uno else GR1))[:3]); R_.via(q<a+.1 if uno else q>73.3); P.via(not(a+.1<=q<=d-.2)); R_.via(not(a+.1<=q<=d-.2))
    return dict(n=93,anim=anim,camp=10,lastra=48,mobili=F.O+FS.O+P.O+L.O+R_.O+M_.O+sum([s.O for s,_ in S+SM],[]),mar=.03,fuori_no=FNF2+PEZZI_FNF2+('spazzolino',))
CAMACF2=((-1.5,22.4,35),(3.4,6.6,-1),46,8,(1.,6.,0))
def bicchiere_suF2(M=None): return NuovoF2('bicchiere',tornF2([(.001,0),(2.2,0),(2.36,.2),(2.98,9.9),(3.0,10.45),(2.88,10.45),(2.86,9.9),(2.24,.32),(.001,.25)],64),mF2('plastica_bicA',c=(.93,.96,.97),r=.05,tr=1.,ior=1.10),M)
dentro_bicF2=lambda y0,y1: tornF2([(.001,y0),(2.22+(y0-.3)*.063,y0),(2.22+(y1-.3)*.063,y1),(.001,y1)],64)
@ripresa
def f02_aceto():

    bancoF2(CAMACF2); B=bicchiere_suF2(); W_=NuovoF2('bicchiere',dentro_bicF2(.33,8.7),acquaF2('bic'),ang=60); A_=NuovoF2('bicchiere',dentro_bicF2(.33,4.2),acquaF2('acetoF2',sporca=.05,tinta=(.93,.90,.70)),ang=60); FF=traF2(-.35,1.05,.35)@rotF2((0,1,0),-28)@rotF2((0,0,1),-9); F=NuovoF2('filtro',filtroF2(),mF2('plast_c18',c=(.70,.70,.66),r=.5),FF); giro_=lambda g,r: np.array([math.cos(a:=g.uniform(0,6.28)),math.sin(a)])*r
    CR=[NuovoF2('sabbia',sabbiaF2(230,4,lambda g: (g.uniform(.06,1.40),)+tuple(giro_(g,g.uniform(.56,.60)))),mF2('crosta18',c=(.86,.84,.78),r=.9),FF,ang=1)]; n0=set(bpy.data.objects) if 'bpy' in globals() else None; acetoF2(traF2(8.2,0,-5.2)); P=SpazzF2(); R_=ManF2('right'); g3,T3=presaF2('spazzolino'); S0=spazzMF2((-.35,8.45,.25),(.60,.76,.24),(.72,-.62,.0)); GR=np.linalg.inv(spazzMF2((.95,1.36,.05),(.80,.20,.56),(0,-1,-.1)))@np.array([26.,16.,8.,1.]); BO=[q for q in bpy.data.objects if q not in n0 and q.get('nome')=='aceto'] if n0 is not None else []
    def anim(f):
        q=f/PASSO; uno=q<17.5; k=1-cresceF2(q,0,5)+cresceF2(q,11,17); V=np.array([9.*k**2,7.*min(1.,k*1.6)+5*k,2.*k**2])+np.array([.30*math.sin((q-5)*2.1),-.25*abs(math.sin((q-5)*1.05)),.15*math.cos((q-5)*2.1)])*(1. if 5<q<11 else 0.); M=traF2(V)@S0; P.metti(M); R_.posa(g3,M@T3,np.array([22.,31.,7.])+V); P.via(not uno); R_.via(not uno); W_.via(not uno); [x.via(uno) for x in [A_,F]+CR]; [setattr(o,'hide_render',uno) for o in BO]
    return dict(n=23,anim=anim,camp=10,lastra=48,mobili=P.O+R_.O+W_.O+A_.O+F.O+CR[0].O+BO,mar=.03,fuori_no=FNF2+PEZZI_FNF2+('spazzolino','aceto'))
# ---------- la vite del livello, con la mano sul cacciavite. La cassetta è tagliata davanti ----------
MCF2=np.array([[1,0,0,58],[0,0,-1,72],[0,1,0,5.75],[0,0,0,1]],float); GCF2=np.array([28.,52.25,-2.,1.])
def corsaF2(q,t):
    a,b=cresceF2(q,t,t+3.9),cresceF2(q,t+6.1,t+10); c,d=cresceF2(q,t+3.9,t+6.1),cresceF2(q,t+10,t+13.6); return .5*a+.5*b,a-c+b-d,math.sin(math.pi*linF2(q,t+3.7,t+6.3))+math.sin(math.pi*linF2(q,t+9.8,t+13.9))
def girataF2(q,T): m=[corsaF2(q,t) for t in T]; return sum(x[0] for x in m)*.5,sum(x[1] for x in m),sum(x[2] for x in m)
def cacciaMF2(R_,A_,g,mano_,ap,V,verso):
    gc,Tc=presaF2('cacciavite'); B=traF2(np.array([74.2,72.,8.])+V); A_.metti(B@rotF2((0,1,0),g*360*verso)); az=-32+92*mano_ if verso>0 else 60-92*mano_; M=B@rotF2((0,1,0),az)@traF2(0,-4,0)@np.linalg.inv(MCF2); R_.posa(gc+APREF2*.42*ap,M@Tc,(B@rotF2((0,1,0),14+(az-14)*.35)@GCF2)[:3])
@ripresa
def f02_livello():

    Z,C,mossa,O=scenaLivF2(CW_LIV,LT-.1); A_=AttrezzoF2('cacciavite_taglio',lambda: cacciavite_corto()); R_=ManF2('right')
    def anim(f): q=f/PASSO; g,m,ap=girataF2(q,(11,25,39)); k=1-cresceF2(q,0,10)+cresceF2(q,50,61); mossa(g,1.2*g,1.2*g); cacciaMF2(R_,A_,g,m if q<49.5 else 0.*m,ap,np.array([3.,18.,4.])*k,1)
    return dict(n=62,anim=anim,camp=8,lastra=40,mobili=A_.O+R_.O+O[:1]+O[3:],mar=.02,ricalco=False,fuori_no=FNF2)
@ripresa
def f02_basso():

    Z,C,mossa,O=scenaLivF2(CW_LIV,LC-5); A_=AttrezzoF2('cacciavite_taglio',lambda: cacciavite_corto()); R_=ManF2('right')
    def anim(f): q=f/PASSO; g,m,ap=girataF2(q,(11,25,39)); w=5-1.2*girataF2(max(0.,q-2.5),(11,25,39))[0]; k=1-cresceF2(q,0,10); mossa(-g,5-1.2*g,w); C.livello(LC-w); cacciaMF2(R_,A_,g,m,ap,np.array([3.,18.,4.])*k,-1)
    return dict(n=62,anim=anim,camp=8,lastra=40,mobili=A_.O+R_.O+O,mar=.02,ricalco=False,fuori_no=FNF2)
# ---------- la carta asciutta intorno ai dadi: la passa la mano, e poi resta a cavallo del dado da sola ----------
def rampaF2(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
sottoF2=lambda x: .62+.66*rampaF2(x,62.55,62.95)+.30*rampaF2(x,64.45,64.75)
def fogliettoF2(x0,x1,sotto,thc,mezzo,apri=1.6,nu=64,nv=26,seme=0.,gr=.10):
    u,v=np.meshgrid(np.linspace(-1,1,nu),np.linspace(-1,1,nv),indexing='ij'); th=np.radians(thc+u*mezzo); x=(x0+x1)/2+v*(x1-x0)/2*(1+.05*np.sin(5*u+seme)); k=np.clip((np.abs(u)-.72)/.28,0,1)**1.5; r=sotto(x)+.06+gr*(1+np.sin(7*u+3*v+seme)*.6+np.sin(11*u-5*v+2*seme)*.4)+apri*k+.12*k*np.sin(4*v+seme); return np.c_[x.ravel(),(r*np.sin(th)).ravel(),(r*np.cos(th)).ravel()],[(i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]
def cavalloF2(x0,x1,sotto,lung=4.6,nu=90,nv=30):
    s,v=np.meshgrid(np.linspace(-1,1,nu),np.linspace(-1,1,nv),indexing='ij'); x=(x0+x1)/2+v*(x1-x0)/2*(1+.04*np.sin(4*s)); R=sotto(x)+.10+.05*np.sin(5*s+3*v); L=R*math.pi/2+lung; a=s*L; arco=np.clip(a/R,-math.pi/2,math.pi/2); giu=np.maximum(0,np.abs(a)-R*math.pi/2); on=.10*np.sin(2.6*v*2+s*2)*np.clip(giu/1.5,0,1)+.07*np.sin(6*v-giu*1.3)*np.clip(giu/2,0,1); y=R*np.cos(arco)-giu; z=(R+on-.13*giu)*np.sin(arco); return np.c_[x.ravel(),y.ravel(),z.ravel()],[(i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]
def macchiaF2(VF,dove,fuori=.012):
    V=np.array(VF[0],float); F=[f for f in VF[1] if dove(V[list(f)].mean(0))]; N=np.zeros_like(V)
    for f in F: a=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]); N[list(f)]+=a
    n=np.linalg.norm(N,axis=1)[:,None]; N=np.where(n>0,N/np.maximum(n,1e-9),0); return np.concatenate([V+N*fuori,V-N*fuori]),F+[tuple(i+len(V) for i in f)[::-1] for f in F]
CAMCF2=((43,99,60),(60.5,74.6,6),66,8,(61,74,6))
@ripresa
def f02_carta():

    Z=scenaCF2(CAMCF2); Fl=TuboF2(Z); Fl.metti(0,0); L=ManF2('left'); g,T=presaF2('dado4'); gi,Ti=presaF2('insieme'); ca=mF2('carta_f18',c=(.93,.92,.90),r=.95,sss=.08); ba=mF2('carta_b18',c=(.50,.52,.54),r=.45)
    P=NuovoF2('carta',fogliettoF2(61.7,65.1,sottoF2,-8,118,seme=1.),ca,ang=80); C0=np.array([58.,76.4,3.6]); D0=np.array([0,72.,8.]); PS=NuovoF2('carta',fogliettoF2(-1.5,2.0,lambda x: 1.22-.45*rampaF2(x,.9,1.4),0,112,seme=2.),ca,ang=80); SU=np.array([[0,-1.,0,0],[1.,0,0,0],[0,0,1.,0],[0,0,0,1.]])
    VC=cavalloF2(61.9,65.9,sottoF2,nu=170,nv=64); CV=NuovoF2('carta',VC,ca,traF2(*D0),ang=80); MB=NuovoF2('carta',macchiaF2(VC,lambda p: p[1]+.35*math.sin(p[0]*2.3)+.25*math.sin(p[0]*5+p[2]*3)<-.4 and abs(p[0]-64.2)<1.35+.2*math.sin(p[1]*3)),ba,traF2(*D0),ang=80)
    def anim(f):
        q=f/PASSO; a_=q<22.5; b_=22.5<q<41.5; P.via(not a_); PS.via(not b_); CV.via(q<41.5); MB.via(q<42.5)
        if a_: k=1-cresceF2(q,0,6)+cresceF2(q,17,22); a=-4+25*math.sin((min(17,max(6,q))-6)/11*4*math.pi)*1.; V=np.array([-20.,1.,26.])*k; M=traF2(V)@rotF2((1,0,0),-a,(0,72,8)); P.metti(M@traF2(*D0)); L.posa(g+APREF2*.16,M@T,GODF2+V)
        else: k=1-cresceF2(q,23,28)+cresceF2(q,37,41); a=8*math.sin((min(37,max(28,q))-28)/9*4*math.pi); V=np.array([-19.,9.,17.])*k; M=traF2(V)@rotF2((0,1,0),a,C0); PS.metti(M@traF2(*C0)@rotF2((0,1,0),-38)@SU); L.posa(gi+APREF2*.10,M@Ti,np.array([22.,102.,26.])+V)
        L.via(q>41.4 or q<.1 or 21.9<q<23.1); P.via(not .1<q<21.9); PS.via(not 23.1<q<40.9)
    return dict(n=55,anim=anim,camp=8,lastra=44,mobili=lambda f: P.O+PS.O+L.O+CV.O+MB.O,mar=.03,ricalco=False,fuori_no=FNF2+('carta',))
# ---------- il tubo nuovo accanto al vecchio; la valvola che entra da sotto; la spugna sul fondo ----------
def trecciaF2(vecchia=False):
    m,n=mat('treccia_v18' if vecchia else 'treccia_n18',c=(.58,.59,.60),m=1.,r=.46 if vecchia else .30); uv=n('ShaderNodeTexCoord').outputs['UV']; W_=[]
    for g in (1,-1): mp=n('ShaderNodeMapping',{'Vector':uv}); mp.inputs['Rotation'].default_value=(0,0,math.radians(45*g)); w=n('ShaderNodeTexWave',{'Vector':mp.outputs[0],'Scale':.55,'Distortion':0.}); W_.append(w.outputs[1])
    mx=n('ShaderNodeMath',{0:W_[0],1:W_[1]},operation='MAXIMUM'); r=n('ShaderNodeValToRGB',{0:mx.outputs[0]}); a,b_=((.13,.115,.10,1),(.50,.46,.42,1)) if vecchia else ((.20,.205,.21,1),(.74,.75,.76,1)); r.color_ramp.elements[0].position=.25; r.color_ramp.elements[0].color=a; r.color_ramp.elements[1].position=.9; r.color_ramp.elements[1].color=b_; n.su('Base Color',r.outputs[0]); b=n('ShaderNodeBump',{'Height':mx.outputs[0],'Strength':.55,'Distance':.012}); n.su('Normal',b.outputs[0]); return m
def tubo_interoF2(P,m,q=150):
    P=np.array(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u=np.linspace(0,d[-1],q); X=np.array([np.interp(u,d,P[:,k]) for k in range(3)]).T; X=np.array([X[max(0,i-6):i+7].mean(0) if 6<=i<q-6 else X[i] for i in range(q)]); N_=NuovoF2('flessibile_wc',filoF2(X,.56,20),m,ang=80)
    if 'bpy' in globals():
        me=N_.o.data; L=me.uv_layers.new(name='UVMap')
        for p in me.polygons:
            v=list(p.vertices)
            for li,vi in zip(p.loop_indices,v): a,k=divmod(vi,20); k=20 if (k==0 and any(x%20==19 for x in v) and len(v)==4) else k; L.data[li].uv=(a/(q-1)*d[-1]*2.,k/20*8.)
    return N_
@ripresa
def f02_tubi():
    bancoF2(((1.,47,37),(0,.8,.4),47,9,(0,1,2))); n0=mF2('dado_n18',c=(.74,.73,.70),m=1.,r=.24); v0=mF2('dado_v18',c=(.40,.33,.26),m=.85,r=.55); go_=mF2('gomma_n18t',c=(.42,.055,.030),r=.5); nr=mF2('scritta_d18',c=(.02,.022,.03),r=.6)
    for z,ma,da,t,am in ((-5.2,trecciaF2(True),v0,None,1.1),(4.2,trecciaF2(),n0,('3/8','1/2'),.5)):
        X=np.linspace(-13.6,13.6,40); tubo_interoF2(np.c_[X,np.full(40,1.0)-.44*np.clip(1-((np.abs(X)-13.6)/3.)**2*1.,0,1)*0,z+am*np.sin(X/13.6*math.pi)*np.cos(X/13.6*math.pi/2)],ma)
        for s_,k in ((-1,0),(1,1)):
            B=traF2(15.05*s_,1.04,z)@voltaF2((0,1,0),(s_,0,0))@rotF2((0,1,0),0.); NuovoF2('dado_vecchio' if t is None else 'dado_su' if s_<0 else 'dado_flex',dadoF2(),da,B,ang=28)
            if t: NuovoF2('dado_su' if s_<0 else 'dado_flex',numeroF2(t[k],.86),nr,traF2(14.3*s_,2.095,z)@rotF2((1,0,0),-90)); NuovoF2('guarnizione_flex',anelloF2((.76,.92)[k],(.42,.58)[k],.22),go_,traF2(17.4*s_,.02,z+.2))
    return dict(n=1,anim=lambda f: None,camp=10,lastra=56,mobili=[],fuori_no=FNF2)
@ripresa
def f02_sotto():
    Z=scenaF2(((42,19,36),(69.3,42.0,7.5),54,9,(70,41,8)),False); Fl=TuboF2(Z); stringi_vasoF2(Z); [x.via() for x in (PezzoF2(Z,'wc.dado_carico'),)]; nascondiF2(Z,'wc.carico',(65.2,72.,8.)); bi=mF2('plastica_s18',c=(.84,.82,.77),r=.38)
    c=(70.6,0,8.2); NuovoF2('carico',tornF2([(.62,37.2)]+[(r,y) for r,y in filettoxF2(37.2,41.6,1.02,.07)]+[(.62,41.6)],56,True),bi,traF2(*c)); a=np.arange(6)*math.pi/3; ex=1.55/math.cos(math.pi/6); E=[(ex*math.cos(t),ex*math.sin(t)) for t in a]; V=np.array([(x,y,z) for y in (39.9,41.35) for x,z in E]); NuovoF2('dado_carico',(V,[tuple(range(6)),tuple(range(6,12))[::-1]]+[(i,(i+1)%6,6+(i+1)%6,6+i) for i in range(6)]),bi,traF2(*c),ang=20); NuovoF2('dado_carico',tornF2([(1.1,41.35),(1.95,41.35),(1.95,41.5),(1.1,41.5)],56,True),bi,traF2(*c))
    P=[(58,76.7,3.6),(58,79.6,3.9),(57.0,81.6,5.2),(54.6,80.4,7.2),(53.0,72.0,9.0),(53.4,50.0,9.6),(57.6,33.0,9.2),(66.4,29.6,8.6),(70.6,35.2,8.2)]; Fl.linea(P,traF2(70.6,36.35,8.2)@voltaF2((1,0,0),(0,1,0)))
    return dict(n=1,anim=lambda f: None,camp=10,lastra=56,mobili=[],fuori_no=FNF2)
CAMSPF2=((112,88,104),(87.5,57.5,8),55,8,(90,52,8)); SPUF2=np.array([[0,0,1.,96.],[1.,0,0,45.9],[0,1.,0,6.8],[0,0,0,1.]])
@ripresa
def f02_spugna():

    Z=scenaF2(CAMSPF2,False,taglio='fronte'); R_=ManF2('right'); S=AttrezzoF2('spugna'); g,T=presaF2('spugna'); W_=NuovoF2('acqua_cassetta',(np.array([(x,y,z) for y in (0,1.) for x,z in ((66.86,15.1),(103.14,15.1),(103.14,.82),(66.86,.82))],float),[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]),acquaF2('fondo'),ang=20)
    def anim(f):
        q=f/PASSO; k=1-cresceF2(q,0,7); u=linF2(q,7,22); V=np.array([.8*math.sin(u*6*math.pi),46.*k,3.1*math.sin(u*4*math.pi)]); X=traF2(V); S.metti(X@SPUF2); R_.posa(g,X@T,np.array(GSPF2)+V); h=1.15*(1-cresceF2(q,8,21))+.004; W_.metti(traF2(0,42.32,0)@np.diag([1,h,1,1])); W_.via(h<.02)
    return dict(n=29,anim=anim,camp=8,lastra=44,mobili=S.O+R_.O+W_.O,mar=.03,fuori_no=FNF2+('spugna','acqua_cassetta'))
GSPF2=(97.5,114.,13.)
