


if 'Mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals())
if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
_dB10=lambda a: Vector((a[0],-a[2],a[1]))
def _cm10(o,padre,nome): o['nome']=nome; o.parent=padre; o.matrix_parent_inverse=Matrix.Identity(4); return o
def _vuoto10(nome='p10'): e=bpy.data.objects.new(nome,None); bpy.context.scene.collection.objects.link(e); return e
def _liscio10(o,ang=35): o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.set_sharp_from_angle(angle=math.radians(ang)); return o
# ---------- i pezzi che nella libreria non c'erano. Tutti in cm, attaccati a un oggetto vuoto: il vuoto si mette con matrix_basis=W0@...
CHIAVI10=((1.0,11.0,3.9),(.8,10.0,3.5),(.6,9.0,3.1),(.5,8.0,2.8),(.4,7.1,2.5),(.3,6.3,2.1),(.25,5.6,1.8))
def brugole10(e,apre=1.):
    br,n=mat('brun10',c=(.075,.075,.082),m=1.,r=.34); ac,_=mat('molla10',c=(.55,.53,.48),m=1.,r=.28); O=[]; N_=len(CHIAVI10)
    for i,(s,L,c) in enumerate(CHIAVI10):
        a=math.radians((-38+76*i/(N_-1))*apre); d=Vector((math.sin(a),-math.cos(a),0)); t=Vector((math.cos(a),math.sin(a),0)); z=(i-(N_-1)/2)*(.30*(1-apre)+.10); o0=Vector((.55*(i-(N_-1)/2)*(1-apre)*.5,0,z)); r=1.1*s+.18; P=[o0+d*.9,o0+d*(L-r)]+[o0+d*(L-r)+d*r*math.sin(q)+t*r*(1-math.cos(q)) for q in np.linspace(.2,math.pi/2,7)]+[o0+d*L+t*c]
        k=tubo(P,s/2/math.cos(math.pi/6),6,br,'brugola'); k.data.polygons.foreach_set('use_smooth',[False]*len(k.data.polygons)); O.append(_cm10(k,e,'brugole')); w=[o0+d*(.55+.95*q/72)+(t*math.cos(q*.55)+Vector((0,0,1))*math.sin(q*.55))*(s/2+.10) for q in range(73)]; O.append(_cm10(_liscio10(tubo(w,.065,7,ac,'molla'),60),e,'brugole'))
        w=[o0+d*(.62-.62*q)+Vector((0,0,1))*.0 for q in np.linspace(0,1,4)]; O.append(_cm10(_liscio10(tubo(w,.07,7,ac,'gancio'),60),e,'brugole'))
    R=[Vector((1.55*math.sin(q),1.45-1.55*math.cos(q),.75*math.sin(q)*(1-apre)*0)) for q in np.linspace(0,2*math.pi,49)]; O.append(_cm10(_liscio10(tubo(R,.10,10,ac,'anello'),60),e,'brugole')); return O
def guarnizione10(e,r,s,h,c,nome='guarnizioni10',M=None):
    m=bpy.data.materials.get('gom10_%d'%int(c[0]*999)) or mat('gom10_%d'%int(c[0]*999),c=c,r=.58)[0]; V,F=tornio([(s,0),(r-.03,0),(r,.03),(r,h-.03),(r-.03,h),(s,h)],40,True); V=[(x,z,-y) for x,y,z in V]; o=_liscio10(oggetto('gua10',V,F,m)); _cm10(o,e,nome); o.matrix_basis=M or Matrix.Identity(4); return o
def scritta10(testo,h,c,M,e,nome,font='uib'):
    k=bpy.data.curves.new('t10','FONT'); k.body=testo; k.size=h*1.38; k.align_x='CENTER'; k.align_y='CENTER'; k.space_line=.92; k.fill_mode='FRONT' if hasattr(k,'fill_mode') else k.fill_mode
    try: k.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf',check_existing=True)
    except Exception: pass
    m=bpy.data.materials.get('scr10_%s'%str(c)) or mat('scr10_%s'%str(c),c=c,r=.5)[0]; k.materials.append(m); q=bpy.data.objects.new('testo10',k); bpy.context.scene.collection.objects.link(q); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(q); me.materials.clear(); me.materials.append(m); o=bpy.data.objects.new('testo10',me); bpy.context.scene.collection.objects.link(o); _cm10(o,e,nome); o.matrix_basis=M; return o
SU10=Matrix.Rotation(-math.pi/2,4,'X')
def bustina10(e,x,z,testo,r,s,h,c,n=8,seme=1):
    L=bpy.data.materials.get('busta10t') or chiaro('busta10t',(.93,.96,.97),.10,.05); W_,H_=6.6,7.6; rg=np.random.default_rng(seme); nx,ny=16,18; V=[]
    for l in (0,1):
        for j in range(ny):
            for i in range(nx): u,v=i/(nx-1)*2-1,j/(ny-1)*2-1; g=max(0.,1-abs(u)**7)*max(0.,1-abs((v-.38)/.62)**7); V.append((x+u*W_/2,(.06 if l==0 else .14+(.84+.07*math.sin(u*4+seme)*math.cos(v*5))*g),z+v*H_/2))
    F=[(l*nx*ny+j*nx+i,l*nx*ny+j*nx+i+1,l*nx*ny+(j+1)*nx+i+1,l*nx*ny+(j+1)*nx+i) for l in (0,1) for j in range(ny-1) for i in range(nx-1)]; o=_cm10(oggetto('bustina',V,F,L),e,'guarnizioni10'); o.visible_shadow=False
    ro,_=mat('zip10',c=(.55,.03,.02),r=.4); O=[o]; q=scatola('zip',(0,0,0),(W_,.10,.16),ro,.03); _cm10(q,e,'guarnizioni10'); q.matrix_basis=Matrix.Translation((x,.24,z-H_/2+.55)); O.append(q)
    bi,_=mat('eti10',c=(.90,.90,.87),r=.6); q=scatola('eti',(0,0,0),(W_*.86,.012,2.05),bi,.0); _cm10(q,e,'guarnizioni10'); q.matrix_basis=Matrix.Translation((x,.27,z-1.98)); O+=[q,scritta10(testo,1.55,(.03,.03,.035),Matrix.Translation((x,.30,z-1.98))@SU10,e,'guarnizioni10')]
    for k in range(n): a=2*math.pi*k/n*1.0+rg.uniform(-.3,.3); d=rg.uniform(.25,1.); O.append(guarnizione10(e,r,s,h,c,M=Matrix.Translation((x+d*math.cos(a)*(2.85-r),.13+.15*(k%3),z+1.42+d*math.sin(a)*(2.05-r)))@Matrix.Rotation(math.radians(rg.uniform(-5,5)),4,'X')@Matrix.Rotation(math.radians(rg.uniform(-5,5)),4,'Z')))
    return O
def guarnizioni10():
    e=_vuoto10(); e.matrix_basis=W0.copy(); ne=(.030,.030,.032); bustina10(e,-7.2,0,'3/8',.725,.40,.20,ne,10,1); bustina10(e,0,0,'1/2',.925,.60,.20,ne,9,2); bustina10(e,7.2,0,'3/4',1.20,.85,.25,ne,7,3)
def oring10():
    e=_vuoto10(); e.matrix_basis=W0.copy(); pl,_=mat('scat10',c=(.030,.10,.22),r=.38,coat=.25); LX,LZ,H_=19.,12.4,2.6; q=lambda c,d: _cm10(scatola('scat10',(0,0,0),d,pl,.05),e,'oring10').__setattr__('matrix_basis',Matrix.Translation(c)); q((0,.15,0),(LX,.30,LZ))
    for z in (-LZ/2,LZ/2): q((0,H_/2,z),(LX+.2,H_,.22))
    for x in (-LX/2,LX/2): q((x,H_/2,0),(.22,H_,LZ))
    for x in (-LX/4,0,LX/4): q((x,H_/2-.15,0),(.14,H_-.3,LZ))
    q((0,H_/2-.15,0),(LX,H_-.3,.14)); rg=np.random.default_rng(4); ne,_=mat('gom_o10',c=(.028,.028,.030),r=.5)
    for i in range(4):
        for j in range(2):
            r=(.42,.55,.70,.85,1.0,1.2,1.4,1.65)[i+4*j]; s=max(.10,r*.15); T=[(r+s*math.cos(t),s+s*math.sin(t)) for t in np.linspace(0,2*math.pi,13)[:-1]]
            for k in range((12,11,9,8,6,5,4,3)[i+4*j]): V,F=tornio(T,40,True); o=_cm10(oggetto('oring',[(x,z,-y) for x,y,z in V],F,ne),e,'oring10'); g=(2.2-r)*.95; o.matrix_basis=Matrix.Translation((-LX/2+LX/8+i*LX/4+rg.uniform(-1,1)*g,.32+.15*k*s/.15*.62,(j-.5)*LZ/2+rg.uniform(-1,1)*max(.05,2.85-r-s)*.9))@Matrix.Rotation(math.radians(rg.uniform(-10,10)),4,'X')@Matrix.Rotation(math.radians(rg.uniform(-10,10)),4,'Z')
def barattolo10(e,x,z,ry=0.):
    pv,_=mat('pas10v',c=(.05,.22,.09),r=.35,coat=.3); bi,_=mat('tap10',c=(.86,.86,.84),r=.4); M=Matrix.Translation((x,0,z))@Matrix.Rotation(math.radians(ry),4,'Y'); O=[]
    for P,m in (([(.001,0),(2.2,0),(2.3,.1),(2.3,3.2),(.001,3.2)],pv),([(2.42,2.6),(2.42,3.7),(2.3,3.8),(.001,3.8)],bi)): V,F=tornio(P,64); o=_cm10(_liscio10(oggetto('pasta10',[(a,c,-b) for a,b,c in V],F,m)),e,'canapa_pasta'); o.matrix_basis=M; O.append(o)
    q=scritta10('PASTA',.86,(.05,.20,.08),M@Matrix.Translation((0,3.815,0))@SU10,e,'canapa_pasta'); O.append(q); t='PASTA'; tx=scritta10(t,.78,(.90,.90,.88),Matrix.Identity(4),e,'canapa_pasta'); V=np.array([v.co[:] for v in tx.data.vertices]); a=V[:,0]/2.33; tx.data.vertices.foreach_set('co',np.c_[2.33*np.sin(a),V[:,1]+1.45,2.33*np.cos(a)].astype(np.float32).ravel()); tx.data.update(); tx.matrix_basis=M; O.append(tx); return O
def canapa_pasta10():
    A_,c=attrezzo('canapa_ciuffo'); c.matrix_basis=W0@Matrix.Translation((-9.2,.95,0.))@Matrix.Rotation(math.radians(14),4,'Y')@Matrix.Scale(1.05,4); e=_vuoto10(); e.matrix_basis=W0.copy(); barattolo10(e,7.4,.2,-8.)
def fascetta10(e,x,z,r=1.35,g=0.,nome='fascette10'):
    ac,_=mat('fas10',c=(.62,.63,.65),m=1.,r=.24); sc,_=mat('fas10s',c=(.06,.06,.065),m=1.,r=.5); M=Matrix.Translation((x,0,z))@Matrix.Rotation(math.radians(g),4,'Y'); O=[]; n=96; w=.90; V=[]
    for i in range(n+1):
        q=-math.pi/2+2*math.pi*i/n*1.10; rr_=r+(.075 if i/n*1.10>1.0 else 0.)+(.0 if i/n*1.10<1.02 else .55*(i/n*1.10-1.02)*4)
        for d,y in ((0,0),(.07,0),(.07,w),(0,w)): V.append(((rr_+d)*math.cos(q),y,-(rr_+d)*math.sin(q)))
    F=[(i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j) for i in range(n) for j in range(4)]; o=_cm10(_liscio10(oggetto('nastro10',V,F,ac),50),e,nome); o.matrix_basis=M; O.append(o)
    for i in range(16): q=-math.pi/2+.55+i*.105; o=_cm10(scatola('tacca',(0,0,0),(.055,.52,.05),sc,.0),e,nome); o.matrix_basis=M@Matrix.Translation(((r+.055)*math.cos(q),w/2,-(r+.055)*math.sin(q)))@Matrix.Rotation(q+math.pi/2+.35*0,4,'Y'); O.append(o)
    b=_cm10(scatola('chiocciola',(0,0,0),(1.35,.80,.78),ac,.14),e,nome); b.matrix_basis=M@Matrix.Translation((.10,w/2,r+.42)); O.append(b)
    V,F=tornio([(.001,0),(.26,0),(.26,.42),(.42,.42),(.42,.92),(.36,1.0),(.001,1.0)],6); o=_cm10(oggetto('vite10',[(c+.0,a,b_) for a,b_,c in V],F,ac,False),e,nome); o.matrix_basis=M@Matrix.Translation((.72,w/2,r+.42)); O.append(o); t=_cm10(scatola('taglio',(0,0,0),(.10,.62,.12),sc,.0),e,nome); t.matrix_basis=M@Matrix.Translation((1.71,w/2,r+.42)); O.append(t); return O
def fascette10(): e=_vuoto10(); e.matrix_basis=W0.copy(); fascetta10(e,-4.2,.6,1.25,12); fascetta10(e,.2,-1.0,1.45,-24); fascetta10(e,4.9,.7,1.25,30)
def flessibile10(P,nome='flessibili',q=150):
    t=flessibile_t(P,.60,nome,q=q); o=t.o; ni,_=mat('nichel4',c=(.66,.64,.60),m=1.,r=.24); bu,_=mat('bussola4',c=(.62,.63,.64),m=1.,r=.30); ot,_=mat('cod10',c=(.70,.62,.46),m=1.,r=.26); go,_=mat('gom_c10',c=(.03,.03,.032),r=.5); O=[o]; W=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',W); C=W.reshape(-1,3)[:len(W)//60*20].reshape(-1,20,3).mean(1)
    for k,(a,b) in enumerate(((C[0],C[3]),(C[-1],C[-4]))):
        d=Vector(a-b).normalized(); M=Matrix.Translation(Vector(a))@d.to_track_quat('Z','Y').to_matrix().to_4x4(); L=[([(.60,-2.0),(.70,-1.95),(.70,-1.35),(.655,-1.28),(.655,-1.08),(.70,-1.0),(.70,-.35),(.62,-.30),(.60,-.30)],bu,40),([(.50,-.30),(.66,-.30),(.66,.0),(.50,.0)],bu,40)]
        if k==0: L.append(([(.62,-.12),(.94,-.12),(1.04,.02),(1.04,1.12),(.96,1.24),(.64,1.24),(.64,.2)],ni,6))
        else: fi=[(.42 if j%2 else .50,.98+.075*j) for j in range(20)]; L+=[([(.001,-.1),(.60,-.1),(.63,.0),(.63,.70),(.56,.78),(.001,.78)],ni,6),([(.44,.76)]+[(.40,.80)]+fi+[(.38,2.52),(.24,2.52),(.24,.8)],ot,40),([(.40+.12*math.cos(u),.86+.10*math.sin(u)) for u in np.linspace(0,2*math.pi,11)[:-1]],go,32)]
        for g,m,s_ in L: e=cil(nome,g,m,s_,True,s_!=6); e.matrix_world=M; e['nome']=nome; O.append(e)
    return O
def flessibili10(): flessibile10([(-17.5,.62,-1.6),(-6,.62,-1.3),(6,.62,-1.75),(17.5,.62,-1.5)]); flessibile10([(17.5,.62,1.6),(6,.62,1.25),(-6,.62,1.7),(-17.5,.62,1.5)])
def teflon10():
    A_,c=attrezzo('teflon_rotolo'); c.matrix_basis=W0@Matrix.Translation((-9.2,.82,-1.4)); B_,d=attrezzo('teflon_rotolo'); [bpy.data.objects.remove(o) for o in list(B_.oggetti('a.teflon_rotolo')) if o.name.startswith('a_teflon_rotolo.002') or (o.type=='MESH' and len(o.data.vertices)==24)]; d.matrix_basis=W0@Matrix.Translation((-1.6,.82,.2))@Matrix.Rotation(math.radians(20),4,'Y')
def seghetto10(e=None):
    A_,c=attrezzo('seghetto'); c.matrix_basis=W0 if e is None else e; gu,_=mat('gua10',c=(.05,.18,.44),r=.62); n=26; V=[]; q=np.linspace(math.radians(118),math.radians(422),n); X=(-21.0,-20.9,6.2,6.3)
    for x in X:
        for r in (.50,.92): V+=[(x,.36+r*math.sin(t),r*math.cos(t)) for t in q]
    m=2*n; F=[]
    for i in range(len(X)-1):
        for j in range(n-1): F+=[(i*m+n+j,i*m+n+j+1,(i+1)*m+n+j+1,(i+1)*m+n+j),(i*m+j+1,i*m+j,(i+1)*m+j,(i+1)*m+j+1)]
        F+=[(i*m,i*m+n,(i+1)*m+n,(i+1)*m),(i*m+n-1,(i+1)*m+n-1,(i+1)*m+2*n-1,i*m+2*n-1)]
    F+=[(j,j+1,n+j+1,n+j) for j in range(n-1)]+[((len(X)-1)*m+j+1,(len(X)-1)*m+j,(len(X)-1)*m+n+j,(len(X)-1)*m+n+j+1) for j in range(n-1)]; o=_cm10(_liscio10(oggetto('guaina10',V,F,gu)),c,'seghetto'); return A_,c,A_.oggetti('a.seghetto')+[o]
def cutter10(M=None,fuori=0.):
    A_,c=attrezzo('cutter'); c.matrix_basis=W0 if M is None else M; C_=[o for o in A_.oggetti('a.cutter') if o.type=='MESH' and len(o.data.vertices)]; L_=[o for o in C_ if min(v.co.y for v in o.data.vertices)<1.2 and max(v.co.y for v in o.data.vertices)<5.]; S_=[o for o in C_ if o.name.split('.')[0]=='a_cutter' and o not in L_ and min(v.co.x for v in o.data.vertices)>.35]; B_=[(o,o.matrix_basis.copy()) for o in L_+S_]
    def lama(k): [setattr(o,'matrix_basis',Matrix.Translation((0,2.75*(1-k),0))@b) for o,b in B_]
    lama(fuori); return A_,c,C_,L_,S_,lama
def matita_pennarello10(): A_,a=attrezzo('matita'); a.matrix_basis=W0@Matrix.Translation((-1.0,0,0)); B_,b=attrezzo('pennarello'); b.matrix_basis=W0@Matrix.Translation((1.1,2.2,0))
def straccio_carta10(): A_,a=attrezzo('straccio'); a.matrix_basis=W0@Matrix.Translation((-6.4,.1,0))@Matrix.Rotation(math.radians(8),4,'Y')@Matrix.Scale(.92,4); B_,b=attrezzo('carta'); b.matrix_basis=W0@Matrix.Translation((5.6,.1,.4))@Matrix.Rotation(math.radians(-6),4,'Y')
def guanti10():
    g=_dpi_fila('guanto_dpi'); K_=.80
    for s,x,y,a in ((-1,-1.00,.0,.12),(1,-.62,.17,-.10)): e=g((.12,.125,.135),(.03,.031,.034),s); e.matrix_world=Matrix.Translation((x,0,y))@Matrix.Rotation(a,4,'Z')@Matrix.Scale(K_,4)
    for s,x,y,a in ((-1,.55,.0,.10),(1,.95,.16,-.12)): e=g((.80,.52,.03),(.76,.47,.02),s); e.matrix_world=Matrix.Translation((x,0,y))@Matrix.Rotation(a,4,'Z')@Matrix.Scale(K_,4)
def tester10():
    d=_spazio_fila('tester_due.py'); T=d['TesterDue'](); T.metti(0,(-2.4,1.75,-13.),(0,0,1),(0,1,0)); T.metti(1,(2.6,1.45,-9.5),(0,0,1),(0,1,0)); T.tira_cavo(mezzo=[(-2.6,.9,17.2),(-.6,.4,19.2),(1.6,.4,18.6),(2.8,.8,15.6)],dritto=2.0)
# ---------- LE FILE SUL TELO: a 12·k+6 l'attrezzo k sta fermo in alto, girato verso chi guarda
fila_attrezzi('a10_fila_chiavi',['giratubi','pappagallo','chiave_rullino','chiave_fissa','forbice_tubi','tagliatubi','chiave_lavabo'],dove='tavolo')
fila_attrezzi('a10_fila_sottili',[('cacciavite_taglio',None,dict(tilt=8)),('cacciavite_croce',None,dict(tilt=8)),('brugole',lambda: (lambda e: (setattr(e,'matrix_basis',W0.copy()),brugole10(e)))(_vuoto10()),dict(lato='z',gira=0)),('cutter',lambda: cutter10() and None,dict(lato='x',gira=90)),'pinza_becchi',('matita_pennarello',matita_pennarello10),'spatola','spazzola_ferro','torcia','calibro'],dove='tavolo')
fila_attrezzi('a10_fila_fuori',[('livella',None,dict(lato='z',gira=90,tilt=6)),('seghetto',lambda: seghetto10(),dict(lato='z',gira=90)),'metro',('tester_due',tester10,dict(lato='y',gira=0)),('guanti',guanti10,dict(dritto=True)),('occhiali',None,dict(tilt=-11)),('straccio_carta',straccio_carta10,dict(dritto=True))],dove='tavolo')
fila_attrezzi('a10_fila_ricambi',[('guarnizioni10',guarnizioni10,dict(lato='y',gira=0)),('oring10',oring10,dict(lato='y',gira=0)),('teflon_rotolo',teflon10,dict(lato='y',gira=0)),('canapa_pasta',canapa_pasta10,dict(dritto=True,gira=0)),('fascette10',fascette10,dict(lato='y',gira=0)),('flessibili',flessibili10,dict(lato='y',gira=0))],dove='tavolo')
# ---------- OGNI COSA AL SUO POSTO: la borsa vuota, e gli attrezzi che entrano uno alla volta
_MINI10=__import__('os').environ.get('MINI10')
_ev10=lambda k,d: eval(__import__('os').environ.get(k,d))
CR10=_ev10('CAM10R','((15,90,106),(.4,10.2,2.0),54,11,(0,16,3))')
class Cosa10:
    def __init__(s,O,t0,via='su',dura=9.):
        s.O=[o for o in O if o.type in ('MESH','CURVE','FONT') and not o.hide_render]; s.R=[]; s.t0,s.d,s.via=t0,dura,via; s.k=None
        for o in O:
            r=o
            while r.parent is not None: r=r.parent
            if r not in s.R: s.R.append(r)
        bpy.context.view_layer.update(); s.B=[r.matrix_world.copy() for r in s.R]; Q=np.array([tuple(o.matrix_world@Vector(c)) for o in s.O for c in o.bound_box])/K; s.p=Vector((float(Q[:,0].mean()),float(Q[:,2].min()),float(-Q[:,1].mean())))
    def metti(s,i):
        k=min(1.,max(0.,(i-s.t0)/s.d)); [setattr(o,'hide_render',k<=0) for o in s.O]
        if k==s.k: return
        s.k=k; e=1-(1-k)**1.9
        if s.via=='piano': dy,dz,a=54*(1-sm(k)**.9),0.,0.
        elif s.via=='sotto': dy,dz,a=[float(np.interp(e,(0,.62,.82,1.),q)) for q in ((52,15.5,8.5,0),(34,8.5,0,0),(30,27,10,0))]
        elif s.via=='fuori': dy,dz,a=44*(1-e),15*max(0.,1-e/.75),0.
        else: dy,dz,a=58*(1-e),0.,0.
        M=W0@Matrix.Translation((0,dy,dz))@Matrix.Translation(s.p)@Matrix.Rotation(math.radians(a),4,'X')@Matrix.Translation(-s.p)@W0.inverted()
        for r,b in zip(s.R,s.B): r.matrix_world=M@b
def in_piedi10(tipo,x,y,z,M): A_,c=attrezzo(tipo); c.matrix_basis=W0@Matrix.Translation((x,y,z))@M; return A_.oggetti('a.'+tipo)
RX10=lambda g: Matrix.Rotation(math.radians(g),4,'X')
RY10=lambda g: Matrix.Rotation(math.radians(g),4,'Y')
RZ10=lambda g: Matrix.Rotation(math.radians(g),4,'Z')
def guanto_piu10(c,polso,s,x,y,z,roll,pende=0.,k=.66): e=_dpi_fila('guanto_dpi')(c,polso,s); e.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(pende),4,'X')@Matrix.Rotation(math.radians(roll),4,'Y')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Diagonal((k,k,k*.36,1)); return list(e.children)
def metro_cassa10(x,y,z):
    A_,c=attrezzo('metro'); O=[]; ac,_=mat('gancio10',c=(.62,.63,.65),m=1.,r=.25)
    for o in A_.oggetti('a.metro'):
        if o.type=='MESH' and max(abs(v.co.z) for v in o.data.vertices)<27 and (max(v.co.y for v in o.data.vertices)<1.5): o.hide_render=True; continue
        O.append(o)
    c.matrix_basis=W0@Matrix.Translation((x,y,z))@RY10(90)@Matrix.Translation((0,0,-29)); g=scatola('gancio10',(0,0,0),(.09,4.4,1.5),ac,.03); _cm10(g,c,'metro'); g.matrix_basis=Matrix.Translation((1.78,3.4,29)); h=scatola('gancio10b',(0,0,0),(1.1,.09,1.5),ac,.03); _cm10(h,c,'metro'); h.matrix_basis=Matrix.Translation((2.28,5.6,29)); return [o for o in O if not o.hide_render]+[g,h]
def occhiali_tasca10(x,y,z):
    e=_dpi_fila('occhiali_dpi')(); O=list(e.children); e.matrix_world=Matrix.Translation(v3(x,y,z))
    for o in O:
        if o.name.split('.')[0]=='stang': o.hide_render=True
    return [o for o in O if not o.hide_render]
def busta_tester10(x,y,z,ry=0.):
    e=_vuoto10('busta10'); e.matrix_basis=W0@Matrix.Translation((x,y,z))@RY10(ry); ne,n=mat('nylon10',c=(.045,.047,.053),r=.72); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':3.,'Detail':6.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.06}); n.su('Normal',b.outputs[0]); zi,_=mat('cerniera10',c=(.55,.56,.58),m=1.,r=.35); bi,_=mat('eti10',c=(.90,.90,.87),r=.6); O=[]
    def q(c,d,m,s_,nome='busta10'): o=scatola('busta',(0,0,0),d,m,s_); _cm10(o,e,nome); o.matrix_basis=Matrix.Translation(c); O.append(o)
    q((0,8.6,0),(8.6,17.2,1.5),ne,.55); q((0,15.6,.76),(7.4,.42,.14),zi,.05); q((3.1,15.2,.92),(.42,1.3,.12),zi,.05); q((0,12.9,.77),(6.4,2.0,.03),bi,.0); O.append(scritta10('TENSIONE',.92,(.03,.03,.035),Matrix.Translation((0,12.9,.80)),e,'busta10')); return O
FLX10=((2.6,8.2),(5.0,8.4))
SCA10=((-19.9,9.4,'GUARNIZIONI',(.06,.22,.50)),(-9.6,9.4,'O-RING',(.55,.08,.03)),(.7,9.4,'TEFLON',(.75,.42,.03)),(11.0,9.4,'CANAPA\nE PASTA',(.10,.34,.12)),(20.7,7.9,'FASCETTE',(.30,.30,.32)))
def scatola18(x,y,z,w,h,d,testo,c):
    e=_vuoto10('scatola18'); e.matrix_basis=W0@Matrix.Translation((x,y,z)); m,_=mat('sca18_'+testo[:5],c=c,r=.35,coat=.2); bi,_=mat('eti10',c=(.90,.90,.87),r=.6); O=[]
    def q(p,d_,m_,s_): o=scatola('scatoletta',(0,0,0),d_,m_,s_); _cm10(o,e,'scatoletta'); o.matrix_basis=Matrix.Translation(p); O.append(o)
    q((0,(h-1.5)/2,0),(w-.3,h-1.5,d-.3),m,.22); q((0,h-.8,0),(w,1.6,d),m,.25); q((0,h+.01,0),(w*.90,.05,d*.60),bi,.0); q((0,h*.42,d/2-.13),(w*.82,h*.42,.05),bi,.0); L=testo.split('\n'); n=max(len(t) for t in L); g=min(w*.90/n/.54,d*.60/len(L)/1.25); O.append(scritta10(testo,g/1.38,(.03,.03,.035),Matrix.Translation((0,h+.05,.05))@SU10,e,'scatoletta')); g=min(w*.80/n/.54,h*.40/len(L)/1.25); O.append(scritta10(testo,g/1.38,(.03,.03,.035),Matrix.Translation((0,h*.42,d/2-.09)),e,'scatoletta')); return O
def cose10(y=-9.):
    L=[]; q=lambda t0,via,O: L.append(Cosa10(O,t0,via))

    q(1,'piano',in_borsa('livella',0,y+1.7,10.8,tip='libero')); q(5.5,'piano',seghetto10(W0@Matrix.Translation((10.2,y+4.15,5.3)))[2]); fl=[]
    for h,z in FLX10: fl+=flessibile10([(-17.6,y+h,z),(-6,y+h-.1,z+.15),(6,y+h+.1,z-.15),(17.6,y+h,z)])
    q(10,'piano',fl)

    for k,(t,x,h) in enumerate((('giratubi',-21,28.5),('pappagallo',-14.5,24.5),('chiave_fissa',-1.5,26.),('forbice_tubi',5.5,25.),('tagliatubi',12.5,24.))): q(23+4*k,'su',in_borsa(t,x,y+h,-8.6,ry=90))
    q(43,'su',in_borsa('chiave_lavabo',19.5,y+3,-8.6,tip='giu'))

    e=_vuoto10('brug10'); e.matrix_basis=W0@Matrix.Translation((-13.5,y+20.5,.2))@RY10(12); br=brugole10(e,.10); cu=cutter10(W0@Matrix.Translation((-9.5,y+6.,0)))
    M_=[in_borsa('cacciavite_taglio',-21,y+6,0,tip='giu'),in_borsa('cacciavite_croce',-17.5,y+6,0,tip='giu'),br,cu[2],in_borsa('pinza_becchi',-5,y+6,0,tip='giu'),in_borsa('matita',-1.5,y+9,0,tip='giu')+in_borsa('pennarello',1.,y+9,0,tip='giu'),in_borsa('spatola',5.5,y+6,0,tip='giu'),in_piedi10('spazzola_ferro',11.5,y+7.6,-1.4,RX10(-90)),in_borsa('torcia',17.,y+2.,0,tip='giu'),in_borsa('calibro',21.5,y+22,0,tip='libero',rz=-90)]
    for k,O in enumerate(M_): q(56+2.5*k,'sotto',O)

    for k,(x,w,t,c) in enumerate(SCA10): q(91+4*k,'su',scatola18(x,y+14.9,8.2,w,7.6,7.4,t,c))

    q(120,'fuori',in_piedi10('straccio',-17.8,y+17.2,15.05,RZ10(7)@RX10(90)@Matrix.Diagonal((.80,.30,.80,1)))); q(125,'fuori',guanto_piu10((.12,.125,.135),(.03,.031,.034),-1,-13.9,y+14.1,15.75,-7,5)+guanto_piu10((.80,.52,.03),(.76,.47,.02),1,-10.4,y+14.3,16.75,6,9))

    q(138,'fuori',metro_cassa10(5.6,y+12.4,20.6)); q(142,'fuori',in_piedi10('carta',7.5,y+18.4,14.95,RZ10(-4)@RX10(90)@Matrix.Scale(.80,4))); q(146,'fuori',occhiali_tasca10(12.7,y+13.7,16.25)); q(150,'fuori',busta_tester10(15.7,y+7.9,15.5,-2))
    q(163,'su',in_borsa('chiave_rullino',-8,y+26.5,-8.6,ry=90)); return L
def tasche_piene10(q=3.8):
    for o in [o for o in bpy.data.objects if o.type=='MESH' and o.get('nome')=='borsa']:
        n=len(o.data.vertices); v=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); M=np.array(o.matrix_world); w=v@M[:3,:3].T+M[:3,3]; X,Y,Z=w[:,0]/K,w[:,2]/K+9,-w[:,1]/K
        if Z.min()<14.0 or Y.min()<4.9 or Y.max()>16.3: continue
        for x0,x1 in ((-22.5,-3.),(3.,22.5)):
            m=(X>x0-.4)&(X<x1+.4)
            if m.any(): u=np.clip((X-x0)/(x1-x0),0,1); g=np.clip((Y-5.2)/10.4,0,1); w[:,1]-=np.where(m,q*np.clip(np.sin(np.pi*u.astype(float)),0,1)**.7*(.25+.75*g),0)*K
        I=np.linalg.inv(M); o.data.vertices.foreach_set('co',(w@I[:3,:3].T+I[:3,3]).astype(np.float32).ravel()); o.data.update()
@ripresa
def a10_tasche():
    stanza10(((3,92,34),(0,6,-1.5),58,12,(0,4,1))); borsa(y=-9); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a10_riempie():
    stanza10(CR10); borsa(y=-9); bpy.context.view_layer.update(); tasche_piene10(); L=cose10(-9.); MO=[o for c in L for o in c.O]
    def anim(f): i=f/1.25; [c.metti(i) for c in L]
    return dict(n=221,anim=anim,camp=8,lastra=76,mobili=MO,mar=.02,fuori_no=tuple(sorted({o.get('nome') for o in MO if o.get('nome')})))
# ---------- IL FURGONE CHE SI RIEMPIE
def posa_giu10(O,x,y,z,g=0.,k=1.):
    bpy.context.view_layer.update(); O=[o for o in O if o.type=='MESH' and not o.hide_render]; Q=np.array([tuple(o.matrix_world@Vector(c)) for o in O for c in o.bound_box])/K; c=Vector(((Q[:,0].min()+Q[:,0].max())/2,Q[:,2].min(),-(Q[:,1].min()+Q[:,1].max())/2)); M=W0@Matrix.Translation((x,y,z))@RY10(g)@Matrix.Scale(k,4)@Matrix.Translation(-c)@W0.inverted(); R_=[]
    for o in O:
        r=o
        while r.parent is not None: r=r.parent
        if r not in R_: R_.append(r)
    for r in R_: r.matrix_world=M@r.matrix_world
    bpy.context.view_layer.update(); return O
class Arriva10:
    def __init__(s,O,t0,dura=12.,da=(0,-60,90),mezzo=None,su=8.):
        s.O=[o for o in O if o.type in ('MESH','CURVE','FONT') and not o.hide_render]; s.R=[]; s.t0,s.d,s.su=t0,dura,su; s.k=None
        for o in O:
            r=o
            while r.parent is not None: r=r.parent
            if r not in s.R: s.R.append(r)
        bpy.context.view_layer.update(); s.B=[r.matrix_world.copy() for r in s.R]; Q=np.array([tuple(o.matrix_world@Vector(c)) for o in s.O for c in o.bound_box])/K; c=np.array((float(Q[:,0].min()+Q[:,0].max())/2,float(Q[:,2].min()),float(-(Q[:,1].min()+Q[:,1].max())/2))); s.p0=np.array(da,float)-c; s.p1=(np.array(mezzo,float)-c) if mezzo is not None else np.array((math.copysign(21.,c[0])-c[0],su,0.))
    def metti(s,i):
        k=min(1.,max(0.,(i-s.t0)/s.d)); [setattr(o,'hide_render',k<=0) for o in s.O]
        if k==s.k: return
        s.k=k; e=sm(k)
        if e<.6: u=e/.6; q=1-(1-u)**1.35; v=1-(1-min(1.,u*2.6))**2; p=s.p0*(1-q)+s.p1*q; p[1]=s.p0[1]*(1-v)+s.p1[1]*v+4*math.sin(math.pi*u)*(s.p0[1]<-20)
        else: u=(e-.6)/.4; p=s.p1*(1-sm(u/.75)); p[1]=s.p1[1]*(1-sm((u-.72)/.28))
        for r,b in zip(s.R,s.B): r.matrix_world=Matrix.Translation(v3(*p))@b
class Nastro10:
    def __init__(s,P,w=(0,1,0),largo=3.4,spess=.20,n=90,nome='cinghie',m=None):
        s.w=np.array(w,float); s.w/=np.linalg.norm(s.w); s.l,s.s,s.n=largo,spess,n; s.P=P; F=[(i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j) for i in range(n-1) for j in range(4)]+[(0,1,2,3),tuple((n-1)*4+j for j in (3,2,1,0))]; s.o=oggetto('nastro10',[(0,0,0)]*(4*n),F,m or nastro_mat10(),False); s.o['nome']=nome; u=s.o.data.uv_layers.new(name='UV'); L=np.empty(len(s.o.data.loops),int); s.o.data.loops.foreach_get('vertex_index',L); s.uv=(u,L); s.metti(1.)
    def linea(s,P,q): P=np.array(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; return np.stack([np.interp(q*d[-1],d,P[:,j]) for j in range(3)],-1),d[-1]
    def metti(s,k,P=None,pugno=None):
        s.P=s.P if P is None else P; q=np.minimum(np.linspace(0,1,s.n),k); C,L=s.linea(s.P,q); C2_,_=s.linea(s.P,np.linspace(0,1,s.n)); t=np.gradient(C2_,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; w=np.empty_like(t); w_=s.w
        for j_,ti in enumerate(t): w_=w_-ti*(w_@ti); w_=w_/(np.linalg.norm(w_)+1e-9); w[j_]=w_
        nn=np.cross(t,w); l=np.full(s.n,s.l)
        if pugno is not None and pugno[2]>0: l=l*(1-pugno[2]*np.clip(1.6-1.6*np.linalg.norm(C-np.array(pugno[0]),axis=1)/pugno[1],0,1)**1.5)
        a=w*l[:,None]/2; V=np.stack([C-a-nn*s.s/2,C+a-nn*s.s/2,C+a+nn*s.s/2,C-a+nn*s.s/2],1).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=k<=0
        if P is None or not hasattr(s,'_u'): s._u=1; U=np.array([(a*L*.35,b) for a in np.linspace(0,1,s.n) for b in (0,1,1,0)]); s.uv[0].data.foreach_set('uv',U[s.uv[1]].astype(np.float32).ravel())
def nastro_mat10():
    m=bpy.data.materials.get('nastro10m')
    if m: return m
    m,n=mat('nastro10m',c=(.80,.36,.02),r=.72); uv=n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeTexCoord').outputs['UV']}); M=lambda op,a,b=0.: n('ShaderNodeMath',{0:a,1:b},operation=op).outputs[0]; b=M('ABSOLUTE',M('SUBTRACT',uv.outputs[1],.5)); riga=M('MULTIPLY',M('GREATER_THAN',b,.30),M('LESS_THAN',b,.38)); mx=n('ShaderNodeMix',{0:riga},data_type='RGBA'); mx.inputs[6].default_value=(.80,.36,.02,1); mx.inputs[7].default_value=(.10,.045,.01,1); n.su('Base Color',mx.outputs[2]); w=M('SINE',M('ADD',M('MULTIPLY',uv.outputs[0],70.),M('MULTIPLY',b,46.))); bu=n('ShaderNodeBump',{'Height':w,'Strength':.35,'Distance':.02}); n.su('Normal',bu.outputs[0]); return m
def cassa10(x,y,z,w=34.,d=30.,h=17.,c=(.16,.18,.20),nome='chimici10',testo=None):
    e=_vuoto10('cassa10'); e.matrix_basis=W0@Matrix.Translation((x,y,z)); pl,n=mat('cassa10%d'%int(c[0]*999),c=c,r=.48); O=[]
    def q(p,m_,s_=.12): o=scatola('cassa10',(0,0,0),m_,pl,s_); _cm10(o,e,nome); o.matrix_basis=Matrix.Translation(p); O.append(o)
    q((0,.4,0),(w,.8,d)); [q((sx*(w/2-.35),h/2,0),(.7,h,d)) for sx in (-1,1)]; [q((0,h/2,sz*(d/2-.35)),(w,h,.7)) for sz in (-1,1)]; [q((0,h-.6,sz*(d/2+.2)),(w+1.,1.4,.7)) for sz in (-1,1)]; [q((sx*(w/2+.2),h-.6,0),(.7,1.4,d+1.)) for sx in (-1,1)]
    if testo: bi,_=mat('eti10',c=(.90,.90,.87),r=.6); o=scatola('eti',(0,0,0),(w*.80,4.6,.06),bi,.0); _cm10(o,e,nome); o.matrix_basis=Matrix.Translation((0,h*.46,d/2+.06)); O+=[o,scritta10(testo,min(2.6,w*.98/len(testo)),(.03,.03,.035),Matrix.Translation((0,h*.46,d/2+.12)),e,nome)]
    return O
def medicazione10(x,y,z,k=1.):
    e=_vuoto10('medic10'); e.matrix_basis=W0@Matrix.Translation((x,y,z))@Matrix.Scale(k,4); bi,_=mat('medb10',c=(.86,.87,.86),r=.35,coat=.2); ve,_=mat('medv10',c=(.01,.27,.09),r=.45); O=[]
    def q(p,d,m,s_=.0): o=scatola('medic',(0,0,0),d,m,s_); _cm10(o,e,'medicazione10'); o.matrix_basis=Matrix.Translation(p); O.append(o)
    q((0,9.,0),(25,18,8.),bi,.7); q((0,11.6,4.05),(2.3,7.6,.12),ve); q((0,11.6,4.05),(7.6,2.3,.12),ve); q((0,18.6,0),(7.,1.2,1.6),ve,.3); O.append(scritta10('MEDICAZIONE',3.1,(.01,.20,.07),Matrix.Translation((0,3.6,4.08)),e,'medicazione10')); return O
def bottiglie10():
    Z=importa('A08',solo=('cas.candeggina',),nomi={'cas.candeggina':'candeggina10'}); a=[o for o in Z.oggetti('cas.candeggina') if o.type=='MESH' and not o.hide_render]; [o.__setitem__('nome','candeggina10') for o in a]; A_,c=attrezzo('flacone'); c.matrix_basis=W0@RX10(180); b=[o for o in A_.oggetti('a.flacone') if o.type=='MESH' and not o.hide_render]; [o.__setitem__('nome','anticalcare10') for o in b]; B_,d=attrezzo('spray'); d.matrix_basis=W0.copy(); s=[o for o in B_.oggetti('a.spray') if o.type=='MESH' and not o.hide_render]; [o.__setitem__('nome','spray10') for o in s]; return a,b,s
XC10,YC10,ZC10=64.5,(59.6,109.6),(-58,-108,-165)
@ripresa
def a10_carica():
    furgone(); scaffale_f(-1); scaffale_f(1); al,_=mat('alu_f',c=(.70,.71,.72),m=1.,r=.34); [scat('scaffale',-42,36,150.4,153,z-1.6,z+1.6,al,.3) for z in (-236,-130,-24)]; L=[]; N_=[]
    def cas(t,c,x,y,z,g,t0,dura=12.,**k): O,G=cassetta_f(t,c,**k); G.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(g),4,'Z'); L.append(Arriva10(O,t0,dura,da=(x*.32,-58,96)))

    for k,(x,z,t,tp,w,h,d) in enumerate(((-64.6,-165,'PRESSATRICE','valig9',33,28,38),(64.6,-165,'CEMENTO','carto9',33,24,36),(-64.6,-95,'TRAPANO','valig9',33,28,38),(64.6,-95,'POMPA PROVA','valig9',33,28,38))): cas(t,None,x,7.7+(15.6 if tp=='valig9' else 14.)*h/26.,z,0,2+6*k,w=w,h=h,d=d,tipo=tp)

    k=0
    for lato in (-1,1):
        for iy,y in enumerate(YC10):
            for j,z in enumerate(ZC10): t,c=CASS[k%11]; k+=1; h=28 if iy==0 else 26; cas(t,c,lato*XC10,y+12.*h/26.,z,-lato*90*-1*-1,36+5*(iy*3+(2-j)),10.,w=44,h=h,d=32,lato=lato if j==0 else 0)

    TU=((-14.,154.15,1.1,'r',0),(-10.63,155.55,2.5,'g',1),(-6.11,155.05,2.,'g',0),(-2.06,155.05,2.,'g',1),(4.63,158.55,5.5,'a',0),(-7.75,157.62,1.,'b',2),(-4.08,157.33,1.,'b',2),(-1.79,157.99,.9,'r',2))
    T=tubi_f([(((x,y,-250),(x,y,-14)) if v==0 else ((x,y,-14),(x,y,-250)) if v==1 else ((x,y,-240),(x,y,-22.2)))+(r,k) for x,y,r,k,v in TU]); L.append(Arriva10(T,74,16.,da=(-3,150,560),mezzo=(-3,157,-60),su=1.))
    P=np.array([(x+(r+.1)*math.cos(a),y+(r+.1)*math.sin(a)) for x,y,r,_,_ in TU for a in np.linspace(0,2*math.pi,48,endpoint=False)]); xl,xr=P[:,0].min(),P[:,0].max(); P=np.vstack([P[P[:,1]>153],[(xl,150.25),(xr,150.25)]]); from scipy.spatial import ConvexHull; X=P[ConvexHull(P).vertices]; X=np.roll(X,-int(np.argmin(X[:,1]-X[:,0]*.01)),axis=0); X=np.vstack([[((xl+xr)/2,150.25)],X,[((xl+xr)/2,150.25)]])
    for k,z in enumerate((-130,-24)): N_.append((Nastro10([(a,b,z) for a,b in X],(0,0,1),3.4,.30,160),88+2*k,8.)); N_.append((Nastro10([(xr+1.3,152.8,z+1.95),(xr+1.5,146,z+2.3),(xr+.9,139.5,z+1.8),(xr+1.4,133.5,z+2.1)],(1,0,0),3.4,.18,30),96+2*k,2.))
    FB=Fibbia10(); FB.metti((0,0,0)); FB.e.matrix_basis=W0@Matrix.Translation((xr+.1,155.6,-24))@Matrix(((1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,1)))

    for j,(y,x) in enumerate(((16.5,47.7),(78.5,48.4),(127.,48.4))):
        for lato in (-1,1): N_.append((Nastro10([(lato*47.6,y,-33.4),(lato*(x-.4),y,-35.5),(lato*x,y,-40),(lato*x,y,-150),(lato*x,y,-240),(lato*46.8,y,-245)],(0,1,0),3.4,.18,40),102+2*j,9.))

    a,b,s=bottiglie10(); A1=cassa10(-64.6,7.7,-54,32,30,12,(.10,.16,.30),testo='CANDEGGINA'); A2=cassa10(64.6,7.7,-54,32,30,12,(.34,.06,.04),testo='ANTICALCARE'); posa_giu10(a,-64.6,8.5,-55,8); posa_giu10(b,56.6,8.5,-54,-14); posa_giu10(s,69.4,8.5,-55,12)
    for O,t0,x in ((A1+a,118,-64),(A2+b+s,122,64)): L.append(Arriva10(O,t0,12.,da=(x*.32,-58,96)))
    L.append(Arriva10(medicazione10(64,86.95,-46,.80),127,11.,da=(40,-58,110),mezzo=(62,90,0),su=0.))
    MO=[o for c in L for o in c.O]+[n.o for n,_,_ in N_]+FB.O
    def anim(f): i=f/1.25; [setattr(o,'hide_render',bool(i<91)) for o in FB.O]; [c.metti(i) for c in L]; [n.metti(min(1.,max(0.,(i-t)/d))) for n,t,d in N_]
    return dict(n=176,anim=anim,camp=8,lastra=64,mobili=MO,mar=.02,fuori_no=tuple(sorted({o.get('nome') for o in MO if o.get('nome')})))
# ---------- LE MANI DI QUESTE SCENE
exec(compile(open('/home/claude/corso/lezioni/A10/mani18.py').read(),'mani18.py','exec'),globals())
def presa10(H,r,stretta=1.,u0=None): R=H.pieghe(r,stretta,u0); cy,cv,_=H.cil; return R,H.P*cv+np.array([0,cy,0])+H.A*H.zc
def assi_presa10(H,asse,verso): a=-Vector(asse).normalized(); p=-Vector(verso); p=(p-a*p.dot(a)).normalized(); d=a.cross(p) if H.dx else p.cross(a); return a,p,d
def pollice10(H,ch,A3,centro,dove,verso_punta,su,g0=(10.,20.,0.,15.,15.),sp=.86):
    k=lambda v: ch+H.A*float(v.dot(A3[0]))+H.P*float(v.dot(A3[1]))+H.D*float(v.dot(A3[2])); l=lambda v: H.A*float(v.dot(A3[0]))+H.P*float(v.dot(A3[1]))+H.D*float(v.dot(A3[2])); su=Vector(su).normalized(); t=k(Vector(dove)+su*sp-Vector(centro)); w=l((Vector(verso_punta).normalized()-su*.22).normalized())
    def fun(g): J=_punti_sb(H,{'thumb':g}); a,b=J('thumb-phalanx-distal'),J('thumb-tip'); u=(b-a)/np.linalg.norm(b-a); return list(3*(a+(b-a)*.55-t))+list(1.3*(u-w))+list(.012*(np.array(g)-np.array(g0)))
    r=min((_ls_sb(fun,q,bounds=((-50,-30,-45,-10,-12),(50,62,45,62,72)),max_nfev=80) for q in (g0,(0,0,10,10,10),(25,30,-10,20,10),(-20,10,20,10,20))),key=lambda z:z.cost); return tuple(r.x),float(np.linalg.norm(r.fun[:3])/3)
def dita10(H,q): return {k:v for k,v in pieghe_sb(H,q).items()}
# ---------- IL CUTTER CON LA LAMA FUORI: la mano lo prende dal manico, il pollice tira indietro il cursore, il cutter esce. Poi la borsa si svuota
CU10=dict(tip=(-7.8,14.6,1.6),asse=(-.955,-.055,-.29),su=(.05,.62,.78),braccio=(.42,.62,.66),gomito=(34,44,56),obl=24.,lungo=12.6,r=1.02,gira=0.)
def base_cutter10(tip,asse,su): d=-Vector(asse).normalized(); n=Vector(su); n=(n-d*n.dot(d)).normalized(); return Matrix.Translation(Vector(tip))@Matrix((n,d,n.cross(d))).transposed().to_4x4()
class ManoCutter10:
    def __init__(s): s.H=mano_sb('right'); s.O=s.H.O; s.R={round(x,2):presa10(s.H,CU10['r'],x) for x in np.arange(.25,1.001,.075)}; s.ch=s.R[1.][1]; s.g={}
    def metti(s,B,k,via=0.,apre=0.,alza=0.,da=(.72,.60,.42)):
        H=s.H; H.mo.hide_render=bool(via>70.); R3=B.to_3x3(); a=-(R3@Vector((0,1,0))).normalized(); n=(R3@Vector((1,0,0))).normalized(); c=B@Vector((0,CU10['lungo'],0)); f=Vector(CU10['braccio']); f=(f-a*f.dot(a)).normalized(); v=a.cross(f); v=Matrix.Rotation(math.radians(CU10['gira']),3,a)@v; q=Matrix.Rotation(math.radians(CU10['obl']),3,v)@a; A3=assi_presa10(H,q,v); j=round(k,2)
        if j not in s.g: s.g[j]=pollice10(H,s.ch,A3,c,B@Vector((.90,7.0+2.75*(1-j),-.05)),a,n)
        if alza>0 and 'su' not in s.g: s.g['su']=pollice10(H,s.ch,A3,c,B@Vector((.90,8.9,-.05)),a,n,sp=3.3)
        t=s.g[j][0] if alza<=0 else tuple(x*(1-alza)+y*alza for x,y in zip(s.g[j][0],s.g['su'][0])); R=dict(s.R[min(s.R,key=lambda x: abs(x-(1-.75*apre)))][0]); R.update(dita10(H,{'thumb':t})); u=min(via,5.); p=c+v*u+Vector(da).normalized()*(via-u); H.gia=None; posa_presa_sb(H,R,s.ch,tuple(p),tuple(q),tuple(v),tuple((Vector(CU10['gomito'])-c).normalized())); H.mo.hide_render=bool(via>70.); return s.g[j][1]
VSU10=((5,80,42),(1.6,11.5,1.4),53,11,(1,13,3)); VCU10=((1.5,64,36),(-2.4,13.6,2.0),80,20,(-5,14,2))
def mucchio10(cam=VSU10):
    stanza10(cam); borsa(y=-9,divisori=False); O=rinfusa(-9); via_=[o for o in O if o.get('nome') in ('cutter','pasta7','flessibili','spatola','sbavatore')]; [setattr(o,'hide_render',True) for o in via_]; O=[o for o in O if o not in via_]
    v_,_=mat('vaso_p',c=(.03,.22,.08),r=.35,coat=.3); w_,_=mat('vaso_b',c=(.86,.86,.84),r=.4); B=Matrix.Translation(v3(14.2,12.2,-1.2))@Matrix.Rotation(math.radians(-52),4,'Z')@Matrix.Rotation(math.radians(72),4,'X'); Q=[cil('pasta7',[(.001,0),(2.6,0),(2.7,.15),(2.7,3.9),(2.55,4.0),(2.45,3.9),(2.45,2.9),(.001,2.7)],v_,64),cil('pasta7',[(2.72,.6),(2.72,2.9)],w_,64)]
    for q in Q: q.matrix_world=B; q['nome']='pasta7'
    testo12('PASTA',.095,v_,B@Matrix.Translation((0,-.274,.17))@Matrix.Rotation(math.pi/2,4,'X'),'pasta7'); T_=[o for o in bpy.context.scene.objects if o.get('nome')=='pasta7' and o not in Q and o not in via_]; pv=pasta_v10(); P_=Q+T_+[grumo9('pasta7',(11.0,11.8,1.2),(1.9,1.6,1.9),pv,5),grumo9('pasta7',(9.8,11.0,2.3),(2.6,.95,1.9),pv,3,18.),grumo9('pasta7',(8.0,10.55,3.0),(2.7,.55,1.4),pv,8,24.),grumo9('pasta7',(6.2,10.4,3.5),(1.5,.38,.7),pv,11,10.)]
    bpy.context.view_layer.update()
    for o in P_: o.matrix_world=Matrix.Translation(v3(1.8,-.4,-.3))@o.matrix_world
    for o in O:
        if o.get('nome')=='cacciavite_croce' and o.parent is None: o.matrix_world=Matrix.Translation(v3(-.3,-1.5,0))@o.matrix_world
    for r in {o.parent for o in O if o.get('nome')=='cacciavite_croce' and o.parent is not None}: r.matrix_world=Matrix.Translation(v3(-.3,-1.5,0))@r.matrix_world
    bpy.context.view_layer.update(); return O+P_
@ripresa
def a10_cutter():
    stanza10(VCU10) if _MINI10 else mucchio10(VCU10); A_,c,C_,L_,S_,lama=cutter10(fuori=1.); [o.__setitem__('nome','cutter') for o in C_]; [o.__setitem__('nome','cursore10') for o in S_]; H=ManoCutter10()
    def anim(f):
        i=f/1.25; k=1-sm(fra(i,19,32)); u=sm(fra(i,34,46)); lama(k); p=Vector(CU10['tip'])+Vector((44*u,27*u,22*u)); B=base_cutter10(p,CU10['asse'],CU10['su']); c.matrix_basis=W0@B; H.metti(B,k,80*(1-sm(fra(i,1,11.5))),1-sm(fra(i,8.6,12.)),1-sm(fra(i,14.5,18.5))); [setattr(o,'hide_render',bool(u>=.995)) for o in C_+H.O if u>=.995 or o in C_]
    return dict(n=60,anim=anim,camp=8,lastra=76,mobili=C_+H.O,mar=.02,fuori_no=('cutter','cursore10','mano'))

VIE10={'giratubi':(1,0,.12),'seghetto':(-1,5.5,.42),'chiave_rullino':(-1,0,.18),'cacciavite_taglio':(1,0,.18),'metro':(1,0,.12),'livella':(-1,0,.06),'teflon_rotolo':(1,0,.12),'straccio':(1,0,.18)}
@ripresa
def a10_svuota():
    O=mucchio10(); G={}
    for o in O:
        r=o
        while r.parent is not None: r=r.parent
        g=G.setdefault('pasta7' if o.get('nome')=='pasta7' else r.name,[{},[]]); g[0][r.name]=(r,r.matrix_world.copy()); g[1].append(o)
    L=[]
    for R_,T in G.values(): P=np.array([tuple(x.matrix_world@Vector(b)) for x in T for b in x.bound_box])/K; L.append((float(P[:,2].max()),list(R_.values()),T,float(P[:,0].mean()),VIE10.get(T[0].get('nome'),(1,0,.06))))
    L.sort(key=lambda q:-q[0]); m=len(L)
    def anim(f):
        i=f/1.25
        for j,(_,R_,T,x,(v,d1,e1)) in enumerate(L):
            t=min(1.,max(0.,(i-1-j*20./m)/10.)); e=t*t*(1.6-.6*t); M=Matrix.Translation(v3(x*.55*sm((e-e1)/.6),52*e,v*(d1*sm(e/e1)+(22-d1)*sm((e-e1)/.30))))
            for r,b in R_: r.matrix_world=M@b
            [setattr(o,'hide_render',bool(t>=1)) for o in T]
    return dict(n=42,anim=anim,camp=8,lastra=76,mobili=[x for q in L for x in q[2]],mar=.03,fuori_no=tuple(sorted({o.get('nome') for o in O if o.get('nome')})))
# ---------- LA CINGHIA DAVANTI ALLE CASSETTE: si guarda dal corridoio del furgone verso lo scaffale di sinistra (qui la destra di chi guarda è -z)
CCI10=_ev10('CAM10CI','((36,101,-90),(-46,75,-87),37,10,(-48,78,-86))')
YS10,XS10=79.5,-48.2
class Fibbia10:
    def __init__(s):
        s.e=_vuoto10('fibbia10'); ac,n=mat('fib10',c=(.58,.59,.60),m=1.,r=.30); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':2.,'Detail':4.}); q_=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.24,'To Max':.42}); n.su('Roughness',q_.outputs[0]); s.O=[]
        def q(c,d,sm_=.08,rot=None): o=scatola('fibbia10',(0,0,0),d,ac,sm_); _cm10(o,s.e,'fibbia10'); o.matrix_basis=Matrix.Translation(c)@(rot or Matrix.Identity(4)); s.O.append(o); return o
        q((-.35,0,0),(.22,4.5,5.6)); [q((.35,y,0),(1.6,.26,5.6),.1) for y in (-2.2,2.2)]; q((.25,0,-2.45),(.45,4.3,.45),.12)
        for y in (-1,1): V,F=tornio([(.001,-.16),(.42,-.16),(.42,.10),(.001,.16)],24); o=_cm10(oggetto('perno10',[(a,y*2.36+c*y,b) for a,b,c in V],F,ac),s.e,'fibbia10'); o.matrix_basis=Matrix.Translation((.62,0,.45)); s.O.append(o)
        s.le=q((0,0,0),(.60,3.9,3.6),.16); d=[_cm10(scatola('dente10',(0,0,0),(.22,3.6,.16),ac,.03),s.le,'fibbia10') for _ in range(4)]; [o.__setattr__('matrix_basis',Matrix.Translation((-.36,0,-.2+.34*i))) for i,o in enumerate(d)]; s.O+=d
        z=_cm10(scatola('zigrino10',(0,0,0),(.10,3.0,.9),mat('fibn10',c=(.03,.03,.033),r=.6)[0],.03),s.le,'fibbia10'); z.matrix_basis=Matrix.Translation((.33,0,-1.15)); s.O.append(z)
    def metti(s,p,g=16.): s.e.matrix_basis=W0@Matrix.Translation(p); s.le.matrix_basis=Matrix.Translation((.62,0,.45))@RY10(g)@Matrix.Translation((.10,0,-1.0))
def dolce10(P,n=14): return [tuple(p) for p in dolce_cm(P,n)]
@ripresa
def a10_cinghia():
    cam_cm(*CCI10) if _MINI10 else (furgone(CCI10,luce=1.15),scaffale_f(-1)); area('corr',v3(40,150,-60),v3(-60,80,-90),(9,5),420,(1,.98,.95)); C_=[]
    for iy,y in enumerate(YC10):
        for j,z in enumerate(ZC10):
            if _MINI10 and (iy or j>1): continue
            t,c=CASS[iy*3+j]; h=28 if iy==0 else 26; O,G=cassetta_f(t,c,w=44,h=h,d=32); G.matrix_world=Matrix.Translation(v3(-XC10,y+12.*h/26.,z))@Matrix.Rotation(math.radians(90),4,'Z'); (C_.extend([G]+O) if iy==0 and j==1 else None)
    G2=C_[0]; B2=G2.matrix_world.copy(); F_=Fibbia10(); LU=Nastro10([(0,0,0),(0,0,1)],(0,1,0),3.4,.20,110); CO=Nastro10([(0,0,0),(0,0,1)],(0,1,0),3.4,.20,40); CP=Nastro10([(0,0,0),(0,0,1)],(0,1,0),3.4,.20,90); ZF=-84.; N=np.array
    L=mano_sb('left'); R=mano_sb('right'); Rg,rch=presa10(R,.62); Ra,_=presa10(R,.62,.30)

    Lt=tocca10(L,{'thumb':((.65,2.36,1.6),(0,1,0)),'index-finger':((.75,-2.36,.4),(0,-1,0)),'middle-finger':((2.45,-2.7,.7),(0,-1,0))},(-.65,.12,-.75),(.25,.95,0),(6.,-3.2,8.)); La=mescola_sb(Lt[4],{**APERTA_SB,'thumb':(-6,-2,0,6,6)},.6)

    YT,XF=86.85,-47.81; Rc=tocca10(R,{'index-finger':((XF-4.6,YT,-105.8),(0,1,0)),'middle-finger':((XF-5.3,YT,-108.),(0,1,0)),'ring-finger':((XF-4.8,YT,-110.2),(0,1,0)),'pinky-finger':((XF-3.6,YT,-112.2),(0,1,0)),'thumb':((XF,YT-2.7,-104.2),(1,0,0))},(-.93,-.12,.10),(-.25,-.95,0),(XF+1.8,YT+2.6,-108.5),nat={'index-finger':(3.,20.,22.,12.),'middle-finger':(0.,20.,22.,12.),'ring-finger':(-4.,22.,24.,12.),'pinky-finger':(-9.,24.,26.,14.)}); Rap=mescola_sb(Rc[4],APERTA_SB,.7)
    def anim(f):
        i=f/1.25; t=sm(fra(i,10,26)); ar=1-sm(fra(i,.5,8)); la=sm(fra(i,30,36)); k=1-t; b=N((XS10+.55+4.2*k,YS10-2.2*k,ZF)); F_.metti(tuple(b))
        LU.metti(1.,dolce10([(-46.8,YS10,-33.6),(-47.3+.5*k,YS10-1.6*k,-37),(XS10+1.2*k,YS10-8.0*k,-49),(XS10+1.9*k,YS10-10.*k,-60),(XS10+3.0*k,YS10-7.6*k,-71),(b[0]-.05-.5*k,b[1]-1.1*k,ZF+5.4),(b[0]+.02,b[1],ZF)]))
        CO.metti(1.,dolce10([(b[0]-.20,b[1],ZF-2.5),(XS10+3.6*k-.1,YS10-4.5*k,ZF-14),(XS10+2.6*k-.2,YS10-3.6*k,ZF-32),(-47.4,YS10-.6*k,-134.5),(-46.8,YS10,-139)]))
        h=N((-36.5,YS10-6.5,ZF-16.5))*(1-t)+N((-29.5,YS10-8.5,ZF-24.5))*t; h=h*(1-la)+N((b[0]+4.6,b[1]-7.,ZF-13.))*la; u=b+N((.3,0,-2.9)); d=h-u; d/=np.linalg.norm(d); q=h+d*4.8
        CP.metti(1.,dolce10([b+N((.30,0,.6)),b+N((.34,0,-2.9)),(u+h)/2+N((0,-.25-1.6*la,0)),h,q+N((0,-1.1-2*la,0)),q+N((2.4-2*la,-9,-1.2)),q+N((2.2-2*la,-17,-.4))]),pugno=(h,6.5,.58*sm(fra(i,7.5,9.5))*(1-sm(fra(i,30,32)))))

        v=70*ar+70*sm(fra(i,30.5,39)); ap=max(1-sm(fra(i,6.5,8.6)),sm(fra(i,32,34.5))); ch,cs,dd,pp,q_=Lt; metti_sb(L,mescola_sb(q_,La,ap),ch,tuple(b+N(cs)+N((.62*v,-.42*max(0,v-4),.66*v))),dd,pp,(.66,-.45,.60)); L.mo.hide_render=bool(v>68)

        a=-d; fo=N((.8,-.1,0)); fo=fo-a*(fo@a); fo/=np.linalg.norm(fo); ve=np.cross(a,fo); s_=sm(fra(i,31,36.6)); r_=sm(fra(i,36.6,43)); w=70*ar+66*s_; vi=min(w,9.); tira=sum(math.sin(math.pi*min(1.,max(0.,(i-x)/5.))) for x in (44.5,50.5))
        if s_<1: posa_presa_sb(R,Rg if 8<i<30.5 else Ra,rch,tuple(h+ve*vi+N((.70,-.40,-.42))*(w-vi)),tuple(Matrix.Rotation(math.radians(28),3,Vector(ve))@Vector(a)),tuple(ve),(.72,-.44,-.50)); R.mo.hide_render=bool(w>65)
        else: ch,cs,dd,pp,q_=Rc; metti_sb(R,mescola_sb(q_,Rap,1-sm(fra(i,41,43.5))),ch,tuple(N(cs)+N((.55,.42,-.72))*46*(1-r_)+N((.28*tira,2.2*(1-sm(fra(i,41.,43.5))),0))),dd,pp,(.80,-.40,-.42)); R.mo.hide_render=False
        G2.matrix_world=Matrix.Translation(v3(.28*tira,0,0))@B2
    return dict(n=74,anim=anim,camp=8,lastra=72,mobili=F_.O+[LU.o,CO.o,CP.o]+L.O+R.O+C_[1:],mar=.02,fuori_no=('cinghie','fibbia10','mano','cassetta_f'))
# ---------- LA SERA: la sinistra tiene la chiave dal manico, la destra passa lo straccio (prima di qui lo straccio si muoveva da solo)
class Straccio10:
    def __init__(s,O,x=(-14,16),z=(-6,8),alto=5.6):
        A_,c=attrezzo('straccio'); c.matrix_basis=W0.copy(); bpy.context.view_layer.update(); o=[q for q in A_.oggetti('a.straccio') if q.type=='MESH'][0]; o.data=o.data.copy(); n=len(o.data.vertices); q=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',q); M=np.array(o.matrix_world); q=q.reshape(-1,3)@M[:3,:3].T+M[:3,3]; X,Y,Z=q[:,0]/K,q[:,2]/K,-q[:,1]/K; X=X*1.02; Z=Z*.92; r=np.hypot(X,Z); a=np.arctan2(Z,X)
        s.Y=Y; s.V=np.c_[X,Y*(1+.35*np.exp(-(r/3.)**2))+2.9*np.exp(-(r/2.9)**2)+.30*np.sin(3*a+r*.8)*np.clip((r-2.5)/3.,0,1)-.045*np.clip(r-3.4,0,9)**2,Z]; o.parent=None; o.matrix_world=Matrix.Identity(4); o['nome']='straccio'; s.o=o
        s.gx,s.gz=np.arange(x[0],x[1]+.01,.1),np.arange(z[0],z[1]+.01,.1); T=bvh_mondo(O); H=np.full((len(s.gz),len(s.gx)),alto-4.,np.float32)
        for i,zz in enumerate(s.gz):
            for j,xx in enumerate(s.gx):
                h=T.ray_cast(v3(xx,30,zz),Vector((0,0,-1)),50)[0]
                if h is not None: H[i,j]=h[2]/K
        s.H=cv2.GaussianBlur(cv2.dilate(H,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))),(0,0),2.4)
    def metti(s,M):
        M=np.array(M); P=s.V@M[:3,:3].T+M[:3,3]; u,v=(P[:,0]-s.gx[0])/.1,(P[:,2]-s.gz[0])/.1; j,i=np.floor(u).astype(int),np.floor(v).astype(int); ok=(i>=0)&(j>=0)&(i<len(s.gz)-1)&(j<len(s.gx)-1); i,j=np.where(ok,i,0),np.where(ok,j,0); a,b=u-j,v-i; H=s.H; h=np.where(ok,(H[i,j]*(1-a)+H[i,j+1]*a)*(1-b)+(H[i+1,j]*(1-a)+H[i+1,j+1]*a)*b,-9.)+.09+np.clip(s.Y,0,1.2)*.35; d=P[:,1]-h; y=h+np.where(d>.4,d,.4*np.exp(np.clip(d/.4-1,-9,0))); s.o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],y]*K).astype(np.float32).ravel()); s.o.data.update()
@ripresa
def a10_pulisce():
    exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals()); AL=5.6; tavolo_vero(((3.4,42,34),(1.4,AL+.2,.4),52,12,(4,AL,1)),tazza=False); A_,c=attrezzo('chiave_rullino'); MC=Matrix.Translation((10,AL,1.))@RY10(6); c.matrix_basis=W0@MC; bpy.context.view_layer.update(); O=[o for o in A_.oggetti('a.chiave_rullino') if o.type=='MESH' and not o.hide_render]; T=bvh_mondo(O); rg=np.random.default_rng(4); m=[mat('grasso10%d'%i,c=q,r=.35,coat=.4)[0] for i,q in enumerate(((.045,.035,.022),(.42,.38,.27),(.02,.018,.014)))]; D_=[]
    for i in range(900):
        x,z=rg.uniform(.7,12.6),rg.uniform(-5,7); h=T.ray_cast(v3(x,30,z),Vector((0,0,-1)),50)[0]
        if h is None or len(D_)>100: continue
        o=goccia_mesh('sporco11'); o.data.materials.clear(); o.data.materials.append(m[i%3]); s=rg.uniform(.07,.36); o.location=h; o.scale=(s*K,s*K*rg.uniform(.6,1.5),s*K*.22); o.rotation_euler=(0,0,rg.uniform(0,3)); o['nome']='sporco11'; D_.append((x,rg.uniform()<.62,o))
    st=Straccio10(O,alto=AL); L=mano_sb('left'); R=mano_sb('right'); Lg,lch=presa10(L,1.12); posa_presa_sb(L,Lg,lch,tuple(MC@Vector((-15.6,-.35,0))),tuple(MC.to_3x3()@Vector((1,0,0))),(0,.93,.37),(-.60,-.12,.79)); bc,bq=palla_sb(R,2.35,.9); ba=mescola_sb(bq,APERTA_SB,.5)
    def anim(f):
        i=f/1.25; x=5.5+8.4*(sm(fra(i,12,36))-sm(fra(i,36,46))+sm(fra(i,46,70))); ar=1-sm(fra(i,2.5,11)); va=sm(fra(i,70.5,78)); w=60*ar+60*va; h=MC@Vector((x-10,0,0)); p=Vector((x,AL+1.0,h.z+.5*math.sin(i*.55)*(1-ar)*(1-va)))+Vector((.80,.42,.42))*w; via=bool(w>56); st.o.hide_render=via; st.metti(Matrix.Translation(p)@RY10(9*math.sin(i*.42)-14)) if not via else None
        metti_sb(R,mescola_sb(bq,ba,sm(fra(ar,.2,.7))),bc,tuple(p+Vector((.2,3.55,.3))),(-.42,-.18,-.88),(.05,-1,-.10),(.58,.46,.67)); R.mo.hide_render=via
        for x0,uno,o in D_: o.hide_render=bool((i>=12 and x>x0+1.3 and i<=36 and uno) or (i>36 and uno) or (i>46 and x>x0+1.3) or i>70)
    return dict(n=98,anim=anim,camp=8,lastra=60,mobili=[st.o]+R.O+[o for _,_,o in D_],mar=.02,fuori_no=('straccio','mano','sporco11'))
