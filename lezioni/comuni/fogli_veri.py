

if 'lista_spunte' not in globals(): exec(compile(open('/home/claude/corso/lezioni/O01/vere.py').read(),'O01/vere.py','exec'),globals())
def zona9(C,id_,x0,y0,x1,y1): P=[C.dove(a*C.ppc,b*C.ppc,.12) for a,b in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))]; o=oggetto('zona9',[tuple(v3(*p)) for p in P],[(0,1,2,3)],None,False); o['nome']=id_; o['zona']=1; o.hide_render=True; return o
def lista9(n,titolo,sotto,righe,ids=None,f0=5.,passo=12.,dy=2.55,k=1.,nome='lista9',cam=((3,47,30),(.4,0,-5.6),50,9,(0,.4,-5))):
    tavolo_vero(cam,tazza=True); cartellina(0,1.2,1.5); C=Foglio(21,29.7,0,1.6,1.5,y=.42,ppc=48,seme=4,nome=nome,ruga=.5); P_=Penna(); B=C.vuoto(); d=ImageDraw.Draw(B); W=C.ppc; Y=[(6.35+i*dy)*W for i in range(len(righe))]
    d.text((1.9*W,3.0*W),titolo,font=car('stb',1.22*W),fill=(20,24,30)); d.text((1.9*W,4.45*W),sotto,font=car('mano',.92*W),fill=(18,40,120)); d.line((1.9*W,5.75*W,19.1*W,5.75*W),fill=(120,126,132),width=3)
    for i,((a,b),y) in enumerate(zip(righe,Y)): d.rounded_rectangle((16.9*W,y+.16*W,(16.9+1.5*k)*W,y+(.16+1.5*k)*W),6,outline=(60,66,72),width=4); d.text((1.9*W,y-.06*W),f'{i+1}. {a}',font=car('stb',1.12*k*W),fill=(20,24,30)); d.text((2.75*W,y+1.10*k*W),b,font=car('st',.80*k*W),fill=(84,90,98))
    for i,q in enumerate(ids or ()): zona9(C,q,1.3,6.25+i*dy,19.4,6.25+(i+1)*dy-.12)
    fo=6.35+dy*len(righe)+.1; inquadra([C.dove(a*W,b*W) for a in (.6,20.4) for b in (1.9,fo)]+[C.dove(10.5*W,-1.2*W)],(.05,.84,.54),marg=(.05,.045)); G=[]
    def punta(j,w,e=None): q=spunta_mano(e or ImageDraw.Draw(Image.new('RGB',(8,8))),17.0*W,Y[j]+.26*W,1.18*k*W,w); return q
    def img(f):
        I=B.copy(); e=ImageDraw.Draw(I)
        for j in range(len(righe)):
            w=min(1.,max(0.,(f-f0-j*passo)/(passo*.42)))
            if w>0: punta(j,w,e)
        return I
    def anim(f):
        C.mostra(img(f),round(f*2)); h=(f-f0)/passo; i=int(max(0,min(len(righe)-1,math.floor(h)))); u=h-i; pt=lambda j,w: C.dove(*punta(j,max(1e-3,w)))
        if h<0: p=pt(0,0.)+Vector((3.4,0,2.6)); su=1.6
        elif u<=.42: p=pt(i,min(1.,u/.42)); su=0.
        else: a=pt(i,1.); b=pt(i+1,0.) if i+1<len(righe) else a+Vector((3.6,0,2.4)); t=sm(min(1.,(u-.42)/.58)); p=a+(b-a)*t; su=1.7*math.sin(math.pi*t) if i+1<len(righe) else 1.7*t
        P_.posa(p,40,-48,su)
    return dict(n=n,anim=anim,camp=10,lastra=30,mobili=[C.o]+P_.O,mar=.02,ombra=(.05,.03,.05,.02),schermo=dict(o=C.o,f=C.f,img=img,modo='carta',tinta='carta9'))
def quad9(nome,cam=C_QUA,x=0.,z=9.2,gradi=-1.5,tazza=True,righe=True): tavolo_vero(cam,tazza=tazza); C=Foglio(21,29.7,x,z,gradi,ppc=48,seme=3,nome=nome,ruga=.7); return C,(quadretti(C.vuoto(),48) if righe else C.vuoto())
# ---------- liste ----------
@ripresa
def n01_ordine(): return lista9(88,'PRIMA DI APRIRE UN TUBO','sempre in quest’ordine',(('Avviso','chi lavora sulla linea lo sa'),('Fermo','la pompa, dal quadro'),('Chiudo','le valvole, da tutte e due le parti'),('Blocco','con il mio lucchetto'),('Scarico','sfiato in alto, scarico in basso'),('Verifico','manometri a zero, e niente che esce'),('Lavoro','e alla fine riavvio, avvisando di nuovo')),('avviso','stop','valvola','lucchetto','goccia9','zero','riavvio'),f0=5.,passo=11.5,dy=1.98,k=.86)
@ripresa
def n13_manichetta(): return lista9(74,'CONTROLLO DELLA MANICHETTA','idrante 4',(('Srotolo','tutta, fino in fondo'),('Guardo','pieghe e tagli'),('Provo','con l’acqua, piano'),('Asciugo','prima di riavvolgerla'),('Scrivo','la data e la firma')),('manichetta','lente','goccia9','secchiello','calendario'))
@ripresa
def n14_giro(): return lista9(74,'CONTROLLO LEGIONELLA','stabilimento, una volta l’anno',(('Schema','di tutti i tubi dell’acqua'),('Gradi','acqua calda e acqua fredda'),('Tubi morti','quelli che non servono: via'),('Torre','pulizia, a ventole ferme'),('Analisi','in laboratorio, e registro')),('documento','manometro','tubo','scopa','lente'))
@ripresa
def l04_ordine(): return lista9(82,'CASA ALLAGATA','in quest’ordine',(('Corrente','dal quadro, se ci arrivi all’asciutto'),('Valvola generale','chiusa'),('Foto di tutto','prima di asciugare'),('Vicini','e amministratore, avvisati'),('Via l’acqua','solo adesso')),('corrente','valvola','foto','vicino','pompa'),f0=5.,passo=15.)
# ---------- conti a mano ----------
@ripresa
def n14_dove():
    C,B=quad9('quaderno9'); [zona9(C,i,1.4,y,15.6,y+1.9) for i,y in (('doccia9',1.4),('torre',3.6),('idro',5.8))]
    return scrive(46,C,B,[W_(4,13,1.9,1.55,'docce degli spogliatoi',1.35),W_(16,25,1.9,3.75,'torre: 31 gradi',1.35,ROSSO,'manob'),W_(29,38,1.9,5.95,'lavaggio dei camion',1.35)],zona=(1.0,1.0,16.6,8.2))
@ripresa
def n15_foro():
    C,B=quad9('conti1'); return scrive(73,C,B,[W_(4,13,1.9,1.5,'un buco da 3 millimetri',1.25),W_(16,26,1.9,3.5,'a 7 bar, giorno e notte',1.25),L_(29,33,(1.7,5.6),(14.4,5.35),c=NERO),W_(37,51,1.9,5.9,'4.000 € all’anno',1.75,ROSSO,'manob'),W_(55,65,1.9,8.4,'solo di corrente',1.25)],zona=(1.0,1.0,16.4,10.2))
@ripresa
def n15_conto():
    C,_=quad9('minuto9',((2.6,33,23),(.4,0,-.8),50,9,(0,0,-1)),righe=False); W=C.ppc; B=C.vuoto(); d=ImageDraw.Draw(B); d.text((1.5*W,1.3*W),'Compressore, fabbrica ferma',font=car('stb',1.02*W),fill=NERO); x0,a,y0,y1=1.5,1.80,4.4,6.5; [d.text(((x0+(i+.5)*a)*W,3.35*W),str(i+1),font=car('st',.80*W),fill=(96,102,108),anchor='mt') for i in range(10)]; [d.rectangle(((x0+i*a)*W,y0*W,(x0+(i+1)*a)*W,y1*W),outline=(110,116,122),width=3) for i in range(10)]; d.text((x0*W,7.0*W),'minuti',font=car('st',.80*W),fill=(96,102,108)); G=[]
    for i in range(10): t=4+i*7; ok=i in(1,4,8); G.append(evid(t,t+4,x0+i*a+.14,y0+.14,x0+(i+1)*a-.14,y1-.14,(132,222,140)) if ok else L_(t+1,t+3,(x0+i*a+.5,5.5),(x0+(i+1)*a-.5,5.42),c=(120,124,130),g=.10))
    zona9(C,'spia9',x0,y0,x0+10*a,y1); return scrive(92,C,B,G+[W_(77,88,1.6,8.5,'acceso 3 minuti su 10',1.45,ROSSO,'manob')],zona=(.9,1.0,20.1,10.8))
@ripresa
def l04_conto():
    C,B=quad9('gradi5'); return scrive(78,C,B,[W_(4,12,1.9,1.4,'casa: 100 metri quadri',1.2),W_(14,22,1.9,3.2,'acqua: 1 centimetro',1.2),L_(24,27,(1.7,5.1),(14.6,4.9),c=NERO),W_(30,43,1.9,5.4,'1.000 litri',1.9,ROSSO,'manob'),W_(48,62,1.9,8.1,'come sette vasche da bagno',1.2)],zona=(1.0,1.0,17.4,10.0))
@ripresa
def l01_conti():
    C,B=quad9('conti1'); return scrive(74,C,B,[W_(4,8,1.9,1.4,'ore 9',1.2),W_(9,14,8.2,1.4,'1.204,350',1.3,NERO,'manob'),W_(17,21,1.9,3.2,'ore 10',1.2),W_(22,27,8.2,3.2,'1.204,370',1.3,NERO,'manob'),L_(29,32,(1.7,5.1),(16.4,4.9),c=NERO),W_(34,46,1.9,5.4,'20 litri in un’ora',1.6,ROSSO,'manob'),W_(50,69,1.9,7.8,'175 metri cubi all’anno',1.25)],zona=(1.0,1.0,17.4,9.8))
@ripresa
def i12_ustione():
    C,_=quad9('tempo12',((2.6,35,24),(.4,0,-1.0),50,9,(0,0,-1)),righe=False); W=C.ppc; B=C.vuoto(); d=ImageDraw.Draw(B); d.text((1.5*W,1.2*W),'Quanto ci vuole per ustionarsi?',font=car('stb',1.05*W),fill=NERO); Y=[3.3+i*2.35 for i in range(4)]; G=[]
    for i,(t,s_,l,c) in enumerate((('60°','5 secondi',.8,(236,104,84)),('55°','30 secondi',2.4,(244,150,92)),('50°','5 minuti',6.6,(250,206,100)),('40°','doccia sicura',9.6,(140,216,146)))): y=Y[i]; d.text((1.6*W,(y+.75)*W),t,font=car('stb',1.15*W),fill=(168,34,24) if i<3 else (22,110,58),anchor='lm'); q=4+i*14; G+=[evid(q,q+5,4.6,y,4.6+l,y+1.5,c),W_(q+6,q+12,4.6+l+.5 if i<3 else 5.0,y+.08,s_,1.15,NERO,'manob')]
    d.line((4.45*W,3.0*W,4.45*W,12.2*W),fill=(120,126,132),width=4); return scrive(62,C,B,G,zona=(1.0,.9,17.6,12.6))
@ripresa
def n12_gradini():
    C,B=quad9('asse9',((3.0,36,24),(.4,0,-1.0),50,9,(0,0,-1)),z=8.4,gradi=-1.2,tazza=False); W=C.ppc; d=ImageDraw.Draw(B); yb=lambda b: 13.0-b*.62; d.text((3.2*W,1.0*W),'Prova di pressione',font=car('stb',.95*W),fill=NERO); d.line((3.2*W,2.6*W,3.2*W,yb(0)*W),fill=NERO,width=5); d.line((3.2*W,yb(0)*W,19.3*W,yb(0)*W),fill=NERO,width=5); [(d.text((2.9*W,yb(b)*W),t,font=car('st',.78*W),fill=(70,76,82),anchor='rm'),d.line((3.2*W,yb(b)*W,19.2*W,yb(b)*W),fill=(168,174,180),width=2)) for b,t in ((4,'4'),(8,'8'),(14.3,'14,3'))]; d.text((3.2*W,(yb(0)+.3)*W),'bar, e tempo',font=car('st',.72*W),fill=(96,102,108)); P=[(3.2,yb(0)),(5.2,yb(4)),(8.2,yb(4)),(9.7,yb(8)),(12.7,yb(8)),(14.7,yb(14.3)),(19.0,yb(14.3))]
    zona9(C,'occhio9',5.0,yb(8)-1.9,12.9,yb(4)-.1); zona9(C,'curva9',14.0,1.7,19.4,yb(14.3)+.5); return scrive(92,C,B,[L_(4,15,*P[:3],c=BLU,g=.15),W_(17,22,4.6,yb(4)-1.75,'un giro',1.05,ROSSO,'manob'),L_(26,37,*P[2:5],c=BLU,g=.15),W_(39,45,8.0,yb(8)-1.75,'altro giro',1.05,ROSSO,'manob'),L_(50,63,*P[4:],c=BLU,g=.15),W_(67,78,14.1,yb(14.3)-1.85,'30 minuti',1.15,ROSSO,'manob')],zona=(1.1,.8,19.8,14.2),da=(.05,.84,.56),marg=(.045,.05))
@ripresa
def l01_bolletta():
    tavolo_vero(((2.6,38,24),(.3,0,-1.2),50,9,(0,0,-1)),tazza=True); C=Foglio(21,29.7,0,8.6,1.2,ppc=48,seme=4,nome='bolletta1',ruga=.6); I,Y=documento('Bolletta dell’acqua',(('Cliente','Casa Bianchi'),('Periodo','gennaio – giugno'),('Numero letto','1.204 m³'),('Consumo','210 m³'),('Da pagare','900,00 €')),testata='Acquedotto',colore=(24,104,146),ts=1.05,passo=1.75,y0=5.8); d=ImageDraw.Draw(I); W=48; y=Y[2]; p=I.crop((int(1.5*W),int((y-.22)*W),int(19.5*W),int((y+1.30)*W))); a=np.asarray(p,np.float32)*np.array((255,238,150),np.float32)/255.; I.paste(Image.fromarray(a.astype(np.uint8)),(int(1.5*W),int((y-.22)*W))); d=ImageDraw.Draw(I); d.rectangle((1.5*W,(Y[4]-.25)*W,19.5*W,(Y[4]+1.40)*W),fill=(196,52,34)); d.text((1.8*W,Y[4]*W),'Da pagare',font=car('stb',1.05*W),fill=(255,255,255)); d.text((19.2*W,Y[4]*W),'900,00 €',font=car('stb',1.05*W),fill=(255,255,255),anchor='ra'); C.mostra(I,'b'); zona9(C,'letto1',1.4,Y[2]-.3,19.6,Y[2]+1.35); zona9(C,'totale1',1.4,Y[4]-.3,19.6,Y[4]+1.45); inquadra(angoli(C,(.9,.6,20.1,Y[4]+2.4)),(.05,.84,.56),marg=(.045,.05)); return dict(n=1,anim=lambda f: None,camp=14,lastra=64)
