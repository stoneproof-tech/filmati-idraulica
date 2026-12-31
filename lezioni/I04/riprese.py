
for _p in ('/home/claude/corso/lezioni/I03/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
@ripresa
def i04_gocce():
    Z=boiler2(((40,84,104),(6,113,26),44,9,(8,112,44)),aperto=False); T=bvh_mondo([o for i in ('boiler','boil.calotta') if i in Z.P for o in Z.O[i] if not o.hide_render]); ru,n=mat('rug4',c=(.30,.075,.02),r=.35,coat=.5); L=[(12.0+.35*math.sin(y*.8),y,46) for y in np.linspace(124,111.6,26)]; r=Rivolo(L,T,.42,.05,m=ru,nome='ruggine4',verso=(40,114,110),onde=1.); r.posa(0,1.); ra,_=mat('rug5',c=(.24,.07,.025),r=.9); q0=Rivolo([(12.0+.35*math.sin(y*.8),y,46) for y in np.linspace(123,112,22)],T,1.25,.012,m=ra,nome='ruggine4',verso=(40,114,110),onde=.4); q0.posa(0,1.); h=T.ray_cast(v3(12,111.9,90),Vector((0,1,0)),12)[0]; p0=(11.8,111.4,(-h.y/K if h else 44)+.05); g=goccia_mesh(); d=goccia_mesh()
    for o in (g,d): o.material_slots[0].link='OBJECT'; o.material_slots[0].material=ru; o['nome']='ruggine4'
    def anim(f): u=f%32; a=.10+.22*min(1,u/25.); g.location=v3(p0[0],p0[1]-a*.8,p0[2]); g.scale=(a*K,)*3; g.hide_render=u>25; w=(u-25)/24.; y=p0[1]-.5-490*w*w; d.hide_render=not(w>=0 and y>84); d.location=v3(p0[0],y,p0[2]); d.scale=(.032,.032,.040)
    return dict(n=64,anim=anim,camp=10,lastra=72,mobili=[g,d],mar=.03)
def muro4(P,x0,buono):
    T=tinta_taglio; ma,vu,ij=T('mur2',(.66,.34,.21)),T('for4',(.17,.085,.055)),T('int5',(.82,.80,.76)); polig(P,[(x0-3.0,-5.6),(x0+.9,-5.6),(x0+.9,5.6),(x0-3.0,5.6)],ma,.02,'muro_t2'); polig(P,[(x0+.9,-5.6),(x0+1.25,-5.6),(x0+1.25,5.6),(x0+.9,5.6)],ij,.018,'muro_t2')
    for i in range(6): y=-5.25+i*1.86; [polig(P,[(x0+a,y),(x0+b,y),(x0+b,y+1.42),(x0+a,y+1.42)],vu,.014,'foro_t2') for a,b in ((-2.62,-.95),(-.60,.52))]
    ac=T('gan4',(.66,.68,.71)); y=1.05; O=[]
    if buono:
        re_=T('res4',(.72,.66,.46)); O.append(polig(P,[(x0-2.55,y-.55),(x0-2.2,y-.95),(x0-1.5,y-1.05),(x0-1.0,y-.55),(x0-.62,y-.55),(x0-.3,y-.98),(x0+.3,y-.95),(x0+.52,y-.5),(x0+1.25,y-.42),(x0+1.25,y+.42),(x0+.52,y+.5),(x0+.3,y+.95),(x0-.3,y+.98),(x0-.62,y+.55),(x0-1.0,y+.55),(x0-1.5,y+1.05),(x0-2.2,y+.95),(x0-2.55,y+.55)],re_,.004,'resina4')); [polig(P,[(x0-2.5+k*.46,y-.42),(x0-2.36+k*.46,y-.42),(x0-2.36+k*.46,y+.42),(x0-2.5+k*.46,y+.42)],T('ret4',(.45,.42,.32)),.002,'resina4') for k in range(8)]; O.append(polig(P,[(x0-2.45,y-.20),(x0+2.5,y-.20),(x0+2.5,y+.20),(x0-2.45,y+.20)],ac,-.004,'gancio4'))
    else: O.append(polig(P,[(x0-.25,y-.42),(x0+1.32,y-.42),(x0+1.32,y+.42),(x0-.25,y+.42),(x0-.42,y)],T('tas4',(.72,.10,.05)),.004,'tassello4')); O.append(polig(P,[(x0-.05,y-.20),(x0+2.5,y-.20),(x0+2.5,y+.20),(x0-.05,y+.20)],ac,-.004,'gancio4'))
    O.append(polig(P,[(x0+2.5,y-.20),(x0+2.95,y-.20),(x0+2.95,y+1.35),(x0+2.5,y+1.35)],ac,-.004,'gancio4')); B=[polig(P,[(x0+1.45,y+.22),(x0+2.45,y+.22),(x0+2.45,y+.62),(x0+1.85,y+.62),(x0+1.85,-3.6),(x0+1.45,-3.6)],T('sta4',(.50,.52,.55)),-.006,'boiler4'),polig(P,[(x0+1.85,-4.0),(x0+2.4,-4.4),(x0+6.0,-4.4),(x0+6.0,3.4),(x0+2.4,3.4),(x0+1.85,3.0)][:0] or [(x0+1.85,-4.6),(x0+6.2,-4.6),(x0+6.2,-.2),(x0+1.85,-.2)],T('boi1',(.86,.86,.85)),-.008,'boiler4')]
    B.append(testo_p(P,x0+4.0,-2.4,1.15,'110 kg',T('sc4',(.05,.05,.06)),-.012,'boiler4')); return O,B
@ripresa
def i04_muro():
    P=foglio_s(((.2,.2,34),(.2,.2,0),56,11,(0,0,0))); A_,A2=muro4(P,-6.6,False); B_,B2=muro4(P,3.6,True); M=[(o,o.matrix_world.copy()) for o in A_+A2]; c=v3(-6.6+1.0,1.05,0)
    def anim(f):
        t=sm(fra(f,8,30)); s=fra1(f,30,52); R=Matrix.Translation(c)@Matrix.Rotation(math.radians(9*t),4,'Y')@Matrix.Translation(-c)
        for k,(o,m0) in enumerate(M): o.matrix_world=(Matrix.Translation(v3(1.0*t+2.2*s,-14*s*s,0))@R if k<len(A_) else Matrix.Translation(v3(.35*t+1.2*s,-.55*t-14*s*s,0)))@m0
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=[m[0] for m in M],mar=.03)
VIA4=('boiler','boil.acqua','boil.flangia','boil.guarnizione','boil.termostato','boil.morsetti','boil.calotta','dielettrico_f','dielettrico_c','gruppo','flex_bf','flex_bc','scarico_sic')+DADI3
@ripresa
def i04_ganci():
    Z=boiler2(((14,168,132),(0,161,0),40,9,(0,161,2)),via=VIA4); bpy.context.view_layer.update(); V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in Z.oggetti('staffa_b')])/K; xs=V[:,0]; a,b=xs[xs<0].mean(),xs[xs>0].mean(); y=V[:,2].mean(); print('GANCI',a,b,V[:,2].min(),V[:,2].max(),(-V[:,1]).max()); O,E=metro_v(56); E.matrix_world=Matrix.Translation(v3(a,V[:,2].min()-3.6,.6)); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def i04_sgancia():
    Z=boiler2(((96,150,176),(2,130,20),30,9,(0,134,30)),aperto=False,via=('gruppo','flex_bf','flex_bc','scarico_sic')); I_=[i for i in Z.P if (i=='boiler' or i.startswith('boil.') or i.startswith('dielettrico')) and (Z.P[i].parent is None or i=='boiler')]; I_=['boiler']+[i for i in Z.P if (i.startswith('boil.') or i.startswith('dielettrico'))]; radici=[i for i in I_ if Z.parti[i].get('su') not in I_]; [Z.libera(i) for i in radici]
    def anim(f): a=sm(fra(f,4,20)); b=sm(fra(f,22,56)); [Z.metti(i,Matrix.Translation((5*b,3.2*a-2*b,34*b))@Z.MW[i]) for i in radici]
    return dict(n=64,anim=anim,camp=8,lastra=64,mobili=Z.oggetti(*radici),mar=.03)
@ripresa
def i04_giunto():
    P=foglio_s(((0,0,33),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ac,ot,pl,aq,ru=T('acc4',(.55,.57,.60)),T('ott1',(.80,.58,.20)),T('pla4t',(.10,.34,.62)),T('acq1',(.16,.42,.52)),T('rug4t',(.55,.20,.07)); E=[]; R_=[]; rg=np.random.default_rng(5)
    for x0,ok in ((-5.2,False),(5.2,True)):
        polig(P,[(x0-1.1,-5.6),(x0+1.1,-5.6),(x0+1.1,5.6),(x0-1.1,5.6)],aq,.02,'acqua')
        for s_ in (1,-1):
            z=lambda Q: [(x0+s_*a,b) for a,b in Q]; y1=.35 if ok else 0.; polig(P,z([(1.1,y1),(1.75,y1),(1.75,3.2),(3.6,3.6),(3.6,4.3),(1.1,4.3)]),ac,0.,'attacco4'); polig(P,z([(1.1,-5.6),(1.7,-5.6),(1.7,-2.6),(2.55,-2.6),(2.55,-.35 if ok else 0.),(1.1,-.35 if ok else 0.)]),ot,0.,'gruppo'); 
            if ok: polig(P,z([(1.1,-.35),(3.0,-.35),(3.0,1.6),(1.85,1.6),(1.85,.35),(1.1,.35)]),pl,-.004,'dielettrico_f')
            else:
                for k in range(6): R_.append((k,polig(P,z([(1.05,.02),(1.80,.02)]+[(1.80,.15+k*.36)]+[(1.80-.62*(k+1)/6.*(.6+.4*math.sin(j*2.1+s_)),.15+k*.36-(j+1)*(.15+k*.36)/7.) for j in range(0)]+[(1.48+.12*math.sin(k),.35+k*.42),(1.2,.2+k*.40),(1.05,.35+k*.36)]),ru,-.006,'ruggine4')))
        for i in range(0 if ok else 12): o=polig(P,cerchio_p(0,0,.10,10),T('ele4',(.98,.88,.30)),-.012,'corrente4'); E.append((o,o.matrix_world.copy(),x0+(1 if i%2 else -1)*rg.uniform(1.25,1.6),rg.uniform(0,1)))
    def anim(f):
        for o,m0,x,u0 in E: u=(f/26.+u0)%1; o.matrix_world=Matrix.Translation(v3(x,2.6-4.6*u,0))@m0
        j=int(fra1(f,6,58)*6.99)-1; [setattr(o,'hide_render',k!=j) for k,o in R_]
    return dict(n=68,anim=anim,camp=8,lastra=48,mobili=[e[0] for e in E]+[r[1] for r in R_],mar=.03)
@ripresa
def i04_rubinetto():
    P=foglio_s(((.4,-.6,38),(.4,-.6,0),56,11,(0,0,0))); T=tinta_taglio; ot=T('ott1',(.80,.58,.20)); aq=T('acq1',(.16,.42,.52)); a=BoilerS(P,-6.2,.9,.92); b=BoilerS(P,4.6,.9,.92); W=[]
    for q in (a,b): q.tubo_pieno(-1.75,colore_t(.8)); q.tubo_pieno(1.75,colore_t(0.)); q.resistenza(.4); W.append([q.acqua(1.,(lambda k: lambda u: min(1.,k*(.45+.75*u)))(k),bande=8) for k in np.linspace(.1,1.,6)])
    def gr(x,y): polig(P,[(x-.42,y-.9),(x+.42,y-.9),(x+.42,y+.9),(x-.42,y+.9)],ot,-.004,'gruppo'); polig(P,[(x+.42,y-.35),(x+1.6,y-.35),(x+1.6,y+.35),(x+.42,y+.35)],ot,-.004,'gruppo'); polig(P,[(x+1.0,y-.35),(x+1.3,y-.35),(x+1.3,y-.75),(x+1.0,y-.75)],ot,-.005,'gruppo')
    xa,xb=-6.2+1.75*.92,4.6+1.75*.92; gr(xa,-4.6); gr(xb,-5.7); K1=Chiave_s(P,xb,-4.25,.40); K1.apri(0); M1=Mano_s(P,-1.55,3.4,1.25,10,7); M2=Mano_s(P,9.2,3.4,1.25,10,7); G=[]
    for i in range(3): o=polig(P,cerchio_p(0,0,.13,12),aq,-.007,'acqua'); G.append((o,o.matrix_world.copy(),i/3.))
    ro=T('all4',(.90,.10,.04)); X=[nastro_l(P,b.q(sagoma(-4.75,4.95,3.1,1.1)+[sagoma(-4.75,4.95,3.1,1.1)[0]]),.22,ro,-.02,'pericolo4')]
    def anim(f):
        j=min(5,int(fra1(f,4,56)*6)); [setattr(o,'hide_render',i!=j) for L in W for i,O in enumerate(L) for o in O]; t=fra1(f,4,60); M1.posa(3+min(3.9,5*t)+.12*math.sin(f*.8)*(t>.7)); M2.posa(3+7*t); [setattr(o,'hide_render',not(t>.72 and f%8<5)) for o in X]
        for o,m0,u0 in G: v=(f/14.+u0)%1; o.hide_render=t<.7; o.matrix_world=Matrix.Translation(v3(xa+1.15,-5.45-1.6*v*v,0))@m0
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=[o for L in W for O in L for o in O]+[M1.o,M2.o]+X+[g[0] for g in G],mar=.03)
@ripresa
def i04_calda():
    Z=boiler2(((-34,88,74),(-11.5,102,25),50,8,(-12,103,26)),aperto=False); Z.libera('flex_bc.dado') if Z.P['flex_bc.dado'].parent is not None else None; Z.libera('flex_bc'); c=Vector(in_cm(Z.centro('flex_bc.dado'))); O=Z.O['flex_bc']
    def anim(f): t=min(1,max(0,fra1(f,4,40))); s=sm(fra(f,42,62)); d=(0,-1.4*t-6*s,2.5*s); Z.metti('flex_bc.dado',Matrix.Translation(d)@Matrix.Translation(c)@Matrix.Rotation(-t*2*math.pi*2.2,4,'Y')@Matrix.Translation(-c)@Z.MW['flex_bc.dado']); Z.metti('flex_bc',Matrix.Translation(d)@Z.MW['flex_bc'])
    return dict(n=68,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('flex_bc','flex_bc.dado'),mar=.03)
