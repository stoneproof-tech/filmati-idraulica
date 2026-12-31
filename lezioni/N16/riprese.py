
for _p in ('/home/claude/corso/lezioni/N15/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
@ripresa
def n16_curva():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi,ge,ro=T('sc3',(.97,.97,.95)),T('ge1',(.95,.85,.35)),T('ro1',(.98,.45,.30)); X0,Y0=-9.4,-4.6; yy=lambda t: Y0+(t-35)*.27; nastro_l(P,[(X0,Y0),(10.6,Y0)],.12,bi,.0,'asse9'); nastro_l(P,[(X0,Y0),(X0,6.2)],.12,bi,.0,'asse9'); polig(P,[(X0,yy(60)),(10.6,yy(60)),(10.6,yy(74)),(X0,yy(74))],T('zr9',(.30,.06,.04)),.004,'limite9'); testo_p(P,-5.6,yy(70.5),.72,'TROPPO CALDO',ro,-.03,'limite9'); PT=[(-6.6,45,'gennaio'),(-1.6,47,'febbraio'),(3.4,53,'marzo'),(8.4,62,'aprile')]; S=[]
    for i,(x,t,m) in enumerate(PT): O=[polig(P,cerchio_p(x,yy(t),.42,22),ge if t<60 else ro,-.006,'misura16'),testo_p(P,x,yy(t)+1.15,1.0,f'{t}°',bi,-.03,'misura16')]; i and O.append(nastro_l(P,[(PT[i-1][0],yy(PT[i-1][1])),(x,yy(t))],.22,ge,-.004,'misura16')); S.append(O); testo_p(P,x,Y0-1.1,.75,m,bi,-.03,'asse9')
    def anim(f): [setattr(o,'hide_render',f<4+k*15) for k,L in enumerate(S) for o in L]
    return dict(n=66,anim=anim,camp=8,lastra=48,mobili=[o for L in S for o in L],mar=.03)
@ripresa
def n16_piano(): return dict(n=60,**senza_n(ordine_o((('lente','OGNI GIORNO|gocce, rumori'),('manometro','OGNI MESE|gradi, filtri'),('valvola','OGNI 6 MESI|valvole, aria'),('documento','OGNI ANNO|tutto, e firma')),passo=6.4,k=1.6,h=.66,num=False)))
@ripresa
def n16_scorta():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi=T('sc3',(.97,.97,.95)); D=[]
    for y,ok in ((3.4,False),(-3.4,True)): simb_o(P,'scatola' if ok else 'furgone',-10.4,y,1.25,-.01); n=1 if ok else 6; S=[polig(P,[(-7.6+i*2.7,y-.9),(-5.2+i*2.7,y-.9),(-5.2+i*2.7,y+.9),(-7.6+i*2.7,y+.9)] if not ok else [(-7.6,y-.9),(-7.2,y-.9),(-7.2,y+.9),(-7.6,y+.9)],T('siv',(.18,.55,.26)) if ok else T('sir',(.78,.10,.05)),.0,'attesa16') for i in range(n)]; t=testo_p(P,0.4 if not ok else -4.4,y-2.0 if not ok else y,1.0,'6 settimane ferma' if not ok else '2 ore',bi,-.03,'attesa16'); D.append((ok,S,t))
    def anim(f):
        for ok,S,t in D: [setattr(o,'hide_render',f<6+i*8) for i,o in enumerate(S)]; t.hide_render=f<(52 if not ok else 12)
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=[o for _,S,t in D for o in S+[t]],mar=.03)
@ripresa
def n16_euro():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi=T('sc3',(.97,.97,.95)); a=simb_o(P,'euro',-7.6,.2,1.7,-.01)+[testo_p(P,-7.6,-4.0,1.0,'PRIMA',T('si9',(.45,.85,.50)),-.03,'gradi5')]; b=[simb_o(P,'euro',1.0+(i%3)*4.2,2.6-(i//3)*4.2,1.55,-.01) for i in range(5)]; t=testo_p(P,5.2,-5.4,1.0,'DOPO, A PEZZO ROTTO',T('no9',(.95,.35,.25)),-.03,'gradi5')
    def anim(f): [setattr(o,'hide_render',f<3) for o in a]; [setattr(o,'hide_render',f<16+i*7) for i,L in enumerate(b) for o in L]; t.hide_render=f<20
    return dict(n=58,anim=anim,camp=8,lastra=48,mobili=a+[o for L in b for o in L]+[t],mar=.03)
exec(compile(open('/home/claude/corso/lezioni/N16/vere.py').read(),'vere.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/comuni/fogli_veri.py').read(),'fogli_veri.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/N16/nuove18.py').read(),'/home/claude/corso/lezioni/N16/nuove18.py','exec'),globals())
