
C7B=eval(_v7('CAM7Z','((140,120,326),(33,-27,-14),55,13,(0,-24,0))')); LB27c=[(21.5,-56,5.2,5.2),(60,-57,5.2,5.2),(130,-58.8,5.2,5.2),(188,-60.3,5.2,5.2)]; UI27=132.
C7G=eval(_v7('CAM7G','((118,124,318),(4,-4,-14),52,13,(0,-20,0))'))
C7L=eval(_v7('CAM7L2','((140,120,326),(32,-21,-14),52,13,(0,-24,0))'))
def sez27(cam=None):
    global LB7
    p=LB7; LB7=LB27c
    try: S=sez7(cam or C7B)
    finally: LB7=p
    v=S.F; bpy.data.objects.remove(v.o); S.F=Faccia(S.P,-95,172,-66,92,.16,acqua_tagliata_l('acqua_vista',1.7,(.17,.165,.125),(.48,.465,.385))); S.xb=S.b.dove(UI27,np.interp(UI27,[q[0] for q in LB27c],[q[1] for q in LB27c])); return S
def piena27(S):
    za,zp,zb=zone7(S,S.F); u=S.F.u0+(np.arange(S.F.w)+.5)*S.F.r; return za,zp,np.where(u<UI27,zb,0).astype(np.uint8),u
MATC=matassa27(-62,-72,17.,4.4,2.2,1.4); BASEC=dolce27([tuple(MATC[-7]),tuple(MATC[-1]),(-47,13,-80),(-37,22.5,-60),(-27.5,25.5,-41),(-18.5,20.,-23),(-11.5,11.,-11),(-6.,2.,-4.5)],.6); LBC=lung27(BASEC)
_SA=((-3,-15,-.4),(-1,-35,.5),(1,-50,.9),(3,-62.2,.9)); _SB_=((-1,-15,-.4),(5,-34,.5),(12.5,-51,.9),(20.4,-62.2,.9)); _SC=((-2,-14,-.4),(1,-28,.5),(6,-40,.9),(13,-49.5,.9)); _SD=((-1,-14,-.4),(5,-31,.5),(12,-46,.9),(21.,-57.6,.9))
def nel_pozzo27(a,b,k,oltre=0.):
    C=[tuple(x*(1-k)+y*k for x,y in zip(p,q)) for p,q in zip(a,b)]; P=dolce27([tuple(BASEC[-8]),(-6.,2.,-4.5)]+C+([(34.,-58.6,.9)] if oltre>0 else []),.6); P=P[3:] if False else P; j=int(np.argmin(np.linalg.norm(P-np.array([-6.,2.,-4.5]),axis=1))); P=np.vstack([BASEC,P[j+1:]])
    if oltre<=0: return P
    u=np.arange(36.,176.,.8); v=np.interp(u,[q[0] for q in LB27c],[q[1] for q in LB27c])-2.2; P=np.vstack([P,np.stack([u,v,0*u+.9],1)]); L0=lung27(P[:len(BASEC)])+62.5; return taglia27(P,L0+oltre)
LTC=lung27(nel_pozzo27(_SA,_SA,0.))-LBC-1.6
def molla_c27(): m=Molla27(lung27(MATC),r=1.25,filo=.26,passo=.78,giri=10,k=5,punta=False); m.posa(MATC); return Molla27(330.,r=1.25,filo=.26,passo=.78,giri=10,k=5)
class Manovella27c:
    def __init__(s): s.m=Manovella7(); s.O=s.m.O
    def posa(s,P,q,g,w=(-.2,.75,.65)):
        c,d=posto27(P,q); s.m.posa(c,d,w,g,0.,0.); S_=W0@Matrix.Translation(c)@Matrix.Scale(1.42,4)@Matrix.Translation(-c)@W9i; [setattr(o,'matrix_world',S_@o.matrix_world) for o in s.O]
def gradini27(i,a,b,n,tot): u=va27(i,a,b)*n; k=min(n-1,int(u)); return tot*(k+sm(min(1.,(u-k)*1.35)))/n
@ripresa
def e07_pieno():
    S=sez27(); tappo7(S,S.b,S.xb); za,zp,zb,_=piena27(S); pe=pelo_pozzo(S,-12)
    def anim(f): q=.25*math.sin(f*.3); S.F.mostra(S.F.livello(np.maximum.reduce([za,zp,zb]),-12+q)); pelo_pozzo(S,-12+q,pe)
    return dict(n=40,anim=anim,camp=12,lastra=40,mobili=[S.F.o,pe],mar=.01)
@ripresa
def e07_sonda():
    S=sez27(); tappo7(S,S.b,S.xb); za,zp,zb,_=piena27(S); S.F.mostra(S.F.livello(np.maximum.reduce([za,zp,zb]),-12)); pelo_pozzo(S,-12); M=molla_c27(); N_=Nastro27(1.55,2.6)
    def anim(f):
        i=f/1.25
        if i<17: P=nel_pozzo27(_SA,_SB_,sm(va27(i,1.,11.))-.05*math.sin(math.pi*va27(i,11.,14.)))
        elif i<24: P=nel_pozzo27(_SB_,_SC,h7(i,17.,23.))
        elif i<30: P=nel_pozzo27(_SC,_SD,h7(i,24.,29.5))
        else: P=nel_pozzo27(_SD,_SD,0.,max(.05,gradini27(i,30.5,70.,10,UI27-5.-21.5)))
        M.posa(P,60*math.sin(i*.35)); p,t=posto27(P,M.L-LTC); N_.posa(p,t,(0,.3,1.))
    return dict(n=96.25,anim=anim,camp=8,lastra=36,mobili=M.O+[N_.o],mar=.02)
RO27=24; L27=135
def acqua_lib27():
    S=sez27(); P=S.P; n=math.ceil(L27/PASSO); dom=lambda A,B: (tuple(min(A[i],B[i]) for i in range(3)),tuple(max(A[i],B[i]) for i in range(3))); lo,hi=dom(P(-62,-66,24.5),P(166,-4,-5)); fl=FX.Flusso('e07_lib27',lo,hi,dx=.125,passi=2*n-1,assesta=4,ss=4,flip=.90,nmax=1000000); fl.forma(solido_taglio(P,lambda u,v,d: campo7(S,u,v,d))); fl.riempi(lo,hi,lambda B:(lambda u,v,d:(v<-12)&(u<UI27))(*P.dentro(B))); tb=2*RO27/PASSO; l2,h2=dom(P(UI27-5,-71,8),P(UI27+5,-46,-3)); fl.freno(l2,h2,3000.,-1e6,tb); fl.freno(l2,h2,1.5,tb,1e6); fl.buco(*dom(P(158,-72,8),P(168,-46,-6))); fl.lancia(); za,zp,zb=zone7(S,S.F); os.environ.get('SOLO') or pelli_taglio('e07_lib27',S.F,np.maximum.reduce([za,zp,zb]))
R_ACQUA['e07_lib27']=acqua_lib27
@ripresa
def e07_libera():
    S=sez27(C7L); T=tappo7(S,S.b,S.xb); w=AcquaT('e07_lib27',S.F,S.mp); n=math.ceil(L27/PASSO); M0=[o.location.copy() for o in T]; M=molla_c27(); N_=Nastro27(1.55,2.6); MA=Manovella27c(); q0=float(S.b.q[S.b.k(S.xb)]); za,_,_,u=piena27(S); v=S.F.v0+(np.arange(S.F.h)+.5)*S.F.r; sx=np.where(u<-60,za,0).astype(np.uint8); ip=np.where((u>-18)&(u<10))[0][::8]; il=np.where((u>-60)&(u<-56))[0][::4]; tetto=v[np.where(za[:,il].max(1)>127)[0].max()]
    def liv7(k): A=np.load(FX.D+f'e07_lib27/p{k:04d}.npz')['M']>127; g=lambda J: float(np.median([v[np.where(A[:,j])[0].max()] if A[:,j].any() else -70. for j in J])); h,l=g(ip),g(il); return h if l>tetto-1.2 else min(h,l)
    fondo=UI27-5.-21.5
    def anim(f):
        i=f/1.25; k=min(round(f/PASSO),n-1); w.posa(k,(S.F.livello(sx,liv7(k)),)); av=3.*va27(i,2.,18.)+12*h7(i,20.,28.)-17*sum(.5-.5*math.cos(2*math.pi*va27(i,a,a+20.)) for a in (44.,64.,84.))*2.; P=nel_pozzo27(_SD,_SD,0.,fondo+av); g=900*va27(i,1.,28.)+360*va27(i,44.,104.); M.posa(P,g); p,t=posto27(P,M.L-LTC); N_.posa(p,t,(0,.3,1.)); MA.posa(P,LBC-34+.25*av,g)
        for j,(o,p) in enumerate(zip(T,M0)): t=max(0,(f-RO27-j*.8)/24); s=62*t*t/(t+.4)*2.; q=min(1,(q0+s)/S.b.q[-1]); c,_=S.b.in_(q,-1.6+.9*math.sin(j*2.),2.); o.location=p.lerp(c,min(1,t*4)) if t>0 else p+Vector((.012*math.sin(i*2.4+j),0,.012*math.cos(i*2.1+j)))*(i>2); o.hide_render=bool(q>.985); o.rotation_euler=(j+t*3,j*.7+t*5,j)
    return dict(n=L27,anim=anim,camp=10,lastra=36,mobili=lambda f:[w.F.o,w.w.o,N_.o]+M.O+T+MA.O,bordo=(.0,1,.0,1),mar=.01)
@ripresa
def e07_giu():
    S=sez7(C7G); T=tappo7(S,S.a,XA7); za,zp,zb=zone7(S,S.F); u=S.F.u0+(np.arange(S.F.w)+.5)*S.F.r; ui=float(S.a.C[S.a.k(XA7),0]); prima=np.where(u<ui,za,0).astype(np.uint8); M0=[o.location.copy() for o in T]; q0=float(S.a.q[S.a.k(XA7)]); ma=matassa27(-54,-74,17.,4.4,2.2,1.4); m=Molla27(lung27(ma),r=1.25,filo=.26,passo=.78,giri=10,k=5,punta=False); m.posa(ma); M=Molla27(300.,r=1.25,filo=.26,passo=.78,giri=10,k=5); MA=Manovella27c()
    k0=min(range(len(S.a.C)),key=lambda j: abs(S.a.C[j,1]+4)+abs(S.a.C[j,0]+86)); tub=[(float(x),float(y),.9) for x,y in S.a.C[k0::3]]; P=dolce27([tuple(ma[-7]),tuple(ma[-1]),(-41,13,-80),(-40,26,-62),(-50,35,-47),(-63,40,-34),(-75,41,-21),(-83,37.,-9.5),(-86,29.,-2.5),(-86,18.,.3),(-86,7.,.8)]+tub+[(-14.,-46.6,.9),(-7.,-49.5,.9)],.6); L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; dove=lambda x,y: float(L_[np.argmin(np.hypot(P[:,0]-x,P[:,1]-y)+np.abs(P[:,2])*(P[:,2]<-1)*9)]); l0,l1,l2,l3=dove(-86,31.),dove(-85.3,-21.),dove(ui-3.5,-44.),float(L_[-1]); lm=dove(-86,29.)-46.
    inv=np.interp(u,S.a.C[:,0],S.a.C[:,1])-5.2
    def anim(f):
        i=f/1.25; s=l0+(l1-l0)*h7(i,1.,11.)+38*h7(i,20.,32.)+(l2-l1-38)*h7(i,32.,42.)+2.*va27(i,47.,61.)+(l3-l2-2.)*h7(i,62.,76.)-34*sum(.5-.5*math.cos(2*math.pi*va27(i,a,a+11.)) for a in (78.,89.)); g=720*va27(i,12.5,30.)+1000*va27(i,46.5,62.)+500*va27(i,62.,100.); Q=taglia27(P,s); M.posa(Q,g); con=i>42.4; [setattr(o,'hide_render',not con) for o in MA.O]
        if con: MA.posa(P,lm,g,(-.5,.55,.68))
        lv=27.5-79.*va27(i,62.,80.)**.8; st=np.where((u>ui)&(u<-22),za,0).astype(np.uint8); hs=2.6*math.sin(math.pi*va27(i,62.5,82.))**.7; S.F.mostra(S.F.livello(prima,lv),S.F.livello(zp,-63.+5.4*h7(i,64.,74.)-3.2*h7(i,78.,100.)),(st/255.*np.clip((inv[None,:]+hs-(S.F.v0+(np.arange(S.F.h)+.5)*S.F.r)[:,None])/S.F.r+.5,0,1)).astype(np.float32)*(hs>.1))
        for j,(o,p) in enumerate(zip(T,M0)):
            t=max(0.,(i-62.-j*.55)/12.); s_=q0+60*t*t/(t+.3)*1.6; fine=float(S.a.q[-1]); vib=Vector((.014*math.sin(i*2.4+j),0,.014*math.cos(i*2.1+j)))*(47<i<62)
            if t<=0: o.location=p+vib; o.hide_render=False
            elif s_<fine: c,_=S.a.in_(s_/fine,-1.8+.9*math.sin(j*2.),2.); o.location=p.lerp(c,min(1,t*4))
            else: w_=s_-fine; x=min(-21.5+w_*.55,21.+w_*.12); y=max(-61.6+.5*(j%3),-46.5-.035*w_*w_); q=max(0.,x-21.)/110.; o.location=S.P(x,y,2.+.8*math.sin(j)) if q<=0 else S.b.in_(min(1,q),-2.,2.)[0]; o.hide_render=q>.97
            o.rotation_euler=(j+t*3,j*.7+t*5,j)
    return dict(n=126.25,anim=anim,camp=8,lastra=36,mobili=M.O+MA.O+[S.F.o]+T,mar=.02)
