





exec(compile(open('/home/claude/corso/lezioni/E01/sifone_vero.py').read(),'sifone_vero01.py','exec'),globals())
FB4=dict(passo=.36,alto=.19); FL4=dict(passo=.23,alto=.14); FG4=dict(passo=.32,alto=.17); FR4=dict(passo=.30,alto=.14)
SX=lambda x=0.,y=0.: Matrix.Translation(v3(x,y,0))@Matrix.Rotation(math.radians(-90),4,'Y')
CO3=(0,0,1)
def mats04():
    D={}; D['pp']=mat('pp04',c=(.80,.80,.785),r=.34,coat=.15)[0]; D['pg']=mat('pg04',c=(.71,.715,.715),r=.40)[0]; D['go']=mat('gom04',c=(.022,.022,.024),r=.55)[0]; D['ac']=mat('acc04',c=(.62,.63,.64),m=1.,r=.24)[0]; D['gr']=mat('gri04',c=(.33,.345,.36),r=.36)[0]; D['pn']=mat('pen04',c=(.012,.012,.02),r=.6)[0]
    D['iz']=mat('int04',c=(.60,.56,.48),r=.93)[0]; D['ma']=mat('mat04',c=(.42,.20,.115),r=.9)[0]; D['ml']=mat('mal04',c=(.46,.45,.42),r=.95)[0]; m,n=mat('acq04',c=(.16,.42,.52),r=.05,spec=.6); n.su('Alpha',.62); D['aq']=m; m,n=mat('vuoto04',c=(1,1,1)); n.su('Alpha',0.); D['vu']=m; return D
def gomma_40(nome,m): return pezzo_v(nome,[(2.005,-.418),(2.047,-.418),(2.316,-.004),(2.46,.09),(2.46,.418),(2.005,.418)],m,64)
def ghiera_40(nome,m,z=0.):
    g=pezzo_v(nome,[(2.74,-1.38),(3.14,-1.38),(3.26,-1.33),(3.32,-1.25),(3.32,-1.12,'c'),(3.32,.54,'c'),(3.32,.66),(3.26,.75),(3.12,.80),(2.06,.80),(2.06,.42),(2.70,.42),(2.70,0.)]+[filo_v(-.05,-1.31,2.52,fem(FG4,alto=.14,fase=(.5+z/FG4['passo'])%1.))],m,120,.12,dis=CO3); g.data.transform(Matrix.Translation(v3(0,z,0))); return g
def attacco_40(a,m,n=72,r0=2.80,c=None): return pezzo_v('t',[(0,a),(r0,a),(r0,c-1.50),(2.45,c-1.36),filo_v(c-1.29,c-.07,2.62,FG4),(2.45,c),(0,c)],m,n)
def buco_40(a,m,c,r=1.80,giu=1.60): return pezzo_v('t',[(0,a),(r,a),(r,c-giu),(2.045,c-giu),(2.045,c-.42),(2.32,c+.004),(2.32,c+1.),(0,c+1.)],m,64)
def ghiera_112(nome,m,z=0.):
    g=pezzo_v(nome,[(2.06,4.15),(3.12,4.15),(3.26,4.20),(3.32,4.29),(3.32,4.41,'c'),(3.32,6.14,'c'),(3.32,6.26),(3.26,6.35),(3.14,6.40),(2.47,6.40),filo_v(6.35,5.06,2.29,fem(FL4,fase=(.5+z/FL4['passo'])%1.)),(2.46,5.0),(2.46,4.495),(2.06,4.495)],m,120,.12,dis=CO3); g.data.transform(Matrix.Translation(v3(0,z,0))); return g
def piatta_112(nome,m,z=0.): return pezzo_v(nome,[(1.84,4.754+z),(2.25,4.754+z),(2.27,4.775+z),(2.27,5.025+z),(2.25,5.046+z),(1.84,5.046+z)],m,64)
def arco(cx,cy,rx,ry,a0,a1,k): return [(cx+rx*math.cos(math.radians(a0+(a1-a0)*i/k)),cy+ry*math.sin(math.radians(a0+(a1-a0)*i/k))) for i in range(k+1)]
LA4=-1.80
def sifone04(D,muro=15.,contorno=True,acqua_=True):
    assert abs(K-.1)<1e-9; O={}; W=muro; pp,pg,go=D['pp'],D['pg'],D['go']; YB=9.37; UP=9.5
    if contorno:                                          # ---- i pezzi fermi: un pezzo di vasca con la piletta, il raccordo con il tubo dell'altra vasca (tagliato), un pezzo di muro con il suo tubo
        O['lavello']=pezzo_v('lavello',[(5.56,18.82),(6.18,18.82),(6.5,19.08),(8.0,19.16)]+arco(9.0,20.95,1.75,1.75,-90,-6,8)+[(10.80,21.3),(10.69,21.3)]+arco(9.0,20.95,1.64,1.64,-6,-90,8)+[(8.0,19.26),(6.46,19.18),(6.14,18.92),(5.56,18.92)],D['ac'],168)
        p=pezzo_v('piletta',[(1.95,14.55),(2.23,14.55),(2.25,14.58),filo_v(14.60,15.98,2.39,FL4),(2.5,16.05),(3.2,16.15),(4.6,16.48),(5.22,16.95),(5.31,17.25),filo_v(17.32,18.78,5.45,FR4),(5.45,18.83),(5.45,19.04),(6.02,19.04),(6.05,19.07),(6.05,19.19),(6.0,19.22),(5.05,19.22),(5.0,19.17),(4.97,17.25),(4.45,16.80),(3.1,16.45),(1.95,16.20)],pp,72)
        L=[pezzo_v('anello_piletta',[(5.55,17.40),(6.4,17.40),(6.62,17.53),(6.65,17.65,'c'),(6.65,18.36,'c'),(6.62,18.49),(6.5,18.62),(5.55,18.62),filo_v(18.58,17.44,5.35,fem(FR4))],pg,96,.16,dis=CO3),pezzo_v('gomma_sotto',[(5.55,18.625),(6.12,18.625),(6.12,18.815),(5.55,18.815)],go,72),pezzo_v('gomma_sopra',[(5.60,18.925),(6.0,18.925),(6.0,19.035),(5.60,19.035)],go,72),pezzo_v('bordo_acciaio',[(5.02,19.225),(6.05,19.225),(6.12,19.20),(6.14,19.23),(6.05,19.30),(5.9,19.32),(5.02,19.32)],D['ac'],72)]
        for o in L: o.parent=p
        O['piletta']=p
        r=pezzo_v('raccordo',[(0,5.05),(2.22,5.05),(2.25,5.08),filo_v(5.10,6.50,2.39,FL4),(2.27,6.56),(2.50,6.60),(2.62,6.72),(2.62,11.98),(2.50,12.10),(2.0,12.14),(2.0,14.0),(2.25,14.0),(2.27,14.02),(2.27,14.23),(2.25,14.25),(0,14.25)],pp,72); b=attacco_40(.0,pp,72,2.46,5.2); b.matrix_world=SX(0,YB); fondi_m(r,[b]); v1=pezzo_v('t',[(0,4.),(1.82,4.),(1.82,6.8),(2.24,7.25),(2.24,11.5),(1.82,11.9),(1.82,15.),(0,15.)],pp,64); v2=buco_40(.6,pp,5.2,1.80); v2.matrix_world=SX(0,YB); scava_m(r,[v1,v2])
        for o in (ghiera_112('ghiera_piletta',pg,UP),piatta_112('guarn_piletta',go,UP)): o.parent=r
        for o in (gomma_40('cono_vasca',go),): o.matrix_world=SX(-5.2,YB); figlio(o,r)
        g=ghiera_40('ghiera_vasca',pg,5.2); g.matrix_world=SX(0,YB); figlio(g,r); O['raccordo']=r
        t=pezzo_v('tubo_vasca',[(1.82,3.62),(2.0,3.62),(2.0,10.5),(1.82,10.5)],pp,64); t.matrix_world=SX(0,YB); O['tubo_vasca']=t
        B=lambda n_,x0,x1,y0,y1,z0,z1,m,s=0.: bl(n_,W+x0,W+x1,y0,y1,z0,z1,m,s); foro=lambda q=0.: di_lato(pezzo_v('t',[(0,W-.5),(2.91+q,W-.5),(2.91+q,W+6.31),(2.51,W+6.7),(2.51,W+12),(0,W+12)],D['ml'],64))
        m1=B('mattone',1.6,8.5,-3.3,3.3,-6.5,6.5,D['ma']); unisci(m1,B('t',1.6,8.5,4.0,6.5,-6.5,6.5,D['ma']),B('t',1.6,8.5,-6.5,-4.0,-6.5,6.5,D['ma'])); scava_m(m1,[foro()]); ml=B('malta',1.6,8.5,3.3,4.0,-6.5,6.5,D['ml']); unisci(ml,B('t',1.6,8.5,-4.0,-3.3,-6.5,6.5,D['ml'])); iz=scava_m(B('intonaco',0,1.6,-6.5,6.5,-6.5,6.5,D['iz']),[foro(.05)])
        for o in (ml,iz): figlio(o,m1)
        O['muro']=m1; O['tubo_muro']=di_lato(pezzo_v('scarico_muro',[(2.53,W+.2),(2.90,W+.2),(2.90,W+6.3),(2.50,W+6.7),(2.50,W+9.8),(2.32,W+9.8),(2.32,W+6.4),(2.53,W+6.1)],D['gr'],64))
        O['gomma_muro']=di_lato(pezzo_v('gomma_muro',[(2.005,W+.05),(2.86,W+.05),(2.86,W+.195),(2.525,W+.20),(2.525,W+3.0),(2.42,W+3.2),(2.28,W+3.2),(2.005,W+2.9),(2.005,W+2.6),(2.20,W+2.3),(2.20,W+2.1),(2.005,W+1.8),(2.005,W+1.5),(2.20,W+1.2),(2.20,W+1.0),(2.005,W+.7)],go,64))
    O['guarn_su']=piatta_112('guarnizione_su',go); O['ghiera_su']=ghiera_112('ghiera_su',pg)
    # ---- il corpo: collo con il bordo in alto, attacco di lato, filetto del bicchiere in basso
    c=pezzo_v('sifone',[(0,-7.40),(3.40,-7.40),(3.46,-7.35),filo_v(-7.31,-6.20,3.66,FB4),(3.47,-6.12),(3.47,-4.99),(3.54,-4.95),(3.57,-4.86),(3.57,-4.5),(3.49,.70)]+arco(3.0,1.73,.45,.45,0,90,6)+[(2.12,2.20),(2.0,2.28),(2.0,4.50),(2.25,4.50),(2.27,4.52),(2.27,4.73),(2.25,4.75),(0,4.75)],pp,80)
    a=di_lato(pezzo_v('t',[(0,2.4),(2.10,2.4),(2.10,3.36),(2.80,3.36),(2.80,3.93),(2.45,4.08),filo_v(4.16,5.38,2.62,FG4),(2.45,5.45),(0,5.45)],pp,72)); fondi_m(c,[a])
    d=pezzo_v('t',[(0,-8.),(3.19,-8.),(3.19,-7.30),(3.18,-6.),(3.18,1.35)]+arco(2.68,1.40,.50,.50,0,90,5)+[(0,1.90)],pp,80); e=pezzo_v('t',[(0,1.6),(1.65,1.6),(1.65,6.),(0,6.)],pp,64); f=di_lato(buco_40(2.2,pp,5.45)); scava_m(c,[d,e]); scava_m(c,[f])
    q=pezzo_v('pescante',[(1.65,-11.6),(1.86,-11.6),(1.90,-11.55),(1.90,1.899),(1.65,1.899)],pp,64); q.parent=c
    segno_v(c,[(3.572,-4.55),(3.552,-3.3)],D['pn'],252.,.42); O['corpo']=c
    # ---- di lato: gomma a cono, ghiera, tubo fino a dentro il muro, rosone
    O['gomma_lato']=di_lato(gomma_40('gomma_lato',go),5.45); g=ghiera_40('ghiera_lato',pg,5.45); g.data.transform(GX()); O['ghiera_lato']=g
    O['tubo']=di_lato(pezzo_v('scarico',[(1.82,3.87),(2.0,3.87),(2.0,W+3.6),(1.82,W+3.6)],pp,64)); O['rosone']=di_lato(pezzo_v('rosone',[(2.04,W-1.12),(2.9,W-1.05),(3.95,W-.62),(4.36,W-.25),(4.45,W-.004),(4.26,W-.004),(4.18,W-.17),(3.84,W-.46),(2.84,W-.87),(2.04,W-.94)],pg,120))
    # ---- in basso: guarnizione sul gradino, bicchiere con la sua acqua (per ultimi: nel taglio l'acqua va disegnata dopo tutti gli altri)
    O['guarnizione']=pezzo_v('guarnizione',[(3.27,-7.832),(3.52,-7.832),(3.54,-7.80),(3.54,-7.436),(3.52,-7.404),(3.27,-7.404),(3.25,-7.436),(3.25,-7.80)],go,72)
    b=pezzo_v('bicchiere',[(0,-14.65)]+arco(.82,-12.154,2.6,2.496,-90,0,9)+[(3.50,-9.0),(3.52,-8.50),(3.84,-8.06),(4.2,-7.90),(4.36,-7.82),(4.42,-7.70),(4.42,-7.52,'c'),(4.42,-5.32,'c'),(4.42,-5.17),(4.36,-5.06),(4.2,-5.0),(3.78,-5.0),(3.72,-5.07),(3.71,-6.16),filo_v(-6.20,-7.31,3.56,fem(FB4,alto=.14)),(3.72,-7.36),(3.72,-7.835),(3.23,-7.835),(3.21,-8.0),(3.18,-9.0)]+arco(.46,-11.814,2.6,2.496,0,-90,9)+[(0,-14.31)],pp,120,.13,dis=CO3)
    segno_v(b,[(4.425,-6.55),(4.425,-5.25)],D['pn'],252.,.42)
    if acqua_:
        w=pezzo_v('acqua',[(0,-14.303)]+arco(.46,-11.814,2.592,2.488,-90,0,9)+[(3.172,-9.0),(3.202,-8.0),(3.215,-7.90),(0,-7.90)],D['aq'],64); h=pezzo_v('pescante',[(1.644,-11.606),(1.906,-11.606),(1.906,-7.90),(1.644,-7.90)],D['vu'],64); bm=bmesh.new(); bm.from_mesh(h.data); bmesh.ops.reverse_faces(bm,faces=bm.faces); bm.to_mesh(h.data); bm.free()
        for o,n_ in ((w,'zz_acqua'),(h,'zz_vuoto')): o.name=n_; o.parent=b
    O['bicchiere']=b
    if acqua_: a=pezzo_v('acqua',[(1.907,-7.90),(3.215,-7.90),(3.24,-7.80),(3.24,-7.42),(3.183,-7.38),(3.172,-6.),(3.172,LA4-.01),(1.907,LA4-.01)],D['aq'],64); unisci(a,pezzo_v('t',[(0,-7.90),(1.643,-7.90),(1.643,LA4-.01),(0,LA4-.01)],D['aq'],64)); O['acqua']=a
    bpy.context.view_layer.update(); return O
