
_S4=open('/home/claude/corso/lezioni/F04/nuove18.py').read(); exec(compile(_S4[_S4.index('def dolce4('):_S4.index('# ---------- la mano con il guanto di gomma')]+_S4[_S4.index('def occhiali_fila4'):_S4.index('def stracci_fila4')]+_S4[_S4.index('def sacco_fila4'):_S4.index('def brocca_fila4')],'pezzi_f04','exec'),globals())
CI27=eval(_v7('CAM7I','((-6,88,118),(-57,31,20),38,9,(-60,34,20))'))
class Tappo27:
    def __init__(s,Z):
        s.Z=Z; s.W=Z.MW['f.tappo_isp'].copy(); ar=mat('pvc_t18',c=(.72,.26,.07),r=.42)[0]; ne=mat('gomma_i18',c=(.022,.022,.024),r=.5)[0]; bu=mat('buio_i18',c=(.006,.006,.006),r=1.)[0]; s.FI=[torn9('f.tappo_isp',[(4.05,.02),(4.45,.02),(4.45,-.25),(4.60,-.38),(4.45,-.52),(4.45,-.85),(4.60,-.98),(4.45,-1.12),(4.45,-1.35),(4.05,-1.35)],ar),torn9('f.tappo_isp',[(0,-.28),(4.1,-.28),(4.1,-.40),(0,-.40)],ar),torn9('gomma7',[(4.66,.02),(5.62,.02),(5.70,-.18),(5.58,-.42),(4.74,-.42),(4.64,-.2)],ne)]; f=torn9('f.colonna',[(0,0),(5.15,0),(5.15,.04),(0,.04)],bu); posa9(f,Matrix.Translation((-60,34,18.42))@gx9(90,'X')); f['nome']='f.colonna'; s.PT=Z.oggetti('f.tappo_isp'); s.O=s.PT+s.FI
    def su(s,g): return Matrix.Translation((-60,34,18.2+.6*g/360))@gx9(g,'Z')
    def posa(s,X): s.X=X; s.Z.metti('f.tappo_isp',X@Matrix.Translation((60,-34,-18.2))@s.W); [posa9(o,X@gx9(90,'X')) for o in s.FI]
class Secchio27:
    def __init__(s,an):
        s.s=secchio('#3d79a8'); s.s.rotation_euler=(0,0,.5); s.c=[o for o in s.s.children if o.name.startswith(('manico','impug'))]; s.b=[o.matrix_basis.copy() for o in s.c]; V,F=tornio([(.97,0),(.001,0)],48); s.w=oggetto('fondo_n',V,F,an); s.w['nome']='acqua'; s.O=[s.s]+list(s.s.children)+[s.w]
    def posa(s,p,su=0.,l=0.):
        s.s.location=v3(*p); R=Matrix.Translation(Vector((0,0,2.46)))@Matrix.Rotation(math.radians(108*su),4,'X')@Matrix.Translation(Vector((0,0,-2.46)))
        for o,b in zip(s.c,s.b): o.matrix_basis=R@b
        k=.92+.0131*l; s.w.location=v3(p[0],p[1]+l,p[2]); s.w.scale=(k,k,1); s.w.hide_render=l<.7
    def presa(s,su): a=math.radians(-18.7+108*su); q=Vector((0,24.6+14.3*math.sin(a),14.3*math.cos(a))); return gx9(math.degrees(.5),'Y')@q
nero27=lambda: acqua(sporca=.70,nome='acqua_n',tinta=(.22,.17,.10))
def colonna_m27(L,e=0.,st=1.): tira27(L,Vector((-60,51.4,8))+Vector((-26,-16,34))*e,(0,1,0),(-.97,0,.24),5.5,st,(-.30,-.28,.91),42.)
RIT27=lambda x: float(np.interp(x,(0,12.4,21,79.4,86.4,111),(0,12.4,17,75.4,79.4,104)))
@ripresa
def e07_isp():
    Z=cortile27(CI27,aperto=True,recinto=False); A_,ca=attrezzo('pappagallo'); K_=A_.oggetti('a.pappagallo'); an=nero27(); R_=Cascata((-60,28.6,20.4),r=1.15,y=1.6,v=(0,-12,40),m=an,bocca=(6.2,.9),verso=(1,0,0),seme=3,rompe=.7,sparge=4.); S=Secchio27(an); T=Tappo27(Z); L,D=Mano27('left'),Mano27('right'); pinz=lastra9(0,6.6,.78); SEC=dict(r=.55,indice=(40,0,34,14),medio=(44,0,40,18),zb=.7)
    ST=[(17,23.4,45),(27.5,35.5,60),(40,48,60),(60,66,-60),(70,75.6,-60)]; RIT=[(23.4,27.5,-45),(35.5,40,-60),(48,59,-60),(66,70,60)]; PO=Vector((-60,0,33.6)); FU=Vector((30,0,118))
    def anim(f):
        i=RIT27(f/1.25); g=sum(q*h7(i,a,b) for a,b,q in ST); T.posa(T.su(g)); rp=sum(q*h7(i,a,b) for a,b,q in RIT[:2]+RIT[3:])
        t=(i-38)/12.; R_.posa(t,lambda te: (.10+.90*sm(fra(te,.1,1.)))*(te>0)*(1-sm(fra(te,2.05,2.95)))); lv=.9+18.5*va27(i,40.,62.) if i<93.5 else .75

        lon=lambda s: lon27(PO+Vector((0,22,0)),FU-PO,s,1.25); q=1-lon(1-h7(i,0.,9.5)); vv=lon(h7(i,85.6,93.4)) if i<93.5 else lon(1-h7(i,93.6,100.5)); su=h7(i,82.2,85.) if i<93.5 else 1-h7(i,100.5,102.); alz=9*h7(i,84.4,87.) if i<93.5 else 9*(1-h7(i,97.,100.5)); p=PO.lerp(FU,1-q) if i<11 else PO.lerp(FU,vv)+Vector((0,alz,0)); su=su if i>79 else (1-h7(i,8.8,10.4)); p=p+(Vector((0,7*(1-h7(i,6.5,9.5)),0)) if i<11 else Vector()); S.posa(p,su,lv if i>40 else 0.)

        e=1.75*(1-h7(i,5.6,11.4)); colonna_m27(L,e,1-.6*h7(e,.02,.3)); vede27(L,i>5.7)

        D.pizzico=None; D.forma=None; D.fid=''; D.u0=None; D.pz=None; vis=True; pi=False
        if i<=12.4 or i>79.4:
            c=p+S.presa(su); lato=gx9(math.degrees(.5),'Y').to_3x3()@Vector((1,0,0)); st=1-.7*(h7(i,10.2,11.) if i<50 else (1-h7(i,81.8,82.8)) if i<93.5 else h7(i,102.4,103.2)); b_=h7(i,10.4,12.4) if i<50 else (1-h7(i,79.4,82.2)) if i<93.5 else h7(i,102.6,104.4); tira27(D,c+Vector((26,12,34))*b_,-lato,(.10,.98,.12) if su>.5 else (.2,.62,.75),1.15,st,(.74,.50,.45) if su>.5 else (.55,.45,.70),44.,60.)
        elif 12.4<i<=79.4:
            pi=True; gp=sum(q*h7(i,a,b) for a,b,q in ST); a=math.radians(-34+gp+rp); q2=lon27((-60,34,24),(34,-6,62),1-h7(i,12.4,17.) if i<50 else h7(i,75.4,79.4),1.15); st_=[(23,27.5),(35.5,40),(66,70)]; M=Matrix.Translation((-60+34*q2,34-6*q2,20.6+62*q2+.6*sum(h7(i,x0,x0+1)-h7(i,x1-1,x1) for x0,x1 in st_)))@Matrix.Rotation(a+math.pi,4,'Z')@gx9(90,'X'); ca.matrix_basis=W0@M; D.forma=pinz; D.fid='pinza7'; D.u0=.9; D.pa=150; M3=M.to_3x3(); j=(M3@Vector((1,0,0))).normalized(); su_=(M3@Vector((0,0,-1))).normalized(); su_=su_ if su_.y>0 else -su_; tira27(D,M@Vector((-14.,0,0))+su_*3.3,j,su_,.9,1.,(.94,-.04,.34),42.); vis=12.5<i<79.3
        [setattr(o,'hide_render',not (pi and vis)) for o in K_]; vede27(D,vis)
    return dict(n=140,anim=anim,camp=8,lastra=44,mobili=K_+T.O+R_.oggetti+S.O+L.O+D.O,mar=.03,fuori_no=('mano','pappagallo','f.tappo_isp','secchio'))
class Sporco27:
    def __init__(s,n=96):
        m=mat('melma27',c=(.105,.075,.040),r=.35,coat=.2)[0]; s.n=n; a=2*math.pi*np.arange(n)/n; s.a=np.degrees(a); P=[]; rg=np.random.default_rng(3)
        for q in a: k=.30+.70*(rum(math.cos(q)*2.2,math.sin(q)*2.2,1.,3)>-.18); P.append([((r+dr*k)*math.cos(q),(r+dr*k)*math.sin(q),z-.10*k*(z<-.3)) for r,dr,z in ((5.66,.12,.02),(5.72,.14,-.18),(5.60,.10,-.44),(5.2,.0,-.47),(4.80,-.04,-.45))])
        s.P=np.array(P); k=5; s.o=oggetto('melma27',[(0,0,0)]*(n*k),[(i*k+j,i*k+j+1,((i+1)%n)*k+j+1,((i+1)%n)*k+j) for i in range(n) for j in range(k-1)],m,True); s.o['nome']='gomma7'
    def posa(s,X,puliti=0.,da=0.):
        P=s.P.copy(); d=(da-s.a)%360; q=d<puliti; c=np.array([[5.2*math.cos(math.radians(x)),5.2*math.sin(math.radians(x)),-.30] for x in s.a])[:,None]; P[q]=c[q]*.999; R=np.array(X); scrivi27(s.o,P.reshape(-1,3)@R[:3,:3].T+R[:3,3]); s.o.hide_render=puliti>=359
@ripresa
def e07_tappo():
    Z=cortile27(CI27,aperto=True,recinto=False); an=nero27(); S=Secchio27(an); S.posa((-60,0,33.6),0.,.75); T=Tappo27(Z); M_=Sporco27(); A_,cs=attrezzo('spugna'); OS=A_.oggetti('a.spugna'); L,D=Mano27('left'),Mano27('right'); BAR=dict(r=.64,indice=(14,0,18,8),medio=(20,0,26,12),zb=.5); ORL=dict(r=.95,indice=(36,0,30,12),medio=(40,0,36,16),zb=.6); MO=Matrix.Translation((-37,41,52))@gx9(24,'Y')@gx9(-28,'X')@gx9(180,'Y'); G0=60.
    n_=(MO.to_3x3()@Vector((0,0,1))).normalized(); ex,ey=(MO.to_3x3()@Vector((1,0,0))).normalized(),(MO.to_3x3()@Vector((0,1,0))).normalized(); sp=lastra9(0,7.,1.35)
    def spugna(i):
        a=120-430*va27(i,32.,47.); v=1-h7(i,27.,31.6)+h7(i,48.,53.5); r=Vector((math.cos(math.radians(a)),math.sin(math.radians(a)),0)); c=MO@Vector((r.x*5.3,r.y*5.3,-1.75)); return c+Vector((-34,-6,30))*v,a,v
    def anim(f):
        i=f/1.25; g=G0+90*h7(i,3.4,11.) if i<54 else G0+90*(1-h7(i,66.5,72.))*1.-60*h7(i,74.5,79.5); g=g if i<54 else (G0+90)-90*h7(i,66.5,72.)-60*h7(i,74.5,79.5); X0=T.su(g); fuori=h7(i,11.,20.5)*(1-h7(i,55.,65.)); 
        if fuori<=0: X=X0
        else: a,b=Matrix.Translation((0,0,4.5*min(1.,fuori*5)))@T.su(G0+90),MO; X=MI27(a,b,sm(max(0.,(fuori-.2)/.8))) if fuori>.2 else a
        T.posa(X); M_.posa(X@gx9(0,'X'),0. if i<32 else min(360.,430*va27(i,32.,47.)),120.); M_.o.hide_render=M_.o.hide_render or i>50

        L.forma=None; L.fid=''; L.u0=None; L.pz=None; cs_,a,v=spugna(i); son=26.8<i<53.7; [setattr(o,'hide_render',not son) for o in OS]
        if i<26.4: e=h7(i,20.8,26.); colonna_m27(L,e*1.6,1-.6*h7(e,.02,.3))
        elif i>54.2: e=1-h7(i,54.6,60.); colonna_m27(L,e*1.6,1-.6*h7(e,.02,.3))
        else: ve=(-n_*.96+Vector((-.25,-.05,0))).normalized(); gs=Vector((-.66,-.42,.62)); gs=(gs-ve*gs.dot(ve)).normalized(); ax=ve.cross(gs).normalized();  L.forma=sp; L.fid='spugna7'; L.u0=1.2; L.pa=150; B=Matrix((n_.cross(ax),-n_,ax)).transposed().to_4x4(); cs.matrix_basis=W0@Matrix.Translation(cs_)@B; tira27(L,cs_-n_*3.0,ax,ve,.9,1.,(-.66,-.42,.62),42.,60.)
        vede27(L,not (25.9<i<26.9 or 53.6<i<54.7))

        D.pizzico=None; 
        def aletta(st,via,esce=0.): D.pizzico=BAR; gi=g if i<54 else g+0.; R3=gx9(gi-180-(0 if i<73 else -60*h7(i,72.4,74.3)),'Z').to_3x3(); tira27(D,X@Vector((0,0,2.1))+Vector((8,-2,26))*via+Vector((32,-10,22))*esce,X.to_3x3()@X0.to_3x3().inverted()@R3@Vector((1,0,0)),X.to_3x3()@Vector((0,0,1)),0.,st,(.82,-.08,.56),42.,60.)
        def orlo(st): D.pizzico=ORL; nn=(X.to_3x3()@Vector((0,0,1))).normalized(); r_=Vector((.86,-.46,.20)); r_=(r_-nn*r_.dot(nn)).normalized(); tira27(D,X@Vector((0,0,.8))+r_*5.2,r_.cross(nn),r_,0.,st,(.62,-.62,.48),42.,58.)
        if i<13.: aletta(1.,0.)
        elif i<18.: aletta(1.,0.); A1=dati27(D); orlo(1.); fra27(D,A1,dati27(D),h7(i,13.,18.))
        elif i<58.5: orlo(1.)
        elif i<64.5: orlo(1.); A1=dati27(D); aletta(1.,0.); fra27(D,A1,dati27(D),h7(i,58.5,64.5))
        else: aletta(1-.6*(h7(i,72.2,72.8)-h7(i,73.8,74.5))-.6*h7(i,79.6,80.6),h7(i,80.4,83.6),h7(i,81.8,88.))
        vede27(D,i<87.8)
    return dict(n=111.25,anim=anim,camp=8,lastra=44,mobili=T.O+[M_.o]+OS+L.O+D.O,mar=.03,fuori_no=('mano','f.tappo_isp','gomma7'))
MI27=lambda a,b,k: (lambda p,q: Matrix.Translation(p[0].lerp(q[0],k))@p[1].slerp(q[1],k).to_matrix().to_4x4())(a.decompose(),b.decompose())
# ---------- la molla dalla colonna al sacco (all'indietro: dal sacco alla colonna) ----------
CT7=eval(_v7('CAM7X','((24,98,136),(-37,22,26),38,10,(-40,36,32))'))
FILO27=dolce27([(-9.,5.5,22.),(-6.5,8.5,30.),(-13.,12.,37.),(-20.,17.,34.5),(-20.5,28.,34.),(-27.,39.5,36.5),(-38.,44.,38.5),(-49.,41.,35.),(-57.,36.,26.5),(-60.,34.,18.5),(-60.3,31.,11.5),(-60.3,20.,8.2),(-60.3,-8.,8.)],.5); _w27=np.r_[0,np.cumsum(np.linalg.norm(np.diff(FILO27,axis=0),axis=1))]; LF27=float(_w27[-1]); LO27=float(_w27[np.argmin(np.abs(FILO27[:,2]-18.5)+np.abs(FILO27[:,1]-34)*.5)])
@ripresa
def e07_tira():
    Z=cortile27(CT7,aperto=True,recinto=False); Z.mostra('f.tappo_isp',False); T=Tappo27(Z); [setattr(o,'hide_render',True) for o in T.O]; S=Secchio27(nero27()); S.posa((-60,0,33.6),0.,2.2); sacco_fila4(); sa=bpy.data.objects.get('sacco_f') or [o for o in bpy.data.objects if o.name.startswith('sacco_f')][0]; sa.matrix_world=W0@Matrix.Translation((-14,0,30))@Matrix.Diagonal((1.32,1.10,1.32,1)); [o.__setitem__('nome','sacco7') for o in sa.children]; g_=matassa27(-14,30,9.5,2.6,.6,3.0); mc=Molla27(lung27(g_),punta=False); mc.posa(g_); M=Molla27(LF27+1.); L,D=Mano27('left'),Mano27('right'); q0=carta_bagnata(.55,4,'f.tappo'); q1=carta_bagnata(.42,9,'f.tappo')
    tip=lambda i: LF27+62-110*va27(i,1.,46.) if i<46 else LF27+62-110+0*(i-46)-58*sm(va27(i,46.,60.))-(LF27-48-58-14)*sm(va27(i,58.,68.))
    def corsa(i,fase): k=((i-1)/9.+fase)%1.; return (-22*(k/.5-.5),1.) if k<.5 else (-22*(.5-sm((k-.5)/.5)),1-.55*math.sin(math.pi*(k-.5)/.5))
    def su(H,s_,st,el): c,t=posto27(FILO27,s_); tira27(H,c,t,None,.98,st,el,44.,58.); return c
    def anim(f):
        i=f/1.25; s=tip(i); P=FILO27 if s>=LF27 else taglia27(FILO27,max(s,14.)); M.posa(P,-360.*(max(s,14.)-lung27(P))/M.p+7.*i*4); 
        if M.c: M.c.hide_render=s>=LF27
        o1,s1=corsa(i,.0) if 1<i<47 else (11.,1.); o2,s2=corsa(i,.5) if 1<i<47 else (0.,1.); k=h7(i,46.,49.); a1=min(LO27-13+o1,s-7.) if i<47 else max(24.,min(LO27-24.,s-7.)); a2=min(LO27-39+o2,s-20.) if i<47 else max(17.,min(LO27-39.,s-22.)); vs=h7(i,60.,67.); su(L,max(20.,a1),s1*(1-.5*h7(i,59.,61.)),(.66,.62,.42)); su(D,max(14.,a2),s2*(1-.6*h7(i,55.,57.)),(.88,.40,.26))
        if i>55.: v=h7(i,56.,63.); c,t=posto27(FILO27,max(14.,a2)); tira27(D,c+Vector((66,30,14))*v+Vector((0,7,0))*math.sin(math.pi*v),t,None,.98,.4,(.88,.40,.26),44.,58.)
        if i>59.5: v=h7(i,60.5,68.); c,t=posto27(FILO27,max(20.,a1)); tira27(L,c+Vector((64,36,24))*v+Vector((0,9,0))*math.sin(math.pi*v),t,None,.98,.5-.1*v,(.66,.62,.42),44.,58.)
        c,t=posto27(FILO27,max(14.6,min(s,LF27)-.7)); 
        for o,r,dx in ((q0,.0,0.),(q1,1.9,1.6)): o.location=v3(*(Vector(P[-1])+t*(.8+dx)+Vector((0,-1.4-dx*.5,0)))); o.rotation_euler=(.4+r,.3*math.sin(i*.8),r); o.hide_render=s>LO27+4 or i<46.5
    return dict(n=86.25,anim=anim,camp=8,lastra=44,mobili=M.O+[q0,q1]+L.O+D.O,mar=.03,fuori_no=('mano','f.tappo'))
