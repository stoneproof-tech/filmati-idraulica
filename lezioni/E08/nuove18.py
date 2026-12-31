
exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals()) if 'fila_attrezzi' not in globals() else None
fila_attrezzi('e08_attrezzi',['guanti','occhiali',('bacinella',bacinella18,dict(dritto=True)),'straccio','cacciavite_taglio','metro','matita','tagliatubi','tela_abrasiva','spruzzino','carta','torcia'])
C18L=((60,57,34),(0,60.2,12.5),41,9,(1.6,56,9))
@ripresa
def e08_largo():
    S=Stanza9(C18L); M=Metro9(); D=Mano9('right'); D.forma=lastra9(0,6.3,1.8); D.fid='cassa'; D.u0=2.2; D.pa=140; D.vuoto=2.2; X=gx9(90,'X'); xm,zm=1.72,9.2; yc=49.3; y0=54.72; y1=74.55
    def anim(f):
        i=f/1.25; e=1-sm(fra(i,.6,7)); su=(y1-y0)*sm(fra(i,22,34)); g=Vector((13*e,-20*e,9*e)); T=Matrix.Translation(Vector((xm,0,zm))+g)@X; M.posa(-(y0+su),-yc,0.); M.na.matrix_world=W0@T@W9i
        for o in M.ga+M.ca: o.matrix_world=W0@T@W9i@o.matrix_world
        c=Vector((xm+.1,yc-3.7,zm))+g; D.piega_braccio=tuple(d9(Vector((.80,-.42,.44)).normalized())); D.presa(v3(*c),d9((0,1,0)),d9((1,0,0)),1.8); allunga9(D)
    return dict(n=56,anim=anim,camp=10,lastra=56,mobili=M.O+D.O,mar=.03,ricalco=False,fuori_no=NO9)
# ---------- il sifone, staccato dal tubo, si vuota dalla sua uscita di lato (la ripresa e05_vuota ha il tubo attaccato: qui il tubo è ancora nel muro) ----------
CV8=((16,46,126),(1.5,21.5,24),49,9,(0,22,26))
@ripresa
def e08_vuota():
    S=Stanza9(CV8); Z=S.Z; m=acqua(sporca=.22,nome='acqua_v',tinta=(.62,.60,.50)); W_=Cascata((3,13,26),r=.72,y=1.0,v=(8,-40,0),m=m,bocca=(2.3,.9),verso=(0,0,1),seme=5,rompe=.8,sparge=3.); ba=[q for q in Z.oggetti('bacinella') if q.type=='MESH' and not q.hide_render and q.get('nome')!='bacinella.acqua']; pz=Specchio(ba,0,24,.66,4.4,m,nome='acqua'); L=Mano9('left')
    h=lambda i,a,b: sm(fra(i,a,b)); giu=Matrix.Translation((0,-50,-26)); RY=gx9(-90,'Y'); ES=Vector((5.0,3.,0)); posa9(S.gh,AZ9(ZB9-3.8)); posa9(S.gc,AZ9(ZB9)); S.rosone(0)
    def posto(i): ta=34*h(i,3,13)+48*h(i,13,29); R_=gx9(-ta,'Z'); C=Vector((-3.,31.5,27)).lerp(Vector((-1.6,21.5,25)),h(i,2,14)); return Matrix.Translation(C)@R_@RY@giu,C+R_.to_3x3()@ES,ta
    port=lambda te: float(min(1.,max(0.,te/.22))*min(1.,max(0.,(1.75-te)/.8)))
    def anim(f):
        i=f/1.25; M,E,ta=posto(i); M3=M.to_3x3(); [Z.metti(k,M@Matrix.Translation((0,-1.7 if k=='sifone.ghiera_alta' else 0,0))@Z.MW[k]) for k in SIF9 if k in Z.MW]
        a=math.radians(ta); W_.p=np.array(E+gx9(-ta,'Z').to_3x3()@Vector((-.1,-1.05,0))); W_.v=np.array((38*math.cos(a),-38*math.sin(a)-6,0.)); vy=-W_.v[1]; q=W_.p[1]-1.0; W_.T=(-vy+math.sqrt(vy*vy+2*981*max(.5,q)))/981; W_.posa((i-10.)/12.,port); y=.66+.72*h(i,13.5,33); pz.posa(y,f,getto=(float(W_.p[0])+3,24.),forza=.9 if 13<i<31 else .15)
        c=M@Vector((0,46.0,26)); L.piega_braccio=tuple(d9(Vector((-.52,-.42,.74)).normalized())); L.presa(v3(*c),d9(M3@Vector((0,1,0))),d9(M3@Vector((.55,0,.83))),3.62,1.); allunga9(L)
    return dict(n=56,anim=anim,camp=8,lastra=48,mobili=Z.oggetti(*SIF9)+W_.oggetti+[pz.o]+L.O,mar=.03,fuori_no=NO9)
