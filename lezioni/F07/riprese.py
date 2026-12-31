
import flusso as FX
NS={'muro_i0':'muro','muro_i1':'muro','muro_i2':'muro','muro_i3':'muro','fondo_i':'muro','curva_risciacquo':'canotto_wc','curva_scarico':'scarico_wc','manicotto_scarico':'manicotto','manicotto_acqua':'canotto_wc','dado_vaso_dx':'dado_vaso','dado_vaso_sx':'dado_vaso','cass.scarico':'campana','cass.carico':'carico','cass.galleggiante':'galleggiante','cass.membrana':'membrana','cass.arresto':'arresto_int','cass.comando':'comando_int','cass.guarnizione':'guarnizione_c','cass.adduzione':'tubo_fredda','telaietto':'telaietto','telaietto.vite_dx':'telaietto','telaietto.vite_sx':'telaietto','cass.acqua':'acqua_cassetta','cass.leve':'leve','cass.calcare':'calcare','sportellino':'sportellino'}
def rin7(): [o.__setitem__('nome',NS[o['nome']]) for o in bpy.data.objects if o.get('nome') in NS]
def flangia():
    m=bpy.data.materials.get('ceramica_') or SPECIALI['ceramica']({'n':'ceramica'}); R_=[]
    for z,k in ((.45,0),(8.6,0),(9.7,.12),(10.3,.45),(10.55,1.1)): P=rr(17.3-k,12.2-k,5.0,14); R_.append([tuple(v3(x,28.1+y,z)) for x,y in P])
    V,F=anelli(R_,True); o=oggetto('flangia',V,F,m); o['nome']='vaso'; fuori(o); return o
def bagno_f07(cam=None,vaso=False,tapp=False,dadi=False,sedile=False,amb=.85):
    Z=importa('F07'); luce_bagno(amb=amb); Z.fl=flangia(); e=bpy.data.objects.new('p.flangia',None); bpy.context.scene.collection.objects.link(e); Z.fl.parent=e; Z.vf=e; Z.mostra('vaso',True); [setattr(o,'hide_render',True) for o in Z.O['vaso'] if o.material_slots and o.material_slots[0].material.name.startswith('cromo')]; Vo=[o for o in Z.O['vaso'] if not o.hide_render and o.material_slots[0].material.name.startswith('ceramica')]; Z.ni=incavo_lato(Vo,34.0,13.7,3.9,6.7,Vo[0].material_slots[0].material if False else Z.fl.material_slots[0].material,'vaso',e) if vaso else []; vaso or Z.mostra('vaso',False); Z.fl.hide_render=not vaso; [Z.mostra(i,si) for i,si in (('tappetino',tapp),('dado_vaso_dx',dadi),('dado_vaso_sx',dadi),('sedile',sedile))]; rin7()
    if cam: cam_cm(*cam)
    return Z
def porta_vaso(Z,dy=0,dz=0): Z.muovi('vaso',su=(0,dy,dz)); Z.vf.location=v3(0,dy,dz)
C7_MURO=((36,62,96),(0,29,0),50,9,(0,30,4)); C7_TUTTO=((62,84,124),(0,27,20),42,10,(0,30,22)); C7_LATO=((66,56,62),(11,30,8),52,8,(14,33,10))
@ripresa
def f07_barre():
    Z=bagno_f07(C7_MURO); return dict(n=1,anim=lambda f:None,camp=10,lastra=48,mobili=[])
@ripresa
def f07_dietro():
    Z=bagno_f07(((76,86,200),(0,56,-6),40,10,(0,50,0))); [Z.mostra(i,False) for i in ('muro_i0','muro_i1','muro_i2','muro_i3','placca','telaietto','sportellino','fondo_i')]; m,_=mat('intonaco7',c=(.44,.40,.35),r=.95); nm(scatola('retro',v3(0,130,-19),(40,.6,32),m),'muro'); return dict(n=1,anim=lambda f:None,camp=10,lastra=44,mobili=[])
@ripresa
def f07_interasse():
    Z=bagno_f07(((10,54,82),(0,33,2),62,9,(0,35,6))); A_,c=attrezzo('metro')
    def anim(f): e=sm(fra(f,2,20)); c.matrix_basis=W0@Matrix.Translation((9.3+6*(1-e),36.0+38*(1-e),8.6+12*(1-e)))@Matrix.Rotation(math.radians(-90),4,'Y')
    return dict(n=30,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.metro'),mar=.03)
@ripresa
def f07_altezza():
    Z=bagno_f07(((86,62,126),(8,21,24),46,9,(18,20,40)),vaso=True,tapp=True,dadi=True); A_,c=attrezzo('metro_lungo')
    def anim(f): e=sm(fra(f,2,22)); c.matrix_basis=W0@Matrix.Translation((20.5+76*(1-e),40.2,36))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Diagonal((1,1,.255,1))
    return dict(n=30,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.metro_lungo'),mar=.03)
@ripresa
def f07_segna():
    Z=bagno_f07(((26,46,58),(0,24,3),58,8,(0,24,6))); A_,c=attrezzo('matita'); m,_=mat('grafite7',c=(.75,.75,.72),r=.6); L=[(4.86*math.cos(a),22+4.86*math.sin(a),4.4) for a in np.linspace(math.radians(-25),math.radians(150),40)]; g=Rivolo(L,None,.14,.03,m=m,onde=0,nome='segno',norm=(0,1,0)); g.Nn=[(v3(x,y-22,0)-v3(0,0,0)).normalized() for x,y,z in np.repeat(np.array(L),1,0)][:1]*len(g.C); g.Nn=[Vector(((c_.x)/1.,0,(c_.z-2.2)/1.)).normalized() for c_ in g.C]
    def anim(f): t=fra(min(44,max(10,f)),10,44); g.posa(0,max(.03,t)); a=math.radians(mix(-25,150,t)); e=sm(fra(f,2,10)); u=sm(fra(f,45,54)); h=.1+36*(1-e)+40*u; c.matrix_basis=W0@Matrix.Translation(((4.9+h)*math.cos(a),22+(4.9+h)*math.sin(a),4.4))@Matrix.Rotation(a-math.pi/2,4,'Z')@Matrix.Rotation(math.radians(26),4,'X')
    return dict(n=56,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.matita')+[g.o],mar=.03)
def banco7():
    luce_stanza('apartment',330,.75,[('finestra',(-9,-5,11),(0,0,.6),(6,6),1300,(1,.985,.96)),('riempi',(9,-9,8),(0,0,.6),(6,6),380,(.97,.98,1)),('dietro',(0,9,7),(0,0,.6),(8,2),420,(1,.97,.93))]); le=legno('banco7','#b58a58'); o=scatola('banco',v3(0,-1.5,0),(14,9,.3),le,.02); o['nome']='banco'; return o
@ripresa
def f07_taglia():
    banco7(); m,_=mat('man_n',c=(.028,.028,.03),r=.42); go,_=mat('gomma_n7',c=(.05,.05,.055),r=.6); se,_=mat('segno7',c=(.80,.80,.76),r=.6); X0=2.0
    def giro(x0,x1,r0=4.3,r1=4.7): V,F=tornio([(r0*K,x0*K),(r1*K,x0*K),(r1*K,x1*K),(r0*K,x1*K)],72,True); o=oggetto('manic',V,F,m); o.rotation_euler=(0,math.pi/2,0); o.location=(0,0,.48); o['nome']='manicotto'; return o
    A=giro(-14,X0); B=giro(X0+.12,9); V,F=tornio([(4.72*K,(X0-.02)*K),(4.75*K,(X0-.02)*K),(4.75*K,(X0+.14)*K),(4.72*K,(X0+.14)*K)],72,True); s=oggetto('segno',V,F,se); s.rotation_euler=(0,math.pi/2,0); s.location=(0,0,.48); s['nome']='segno'
    for x in (-13.2,-12.2): V,F=tornio([(4.7*K,x*K),(5.05*K,(x+.25)*K),(5.05*K,(x+.45)*K),(4.7*K,(x+.7)*K)],64,True); g=oggetto('labbro',V,F,go); g.rotation_euler=(0,math.pi/2,0); g.location=(0,0,.48); g['nome']='manicotto'
    A_,c=attrezzo('seghetto'); cam_cm((22,38,60),(1,5,0),56,9,(2,6,2)); D=[]; rg=np.random.default_rng(3); me=bpy.data.meshes.new('truc'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(m)
    for i in range(120): o=bpy.data.objects.new('truciolo',me); k=rg.uniform(.004,.012); o.scale=(k*2,k,k*.6); o.rotation_euler=(0,0,rg.uniform(0,6)); o.location=v3(X0+rg.normal()*1.3,.05,rg.normal()*3.4+1); o['nome']='polvere'; bpy.context.scene.collection.objects.link(o); D.append((o,rg.uniform(.05,1)))
    B0=B.location.copy()
    def anim(f):
        g=fra(min(62,max(12,f)),12,62); e=sm(fra(f,2,12)); u=sm(fra(f,63,74)); y=9.7-9.4*g+44*(1-e)+44*u; z=4.5*math.sin(max(0,f-12)*.55)*(1 if f<63 else 0); c.matrix_basis=W0@Matrix.Translation((X0+.06,y,z+9))@Matrix.Rotation(math.radians(90),4,'Y'); ca=sm(fra(f,60,70)); B.location=B0+Vector((.22*ca,0,-.0*ca)); B.rotation_euler=(.0,math.pi/2,.10*ca)
        for o,t in D: o.hide_render=bool(t>g)
    return dict(n=78,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.seghetto')+[B]+[o for o,_ in D],mar=.03)
@ripresa
def f07_tappetino():
    Z=bagno_f07(C7_MURO,tapp=True)
    def anim(f): s=1-sm(fra(f,16,40)); r=1-sm(fra(f,2,22)); Z.muovi('tappetino',su=(4*r,-62*r,24*s))
    return dict(n=46,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('tappetino'),mar=.03)
@ripresa
def f07_grasso():
    Z=bagno_f07(((28,50,58),(0,27,3),54,8,(0,27,7)),tapp=True); A_,c=attrezzo('pennello'); m,_=mat('grasso_s',c=(.80,.80,.74),r=.12,tr=.35,coat=1.,sss=.2); L=[]
    for (y0,r) in ((22,4.92),(32,2.8)): P=[(r*math.cos(a),y0+r*math.sin(a),6.4) for a in np.linspace(math.radians(-60),math.radians(300),80)]; g=Rivolo(P,None,.55,.12,m=m,onde=.5,nome='grasso_s',norm=(0,0,1)); g.Nn=[Vector((c_.x,0,c_.z-y0*K)).normalized() for c_ in g.C]; L.append((g,y0,r))
    def anim(f):
        for i,(g,y0,r) in enumerate(L):
            t=fra(min(38+i*34,max(8+i*34,f)),8+i*34,38+i*34); g.posa(1.,max(.0,t))
            if 8+i*34<=f<8+(i+1)*34 or (i==0 and f<8) or (i==1 and f>=42): a=math.radians(-60+360*t); e=sm(fra(f,1,8)); u=sm(fra(f,73,82)); h=38*(1-e)+40*u; c.matrix_basis=W0@Matrix.Translation(((r+.1+h)*math.cos(a),y0+(r+.1+h)*math.sin(a),6.5+h*.3))@Matrix.Rotation(a-math.pi/2,4,'Z')@Matrix.Rotation(math.radians(58),4,'X')
    return dict(n=84,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.pennello')+[g.o for g,_,_ in L],mar=.03)
@ripresa
def f07_appendi():
    Z=bagno_f07(C7_TUTTO,vaso=True,tapp=True); cartone_terra(0,30+54,66,62)
    def anim(f): s=1-sm(fra(f,8,54)); a=1-sm(fra(f,3,30)); porta_vaso(Z,-13.4*a+(1.8*math.sin(math.pi*min(1,(1-s)*1.25)) if s>.2 else 0),54*s)
    return dict(n=58,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('vaso')+[Z.fl]+Z.ni,mar=.03)
def chiave_z(c,p,ang,d=0.): c.matrix_basis=W0@Matrix.Translation((p[0],p[1],p[2]+d))@Matrix.Rotation(math.radians(ang),4,'Z')@Matrix.Rotation(math.radians(90),4,'X')
@ripresa
def f07_dadi():
    Z=bagno_f07(((70,64,60),(10,33.5,12),66,8,(10,35,12)),vaso=True,tapp=True,dadi=True); A_,c=attrezzo('chiave_fissa'); T=[(12,22),(28,38),(44,54)]
    def anim(f):
        e=sm(fra(f,2,11)); u=sm(fra(f,60,72)); g=sum(sm(fra(f,a,b)) for a,b in T); R_=[sm(fra(f,b,b+6)) for a,b in T[:-1]]; r=sum(R_); q=46*(1-e+u)+2.4*sum(math.sin(math.pi*x) for x in R_); d=math.radians(12-40*g+40*r); c.matrix_basis=W0@Matrix.Translation((9+math.cos(d)*q,35+math.sin(d)*q,11.3))@Matrix.Rotation(d+math.pi,4,'Z')@Matrix.Rotation(math.radians(90),4,'X'); Z.muovi('dado_vaso_dx',giri=.33-.111*g,lungo=.25-.083*g)
    return dict(n=76,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.chiave_fissa')+Z.oggetti('dado_vaso_dx'),mar=.03)
@ripresa
def f07_sedile():
    Z=bagno_f07(((40,110,128),(0,34,26),44,9,(0,40,30)),vaso=True,tapp=True,dadi=True,sedile=True)
    def anim(f): s=1-sm(fra(f,3,34)); Z.muovi('sedile',su=(150*max(0,s-.28),24*s,6*s))
    return dict(n=40,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('sedile'),mar=.03)
@ripresa
def f07_ritaglia():
    Z=bagno_f07(C7_LATO,vaso=True,tapp=True,dadi=True); ma=next(s.material for o in Z.oggetti('tappetino') for s in o.material_slots); st=scatola('striscia',v3(19.2,28,.2),(.26,.045,2.5),ma,.004); st['nome']='tappetino'; A_,c=attrezzo('cutter'); L0=st.location.copy()
    def anim(f): t=fra(min(48,max(10,f)),10,48); e=sm(fra(f,2,10)); u=sm(fra(f,49,60)); y=mix(40.4,15.6,t); d=46*(1-e)+46*u; c.matrix_basis=W0@Matrix.Translation((17.75+d*1.2,y,.5+d*.35))@Matrix.Rotation(math.radians(66),4,'Y')@Matrix.Rotation(math.radians(40),4,'X'); g=max(0,(f-48)/24); st.location=L0+Vector((.10*g*4,-.16*g*4,-49*g*g)); st.rotation_euler=(.6*g*2,.9*g*2,0); st.hide_render=st.location.z<-1.0
    return dict(n=66,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.cutter')+[st],mar=.03)
@ripresa
def f07_carta():
    Z=bagno_f07(((66,30,104),(0,13,20),42,9,(0,8,26)),vaso=True,tapp=True,dadi=True,sedile=True); m,_=mat('carta_t',c=(.92,.92,.90),r=.9); o=foglio_a_terra((0,0,0),34,28,0,m,3); torcia_luce((44,16,70),(0,6,18),30)
    def anim(f): t=sm(fra(f,3,28)); o.location=v3(104*(1-t),20*(1-t)**1.5,26+8*(1-t)); o.rotation_euler=(.3*(1-t),.2*(1-t),.08+.5*(1-t))
    return dict(n=36,anim=anim,camp=8,lastra=40,mobili=[o],mar=.03)
# ---------- tagliato a metà: manicotto giusto e manicotto corto ----------
def sez7(corto=False,cam=None):
    Z=importa('F07'); luce_bagno(amb=.85); og=[o for o in Z.O['vaso'] if o.type=='MESH']; [setattr(o,'hide_render',False) for o in og]; S,Y,A,B=_vaso_comune(Z,False,0.,og,('sedile',),VASO_S,14.6,'vaso'); _bordi(S,Y,A,B,[(17.2,26.8),(29.4,34.6)],14.9,True); P=S.P; ct,ce=S.ct,S.ce; [Z.mostra(i,False) for i in ('manicotto_scarico','manicotto_acqua','curva_scarico','curva_risciacquo','telaio','cassetta','cass','sportellino','telaietto','placca','tappetino')]
    ip=Canale(P,[(1.6,32,2.3,2.3),(4.4,32.7,1.9,2.2),(8.0,35.0,1.5,2.2),(12.6,36.6,1.3,2.2)],40); ip.pezzo(ce,ct,.8,nome='vaso'); S.ip=ip; ne,_=mat('man_ns',c=(.035,.035,.038),r=.45); nt=tinta_taglio('man_nt',(.075,.075,.08)); gr,_=mat('pp_gs',c=(.34,.35,.36),r=.4); gt=tinta_taglio('pp_gst',(.42,.44,.46)); bi,_=mat('pp_b',c=(.84,.84,.83),r=.35); bt=tinta_taglio('pp_bt',(.62,.64,.66))
    fine=-1.9 if corto else 5.6; S.man=Canale(P,[(fine,22,3.85,4.0),(-6.6,22,3.85,4.0)],24); S.man.pezzo(ne,nt,.40,nome='manicotto'); S.tub=Canale(P,[(-3.0,22,4.6,4.6),(-7.0,21.9,4.6,4.6),(-9.9,19.4,4.6,4.6),(-10.4,15.0,4.6,4.6),(-10.4,-2,4.6,4.6)],60); S.tub.pezzo(gr,gt,.34,nome='scarico_wc'); S.ris=Canale(P,[(3.0,32,2.1,2.1),(-3.5,32,2.1,2.1),(-7.0,33.6,2.1,2.1),(-8.0,38,2.1,2.1),(-8.0,58,2.1,2.1)],60); S.ris.pezzo(bi,bt,.28,nome='canotto_wc')
    for i,cc in (('muro_i2',(.62,.60,.56)),('pavimento',(.27,.26,.245)),('fondo_i',(.30,.20,.13))): taglia_a_meta(Z.oggetti(i),v3(0,0,0),(1,0,0),cc)
    buca(Z.oggetti('muro_i2'),[(0,22,5.1),(0,32,2.5)]); [Z.mostra(i,False) for i in ('muro_i1',)]; rin7(); cam and cam_cm(*cam); return Z,S
C7_SEZ=((132,40,24),(0,21,14),58,10,(0,22,14))
@ripresa
def f07_dentro():
    Z,S=sez7(False,C7_SEZ); S.F=Faccia(P_(S),-16,56,10,42,.05); S.zona=S.F.zona(S.c.quadri(0,.80)); S.F.mostra(S.F.livello(S.zona,26.2)); S.c.pelo(26.2,acqua_tagliata_l('acqua_pelo',.8),0,.47); return dict(n=1,anim=lambda f:None,camp=10,lastra=52,mobili=[])
def P_(S): return S.P
COR=90
def acqua_corto():
    Z,S=sez7(True); P=S.P; n=math.ceil(COR/PASSO); lo=lambda A,B: (tuple(min(A[i],B[i]) for i in range(3)),tuple(max(A[i],B[i]) for i in range(3))); A,B=lo(P(-15.2,-.4,13),P(53,41,-1.7)); fl=FX.Flusso('f07_cor',A,B,dx=.042,passi=2*n-1,assesta=6,ss=4,flip=.90,nmax=900000)
    def campo(u,v,d): d=np.abs(d); q=np.maximum(S.c.campo(u,v,d),v-39.6); [q.__setitem__(slice(None),np.maximum(q,k.campo(u,v,d))) for k in (S.man,S.tub,S.ris,S.ip)]; c1=np.minimum(np.minimum(u+4.2,-2.0-u),np.minimum(v-.05,26.5-v)); c1=np.maximum(c1,np.minimum(np.minimum(u+4.2,1.2-u),5.05-np.hypot(v-22,d))); c2=np.minimum(np.minimum(u+14.6,-2.0-u),np.minimum(v-.05,2.6-v)); return np.maximum(q,np.maximum(c1,c2))
    fl.forma(solido_taglio(P,campo)); fl.riempi(A,B,lambda b:(lambda u,v,d:(v<26.0)&(v>15)&(u>8.6))(*P.dentro(b))); fl.fonte(tuple(P(-8.0,39.8,.3)),.18,(0,0,-15.0),da=6,a=2*n-60,apre=8,agita=.02); a,b=lo(P(-15,-1,13),P(-6.0,1.2,-1.7)); fl.buco(a,b); fl.lancia(); F=Faccia(P,-16,56,-.5,42,.05); os.environ.get('SOLO') or pelli_taglio('f07_cor',F,np.maximum.reduce([F.zona(k.quadri(0,1)) for k in (S.c,S.man,S.tub,S.ris,S.ip)]+[F.zona([np.array([(-4.2,.05),(-2.0,.05),(-2.0,26.5),(-4.2,26.5)]),np.array([(-4.2,17),(1.2,17),(1.2,27),(-4.2,27)]),np.array([(-14.6,.05),(-2.0,.05),(-2.0,2.6),(-14.6,2.6)])])]))
R_ACQUA['f07_cor']=acqua_corto
@ripresa
def f07_corto():
    Z,S=sez7(True,((132,38,22),(0,19.5,14),56,10,(0,20,14))); B_=acqua_tagliata_l('acqua_vista',1.5,(.05,.24,.50),(.48,.70,.86)); w=AcquaT('f07_cor',Faccia(S.P,-16,56,-.5,42,.05,B_),acqua_tagliata_l('acqua_vista_d',1.2,(.05,.24,.50),(.48,.70,.86))); n=math.ceil(COR/PASSO)
    def anim(f): w.posa(min(round(f/PASSO),n-1))
    return dict(n=COR,anim=anim,camp=8,lastra=36,mobili=[w.F.o,w.w.o],bordo=(.0,1,.0,1),mar=.01)
