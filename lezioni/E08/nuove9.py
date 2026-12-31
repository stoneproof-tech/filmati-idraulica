

_e9=__import__('os').environ.get
C9=eval(_e9('CAM9','((62,37,78),(0,55.4,14),51,9,(0,54,16))'))
YA9,ZN9,ZB9=53.,21.2,21.
PT9,PL9=.20,.23
NO9=('mano','sifone.corpo','sifone.fondello','canotto','segno','guarnizione_alta','gomma_canotto','gomma_tubo','sifone.guarnizione','sifone.ghiera_canotto','sifone.ghiera_alta','sifone.ghiera_tubo','gomma_cono8','sifone.tubo','rosone','gomma_vecchia_m','gomma_nuova_m','metro','valvola','coperchio_valvola','gomma_valvola','membrana','tubo_valvola','attacco_valvola','matita','tagliatubi','carta_vetrata8','bava8','carta')
SIF9=('sifone.corpo','sifone.fondello','sifone.canotto','sifone.ghiera_canotto','sifone.guarnizione','sifone.ghiera_alta','sifone.acqua')
AZ9=lambda z,y=YA9,x=0.,g=0.: Matrix.Translation((x,y,z))@gx9(g,'Z')@gx9(-90,'X')
def cromo9(): return materiale(dict(n='cromo'))
def dentro9(o,rr_,m):
    o.data.materials.append(m); k=len(o.data.materials)-1
    for p in o.data.polygons:
        if all(math.hypot(*o.data.vertices[v].co[:2])<rr_*K for v in p.vertices): p.material_index=k
    return o
def ghiera9(m): return SV9['ghiera_32']('sifone.ghiera_tubo',m,0.)
def gomma_cono9(): return SV9['gomma_cono']('gomma_cono8',mat('gom_c9',c=(.022,.022,.024),r=.5)[0])
def tubo_v9(nome,a,b,m,md,r=1.6,ri=1.45): return dentro9(torn9(nome,[(r,a),(r,b),(r-.03,b+.03) if b>a else (r,b),(ri,b),(ri,a)],m),ri+.02,md)
def buco9(Z,gomma=None):
    Z.mostra('bocca_lavabo',False); Z.mostra('scarico_lavabo',False); bu=mat('buio9',c=(.006,.006,.006),r=1.)[0]
    for o in [q for q in Z.oggetti('muro') if q.type=='MESH']:
        ms=[x.material for x in o.material_slots]; t=torn9('t',[(0,-3),(2.37,-3),(2.37,15.5),(0,15.5)],bu); posa9(t,AZ9(0)); bpy.context.view_layer.update(); G9['scava'](o,[t]); me=o.data; me.materials.clear(); [me.materials.append(m) for m in ms]; [setattr(x,'link','DATA') for x in o.material_slots]; me.polygons.foreach_set('material_index',[0]*len(me.polygons)); [me.attributes.remove(a) for a in list(me.attributes) if 'normal' in a.name and not a.is_required]; me.polygons.foreach_set('use_smooth',[False]*len(me.polygons)); me.update()
    gr=mat('pp_g9',c=(.30,.315,.33),r=.42)[0]; B=[torn9('scarico_lavabo',[(2.02,-.12),(2.36,-.12),(2.36,5.6),(1.95,5.9),(1.95,15.),(1.72,15.),(1.72,5.05),(2.02,5.0)],gr),torn9('scarico_lavabo',[(0,14.),(1.8,14.),(1.8,14.2),(0,14.2)],bu)]; posa9(B,AZ9(0)); return B
def gomma_m9(vecchia):
    if vecchia: a=anello_g('x',True); m=a.data.materials[0]; bpy.data.objects.remove(a)
    else: m=mat('gomma_n9',c=(.022,.022,.024),r=.40)[0]
    return torn9('gomma_vecchia_m' if vecchia else 'gomma_nuova_m',[(1.61,-.30),(2.22,-.30),(2.32,-.24),(2.32,-.135),(2.0,-.125),(1.99,1.9),(1.90,2.15),(1.66,2.2),(1.61,2.05),(1.72,1.8),(1.61,1.5),(1.72,1.2),(1.61,.9),(1.72,.6)],m)
class Stanza9:
    def __init__(s,cam=None,tubo_vecchio=True):
        Z=s.Z=sifone9(bagno_e02(cam or C9)); s.cr=cromo9(); s.md=mat('tubo_d9',c=(.16,.145,.115),m=.3,r=.6)[0]; [Z.mostra(i,False) for i in ('sifone.tubo','sifone.ghiera_tubo','sifone.acqua')]; s.B=buco9(Z); s.gh=ghiera9(s.cr); s.gc=gomma_cono9()
        if tubo_vecchio: s.tu=tubo_v9('sifone.tubo',-4.4,22.6,s.cr,s.md); posa9(s.tu,Matrix.Translation((0,YA9,0))@gx9(90,'X')); s.gm=gomma_m9(True); posa9(s.gm,AZ9(0)); posa9(s.gh,AZ9(ZB9)); posa9(s.gc,AZ9(ZB9))
    def sifone(s,x=0.,y=0.,z=0.,giu=0.,su=0.,g=0.):
        for i in SIF9: s.Z.muovi(i,su=(x,y+(su if i not in ('sifone.canotto','sifone.ghiera_alta') else 0)-(giu if i=='sifone.ghiera_alta' else 0),z),giri=g/360 if i=='sifone.ghiera_alta' else 0.)
    def rosone(s,z): s.Z.muovi('sifone.rosone',su=(0,0,z))
# ---------- il metro a nastro. Il nastro sta di taglio, con i numeri verso chi guarda; la cassa sta dietro, così l'ultimo numero si vede ----------
B9=dict(G9)
for _q9 in ('tubi.py','banco.py'): exec(compile(open('/home/claude/corso/lezioni/comuni/'+_q9).read(),_q9,'exec'),B9)
def _img9(L,al,q=60):
    import cairocffi as ca
    p=f'/tmp/metro9_{int(L)}_{int(al*10)}.png'; W,H=int(L*q),int(al*q); s=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); c=ca.Context(s); c.set_source_rgb(.985,.80,.10); c.paint(); X=lambda x: W-x*q
    for k in range(int(L*10)+1):
        c.set_source_rgb(.02,.02,.02); h=.66 if k%10==0 else .48 if k%5==0 else .30; w=.030 if k%10==0 else .017; c.rectangle(X(k/10)-w*q/2,0,w*q,h*q); c.fill()
        if k%10==0: c.rectangle(X(k/10)-w*q/2,H-.26*q,w*q,.26*q); c.fill()
    c.select_font_face('DejaVu Sans Condensed',ca.FONT_SLANT_NORMAL,ca.FONT_WEIGHT_BOLD)
    for n in range(1,int(L)+1):
        d=n%10==0; c.set_font_size(1.22*q); t=str(n); e=c.text_extents(t); k=min(.86,.80*q/e[2]); x=X(n)+.10*q; y=.80*q+c.text_extents('0')[3]
        if d: c.set_source_rgb(.80,.05,.03); c.rectangle(x-.06*q,.70*q,e[2]*k+.12*q,H-1.0*q); c.fill(); c.set_source_rgb(1,1,1)
        else: c.set_source_rgb(.02,.02,.02)
        c.save(); c.translate(x-e[0]*k,y); c.scale(k,1); c.move_to(0,0); c.show_text(t); c.restore()
    s.write_to_png(p); return p
class Metro9:
    def __init__(s,L=40,al=2.5):
        s.al,s.L=al,L; im=bpy.data.images.load(_img9(L,al)); m=bpy.data.materials.new('metro9'); q=N(m); t=q('ShaderNodeTexImage'); t.image=im; t.interpolation='Cubic'; q.su('Base Color',t.outputs[0]); q.b.inputs['Roughness'].default_value=.38; q.b.inputs['Coat Weight'].default_value=.25; n=s.n=9; s.X=np.arange(0,L+.01,.5); V=[]; F=[]; U=[]
        for x in s.X: U+=[(1-x/L,j/(n-1)) for j in range(n)]; V+=[(0,0,0)]*n
        for i in range(len(s.X)-1): F+=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for j in range(n-1)]
        me=bpy.data.meshes.new('metro9'); me.from_pydata(V,[],F); u=me.uv_layers.new(name='UVMap'); [setattr(u.data[l.index],'uv',U[l.vertex_index]) for l in me.loops]; me.materials.append(m); s.na=bpy.data.objects.new('metro9',me); bpy.context.scene.collection.objects.link(s.na); [setattr(p,'use_smooth',True) for p in me.polygons]; ac=mat('gancio9',c=(.72,.73,.75),m=1.,r=.28)[0]
        s.ga=[bl9('metro',-.12,1.0,-al*.42,al*.42,-.05,.05,ac,.02),bl9('metro',.10,.17,-al*.34,al*.34,0,1.5,ac,.02)]; s.ca=B9['cassa_metro'](0,al); s.R=Matrix(((0,0,-1,0),(0,1,0,0),(1,0,0,0),(0,0,0,1))); bpy.context.view_layer.update(); s.G0=[o.matrix_world.copy() for o in s.ga]; s.C0=[o.matrix_world.copy() for o in s.ca]; s.O=[s.na]+s.ga+s.ca; [o.__setitem__('nome','metro') for o in s.O]
    def posa(s,punta,bocca,y,x=0.):
        n=s.n; v=np.arange(n)/(n-1); z=np.minimum(punta+s.X,bocca+.35); V=np.stack([np.stack([np.full(n,x)+.10*(1-(2*v-1)**2),y+(v-.5)*s.al,np.full(n,a)],-1) for a in z]).reshape(-1,3); s.na.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.na.data.update()
        for o,m in zip(s.ga,s.G0): o.matrix_world=Matrix.Translation(v3(x,y,punta))@m
        for o,m in zip(s.ca,s.C0): o.matrix_world=W0@Matrix.Translation((x+.02,y,bocca))@s.R@W9i@m
GA9=6.
@ripresa
def e08_via():
    S=Stanza9(); L=Mano9('left'); D=Mano9('right'); D.pmin=.8; zi=ZN9-.6; go=(42,.5,40); fu=(52,40,24); fg=(100,30,34); fd,fh=(34,16,34),(76,-36,54); A,B=66,6; N=(0,0,1); y=YA9; r=2.66; U=(0,1,0); an=lambda g: ang9(g,'y'); yt=59.3; gt=(58,44,6); ra=2.74; a1,a2=-98,-38
    KD=[P9(0,fd,N,ang9(50),r,.3,fh),P9(3,(0,y,zi),N,ang9(A),r,.45,go,(3,-1,2),via=.7),P9(3.8,(0,y,zi),N,ang9(A),r,1.,go),P9(7.6,(0,y,zi),N,ang9(B),r,1.,go),P9(8.4,(0,y,zi),N,ang9(B),r,.45,go,via=.3),P9(10,(0,y,zi),N,ang9(A),r,.45,go,via=.3),P9(10.8,(0,y,zi),N,ang9(A),r,1.,go),P9(14.6,(0,y,zi),N,ang9(B),r,1.,go),P9(17,(0,y,zi-2.8),N,ang9(B),r,1.,go),P9(17.6,(0,y,zi-2.8),N,ang9(B),r,.3,go,via=.8),P9(20,fd,N,ang9(30),r,.3,fh)]
    KS=[P9(20.4,fu,U,an(-50),ra,.3,fg),P9(23,(0,yt,26),U,an(a1),ra,.45,gt,(3,2,0),via=.5),P9(23.8,(0,yt,26),U,an(a1),ra,1.,gt),P9(29.4,(0,yt,26),U,an(a2),ra,1.,gt),P9(30.1,(0,yt,26),U,an(a2),ra,.45,gt,via=.4),P9(33.2,(0,yt,26),U,an(a1),ra,.45,gt,via=.4),P9(34,(0,yt,26),U,an(a1),ra,1.,gt),P9(39.8,(0,yt,26),U,an(a2),ra,1.,gt),P9(43.4,(0,yt,26),U,an(a2),ra,1.,gt),P9(44,(0,yt,26),U,an(a2),ra,.4,gt,via=.8),P9(46.4,fu,U,an(-30),ra,.3,fg)]
    KL=[P9(0,(0,46.4,26),(0,1,0),ang9(150,'y'),3.62,1.,(-30,26,62))]; gl=(-30,30,50); ft=(-46,34,40); KT=[P9(60.5,ft,N,ang9(170),1.62,.2,(-80,20,70)),P9(64,(0,y,9.6),N,ang9(150),1.62,.2,gl,(0,4,0)),P9(65,(0,y,9.6),N,ang9(150),1.62,1.,gl),P9(80,(0,y,9.6),N,ang9(150),1.62,1.,gl)]
    def anim(f):
        i=f/1.25; g=(A-B)*(sm(fra(i,3.8,7.6))+sm(fra(i,10.8,14.6))); av,gi=5.*sm(fra(i,46.5,52)),27.*sm(fra(i,52,60)); gA=(a2-a1)*(sm(fra(i,23.8,29.4))+sm(fra(i,34,39.8))) if i<40.4 else 360*GA9; giu=gA/360*PL9+(1.7-GA9*PL9)*sm(fra(i,41.2,43)); S.sifone(0,-gi,av,giu,0,gA); e=11.*sm(fra(i,65,78)); ro=20*math.sin(2*math.pi*min(1,max(0,fra(i,65,78)))); T=Matrix.Translation((0,YA9,e))@gx9(ro,'Z')@Matrix.Translation((0,-YA9,0))
        posa9(S.tu,T@Matrix.Translation((0,YA9,0))@gx9(90,'X')); posa9(S.gm,T@AZ9(0)); posa9(S.gc,T@AZ9(ZB9)); posa9(S.gh,T@AZ9(ZB9-g/360*PT9-2.8*sm(fra(i,14.6,17)),YA9,0,-g)); S.rosone(e*14/11)
        if i<60.3: mossa9(L,i,KL,piu=(0,-gi,av))
        else: mossa9(L,i,[dict(q,q=quat9(N,ang9(150+ro))) if q['i']>=65 else q for q in KT],piu=(0,0,e))
        if i<=20.2: D.pz=-1.4; mossa9(D,i,KD)
        else: D.pz=-.9; mossa9(D,i,KS,piu=(0,-giu,0))
        [setattr(o,'hide_render',bool(i>46.3 or i<.1 or 19.9<i<20.6)) for o in D.O]; [setattr(o,'hide_render',bool(59.9<i<60.6)) for o in L.O]
    return dict(n=101,anim=anim,camp=8,lastra=48,mobili=S.Z.oggetti(*SIF9,'sifone.rosone')+[S.gh,S.gc,S.tu,S.gm]+L.O+D.O,mar=.03,fuori_no=NO9)
# ---------- il pezzo nuovo: tubo bianco da 32 con l'attacco in piedi per la valvola. Disegnato lungo x: zero = punta dalla parte del sifone ----------
LU9,TA9,XA9,HA9=36.,27.3,13.5,10.5
def bianco9(): return mat('pp_b9',c=(.80,.80,.785),r=.32,coat=.2)[0]
X9=lambda x=0.: Matrix.Translation((x,0,0))@gx9(-90,'Z')
class TuboV9:
    def __init__(s,intero=False):
        b=s.b=bianco9(); d=s.d=mat('pp_bd9',c=(.52,.52,.51),r=.5)[0]; s.tu=tubo_v9('tubo_valvola',0,TA9,b,d,1.6,1.42); s.sc=tubo_v9('tubo_valvola',TA9,LU9,b,d,1.6,1.42) if intero else None; s.ma=torn9('tubo_valvola',[(1.58,-3.5),(1.90,-3.5),(2.15,-3.2),(2.15,3.2),(1.90,3.5),(1.58,3.5)],b)
        s.at=dentro9(torn9('attacco_valvola',[(1.2,1.2),(2.62,1.2),(2.50,2.0),(2.16,2.5),(2.0,3.0),(2.0,HA9-.12),(1.92,HA9),(1.80,HA9),(1.78,HA9-.1),(1.78,1.4)],b),1.83,d); s.O=[s.tu,s.ma,s.at]+([s.sc] if s.sc else [])
    def posa(s,M,scarto=None): posa9([s.tu],M@X9()); posa9(s.ma,M@X9(XA9)); posa9(s.at,M@Matrix.Translation((XA9,0,0))); s.sc and posa9(s.sc,(scarto or M)@X9())
YS9=.3; PEN9=math.degrees(math.atan(YS9/22.5)); MT9=Matrix.Translation((0,YA9+YS9,22.5))@gx9(-PEN9,'X')@gx9(90,'Y')
ys9=lambda z: YA9+YS9*z/22.5
class ValvS9:
    def __init__(s): s.V=ValvolaV(0,0,0); s.O=s.V.tutti
    def posa(s,M): [setattr(o,'matrix_world',W0@M@W9i@s.V.M0[o.name]) for o in s.O]
YM9=52.45
@ripresa
def e08_misura():
    S=Stanza9(tubo_vecchio=False); [S.Z.mostra(i,False) for i in (*SIF9,'sifone.rosone')]; [setattr(o,'hide_render',True) for o in (S.gh,S.gc)]; M=Metro9(); L=Mano9('left'); L.forma=lastra9(0,6.3,1.8); L.fid='cassa'; L.u0=2.2; L.pa=140; L.vuoto=2.5
    def anim(f):
        i=f/1.25; p=-5+68*(1-sm(fra(i,.5,16)))+.35*math.sin(math.pi*min(1,max(0,fra(i,16,19)))); b=p+39-8*sm(fra(i,20,34)); M.posa(p,b,YM9); c=Vector((-6.4,YM9,b+3.7)); L.piega_braccio=tuple(d9(Vector((-26,-20,26)).normalized())); L.presa(v3(*c),d9((0,0,1)),d9((-1,0,0)),1.8); allunga9(L)
    return dict(n=46,anim=anim,camp=10,lastra=56,mobili=M.O+L.O,mar=.03,ricalco=False,fuori_no=NO9)
@ripresa
def e08_mette():
    ca=carta_stropicciata(.17,9,44); ca['nome']='carta'; F2=Mano9('right'); F2.preme=dict(zb=.5,indice=(34,0,14,8),medio=(36,-2,15,8)); S=Stanza9(tubo_vecchio=False); T=TuboV9(); T.posa(MT9); gn=gomma_m9(False); posa9(gn,AZ9(0)); V=ValvS9(); L=Mano9('left'); D=Mano9('right'); N=(0,0,1); U=(0,1,0); D.pmin=.8; L.pz=-2.3
    go,gl=(42,.5,40),(-30,26,62); fd,fh=(34,16,34),(76,-36,54); A,B=6,66; zi=ZN9-.6; ya=YA9+YS9; fu=(52,40,24); fg=(100,30,34); att=(0,59.6,9.0); ga=(-44,42,44); pr=(0,46.4+YS9,26); an=lambda g: ang9(g,'y'); r=2.66; ra=2.74

    KL=[P9(0,att,U,an(205),2.02,1.,ga),P9(.8,att,U,an(205),2.02,.3,ga,via=.8),P9(3,(-34,34,40),U,an(180),2.02,.4,(-70,10,70))]; KS=[P9(0,pr,U,an(150),3.62,1.,gl)]
    KA=[P9(21.8,pr,U,an(150),3.62,1.,gl),P9(22.4,pr,U,an(160),3.62,.3,gl,via=1.5),P9(24.4,att,U,an(205),2.02,.3,ga,(-6,1,0),via=1.),P9(25,att,U,an(205),2.02,1.,ga),P9(35,att,U,an(205),2.02,1.,ga),P9(35.6,att,U,an(205),2.02,.3,ga,via=1.),P9(38.6,(-46,42,22),U,an(190),2.02,.3,(-90,30,50))]
    KF=[P9(62.1,(-34,38,44),U,an(165),3.62,.3,(-70,10,80)),P9(64,pr,U,an(155),3.62,.3,gl,via=1.5),P9(65,pr,U,an(150),3.62,1.,gl),P9(76.6,pr,U,an(150),3.62,1.,gl),P9(77.4,pr,U,an(152),3.62,.3,gl,via=1.4),P9(80.6,(-36,36,44),U,an(165),3.62,.3,(-70,10,80))]

    yt=59.3; gt=(58,44,6); a1,a2=-38,-98
    KD=[P9(9,fu,U,an(-50),ra,.3,fg),P9(12,(0,yt-1.7,26),U,an(a1),ra,.45,gt,(0,1,0),via=.5),P9(12.6,(0,yt-1.7,26),U,an(a1),ra,1.,gt),P9(14.4,(0,yt-.08,26),U,an(a1),ra,1.,gt),P9(17.2,(0,yt-.04,26),U,an(a2),ra,1.,gt),P9(17.8,(0,yt-.04,26),U,an(a2),ra,.45,gt,via=.4),P9(18.8,(0,yt-.04,26),U,an(a1),ra,.45,gt,via=.4),P9(19.3,(0,yt-.04,26),U,an(a1),ra,1.,gt),P9(21.8,(0,yt,26),U,an(a2),ra,1.,gt),P9(22.3,(0,yt,26),U,an(a2),ra,.4,gt,via=.8),
        P9(24.4,(0,ya,zi-2.8),N,ang9(A),r,.4,go,(9,-5,3),via=.8),P9(25,(0,ya,zi-2.8),N,ang9(A),r,1.,go),P9(26.8,(0,ya,zi-.08),N,ang9(A),r,1.,go),P9(29.8,(0,ya,zi-.04),N,ang9(B),r,1.,go),P9(30.4,(0,ya,zi-.04),N,ang9(B),r,.45,go,via=.3),P9(31.5,(0,ya,zi-.04),N,ang9(A),r,.45,go,via=.3),P9(32,(0,ya,zi-.04),N,ang9(A),r,1.,go),P9(35,(0,ya,zi),N,ang9(B),r,1.,go),P9(35.6,(0,ya,zi),N,ang9(B),r,.45,go,via=.7),P9(38.6,fd,N,ang9(50),r,.4,fh)]
    KQ=[P9(62.6,fd,N,ang9(20),r,.3,fh),P9(65.2,(0,ya,zi),N,ang9(A-4),r,.45,go,(3,-1,2),via=.7),P9(66,(0,ya,zi),N,ang9(A-4),r,1.,go),P9(74,(0,ya,zi+.04),N,ang9(B),r,1.,go),P9(76.4,(0,ya,zi+.04),N,ang9(B),r,1.,go),P9(77.1,(0,ya,zi+.04),N,ang9(B),r,.45,go,via=.7),P9(79.8,fd,N,ang9(40),r,.3,fh)]

    KC=[(80,(44,40,40),(.8,-.3,.5)),(84,(2.35,60.2,27.65),(.82,.10,.56)),(87.5,(.9,60.2,28.75),(.35,.10,.93)),(90,(3.6,56.4,24.6),(.9,0,.35)),(92,(2.62,ya+.5,21.1),(.95,.15,.27)),(95.5,(1.7,ya-2.05,21.1),(.62,-.75,.2)),(98,(4.6,51.0,9.0),(.8,-.4,.45)),(100,(1.36,52.12,2.5),(.66,-.48,.58)),(103.5,(.35,51.42,2.5),(.22,-.82,.53)),(108,(46,34,38),(.8,-.4,.45))]
    bo=(MT9@Matrix.Translation((XA9,HA9,0))).translation+Vector((0,.6,0)); gv=(52,46,22); KV=[P9(42,bo,U,an(-45),4.05,1.,gv),P9(60,bo,U,an(-45),4.05,1.,gv),P9(60.5,bo,U,an(-45),4.05,.45,gv,via=.9),P9(62,bo+Vector((46,-12,8)),U,an(-30),4.05,.45,(100,40,30))]
    def anim(f):
        i=f/1.25; ar=1-sm(fra(i,8.8,11.8)); gi=27*(1-sm(fra(i,2.6,9.2))); gA=(a1-a2)*(sm(fra(i,14.4,17.2))+sm(fra(i,19.3,21.8))); giu=1.7-1.62*sm(fra(i,12.6,14.4))-gA/360*PL9; S.sifone(0,-gi,5*ar,max(0.,giu),YS9,-gA)
        g=(B-A)*(sm(fra(i,26.8,29.8))+sm(fra(i,32,35)))+(B-A+4)*sm(fra(i,66,74)); zg=2.8-(2.8-.078)*sm(fra(i,25,26.8))-g/360*PT9; z=ZB9-zg; posa9(S.gh,AZ9(z,ys9(z),0,g)); zr=min(ZB9,max(19.8,z)); posa9(S.gc,AZ9(zr,ys9(zr)))
        if i<=3: mossa9(L,i,KL)
        elif i<=21.8: mossa9(L,i,KS,piu=(0,-gi,5*ar))
        elif i<=42: mossa9(L,i,KA)
        else: mossa9(L,i,KF)
        [setattr(o,'hide_render',bool(2.95<i<3.05 or 38.5<i<62.2 or i>80.5)) for o in L.O]
        a,b=next(((x,y_) for x,y_ in zip(KC,KC[1:]) if x[0]<=i<=y_[0]),(KC[0],KC[0]) if i<80 else (KC[-1],KC[-1])); k=sm((i-a[0])/max(1e-6,b[0]-a[0])); p=Vector(a[1]).lerp(Vector(b[1]),k); n=Vector(a[2]).lerp(Vector(b[2]),k).normalized(); ca.matrix_world=W0@assi9(p+n*.42,n)@Matrix.Diagonal((1.25,.42,1.,1))@W9i; F2.piega_braccio=tuple(d9((Vector((60,30,56))-p).normalized())); w=sm(fra(i,95.8,99.4)); F2.presa(v3(*(p+n*.62)),d9(Vector((.10,.62,.78)).lerp(Vector((-.80,.20,.50)),w)),d9((n+Vector((.28,-.42,.22)).lerp(Vector((-.18,-.42,.50)),w)).normalized())); allunga9(F2); [setattr(o,'hide_render',bool(i<80.1 or i>107.8)) for o in F2.O+[ca]]

        q=Vector((44*(1-sm(fra(i,41.5,49.5)))+5.2*(1-sm(fra(i,48.5,51.6))),3.75*sm(fra(i,43,50.2))*(1-sm(fra(i,52.6,60))),2.*(1-sm(fra(i,47,51.6))))); V.posa(Matrix.Translation(q)@MT9@Matrix.Translation((XA9,HA9,0))@gx9(-90,'Y')); [setattr(o,'hide_render',bool(i<41.9)) for o in V.O]
        if i<=23.4: D.pz=-.9; mossa9(D,i,KD)
        elif i<=41.5: D.pz=-1.4; mossa9(D,i,KD)
        elif i<=62: D.pz=None; mossa9(D,i,KV,piu=q)
        else: D.pz=-1.4; mossa9(D,i,KQ)
        [setattr(o,'hide_render',bool(i<9.1 or 38.5<i<41.9 or 61.9<i<62.7 or i>79.7)) for o in D.O]
    return dict(n=138,anim=anim,camp=8,lastra=48,mobili=S.Z.oggetti(*SIF9)+[S.gh,S.gc,ca]+V.O+L.O+D.O+F2.O,mar=.03,fuori_no=NO9)
# ---------- sul banco: si segna, si taglia, si pulisce il bordo, si infilano i pezzi ----------
YT9,XL9=14.,-19.
MB9=Matrix.Translation((XL9,YT9,0)); XC9=XL9+TA9
def scrive9(H,p,d,giu=(0,-1,0),dist=5.4,r=.5,lungo=34.):
    S=H.S; ix=lambda n: S.nomi.index(n)
    if not hasattr(H,'_scr'):
        R={}
        for f,g in (('index-finger',(46,40,14)),('middle-finger',(56,56,26)),('ring-finger',(66,74,40)),('pinky-finger',(70,78,42))):
            for x,a in zip(('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal'),g): R[f+x]=rot9('x',-a)
        M=S.posa(R); t=M[ix('index-finger-tip')]; c=t[:3,3]*100-t[:3,1]*(.62+r)+t[:3,2]*.5; w=M[ix('index-finger-phalanx-proximal')][:3,3]*100-H.A*(1.25+r)-H.P*.9; a=(w-c)/np.linalg.norm(w-c); rg=np.random.default_rng(4); ni=t[:3,3]*100-c; ni=ni-a*(ni@a); ni/=np.linalg.norm(ni)
        def costo(g):
            Q=S.posa({**R,'thumb-metacarpal':rot9('y',g[0])@rot9('x',-g[1])@rot9('z',g[4]),'thumb-phalanx-proximal':rot9('x',-g[2]),'thumb-phalanx-distal':rot9('x',-g[3])}); e=0.
            for n_,s0,q,pe in (('thumb-tip',.2,.80,3.),('thumb-phalanx-distal',2.8,1.0,1.)): b=Q[ix(n_)][:3,3]*100-c; s_=b@a; l=b-a*s_; di=np.linalg.norm(l); e+=pe*((di-r-q)**2*(1 if di>r+q else 6)+.10*(s_-s0)**2)+pe*.6*(1+(l/di)@ni)
            return e+.0003*sum(x*x for x in g)
        g=np.array([-20.,20.,25.,20.,0.]); c0=costo(g); s_=20.
        for it in range(1500):
            q=np.clip(g+rg.normal(0,s_,5),(-50,-30,-10,-10,-45),(50,65,65,70,45)); c1=costo(q)
            if c1<c0: g,c0=q,c1
            if it%250==249: s_*=.6
        R.update({'thumb-metacarpal':rot9('y',g[0])@rot9('x',-g[1])@rot9('z',g[4]),'thumb-phalanx-proximal':rot9('x',-g[2]),'thumb-phalanx-distal':rot9('x',-g[3])}); H._scr=(R,c,a)
    R,c,a=H._scr; d=Vector(d).normalized(); g_=Vector(giu); g_=(g_-d*g_.dot(d)).normalized(); A_=Vector(H.A); A_=(A_-Vector(a)*A_.dot(Vector(a))).normalized(); m0=np.array(Matrix((Vector(a),A_,Vector(a).cross(A_)))).T; w=np.array(Matrix((d9(d),d9(g_),d9(d).cross(d9(g_))))).T; Q=w@m0.T; T=np.eye(4); T[:3,:3]=Q*K; T[:3,3]=np.array(v3(*(Vector(p)+d*dist)))-Q@c*K; H.scrivi(R,T); allunga9(H,lungo)
def asse9(p,d,giro=0.):
    y=Vector(d).normalized(); x=Vector((0,0,1)).cross(y); x=x.normalized() if x.length>.05 else Vector((1,0,0)); z=x.cross(y); return Matrix.Translation(Vector(p))@Matrix((x,y,z)).transposed().to_4x4()@Matrix.Rotation(giro,4,'Y')
class Arco9:
    def __init__(s,x,r,a0,a1,largo,m,nome='segno',n=90):
        s.a0,s.a1,s.n,s.x,s.r,s.l=a0,a1,n,x,r,largo; s.o=oggetto(nome,[(0,0,0)]*((n+1)*4),[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(n) for j in range(4)],m,False); s.o['nome']=nome; s.metti(0)
    def metti(s,k,y=YT9):
        A=np.radians(s.a0+(s.a1-s.a0)*np.minimum(np.arange(s.n+1)/s.n,max(0.,k))); V=[]
        for dx,dr in ((-1,0),(-1,1),(1,1),(1,0)): V.append(np.stack([np.full(s.n+1,s.x+dx*s.l/2),y+(s.r+dr*.02-.006)*np.sin(A),(s.r+dr*.02-.006)*np.cos(A)],-1))
        V=np.stack(V,1).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=k<=0
class Taglia9:
    s_=1.25
    def __init__(s): s.A,s.c=attrezzo('tagliatubi'); O=s.O=s.A.oggetti('a.tagliatubi'); s.mo=[o for o in O if o.name.split('.')[-1] in ('001','002','003','005','006')]; s.po=[o for o in O if o.name.split('.')[-1] in ('005','006')]; s.B={o.name:o.matrix_basis.copy() for o in s.mo}
    def posa(s,x,g,apre=0.,su=(0,0,0),vite=0.,y=YT9):
        for o in s.mo: o.matrix_basis=Matrix.Translation((.805+apre/s.s_,0,0))@(gx9(vite,'X') if o in s.po else Matrix.Identity(4))@s.B[o.name]
        r=ang9(g,'x'); Y=Vector((1,0,0)); Z=r.cross(Y); s.c.matrix_basis=W0@Matrix.Translation(Vector((x,y,0))+Vector(su))@Matrix((r,Y,Z)).transposed().to_4x4()@Matrix.Scale(s.s_,4)@Matrix.Translation((-.435,0,0))
    def pomello(s,x,g,apre=0.,su=(0,0,0),y=YT9): return Vector((x,y,0))+Vector(su)+ang9(g,'x')*(8.45+apre)
class Riccioli9:
    def __init__(s,m,x=XC9,n=34,seme=5):
        rg=np.random.default_rng(seme); s.L=[]
        for i in range(n):
            a=2*math.pi*(i+rg.uniform(-.3,.3))/n; lu=rg.uniform(.35,.62); gi=rg.uniform(1.6,4.2)*(1 if rg.uniform()<.8 else -1); t=np.linspace(0,1,9); rr_=lu/abs(gi); P=np.stack([rr_*np.sin(np.abs(gi)*t)*.8+.02,rr_*(1-np.cos(gi*t))*np.sign(gi)*.9,rg.uniform(-.12,.12)*t],-1); o=tubo([Vector((p[0],p[2],p[1]))*K for p in P],[.055*K*(1-.55*q) for q in t],5,m,'bava8'); o['nome']='bava8'; s.L.append((o,a,rg.uniform(0,1),rg.uniform(-3.2,2.6),rg.uniform(-3.4,4.4),rg.uniform(0,6.28)))
        s.x=x; s.O=[q[0] for q in s.L]
    def metti(s,i,da,a_,vis=True,y=YT9):
        for o,a,k,dx,dz,g in s.L:
            t=(i-(da+(a_-da)*k))*1.25/24.; b=Matrix.Translation((s.x,y,0))@Matrix.Rotation(a,4,'X')@Matrix.Translation((0,1.55,0)); h=b.translation.y
            if t<=0: posa9(o,b)
            else: tc=math.sqrt(2*(h-.08)/981.); q=min(t,tc); posa9(o,Matrix.Translation((s.x+.2+dx*q/tc,h-490.5*q*q,b.translation.z+dz*q/tc))@Matrix.Rotation(g+6*q/tc,4,Vector((.4,.8,.3)).normalized())@Matrix.Rotation(a*(1-q/tc),4,'X'))
            o.hide_render=not vis
def carta9(m,md):
    n=40; V=[]; A=np.radians(np.linspace(-118,118,n)); F=[]
    for r in (1.66,1.76):
        for x in (-1.7,1.15): V+=[(x,(r+.05*abs(math.sin(2.3*a))+(.12*max(0,abs(a)-1.75)**1.5))*math.cos(a),(r+.05*abs(math.sin(2.3*a)))*math.sin(a)) for a in A]
    for i in range(n-1): F+=[(i,i+1,n+i+1,n+i),(2*n+i,3*n+i,3*n+i+1,2*n+i+1),(i,2*n+i,2*n+i+1,i+1),(n+i,n+i+1,3*n+i+1,3*n+i)]
    F+=[(0,n,3*n,2*n),(n-1,3*n-1,4*n-1,2*n-1)]; o=oggetto('carta_vetrata8',[tuple(v3(*p)) for p in V],F,m); o.data.materials.append(md); [setattr(p,'material_index',1) for k,p in enumerate(o.data.polygons) if k<4*(n-1) and k%4==0]; o['nome']='carta_vetrata8'; return o
def rosone9(): return torn9('rosone',[(1.63,1.0),(2.10,1.0),(2.35,.94),(3.55,.42),(3.84,.24),(3.95,.06),(3.95,0),(3.87,0),(3.80,.13),(3.50,.31),(2.30,.83),(2.06,.90),(1.63,.90)],cromo9())
def cavalletto9(x,m):
    a=1.60*math.sqrt(2); P=[(3.2,0),(3.2,YT9-.9),(2.2,YT9-.9+0.),(0,YT9-a-.0),(-2.0,YT9-.3),(-2.9,YT9-.3),(-2.9,YT9+2.4),(-4.0,YT9+2.4),(-6.2,YT9+3.2-a),(-8.2,YT9+2.4),(-9.2,YT9+2.4),(-9.2,0)]; n=len(P); V=[tuple(v3(q,y,z)) for q in (x-1.1,x+1.1) for z,y in P]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]; o=oggetto('tacca',V,F,m,False); o['nome']='tacca'; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); b=o.modifiers.new('b','BEVEL'); b.width=.08*K; b.segments=2; return o
C9T=eval(_e9('CAM9T','((42,37,75),(.8,10.6,0),54,10,(3,13,2))'))
@ripresa
def e08_taglia():
    banco2(C9T); T=TuboV9(True); T.posa(MB9); le=legno('legno9','#b98a55'); [cavalletto9(x,le) for x in (-11.5,.3)]; V=ValvS9(); V.posa(Matrix.Translation((19.5,3.6,-15.5))); cr=cromo9(); ve=tubo_v9('sifone.tubo',0,27.,cr,mat('tubo_d9',c=(.16,.145,.115),m=.3,r=.6)[0]); gh=ghiera9(cr); gc=gomma_cono9(); ro=rosone9(); gm=gomma_m9(False); posa9(gm,Matrix.Translation((-12.4,.31,9.8))); [bl9('tacca',x,x+1.6,0,1.7,.2,4.2,le,.1) for x in (22.0,24.75)]
    SG=Arco9(XC9,1.6,128,-34,.10,mat('grafite9',c=(.03,.031,.036),r=.55)[0]); SO=Arco9(XC9,1.6,0,359,.07,mat('solco9',c=(.10,.10,.10),r=.7)[0],'tubo_valvola'); G=Taglia9(); A_,c=attrezzo('matita'); H1=Mano9('right'); H2=Mano9('left'); B=Riccioli9(mat('bava9',c=(.86,.86,.84),r=.5)[0]); CV=carta9(mat('cartav9',c=(.33,.20,.10),r=.8)[0],mat('grana9',c=(.15,.09,.055),r=1.)[0])
    X=Vector((1,0,0)); U=Vector((0,1,0)); at=(XL9+XA9,YT9+6.6,0); e1=(-20,40,-46); e2=(30,42,-44); f1=(-16,46,-30); f2=(30,48,-30); l1=(-30,80,-80); l2=(50,80,-80)
    KA=[P9(22.05,f1,U,ang9(170,'y'),2.02,.3,l1),P9(24.6,at,U,ang9(168,'y'),2.02,.3,e1,via=1.),P9(25.3,at,U,ang9(168,'y'),2.02,1.,e1),P9(63,at,U,ang9(168,'y'),2.02,1.,e1),P9(63.6,at,U,ang9(168,'y'),2.02,.3,e1,via=1.),P9(65.8,f1,U,ang9(170,'y'),2.02,.3,l1)]

    R1=Matrix.Translation((-25.6,2.63,-.5))@gx9(-32,'Y'); R2=Matrix.Translation((-20.6,2.12,6.5))@gx9(-32,'Y'); F1=MB9@Matrix.Translation((3.75,0,0)); F2=MB9@Matrix.Translation((2.3,0,0)); F3=MB9@Matrix.Translation((23.4,0,0))@gx9(180,'Y'); R3=Matrix.Translation((24.7,3.96,2.2))@gx9(180,'Y')
    def fra_(M,N,k): p,q,_=M.decompose(); P,Q,_=N.decompose(); return Matrix.Translation(p.lerp(P,k))@q.slerp(Q,k).to_matrix().to_4x4()
    def porta(i,R,F,t0,t1,t2,fuori):
        k=sm(fra(i,t0,t1)); M=fra_(R,Matrix.Translation(fuori)@F,k); return Matrix.Translation(Vector(fuori)*(-sm(fra(i,t1,t2))))@M if k>=1 else M
    asx=lambda M: (M.to_3x3()@X).normalized()
    def anim(f):
        i=f/1.25
        e=sm(fra(i,.5,7)); v=sm(fra(i,22,25)); posa9(ve,Matrix.Translation((XL9-6*(1-e)-10*v,YT9+3.2+30*(1-e)+34*v,-6.2-40*(1-e)-40*v))@X9()); ve.hide_render=bool(i<.6 or i>24.9)
        k=min(1,max(0,fra(i,11,18))); SG.metti(k)

        gi=360*sm(fra(i,26.4,34.6))+360*sm(fra(i,37.4,45.6)); ap=1.6*(1-sm(fra(i,25,26)))+1.4*sm(fra(i,46,47.4)); vi=-90*sm(fra(i,34.8,37.2))+120*sm(fra(i,46,47.4)); q=1-sm(fra(i,22,24.9))+sm(fra(i,47.4,51.4)); su=Vector((18*q,30*q,-22*q)); g0=64+gi; G.posa(XC9,g0,ap,su,vi); [setattr(o,'hide_render',bool(i<22.05 or i>51.6)) for o in G.O]; SO.metti(min(1,max(0,fra(i,26.4,34.6)))); SO.o.hide_render=bool(i<26.6 or i>47.2)
        t=max(0.,(i-47.6)*1.25/24.); tc=math.sqrt(2*(YT9-1.62)/981.); h=min(t,tc); s_=sm(fra(i,47.6,52)); T.posa(MB9,Matrix.Translation((2.2*s_,-490.5*h*h,3.5*s_))@Matrix.Translation((XC9+4.3,YT9,0))@gx9(-9*math.sin(math.pi*min(1.,h/tc)),'Z')@gx9(24*s_,'Y')@Matrix.Translation((-(TA9+4.3),0,0))); SG.o.hide_render=bool(k<=0 or i>47.2)
        B.metti(i,54.5,62,vis=i>47.2)

        w=38*math.sin(2*math.pi*min(1,max(0,fra(i,54.8,62.4)))); qc=1-sm(fra(i,52,54.6))+sm(fra(i,62.6,66)); pc=Vector((16*qc,30*qc,-24*qc)); posa9(CV,Matrix.Translation(Vector((XC9,YT9,0))+pc)@gx9(-(92+w),'X')); CV.hide_render=bool(i<52.05 or i>65.9)
        M1=porta(i,R1,F1,67.2,69,70.4,(-7.6,0,0)); M2=porta(i,R2,F2,72.2,74,75.4,(-6.2,0,0)); M3=porta(i,R3,F3,80,83.4,86.2,(9.5,0,0)); posa9(gh,M1@X9()); posa9(gc,M2@X9()); posa9(ro,M3@X9())

        if i<=22:
            a=math.radians(128-162*k); n=Vector((0,math.sin(a),math.cos(a))); q=1-sm(fra(i,8.4,11))+sm(fra(i,18,21.6)); p=Vector((XC9,YT9,0))+n*1.61+Vector((-10*q,32*q,-22*q)); d=(n*(.45+.5*k)+Vector((-.42,.72,-.18*(1-k)))).normalized(); c.matrix_basis=W0@asse9(tuple(p),d,1.45); H1.piega_braccio=tuple(d9((Vector((-16,44,-46))-p).normalized())); scrive9(H1,p,d,(-.55,-.25,.6))
        elif i<=66: H1.vuoto=0.; H1.u0=None; H1.pz=-2.3; mossa9(H1,i,KA)
        else:
            H1.vuoto=1.6; H1.pz=-2.9; H1.u0=-.4; o1,o2=M1.translation,M2.translation; a1,a2=asx(M1),asx(M2); vv=Vector((0,.80,-.60)); g=e1
            mossa9(H1,i,[P9(66.05,f1,X,vv,2.63,.3,l1),P9(66.8,o1-a1*3.,a1,vv,2.63,.35,g,via=1.),P9(67.2,o1-a1*3.,a1,vv,2.63,1.,g),P9(70.4,o1-a1*3.,a1,vv,2.63,1.,g),P9(70.8,o1-a1*3.,a1,vv,2.63,.35,g,via=1.2),P9(71.8,o2-a2*3.,a2,vv,2.14,.35,g,(-2,3,0),via=1.),P9(72.2,o2-a2*3.,a2,vv,2.14,1.,g),P9(75.4,o2-a2*3.,a2,vv,2.14,1.,g),P9(75.8,o2-a2*3.,a2,vv,2.14,.35,g,via=1.2),P9(77.6,f1,X,vv,2.14,.35,l1)])

        if i<=52: H2.pz=-1.; H2.vuoto=0.; H2.u0=None; po=G.pomello(XC9,g0,ap,su); H2.piega_braccio=tuple(d9((Vector(e2)+su*.6-po).normalized())); H2.presa(v3(*po),d9(-X),d9(Vector((0,.86,-.48))),1.90); allunga9(H2)
        elif i<=66: H2.pz=None; po=Vector((XC9+2.4,YT9,0))+pc; H2.piega_braccio=tuple(d9((Vector(e2)+pc-po).normalized())); H2.presa(v3(*po),d9(-X),d9(ang9(112+w,'x')),1.80); allunga9(H2)
        else:
            H2.vuoto=1.6; H2.pz=-2.9; H2.u0=-.4; o3=M3.translation; a3=asx(M3); vv=Vector((0,.80,-.60)); c3=o3+a3*(.5-2.9)
            mossa9(H2,i,[P9(77.4,f2,-X,vv,3.98,.4,l2),P9(79.4,c3,a3,vv,3.98,.4,e2,via=1.4),P9(80,c3,a3,vv,3.98,1.,e2),P9(86.2,c3,a3,vv,3.98,1.,e2),P9(86.7,c3,a3,vv,3.98,.4,e2,via=1.6),P9(88,f2,-X,vv,3.98,.4,l2)])
        [setattr(o,'hide_render',bool(i<8.45 or 21.55<i<22.1 or 65.7<i<66.1 or i>77.5)) for o in H1.O]; [setattr(o,'hide_render',bool(i<22.1 or 51.5<i<52.05 or 65.9<i<77.5 or i>87.9)) for o in H2.O]; [setattr(o,'hide_render',bool(i<8.45 or i>21.55)) for o in A_.oggetti('a.matita')]
    return dict(n=111,anim=anim,camp=8,lastra=56,mobili=[ve,gh,gc,ro,CV,SG.o,SO.o]+T.O+G.O+B.O+A_.oggetti('a.matita')+H1.O+H2.O,mar=.03,ricalco=False,fuori_no=NO9)
