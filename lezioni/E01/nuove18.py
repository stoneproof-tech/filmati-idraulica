
_F18=dict(globals()); exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),_F18)
# ---------- il mezzo giro con la misura vera: mezzo giro = un millimetro e un quarto. A girare è la mano di e01_svita (0-22): qui la tazza è già allentata, e si vede solo l'acqua che esce
MEZZO.update(giro=(-30,-20))
def fond_mezzo(f): return .5,.5*PT9T
def spazzolino18(): spazzolino()
def bacinella18():
    P=set(bpy.data.objects); bacinella(); m=mat('bac18',c=(.42,.022,.015),r=.32,coat=.3)[0]
    for q in bpy.data.objects:
        if q not in P and q.type=='MESH':
            for k in q.material_slots: k.link='OBJECT'; k.material=m
def chiave18(): S=Nastro9(); S.posa(Matrix.Identity(4),1.)
_F18['fila_attrezzi']('e01_attrezzi',['guanti','occhiali',('bacinella',bacinella18,dict(dritto=True)),('secchio',lambda: secchio('#2f6fb0'),dict(dritto=True)),'straccio','torcia','pinza_becchi','scovolino',('spazzolino',spazzolino18),'carta','ventosa',('chiave_nastro',chiave18,dict(lato='y',gira=90))])
C_GIU18=((62,48,88),(.5,55.0,14),46,11,(0,54,24))
@ripresa
def e01_giunte():
    Z=bagno_e01(C_GIU18,tub=TUB); ca=carta_stropicciata(.17,9,44); ca['nome']='carta'; F=Mano9('right'); F.preme=dict(zb=.5,indice=(34,0,14,8),medio=(36,-2,15,8))
    def J(t,y,r,a,giu=0.): A=math.radians(a); return (t,(r*math.cos(A),y,26+r*math.sin(A)),(math.cos(A),-giu,math.sin(A)))
    KC=[(.8,(46,40,46),(.8,-.3,.5)),J(5,67.5,3.45,-6,.12),J(9,67.5,3.45,42,.12),J(11,64.,4.8,40),J(13,59.7,2.9,-6),J(17,59.7,2.9,42),J(18.6,58.,4.8,40),J(20,56.1,2.8,-6),J(24,56.1,2.8,42),(26,(4.8,54.6,25.6),(.9,0,.35)),(28,(2.72,53.5,21.2),(.95,.15,.27)),(32,(1.8,50.85,21.2),(.62,-.75,.2)),J(34.2,47.6,5.4,30),J(36,44.7,3.72,-6),J(41,44.7,3.72,46),(52,(3.72*math.cos(math.radians(46)),44.7,26+3.72*math.sin(math.radians(46))),(math.cos(math.radians(46)),0,math.sin(math.radians(46))))]
    vi=(Vector(C_GIU18[0])-Vector((13.,52.,45.))).normalized(); qb=quat9((0,1,0),-vi)
    def anim(f):
        i=f/1.25; a,b=next(((x,y_) for x,y_ in zip(KC,KC[1:]) if x[0]<=i<=y_[0]),(KC[0],KC[0]) if i<1 else (KC[-1],KC[-1])); k=sm((i-a[0])/max(1e-6,b[0]-a[0])); p=Vector(a[1]).lerp(Vector(b[1]),k); n=Vector(a[2]).lerp(Vector(b[2]),k).normalized(); w=sm(fra(i,41.4,46)); h=.42*sm((n.z-.05)/.7)*(1-sm(fra(i,24.5,27))*(1-sm(fra(i,32.5,35)))); qa=quat9(Vector((.10,.62,.78)).lerp(Vector((-.82,.05,.45)),h),n+Vector((.28,-.42,.22)).lerp(Vector((.10,-.50,.10)),h))
        q=qa.slerp(qb,w); R=q.to_matrix(); m=n.lerp(vi,w).normalized(); c=(p+n*.76).lerp(Vector((13.,52.,45.)),w)+Vector((5,-1,7))*math.sin(math.pi*w); d=mix(-.36,1.15,w)
        ca.matrix_world=W0@assi9(c+m*d,m)@Matrix.Diagonal((1.25,mix(.42,.70,w),1.,1))@W9i; F.piega_braccio=tuple(d9((Vector((62,24,58))-c).normalized())); F.presa(v3(*c),d9(R@Vector((1,0,0))),d9(R@Vector((0,1,0)))); allunga9(F); [setattr(o,'hide_render',bool(i<.9)) for o in F.O+[ca]]
    return dict(n=64,anim=anim,camp=10,lastra=60,mobili=F.O+[ca],mar=.03,fuori_no=('mano','carta'))
def anello18(nome,m,schiaccia=0.,taglio=False,n=180):
    V=[]; F=[]; k=12
    for i in range(n+1):
        a=2*math.pi*i/n if not taglio else math.radians(62)+(2*math.pi-.035)*i/n; s_=schiaccia*math.exp(-(((a-math.radians(300)+math.pi)%(2*math.pi)-math.pi)/.62)**2); h=.272*(1-.55*s_); w=.32*(1+.42*s_); r=3.08+.05*schiaccia*math.sin(2*a+.6)+.05*s_; o_=.035*schiaccia*math.sin(3*a+1.)
        for j in range(k):
            t=2*math.pi*j/k; q=lambda v: math.copysign(abs(v)**.45,v); x=r+w/2*q(math.cos(t)); y=h/2+h/2*q(math.sin(t))+o_*0+max(0.,o_); V.append(tuple(v3(x*math.cos(a),y,x*math.sin(a))))
    F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n) for j in range(k)]+([tuple(range(k)),tuple(n*k+j for j in range(k))] if taglio else []); o=oggetto(nome,V,F,m); o['nome']=nome; return o
@ripresa
def e01_gomme():
    Z=bagno_e01(((21.5,27,73),(17.7,1.6,46.6),55,8,(18,1,47)),tub=(-30,0,40)); fond_banco(Z,(10.2,0,45.4)); v,n=mat('gomma_v18',c=(.115,.105,.095),r=.78); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':26.,'Detail':6.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.5,'Distance':.01}); n.su('Normal',b.outputs[0])
    fo=mat('foglio18',c=(.80,.80,.78),r=.85)[0]; q=scatola('foglio18',v3(21.6,.012,47.9),(1.72,1.12,.0024),fo,.0006); q.rotation_euler=(0,0,math.radians(9)); q['nome']='carta'
    A=anello18('gomma_vecchia_l',v,1.,True); B=anello18('gomma_nuova_l',mat('gomma_n18',c=(.020,.020,.022),r=.42)[0]); posa9(A,Matrix.Translation((18.0,.03,49.0))); posa9(B,Matrix.Translation((25.2,.03,46.7))); return dict(n=1,anim=lambda f:None,camp=14,lastra=90,mobili=[])
@ripresa
def e01_panno():
    Z=bagno_e01(C_SIF); P=Fascia(R=3.84,L=25.,H=6.6,nome='panno',seme=5); m,n=mat('panno18',c=(.105,.215,.30),r=.80); g=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':34.,'Detail':4.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.45,'Distance':.012}); n.su('Normal',b.outputs[0]); P.o.material_slots[0].material=m; P.o['nome']='panno'; P.o.modifiers['s'].thickness=.016
    def anim(f): i=f/1.25; e=sm(fra(i,.5,9)); w=mix(.15,.985,sm(fra(i,8,20))); P.posa((17*(1-e),45.0-27*(1-e),26+27*(1-e)),w,10*sm(fra(i,8,20)),0.,1.25)
    return dict(n=36,anim=anim,camp=8,lastra=44,mobili=[P.o],mar=.03,fuori_no=('panno',))
@ripresa
def e01_svuota():
    Z=bagno_e01(((26,44,92),(1,14.5,30),46,8,(0,14,30)),tub=(0,0,30)); Z.mostra('sifone.acqua',False); Z.mostra('sifone.morchia'); [setattr(s,'material',melma_mat()) for o in Z.oggetti('sifone.morchia') for s in o.material_slots]; m=tinta_melma(); O=[zolla(rx,ry,rz,seme,peli=5 if i<3 else 2) for i,(x,h,z,rx,ry,rz,*_,seme,yf) in enumerate(ZOLLE)]; L=Mano9('left'); L.u0=.3; L.pz=-2.4
    Q0=Z.MW['sifone.fondello']; giu=Matrix.Translation((0,-40.2,-26)); V,F=tornio([(.330,0),(.001,0)],64); di=oggetto('disco',V,F,tinta_melma()); di['nome']='acqua'; W_=Cascata((0,18,24),r=.62,y=2.2,v=(0,-10,30),m=m,bocca=(3.4,.7),verso=(1,0,0),seme=4,rompe=.9,sparge=3.); pz=Specchio([o for o in Z.oggetti('bacinella') if not o.hide_render and o.get('nome')!='bacinella.acqua'],0,30,.3,2.9,tinta_melma(),nome='acqua')
    pa=oggetto('patina',*tornio([(.001,.0395),(.2445,.0395),(.3005,.0695),(.3300,.1085),(.3300,.2425),(.2865,.2865)],72),melma_vera()); pa['nome']='melma'; mo=Z.oggetti('sifone.morchia')
    ta=lambda f: 138*sm(fra(f,22,44))*(1-sm(fra(f,60,74))); T0=next(q/10. for q in range(220,440) if ta(q/10.)>=35.); port=lambda te: float(min(1.,max(0.,te/.10))*min(1.,max(0.,(.46-te)/.20)))
    def anim(f):
        M=tazza_svuota(f); Z.metti('sifone.fondello',M@giu@Q0); R_=M.to_3x3(); a=ta(f) if f<50 else 180.; h=2.36-1.7*fra1(a,35.,72.); di.hide_render=bool(a>70); ca=math.cos(math.radians(min(a,70.))); p=M@Vector((0,h,0)); di.matrix_world=Matrix.Translation(v3(*p))@Matrix.Diagonal((1,1/ca if a<36 else 1.24,1,1))
        u=R_@Vector((0,1,0)); W_.p=np.array(M@Vector((0,4.66,3.25))); W_.v=np.array((0.,min(-5.,38*u.y-8),max(6.,34*u.z))); vy=-W_.v[1]; q=max(.5,W_.p[1]-2.3); W_.T=(-vy+math.sqrt(vy*vy+2*981*q))/981; W_.posa((f-T0)/24.,port); y=2.1+.30*sm(fra(f,T0+4,T0+15)); fo=sm(fra(f,T0+3,T0+7))*(1-sm(fra(f,48,66))); pz.posa(y,f,getto=(float(W_.p[0]),float(W_.p[2]+W_.v[2]*W_.T)),forza=.9*fo,mare=.03+.05*fo)
        posa9(pa,M); pa.hide_render=bool(f<42); [setattr(o,'hide_render',bool(f>=42)) for o in mo]
        for i,o in enumerate(O): k=mix(.82,1.,sm(fra(f,ZOLLE[i][6],ZOLLE[i][6]+5))); o.matrix_world=W0@zolla_posa(i,f)@Matrix.Diagonal((k,.9+.1*(k-.82)/.18,k,1))@W9i; [setattr(c,'hide_render',bool(f<ZOLLE[i][6]+2)) for c in o.children]
        c=M@Vector((0,2.0,0)); L.piega_braccio=tuple(d9(Vector((-.90,.30,.32)).normalized())); L.presa(v3(*c),d9(u),d9(R_@Vector((-.25,0,-1)).normalized()),3.62)
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=Z.oggetti('sifone.fondello')+Z.oggetti('sifone.morchia')+O+[c for o in O for c in o.children]+W_.oggetti+[di,pz.o,pa]+L.O,mar=.03,fuori_no=('mano','sifone.fondello','segno','melma'))
