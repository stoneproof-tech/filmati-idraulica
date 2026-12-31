

# ---------- 0. La fattura del rubinetto della signora Carla (il lavoro della lezione O02): prima la data e il nome, poi il lavoro, i pezzi, il prezzo. Finita a: data e nome 18, tutto 62
def foglio_fat33():
    tavolo_vero(((2.6,39,26),(.4,0,-.2),50,9,(0,0,0)),tazza=False); C=Foglio(29.7,21.,0,2.2,.8,ppc=44,seme=4,nome='fattura33',ruga=.5); W=C.ppc; B=C.vuoto(); d=ImageDraw.Draw(B); testata18(d,W,w=29.7); stampa18(d,W,1.4,2.1,'Fattura',1.45,'stb',NERO); stampa18(d,W,8.2,2.75,'n. 3',.85,'mano',BLU)
    for t,x,y,w in (('Data',14.6,2.35,13.6),('Cliente',1.4,4.9,26.8),('Che cosa ho fatto',1.4,7.5,26.8),('Con quali pezzi',1.4,10.1,26.8),('Prezzo',1.4,12.7,12.6),('IVA',15.0,12.7,3.6),('DA PAGARE',19.8,12.7,8.4)): stampa18(d,W,x,y,t,.66,'stb' if t=='DA PAGARE' else 'st',(76,82,88)); filo18(d,W,x,x+w,y+2.05)
    G=[g18(4,8.5,17.4,2.55,'14 gennaio',9.,1.25),g18(11,17,1.8,5.55,'Carla Neri, via Verdi 8, secondo piano',26.,1.15),g18(22,30,1.8,8.15,'tolto il rubinetto vecchio, montato il nuovo, provato',26.,1.15),g18(33,40,1.8,10.75,'rubinetto Onda modello A2, tubi, guarnizioni',26.,1.15),g18(43,46.5,1.8,13.35,'160 €',8.,1.15),g18(48.5,50.5,15.4,13.35,'16 €',4.,1.15),g18(53,57,20.4,13.25,'176 €',8.,1.35,ROSSO,'manob')]
    zone18(C,{'data33':(14.4,2.2,28.4,4.6),'cliente33':(1.2,4.8,28.4,7.2),'fatto33':(1.2,7.4,28.4,9.8),'pezzi33':(1.2,10.0,28.4,12.4),'prezzo33':(1.2,12.6,28.4,15.0)}); return C,B,G,dict(zona=(.4,.1,29.3,15.6),da=(.03,.88,.47),marg=(.03,.03))
@ripresa
def o03_fattura(): C,B,G,k=foglio_fat33(); return scrive(78,C,B,posa_penna18(G,(2,18,60),28.9,15.6),**k)

@ripresa
def o03_scrive(): C,B,G,k=foglio_fat33(); t=lambda g,a,b: (g[0],a*1.25,b*1.25)+tuple(g[3:]); return scrive_mano18(34,C,B,[t(G[0],6,10),t(G[1],13,19)],k,_M18['Mano']('right',k=K),(.3,5.5),(20,26))
def due_fogli_mano(n,A,B,cam=((1.5,46,30),(0,0,-1.2),50,9,(0,0,-1))):
    tavolo_vero(cam,tazza=False); L=[]; PO=[]
    for k,(ti,ri,kw) in enumerate((A,B)): F_=Foglio(21,29.7,0,0,0,ppc=40,seme=4+k,nome='foglio9',ruga=.35,y=.03+.02*k); I,_=documento(ti,ri,ppc=40,**kw); F_.mostra(I); L.append(F_); F_.posa((-1,1)[k]*11.3,7.2,(-1.6,1.4)[k],.03+.02*k); PO+=angoli(F_,(1.0,.5,20.0,kw.get('y0',6.2)+len(ri)*kw.get('passo',1.55)+.6))
    inquadra(PO,(.03,.84,.54),marg=(.035,.05)); M=(ManoFoglio('left'),ManoFoglio('right')); q=lambda i,a,b: sm(fra(i,a,b)); T=((.4,9.,9.8,14.6),(16.,25.,25.8,31.))
    def anim(f):
        i=f/1.25
        for k,(F_,(a,b,c_,d_)) in enumerate(zip(L,T)): e=q(i,a,b); s_=(-1,1)[k]; x,z=s_*(11.3+34*(1-e)),7.2+6*(1-e); F_.posa(x,z,(-1.6,1.4)[k]+s_*8*(1-e),.03+.02*k); F_.o.hide_render=i<a-.3; M[k].posa((x+s_*6.0,.16+.02*k,z-3.5),s_*52,1. if i<a-.3 else q(i,c_,d_))
    return dict(vero='superfici',n=n,anim=anim,camp=10,lastra=36,mobili=[F_.o for F_ in L]+M[0].O+M[1].O,mar=.02,ombra=(.04,.02,.04,.02),fuori_no=('mano',))
# ---------- 0b. Due fogli: la fattura si fa sempre, la dichiarazione si aggiunge se l'impianto è nuovo o cambiato. Tutti e due con la data e il cliente. La sinistra porta il primo (al suo posto a 9, senza mano a 15), la destra porta il secondo (a 26, senza mano a 33)
@ripresa
def o03_due(): return due_fogli_mano(44,('Fattura',(('Data','14 gennaio'),('Cliente','Carla Neri'),'Che cosa ho fatto','Pezzi, prezzo e IVA'),dict(ts=1.35,passo=2.2,y0=6.4)),('Dichiarazione',(('Data','30 gennaio'),('Cliente','Carla Neri'),'Impianto nuovo o cambiato','Tre fogli attaccati, due firme'),dict(ts=1.35,passo=2.2,y0=6.4,testata='Conformità',colore=(92,40,52))))
# ---------- 0c. La perizia dei danni e la polizza, con il suo nome vero sopra
@ripresa
def o03_polizza(): return due_fogli_mano(44,('Danni da acqua',(('Soffitto sotto','4.000 €'),('Parquet','3.500 €'),('Mobili','2.500 €'),('In tutto','10.000 €')),dict(ts=1.35,passo=2.2,y0=6.4,testata='Perizia',colore=(150,40,30))),('Responsabilità civile',(('Per un anno','300 €'),('Danni in casa del cliente','sì'),('Danni al piano di sotto','sì')),dict(ts=1.35,passo=2.2,y0=6.4,testata='Polizza',colore=(30,110,60))))
# ---------- 1. Riparazione, o impianto cambiato? Quattro esempi per parte. La colonna di sinistra è finita a 30, tutto a 62
@ripresa
def o03_quale():
    tavolo_vero(((3,47,30),(.4,0,-5.6),50,9,(0,.4,-5)),tazza=False); C=Foglio(29.7,21.,0,2.2,.8,ppc=44,seme=4,nome='quale33',ruga=.6); W=C.ppc; B=C.vuoto(); d=ImageDraw.Draw(B)
    for x,t,s_,c in ((1.2,'RIPARAZIONE','l’impianto è rimasto uguale',(28,104,60)),(15.4,'IMPIANTO CAMBIATO','un tubo in più, o un attacco spostato',(170,60,28))): d.rectangle((x*W,1.3*W,(x+13.1)*W,3.9*W),fill=c); stampa18(d,W,x+.5,1.5,t,1.05,'stb',(255,255,255)); stampa18(d,W,x+.5,2.85,s_,.68,'st',(240,243,240)); d.rectangle((x*W,3.9*W,(x+13.1)*W,14.9*W),outline=(150,156,162),width=3); [filo18(d,W,x+.5,x+12.6,y) for y in (5.85,7.75,9.65,11.55)]
    S=lambda x,y0,L,c: [g18(a,b,x+.8,y0+1.9*k,t,11.6,1.12,c) for k,(a,b,t) in enumerate(L)]
    G=S(1.2,4.55,((4,7.5,'guarnizione'),(9.5,12.5,'rubinetto cambiato'),(14.5,17,'tubo sotto il lavandino'),(19,23,'galleggiante')),BLU)+[g18(25.5,29.5,2.0,12.35,'fattura',11.6,1.7,(28,104,60),'manob')]+S(15.4,4.55,((33,38.5,'water spostato di un metro'),(40.5,44.5,'tubo nuovo nel muro'),(46.5,49.5,'attacco per la lavastoviglie'),(51.5,55,'bagno rifatto')),BLU)+[g18(56.5,61,16.0,12.45,'fattura + dichiarazione',12.0,1.45,(170,60,28),'manob')]
    zone18(C,{'rip33':(1.2,1.3,14.3,14.9),'camb33':(15.4,1.3,28.5,14.9)}); return scrive(80,C,B,posa_penna18(G,(2,62),28.6,15.0),zona=(.8,.9,28.9,15.3),da=(.03,.88,.47),marg=(.03,.035))
# ---------- 2. La visura: la penna cerchia la riga che conta. Finita a 30. È anche il certificato da allegare: dice che l'impresa è abilitata
def dis_visura33(C):
    W=C.ppc; B=C.vuoto(); d=ImageDraw.Draw(B); d.rectangle((0,0,29.7*W,.55*W),fill=(92,40,52)); stampa18(d,W,1.4,.95,'Camera di Commercio',.80,'stb',(92,40,52)); stampa18(d,W,28.3,1.0,'ESEMPIO',.80,'stb',(196,120,40),'ra'); stampa18(d,W,1.4,2.2,'Visura dell’impresa',1.25,'stb',NERO); filo18(d,W,1.4,28.3,4.1)
    for t,v,y in (('Impresa','Idraulica Rossi',4.5),('Titolare','Mario Rossi',5.95),('Responsabile tecnico','Luca Bianchi',7.4)): stampa18(d,W,1.4,y+.12,t,.78,'st',(84,90,98)); stampa18(d,W,10.4,y,v,.95,'stb',NERO)
    stampa18(d,W,1.4,9.25,'Che impianti può fare',.95,'stb',NERO); X=(1.4,20.4,28.3); Y=[10.55+1.2*k for k in range(5)]; [d.line((x*W,Y[0]*W,x*W,Y[-1]*W),fill=(110,116,122),width=2) for x in X]; [d.line((X[0]*W,y*W,X[-1]*W,y*W),fill=(110,116,122),width=2) for y in Y]
    for (t,v),y in zip((('Acqua e scarichi','abilitata'),('Riscaldamento','abilitata'),('Gas','no'),('Corrente elettrica','no')),Y): stampa18(d,W,1.8,y+.18,t,.82,'st',NERO); stampa18(d,W,(X[1]+X[2])/2,y+.18,v,.82,'stb',(28,104,60) if v!='no' else (160,46,32),'ma')
    G=[L_(6*1.25,12*1.25,(10.4,8.55),(17.6,8.5),c=BLU,g=.12),O_(16*1.25,26.5*1.25,14.9,Y[0]+.60,14.0,.86,ROSSO,.13)]
    return B,inchiostro18(G)
@ripresa
def o03_visura():
    tavolo_vero(((3,47,30),(.4,0,-5.6),50,9,(0,.4,-5)),tazza=False); C=Foglio(29.7,21.,0,2.2,-.8,ppc=44,seme=5,nome='visura33',ruga=.5); W=C.ppc; B,G=dis_visura33(C); Y=[10.55+1.2*k for k in range(5)]; zone18(C,{'acqua33':(1.2,Y[0]-.1,28.5,Y[1]+.1),'tit33':(1.2,5.8,28.5,7.2),'resp33':(1.2,7.25,28.5,8.7),'certificato33':(.8,.6,28.9,15.6)}); return scrive(41,C,B,posa_penna18(G,(2,30),28.8,15.5),zona=(.6,.1,29.1,15.8),da=(.03,.88,.47),marg=(.03,.035))
# ---------- 3. La dichiarazione di esempio. Finite a: chi, dove e la data 32, il lavoro 48, la prova 66, i tre fogli 84, le firme 112
def dis_dichiara33(C):
    W=C.ppc; B=C.vuoto(); d=ImageDraw.Draw(B); d.rectangle((0,0,29.7*W,.55*W),fill=(92,40,52)); stampa18(d,W,1.3,1.0,'DICHIARAZIONE DI CONFORMITÀ',1.12,'stb',NERO); stampa18(d,W,28.4,1.1,'ESEMPIO',.80,'stb',(196,120,40),'ra'); stampa18(d,W,1.3,2.4,'modulo della Camera di Commercio, impianto dell’acqua',.60,'st',(96,102,108))
    for t,x,y,x1 in (('Impresa',1.3,3.6,14.6),('Cliente',1.3,5.6,8.6),('Data',9.6,5.6,14.6),('Dove',1.3,7.6,14.6),('Che cosa è stato fatto',1.3,9.6,14.6)): stampa18(d,W,x,y,t,.62,'st',(76,82,88)); filo18(d,W,x-.1,x1,y+1.85)
    filo18(d,W,1.2,14.6,12.7); X=(15.6,21.4,28.5); Y=[4.55,5.35,6.50,7.65]; stampa18(d,W,15.6,3.55,'LA PROVA DI PRESSIONE',.68,'stb',NERO); griglia18(d,W,X,Y,('ORA','BAR'),.56); stampa18(d,W,15.6,8.35,'FOGLI ATTACCATI',.68,'stb',NERO)
    for t,y in (('schema dell’impianto',9.4),('elenco dei materiali',10.75),('certificato dell’impresa',12.1)): d.rounded_rectangle((15.7*W,y*W,16.7*W,(y+1.)*W),5,outline=(60,66,72),width=4); stampa18(d,W,17.2,y+.5,t,.78,'st',NERO,'lm')
    [(filo18(d,W,x,x+11.6,16.1),stampa18(d,W,x+5.8,16.2,t,.58,'st',(96,102,108),'mt')) for x,t in ((1.4,'il titolare'),(16.2,'il responsabile tecnico'))]
    G=[g18(5,11.5,1.5,4.17,'Idraulica Rossi, di Mario Rossi',12.9,1.0),g18(13.5,17,1.5,6.17,'Carla Neri',6.9,1.0),g18(19,22.5,9.8,6.17,'30 gennaio',4.7,1.0),g18(24.5,30.5,1.5,8.17,'via Verdi 8, secondo piano',12.9,1.0),g18(34,40,1.5,10.17,'tubo nuovo dell’acqua, nel bagno:',12.9,1.0),g18(42,46.5,1.5,11.45,'lavandino e doccia',12.9,1.0),
       g18(51,54,17.2,Y[1]+.03,'9:30',4.,1.0),g18(55,57,23.6,Y[1]-.02,'11',4.,1.05,BLU,'manob'),g18(59,62,17.1,Y[2]+.03,'11:30',4.,1.0),g18(63,65,23.4,Y[2]-.02,'10,9',4.,1.05,BLU,'manob')]+[spunta18(a*1.25,b*1.25,15.76,y+.08,.86) for (a,b),y in zip(((69,72),(74,77),(79,82)),(9.4,10.75,12.1))]+[g18(87,97,2.6,14.2,'Mario Rossi',9.,1.8,BLU,'firma'),g18(108.5,118,17.6,14.2,'Luca Bianchi',9.,1.8,(30,34,44),'firma')]
    return B,inchiostro18(G)
@ripresa
def o03_compila():
    tavolo_vero(((3,47,30),(.4,0,-5.6),50,9,(0,.4,-5)),tazza=False); C=Foglio(29.7,21.,0,2.2,.8,ppc=44,seme=4,nome='dichiara33',ruga=.5); W=C.ppc; B,G=dis_dichiara33(C); X=(15.6,21.4,28.5); zone18(C,{'chi33':(1.2,3.5,14.7,9.5),'data34':(9.4,5.5,14.7,7.5),'lavoro33':(1.2,9.5,14.7,12.8),'prova33':(15.4,3.45,28.6,7.75),'allegati33':(15.4,8.2,28.6,13.3),'firme33':(1.2,13.7,28.4,16.95),'firma_tit33':(1.2,13.7,13.2,16.95),'firma_resp33':(16.0,13.7,28.4,16.95)}); return scrive(156,C,B,posa_penna18(G,(2,32,48,66,84,121),29.0,16.6),cambi=((97.3,108.2,(.075,.16,.19)),),zona=(.4,.1,29.3,17.0),da=(.03,.88,.47),marg=(.03,.03))
# ---------- 4. Lo schema (finito a 56) e l'elenco dei materiali (84). Il muro visto di fronte: un quadretto sono dieci centimetri
def dis_schema33(C):
    W=C.ppc; B=quadretti(C.vuoto(),W); d=ImageDraw.Draw(B); stampa18(d,W,1.2,.95,'Schema: tubo dell’acqua fredda, bagno',.95,'mano',BLU); stampa18(d,W,17.6,.95,'Materiali',.95,'mano',BLU); stampa18(d,W,1.2,2.2,'altezze in centimetri, dal pavimento',.74,'mano',(70,80,120)); q=.5; yp=13.0; h=lambda cm: yp-cm/10.*q
    LI=lambda a,b,*P,**k: L_(a*1.25,b*1.25,*P,**{'c':NERO,'g':.14,**k}); az=(24,84,176); xf,xl,xd=(1.8,6.2,12.4)
    G=[LI(4,9,(1.2,yp),(15.8,yp),g=.18),g18(10,13,12.2,yp+.12,'pavimento',4.2,.75),LI(16,22,(xf,h(38)),(xd,h(38)),(xd,h(110)),c=az),LI(24,26,(xl,h(38)),(xl,h(55)),c=az),O_(27.5*1.25,28.5*1.25,xl,h(55),.17,.17,az,.17),O_(29.5*1.25,30.5*1.25,xd,h(110),.17,.17,az,.17),
       g18(32,35,xl-1.6,h(55)-1.45,'lavandino 55',4.6,.80),g18(37,40,xd-1.9,h(110)-1.45,'doccia 110',4.6,.80),g18(42,46.5,1.3,h(38)-1.35,'da qui arriva',3.4,.72),LI(48,50,(3.9,yp-.12),(3.9,h(38)+.16),c=ROSSO,g=.07),g18(51,54.5,4.15,yp-1.35,'38',2.,1.0,ROSSO,'manob'),
       g18(59,63.5,17.8,2.6,'tubo multistrato 20,',10.8,.92),g18(64,67,18.3,3.75,'marca Onda, 12 metri',10.3,.86),g18(69,72.5,17.8,5.6,'raccordi a pressare 20,',10.8,.92),g18(73,75.5,18.3,6.75,'marca Onda, 10 pezzi',10.3,.86),g18(77.5,80.5,17.8,8.6,'guaina isolante,',10.8,.92),g18(81,83.5,18.3,9.75,'marca Riva, 12 metri',10.3,.86)]
    d.line((16.9*W,.7*W,16.9*W,14.0*W),fill=(120,130,142),width=3)
    return B,inchiostro18(G)
@ripresa
def o03_schema():
    tavolo_vero(((2.6,39,26),(.4,0,-.2),50,9,(0,0,0)),tazza=False); C=Foglio(29.7,21.,0,2.,-1.0,ppc=48,seme=3,nome='schema33',ruga=.6); W=C.ppc; B,G=dis_schema33(C); zone18(C,{'elenco33':(17.3,.7,28.9,11.2)}); return scrive(108,C,B,posa_penna18(G,(2,56,84),28.6,14.2),zona=(.8,.6,28.9,14.6),da=(.04,.87,.49),marg=(.03,.035))
# ---------- 5. «Perde di nuovo»: la risposta giusta
@ripresa
def o03_perde(): T='Buongiorno. Vengo domani alle 8. Intanto chiuda i due rubinetti sotto il lavandino, verso destra.'; return chat_mano(64,'Signora Carla',((-9,'sx','Buongiorno. Il rubinetto nuovo perde!'),(36,'dx',T),(47,'sx','Fatto. Grazie, a domani.')),((9,35,T,0),))
# ---------- 6. La foto prima di chiudere il muro: la mano destra tiene il metro dall'alto, senza coprire il tubo; la sinistra scatta con il telefono. Sullo schermo si legge trentotto

FOTO33='/home/claude/corso/lezioni/O03/foto_muro.jpg'
XM33,ZM33=11.6,3.10
def muro33(cam): D=altra18('B15'); D['scena15'](cam); O,E=D['metro_v'](62); [o.__setitem__('nome','metro_lungo') for o in O]; M0=tra18(XM33,0,ZM33)@rot18((0,0,1),90); E.matrix_world=nel18(M0); return O,E,M0
@ripresa
def o03_base(): muro33(cam18('CAM33B','((10.2,41.0,38.5),(9.6,39.3,3.2),50,11,(10,38,3.2))')); return dict(n=1,anim=lambda f: None,camp=24,lastra=110)
def schermo33(k):
    W,H=Telefono.W,Telefono.H; I=Image.new('RGB',(W,H),(8,9,11)); d=ImageDraw.Draw(I); P=Image.open(FOTO33).convert('RGB') if os.path.exists(FOTO33) else Image.new('RGB',(900,1200),(150,80,50)); h=915; r=max(W/P.width,h/P.height); P=P.resize((int(P.width*r)+1,int(P.height*r)+1),Image.LANCZOS); P=P.crop(((P.width-W)//2,(P.height-h)//2,(P.width-W)//2+W,(P.height-h)//2+h)); Q=Image.blend(P,Image.new('RGB',P.size,(255,255,255)),.72) if k==1 else P; I.paste(Q,(0,210)); d.text((W/2,120),'FOTO',font=car('uib',44),fill=(250,206,60),anchor='mm'); x,y=W/2,1290; d.ellipse((x-78,y-78,x+78,y+78),outline=(255,255,255),width=9); e=52 if k==1 else 62; d.ellipse((x-e,y-e,x+e,y+e),fill=(255,255,255))
    if k==2: p=P.resize((120,160)).crop((0,20,120,140)); I.paste(p,(58,1230)); d.rectangle((56,1228,180,1352),outline=(255,255,255),width=4)
    return I
@ripresa
def o03_foto():
    O,E,M0=muro33(cam18('CAM33','((27,77.5,76),(14.2,31.5,3),33,11,(9,40,6))')); q=lambda i,a,b: sm(fra(i,a,b)); z=ZM33+.34; cm=bpy.context.scene.camera
    H=Presa18('right',lambda m: palmo18(m,(-.72,-.50,-.48),(-.30,-.12,-.94),(XM33+7.4,57.4,z+4.6)),{'i':((XM33+.5,52.2,z),(0,0,-1)),'m':((XM33+.3,50.1,z),(0,0,-1)),'a':((XM33+.6,48.0,z),(0,0,-1))},fermo18((0,0,z),(0,0,1)),go=(58,106,44),da=(.62,.62,.48),dice='tiene il metro',polso=60.)

    Tel=Telefono(lum=1.1); C=np.array((27,77.5,76.)); f_=np.array((14.2,31.5,3.))-C; f_/=np.linalg.norm(f_); r_=np.cross(f_,(0,1,0)); r_/=np.linalg.norm(r_); u_=np.cross(r_,f_); p=C+40*f_-12.6*r_-2.6*u_; n_=C-p; n_/=np.linalg.norm(n_); rr=np.cross((0,1.,0),n_); rr/=np.linalg.norm(rr); uu=np.cross(n_,rr); MT=np.eye(4); MT[:3,:3]=np.c_[rr,n_,-uu]; MT[:3,3]=p; w=lambda a,b,c=0.: p+rr*a+uu*b+n_*c
    def sdf(P): q_=(P-p)@np.c_[rr,uu,n_]-np.array((0,0,.42)); d=np.abs(q_)-np.array((3.66,7.65,.42)); return np.linalg.norm(np.maximum(d,0),axis=1)+np.minimum(d.max(1),0)
    S=Presa18('left',lambda m: palmo18(m,rr*.82+uu*.50-n_*.28,n_,w(-1.6,-3.6,-2.2)),{'t':(w(-3.66,-1.6,.42),rr),'i':(w(3.66,.6,.42),-rr),'m':(w(3.66,-1.6,.42),-rr),'a':(w(3.66,-3.7,.42),-rr)},sdf,go=tuple(p+np.array((-24,-38,18.))),da=-rr*.72-uu*.55+n_*.42,dice='il telefono',polso=60.)
    I=[schermo33(k) for k in (0,1,2)]; ho=lambda x,y: w((x/Telefono.W-.5)*6.86,(.5-y/Telefono.H)*14.7,.95); zona3d18('misura33',*[ho(*q_) for q_ in ((360,690),(590,690),(590,870),(360,870))])
    def anim(f):
        i=f/1.25; a=1-q(i,1,12.5); X=tra18(44*a,30*a,22*a)@rot18((0,0,1),-9*a,(XM33,0,ZM33)); E.matrix_world=nel18(X@M0); H.posa(X,0.,0.,1.); b=1-q(i,14.6,22.6); d=S.da*46*b; Tel.p.matrix_world=nel18(tra18(*d)@MT); S.posa(tra18(*d),0.,0.,1.); k=0 if i<25.2 else 1 if i<27. else 2; Tel.mostra(I[k],k); [setattr(o,'hide_render',i<14.4) for o in Tel.O+S.O]
    return dict(n=39,anim=anim,camp=12,lastra=64,mobili=O+H.O+Tel.O+S.O,mar=.02,fuori_no=('mano','metro_lungo','telefono'),**solo_bozza18(schermo=dict(o=Tel.O[2],img=lambda f: I[0 if f/1.25<25.2 else 1 if f/1.25<27. else 2])))
# ---------- 6b. Gli allegati si attaccano davvero: la mano fa scivolare lo schema con i materiali sotto la dichiarazione (2-16), poi la visura (21-35), e mette la molla (41-47). Finito a 56, senza mano
@ripresa
def o03_tre():
    tavolo_vero(((3,47,30),(.4,0,-5.6),50,9,(0,.4,-5)),tazza=False)
    A=Foglio(29.7,21.,0,0,.8,y=.115,ppc=44,seme=4,nome='dichiara33',ruga=.35); B,G=dis_dichiara33(A); I=B.copy(); disegna_gesti(I,[g for g in G if g[2]<67*1.25],1e6,44); A.mostra(I)
    S=Foglio(29.7,21.,30,0,-1.,y=.07,ppc=48,seme=3,nome='schema33',ruga=.3); B,G=dis_schema33(S); I=B.copy(); disegna_gesti(I,G,1e6,48); S.mostra(I)
    V=Foglio(29.7,21.,30,0,1.,y=.03,ppc=44,seme=5,nome='visura33',ruga=.3); B,G=dis_visura33(V); I=B.copy(); disegna_gesti(I,G,1e6,44); V.mostra(I)
    ne=me18('molla_n33',c=(.012,.012,.014),r=.34,coat=.3); ac=me18('molla_a33',c=(.72,.73,.75),m=1.,r=.18); mo=bpy.data.objects.new('molla33',None); bpy.context.scene.collection.objects.link(mo); O=[scatola('molla33',tuple(v3(0,.42,-.55)),(4.1*K,1.5*K,.95*K),ne,.02)]
    for s_ in (1,-1): O.append(tubo([v3(*p_) for p_ in ((-1.3,.42+.36*s_,.1),(-1.5,.42+.44*s_,1.0),(-1.0,.42+.50*s_,2.5),(-.5,.42+.52*s_,2.9),(.5,.42+.52*s_,2.9),(1.0,.42+.50*s_,2.5),(1.5,.42+.44*s_,1.0),(1.3,.42+.36*s_,.1))],.07*K,12,ac,'molla33')) if s_>0 else None
    [(setattr(o,'parent',mo),o.__setitem__('nome','molla33')) for o in O]
    inquadra([(-15.6,0,-11.2),(-15.6,0,13.2),(27.0,0,-11.2),(27.0,0,13.4)],(.02,.88,.47),marg=(.025,.03))
    q=lambda i,a,b: sm(fra(i,a,b)); M=ManoFoglio('right'); H=Presa18('right',lambda m: palmo18(m,(-.80,-.52,-.28),(-.30,-.62,.72),(6.4,4.8,2.2)),{'t':((.5,.5,.22),(0,0,-1)),'i':((.5,.5,-1.32),(0,0,1)),'m':((-1.0,.5,-1.32),(0,0,1))},unione18(fermo18((0,.12,0),(0,1,0)),scatola_sdf18((0,.42,-.55),(2.05,.47,.75))),go=(38,26,22),da=(.72,.45,.53),dice='la molla',polso=60.)
    def anim(f):
        i=f/1.25; via=1.; p=(60,.1,0)
        for C,t0,x1,z1,g0,y0 in ((S,2.,1.5,1.35,-1.,.07),(V,21.,3.0,2.7,1.,.03)):
            e=q(i,t0,t0+14); x=62+(x1-62)*e; C.posa(x,z1*e+.6*(1-e),g0*(1-e)+.8*e,y0); C.o.hide_render=i<t0-.3
            if t0-.3<=i<t0+18.6: p=(x+14.1,y0+.10,z1*e+3.2); via=q(i,t0+14.4,t0+18.4)
        M.posa(p,88,via); k=q(i,40.5,46.6); X=tra18(6.2+16*(1-k),.02+12*(1-k),-9.8+18*(1-k)); mo.matrix_world=Matrix(np.array(nel18(X)).tolist())@Matrix.Rotation(math.radians(.8),4,'Z'); [setattr(o,'hide_render',i<40.4) for o in O]; H.posa(X,34*q(i,48.,54.6),.9*q(i,47.2,48.8),.8); H.H.mo.hide_render=not 40.4<=i<54.4
    return dict(vero='superfici',n=71,anim=anim,camp=10,lastra=36,mobili=[S.o,V.o]+O+M.O+H.O,mar=.02,ombra=(.04,.03,.04,.02),fuori_no=('mano',),**solo_bozza18(schermo=dict(o=A.o,img=lambda f,I=A.f: Image.fromarray((np.array(I.im.pixels[:],np.float32).reshape(I.h,I.w,4)[::-1,:,:3]*255).astype(np.uint8)))))
# ---------- 7. La cartellina per il cliente, con le foto dei tubi nuovi e la prova giusta: undici bar alle nove, dieci e nove alle undici (come nella lezione della prova)
@ripresa
def o03_busta():
    tavolo_vero(C_DOC,tazza=False); m,_=mat('busta9',c=(.030,.085,.17),r=.42,coat=.1); b=lastra_tonda('busta',47.,33.,.10,1.2,m,.03,0.,'busta9'); b.location=v3(0,0,1.0)
    A,_=documento('Dichiarazione',(('Data','30 gennaio'),('Cliente','Carla Neri'),'Schema e materiali','Due firme'),ts=1.5,passo=2.5,y0=6.4,testata='Conformità',colore=(92,40,52)); D1=Foglio(21,29.7,0,0,0,seme=4,nome='conformita9',ruga=.5,ppc=48); D1.mostra(A)
    def foto18(taglio,scritta,seme):
        P=Image.open(FOTO33 if os.path.exists(FOTO33) else foto_di('e01_muro',0)).convert('RGB'); w,h=P.size; P=P.crop((int(taglio[0]*w),int(taglio[1]*h),int(taglio[2]*w),int(taglio[3]*h))); q='/tmp/o03_foto_%d.jpg'%seme; P.save(q,quality=95); F_=foto_su_carta(q,0,0,0,15.,10.,nome='foto9',seme=seme); I=F_.vuoto((252,252,250)); a,b_=int(14.1*60),int(7.9*60); r=max(a/P.width,b_/P.height); Z=P.resize((int(P.width*r)+1,int(P.height*r)+1),Image.LANCZOS); Z=Z.crop(((Z.width-a)//2,(Z.height-b_)//2,(Z.width-a)//2+a,(Z.height-b_)//2+b_)); I.paste(Z,(27,27)); ImageDraw.Draw(I).text((40,int(8.42*60)),scritta,font=car('mano',55),fill=BLU); F_.mostra(I); return F_
    F1=foto18((0.,.0,1.,1.),'bagno, muro della porta, 26 gennaio',7); F2=foto18((.0,.22,1.,.78),'trentotto dal pavimento',8)
    P_,_=documento('Prova di pressione',(('Data','26 gennaio'),('Ore 9:30','11 bar'),('Ore 11:30','10,9 bar')),w=14.8,h=21.,ts=1.25,passo=2.1,y0=6.2,testata='Collaudo',colore=(30,110,60)); D2=Foglio(14.8,21.,0,0,0,seme=6,nome='prova9',ruga=.5,ppc=48); D2.mostra(P_)
    G_,_=documento('Garanzia',('Rubinetto','5 anni','con la fattura'),w=10.5,h=14.8,ts=1.0,passo=1.8,y0=5.4,testata='',colore=(150,90,24)); d=ImageDraw.Draw(G_); d.rectangle((48,53,460,106),fill=(250,249,245)); d.text((86,58),'Istruzioni',font=car('stb',41),fill=(150,90,24)); D3=Foglio(10.5,14.8,0,0,0,seme=7,nome='garanzia9',ruga=.5,ppc=48); D3.mostra(G_)
    B1=biglietto(0,0); I=B1.vuoto((252,252,250)); d=ImageDraw.Draw(I); W=110; d.rectangle((0,0,.55*W,5.5*W),fill=(24,74,104)); d.text((1.1*W,.45*W),'Idraulica Rossi',font=car('stb',.80*W),fill=(24,74,104)); d.text((1.1*W,1.65*W),'tel. 000 000 000',font=car('stb',.88*W),fill=(22,26,32)); d.text((1.1*W,2.95*W),'l’acqua si chiude',font=car('mano',.92*W),fill=BLU); d.text((1.1*W,3.95*W),'vicino al contatore',font=car('mano',.92*W),fill=BLU); B1.mostra(I)
    L=[(D1,-11.4,1.4,1.5,(7.4,6.)),(F1,-12.6,9.4,-4.,(5.2,1.6)),(F2,3.0,11.4,3.,(5.2,1.6)),(D2,6.0,-3.4,-1.5,(5.0,5.)),(D3,17.4,-5.0,2.5,(3.0,3.6)),(B1,16.6,11.6,-4.,(2.6,1.0))]
    inquadra([(x,.1,z) for x in (-23.6,23.8) for z in (-15.8,17.6)],(.03,.86,.50),marg=(.03,.035)); M=ManoFoglio('right'); q=lambda i,a,b: sm(fra(i,a,b)); PA=11.
    def anim(f):
        i=f/1.25; p=(60,.2,60); via=1.; g_=40.
        for k,(F_,x,z,g,(a,b)) in enumerate(L):
            t0=2.+PA*k; e=q(i,t0,t0+7.2); X,Z_=x+52*(1-e),z+40*(1-e); y=.13+.035*k; F_.posa(X,Z_,g+12*(1-e),y); F_.o.hide_render=i<t0-.2
            if t0-.2<=i<t0+PA-.2: p=(X+a,y+.10,Z_+b); via=q(i,t0+7.4,t0+10.6)
        M.posa(p,g_,via)
    return dict(vero='superfici',n=86,anim=anim,camp=10,lastra=36,mobili=[q_[0].o for q_ in L]+M.O,mar=.02,ombra=(.04,.03,.04,.02),fuori_no=('mano',))
# ---------- 9. Un anno, due anni: la scena di O01/vere.py, con la penna appoggiata sul foglio mentre la voce parla (prima restava ferma a mezz'aria)

_anni33=o03_anni
@ripresa
def o03_anni(): return penna_a_riposo18(_anni33,55,(0,43),18.9,6.5)
