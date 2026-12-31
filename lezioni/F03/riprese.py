
exec(compile(open('/home/claude/corso/lezioni/F07/riprese.py').read(),'/home/claude/corso/lezioni/F07/riprese.py','exec'),globals())
C3_MURO=((26,122,66),(0,106,0),50,8,(0,107,1)); C3_FIN=((16,121,44),(0,103.5,-5),54,7,(0,104,-6)); C3_SEZ=((14,98,112),(0,86,-8),50,10,(0,88,-9)); LG,LO=88.,93.6
APRI=('placca','telaietto','telaietto.vite_dx','telaietto.vite_sx','sportellino')
def bagno_f03(cam=None,via=(),taglio=False,acqua_=True,amb=.85):
    Z=importa('F07'); luce_bagno(amb=amb); a=v3(0,46,0)-v3(0,0,0); [setattr(o,'location',o.location+a) for o in bpy.data.objects if o.type=='LIGHT']; [Z.mostra(i) for i in ('vaso','sedile','tappetino')]; [setattr(o,'hide_render',True) for o in Z.O['vaso'] if o.material_slots and o.material_slots[0].material.name.startswith('cromo')]; Z.libera('telaietto.vite_dx','telaietto.vite_sx','cass.guarnizione'); [Z.mostra(i,False) for i in via]
    if taglio:
        [Z.mostra(i,False) for i in APRI+('muro_i0','muro_i1','muro_i2','muro_i3','sedile','vaso','tappetino','cass.leve')]; m,_=mat('plast_c',c=(.60,.62,.64),r=.45); [setattr(s,'material',m) for o in Z.oggetti('cassetta') for s in o.material_slots]; taglia_a_meta(Z.oggetti('cassetta'),v3(0,0,-4.4),(0,-1,0),(.36,.50,.66)); r,_=mat('intonaco3',c=(.44,.40,.35),r=.95); nm(scatola('retro',v3(0,130,-20),(40,.6,32),r),'muro'); Z.mostra('fondo_i',False)
        [setattr(o,'hide_render',True) for o in Z.oggetti('telaio')]
    if not acqua_ or taglio: Z.mostra('cass.acqua',False)
    rin7()
    if cam: cam_cm(*cam)
    return Z
class Cassa3:
    def __init__(s):
        s.P=Piano((0,0,-4.4),(1,0,0),(0,1,0),(0,0,-1)); s.F=Faccia(s.P,-22,22,58,120,.06); s.z=s.F.zona([np.array([(-20.6,60.9),(20.6,60.9),(20.6,116),(-20.6,116)])]); s.F.o['nome']='acqua_cassetta'; V=[s.P(a,80,b) for a,b in ((-20.6,0),(20.6,0),(20.6,9.8),(-20.6,9.8))]; s.o=oggetto('pelo_c',[tuple(v) for v in V],[(0,1,2,3)],acqua_tagliata_l('acqua_cassa',.8),False); s.o['nome']='acqua_cassetta'
    def livello(s,y,onda=None): s.F.mostra(s.F.livello(s.z,y,onda)); s.o.location=(0,0,(y-80)*K); s.o.hide_render=y<61.2
def gal3(Z,l): Z.muovi('cass.galleggiante',su=(0,min(0,max(l,80.)-LG),0))
@ripresa
def f03_filo():
    Z=bagno_f03(((12,112,96),(0,29,26),48,8,(0,28,24))); T=bvh_di([o for o in Z.O['vaso'] if not o.hide_render]); L=[]
    for x,s,l in ((-2.4,1,.42),(1.2,3,.55),(4.6,5,.34)):
        P=[]
        for y in np.linspace(37.4,26.6,16): h=T.ray_cast(v3(x+.7*math.sin(y*.42+s)-x*.35*(37.4-y)/11,y,27),Vector((0,1,0)),10)[0]; h and P.append((h.x/K,y,-h.y/K))
        L.append(Rivolo(P,T,l,.15,seme=s,verso=(0,30,30)))
    Z.muovi('sedile',asse=(1,0,0),perno=(0,41.0,9.5),ang=math.radians(-97)); N_=60
    def anim(f):
        for g in L: g.posa(f/N_*2*math.pi/.05)
    return dict(n=N_,anim=anim,camp=10,lastra=44,mobili=[g.o for g in L],mar=.02)
@ripresa
def f03_muro():
    Z=bagno_f03(((70,112,170),(0,74,0),40,10,(0,80,2))); return dict(n=1,anim=lambda f:None,camp=10,lastra=44,mobili=[])
@ripresa
def f03_placca():
    Z=bagno_f03(C3_MURO)
    def anim(f): a=sm(fra(f,3,12)); s=sm(fra(f,12,38)); Z.muovi('placca',su=(66*s,1.0*a-4*s,1.2*a+16*s))
    return dict(n=44,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('placca'),mar=.03)
@ripresa
def f03_telaietto():
    Z=bagno_f03(C3_MURO,('placca',))
    def anim(f):
        for i,(n_,x,t0) in enumerate((('telaietto.vite_sx',-11.4,3),('telaietto.vite_dx',11.4,24))): t=min(1,max(0,fra(f,t0,t0+18))); s=sm(fra(f,t0+16,t0+28)); Z.metti(n_,Matrix.Translation(((-1 if i==0 else 1)*6*s,-4*s-58*s*s,1.2*t+12*s))@Matrix.Translation((x,107,0))@Matrix.Rotation(3*2*math.pi*t,4,'Z')@Matrix.Translation((-x,-107,0))@Z.MW[n_])
        s=sm(fra(f,54,78)); Z.muovi('telaietto',su=(66*s,-4*s,15*s))
    return dict(n=84,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('telaietto','telaietto.vite_dx','telaietto.vite_sx'),mar=.03)
@ripresa
def f03_protezione():
    Z=bagno_f03(C3_MURO,('placca','telaietto','telaietto.vite_dx','telaietto.vite_sx')); torcia_luce((8,118,40),(0,100,-9),26)
    def anim(f): s=sm(fra(f,3,32)); Z.muovi('sportellino',su=(66*s,-3*s,14*s))
    return dict(n=38,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('sportellino'),mar=.03)
@ripresa
def f03_finestra():
    Z=bagno_f03(C3_FIN,APRI); torcia_luce((8,118,40),(0,100,-9),26); return dict(n=1,anim=lambda f:None,camp=10,lastra=52,mobili=[])
@ripresa
def f03_chiudi():
    Z=bagno_f03(((2,116,58),(-12,101,-8),62,8,(-15,102,-6)),taglio=True); C=Cassa3(); C.livello(LG); A_,c=attrezzo('cacciavite_taglio')
    def anim(f): e=sm(fra(f,2,17)); g=sm(fra(f,18,32)); u=sm(fra(f,35,49)); q=1-e+u; d=11*min(1,2.4*q); c.matrix_basis=W0@Matrix.Translation((-17+.30*d,103+.1*d-52*max(0,q-.25)**1.2,-4.9+d))@Matrix.Rotation(math.radians(16),4,'Y')@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(math.radians(90*g),4,'Y'); Z.muovi('cass.comando',giri=-.25*g)
    return dict(n=50,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.cacciavite_taglio')+Z.oggetti('cass.comando'),mar=.03)
@ripresa
def f03_scende():
    Z=bagno_f03(C3_SEZ,taglio=True); C=Cassa3(); g=Rivolo([(4.2,60.8,-6.4),(4.4,58.4,-6.4)],None,.26,.16); g.o['nome']='acqua_cassetta'
    def anim(f): l=LG-6.5*sm(fra(f,4,50)); C.livello(l); gal3(Z,l); g.posa(f*2.4)
    return dict(n=56,anim=anim,camp=8,lastra=40,mobili=[C.F.o,C.o,g.o]+Z.oggetti('cass.galleggiante'),mar=.02)
@ripresa
def f03_troppo():
    Z=bagno_f03(C3_SEZ,taglio=True); C=Cassa3()
    def anim(f): l=mix(LG,95.3,sm(fra(f,3,42))); C.livello(l); gal3(Z,LG)
    return dict(n=48,anim=anim,camp=8,lastra=40,mobili=[C.F.o,C.o],mar=.02)
@ripresa
def f03_leve():
    Z=bagno_f03(C3_FIN,APRI); torcia_luce((8,118,40),(0,100,-9),26)
    def anim(f): s=sm(fra(f,3,34)); Z.muovi('cass.leve',su=(13*max(0,s-.35),-2*s,18*s))
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('cass.leve'),mar=.03)
def inclina(Z,i,p,s,su,ang,asse='X'): Z.metti(i,Matrix.Translation(su)@Matrix.Translation(p)@Matrix.Rotation(ang,4,asse)@Matrix.Translation([-q for q in p])@Z.MW[i])
VIA_S=[(0,17,-9),(15,15.5,-9.5),(30,14.5,-10),(35,11.5,-9),(47.5,8.5,-6.5),(47.5,8.5,5.5),(62.5,5.5,8.5),(70,3,20)]
VIA_C=[(0,78,-9),(0,80.5,-9),(5,83,-10),(10,88,-10),(22.5,90.5,-12),(35,93,-12),(35,98,-8.5),(40,99,-6),(50,101,-3.5),(50,101,4),(55,101,9),(67.5,102.5,11.5),(70,103,20)]
def lungo_via(L,t):
    P=np.array(L,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0)*(.25,1,1),axis=1))]; u=np.clip(t*d[-1]+np.linspace(-1.2,1.2,7),0,d[-1]); return [float(np.interp(u,d,P[:,k]).mean()) for k in range(3)]
@ripresa
def f03_scarico():
    Z=bagno_f03(((62,128,104),(2,92,-4),46,10,(3,92,-6)),taglio=True); C=Cassa3(); C.livello(62.4); gal3(Z,80); Z.libera('cass.scarico'); fr,_=mat('cornice3',c=(.80,.79,.76),r=.5)
    for p,d in (((0,115.2,-1),(2.9,.2,.24)),((0,98.3,-1),(2.9,.2,.24)),((-13.05,106.75,-1),(.24,.16,1.46)),((13.05,106.75,-1),(.24,.16,1.46))): nm(scatola('cornice',v3(*p),d,fr,.02),'muro')
    t3=next(o for o in Z.oggetti('cass.scarico') if o.name.startswith('cass_scarico.003')); V0=np.empty(len(t3.data.vertices)*3,np.float32); t3.data.vertices.foreach_get('co',V0); V0=V0.reshape(-1,3); alti=np.flatnonzero(V0[:,2]>V0[:,2].max()-.2); B0=Vector((4,63,-9))
    def anim(f):
        g=sm(fra(f,3,12)); w=sm(fra(f,11,19)); V=V0.copy(); V[alti,2]-=.44*w; t3.data.vertices.foreach_set('co',V.ravel()); t3.data.update()
        t=fra1(f,18,58); fi=math.radians(90*sm(min(1,max(0,(t-.3)/.7)))); cy=76.75+30.25*sm(min(1,t/.85)); cx=4-.75*sm(t); th,xb,zb=lungo_via(VIA_S,sm(fra(f,56,98)))
        B=Vector((cx+13.75*math.sin(fi),cy-13.75*math.cos(fi),-9)) if t<1 else Vector((xb,107,zb)); M=Matrix.Translation(B)@Matrix.Rotation(math.radians(th),4,'Y')@Matrix.Rotation(fi,4,'Z')@Matrix.Rotation(math.radians(90)*g,4,'Y')@Matrix.Translation(-B0); Z.metti('cass.scarico',M@Z.MW['cass.scarico']); Z.metti('cass.guarnizione',M@Z.MW['cass.guarnizione'])
    return dict(n=102,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('cass.scarico','cass.guarnizione'),mar=.03)
@ripresa
def f03_sede():
    Z=bagno_f03(((30,92,60),(4,64,-9),62,8,(4,63,-8)),taglio=True); gal3(Z,80); Z.mostra('cass.scarico',False); Z.mostra('cass.guarnizione',False); m,_=mat('pp_sede',c=(.30,.31,.33),r=.45); V,F=tornio([(.29,0),(.42,0),(.42,.24),(.36,.28),(.31,.24)],64,True); o=oggetto('sede3',V,F,m); o.location=v3(4,60.9,-9); o['nome']='sede'; K_=Croste(giro_punti((4,63.75,-9),3.1,4.0,130,3)+giro_punti((4,61.2,-9),4.5,6.4,70,5),(.10,.32)); A_,c=attrezzo('spugna')
    def anim(f): e=sm(fra(f,2,14)); u=sm(fra(f,56,68)); a=max(0,f-14)*.36; c.matrix_basis=W0@Matrix.Translation((4+2.6*math.cos(a)*e+8*(1-e)+8*u,64.0+26*(1-e)+28*u,-9+2.4*math.sin(a)*e+6*(1-e)+6*u))@Matrix.Rotation(-a*.5,4,'Y')@Matrix.Diagonal((.6,.8,.6,1)); K_.metti(1-sm(fra(f,18,54)))
    return dict(n=72,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.spugna')+K_.oggetti,mar=.03)
@ripresa
def f03_carico():
    Z=bagno_f03(((62,128,104),(2,92,-4),46,10,(3,92,-6)),taglio=True); C=Cassa3(); C.livello(62.4); Z.libera('cass.carico'); fr,_=mat('cornice3',c=(.80,.79,.76),r=.5)
    for p,d in (((0,115.2,-1),(2.9,.2,.24)),((0,98.3,-1),(2.9,.2,.24)),((-13.05,106.75,-1),(.24,.16,1.46)),((13.05,106.75,-1),(.24,.16,1.46))): nm(scatola('cornice',v3(*p),d,fr,.02),'muro')
    def anim(f): a=sm(fra(f,3,13)); th,y,z=lungo_via(VIA_C,sm(fra(f,12,72))); Z.metti('cass.carico',Matrix.Translation((-9+5*a,y,z))@Matrix.Rotation(math.radians(th),4,'X')@Matrix.Translation((9,-78,9))@Z.MW['cass.carico'])
    return dict(n=78,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('cass.carico'),mar=.03)
@ripresa
def f03_riempie():
    Z=bagno_f03(C3_SEZ,taglio=True); C=Cassa3()
    def anim(f): t=min(1,max(0,fra(f,4,72))); l=mix(61.6,LG,t**.92); C.livello(l,[.12*math.sin(i*1.1+f*.8)*(1-t) for i in range(24)]); gal3(Z,l)
    return dict(n=78,anim=anim,camp=8,lastra=40,mobili=[C.F.o,C.o]+Z.oggetti('cass.galleggiante'),mar=.02)
@ripresa
def f03_gioco():
    Z=bagno_f03(((22,116,34),(0,106,-2),62,8,(0,107,0))); bpy.context.view_layer.update(); T=[o for n_ in ('placca.001','placca.002') for o in Z.oggetti('placca') if o.name==n_]; M=[o.matrix_world.copy() for o in T]
    def anim(f): [setattr(o,'matrix_world',Matrix.Translation(v3(0,0,-.21*math.sin(math.pi*min(1,max(0,fra(f,6+i*20,24+i*20)))))-v3(0,0,0))@m) for i,(o,m) in enumerate(zip(T,M))]
    return dict(n=52,anim=anim,camp=8,lastra=48,mobili=T,mar=.02)
