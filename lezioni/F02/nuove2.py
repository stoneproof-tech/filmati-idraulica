
@ripresa
def f02_livello():
    Z,_=bagno_wc(CW_FRO,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); A_,c=attrezzo('cacciavite_taglio')
    def anim(f): e=sm(fra(f,2,12)); u=sm(fra(f,48,58)); g=fra(min(46,max(12,f)),12,46); d=3.2*sm(g); c.matrix_basis=W0@Matrix.Translation((74.2,72.0+(1-e)*12+u*12,8))@Matrix.Rotation(-g*4*2*math.pi,4,'Y'); C.livello(LT-.1-d*1.25); Z.muovi('wc.vite_livello',giri=-4*g); Z.muovi('wc.galleggiante',su=(0,-d,0)); Z.fermo.matrix_basis=Z.P['wc.carico'].matrix_world.inverted()@Matrix.Translation((0,0,-d*K))@Z.P['wc.carico'].matrix_world@Z.fermo0
    return dict(n=62,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.cacciavite_taglio')+[C.F.o,C.o,Z.fermo]+Z.oggetti('wc.vite_livello','wc.galleggiante'),mar=.02)
@ripresa
def f02_valvola():
    Z,_=bagno_wc(CW_VAL,taglio='fronte',coperchio=False,pulsante=False); foro_parete(Z); Z.libera('wc.dado_carico'); Z.libera('flex_wc'); Z.metti('flex_wc',Matrix.Translation((-3,5,4))@Z.MW['flex_wc']); O=Z.oggetti('wc.carico')
    ro=tubo_s([(66.95,72,8),(67.35,72,8)],1.72,.62,mat('gom_n2',c=(.025,.025,.027),r=.5)[0],'x',n=40); _attacca(Z,'wc.carico',[ro],'guarnizione_carico')
    def anim(f):
        t=min(1,max(0,fra(f,3,26)))*(1-min(1,max(0,fra(f,76,98)))); Z.metti('wc.dado_carico',Matrix.Translation((-1.5*t-3.5*sm(fra(f,24,32))*(1-sm(fra(f,68,76))),0,0))@Matrix.Translation((0,72,8))@Matrix.Rotation(4*2*math.pi*t,4,'X')@Matrix.Translation((0,-72,-8))@Z.MW['wc.dado_carico'])
        a=sm(fra(f,30,48)); b=1-sm(fra(f,50,68)); k=a if f<49 else b; Z.muovi('wc.carico',su=(5.5*min(1,k*2.2),34*max(0,k-.25)/.75,0))
    return dict(n=102,anim=anim,camp=8,lastra=40,mobili=O+[ro]+Z.oggetti('wc.dado_carico'),mar=.03)
