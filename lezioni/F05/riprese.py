
exec(compile(open('/home/claude/corso/lezioni/F04/riprese.py').read(),'/home/claude/corso/lezioni/F04/riprese.py','exec'),globals())
NF.update({'t.vite_sx':'vite_wc','t.vite_dx':'vite_wc','t.tassello_sx':'tassello','t.tassello_dx':'tassello','t.foro_sx':'foro','t.foro_dx':'foro','t.sporco':'sporco','t.silicone':'silicone'})
def bagno_f05(cam=None,sedile=True,amb=.85):
    Z=importa('F04',togli=('cas','telo'),nomi=NF); luce_bagno(amb=amb); 
    if not sedile: Z.mostra('t.sedile',False)
    if cam: cam_cm(*cam)
    return Z
C5_LATO=((84,88,98),(5,9,25),50,9,(8,4,26)); C5_DIETRO=((74,70,30),(8,5,10.5),58,8,(10,2,11)); C5_ALTO=((34,118,130),(0,18,34),42,9,(0,20,40)); C5_VITE=((52,30,66),(10,5,41),62,7,(11,4,40)); C5_TUBO=((26,40,66),(0,19.5,4),46,8,(0,18,5))
VIA5=58.
def muovi_vaso(Z,dy=0,dz=0,con_sedile=True): Z.muovi('t.vaso',su=(0,dy,dz)); con_sedile and Z.muovi('t.sedile',su=(0,dy,dz))
@ripresa
def f05_esce():
    Z=bagno_f05(C5_LATO); P1=Pozza((8,.02,22),3,forma=(1.15,1.25,.35))
    def anim(f): t=max(0,f-6)/66; P1.posa(21*min(1,t)**.55 if t>0 else 0)
    return dict(n=72,anim=anim,camp=8,lastra=40,mobili=[P1.o],mar=.02)
@ripresa
def f05_balla():
    Z=bagno_f05(C5_LATO); N_=30; O=Z.oggetti('t.vaso','t.sedile')
    def anim(f):
        a=math.radians(1.5)*math.sin(2*math.pi*f/N_); px=11.0 if a<0 else -11.0; R=Matrix.Translation((px,0,34))@Matrix.Rotation(a,4,'Z')@Matrix.Translation((-px,0,-34)); Z.metti('t.vaso',R@Z.MW['t.vaso']); Z.metti('t.sedile',R@Z.MW['t.sedile'])
    return dict(n=N_,anim=anim,camp=8,lastra=40,mobili=O,mar=.02)
DEN=100
def sez_perde(cam=None):
    Z,S=bagno_f04('taglio',cam); S.fes=Canale(S.P,[(3.4,13.6,.55,3.2),(3.6,8,.60,3.4),(4.4,1.4,.9,4.0)],30); S.ter=Canale(S.P,[(-1.0,.9,.9,14.),(60.0,.9,.9,14.)],30); return Z,S
def acqua_denf():
    Z,S=sez_perde(); acqua_vaso(S); P=S.P; n=math.ceil(DEN/PASSO); A,B=lohi(P(-15.9,-.4,14.5),P(63,41,-1.7)); fl=FX.Flusso('f05_den',A,B,dx=.042,passi=2*n-1,assesta=6,ss=4,flip=.90,nmax=900000); ip=Canale(P,[(-15.0,34,1.95,1.95),(3.0,34,1.95,1.95),(12,34,2.1,2.3),(18.2,34.6,2.0,2.2),(23.6,36.0,1.6,2.2)],60)
    def campo(u,v,d): q=campo_vaso(S,u,v,d); d=np.abs(d); [q.__setitem__(slice(None),np.maximum(q,k.campo(u,v,d))) for k in (ip,S.fes)]; return np.maximum(q,np.where((v<3.0)&(u>-2)&(u<62),v-.05,-.8))
    fl.forma(solido_taglio(P,campo)); fl.riempi(A,B,lambda b: (lambda u,v,d:(v<23.2)&(v>12)&(u>18.6))(*P.dentro(b))); fl.fonte(tuple(P(-13.5,34,.3)),.17,(0,-15.0,0),da=6,a=2*n-70,apre=8,agita=.02); a,b=lohi(P(-15.9,10,16),P(-13.2,26,-1)); fl.buco(a,b); fl.lancia(); F=faccia5(S); os.environ.get('SOLO') or pelli_taglio('f05_den',F,np.maximum.reduce([F.zona(k.quadri(0,1)) for k in (S.c,S.man,S.tub,ip,S.fes)]+[F.zona([np.array([(-2,.05),(62,.05),(62,3),(-2,3)])])]))
def lohi(A,B): return tuple(min(A[i],B[i]) for i in range(3)),tuple(max(A[i],B[i]) for i in range(3))
def faccia5(S): return Faccia(S.P,-16,64,-.5,42,.05,acqua_tagliata_l('acqua_vista',1.5,(.05,.24,.50),(.48,.70,.86)))
R_ACQUA['f05_den']=acqua_denf
@ripresa
def f05_dentro():
    Z,S=sez_perde(((150,40,26),(0,21.5,24),60,10,(0,20,20))); w=AcquaT('f05_den',faccia5(S),acqua_tagliata_l('acqua_vista_d',1.2,(.05,.24,.50),(.48,.70,.86))); n=math.ceil(DEN/PASSO)
    def anim(f): w.posa(min(round(f/PASSO),n-1))
    return dict(n=min(DEN,58),anim=anim,camp=8,lastra=36,mobili=[w.F.o,w.w.o],bordo=(.0,1,.0,1),mar=.01)
@ripresa
def f05_carta():
    Z=bagno_f05(((56,64,104),(0,8,32),42,9,(4,4,34))); m,_=mat('carta_t',c=(.92,.92,.90),r=.9); L=[((17,.0,24),22,26,8),((14,.0,50),24,20,-38),((-15,0,46),24,22,40)]; DA=[(95,16,4),(46,22,74),(-95,18,16)]; O=[foglio_a_terra((0,0,0),w,h,0,m,i+1) for i,(c,w,h,g) in enumerate(L)]
    def anim(f):
        for i,(o,(c,w,h,g)) in enumerate(zip(O,L)): t=sm(fra(f,2+i*9,24+i*9)); o.location=v3(c[0]+DA[i][0]*(1-t),DA[i][1]*(1-t)**1.4+c[1],c[2]+DA[i][2]*(1-t)); o.rotation_euler=(.35*(1-t),.2*(1-t),math.radians(g+30*(1-t)))
    return dict(n=46,anim=anim,camp=8,lastra=40,mobili=O,mar=.03)
@ripresa
def f05_bagna():
    Z=bagno_f05(C5_DIETRO); C=CartaBagna((8.5,.1,11.5)); O=[foglio_a_terra((17,0,24),22,26,8,C.m,1)]
    def anim(f): C.metti(max(0,f-10)*.24)
    return dict(n=56,anim=anim,camp=8,lastra=40,mobili=O,mar=.02)
@ripresa
def f05_spugna():
    Z,S=bagno_f04('intero',C_ALTO4); am=acqua(sporca=.12,nome='acqua_v'); w=pelo_dentro(Z,[S.dentro],(0,23.2,36),am); A_,c=attrezzo('spugna')
    def anim(f):
        k=min(1,int(f//34)); u=f-k*34; g=sm(fra(u,2,13)); s=sm(fra(u,18,32)); y=mix(23.2,17.6,min(1,max(0,(k+sm(fra(u,12,20)))/2))); pelo_dentro(Z,[S.dentro],(0,y,35-(23.2-y)*.45),am,vecchio=w); c.matrix_basis=W0@Matrix.Translation((4+44*(1-g)+50*s,mix(96,y+1.2,g)+74*s,38+10*(1-g)+10*s))@Matrix.Rotation(.5,4,'Y')
    return dict(n=68,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.spugna')+[w],mar=.03)
def chiave_su(c,p,asse,giro,d=0.,rot0=0.):
    a=(v3(*asse)-v3(0,0,0)).normalized(); q=Vector((0,0,1)).rotation_difference(a); c.matrix_world=Matrix.Translation(v3(*(Vector(p)+Vector(asse).normalized()*d)))@q.to_matrix().to_4x4()@Matrix.Rotation(rot0+giro,4,'Z')@Matrix.Scale(K,4)@Matrix.Rotation(math.radians(90),4,'X')
def _vite(lato=1,al_contrario=False,n=66):
    Z=bagno_f05(C5_VITE); i='t.vite_dx'; ax=(1,.5,0); p=(10.2,4.9,40); A_,c=attrezzo('cacciavite_croce')
    def anim(f):
        g=min(1,max(0,fra(f,14,48))); e=sm(fra(f,2,12)); u=sm(fra(f,50,62)); chiave_su(c,(8.3,3.75,40),ax,-g*4*2*math.pi,1.9+1.6*g+(1-e)*26+u*26); Z.muovi(i,giri=4*g,lungo=1.6*g,su=(23.3*u,11.6*u,0))
    return dict(n=n,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.cacciavite_croce')+Z.oggetti(i),mar=.03)
@ripresa
def f05_vite(): return _vite()
@ripresa
def f05_sedile():
    Z=bagno_f05(C5_ALTO)
    def anim(f): s=sm(fra(f,3,30)); Z.muovi('t.sedile',su=(88*s,26*math.sin(s*math.pi*.5),6*s),asse=(0,0,1),ang=-.35*s)
    return dict(n=36,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('t.sedile'),mar=.03)
def base_vaso(Z,y=.55,da=-140,a=140,n=70): return contorno(bvh_di(Z.O['t.vaso']),y,(0,34),da,a,n)
def silicone_m(): m,_=mat('silicone_b',c=(.86,.86,.84),r=.28,sss=.3,coat=.3); return m
@ripresa
def f05_taglia():
    Z=bagno_f05(((48,54,104),(3,6,40),46,8,(6,2,44))); L=base_vaso(Z,.5); g=Rivolo([(x,.35,z) for x,_,z,_ in L],bvh_di(Z.O['t.vaso']),.55,.42,m=silicone_m(),onde=.25,nome='silicone',verso=(0,40,120)); A_,c=attrezzo('cutter'); q=[(x,z,a) for x,_,z,a in L if a>=-20]
    def anim(f): t=fra(min(62,max(8,f)),8,62); i=(len(q)-1)*(1-t); k=int(i); r=i-k; x,z,a=[mix(q[k][j],q[min(len(q)-1,k+1)][j],r) for j in range(3)]; e=sm(fra(f,1,8)); u=sm(fra(f,63,74)); an=math.radians(a); d=(math.sin(an),math.cos(an)); h=34*(1-e)+40*u; c.matrix_basis=W0@Matrix.Translation((x+d[0]*(.3+h),.45+h*.6,z+d[1]*(.3+h)))@Matrix.Rotation(an,4,'Y')@Matrix.Rotation(math.radians(58),4,'X')
    return dict(n=76,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.cutter'),mar=.03)
@ripresa
def f05_tira():
    Z=bagno_f05(((64,92,150),(0,20,34),40,10,(0,20,34)),sedile=False); cartone5(0,36+VIA5); Z.mostra('t.vite_sx',False); Z.mostra('t.vite_dx',False)
    def anim(f): s=sm(fra(f,3,50)); muovi_vaso(Z,1.4*math.sin(math.pi*min(1,s*1.4)) if s<.72 else .0,VIA5*s,False)
    return dict(n=56,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('t.vaso'),mar=.03)
def al_tubo(cam=C5_TUBO,vecchia=True):
    Z=bagno_f05(cam,sedile=False); [Z.mostra(i,False) for i in ('t.vaso','t.vite_sx','t.vite_dx')]
    if vecchia: g=gomma_v5(); [setattr(s,'material',g) for o in Z.oggetti('t.guarn') for s in o.material_slots]
    return Z
def gomma_v5():
    m,n=mat('gomma_v5',c=(.09,.085,.08),r=.8); tc=n('ShaderNodeTexCoord'); v=n('ShaderNodeTexVoronoi',{'Vector':tc.outputs['Object'],'Scale':5.0},feature='DISTANCE_TO_EDGE'); r=n('ShaderNodeMapRange',{'Value':v.outputs[0],'From Min':0.,'From Max':.05}); b=n('ShaderNodeBump',{'Height':r.outputs[0],'Strength':.5,'Distance':.015}); n.su('Normal',b.outputs[0]); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':3.0,'Detail':6.0}); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.42; e[0].color=(.045,.043,.04,1); e[1].position=.70; e[1].color=(.15,.135,.115,1); n.su('Base Color',c.outputs[0]); return m
@ripresa
def f05_guarn():
    Z=al_tubo()
    def anim(f): s=sm(fra(f,4,26)); u=sm(fra(f,22,44)); Z.muovi('t.guarn',su=(48*u,3*math.sin(math.pi*min(1,s))-5*u,11*s+24*u),asse=(0,1,0),ang=.8*u)
    return dict(n=48,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('t.guarn'),mar=.03)
@ripresa
def f05_confronto():
    luce_stanza('apartment',330,.75,[('finestra',(-9,-5,11),(0,0,.6),(6,6),1300,(1,.985,.96)),('riempi',(9,-9,8),(0,0,.6),(6,6),380,(.97,.98,1)),('dietro',(0,9,7),(0,0,.6),(8,2),420,(1,.97,.93))]); banco5(); g=gomma_v5()
    for x,v,n_ in ((-9,1,'manicotto_vecchio'),(9,0,'manicotto_nuovo')):
        Z=importa('F04',solo=('t.guarn',)); Z.metti('t.guarn',Matrix.Translation((x,5.6,2))@Matrix.Rotation(math.radians(28 if v else -28),4,'Y')@Matrix.Translation((0,-18,-7))@Z.MW['t.guarn']); [o.__setitem__('nome',n_) for o in Z.oggetti('t.guarn')]
        if v: [setattr(s,'material',g) for o in Z.oggetti('t.guarn') for s in o.material_slots]
    cam_cm((4,30,62),(0,5,1),58,9,(0,5,4)); return dict(n=1,anim=lambda f:None,camp=10,lastra=52,mobili=[])
def banco5():
    m,_=mat('panno_b',c=(.16,.20,.24),r=.95); tc=_('ShaderNodeTexCoord'); t=_('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':60.0,'Detail':3.0}); b=_('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.02}); _.su('Normal',b.outputs[0]); o=scatola('panno_banco',v3(0,-.5,0),(12,10,.1),m,.02); o['nome']='panno'; return o
def straccio5():
    m,n=mat('straccio5',c=(.36,.47,.60),r=.97); tc=n('ShaderNodeTexCoord'); no=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':22.,'Detail':6.}); wv=n('ShaderNodeTexWave',{'Vector':tc.outputs['Object'],'Scale':16.}); b=n('ShaderNodeBump',{'Height':no.outputs[0],'Strength':.45,'Distance':.02}); b2=n('ShaderNodeBump',{'Height':wv.outputs[1],'Normal':b.outputs[0],'Strength':.12,'Distance':.01}); n.su('Normal',b2.outputs[0]); from mathutils import noise as NZ
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=6,radius=1.)
    for v in bm.verts:
        p=v.co.copy(); q=p*1.7+Vector((3.1,1.7,.4)); w=NZ.noise(q)*.9+NZ.noise(q*2.3)*.5; f_=abs(math.sin((p.x*2.1+w*2.4+p.z*1.3)*3.0)); k=1+.13*(f_-.6)+.05*NZ.noise(p*7.); rr=math.hypot(p.x,p.z)*k; lim=.985; g=min(1,lim/max(rr,1e-6)); v.co=Vector((p.x*k*g*4.85*K,p.y*k*3.1*K,p.z*k*g*4.85*K))
    me=bpy.data.meshes.new('palla5'); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); pa=bpy.data.objects.new('palla5',me); bpy.context.scene.collection.objects.link(pa); pa.location=v3(0,18,4.3)
    L=curva([Vector(q) for q in ((.4,18.4,5.4),(.8,19.4,8.6),(1.2,18.9,11.4),(1.5,16.2,13.2),(1.7,12.6,13.5))],.35,1.8); nv,nu=len(L),44; V=[]
    for j,c in enumerate(L):
        t=j/(nv-1); a=(L[min(nv-1,j+1)]-L[max(0,j-1)]).normalized(); la=Vector((1,0,.10)); la=(la-a*la.dot(a)).normalized(); no_=a.cross(la); w=mix(1.7,2.7,sm(min(1,t*1.6)))
        for i in range(nu): u=2*i/(nu-1)-1; h=.42*math.sin(u*7.5+.8*math.sin(t*4))*(1-.25*t)+.16*math.sin(u*15+2.+t*3); V.append(tuple(v3(*(c+la*(u*w)+no_*h+a*(.25*math.sin(u*5+1)*t)))))
    F=[(j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)]; co=oggetto('lembo5',V,F,m); s_=co.modifiers.new('s','SOLIDIFY'); s_.thickness=.014; O=[pa,co]; [o.__setitem__('nome','straccio') for o in O]; g=gruppo(O)
    def posa(s): g.matrix_world=Matrix.Translation(v3(12*s,-7*s,30*s)-v3(0,0,0)); [setattr(o,'hide_render',bool(s>.995)) for o in O]
    return O,posa
@ripresa
def f05_straccio():
    Z=al_tubo(); Z.mostra('t.guarn',False); O,po=straccio5()
    def anim(f): po(1-sm(fra(f,3,34)))
    return dict(n=46,anim=anim,camp=8,lastra=40,mobili=O,mar=.03)
@ripresa
def f05_pulisci():
    Z=al_tubo(); Z.mostra('t.guarn',False); straccio5()[1](0); K_=Croste([(x,y,6.55+.05*math.sin(i)) for i,(x,y,_z) in enumerate(giro_punti((0,18,6.6),4.9,5.9,210,4,'z'))],(.14,.42),5,nome='sporco',colore=(.52,.46,.36)); A_,c=attrezzo('spatola')
    def anim(f): a=max(0,f-10)*.155-1.2; e=sm(fra(f,2,10)); u=sm(fra(f,58,68)); d=(1-e)*36+u*40; x,y=5.5*math.cos(a),18+5.5*math.sin(a); c.matrix_basis=W0@Matrix.Translation((x+d*1.2,y+d*.15,7.0+d*.5))@Matrix.Rotation(a-math.pi/2,4,'Z')@Matrix.Rotation(math.radians(62),4,'X'); K_.metti(1-fra(min(58,max(12,f)),12,58))
    return dict(n=72,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.spatola')+K_.oggetti,mar=.03)
@ripresa
def f05_nuova():
    Z=al_tubo(vecchia=False)
    def anim(f): s=1-sm(fra(f,4,46)); s2=1-sm(fra(f,4,20)); Z.muovi('t.guarn',su=(0,-.25*s2,6.6*s),asse=(1,0,0),ang=.10*s2)
    return dict(n=52,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('t.guarn'),mar=.03)
@ripresa
def f05_canotto():
    Z=al_tubo(((26,54,62),(0,31,3),48,8,(0,33,5)),vecchia=False)
    def anim(f): s=1-sm(fra(f,4,40)); s2=1-sm(fra(f,4,16)); Z.muovi('t.canotto',su=(0,-.15*s2,6.2*s),asse=(1,0,0),ang=.07*s2)
    return dict(n=46,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('t.canotto'),mar=.03)
@ripresa
def f05_silicone():
    Z=bagno_f05(((48,54,104),(3,6,40),46,8,(6,2,44))); L=base_vaso(Z,.5,-118,118,64); g=Rivolo([(x,.35,z) for x,_,z,_ in L[::-1]],bvh_di(Z.O['t.vaso']),.55,.42,m=silicone_m(),onde=.0,nome='silicone',verso=(0,40,120)); A_,c=attrezzo('pistola_silicone'); q=[(x,z,a) for x,_,z,a in L[::-1]]
    def anim(f):
        t=fra(min(82,max(8,f)),8,82)*.93; g.posa(0,max(.0,t)); i=(len(q)-1)*t; k=int(i); r=i-k; x,z,a=[mix(q[k][j],q[min(len(q)-1,k+1)][j],r) for j in range(3)]; e=sm(fra(f,1,8)); u=sm(fra(f,83,94)); an=math.radians(a); d=(math.sin(an),math.cos(an)); h=36*(1-e)+40*u; c.matrix_basis=W0@Matrix.Translation((x+d[0]*(.5+h),.7+h*.6,z+d[1]*(.5+h)))@Matrix.Rotation(an+.5,4,'Y')@Matrix.Rotation(math.radians(48),4,'X')
    return dict(n=96,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.pistola_silicone')+[g.o],mar=.03)
@ripresa
def f05_retro():
    Z=bagno_f05(C5_DIETRO); L=base_vaso(Z,.5,-118,118,64); g=Rivolo([(x,.35,z) for x,_,z,_ in L[::-1]],bvh_di(Z.O['t.vaso']),.55,.42,m=silicone_m(),onde=.0,nome='silicone',verso=(0,40,120)); g.posa(0,1.); return dict(n=1,anim=lambda f:None,camp=10,lastra=48,mobili=[])
# ---------- F06: si monta un vaso nuovo ----------
def bagno_f06(cam=None,vaso=False,man=True,can=True,amb=.85):
    Z=importa('F04',togli=('cas','telo'),nomi=NF); luce_bagno(amb=amb); [Z.mostra(i,False) for i in ('t.sedile','t.vite_sx','t.vite_dx')]
    if not vaso: Z.mostra('t.vaso',False)
    if not man: Z.mostra('t.guarn',False)
    if not can: Z.mostra('t.canotto',False)
    if cam: cam_cm(*cam)
    return Z
C6_MURO=((38,44,92),(0,15,4),46,9,(0,16,5)); C6_PAV=((34,72,104),(0,3,36),46,9,(0,1,38)); C6_TUTTO=((70,96,150),(0,18,30),40,10,(0,18,36))
@ripresa
def f06_misura():
    Z=bagno_f06(((44,34,84),(4,14,4),50,9,(3,14,5)),man=False); A_,c=attrezzo('metro')
    def anim(f): e=sm(fra(f,2,28)); c.matrix_basis=W0@Matrix.Translation((8.6+50*(1-e),.4,7.6+16*(1-e)))@Matrix.Rotation(math.radians(-90),4,'X')@Matrix.Rotation(math.radians(180),4,'Z')
    return dict(n=36,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.metro'),mar=.03)
@ripresa
def f06_canotto():
    Z=bagno_f06(((26,54,62),(0,31,3),48,8,(0,33,5)))
    def anim(f): s=1-sm(fra(f,4,40)); s2=1-sm(fra(f,4,16)); Z.muovi('t.canotto',su=(0,-.15*s2,6.2*s),asse=(1,0,0),ang=.07*s2)
    return dict(n=46,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('t.canotto'),mar=.03)
def cartone5(x,z,lx=74,lz=60):
    m,n=mat('cartone5',c=(.46,.32,.19),r=.95); tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave',{'Vector':tc.outputs['Object'],'Scale':2.2,'Distortion':.4}); b=n('ShaderNodeBump',{'Height':w.outputs[1],'Strength':.12,'Distance':.02}); n.su('Normal',b.outputs[0]); o=scatola('cartone',v3(x,.28,z),(lx*K,lz*K,.045),m,.006); o.rotation_euler=(0,0,.10); o['nome']='cartone'; return o
@ripresa
def f06_secco():
    Z=bagno_f06(C6_TUTTO,vaso=True); cartone5(0,36+VIA5)
    def anim(f): s=1-sm(fra(f,3,50)); Z.muovi('t.vaso',su=(0,1.6*math.sin(math.pi*min(1,(1-s)*1.3)) if s>.23 else 0,VIA5*s))
    return dict(n=56,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('t.vaso'),mar=.03)
@ripresa
def f06_livella():
    Z=bagno_f06(((36,86,118),(0,36,38),50,9,(0,41,44)),vaso=True); A_,c=attrezzo('livella')
    def anim(f): e=sm(fra(f,2,14)); g=sm(fra(f,32,46)); c.matrix_basis=W0@Matrix.Translation((0,40.5+42*(1-e)+5*math.sin(math.pi*g),mix(46,40,g)))@Matrix.Rotation(math.radians(90*g),4,'Y')
    return dict(n=54,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.livella'),mar=.03)
@ripresa
def f06_spessori():
    Z=bagno_f06(((34,26,104),(3,4,50),56,9,(4,1,56)),vaso=True); L=base_vaso(Z,.6,-128,128,90); m,_=mat('plastica_sp',c=(.04,.20,.60),r=.38,coat=.2); P=[min(L,key=lambda q: abs(q[3]-a)) for a in (24,64)]; O=[]
    for x,_y,z,a in P:
        V=[(sx*1.4*K,-.6*K,0) for sx in (-1,1)]+[(sx*1.4*K,4.4*K,0) for sx in (-1,1)]+[(sx*1.4*K,-.6*K,.85*K) for sx in (-1,1)]+[(sx*1.4*K,4.4*K,.06*K) for sx in (-1,1)]; o=oggetto('spessore',V,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,False); b=o.modifiers.new('b','BEVEL'); b.width=.012; b.segments=2; o['nome']='spessori'; O.append(o)
    def anim(f):
        k=[sm(fra(f,26+i*16,42+i*16)) for i in (0,1)]; an=1.1*math.sin(f*.42)*(1-sm(fra(f,20,28))); Z.muovi('t.vaso',su=(0,.28,0),asse=(0,0,1),perno=(0,0,40),ang=math.radians(an))
        for o,(x,_y,z,a),t in zip(O,P,k): r=math.radians(a); d=(math.sin(r),math.cos(r)); h=2.6+17*(1-t); o.matrix_world=Matrix.Translation(v3(x+d[0]*h,.0,z+d[1]*h))@Matrix.Rotation(r,4,'Z'); o.hide_render=bool(t<.004)
    return dict(n=70,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('t.vaso')+O,mar=.03)
@ripresa
def f06_segna():
    Z=bagno_f06(((48,60,110),(2,3,38),46,9,(6,1,44)),vaso=True); L=base_vaso(Z,.6,-128,128,70); m,_=mat('grafite',c=(.05,.05,.06),r=.6); g=Rivolo([(x+.35*math.sin(math.radians(a)),.06,z+.35*math.cos(math.radians(a))) for x,_,z,a in L[::-1]],None,.16,.03,m=m,onde=0,nome='segno',norm=(0,1,0)); A_,c=attrezzo('matita'); q=[(x+.35*math.sin(math.radians(a)),z+.35*math.cos(math.radians(a)),a) for x,_,z,a in L[::-1]]
    def anim(f): t=fra(min(66,max(8,f)),8,66); g.posa(0,max(.02,t)); i=(len(q)-1)*t; k=int(i); r=i-k; x,z,a=[mix(q[k][j],q[min(len(q)-1,k+1)][j],r) for j in range(3)]; e=sm(fra(f,1,8)); u=sm(fra(f,67,76)); an=math.radians(a); d=(math.sin(an),math.cos(an)); h=34*(1-e)+40*u; c.matrix_basis=W0@Matrix.Translation((x+d[0]*h,.1+h*.7,z+d[1]*h))@Matrix.Rotation(an,4,'Y')@Matrix.Rotation(math.radians(38),4,'X')
    return dict(n=78,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.matita')+[g.o],mar=.03)
def contorno_segnato(Z):
    Z.mostra('t.vaso'); L=base_vaso(Z,.6,-128,128,70); Z.mostra('t.vaso',False); m,_=mat('grafite',c=(.05,.05,.06),r=.6); g=Rivolo([(x+.35*math.sin(math.radians(a)),.06,z+.35*math.cos(math.radians(a))) for x,_,z,a in L[::-1]],None,.16,.03,m=m,onde=0,nome='segno',norm=(0,1,0)); g.posa(0,1.); O=[g.o]
    for x in (-10.8,10.8):
        for a in (0,90): o=scatola('croce',v3(x,.05,40),(.20,.016,.006),m); o.rotation_euler=(0,0,math.radians(a)); o['nome']='foro'; O.append(o)
    return O
class Buco_:
    def __init__(s,x,z,r=.5): m,_=mat('buio_f',c=(.012,.011,.01),r=1.); V,F=tornio([(.001,.0),(r*K,.0)],32); s.o=oggetto('buco_f',V,F,m); s.o.location=v3(x,.075,z); s.o['nome']='foro'; me,_=mat('polvere_f',c=(.55,.52,.47),r=1.); s.P=[]; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1); q=bpy.data.meshes.new('pf'); bm.to_mesh(q); bm.free(); q.materials.append(me)
    def polvere(s,n=130,x=0,z=0,seme=3):
        rg=np.random.default_rng(seme); q=bpy.data.meshes['pf']; O=[]
        for i in range(n): a=rg.uniform(0,6.28); r=.55+abs(rg.normal())*1.5; o=bpy.data.objects.new('polvere',q); k=rg.uniform(.006,.022); o.scale=(k,k,k*.6); o.location=v3(x+r*math.cos(a),.07,z+r*math.sin(a)); o['nome']='polvere'; bpy.context.scene.collection.objects.link(o); O.append((o,rg.uniform(.05,1)))
        return O
@ripresa
def f06_fora():
    Z=bagno_f06(((54,58,96),(7,8,40),46,8,(10.8,2,40))); contorno_segnato(Z); B=Buco_(10.8,40); D=B.polvere(170,10.8,40); A_,c=attrezzo('tassellatore'); O=A_.oggetti('a.tassellatore')
    def anim(f):
        e=sm(fra(f,2,14)); g=fra(min(58,max(16,f)),16,58); u=sm(fra(f,62,76)); y=.3+22*(1-e)-4.6*g+(26+4.6)*u; j=.05*math.sin(f*3.1)*(1 if 16<f<58 else 0); c.matrix_basis=W0@Matrix.Translation((10.8+j+10*u,y,40+j*.6))@Matrix.Rotation(math.radians(180),4,'Y'); B.o.scale=(1,1,1) if f>18 else (.01,.01,.01)
        for o,t in D: o.hide_render=bool(t>g*1.02 or f<17)
    return dict(n=80,anim=anim,camp=8,lastra=40,mobili=O+[B.o]+[o for o,_ in D],mar=.02)
@ripresa
def f06_aspira():
    Z=bagno_f06(((36,40,78),(9,1.6,40),62,8,(10.8,.5,40))); contorno_segnato(Z); B=Buco_(10.8,40,.52); B2=Buco_(-10.8,40,.52); D=B.polvere(230,10.8,40); A_,c=attrezzo('aspiraliquidi'); [setattr(o,'hide_render',True) for o in A_.oggetti('a.aspiraliquidi') if o.name=='a_aspiraliquidi']; Q=[o for o in A_.oggetti('a.aspiraliquidi') if not o.hide_render]
    def anim(f):
        e=sm(fra(f,2,16)); u=sm(fra(f,56,68)); q=1-e+u; w=e*(1-u); c.matrix_basis=W0@Matrix.Translation((10.9+1.3*math.sin(f*.24)*w+7*q,-5.1+46*q,39.6+1.0*math.cos(f*.19)*w))@Matrix.Rotation(math.radians(88),4,'Y')@Matrix.Rotation(math.radians(-14),4,'X'); g=fra(min(54,max(17,f)),17,54)
        for o,t in D: o.hide_render=bool(t<g*1.05)
    return dict(n=72,anim=anim,camp=8,lastra=40,mobili=Q+[o for o,_ in D],mar=.02)
@ripresa
def f06_tassello():
    Z=bagno_f06(((36,40,78),(9,1.6,40),62,8,(10.8,.5,40))); contorno_segnato(Z); B=Buco_(10.8,40,.52); B2=Buco_(-10.8,40,.52); m,_=mat('nylon',c=(.50,.52,.55),r=.45); V,F=tornio([(.001,-.40),(.036,-.40),(.044,-.30),(.046,-.02),(.064,-.02),(.064,.0),(.030,.0),(.028,-.30),(.001,-.30)],32); L=[]
    for x in (10.8,-10.8): o=oggetto('tass',V,F,m); o['nome']='tassello'; L.append((o,x))
    def anim(f):
        for i,(o,x) in enumerate(L): t=sm(fra(f,3+i*24,25+i*24)); o.location=v3(x+7*(1-min(1,t*1.8)),.13+30*(1-t),40+3*(1-min(1,t*1.8)))
    return dict(n=54,anim=anim,camp=8,lastra=44,mobili=[o for o,_ in L],mar=.03)
@ripresa
def f06_pannelli():
    Z=bagno_f06(((52,54,150),(8,-1,58),50,10,(8,-2,64))); taglia_a_meta(Z.oggetti('pavimento'),v3(0,0,62),(0,-1,0),(.36,.34,.31)); mi,n=mat('isolante',c=(.30,.52,.70),r=.75); pr,_=mat('pex',c=(.62,.05,.04),r=.30,coat=.3); nm(scatola('isol',v3(4,-8.0,72),(22,9,.4),mi,.02),'isolante')
    for i in range(9): x=-60+i*16; t=tubo([tuple(v3(x,-5.05,40)),tuple(v3(x,-5.05,116))],.09,18,pr,'pex'); t['nome']='tubo_pannelli'
    for i in range(-14,15): 
        for z in (68,76,84,92,100): V,F=tornio([(.001,.10),(.12,.10),(.15,.0)],16); o=oggetto('bugna',V,F,mi); o.location=v3(4+i*8,-6.0,z); o['nome']='isolante'
    A_,c=attrezzo('tassellatore'); c.matrix_basis=W0@Matrix.Translation((20,.2,55))@Matrix.Rotation(math.radians(180),4,'Y'); return dict(n=1,anim=lambda f:None,camp=10,lastra=48,mobili=[])
@ripresa
def f06_viti():
    Z=bagno_f05(C5_VITE,sedile=False); ax=(1,.5,0); A_,c=attrezzo('cacciavite_croce')
    def anim(f): g=1-min(1,max(0,fra(f,14,52))); e=sm(fra(f,2,12)); u=sm(fra(f,54,66)); chiave_su(c,(8.3,3.75,40),ax,-g*4*2*math.pi,1.9+1.6*g+(1-e)*26+u*26); Z.muovi('t.vite_dx',giri=4*g,lungo=1.6*g)
    return dict(n=68,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.cacciavite_croce')+Z.oggetti('t.vite_dx'),mar=.03)
@ripresa
def f05_intero(): bagno_f05(((150,40,26),(0,21.5,24),60,10,(0,20,20))); return dict(n=1,anim=lambda f:None,camp=10,lastra=44)
