
def ventosa_sdraiata(loc,rot,g=0):
    B=Banco(); con_ventosa_n(B); B.p.rotation_euler=rot; B.p.location=loc; return B
@ripresa
def vera_borsa():
    banco(); ventosa_sdraiata((-3.35,-1.25,.663),(math.radians(96.2),0,math.radians(112)))
    D=np.load(QUI+'panno.npz'); P=D['P'][30]; z0=float(D['zf'])
    for col,nome,p,s,r in (('#2f79b8','straccio',(-1.25,2.5,-z0-.02),1.0,.5),('#c8452f','straccio2',(1.75,-.75,-z0*.85-.02),.85,2.2)):
        t,_,_=panno_ogg(col); q=P.copy(); q[:,2]=np.maximum(q[:,2],z0+.03+.0*q[:,2]); forma(t,[q],0); t.location=p; t.scale=(s,s,s); t.rotation_euler=(0,0,r); t['nome']=nome
    s=secchio(); s.location=(3.55,1.9,0); s.rotation_euler=(0,0,.5); camera((0,-11.2,5.6),(.05,.35,.72),46,7,(0,0,.4)); return dict(n=1,anim=lambda f:None,bordo=(.3,.6,.3,.6),camp=8,lastra=48)
@ripresa
def vera_due():
    banco(); ventosa_sdraiata((-1.45,-1.0,.672),(math.radians(-98),0,math.radians(36))); w=ventosa_wc(); w.rotation_euler=(math.radians(-98),0,math.radians(-36)); w.location=(1.55,-.95,.72); camera((0,-7.6,2.9),(0,.2,.55),50,6,(0,-1.0,.6)); return dict(n=1,anim=lambda f:None,bordo=(.3,.6,.3,.6),camp=8,lastra=48)
@ripresa
def vera_soda():
    d=soda.__wrapped__() if hasattr(soda,'__wrapped__') else soda(); via_=[o for o in bpy.data.objects if o.get('nome')=='ventosa']; [bpy.data.objects.remove(o) for o in via_]; B=Banco(); con_ventosa_n(B); B.p.location=(0,0,APP_Z)
    for o in (B.c,B.h):
        for m in o.data.materials: nebbia(m,NEB)
    return d
