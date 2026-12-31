
exec(compile(open('/home/claude/corso/lezioni/D06/riprese.py').read(),'/home/claude/corso/lezioni/D06/riprese.py','exec'),globals())
C8_T=((31,124,44),(5.0,107.6,4.6),50,7,(7.5,109,4.5)); C8_G=((20,118,31),(6.9,109.4,3.4),60,8,(7.5,110,4)); C8_B=((29,113.5,19),(7.2,107.0,1.4),58,8,(7.6,107.5,1.2)); MISC8=('misc','ghiera_f','ghiera_c')
SC8='D08'
def doccia8(cam=None,via=(),forza=1.,flex=True):
    Z=importa(SC8,togli=('telo','catino','sez','silicone','panno_griglia','tubo_giu','muro_n','fondo_nicchia','pianerottolo','sportello','nm.','stucco_n','tubo_arrivo','rubinetto_gestore','contatore','rotellina','tubo_medio','valvola_generale','comando_generale','tubo_casa','cas'),nomi={'muro':'piastrelle','muro_lato':'piastrelle','pavimento':'pavimento'}); luce_bagno(forza=forza); [Z.mostra(i,False) for i in via+(() if flex else ('tubo_doccia',)) if i in Z.P]
    if cam: cam_cm(*cam); torcia_luce((cam[0][0]*.8,cam[0][1]+8,cam[0][2]+10),cam[1],26)
    return Z
def giraz(c,g): return Matrix.Translation(c)@Matrix.Rotation(g,4,'Z')@Matrix.Translation([-x for x in c])
def chiave8(c,p,ang,q=0.): c.matrix_basis=W0@Matrix.Translation((p[0]+5*q,p[1]-4*q,p[2]+15*q))@Matrix.Rotation(ang,4,'Z')@Matrix.Rotation(math.radians(90),4,'X')
@ripresa
def d08_goccia():
    Z=doccia8(C8_T,('cristallo',)); G=[goccia_mesh()]
    def anim(f): gocc4(G,f,(7.5,108.05,4.25),26,20)
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=G,mar=.02)
@ripresa
def d08_asciutto(): Z=doccia8(C8_B,('cristallo',),flex=False); torcia_luce((20,102,16),(7.5,107,.5),22); return dict(n=1,anim=lambda f:None,camp=14,lastra=64)
@ripresa
def d08_bagnato():
    Z=doccia8(C8_B,('cristallo',),flex=False); torcia_luce((20,102,16),(7.5,107,.5),22); m=acqua(sporca=.22,nome='rivoli8',tinta=(.62,.74,.80)); R_=[Rivolo([(7.5+x+.10*math.sin(k*.9+i),106.9-(k*.62)*(1+.1*i),.10) for k in range(14)],None,l,.10,m=m,norm=(0,0,1),onde=1.1,nome='perdita',seme=3+i) for i,(x,l) in enumerate(((-.9,.30),(.15,.42),(1.1,.26)))]
    def anim(f): [r.posa(f*.7+i*5,1.) for i,r in enumerate(R_)]
    return dict(n=30,anim=anim,camp=8,lastra=44,mobili=[r.o for r in R_],mar=.03)
@ripresa
def d08_flex():
    Z=doccia8(((26,116,62),(3.5,105,7),50,7,(0,105,7))); Z.libera('tubo_doccia.dado'); A=(22,175,9)
    def anim(f):
        t=min(1,max(0,fra(f,3,30))); s=sm(fra(f,32,52)); M=giraz(A,math.radians(8)*s)@Matrix.Translation((0,-1.0*t,3*s)); Z.metti('tubo_doccia',M@Z.MW['tubo_doccia']); Z.metti('tubo_doccia.dado',M@Z.MW['tubo_doccia.dado']@Matrix.Rotation(-t*2*math.pi*2.2,4,'Y'))
    return dict(n=56,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('tubo_doccia','tubo_doccia.dado'),mar=.03)
@ripresa
def d08_panno():
    Z=importa('D08',togli=('telo','catino','sez','silicone','tubo_giu','muro_n','fondo_nicchia','pianerottolo','sportello','nm.','stucco_n','tubo_arrivo','rubinetto_gestore','contatore','rotellina','tubo_medio','valvola_generale','comando_generale','tubo_casa','cas','tubo_doccia'),nomi={'muro':'piastrelle','muro_lato':'piastrelle','pavimento':'pavimento'}); luce_bagno(); Z.mostra('panno_griglia'); cam_cm((22,58,98),(0,3.5,46),48,8,(0,5,47))
    def anim(f): t=sm(fra(f,3,28)); Z.metti('panno_griglia',Matrix.Translation((10*(1-t),30*(1-t),12*(1-t)))@giraz((0,5,47),0)@Z.MW['panno_griglia']@Matrix.Rotation(.5*(1-t),4,'Y'))
    return dict(n=36,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('panno_griglia'),mar=.03)
def fascia8(x):
    m,n=mat('panno8',c=(.70,.72,.74),r=.95); tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':16.0,'Detail':5.0}); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.6,'Distance':.03}); n.su('Normal',b.outputs[0]); R_=[(1.98,-.95),(2.16,-.98),(2.20,-.3),(2.17,.4),(2.21,.95),(1.98,.92)]; V,F=tornio([(r*K,z*K) for r,z in R_],56,True); o=oggetto('panno8',V,F,m); rg=np.random.default_rng(int(x*3)+40)
    for v in o.data.vertices: a=math.atan2(v.co.y,v.co.x); q=1+.018*math.sin(a*7+x)+.012*math.sin(a*17+v.co.z*40); v.co.x*=q; v.co.y*=q
    o.rotation_euler=(math.pi/2,0,0); o.location=v3(x,110,4.2); o['nome']='panno8'; return o
@ripresa
def d08_allenta():
    Z=doccia8(((7,152,45),(0,109.6,5.5),50,8,(0,110,5)),flex=False); torcia_luce((-14,128,50),(-6,109,4),20); A_,c=attrezzo('chiave_rullino'); P_=[fascia8(7.5),fascia8(-7.5)]
    def anim(f):
        a=sm(fra(f,12,26)); b=sm(fra(f,56,70)); w=sm(fra(f,30,50)); q=1-sm(fra(f,1,11))+sm(fra(f,74,84)); hop=math.sin(math.pi*w); x=7.5-15*w; ang=math.radians(-62+58*a) if w<.5 else math.radians(-118+58*b); ang=math.radians(-62+58*a)*(1-sm(w))+math.radians(-122+58*b)*sm(w); chiave8(c,(x,110,4.2),math.pi+ang,0); c.matrix_basis=W0@Matrix.Translation((8*q*(1 if w<.5 else -1),-3*q,14*q+7*hop))@(W0.inverted()@c.matrix_basis)
        Z.metti('ghiera_f',Matrix.Translation((0,0,.12*a))@giraz((7.5,110,4.2),math.radians(58)*a)@Z.MW['ghiera_f']); Z.metti('ghiera_c',Matrix.Translation((0,0,.12*b))@giraz((-7.5,110,4.2),math.radians(58)*b)@Z.MW['ghiera_c']); P_[0].rotation_euler=(math.pi/2,0,0); P_[0].rotation_euler.rotate_axis('Z',-math.radians(58)*a); P_[1].rotation_euler=(math.pi/2,0,0); P_[1].rotation_euler.rotate_axis('Z',-math.radians(58)*b)
    return dict(n=90,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.chiave_rullino')+P_+Z.oggetti('ghiera_f','ghiera_c'),mar=.03)
@ripresa
def d08_togli():
    Z=doccia8(((30,130,74),(1,107,8),46,7,(0,109,7)),flex=False)
    def anim(f):
        g=min(1,max(0,fra(f,2,26))); s=sm(fra(f,28,56)); M=Matrix.Translation((-5*s,-7*s,30*s)); Z.metti('misc',M@Z.MW['misc']); [Z.metti(i,M@Matrix.Translation((0,0,.9*g*(1-s*0)))@giraz((x,110,4.2),g*2*math.pi*1.6)@Z.MW[i]) for i,x in (('ghiera_f',7.5),('ghiera_c',-7.5))]
    return dict(n=62,anim=anim,camp=8,lastra=44,mobili=Z.oggetti(*MISC8),mar=.03)
@ripresa
def d08_guarn():
    Z=doccia8(C8_G,MISC8,flex=False); O=Z.oggetti('guarn_f'); ve,n=mat('fibra_v',c=(.10,.055,.035),r=.85); t=n('ShaderNodeTexNoise',{'Scale':30.0,'Detail':6.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.9,'Distance':.02}); n.su('Normal',b.outputs[0]); nu,_=mat('gomma_n8',c=(.03,.03,.033),r=.5); N_=[]
    for o in O:
        q=o.copy(); q.data=o.data.copy(); bpy.context.scene.collection.objects.link(q); q.parent=None; N_.append((q,o.matrix_world.copy())); q['nome']='gomma_nuova'; q.data.materials.clear(); q.data.materials.append(nu); o['nome']='gomma_vecchia'
        for s in o.material_slots: s.link='OBJECT'; s.material=ve
    bpy.context.view_layer.update(); N_=[(q,o.matrix_world.copy()) for (q,_),o in zip(N_,O)]
    def anim(f):
        a=sm(fra(f,4,30)); b=1-sm(fra(f,36,64)); Z.metti('guarn_f',Matrix.Translation((-6*a*a,-9*a*a,13*a))@Z.MW['guarn_f']); 
        for q,M in N_: q.matrix_world=Matrix.Translation(v3(8*b*b,2*b*b,16*b)-v3(0,0,0))@M; q.hide_render=bool(f<34)
    return dict(n=70,anim=anim,camp=8,lastra=44,mobili=O+[q for q,_ in N_],mar=.03)
@ripresa
def d08_ecc():
    Z=doccia8(C8_G,MISC8+('guarn_f',),flex=False); A_,c=attrezzo('chiave_rullino'); T=[(40,54),(64,78)]
    def anim(f):
        s=sm(fra(f,3,28)); Z.metti('rosone_f',Matrix.Translation((9*s*s,-5*s*s,17*s))@Z.MW['rosone_f']); g=sum(sm(fra(f,a,b)) for a,b in T); r=sm(fra(f,54,64)); q=1-sm(fra(f,28,39))+sm(fra(f,80,90)); m=min(1,max(0,fra(f,92,118))); gi=g*56/360+2.6*m; z=.32*gi; e=sm(fra(f,118,134)); chiave8(c,(7.5,110,2.4+z),math.pi+math.radians(-66+56*g-56*r),q); Z.metti('ecc_f',Matrix.Translation((4*e,-3*e,z+12*e))@giraz((7.5,110,0),gi*2*math.pi)@Z.MW['ecc_f'])
    return dict(n=140,anim=anim,camp=8,lastra=44,mobili=lambda f:Z.oggetti('rosone_f','ecc_f')+(A_.oggetti('a.chiave_rullino') if 26<f<92 else []),mar=.03)
@ripresa
def d08_livella():
    Z=doccia8(((9,128,74),(0,111.5,2),46,8,(0,111,3)),MISC8+('guarn_f','guarn_c'),flex=False); A_,c=attrezzo('livella')
    def anim(f): s=1-sm(fra(f,3,28)); c.matrix_basis=W0@Matrix.Translation((3*s,111.32+16*s,2.7+9*s))@Matrix.Rotation(math.radians(5)*s,4,'Z')
    return dict(n=36,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.livella'),mar=.03)
@ripresa
def d08_carta():
    Z=doccia8(C8_G,flex=False); A_,c=attrezzo('carta_avvolta')
    def anim(f): s=1-sm(fra(f,3,28)); c.matrix_basis=W0@Matrix.Translation((7.5+8*s,110-3*s,4.2+16*s))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(math.radians(-60),4,'Y')@Matrix.Diagonal((1.42,1.0,1.42,1))
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.carta_avvolta'),mar=.03)
