
for _p in ('/home/claude/corso/lezioni/H08/riprese.py','/home/claude/corso/lezioni/comuni/boiler.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
CI1=((26,82,84),(-2,102,20),44,9,(0,108,24)); CI1V=((14,86,58),(-1.4,107.2,27),58,8,(-1,107,28))
@ripresa
def i01_boiler(): boiler2(((66,132,196),(6,124,12),34,9,(4,124,24)),aperto=False); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def i01_calotta():
    Z=boiler2(((30,74,86),(0,101,22),44,9,(0,104,24)),aperto=False); [Z.libera(i) for i in ('boil.vite_calotta',)]; c=Vector(in_cm(Z.centro('boil.vite_calotta'))); A_,u=attrezzo('cacciavite_croce')
    def anim(f):
        e=1-sm(fra(f,2,12)); t=fra1(min(34,max(12,f)),12,34); v=sm(fra(f,34,42)); s=sm(fra(f,46,72)); u.matrix_basis=W0@Matrix.Translation(c+Vector((2*e+30*v,-.6-1.0*t-8*e-12*v,2*e+26*v)))@Matrix.Rotation(math.pi,4,'X')@Matrix.Rotation(t*2*math.pi*2,4,'Y'); M=Matrix.Translation((0,-1.0*t-6*v,0)); Z.metti('boil.vite_calotta',Matrix.Translation(c+Vector((3*v,-1.0*t-6*v,3*v)))@Matrix.Rotation(-t*2*math.pi*2,4,'Y')@Matrix.Translation(-c)@Z.MW['boil.vite_calotta']); [setattr(o,'hide_render',v>.98) for o in Z.oggetti('boil.vite_calotta')]; Z.metti('boil.calotta',Matrix.Translation((2*s,-22*s,5*s))@Z.MW['boil.calotta'])
    return dict(n=80,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('boil.calotta','boil.vite_calotta')+A_.oggetti('a.cacciavite_croce'),mar=.03)
def ohm1(testi,quando):
    Z=boiler2(CI1); p=in_cm(Z.centro('boil.morsetti')); S=[tester_su(p,t) for t in testi]; base=S[0][0][:-2]
    for O,_ in S[1:]: [setattr(o,'hide_render',True) for o in O[:-2]]
    def anim(f):
        e=1-sm(fra(f,4,30)); q=(p[0]-3*e,p[1]-.30-13*e,p[2]+.35+9*e); [posa(q) for _,posa in S]; j=0 if f<quando else len(S)-1; [setattr(O[-1],'hide_render',i!=j) or setattr(O[-2],'hide_render',i!=0) for i,(O,_) in enumerate(S)]
    M=base+[S[0][0][-2]]+[O[-1] for O,_ in S]; return dict(anim=anim,camp=10,lastra=72,mobili=M,mar=.03)
@ripresa
def i01_misura(): return dict(n=56,**ohm1(('OL','44 Ω'),36))
@ripresa
def i01_rotta(): return dict(n=48,**ohm1(('OL','OL'),36))
@ripresa
def i01_riarmo():
    Z=boiler2(CI1V); Z.libera('boil.riarmo'); c=Vector(in_cm(Z.centro('boil.riarmo'))); A_,u=attrezzo('cacciavite_taglio')
    def anim(f): e=1-sm(fra(f,3,20))+sm(fra(f,44,58)); s=sm(fra(f,24,28))*(1-sm(fra(f,34,40))); u.matrix_basis=W0@Matrix.Translation(c+Vector((2*e,-.55-7*e+.28*s,2.5*e)))@Matrix.Rotation(math.pi-.22,4,'X')@Matrix.Rotation(.12,4,'Z'); Z.metti('boil.riarmo',Matrix.Translation((0,.30*sm(fra(f,24,28)),0))@Z.MW['boil.riarmo'])
    return dict(n=62,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.cacciavite_taglio')+Z.oggetti('boil.riarmo'),mar=.03)
@ripresa
def i01_vuoto():
    sala_sez(((0,-.4,34.5),(0,-.4,0),56,11,(0,0,0)),(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); a=BoilerS(P,-4.6,.4); b=BoilerS(P,4.6,.4); a.tubo_pieno(-1.75,colore_t(.8)); a.tubo_pieno(1.75,colore_t(0.)); W=[a.acqua(1.,(lambda k: lambda u: min(1.,k*(.35+.9*u)))(k)) for k in np.linspace(0,.85,7)]; b.acqua(.10,0.); R_=[b.resistenza(j/5.) for j in range(6)]; X=b.resistenza(0.,True); fu,_=None,None; S_=[polig(P,b.q([(.12+(.55 if i%2 else .20)*math.cos(i*math.pi/7)*(1+.2*(i%3)),-.90+(.55 if i%2 else .20)*math.sin(i*math.pi/7)*(1+.2*(i%3))) for i in range(14)]),tinta_taglio('scin1',(1.,.86,.30),1.6),.002,'scintilla1')]
    def anim(f):
        j=min(6,int(fra1(f,4,66)*7)); [setattr(o,'hide_render',i!=j) for i,L in enumerate(W) for o in L]; r=fra1(f,6,44); q=f>=48; [setattr(o,'hide_render',q or i!=min(5,int(r*5.99))) for i,L in enumerate(R_) for o in L]; [setattr(o,'hide_render',not q) for o in X]; S_[0].hide_render=not(48<=f<52 or 54<=f<56)
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=[o for L in W for o in L]+[o for L in R_ for o in L]+X+S_,mar=.03)
@ripresa
def i01_acceso():
    Z=boiler2(((54,124,150),(4,116,14),40,9,(2,116,24)),aperto=False); Z.libera('interruttore.tasto') if Z.P['interruttore.tasto'].parent is not None else None; return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
