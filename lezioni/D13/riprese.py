
exec(compile(open('/home/claude/corso/lezioni/D12/riprese.py').read(),'/home/claude/corso/lezioni/D12/riprese.py','exec'),globals())
C13=((37,117,42),(15.0,98.6,-10),52,8,(14,100,-10)); C13_S=((33,113,30),(14.6,100.6,-10.4),62,8,(14,101,-10.5)); C13_L=((36,110,58),(12,97,-10),46,8,(14,98,-10)); C13_T=((58,115,40),(13.5,96.6,-9),44,9,(14,97,-10)); V13=('valvola_generale','premistoppa','comando_generale'); AX13=(14,96,-11)
def bagnato13(Z):
    T=bvh_di(Z.oggetti('valvola_generale')); m=acqua(sporca=.22,nome='rivoli8',tinta=(.62,.74,.80)); L=[]
    for y in np.linspace(100.9,93.6,16):
        h=T.ray_cast(v3(14.1,y,6),Vector((0,1,0)),3)[0]; L.append((14.1,y,(-h.y/K if h else -8.6)+.05))
    return Rivolo(L,None,.34,.10,m=m,norm=(0,0,1),onde=.8,nome='perdita',seme=5),L[-1]
@ripresa
def d13_goccia():
    Z=nicchia('D13',C13); r,p=bagnato13(Z); G=[goccia_mesh()]
    def anim(f): r.posa(f*.7,1.); gocc4(G,f,(p[0],p[1]-.05,p[2]),26,72)
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=G+[r.o],mar=.02)
@ripresa
def d13_chiudi():
    Z=nicchia('D13',C13)
    def anim(f): t=fra(min(48,max(4,f)),4,48); t=t*t*(3-2*t); Z.muovi('comando_generale',giri=-2.5*t,su=(0,-.55*t,0))
    return dict(n=56,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('comando_generale'),mar=.03)
@ripresa
def d13_stringi():
    Z=nicchia('D13',C13_S); A_,c=attrezzo('chiave_rullino'); r,p=bagnato13(Z)
    def anim(f):
        a=sm(fra(f,12,22)); b=sm(fra(f,62,72)); v=sm(fra(f,36,44))-sm(fra(f,44,52)); q=1-sm(fra(f,0,11))+sm(fra(f,23,36))-sm(fra(f,49,61))+sm(fra(f,73,86)); g=a+b; Z.muovi('premistoppa',ang=-math.pi/4*g,su=(0,-.10*g,0)); Z.muovi('comando_generale',giri=-.35*v); c.matrix_basis=W0@Matrix.Translation((14-30*q,101.3-.1*g-6*q,-11+34*q))@Matrix.Rotation(math.radians(102)-math.pi/4*(a if f<43 else b),4,'Y')
    return dict(n=88,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.chiave_rullino')+Z.oggetti('premistoppa','comando_generale')+[r.o],mar=.03)
@ripresa
def d13_dentro():
    sala_sez(((.8,2.6,31),(.2,1.7,0),80,11,(0,1.6,0))); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; m,_=mat('ottone_o',c=(.40,.27,.10),m=.7,r=.55); ot,_=mat('ottone_2',c=(.72,.50,.19),m=1.,r=.30); ac,_=mat('acciaio5',c=(.55,.56,.57),m=1.,r=.3); giro(P,[(.62,-5.6),(1.9,-5.6),(1.9,2.7),(1.12,2.7),(1.12,.0),(.62,-.35)],0,0,0,m,T('tg_ott',(.80,.58,.20)),'valvola_generale',64); ste=giro(P,[(.001,-5.6),(.55,-5.6),(.55,8.6),(.001,8.6)],0,0,0,ac,T('tg_ste',(.50,.51,.53)),'stelo13',48); cn,n=mat('canapa6',c=(.62,.48,.25),r=.8); tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave',{'Vector':tc.outputs['Object'],'Scale':9.0},wave_type='BANDS',bands_direction='DIAGONAL'); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.8,'Distance':.04}); n.su('Normal',b.outputs[0]); ba=giro(P,[(.58,.02),(1.10,.02),(1.10,2.0),(.58,2.0)],0,0,0,cn,T('tg_bad',(.93,.89,.78)),'baderna',64); cr_,sc_=T('tg_bad2',(.97,.94,.85)),T('tg_bad3',(.42,.33,.20)); B_=[]
    for s in (1,-1):
        for k in range(4):
            x,y=s*.84,.27+.49*k; an=[(x+.235*(abs(math.cos(a))**.55)*(1 if math.cos(a)>0 else -1),y+.225*(abs(math.sin(a))**.55)*(1 if math.sin(a)>0 else -1)) for a in np.linspace(0,2*math.pi,28,endpoint=False)]; an2=[(x+(q-x)*1.10,y+(w-y)*1.09) for q,w in an]; B_+=[polig(P,an2,sc_,-.012,'baderna'),polig(P,an,cr_,-.020,'baderna')]+[polig(P,[(x-.15+.10*j,y-.17),(x-.115+.10*j,y-.17),(x-.015+.10*j,y+.17),(x-.05+.10*j,y+.17)],sc_,-.026,'baderna') for j in range(3)]
    B_=[(o,o.matrix_world.copy()) for o in B_]; da=giro(P,[(.60,2.02),(1.08,2.02),(1.08,3.3),(1.98,3.3),(1.98,1.2),(2.55,1.2),(2.55,3.9),(.60,3.9)],0,0,0,ot,T('tg_dad13',(.88,.68,.32)),'premistoppa',6); Mb,Md=ba.matrix_world.copy(),da.matrix_world.copy(); F=Faccia(P,-.62,.62,-5.6,.1,.02); F.mostra(F.livello(F.zona([np.array([(-.61,-5.6),(-.56,-5.6),(-.56,0),(-.61,0)]),np.array([(.61,-5.6),(.56,-5.6),(.56,0),(.61,0)])]),9)); wa=filo_acqua(); R_=[Rivolo([(s*.575,-1.0,.06),(s*.58,.6,.06),(s*.58,2.4,.06),(s*.58,3.92,.06),(s*.95,4.0,.06),(s*2.3,3.98,.06),(s*2.62,3.7,.06),(s*2.62,2.2,.06),(s*2.62,1.0,.06),(s*2.6,.2,.06)],None,.10,.06,m=wa,norm=(0,0,1),onde=.3,nome='perdita',seme=4+i) for i,s in enumerate((1,-1))]; up=P.asse(P.v)
    def anim(f):
        t=sm(fra(f,26,48)); da.matrix_world=Matrix.Translation(-up*.034*t)@Md; b0=P(0,.02,0); X_=Matrix.Translation(b0)@Matrix.Diagonal((1+.035*t,1+.035*t,1-.17*t,1))@Matrix.Translation(-b0); ba.matrix_world=X_@Mb; [setattr(o,'matrix_world',X_@m0) for o,m0 in B_]; [(r.posa(f*.8,1.),setattr(r.o,'hide_render',bool(f>44))) for r in R_]
    return dict(n=62,anim=anim,camp=8,lastra=40,mobili=[da,ba]+[o for o,_ in B_]+[r.o for r in R_],mar=.03)
@ripresa
def d13_gestore():
    if 'Contatore9' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/contatore.py').read(),'contatore.py','exec'),globals())
    Z=nicchia('D13',((-4,113,44),(-15,97.2,-10),50,9,(-21,97,-9)),('contatore','rotellina'),x=0.); Contatore9(-9,96,-11,-90,700,'00347',812.); fi,_=mat('filo13',c=(.55,.56,.57),m=1.,r=.35); pb,_=mat('piombo13',c=(.30,.31,.33),m=.8,r=.5); o=tubo(curva([Vector(v3(*p)) for p in ((-22.0,100.2,-9.4),(-20.4,99.2,-7.6),(-19.4,96.6,-7.4),(-20.0,94.4,-8.6),(-21.6,93.6,-9.4),(-23.4,94.6,-8.8),(-23.8,97.4,-8.4),(-23.0,99.8,-9.0))],.03,.8),.0075,8,fi,'filo'); o['nome']='sigillo'; V,F=tornio([(.001,-.03),(.075,-.03),(.085,-.015),(.085,.015),(.075,.03),(.001,.03)],32); q=oggetto('piombo',V,F,pb); q.rotation_euler=(math.pi/2,.2,0); q.location=v3(-19.8,94.8,-7.6); q['nome']='sigillo'; return dict(n=1,anim=lambda f:None,camp=14,lastra=64)
# ---------- il cambio ----------
def bocchettone13(Z):
    ot,_=mat('ottone_g',c=(.74,.70,.62),m=1.,r=.24); O=[]
    for r,x0,x1,k in ((1.75,19.4,21.0,48),(1.75,23.4,25.0,48)): V,F=tornio([(.13,x0*0),(r*K,0),(r*K,(x1-x0)*K),(.13,(x1-x0)*K)],k,True); o=oggetto('bocch',V,F,ot); o.matrix_world=Matrix.Translation(v3(x0,96,-11))@Matrix.Rotation(math.pi/2,4,'Y'); o['nome']='bocchettone'; O.append(o)
    V,F=tornio([(.17,0),(.255,0),(.262,.02),(.262,.23),(.255,.25),(.17,.25)],6,True); d=oggetto('dadone',V,F,ot,False); d.matrix_world=Matrix.Translation(v3(20.9,96,-11))@Matrix.Rotation(math.pi/2,4,'Y'); d['nome']='bocchettone'; return O,d,d.matrix_world.copy()
def girax13(g): return Matrix.Translation(AX13)@Matrix.Rotation(g,4,'X')@Matrix.Translation([-x for x in AX13])
def via13(nuova,cam=C13_T):
    Z=nicchia('D13',cam); O,d,Md=bocchettone13(Z); W=None
    if nuova: [Z.mostra(i,False) for i in V13]; W=importa('D12',solo=('valvola_generale','comando_generale'))
    c1=attrezzo('giratubi'); c2=attrezzo('giratubi'); Zv=W or Z; P0=Zv.MW['valvola_generale'].copy(); O0=[o.matrix_world.copy() for o in O]; BA=Matrix.Rotation(math.radians(-90),4,'Z')@Matrix.Rotation(math.radians(90),4,'Y'); X=lambda a: Matrix.Rotation(a,4,'X'); TR=Matrix.Translation; AX=Vector((0,96,-11))
    c1[1].matrix_basis=W0@BA; bpy.context.view_layer.update(); V=np.vstack([_campioni(o,120) for o in c1[0].oggetti('a.giratubi')])/K; u0=Vector((0,V[:,2].mean(),-V[:,1].mean())).normalized(); GI=Matrix.Rotation(math.pi,4,u0)
    di=lambda a: (X(a)@u0); th=math.radians
    def anim(f):
        q1=1-sm(fra(f,1,12))+sm(fra(f,114,124)); q2=1-sm(fra(f,8,20))+sm(fra(f,85,96)); a=sm(fra(f,22,38)); via=sm(fra(f,38,44))-sm(fra(f,64,70)); va=sm(fra(f,56,66)); m=min(1,max(0,fra(f,44,60))); w=sm(fra(f,60,68)); b=sm(fra(f,71,84)); g=min(1,max(0,fra(f,95,117))); e1=sm(fra(f,117,129)); e2=sm(fra(f,125,143))
        d.matrix_world=Matrix.Translation(v3(2.6*m,0,0)-v3(0,0,0))@Matrix.Translation(v3(0,96,-11))@Matrix.Rotation(th(44*a)+m*3.0*math.pi,4,'X')@Matrix.Translation(-v3(0,96,-11))@Md
        gi=th(40*b)+g*2.4*math.pi; x=1.3*(.1*b+.9*g); Q=TR(AX)@X(gi)@TR(-AX)@P0; Q=TR((x,0,0))@Q; FI=TR((2.5,74.5,-5.0))@Matrix.Rotation(th(24),4,'Y')@X(th(81))@TR((-14,-96,11))@P0
        if e1>0: p,q,_=Q.decompose(); p2,q3,_=FI.decompose(); M=TR((p+Vector((2,0,15))*e1).lerp(p2,e2))@q.slerp(q3,e2).to_matrix().to_4x4()
        else: M=Q
        Zv.metti('valvola_generale',M); O[0].matrix_world=W0@M@P0.inverted()@W0.inverted()@O0[0]; O[1].matrix_world=Matrix.Translation(v3(1.5*w,0,0)-v3(0,0,0))@O0[1]
        t1=th(-52); c1[1].matrix_basis=W0@TR(AX+Vector((6.6,0,0))+di(t1)*34*q1)@X(t1)@GI@BA
        t2=th(-52+44*a) if f<50 else th(-52); t2+=th(40)*b; c2[1].matrix_basis=W0@TR(AX+Vector((22.2-4.6*va+x*(f>=70),0,0))+di(t2)*(6.5*via+36*q2))@X(t2)@BA
    return dict(n=150,anim=anim,camp=8,lastra=44,mobili=lambda f:(c1[0].oggetti('a.giratubi') if f<126 else [])+(c2[0].oggetti('a.giratubi') if f<98 else [])+O+[d]+Zv.oggetti('valvola_generale'),mar=.03,fuori_no=('giratubi',))
@ripresa
def d13_togli(): return via13(False)
@ripresa
def d13_monta(): return via13(True)
@ripresa
def d13_carta():
    Z=nicchia('D13',C13_L); O,d,_=bocchettone13(Z); [Z.mostra(i,False) for i in V13]; W=importa('D12',solo=('valvola_generale','comando_generale')); A_,c=attrezzo('carta')
    def anim(f): s=1-sm(fra(f,3,28)); c.matrix_basis=W0@Matrix.Translation((14+12*s,91.4-6*s,-8.5+16*s))@Matrix.Rotation(math.radians(14),4,'X')@Matrix.Diagonal((1.3,1,1.0,1))
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.carta'),mar=.03)

@ripresa
def d13_apri():
    Z=nicchia('D13',((35,112,50),(14.5,97.6,-10),50,8,(14,98,-10))); O,d,_=bocchettone13(Z); [Z.mostra(i,False) for i in V13]; W=importa('D12',solo=('valvola_generale','comando_generale'))
    def anim(f): W.muovi('comando_generale',ang=-math.pi/2*(1-sm(fra(f,5,42))))
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=W.oggetti('comando_generale'),mar=.03)
