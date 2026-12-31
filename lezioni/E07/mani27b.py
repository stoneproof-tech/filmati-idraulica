
MAT27=matassa27(-56,44,15.,4.4,-.628-4.4*2*math.pi+2*math.pi*5+.628-.0,1.1); MAT27[:,0]=-112.-MAT27[:,0]
ARCO27=dolce27([tuple(MAT27[-7]),tuple(MAT27[-1]),(-72.,9.,60.),(-73.,27.,78.),(-69.,42.5,90.5),(-61.8,47.2,94.4),(-55.,40.4,93.),(-46.,28.45,90.2),(-36.,15.15,87.2),(-25.6,1.35,84.),(-20.6,-10.,82.6),(-16.,-26.,82.),(-11.,-46.,81.),(-6.,-69.,80.)],.5)
_u27=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ARCO27,axis=0),axis=1))]; LR27=float(_u27[np.argmin(np.where(_u27>60,np.hypot(ARCO27[:,0]+25.6,ARCO27[:,1]-1.35),99))]); LB27=float(_u27[-1])
LV27=float(_u27[np.argmin(np.where(_u27>60,np.abs(ARCO27[:,1]+34),99))]); VISTA27=taglia27(ARCO27,LV27)
def scena_molla27(cam,acqua_a=-15.):
    Z=cortile27(cam,aperto=True,acqua_a=acqua_a,recinto=False); T=transenna(); [bpy.data.objects.remove(T[k]) for k in (3,6,7)]; torcia_luce((24,120,150),(0,-15,78) if acqua_a>-40 else (0,-45,78),90 if acqua_a>-40 else 150); m=Molla27(lung27(MAT27),punta=False); m.posa(MAT27); M=Molla27(LV27+1.,punta=False); return Z,m,M
def scorre27(M,tip,giro=0.):
    P=VISTA27 if tip>=LV27 else taglia27(ARCO27,tip); k=(tip-lung27(P)); M.posa(P,giro-360.*k/M.p); return P
rosso27=lambda: mat('nastro_r27',c=(.62,.035,.03),r=.32,coat=.3)[0]
class Nastro27:
    def __init__(s,r=1.05,h=2.0): s.r,s.h=r,h; n=40; s.n=n; s.o=oggetto('nastro27',[(0,0,0)]*(4*n),[(4*i+a,4*i+b,4*i+4+b,4*i+4+a) for i in range(n-1) for a,b in ((0,1),(1,3),(3,2),(2,0))],rosso27(),True); s.o['nome']='nastro7'
    def posa(s,p,t,w,a0=0.,a1=360.):
        t=np.array(t,float); t/=np.linalg.norm(t); w=np.array(w,float); w=w-t*(w@t); w/=np.linalg.norm(w); v=np.cross(t,w); a=np.radians(np.linspace(a0,a1,s.n)); d=np.cos(a)[:,None]*w+np.sin(a)[:,None]*v; p=np.array(p,float); scrivi27(s.o,np.stack([p+d*r+t*h for r in (s.r,s.r+.05) for h in (-s.h/2,s.h/2)],1)); s.o.hide_render=a1-a0<4
class Striscia27:
    def __init__(s,L=9.,h=2.,r=1.07): s.L,s.h,s.r=L,h,r; n=46; s.n=n; s.o=oggetto('nastro27',[(0,0,0)]*(2*n),[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],rosso27(),True); s.o['nome']='nastro7'
    def posa(s,p,t,n,k):
        t=np.array(t,float); t/=np.linalg.norm(t); n=np.array(n,float); n=n-t*(n@t); n/=np.linalg.norm(n); v=np.cross(t,n); c=np.array(p,float); u=np.linspace(-s.L/2,s.L/2,s.n); w=k*s.L/2; a=np.clip(np.abs(u),0,w)/s.r; e=np.maximum(np.abs(u)-w,0.); g=np.sign(u)
        X=(-np.cos(a)*s.r+np.sin(a)*e)[:,None]*n+(g*(np.sin(a)*s.r+np.cos(a)*e))[:,None]*v+np.array([0,-1.,0])*(.018*e*e)[:,None]; r=1.+.05*(g>0); scrivi27(s.o,np.stack([c+X*r[:,None]+t*h for h in (-s.h/2,s.h/2)],1))
def rotolo_n27(): O=[torn9('nastro7',[(1.25,-.95),(2.7,-.95),(2.7,.95),(1.25,.95)],rosso27()),torn9('nastro7',[(1.05,-.97),(1.3,-.97),(1.3,.97),(1.05,.97)],mat('cartone_n27',c=(.50,.38,.24),r=.9)[0])]; [o.__setitem__('nome','nastro7') for o in O]; return O
ELS27,ELD27=Vector((-.70,.44,-.56)),Vector((-.62,.12,.78)); VIA27=Vector((-35,4,49))
CN27=eval(_v7('CAM7N','((-90,104,176),(-40,18,87),56,10,(-28,6,86))')); NA27=LR27-5.
@ripresa
def e07_nastro():
    Z,m,M=scena_molla27(CN27); T=Nastro27(); St=Striscia27(); L,D=Mano27('left'),Mano27('right'); PZ=dict(r=.12,indice=(30,0,30,12),medio=(38,0,36,16),zb=.5); pr,tr=posto27(ARCO27,NA27); cg,tg=posto27(ARCO27,NA27-3.6); vn=(ELD27-tr*ELD27.dot(tr)).normalized(); print('nastro: bordo a',round(LR27),'fondo a',round(LB27),flush=True)
    tip=lambda i: LR27+8+(LB27-LR27-8)*va27(i,1.,14.)+61.*va27(i,48.,75.)
    def corsa(i,a,T_,amp,fase): k=((i-a)/T_+fase)%1.; return (amp*(k/.5-.5),1.) if k<.5 else (amp*(.5-sm((k-.5)/.5)),1-.55*math.sin(math.pi*(k-.5)/.5))
    def su_molla(H,s_,st,el,via=0.): c,t=posto27(ARCO27,s_); tira27(H,c+VIA27*via,t,None,.98,st,el,42.,56.)
    def porta(via): D.pizzico=PZ; tira27(D,pr+vn*1.5+VIA27*via+Vector((0,6,0))*math.sin(math.pi*via)*.5,tr,vn,0.,1.,ELD27,42.,56.)
    def stringe(gr,st=1.): D.pizzico=None; e=Matrix.Rotation(math.radians(gr),3,tg)@ELD27; tira27(D,cg,tg,None,.98,st,e,42.,56.)
    def anim(f):
        i=f/1.25; s=tip(i); scorre27(M,s)
        o1,s1=corsa(i,1.,8.,20.,.0) if 1<i<14 else ((-10.,1.) if i<=1 else (0.,1.)); o2,s2=corsa(i,1.,8.,20.,.5) if 1<i<14 else ((0.,1.) if i<=1 else (0.,1.))
        if i>=48: o1,s1=corsa(i,48.,9.,10.2,.25); o2,s2=corsa(i,48.,9.,10.2,.75)
        su_molla(L,LR27-37+o1,s1,ELS27); D.pizzico=None; q2=LR27-18+o2; mano=True
        if i<16. or i>43.: su_molla(D,q2,s2,ELD27)
        elif i<20.6: su_molla(D,LR27-18,1-.75*h7(i,16.,17.2),ELD27,va27(i,16.8,20.4)**1.6); mano=i<20.4
        elif i<25.6: porta((1-va27(i,21.,25.4))**1.6); mano=i>21.
        elif i<29.: porta(0.); A_=dati27(D); stringe(0.); fra27(D,A_,dati27(D),h7(i,25.6,29.))
        elif i<35.: stringe(22*math.sin(va27(i,29.,35.)*2*math.pi))
        elif i<=43.: a,b=h7(i,35.,37.2),h7(i,37.2,41.5); c0,c1=NA27-3.6,LR27-18; D.pizzico=None; c,t=posto27(ARCO27,mix(c0,c1,b)); tira27(D,c+vn*3.2*math.sin(math.pi*max(0.,min(1.,.5*a+.5*b))),t,None,.98,1-.7*(a-h7(i,41.,43.)),ELD27,42.,56.)
        vede27(D,mano); St.o.hide_render=not 21.<i<29.2; v_=(1-va27(i,21.,25.4))**1.6 if i<25.6 else 0.
        if 21.<i<29.3: St.posa(pr+VIA27*v_+Vector((0,6,0))*math.sin(math.pi*v_)*.5,tr,-vn,h7(i,25.8,29.))
        p,t=posto27(ARCO27,min(s-(LB27-NA27),LV27-2)); T.posa(p,t,vn,0.,360.); T.o.hide_render=i<29. or s-(LB27-NA27)>LV27-2
    return dict(n=95,anim=anim,camp=8,lastra=48,mobili=[M.o,T.o,St.o]+L.O+D.O,mar=.03,fuori_no=('mano','nastro7'))
# ---------- la manovella ----------
CM27=eval(_v7('CAM7M','((-96,116,176),(-47,29,89),54,11,(-46,30,91))'))
def manovella27(vuoto=False):
    Z,m,M=scena_molla27(CM27,-69.6 if vuoto else -15.); MA=Manovella7(); L,D=Mano27('left'),Mano27('right'); w0=Vector((-.081,-.262,.959)); s0,s1=LR27-15.,LR27-49.; av=lambda i: 6.*va27(i,50,90)-15.*va27(i,94,118); gr=lambda i: 900*va27(i,50.5,90)+540*va27(i,94,118)
    ST=[(4,9,75,1),(11,16,75,1),(26,31,-75,0),(33,38,-75,0)]; PV=dict(r=.40,indice=(16,0,20,8),medio=(30,0,36,18),zb=.5); elV=Vector((-.45,-.02,.89))
    def vite(i): return sum(q*h7(i,a,b) for a,b,q,_ in ST),(.15*75/360)*(h7(i,4,9)+h7(i,11,16)-h7(i,26,31)-h7(i,33,38))
    def su_molla(s_,st): c,t=posto27(ARCO27,s_); tira27(L,c,t,None,.98,st,ELS27,42.,56.)
    def anim(f):
        i=f/1.25; a_=av(i); x=mix(s0,s1,h7(i,17.5,25))+a_; c,d=posto27(ARCO27,x); g=gr(i); vg,vf=vite(i); MV,V=MA.posa(c,d,w0,g,vg,vf); scorre27(M,LB27+40+a_,g); M3=MV.to_3x3()

        k=((i-50.5)/13.)%1.; v=1. if i<92 else -1.; sp=(5.5*(k/.6-.5) if k<.6 else 5.5*(.5-sm((k-.6)/.4)))*v if i>50.5 else -2.7*0; st=(1. if k<.6 else 1-.5*math.sin(math.pi*(k-.6)/.4)) if i>50.5 else 1.
        if i<38.4: su_molla(s1-14.,1.)
        elif i<48.: su_molla(s1-14.,1-.7*h7(i,38.4,39.4)); A_=dati27(L); su_molla(LR27-13.,.3); B_=dati27(L); e=h7(i,39.,45.6); fra27(L,A_,B_,e,(-4,10,-18)) if e<1 else su_molla(LR27-13.,.3+.7*h7(i,45.6,47.4))
        else: su_molla(LR27-13.+sp,st)

        im=MV@Vector((0,-6.2,-12.)); vi=V@Vector((4.3,0,0)); w_=(M3@Vector((1,0,0))).normalized(); a1,b1=h7(i,0,3.6),h7(i,39.6,44)
        def dita_v(): D.pizzico=PV; ab=sum(-q*h7(i,b+.3,n) for (a,b,q,_),n in zip(ST,(10.8,16.1,32.8,38.1)) if n in (10.8,32.8)); an=vg+ab-37; as_=Matrix.Rotation(math.radians(an),3,w_)@(M3@Vector((0,0,1))); ap=min(1.,1-h7(i,2.6,3.9)+h7(i,9.1,9.6)-h7(i,10.4,10.9)+h7(i,31.1,31.6)-h7(i,32.4,32.9)+h7(i,38.1,39)); p=vi+(w_*4+Vector((-2,1,4)))*(1-a1+b1)+w_*.9*ap; tira27(D,p,as_,w_,0.,1-.6*ap,elV,44.,58.)
        def pugno_v(): D.pizzico=None; D.pz=None; t=(w_*3+Vector((-3,2,3)))*(h7(i,0,1.6) if i<4 else 1-h7(i,42.6,45)); tira27(D,im+t,d,None,1.36,1.-.6*(h7(i,0,1.2) if i<4 else 1-h7(i,43.9,45.6)),ELD27,44.,56.)
        if i<=.5 or i>=44.4: pugno_v()
        elif i<3.7: pugno_v(); A_=dati27(D); dita_v(); fra27(D,A_,dati27(D),h7(i,.5,3.7),(-3,4,5))
        elif i<=40.4: dita_v()
        else: dita_v(); A_=dati27(D); pugno_v(); fra27(D,A_,dati27(D),h7(i,40.4,44.4),(-3,4,5))
    return dict(n=148.75,anim=anim,camp=10,lastra=60,mobili=[M.o]+MA.O+L.O+D.O,mar=.03,fuori_no=('mano','manovella7'))
@ripresa
def e07_manovella(): return dict(manovella27(),n=113.75)

_AF27=dolce27([tuple(MAT27[-7]),tuple(MAT27[-1]),(-70.5,10.5,51.),(-69.,21.5,59.5),(-69.5,33.5,75.),(-67.5,43.5,88.5),(-61.6,47.6,94.4),(-55.,40.4,93.),(-46.,28.45,90.2),(-36.,15.15,87.2),(-25.6,1.35,84.),(-20.6,-10.,82.6),(-16.,-26.,82.),(-10.,-44.,85.),(-3.,-57.,93.),(1.,-60.5,104.),(2.,-61.5,118.)],.5); _uf27=np.r_[0,np.cumsum(np.linalg.norm(np.diff(_AF27,axis=0),axis=1))]
FUORI27=dict(ARCO27=_AF27,LR27=float(_uf27[np.argmin(np.where(_uf27>60,np.hypot(_AF27[:,0]+25.6,_AF27[:,1]-1.35),99))]),LB27=float(_uf27[-1]),LV27=float(_uf27[-1]),VISTA27=_AF27)
def con27(V,fa,*a,**k):
    g=globals(); p={q:g[q] for q in V}; g.update(V)
    try: return fa(*a,**k)
    finally: g.update(p)
@ripresa
def e07_fuori():
    d=con27(FUORI27,manovella27,True); sacco_fila4(); sa=bpy.data.objects.get('sacco_f') or [o for o in bpy.data.objects if o.name.startswith('sacco_f')][0]; sa.matrix_world=W0@Matrix.Translation((-56,.75,44))@Matrix.Diagonal((1.62,.62,1.62,1)); [o.__setitem__('nome','sacco7') for o in sa.children]; an=d['anim']
    return dict(d,n=31.25,anim=lambda f: con27(FUORI27,an,f+94*1.25))
