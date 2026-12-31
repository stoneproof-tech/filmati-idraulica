
import sys; sys.path.insert(0,'/home/claude/corso/prova_foto'); import modelli as MO; from modelli import gomma_foto,faggio,profilo_coppa,MV,ghiera_fine,pp_foto,corpo_foto,tazza_foto
exec(compile(open('/home/claude/corso/blender_prova/filetto_sifone.py').read(),'filetto_sifone.py','exec'),globals())
Q.update(testa0=-3.42,testa1=-4.29,esce=-3.69,fondo=-5.155,pesca=-4.85)
def fuori(o): bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def gira_x(o,x,z,y=0): o.rotation_euler=(0,math.pi/2,0); o.location=(x,y,z); return o
def corrugato(P,R=.166,onda=.020,passo=.052,m=None,smussa=.6):
    C=curva(P,.02,smussa); L=[0]; [L.append(L[-1]+(b-a).length) for a,b in zip(C,C[1:])]; T=np.arange(0,L[-1],passo/6); C=np.array(C); return tubo([tuple(np.interp(t,L,C[:,i]) for i in range(3)) for t in T],[R+onda*(.5+.5*math.cos(2*math.pi*t/passo)) for t in T],32,m)
def sifone_n(m,nero,scuro,verso_muro=True):
    O={}; A=lambda k,o: O.setdefault(k,[]).append(nm(o,k)) or o; T,E=Q['tee'],Q['esce']; G=lambda x,z0,z1,R=.332,r=.205,c=50: A('ghiera',ghiera_fine('ghiera',x,z0,z1,R,r,m,c))
    for cx in CX:
        V,F=tornio([(.60,ZF+.02),(.60,ZF-.03),(.545,ZF-.05),(.535,ZF-.30),(.50,ZF-.40),(.42,ZF-.47),(.30,ZF-.50),(.24,ZF-.52),(.235,ZF-.74),(.001,ZF-.74)],80); o=oggetto('piletta_sotto',V,F,m); o.location=(cx,0,0); A('piletta',o); A('ghiera',ghiera_fine('ghiera',cx,ZF-.16,ZF-.03,.665,.53,m,76,bordo=.012)); G(cx,ZF-.86,ZF-.62); A('tubo',tubo([(cx,0,ZF-.7),(cx,0,T+.1 if cx==0 else T+.42)],.20,64,m))
    A('tubo',tubo(curva([(-3.9,0,T+.44),(-3.9,0,T+.02),(-3.3,0,T+.01)],.03,.34),.225,64,m)); G(-3.9,T+.34,T+.57); A('unione',tubo([(-3.32,0,T+.01),(-.3,0,T-.03)],.20,64,m))
    for x,z in ((-3.22,T+.01),(-.54,T-.03)): gira_x(G(0,-.13,.13),x,z)
    V,F=tornio([(.205,T+.24),(.262,T+.24),(.262,T-.24),(.205,T-.24)],64,True); A('unione',oggetto('tee',V,F,m)); G(0,T+.22,T+.44); A('unione',tubo([(-.2,0,T-.03),(-.46,0,T-.03)],.262,64,m))
    G(0,Q['testa0']-.03,Q['testa0']+.20); A('sifone',fuori(corpo_foto(m,Q['testa0'],Q['testa1']+.10))); V,F=tornio([(.19,Q['testa0']),(.19,Q['pesca']),(.165,Q['pesca']),(.165,Q['testa0'])],56,True); A('sifone',oggetto('pescante',V,F,m))
    A('attacco',tubo([(-1.35,0,T+.1),(-1.35,-.02,T+.44)],.138,40,m)); g=A('attacco',ghiera_fine('attacco',-1.35,T+.36,T+.63,.245,.13,m,42)); g['nome']='attacco'; g.location.y=-.02
    z=E; A('scarico',tubo([(.25,0,z),(.42,0,z),(.44,0,z),(.54,0,z)],[.285,.285,.262,.262],64,m)); gira_x(G(0,-.15,.15,.340,.205,52),.58,z); A('scarico',tubo(curva([(.60,0,z),(1.30,0,z-.02),(1.30,2.6,z-.10)],.03,.40),.20,56,m)); V,F=tornio([(.21,-.03),(.40,-.03),(.445,.0),(.40,.06),(.30,.10),(.21,.11)],72,True); r=oggetto('rosone',V,F,m); r.rotation_euler=(math.pi/2,0,0); r.location=(1.30,2.64,z-.10); A('scarico',r); return O
def bicchiere_n(m):
    o=fuori(tazza_foto(m)); g,n=mat('grasso_d',c=(.10,.075,.04),r=.25,coat=.6); tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':6.0,'Detail':7.0,'Roughness':.65}); q=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.40,'From Max':.62}); x=n('ShaderNodeMix',{0:q.outputs[0]},data_type='RGBA'); x.inputs[6].default_value=(.42,.36,.24,1); x.inputs[7].default_value=(.055,.040,.022,1); n.su('Base Color',x.outputs[2]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.5,'Distance':.04}); n.su('Normal',b.outputs[0]); o.data.materials.append(g)
    for p in o.data.polygons:
        c=p.center; r=math.hypot(c.x,c.y); d=p.normal.x*c.x+p.normal.y*c.y
        if (d<-.02 or (p.normal.z>.3 and r<.33)) and c.z<-.05 and r<.36: p.material_index=1
    o['nome']='bicchiere'; return o
def gocce_su(prof,n,seme,ang=(-math.pi,0),r=(.007,.026),nome='goccia_f',m=None):
    rg=np.random.default_rng(seme); L=np.cumsum([0]+[math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(prof,prof[1:])]); V=[];F=[]; nu,nv=8,5; P=np.array(prof)
    for _ in range(n):
        s=rg.uniform(0,L[-1]); i=min(len(prof)-2,int(np.searchsorted(L,s))-1 if s>0 else 0); t=(s-L[i])/max(1e-6,L[i+1]-L[i]); q=P[i]*(1-t)+P[i+1]*t; d=P[i+1]-P[i]; d=d/np.linalg.norm(d); nr,nz=-d[1],d[0]; a=rg.uniform(*ang); R_=rg.uniform(*r)**1.0*rg.uniform(.6,1); ex=np.array([math.cos(a)*nr,math.sin(a)*nr,nz]); et=np.array([-math.sin(a),math.cos(a),0]); eg=np.cross(ex,et); c=np.array([q[0]*math.cos(a),q[0]*math.sin(a),q[1]]); lungo=1+.7*rg.uniform(0,1)*(abs(nr)>.6); k=len(V)
        for j in range(nv):
            ph=math.pi/2*j/(nv-1)
            for i_ in range(nu): th=2*math.pi*i_/nu; V.append(tuple(c+et*R_*math.cos(th)*math.cos(ph)+eg*R_*lungo*math.sin(th)*math.cos(ph)+ex*(R_*.62*math.sin(ph)-.002)))
        for j in range(nv-1):
            for i_ in range(nu): w=(i_+1)%nu; F.append((k+j*nu+i_,k+j*nu+w,k+(j+1)*nu+w,k+(j+1)*nu+i_))
    o=oggetto(nome,V,F,m or bpy.data.materials.get('goccia_a') or mat('goccia_a',c=(.63,.63,.65),r=.03,spec=.9,coat=1.0)[0]); o['nome']='acqua'; return o
PB=[(.442,-.03),(.442,-.27),(.360,-.30),(.352,-.40),(.350,-.62),(.335,-.76),(.27,-.88),(.16,-.945)]
def melamina_n(nome,c,macchia=None):
    m,n=mat(nome,c=c,r=.4); tc=n('ShaderNodeTexCoord'); o=n('ShaderNodeNewGeometry').outputs['Position']; a=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.9,'Detail':8.0,'Roughness':.66}); f=n('ShaderNodeTexNoise',{'Vector':o,'Scale':34.0,'Detail':3.0}); q=n('ShaderNodeMapRange',{'Value':a.outputs[0],'From Min':.42,'From Max':.74,'To Min':0.0,'To Max':.55}); x=n('ShaderNodeMix',{0:q.outputs[0]},data_type='RGBA'); x.inputs[6].default_value=(*c,1); x.inputs[7].default_value=(c[0]*.62,c[1]*.55,c[2]*.45,1); u=x.outputs[2]
    r=n('ShaderNodeMapRange',{'Value':a.outputs[0],'From Min':.3,'From Max':.7,'To Min':.24,'To Max':.50}); rr_=r.outputs[0]; h=f.outputs[0]
    if macchia:
        d=n('ShaderNodeVectorMath',{0:o,1:macchia},operation='DISTANCE'); w=n('ShaderNodeTexNoise',{'Vector':o,'Scale':1.3,'Detail':5.0}); s=n('ShaderNodeMath',{0:w.outputs[0],1:1.5},operation='MULTIPLY'); e=n('ShaderNodeMath',{0:d.outputs['Value'],1:s.outputs[0]},operation='ADD'); k=n('ShaderNodeValToRGB',{0:n('ShaderNodeMapRange',{'Value':e.outputs[0],'From Min':0.0,'From Max':3.4}).outputs[0]}); E=k.color_ramp.elements; E[0].position=0; E[0].color=(.22,.22,.22,1); E[1].position=.80; E[1].color=(0,0,0,1); z=E.new(.66); z.color=(.70,.70,.70,1); z=E.new(.56); z.color=(.26,.26,.26,1); y=n('ShaderNodeMix',{0:k.outputs[0]},data_type='RGBA'); n.t.links.new(u,y.inputs[6]); y.inputs[7].default_value=(.20,.125,.06,1); u=y.outputs[2]
    n.su('Base Color',u); n.su('Roughness',rr_); b=n('ShaderNodeBump',{'Height':h,'Strength':.10,'Distance':.01}); n.su('Normal',b.outputs[0]); return m
def luce_n():
    w=bpy.data.worlds.new('w'); S=bpy.context.scene; S.world=w; w.use_nodes=True; t=w.node_tree; bg=next(n for n in t.nodes if n.type=='BACKGROUND'); e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=hdr('apartment'); mp=t.nodes.new('ShaderNodeMapping'); tc=t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Generated'],mp.inputs[0]); mp.inputs['Rotation'].default_value=(0,0,math.radians(100)); t.links.new(mp.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.42
    def a(n,p,v,dim,en,c,sp=None):
        l=bpy.data.lights.new(n,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=dim; l.energy=en; l.color=c; o=bpy.data.objects.new(n,l); o.location=p; o.rotation_euler=(Vector(v)-Vector(p)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
        if sp: l.spread=math.radians(sp)
    a('chiave',(-5.6,-9.0,1.2),(0,0,-5),(3.0,3.0),560,(1,.965,.91)); a('taglio',(2.45,-1.9,-3.2),(-.2,0,-4.9),(.18,2.6),46,(.86,.93,1),130); a('lampada',(1.9,-6.4,-3.3),(0,-.2,-6.0),(.55,.55),95,(1,.90,.76),110)
def sotto_n(bac=None,bic=True):
    S=Sez(); ino=acciaio(); p=pp_foto(sporco=.55); scuro,_=mat('nero',c=(.012,.012,.013),r=.55); S.pp=p; S.ino=ino; S.scuro=scuro; mel=melamina_n('melamina',(.40,.37,.32)); fon=melamina_n('melamina_f',(.40,.37,.32),(.35,-.3,-7.26)); mur,n=mat('muro_v',c=(.225,.215,.20),r=.9); tc=n('ShaderNodeTexCoord'); no=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':7.0,'Detail':6.0}); bu=n('ShaderNodeBump',{'Height':no.outputs[0],'Strength':.22,'Distance':.05}); n.su('Normal',bu.outputs[0]); g2=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':.8,'Detail':7.0}); cr=n('ShaderNodeMix',{0:g2.outputs[0]},data_type='RGBA'); cr.inputs[6].default_value=(.27,.26,.24,1); cr.inputs[7].default_value=(.15,.135,.115,1); n.su('Base Color',cr.outputs[2])
    for cx in CX: o,_,zf=vasca(cx,ino); nm(o,'vasca')
    nm(scatola('fianco_s',(-6.55,.2,-3.6),(.18,5.4,7.4),mel,.012),'mobile'); nm(scatola('fianco_d',(2.75,.2,-3.6),(.18,5.4,7.4),mel,.012),'mobile'); nm(scatola('fondo_m',(-1.9,.2,-7.35),(9.4,5.6,.18),fon,.012),'mobile'); nm(scatola('dietro',(-1.9,2.75,-3.6),(9.4,.1,7.6),mur),'muro'); leg,_=mat('sottopiano',c=(.55,.42,.28),r=.7); scatola('sopra',(-1.9,2.55,-.25),(9.4,.7,.36),leg); scatola('sopra',(-1.9,-2.3,-.25),(9.4,.2,.36),leg); S.O=sifone_n(p,scuro,scuro)
    ot,_=mat('ottone_c',c=(.80,.80,.80),m=1.0,r=.10); tr,n=mat('treccia',c=(.62,.63,.64),m=1.0,r=.32); tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave',{'Vector':tc.outputs['Object'],'Scale':16.0,'Distortion':2.0},bands_direction='DIAGONAL'); b=n('ShaderNodeBump',{'Height':w.outputs[1],'Strength':.6,'Distance':.03}); n.su('Normal',b.outputs[0])
    for x,c in ((-4.55,'#b3261e'),(-5.35,'#1f56b0')):
        V,F=tornio([(.001,0),(.20,0),(.20,-.03),(.11,-.05),(.11,-.42),(.001,-.42)],32); o=oggetto('arresto',V,F,ot); o.rotation_euler=(-math.pi/2,0,0); o.location=(x,2.68,-4.6); nm(o,'arresto'); k,_=mat('manop'+c,c=lin(c),r=.4); nm(scatola('manopola',(x,2.05,-4.6),(.34,.12,.12),k,.03),'arresto'); nm(tubo([(x,2.28,-4.6),(x,2.28,-4.25)],.09,20,ot),'arresto'); nm(tubo(curva([(x,2.28,-4.3),(x+.05,2.25,-3.0),(x+1.2,2.2,-1.6),(-1.95,2.2,-.6)],.08,.8),.065,16,tr),'flessibile')
    lv,_=mat('tubo_lv',c=(.080,.086,.104),r=.38,spec=.45); T=Q['tee']; nm(tubo([(-1.35,-.02,T+.60),(-1.35,-.02,T+.70),(-1.35,-.02,T+.98)],[.15,.185,.185],40,lv),'tubo_lavastoviglie'); nm(corrugato([(-1.35,-.02,T+.96),(-1.35,-.05,T+1.35),(-1.9,.8,T+1.40),(-2.6,2.1,T-.5),(-6.4,2.2,T-1.2)],.135,.018,.055,lv),'tubo_lavastoviglie')
    if bic: S.bic=bicchiere_n(p); S.bic.location=(0,0,Q['testa1']+.10)
    luce_n()
    if bac: S.bac=bacinella(); S.bac.location=bac
    return S
def fili_posa_n(S,su,zc,zf,f):
    AN=(-2.35,-1.98,-1.36,-1.12,-.62,-1.70); LA=(.8,1.5,.55,1.25,.7,.9); RI=(.30,.0,.45,.12,.38,.22); H=.965; zz=[0,.285,.305,.34,.62,.78,.90,.965]; rr_=[.447,.447,.372,.360,.357,.330,.20,.05]
    for i,(o,a,V0) in enumerate(S.fili):
        a=AN[i%6]; s=max(0,su-RI[i%6])/(1-RI[i%6])*LA[i%6]; o.hide_render=bool(s<=.02)
        if s<=.02: continue
        V=V0.copy(); k=12; n=len(V)//k; z0=zc-.02; zb=zc-H; th=np.linspace(0,2*math.pi,k,endpoint=False)
        for j in range(n):
            t=j/(n-1); z=mix(z0,zf,t**1.15); u=zc-z; su_=u<H*.93; d=float(np.interp(u,zz,rr_))+.002 if su_ else .165*(1-.45*min(1,(zb-z+.07)/1.0)); aa=a+(.10*math.sin(z*4.3+i*2.1)+.03*math.sin(z*9+f*.35))*(1 if su_ else .5); w=(.020 if su_ else .021)*s*(1+.35*math.sin(f*1.1+z*7+i*1.7)+.25*math.sin(z*17+i-f*.8)); g_=.45 if su_ else 1; cx=d*math.cos(aa); cy=d*math.sin(aa); tx,ty=-math.sin(aa),math.cos(aa); V[j*k:(j+1)*k]=np.c_[cx+tx*w*1.5*np.cos(th)+math.cos(aa)*w*g_*np.sin(th),cy+ty*w*1.5*np.cos(th)+math.sin(aa)*w*g_*np.sin(th),np.full(k,z)]
        o.data.vertices.foreach_set('co',V.ravel().astype(np.float32)); o.data.update()
    rg=np.random.default_rng(int(f*4)+3)
    for i,o in enumerate(S.gcc): o.hide_render=bool(su<.15 or i>26*su); a=rg.uniform(0,6.28); d=rg.uniform(.02,.16); r=rg.uniform(.008,.018); o.location=(d*math.cos(a),d*math.sin(a),rg.uniform(zf,zc-H)); o.scale=(r,r,r*1.6)
# ---------- il bicchiere che si svita: gli stessi tempi del «prima», così si confrontano ----------
F0,FI=58.0,142
def posa_bic(f):
    z0=Q['testa1']+.10; t=sm(fra(f,6,60)); g=sm(fra(f,63,75)); s=sm(fra(f,72,86)); ro=sm(fra(f,86,100)); return (-.80*s,-.42*s,z0-.30*t-.98*g-.10*s+.18*ro),(0,math.radians(112)*ro,-GIRO*2*math.pi*t)
SIMD='/home/claude/corso/blender_prova/sim/'
def acqua_mista(nome='acqua_sim',zp=-7.21):
    m=acqua(sporca=.5,nome=nome,tinta=(.40,.36,.24)); n=N(m); p=n('ShaderNodeNewGeometry'); s=n('ShaderNodeSeparateXYZ',{0:p.outputs['Position']}); q=n('ShaderNodeMapRange',{'Value':s.outputs[2],'From Min':zp+.18,'From Max':zp+.75,'To Min':.86,'To Max':.42})
    for x in n.n:
        if x.type=='MIX_SHADER' and not x.inputs[0].is_linked and abs(x.inputs[0].default_value-.5)<1e-4: n.t.links.new(q.outputs[0],x.inputs[0]); break
    return m
def acqua_di(o,k):
    q=f'{SIMD}a{int(round(2*k)):04d}.npz'
    if not os.path.exists(q): o.hide_render=True; return
    d=np.load(q); V,F=d['V'],d['F']; o.hide_render=len(F)==0
    if len(F)==0: return
    me=bpy.data.meshes.new('acqua_sim'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); v=o.data; me.materials.append(o['_m_'] if '_m_' in o else bpy.data.materials['acqua_sim']); o.data=me; bpy.data.meshes.remove(v)
@ripresa
def dopo_svita():
    S=sotto_n(bac=BAC); anta(S); acqua_giu(S,6); bpy.data.objects.remove(S.ab); cam_bac(); b=S.bic; m=acqua_mista(); w=oggetto('acqua_b',[(0,0,-9),(.01,0,-9),(0,.01,-9)],[(0,1,2)],m); w['nome']='acqua_bacinella'; z0=Q['testa1']+.10
    g1=gocce_su(PB,46,3,r=(.005,.016)); g1.parent=b; g2=gocce_su(PB[2:],90,8,r=(.006,.022)); g2.parent=b; g3=gocce_su([(.350,Q['testa1']+.55),(.357,Q['testa1']+.16),(.357,Q['testa1']+.06)],18,5,r=(.005,.015)); g4=gocce_su([(.192,Q['testa1']+.02),(.192,Q['pesca']+.02)],26,6,r=(.008,.022)); g5=gocce_su([(1.2,-7.258),(3.0,-7.258)],1,1); bpy.data.objects.remove(g5)
    def anim(f):
        p,r=posa_bic(f); b.rotation_mode='YXZ'; b.rotation_euler=r; b.location=p; su=sm(fra(f,40,50))*(1-sm(fra(f,61,66))); fili_posa_n(S,su,p[2],BAC[2]+.06+.02*sm(fra(f,48,60)),f) if su>.02 else [setattr(q,'hide_render',True) for q in [x[0] for x in S.fili]+S.gcc]
        g1.hide_render=f<47; g2.hide_render=f<67; g3.hide_render=f<64; g4.hide_render=f<112
        acqua_di(w,(f-F0)/PASSO) if f>=F0 else setattr(w,'hide_render',True)
    return dict(n=FI,anim=anim,camp=8,mobili=lambda f:[b]+list(b.children)+[g3,g4]+([w] if f>=F0 else [])+[x[0] for x in S.fili]+S.gcc,mar=.03,svelti=[(48,92)])
# ---------- la ventosa rifatta dalla foto, nel lavello ----------
def con_ventosa_n(B):
    E,I=profilo_coppa(); v=MV; V,F=tornio(E+I,144,True); c=fuori(oggetto('coppa',V,F,gomma_foto())); c.shape_key_add(name='Basis'); V=np.array(V); zb=v['zb']; z=V[:,2]; t=np.clip(z/zb,0,1); o_=np.sin(np.clip(z/(zb*.92),0,1)*math.pi)
    for nome,nz,g in (('giu',np.where(z<zb,z*(1-.55*t**.7),z-zb*.55),1+.13*o_),('su',np.where(z<zb,z*(1+.12*t),z+.12*zb),1-.05*o_)):
        k=c.shape_key_add(name=nome)
        for i in range(len(V)): k.data[i].co=(V[i,0]*g[i],V[i,1]*g[i],nz[i])
    L=v['L']; f=lambda z:v['r0']+(v['r1']-v['r0'])*(z-.7)/(L-.7); z0=zb+.02; V,F=tornio([(.001,z0),(f(.7),z0)]+[(f(z),z) for z in np.linspace(.62,L-.07,14)]+[(v['r1']-.004,L-.042),(v['r1']-.016,L-.020),(v['r1']-.040,L-.006),(.04,L),(.001,L)],56); h=fuori(oggetto('manico',V,F,faggio()))
    B.p=bpy.data.objects.new('perno',None); bpy.context.scene.collection.objects.link(B.p); B.p.scale=(1.1,1.1,1.1); c.parent=B.p; h.parent=B.p; c['nome']='ventosa'; h['nome']='ventosa'; B.c=c; B.h=h
def schiaccia_n(B,g): k=B.c.data.shape_keys.key_blocks; k['giu'].value=max(0,g); k['su'].value=max(0,-g); zb=MV['zb']; B.h.location=(0,0,-.55*zb*max(0,g)+.12*zb*max(0,-g))
def gocce_piano(n,seme,z=PIANO,r=(.012,.055)):
    rg=np.random.default_rng(seme); V=[];F=[]; nu,nv=14,4
    while n>0:
        x,y=rg.uniform(-6.6,2.6),rg.uniform(-2.7,2.9); q=rg.uniform(*r)*(2.4 if rg.uniform()<.08 else 1)
        if any(abs(x-cx)<HW+q+.02 and abs(y)<HD+q+.02 for cx in CX): continue
        n-=1; k=len(V); zz=z if -6.2<x<2.3 and -2.2<y<2.74 else .001; a,b=rg.uniform(0,6.28),rg.uniform(.7,1.25); fa=rg.uniform(0,6.28)
        for j in range(nv):
            ph=math.pi/2*j/(nv-1)
            for i in range(nu): th=2*math.pi*i/nu; w=q*(1+.16*math.sin(2*th+fa)+.09*math.sin(3*th+a))*math.cos(ph); V.append((x+w*math.cos(th)*b,y+w*math.sin(th)/b,zz+min(q*.34,.012)*math.sin(ph)))
        for j in range(nv-1):
            for i in range(nu): e=(i+1)%nu; F.append((k+j*nu+i,k+j*nu+e,k+(j+1)*nu+e,k+(j+1)*nu+i))
    o=oggetto('gocce_p',V,F,acqua(sporca=.0,nome='goccia_p')); o['nome']='lavello'; return o
def luce_cucina_n():
    w=bpy.context.scene.world; bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND'); bg.inputs[1].default_value*=.62
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.name.startswith('finestra'): o.data.energy*=1.06; o.data.size*=.72; o.data.size_y*=.72
    def a(n,p,v,dim,en,c): l=bpy.data.lights.new(n,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=dim; l.energy=en; l.color=c; o=bpy.data.objects.new(n,l); o.location=p; o.rotation_euler=(Vector(v)-Vector(p)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o)
    a('taglio',(5.2,2.6,4.6),(0,0,-.4),(.5,4.0),210,(.84,.92,1)); a('striscia',(-1.5,-7.5,7.5),(-1.0,0,-.8),(6.5,.5),150,(1,.97,.92))
@ripresa
def dopo_entra():
    B=cucina_piena(cesti=(False,True),extra=(con_ventosa_n,bolle_aria,stracci_messi)); luce_cucina_n(); gocce_piano(150,4); cam('B'); v=B.V[0]; p=B.p
    def anim(f):
        a=sm(fra(f,2,40)); r=sm(fra(f,58,82)); inc=math.radians(27)*(1-r); x=mix(1.5,.34,a)*(1-r); y=mix(-.6,-.10,a)*(1-r); z=mix(2.6,B.zf+.14,a); z=mix(z,APP_Z,r); p.location=(x,y,z); p.rotation_euler=(0,inc,0); schiaccia_n(B,0); F=[]
        if 24<f<46: F=[(x,y,.42,16*math.sin(f*1.1))]
        if 44<=f<66: F=[(x-.35+.1*math.sin(f*2),y+.1*math.cos(f*3),.10,30*math.sin(f*2.3))]
        v.passo(1/FPS,F); v.posa(LIV); galleggia(B.S,B.V,LIV)
        for o,t0,dx,dy,s in B.ba:
            g=f-(40+t0*24); o.hide_render=not(0<=g<13)
            if 0<=g<13: z=min(LIV+s*.3,B.zf+.45+g*.16); o.location=(-.30+dx*.7,dy,z); o.scale=(s,s,s*(.75 if z<LIV else .6))
    return dict(n=92,anim=anim,bordo=(.14,.93,.10,1.0),camp=7)
