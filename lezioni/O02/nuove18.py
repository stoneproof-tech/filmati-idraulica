

SPE18=(('Furgone e benzina','6.000'),('Attrezzi','1.500'),('Assicurazione','500'),('Telefono, commercialista','2.000'),('Tasse e contributi','12.000'),('Il mio stipendio','26.000'))
def nuda_o2(H,manica=(.17,.10,.13)):
    S=H.S; H.piega_braccio=None; H.scrivi({},np.diag([H.k,H.k,H.k,1.])); me=H.mo.data; V0=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V0); at_=me.attributes.new('riposo5','FLOAT_VECTOR','POINT'); at_.data.foreach_set('vector',V0); V=S.V*100; n=len(V); N_=H.N0; u=np.zeros(len(me.vertices)); M=S.posa({})
    for f in ('index-finger','middle-finger','ring-finger','pinky-finger','thumb'): a,b=M[S.nomi.index(f+'-phalanx-distal')],M[S.nomi.index(f+'-tip')]; p,q=a[:3,3]*100,b[:3,3]*100; d=q-p; l=np.linalg.norm(d); d=d/l; su=b[:3,1]/np.linalg.norm(b[:3,1]); t=((V-p)@d)/l; la=np.cross(d,su); k=np.clip((t-.42)/.14,0,1)*np.clip((1.30-t)/.10,0,1)*np.clip(((N_@su)-.55)/.25,0,1)*(np.abs((V-q)@la)<.75)*(np.linalg.norm(V-q,axis=1)<2.2); u[:n]=np.maximum(u[:n],k)
    a_=me.attributes.new('unghia','FLOAT','POINT'); a_.data.foreach_set('value',u.astype(np.float32)); m,n_=mat('pelle_o2',r=.5,sss=.10,spec=.4); at=lambda k_: n_('ShaderNodeAttribute',attribute_name=k_).outputs['Fac']; g=n_('ShaderNodeAttribute',attribute_name='riposo5').outputs['Vector']
    def mx(k_,a,b):
        x=n_('ShaderNodeMix',{0:k_},data_type='RGBA')
        for z,v in ((6,a),(7,b)): setattr(x.inputs[z],'default_value',(*v,1)) if isinstance(v,tuple) else n_.t.links.new(v,x.inputs[z])
        return x.outputs[2]
    t=n_('ShaderNodeTexNoise',{'Vector':g,'Scale':5.,'Detail':6.,'Roughness':.6}).outputs[0]; f=n_('ShaderNodeTexVoronoi',{'Vector':g,'Scale':52.}).outputs[0]; w=n_('ShaderNodeTexNoise',{'Vector':g,'Scale':30.,'Detail':4.}).outputs[0]; c=mx(t,(.50,.265,.175),(.66,.395,.285)); c=mx(n_('ShaderNodeMath',{0:at('palmo'),1:.55},operation='MULTIPLY').outputs[0],c,(.68,.345,.265)); c=mx(at('unghia'),c,(.74,.50,.42)); lana=mx(w,tuple(x*.62 for x in manica),tuple(min(1,x*1.45) for x in manica)); q=n_('ShaderNodeMapRange',{'Value':at('manica'),'From Min':.50,'From Max':.505}).outputs[0]; n_.su('Base Color',mx(q,c,lana))
    ro=n_('ShaderNodeMix',{0:at('unghia'),3:.24},data_type='FLOAT'); n_.t.links.new(n_('ShaderNodeMix',{0:q,2:.50,3:.95},data_type='FLOAT').outputs[0],ro.inputs[2]); n_.su('Roughness',ro.outputs[0]); h=n_('ShaderNodeMix',{0:q},data_type='FLOAT'); n_.t.links.new(f,h.inputs[2]); n_.t.links.new(w,h.inputs[3]); b=n_('ShaderNodeBump',{'Height':h.outputs[0],'Strength':.22,'Distance':.006}); n_.su('Normal',b.outputs[0]); n_.su('Subsurface Weight',n_('ShaderNodeMix',{0:q,2:.10,3:0.},data_type='FLOAT').outputs[0]); me.materials.clear(); me.materials.append(m); return H
# ---------- 2. Il preventivo della signora Carla. Finite a: chi e che cosa 30, pezzi 42, prezzo 64, totale e IVA 80, non compreso 94, se trovo altro 108, quando e come si paga 138, la garanzia 151, la tua firma 162, la firma di lei 173, le ore vere 187. Sotto c'è la copia gialla
XP22=(15.3,19.0,24.9,28.5)
def preventivo18(C,W):
    B=C.vuoto(); d=ImageDraw.Draw(B); testata18(d,W,w=29.7); stampa18(d,W,1.3,2.05,'PREVENTIVO',1.12,'stb',NERO); stampa18(d,W,8.9,2.15,'n. 14, 9 gennaio',.92,'mano',BLU); X=XP22; Y=[3.75,4.6]+[4.6+1.03*k for k in range(1,7)]
    for t,y,c in (('Cliente',3.75,None),('Che cosa faccio',5.75,None),('Con quali pezzi',8.9,None),('NON è compreso',10.9,(150,40,28)),('Se trovo altro',12.85,None)): stampa18(d,W,1.3,y,t,.62,'stb' if c else 'st',c or (76,82,88)); filo18(d,W,1.2,14.4,y+1.85)
    filo18(d,W,1.2,14.4,8.72); griglia18(d,W,X,Y,('VOCE','CONTO','EURO'),.58); d.rectangle((X[0]*W,Y[-2]*W,X[3]*W,Y[-1]*W),fill=(222,226,222),outline=(110,116,122),width=2)
    for t,y,b in zip(('lavoro','pezzi','pezzi','in tutto','IVA','DA PAGARE'),Y[1:],(0,0,0,1,0,1)): stampa18(d,W,X[0]+.25,y+.14,t,.70,'stb' if b else 'st',NERO)
    for t,y in zip(('Quando','Si paga','Vale','Garanzia'),YQ22): stampa18(d,W,15.4,y+.18,t,.70,'stb' if t=='Garanzia' else 'st',NERO); filo18(d,W,18.9,28.5,y+1.02)
    [(filo18(d,W,x,x+11.4,17.35),stampa18(d,W,x+5.7,17.45,t,.55,'st',(96,102,108),'mt')) for x,t in ((1.4,'chi fa il lavoro'),(16.4,'il cliente'))]; return B,Y
YQ22=(10.95,12.0,13.05,14.1)
def gesti22(Y):
    X=XP22; e=lambda a,b,y,t,h=.98,c=BLU,k='manob': g18(a,b,X[3]-.3-car(k,200).getlength(t)/200*h,y-.13,t,4.,h,c,k)
    return [g18(5,12,1.5,4.32,'Carla Neri, via Verdi 8, secondo piano',12.7,.98),g18(15,22,1.5,6.32,'tolgo il rubinetto vecchio, monto il nuovo,',12.7,.98),g18(24,28,1.5,7.50,'provo che non perde',12.7,.92),g18(33,40,1.5,9.47,'rubinetto Onda, modello A2',12.7,.98),
       g18(44.5,48,X[1]+.25,Y[1]-.06,'2 ore × 45',5.4,.86),e(49,50.5,Y[1],'90'),g18(51.5,54.5,X[1]+.25,Y[2]-.06,'rubinetto',5.4,.86),e(55,56.5,Y[2],'60'),g18(57.5,60.8,X[1]+.25,Y[3]-.08,'tubi, guarnizioni',5.4,.86),e(61.3,63,Y[3],'10'),
       e(66,68.5,Y[4],'160'),g18(70,71.5,X[1]+.25,Y[5]-.06,'10 %',5.4,.86),e(72.5,74,Y[5],'16'),e(76,79,Y[6],'176 €',1.05,ROSSO),
       g18(83,92.5,1.5,11.47,'tubi vecchi nel muro, piastrelle, muratore',12.7,.98,ROSSO),g18(97,106.5,1.5,13.42,'mi fermo, e le scrivo prima il prezzo',12.7,.98),
       g18(111,118,19.1,YQ22[0]-.08,'mercoledì 14, alle 9',9.3,.92),g18(121,128,19.1,YQ22[1]-.08,'alla fine, dopo la prova',9.3,.92),g18(131,135.5,19.1,YQ22[2]-.08,'30 giorni',9.3,.92),g18(141,149,19.1,YQ22[3]-.08,'un anno, sul mio lavoro',9.3,.92,VERDE),
       g18(154,161,2.6,15.55,'Mario Rossi',9.,1.75,BLU,'firma'),g18(164,171,17.8,15.55,'Carla Neri',9.,1.75,(30,34,44),'firma'),g18(177,185,17.2,2.25,'ore vere: 2 e mezza',10.,1.15,VERDE,'manob')]
def zone22(C,Y): X=XP22; zone18(C,{'cliente18':(1.2,3.65,14.5,5.65),'lavoro18':(1.2,5.65,14.5,8.8),'prova22':(1.2,7.45,14.5,8.8),'pezzi18':(1.2,8.8,14.5,10.8),'escluso18':(1.2,10.8,14.5,12.8),'altro18':(1.2,12.8,14.5,14.75),'conto18':(X[0],Y[0],X[3],Y[4]),'ore22':(X[0],Y[1],X[3],Y[2]),'iva18':(X[0],Y[5],X[3],Y[6]),'pagare18':(X[0],Y[6],X[3],Y[7]),'quando18':(15.2,10.9,28.6,14.05),'garanzia18':(15.2,14.05,28.6,15.25),'firma_tua18':(1.2,15.4,13.6,18.2),'firma18':(16.2,15.4,28.4,18.2),'ore_vere18':(15.3,2.05,28.5,3.65)})
def foglio22():
    tavolo_vero(((3,47,30),(.4,0,-5.6),50,9,(0,.4,-5)),tazza=False); C2=Foglio(29.7,21.,.95,2.95,-.7,y=.012,ppc=8,seme=7,nome='copia16',ruga=.25,tinta=(1.,.90,.52)); C2.mostra(C2.vuoto()); C=Foglio(29.7,21.,0,2.2,.8,y=.05,ppc=44,seme=4,nome='preventivo18',ruga=.5); W=C.ppc; B,Y=preventivo18(C,W); zone22(C,Y); return C,B,Y,dict(zona=(.4,.1,29.3,18.2),anche=[C.dove(30.9*W,17.*W)],da=(.03,.88,.47),marg=(.03,.03))
@ripresa
def o02_compila(): C,B,Y,k=foglio22(); return scrive(236,C,B,posa_penna18(gesti22(Y),(2,30,42,51,64,80,94,108,138,151,162,173,187),29.0,17.8),**k)
# ---------- 2b. La signora firma: la mano è nuda, con la manica del maglione. Arriva 0-5, firma 6-17, se ne va 19-26. Comincia come o02_compila a 162, finisce come o02_compila a 173
@ripresa
def o02_firma():
    C,B,Y,k=foglio22(); G=gesti22(Y); via=[g for g in G if g[1]<163*1.25]; fi=[g for g in G if 163*1.25<=g[1]<172*1.25][0]; t=lambda g,a,b: (g[0],a*1.25,b*1.25)+tuple(g[3:]); G2=[t(g,-40+j,-39.5+j) for j,g in enumerate(via)]+[t(fi,6,17)]
    k['zona']=(.4,.1,29.3,18.2); return scrive_mano18(35,C,B,G2,k,nuda_o2(_M18['Mano']('right',k=K)),(.3,5.5),(19,26))
# ---------- 3. I messaggi, con il telefono in mano (lezioni/comuni/mano_telefono.py). Il collega: la risposta con le parole giuste. L'imprevisto: la foto della macchia, quanto in più, il totale nuovo, che cosa non è compreso (a 48); poi «prima non perdeva» (60), e la risposta (98). E il no
@ripresa
def o02_collega(): T='Può darsi. Confronti che cosa c’è dentro. Nel mio: pezzi di marca, prova finale, garanzia scritta.'; return chat_mano(66,'Signora Carla',((-9,'sx','Il suo collega fa metà prezzo.'),(34,'dx',T),(54,'sx','Giusto. Allora facciamo mercoledì.')),((9,33,T,0),))
T22A='Il tubo vecchio nel muro perde. In più: 3 ore 135 €, tubo nuovo 45 €, IVA 18 €. Fanno 198 €.'; T22B='Totale nuovo: 374 €. Non è compreso: rifare il muro. Va bene?'; T22C='No: era già marcio. L’acqua tolta e rimessa lo ha finito. È scritto sul preventivo.'
@ripresa
def o02_imprevisto(): return chat_mano(124,'Signora Carla',((-20,'dx','img:'+FOTO22B+'|.02,.20,.98,.76'),(31,'dx',T22A),(53,'dx',T22B),(68,'sx','Ma prima non perdeva. L’ha rotto lei?'),(96,'dx',T22C),(110,'sx','Ho capito. Allora sì, va bene.')),((9,30,T22A,0),(34,52,T22B,0),(76,95,T22C,0)))
@ripresa
def o02_no(): T='Va bene, mi fermo. Paga solo il rubinetto: 176 €. L’acqua del bagno resta chiusa, perché il tubo perde.'; return chat_mano(62,'Signora Carla',((-30,'dx',T22B),(6,'sx','No, adesso non posso.'),(42,'dx',T)),((14,41,T,0),))
# ---------- 4. I rubinetti di chiusura del bagno: due manopole cromate sul muro, una con il segno rosso (calda) e una con il segno blu (fredda). La mano le chiude verso destra, una e poi l'altra

AX22=(63.,77.); AY22=112.
def manopola22(x,y,c):
    cr=me18('cromo22',c=(.80,.81,.82),m=1.,r=.07); F=[]; G=[]
    r=cil('rosone22',[(.8,0),(3.05,0),(3.22,.06),(3.26,.20),(2.9,.52),(2.0,.80),(1.42,.95),(1.32,1.15),(1.32,1.5),(.8,1.5)],cr,96,True); F.append(r); st=cil('gambo22',[(.001,1.2),(.78,1.2),(.78,2.2),(.001,2.2)],cr,48); F.append(st)
    n=120; V=[]; L=((1.95,.80),(1.98,.93),(2.10,1.0),(3.9,1.0),(4.10,.97),(4.24,.90),(4.32,.74)); R_=lambda a: 2.14+.24*math.cos(5*a)
    for h,k in L: V+=[(R_(2*math.pi*i/n)*k*math.cos(2*math.pi*i/n),h,R_(2*math.pi*i/n)*k*math.sin(2*math.pi*i/n)) for i in range(n)]
    q=oggetto('manopola22',[tuple(v3(*p)) for p in V],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(L)-1) for i in range(n)]+[tuple(range(n)),tuple((len(L)-1)*n+i for i in range(n))],cr,True); bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(q.data); bm.free(); q.data.set_sharp_from_angle(angle=.9); G.append(q)
    b=cil('segno22',[(.001,4.30),(.70,4.30),(.70,4.36),(.62,4.40),(.001,4.40)],me18('smalto22_%s'%('r' if c[0]>.3 else 'b'),c=c,r=.12,coat=.5),48); G.append(b)
    tr=tra18(x,y,0)@rot18((1,0,0),90)
    for o in F+G: o.matrix_world=nel18(tr); o['nome']='arresti22'
    return G
@ripresa
def o02_arresti():
    importa('D02',solo=('muro',)); luce_bagno(); cam_cm(*cam18('CAM22','((57,124,60),(70.6,110.6,1.5),50,9,(70,112,4))')); q=lambda i,a,b: sm(fra(i,a,b)); K1,K2=manopola22(AX22[0],AY22,(.55,.015,.01)),manopola22(AX22[1],AY22,(.015,.07,.42)); bpy.context.view_layer.update(); B0={o:o.matrix_world.copy() for o in K1+K2}
    ma=np.array((AX22[0],AY22,3.1)); k_=lambda g_: np.array([math.cos(math.radians(g_)),math.sin(math.radians(g_)),0.]); cor=unione18(tronco18((ma[0],ma[1],1.95),(0,0,1),2.30,0,2.36),tronco18((ma[0],ma[1],0),(0,0,1),3.2,0,.8),fermo18((0,0,0),(0,0,1)))
    H=Presa18('right',lambda m: palmo18(m,(-.82,.34,-.46),(-.42,-.02,-.91),ma+np.array([5.2,-2.6,6.2])),{a:(ma+k_(g_)*2.32,-k_(g_)) for a,g_ in (('t',215),('i',130),('m',85),('a',40))},cor,go=(ma[0]+52,ma[1]-12,46),da=(.80,-.28,.52),dice='la manopola del bagno',polso=60.)

    PR=((6.5,10.5),(13.,17.)),((25.,29.),(31.5,35.5)); AM=36.; dx=np.array((AX22[1]-AX22[0],0,0.))
    def anim(f):
        i=f/1.25; kn=[0.,0.]; an=AM; ap=0.; lon=0.
        for m,P in enumerate(PR):
            for k,(a,b) in enumerate(P):
                e_=q(i,a,b); kn[m]-=2*AM*e_
                if i>=a: an=AM-2*AM*e_
                if k==0 and b<i<P[1][0]: r=q(i,b+.3,P[1][0]-.3); an=-AM+2*AM*r; ap=math.sin(math.pi*min(1.,max(0.,(i-b)/(P[1][0]-b)))); lon=1.6*ap
        z=0.; s_=np.zeros(3)
        if 17.<=i<25.: r=q(i,18.,24.); an=-AM+2*AM*r; ap=min(1.,(i-17.)/1.2)*min(1.,max(0.,(25.-i)/1.2)); s_=dx*r; lon=4.2*math.sin(math.pi*min(1.,max(0.,(i-17.)/8.)))
        if i>=25.: s_=dx
        via=52*(1-q(i,.4,5.6))+54*q(i,36.6,42.6); ap=max(ap,1-q(i,4.8,6.4),q(i,35.6,37.))
        for G,x,k in ((K1,AX22[0],kn[0]),(K2,AX22[1],kn[1])): M=nel18(tra18(0,0,.15*k/360.)@rot18((0,0,1),k,(x,AY22,0))); [o.__setattr__('matrix_world',M@B0[o]) for o in G]
        H.posa(tra18(*s_)@rot18((0,0,1),an,ma),via+lon,ap,.8)
    return dict(n=55,anim=anim,camp=10,lastra=64,mobili=K1+K2+H.O,mar=.02,fuori_no=('mano','arresti22'))
# ---------- 5. Il muro del bagno di Carla, vicino al lavandino: le stesse piastrelle verdi, strette e sfalsate, che si vedono dietro il rubinetto. I pezzi del muro (macchia, traccia aperta, tubo di ferro) sono quelli delle lezioni C01 e C04: qui cambiano solo le piastrelle
VERDE22=((.020,.150,.165),(.030,.190,.205),(.016,.118,.136)); FOTO22A,FOTO22B='/home/claude/corso/lezioni/O02/foto_prima.jpg','/home/claude/corso/lezioni/O02/foto_macchia.jpg'
def piastrelle22(D,aperto,um=None):
    for o in list(bpy.data.objects):
        if (o.get('nome') or '').startswith('piastrell') and o.type=='MESH': bpy.data.objects.remove(o,do_unlink=True)
    sm=[D['smalto'](um,c,'smalto22_%d'%k) for k,c in enumerate(VERDE22)]; rg=np.random.default_rng(3)
    for j in range(14):
        for i in range(-6,6):
            x0=i*20.+(10. if j%2 else 0.); L=[(x0,x0+20.)]
            if aperto and 4<=j<8: L=[(a,b) for a,b in ((x0,min(x0+20.,-20.)),(max(x0,20.),x0+20.)) if b-a>1.]
            for a,b in L: o=D['scatola_uv']('piastrelle',a+.14,b-.14,j*10+.14,j*10+9.86,-.8,0,sm[int(rg.integers(0,3))]); o['nome']='piastrelle'
# ---------- 5a. La macchia: spunta e si allarga (0-24). La mano attacca tre pezzi di nastro di carta sul bordo: a destra (26-36), in alto (36-46), a sinistra (46-56). Finito a 60, senza mano. Poi quello che non deve succedere: la macchia passa il nastro (70-84)
NA22=((16.0,48.0,-4.),(-5.6,80.9,3.),(-20.2,52.0,5.))
def nastro22():
    m=me18('nastro_c22',c=(.84,.78,.56),r=.72); O=[]
    for x,y,g in NA22: o=scatola('nastro22',(0,0,0),(.48,.004,.19),m,.001); o.matrix_world=nel18(tra18(x,y,.03)@rot18((0,0,1),g))@o.matrix_world; o['nome']='nastro22'; O.append(o)
    t=testo_su('ore 11',.95,(.05,.08,.30),'nastro22',font=CAR['mano']); t.rotation_euler=(math.pi/2,0,0); t.location=v3(NA22[0][0],NA22[0][1],.058); bpy.context.view_layer.update(); return O,t
def muro22M(cam): D=altra18('C01'); P=D['Parete'](cam,umido=0.,mobile=False,attacchi=False); piastrelle22(D,False,P.um); return D,P,D['UM1'],(D['Macchia'](v3(-3,42,0),3,.05,4.2) if 'Macchia' in D else None)
@ripresa
def o02_macchia():
    D,P,UM,M=muro22M(cam18('CAM22M','((9,67,114),(-2,53,0),37,8,(-3,52,0))')); O,t=nastro22(); q=lambda i,a,b: sm(fra(i,a,b)); B0={o:o.matrix_world.copy() for o in O+[t]}; zona3d18('macchia22',(-22,80,.1),(16,80,.1),(16,26,.1),(-22,26,.1))
    H=Presa18('right',lambda m: palmo18(m,(-.40,.72,-.56),(-.12,-.55,-.83),(4.2,-5.6,6.2)),{'i':((-.7,.05,.05),(0,0,-1)),'m':((1.2,.1,.05),(0,0,-1))},fermo18((0,0,.03),(0,0,1)),go=(30,-34,40),da=(.52,-.40,.75),dice='attacca il nastro',polso=60.)
    def anim(f):
        i=f/1.25; P.um.metti(UM*q(i,1.,24.)+.27*q(i,70.,83.)); k=min(2,max(0,int((i-26.)//10))); j=i-26.-10*k; via=(1-q(j,0.,4.6))+q(j,6.6,9.8); d=np.array((.52,-.40,.75))*38*(1-q(j,0.,4.6)); x,y,_=NA22[k]; H.posa(tra18(x,y,0),38*via,.35*q(j,6.4,7.6),.6); H.H.mo.hide_render=not 26.2<i<55.7
        for n,o in enumerate(O+[t]):
            c=n if n<3 else 0; o.hide_render=i<26.2+10*c; o.matrix_world=nel18(tra18(*(d if c==k and j<6.6 and i<56 else (0,0,0))))@B0[o]
    return dict(n=106,anim=anim,camp=10,lastra=56,mobili=O+[t]+H.O+([M] if M else []),mar=.02,fuori_no=('mano','nastro22'))
# ---------- 5b. Il muro tagliato: dentro c'è il tubo di ferro, marcio, e l'acqua scende. fermi: 0, 42 (come c04_perde)
@ripresa
def o02_perde():
    D=altra18('C04'); d=D['c04_perde'](); piastrelle22(D,True); cam_cm(*cam18('CAM22P','((9,67,62),(-5,59.5,-4),42,9,(-4,60,-4))')); return d
# ---------- 5c. Lo stesso muro il giorno dopo: il tubo nuovo in mezzo ai due pezzi di ferro, con i suoi giunti. È asciutto, e il buco è ancora aperto. Un fotogramma solo
@ripresa
def o02_finito():
    D=altra18('C04'); D['c04_carta'](); piastrelle22(D,True); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome')=='carta']; cam_cm(*cam18('CAM22F','((13,70,78),(-4,59.5,-4),42,9,(-4,60,-4))')); return dict(n=1,anim=lambda f: None,camp=20,lastra=100)
# ---------- 5d. Le due foto, con il telefono in mano. Prima di cominciare: il muro asciutto (0, e la foto è fatta a 16). Dopo: la macchia con il nastro (20, e la foto è fatta a 36)
def schermo22(k,file):
    W,H=Telefono.W,Telefono.H; I=Image.new('RGB',(W,H),(8,9,11)); d=ImageDraw.Draw(I); P=Image.open(file).convert('RGB') if os.path.exists(file) else Image.new('RGB',(900,1200),(30,90,95)); h=915; r=max(W/P.width,h/P.height); P=P.resize((int(P.width*r)+1,int(P.height*r)+1),Image.LANCZOS); P=P.crop(((P.width-W)//2,(P.height-h)//2,(P.width-W)//2+W,(P.height-h)//2+h)); I.paste(Image.blend(P,Image.new('RGB',P.size,(255,255,255)),.72) if k==1 else P,(0,210)); d.text((W/2,120),'FOTO',font=car('uib',44),fill=(250,206,60),anchor='mm'); x,y=W/2,1290; d.ellipse((x-78,y-78,x+78,y+78),outline=(255,255,255),width=9); e=52 if k==1 else 62; d.ellipse((x-e,y-e,x+e,y+e),fill=(255,255,255))
    if k==2: p=P.resize((120,160)).crop((0,20,120,140)); I.paste(p,(58,1230)); d.rectangle((56,1228,180,1352),outline=(255,255,255),width=4)
    return I
@ripresa
def o02_fotomuro():
    cam=cam18('CAM22T','((12,72,128),(-1.5,53,0),34,11,(-6,54,60))'); D,P,UM,M=muro22M(cam); O,t=nastro22(); C=np.array(cam[0],float); f_=np.array(cam[1],float)-C; f_/=np.linalg.norm(f_); r_=np.cross(f_,(0,1,0)); r_/=np.linalg.norm(r_); u_=np.cross(r_,f_); p=C+41*f_-10.5*r_-2.2*u_; n_=C-p; T=TelefonoInMano(p,n_,lum=1.1); Q=DitoMT(T); I={(k,s_): schermo22(k,s_) for k in (0,1,2) for s_ in (FOTO22A,FOTO22B)}; q=lambda i,a,b: sm(fra(i,a,b))
    def stato(i): dopo=i>18.; j=i-20. if dopo else i; return dopo,j,(0 if j<9.4 else 1 if j<11.2 else 2)
    def anim(f):
        i=f/1.25; dopo,j,k=stato(i); s_=FOTO22B if dopo else FOTO22A; P.um.metti(UM if dopo else 0.); [setattr(o,'hide_render',not dopo) for o in O+[t]]; T.mostra(I[k,s_],(k,dopo)); Q.tocca(T.pixel(343,1290),1.2*(1-q(j,7.4,9.2))+1.2*q(j,10.4,11.6),(1-q(j,2.,7.6))+q(j,11.4,15.6))
    return dict(n=46,anim=anim,camp=12,lastra=56,mobili=[T.schermo,t]+O+Q.O+([M] if M else []),mar=.02,fuori_no=('mano','telefono'),**solo_bozza18(schermo=dict(o=T.schermo,img=lambda f: (lambda s: I[s[2],FOTO22B if s[0] else FOTO22A])(stato(f/1.25)))))
# ---------- 6. I pezzi: quanto li paghi tu, e quanto li metti a lei. Il rubinetto nuovo e i due tubi sono sul tavolo; i prezzi del negozio ci sono già; la mano scrive quelli per lei (6-17) e la differenza (20-28), poi se ne va (29-35)
@ripresa
def o02_pezzi():
    tavolo_vero(((3,47,30),(.4,0,-5.6),50,9,(0,.4,-5)),tazza=False); D=altra18('D05'); Z=importa('E01',solo=('mix','flex_f','flex_c')); [Z.mostra(i,False) for i in ('mix.incrostazione','mix.calcare','mix.staffa','mix.dado_fissaggio') if i in Z.P]; [Z.libera(i) for i in D['FLEX'] if i in Z.P]; T=Matrix.Translation((-17.0,2.9,-1.5))@Matrix.Rotation(math.radians(14),4,'Y')@Matrix.Rotation(math.radians(-90),4,'X')@Matrix.Translation((0,-85,-5)); D['muovi5'](Z,D['MIX']+D['FLEX']+('mix.tirante',),T)
    C=Foglio(21,14.8,5.2,1.6,-1.2,ppc=56,seme=3,nome='pezzi22',ruga=.6); W=C.ppc; B=C.vuoto(); d=ImageDraw.Draw(B); X=(.9,9.6,14.9,20.1); Y=(2.6,3.7,5.6,7.5); stampa18(d,W,.9,.75,'I PEZZI PER CARLA',1.0,'stb',NERO); griglia18(d,W,X,Y,('PEZZO','IO PAGO','A LEI'),.66); [riga_fissa22(d,W,*r) for r in ((1.2,3.95,'rubinetto Onda A2',8.0,1.0),(10.6,3.9,'50 €',4.,1.15),(1.2,5.85,'tubi e guarnizioni',8.0,1.0),(10.9,5.8,'8 €',4.,1.15))]; stampa18(d,W,1.2,8.35,'in più',.86,'stb',NERO); filo18(d,W,4.6,20.1,9.35)
    G=[g18(6,10,15.8,3.85,'60 €',4.,1.25,ROSSO,'manob'),g18(12.5,16.5,15.8,5.75,'10 €',4.,1.25,ROSSO,'manob'),g18(20,28,4.9,8.1,'12 €: il viaggio, e la garanzia',15.0,1.05)]
    zone18(C,{'pago22':(X[1],Y[0],X[2],Y[3]),'lei22':(X[2],Y[0],X[3],Y[3]),'inpiu22':(1.0,8.0,20.2,9.6)}); return scrive_mano18(45,C,B,G,dict(zona=(.5,.4,20.5,10.2),anche=[(-25,.2,-8),(-24,.2,10.5)],da=(.03,.84,.54),marg=(.03,.04)),_M18['Mano']('right',k=K),(.3,5.5),(29,35))
def riga_fissa22(d,W,x,y,t,w,h): h=giusto18(t,h,w,'mano'); testo_mano(d,x*W,y*W,t,h*W,1.,BLU,'mano')
# ---------- 7. Le stesse scritte di prima, ma con la mano: quanto chiedere? (finite a 50, la mano se n'è andata a 57)
@ripresa
def o02_quanto(): C,B=quaderno(); return scrive_mano18(72,C,B,[W_(5,13,2,1.7,'20 € all’ora',1.45),W_(15,23,10.8,1.95,'chiudi in un anno',1.10,ROSSO),L_(24,27,(1.7,3.0),(9.3,2.55)),W_(29,36,2,4.6,'90 € all’ora',1.45),W_(38,45,10.8,4.85,'nessuno ti chiama',1.10,ROSSO),L_(46,49,(1.7,5.9),(9.3,5.45)),W_(51,62,2,7.7,'Facciamo i conti',1.55,BLU,'manob')],{},_M18['Mano']('right',k=K),(.3,3.8),(50.4,57))
# ---------- 8. L'ultima acqua esce dal rubinetto VECCHIO, arrugginito: quello nuovo arriva dopo. È mano_lavabo_finisce (lezioni/comuni/gesti_mano.py), stessi fermi: 0 chiuso, 20 scorre ancora, 47 asciutto
@ripresa
def o02_ultima(): return mano_lavabo_finisce(True)
# ---------- 9. Le ore della settimana e i prezzi in Italia: le scene di O01/vere.py, con la penna appoggiata sul foglio mentre la voce parla (prima restava ferma a mezz'aria)

_ore22,_italia22=o02_ore,o02_italia
@ripresa
def o02_ore(): return penna_a_riposo18(_ore22,88,(0,69),19.2,15.2,penna=(.012,.20,.065),inchiostro=(20,110,60))
@ripresa
def o02_italia(): return penna_a_riposo18(_italia22,58,(0,45),19.5,11.6,'su_foglio')
# ---------- 10. La mia ora: le spese, la somma, le ore, il prezzo. La penna preme i tasti della calcolatrice

@ripresa
def o02_spese():
    tavolo_vero(((3,47,30),(.4,0,-5.6),50,9,(0,.4,-5)),tazza=False); C=Foglio(21,29.7,-5.4,7.4,.8,ppc=48,seme=4,nome='foglio18',ruga=.5); W=C.ppc; B=C.vuoto(); d=ImageDraw.Draw(B); X=(1.1,13.4,19.9); Y=[2.75,3.65]+[3.65+1.13*k for k in range(1,7)]; YT=Y[-1]
    stampa18(d,W,1.1,1.05,'LA MIA ORA',1.15,'stb',NERO); stampa18(d,W,19.8,1.25,'un esempio',.85,'mano',(170,96,24),'ra'); griglia18(d,W,X,Y,('LE SPESE DI UN ANNO','EURO'),.64); [stampa18(d,W,1.4,y+.20,t,.76,'st',NERO) for (t,_),y in zip(SPE18,Y[1:])]; d.rectangle((X[0]*W,YT*W,X[2]*W,(YT+1.3)*W),fill=(222,226,222),outline=(110,116,122),width=2); d.line((X[1]*W,YT*W,X[1]*W,(YT+1.3)*W),fill=(110,116,122),width=2); stampa18(d,W,1.4,YT+.26,'IN TUTTO',.82,'stb',NERO)
    R=((YT+1.75,'Le ore che mi pagano'),(YT+3.15,'La mia ora'),(YT+4.55,'Il mio prezzo')); [(stampa18(d,W,1.4,y+.22,t,.78,'stb',NERO),filo18(d,W,9.6,19.8,y+1.18)) for y,t in R]
    G=[]
    for k,((_,e),y) in enumerate(zip(SPE18,Y[1:])): a=5+6.5*k; h=1.02; w=car('manob',200).getlength(e)/200*h; G.append(g18(a,a+4.3,19.5-w,y-.10,e,6.,h,BLU,'manob'))
    w=car('manob',200).getlength('48.000')/200*1.2; G+=[g18(59,65,19.5-w,YT-.10,'48.000',6.,1.2,ROSSO,'manob'),g18(82,90,9.8,R[0][0]-.02,'28 × 43 = circa 1.200',9.9,1.05),g18(107,115,9.8,R[1][0]-.02,'48.000 : 1.200 = 40 €',9.9,1.05),g18(121,128,9.8,R[2][0]-.12,'45 € all’ora',9.8,1.25,VERDE,'manob')]
    Q=Calcolatrice(12.2,.6,-4); T=((0,'22000'),(49.3,'26000'),(53.3,'48000'),(72.3,'43'),(76.3,'1204'),(97.3,'1200'),(101.3,'40')); ta=lambda q: (lambda k: (lambda a,x,z: (12.2+x*math.cos(a)+z*math.sin(a),1.87,.6-x*math.sin(a)+z*math.cos(a)))(math.radians(-4),-3.3+(k%4)*2.2,-2.6+(k//4)*1.95))('C±%÷789×456−123+0,.='.index(q)); TO=((49,ta('0')),(53,ta('=')),(72,ta('3')),(76,ta('=')),(97,ta('0')),(101,ta('=')))
    dis=lambda f: next(t for a,t in reversed(T) if f>=a*1.25 or a==0)
    zone18(C,{'spese18':(X[0],Y[0],X[2],YT),'furg22':(X[0],Y[1],X[2],Y[2]),'attr22':(X[0],Y[2],X[2],Y[3]),'assic18':(X[0],Y[3],X[2],Y[4]),'stip18':(X[0],Y[6],X[2],Y[7]),'ore18':(1.1,R[0][0]-.1,19.9,R[0][0]+1.3),'ora18':(1.1,R[1][0]-.1,19.9,R[1][0]+1.3),'mio18':(1.1,R[2][0]-.1,19.9,R[2][0]+1.35)})
    return scrive(167,C,B,posa_penna18(G,(2,44,67,92,117,131),20.1,YT+5.9),tocchi=TO,altro=lambda f: Q.mostra(dis(f)),mobili=[Q.O[1]],zona=(.7,.7,20.2,YT+6.1),anche=[(x_,1.8,z_) for x_ in (6.8,17.6) for z_ in (-7.0,8.3)],da=(.03,.86,.51),marg=(.035,.04))
# ---------- 2. Il preventivo della signora Carla. Finite a: chi e che cosa 30, pezzi 42, prezzo 64, totale e IVA 80, non compreso 94, se trovo altro 108, quando e come si paga 138, le due firme 160, le ore vere 174
XP22=(15.3,19.0,24.9,28.5)
