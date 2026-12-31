
exec(compile(open('/home/claude/corso/lezioni/comuni/spaccato.py').read(),'spaccato.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/comuni/bagno_tagliato.py').read(),'bagno_tagliato.py','exec'),globals())
_evo=__import__('os').environ.get
C1R=eval(_evo('CAM1R','((206,78,262),(160,6,-14),50,16,(190,12,0))')); C1O=eval(_evo('CAM1O','((70,150,560),(-4,14,-30),42,16,(0,10,0))')); XM=-178.; XD=216.; XCO=-207.; YCO=-9.2; PEN=.025; YF=-15.5
def mezzo_tubo(P,R,sp,m,nome,n=26,sm=6.):
    C=[Vector(c) for c in (curva([Vector(p) for p in P],.35,sm) if len(P)>2 else P)]; V=[]; F=[]; k=n+1; w=2*k
    for i,c in enumerate(C):
        t=(Vector(C[min(i+1,len(C)-1)])-Vector(C[max(0,i-1)])).normalized(); a=Vector((-t.y,t.x,0))
        for rr in (R,R-sp): V+=[tuple(v3(*(c+a*(rr*math.cos(math.pi*j/n))-Vector((0,0,1))*(rr*math.sin(math.pi*j/n))))) for j in range(k)]
    for i in range(len(C)-1):
        b=i*w
        for j in range(n): F+=[(b+j,b+j+1,b+w+j+1,b+w+j),(b+k+j+1,b+k+j,b+w+k+j,b+w+k+j+1)]
        F+=[(b,b+w,b+w+k,b+k),(b+n,b+k+n,b+w+k+n,b+w+n)]
    e=(len(C)-1)*w; F+=[(j,k+j,k+j+1,j+1) for j in range(n)]+[(e+j,e+j+1,e+k+j+1,e+k+j) for j in range(n)]
    o=oggetto(nome,V,F,m); o['nome']=nome; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); [setattr(q,'smooth',q.calc_face_angle(0)<.7) for q in bm.edges]; bm.to_mesh(o.data); bm.free(); return o
def wc_tagliato(lato):
    prima=set(bpy.data.objects); exec(compile(open('/home/claude/corso/lezioni/F04/riprese.py').read(),'F04','exec'),globals()); Z=importa('F04',togli=('cas','telo'),nomi=NF); S=vaso_taglio(Z,tubo_=False); acqua_vaso(S,23.2); buoni=('t.vaso','t.sedile','acqua','acqua_pelo','vaso'); G=[]
    for o in [o for o in bpy.data.objects if o not in prima]:
        if o.type!='MESH': continue
        if o.get('nome') in ('t.vaso',) or o in (S.F.o,) or (S.pelo is not None and o is S.pelo): G.append(o)
        elif not o.hide_render and o.get('nome') not in ('t.vaso',): o.hide_render=True
    bpy.context.view_layer.update(); W_={o:o.matrix_world.copy() for o in G}; E=bpy.data.objects.new('wc_g',None); bpy.context.scene.collection.objects.link(E)
    for o in G: o.parent=E; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=W_[o]
    [o.__setitem__('nome','wc' if o.get('nome')=='t.vaso' else 'acqua_wc') for o in G]; x0=XM if lato>0 else XD; A=Matrix(((0,0,float(lato),x0),(0,1,0,0),(1,0,0,.0),(0,0,0,1))); E['x']=x0
    def su(h): E.matrix_world=W0@Matrix.Translation((0,h,0))@A@W0.inverted()
    su(0.); return E,G,su
def fetta_wc(o): return o
def casa_o(cam,vicino,rialzo=False):
    luce_stanza('apartment',330,.62,[('finestra',(-14,-42,26),(0,-3,2),(16,16),9500,(1,.985,.95)),('riempi',(30,-36,8),(0,0,-1),(14,14),3600,(.95,.975,1)),('alto',(0,-8,30),(0,2,0),(34,10),3800,(1,.98,.95))]); D={}; L=M_LAT(); gr=D['pp']=mat('pp_o',c=(.33,.34,.35),r=.42,coat=.1)[0]; ma=M_MAS(); ce=M_CEM(); PV=smalto_s((.50,.48,.43),'pavim_o'); PW=smalto_s((.40,.56,.60),'smalto10'); PO=(62.,142.)
    # --- il solaio
    bl('solaio',-224.9,232,-19.5,YF-.05,-150,0,ce); x=-224.9
    while x<232:
        bl('solaio',x,min(232,x+10),-35.6,-19.4,-150,-.02,ce); a,b=x+10,min(232,x+50)
        if b-a>18 and a>XM-14: pignatta(a,b,-35.6,-19.5,-100,-.01,max(1,round((b-a)/10)),2,1.1,L,'solaio')
        elif b-a>6: bl('solaio',a,b,-35.6,-19.4,-150,-.02,ce)
        x+=50
    bl('intonaco',-190,215,-37.1,-35.6,-150,0,M_INT()); bl('parete',-190,XD,-300,-37.1,-152,-150,M_PARETE((.78,.72,.62)),0); bl('muro',XD,XD+12.4,-300,-36.5,-150,-.02,M_MALTA(),0); bl('soffitto_sotto',-190,215,-37.6,-37.1,-150,-.1,M_PARETE((.86,.84,.80)),0)
    # --- il muro di fondo, con le piastrelle e la porta
    for a,b in ((XM,PO[0]-6),(PO[1]+6,XD)): mattonelle(a,b,0,120,0,20,PW,.3,1.,'piastrelle',True,-149.)
    mattonelle(PO[0]-6,PO[1]+6,212,232,0,20,PW,.3,1.,'piastrelle',True,-149.); bl('muro_fondo',XM,XD,120,240,-160,-149.4,M_PARETE((.84,.83,.79)),0); le=mat('porta_o',c=(.60,.52,.42),r=.42,coat=.15)[0]; lb=mat('porta_o2',c=(.72,.70,.65),r=.40,coat=.15)[0]
    for a,b in ((PO[0]-7,PO[0]+1),(PO[1]-1,PO[1]+7)): bl('porta',a,b,0,216,-150,-146.6,lb,.4)
    bl('porta',PO[0],PO[1],.6,210,-151,-148.4,lb,.3)
    for y0,y1 in ((14,92),(108,200)): bl('porta',PO[0]+11,PO[1]-11,y0,y1,-149,-147.7,lb,.5)
    ac=mat('acc_o',c=(.62,.62,.63),m=1.,r=.24)[0]; mz=tubo_s([(PO[0]+8,100,-148),(PO[0]+8,100,-143.4),(PO[0]+20,100,-143.2)],.95,.2,ac,'porta',1.2,cavo=False,n=20)
    # --- i muri di lato: laterizio, intonaco. A sinistra c'è il cavedio con la colonna
    for x0,x1,xi in ((-190.4,-179.6,(-179.6,XM)),(XD+1.4,XD+12.4,(XD,XD+1.4))):
        O=pignatta(x0,x1,YF,240,-150,-.02,1,21,1.1,L,'muro'); O.append(bl('intonaco2',xi[0],xi[1],0 if x0<0 else YF,240,-150,0,M_PARETE((.84,.83,.79)),0)); D['muro_sx' if x0<0 else 'muro_dx']=O
    bl('muro',-236,-225,-300,240,-150,-.02,M_MALTA(),0); bl('cavedio',-225,-190.4,-300,240,-34,-30,mat('cav_o',c=(.30,.29,.27),r=.95)[0],0); bl('muro',-190.4,-179.6,-300,-37.1,-150,-.02,M_MALTA(),0)

    zc=-9.; tubo_s([(XCO,240,zc),(XCO,-300,zc)],5.5,.32,gr,'colonna',cavo=True)
    yb=15.5 if vicino else YCO; tubo_s([(XCO,yb+13,zc),(XCO,yb-11,zc)],6.25,.75,gr,'colonna',cavo=True); [tubo_s([(XCO,yb+13+q,zc),(XCO,yb+11.4+q,zc)],6.9,1.3,gr,'colonna',cavo=True) for q in (0,-22.4)]
    xa=XCO+4.; mezzo_tubo([(xa-3,yb-.4,0),(xa+9,yb+.1,0)],6.25,.75,gr,'colonna')
    # --- il massetto e le piastrelle
    D['mas']=bl('massetto',XM-.0,XD,YF,-1.1,-149,0,ma,.0); D['pav']=mattonelle(XM,XD,-149,0,0,29.6,PV,.35,1.1,'pavimento'); D['PV']=PV
    cam_cm(*cam); return D
@ripresa
def o01_colonna():
    E,G,su=wc_tagliato(1); D=casa_o(C1O,True); gr=D['pp']; go=mat('gomma_o',c=(.03,.03,.032),r=.5)[0]
    fora(D['muro_sx'],lambda: tubo_s([(-194,15.7,0),(-170,17.6,0)],5.75,.1,M_LAT(),'t',cavo=False),-195,-170,10,24,-6,1); mezzo_tubo([(XCO+9.,15.9,0),(XM+7.6,17.9,0)],5.5,.32,gr,'tubo_wc'); mezzo_tubo([(XM+2.4,17.7,0),(XM+8.2,18.0,0)],5.95,.44,go,'manicotto')
    [bl('muro',-190.5,-179.5,a,b,-7,-.03,M_MALTA(),.0) for a,b in ((10.2,11.0),(22.6,23.4))]; return dict(n=1,anim=lambda f: None,camp=24,lastra=96)
RIA=12.
def ytu(x): return YCO+(x-XCO)*PEN
def lontano1(cam,alza):
    E,G,su=wc_tagliato(-1); D=casa_o(cam,False); gr=D['pp']; go=mat('gomma_o',c=(.03,.03,.032),r=.5)[0]; L=M_LAT(); XV=XD+6.6; yv=ytu(XV)
    fora([D['mas']],lambda: tubo_s([(XM-20,ytu(XM-20),0),(XD+20,ytu(XD+20),0)],5.62,.1,L,'t',cavo=False),XM-20,XD+20,-16,3,-6,1)
    fora(D['muro_sx'],lambda: tubo_s([(-196,ytu(-196),0),(-174,ytu(-174),0)],5.75,.1,L,'t',cavo=False),-196,-174,-16,-2,-6,1); fora(D['muro_dx'],lambda: bl('t',XD-1,XD+12.9,yv-6.6,34,-6.4,1,L,.0),XD-1,XD+13,yv-7,35,-6.4,1); M=M_MALTA(); [bl('muro',*q,M,.05) for q in ((XD+.05,XD+12.35,yv-7.4,yv-6.5,-6.4,-.03),(XD+.05,XD+12.35,33.2,34.1,-6.4,-.03),(XD+11.9,XD+12.4,yv-6.6,33.4,-6.4,-.03),(XD+.05,XD+12.35,yv-6.6,33.4,-6.9,-6.3))]

    xr=XCO+(YCO*-1-5.7-1.1)/PEN; fora(D['pav'],lambda: bl('t',xr,XD+2,-1.4,.7,-6.6,1,L,.0),xr,XD+2,-1.4,.7,-6.6,1); SX=[]; a=XM
    while a<XD:
        x0,x1=max(xr,a+.17),min(XD,a+29.6-.17)
        if x1-x0>1 and not alza: s_=bl('pavimento',x0,x1,-1.05,-.0,-6.55,-.02,D['PV'],.05); SX.append((s_,x0))
        a+=29.6

    P=mezzo_tubo([(XCO+9.,ytu(XCO+9.),0),(XV-6.,ytu(XV-6.),0)],5.5,.32,gr,'tubo_lungo',n=26); V0=np.empty(len(P.data.vertices)*3,np.float32); P.data.vertices.foreach_get('co',V0); V0=V0.reshape(-1,3)
    q=mezzo_tubo([(XM-14,-9,0),(XD+2,-9,0)],5.6,5.5,D['mas'].data.materials[0],'massetto',n=20); Q0=np.empty(len(q.data.vertices)*3,np.float32); q.data.vertices.foreach_get('co',Q0); Q0=Q0.reshape(-1,3); Q0[:,2]+=(np.array([ytu(float(x)) for x in Q0[:,0]/K])+9)*K; Q0[:,2]=np.minimum(Q0[:,2],-1.15*K); Q0[:,1]+=.03*K
    gom=mezzo_tubo([(XD-7.6,18,0),(XD-1.6,18,0)],5.95,.44,go,'manicotto'); A0=gom.matrix_world.copy()
    def sale(h): return mezzo_tubo([(XD-7.4,18+h,0),(XV,18+h,0),(XV,yv,0),(XV-7.,ytu(XV-7.),0)],5.5,.32,gr,'tubo_wc',sm=6.4)
    T=[sale(RIA*i/12) for i in range(13)]

    RI=bl('rialzo',XM,XD,.02,RIA-1.1,-149,-.06,m_spac('rialzo_o',(.60,.575,.52),(.68,.655,.60),.95,4.,.8,.03,((.54,.52,.47),(.74,.72,.67)),9.),.0); fora([RI],lambda: tubo_s([(XM-20,ytu(XM-20),0),(XD+20,ytu(XD+20),0)],5.62,.1,L,'t',cavo=False),XM-20,XD+20,-16,3,-6,1); R0=np.empty(len(RI.data.vertices)*3,np.float32); RI.data.vertices.foreach_get('co',R0); R0=R0.reshape(-1,3); bpy.context.view_layer.update(); RB=RI.matrix_world.translation.z
    PN=mattonelle(XM,XD,-149,0,0,29.6,smalto_s((.50,.48,.43),'pavim_o'),.35,1.1,'pavimento_nuovo'); bpy.context.view_layer.update(); PM=[o.matrix_world.copy() for o in PN]
    def anim(f):
        c=1. if alza else sm(fra(f,15,54)); xf=XV-6.-(XV-6.-XCO-9.)*c; X=V0.copy(); xb=np.maximum(X[:,0]/K,xf); X[:,2]+=((xb-X[:,0]/K)*PEN)*K; X[:,0]=xb*K; P.data.vertices.foreach_set('co',X.ravel()); P.data.update(); P.hide_render=c<=0.; [setattr(o,'hide_render',xf<x0+12) for o,x0 in SX]
        X=Q0.copy(); xb=np.minimum(X[:,0]/K,xf); X[:,2]+=((xb-X[:,0]/K)*PEN)*K; X[:,2]=np.minimum(X[:,2],-1.15*K); X[:,0]=xb*K; q.data.vertices.foreach_set('co',X.ravel()); q.data.update(); q.hide_render=c>=1.
        r=sm(fra(f,6,34)) if alza else 0.; h=RIA*r; su(RIA+64*(1-sm(fra(f,38,66))) if alza else 64*sm(fra(f,2,15))); vc=(f>=37) if alza else (f<=14); [setattr(o,'hide_render',not vc) for o in G]
        k=min(12,int(round(r*12))); [setattr(o,'hide_render',i!=k) for i,o in enumerate(T)]; gom.matrix_world=Matrix.Translation(v3(0,h,0))@A0
        RI.hide_render=r<=.01; X=R0.copy(); X[:,2]=np.minimum(X[:,2],(h-1.05)*K-RB); RI.data.vertices.foreach_set('co',X.ravel()); RI.data.update()
        for o,m in zip(PN,PM): o.matrix_world=Matrix.Translation(v3(0,h,0))@m; o.hide_render=r<=.01
    return dict(n=74 if alza else 64,anim=anim,camp=10,lastra=52,mobili=(G+T+[gom,RI]+PN) if alza else G+[P,q]+[o for o,_ in SX],fuori_no=('wc','acqua_wc','tubo_wc','tubo_lungo','massetto','rialzo','pavimento_nuovo','manicotto'),mar=.02)
@ripresa
def o01_lontano(): return lontano1(C1O,False)
@ripresa
def o01_rialzo(): return lontano1(C1R,True)
