

exec(compile(open('/home/claude/corso/lezioni/comuni/mano_telefono.py').read(),'mano_telefono.py','exec'),globals())
# ---------- il telefono in mano: il cliente è sempre il signor Bruno ----------
T_MES27='Buongiorno, sono Mario, l’idraulico. Ha passato la carta sotto il lavabo? È asciutta?'
@ripresa
def o04_parla(): return chat_mano(80,'Signor Bruno',((-20,'sx','È già venuto un altro, e non ha risolto niente!'),(64,'dx','Capisco. Mi faccia vedere, partiamo da capo insieme.')),((5,28,'Si calmi',17),(32,63,'Capisco. Mi faccia vedere, partiamo da capo insieme.',0)))
@ripresa
def o04_danno(): return chat_mano(78,'Signor Bruno',((4,'dx','img:'+foto_di('o04_piastrella',44)+'|.30,.28,.86,.94'),(41,'dx','Ho rotto una piastrella. Mi scusi. La cambio io.'),(60,'sx','Grazie per avermelo detto.')),((12,40,'Ho rotto una piastrella. Mi scusi. La cambio io.',0),))
@ripresa
def o04_messaggio(): return chat_mano(84,'Signor Bruno',((50,'dx',T_MES27),(68,'sx','Sì, tutto asciutto. Grazie!')),((8,49,T_MES27,0),),sotto='tre giorni dopo')
@ripresa
def o04_goccia(): return chat_mano(70,'Signor Bruno',((-40,'dx',T_MES27),(-20,'sx','No, c’è una goccia sotto la leva.'),(40,'dx','Passo domani. E non paga niente.'),(56,'sx','Grazie mille!')),((10,39,'Passo domani. E non paga niente.',0),),sotto='tre giorni dopo')
# ---------- le cose del cliente: stanno sotto il lavabo, nello stesso bagno del telo. Sono le stesse di A09, posate per terra ----------
POSTI27={'cas.secchio':(-27.,31.,0.),'cas.candeggina':(-3.,35.,-14.),'cas.spray':(17.,37.,-66.),'cas.scatola':(47.,33.,-9.)}
FONDO27={'cas.secchio':(20.,15.36,32.35),'cas.candeggina':(1.,13.68,44.15),'cas.spray':(12.,14.52,47.5),'cas.scatola':(44.9,14.2,25.7)}
def tr27(x,y=0.,z=0.): return Matrix.Translation(Vector((x,y,z)) if not hasattr(x,'__len__') else Vector(x))
def cose27():
    Q=importa('A09',solo=('cas.secchio','cas.candeggina','cas.spray','cas.scatola')); M={}
    for i,(x,z,g) in POSTI27.items(): a=Vector(FONDO27[i]); M[i]=tr27(x,.02,z)@Matrix.Rotation(math.radians(g),4,'Y')@tr27(-a)@Q.MW[i]; Q.libera(i); Q.metti(i,M[i])
    return Q,M
CAM_VIA27=((14,104,176),(9,11.5,31),38,10,(0,12,38))
def va27(i,a,b): return sm(min(1.,max(0.,fra(i,a,b))))
def lontano27(i,a,b,d,su=9.):
    t=min(1.,max(0.,fra(i,a,b))); e=t*t*(1.6-.6*t); return Vector(d)*e+Vector((0,su*sm(min(1.,t*2.6)),0))
@ripresa
def o04_via():
    Z=altra18('E01')['bagno_e01'](); Z.mostra('bacinella',False); cam_cm(*eval(os.environ.get('CAMV27','CAM_VIA27'))); Q,M0=cose27(); L={i:Q.oggetti(i) for i in POSTI27}
    [setattr(o,'hide_render',True) for o in L['cas.secchio'] if 'acqua' in o.material_slots[0].material.name]; x0,z0,_=POSTI27['cas.secchio']; PV=Vector((x0,12.8,z0)); MA=[o for o in L['cas.secchio'] if 'plastica_rossa' not in o.material_slots[0].material.name and 'acqua' not in o.material_slots[0].material.name]; bpy.context.view_layer.update(); MB=[o.matrix_world.copy() for o in MA]; SB=bpy.data.objects.new('secchio27',None)
    H1=Pizzico18('left'); H2=Pugno18('right',2.0,nuda=True); H3=Pizzico18('right'); H4=mano_sb('left'); H5=mano_sb('right'); nm18([H2.H.mo],'mano_cliente9')
    sp=Vector((POSTI27['cas.spray'][0],0,POSTI27['cas.spray'][1])); ca=Vector((POSTI27['cas.candeggina'][0],0,POSTI27['cas.candeggina'][1])); bx=Vector((47.3,0,31.3))
    def anim(f):
        i=f/1.25; D1=lontano27(i,9.6,19.5,(-58,26,104)); D2=lontano27(i,20.,30.,(66,22,96)); D3=lontano27(i,29.,39.,(30,20,136)); D4=lontano27(i,44.,56.,(26,16,150),7.)
        for k,D,b in (('cas.secchio',D1,19.4),('cas.spray',D2,29.9),('cas.candeggina',D3,38.9),('cas.scatola',D4,55.6)): Q.metti(k,tr27(D)@M0[k]); [setattr(o,'hide_render',bool(i>b or 'acqua' in o.material_slots[0].material.name)) for o in L[k]]
        th=104*va27(i,6.6,10.6); Rx=tr27(PV)@Matrix.Rotation(-math.radians(th),4,'X')@tr27(-PV); bpy.context.view_layer.update()
        for o,m in zip(MA,MB): o.matrix_world=W0@tr27(D1)@Rx@W0.inverted()@m
        g=Rx@Vector((x0,10.35,z0+9.35)); v=1-va27(i,.4,5.4); e=va27(i,6.6,10.6); a=math.radians(34+56*e); as_=Vector((0,math.cos(a),-math.sin(a))); H1.tieni(g+D1,as_,dita18(as_,Vector((-.30,.62,.78)).lerp(Vector((-.22,1.,.34)),e),False),.80,Vector((-.52,.62,.62)).lerp(Vector((-.42,.78,.50)),e),via=tuple(Vector((-30,34,60))*v),apre=1-va27(i,4.6,6.4),lungo=80.); H1.H.mo.hide_render=i<.5 or i>19.3
        v=1-va27(i,12.4,18.4); H2.tiene(sp+Vector((.6,17.6,-.3))+D2+Vector((60,16,34))*v,(.06,1,.10),(.93,.06,-.34),(.80,.10,.58),R=H2.H.pieghe(2.0,1-.8*(1-va27(i,17.6,19.6))),lungo=80.); H2.H.mo.hide_render=i<12.5 or i>29.8
        v=1-va27(i,21.6,27.8); H3.tieni(ca+Vector((0,25.6,0))+D3,(-.92,0,.38),(0,-1,0),1.92,(.40,.62,.68),via=tuple(Vector((26,30,64))*v),apre=1-va27(i,26.8,28.6),lungo=80.); H3.H.mo.hide_render=i<21.7 or i>38.8
        v=1-va27(i,36.,43.); ap=5.*(1-va27(i,41.6,43.6))
        for H,s_,x in ((H4,-1,35.5),(H5,1,59.4)): piatta18(H,tuple(Vector((x+s_*(.2+ap),6.4,33.5))+D4+Vector((s_*22,26,86))*v),(-.10*s_,-.30,-1),(-s_,-.05,0),(.34*s_,.44,.83),80.); H.mo.hide_render=i<36.1 or i>55.5
    return dict(n=71,anim=anim,camp=10,lastra=60,mobili=lambda f: [o for k,a,b in (('cas.secchio',0,26),('cas.spray',22,39),('cas.candeggina',34,50),('cas.scatola',52,71)) if a<=f<=b for o in L[k]]+(H1.O if f<26 else [])+(H2.O if 14<f<39 else [])+(H3.O if 26<f<50 else [])+(H4.O+H5.O if f>44 else []),mar=.03,fuori_no=('mano','mano_cliente9','cas.secchio','cas.spray','cas.candeggina','cas.scatola'))
# ---------- si pulisce: come prima (nuove18.py), con le mani sul tubo dell'aspiratutto, e in fondo lo straccio asciutto ----------
def asciutto27(i):
    P=((76,-36,12),(80,-36,12),(87.5,36,12),(89.5,36,28),(97,-36,28),(99,-36,44),(106.5,36,44),(130,36,44)); a,b=next(((a,b) for a,b in zip(P,P[1:]) if a[0]<=i<=b[0]),(P[0],P[0])); u=0. if a is b else (i-a[0])/(b[0]-a[0]); e=sm(u); return a[1]+(b[1]-a[1])*e+(7*math.sin(math.pi*u)*(1 if a[1]>0 else -1) if a[1]==b[1] and a[2]!=b[2] else 0),a[2]+(b[2]-a[2])*e
def bocca27(i):
    P=((0,-50,0,4.),(2.5,-50,0,2.7),(14.5,41,0,2.7),(16.4,15,1.6,4.5),(17,15,0,4.5),(20.4,15,0,53),(22.2,-9.5,3.,5.),(22.8,-9.5,0,4.5),(26,-9.5,0,53),(27.8,-27,3.,5.),(28.4,-27,0,4.5),(31.4,-27,0,53),(35,10,46,120)); a,b=next(((a,b) for a,b in zip(P,P[1:]) if a[0]<=i<=b[0]),(P[-1],P[-1])); e=0. if a is b else sm((i-a[0])/(b[0]-a[0])) if b[0]-a[0]<4 else (lambda u: u*.5+sm(u)*.5)((i-a[0])/(b[0]-a[0])); return tuple(x+(y-x)*e for x,y in zip(a[1:],b[1:]))
@ripresa
def o04_pulisce():
    Z=altra18('E01')['bagno_e01'](); Z.mostra('bacinella',False); cam_cm((18,98,152),(-1,7,27),37,10,(0,2,24)); rg=np.random.default_rng(12); L=[]
    for _ in range(230): L.append((rg.uniform(-41,41),.03,.9+abs(rg.normal(0,1.7)),abs(rg.normal(0,.30))+.07))
    for _ in range(110): L.append((float(np.clip(rg.normal(-4,16),-37,27)),.03,rg.uniform(5,48),abs(rg.normal(0,.26))+.06))
    SP=sporco18(L); PZ,TU,V0=sporco18.pezzi,sporco18.tutti,sporco18.V; t_=np.full(len(PZ),99.); xz=np.array([(x,z) for _,_,x,z in PZ])
    for q in np.arange(0,32,.1): x,y,z=bocca27(q); k=(t_>98)&(np.abs(xz[:,0]-x)<11.3)&(np.abs(xz[:,1]-z)<2.6)&(y<1.); t_[k]=q
    t_[t_>98]=30.
    A_,c=attrezzo('aspiraliquidi'); AS=A_.oggetti('a.aspiraliquidi'); [setattr(o,'hide_render',True) for o in AS if o.material_slots[0].material.name.startswith('guaina')]; AS=[o for o in AS if not o.hide_render]; cr=next(o.material_slots[0].material for o in AS if o.material_slots[0].material.name.startswith('cromo')); TB=tubo([v3(.1,51.0,18.5),v3(.1,83,52.)],.176,32,cr,'aspiratutto9'); nm18(AS+[TB],'aspiratutto9')
    ST=piegato18(24,16,4,.46,microfibra18((.045,.17,.38),'microfibra18'),'straccio',3); gx,gz=np.meshgrid(np.linspace(-51,51,103),np.linspace(1,56,56)); I=np.arange(gx.size).reshape(gx.shape); BG=oggetto('bagnato9',np.stack([gx*K,-gz*K,np.full(gx.shape,.012*K)],-1).reshape(-1,3).tolist(),np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),None); BG['nome']='bagnato9'; at=BG.data.attributes.new('umido','FLOAT','POINT'); m,n=mat('umido18',c=(.035,.04,.045),r=.05,spec=.7); q=n('ShaderNodeMath',{0:n('ShaderNodeAttribute',attribute_name='umido').outputs['Fac'],1:.20},operation='MULTIPLY'); n.su('Alpha',q.outputs[0]); BG.data.materials.append(m)
    tw=np.full(gx.size,199.); X_,Z_=gx.ravel(),gz.ravel(); bo=rg.normal(0,.5,gx.size)
    for q in np.arange(40,69.6,.1): x,z=panno_dove18(q); k=(tw>198)&(np.abs(X_-x)<11.6+bo)&(np.abs(Z_-z)<9.5+bo); tw[k]=q
    HP=mano_sb('right'); HA=Pugno18('right',1.80); SG=piegato18(24,16,4,.46,microfibra18((.62,.40,.05),'microfibra27'),'straccio',5); td=np.full(gx.size,299.); bo2=rg.normal(0,.5,gx.size)
    for q in np.arange(80,107.6,.1): x,z=asciutto27(q); k=(td>298)&(np.abs(X_-x)<12.4+bo2)&(np.abs(Z_-z)<10.+bo2); td[k]=q
    def anim(f):
        i=f/1.25; asp=i<34.6; due=i>75.2; [setattr(o,'hide_render',not asp) for o in AS+[TB]+SP+[HA.H.mo]]; [setattr(o,'hide_render',asp) for o in (HP.mo,BG)]; ST.hide_render=asp or due; SG.hide_render=not due
        if asp:
            x,y,z=bocca27(i); c.matrix_basis=W0@Matrix.Translation((x,y+.02,z)); TB.matrix_world=Matrix.Translation(v3(x,y+.02,z)); B=Vector((x,y+.02,z)); as_=Vector((0,.93,.37)); p1=B+Vector((0,37.6,6.0)); HA.tiene(p1,as_,(.80,0,-.60),(.58,.34,.74),lungo=90.)
            for k,o in enumerate(TU):
                if o is None: continue
                V=V0[k].copy()
                for (kk,b,_,_),t in zip(PZ,t_):
                    if kk==k and i>=t: V[b:b+12,2]=-.3
                o.data.vertices.foreach_set('co',V.ravel()); o.data.update()
        else:
            x,z=asciutto27(i) if due else panno_dove18(i); (SG if due else ST).matrix_world=Matrix.Translation(v3(x,.03,z))@Matrix.Rotation(math.radians(4*math.sin(i*.5)),4,'Z'); u=(np.clip((i-tw)/.8,0,1)*(1-np.clip((i-td)/1.6,0,1))).astype(np.float32); BG.data.attributes['umido'].data.foreach_set('value',u); co=np.c_[X_*K,-Z_*K,np.where(u>0,.012,-.4)*K]; BG.data.vertices.foreach_set('co',co.astype(np.float32).ravel()); BG.data.update(); ve=(1-min(1.,max(0.,fra(i,*((76.3,80.1) if due else (36.3,40.1))))))**2.; v=ve+sm(fra(i,*((107.4,111.) if due else (70.2,74)))); p=Vector((x+1.,1.95,z+1.5)); S2=Vector((46.,66.,190.)); piatta18(HP,tuple(p+Vector((30,34,124))*ve+Vector((26,40,86))*(v-ve)),(-.38,0,-.92),(0,-1,0),tuple((S2-p).normalized()),(S2-p).length); HP.mo.hide_render=bool(i<36.4 or 74.<i<76.4 or v-ve>.985)
    return dict(n=141,anim=anim,camp=10,lastra=48,mobili=lambda f: (AS+[TB]+SP+[HA.H.mo] if f<43.5 else [])+([ST,HP.mo] if 42.5<f<94.5 else [])+([SG,HP.mo,BG] if f>93.5 else []),mar=.03,fuori_no=('mano','aspiratutto9','sporco9'),ombra=(.05,.05,.06,.03))
# ---------- la carta asciutta passa dove hai lavorato: intorno al rubinetto. Poi si guarda ----------
CAM_CAR27=((19,111,54),(3.4,93.4,9),46,8,(1,94,8))
@ripresa
def o04_carta():
    D=altra18('D02'); E=altra18('E01'); D['lavabo_scena'](eval(os.environ.get('CAMC27','CAM_CAR27'))); ca=carta_stropicciata(.17,9,44); ca['nome']='carta'; F=E['Mano9']('right'); F.preme=dict(zb=.5,indice=(34,0,14,8),medio=(36,-2,15,8)); quat9,assi9,d9,W9i=[E[k] for k in ('quat9','assi9','d9','W9i')]
    def J(t,y,r,a): A=math.radians(a); return (t,(r,y,a))
    KC=[J(5,97.05,2.75,-52),J(12,97.05,2.75,18),J(14,92.,5.6,-10),J(16,87.25,2.85,-46),J(24,87.25,2.85,18),J(99,87.25,2.85,18)]
    def anim(f):
        i=f/1.25; a,b=next(((x,y_) for x,y_ in zip(KC,KC[1:]) if x[0]<=i<=y_[0]),(KC[0],KC[0]) if i<5 else (KC[-1],KC[-1])); k=0. if a is b else (lambda u: .35*u+.65*sm(u))((i-a[0])/(b[0]-a[0])); r,y,g=[x+(z-x)*k for x,z in zip(a[1],b[1])]; A=math.radians(g); n=Vector((math.cos(A),0,math.sin(A))); p=Vector((r*n.x,y,5+r*n.z)); e=1-sm(fra(i,.8,5.)); p=p+Vector((24,30,30))*e+Vector((34,22,20))*sm(fra(i,24.4,31.))
        ve=(n+Vector((.10,.36,.05))).normalized(); fd=Vector((-.22,-.84,-.50)); R=quat9(ve.cross(fd),ve).to_matrix(); m=n; c=p+n*.76
        ca.matrix_world=W0@assi9(c-m*.36,m)@Matrix.Diagonal((1.75,.42,1.5,1))@W9i; F.piega_braccio=tuple(d9(Vector((.50,.72,.48)).normalized())); F.presa(v3(*c),d9(R@Vector((1,0,0))),d9(R@Vector((0,1,0)))); E['allunga9'](F,60.); [setattr(o,'hide_render',bool(i<.9 or i>31.2)) for o in F.O+[ca]]
    return dict(n=41,anim=anim,camp=10,lastra=60,mobili=F.O+[ca],mar=.03,fuori_no=('mano','carta'))
# ---------- carta asciutta e carta bagnata, una accanto all'altra, tenute in mano ----------
def foglio_carta27(cx,cy,cz,w,h,nome,bagnata=False,seme=3):
    def dove(gx,gy,su=0.): u,v=gx*2/w,-gy*2/h; z=.55*math.sin(u*2.2+seme)*(.25+.75*(v+1)/2)+.32*rum(u*1.6+seme,v*1.5,seme*.7,3)*(.3+.7*(v+1)/2)+.045*math.sin(gx*7.4)*math.sin(gy*7.4); return tuple(v3(cx+gx*(1-.03*(v+1)),cy+gy,cz+z+su))
    n_=72; V=[dove((i/(n_-1)-.5)*w,(.5-j/(n_-1))*h) for j in range(n_) for i in range(n_)]; F=[(j*n_+i,j*n_+i+1,(j+1)*n_+i+1,(j+1)*n_+i) for j in range(n_-1) for i in range(n_-1)]; m,_=mat('carta_asc27',c=(.86,.86,.84),r=.86,sss=.06); o=oggetto(nome,V,F,m,True); o['nome']=nome; so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.0035; so.offset=0
    if bagnata:
        na,nr=96,26; X0,Y0=.5,-1.5; R=[1.+.20*rum(math.cos(t)*1.3+5,math.sin(t)*1.3,2.,3)+.05*math.sin(5*t+1) for t in np.linspace(0,2*math.pi,na,endpoint=False)]; P=[dove(X0,Y0,.075)]
        for k in range(1,nr+1): P+=[dove(X0+3.6*R[q]*k/nr*math.cos(2*math.pi*q/na),Y0+3.1*R[q]*k/nr*math.sin(2*math.pi*q/na),.075) for q in range(na)]
        G=[(0,1+q,1+(q+1)%na) for q in range(na)]+[(1+(k-1)*na+q,1+k*na+q,1+k*na+(q+1)%na,1+(k-1)*na+(q+1)%na) for k in range(1,nr) for q in range(na)]; m,_=mat('carta_bag27',c=(.36,.41,.44),r=.20,spec=.5); e=oggetto('macchia27',P,G,m,True); e['nome']=nome
    return o
CAM_CTE27=((0,103.5,66),(0,99.2,19),52,5,(0,99,20))
@ripresa
def o04_carte():
    D=altra18('D02'); D['lavabo_scena'](eval(os.environ.get('CAMT27','CAM_CTE27'))); zc=20.; A=foglio_carta27(-6.4,98.6,zc,10.4,10.8,'carta_asciutta27',False,3); B=foglio_carta27(6.4,98.6,zc,10.4,10.8,'carta_bagnata27',True,6); O=[]
    for lato,s_,x in (('left',-1,-9.6),('right',1,9.6)):
        H=Pizzico18(lato); as_=Vector((.10*s_,.10,-1)); H.tieni(Vector((x,103.0,zc)),as_,dita18(as_,(.72*s_,-.42,.55),lato=='right'),.12,(.66*s_,-.50,.56),lungo=60.); O+=H.O
    return dict(n=1,anim=lambda f: None,camp=22,lastra=80)
@ripresa
def o04_asciutta():
    D=altra18('D02'); D['lavabo_scena'](eval(os.environ.get('CAMT27','CAM_CTE27'))); zc=20.; foglio_carta27(-1.2,98.6,zc,10.4,10.8,'carta_asciutta27',False,3)
    for lato,s_,x in (('left',-1,-5.0),('right',1,2.6)): H=Pizzico18(lato); as_=Vector((.10*s_,.10,-1)); H.tieni(Vector((x,103.0,zc)),as_,dita18(as_,(.72*s_,-.42,.55),lato=='right'),.12,(.66*s_,-.50,.56),lungo=60.)
    return dict(n=1,anim=lambda f: None,camp=22,lastra=80)
# ---------- la gomma vecchia sul palmo: si fa vedere al cliente ----------
def gomma_vecchia27(nome='gomma_vecchia_l'):
    na=120; PR=[(.42,.0),(.98,.0),(1.02,.06),(1.02,.30),(.97,.36),(.86,.36),(.80,.20),(.70,.18),(.62,.33),(.47,.36),(.42,.30)]; V=[]; F=[]; q=len(PR)
    for i in range(na):
        t=2*math.pi*i/na; m=math.exp(-((((t-1.1)+math.pi)%(2*math.pi)-math.pi)/.34)**2); cr=math.exp(-((((t-4.0)+math.pi)%(2*math.pi)-math.pi)/.035)**2)
        for r,h in PR: k=1-.10*m*(r>.9)-.16*cr*(h>.1); V.append(((r*k*(1+.012*math.sin(3*t)))*K*math.cos(t),(r*k*(1+.012*math.sin(3*t)))*K*math.sin(t),h*(1-.42*m*(h>.1)-.55*cr*(h>.1)+.04*math.sin(7*t+r*9))*K))
    F=[(i*q+j,((i+1)%na)*q+j,((i+1)%na)*q+(j+1)%q,i*q+(j+1)%q) for i in range(na) for j in range(q)]; m,n=mat('gomma_v27',c=(.045,.042,.040),r=.78); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':22.,'Detail':6.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.5,'Distance':.008}); n.su('Normal',b.outputs[0]); o=oggetto(nome,V,F,m,True); o['nome']=nome; return o
CAM_VEC27=((1.5,121,49),(.6,98.8,22.),60,6,(.3,98,22.5))
@ripresa
def o04_vecchia():
    D=altra18('D02'); D['lavabo_scena'](eval(os.environ.get('CAMVE27','CAM_VEC27'))); H=mano_sb('left'); q=dict(PIATTA18); q.update({'index-finger':(5.,14.,20.,12.),'middle-finger':(1.,17.,23.,13.),'ring-finger':(-4.,20.,26.,14.),'pinky-finger':(-9.,24.,28.,16.),'thumb':(24.,6.,-4.,14.,14.)}); p=Vector((1.2,104.4,22.)); piatta18(H,tuple(p),(.55,.10,-.83),(.02,1,.16),(-.50,-.34,.80),60.,q); g=gomma_vecchia27(); g.matrix_world=W0@tr27(.3,97.93,22.5)@Matrix.Rotation(math.radians(5),4,'X')@Matrix.Rotation(math.radians(-3),4,'Z')@W0.inverted()
    return dict(n=1,anim=lambda f: None,camp=22,lastra=80)
# ---------- la lista da guardare prima di andare via: la stessa carta nella fila degli attrezzi e in o04_fine ----------
LISTA27=(('Pulito','il pavimento è asciutto'),('Provato','la carta resta asciutta'),('Spiegato','che cosa si era rotto'),('La valvola','sa dov’è, e la chiude lui'),('Le sue cose','al loro posto, come nella foto'),('La ricevuta','pagato, e firmato')); YL27=[3.95+2.05*k for k in range(6)]
def carta_lista27(B,W,nome=True):
    d=ImageDraw.Draw(B); s_=lambda x,y,t,s,k='st',c=(22,26,32),a='lm': d.text((x*W,y*W),t,font=car(k,s*W),fill=c,anchor=a); s_(1.6,2.15,'PRIMA DI ANDARE VIA',1.35,'stb'); nome and s_(28.0,2.2,'Signor Bruno',1.15,'mano',(18,40,120),'rm'); d.line((1.6*W,3.35*W,28.1*W,3.35*W),fill=(120,126,132),width=3)
    for k,((a,b),y) in enumerate(zip(LISTA27,YL27)): s_(1.6,y+.85,f'{k+1}. {a}',1.12,'stb'); s_(11.6,y+.88,b,.92,'st',(84,90,98)); d.rounded_rectangle((26.3*W,(y+.12)*W,27.8*W,(y+1.62)*W),6,outline=(60,66,72),width=4); k<5 and d.line((1.6*W,(y+1.95)*W,28.1*W,(y+1.95)*W),fill=(206,210,214),width=2)
    return B
def lista_fila27():
    T=_spazio_fila('tavolo.py'); T['cartellina'](0,0,0,33.,23.5); C=T['Foglio'](29.7,21.,-.3,.9,0,y=.40,ppc=36,seme=4,nome='lista9',ruga=.3); C.mostra(carta_lista27(C.vuoto(),C.ppc)); P=T['Penna'](nome='lista9'); P.giu(2.5,9.2,4.); P.p.matrix_world=Matrix.Translation(v3(0,.46,0))@P.p.matrix_world
def rotolo_carta27():
    m,n=mat('carta_rot27',c=(.84,.84,.82),r=.9,sss=.06); g=n('ShaderNodeTexCoord').outputs['Object']; v=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':11.}); b=n('ShaderNodeBump',{'Height':v.outputs['Distance'],'Strength':.55,'Distance':.02}); n.su('Normal',b.outputs[0]); ca=mat('anima27',c=(.36,.25,.15),r=.85)[0]; bu=mat('buio_r27',c=(.03,.025,.02),r=.95)[0]; R=5.6; H=22.
    V,F=[],[]; na=96
    for j,(r,y) in enumerate([(2.25,H-.02),(R-.12,H),(R,H-.10),(R,.10),(R-.12,0.),(2.25,.02)]): V+=[v3((r+(.05*math.sin(5*t+j)+.05*rum(math.cos(t)*2,math.sin(t)*2,j,2))*(r>3))*math.cos(t),y,(r)*math.sin(t)) for t in np.linspace(0,2*math.pi,na,endpoint=False)]
    F=[(j*na+i,j*na+(i+1)%na,(j+1)*na+(i+1)%na,(j+1)*na+i) for j in range(5) for i in range(na)]; o=oggetto('rotolo27',[tuple(p) for p in V],F,m); o['nome']='carta'; o.data.set_sharp_from_angle(angle=.7); k=tubo([v3(0,.1,0),v3(0,H+.15,0)],2.25*K,48,ca,'carta'); q=tubo([v3(0,.2,0),v3(0,H+.17,0)],2.05*K,48,bu,'carta')
    nx,ns=24,26; P=[]
    for j in range(ns):
        s=j*.72; t=1.35-s/R if s<3.2 else 1.35-3.2/R; x0,z0=(R+.07)*math.cos(t),(R+.07)*math.sin(t); l=max(0.,s-3.2); tx,tz=math.sin(t),-math.cos(t); x_=x0+tx*l+.35*math.sin(l*.5); z_=z0+tz*l+.10*l
        P+=[tuple(v3(x_+.12*math.sin(y*.6+l),y,z_+.18*math.sin(y*.45)*min(1.,l/4.))) for y in np.linspace(.35,H-.25,nx)]
    f=oggetto('foglio_rot27',P,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ns-1) for i in range(nx-1)],m); f['nome']='carta'; so=f.modifiers.new('s','SOLIDIFY'); so.thickness=.004; so.offset=0
def sacchi_fila27():
    m,n=mat('sacco27',c=(.014,.016,.018),r=.30,coat=.35); g=n('ShaderNodeTexCoord').outputs['Object']; w=n('ShaderNodeTexNoise',{'Vector':g,'Scale':5.,'Detail':6.}); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.6,'Distance':.05}); n.su('Normal',b.outputs[0]); fa=mat('fascia27',c=(.72,.50,.03),r=.45)[0]; ne=mat('nero27',c=(.02,.02,.02),r=.6)[0]; bu=mat('buio_r18',c=(.05,.05,.05),r=.9)[0]; R=4.4
    tubo([v3(-17,R,0),v3(17,R,0)],R*K,56,m,'sacco9'); tubo([v3(-7.2,R,0),v3(7.2,R,0)],(R+.06)*K,56,fa,'sacco9'); [tubo([v3(s*16.95,R,0),v3(s*17.03,R,0)],1.5*K,24,bu,'sacco9') for s in (-1,1)]
    nx,ns=30,16; P=[(x+.12*math.sin(j*1.3),.10+.22*math.sin(j*.9+x*.35)**2*(j>2),1.0+j*.85) for j in range(ns) for x in np.linspace(-16.6,16.6,nx)]; o=oggetto('sacco9',[v3(*q) for q in P],[(j*nx+i,(j+1)*nx+i,(j+1)*nx+i+1,j*nx+i+1) for j in range(ns-1) for i in range(nx-1)],m); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.012; o['nome']='sacco9'
    cu=bpy.data.curves.new('scritta27','FONT'); cu.body='SACCHI PER\nMACERIE'; cu.size=.225; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.0015; cu.materials.append(ne); t=bpy.data.objects.new('scritta27',cu); bpy.context.scene.collection.objects.link(t); t.matrix_world=Matrix.Translation(v3(0,R+.06+(R+.06)*math.cos(math.radians(34))-R+R-.0,(R+.10)*math.sin(math.radians(34))))@Matrix.Rotation(math.radians(34),4,'X')
exec(compile(open('/home/claude/corso/lezioni/O04/indica27.py').read(),'indica27.py','exec'),globals())
indica_fila('o04_attrezzi',[('copriscarpe9',copri_fila18,dict(dritto=True)),('telo9',telo_fila18,dict(dritto=True)),('aspiratutto9',aspiratutto18,dict(dritto=True,scala=.62)),('straccio',stracci_fila18,dict(dritto=True)),('sacco9',sacchi_fila27,dict(dritto=True)),('carta',rotolo_carta27,dict(dritto=True)),('telefono',None,dict()),('lista9',lista_fila27,dict(gira=0))],telo=(.50,.52,.50),tocca={2:(1.6,5.6)})
# ---------- la penna in mano: la lista (sei segni), e la fattura ----------
def altra27(lez):
    g=globals(); k='_L27_'+lez
    if k not in g:
        d={a:b for a,b in g.items() if not a.startswith(('_L18_','_L27_'))}; d['ripresa']=lambda f: f; p=f'/home/claude/corso/lezioni/{lez}/riprese.py'; exec(compile(open(p).read(),p,'exec'),d); g[k]=d
        for n_ in ('riga18','spunta18'):
            if n_ in d: d[n_].__defaults__=tuple((18,40,120) if isinstance(q,tuple) else q for q in d[n_].__defaults__)
    return g[k]
@ripresa
def o04_fine():
    O=altra27('O01'); O['tavolo_vero'](((3,47,30),(.4,0,-5.6),50,9,(0,.4,-5)),tazza=False); O['cartellina'](0,1.2,1.5,33.,23.5); C=O['Foglio'](29.7,21.,0,1.8,1.5,y=.42,ppc=44,seme=4,nome='lista9',ruga=.4); B=carta_lista27(C.vuoto(),C.ppc)
    G=[O['spunta18']((6+6*k)*1.25,(8.6+6*k)*1.25,26.42,y+.30,1.12) for k,y in enumerate(YL27)]; k=dict(zona=(1.0,.9,30.6,16.2),da=(.03,.88,.47),marg=(.03,.03)); return dict(O['scrive_mano18'](61,C,B,G,k,O['_M18']['Mano']('right',k=K),(.4,5.6),(40.6,47.6)),vero='superfici')
def carta_conto27(B,W):
    d=ImageDraw.Draw(B); s_=lambda x,y,t,s,k='st',c=(76,82,88),a=None: d.text((x*W,y*W),t,font=car(k,s*W),fill=c,**({'anchor':a} if a else {})); d.rectangle((0,0,29.7*W,.55*W),fill=(24,74,104)); s_(1.4,.95,'Idraulica Rossi',.80,'stb',(24,74,104)); s_(28.3,1.05,'via Roma 12, tel. 000 000 000',.52,'st',(110,116,122),'ra'); s_(1.4,2.1,'Fattura',1.45,'stb',(22,26,32)); s_(8.2,2.75,'n. 4',.85,'mano',(18,40,120))
    for t,x,y,w in (('Data',14.6,2.35,13.6),('Cliente',1.4,4.7,26.8),('Che cosa ho fatto',1.4,7.1,26.8),('Con quali pezzi',1.4,9.5,26.8),('Prezzo',1.4,11.9,8.0),('IVA',10.6,11.9,6.4),('DA PAGARE',18.2,11.9,10.0)): s_(x,y,t,.66,'stb' if t=='DA PAGARE' else 'st'); d.line((x*W,(y+2.05)*W,(x+w)*W,(y+2.05)*W),fill=(150,156,162),width=2)
    return B
@ripresa
def o04_conto():
    O=altra27('O01'); O['tavolo_vero'](((2.6,39,26),(.4,0,-.2),50,9,(0,0,0)),tazza=False); C=O['Foglio'](29.7,21.,0,2.2,.8,ppc=44,seme=4,nome='fattura9',ruga=.5); W=C.ppc; B=carta_conto27(C.vuoto(),W); g=O['g18']; d=ImageDraw.Draw(B); BL,RO=(18,40,120),(176,28,22)
    prima=[g(-30,-29,17.4,2.55,'21 gennaio',9.,1.25),g(-28,-27,1.8,5.3,'Bruno Galli, via Dante 5, primo piano',26.,1.15),g(-26,-25,1.8,7.7,'rubinetto del lavabo: cambiata la guarnizione, provato',26.,1.15),g(-24,-23,1.8,10.1,'1 guarnizione',26.,1.15)]
    G=prima+[g(6,11.6,1.8,12.5,'60 €',7.,1.2),g(14,17.6,11.0,12.5,'6 €',5.,1.2),g(20,25.6,18.8,12.4,'66 €',8.,1.4,RO,'manob'),g(43.4,51.6,1.8,14.55,'pagato con la carta',11.,1.25,BL,'manob'),g(53,57.6,18.6,14.2,'Mario Rossi',9.,1.8,BL,'firma')]
    zone=O['zone18'](C,{'data34':(14.4,2.2,28.4,4.5),'fatto34':(1.2,7.0,28.4,9.3),'pezzi34':(1.2,9.4,28.4,11.7),'prezzo34':(1.2,11.8,9.6,14.1),'iva34':(10.4,11.8,17.2,14.1),'totale34':(18.0,11.8,28.4,14.1),'pagato34':(1.2,14.4,28.4,16.6)}); k=dict(zona=(.4,.1,29.3,16.4),da=(.03,.88,.47),marg=(.03,.03)); H=O['_M18']['Mano']('right',k=K); r=O['scrive_mano18'](84,C,B,G,k,H,(.4,5.6),(58.6,65.6)); base=r['anim']; P=next(o for o in r['mobili'] if str(o.get('nome'))=='penna9').parent
    def anim(f):
        base(f); i=f/1.25; v=va27(i,27.4,33.6)*(1-va27(i,37.6,43.)); H.mo.matrix_world=Matrix.Identity(4)
        if v>0: D=Matrix.Translation(v3(26*v,10*v,30*v)); P.matrix_world=D@P.matrix_world; H.mo.matrix_world=D@H.mo.matrix_world
        H.mo.hide_render=i<.5 or i>65.5 or 33.5<i<37.7
    r.update(anim=anim,vero='superfici'); return r
# ---------- la foto prima di toccare: il telefono in mano, il dito sul tasto rosso, il lampo, e la foto è fatta ----------
def foto27(nome,i):
    import glob
    for d in ('fot','fot_bozza'):
        L=sorted(glob.glob('/home/claude/corso/blender_prova/%s/%s/[0-9][0-9][0-9][0-9].jpg'%(d,nome))); q=[x for x in L if x.endswith('%04d.jpg'%i)]
        if q or L: return (q or L)[0]
    return '/home/claude/corso/foto_vere/sifone.jpg'
CAM_BASE27=((16,142,178),(10,24,14),26,11,(10,14,30))
@ripresa
def o04_base():
    Z=altra18('E01')['bagno_e01'](); Z.mostra('bacinella',False); cam_cm(*eval(os.environ.get('CAMB27','CAM_BASE27'))); Q,M0=cose27(); L=Q.oggetti('cas.secchio'); [setattr(o,'hide_render',True) for o in L if 'acqua' in o.material_slots[0].material.name]; return dict(n=1,anim=lambda f: None,camp=16,lastra=90)
def schermo_foto27(f):
    i=f/1.25; W,H=686,1470; T=_MT; Im,Dr,ca=T['Image'],T['ImageDraw'],T['car']; I=Im.new('RGB',(W,H),(8,9,11)); d=Dr.Draw(I)
    if 'P' not in schermo_foto27.__dict__: P=Im.open(foto27('o04_base',0)).convert('RGB'); h=915; r=max(W/P.width,h/P.height); P=P.resize((int(P.width*r)+1,int(P.height*r)+1),Im.LANCZOS); schermo_foto27.P=P.crop(((P.width-W)//2,(P.height-h)//2,(P.width-W)//2+W,(P.height-h)//2+h))
    P=schermo_foto27.P; la=10.<=i<11.5; I.paste(Im.blend(P,Im.new('RGB',P.size,(255,255,255)),.75) if la else P,(0,210)); d.text((W/2,120),'FOTO',font=ca('uib',44),fill=(250,206,60),anchor='mm'); x,y=W/2,1300; e=50 if 9.6<i<11.5 else 62; d.ellipse((x-78,y-78,x+78,y+78),outline=(255,255,255),width=9); d.ellipse((x-e,y-e,x+e,y+e),fill=(255,255,255))
    if i>=11.5: p=P.resize((130,173)).crop((0,20,130,150)); I.paste(p,(54,1236)); d.rectangle((51,1233,187,1369),outline=(255,255,255),width=4); d.rounded_rectangle((W-196,1262,W-40,1338),20,fill=(28,110,64)); d.text((W-118,1300),'fatta',font=ca('uib',40),fill=(255,255,255),anchor='mm')
    return I
@ripresa
def o04_foto(): return telefono_mano(33,schermo_foto27,tocca=[(9*1.25,10*1.25,(343.,1300.))],vedi=(7.9,-8.2))
# ---------- la telefonata: il danno grosso si dice subito anche all'assicurazione ----------
def schermo_chiama27(f):
    i=f/1.25; W,H=686,1470; T=_MT; Im,Dr,ca=T['Image'],T['ImageDraw'],T['car']; I=Im.new('RGB',(W,H),(22,34,46)); d=Dr.Draw(I); via=i>=11.; d.text((52,26),'9:41',font=ca('uib',30),fill=(235,240,243)); d.ellipse((W/2-120,220,W/2+120,460),fill=(58,120,168)); d.polygon([(W/2,262),(W/2+70,290),(W/2+62,372),(W/2,424),(W/2-62,372),(W/2-70,290)],fill=(240,244,247)); d.line([(W/2-30,342),(W/2-6,368),(W/2+36,312)],fill=(58,120,168),width=14,joint='curve')
    d.text((W/2,540),'La mia assicurazione',font=ca('uib',54),fill=(255,255,255),anchor='mm'); d.text((W/2,615),'danni in casa del cliente',font=ca('ui',38),fill=(178,198,208),anchor='mm'); d.text((W/2,760),('Chiamata in corso' if via else 'Chiama'),font=ca('ui',44),fill=(150,226,176) if via else (178,198,208),anchor='mm')
    if via: [d.ellipse((W/2-70+70*k-9,826,W/2-70+70*k+9,844),fill=(150,226,176) if int((i-11)/2.2)%3>=k else (60,80,96)) for k in range(3)]
    x,y=W/2,1180; c=(196,44,40) if via else (38,160,92); d.ellipse((x-92,y-92,x+92,y+92),fill=c); q=[(x-44,y-36),(x-18,y-40),(x-8,y-14),(x-22,y-2),(x+4,y+24),(x+16,y+10),(x+42,y+20),(x+38,y+46),(x+14,y+46),(x-44,y-12)]
    if via: q=[(x+(a-x)*.707+(b-y)*.707,y-(a-x)*.707+(b-y)*.707+0) for a,b in q]; q=[(a,b) for a,b in q]
    d.polygon(q,fill=(255,255,255)); return I
@ripresa
def o04_chiama(): return telefono_mano(36,schermo_chiama27,tocca=[(10*1.25,11*1.25,(343.,1180.))],vedi=(7.9,-8.2))
# ---------- lo straccio si strizza sopra il secchio: tre giri di polso; alla fine non gocciola più ----------
CAM_STR27=((8,112,120),(0,35.5,31),44,9,(0,44,34)); ZS27,YS27=33.,49.
class Corda27:
    def __init__(s,m,L=21.,nome='straccio'): s.L=L; s.nx,s.na=120,72; s.x=np.linspace(-L,L,s.nx); s.th=np.linspace(0,2*np.pi,s.na,endpoint=False); I=np.arange(s.nx*s.na).reshape(s.nx,s.na); J=np.roll(I,-1,1); F=np.stack([I[:-1],J[:-1],J[1:],I[1:]],-1).reshape(-1,4).tolist()+[tuple(I[0][::-1]),tuple(I[-1])]; s.o=oggetto(nome,[(i*.01,j*.01,0) for i in range(s.nx) for j in range(s.na)],F,m); s.o['nome']=nome; s.rg=np.random.default_rng(3).uniform(0,6.28,8)
    def posa(s,giro,stretto,sx=0.,dx=0.):
        x=s.x[:,None]; t=s.th[None,:]; a=np.abs(x); mz=np.clip((9.5-a)/9.5,0,1); fu=np.clip((a-15.)/6.,0,1); R=2.15-.38*stretto*np.sqrt(mz)+.22*(1-stretto)*mz+1.9*fu**1.3; fi=np.radians(giro)*np.clip(x/8.5,-1,1)*.5+np.radians(np.where(x<0,sx,dx)*np.clip((a-3)/6.,0,1)); q=t-fi; pr=.15+.05*stretto-.03*fu; r=R*(1+pr*np.cos(5*q)+.06*np.cos(3*q+1.2+x*.11)+.05*np.sin(11*q+x*.35)*(1-.4*stretto)+.13*fu*np.sin(4*t+x*1.1+s.rg[0]))
        cy=-1.2*mz*(1-stretto)-5.6*fu**1.7; cz=1.0*fu*np.sin(x*.4); V=np.stack([np.broadcast_to(x*(1-.03*stretto),r.shape)+fu*.6*np.sin(3*t),YS27+cy+r*np.sin(t),ZS27+cz+r*np.cos(t)],-1).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update(); s.sotto=lambda x_: YS27-1.2*max(0.,(9.5-abs(x_))/9.5)*(1-stretto)-(2.15-.38*stretto+.22*(1-stretto))*1.12
@ripresa
def o04_strizza():
    Z=altra18('E01')['bagno_e01'](); Z.mostra('bacinella',False); cam_cm(*eval(os.environ.get('CAMS27','CAM_STR27'))); prima=set(bpy.data.objects); b=secchio('#26282b'); SE=[o for o in bpy.data.objects if o not in prima]; b.matrix_world=Matrix.Translation(v3(0,.02,ZS27))@Matrix.Rotation(math.radians(24),4,'Z'); m=acqua(sporca=.22,nome='acqua_sec27'); na=96; YW=13.
    V=[v3(0,YW,ZS27)]+[v3(r*math.cos(t),YW,ZS27+r*math.sin(t)) for r in (3.5,7.,10.6) for t in np.linspace(0,2*math.pi,na,endpoint=False)]; F=[(0,1+(i+1)%na,1+i) for i in range(na)]+[(1+k*na+i,1+k*na+(i+1)%na,1+(k+1)*na+(i+1)%na,1+(k+1)*na+i) for k in range(2) for i in range(na)]; w=oggetto('acqua_s27',[tuple(p) for p in V],F,m); w['nome']='acqua'
    C=Corda27(microfibra18((.035,.135,.31),'microfibra_b27')); H=[(Pugno18('left',1.75),-1),(Pugno18('right',1.75),1)]; GI=((2.,8.),(11.,17.),(20.,26.)); AM=21.
    g=[(-4.6,1.,9.,.10),(-1.6,.6,10.,.15),(1.2,.8,10.4,.13),(3.9,1.4,9.2,.09),(-2.6,11.4,16.4,.06),(.4,11.2,17.,.075),(2.7,11.8,16.2,.05),(-.8,-14,.8,.055),(1.8,-9,1.6,.05)]; FI=Fili([(x,YS27-3.0,ZS27+.4,a*1.25,e*1.25,r) for x,a,e,r in g],lucida_acqua())
    def anim(f):
        i=f/1.25; te=0.; an=-AM
        for k,(a,e) in enumerate(GI):
            u=va27(i,a,e); te+=u
            if i>=a: an=-AM+2*AM*u
            if k<2 and e<i<GI[k+1][0]: an=AM-2*AM*va27(i,e+.3,GI[k+1][0]-.3)
        ap=max([math.sin(math.pi*(i-e)/(GI[k+1][0]-e)) for k,(_,e) in enumerate(GI[:2]) if e<i<GI[k+1][0]]+[0.]); st=(.15+.62*min(1.,te)+.18*max(0.,min(1.,te-1))+.05*max(0.,te-2)); C.posa(130+te*105,st,-AM*0,0)
        for h,s_ in H:
            a_=math.radians(an)*s_*1.; v=Vector((0,.985,-.17)); v=Vector((0,v.y*math.cos(a_)-v.z*math.sin(a_),v.y*math.sin(a_)+v.z*math.cos(a_))); b_=.75*a_; w_=Vector((.60*s_,.14*math.cos(b_)-.79*math.sin(b_),.14*math.sin(b_)+.79*math.cos(b_))); h.tiene(Vector((s_*12.2,YS27+.1,ZS27)),(-s_,0,0),v,w_,R=None if ap<.01 else h.H.pieghe(1.75,1-.35*ap),lungo=110.); h.H.mo.hide_render=False
        FI.P=[(x,C.sotto(x)+.25,z,a,e,r) for x,_,z,a,e,r in FI.P]; FI.posa(f,YW)
    return dict(n=36,anim=anim,camp=12,lastra=60,mobili=[C.o]+H[0][0].O+H[1][0].O+FI.o,mar=.03,fuori_no=('mano','straccio','acqua'))
# ---------- il campanello: il dito preme, si accende la lucina ----------
CAM_SUO27=((21,150,58),(3.5,139.5,0),50,8,(6,140,1))
@ripresa
def o04_suona():
    luce_stanza('apartment',325,.75,[('finestra',(-22,-10,20),(0,0,14),(12,12),5200,(1,.985,.95)),('riempi',(20,-20,16),(0,0,14),(14,14),1700,(.95,.97,1))]); B=lambda no,x0,x1,y0,y1,z0,z1,m,sm_=.1: nm18([scatola(no,v3((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)*K,(z1-z0)*K,(y1-y0)*K),m,sm_*K)],no)
    mu,n=mat('intonaco18',c=(.66,.62,.54),r=.92); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':3.,'Detail':6.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.15,'Distance':.04}); n.su('Normal',b.outputs[0]); le=rovere18('noce18',30.); B('muro',-6,120,40,250,-12,0,mu,0); B('telaio9',-17,-6,40,214,-12,1.6,le,.3); B('porta9',-130,-17.4,40,212,-9,-3.6,le,.2); B('porta9',-130,-30,60,132,-4.6,-2.9,le,.5); B('porta9',-130,-30,142,200,-4.6,-2.9,le,.5)
    ot,n=mat('ottone27',c=(.62,.43,.17),m=1.,r=.24); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':4.,'Detail':6.}); q=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.16,'To Max':.42}); n.su('Roughness',q.outputs[0]); bi=mat('avorio27',c=(.80,.76,.64),r=.35,coat=.3)[0]; ne=mat('nero27',c=(.02,.02,.02),r=.6)[0]
    nm18([scatola('placca27',v3(6,140,.22),(7.0*K,.44*K,11.6*K),ot,.05)],'campanello9'); [nm18([scatola('vite27',v3(6,140+s*5.1,.46),(.5*K,.1*K,.5*K),ot,.02)],'campanello9') for s in (-1,1)]
    a=cil('ghiera27',[(1.55,0),(2.05,0),(2.05,.34),(1.9,.46),(1.62,.46),(1.55,.36)],ot,64,True); a['nome']='campanello9'; a.matrix_world=W0@tr27(6,137.7,.42)@Matrix.Rotation(math.radians(90),4,'X')@W0.inverted(); p=cil('tasto27',[(.001,.95),(.9,.92),(1.28,.80),(1.42,.62),(1.42,-.1),(.001,-.1)],bi,64); p['nome']='campanello9'; P0=W0@tr27(6,137.7,.42)@Matrix.Rotation(math.radians(90),4,'X')@W0.inverted(); p.matrix_world=P0
    ca=mat('carta27n',c=(.86,.85,.80),r=.7)[0]; nm18([scatola('nome27',v3(6,142.7,.50),(5.6*K,.1*K,2.0*K),ca,.01)],'campanello9'); cu=bpy.data.curves.new('nome27','FONT'); cu.body='GALLI'; cu.size=.135; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.materials.append(ne); s=bpy.data.objects.new('nome27',cu); bpy.context.scene.collection.objects.link(s); s.matrix_world=Matrix.Translation(v3(6,142.7,.57))@Matrix.Rotation(math.radians(90),4,'X'); s['nome']='campanello9'
    lu,n=mat('luce27',c=(.10,.02,.015),r=.3); l=cil('lucina27',[(.001,.30),(.22,.26),(.30,.12),(.30,-.1),(.001,-.1)],lu,24); l['nome']='campanello9'; l.matrix_world=W0@tr27(8.6,137.7,.42)@Matrix.Rotation(math.radians(90),4,'X')@W0.inverted(); la,n=mat('luce27a',c=(.9,.18,.05),r=.3); n.su('Emission Color',(1.,.22,.05,1)); n.su('Emission Strength',9.); l2=cil('lucina27a',[(.001,.31),(.23,.27),(.31,.12),(.31,-.1),(.001,-.1)],la,24); l2['nome']='campanello9'; l2.matrix_world=l.matrix_world
    D=DitoMT(type('muro27',(),dict(M=_sistema_mt((0,0,0),(0,0,1),(0,1,0)))),gomito=(24,-40,34),esce=(30,-34,30),manica=90.); cam_cm(*eval(os.environ.get('CAMSU27','CAM_SUO27')))
    def anim(f):
        i=f/1.25; pr=max(va27(i,7.6,8.4)*(1-va27(i,9.2,9.9)),va27(i,10.4,11.1)*(1-va27(i,12.,12.7))); via=(1-va27(i,1.6,7.2)) if i<8 else va27(i,12.8,19.4)**1.3; su=.45*(1-pr)-.32*pr+.0; p.matrix_world=Matrix.Translation(v3(0,0,-.34*pr))@P0; D.tocca((6.35,137.45,1.42),su+.25*via,via); l2.hide_render=pr<.5; l.hide_render=not l2.hide_render
    return dict(n=27,anim=anim,camp=12,lastra=60,mobili=D.O+[p,l,l2],mar=.02,fuori_no=('mano',))
# ---------- il telo si svuota nel sacco, fuori dalla porta: due mani lo tengono per la piega, due scosse, e lo sporco cade dentro ----------
CAM_SAC27=((85,176,136),(70,61,4),42,9,(71,66,8)); XS27,ZS_=71.,6.
def sacco_aperto27(x0,z0,R=20.,H=50.):
    m,n=mat('sacco27b',c=(.016,.018,.021),r=.30,coat=.35); g=n('ShaderNodeTexCoord').outputs['Object']; w=n('ShaderNodeTexNoise',{'Vector':g,'Scale':2.2,'Detail':8.}); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.75,'Distance':.10}); n.su('Normal',b.outputs[0]); na,V=120,[]
    PR=[(.55,0.),(.86,.25),(.97,1.6),(1.03,6.),(1.02,14.),(.98,24.),(1.0,34.),(.97,42.),(.985,47.),(1.0,49.4),(1.05,50.2),(1.09,49.6),(1.10,46.5),(1.08,42.),(1.09,38.)]
    for j,(r,y) in enumerate(PR):
        for t in np.linspace(0,2*math.pi,na,endpoint=False): k=min(1.,y/10.) if j<9 else 1.; q=1+k*(.045*rum(math.cos(t)*1.6,math.sin(t)*1.6,y*.05,3)+.022*math.sin(9*t+y*.16+2*math.sin(t*3))+.012*math.sin(23*t-y*.3)); V.append(tuple(v3(x0+R*r*q*math.cos(t),y+.5*k*math.sin(5*t+1.)*(j>5),z0+R*r*q*math.sin(t))))
    F=[(j*na+i,j*na+(i+1)%na,(j+1)*na+(i+1)%na,(j+1)*na+i) for j in range(len(PR)-1) for i in range(na)]+[tuple(range(na))[::-1]]; o=oggetto('sacco9',V,F,m); o['nome']='sacco9'; s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.02; s.offset=0; return o
@ripresa
def o04_sacco():
    luce_stanza('apartment',325,.75,[('finestra',(-6,-14,24),(8,0,5),(12,12),5600,(1,.985,.95)),('riempi',(26,-16,16),(8,0,4),(14,14),1900,(.95,.97,1))]); ingresso18(); sacco_aperto27(XS27,ZS_); cam_cm(*eval(os.environ.get('CAMSA27','CAM_SAC27'))); m=feltro18(); A=Panno18(41,31,1,m,'telo9',.45,0.); B=Panno18(41,31,-1,m,'telo9',.45,0.); X,S=np.meshgrid(np.linspace(-22,22,41),np.linspace(0,41,31),indexing='ij'); YP=101.
    rg=np.random.default_rng(21); L=[]
    for k in range(300): L.append((0.,0.,0.,abs(rg.normal(0,.48))+.17))
    SP=sporco18(L,seme=9); PZ,TU,V0=sporco18.pezzi,sporco18.tutti,sporco18.V; N_=len(PZ); t0=np.where(rg.random(N_)<.62,rg.uniform(3.2,7.,N_),rg.uniform(8.4,11.6,N_)); xp=rg.normal(0,7.,N_).clip(-14,14); zp=rg.normal(-.6,1.2,N_).clip(-2.8,1.4); y0=rg.uniform(62,73,N_); fo=27.+5*np.exp(-(xp/8)**2)+rg.uniform(-1.4,1.4,N_); H=[(Pizzico18('left'),-1),(Pizzico18('right'),1)]
    def anim(f):
        i=f/1.25; sc=4.6*(math.sin(math.pi*fra1(i,3.,4.6))-.6*math.sin(math.pi*fra1(i,4.6,6.2))+math.sin(math.pi*fra1(i,8.,9.6))-.6*math.sin(math.pi*fra1(i,9.6,11.2))); v=va27(i,14.6,22.6)**1.35; D=Vector((34,46,120))*v; ond=.9*math.sin(i*1.9)*(3<i<13)+.4
        for P,z_ in ((A,1.),(B,-1.)):
            q=S/41.; Z=z_*(.35+5.4*q**1.15)+1.1*np.sin(X*.21+z_+i*.35)*q+.8*ond*np.sin(X*.13+q*3.)*q; Y=YP+sc*(1-.25*q)-S*.985-1.1*np.cos(X*.142)*(1-q)*.9; P.metti(np.stack([XS27+X*(1-.05*q)+D.x,Y+D.y,ZS_+Z+D.z],-1)); P.o.hide_render=v>.99
        for k,o in enumerate(TU):
            if o is None: continue
            V=V0[k].copy()
            for (kk,b,_,_),a,x,z,y_,f_ in zip(PZ,t0,xp,zp,y0,fo):
                if kk!=k: continue
                u=max(0.,(i-a)/12.); y=max(f_,y_-490*u*u); V[b:b+12]+=np.array([(XS27+x*(1+.1*u))*K,-(ZS_+z*(1+2.6*min(1.,u*3)))*K,(y if i>=a else -40.)*K],np.float32)
            o.data.vertices.foreach_set('co',V.ravel()); o.data.update()
        for h,s_ in H: as_=Vector((0,-.10,-1)); h.tieni(Vector((XS27+s_*20.4,YP+sc-1.5,ZS_+.1))+D,as_,dita18(as_,(-.60*s_,-.62,.50),s_>0),.55,(.58*s_,.16,.80),lungo=110.); h.H.mo.hide_render=v>.985
    return dict(n=32,anim=anim,camp=12,lastra=60,mobili=[A.o,B.o]+[o for o in TU if o]+H[0][0].O+H[1][0].O,mar=.03,fuori_no=('mano','telo9','sporco9'))
