
for _p in ('/home/claude/corso/lezioni/L05/riprese.py','/home/claude/corso/lezioni/comuni/autoclave.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
CM1=((70,120,250),(-20,50,30),32,9,(-14,56,40))
CAV1=[(-7.7,58.2,53),(-5.8,58.8,53.4),(-5.6,64,51.5),(-8.2,74,40),(-9,84,20),(-5,92,5),(10,99,1.6),(48,103.4,1.6),(62,104.2,3.4),(68.6,105.4,6.2),(70,107.4,7),(70,109.6,7)]
CAV2=[(-7.7,55.2,53),(-5.9,54.6,53.6),(-7.5,50,57),(-11.5,43,58),(-12,35,57.5),(-5,28.5,57),(5,29.5,56),(10.4,34,54.5),(11.4,37.4,51.5),(11.4,37.8,46.9)]
def cavi1(Z):
    gm=Z.oggetti('a.cavo1')[0].material_slots[0].material; [setattr(o,'hide_render',True) for o in Z.oggetti('a.cavo1','a.cavo2')]; Z.cavi=[CavoV(CAV1,.42,gm,'a.cavo1',q=90),CavoV(CAV2,.42,gm,'a.cavo2',q=70)]
def auto1(cam=CM1,via=(),nome='M01'):
    Z=importa(nome,togli=('cas','telo'),nomi={'muro':'muro_casa','muro_lato':'muro_casa','pavimento':'pavimento'}); luce_bagno(forza=.75); area('davanti',v3(cam[0][0]+50,cam[0][1]+60,cam[0][2]+20),v3(*cam[1]),(9,9),900,(1,.98,.95)); [Z.mostra(i,False) for i in via if i in Z.P]; [Z.libera(i) for i in ('a.man.lancetta','a.spina','a.pr_coperchio','a.pr_dado','a.pr_diff','a.tappo_ad','a.valv_man.leva','a.valv_asp.leva') if i in Z.P and Z.P[i].parent is not None]; cavi1(Z); ago_rosso(Z,'a.man.lancetta'); cam_cm(*cam); return Z
@ripresa
def m01_autoclave(): auto1(); return dict(n=1,anim=lambda f:None,camp=22,lastra=96)
@ripresa
def m01_spina():
    Z=auto1(((98,126,62),(70,110.6,3),50,8,(70,112,5))); vc=[o for o in bpy.data.objects if o.get('nome')=='a.cavo1']; gm=vc[0].material_slots[0].material; [setattr(o,'hide_render',True) for o in vc]; Pc=lambda s: [(70-1.0*s,109.6-2.6*s*s,7+9.0*s),(70-1.0*s,107.4-2.6*s*s,7+9.0*s),(68.6-.6*s,105.2-2.2*s,6.2+6.0*s),(62,104.2-.8*s,3.4+1.6*s),(48,103.4,1.6),(34,102.,1.6)]; ca=CavoV(Pc(0),.50,gm,'a.cavo1')
    def anim(f): s=sm(fra(f,4,32)); Z.metti('a.spina',Matrix.Translation((-1.0*s,-2.6*s*s,9.0*s))@Z.MW['a.spina']); ca.posa(Pc(s))
    return dict(n=40,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('a.spina')+[ca.o],mar=.03)
def agoM(Z,bar,b0=None,mx=6.): b0=lettura(Z,'a.man.lancetta',mx); c=Vector((-14,65,40.7)); Z.metti('a.man.lancetta',Matrix.Translation(c)@Matrix.Rotation(-math.radians(270/mx*(bar-b0)),4,'Z')@Matrix.Translation(-c)@Z.MW['a.man.lancetta'])
@ripresa
def m01_zero():
    Z=auto1(((14,88,80),(-13.8,63.4,41),56,8,(-14,65,41)))
    def anim(f): agoM(Z,2.8*(1-sm(fra(f,6,48))),2.8)
    return dict(n=58,anim=anim,camp=10,lastra=72,mobili=Z.oggetti('a.man.lancetta'),mar=.03)
def ciclo1(f,buono):
    p=2.8; su=False; g=0.; 
    for i in range(int(f)):
        ap=8<=i<96; p+= (-.040 if buono else -.42)*(1 if ap else 0)*(1 if not su else .55)+((.075 if buono else .62) if su else 0)
        if p<=1.4: su=True
        if p>=2.8: su=False; p=2.8
        g+=.55 if su else 0
    return max(0,p),su,g
def giro1(buono,n):
    P=foglio_s(((0,-.2,40),(0,-.2,0),56,11,(0,0,0))); A=AutoS(P,0,-.6,.98,aria=True); C_=[ciclo1(f,buono) for f in range(0,n+3)]
    def anim(f): p,su,g=C_[min(len(C_)-1,int(f))]; h=(max(.04,min(1,(p-1.2)/1.9)) if buono else .97+.03*(p-1.4)/1.4); A.posa(f,p,su,8<=f<96,h,g)
    return dict(anim=anim,camp=8,lastra=48,mobili=A.oggetti(),mar=.03)
@ripresa
def m01_lavora(): return dict(n=108,**giro1(True,108))
@ripresa
def m01_scarico(): return dict(n=108,**giro1(False,108))
@ripresa
def m01_nocche():
    P=foglio_s(((0,0,36),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; V=[]
    for x,h,lab in ((-5.6,.36,(('VUOTO',(.18,.55,.26)),('SORDO',(.14,.42,.62)))),(5.6,.97,(('SORDO',(.14,.42,.62)),('SORDO',(.14,.42,.62))))):
        r=3.9; el=lambda R: [(x+R*math.cos(t),R*.90*math.sin(t)) for t in np.linspace(0,2*math.pi,57)[:-1]]; polig(P,el(r),T('vasb',(.16,.34,.62)),.004,'vaso9',[el(r*.95)]); polig(P,el(r*.95),T('ari2',(.72,.80,.86)),.003,'aria2'); PL=pallone9(x,0,r*.94,h,56,.90); polig(P,PL,T('acq1',(.16,.42,.52)),.002,'acqua'); nastro_l(P,PL+PL[:2],.16,T('gomv',(.12,.12,.13)),-.001,'membrana2')
        for k,(t,c) in enumerate(lab):
            y=2.3 if k==0 else -2.4; prima=set(bpy.data.objects); cartello_p(P,x+(-3.9 if x<0 else 3.9)*0+(0),y,t,c,.66,d=-.03); O=[o for o in bpy.data.objects if o not in prima]; m=polig(P,[(x+3.6*(1 if x<0 else 1)+a,y+b) for a,b in ((-.55,-.55),(.55,-.35),(1.7,-.35),(1.7,.35),(.55,.35),(-.55,.55))],T('noc1',(.80,.58,.44)),-.02,'nocche9') if False else None; V.append((O,k,x))
    N_=[]
    for x in (-5.6,5.6):
        for k,y in enumerate((2.3,-2.4)): a=x-3.9*math.sqrt(max(0,1-(y/3.51)**2)); N_.append((quadri_p(P,[[(a-.5-.45*j,y-.55-.35*j),(a-.32-.45*j,y-.55-.35*j),(a-.52-.45*j,y),(a-.32-.45*j,y+.55+.35*j),(a-.5-.45*j,y+.55+.35*j),(a-.72-.45*j,y)] for j in range(3)],T('ge1',(.95,.85,.35)),-.02,'suono9'),k))
    def anim(f): [setattr(o,'hide_render',f<14+k*28) for O,k,x in V for o in O]; [setattr(o,'hide_render',not(8+k*28<=f<14+k*28 or 18+k*28<=f<23+k*28)) for o,k in N_]
    return dict(n=68,anim=anim,camp=8,lastra=48,mobili=[o for O,_,_ in V for o in O]+[o for o,_ in N_],mar=.03)

@ripresa
def m01_membrana():
    P=foglio_s(((0,-.3,38),(0,-.3,0),56,11,(0,0,0))); T=tinta_taglio; cx,cy,r=0.,1.6,4.4; el=lambda R: [(cx+R*math.cos(t),cy+R*.86*math.sin(t)) for t in np.linspace(0,2*math.pi,57)[:-1]]; ac,go,gn,aq=T('acs2',(.62,.64,.67)),T('gomv',(.12,.12,.13)),T('gun9',(.46,.20,.10)),T('acq1',(.16,.42,.52)); y0=cy-r*.86; polig(P,el(r),T('vasb',(.16,.34,.62)),.006,'vaso9',[el(r*.95)]); polig(P,el(r*.95),T('ari2',(.72,.80,.86)),.005,'aria2'); polig(P,[(cx-1.25,y0-.02),(cx+1.25,y0-.02),(cx+1.25,y0+.40),(cx-1.25,y0+.40)],T('ari2',(.72,.80,.86)),.0045,'aria2'); [polig(P,[(cx+e*1.25,y0-.5),(cx+e*2.7,y0-.5),(cx+e*2.7,y0+.05),(cx+e*1.25,y0+.05)],T('vasb',(.16,.34,.62)),-.002,'vaso9') for e in (1,-1)]
    polig(P,[(cx+4.0,cy+2.0),(cx+4.9,cy+2.5),(cx+4.7,cy+2.85),(cx+3.8,cy+2.35)],T('ott1',(.80,.58,.20)),-.004,'valvolina9'); fl=[polig(P,[(cx-2.7,y0-1.05),(cx+2.7,y0-1.05),(cx+2.7,y0-.52),(cx-2.7,y0-.52)],ac,-.004,'flangia9'),polig(P,[(cx-.5,y0-2.2),(cx+.5,y0-2.2),(cx+.5,y0-1.05),(cx-.5,y0-1.05)],ac,-.004,'flangia9')]; bu=[polig(P,[(cx+x-.17,y0-1.5),(cx+x+.17,y0-1.5),(cx+x+.17,y0+.0),(cx+x-.17,y0+.0)],T('ott1',(.80,.58,.20)),-.006,'bullone9') for x in (-2.2,2.2)]
    ro=lambda k: [(cx+(a-cx)*k,y0+(b-y0)*(1.05 if k<1 else 1.)) for a,b in pallone9(cx,cy,r*.94,.42)]; V=[polig(P,ro(k),go,-.001,'membrana_v9') for k in (1.,.5,.26)]; N=[polig(P,ro(k),gn,-.001,'membrana_n9') for k in (.22,.45,.8)]; st=quadri_p(P,[[(cx+a,cy-1.2+b),(cx+a+.5,cy-1.0+b),(cx+a+.32,cy-.5+b),(cx+a+.1,cy-.7+b)] for a,b in ((-.7,0),(.3,.9))],T('ari2',(.72,.80,.86)),-.0015,'membrana_v9'); W=[[polig(P,pallone9(cx,cy,r*.94,h),aq,-.0012,'acqua'),nastro_l(P,pallone9(cx,cy,r*.94,h)+pallone9(cx,cy,r*.94,h)[:2],.20,gn,-.0014,'membrana_n9')] for h in np.linspace(0,.62,8)]
    S1=[testo_p(P,-7.7,4.9,.80,t,T('sc3',(.97,.97,.95)),-.03,'gradi5') for t in ('1. FUORI','2. DENTRO',"3. PRIMA L'ARIA","4. POI L'ACQUA")]; F=[freccia_p(P,[(cx+6.6,cy+3.6),(cx+5.2,cy+2.8)],.30,T('ge1',(.95,.85,.35)),-.02,'verso9'),freccia_p(P,[(cx,y0-4.0),(cx,y0-2.5)],.34,aq,-.02,'verso9')]; M0={o:o.matrix_world.copy() for o in fl+bu+V+N+[st]}
    def anim(f):
        g=sm(fra(f,3,14))-sm(fra(f,60,70)); [setattr(o,'matrix_world',Matrix.Translation(v3(0,-1.9*g,0))@M0[o]) for o in bu]; h=sm(fra(f,12,22))-sm(fra(f,54,63)); [setattr(o,'matrix_world',Matrix.Translation(v3(-7.4*h,-.6*h,0))@M0[o]) for o in fl]
        u=fra1(f,22,38); k=0 if u<.18 else (1 if u<.42 else 2); [setattr(o,'hide_render',i!=k or f>=38) for i,o in enumerate(V)]; [setattr(o,'matrix_world',Matrix.Translation(v3(0,-9.5*u*u,0))@M0[o]) for o in V]; st.hide_render=u>0
        w=fra1(f,38,54); j=0 if w<.72 else (1 if w<.95 else 2); [setattr(o,'hide_render',not(38<=f<72) or i!=j) for i,o in enumerate(N)]; [setattr(o,'matrix_world',Matrix.Translation(v3(0,-9.5*(1-w)**2,0))@M0[o]) for o in N]
        q=fra1(f,86,108); jj=int(q*7.99); [setattr(o,'hide_render',f<72 or i!=jj) for i,L in enumerate(W) for o in L]; s_=0 if f<38 else 1 if f<72 else 2 if f<86 else 3; [setattr(o,'hide_render',i!=s_) for i,o in enumerate(S1)]; [setattr(o,'hide_render',not(72<=f<86)) for o in F[0]]; [setattr(o,'hide_render',not(86<=f<108)) for o in F[1]]
    return dict(n=116,anim=anim,camp=8,lastra=48,mobili=fl+bu+V+N+[st]+[o for L in W for o in L]+S1+F[0]+F[1],mar=.03)
