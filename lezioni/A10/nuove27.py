

import json,math
exec(compile(open('/home/claude/corso/lezioni/A10/mani27.py').read(),'mani27.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/A10/gesti27.py').read(),'gesti27.py','exec'),globals())
nel27=lambda M: Matrix(W0N27@np.array(M,float)@W0I27)
def fermi27(O):
    bpy.context.view_layer.update(); return [(o,o.matrix_world.copy()) for o in O]
def sciogli27(O):
    F=fermi27(O)
    for o,m in F: o.parent=None; o.matrix_world=m
    return F
def muovi27(F,M): q=nel27(M); [setattr(o,'matrix_world',q@m) for o,m in F]
# ---------- i pezzi in più
def rotolo27(nome='nastro_isolante'):
    ne,n=mat('nastro_i27',c=(.020,.020,.022),r=.34,coat=.25); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':22.,'Detail':3.}); b=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.12,'Distance':.01}); n.su('Normal',b.outputs[0]); ca=mat('cartone27',c=(.46,.33,.20),r=.9)[0]; ra=np.linspace(2.02,3.28,25)
    O=[cil(nome,[(1.98,0),(3.30,0),(3.30,1.88)]+[(r,1.90 if k%2 else 1.875) for k,r in enumerate(ra[::-1])]+[(1.98,1.88)],ne,96,True),cil(nome,[(1.80,.04),(1.985,.04),(1.985,1.86),(1.80,1.86)],ca,72,True)]; [o.__setitem__('nome',nome) for o in O]; return O
def punta_nastro27(nome='nastro_isolante'):
    ne=bpy.data.materials['nastro_i27']; P=[(3.31*math.cos(a),3.31*math.sin(a)) for a in np.linspace(-2.1,-1.45,8)]; x,z=P[-1]; P+=[(x+1.9*t,z-.10*t+.55*t*t) for t in np.linspace(.12,1.,9)]; m=len(P); o=oggetto('punta_i27',[tuple(v3(a,y,b)) for y in (0.,1.90) for a,b in P],[(k,k+1,m+k+1,m+k) for k in range(m-1)],ne); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.003; s.offset=0; o['nome']=nome; return o
def panno27(w=12.,d=9.5,strati=4,nome='panno27'):
    m,n=mat('carta_cot27',c=(.80,.80,.77),r=.92,sss=.05); g=n('ShaderNodeTexCoord').outputs['Object']; a=n('ShaderNodeTexWave',{'Vector':g,'Scale':42.,'Distortion':.6,'Detail':1.},bands_direction='X').outputs[1]; b=n('ShaderNodeTexWave',{'Vector':g,'Scale':42.,'Distortion':.6,'Detail':1.},bands_direction='Y').outputs[1]; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':5.,'Detail':5.}).outputs[0]; bu=n('ShaderNodeBump',{'Height':n('ShaderNodeMath',{0:n('ShaderNodeMath',{0:a,1:b},operation='MULTIPLY').outputs[0],1:n('ShaderNodeMath',{0:t,1:2.2},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0],'Strength':.30,'Distance':.022}); n.su('Normal',bu.outputs[0]); O=[]; rg=np.random.default_rng(5); h=.46
    for k in range(strati):
        nx,nz=44,36; q=rg.uniform(-.10,.10,2); W_,D_=w-.12*k+q[0],d-.10*k+q[1]; V=[]; f=rg.uniform(0,6,4)
        prof=[(-1,.5)]+[(-math.cos(t),.5+.5*math.sin(t)) for t in np.linspace(0,math.pi/2,6)]
        X=np.linspace(-1,1,nx); Z=np.linspace(-1,1,nz)
        for s in (1,-1):
            for z in Z:
                for x in X:
                    e=max(0.,1-(1-min(1.,(1-abs(x))*W_/2/.30))**2)**.5*max(0.,1-(1-min(1.,(1-abs(z))*D_/2/.30))**2)**.5; y=h/2*s*e; V.append((x*W_/2+.05*math.sin(z*5+f[0]),k*h*.93+h/2+y+.05*math.sin(x*3+f[1])*math.cos(z*2.6+f[2]),z*D_/2+.05*math.sin(x*4+f[3])))
        F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(nz-1) for i in range(nx-1)]; F=[c[::-1] for c in F]+[tuple(nx*nz+i for i in c) for c in F]; o=oggetto(nome,[tuple(v3(*p)) for p in V],F,m,True); me=o.data; import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0006); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o['nome']=nome; O.append(o)
    return O
def guanto_vuoto27(lato,gomma=False):
    H=_N27['Mano12'](lato,k=K); g=np.array([(3 if f==0 else 0 if f==1 else -4 if f==2 else -9) if k==0 else (6,9,6)[k-1]+f for f in range(4) for k in range(4)]+[-4,-6,4,4,4],float); P=np.array((0,-1.,0)); D=np.array((0,0,-1.)); A=np.cross(P,D)*(1 if H.dx else -1); T=np.eye(4); T[:3,:3]=np.c_[A,P,D]@np.linalg.inv(np.c_[H.A,H.P,H.D]); H.piega_braccio=None; H.scrivi(_N27['pieghe10'](g),W0N27@T)
    import bmesh; me=H.mo.data; n=len(H.S.V)+8*len(H.S.orlo if hasattr(H.S,'orlo') else H.orlo); bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index>=n],context='VERTS'); bm.to_mesh(me); bm.free(); bpy.context.view_layer.update(); m2=bpy.data.meshes.new_from_object(H.mo.evaluated_get(bpy.context.evaluated_depsgraph_get())); [bpy.data.objects.remove(x) for x in list(H.O)]; q=len(m2.vertices); v=np.empty(q*3,np.float32); m2.vertices.foreach_get('co',v); v=v.reshape(-1,3); lo,hi=v.min(0),v.max(0); v[:,0]-=(lo[0]+hi[0])/2; v[:,1]-=(lo[1]+hi[1])/2; v[:,2]=(v[:,2]-lo[2])*.40; m2.vertices.foreach_set('co',v.ravel()); m2.update(); m2.polygons.foreach_set('use_smooth',[True]*len(m2.polygons)); o=bpy.data.objects.new('guanto_vuoto27',m2); bpy.context.scene.collection.objects.link(o)
    if gomma: m,n_=mat('gomma_g27',c=(.80,.50,.03),r=.36,coat=.12,sss=.06); t=n_('ShaderNodeTexNoise',{'Vector':n_('ShaderNodeTexCoord').outputs['Object'],'Scale':26.,'Detail':4.}); b=n_('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.18,'Distance':.012}); n_.su('Normal',b.outputs[0]); m2.materials.clear(); m2.materials.append(m)
    o['nome']='guanti'; return o
def guanti_paio27(): [guanto_vuoto27(l).__setattr__('matrix_world',Matrix.Translation((x,0,0))@Matrix.Rotation(a,4,'Z')) for l,x,a in (('left',-.62,.05),('right',.62,-.05))]
def guanti27(): [guanto_vuoto27(l,g).__setattr__('matrix_world',Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')) for l,g,x,y,z,a in (('left',False,-1.75,0,0,.10),('right',False,-1.05,-.10,.10,-.06),('left',True,.60,0,0,.08),('right',True,1.32,-.12,.10,-.08))]
def guanto_piu10(c,polso,s,x,y,z,roll,pende=0.,k=.66): o=guanto_vuoto27('left' if s<0 else 'right',c[0]>.5); o.matrix_world=Matrix.Translation(v3(x,y+2.7,z))@Matrix.Rotation(math.radians(pende),4,'X')@Matrix.Rotation(math.radians(roll),4,'Y')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Diagonal((k*.98,k*.98,k*.60,1)); return [o]
def tester27(): d=_spazio_fila('tester_due.py'); T=d['TesterDue'](); T.metti(0,(-1.95,1.75,-13.),(0,0,1),(0,1,0)); T.metti(1,(1.95,1.45,-9.5),(0,0,1),(0,1,0)); T.tira_cavo(mezzo=[(-2.2,.9,17.2),(-.9,.4,19.2),(1.0,.4,18.6),(2.1,.8,15.6)],dritto=2.0)
def guarnizioni27(): guarnizioni10(); e=_vuoto10(); e.matrix_basis=W0.copy(); guarnizione10(e,1.20,.85,.25,(.030,.030,.032),M=Matrix.Translation((13.4,0,1.2)))
def oring27():
    oring10(); e=_vuoto10(); e.matrix_basis=W0.copy(); r,s=1.65,.2475; V,F=tornio([(r+s*math.cos(t),s+s*math.sin(t)) for t in np.linspace(0,2*math.pi,17)[:-1]],56,True); o=_cm10(_liscio10(oggetto('oring',[(x,z,-y) for x,y,z in V],F,bpy.data.materials['gom_o10']),80),e,'oring10'); o.matrix_basis=Matrix.Translation((13.2,0,2.2))
# ---------- LE FILE SUL TELO, CON LE MANI. A 18·k+11 il pezzo k è davanti alla telecamera, fermo. FILE27[nome]=(pezzi, mano nuda)
FILE27={}; _PF27='/home/claude/corso/lezioni/A10/presefila27.json'
def fila_mani27(nome,L,nuda=False):
    FILE27[nome]=(list(L),nuda); come=lambda v: v if isinstance(v,str) else (v[0],getattr(getattr(v[1],'__code__',None),'co_code',b'').hex()[:80],repr(v[2:])); d={}; exec(compile(f"def {nome}():\n    {'fila: '+repr(([come(v) for v in L],nuda))!r}\n    return _monta27({nome!r})",'fila27_'+nome,'exec'),globals(),d); return ripresa(d[nome])
def stanza_fila27(nome):
    L,_=FILE27[nome]; P=[Pezzo_fila(v) for v in L]; W,D=disponi_fila(P,3.6); g=max(1.,max(W,D*1.5)/90.); luci=lambda Q: [(n_,tuple(x*g for x in p),q,tuple(x*g for x in w),e*g*g,c) for n_,p,q,w,e,c in Q]
    T=_spazio_fila('tavolo.py'); luce_stanza('apartment',325,.75,luci([('finestra',(-9,-3,8),(0,0,0),(5,5),900,(1,.985,.95)),('riempi',(8,-8,7),(0,0,0),(6,6),260,(.95,.97,1)),('dietro',(2,9,6),(0,0,0),(7,2.4),260,(1,.96,.90))])); lx=max(190.,W*1.7+90); lz=max(150.,D*1.8+90); o=scatola('tavolo',v3(0,-1.6,-2),(lx*K,lz*K,.32),T['rovere_doghe'](),.03); o['nome']='tavolo'
    _telo_fila(-W/2-6,W/2+6,-D/2-6,D/2+6,_tela_fila((.60,.565,.49))); cam_cm((0,80,60),(0,0,0),50,11); C=[tuple(p_) for p in P for p_ in p.dove(0.)[::6]]+[(x,0,z) for x in (-W/2-3,W/2+3) for z in (-D/2-3,D/2+3)]; T['inquadra'](C,(.03,.83,.56),50,11,(.035,.05)); [p.alza(0.) for p in P]; bpy.context.view_layer.update(); return P
def misura19_27(P):
    e=_vuoto10('n19'); e.matrix_basis=W0.copy(); p=[x for x in P if x.nome=='chiave_fissa'][0]; p.O.append(scritta10('19',1.15,(.045,.045,.05),Matrix.Translation((-2.86,.912,-6.55))@SU10,e,'chiave_fissa')); bpy.context.view_layer.update()
def punta_croce27(r0=.2262,r1=.112,L=.98,na=96,ny=34):
    s_=lambda t: (lambda x: x*x*(3-2*x))(min(1.,max(0.,t))); V=[]; F=[]
    for j in range(ny):
        u=j/(ny-1); R=r0+(r1-r0)*min(1.,max(0.,(u-.42)/.58)); g=.68*s_((u-.10)/.42)
        for i in range(na): t=2*math.pi*i/na; r=R*(1-g*s_((abs(math.sin(2*t))-.16)/.46)); V.append((r*math.cos(t),L*u,r*math.sin(t)))
    F=[(j*na+i,j*na+(i+1)%na,(j+1)*na+(i+1)%na,(j+1)*na+i) for j in range(ny-1) for i in range(na)]; V.append((0,L+.05,0)); return V,F+[((ny-1)*na+i,(ny-1)*na+(i+1)%na,len(V)-1) for i in range(na)]
def vera_punta27(p):
    bpy.context.view_layer.update(); bb=lambda o: np.array([(q.x/K,q.z/K,-q.y/K) for q in (o.matrix_world@Vector(v) for v in o.bound_box)]); L=sorted(((bb(o),o) for o in p.O),key=lambda x: x[0][:,2].mean()); (B,o),(G_,ga)=L[0],L[1]; ax,ay=(G_[:,0].min()+G_[:,0].max())/2,(G_[:,1].min()+G_[:,1].max())/2; zt=B[:,2].min()
    if p.nome=='cacciavite_taglio': x0=ax*K; o.matrix_world=Matrix.Translation((x0,0,0))@Matrix.Diagonal((.65/.75,1,1,1))@Matrix.Translation((-x0,0,0))@o.matrix_world
    else: V,F=punta_croce27(); m=ga.material_slots[0].material; n=oggetto('punta_croce27',[tuple(v3(ax+x,ay+z,zt+.98-y)) for x,y,z in V],F,m,True); n['nome']=p.nome; o.hide_render=True; p.O[:]=[q for q in p.O if q is not o]+[n]
    bpy.context.view_layer.update()
def _monta27(nome):
    P=stanza_fila27(nome); misura19_27(P) if nome=='a10_fila_chiavi' else None; [vera_punta27(p) for p in P if p.nome.startswith('cacciavite')]; DD=[json.loads(json.dumps(x)) for x in json.load(open(_PF27))[nome]]; nuda=FILE27[nome][1]; MA={'right':mano27('right',nuda,manica=90.),'left':mano27('left',nuda,manica=90.)}; pezzi=[]; MO=[]
    for k,(p,d) in enumerate(zip(P,DD)):
        F=sciogli27(p.O); ce=[np.array([tuple(m@Vector(c)) for c in o.bound_box]).mean(0)/K for o,m in F]
        for j,q in enumerate(d['pezzi']): s=q['solo']; G=[f for f,c in zip(F,ce) if s is None or (s[0]<c[0]<s[1] and (len(s)<4 or s[2]<-c[1]<s[3]))]; assert G,(nome,k,j,'nessun pezzo in',s); pezzi.append((k,j,G,Molle27(G,q) if q.get('molle') else None)); MO+=[o for o,_ in G]
    def anim(f):
        A,H=fila27(f/1.25,DD)
        for k,j,G,mo in pezzi: M,al=A[k][j]; [setattr(o,'hide_render',M is None) for o,_ in G] if DD[k]['pezzi'][j].get('porta') else None; mo.piega(al) if mo else None; muovi27(G,M) if M is not None else None
        mani_in_scena27(MA,H)
    return dict(n=int(math.ceil((18*len(P)+1)*1.25)),anim=anim,camp=10,lastra=64,mobili=MO+MA['right'].O+MA['left'].O,mar=.02,fuori_no=tuple(p.nome for p in P)+('mano',))
class Molle27:
    def __init__(s,G,q):
        s.G=[]; s.q=q; s.a=None
        for o,m in G:
            if o.type!='MESH': continue
            o.data=o.data.copy(); n=len(o.data.vertices); v=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',v); M=np.array(m); w=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]; s.G.append((o,np.c_[w[:,0],w[:,2],-w[:,1]]/K,np.linalg.inv(M)))
    def piega(s,al):
        if al==s.a: return
        s.a=al
        for o,V,I in s.G: W=molle27(V,np.array(s.q['c']),al,s.q['molle']); w=np.c_[W[:,0],-W[:,2],W[:,1]]*K; o.data.vertices.foreach_set('co',(w@I[:3,:3].T+I[:3,3]).astype(np.float32).ravel()); o.data.update()
fila_mani27('a10_prima',[('guanti',guanti_paio27,dict(dritto=True)),('nastro_isolante',lambda: (rotolo27(),punta_nastro27()) and None,dict(dritto=True)),('panno27',lambda: panno27() and None,dict(dritto=True))],nuda=True)
fila_mani27('a10_fila_chiavi',['giratubi','pappagallo','chiave_rullino','chiave_fissa','forbice_tubi','tagliatubi','chiave_lavabo'])
fila_mani27('a10_fila_sottili',['cacciavite_taglio','cacciavite_croce',('brugole',lambda: (lambda e: (setattr(e,'matrix_basis',W0.copy()),brugole10(e)))(_vuoto10()),dict(lato='z',gira=180)),('cutter',lambda: cutter10() and None,dict(lato='x',gira=90)),'pinza_becchi',('matita_pennarello',matita_pennarello10),'spatola','spazzola_ferro','torcia','calibro'])
fila_mani27('a10_fila_fuori',[('livella',None,dict(lato='z',gira=90)),('seghetto',lambda: seghetto10(),dict(lato='z',gira=90)),'metro',('tester_due',tester27,dict(lato='y',gira=0)),('guanti',guanti27,dict(dritto=True)),'occhiali',('straccio_carta',straccio_carta10,dict(dritto=True))])
fila_mani27('a10_fila_ricambi',[('guarnizioni10',guarnizioni27,dict(lato='y',gira=0)),('oring10',oring27,dict(lato='y',gira=0)),('teflon_rotolo',teflon10,dict(lato='y',gira=0)),('canapa_pasta',canapa_pasta10,dict(dritto=True,gira=0)),('fascette10',fascette10,dict(lato='y',gira=0)),('flessibili',flessibili10,dict(lato='y',gira=0))])
# ---------- la scatola delle guarnizioni: ogni misura nella sua bustina, e il coperchio chiuso
def tavolo27(cam,W=60.,D=46.):
    T=_spazio_fila('tavolo.py'); luce_stanza('apartment',325,.75,[('finestra',(-9,-3,8),(0,0,0),(5,5),900,(1,.985,.95)),('riempi',(8,-8,7),(0,0,0),(6,6),260,(.95,.97,1)),('dietro',(2,9,6),(0,0,0),(7,2.4),260,(1,.96,.90))]); o=scatola('tavolo',v3(0,-1.6,-2),(19.,15.,.32),T['rovere_doghe'](),.03); o['nome']='tavolo'; _telo_fila(-W/2,W/2,-D/2,D/2,_tela_fila((.60,.565,.49))); cam_cm(*cam)
@ripresa
def a10_scatola():
    tavolo27(((1.2,46,31),(.2,3.4,0),56,10,(0,5,1))); TORCIA27((-16,40,26),(0,3,0),50.); w,h,d,t=9.4,7.6,7.4,'GUARNIZIONI'; O27=tr27((0,.2,0)); bl=mat('sca18_'+t[:5],c=(.06,.22,.50),r=.35,coat=.2)[0]; bi=mat('eti10',c=(.90,.90,.87),r=.6)[0]; nero=(.03,.03,.035); ne=(.030,.030,.032)
    e=_vuoto10('base27'); e.matrix_basis=W0@Matrix(O27); co=_vuoto10('cop27'); C_=[]
    def q(p,d_,m_,s_,pa): o=scatola('scatoletta',(0,0,0),d_,m_,s_); _cm10(o,pa,'scatoletta'); o.matrix_basis=Matrix.Translation(p); C_.append(o) if pa is co else None
    [q(*x,e) for x in (((0,.15,0),(w-.3,.3,d-.3),bl,.1),((0,3.05,d/2-.25),(w-.3,6.1,.2),bl,.06),((0,3.05,-d/2+.25),(w-.3,6.1,.2),bl,.06),((w/2-.25,3.05,0),(.2,6.1,d-.3),bl,.06),((-w/2+.25,3.05,0),(.2,6.1,d-.3),bl,.06),((0,h*.42,d/2-.13),(w*.82,h*.42,.05),bi,.0))]; g=min(w*.80/len(t)/.54,h*.40/1.25); scritta10(t,g/1.38,nero,Matrix.Translation((0,h*.42,d/2-.08)),e,'scatoletta')
    q((0,.8,0),(w,1.6,d),bl,.25,co); q((0,1.61,0),(w*.90,.05,d*.60),bi,.0,co); g=min(w*.90/len(t)/.54,d*.60/1.25); C_.append(scritta10(t,g/1.38,nero,Matrix.Translation((0,1.65,.05))@SU10,co,'scatoletta'))
    A=np.diag([.8,.8,.8,1.]); ST=tr27((0,-3.04,0))@ro27((1,0,0),90)@A; BU=[]
    for tx,r,s_,n_,z in (('3/4',1.20,.85,7,-3.35),('1/2',.925,.60,9,-2.05)): b=_vuoto10('bu27'); b.matrix_basis=W0@Matrix(O27@tr27((0,5.8,z))@ro27((1,0,0),-25)@ST); bustina10(b,0,0,tx,r,s_,.2,ne,n_,3)
    b=_vuoto10('bu27'); BU=bustina10(b,0,0,'3/8',.725,.40,.2,ne,10,1); MA={'right':mano27('right'),'left':mano27('left')}
    def anim(f):
        B,C,H=scatola27(f/1.25); [setattr(o,'hide_render',B is None) for o in BU]; [setattr(o,'hide_render',C is None) for o in C_]
        if B is not None: b.matrix_basis=W0@Matrix(O27@B@ST)
        if C is not None: co.matrix_basis=W0@Matrix(O27@C)
        mani_in_scena27(MA,[(l,g_,O27@T_,v) for l,g_,T_,v in H])
    return dict(n=53,anim=anim,camp=10,lastra=72,mobili=BU+C_+MA['right'].O+MA['left'].O,mar=.03,fuori_no=('mano','guarnizioni10','scatoletta'))

SB27=[]
def mano_sb(lato): H=mano27(lato); SB27.append(H); return H
def peli27(): [setattr(o,'hide_render',H.mo.hide_render) for H in SB27 for o in H.O[1:]]
def bolla27(O):
    bpy.context.view_layer.update(); L=[]
    for o in O:
        if o.get('nome')=='livella' and o.type=='MESH' and len(o.data.vertices)==1305: v=np.empty(1305*3,np.float32); o.data.vertices.foreach_get('co',v); d=np.ptp(v.reshape(-1,3),0); L.append((float(d.max()),int(np.argmax(d)),o))
    if L: _,k,o=max(L,key=lambda x:x[0]); a=(o.matrix_world.to_3x3()@Vector([1. if j==k else 0. for j in range(3)])).normalized(); o.matrix_world=Matrix.Translation(a*(1.75*K if a.z>0 else -1.75*K))@o.matrix_world
    return O
TORCIA27=lambda p,q,e=60.,l=.9: area('torcia27',v3(*p),v3(*q),(l,l),e,(1.,.97,.92))
def cutter27(): A_,c,C_,L_,S_,lama=cutter10(fuori=1.); [o.__setitem__('nome','cutter') for o in C_]; [o.__setitem__('nome','cursore10') for o in S_]; [o.__setitem__('nome','lama27') for o in L_]; c.matrix_basis=W0@Matrix(CUT27); return C_,L_,lama
CVI27=((-4,21,44),(-1.0,1.2,0),62,9,(-3,.6,.8))
@ripresa
def a10_cutter():
    SB27.clear(); bolla27(mucchio10(VCU10)); A_,c,C_,L_,S_,lama=cutter10(fuori=1.); [o.__setitem__('nome','cutter') for o in C_]; [o.__setitem__('nome','cursore10') for o in S_]; [o.__setitem__('nome','lama27') for o in L_]; H=ManoCutter10(); lama(1.)
    def anim(f):
        i=f/1.25; u=sm(fra(i,14,27)); p=Vector(CU10['tip'])+Vector((42*u,30*u,24*u)); B=base_cutter10(p,CU10['asse'],CU10['su']); c.matrix_basis=W0@B; H.metti(B,1.,80*(1-sm(fra(i,1,11.5))),1-sm(fra(i,8.6,12.)),0.); [setattr(o,'hide_render',bool(u>=.995)) for o in C_+H.O if u>=.995 or o in C_]; peli27()
    return dict(n=36,anim=anim,camp=10,lastra=76,mobili=C_+H.O,mar=.02,fuori_no=('cutter','cursore10','lama27','mano'))
@ripresa
def a10_chiude():
    stanza10(CVI27); TORCIA27((-16,34,40),(-2,1,0)); C_,L_,lama=cutter27(); MA={'right':mano27('right')}
    def anim(f): k,h=chiude27(f/1.25); lama(k); mani_in_scena27(MA,[h])
    return dict(n=40,anim=anim,camp=12,lastra=80,mobili=C_+MA['right'].O,mar=.03,fuori_no=('mano','cutter','cursore10','lama27'))
@ripresa
def a10_nastro():
    stanza10(CVI27); TORCIA27((-16,34,40),(-2,1,0)); C_,L_,lama=cutter27(); lama(1.); MA={'right':mano27('right'),'left':mano27('left')}; RO=rotolo27(); gi=rot27=ro27((0,0,1),-90); F0=fermi27(RO); ne=bpy.data.materials['nastro_i27']; NG=Nastro10([(0,0,0),(0,1,0)],(1,0,0),1.9,.035,150,'nastro_isolante',ne); NL=Nastro10([(0,0,0),(0,1,0)],(1,0,0),1.9,.028,24,'nastro_isolante',ne)
    def anim(f):
        D=nastro27(f/1.25); muovi27(F0,tr27(D['rotolo'])@rot27@tr27((0,-.95,0))); NG.metti(1.,[tuple(p) for p in D['giro']]) if len(D['giro'])>2 else setattr(NG.o,'hide_render',True); NL.metti(1.,[tuple(p) for p in D['libero']]); mani_in_scena27(MA,D['mani']); via=len(D['mani'])<2; [setattr(o,'hide_render',via) for o in RO+[NL.o]]
        if via and D['th']<1: NG.o.hide_render=True
    return dict(n=61,anim=anim,camp=12,lastra=80,mobili=RO+[NG.o,NL.o]+MA['right'].O+MA['left'].O,mar=.03,fuori_no=('mano','nastro_isolante'))
@ripresa
def a10_panno():
    stanza10(((2,42,27),(.6,5,-.6),50,11,(.6,7,0))); TORCIA27((-18,40,26),(0,5,0)); MA={'right':mano27('right',True),'left':mano27('left',True)}; c,d=PAD27; P=panno27(d[0],d[2],4,'panno27'); sc=d[1]/1.75; B=Matrix(tr27((c[0],c[1]-d[1]/2,c[2]))); FO=[]
    for o in P: o.data=o.data.copy(); n=len(o.data.vertices); v=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3)/K; FO.append((o,np.c_[v[:,0]+c[0],v[:,2]*sc+c[1]-d[1]/2,-v[:,1]+c[2]]))
    def anim(f):
        i=f/1.25; H,k=panno_mani27(i)
        for o,V in FO: W=V.copy(); q=np.exp(-((V[:,0]-PRE27[0])**2+(V[:,2]-PRE27[2])**2)/3.2); W[:,1]-=k*.42*q*np.clip((V[:,1]-(c[1]-d[1]/2))/d[1],0,1); o.data.vertices.foreach_set('co',(np.c_[W[:,0],-W[:,2],W[:,1]]*K).astype(np.float32).ravel()); o.data.update()
        mani_in_scena27(MA,H)
    return dict(n=30,anim=anim,camp=12,lastra=80,mobili=P+MA['right'].O+MA['left'].O,mar=.03,fuori_no=('mano','panno27'))
@ripresa
def a10_svuota():
    O=bolla27(mucchio10()); G={'pasta7':[],'chiave_rullino':[],'altri':[]}; [G[o.get('nome') if o.get('nome') in G else 'altri'].append(o) for o in O if not o.hide_render]; F={k:sciogli27(v) for k,v in G.items()}; MA={'right':mano27('right')}; TORCIA27((-14,74,46),(0,8,0),120.)
    def anim(f):
        D,H=svuota27(f/1.25)
        for k,M in D.items(): [setattr(o,'hide_render',M is None) for o,_ in F[k]]; muovi27(F[k],M) if M is not None else None
        mani_in_scena27(MA,H)
    return dict(n=49,anim=anim,camp=10,lastra=76,mobili=[o for v in F.values() for o,_ in v]+MA['right'].O,mar=.03,fuori_no=tuple(sorted({o.get('nome') for o in O if o.get('nome')}))+('mano',))
CRI27=((15,92,108),(.4,14.2,2.),49,11,(0,14,3))
@ripresa
def a10_riempie():
    stanza10(CRI27); borsa(y=-9); bpy.context.view_layer.update(); tasche_piene10(); L=cose10(-9.); TORCIA27((-16,84,70),(0,8,0),150.); SP={'livella':(0,0,-3.4),'seghetto':(0,0,-.35),'flessibili':(0,0,2.9),'busta10':(0,1.2,0),'straccio':(0,2.6,0)}; IX=dict(livella=(0,),fondo=(1,2),giratubi=(3,),chiavi=(4,5,6,7,8),croce=(10,),mezzo=(9,11,12,13,14,15,16,17,18),teflon=(21,),scatole=(19,20,22,23),sinistra=(25,),straccio=(24,),destra=(26,27,28),busta=(29,),rullino=(30,)); MA={'right':mano27('right'),'left':mano27('left')}
    F={k:[(o,Matrix(nel27(tr27(SP.get(o.get('nome'),(0,0,0)))))@m) for j in v for o,m in sciogli27(L[j].O)] for k,v in IX.items()}
    def anim(f):
        D,H=riempie27(f/1.25)
        for k,M in D.items(): [setattr(o,'hide_render',M is None) for o,_ in F[k]]; muovi27(F[k],M) if M is not None else None
        mani_in_scena27(MA,H)
    MO=[o for v in F.values() for o,_ in v]; return dict(n=160,anim=anim,camp=10,lastra=76,mobili=MO+MA['right'].O+MA['left'].O,mar=.02,fuori_no=tuple(sorted({o.get('nome') for o in MO if o.get('nome')}))+('mano',))

def ferro27(): return mat('ferro27',c=(.55,.56,.57),m=1.,r=.30)[0]
def rosso27(): return mat('gancio27',c=(.52,.05,.02),r=.38,coat=.25)[0]
def tubo27(P,r,m,nome,n=14): o=tubo([v3(*p) for p in P],r*K,n,m,nome); o['nome']=nome; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); return o
class Gancio27:
    def __init__(s): s.O=[tubo27(dolce_cm([tuple(p) for p in GAN27],12),.30,rosso27(),'gancio27'),tubo27([(-44.0,YS27-1.95,-46.4),(-44.0,YS27+1.95,-46.4)],.28,rosso27(),'gancio27')]; s.F=fermi27(s.O)
    def metti(s,M): muovi27(s.F,M)
class Anello27:
    def __init__(s,oc,piastra,viti,su=(0,1.,0)):
        fe=ferro27(); s.oc=np.array(oc,float); s.su=np.array(su,float); (c,d)=piastra; q=scatola('anello27',v3(*c),tuple(K*x for x in (d[0],d[2],d[1])),fe,.06*K); s.O=[q]
        for p,v in viti: t=cil('anello27',[(.001,0),(.42,0),(.36,.18),(.001,.22)],mat('vit_f',c=(.60,.60,.60),m=1.,r=.35)[0],18); t.matrix_world=Matrix.Translation(v3(*p))@Vector((0,0,1)).rotation_difference(Vector((v[0],-v[2],v[1])).normalized()).to_matrix().to_4x4(); s.O.append(t)
        s.an=tubo27([(0,1.9*math.cos(a),1.9*math.sin(a)) for a in np.linspace(0,2*math.pi,49)],.28,fe,'anello27'); s.F=fermi27([s.an]); s.O.append(s.an); [o.__setitem__('nome','anello27') for o in s.O]
    def occhiello(s,asse): a=np.array(asse,float); a/=np.linalg.norm(a); u=np.cross(a,(0,1.,0) if abs(a[1])<.9 else (0,0,1.)); u/=np.linalg.norm(u); w=np.cross(a,u); o=tubo27([s.oc+.62*(u*math.cos(t)+w*math.sin(t)) for t in np.linspace(0,2*math.pi,25)],.21,ferro27(),'anello27'); s.O.append(o); return s
    def metti(s,d): d=np.array(d,float); d/=np.linalg.norm(d); u=s.su-d*(s.su@d); u/=np.linalg.norm(u); M=np.eye(4); M[:3,:3]=np.c_[np.cross(u,d),u,d]; M[:3,3]=s.oc+d*1.9; muovi27(s.F,M)
def anello_montante27(z=-35.0,y=YS27): return Anello27((-45.2,y,z-1.1),((-45.75,y,z+.0),(.30,4.8,2.7)),[((-45.6,y+1.7,z+.2),(1,0,0)),((-45.6,y-1.7,z+.2),(1,0,0))]).occhiello((0,1,0))
class Fibbia27:
    def __init__(s):
        s.e=_vuoto10('fibbia27'); ac,n=mat('fib10',c=(.58,.59,.60),m=1.,r=.30); ne,_=mat('fibn27',c=(.035,.036,.040),r=.45); ro,_=mat('linguetta27',c=(.50,.045,.02),r=.42,coat=.15); s.O=[]
        def q(c,d,m,sm_=.08,padre=None,nome='fibbia10',rot=None): o=scatola('fibbia27',(0,0,0),d,m,sm_); _cm10(o,padre or s.e,nome); o.matrix_basis=Matrix.Translation(c)@(rot or Matrix.Identity(4)); s.O.append(o); return o
        q((-.35,0,0),(.22,4.5,5.6),ac); [q((.35,y,0),(1.6,.26,5.6),ac,.1) for y in (-2.2,2.2)]; q((.25,0,-2.45),(.45,4.3,.45),ac,.12)
        for y in (-1,1): V,F=tornio([(.001,-.16),(.42,-.16),(.42,.10),(.001,.16)],24); o=_cm10(oggetto('perno27',[(a,y*2.36+c*y,b) for a,b,c in V],F,ac),s.e,'fibbia10'); o.matrix_basis=Matrix.Translation((.72,0,-.2)); s.O.append(o)
        s.le=_vuoto10('leva27'); s.le.parent=s.e; s.le.matrix_parent_inverse=Matrix.Identity(4); q((.05,0,.45),(.42,3.8,3.9),ne,.14,s.le); q((.42,0,2.2),(.36,3.8,1.5),ro,.14,s.le,'linguetta27'); [q((.62,0,1.72+.32*i),(.10,3.0,.13),ro,.04,s.le,'linguetta27') for i in range(4)]; [q((-.30,0,-1.2+.30*i),(.26,3.5,.14),ac,.03,s.le) for i in range(4)]
    def metti(s,M,g): s.e.matrix_basis=W0@Matrix(np.array(M,float)); s.le.matrix_basis=Matrix.Translation((.72,0,-.2))@RY10(g)
def nastro27v(n=110,nome='cinghie',w=(0,1,0)): return Nastro10([(0,0,0),(0,0,1)],w,3.4,.20,n,nome)
def scritta27(testo,e,M,nome,w=17.2,h=3.5):
    k=bpy.data.curves.new('t27','FONT'); k.body=testo; k.size=4.; k.align_x='CENTER'; k.font=bpy.data.fonts.load('/home/claude/corso/fabbrica/caratteri/kalam-latin-700-normal.ttf',check_existing=True); m=bpy.data.materials.get('penn27') or mat('penn27',c=(.022,.023,.028),r=.45)[0]; k.materials.append(m); q=bpy.data.objects.new('t27',k); bpy.context.scene.collection.objects.link(q); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(q); me.materials.clear(); me.materials.append(m)
    V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); a,b=V.min(0),V.max(0); V=(V-(a+b)/2)*min(w/(b[0]-a[0]),h/(b[1]-a[1])); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.update(); o=bpy.data.objects.new('nome27',me); bpy.context.scene.collection.objects.link(o); _cm10(o,e,nome); o.matrix_basis=M; return o
def con_nome27(G,O,testo,y,dz,nome='cassetta_f',w=17.2,h=3.5):
    if testo: e=_vuoto10('n27'); e.parent=G; e.matrix_parent_inverse=Matrix.Identity(4); e.matrix_basis=W0.copy(); O=O+[scritta27(testo,e,Matrix.Translation((0,y,dz+.05)),nome,w,h)]
    return [o for o in O if o.type=='MESH']
def cassetta27(t,c,z,lato=-1,y=59.6,h=28): O,G=cassetta_f('',c,w=44,h=h,d=32); G.matrix_world=Matrix.Translation(v3(lato*XC10,y+12.*h/26.,z))@Matrix.Rotation(math.radians(-lato*90),4,'Z'); return con_nome27(G,O,t,-2.2*h/26.,13.98*32/30.)
NOMI27=(('SCARICHI','#7b7f83'),('RACCORDI','#2a5a9c'),('SIFONI','#7b7f83'),('VALVOLE','#b02a1c'),('RUBINETTI','#b02a1c'),('SILICONE','#d8a11c'),('COLLA','#2f7a3c'),('CEMENTO','#2f7a3c'),('RAME','#c1601f'),('VITI','#2a5a9c'),('TASSELLI','#7b7f83'),('STRACCI',None))
def ripiano27(salta=(),lato=-1): q=0 if lato<0 else 6; return [o for j,z in enumerate(ZC10) if j not in salta for o in cassetta27(*NOMI27[q+j],z,lato)]+[o for j,z in enumerate(ZC10) for o in cassetta27(*NOMI27[q+3+j],z,lato,y=YC10[1],h=26)]
def dentro27(cam,torcia,e=130.): furgone(cam,luce=1.1); scaffale_f(-1); scaffale_f(1); TORCIA27(*torcia,e,1.4)
@ripresa
def a10_vuoto(): furgone(); scaffale_f(-1); scaffale_f(1); barre27(); ganci_soli27(); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
def barre27(): al,_=mat('alu_f',c=(.70,.71,.72),m=1.,r=.34); return [scat('barra27',-42,36,150.4,153,z-1.6,z+1.6,al,.3) for z in (-236,-130,-24)]
@ripresa
def a10_cassetta():
    dentro27(((40,120,-106),(-60,68,-108),38,10,(-50,72,-108)),((22,140,-70),(-60,66,-108))); ripiano27((1,)); C=cassetta27('','#2a5a9c',ZC10[1]); F=sciogli27(C); MA={'right':mano27('right',manica=60.),'left':mano27('left',manica=60.)}
    def anim(f): M,H=carica27(f/1.25); [setattr(o,'hide_render',M is None) for o in C]; muovi27(F,M) if M is not None else None; mani_in_scena27(MA,H)
    return dict(n=24,anim=anim,camp=10,lastra=72,mobili=C+MA['right'].O+MA['left'].O,mar=.03,fuori_no=('mano','cassetta_f'))
def valigia27(x,z,testo='PRESSATRICE'): O,G=cassetta_f('',None,w=33,h=28,d=38,tipo='valig9'); G.matrix_world=Matrix.Translation(v3(x,7.7+16.8,z))@Matrix.Rotation(math.radians(90 if x<0 else -90),4,'Z'); return con_nome27(G,O,testo,-1.2*28/26.,6.95*38/30.)
CC27=np.array((-64.6,7.7,-57.))
def chimici27(lato=-1,testo='CANDEGGINA',c=(.10,.16,.30),bomba=True):
    a,b,s=bottiglie10(); C=cassa10(0,0,0,32,30,12,c,'chimici10',testo); e=C[0].parent; e.matrix_basis=W0@Matrix(tr27((lato*64.6,7.7,-57.))@ro27((0,1,0),-lato*90)); [setattr(o,'hide_render',True) for o in (b+s if lato<0 else a+s)]; B=posa_giu10(a if lato<0 else b,lato*64.6,8.5,-52.,90 if lato<0 else -90); S=[]
    if bomba and lato<0: [setattr(o,'hide_render',False) for o in s]; can=[o for o in s]; P=np.concatenate([np.array([tuple(o.matrix_world@v.co) for v in o.data.vertices]) for o in can])/K; k=max(can,key=lambda o:len(o.data.vertices)); Q=np.array([tuple(k.matrix_world@v.co) for v in k.data.vertices])/K; cc=np.array(((Q[:,0].min()+Q[:,0].max())/2,P[:,2].min(),-(Q[:,1].min()+Q[:,1].max())/2)); q=nel27(tr27((-62.4,8.5,-66.))@ro27((0,1,0),35.)@tr27(-cc)); F=sciogli27(can); [setattr(o,'matrix_world',q@m) for o,m in F]; S=can
    return C+B,S
@ripresa
def a10_sotto():
    dentro27(((36,76,-78),(-58,21,-78),35,10,(-50,20,-78)),((26,96,-44),(-60,16,-80))); V=valigia27(-64.6,-98); C,S=chimici27(); prima=set(bpy.data.objects); legata27(-1,16.5,47.9); bpy.context.view_layer.update(); CG=[o for o in bpy.data.objects if o not in prima and o.type=='MESH']; FV,FC,FS=sciogli27(V),sciogli27(C),sciogli27(S); MA={'right':mano27('right',manica=60.),'left':mano27('left',manica=60.)}
    def anim(f):
        a,b,c,H=sotto27(f/1.25); [setattr(o,'hide_render',f/1.25<39.9) for o in CG]
        for F,M in ((FV,a),(FC,b),(FS,c)): [setattr(o,'hide_render',M is None) for o,_ in F]; muovi27(F,M) if M is not None else None
        mani_in_scena27(MA,H)
    MO=V+C+S+CG; return dict(n=73,anim=anim,camp=10,lastra=72,mobili=MO+MA['right'].O+MA['left'].O,mar=.03,fuori_no=('mano','cassetta_f','chimici10','candeggina10','spray10','cinghie','fibbia10','linguetta27','gancio27','anello27'))

# ---------- il nome sulla cassetta: la mano lo scrive con il pennarello
LX27,LY27,LZ27=-49.55,70.15,-108.
class Pennarello27:
    def __init__(s,tipo='pennarello',nome='pennarello27'):
        A_,c=attrezzo(tipo); c.matrix_basis=Matrix.Identity(4); bpy.context.view_layer.update(); O=[o for o in A_.oggetti('a.'+tipo) if o.type=='MESH' and not o.hide_render]; P=np.concatenate([np.array([tuple(o.matrix_world@v.co) for v in o.data.vertices]) for o in O]); lo,hi=P.min(0),P.max(0); k=int(np.argmax(hi-lo)); m=(lo+hi)/2; L=hi[k]-lo[k]; r=lambda q: np.linalg.norm(np.delete(P[q]-m,k,1),axis=1).max() if q.any() else 0.; a=r(P[:,k]<lo[k]+L*.03); b=r(P[:,k]>hi[k]-L*.03); su=1. if a<b else -1.; Y=np.zeros(3); Y[k]=su; X=np.zeros(3); X[(k+1)%3]=1.; Q=np.c_[X,Y,np.cross(X,Y)]; pu=m-Y*L/2; sc=1. if L>5 else 1/K
        B=np.eye(4); B[:3,:3]=Q.T*sc; B[:3,3]=-Q.T@pu*sc; s.F=[(o,Matrix(np.array(W0)@B)@o.matrix_world.copy()) for o in O]; s.O=O; s.lungo=L*sc
        for o in O: o.parent=None; o['nome']=nome
    def metti(s,M,via=False): q=nel27(M); [(setattr(o,'matrix_world',q@m),setattr(o,'hide_render',via)) for o,m in s.F]
def penna_M27(p,d,giu): d=np.array(d,float); d/=np.linalg.norm(d); g=np.array(giu,float); g=g-d*(g@d); g/=np.linalg.norm(g); M=np.eye(4); M[:3,:3]=np.c_[g,d,np.cross(g,d)]; M[:3,3]=p; return M
def verso27(T,b,mx=16.):
    b=np.array(b,float); b/=np.linalg.norm(b); y=np.array(T)[:3,1]
    for w in np.linspace(0,1,41):
        q=b*(1-w)+y*w; q/=np.linalg.norm(q)
        if q@y>math.cos(math.radians(mx)): break
    return q
class Riga27:
    def __init__(s,testo,x,y,w,h,W,c=(24,26,32),k='manob',giri=2.3):
        F_=car(k,int(h*W*1.6)); b=F_.getbbox(testo); q=min(w*W/(b[2]-b[0]),h*W/(b[3]-b[1])); F_=car(k,int(h*W*1.6*q)); b=F_.getbbox(testo); s.m=Image.new('L',(b[2]-b[0]+4,b[3]-b[1]+4),0); ImageDraw.Draw(s.m).text((2-b[0],2-b[1]),testo,font=F_,fill=255); s.A=np.array(s.m); s.x0,s.y0=int(x*W-s.m.width/2),int(y*W-s.m.height/2); s.W=W; s.c=c; s.n=giri*len(testo); n=s.A.shape[1]; R=[np.where(s.A[:,j]>90)[0] for j in range(n)]; ok=[j for j in range(n) if len(R[j])]; s.lo=np.interp(range(n),ok,[R[j].min() for j in ok]); s.hi=np.interp(range(n),ok,[R[j].max() for j in ok])
    def punta(s,u): n=s.A.shape[1]; j=min(n-1,max(0,int(u*(n-1)))); t=.5-.5*math.cos(2*math.pi*s.n*u*.5); return (s.x0+j)/s.W,(s.y0+s.lo[j]+(s.hi[j]-s.lo[j])*t)/s.W
    def metti(s,I,u):
        if u>0: j=int(round(u*s.A.shape[1])); m=s.A.copy(); m[:,j:]=0; I.paste(Image.new('RGB',s.m.size,s.c),(s.x0,s.y0),Image.fromarray(m))
        return s.punta(u)
@ripresa
def a10_nome():
    dentro27(((-4,87,-105),(-49,70.6,-108.5),44,10,(-49,70,-108)),((6,120,-72),(-49,70,-108)),80.); ripiano27((1,)); cassetta27('','#2a5a9c',ZC10[1]); W=60; E=Foglio(20.,7.4,ppc=W,seme=5,nome='etichetta27',ruga=0.); E.M=nel27(np.array([[0,1,0,LX27+.03],[0,0,-1,LY27],[-1,0,0,LZ27],[0,0,0,1.]])); E.o.matrix_world=E.M; B=E.vuoto((244,242,234)); ImageDraw.Draw(B).rounded_rectangle((8,8,B.width-9,B.height-9),18,outline=(40,44,48),width=6); R=Riga27('RACCORDI',10.,3.7,17.2,3.5,W); PE=Pennarello27(); MA={'right':mano27('right',manica=60.)}; g,Tp=PR27['pen_m']
    def foglio(f): I=B.copy(); R.metti(I,min(1.,max(0.,(f/1.25-6)/20.))); return I
    def anim(f):
        i=f/1.25; u=min(1.,max(0.,(i-6)/20.)); E.mostra(foglio(f),round(f*2)); x,y=R.punta(u); p=np.array(E.dove(x*W,y*W))+np.array((.03,0,0)); v=1-S27((i+.5)/6.2)+S27((i-28)/7.); al=1.2*S27((i-26)/1.8)+.8*(1-S27((i-4.6)/1.4)); M=penna_M27(p+np.array((1.,.15,0))*al+np.array((26.,-24.,-26.))*v,(.72,-.30,-.62),(-.45,-.85,-.2)); T=M@tr27((0,3.5,0))@Tp; PE.metti(M,v>.985); mani_in_scena27(MA,[('right',g,T,verso27(T,(.45,-.62,-.64)))] if v<.985 else [])
    return dict(n=45,anim=anim,camp=10,lastra=72,mobili=[E.o]+PE.O+MA['right'].O,mar=.03,fuori_no=('mano','pennarello27','etichetta27'),**solo_bozza27(schermo=dict(o=E.o,img=foglio)))
def solo_bozza27(**k): return k if os.environ.get('RIP') or os.environ.get('RIP18') or os.environ.get('CARTA') else {}
# ---------- le cinghie: dove si agganciano, come si chiudono, come si riaprono
def corda27(E,b,k,u0=.0): a=np.array(E,float); b=np.array(b,float); return [a+(b-a)*t+np.array((.9*math.sin(math.pi*t),-9.2*math.sin(math.pi*t)**1.2,0))*k for t in np.linspace(u0,1,9)]
@ripresa
def a10_aggancia():
    dentro27(((-6,92,-46),(-46,78.6,-43.5),42,10,(-44.5,79,-41)),((2,116,-20),(-46,78,-44)),70.); ripiano27(); AN=anello_montante27(); G=Gancio27(); NA=nastro27v(); MA={'right':mano27('right',manica=60.)}
    def anim(f): Mg,da,P,H=lasciato27(f/1.25); G.metti(Mg); AN.metti(da); NA.metti(1.,dolce10([tuple(p) for p in P])); mani_in_scena27(MA,H)
    return dict(n=34,anim=anim,camp=10,lastra=72,mobili=G.O+[AN.an,NA.o]+MA['right'].O,mar=.03,fuori_no=('mano','cinghie','gancio27','anello27'))
@ripresa
def a10_cinghia():
    dentro27(((28,101,-87),(-46,75.5,-89),32,10,(-47,79,-88)),((14,124,-46),(-48,76,-88)),110.); ripiano27((1,)); C=cassetta27('RACCORDI','#2a5a9c',ZC10[1]); F=sciogli27(C); AN=anello_montante27(); G=Gancio27(); FB=Fibbia27(); LU,CO,CP=nastro27v(),nastro27v(60),nastro27v(90); MA={'right':mano27('right',manica=60.),'left':mano27('left',manica=60.)}
    def anim(f):
        D=cinghia27(f/1.25); Mg,da=molle_g27(D['k']); G.metti(Mg); AN.metti(da); FB.metti(tr27(D['b']),D['leva']); LU.metti(1.,dolce10([tuple(p) for p in D['LU']])); CO.metti(1.,dolce10([tuple(p) for p in D['CO']])); CP.o.hide_render=D['CP'] is None
        if D['CP'] is not None: CP.metti(1.,dolce10([tuple(p) for p in D['CP']]),pugno=D['pugno'])
        muovi27(F,tr27((D['tira'],0,0))); mani_in_scena27(MA,D['mani'])
    return dict(n=96,anim=anim,camp=10,lastra=72,mobili=FB.O+G.O+[AN.an,LU.o,CO.o,CP.o]+C+MA['right'].O+MA['left'].O,mar=.02,fuori_no=('mano','cinghie','fibbia10','linguetta27','cassetta_f','gancio27','anello27'))
TU27=((-14.,154.15,1.1,'r',0),(-10.63,155.55,2.5,'g',1),(-6.11,155.05,2.,'g',0),(-2.06,155.05,2.,'g',1),(4.63,158.55,5.5,'a',0),(-7.75,157.62,1.,'b',2),(-4.08,157.33,1.,'b',2),(-1.79,157.99,.9,'r',2))
def mazzo27(): return tubi_f([(((x,y,-250),(x,y,-14. if k=='r' else -6.2)) if v==0 else ((x,y,-14),(x,y,-257.8)) if v==1 else ((x,y,-240),(x,y,-22.2)))+(r,k) for x,y,r,k,v in TU27])
def giro27(sopra=0.):
    from scipy.spatial import ConvexHull; P=np.array([(x+(r+.1)*math.cos(a),y+(r+.1)*math.sin(a)) for x,y,r,_,_ in TU27 for a in np.linspace(0,2*math.pi,48,endpoint=False)]); xl,xr=P[:,0].min(),P[:,0].max(); Q=np.vstack([P[P[:,1]>153],[(xl,150.25),(xr,150.25)]]); X=Q[ConvexHull(Q).vertices]; X=np.roll(X,-int(np.argmin(X[:,1]-X[:,0]*.01)),axis=0)
    if sopra: X=X[X[:,1]>150.25+sopra]; X=X[np.argsort(np.arctan2(X[:,1]-150.25,X[:,0]+2))]; return xl,xr,np.vstack([[(xr,150.25+sopra)],X,[(xl,150.25+sopra)]])
    return xl,xr,np.vstack([[((xl+xr)/2,150.25)],X,[((xl+xr)/2,150.25)]])
def cinghia_fissa27(z): _,_,X=giro27(); return Nastro10([(a,b,z) for a,b in X],(0,0,1),3.4,.20,160)
@ripresa
def a10_tubi():
    dentro27(((5,122,30),(-1.5,150.5,-24),36,10,(-2,151,-24)),((-22,112,34),(-2,152,-24)),110.); barre27(); mazzo27(); cinghia_fissa27(-130.); xl,xr,X=giro27(4.); Nastro10([(a,b,-24.) for a,b in X],(0,0,1),3.4,.20,140); FB=Fibbia27(); LU,CO,CP=nastro27v(80,w=(0,0,1)),nastro27v(50,w=(0,0,1)),nastro27v(80,w=(0,0,1)); MA={'right':mano27('right',manica=60.),'left':mano27('left',manica=60.)}
    def anim(f):
        D=tubi27(f/1.25,xl,xr); FB.metti(D['M'],D['leva']); LU.metti(1.,dolce10([tuple(p) for p in D['LU']])); CO.metti(1.,dolce10([tuple(p) for p in D['CO']])); CP.w=D['M'][:3,1]; CP.metti(1.,dolce10([tuple(p) for p in D['CP']]),pugno=D['pugno']); mani_in_scena27(MA,D['mani'])
    return dict(n=33,anim=anim,camp=10,lastra=72,mobili=FB.O+[LU.o,CO.o,CP.o]+MA['right'].O+MA['left'].O,mar=.02,fuori_no=('mano','cinghie','fibbia10','linguetta27'))
# ---------- il furgone pieno, e la borsa vicino alla porta
def ganci_soli27(lati=(-1,1)):
    for l in lati:
        for y in (16.5,79.5,127.): A=Anello27((l*45.2,y,-36.1),((l*45.75,y,-35.),(.30,4.8,2.7)),[((l*45.6,y+1.7,-34.8),(-l,0,0)),((l*45.6,y-1.7,-34.8),(-l,0,0))]).occhiello((0,1,0)); a=anello27d(15.); A.metti((-l*a[0],a[1],a[2]))
def legata27(lato,y,xf):
    l=lato; A=Anello27((l*45.2,y,-36.1),((l*45.75,y,-35.),(.30,4.8,2.7)),[((l*45.6,y+1.7,-34.8),(-l,0,0)),((l*45.6,y-1.7,-34.8),(-l,0,0))]).occhiello((0,1,0)); A.metti((-l*.158,0,-.987)); G=Gancio27(); G.metti(tr27((0,y-YS27,0))@np.diag([-l,1.,1.,1.]))
    b=np.array((l*(xf-.55),y,-84.)); FB=Fibbia27(); FB.metti(tr27(b) if l<0 else tr27(b)@ro27((0,1,0),180)@ro27((1,0,0),0),12.); N_=[nastro27v(60),nastro27v(60),nastro27v(40)]; E=np.array((l*44.,y,-46.6)); N_[0].metti(1.,[tuple(E+(b-E)*t) for t in np.linspace(0,1,12)]); N_[1].metti(1.,dolce10([tuple(b),(l*xf,y,-98.),(l*xf,y,-160.),(l*(xf-.2),y,-225.),(l*46.4,y,-244.)])); N_[2].metti(1.,dolce10([tuple(b+np.array((-l*.4,0,-3.))),tuple(b+np.array((-l*1.4,-1.6,-6.))),tuple(b+np.array((-l*1.6,-9.,-8.))),tuple(b+np.array((-l*1.4,-19.,-8.4)))]))
def medicazione27():
    medicazione10(64,86.95,-46,.80); Nastro10([(a,b,-44.2) for a,b in ((64.,59.38),(78.8,59.38),(79.05,60.4),(81.05,85.8),(81.04,86.5),(74.1,101.0),(73.75,101.5),(54.25,101.5),(53.9,101.0),(47.7,86.7),(47.68,83.0),(49.95,60.4),(50.4,59.6),(51.2,59.38),(64.,59.38))],(0,0,1),1.8,.15,220)
def carico27():
    ripiano27(); ripiano27(lato=1); valigia27(-64.6,-98); valigia27(-64.6,-150,'TRAPANO'); valigia27(64.6,-98,'POMPA PROVA'); valigia27(64.6,-150,'MARTELLO'); chimici27(-1,bomba=True); chimici27(1,'ANTICALCARE',(.34,.06,.04)); barre27(); mazzo27(); [cinghia_fissa27(z) for z in (-130.,-24.)]; medicazione27()
    for l in (-1,1): legata27(l,79.5,48.2); legata27(l,127.,48.4); legata27(l,16.5,47.9)
BC27=((44,96,88),(-23,27,-32),42,10,(-28,30,-24))
class Borsa27:
    def __init__(s):
        prima=set(bpy.data.objects); borsa(y=-9); bpy.context.view_layer.update(); tasche_piene10(); cose10(-9.); bpy.context.view_layer.update(); O=[o for o in bpy.data.objects if o not in prima and o.type=='MESH' and not o.hide_render]; s.F=sciogli27(O); s.O=O; s.AN=Anello27(OCC27,((-47.3,47.,-33.45),(2.6,4.6,.35)),[((-47.3,48.6,-33.25),(0,0,1)),((-47.3,45.4,-33.25),(0,0,1))],su=tuple(AGG27[:3,1])).occhiello((0,1,0)); s.G=Gancio27(); s.N=nastro27v(90)
    def metti(s,i):
        M,G,P,H=borsa27(i); muovi27(s.F,M@BOR27); s.AN.metti(AGG27[:3,:3]@anello_i27(i-22.)); s.G.metti(G); s.N.w=G[:3,1]; s.N.metti(1.,dolce10([tuple(p) for p in P])); return H
def _borsa27(cam,torcia,e,da,n):
    furgone(cam,luce=1.1); scaffale_f(-1); scaffale_f(1); TORCIA27(*torcia,e,1.4); carico27(); BO=Borsa27(); MA={'right':mano27('right',manica=120.)}
    def anim(f): mani_in_scena27(MA,BO.metti(f/1.25+da))
    return dict(n=n,anim=anim,camp=10,lastra=72,mobili=BO.O+BO.AN.O+BO.G.O+[BO.N.o]+MA['right'].O,mar=.03,fuori_no=tuple(sorted({o.get('nome') for o in BO.O if o.get('nome')}))+('mano','cinghie','gancio27','anello27'))
@ripresa
def a10_borsa(): return _borsa27(BC27,((24,112,80),(-28,24,-30)),150.,0.,26)
@ripresa
def a10_lega(): return _borsa27(((14,92,-2),(-42.,44.5,-27),66,10,(-45,46,-31)),((16,112,34),(-42,44,-28)),110.,22.,34)
@ripresa
def a10_pieno(): furgone(); scaffale_f(-1); scaffale_f(1); carico27(); B=Borsa27(); B.metti(48.); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
# ---------- la lista: la mano scrive quello che è finito
@ripresa
def a10_lista():
    exec(compile(open('/home/claude/corso/lezioni/O01/vere.py').read(),'O01/vere.py','exec'),globals()); tavolo_vero(C_DOC,tazza=False); C=Foglio(21,29.7,0,8.6,1.2,ppc=48,seme=4,nome='foglio9',ruga=.6); W=C.ppc
    def fine(d,W,y): [(d.ellipse((1.9*W,(yy+.35)*W,2.4*W,(yy+.85)*W),fill=(84,90,98)),d.line((3.2*W,(yy+1.25)*W,19.2*W,(yy+1.25)*W),fill=(170,176,182),width=2)) for yy in (5.9,7.9,9.9)]
    B,_=documento('Da comprare',(),fine=fine); G=[W_(6*1.25,19*1.25,3.4,5.75,'Guarnizioni da mezzo pollice',1.0),W_(24*1.25,35*1.25,3.4,7.75,'Teflon, 2 rotoli',1.0),W_(39*1.25,50*1.25,3.4,9.75,'Pasta sigillante',1.0)]; zg=zona_gesti(G); inquadra(angoli(C,(min(1.2,zg[0]-.4),.7,19.8,12.4))+[C.dove(0,-.9*48),C.dove(21*48,-.9*48)],(.05,.83,.56),marg=(.05,.05)); PE=Penna(); MA={'right':mano27('right',True,manica=60.)}; g,Tp=PR27['pen_b']
    def foglio(f): I=B.copy(); disegna_gesti(I,G,f,W); return I
    def anim(f):
        i=f/1.25; C.mostra(foglio(f),round(f*2)); (x,y),su=penna_su_gesti(G,f); v=1-S27((i+.5)/6.)+S27((i-51.5)/6.); p=np.array(C.dove(x*W,y*W))+np.array((0,su,0))+np.array((22.,7.,26.))*v; M=penna_M27(p,(.465,.743,.481),(.80,-.58,.15)); PE.p.matrix_world=nel27(M); T=M@tr27((0,3.5,0))@Tp; mani_in_scena27(MA,[('right',g,T,verso27(T,(.55,.10,.83),24.))] if v<.985 else []); [setattr(o,'hide_render',v>=.985) for o in PE.O]
    return dict(n=73,anim=anim,camp=10,lastra=44,mobili=[C.o]+PE.O+MA['right'].O,mar=.02,fuori_no=('mano','penna9'),vero='superfici',**solo_bozza27(schermo=dict(o=C.o,img=foglio)))

# ---------- la sera: la pulizia della chiave è quella di ieri (nuove18.py), con la mano nuova
_pulisce18=a10_pulisce
@ripresa
def a10_pulisce():
    SB27.clear(); d=_pulisce18(); base=d['anim']; d['anim']=lambda f: (base(f),peli27()); return d
@ripresa
def a10_disordine():
    bolla27(mucchio10(C10)); A_,c,C_,L_,S_,lama=cutter10(fuori=1.); [o.__setitem__('nome','cutter') for o in C_]; [o.__setitem__('nome','cursore10') for o in S_]; [o.__setitem__('nome','lama27') for o in L_]; lama(1.); c.matrix_basis=W0@base_cutter10(Vector(CU10['tip']),CU10['asse'],CU10['su']); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a10_fondo():
    stanza10(((1.5,98,15.5),(0,-4,7.0),62,12,(0,-4,7))); borsa(y=-9); L=cose10(-9.); SP={'livella':(0,0,-3.4),'seghetto':(0,0,-.35),'flessibili':(0,0,2.9)}
    for j,x in enumerate(L):
        for o,m in fermi27([q for q in x.O if hasattr(q,'hide_render')]):
            if j>2: o.hide_render=True
            else: o.parent=None; o.matrix_world=nel27(tr27(SP.get(o.get('nome'),(0,0,0))))@m
    return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a10_punte():
    D=json.load(open('/home/claude/corso/lezioni/A10/punte27.json')); a,b,mm=D['cam']; tavolo27((tuple(a),tuple(b),mm,14,(0,19.,8.6))); TORCIA27((-16,48,36),(0,19,8),42.,.7); MA={'right':mano27('right'),'left':mano27('left')}; H=[]
    for lato,nome in (('right','cacciavite_croce'),('left','cacciavite_taglio')): q=D['mani'][lato]; p=Pezzo_fila(nome); p.alza(0.); vera_punta27(p); M=np.array(q['M'],float); muovi27(sciogli27(p.O),M); H.append((lato,np.array(q['g'],float),M@np.array(q['T'],float),np.array(q['b'],float)))
    mani_in_scena27(MA,H); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
