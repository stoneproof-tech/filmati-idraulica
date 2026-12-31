
exec(compile(open('/home/claude/corso/lezioni/E02/riprese.py').read(),'/home/claude/corso/lezioni/E02/riprese.py','exec'),globals())
R9=2.35; T9=.18
C9=((0,11,98),(0,.6,0),76,11,(0,0,0)); C9L=((0,11,98),(0,.6,0),52,11,(0,0,0))
def filo_piano(P,x0,x1,y,d=-3.2):
    m,n=mat('filo_p',c=(.80,.05,.03),r=.5); n.su('Emission Color',(.8,.05,.03,1)); n.b.inputs['Emission Strength'].default_value=.25; o=tubo([P(x0,y,d),P(x1,y,d)],.010,8,m,'filo_piano'); o['nome']='filo_piano'; return o
def tubo9(pend,cam=C9):
    from types import SimpleNamespace; S=SimpleNamespace(); luce_stanza('apartment',330,.95,[('finestra',(-9,-11,13),(0,0,0),(7,7),1700,(1,.985,.96)),('riempi',(10,-11,9),(0,0,0),(7,7),700,(.97,.98,1))]); m,_=mat('retro_s',c=(.62,.60,.57),r=.85); nm(scatola('retro',(0,4.4,0),(60,.2,40),m),'stanza'); cam_cm(*cam); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); a,b=pvc_grigio(); h=pend*.46; S.c=Canale(P,[(-46,h,R9,R9),(-20,h*20/46,R9,R9),(20,-h*20/46,R9,R9),(46,-h,R9,R9)],120); S.c.pezzo(a,b,T9,nome='scarico',fuori_m=a); S.h=h; S.filo=filo_piano(P,-21.5,24,pend*.215+R9+T9+.35) if cam is C9 else None; S.F=Faccia(P,-47,47,-14,14,.06); S.z=S.F.zona(S.c.quadri(0,1)); rg=np.random.default_rng(4); me,_=mat('avanzi9',c=(.30,.17,.07),r=.6); S.av=[]
    for i in range(16): g=grumo(rg.uniform(.045,.080),i*1.3,'avanzi'); g.data.materials[0]=me; g.hide_render=False; S.av.append((g,rg.uniform(0,1),rg.uniform(.4,1.7)))
    return S
def posto9(S,o,u,d=1.,alto=0.): k=(u+46)/92; k=min(.995,max(.005,k)); o.location=S.c.in_(k,-R9+.45+alto,d)[0]
N9=108; AC9={'e09_piana':(-.6,16),'e09_giusta':(2.0,16),'e09_forte':(19.,13)}
def acqua9(nome):
    pend,v0=AC9[nome]; S=tubo9(pend); P=S.P; n=math.ceil(N9/PASSO); h=abs(S.h)+R9+.4; a,b=P(-45.4,-h,R9+.4),P(46.8,h,-1.5); lo=tuple(min(a[i],b[i]) for i in range(3)); hi=tuple(max(a[i],b[i]) for i in range(3)); fl=FX.Flusso(nome,lo,hi,dx=.042,passi=2*n-1,assesta=1,ss=5,flip=.92,ade=40.,nmax=900000); fl.forma(solido_taglio(P,lambda u,v,d: S.c.campo(u,v,np.abs(d)))); fl.fonte(tuple(P(-43.5,S.h-.3,.5)),.15,(v0*.9,0,-.4),da=6,a=2*40/PASSO,apre=8,agita=.06); a,b=P(44.6,-20,4),P(47,20,-3); fl.buco(tuple(min(a[i],b[i]) for i in range(3)),tuple(max(a[i],b[i]) for i in range(3))); fl.lancia(); os.environ.get('SOLO') or pelli_taglio(nome,S.F,S.z)
for _k in AC9: R_ACQUA[_k]=(lambda k: (lambda: acqua9(k)))(_k)
def corsa9(nome,avanzi):
    def r():
        S=tubo9(AC9[nome][0]); w=AcquaT(nome,S.F); n=math.ceil(N9/PASSO)
        def anim(f): w.posa(min(round(f/PASSO),n-1)); [avanzi(S,g,i,q,d,f) for i,(g,q,d) in enumerate(S.av)]
        return dict(n=N9,anim=anim,camp=8,lastra=40,mobili=[w.F.o,w.w.o]+[g for g,_,_ in S.av],bordo=(.0,1,.12,.88),mar=.01)
    r.__name__=nome; R[nome]=r
def av_piana(S,g,i,q,d,f): t=max(0,f-14-q*10); posto9(S,g,-42+q*5+(30+q*16)*(1-math.exp(-t/26)),d); g.rotation_euler=(i,i+t*.05*math.exp(-t/20),i*.6)
def av_giusta(S,g,i,q,d,f): t=max(0,f-12-q*9); u=-42+q*5+t*(1.35+.12*q)*min(1,t/6); g.hide_render=bool(u>45); posto9(S,g,u,d,.35*math.sin(t*.2+i)**2); g.rotation_euler=(i,i+t*.12,i*.6)
def av_forte(S,g,i,q,d,f): t=max(0,f-14-q*8); posto9(S,g,-40+q*6+(16+q*34)*(1-math.exp(-t/16)),d); g.rotation_euler=(i,i+t*.08*math.exp(-t/14),i*.6)
corsa9('e09_piana',av_piana); corsa9('e09_giusta',av_giusta); corsa9('e09_forte',av_forte)
# ---------- il tubo vero sulla parete ----------
def parete9(cam):
    luce_stanza('apartment',330,.85,[('finestra',(-9,-9,14),(0,0,5),(6,6),1500,(1,.985,.96)),('riempi',(9,-10,9),(0,0,5),(6,6),560,(.97,.98,1))]); m,n=mat('intonaco9',c=(.74,.72,.67),r=.9); tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':7.0,'Detail':7.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.22,'Distance':.05}); n.su('Normal',b.outputs[0]); nm(scatola('muro',v3(0,60,-5),(50,1,20),m),'muro'); p,_=mat('pav9',c=(.34,.27,.20),r=.45); nm(scatola('pav',v3(0,-2,60),(50,16,.4),p),'pavimento'); cam_cm(*cam)
def tubo_v(y0,y1,x0=-88,x1=88,r=2.5,bic=((-88,1),(0,1))):
    a,_=pvc_grigio(); L=(x1-x0); g=math.atan2(y1-y0,L); V,F=tornio([(r*K,0),(r*K,L*K),((r-.2)*K,L*K),((r-.2)*K,0),(r*K,0)],48); o=oggetto('scarico',V,F,a); O=[o]; 
    for x,s in bic: V,F=tornio([((r+.05)*K,0),((r+.42)*K,.1*K),((r+.55)*K,.3*K),((r+.55)*K,1.3*K),((r+.38)*K,1.7*K),((r+.38)*K,5.4*K),((r+.02)*K,6.4*K)],48); q=oggetto('bicchiere',V,F,a); q.location=(0,0,(x-x0)*K); O.append(q)
    e=bpy.data.objects.new('tubo_v',None); bpy.context.scene.collection.objects.link(e)
    for q in O: q.parent=e; q['nome']='scarico'
    e.matrix_world=Matrix.Translation(v3(x0,y0,6))@Matrix.Rotation(math.pi/2-g,4,'Y'); return e,O
def quota(y0,y1,x): return y0+(y1-y0)*(x+88)/176
def collare(x,y,r=2.5):
    fe,_=mat('zinco9',c=(.55,.56,.58),m=.9,r=.35); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); V,F=tornio([((r+.05)*K,-.9*K),((r+.35)*K,-.9*K),((r+.35)*K,.9*K),((r+.05)*K,.9*K),((r+.05)*K,-.9*K)],48); a=oggetto('coll',V,F,go); V,F=tornio([((r+.35)*K,-1.0*K),((r+.55)*K,-1.0*K),((r+.55)*K,1.0*K),((r+.35)*K,1.0*K),((r+.35)*K,-1.0*K)],48); b=oggetto('coll',V,F,fe); O=[a,b]; [setattr(o,'rotation_euler',(0,math.pi/2,0)) for o in O]; s=scatola('coll',(0,.33+.12,0),(.10,.36,.10),fe,.01); O.append(s)
    for z in (1,-1): O.append(scatola('coll',(0,0,z*(r+.95)*K),(.18,.22,.10),fe,.01))
    [o.__setitem__('nome','collari') for o in O]; g=gruppo(O); g.location=v3(x,y,6); return g,O
def livella9(L=40.):
    gi,_=mat('giallo9',c=(.80,.50,.03),r=.4); ne,_=mat('nero9',c=(.03,.03,.03),r=.5); ve,n=mat('fiala9',c=(.45,.85,.15),r=.05,coat=.5); n.su('Emission Color',(.45,.85,.15,1)); n.b.inputs['Emission Strength'].default_value=.35; bo,n2=mat('bolla9',c=(.92,1,.80),r=.05); n2.su('Emission Color',(.92,1,.8,1)); n2.b.inputs['Emission Strength'].default_value=.6
    O=[scatola('liv',(0,0,.275),(L*K,.22,.55),gi,.02),scatola('liv',(0,-.115,.275),(L*K*.94,.02,.30),gi,.01)]+[scatola('liv',(s*L*K/2,0,.275),(.10,.25,.60),ne,.02) for s in (-1,1)]+[scatola('liv',(0,-.12,.33),(1.02,.03,.36),ne,.02)]; V,F=tornio([(.001,-.40),(.115,-.40),(.115,.40),(.001,.40)],32); f=oggetto('fiala',V,F,ve); f.rotation_euler=(0,math.pi/2,0); f.location=(0,-.135,.33); O.append(f); b=bpy.data.objects.new('bolla',None); me=bpy.data.meshes.new('bb'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=20,v_segments=12,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(bo); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); b=bpy.data.objects.new('bolla',me); bpy.context.scene.collection.objects.link(b); b.scale=(.15,.055,.062); b.location=(0,-.225,.35); O.append(b)
    for x in (-.17,.17): q=scatola('riga',(x,-.245,.33),(.018,.02,.24),ne); O.append(q)
    [o.__setitem__('nome','livella') for o in O]; g=gruppo(O)
    def posa(x,y,z,gradi,bolla): g.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(-math.radians(gradi),4,'Y'); b.location=(max(-.24,min(.24,bolla)),-.225,.35)
    return O,posa
C9P=((-4,72,132),(-4,53.5,5),44,9,(-4,53,6))
def met9(): return attrezzo('metro')
@ripresa
def e09_livella():
    parete9(C9P); e,O=tubo_v(50.0,54.0); [collare(x,quota(50.0,54.0,x)) for x in (-70,70)]; Lv,po=livella9(); g=math.degrees(math.atan2(4.0,176))
    def anim(f): s=1-sm(fra(f,3,26)); t=sm(fra(f,26,46)); po(-20,quota(50.0,54.0,-20)+2.5+46*s,6+30*s,g*(1-s),.22*t*math.cos(max(0,f-46)*.4*0)+.03*math.sin(f*.5)*(1-t)*(1-s))
    return dict(n=58,anim=anim,camp=8,lastra=40,mobili=Lv,mar=.03)
def attacco9(x,y):
    a,_=pvc_grigio(); O=[tubo(curva([v3(x-4,y,6),v3(x+3.6,y,6),v3(x+3.6,y,-1.5)],.03,.42),.245,32,a,'attacco')]; V,F=tornio([(.30,-.5*K),(.30,1.7*K),(.255,1.9*K),(.25,-.5*K)],48); q=oggetto('attacco',V,F,a); q.matrix_world=Matrix.Translation(v3(x-6.0,y,6))@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Diagonal((1,1,2.2,1)); O.append(q); bi,_=mat('ros9',c=(.86,.86,.84),r=.3); V,F=tornio([(.255,0),(.43,0),(.42,.05),(.30,.10),(.255,.10)],48); q=oggetto('attacco',V,F,bi); q.matrix_world=Matrix.Translation(v3(x+3.6,y,.05))@Matrix.Rotation(math.pi/2,4,'X'); O.append(q); [o.__setitem__('nome','attacco_muro') for o in O]; return O
@ripresa
def e09_prima():
    Z=cucina9(((78,92,302),(78,61,8),46,11,(78,55,10)),('tubo_muro','mobileD','mobileS','nm.s0','nm.colonna','nm.c0','nm.f0','arresto_c','flex_c','fondo_mobile','zoccolo_c')); a,_=pvc_grigio(); o=tubo(curva([v3(20,49.6,30),v3(20,49.6,6),v3(150,52.8,6)],.05,.5),.25,32,a,'scarico'); o['nome']='scarico'; attacco9(150,52.8); [collare(x,49.6+3.2*(x-20)/130) for x in (62,122)]; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name in ('fisso.004','fisso.005','fisso.006','fisso.007','fisso.009')]; return dict(n=1,anim=lambda f:None,camp=12,lastra=60)
@ripresa
def e09_filo():
    parete9(((16,84,222),(16,52,5),44,9,(16,52,6))); attacco9(88,49.5); fi,_=mat('filo9',c=(.75,.08,.04),r=.6); y0,y1=53.0,49.5; F_=tubo([v3(-92,y0+.1,6),v3(84,y1,6)],.022,8,fi,'filo'); F_['nome']='filo'; ch=[tubo([v3(x,y,-.2),v3(x,y,7)],.03,8,mat('zinco9',c=(.55,.56,.58),m=.9,r=.35)[0],'chiodo') for x,y in ((-92,y0+.1),)]; [q.__setitem__('nome','filo') for q in ch]; C=[collare(x,quota(y0,y1,x)) for x in (-72,-24,24,72)]; e,O=tubo_v(y0,y1); bpy.context.view_layer.update(); M=e.matrix_world.copy(); W=[g.matrix_world.copy() for g,_ in C]
    def anim(f):
        for i,((g,_),m) in enumerate(zip(C,W)): s=1-sm(fra(f,6+i*9,20+i*9)); g.matrix_world=Matrix.Translation(v3(0,-78*s,60*s)-v3(0,0,0))@m; [setattr(q,'hide_render',bool(s>.995)) for q in _]
        t=1-sm(fra(f,52,82)); e.matrix_world=Matrix.Translation(v3(0,-78*t,60*t)-v3(0,0,0))@M; [setattr(q,'hide_render',bool(t>.995)) for q in O]; F_.hide_render=bool(f>78)
    return dict(n=90,anim=anim,camp=8,lastra=40,mobili=[F_]+O+[q for _,L in C for q in L],mar=.03)
@ripresa
def e09_giusto():
    parete9(C9P); y0,y1=53.0,49.5; e,O=tubo_v(y0,y1); [collare(x,quota(y0,y1,x)) for x in (-72,-24,24,72)]; Lv,po=livella9(); g=-math.degrees(math.atan2(3.5,176))
    def anim(f): s=1-sm(fra(f,3,26)); t=sm(fra(f,26,46)); po(-2,quota(y0,y1,-2)+2.5+.4+46*s,6+30*s,g*(1-s),-.19*t)
    return dict(n=58,anim=anim,camp=8,lastra=40,mobili=Lv,mar=.03)
def curva9(P,L,n=60,bic=True):
    a,_=pvc_grigio(); c=Canale(P,[(u,v,2.3,2.3) for u,v in L],n); O=[c.pezzo(a,a,.2,nome='curva9',intero=True,fuori_m=a)]; 
    if bic: c2=Canale(P,[(L[0][0]+(L[1][0]-L[0][0])*0-(L[1][0]-L[0][0])/max(1e-6,math.hypot(L[1][0]-L[0][0],L[1][1]-L[0][1]))*3.4,L[0][1]-(L[1][1]-L[0][1])/max(1e-6,math.hypot(L[1][0]-L[0][0],L[1][1]-L[0][1]))*3.4,2.75,2.75),(L[0][0],L[0][1],2.75,2.75)],14); O.append(c2.pezzo(a,a,.2,nome='curva9',intero=True,fuori_m=a))
    return O
@ripresa
def e09_curve():
    banco2(((0,50,44),(0,0,0),50,10,(0,1,0))); P=Piano((-13,3.0,0),(1,0,0),(0,0,-1),(0,-1,0)); arc=lambda cx,cy,r,a0,a1,n=7: [(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]
    A_=curva9(P,[(-5,-8)]+[(-5,-3)]+arc(-1.8,-1,3.2,180,90,6)+[(4,2.2),(8,2.2)]); [o.__setitem__('nome','curva_90') for o in A_]; P2=Piano((11,3.0,0),(1,0,0),(0,0,-1),(0,-1,0)); B=curva9(P2,[(-7,-9),(-7,-4)]+arc(-.5,-4,6.5,180,135,5)+[(-2.6,2.6)]+[(x-.4,y) for x,y in arc(4.0,-3.6,8.6,135,90,5)][1:]+[(9,5)],70); [o.__setitem__('nome','curva_45') for o in B]; return dict(n=1,anim=lambda f:None,camp=12,lastra=60)
def giunto9(P,v0,verso,colori=True):
    a,b=pvc_grigio(); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); k=verso; f=lambda L: [(k*u,v0,r,r) for u,r in L][::1 if k>0 else -1]
    Canale(P,f([(-40,2.3),(-1.2,2.3)]),40).pezzo(a,b,.2,nome='tubo_a' if k>0 else 'tubo_b'); Canale(P,f([(-6.0,2.72),(-.2,2.72),(.6,2.3),(40,2.3)]),120).pezzo(a,b,.2,nome='tubo_b' if k>0 else 'tubo_a'); 
    giro(P,[(2.52,0),(3.25,0),(3.25,.9),(2.52,.9)],-5.0*k,v0,-90*k,go,tinta_taglio('gomma_viva_t',(.62,.13,.07)),'gomma9',48); giro(P,[(2.72,0),(3.45,0),(3.45,1.3),(2.72,1.3)],-5.2*k,v0,-90*k,a,b,'tubo_b' if k>0 else 'tubo_a',48)
@ripresa
def e09_verso():
    sala_sez(((0,3,80),(0,-.4,0),62,10,(0,0,0))); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); giunto9(P,6.2,1); giunto9(P,-6.6,-1); F=Faccia(P,-30,30,-12,12,.04); me,_=mat('avanzi9',c=(.30,.17,.07),r=.6); rg=np.random.default_rng(3); O=[]
    for i in range(26): g=grumo(rg.uniform(.03,.065),i*1.3,'avanzi'); g.data.materials[0]=me; x=rg.uniform(0,1)**1.6; g.location=P(1.1-7*x*1.0+.5,-6.6-2.3+.25+rg.uniform(0,.9)*(1-x),rg.uniform(.1,1.8)); g.hide_render=False; O.append(g)
    B=[]
    for i in range(14): g=grumo(rg.uniform(.028,.045),i*1.3+4,'avanzi2'); g.data.materials[0]=me; g.hide_render=False; B.append((g,rg.uniform(0,60),rg.uniform(.2,1.7)))
    z=F.zona([np.array([(-30,-1.0+6.2),(30,-1.2+6.2),(30,-2.3+6.2),(-.2,-2.3+6.2),(-1.2,-2.3+6.2),(-30,-2.3+6.2)]),np.array([(-30,-6.6-.4),(0,-6.6-.5),(6,-6.6-1.3),(30,-6.6-1.4),(30,-8.9),(5.8,-8.9),(5.8,-9.3),(.2,-9.3),(-.6,-8.9),(-30,-8.9)])])
    def anim(f):
        F.mostra(F.livello(z,30)); 
        for g,t0,d in B: u=-30+((f+t0)%60); g.location=P(u,6.2-2.3+.5+.2*math.sin(f*.3+t0),d); g.rotation_euler=(t0,t0+f*.2,0)
    return dict(n=48,anim=anim,camp=8,lastra=40,mobili=[g for g,_,_ in B],mar=.03)
@ripresa
def e09_monta():
    sala_sez(((-3,3,50),(-3,0,0),60,10,(0,0,0))); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); a,b=pvc_grigio(); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); Canale(P,[(-6.0,0,2.72,2.72),(-.2,0,2.72,2.72),(.6,0,2.3,2.3),(40,0,2.3,2.3)],140).pezzo(a,b,.2,nome='tubo_b'); giro(P,[(2.52,0),(3.25,0),(3.25,.9),(2.52,.9)],-5.0,0,-90,go,tinta_taglio('gomma_viva_t',(.62,.13,.07)),'gomma9',48); giro(P,[(2.72,0),(3.45,0),(3.45,1.3),(2.72,1.3)],-5.2,0,-90,a,b,'tubo_b',48); t=Canale(P,[(-46,0,2.3,2.3),(-.5,0,2.3,2.3)],40).pezzo(a,b,.2,nome='tubo_a',fuori_m=a); se,n=mat('segno9',c=(.03,.03,.03),r=.6); q=giro(P,[(2.51,0),(2.53,0),(2.53,.12),(2.51,.12)],-5.6,0,-90,se,tinta_taglio('segno9t',(.02,.02,.02)),'segno',48); d=P.asse(P.u)
    def anim(f): x=-7.8*(1-sm(fra(f,4,44)))*K*10*.1*10; y=-.9*sm(fra(f,50,62)); v=d*(x*.1*1.0*1.0+y*K); t.location=v; q.matrix_world=Matrix.Translation(v)@P.posa(-5.6,0,-90)
    return dict(n=70,anim=anim,camp=8,lastra=40,mobili=[t,q],mar=.03)
@ripresa
def e09_pancia():
    S=tubo9(0); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome')=='scarico']; a,b=pvc_grigio(); c=Canale(S.P,[(-46,2.4,R9,R9),(-34,1.9,R9,R9),(-18,-.9,R9,R9),(0,-2.6,R9,R9),(18,-1.9,R9,R9),(34,.0,R9,R9),(46,.6,R9,R9)],160); c.pezzo(a,b,T9,nome='scarico',fuori_m=a); z=S.F.zona(c.quadri(0,1)); [collare9(S.P,u,v) for u,v in ((-38,2.15),(38,.25))]; pe=c.pelo(-1.75,acqua_tagliata_l('acqua_pelo',.8),0,1)
    for i,(g,q,d) in enumerate(S.av): u=-12+24*q; g.location=c.in_(c.dove(u,-2.4),-R9+.45+.35*(i%3),d)[0]; g.scale*=1.3
    def anim(f): S.F.mostra(S.F.livello(z,-1.75))
    return dict(n=1,anim=anim,camp=12,lastra=60)
def collare9(P,u,v):
    fe,_=mat('zinco9',c=(.55,.56,.58),m=.9,r=.35); o=giro(P,[(R9+T9+.05,0),(R9+T9+.4,0),(R9+T9+.4,2.0),(R9+T9+.05,2.0)],u-1,v,-90,fe,tinta_taglio('zinco9t',(.42,.44,.47)),'collari',48); return o
# ---------- la cucina ----------
def cucina9(cam,via=()):
    Z=importa('E09',togli=('telo','cassettone','tubo_lavast','bacinella','anta','anta2'),nomi={'sif_c.corpo':'sifone.corpo','sif_c.bicchiere':'sifone.corpo','sif_c':'sifone.corpo','tubo_muro':'tubo_muro','muro':'muro'}); luce_stanza('apartment',330,.9,[('finestra',(-5,-14,10),(1,-3,5),(5,5),900,(1,.985,.96)),('riempi',(8,-13,8),(2,-3,5),(5,5),520,(.97,.98,1))]); torcia_luce((34,66,96),(20,48,20),46); [Z.mostra(i,False) for i in ('sif_c.grasso',)+via if i in Z.P]; cam_cm(*cam); return Z
@ripresa
def e09_smonta():
    parete9(((-36,78,218),(-36,31,16),50,9,(-36,44,8))); e,O=tubo_v(50.0,52.0,-88,0,bic=((-88,1),)); e2,O2=tubo_v(52.0,54.0,0,88,bic=((0,1),)); g1,C1=collare(-62,quota(50.0,54.0,-62)); collare(62,quota(50.0,54.0,62)); Z=importa('E01',solo=('bacinella',)); Z.metti('bacinella',posa_cm(-92,0,14,0)); Mo=e.matrix_world.copy(); Mc=g1.matrix_world.copy(); W=W0; an=acqua(sporca=.55,nome='acqua_n9',tinta=(.36,.31,.22)); gg=getto_dritto(an,'acqua',24,16); gg[0]['nome']='acqua'; V,F=tornio([(1.0,0),(.001,0)],48); w=oggetto('fondo9',V,F,an); w['nome']='acqua'; [q.__setitem__('nome','acqua') for q in (gg[0],w)]
    G=[goccia_mesh() for _ in range(8)]; [q.__setitem__('nome','acqua') for q in G]
    def anim(f):
        a=sm(fra(f,3,15)); b=sm(fra(f,18,32)); t=sm(fra(f,30,50)); g1.matrix_world=Matrix.Translation(v3(0,52*a,56*a)-v3(0,0,0))@Mc; [setattr(q,'hide_render',bool(a>.995)) for q in C1]
        M=Matrix.Translation(v3(0,52.0,6))@Matrix.Rotation(-math.radians(17)*t,4,'Y')@Matrix.Translation(-v3(0,52.0,6)); e.matrix_world=Matrix.Translation(v3(-8*b,0,9*b)-v3(0,0,0))@M@Mo
        p=e.matrix_world@Vector((0,-0.0,.0)); q_=Vector((p[0],p[1],p[2]-.20)); r=sm(fra(f,40,46))*(1-.75*sm(fra(f,62,84))); l=1.6+2.6*fra(f,46,86); getto_dritto_posa(gg,tuple(q_+Vector((-.02,0,0))),(l*.1),.17*r,f*2,testa=min(1,max(.05,fra(f,40,46))),strozza=.45,trem=.16,dx=-.22); w.location=v3(-92,l,14); w.scale=(1.02,.80,1); w.hide_render=bool(f<46)
        for k,o in enumerate(G): u=((f-47+k*3.3)%11)/24; o.hide_render=bool(not 47<f<84); o.location=v3(p[0]/K-3+(k%4-1.5)*7*u*3,l+70*u*(.6+.1*k)-490*u*u,-p[1]/K+(k%3-1)*8*u*3); o.scale=(.016,.016,.018)
    return dict(n=90,anim=anim,camp=8,lastra=40,mobili=O+C1+[gg[0],w]+G,mar=.03)
