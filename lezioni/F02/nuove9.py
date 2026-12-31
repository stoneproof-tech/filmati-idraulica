
@ripresa
def f02_arresto(): return _arresto9(False)
CW_LIV=eval(_ev1('CAMLI','((116,97.8,100),(78.8,71.9,7.5),69,10,(75,68,9))'))
def cacciavite_corto(k=4.):
    A_,c=attrezzo('cacciavite_taglio'); bpy.context.view_layer.update(); I=c.matrix_world.inverted()
    for o in A_.oggetti('a.cacciavite_taglio'):
        if o.type!='MESH' or not len(o.data.vertices): continue
        Y=[(I@(o.matrix_world@v.co)).y for v in o.data.vertices]; a,b=min(Y),max(Y)
        if a>5: o.matrix_basis=Matrix.Translation((0,-k,0))@o.matrix_basis
        elif b>5: o.matrix_basis=Matrix.Translation((0,a,0))@Matrix.Diagonal((1,(b-a-k)/(b-a),1,1))@Matrix.Translation((0,-a,0))@o.matrix_basis
    return A_,c
@ripresa
def f02_livello():
    Z,_=bagno_wc(CW_LIV,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); C.livello(LT-.1); A_,c=cacciavite_corto(); P=Z.P['wc.carico']; bpy.context.view_layer.update(); W_=P.matrix_world.copy()
    def anim(f): e=sm(fra(f,0,10)); u=sm(fra(f,50,61)); g=.5*(sm(fra(f,11,21))+sm(fra(f,25,35))+sm(fra(f,39,49))); d=1.2*g; c.matrix_basis=W0@Matrix.Translation((74.2,72.0+(1-e)*15+u*15,8))@Matrix.Rotation(g*2*math.pi,4,'Y'); Z.muovi('wc.vite_livello',giri=g); Z.muovi('wc.galleggiante',su=(0,-d,0)); Z.fermo.matrix_basis=W_.inverted()@Matrix.Translation((0,0,-d*K))@W_@Z.fermo0
    return dict(n=62,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.cacciavite_taglio')+[Z.fermo]+Z.oggetti('wc.vite_livello','wc.galleggiante'),mar=.02)
