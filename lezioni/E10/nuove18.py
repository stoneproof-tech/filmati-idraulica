



if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
_SP18={}
def a_parte18(nome,*F,funzioni=()):
    if nome not in _SP18:
        import re as _re; d={a:b for a,b in globals().items() if not a.startswith(('_sp_','_SP18'))}
        for q,k in funzioni: exec(compile(_re.search(r'def %s\(.*?\n(?=\S)'%k,open('/home/claude/corso/lezioni/'+q).read(),_re.S)[0],q,'exec'),d)
        for q in F: exec(compile(open('/home/claude/corso/lezioni/'+q).read(),q,'exec'),d)
        _SP18[nome]=d
    return _SP18[nome]
# ---------- IL VUOTO: intorno alla piletta il muratore ha lasciato una nicchia, dal piatto fino al solaio. Così il corpo è libero, e il giunto si vede ----------
NIC18=(XP-9.5,XP+17.,-9.5)
def nicchia18():
    ma=next(o for o in bpy.context.scene.objects if o.get('nome')=='massetto'); x0,x1,z0=NIC18; y0,y1,z1=YM-.06,-3.30,3.; n=26
    X=np.linspace(x0,x1,n); Z=np.linspace(z0,z1,n); Y=np.linspace(y0,y1,n); V=[]; F=[]; N_={}; bo=np.where((np.arange(n)>0)&(np.arange(n)<n-1),1.,.35); YY,ZZ=np.meshgrid(Y,Z,indexing='ij'); XX,Y2=np.meshgrid(X,Y,indexing='ij')
    D0,D1=[(.42*rumf(ZZ,YY,3.4,101+i)+.12*rumf(ZZ,YY,.9,111+i))*bo[:,None] for i in (0,n-1)]; DZ=(.42*rumf(XX,Y2,3.4,121)+.12*rumf(XX,Y2,.9,122))*bo[None,:]
    def p(i,j,k):
        q=(i,j,k)
        if q not in N_: N_[q]=len(V); V.append(tuple(v3(X[i]+(D0[j,k] if i==0 else D1[j,k] if i==n-1 else 0.),Y[j],Z[k]+(DZ[i,j] if k==0 else 0.))))
        return N_[q]
    for a in range(n-1):
        for b in range(n-1):
            F+=[(p(0,a,b),p(0,a,b+1),p(0,a+1,b+1),p(0,a+1,b)),(p(n-1,a,b),p(n-1,a+1,b),p(n-1,a+1,b+1),p(n-1,a,b+1)),(p(a,b,0),p(a,b+1,0),p(a+1,b+1,0),p(a+1,b,0)),(p(a,b,n-1),p(a+1,b,n-1),p(a+1,b+1,n-1),p(a,b+1,n-1)),(p(a,0,b),p(a+1,0,b),p(a+1,0,b+1),p(a,0,b+1)),(p(a,n-1,b),p(a,n-1,b+1),p(a+1,n-1,b+1),p(a+1,n-1,b))]
    t=oggetto('t',V,F,ma.data.materials[0],False); bm=bmesh.new(); bm.from_mesh(t.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(t.data); bm.free(); scava(ma,[t]); return ma
casa10_piena18=casa10
def casa10(cam=None,via=(),doccia=True,sotto=True,vuoto=True):
    S=casa10_piena18(cam,via,doccia,sotto)
    if vuoto: nicchia18()
    return S
velo10_piena18=velo10
def velo10(): V=velo10_piena18(); V.ok[(V.X>NIC18[0])&(V.X<NIC18[1])&(V.Y>YM)]=0; return V
@ripresa
def e10_prova1_base(): return e10_prova1()
@ripresa
def e10_prova3_base(): return e10_prova3()
# ---------- il soffitto del salotto, con la lampada spenta ----------
def spenta18(Z):
    for o in Z.oggetti('so.lampada'):
        for sl in getattr(o,'material_slots',[]):
            m=sl.material
            if m and m.use_nodes and any(n.type=='EMISSION' or (n.type=='BSDF_PRINCIPLED' and n.inputs['Emission Strength'].default_value>0) for n in m.node_tree.nodes): q,_=mat('lamp_spenta',c=(.62,.61,.58),r=.12,coat=.6); sl.link='OBJECT'; sl.material=q
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type=='LIGHT' and 'lamp' in o.name.lower()]
def segno18():
    n_=120; T=np.linspace(0,2*math.pi,n_); rr=1+.05*np.sin(T*3+1)+.035*np.sin(T*5+2)+.02*np.sin(T*9); X=4+31*rr*np.cos(T-.6); Z=46+26*rr*np.sin(T-.6); gr,_=mat('grafite',c=(.06,.06,.065),r=.7)
    for i in range(n_-1): o=tubo([v3(X[i],261.75,Z[i]),v3(X[i+1],261.75,Z[i+1])],.019,6,gr,'segno10'); o['nome']='segno'; riga10(o)
_matita_prima18=e10_matita
@ripresa
def e10_matita():
    d=_matita_prima18(); L=[o for o in bpy.context.scene.objects if o.get('nome')=='so.lampada']
    class _Z: oggetti=staticmethod(lambda i: L)
    spenta18(_Z); return d
@ripresa
def e10_supera():
    Z=salotto(C10); spenta18(Z); segno18()
    def anim(f): macchia10(Z,.80+.48*sm(fra(f,5,42)))
    return dict(n=50,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('so.macchia'),mar=.03)
# ---------- il quadro: si abbassa solo l'interruttore delle luci ----------
@ripresa
def e10_luci():
    d=a_parte18('quadro','comuni/quadro.py',funzioni=(('D12/riprese.py','testo12'),)); d['muro_q'](((13,155,44),(.8,149.2,6),47,9,(0,150,7)),1.35); Q=d['Quadro']()
    def anim(f): Q.leva(1,1-sm(fra(f,8,20)))
    return dict(n=34,anim=anim,camp=10,lastra=72,mobili=[Q.L[1][3]],mar=.03)
# ---------- il telo e il secchio ----------
class Telo18:
    def __init__(s,x0,z0,L,W_,m,nome='telo10',sp=.20,seme=4):
        s.x0,s.L,s.sp=x0,L,sp; s.nx,s.nz=260,56; s.U,s.Z=np.meshgrid(np.linspace(0,L,s.nx),np.linspace(z0,z0+W_,s.nz)); u,z=s.U,s.Z
        s.H=.28+.16*rumf(u,z,17.,seme)+.07*rumf(u,z,6.,seme+1)+.30*np.exp(-((u-L*.31-.06*z)/1.1)**2)+.26*np.exp(-((u-L*.66+.05*z)/1.0)**2)+.22*np.exp(-((z-z0-W_*.52)/1.0)**2); s.H=np.maximum(.10,s.H); s.dz=.7*rumf(u,z*0,22.,seme+2)*np.clip(np.abs(z-z0-W_/2)/(W_/2),0,1)**3
        I=np.arange(s.nx*s.nz).reshape(s.nz,s.nx); s.o=oggetto(nome,np.zeros((s.nx*s.nz,3)).tolist(),np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),m); s.o['nome']=nome; q=s.o.modifiers.new('s','SOLIDIFY'); q.thickness=.012; q.offset=1; s.posa(0.)
    def posa(s,q):
        S=s.L*q; r0=1.6; R=math.sqrt(r0*r0+s.sp*(s.L-S)/math.pi); d=np.maximum(0,s.U-S); a=(R-np.sqrt(np.maximum(0,R*R-s.sp*d/math.pi)))*2*math.pi/s.sp; rr=R-s.sp*a/(2*math.pi); giu=np.clip((S-s.U)/9.,0,1); giu=giu*giu*(3-2*giu); X=np.where(s.U<=S,s.x0+s.U,s.x0+S+rr*np.sin(a)); Y=np.where(s.U<=S,.10+(s.H-.10)*giu,.10+R-rr*np.cos(a))
        s.o.data.vertices.foreach_set('co',(np.stack([X,-(s.Z+s.dz*giu),Y],-1)*K).reshape(-1,3).astype(np.float32).ravel()); s.o.data.update()
def rovere18():
    return a_parte18('tavolo','comuni/tavolo.py')['rovere_doghe']('parquet18',9.)
@ripresa
def e10_telo():
    luce_stanza('apartment',330,.62,[('finestra',(-13,-9,15),(0,0,0),(8,8),2500,(1,.985,.95)),('riempi',(12,-16,11),(0,0,1),(8,8),820,(.95,.975,1))]); pa=bl('pavimento',-240,240,-3,0,-120,260,rovere18(),0); mu=M_PARETE((.80,.74,.62)); bl('parete',-240,240,0,260,-126,-120,mu,0); bi=mat('zocc18',c=(.80,.79,.75),r=.4,coat=.2)[0]; bl('zoccolino',-240,240,0,8,-120,-118.4,bi,.3)
    T=Telo18(-78,-66,158,132,_tela_fila((.60,.61,.60)),'telo10'); c=secchio('#26282b'); [o.__setitem__('nome','secchio') for o in (c,*c.children_recursive)]; c.rotation_euler=(0,0,.5); cam_cm((-34,150,214),(3,4,-6),42,11,(4,0,0))
    def anim(f): i=f/1.25; T.posa(sm(fra(i,2,27))); u=fra1(i,28,39); u=u*u*(3-2*u); c.location=v3(6+10*(1-u),.45+95*(1-u),2+24*(1-u)); [setattr(o,'hide_render',i<27.5) for o in (c,*c.children_recursive)]
    return dict(n=55,anim=anim,camp=8,lastra=56,mobili=[T.o,c,*c.children_recursive],mar=.02)
# ---------- gli attrezzi in fila ----------
def piatta18(nome,G,sp,m,y0=0.):
    n=len(G); V=[tuple(v3(x,y,z)) for y in (y0,y0+sp) for x,z in G]; F=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; o=oggetto(nome,V,F,m,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); b=o.modifiers.new('b','BEVEL'); b.width=.008; b.segments=3; o['nome']=nome; return o
def tappo18(): torn_s('tappo10',[(0,-.35),(5.0,-.35),(5.6,.15),(5.4,.55),(1.1,.75),(0,.75)],mat('tappo10f',c=(.03,.03,.032),r=.5)[0])
def nastro18():
    m=mat('nas_f',c=(.05,.30,.62),r=.75)[0]; ca=mat('nas_cart',c=(.55,.42,.27),r=.9)[0]; torn_s('nastro',[(4.0,0),(5.3,0),(5.35,.05),(5.35,2.45),(5.3,2.5),(4.0,2.5)],m); torn_s('nastro',[(3.75,.0),(4.0,.0),(4.0,2.5),(3.75,2.5)],ca); V=[tuple(v3(5.36*math.sin(a)+(.0 if a<0 else 0),y,5.36*math.cos(a))) for a in (0,) for y in (0.,2.5)]
    L=[(0,5.36),(1.6,5.5),(3.0,6.1),(4.0,7.0)]; oggetto('nastro',[tuple(v3(x,y,z)) for x,z in L for y in (.0,2.5)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(L)-1)],m)
def alcol18():
    ro,n=mat('alcol_r',c=(.86,.23,.40),r=.12,spec=.6); n.su('Transmission Weight',.35); bi=mat('alcol_t',c=(.84,.84,.82),r=.35)[0]; et=mat('alcol_e',c=(.88,.87,.83),r=.6)[0]; torn_s('alcol',[(0,0),(3.5,0),(3.8,.35),(3.8,12.6),(3.5,14.0),(2.2,15.5),(1.4,16.1),(1.3,16.3),(1.3,17.3),(0,17.3)],ro); torn_s('alcol',[(0,17.0),(1.55,17.0),(1.60,17.2),(1.60,19.0),(1.45,19.2),(0,19.2)],bi); torn_s('alcol',[(3.80,3.6),(3.84,3.6),(3.84,10.8),(3.80,10.8)],et,da=math.radians(200),a=math.radians(340)); torn_s('alcol',[(3.84,8.6),(3.86,8.6),(3.86,10.2),(3.84,10.2)],mat('alcol_b',c=(.70,.10,.16),r=.5)[0],da=math.radians(205),a=math.radians(335))
def spatolina18(): piatta18('spatolina',[(-1.9,-.6),(-1.1,.0),(-.5,.15),(0,.2),(.5,.15),(1.1,0),(1.9,-.6),(1.7,-4.2),(1.2,-5.0),(1.3,-11.),(.9,-11.6),(-.9,-11.6),(-1.3,-11.),(-1.2,-5.0),(-1.7,-4.2)][::-1],.44,mat('spat18',c=(.72,.16,.10),r=.5,sss=.1)[0])
def filo18():
    fe=mat('ferro_f18',c=(.46,.46,.45),m=1.,r=.36)[0]; rg=np.random.default_rng(3); L=[]
    for t in np.linspace(0,2*math.pi*4.25,120): L.append(((4.0+.16*math.sin(t*.9+1))*math.cos(t),.12+.21*(t/(2*math.pi)),(4.0+.16*math.sin(t*.9+1))*math.sin(t)))
    x,y,z=L[-1]; L+=[(x-1.5,y-.1,z+.25),(x-4.,y-.55,z+.5),(x-7.5,.30,z+.7),(x-9.2,.14,z+.75),(x-9.8,.12,z+.4),(x-9.9,.12,z-.5),(x-9.9,.12,z-2.6)]; tubo_s(L,.10,.05,fe,'filo',.25,10,cavo=False)
    for a in (40,220): q=math.radians(a); tubo_s([(3.55*math.cos(q),.0,3.55*math.sin(q)),(3.5*math.cos(q),1.15,3.5*math.sin(q)),(4.5*math.cos(q),1.15,4.5*math.sin(q)),(4.45*math.cos(q),.05,4.45*math.sin(q))],.09,.05,fe,'filo',.18,8,cavo=False)
def spago18():
    S=Spago10(q=1300,n=8); L=[]; rg=np.random.default_rng(9)
    for k in range(9):
        a,b,h=5.3+rg.normal(0,.16),1.75+rg.normal(0,.12),.16+.27*(k//3)+rg.uniform(0,.05); dx,dz=rg.normal(0,.12,2)
        for t in np.linspace(0,2*math.pi,34,endpoint=False): c=math.cos(t); L.append((dx+a*c,h,dz+(b-.95*(1-abs(c))**2)*math.sin(t)))
    L+=[(5.6,.4,.2),(6.4,.17,1.0),(7.3,.16,2.4)]; S.posa(L); T=Spago10(q=260,n=8); T.posa([(.55*math.sin(t*.5)+.5*(t/19-.5),.52+.62*math.sin(t),1.02*math.cos(t)) for t in np.linspace(0,19,120)])
def chiave18(): chiave10(mats10()['ac'])
def gomme18():
    g=mats10()['go']; torn_s('gomme',[(4.8,0),(6.75,0),(6.8,.06),(6.8,.36),(6.75,.42),(4.8,.42)],g); b=torn_s('gomme',[(4.75,.0),(5.62,.0),(5.70,.09),(5.62,.18),(4.75,.18)],g); b.matrix_world=Matrix.Translation(v3(7.9,.24,1.4))@Matrix.Rotation(math.radians(2.6),4,'Y')@b.matrix_world
def grasso18():
    e=vuoto_cm('fila_p'); e.matrix_basis=W0.copy(); m=mat('grasso_t',c=(.80,.81,.80),r=.28,coat=.3)[0]; bl_=mat('grasso_b',c=(.03,.14,.42),r=.35,coat=.2)[0]; corpo_cm('gr_t',[(0,1.95,.10,9),(.9,1.95,.12,9),(1.1,1.93,.30,7),(4.0,1.80,.98,3.2),(8.2,1.62,1.45,2.2),(9.0,1.45,1.38,2.),(9.5,.80,.80,2.),(9.6,.62,.62,2.)],m,'grasso10',56,34,e); corpo_cm('gr_f',[(3.2,1.86,.86,3.8),(3.21,1.87,.88,3.8),(6.3,1.75,1.27,2.6),(6.31,1.74,1.26,2.6)],bl_,'grasso10',56,34,e); corpo_cm('gr_c',[(9.45,.96,.96,2.),(9.5,1.0,1.0,2.),(11.4,.92,.92,2.),(11.6,.80,.80,2.)],bl_,'grasso10',40,34,e)
fila_attrezzi('e10_fila',['matita',('tappo10',tappo18,dict(dritto=True)),'cutter','spatola',('alcol10',alcol18,dict(dritto=True)),('nastro_carta',nastro18,dict(dritto=True)),'pistola_silicone',('spatolina',spatolina18,dict(dritto=True)),('uncino10',filo18,dict(dritto=True,gira=62)),('spago10',spago18,dict(dritto=True,gira=78)),('chiave10',chiave18),('gomme10',gomme18,dict(dritto=True,gira=12)),('grasso10',grasso18,dict(lato='z'))])
# ---------- i due tipi di ghiera, uno accanto all'altro ----------
def pezzo_piatto18(x,D): o=bl('piatto',x-8.6,x+8.6,-3.2,-.95,-8.6,8.6,D['pi'],.25); return scava(o,[torn_s('t',[(0,-6),(4.75,-6),(4.75,4),(0,4)],D['pi'],(x,0,0))])
VITI18=[(225,'1'),(45,'2'),(315,'3'),(135,'4')]
def ghiera_viti18(x,D):
    torn_s('ghiera_viti',[(4.15,-3.6),(4.55,-3.6),(4.55,-1.0),(4.62,-.86),(6.70,-.84),(6.78,-.74),(6.70,-.46),(6.5,-.40),(4.70,-.40),(4.5,-.54),(4.15,-.54)],D['ac'],(x,0,0)); torn_s('ghiera_viti',[(4.75,-.95),(6.6,-.95),(6.66,-.90),(6.6,-.84),(4.75,-.84)],D['go'],(x,0,0)); bu=mat('buio_v18',c=(.02,.02,.02),r=.8)[0]; ac=mat('acc_v18',c=(.70,.71,.72),m=1.,r=.24)[0]; P=[]
    for a,n in VITI18:
        q=math.radians(a); p=(x+5.65*math.cos(q),-.42,-5.65*math.sin(q)); v=torn_s('vite',[(0,0),(.62,0),(.60,.10),(.42,.20),(.20,.24),(0,.245)],ac,p,n=40); v['nome']='vite10@'+n
        for g in (20,110): b=scatola('vite',(0,0,0),(.78*K,.15*K,.05*K),bu,0); b.matrix_world=Matrix.Translation(v3(p[0],p[1]+.235,p[2]))@Matrix.Rotation(math.radians(g+a),4,'Z'); b['nome']='vite10@'+n
        P.append(p)
    return P
C10T18=eval(_ev('CAM10T18','((3,50,43),(.5,-.6,-.4),50,12,(0,0,3))'))
@ripresa
def e10_tipi():
    luce_stanza('apartment',330,.60,[('finestra',(-8,-7,14),(0,0,0),(6,6),1500,(1,.985,.95)),('riempi',(11,-9,9),(0,0,0),(8,8),560,(.95,.975,1))]); D=mats10(); st=mat('fuga_fila',c=(.62,.60,.56),r=.9)[0]; gr=smalto_fila((.52,.50,.47)); q=20.7; o=scatola('fughe',v3(0,-3.95,0),(16,16,.1),st); o['nome']='pavimento'
    for i in range(-4,4):
        for j in range(-4,4): t=scatola('piastrella',v3((i+.5)*q+4,-3.85,(j+.5)*q+3),((q-.35)*K,(q-.35)*K,.11),gr,.009); t['nome']='pavimento'
    e=bpy.data.objects.new('su18',None); bpy.context.scene.collection.objects.link(e); T=_telo_fila(-27,27,-17,16,_tela_fila((.60,.565,.49))); T.location.z=-3.32*K; T['nome']='telo'
    xa,xb=-11.6,11.6; O=pezzi10(D); [bpy.data.objects.remove(z) for k_ in list(O) if k_ not in ('ghiera','gomma_su') for z in [*O[k_].children,O.pop(k_)]]
    for z in O.values(): z.matrix_world=Matrix.Translation(v3(xa,0,0))@Matrix.Rotation(math.radians(24),4,'Z')@z.matrix_world
    pezzo_piatto18(xa,D); pezzo_piatto18(xb,D); P=ghiera_viti18(xb,D); k=chiave10(D['ac']); k.matrix_world=Matrix.Translation(v3(xa,.12,0))@Matrix.Rotation(math.radians(24),4,'Z'); A_,c=attrezzo('cacciavite_croce'); p=P[1]; c.matrix_basis=W0@asse10((p[0],p[1]+.12,p[2]),(.50,.78,-.38),1.); cam_cm(*C10T18); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
