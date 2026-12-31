
from shapely.geometry import Polygon, Point
exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals())
C_TEL=((3.2,37,25.5),(.4,0,-.4),50,9,(0,.8,0))
def con_telefono(x=0.,z=0.,gradi=4.,cam=C_TEL,tazza=True,penna=True,**k):
    tavolo_vero(cam,tazza=tazza); T_=Telefono(x,z,gradi,**k)
    if penna: B_=Foglio(14.8,21.,-13.6,1.5,-7,ppc=20,seme=5,nome='blocco9'); B_.mostra(B_.vuoto()); Q=Penna(); Q.giu(-9.0,-3.6,66)
    if T_.H and cam is C_TEL: g=math.radians(gradi); inquadra([(x+a*math.cos(g)+b*math.sin(g),.9,z-a*math.sin(g)+b*math.cos(g)) for a in (-3.7,3.7) for b in (-7.6,3.6)],(.06,.80,.60),marg=(.05,.035))
    return T_
def chat(n,nome,M,scrive=(),sotto='in linea',**k):
    T_=con_telefono(**k)
    def anim(f): T_.mostra(schermo_chat(nome,M,f,scrive,sotto),round(f*2))
    return dict(n=n,anim=anim,camp=10,lastra=36,mobili=[T_.O[2]],mar=.01,schermo=dict(o=T_.O[2],f=T_.f,img=lambda f: schermo_chat(nome,M,f,scrive,sotto),modo='luce',cassa='telefono'))
@ripresa
def o01_telefono(): return chat(82,'Signora Carla',((-20,'sx','Vorrei rifare il bagno. Più o meno, quanto mi costa?'),(66,'dx','Vengo a vedere. Mi bastano venti minuti.')),((5,42,'Cinquemila euro',30),(44,66,'Vengo a vedere. Mi bastano venti minuti.',0)))
@ripresa
def o01_porta(): return chat(56,'Signora Carla',((-40,'sx','Grazie della visita.'),(-20,'sx','Allora, più o meno?'),(36,'dx','Le mando il preventivo scritto entro due giorni.')),((6,35,'Le mando il preventivo scritto entro due giorni.',0),))
def lista_spunte(n,titolo,sotto,righe,f0=8.,passo=11.,cam=((3,47,30),(.4,0,-5.6),50,9,(0,.4,-5)),nome='riga_p9'):
    tavolo_vero(cam,tazza=True); cartellina(0,1.2,1.5); C=Foglio(21,29.7,0,1.6,1.5,y=.42,ppc=48,seme=4,nome=nome,ruga=.5); P_=Penna(); B=C.vuoto(); d=ImageDraw.Draw(B); W=C.ppc
    d.text((1.9*W,3.0*W),titolo,font=car('stb',1.25*W),fill=(20,24,30)); d.text((1.9*W,4.45*W),sotto,font=car('mano',.92*W),fill=(18,40,120)); d.line((1.9*W,5.75*W,19.1*W,5.75*W),fill=(120,126,132),width=3); Y=[(6.35+i*2.55)*W for i in range(len(righe))]
    for i,((a,b),y) in enumerate(zip(righe,Y)): d.rounded_rectangle((16.9*W,y+.20*W,18.4*W,y+1.70*W),6,outline=(60,66,72),width=4); d.text((1.9*W,y-.06*W),f'{i+1}. {a}',font=car('stb',1.12*W),fill=(20,24,30)); d.text((2.75*W,y+1.10*W),b,font=car('st',.80*W),fill=(84,90,98))
    inquadra([C.dove(a*W,b*W) for a in (.6,20.4) for b in (1.9,6.35+2.55*len(righe)+.1)]+[C.dove(10.5*W,-1.2*W)],(.05,.84,.54),marg=(.05,.045))
    def anim(f):
        I=B.copy(); e=ImageDraw.Draw(I); k=(f-f0)/passo; i=int(max(0,min(len(righe)-1,math.floor(k)))); u=k-i
        for j,y in enumerate(Y):
            w=min(1.,max(0.,(f-f0-j*passo)/(passo*.42)))
            if w>0: spunta_mano(e,17.0*W,y+.30*W,1.18*W,w)
        C.mostra(I,round(f*2))
        def punta(j,w): q=spunta_mano(ImageDraw.Draw(Image.new('RGB',(8,8))),17.0*W,Y[j]+.30*W,1.18*W,max(1e-3,w)); return C.dove(q[0],q[1])
        if k<0: p=punta(0,0.)+Vector((3.4,0,2.6)); su=1.6
        else:
            w=min(1.,u/.42)
            if u<=.42: p=punta(i,w); su=0.
            else:
                a=punta(i,1.); b=punta(i+1,0.) if i+1<len(righe) else a+Vector((3.6,0,2.4)); t=sm(min(1.,(u-.42)/.58)); p=a+(b-a)*t; su=1.7*math.sin(math.pi*t) if i+1<len(righe) else 1.7*t
        P_.posa(p,40,-48,su)
    def img(f):
        I=B.copy(); e=ImageDraw.Draw(I)
        for j,y in enumerate(Y):
            w=min(1.,max(0.,(f-f0-j*passo)/(passo*.42)))
            if w>0: spunta_mano(e,17.0*W,y+.30*W,1.18*W,w)
        return I
    return dict(n=n,anim=anim,camp=10,lastra=30,mobili=[C.o]+P_.O,mar=.02,ombra=(.05,.03,.05,.02),schermo=dict(o=C.o,f=C.f,img=img,modo='carta',tinta='carta9'))
@ripresa
def o01_giro(): return lista_spunte(74,'SOPRALLUOGO','Bagno, signora Carla',(('Acqua','dove si chiude, e se la valvola tiene'),('Tubi','ferro, rame, plastica o piombo'),('Scarichi','dov’è la colonna'),('Pressione','sopra i 5 bar è troppa'),('Misure','e foto di tutto, con il metro')))
# ---------- O02: il preventivo ----------
C_QUA=((3.4,31,21.5),(.8,0,-.6),50,9,(0,0,-.5))
def quaderno(cam=C_QUA,x=0.,z=9.2,gradi=-1.5,tazza=True,ppc=48): tavolo_vero(cam,tazza=tazza); C=Foglio(21,29.7,x,z,gradi,ppc=ppc,seme=3,nome='quaderno9',ruga=.7); return C,quadretti(C.vuoto(),ppc)
@ripresa
def o02_quanto():
    C,B=quaderno(); return scrive(66,C,B,[W_(5,13,2,1.7,'20 € all’ora',1.45),W_(15,23,10.8,1.95,'chiudi in un anno',1.10,ROSSO),L_(24,27,(1.7,3.0),(9.3,2.55)),W_(29,36,2,4.6,'90 € all’ora',1.45),W_(38,45,10.8,4.85,'nessuno ti chiama',1.10,ROSSO),L_(46,49,(1.7,5.9),(9.3,5.45)),W_(51,62,2,7.7,'Facciamo i conti',1.55,BLU,'manob')])
@ripresa
def o02_ore():
    C,_=quaderno(((2.2,38,25),(.3,0,-1.2),50,9,(0,0,-1))); W=C.ppc; B=C.vuoto(); d=ImageDraw.Draw(B); x0,y0,a,b=2.6,3.3,3.30,1.30; [d.text(((x0+(i+.5)*a)*W,1.95*W),g,font=car('stb',.86*W),fill=NERO,anchor='mt') for i,g in enumerate(('LUN','MAR','MER','GIO','VEN'))]; [d.text(((x0-.25)*W,(y0+j*b+.28)*W),str(h),font=car('st',.66*W),fill=(110,116,122),anchor='rt') for j,h in enumerate((8,9,10,11,13,14,15,16))]
    for i in range(6): d.line(((x0+i*a)*W,(y0-.1)*W,(x0+i*a)*W,(y0+8*b)*W),fill=(120,128,136),width=2)
    for j in range(9): d.line((x0*W,(y0+j*b)*W,(x0+5*a)*W,(y0+j*b)*W),fill=(120,128,136),width=2)
    NO={**{(i,0):'viaggi' for i in range(5)},(0,7):'preventivi',(1,7):'preventivi',(2,7):'telefonate',(3,7):'telefonate',(4,5):'acquisti',(4,6):'acquisti',(4,7):'acquisti'}; SI=[(i,j) for i in range(5) for j in range(8) if (i,j) not in NO]; G=[evid(4+40*k/28,4+40*(k+.86)/28,x0+i*a+.12,y0+j*b+.14,x0+(i+1)*a-.12,y0+(j+1)*b-.14,(150,232,150)) for k,(i,j) in enumerate(SI)]+[W_(47+k*1.55,47+k*1.55+1.3,x0+i*a+.22,y0+j*b+.20,t,.66,ROSSO) for k,((i,j),t) in enumerate(NO.items())]+[W_(66,69,2.8,14.0,'28 pagate',1.15,VERDE,'manob'),W_(70,73,11.2,14.0,'12 no',1.15,ROSSO,'manob')]
    return scrive(74,C,B,G,zona=(1.4,1.6,19.4,15.4))
@ripresa
def o02_conto():
    C,B=quaderno(((5.2,33,23),(3.6,0,-.8),50,9,(2,0,-.6)),x=-1.5,tazza=False); Q=Calcolatrice(14.6,-1.2,-6); G=[W_(4,13,1.6,1.3,'furgone, attrezzi, assicurazione',.92),W_(15,24,1.6,2.7,'tasse, telefono, stipendio',.92),W_(27,36,1.6,4.35,'48.000 € in un anno',1.30,NERO,'manob'),W_(39,47,1.6,6.15,'1.200 ore vendute',1.30,NERO,'manob'),L_(49,52,(1.5,8.0),(13.4,7.9),c=NERO),W_(56,66,1.6,8.35,'40 € all’ora',1.75,ROSSO,'manob')]
    return scrive(73,C,B,G,altro=lambda f: Q.mostra('0' if f<30 else '48000' if f<43 else '1200' if f<54 else '40'),mobili=[Q.O[1]],anche=[(x_,1.8,z_) for x_ in (9.6,19.6) for z_ in (-8.4,5.8)])
def su_foglio(n,cam,titolo,righe,gesti=(),copri=0,f0=6.,passo_f=10.,nome='foglio9',x=0.,z=8.6,gradi=1.2,fine=None,penna=True,giu=0.,**k):
    tavolo_vero(cam,tazza=k.pop('tazza',True)); C=Foglio(21,29.7,x,z,gradi,ppc=48,seme=4,nome=nome,ruga=.6); B,Y=documento(titolo,righe,fine=fine,**k); C.mostra(B,'base'); D=None
    if copri: D=Foglio(23.5,29.7,x,z,gradi,y=.10,ppc=10,seme=6,nome='copre9',ruga=.8); D.mostra(D.vuoto((236,233,224)),'v')
    pa=k.get('passo',1.55); P_=Penna() if penna else None; zg=zona_gesti(gesti) if gesti else (1.8,1.2,19.2,6.); inquadra(angoli(C,(min(1.2,zg[0]-.4),.7,19.8,max(zg[3]+.9,(Y[-1]+pa+.2) if Y else 0,giu)))+[C.dove(0,-.9*48),C.dove(21*48,-.9*48)],(.05,.83,.56),marg=(.05,.05))
    def anim(f):
        if gesti: I=B.copy(); disegna_gesti(I,gesti,f,C.ppc); C.mostra(I,round(f*2))
        if D: u=(f-f0)/passo_f; i=max(0,min(len(Y),math.floor(u))); t=sm(min(1.,max(0.,(u-i)/.5))) if u>0 else 0.; yb=(Y[0]-.35)+pa*(i+t); yb=min(yb,Y[-1]+pa+.2) if i<len(Y) else Y[-1]+pa+12*sm(min(1.,max(0,(f-f0-passo_f*len(Y))/12.))); q=C.dove(10.5*48,yb*48); e=C.M; D.posa(q.x+math.sin(math.radians(gradi))*14.85,q.z+math.cos(math.radians(gradi))*14.85,gradi,.10)
        if P_:
            if gesti and f>min(g[1] for g in gesti)-14: (a,b),su=penna_su_gesti(gesti,f); P_.posa(C.dove(a*48,b*48),42,-46,su)
            else: P_.posa(C.dove(24.5*48,(gesti[0][4] if gesti and gesti[0][0]=='e' else 9)*48),42,-46,2.4)
    def img(f):
        I=B.copy(); gesti and disegna_gesti(I,gesti,f,C.ppc); return I
    r=dict(n=n,anim=anim,camp=10,lastra=30,mobili=[o for o in ([C.o] if gesti else [])+([D.o] if D else [])+(P_.O if P_ else [])],mar=.02,ombra=(.05,.03,.05,.02),**(dict(schermo=dict(o=C.o,f=C.f,img=img,modo='carta',tinta='carta9')) if gesti else {})); return r if r['mobili'] else {**r,'n':1}
C_DOC=((2.6,39,26),(.4,0,-.2),50,9,(0,0,0))
@ripresa
def o02_foglio():
    return su_foglio(84,C_DOC,'PREVENTIVO',('Cliente, indirizzo, data','Che cosa faccio, riga per riga','Materiali: marca e quantità',('NON è compreso: muratore, elettricista',True),'Prezzo, IVA, tempi','Come si paga','Firma mia, firma sua'),gesti=[evid(74,82,1.5,11.55,19.4,12.9)],copri=1,f0=6.,passo_f=9.,passo=1.85,ts=1.02,y0=6.0)
@ripresa
def o02_italia():
    def fine(d,W,y):
        X=lambda v: 6.6+(v-20)/60.*12.2
        for v in (20,40,60,80): d.line((X(v)*W,5.7*W,X(v)*W,13.4*W),fill=(205,209,213),width=2); d.text((X(v)*W,13.6*W),f'{v} €',font=car('st',.80*W),fill=(84,90,98),anchor='mt')
        for j,(t,a,b,c) in enumerate((('NORD',40,80,(62,140,84)),('CENTRO',35,60,(214,158,44)),('SUD E ISOLE',25,45,(54,112,166)))): yy=6.2+j*2.45; d.text((1.8*W,(yy+.35)*W),t,font=car('stb',.88*W),fill=NERO); d.rounded_rectangle((X(a)*W,yy*W,X(b)*W,(yy+1.6)*W),8,fill=c); d.text(((X(a)+X(b))/2*W,(yy+.8)*W),f'{a}–{b} €',font=car('stb',1.0*W),fill=(255,255,255),anchor='mm')
    return su_foglio(54,C_DOC,'Un’ora di idraulico, in Italia',(),gesti=[O_(6,14,2.0+2.0,7.0,2.6,1.1),O_(20,28,4.2,9.45,2.8,1.1),O_(34,42,5.0,11.9,3.6,1.1)],fine=fine)
@ripresa
def o02_collega(): return chat(76,'Signora Carla',((-20,'sx','Il suo collega fa metà prezzo.'),(62,'dx','Nel mio prezzo: pezzi di marca, garanzia scritta, prova finale.')),((5,34,'Lui lavora male',22),(37,61,'Nel mio prezzo: pezzi di marca, garanzia scritta, prova finale.',0)))
# ---------- O03: i documenti ----------
@ripresa
def o03_firme():
    def fine(d,W,y): [(d.line((x*W,11.2*W,(x+7.6)*W,11.2*W),fill=(90,96,102),width=3),d.text(((x+3.8)*W,11.45*W),t,font=car('st',.78*W),fill=(84,90,98),anchor='mt')) for x,t in ((1.8,'il titolare'),(11.2,'il responsabile tecnico'))]
    return su_foglio(72,C_DOC,'Dichiarazione di conformità',('Impianto idrico, bagno','Allegati: schema, materiali'),gesti=[W_(8,30,2.2,9.1,'Mario Rossi',1.75,BLU,'firma'),W_(38,60,11.3,9.1,'Luca Bianchi',1.75,BLU,'firma')],fine=fine,ts=1.0)
def due_fogli(n,A,B,cam=((1.5,46,30),(0,0,-1.2),50,9,(0,0,-1)),t=((4,18),(20,34)),extra=None):
    tavolo_vero(cam,tazza=False); L=[]
    for k,(ti,ri,kw) in enumerate((A,B)): F_=Foglio(21,29.7,0,0,0,ppc=40,seme=4+k,nome='foglio9',ruga=.6,y=.03+.02*k); I,_=documento(ti,ri,ppc=40,**kw); F_.mostra(I); L.append(F_)
    PO=[]
    for k,(F_,(ti,ri,kw)) in enumerate(zip(L,(A,B))): F_.posa((-1,1)[k]*11.3,7.2,(-1.6,1.4)[k],.03+.02*k); PO+=angoli(F_,(1.0,.5,20.0,kw.get('y0',6.2)+len(ri)*kw.get('passo',1.55)+.6))
    inquadra(PO,(.03,.84,.54),marg=(.035,.05)); ex=extra() if extra else None
    def anim(f):
        for k,F_ in enumerate(L): e=sm(fra(f,*t[k])); s=(-1,1)[k]; F_.posa(s*(11.3+30*(1-e)),7.2+3*(1-e),(-1.6,1.4)[k]+s*8*(1-e),.03+.02*k)
        ex and ex[1](f)
    return dict(n=n,anim=anim,camp=10,lastra=30,mobili=[F_.o for F_ in L]+(ex[0] if ex else []),mar=.02,ombra=(.04,.02,.04,.02))
@ripresa
def o03_due(): return due_fogli(44,('Fattura',('Che cosa ho fatto','Pezzi usati','Prezzo e IVA'),dict(ts=1.35,passo=2.2,y0=6.4)),('Conformità',('Impianto nuovo o cambiato','Schema dell’impianto','Elenco dei materiali','Due firme'),dict(ts=1.35,passo=2.2,y0=6.4,testata='Dichiarazione')))
@ripresa
def o02_meta():
    tavolo_vero(((1.5,46,30),(0,0,-1.2),50,9,(0,0,-1)),tazza=False); A=Foglio(21,29.7,-11.4,7.2,-1.6,ppc=40,seme=4,nome='foglio9',ruga=.6); I,_=documento('Il mio',('Pezzi di marca','Muratore: non compreso','Garanzia scritta','Prova finale'),ppc=40,ts=1.35,passo=2.2,y0=6.4); A.mostra(I); B=Foglio(14.8,21,12.2,1.6,4,ppc=48,seme=8,nome='foglio10',ruga=1.3); R=quadretti(B.vuoto(),48); return scrive(76,B,R,anche=angoli(A,(1.0,.5,20.0,15.6)),da=(.03,.84,.54),marg=(.035,.05),G=[W_(6,16,1.6,3.2,'Bagno',2.0,NERO,'manob'),W_(20,34,1.6,6.4,'metà prezzo',1.8,NERO,'manob'),W_(44,58,1.6,10.6,'e dentro?',1.8,ROSSO,'manob')])
@ripresa
def o03_anni():
    C,B=quaderno(); return scrive(44,C,B,[W_(3,10,1.8,1.5,'1 anno',1.7,ROSSO,'manob'),W_(11,18,8.6,1.85,'solo la tua opera',1.15),W_(20,27,1.8,4.8,'2 anni',1.7,ROSSO,'manob'),W_(28,41,8.6,5.15,'appalti, e pezzi venduti',1.15)])
@ripresa
def o03_polizza(): return due_fogli(42,('Danni da acqua',(('Soffitto sotto','4.000 €'),('Parquet','3.500 €'),('Mobili','2.500 €'),('In tutto','10.000 €')),dict(ts=1.35,passo=2.2,y0=6.4,testata='Perizia',colore=(150,40,30))),('Polizza',(('Per un anno','300 €'),('Danni al cliente','sì'),('Danni di chi lavora con te','sì')),dict(ts=1.35,passo=2.2,y0=6.4,testata='Assicurazione',colore=(30,110,60))))
# ---------- O04: il cliente ----------
@ripresa
def o04_parla(): return chat(80,'Signor Bruno',((-20,'sx','È già venuto un altro, e non ha risolto niente!'),(64,'dx','Capisco. Mi faccia vedere, partiamo da capo insieme.')),((5,28,'Si calmi',17),(32,63,'Capisco. Mi faccia vedere, partiamo da capo insieme.',0)))
@ripresa
def o04_spiega(): return chat(76,'Signor Bruno',((-20,'sx','Che cosa aveva il rubinetto?'),(22,'dx','Si era consumata una gomma. L’ho cambiata.'),(42,'sx','Ah, la gomma! Ho capito.')),((4,21,'Si era consumata una gomma. L’ho cambiata.',0),(50,74,'Trafilava il premistoppa',62)))
@ripresa
def o04_messaggio(): return chat(44,'Signora Carla',((22,'dx','Buongiorno! Tutto a posto con il rubinetto? Nessuna goccia?'),(36,'sx','Tutto perfetto, grazie!')),((3,21,'Buongiorno! Tutto a posto con il rubinetto? Nessuna goccia?',0),),sotto='tre giorni dopo')
@ripresa
def o04_fine(): return lista_spunte(74,'PRIMA DI ANDARE VIA','Signora Carla',(('Pulisco','meglio di come ho trovato'),('Prova lui','apre e chiude il rubinetto'),('Spiego','che cosa si era rotto'),('Tra 7 giorni','che cosa deve guardare'),('La valvola','dove si chiude l’acqua')))

# ---------- le scene che erano ancora disegnini ----------
@ripresa
def o02_imprevisto(): return chat(68,'Signora Carla',((4,'dx','img:'+foto_di('c04_perde',30)+'|.22,.0,.86,.84'),(22,'dx','Il tubo nel muro è marcio. In più sono 180 €. Va bene?'),(50,'sx','Sì, va bene. Grazie!')),((8,21,'Il tubo nel muro è marcio. In più sono 180 €. Va bene?',0),))
@ripresa
def o04_danno(): return chat(68,'Signora Carla',((4,'dx','img:'+foto_di('o04_piastrella',44)+'|.30,.28,.86,.94'),(22,'dx','Ho rotto una piastrella. Mi scusi. La cambio io.'),(50,'sx','Grazie per avermelo detto.')),((8,21,'Ho rotto una piastrella. Mi scusi. La cambio io.',0),))
@ripresa
def o03_manca():
    def fine(d,W,y): [(d.text((1.8*W,yy*W),t,font=car('st',.95*W),fill=(84,90,98)),d.line((6.6*W,(yy+1.25)*W,19.2*W,(yy+1.25)*W),fill=(170,176,182),width=2)) for t,yy in (('Lavoro',5.9),('Pezzi',7.9),('Prezzo',9.9))]
    return su_foglio(66,C_DOC,'Fattura',(),gesti=[W_(6,24,6.9,5.75,'Rubinetto: cambiata la gomma',1.0),W_(28,42,6.9,7.75,'1 guarnizione',1.0),W_(46,58,6.9,9.75,'60 € più IVA',1.0)],fine=fine,giu=12.)
@ripresa
def o03_busta():
    tavolo_vero(C_DOC,tazza=False); m,_=mat('busta9',c=(.030,.085,.17),r=.42,coat=.1); b=lastra_tonda('busta',47.,33.,.10,1.2,m,.03,0.,'busta9'); b.location=v3(0,0,1.0)
    A,_=documento('Conformità',('Impianto idrico','Schema e materiali','Due firme'),ts=1.5,passo=2.5,y0=6.4,testata='Dichiarazione'); D1=Foglio(21,29.7,0,0,0,seme=4,nome='conformita9',ruga=.5,ppc=48); D1.mostra(A)
    F1=foto_su_carta(foto_di('e01_muro',0),0,0,0,15.,10.,nome='foto9'); F2=foto_su_carta(foto_di('c04_perde',0),0,0,0,15.,10.,nome='foto9',seme=8)
    P_,_=documento('Prova di pressione',(('Ore 9:00','6 bar'),('Ore 9:30','6 bar'),('Perdite','nessuna')),w=14.8,h=21.,ts=1.25,passo=2.1,y0=6.2,testata='Collaudo',colore=(30,110,60)); D2=Foglio(14.8,21.,0,0,0,seme=6,nome='prova9',ruga=.5,ppc=48); D2.mostra(P_)
    G_,_=documento('Garanzia',('Miscelatore','5 anni','Scontrino'),w=14.8,h=21.,ts=1.25,passo=2.1,y0=6.2,testata='Istruzioni',colore=(150,90,24)); D3=Foglio(14.8,21.,0,0,0,seme=7,nome='garanzia9',ruga=.5,ppc=48); D3.mostra(G_); B1=biglietto(0,0)
    L=[(D1,-11.4,1.4,1.5,4,-30,4),(F1,-9.6,9.6,-5.,16,-26,26),(F2,3.0,11.4,3.,21,6,30),(D2,6.0,-3.4,-1.5,30,8,-34),(D3,16.2,-2.6,2.5,41,40,-6),(B1,16.6,11.6,-4.,54,36,16)]
    inquadra([(x,.1,z) for x in (-23.6,23.8) for z in (-15.8,17.6)],(.03,.86,.50),marg=(.03,.035))
    def anim(f):
        for i,(F_,x,z,g,t0,dx,dz) in enumerate(L): e=sm(min(1,max(0,fra(f,t0,t0+13)))); F_.posa(x+dx*(1-e)*1.5,z+dz*(1-e)*1.5,g+14*(1-e),.12+.035*i+2.2*math.sin(math.pi*e)*(1 if 0<e<1 else 0)); F_.o.hide_render=bool(f<t0)
    return dict(n=74,anim=anim,camp=10,lastra=30,mobili=[q[0].o for q in L],mar=.02,ombra=(.04,.03,.04,.02))
def copriscarpa(x,z,gradi,seme=1,nome='copriscarpe9'):
    m,n=mat('pe_azz',c=(.045,.22,.56),r=.30,coat=.35,sss=.15); nu,nv=180,46; V=[]; T=lambda a,s: s+rum(math.cos(a)*2.1+seme*5,math.sin(a)*2.1,s*2.3+seme,3)
    for j in range(nv):
        v=j/(nv-1)
        for i in range(nu):
            a=2*math.pi*i/nu; ca,sa=math.cos(a),math.sin(a); L_,B_=15.2-3.6*v**1.6,5.7+.5*math.sin(v*3.1)-2.0*v**2; ex=.72; X_=L_*abs(ca)**ex*(1 if ca>0 else -1)-1.8*v**1.4; Z_=B_*abs(sa)**ex*(1 if sa>0 else -1); w=v**1.3; pi_=.30*w*math.sin(a*34+3*math.sin(a*5+seme))+.16*w*math.sin(a*57+seme); r_=1+.050*rum(ca*2.4+seme*3,sa*2.4,v*3.4,4)*(.4+w); y=11.2*(1-(1-v)**1.5)*(.80-.24*ca)+.35*rum(ca*3+seme,sa*3,v*4,3)*w; d=math.hypot(X_,Z_)+1e-6; V.append(tuple(v3(X_*r_-X_/d*pi_,max(.05,y),Z_*r_-Z_/d*pi_)))
    k=len(V); F=[(j*nu+i,(j+1)*nu+i,(j+1)*nu+(i+1)%nu,j*nu+(i+1)%nu) for j in range(nv-1) for i in range(nu)]; V.append(tuple(v3(0,.05,0))); F+=[(i,(i+1)%nu,k) for i in range(nu)]; o=oggetto('copriscarpe',V,F,m); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.006; o['nome']=nome; o.matrix_world=Matrix.Translation(v3(x,0,z))@Matrix.Rotation(math.radians(gradi),4,'Z'); return o
@ripresa
def o04_entra():
    exec(compile(open('/home/claude/corso/lezioni/comuni/borsa.py').read(),'borsa.py','exec'),globals()); luce_stanza('apartment',325,.8,[('finestra',(-22,-8,20),(0,0,0),(12,12),6200,(1,.985,.95)),('riempi',(20,-20,16),(0,0,0),(14,14),1700,(.95,.97,1)),('dietro',(4,22,14),(0,0,0),(16,6),1500,(1,.96,.90))])
    pq=scatola('pavimento',v3(0,-1.0,0),(60.,60.,.2),rovere_doghe('rovere_p',17.),.0); pq['nome']='pavimento'; cam_cm((26,150,190),(4,4,2),50,9,(4,2,10))
    te,n=mat('telo_t',c=(.60,.585,.54),r=.92,sss=.05); tc=n('ShaderNodeTexCoord').outputs['Object']; w1=n('ShaderNodeTexWave',{'Vector':tc,'Scale':34.,'Distortion':.6},bands_direction='X'); w2=n('ShaderNodeTexWave',{'Vector':tc,'Scale':34.,'Distortion':.6},bands_direction='Y'); mx=n('ShaderNodeMath',{0:w1.outputs[1],1:w2.outputs[1]},operation='ADD'); bu=n('ShaderNodeBump',{'Height':mx.outputs[0],'Strength':.18,'Distance':.02}); n.su('Normal',bu.outputs[0]); nx,nz=150,104; LX,LZ=150.,104.
    XX,ZZ=np.meshgrid(np.linspace(-LX/2,LX/2,nx),np.linspace(-LZ/2,LZ/2,nz)); H=np.array([[max(0.,1.15*abs(rum(x*.030+3,z*.030,1.7,4))**.8+1.8*max(0,rum(x*.016+9,z*.045,4.2,3)-.18)) for x in XX[0]] for z in ZZ[:,0]]); BX=np.array([[1.6*rum(x*.03,z*.03+5,2,3) for x in XX[0]] for z in ZZ[:,0]]); V=[tuple(v3(x+b,.05+h,z+b*.7)) for x,z,h,b in zip(XX.ravel(),ZZ.ravel(),H.ravel(),BX.ravel())]; F=[(j*nx+i,(j+1)*nx+i,(j+1)*nx+i+1,j*nx+i+1) for j in range(nz-1) for i in range(nx-1)]; T_=oggetto('telo',V,F,te); T_['nome']='telo9'; so=T_.modifiers.new('s','SOLIDIFY'); so.thickness=.010
    C=[copriscarpa(-44,24,14,1),copriscarpa(-30,33,9,4)]; O,g=borsa(0,0,0); T9=ordinata(1.2); bpy.context.view_layer.update(); G0=g.matrix_world.copy(); RD=[]
    for o in T9:
        q=o
        while q.parent is not None: q=q.parent
        q not in RD and q is not g and RD.append(q)
    for q in RD: q.parent=g; q.matrix_parent_inverse=Matrix.Translation(v3(22,0,-8)).inverted()@Matrix.Translation(v3(22,0,-8)); q.matrix_parent_inverse=Matrix.Identity(4)
    BS=[o for o in O+T9 if o.type in('MESH','CURVE')]; [o.__setitem__('nome','borsa') for o in BS]
    def anim(f):
        a=sm(min(1,max(0,fra(f,3,15)))); T_.matrix_world=Matrix.Translation(v3(-150*(1-a),.0+5*math.sin(math.pi*a),30*(1-a))); b=sm(min(1,max(0,fra(f,17,29)))); [setattr(o,'location',v3(x-70*(1-b),1.5+12*(1-b),z+40*(1-b))) for o,(x,z) in zip(C,((-44,24),(-30,33)))]; c_=sm(min(1,max(0,fra(f,31,44)))); g.matrix_world=Matrix.Translation(v3(20,1.4+70*(1-c_)**1.4,-10-20*(1-c_)))@Matrix.Rotation(math.radians(-16),4,'Z')
    return dict(n=50,anim=anim,camp=10,lastra=30,mobili=[T_]+C+BS,mar=.02,ombra=(.03,.04,.05,.02))
# ---------- il bagno vero: la misura dello scarico, e la colonna lontana ----------
def piastrelle_t(nome,c,fuga,lato=20.,r=.16,rel=.5,sfasa=0.,asse='XZ'):
    m=bpy.data.materials.get(nome)
    if m: return m
    m,n=mat(nome,r=r,coat=.35); g=n('ShaderNodeNewGeometry'); s=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); v=n('ShaderNodeCombineXYZ',{0:s.outputs[0],1:s.outputs[2 if asse=='XZ' else 1]}); b=n('ShaderNodeTexBrick',{'Vector':v.outputs[0],'Color1':(*c,1),'Color2':tuple(.86*x for x in c)+(1,),'Mortar':(*fuga,1),'Scale':1.,'Mortar Size':.014,'Mortar Smooth':.2,'Brick Width':lato*K,'Row Height':lato*K}); b.offset=sfasa; n.su('Base Color',b.outputs[0]); bu=n('ShaderNodeBump',{'Height':b.outputs[1],'Strength':.35,'Distance':-.01}); n.su('Normal',bu.outputs[0]); return m
def solo_vaso():
    exec(compile(open('/home/claude/corso/lezioni/F04/riprese.py').read(),'F04','exec'),globals()); Z=importa('F04',togli=('cas','telo'),nomi=NF); [o.__setattr__('hide_render',True) for i,L_ in Z.P.items() for o in Z.oggetti(i) if i not in('t.vaso','t.sedile')]; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.type=='MESH' and o.get('nome') not in('t.vaso','t.sedile')]; return Z
@ripresa
def o01_misura():
    Z=solo_vaso(); luce_bagno(amb=.85); D=22.; w=scatola('muro_t2',v3(0,120,-1.),(40.,.2,26.),piastrelle_t('pia_mu',(.56,.66,.66),(.62,.60,.56))); w['nome']='muro_t2'; R1,R2=5.5,5.0
    p=Polygon([(-150,0),(150,0),(150,220),(-150,220)]).difference(Point(0,D).buffer(R1+.7,48)); c=bpy.data.curves.new('pav','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=.004
    for r in [p.exterior]+list(p.interiors):
        q=list(r.coords)[:-1]; z=c.splines.new('POLY'); z.points.add(len(q)-1); z.use_cyclic_u=True; [setattr(t,'co',(x*K,-y*K,0,1)) for t,(x,y) in zip(z.points,q)]
    pa=bpy.data.objects.new('pavimento',c); bpy.context.scene.collection.objects.link(pa); c.materials.append(piastrelle_t('pia_pa',(.42,.41,.39),(.30,.29,.27),30.,.24,asse='XY')); pa['nome']='pavimento_t'; pa.location=v3(0,-.04,0)
    ce,_=mat('cem_t',c=(.36,.35,.33),r=.95); q=cil('bordo_t',[(R1+.75,.0),(R1+.75,-1.4),(R1,-1.4)],ce,64,False); q['nome']='pavimento_t'; q.location=v3(0,0,D); ar,_=mat('pvc_ar',c=(.52,.17,.035),r=.40,coat=.15); bu,_=mat('buio_s',c=(.012,.011,.010),r=1.); t_=cil('scarico9',[(R1,-12),(R1,.12),(R1-.12,.20),(R2+.1,.20),(R2,.12),(R2,-26)],ar,80,False); t_.location=v3(0,0,D); b_=cil('scarico9b',[(R2,-25),(.001,-25)],bu,40,False); b_.location=v3(0,0,D); cam_cm((47,82,104),(1,6,20),50,11,(0,1,18))
    M=metro_v(D+7.,cassa=True,nome='misura6',al=2.2) if 'metro_v' in globals() else None
    if M is None: exec(compile(open('/home/claude/corso/lezioni/B04/riprese.py').read(),'B04','exec'),globals()); M=metro_v(D+7.,cassa=True,nome='misura6',al=2.2)
    E=M[0] if isinstance(M,tuple) else M; E=E if hasattr(E,'matrix_world') else (M[1] if isinstance(M,tuple) else M); OM=[o for o in bpy.data.objects if o.get('nome')=='misura6' and o.type=='MESH']; RO=Matrix(((0,1,0,0),(0,0,1,0),(1,0,0,0),(0,0,0,1)))
    cx=Croce_c(0,.42,D,2.2,'centro9')
    vs=[o for o in Z.oggetti('t.vaso')+Z.oggetti('t.sedile') if o.type=='MESH']; [o.__setitem__('nome','wc') for o in vs]; dz=D-9.
    def anim(f):
        u=sm(min(1,max(0,fra(f,3,29)))); [Z.muovi(i,su=(0,95*u,dz+60*u*u)) for i in ('t.vaso','t.sedile')]; [setattr(o,'hide_render',f>30) for o in vs]; e=sm(min(1,max(0,fra(f,31,44)))); E.matrix_world=W0@Matrix.Translation((2.2+30*(1-e),.30+14*(1-e),.0))@RO@W0.inverted(); [setattr(o,'hide_render',f<31) for o in OM]; cx.hide_render=f<44
    return dict(n=50,anim=anim,camp=10,lastra=30,mobili=vs+OM+[cx],mar=.02,ombra=(.04,.04,.05,.02))
def freccia_st(x0,x1,y,z,w,m):
    P=[(x0,z-w/2),(x1-1.0,z-w/2),(x1,z),(x1-1.0,z+w/2),(x0,z+w/2)]; V=[tuple(v3(a,y+h,b)) for h in (-.08,.08) for a,b in P]; F=[(0,1,2,3,4),(9,8,7,6,5)]+[(i,(i+1)%5,(i+1)%5+5,i+5) for i in range(5)]; o=oggetto('stecca',V,F,m,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def Croce_c(x,y,z,r,nome):
    pv,_=mat('stecca9',c=(.80,.79,.74),r=.5); ne,_=mat('segno9',c=(.65,.05,.03),r=.6); a=freccia_st(x-7.2,x+1.05,y-.10,z,1.7,pv); b=scatola('croce1',v3(x,y,z),(r*K,.14*K,.03*K),ne); c=scatola('croce2',v3(x,y,z),(.14*K,1.9*K,.03*K),ne); bpy.context.view_layer.update()
    for o in (b,c): o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4)
    a.data.transform(a.matrix_world); a.matrix_world=Matrix.Identity(4); bm=bmesh.new(); [bm.from_mesh(o.data) for o in (a,)]; k=len(bm.faces); [bm.from_mesh(o.data) for o in (b,c)]; bm.faces.ensure_lookup_table(); [setattr(f,'material_index',1) for f in bm.faces[k:]]; me=bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free(); me.materials.append(pv); me.materials.append(ne); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; [bpy.data.objects.remove(q) for q in (a,b,c)]; return o
class MezzoTubo:
    def __init__(s,R,r,Z0,ma,mt,nome,acqua=None,n=20):
        s.R,s.r,s.Z,s.n=R,r,Z0,n; F=[]; N=n+1; s.me=bpy.data.meshes.new(nome)
        for i in range(n): F+=[(i,i+1,N+i+1,N+i),(2*N+i+1,2*N+i,3*N+i,3*N+i+1)]
        F+=[(0,N,3*N,2*N),(n,2*N+n,3*N+n,N+n)]; s.me.from_pydata([(0,0,0)]*(4*N),[],F); s.me.materials.append(ma); s.me.materials.append(mt); [setattr(f,'use_smooth',k<2*n) for k,f in enumerate(s.me.polygons)]; [setattr(s.me.polygons[k],'material_index',1) for k in (2*n,2*n+1)]; s.o=bpy.data.objects.new(nome,s.me); bpy.context.scene.collection.objects.link(s.o); s.o['nome']=nome; s.w=None
        if acqua: s.w=oggetto('acqua_s',[(0,0,0)]*6,[(0,1,2,3),(3,2,5,4)],acqua,False); s.w['nome']=nome
    def posa(s,p,q,liv=.42):
        p,q=np.array(p,float),np.array(q,float); d=q-p; L=np.linalg.norm(d)+1e-6; d/=L; no=np.array((-d[1],d[0])); no=no if no[1]>=0 and abs(d[0])>.3 or no[0]>0 else -no; C=[]
        for rr in (s.R,s.r):
            for c in (p,q):
                for i in range(s.n+1): a=math.pi*i/s.n; e=c+no*rr*math.cos(a); C.append(tuple(v3(e[0],e[1],s.Z-rr*math.sin(a))))
        s.me.vertices.foreach_set('co',np.array(C,np.float32).ravel()); s.me.update()
        if s.w: h=-s.r+liv*s.r; la=math.sqrt(max(0,s.r**2-h*h)); a,b=p-no*s.r,q-no*s.r; c,e=q+no*h,p+no*h; P_=[(*a,s.Z-.05),(*b,s.Z-.05),(*c,s.Z-.05),(*e,s.Z-.05),(*e,s.Z-la),(*c,s.Z-la)]; s.w.data.vertices.foreach_set('co',np.array([tuple(v3(*t)) for t in P_],np.float32).ravel()); s.w.data.update()
@ripresa
def o01_colonna():
    Z=solo_vaso(); luce_stanza('apartment',330,.8,[('grande',(-14,-52,34),(0,-4,3),(26,26),21000,(1,.985,.96)),('riempi',(26,-46,12),(0,-4,2),(20,20),6000,(.95,.97,1)),('alto',(0,-6,40),(0,-3,0),(40,12),7000,(1,.98,.95))]); ZT=70.; XC,XA,XB=-236.,-186.,176.; mu=scatola('muro_c',v3(0,130,-2),(60.,.4,26.),piastrelle_t('pia_cm',(.60,.68,.68),(.66,.64,.60),20.)); mu['nome']='muro'; cam_cm((24,84,880),(-4,26,40),62,14,(0,20,50))
    ms,n=mat('massetto_c',r=.95); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':3.2,'Detail':9.,'Roughness':.7}); r_=n('ShaderNodeValToRGB',{0:g.outputs[0]}); e=r_.color_ramp.elements; e[0].position=.36; e[0].color=(.25,.24,.22,1); e[1].position=.66; e[1].color=(.42,.405,.375,1); n.su('Base Color',r_.outputs[0]); rz,_=mat('rialzo_c',c=(.52,.47,.38),r=.92); pv=piastrelle_t('pia_cp',(.44,.43,.41),(.32,.31,.29),30.,.22,asse='XY'); gr,_=mat('pvc_gc',c=(.46,.135,.022),r=.42,coat=.15); gt,_=mat('pvc_gt',c=(.72,.27,.06),r=.55); aq=acqua_tagliata_l('acqua_sc',1.6,(.16,.10,.045),(.42,.30,.17)); mt_,_=mat('matt_c',c=(.50,.19,.085),r=.9)
    y0,y1=-14.,-34.
    for i in range(11):
        x=-262+i*52.; [scatola('solaio',v3(x+20+a*18,(y0+y1)/2,ZT-1.2),(17*K,.24,18*K),mt_,.02) for a in (0,1)]
        for a in (0,1): [scatola('buco_s',v3(x+20+a*18+b*4.6,(y0+y1)/2+c*5,ZT+.02),(6.6*K*.9,.02,7.6*K*.9),mat('buio_c',c=(.015,.012,.010),r=1.)[0],.01) for b in (-.8,.8) for c in (-.85,.85)]
    s_=scatola('solaio',v3(0,(y0+y1)/2,ZT/2-3),(58.,(ZT-4)*K,2.0),ms); so=scatola('solaio',v3(0,y1-.8,ZT/2),(58.,ZT*K,.16),mat('int_c',c=(.74,.73,.69),r=.9)[0])
    class Fetta:
        def __init__(s,m,nome,top=None): s.me=bpy.data.meshes.new(nome); s.me.from_pydata([(0,0,0)]*8,[],[(0,1,2,3),(3,2,6,7),(1,5,6,2),(4,0,3,7),(0,4,5,1)]); s.me.materials.append(m); s.me.materials.append(top or m); s.me.polygons[1].material_index=1; s.o=bpy.data.objects.new(nome,s.me); bpy.context.scene.collection.objects.link(s.o); s.o['nome']=nome
        def posa(s,x0,x1,a0,a1,b1,b0): V=[v3(x0,a0,ZT),v3(x1,a1,ZT),v3(x1,b1,ZT),v3(x0,b0,ZT),v3(x0,a0,0),v3(x1,a1,0),v3(x1,b1,0),v3(x0,b0,0)]; s.me.vertices.foreach_set('co',np.array([tuple(v) for v in V],np.float32).ravel()); s.me.update(); s.me.calc_loop_triangles()
    R_=5.5; TB=MezzoTubo(R_,5.0,ZT,gr,gt,'scarico9',aq); TV_=MezzoTubo(R_,5.0,ZT,gr,gt,'scarico9'); CO=MezzoTubo(6.3,5.7,ZT,gr,gt,'colonna9'); CO.posa((XC,-90),(XC,250)); SO=Fetta(ms,'pavimento_t'); GI=Fetta(ms,'pavimento_t'); DE=Fetta(ms,'pavimento_t',pv); SX=Fetta(ms,'pavimento_t',pv); RI=Fetta(rz,'rialzo9',pv); RS=Fetta(rz,'rialzo9',pv); R2_=Fetta(rz,'rialzo9',pv); vs=[o for o in Z.oggetti('t.vaso')+Z.oggetti('t.sedile') if o.type=='MESH']; [o.__setitem__('nome','wc') for o in vs]; [setattr(o,'hide_render',False) for o in vs]; ss=scatola('stanza_sotto',v3(0,-150,0),(60.,.4,23.),mat('int_s',c=(.70,.66,.56),r=.9)[0]); ss['nome']='muro'
    def anim(f):
        u=sm(min(1,max(0,fra(f,8,34)))); h=13.*sm(min(1,max(0,fra(f,22,44)))); xw=mix(XA,XB,u); yc=-7.4; pe=.018 if u<.02 else .026; yw=yc+(xw-XC)*mix(.022,.026,u) if h>0 or u<.5 else yc+(xw-XC)*mix(.022,.004,u); yw=min(yw,h-R_-1.2) if h>.5 or u<.02 else min(yw,-6.6); L=lambda x: yc+(yw-yc)*(x-XC)/(xw-XC); x0=XC+6.4
        TB.posa((XC+4.5,L(XC+4.5)),(xw+R_,L(xw)+.0)); TV_.posa((xw,L(xw)+2.),(xw,h+.5)); k=.06
        sl=(yw-yc)/(xw-XC); xc=XC+(-R_-k-yc)/sl if L(xw-R_)+R_+k>0 else xw-R_; SO.posa(x0,xc,L(x0)+R_+k,min(-.02,L(xc)+R_+k),-.02,-.02); GI.posa(x0,262,y0,y0,L(262)-R_-k,L(x0)-R_-k); DE.posa(xw+R_+k,262,L(xw+R_+k)-R_-k,min(-.05,L(262)-R_-k),0.,0.); SX.posa(-300,XC-6.6,y0,y0,0,0)
        RI.o.hide_render=RS.o.hide_render=R2_.o.hide_render=h<.1
        if h>=.1: b=max(0.,L(xw-R_)+R_+k); RS.posa(x0+4,xc,0.,0.,h,h); R2_.o.hide_render=xc>xw-R_-1; R2_.posa(xc,max(xc+.1,xw-R_-k),0.,min(b,h-.01),h,h); RI.posa(xw+R_+k,262,0.,0.,h,h)
        [Z.muovi(i,su=(xw,h,4.)) for i in ('t.vaso','t.sedile')]
    return dict(n=52,anim=anim,camp=10,lastra=30,mobili=vs+[TB.o,TB.w,TV_.o,SO.o,GI.o,DE.o,RI.o,RS.o,R2_.o],mar=.02,ombra=(.03,.04,.04,.02))
