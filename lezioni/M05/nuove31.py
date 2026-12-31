
@ripresa
def m05_scola():
    S=Serb5(C5X,coperchio=False,chiuso=True); L,gira=scarico_sb(S,0.); uscita_sb(); e,pe=esce5(S.D); S.livello(YC5); S.flusso(0,0,0); H=ManoLevaSB(PS_SB,5.0,'right',True)
    def anim(f):
        g,v,a=tempi_sb(f,(.5,7.,8.5,9.,17.5,19.,27.)); gira(g); H.posa(g,110*v,a,b=(.12,.88,.46),da=(.22,.84,.50),b1=(.10,.92,.38),cm=110.); k=fra1(f,13,80); y=mix(YC5,8.6,1-(1-k)**1.45); S.livello(y); S.v.braccio(S.v.su_acqua(y)); pe(f,sm(fra(f,11,19))*(1-.75*sm(fra(f,62,85)))); S.w.hide_render=bool(y<8.0)
    return dict(n=90,anim=anim,camp=8,lastra=48,mobili=[S.w,e]+L+S.v.B+H.O,mar=.03,fuori_no=('mano','scarico5','palla_gall9','braccio9'))
class Panno31:
    def __init__(s,x0,x1,R_,m,GA=math.pi*.96,L1=3.0,L2=4.4,seme=6):
        rg=np.random.default_rng(seme); s.n,s.k=170,26; f=lambda a,b: cv2.resize(rg.normal(0,1,(a,b)).astype(np.float32),(s.k,s.n),interpolation=cv2.INTER_CUBIC); s.R,s.L1,s.GA,s.x0,s.x1=R_,L1,GA,x0,x1; s.T=L1+GA*R_+L2; s.s_=np.linspace(0,1,s.n)*s.T; s.w=np.linspace(0,1,s.k); s.pi_,s.on=f(14,5),f(34,4)
        s.o=oggetto('panno31',[(0,0,0)]*(s.n*s.k),[(i*s.k+j,(i+1)*s.k+j,(i+1)*s.k+j+1,i*s.k+j+1) for i in range(s.n-1) for j in range(s.k-1)],m); s.o['nome']='straccio'; q=s.o.modifiers.new('s','SOLIDIFY'); q.thickness=.016; q.offset=1.; q=s.o.modifiers.new('l','SUBSURF'); q.levels=q.render_levels=1
    def capo(s,ga,giu=0.):
        t=np.array([0,math.cos(ga),-math.sin(ga)])*(1-giu)+np.array([0,-1.,0])*giu; t/=np.linalg.norm(t); n=np.cross((1.,0,0),t); L=s.T-s.L1-ga*s.R; c=np.array([(s.x0+s.x1)/2,YV5+s.R*math.sin(ga),40+s.R*math.cos(ga)])+t*L; M=np.eye(4); M[:3,:3]=np.c_[(1.,0,0),t,n]; M[:3,3]=c; return M,L
    def posa(s,ga,giu=0.,molla=0.):
        M,L=s.capo(ga,giu); t,n=M[1:3,1][::-1],M[1:3,2][::-1]; P=np.zeros((s.n,s.k,3)); R_=s.R
        for i,q in enumerate(s.s_):
            if q<s.L1: a=0.; giu_=s.L1-q; z,y=R_+.10,-giu_; nz,ny=1.,0.; l=giu_
            elif q<s.L1+ga*R_: a=(q-s.L1)/R_; l=0.; z,y=R_*math.cos(a),R_*math.sin(a); nz,ny=math.cos(a),math.sin(a)
            else: a=ga; l=q-s.L1-ga*R_; z,y=R_*math.cos(a)+t[0]*l,R_*math.sin(a)+t[1]*l; b=.35*molla*math.sin(math.pi*min(1,l/max(.1,L))); z+=n[0]*b; y+=n[1]*b; nz,ny=n
            dv=1.+.10*l if q<s.L1 else 1.+.045*l*(1 if giu<.5 else 2.2); ap=1.05*math.exp(-(math.atan2(math.sin(a+.25),math.cos(a+.25))/.75)**2) if l==0 else .55 if q<s.L1 else .10+.35*giu; xs=s.x0+(s.x1-ap-s.x0)*s.w; c=(xs-xs.mean())/dv+xs.mean(); st=max(0.,1-(L-l)/2.2) if q>s.L1+ga*R_ and giu<.98 else 0.; st*=1-giu
            c=c.mean()+(c-c.mean())*(1-.34*st); ru=.080*s.pi_[i]*(1.5 if l else 1.)+.030*s.on[i]+.05*np.abs(np.sin(c*4.2+a*1.3+s.pi_[i]*1.2))+.16*st*np.cos((s.w-.5)*2*math.pi*2.2); P[i]=np.c_[c,YV5+y+ru*ny,40+z+ru*nz]
        V=P.reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
C31A=eval(_evm('CAM31A','((-77,108.6,90),(-60.0,98.3,42),55,13,(-58,96,42))'))
@ripresa
def m05_avvolge():
    _senza_mani5n(0.); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome') in ('flessibile5','dado_flex5','guarn_flex5')]; cam_cm(*C31A); da=next(o for o in bpy.data.objects if o.get('nome')=='dado_carico' and o.type=='MESH' and not o.hide_render); m=calcare5n(da); crosta5n(-56.35,-55.02,1.30,2.15,m); crosta5n(-58.95,-58.3,.95,1.22,m,9)
    D31=Panno31(-58.85,-55.70,1.80,bagnato5n()); D31.posa(.05); H=Man5('right'); GO=np.array([-26.,9.,15.]); Dd=np.array([.88,-.42,.12]); Dd/=np.linalg.norm(Dd)
    ct=dict(t=(np.array([-.35,-1.15,-.16]),np.array([0,0,1.])),i=(np.array([.55,-1.05,.16]),np.array([0,0,-1.])),m=(np.array([.45,.35,.20]),np.array([0,0,-1.]))); sd=lambda Q: scatola5((0,-3.2,0),(1.45,3.3,.12))(Q)
    z,T=memo5('avvolge31',lambda: H.prendi(ct,palmo5(H,Dd,np.array([0,-.15,-1.])/math.hypot(1,.15),np.array([-3.4,1.4,2.3])),sd,go=GO,dice='avvolge31',tt=1.1,fermo=.006,storta=.15))
    def anim(f):
        i=f/1.25; k=sm(fra1(i,3.,33.)); ga=.05+(D31.GA-.05)*k; g=sm(fra1(i,34.,38.)); D31.posa(ga,g*.9,(1-k)*.5+.2*k); M,L=D31.capo(ga); a=sm(fra1(i,34.,36.5)); v=fra1(i,36.,47.)**1.25; w=np.array([-26.,10.,8.])*v; M=M.copy(); M[:3,3]+=w+np.array([-.4,.0,-.3])*a; G=GO*(1.)+np.array([0,-3.*k,-4.*k]); [setattr(o,'hide_render',v>.99) for o in H.O]
        H.posa(z*(1-a)+(z+APRE5*.8)*a,M@T,M[:3,3]+G+w*.5)
    return dict(n=int(50*1.25),anim=anim,camp=12,lastra=64,mobili=[D31.o]+H.O,mar=.03,fuori_no=('straccio','mano'))
