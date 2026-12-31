
for _p in ('/home/claude/corso/lezioni/A04/riprese.py','/home/claude/corso/lezioni/comuni/carte.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
C3_S=((30,60,98),(0,49.5,20),50,8,(0,52,26)); CARTE3=('sifone.carta_alta','sifone.carta_canotto','sifone.carta_tubo')
@ripresa
def a03_pozza():
    Z=bagno_e02(((74,78,205),(2,30,24),36,9,(0,24,40))); Z.mostra('bacinella',False); w=Pozza((6,.05,52),4,forma=(1.7,1.0,.25),alto=.34,m=acqua(sporca=.22,nome='acqua_pz',tinta=(.42,.50,.53))); w.posa(27); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
def quattro3(stato):
    def d(c,W,H):
        scrivi_c(c,'ACQUA PER TERRA',W/2,120,74,GES,True,'Comic Relief',True); c.set_source_rgb(*GES); c.set_line_width(5); c.move_to(300,150); c.curve_to(600,160,900,142,1200,152); c.stroke()
        for i,(t,a,b) in enumerate((('tubo','sempre','pulita'),('scarico','solo quando si usa','sporca'),('condensa','goccioline','sul freddo'),('schizzi','quando ci si lava','da sopra'))):
            x=195+i*370; y=430
            if i==0: c.set_source_rgb(*GES); c.set_line_width(9); [(c.move_to(x-120,y+k),c.line_to(x+120,y+k),c.stroke()) for k in (-34,34)]; goccia_g(c,x+10,y+96,20); goccia_g(c,x+10,y+160,14)
            if i==1: c.set_source_rgb(*GES); c.set_line_width(9); c.move_to(x-60,y-110); c.line_to(x-60,y); c.arc_negative(x,y,60,math.pi,0) ; c.line_to(x+60,y-40); c.line_to(x+130,y-40); c.stroke(); goccia_g(c,x-4,y+110,20,(.70,.62,.42))
            if i==2: c.set_source_rgb(*GES); c.set_line_width(9); c.rectangle(x-60,y-110,120,190); c.stroke(); [goccia_g(c,x-34+(k*47)%80,y-70+k*26,9) for k in range(6)]
            if i==3: c.set_source_rgb(*GES); c.set_line_width(9); c.new_path(); c.arc(x,y-60,70,0,math.pi); c.close_path(); c.stroke(); [goccia_g(c,x-120+k*48,y-130+abs(k-2.5)*22,11) for k in range(6)]
            scrivi_c(c,t,x,y+235,56,GIA,True,'Comic Relief',True); scrivi_c(c,a,x,y+300,36,GES,False,'Comic Relief',True); scrivi_c(c,b,x,y+350,36,GES,False,'Comic Relief',True)
            if i in stato: croce_g(c,x,y+10,130)
            elif stato and len(stato)==3: c.set_source_rgb(*VER_G); c.set_line_width(12); c.save(); c.translate(x,y+90); c.scale(1,1.55); c.new_path(); c.arc(0,0,172,0,2*math.pi); c.restore(); c.stroke()
    return lavagna(lavagna_img(f'/tmp/lav3_{len(stato)}.png',d))
@ripresa
def a03_quattro(): quattro3(()); return dict(n=1,anim=lambda f:None,camp=18,lastra=88)
@ripresa
def a03_due(): quattro3((0,2)); return dict(n=1,anim=lambda f:None,camp=18,lastra=88)
@ripresa
def a03_una(): quattro3((0,2,3)); return dict(n=1,anim=lambda f:None,camp=18,lastra=88)
def sotto3(cam=C3_S,carte=()):
    Z=bagno_e02(cam,torcia=True); Z.mostra('bacinella',False); [Z.mostra(i,i in carte) for i in CARTE3+('sifone.carta_fondello',)]; [carta_giro9(Z,i,k+3) for k,i in enumerate(CARTE3) if i in carte]; return Z
@ripresa
def a03_asciuga():
    Z=sotto3(); A_,c=attrezzo('panno')
    def anim(f): t=sm(fra(f,18,66)); q=1-sm(fra(f,2,16))+sm(fra(f,68,82)); c.matrix_basis=W0@Matrix.Translation((2.0+2.2*math.sin(f*.42)+12*q,61.5-17*t-3*q,31.5+14*q))@Matrix.Rotation(math.radians(62),4,'X')@Matrix.Rotation(.25*math.sin(f*.42),4,'Y')@Matrix.Scale(.62,4)
    return dict(n=86,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.panno'),mar=.03)
@ripresa
def a03_carte():
    Z=sotto3(carte=CARTE3)
    def anim(f):
        for i,c in enumerate(CARTE3): t0=4+22*i; e=1-sm(fra(f,t0,t0+18)); Z.muovi(c,su=(7*e,1.5*e,13*e)); Z.mostra(c,f>=t0)
    return dict(n=76,anim=anim,camp=8,lastra=52,mobili=Z.oggetti(*CARTE3),mar=.03)
@ripresa
def a03_bagnata():
    Z=sotto3(((22,59,74),(0,55.0,22),52,7,(0,56,28)),CARTE3); cb=CartaBagna((1.6,54.9,28.0)); [setattr(s_,'material',cb.m) for o in Z.oggetti('sifone.carta_canotto') for s_ in o.material_slots]; g=goccia_mesh(); q=goccia_mesh()
    def anim(f):
        cb.metti(7.0*sm(fra(f,8,52))); u=f-50; r=.10+.20*min(1,max(0,u)/14.); g.location=v3(1.6,54.7-r*.8,28.4); g.scale=(r*K,)*3; g.hide_render=not(0<=u<16); w=(u-16)/24.; y=54.2-490*w*w; q.hide_render=not(0<=w and y>30); q.location=v3(1.6,y,28.4); q.scale=(.030,.030,.036)
    return dict(n=80,anim=anim,camp=8,lastra=52,mobili=Z.oggetti('sifone.carta_canotto')+[g,q],mar=.03)
@ripresa
def a03_stringi():
    Z=sotto3(((22,59,74),(0,55.0,22),52,7,(0,56,28)))
    def anim(f): t=sm(fra(f,6,20))+sm(fra(f,28,42)); r=0; Z.muovi('sifone.ghiera_canotto',giri=.42-.21*t,lungo=.16-.08*t)
    return dict(n=50,anim=anim,camp=8,lastra=52,mobili=Z.oggetti('sifone.ghiera_canotto'),mar=.03)
@ripresa
def a03_asciutta():
    Z=sotto3(((22,59,74),(0,55.0,22),52,7,(0,56,28)),('sifone.carta_canotto',))
    def anim(f): e=1-sm(fra(f,3,22)); Z.muovi('sifone.carta_canotto',su=(7*e,1.5*e,13*e))
    return dict(n=40,anim=anim,camp=8,lastra=56,mobili=Z.oggetti('sifone.carta_canotto'),mar=.03)
exec(compile(open('/home/claude/corso/lezioni/A03/vere.py').read(),'A03/vere.py','exec'),globals())
