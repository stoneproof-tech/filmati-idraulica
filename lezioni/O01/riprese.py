
for _p in ('/home/claude/corso/lezioni/N16/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
@ripresa
def o01_giro(): return dict(n=74,**senza_n(ordine_o((('valvola','ACQUA|dove si chiude'),('tubo','TUBI|di che cosa'),('scarico','SCARICHI|e colonna'),('manometro','PRESSIONE'),('foto','FOTO|e misure')),passo=5.0,h=.66)))
@ripresa
def o01_telefono(): return fumetti([(4,None,'sx',3.7,('Vorrei rifare il bagno.','Più o meno, quanto costa?'),'b',None),(32,52,'dx',-.6,('Cinquemila euro!',),'r',40),(56,None,'dx',-.6,('Vengo a vedere.','Mi bastano venti minuti.'),'v',None)],82)
@ripresa
def o01_porta(): return fumetti([(4,None,'sx',4.2,('Allora, più o meno?',),'b',None),(28,None,'dx',.9,('Le mando il preventivo','scritto entro due giorni.'),'v',None)],56)
@ripresa
def o01_tubi():
    exec(compile(open('/home/claude/corso/lezioni/B04/riprese.py').read(),'B04','exec'),globals()); banco_b(((13.5,17,27),(-2.2,Y_BANCO+.6,.4),44,9,(1,Y_BANCO,2)),morsa=False); Y=Y_BANCO
    def giu(O,nome,y,z,gradi=0.):
        for o in (O if isinstance(O,(list,tuple)) else [O]): o['nome']=nome; o.matrix_world=Matrix.Translation(v3(0,y,z)-v3(0,0,0))@Matrix.Rotation(math.radians(gradi),4,'Z')@o.matrix_world
    prima=set(bpy.data.objects); tubo_ferro_b(-34.,1.2); giu([o for o in bpy.data.objects if o not in prima and o.type=='MESH'],'ferro9',Y+1.08,-7.2,2)
    prima=set(bpy.data.objects); rame_x(-34.,3.6,vecchio=False); giu([o for o in bpy.data.objects if o not in prima and o.type=='MESH'],'rame9',Y+.92,-2.6,-1.5)
    prima=set(bpy.data.objects); lungo_x(multistrato(-34.,3.0),0.); giu([o for o in bpy.data.objects if o not in prima and o.type=='MESH'],'multi9',Y+1.02,2.2,1.)
    pb,n=mat('piombo9',c=(.115,.120,.130),m=.55,r=.62); g=np.random.default_rng(6); X=np.linspace(-34,2.4,150); R_=1.25+.035*np.interp(X,np.linspace(-34,2.4,24),g.normal(size=24)); P=[(.72,-34.)]+[(float(r),float(x)) for x,r in zip(X,R_)]+[(1.12,2.62),(.80,2.66),(.72,2.5)]; prima=set(bpy.data.objects); o=cil('piombo9',P,pb,56,True); lungo_x(o); bu=cil('piombo9',[(.72,1.6),(.001,1.6)],mat('buio_t9',c=(.01,.01,.01),r=1.)[0],40); lungo_x(bu)
    for q in (o,bu): M=q.matrix_world.copy(); q.data.transform(M); q.matrix_world=Matrix.Identity(4); c=np.empty(len(q.data.vertices)*3,np.float32); q.data.vertices.foreach_get('co',c); c=c.reshape(-1,3); x=c[:,0]/K; c[:,1]+=K*(.75*np.sin(x/5.2+.6)+.35*np.sin(x/2.3)); q.data.vertices.foreach_set('co',c.ravel()); q.data.update()
    giu([o,bu],'piombo9',Y+1.22,7.2,-1.)
    return dict(n=1,anim=lambda f:None,camp=20,lastra=96)
@ripresa
def o01_colonna():
    P=foglio_s(((0,0,44),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ce,pv,pi,bi=T('cem9',(.50,.49,.46)),T('pvc9',(.44,.45,.47)),T('piat1',(.62,.60,.55)),T('sc3',(.97,.97,.95)); D=[]
    for y0,x,al in ((1.7,-8.2,0.),(-6.1,5.6,1.05)):
        prima=set(bpy.data.objects); polig(P,[(-12.8,y0-1.6),(12.8,y0-1.6),(12.8,y0),(-12.8,y0)],ce,.012,'pavimento_t'); al and polig(P,[(-9.4,y0),(9.4,y0),(9.4,y0+al),(-9.4,y0+al)],pi,.010,'rialzo9'); polig(P,[(-11.8,y0-1.6),(-10.6,y0-1.6),(-10.6,y0+6.24),(-11.8,y0+6.24)],pv,.004,'colonna9'); x0=-10.6; yv=y0+al-.45; nastro_l(P,[(x,yv+.2),(x0,yv-(.12 if not al else .95))],.62,T('int9',(.10,.12,.14)),.003,'scarico9'); nastro_l(P,[(x,yv+.2),(x0,yv-(.12 if not al else .95))],.40,T('spo5',(.36,.34,.24)),.002,'scarico9'); simbolo(P,'wc',x,y0+al+1.45*1.25+.1,1.25,-.004); testo_p(P,x+(3.8 if not al else -8.0),y0+al+2.4,.95,'VICINO' if not al else '4 METRI LONTANO',T('si9' if not al else 'no9',(.45,.85,.50) if not al else (.95,.35,.25)),-.03,'gradi5'); al and quota6(P,(11.0,y0),(11.0,y0+al),'8 cm',0,1.5,.85); D.append([o for o in bpy.data.objects if o not in prima])
    def anim(f): [setattr(o,'hide_render',f<3+k*26) for k,L in enumerate(D) for o in L]
    return dict(n=52,anim=anim,camp=8,lastra=48,mobili=[o for L in D for o in L],mar=.03)
@ripresa
def o01_misura():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; polig(P,[(-11.8,-6.4),(-9.4,-6.4),(-9.4,6.4),(-11.8,6.4)],T('cem9',(.50,.49,.46)),.004,'muro_t2'); polig(P,[(-9.4,-4.0),(-8.9,-4.0),(-8.9,6.4),(-9.4,6.4)],T('piat1',(.62,.60,.55)),.003,'piastrella_t2'); polig(P,[(-9.4,-6.4),(12.0,-6.4),(12.0,-4.0),(-9.4,-4.0)],T('cem9',(.50,.49,.46)),.004,'pavimento_t'); xs=.6; polig(P,[(xs-1.4,-6.4),(xs+1.4,-6.4),(xs+1.4,-3.4),(xs-1.4,-3.4)],T('ara9',(.62,.27,.12)),.002,'scarico9'); polig(P,[(xs-1.1,-6.4),(xs+1.1,-6.4),(xs+1.1,-3.4),(xs-1.1,-3.4)],T('int9',(.10,.12,.14)),.001,'scarico9'); wc=simbolo(P,'wc',xs+1.4,.2,2.9,-.004); cz=nastro_l(P,[(xs,-3.2),(xs,3.4)],.10,T('ge1',(.95,.85,.35)),-.02,'misura6'); Q=quota6(P,(-8.9,2.6),(xs,2.6),'22 cm',0,1.1,1.15); M0=[o.matrix_world.copy() for o in wc]
    def anim(f): u=sm(fra(f,3,29)); [setattr(o,'matrix_world',Matrix.Translation(v3(0,13.5*u,0))@m) for o,m in zip(wc,M0)]; [setattr(o,'hide_render',f>30) for o in wc]; cz.hide_render=f<31; [setattr(o,'hide_render',f<36) for o in Q]
    return dict(n=50,anim=anim,camp=8,lastra=48,mobili=wc+[cz]+Q,mar=.03)
@ripresa
def o02_ore():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ve,ro=T('siv',(.18,.55,.26)),T('sir',(.78,.10,.05)); B=[]
    for i in range(40): x=-10.4+(i%10)*1.72; y=4.6-(i//10)*1.9; polig(P,[(x-.72,y-.72),(x+.72,y-.72),(x+.72,y+.72),(x-.72,y+.72)],T('gri8',(.44,.47,.50)),.002,'ora9'); B.append(polig(P,[(x-.72,y-.72),(x+.72,y-.72),(x+.72,y+.72),(x-.72,y+.72)],ve if i<28 else ro,.0,'ora_v9' if i<28 else 'ora_p9'))
    a=[testo_p(P,-5.2,-3.9,1.0,'28 ORE PAGATE',T('si9',(.45,.85,.50)),-.03,'gradi5')]; b=[testo_p(P,-5.2,-5.8,1.0,'12 NON PAGATE',T('no9',(.95,.35,.25)),-.03,'gradi5')]; c=[simb_o(P,'furgone',9.4,4.0,1.1,-.01),simb_o(P,'documento',9.4,.6,1.1,-.01),simb_o(P,'telefono',9.4,-2.8,1.1,-.01)]
    def anim(f): u=fra1(f,4,44); [setattr(o,'hide_render',i>=28*u if i<28 else f<50+(i-28)*1.4) for i,o in enumerate(B)]; a[0].hide_render=f<46; b[0].hide_render=f<66; [setattr(o,'hide_render',f<52+j*6) for j,L in enumerate(c) for o in L]
    return dict(n=74,anim=anim,camp=8,lastra=48,mobili=B+a+b+[o for L in c for o in L],mar=.03)
@ripresa
def o02_conto(): return dict(n=73,**senza_n(lavagna_o(((("furgone, attrezzi, assicurazione",0),.90,4.2,'b'),(("tasse, telefono, stipendio",0),.90,2.8,'b'),(("48.000 € all'anno",0),1.15,1.1,'g'),(("1.200 ore vendute",0),1.15,-.7,'g'),('-',0,-1.9,'b'),(("40 € all'ora: il minimo",0),1.35,-3.7,'r')),ogni=11)))
@ripresa
def o02_foglio():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ne=T('sc4',(.05,.05,.06)); polig(P,[(-8.6,-6.6),(8.6,-6.6),(8.6,6.6),(-8.6,6.6)],T('car1',(.93,.92,.88)),.004,'foglio9'); testo_p(P,0,5.5,.95,'PREVENTIVO',ne,-.01,'foglio9'); R_=[]; Y=(4.1,2.7,1.3,-.3,-2.1,-3.5,-5.2)
    for t,y in zip(('Cliente, indirizzo, data','Che cosa faccio, riga per riga','Materiali: marca e quantità','NON è compreso: muratore, elettricista','Prezzo, IVA, tempi','Come si paga','Firma mia, firma sua'),Y): no='NON' in t; R_.append(([polig(P,[(-8.2,y-.72),(8.2,y-.72),(8.2,y+.72),(-8.2,y+.72)],T('evi9',(.95,.72,.20)),-.002,'non_compreso9')] if no else [])+[testo_p(P,0,y,.66,t,ne,-.01,'non_compreso9' if no else 'riga_p9')])
    def anim(f): [setattr(o,'hide_render',f<3+k*11) for k,L in enumerate(R_) for o in L]
    return dict(n=84,anim=anim,camp=8,lastra=48,mobili=[o for L in R_ for o in L],mar=.03)
@ripresa
def o06_elenco():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ne,ve=T('sc4',(.05,.05,.06)),T('siv',(.18,.55,.26)); polig(P,[(-8.6,-5.4),(8.6,-5.4),(8.6,5.8),(-8.6,5.8)],T('car1',(.93,.92,.88)),.004,'foglio9'); testo_p(P,0,4.4,1.05,'DA COMPRARE',ne,-.01,'foglio9'); R_=[]
    for t,y in zip(('1 cartuccia da 35 mm','1 guarnizione della cassetta','1 scatola di guanti'),(1.7,-.6,-2.9)): R_.append([polig(P,[(-7.7,y-.62),(-6.5,y-.62),(-6.5,y+.58),(-7.7,y+.58)],T('sis',(.20,.22,.25)),-.002,'riga_p9'),testo_p(P,.9,y,.82,t,ne,-.01,'riga_p9'),tratti_p(P,[(-7.45,y-.02),(-7.15,y-.34),(-6.55,y+.62)],.24,ve,-.014,'riga_p9')])
    def anim(f): [setattr(o,'hide_render',f<(3+k*14 if j<2 else 11+k*14)) for k,L in enumerate(R_) for j,o in enumerate(L)]
    return dict(n=58,anim=anim,camp=8,lastra=48,mobili=[o for L in R_ for o in L],mar=.03)
@ripresa
def o02_italia():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi=T('sc3',(.97,.97,.95)); X=lambda e: -5.4+e*.20; S=[]; nastro_l(P,[(X(0),-4.6),(X(85),-4.6)],.10,bi,.0,'asse9'); [testo_p(P,X(e),-5.6,.75,str(e)+' €',bi,-.03,'asse9') for e in (0,20,40,60,80)]
    for y,t,a,b,c in ((4.2,'NORD',40,80,(.18,.55,.26)),(1.2,'CENTRO',35,60,(.86,.62,.14)),(-1.8,'SUD E ISOLE',25,45,(.14,.42,.62))): S.append([polig(P,[(X(a),y-.85),(X(b),y-.85),(X(b),y+.85),(X(a),y+.85)],T('bar_%s'%t[:3],c),.0,'prezzo9'),testo_p(P,(X(a)+X(b))/2,y,.85,f'{a}–{b}',T('sc4',(.05,.05,.06)),-.01,'prezzo9'),testo_p(P,-8.6,y,.85,t,bi,-.03,'prezzo9')])
    def anim(f): [setattr(o,'hide_render',f<4+k*16) for k,L in enumerate(S) for o in L]
    return dict(n=54,anim=anim,camp=8,lastra=48,mobili=[o for L in S for o in L],mar=.03)
@ripresa
def o02_quanto():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi=T('sc3',(.97,.97,.95)); ne=T('sc4',(.05,.05,.06)); S=[]
    for x,nome,col,tit,righe,f0 in ((-8.4,'poco9',(.62,.09,.05),'TROPPO POCO',('in un anno','chiudi'),4),(8.4,'troppo9',(.62,.09,.05),'TROPPO',('nessuno','ti chiama'),24),(0,'giusto9',(.13,.45,.22),'GIUSTO',('spese e stipendio,','diviso le ore'),46)):
        S.append((f0,[polig(P,[(x-3.9,-3.4),(x+3.9,-3.4),(x+3.9,3.4),(x-3.9,3.4)],T('ca_%s'%nome,col),.002,nome),testo_p(P,x,1.9,.78,tit,bi,-.02,nome)]+[testo_p(P,x,-.2-1.3*i,.72,r,bi,-.02,nome) for i,r in enumerate(righe)]))
    def anim(f): [setattr(o,'hide_render',f<f0) for f0,L in S for o in L]
    return dict(n=66,anim=anim,camp=8,lastra=48,mobili=[o for _f,L in S for o in L],mar=.03)
@ripresa
def o02_muro():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; polig(P,[(-11.6,-6.7),(11.6,-6.7),(11.6,6.7),(-11.6,6.7)],T('int9',(.80,.76,.66)),.012,'muro9')
    B=[(-4.6,-6.7),(-5.2,-4.2),(-4.3,-2.4),(-5.4,-.4),(-4.6,1.8),(-5.0,3.6),(-3.4,5.0),(-1.2,5.6),(1.4,5.3),(3.4,5.2),(4.9,3.8),(4.4,1.6),(5.3,-.6),(4.5,-2.6),(5.1,-4.4),(4.4,-6.7)]; polig(P,B,T('mat9',(.46,.21,.13)),.009,'muro9')
    for j in range(7):
        y=-6.0+1.75*j; tratti_p(P,[(-4.45,y),(4.45,y)],.10,T('malta9',(.62,.58,.50)),.006,'muro9')
        for x in ((-2.9,.9,4.2) if j%2 else (-1.0,2.9)): y+1.75<5.2 and tratti_p(P,[(x,y),(x,y+1.75)],.10,T('malta9',(.62,.58,.50)),.006,'muro9')
    ru,ne,cr=T('rug9',(.36,.17,.07)),T('buio9',(.02,.02,.02)),T('cro9',(.72,.75,.78)); polig(P,[(-1.0,-6.7),(1.0,-6.7),(1.0,2.4),(-1.0,2.4)],ru,.002,'tubo_marcio9')
    import random; g=random.Random(5); [polig(P,cerchio_p(g.uniform(-.75,.75),g.uniform(-6.3,1.6),g.uniform(.12,.30),9),T('rug%d'%(k%2),((.50,.25,.10),(.24,.10,.04))[k%2]),-.002,'tubo_marcio9') for k in range(26)]
    polig(P,cerchio_p(0,2.9,2.0,40),cr,-.010,'attacco9'); polig(P,cerchio_p(0,2.9,1.15,40),ne,-.016,'attacco9'); C=[polig(P,[(-1.0,-1.9),(-.35,-1.35),(-.55,-.9),(.30,-.5),(.10,.05),(1.0,.5),(1.0,-.35),(.62,-.75),(.75,-1.3),(.05,-1.65),(.15,-2.2),(-1.0,-2.75)],ne,-.012,'tubo_marcio9')]
    F_=[(polig(P,[(x-.32,y-.22),(x+.10,y-.34),(x+.34,y+.06),(x+.02,y+.30),(x-.28,y+.16)],ru,-.018,'tubo_marcio9'),k) for k,(x,y) in enumerate(((-1.5,-1.6),(1.5,-.4),(-.4,-1.0),(.9,-1.7),(1.8,-1.4),(-1.9,-2.3)))]; G=[(polig(P,cerchio_p(x,y,.17,14),T('acq1',(.16,.42,.52)),-.020,'acqua'),k) for k,(x,y) in enumerate(((-.2,-1.4),(.5,-.8),(.1,-1.9),(.7,-1.3)))]
    Q=[(o,k,o.matrix_world.copy()) for o,k in F_+G]; giu_=P.asse(P.v)
    def anim(f):
        for o in C: o.hide_render=f<12
        for i,(o,k,M) in enumerate(Q): t=max(0.,f-14-k*3); d=min(4.0 if i<6 else 5.2,.004*t*t+.02*t); o.hide_render=t<=0 or (i>=6 and d>=5.2); o.matrix_world=Matrix.Translation(giu_*(-d*K))@M
    return dict(n=56,anim=anim,camp=8,lastra=48,mobili=C+[o for o,_k,_m in Q],mar=.03)
@ripresa
def o02_collega():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi=T('sc3',(.97,.97,.95)); S=[]
    for x,nome,col,tit,righe,f0 in ((-6.3,'mio9',(.13,.45,.22),'IL MIO LAVORO',('pezzi di marca','garanzia scritta','pulizia e prova'),4),(6.3,'suo9',(.62,.09,.05),'IL COLLEGA',('niente critiche',),46)):
        S.append((f0,[polig(P,[(x-5.6,-4.4),(x+5.6,-4.4),(x+5.6,4.6),(x-5.6,4.6)],T('ca_%s'%nome,col),.002,nome),testo_p(P,x,3.0,.98,tit,bi,-.02,nome)])); [S.append((f0+10+12*i,[testo_p(P,x,(.7 if len(righe)>1 else -.6)-1.7*i,.86,r,bi,-.02,nome)])) for i,r in enumerate(righe)]
    def anim(f): [setattr(o,'hide_render',f<f0) for f0,L in S for o in L]
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=[o for _f,L in S for o in L],mar=.03)
@ripresa
def o02_imprevisto():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi,ne=T('sc3',(.97,.97,.95)),T('sc4',(.05,.05,.06)); polig(P,[(-4.4,-6.6),(4.4,-6.6),(4.4,6.6),(-4.4,6.6)],T('sis',(.20,.22,.25)),.004,'telefono9'); polig(P,[(-3.9,-5.6),(3.9,-5.6),(3.9,5.6),(-3.9,5.6)],T('car1',(.93,.92,.88)),.002,'telefono9'); f_=[polig(P,[(-.6,2.6),(3.5,2.6),(3.5,5.1),(-.6,5.1)],T('fot9',(.30,.34,.38)),.0,'messaggio9')]+[polig(P,[(-.5,3.55),(3.4,3.55),(3.4,4.35),(-.5,4.35)],T('fer9',(.40,.24,.14)),-.008,'messaggio9'),tratti_p(P,[(1.25,4.35),(1.52,4.08),(1.30,3.85),(1.55,3.55)],.10,T('buio9',(.02,.02,.02)),-.016,'messaggio9')]+[polig(P,cerchio_p(x,y,.13,14),T('acq1',(.16,.42,.52)),-.016,'messaggio9') for x,y in ((1.52,3.25),(1.30,2.95),(1.78,2.98))]
    a=[polig(P,[(-2.6,-.7),(3.5,-.7),(3.5,2.3),(-2.6,2.3)],T('mes1',(.52,.80,.52)),.0,'messaggio9')]+[testo_p(P,.45,1.6-.85*i,.56,t,ne,-.01,'messaggio9') for i,t in enumerate(('Il tubo nel muro','è marcio. In più','180 €. Va bene?'))]; b=[polig(P,[(-3.5,-3.3),(1.6,-3.3),(1.6,-1.3),(-3.5,-1.3)],T('mes2',(.98,.98,.97)),.0,'risposta9'),testo_p(P,-.95,-2.0,.60,'Sì, va bene.',ne,-.01,'risposta9'),testo_p(P,-.95,-2.85,.60,'Grazie!',ne,-.01,'risposta9')]
    def anim(f): [setattr(o,'hide_render',f<4) for o in f_]; [setattr(o,'hide_render',f<18) for o in a]; [setattr(o,'hide_render',f<48) for o in b]
    return dict(n=68,anim=anim,camp=8,lastra=48,mobili=f_+a+b,mar=.03)
def foglio_o(P,x,titolo,righe,w=4.7,col=(.93,.92,.88)):
    T=tinta_taglio; ne=T('sc4',(.05,.05,.06)); prima=set(bpy.data.objects); polig(P,[(x-w,-5.6),(x+w,-5.6),(x+w,5.0),(x-w,5.0)],T('car_%.2f'%col[0],col),.004,'foglio9'); [testo_p(P,x,3.9-1.05*j,.80,r,ne,-.01,'foglio9') for j,r in enumerate(titolo.split('|'))]; [testo_p(P,x,1.2-1.35*i,.58,r,T('gri3',(.22,.22,.23)),-.01,'foglio9') for i,r in enumerate(righe)]; return [o for o in bpy.data.objects if o not in prima]
@ripresa
def o03_due():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi=T('sc3',(.97,.97,.95)); A=[testo_p(P,-6.2,6.2,.95,'RIPARAZIONE',bi,-.03,'gradi5')]+foglio_o(P,-6.2,'FATTURA',('che cosa ho fatto','i pezzi usati','le foto')); B=[testo_p(P,6.2,6.2,.95,'IMPIANTO NUOVO',bi,-.03,'gradi5')]+foglio_o(P,6.2,'DICHIARAZIONE|DI CONFORMITÀ',('schema','elenco dei materiali','copia dei requisiti','due firme'),col=(.80,.88,.92))
    def anim(f): [setattr(o,'hide_render',f<4) for o in A]; [setattr(o,'hide_render',f<26) for o in B]
    return dict(n=44,anim=anim,camp=8,lastra=48,mobili=A+B,mar=.03)
@ripresa
def o03_manca():
    P=foglio_s(((0,.3,42),(0,.3,0),56,11,(0,0,0))); R_=fila_o(P,(('rubinetto','NON GOCCIOLA|più'),('documento','MANCA|il foglio')),passo=11.5,k=1.5,h=.92,num=False); go=R_[0][3]
    def anim(f): [setattr(o,'hide_render',f<3+j*24) for j,Q in enumerate(R_) for o in Q]; go.hide_render=bool(f<3 or f>13)
    return dict(n=46,anim=anim,camp=8,lastra=48,mobili=[o for Q in R_ for o in Q],mar=.03)
@ripresa
def o03_firme():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ne,gr=T('sc4',(.05,.05,.06)),T('gri3',(.22,.22,.23)); polig(P,[(-8.8,-6.6),(8.8,-6.6),(8.8,6.6),(-8.8,6.6)],T('car_%.2f'%.80,(.80,.88,.92)),.004,'foglio9'); testo_p(P,0,5.4,.78,'DICHIARAZIONE DI CONFORMITÀ',ne,-.01,'foglio9'); [testo_p(P,0,3.8-1.15*i,.66,t,gr,-.01,'foglio9') for i,t in enumerate(('schema dell’impianto','elenco dei materiali','copia dei requisiti','data e indirizzo'))]
    [(tratti_p(P,[(x-3.3,-4.2),(x+3.3,-4.2)],.06,gr,-.01,'firma9'),testo_p(P,x,-5.3,.58,t,gr,-.01,'firma9')) for x,t in ((-4.3,'il titolare'),(4.3,'il responsabile tecnico'))]; bl=T('pen9',(.03,.10,.42)); F_=[]
    for x,s_ in ((-4.3,3),(4.3,8)):
        import random; g=random.Random(s_); X=np.linspace(-2.7,2.7,61); Y=[.62*math.sin(5.1*u+g.uniform(0,.2))*(1-.10*abs(u))+.30*math.sin(11.3*u+s_) for u in X]; Q=[(x+u+.32*math.sin(9.*u+s_),-3.35+v) for u,v in zip(X,Y)]; F_.append([tratti_p(P,Q[i:i+4],.10,bl,-.014-.0001*i,'firma9') for i in range(0,60,3)])
    def anim(f):
        for k,L in enumerate(F_): u=fra1(f,6+k*30,28+k*30)*len(L); [setattr(o,'hide_render',i>=u) for i,o in enumerate(L)]
    return dict(n=72,anim=anim,camp=8,lastra=48,mobili=[o for L in F_ for o in L],mar=.03)
@ripresa
def o03_busta(): return dict(n=74,**senza_n(ordine_o((('documento','CONFORMITÀ|o fattura'),('foto','FOTO|dei tubi'),('manometro','PROVA|di pressione'),('scatola','GARANZIE|e istruzioni'),('telefono','IL TUO|NUMERO')),passo=5.0,h=.66)))
@ripresa
def o03_anni():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi=T('sc3',(.97,.97,.95)); X=lambda a: -10.4+a*8.6; S=[]; nastro_l(P,[(X(0),-4.4),(X(2.3),-4.4)],.12,bi,.0,'asse9'); [ (nastro_l(P,[(X(a),-4.8),(X(a),-4.0)],.12,bi,.0,'asse9'),testo_p(P,X(a),-5.8,.80,t,bi,-.03,'asse9')) for a,t in ((0,'fine lavoro'),(1,'1 anno'),(2,'2 anni'))]
    for y,t,a,c in ((3.6,'solo la tua opera',1,(.86,.62,.14)),(.2,'appalti, e pezzi venduti',2,(.18,.55,.26))): S.append([polig(P,[(X(0),y-.85),(X(a),y-.85),(X(a),y+.85),(X(0),y+.85)],T('ann%d'%a,c),.0,'garanzia9'),testo_p(P,X(a/2.),y,.72,t,T('sc4',(.05,.05,.06)),-.01,'garanzia9')])
    def anim(f): [setattr(o,'hide_render',f<5+k*20) for k,L in enumerate(S) for o in L]
    return dict(n=44,anim=anim,camp=8,lastra=48,mobili=[o for L in S for o in L],mar=.03)
@ripresa
def o03_polizza():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi=T('sc3',(.97,.97,.95)); B=simb_o(P,'polizza',7.0,.9,2.0,-.01)+[testo_p(P,7.0,-3.6,1.1,"300 € all'anno",T('si9',(.45,.85,.50)),-.03,'gradi5')]; A=simb_o(P,'casa',-6.0,1.1,2.4,-.01)+[polig(P,[(-10.4,-1.7),(-1.6,-1.7),(-1.6,-.7),(-10.4,-.7)],T('acq1',(.16,.42,.52)),-.02,'acqua'),testo_p(P,-6.0,-3.6,1.1,'10.000 €',T('no9',(.95,.35,.25)),-.03,'gradi5')]
    def anim(f): [setattr(o,'hide_render',f<4) for o in A]; [setattr(o,'hide_render',f<24) for o in B]
    return dict(n=42,anim=anim,camp=8,lastra=48,mobili=A+B,mar=.03)
@ripresa
def o04_entra(): return dict(n=46,**senza_n(ordine_o((('telo','COPRISCARPE|e telo'),('foto','FOTO|di prima'),('scatola','POI LA|BORSA')),passo=7.0,k=1.8,h=.85)))
@ripresa
def o04_fine(): return dict(n=74,**senza_n(ordine_o((('scopa','PULISCO'),('rubinetto','PROVA LUI'),('avviso','SPIEGO|il perché'),('calendario','TRA 7 GIORNI|che cosa guarda'),('valvola','MOSTRO|la valvola')),passo=5.0,h=.60)))
@ripresa
def o04_parla(): return fumetti([(4,None,'sx',3.7,('È già venuto un altro,','e non ha risolto niente!'),'b',None),(30,52,'dx',-.6,('Si calmi!',),'r',40),(54,None,'dx',-.6,('Capisco. Mi faccia vedere,','partiamo da capo insieme.'),'v',None)],80)
@ripresa
def o04_spiega(): return fumetti([(4,None,'dx',4.2,('Si era consumata una gomma.','L’ho cambiata.'),'v',None),(24,None,'sx',.6,('Ah, la gomma! Ho capito.',),'b',None),(50,None,'dx',-3.0,('Trafilava il premistoppa.',),'r',62)],76)
@ripresa
def o04_danno():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ne=T('sc4',(.05,.05,.06)); polig(P,[(-4.4,-6.6),(4.4,-6.6),(4.4,6.6),(-4.4,6.6)],T('sis',(.20,.22,.25)),.004,'telefono9'); polig(P,[(-3.9,-5.6),(3.9,-5.6),(3.9,5.6),(-3.9,5.6)],T('car1',(.93,.92,.88)),.002,'telefono9')
    f_=[polig(P,[(-.6,2.6),(3.5,2.6),(3.5,5.1),(-.6,5.1)],T('fot8',(.50,.56,.60)),.0,'messaggio9'),polig(P,[(-.45,2.75),(2.2,2.75),(2.2,4.95),(-.45,4.95)],T('pia8',(.86,.86,.82)),-.006,'messaggio9'),polig(P,[(2.35,2.75),(3.35,2.75),(3.35,4.95),(2.35,4.95)],T('pia8',(.86,.86,.82)),-.006,'messaggio9'),polig(P,[(1.25,2.75),(2.2,2.75),(2.2,3.75),(1.85,3.55),(1.75,3.2),(1.35,3.1)],T('bis8',(.62,.30,.16)),-.012,'messaggio9'),tratti_p(P,[(1.75,3.4),(1.1,3.9),(.9,4.4)],.07,ne,-.014,'messaggio9')]
    a=[polig(P,[(-2.6,-.7),(3.5,-.7),(3.5,2.3),(-2.6,2.3)],T('mes1',(.52,.80,.52)),.0,'messaggio9')]+[testo_p(P,.45,1.6-.85*i,.56,t,ne,-.01,'messaggio9') for i,t in enumerate(('Ho rotto una','piastrella. Scusi.','La cambio io.'))]; b=[polig(P,[(-3.5,-3.3),(2.4,-3.3),(2.4,-1.3),(-3.5,-1.3)],T('mes2',(.98,.98,.97)),.0,'risposta9'),testo_p(P,-.55,-2.0,.56,'Grazie per',ne,-.01,'risposta9'),testo_p(P,-.55,-2.85,.56,'avermelo detto.',ne,-.01,'risposta9')]
    def anim(f): [setattr(o,'hide_render',f<4) for o in f_]; [setattr(o,'hide_render',f<18) for o in a]; [setattr(o,'hide_render',f<48) for o in b]
    return dict(n=68,anim=anim,camp=8,lastra=48,mobili=f_+a+b,mar=.03)
@ripresa
def o04_messaggio():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi,ne=T('sc3',(.97,.97,.95)),T('sc4',(.05,.05,.06)); polig(P,[(-4.4,-6.6),(4.4,-6.6),(4.4,6.6),(-4.4,6.6)],T('sis',(.20,.22,.25)),.004,'telefono9'); polig(P,[(-3.9,-5.6),(3.9,-5.6),(3.9,5.6),(-3.9,5.6)],T('car1',(.93,.92,.88)),.002,'telefono9'); a=[polig(P,[(-2.0,2.0),(3.5,2.0),(3.5,4.4),(-2.0,4.4)],T('mes1',(.52,.80,.52)),.0,'messaggio9'),testo_p(P,.75,3.6,.60,'Buongiorno!',ne,-.01,'messaggio9'),testo_p(P,.75,2.75,.60,'Tutto asciutto?',ne,-.01,'messaggio9')]; b=[polig(P,[(-3.5,-1.2),(2.2,-1.2),(2.2,1.0),(-3.5,1.0)],T('mes2',(.98,.98,.97)),.0,'risposta9'),testo_p(P,-.65,.25,.56,'Sì, tutto bene.',ne,-.01,'risposta9'),testo_p(P,-.65,-.55,.56,'Grazie davvero!',ne,-.01,'risposta9')]
    def anim(f): [setattr(o,'hide_render',f<6) for o in a]; [setattr(o,'hide_render',f<30) for o in b]
    return dict(n=44,anim=anim,camp=8,lastra=48,mobili=a+b,mar=.03)
@ripresa
def o05_scritte():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ni,ro,ne=T('ni1',(.66,.68,.70)),T('sir',(.78,.10,.05)),T('sc4',(.05,.05,.06)); polig(P,[(-7.4,-1.9),(-3.0,-1.9),(-3.0,-2.6),(3.0,-2.6),(3.0,-1.9),(7.4,-1.9),(7.4,1.9),(3.0,1.9),(3.0,2.6),(-3.0,2.6),(-3.0,1.9),(-7.4,1.9)],ni,.004,'valvola_c5'); polig(P,[(-.7,2.6),(.7,2.6),(.7,3.7),(-.7,3.7)],ni,.005,'valvola_c5'); polig(P,[(-1.0,3.7),(7.6,3.7),(7.6,4.5),(-1.0,4.5)],ro,.002,'leva_c5'); a=testo_p(P,0,.75,1.35,'PN 40',ne,-.01,'pn9'); b=testo_p(P,0,-1.15,1.0,'CW617N',ne,-.01,'lega9'); A=[testo_p(P,-7.6,-4.6,.95,'fino a 40 bar',T('ge1',(.95,.85,.35)),-.03,'pn9')]+freccia_p(P,[(-6.2,-3.9),(-2.4,.3)],.20,T('ge1',(.95,.85,.35)),-.02,'pn9'); B=[testo_p(P,7.0,-4.6,.95,'la lega dell’ottone',T('ge1',(.95,.85,.35)),-.03,'lega9')]+freccia_p(P,[(6.0,-3.9),(3.0,-1.5)],.20,T('ge1',(.95,.85,.35)),-.02,'lega9')
    def anim(f): [setattr(o,'hide_render',f<8) for o in A]; [setattr(o,'hide_render',f<30) for o in B]
    return dict(n=46,anim=anim,camp=8,lastra=48,mobili=A+B,mar=.03)
@ripresa
def o05_flessibili():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ot,ac,ne,bi=T('ott1',(.80,.58,.20)),T('acs2',(.62,.64,.67)),T('sc4',(.05,.05,.06)),T('sc3',(.97,.97,.95)); G=[]
    for y,ok in ((3.0,True),(-3.4,False)):
        [polig(P,[(e*8.6,y-1.25),(e*11.0,y-1.25),(e*11.0,y+1.25),(e*8.6,y+1.25)],ot,-.002,'dado_f5') for e in (1,-1)]; 
        for u in ([0.] if ok else np.linspace(0,1,8)):
            X=np.linspace(-8.6,8.6,60); r=[.95+u*1.35*math.exp(-((a-1.6)/1.3)**2) for a in X]; o=[polig(P,[(a,y+b) for a,b in zip(X,r)]+[(a,y-b) for a,b in zip(X[::-1],r[::-1])],ac,.002,'treccia5')]; [q.__setitem__('fuso',1) for q in o]; ok or G.append(o)
        [tratti_p(P,[(-8.4+i*1.0,y-.8),(-7.6+i*1.0,y+.8)],.07,T('ac3',(.50,.53,.57)),.001,'treccia5') for i in range(17) if ok or i<7]
        if ok: polig(P,[(-4.4,y-.62),(4.4,y-.62),(4.4,y+.62),(-4.4,y+.62)],bi,-.004,'marcatura5'); testo_p(P,0,y,.62,'ACQUA POTABILE',ne,-.01,'marcatura5')
    J=[Sciame(P,[(1.6,-1.2),(1.6+d,.2),(1.6+d*2.2,1.0),(1.6+d*3.2,-1.6),(1.6+d*3.8,-6.4)],9,.15,T('sil2',(.24,.60,.82)),-.012,'acqua',4+k,.15) for k,d in enumerate((-1.,-.35,.45,1.1))]; sp=polig(P,[(1.2,-1.5),(2.0,-1.35),(1.7,-2.0),(2.1,-2.6),(1.4,-2.3),(1.0,-2.7),(1.2,-2.0)],ne,-.006,'strappo9')
    def anim(f): u=fra1(f,8,40); cambia(G,min(7,int(u*7.99))); [j.posa(f/10.,f>42) for j in J]; sp.hide_render=f<42
    return dict(n=58,anim=anim,camp=8,lastra=48,mobili=[o for L in G for o in L]+[o for j in J for o in j.o]+[sp],mar=.03)
@ripresa
def o05_cartucce():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi,ne=T('sc3',(.97,.97,.95)),T('sc4',(.05,.05,.06)); S=[]
    for x,r,t in ((-6.2,3.5,'35 mm'),(6.0,4.0,'40 mm')): prima=set(bpy.data.objects); polig(P,cerchio_p(x,.8,r*.92,56),T('sib',(.92,.92,.90)),.0,'cartuccia5'); polig(P,cerchio_p(x,.8,r*.70,48),T('sil',(.14,.42,.62)),-.002,'cartuccia5'); polig(P,[(x-.6,.2),(x+.6,.2),(x+.6,1.4),(x-.6,1.4)],T('ott1',(.80,.58,.20)),-.004,'cartuccia5'); quota6(P,(x-r*.92,-4.2),(x+r*.92,-4.2),t,0,-1.2,1.15); S.append([o for o in bpy.data.objects if o not in prima])
    def anim(f): [setattr(o,'hide_render',f<4+k*18) for k,L in enumerate(S) for o in L]
    return dict(n=40,anim=anim,camp=8,lastra=48,mobili=[o for L in S for o in L],mar=.03)
@ripresa
def o05_dove(): return dict(n=46,**senza_n(ordine_o((('negozio','FERRAMENTA|gomme, teflon'),('scatola','IDRAULICA|cartucce, ricambi'),('telefono','SITO|DEL MARCHIO')),passo=7.4,k=1.8,h=.70,num=False)))
@ripresa
def o05_borsa(): return dict(n=74,**senza_n(ordine_o((('scatola','GUARNIZIONI'),('cartuccia','CARTUCCE|35 e 40'),('tubo','RACCORDI|a stringere'),('rubinetto','RUBINETTO|d’arresto'),('euro','80 EURO|in tutto')),passo=5.0,h=.54)))
@ripresa
def o06_ordine(): return dict(n=74,**senza_n(ordine_o((('lente','LE TRE|PROVE'),('documento','UN SOLO|PREVENTIVO'),('rubinetto','IL|RUBINETTO'),('scarico','IL SIFONE'),('wc','IL VASO')),passo=5.1,h=.58)))


exec(compile(open('/home/claude/corso/lezioni/O01/vere.py').read(),'vere.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/O01/nuove1o.py').read(),'/home/claude/corso/lezioni/O01/nuove1o.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/O01/nuove18.py').read(),'/home/claude/corso/lezioni/O01/nuove18.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/comuni/gesti_mano.py').read(),'/home/claude/corso/lezioni/comuni/gesti_mano.py','exec'),globals())
