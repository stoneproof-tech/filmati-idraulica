
for _p in ('/home/claude/corso/lezioni/N12/riprese.py','/home/claude/corso/lezioni/comuni/studio.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
def rete13(P,chiusa=False):
    T=tinta_taglio; ro,aq,in_=T('ros9',(.52,.04,.03)),T('acq1',(.16,.42,.52)),T('int9',(.10,.12,.14)); polig(P,[(-12.6,-4.6),(-8.8,-4.6),(-8.8,2.6),(-12.6,2.6)],T('ser9',(.20,.36,.30)),.004,'serbatoio9'); polig(P,[(-12.3,-4.3),(-9.1,-4.3),(-9.1,1.8),(-12.3,1.8)],aq,.002,'acqua'); A=[(-9.0,-3.4),(-5.0,-3.4),(-5.0,3.6),(2.2,3.6)]; B=[(2.2,3.6),(10.6,3.6),(10.6,-3.4),(2.2,-3.4)]; [nastro_l(P,L,.95,ro,.010,'tubo_a9') for L in (A,B)]; nastro_l(P,A,.55,aq,.008,'acqua'); b1=nastro_l(P,B,.55,aq,.008,'acqua'); b0=nastro_l(P,B,.55,in_,.0085,'tubo_a9'); Girante_s(P,-6.9,-3.4,.62); H=[]
    for x,y,s in ((-1.6,3.6,1),(5.2,3.6,1),(9.0,-3.4,-1),(4.4,-3.4,-1)): nastro_l(P,[(x,y),(x,y-s*1.6)],.5,ro,.011,'tubo_a9'); polig(P,[(x-.9,y-s*1.6-1.6 if s>0 else y-s*1.6),(x+.9,y-s*1.6-1.6 if s>0 else y-s*1.6),(x+.9,y-s*1.6 if s>0 else y-s*1.6+1.6),(x-.9,y-s*1.6 if s>0 else y-s*1.6+1.6)],T('sir',(.78,.10,.05)),.0,'idrante9'); yy=y-s*1.6+(-.8 if s>0 else .8); O=simb_o(P,'manichetta',x,yy,.46,-.004); [o.__setitem__('nome','idrante9') for o in O]; H.append((x,yy))
    return b1,b0,H
@ripresa
def n13_rete():
    P=foglio_s(((-1.0,0,44),(-1.0,0,0),56,11,(0,0,0))); b1,b0,H=rete13(P); K1=Chiave_s(P,2.2,3.6,.62,verticale=False); X_=[[nastro_l(P,[(x-.85,y-.85*s_),(x+.85,y+.85*s_)],.30,tinta_taglio('sc3',(.97,.97,.95)),-.02,'senza_acqua9') for s_ in (1,-1)] for x,y in H[1:]]
    def anim(f): c=sm(fra(f,26,40)); K1.apri(1-c); b1.hide_render=f>44; b0.hide_render=f<=44; [setattr(o,'hide_render',f<50) for L in X_ for o in L]
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=[K1.o,b1,b0]+[o for L in X_ for o in L],mar=.03)
@ripresa
def n13_parte():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ro,aq=T('ros9',(.52,.04,.03)),T('acq1',(.16,.42,.52)); L=[(-10.8,-3.6),(-4.6,-3.6),(-4.6,.2),(8.6,.2),(8.6,-3.0)]; nastro_l(P,L,1.1,ro,.010,'tubo_a9'); nastro_l(P,L,.66,aq,.008,'acqua'); G=Girante_s(P,-7.6,-3.6,.95); M=Mano_s(P,0,4.0,2.0,10); nastro_l(P,[(0,.5),(0,2.0)],.4,T('zin9',(.58,.60,.62)),.012,'tubo_n'); K1=Chiave_s(P,8.6,-1.4,.62,verticale=True); J=Sciame(P,[(8.6,-2.8),(8.65,-4.6),(8.7,-7.6)],16,.22,aq,-.006,'acqua',4,.14); lu=[polig(P,cerchio_p(-7.6,-6.0 if False else -.6,.55,22),T(n_,c),-.004,'spia9') for n_,c in (('lu0',(.40,.10,.08)),('lu1',(.25,.90,.35)))]; W=Sciame(P,L,16,.12,T('bolle_t',(.86,.93,.97)),-.012,'acqua',5,.14)
    def anim(f):
        a=sm(fra(f,6,18)); p=7.-2.1*fra1(f,16,40)+1.6*sm(fra(f,42,66)); su=f>=40; M.posa(p); K1.apri(a); J.posa(f/10.,a>.2); G.gira(-(max(0,f-40))*.6); lu[0].hide_render=su; lu[1].hide_render=not su; W.posa(f/40.,a>.2)
    return dict(n=84,anim=anim,camp=8,lastra=48,mobili=[M.o,K1.o,G.g]+lu+J.o+W.o,mar=.03)
@ripresa
def n13_manichetta(): return dict(n=74,**senza_n(ordine_o((('manichetta','SROTOLO'),('lente','GUARDO|pieghe e tagli'),('goccia9','PROVO|con l’acqua'),('secchiello','ASCIUGO'),('calendario','DATA|e firma')),passo=5.0)))
exec(compile(open('/home/claude/corso/lezioni/comuni/fogli_veri.py').read(),'fogli_veri.py','exec'),globals())
