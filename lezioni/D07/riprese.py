
exec(compile(open('/home/claude/corso/lezioni/D03/riprese.py').read(),'/home/claude/corso/lezioni/D03/riprese.py','exec'),globals())
GG=Matrix.Translation((0,0,11))@Matrix.Rotation(math.radians(45),4,'Y')@Matrix.Translation((0,0,-11)); C7=((62,140,106),(9,107,21),42,8,(12,106,24)); C7_B=((-20,56,112),(-7,40,20),40,8,(-9,48,18)); C7_P=((2,57,52),(-9.4,50.0,17.4),62,8,(-9.6,50,18))
def giraz(c,g): return Matrix.Translation(c)@Matrix.Rotation(g,4,"Z")@Matrix.Translation([-x for x in c])
P7=('mixc.canna','mixc.doccetta'); FUORI7=('mobileS','mobileD','anta','anta2'); T0D=(0,118.6,28.6)
class TuboVivo:
    def __init__(s,L,r,m,nome='tubo_doccetta',k=18,n=90,smussa=.9): s.r,s.k,s.n,s.q=r,k,n,smussa; s.o=tubo(s.linea(L),r,k,m,nome); s.o['nome']=nome
    def linea(s,L):
        C=curva([p if isinstance(p,Vector) else Vector(v3(*p)) for p in L],.03,s.q); A=np.array([c[:] for c in C]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(A,axis=0),axis=1))]; t=np.linspace(0,d[-1],s.n); return [Vector([float(np.interp(x,d,A[:,j])) for j in range(3)]) for x in t]
    def posa(s,L): q=tubo(s.linea(L),s.r,s.k,None,'tmp_'); a=np.empty(len(q.data.vertices)*3,np.float32); q.data.vertices.foreach_get('co',a); s.o.data.vertices.foreach_set('co',a); s.o.data.update(); me=q.data; bpy.data.objects.remove(q); bpy.data.meshes.remove(me)
def guaina7():
    m,n=mat('guaina7',c=(.05,.05,.055),r=.42,spec=.5); tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave',{'Vector':tc.outputs['Object'],'Scale':20.0},wave_type='BANDS',bands_direction='DIAGONAL'); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.35,'Distance':.01}); n.su('Normal',b.outputs[0]); return m
def cucina7(cam,sotto=False,via=(),gira=True):
    Z=importa('D07'); luce_bagno(); Z.libera(*P7); [Z.metti(i,GG@Z.MW[i]) for i in P7 if gira]; Z.mostra('mixc.calcare',False); [Z.mostra(i,False) for i in via+(() if sotto else ('telo',)) if i in Z.P]
    if sotto: torcia_luce((cam[0][0]*.5+6,74,96),(-8,40,20),260); torcia_luce((-40,60,80),(-8,46,16),60)
    cam_cm(*cam); return Z
def appesa(Z,T,oscilla=0.):
    S=(0,117.4,29.4); O=Matrix.Translation(S)@Matrix.Rotation(oscilla,4,'Z')@Matrix.Translation([-c for c in S]); top=(0,97.0,35.2); M=O@Matrix.Translation(top)@Matrix.Rotation(math.radians(34.5),4,'X')@Matrix.Translation([-c for c in T0D]); Z.metti('mixc.doccetta',GG@M@Z.MW['mixc.doccetta']); L=[(0,119.6,27.0),(0,117.0,29.8),(0,111.5,33.6),(0,105.5,35.2),(0,96.4,35.2)]; T.posa([v3(*(GG@O@Vector(p))) if i>1 else v3(*(GG@Vector(p))) for i,p in enumerate(L)])
@ripresa
def d07_penzola():
    Z=cucina7(C7); T=TuboVivo([(0,119,28),(0,110,33),(0,97,35)],.052,guaina7())
    def anim(f): appesa(Z,T,math.radians(3.2)*math.sin(f*.23)*math.exp(-f*.02))
    return dict(n=56,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('mixc.doccetta')+[T.o],mar=.03)
# ---------- sotto il lavello ----------
SACCO=Matrix.Translation((21.5,5.4,-12.0))
@ripresa
def d07_sotto():
    Z=cucina7(C7_B,True); [Z.metti(i,SACCO@Z.MW[i]) for i in ('cas.sacco',)]; return dict(n=1,anim=lambda f:None,camp=12,lastra=60)
@ripresa
def d07_via():
    Z=cucina7(C7_B,True); V=[('cas.candeggina',2,22,Matrix.Identity(4)),('cas.spray',10,30,Matrix.Identity(4)),('cas.sacco',18,44,SACCO),('cas.patate',28,52,Matrix.Identity(4))]; V=[q for q in V if q[0] in Z.P]
    def anim(f):
        for i,a,b,M in V: t=sm(fra(f,a,b)); Z.metti(i,Matrix.Translation((-14*t,10*math.sin(math.pi*min(1,t*1.2))*.8-6*t,96*t))@M@Z.MW[i]); Z.mostra(i,bool(t<.98))
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=Z.oggetti(*[q[0] for q in V]),mar=.03)
def vite7(Z):
    ac,_=mat('acciaio7',c=(.50,.51,.52),m=1.,r=.3); V,F=tornio([(.001,.045),(.030,.045),(.040,.030),(.040,0),(.001,0)],32); o=oggetto('vite7',V,F,ac); o['nome']='vite_peso'; ne,_=mat('nero7',c=(.02,.02,.02),r=.6); O=[o]
    for a in (0,math.pi/2): t=scatola('taglio7',(0,0,.0455),(.052,.010,.004),ne,rot=(0,0,a)); t['nome']='vite_peso'; O.append(t)
    G=gruppo(O); G.rotation_euler=(math.pi/2,0,0); return G,O
@ripresa
def d07_vite():
    Z=cucina7(C7_P,True,('cas.sacco','cas.candeggina','cas.spray','cas.patate')); torcia_luce((10,66,60),(-9.6,50,17),60); A_,c=attrezzo('cacciavite_croce'); G,O=vite7(Z); R=Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))
    def anim(f): e=sm(fra(f,2,14)); g=fra(min(44,max(16,f)),16,44); u=sm(fra(f,46,58)); q=1-e+u; z=19.0+.45*g; G.location=v3(-9.6,50,z); G.rotation_euler=(math.pi/2,0,0); G.rotation_euler.rotate_axis('Z',g*4*math.pi); c.matrix_basis=W0@Matrix.Translation((-9.6+3*q,50+2*q,z+.5+14*q))@Matrix.Rotation(g*4*math.pi,4,'Z')@R
    return dict(n=62,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.cacciavite_croce')+O,mar=.03)
@ripresa
def d07_scorre():
    Z=cucina7(C7_P,True,('cas.sacco','cas.candeggina','cas.spray','cas.patate')); torcia_luce((10,66,60),(-9.6,50,17),60); G,O=vite7(Z); Z.libera('contrappeso'); bi,_=mat('nastro7',c=(.86,.86,.84),r=.6); s=tubo([v3(-9.6,52.5,17.3),v3(-9.6,53.2,17.3)],.072,24,bi,'segno'); s['nome']='segno'
    def anim(f): d=-4.6*(1-sm(fra(f,6,34))); M=Matrix.Translation((-.22*d,d,0))@giraz((-9.6,50,17.4),math.radians(-2.6*d)); Z.metti('contrappeso',M@Z.MW['contrappeso']); G.matrix_world=W0@M@W0.inverted()@Matrix.Translation(v3(-9.6,50,19.4))@Matrix.Rotation(math.pi/2,4,'X')
    return dict(n=42,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('contrappeso')+O,mar=.03)
# ---------- come funziona ----------
def macchina7(cam=((1.4,1.2,59),(1.4,-.15,0),62,13,(0,0,0)),scatola_=False):
    from types import SimpleNamespace; S=SimpleNamespace(); sala_sez(cam); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); cr,_=mat('cromo_2',c=(.66,.66,.65),m=.55,r=.42); cf,_=mat('cromo_f',c=(.80,.81,.82),m=1.,r=.08); T=tinta_taglio; tc=T('tg_can',(.50,.53,.56)); tp=T('tg_pia',(.62,.50,.36)); [polig(P,Q,tp,0,'piano_c') for Q in ([(-10,-.75),(-.75,-.75),(-.75,0),(-10,0)],[(.75,-.75),(12,-.75),(12,0),(.75,0)])]; giro(P,[(.44,-.9),(.62,-.9),(.62,3.4),(.44,3.4)],0,0,0,cr,tc,'mixc',48); giro(P,[(.62,.02),(1.15,.02),(1.05,.32),(.62,.32)],0,0,0,cf,tc,'mixc',48)
    ar=lambda R,a,b,n=40:[(2.0+R*math.cos(math.radians(a+(b-a)*i/n)),6.2+R*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]; seg=lambda r0,r1: ar(r1,180,0)+ar(r0,0,180); polig(P,[(-.62,3.4)]+ar(2.62,180,0)+ar(2.44,0,180)+[(-.44,3.4)],tc,0,'mixc.canna'); polig(P,[(.62,3.4)]+ar(1.38,180,0)+ar(1.56,0,180)+[(.44,3.4)],tc,0,'mixc.canna'); polig(P,[(-.6,3.4)]+ar(2.6,180,0)+ar(1.40,0,180)+[(.6,3.4)],cr,.30,'mixc.canna')
    V,F=tornio([(.001,0),(.030,0),(.044,-.02),(.060,-.10),(.066,-.21),(.060,-.225),(.001,-.225)],56); S.dc=oggetto('doccetta7',V,F,cf); S.dc['nome']='mixc.doccetta'; gr,_=mat('plast_g7',c=(.30,.31,.32),r=.5); V,F=tornio([(.001,-.226),(.054,-.226),(.054,-.236),(.001,-.236)],40); q=oggetto('faccia7',V,F,gr); q.parent=S.dc; q['nome']='mixc.doccetta'; S.O=[S.dc,q]; S.T=TuboVivo([P(4,6,0),P(0,6,0),P(0,-5,0),P(-2.4,-1,0)],.026,guaina7(),n=120,smussa=.25); ot,_=mat('ottone_2',c=(.72,.50,.19),m=1.,r=.30); o=tubo([P(-2.4,-1.5,0),P(-2.4,-.4,0)],.034,20,ot,'attacco7'); o['nome']='attacco7'
    ac,_=mat('acciaio5',c=(.55,.56,.57),m=1.,r=.3); S.pe=giro(P,[(.30,-.8),(.72,-.8),(.72,.8),(.30,.8)],0,0,0,ac,T('tg_pes',(.36,.40,.46)),'contrappeso',48); S.Mp=S.pe.matrix_world.copy()
    if scatola_: ca,_=mat('cartone7',c=(.50,.34,.18),r=.85); o=scatola('scatola7',tuple(P(.5,-8.0,.2)),(.34,.26,.34),ca,.012); o['nome']='ostacolo'
    def posa(s):
        hx,hy=4+3.4*s,6.2-2.9*s; a=math.radians(38)*s; d=(math.sin(a),-math.cos(a)); vb=-8.9+2.45*s; S.dc.matrix_world=Matrix.Translation(P(hx,hy,0))@Matrix.Rotation(-a,4,'Y'); L=[(hx+d[0]*.25,hy+d[1]*.25),(hx,hy)]+([(4+.55*s,6.2-1.5*s+.25*s)] if s>.02 else [])+[(4.0,6.25)]+ar(2.0,0,180,14)+[(0,3.4),(0,0),(0,-2.2),(.10,vb+3.0),(.05,vb+1.2),(-.30,vb+.25),(-1.2,vb),(-2.1,vb+.35),(-2.4,vb+1.6),(-2.4,-1.4)]; S.T.posa([P(u,v,0) for u,v in L]); S.pe.matrix_world=Matrix.Translation(P(.06,vb+2.3,0)-P(0,0,0))@S.Mp
    S.posa=posa; S.mob=S.O+[S.T.o,S.pe]; return S
@ripresa
def d07_corsa():
    S=macchina7()
    def anim(f): S.posa(sm(fra(f,4,28))-sm(fra(f,38,62)))
    return dict(n=68,anim=anim,camp=8,lastra=40,mobili=S.mob,mar=.03)
@ripresa
def d07_fermo():
    S=macchina7(scatola_=True)
    def anim(f): t=min(1,max(0,fra(f,8,24))); S.posa(1-.72*t*t+.05*abs(math.sin(max(0,f-24)*.45))*math.exp(-max(0,f-24)*.16))
    return dict(n=48,anim=anim,camp=8,lastra=40,mobili=S.mob,mar=.03)
# ---------- il calcare ----------
def faccia7(P0,sporca=True):
    gr,_=mat('plast_g7',c=(.30,.31,.32),r=.45); go,_=mat('gomma_ug',c=(.10,.10,.105),r=.5); cf,_=mat('cromo_f',c=(.80,.81,.82),m=1.,r=.08); O=[]; V,F=tornio([(.001,.0),(.205,.0),(.215,.02),(.215,.055),(.200,.062),(.001,.062)],96); O.append(oggetto('f7',V,F,gr)); V,F=tornio([(.216,-.02),(.250,-.02),(.262,.0),(.262,.050),(.250,.066),(.222,.066),(.216,.055)],96); O.append(oggetto('f7a',V,F,cf)); U=[(0,0)]+[(r*math.cos(2*math.pi*i/n+.3*r),r*math.sin(2*math.pi*i/n+.3*r)) for r,n in ((.062,6),(.118,12),(.170,18)) for i in range(n)]
    for x,y in U: V,F=tornio([(.015,.060),(.0135,.074),(.0095,.080),(.0045,.080),(.0045,.066),(.001,.066)],20); q=oggetto('ug7',V,F,go); q.location=(x,y,0); O.append(q)
    C=[]
    if sporca:
        ca,_=mat('calcare1',c=(.72,.66,.52),r=.9); rg=np.random.default_rng(7)
        for x,y in U:
            if rg.uniform()<.62:
                for k in range(int(rg.integers(4,9))): g=grumo(rg.uniform(.005,.013),k*1.3+x*9,'calcare'); g.data.materials[0]=ca; g.location=(x+rg.normal()*.010,y+rg.normal()*.010,.076+rg.uniform(-.008,.008)); g.hide_render=False; C.append(g)
        for i in range(120): a=rg.uniform(0,6.28); d=.20*math.sqrt(rg.uniform(0,1)); g=grumo(rg.uniform(.003,.008),i*1.7,'calcare'); g.data.materials[0]=ca; g.location=(d*math.cos(a),d*math.sin(a),.063); g.hide_render=False; C.append(g)
    [o.__setitem__('nome','mixc.doccetta') for o in O]; [o.__setitem__('nome','calcare') for o in C]; G=gruppo(O+C); G.location=v3(*P0); return G,O,C
def getti7(bene):
    Z=cucina7(((60,130,92),(15,100,27),45,8,(16,102,28))); m=acqua(sporca=.50,nome='getto_g',tinta=(.62,.76,.86)); D=[(.10*math.cos(a),.10*math.sin(a),.030) for a in np.linspace(0,2*math.pi,11)[:-1]]+[(0,0,.034)] if bene else [(.35,.12,.016),(-.55,.05,.013),(.10,-.65,.014),(-.12,.30,.011),(.80,-.20,.010)]; J=[getto_dritto(m,f'getto{i}',30,14) for i in range(len(D))]; b=v3(*(GG@Vector((0,109.4,34.9)))); y=quota((GG@Vector((0,109,36)))[0],(GG@Vector((0,109,36)))[2],100.,('mixc.doccetta','mixc.canna')) or 71.5; fo=v3(0,y,0).z; s=[goccia_mesh() for _ in range(34)]; fw=v3(*(GG@Vector((0,0,1))))-v3(*(GG@Vector((0,0,0))))
    def anim(f):
        for i,(G,(dx,dy,r)) in enumerate(zip(J,D)): a=i*2*math.pi/max(1,len(D)-bool(bene)); k=.085 if i<10 or not bene else 0; p=(b.x+k*math.cos(a),b.y+k*math.sin(a),b.z); getto_dritto_posa(G,p,fo+.02,r*(1+.18*math.sin(f*.9+i*2)),f*1.4+i*9,testa=1,coda=0,dx=dx+fw.x*2.2,dy=dy+fw.y*2.2,strozza=.25,trem=.10 if bene else .20)
        rg=np.random.default_rng(int(f*3)+5)
        for i,o in enumerate(s): k=D[i%len(D)]; d=abs(rg.normal())*.28; a=rg.uniform(0,6.28); o.location=(b.x+k[0]+fw.x*2.2+d*math.cos(a),b.y+k[1]+fw.y*2.2+d*math.sin(a),fo+.03+rg.uniform(0,.25)*math.exp(-d*3)); r=rg.uniform(.007,.018); o.scale=(r,r,r)
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=[G[0] for G in J]+s,mar=.02)
@ripresa
def d07_ugelli():
    banco2(((0,10.5,8.0),(0,.6,.1),58,9,(0,1.0,0))); G,O,C=faccia7((0,.25,0)); A_,c=attrezzo('spugna'); rg=np.random.default_rng(2); T=[rg.uniform(.05,.95) for _ in C]
    def anim(f):
        e=sm(fra(f,3,12)); u=sm(fra(f,56,68)); w=1-e+u; a=max(0,f-12)*.30; c.matrix_basis=W0@Matrix.Translation((1.15*math.cos(a)+6*w,1.12+9*w,1.1*math.sin(a)+4*w))@Matrix.Rotation(.4*math.sin(a),4,'Y')@Matrix.Diagonal((.26,.26,.26,1)); k=1-fra(min(56,max(12,f)),12,56); [setattr(g,'hide_render',bool(t>k)) for g,t in zip(C,T)]
    return dict(n=72,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.spugna')+C,mar=.03)
@ripresa
def d07_poca(): return getti7(False)
@ripresa
def d07_buona(): return getti7(True)
@ripresa
def d07_rientra():
    Z=cucina7(C7); T=TuboVivo([(0,119,28),(0,110,33),(0,97,35)],.052,guaina7()); M0=GG@Z.MW['mixc.doccetta']
    def anim(f):
        t=sm(fra(f,6,30)); S=(0,117.4,29.4); k=1-t; top=Vector((0,118.6-21.6*k,28.6+6.6*k-1.2*math.sin(math.pi*k))); M=Matrix.Translation(top)@Matrix.Rotation(math.radians(34.5)*min(1,k*2.2),4,'X')@Matrix.Translation([-c for c in T0D]); Z.metti('mixc.doccetta',GG@M@Z.MW['mixc.doccetta']); L=[Vector((0,119.6,27.0)),Vector((0,118.6-.8*k,28.6+1.2*k)),Vector((0,118.6-12*k,28.6+6.4*k)),top+Vector((0,.2,0))]; T.posa([v3(*(GG@p)) for p in L]); T.o.hide_render=bool(k<.03)
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('mixc.doccetta')+[T.o],mar=.03)
@ripresa
def d07_carta():
    Z=cucina7(((34,118,66),(1,93,12),54,7,(0,92,13))); A_,c=attrezzo('carta')
    def anim(f): s=1-sm(fra(f,3,28)); c.matrix_basis=W0@Matrix.Translation((1.2+10*s,90.95+10*s,16.6+9*s))@Matrix.Rotation(math.radians(20),4,'Y')
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.carta'),mar=.03)
