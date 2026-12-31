













import json as _js31
G31=globals(); K31='/home/claude/corso/lezioni/'
exec(compile(open(K31+'comuni/dita.py').read(),'dita.py','exec'),G31)
def pezzo31(file,da,a=None):
    s=open(K31+file).read(); p=s.index(da); return compile(s[p:s.index(a,p) if a else len(s)],K31+file,'exec')
_ev27=os.environ.get; _cv27=lambda k,s: eval(_ev27(k,s)); va27=lambda i,a,b: sm(min(1.,max(0.,(i-a)/(b-a))))
exec(pezzo31('E08/mani27.py','# >>> MANI','# <<< MANI'),G31)
exec(pezzo31('E08/mani27b.py','class Torcia27:','YT27='),G31)
PRE27=os.environ.get('PRE31',K31+'E01/prese31.json'); PRESE10='/tmp/prese31_dita.json'
_O4=dict(G31); exec(compile(open(K31+'O04/mani18.py').read(),'mani18.py','exec'),_O4); Pugno18=_O4['Pugno18']
def fila31(*P):
    from scipy.interpolate import PchipInterpolator as Q; x,y=zip(*P); q=Q(x,y); return lambda i: float(q(min(x[-1],max(x[0],i))))
def vede31(O,si): [setattr(o,'hide_render',not si) for o in O]
# ---------- A2. I CAPELLI: la sinistra tiene la torcia accesa, la destra scende con la pinza fra le sbarre, stringe e tira su
def mano_torcia31(L,c,as_,si=True,go=(-30,5.,9.)):
    c,as_=np.array(c,float),np.array(as_,float)
    if not hasattr(L,'_to'): L._to=L.pugno(c,as_,np.cross(a27(-.80,-.05,.60),as_),1.45); L._c,L._a=c.copy(),as_.copy()
    v=np.cross(L._a,as_); X=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); M=np.eye(4); M[:3,:3]=np.eye(3)+X+X@X/(1+float(L._a@as_)); M[:3,3]=c-M[:3,:3]@L._c; si and L.posa(L._to[0],M@L._to[1],c+a27(*go)); vede31(L.O,si)
class Pinza31:
    def __init__(s):
        s.A,s.c=attrezzo('pinza_becchi'); s.O=[o for o in s.A.oggetti('a.pinza_becchi') if o.type=='MESH']; s.c.matrix_basis=W0; bpy.context.view_layer.update(); s.M0=[o.matrix_world.copy() for o in s.O]; s.v=[-1,-1,-1,1,1,1]+[0]*(len(s.O)-6)
        for o in s.O: o['nome']='pinza'
    def posa(s,M,apre=0.):
        for o,m,v in zip(s.O,s.M0,s.v): R=Matrix.Translation((0,6.2,0))@Matrix.Rotation(math.radians(apre*v),4,'Z')@Matrix.Translation((0,-6.2,0)); o.matrix_world=W0@M@R@W9i@m
C_CAP31=((-15,126,85),(-.5,80.8,25.5),56,6,(0,74,26))
@ripresa
def e01_capelli():
    Z=bagno_e01(_cv27('CAM31',repr(C_CAP31))); Z.mostra('piletta.capelli',False); T=Torcia27(30,.07); P=Pinza31(); L=Man10('left'); R=Pugno18('right',2.0); H_,_=ciocca9(); M_=melma_vera()
    G=[zolla(rx,ry,rz,40+i,sudd=4) for i,(rx,ry,rz) in enumerate(((.040,.060,.036),(.052,.085,.045),(.036,.055,.034),(.046,.075,.040),(.030,.060,.028)))]; PZ=[(.05,-2.3,.05),(-.12,-4.6,.10),(.12,-7.0,-.06),(-.05,-9.4,.08),(.06,-11.8,0)]; [o.__setitem__('nome','piletta.capelli') for q in G for o in (q,*q.children)]
    Q1=Matrix.Rotation(math.radians(-11),4,'Z')@Matrix.Rotation(math.radians(14),4,'X')@Matrix.Rotation(math.radians(78),4,'Y'); k=lambda *p: Q1.to_3x3()@Vector(p)
    su=fila31((0,0),(20,0),(26,1.6),(38,7.8),(50,18.),(56,28.),(62,52.),(64,58.)); GI=Vector((-.33,70.9,26.73))
    def anim(f):
        i=f/1.25; h=su(i); s=h/37.; g=va27(i,4.,16.); ch=va27(i,16.2,19.6)
        pc=Vector((.1+.5*math.sin(min(s,1)*7)*min(s,1),73.75+h+.85*(1-va27(i,16.2,20.5)),26.2+s*7)); d=(Vector((0,72.4,26.))-pc).normalized().lerp(Vector((.05*math.sin(i*.5),-1,.10)),va27(h,12.,20.)) if h>2 else Vector((0,-1,0)).lerp((Vector((0,72.4,26.))-pc).normalized(),va27(h,.8,2.)); H_.matrix_world=W0@Matrix.Translation(pc)@Vector((0,-1,0)).rotation_difference(d).to_matrix().to_4x4()@W9i; H_.hide_render=bool(i>62.4)
        for o,(x_,y_,z_) in zip(G,PZ): o.matrix_world=H_.matrix_world@Matrix.Translation((x_*.1,-z_*.1,y_*.1)); o.hide_render=bool(pc.y+y_<73.0 or i>62.4)
        po=GI+k(0,(1-va27(i,9.,16.))*7.,0)+Vector(((1-g)*15,(1-g)*19,(1-g)*4))+Vector((pc.x-.1,h,s*7)); P.posa(Matrix.Translation(po)@Q1,2.6*(1-ch)*va27(i,10.,15.)); R.tiene(po+k(0,12.8,0),k(0,1,0),(0,-.1,-1),(.84,.60,.42),lungo=120.); vede31(P.O+[R.H.mo],3.9<i<62.4)
        v=1-va27(i,.6,8.)+va27(i,56.5,62.6); t=.25*math.sin(i*.27)*va27(i,8.,14.); c,as_=T.posa((-11.-17*v+t,86.+6*v,31.+9*v),(.1+.3*t-6*v,72.4,26.5),(260. if getattr(__import__('builtins'),'VESTI_MANO',None) else 40.)*va27(i,2.,8.)*(1-va27(i,57.,61.))); vede31(T.O,.7<i<62.5); mano_torcia31(L,tuple(c-as_*2.4),tuple(as_),.7<i<62.5)
    return dict(n=80,anim=anim,camp=10,lastra=48,mobili=P.O+[H_]+G+T.O+[R.H.mo]+L.O,mar=.03,fuori_no=('mano','pinza','torcia'))
# ---------- A3. IL PANNO CON L'ACETO: due mani lo portano, la sinistra tiene un capo contro il metallo, la destra lo gira intorno alla riga e lo stringe
class Panno31:
    def __init__(s,R=3.84,T0=168.,giro=356.,H=6.6,y=44.7,c=(.011,.060,.150)):
        s.R,s.T0,s.L,s.y=R,T0,R*math.radians(giro),y; s.f=f=Fascia(R=R,L=s.L,H=H,nome='panno',ns=190,nh=54,seme=5); s.o=f.o; m,n=mat('panno31',c=c,r=.50,coat=.10); g=n('ShaderNodeTexCoord').outputs['UV']; v1=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':150.}); t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':16.,'Detail':6.}); b1=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.30,'Distance':.020}); b=n('ShaderNodeBump',{'Height':v1.outputs[0],'Strength':.55,'Distance':.007,'Normal':b1.outputs[0]}); n.su('Normal',b.outputs[0]); s.o.data.materials.clear(); s.o.data.materials.append(m); q=s.o.modifiers['s']; q.thickness=.26*K; q.offset=1.
        S=np.linspace(0,s.L,f.ns); cre=lambda N,w: (1-np.abs(N)/w).clip(0,1)**1.4; A1,A2,A3=[np.array([[g_(x,z) for z in f.Q] for x in S]) for g_ in (lambda x,z: rum(x*.10+3.1,z*.34+.045*x,1.7,2),lambda x,z: rum(x*.19-z*.22+9.,z*.40+x*.06,4.4,2),lambda x,z: rum(x*.9,z*1.1,7.7,3))]
        s.pie=.30*cre(A1,.24)+.20*cre(A2,.17)+.05*np.abs(A3)
        s.bo=np.array([[.30*rum(x*.32+5*k,k*3.3,2.2,3)+.10*rum(x*1.1,k*7.1,5.,2) for k in (0,1)] for x in S])
    def posa(s,tc,ro,d=(0,0,0),stretto=0.):
        f=s.f; q=np.linspace(0,s.L,f.ns); R=s.R-.10*stretto; a0,ac=math.radians(s.T0),math.radians(tc); sc=R*(a0-ac); lib=q>sc; an=np.where(lib,ac-(q-sc)/ro,a0-q/R); r=np.where(lib,ro,R); cx=np.where(lib,(R-ro)*math.cos(ac),0.); cz=np.where(lib,(R-ro)*math.sin(ac),0.); u=np.clip((q-sc)/s.L,0,1)
        g=s.pie*(1.+.25*stretto-.35*u[:,None]); X=cx[:,None]+(r[:,None]+g)*np.cos(an)[:,None]; Z_=cz[:,None]+(r[:,None]+g)*np.sin(an)[:,None]; w=(f.Q/f.H+.5)[None]; Y=s.y+f.Q[None]*(1-.05*stretto)+s.bo[:,:1]*(1-w)+s.bo[:,1:]*w-1.1*(u**1.5)[:,None]
        C=np.stack([X+d[0],-(Z_+26+d[2]),Y+d[1]],2)*K; f.o.data.vertices.foreach_set('co',C.reshape(-1,3).astype(np.float32).ravel()); f.o.data.update()
class Gocce31:
    def __init__(s,L,nome='goccia'): s.L=L; s.o=[goccia_mesh(nome) for _ in L]
    def posa(s,i,giu=0.,sposta=None):
        for o,(x,y,z,t,r) in zip(s.o,s.L):
            w=(i-t)*1.25/24.; g=sm(min(1.,max(0.,(i-t+3.)/3.))); p=np.array([x,y,z],float)+(0 if sposta is None or w>0 else np.array(sposta(i),float)); y_=p[1]-(490*w*w if w>0 else 0.); o.location=v3(p[0],y_-r*.9*g,p[2]); o.scale=(r*g*K,r*g*K,r*g*K*(1.15 if w<=0 else 1.+min(.5,w*3))); o.hide_render=bool(g<.05 or y_<giu)
def pugno31(m,r,verso=(1,0,0),asse=(0,1,0),**k): g,T=m.pugno((0,0,0),asse,verso,r,**k); return g,T
def fra31(A,B,k): return A[0]*(1-k)+B[0]*k,slerpT(A[1],B[1],k)
@ripresa
def e01_panno():
    Z=bagno_e01(C_SIF); P=Panno31(); R_,L_=Man10('right'),Man10('left'); y=P.y; A0,A1=pugno31(R_,8.6),pugno31(R_,4.30)
    ct=lambda g,h: (a27(math.cos(math.radians(g))*4.2,h,math.sin(math.radians(g))*4.2),a27(-math.cos(math.radians(g)),0,-math.sin(math.radians(g)))); g_=A1[0].copy(); g_[16:21]=(24,16,-10,22,24); A1=memo27('panno_d',lambda: R_.prendi(dict(t=ct(98,1.6),i=ct(-88,3.),m=ct(-96,1.),a=ct(-94,-1.),p=ct(-84,-2.9)),A1[1],tronco_((0,0,0),(0,1,0),4.2,-3.4,3.6),go=(np.linalg.inv(rot((0,1,0),50))@a27(33,-8,7,1))[:3],g0=g_,dice='panno_d',tt=.8,fermo=.02,storta=.2,prove=4))
    n_=lambda g,h,r=P.R+.36: a27(math.cos(math.radians(g))*r,h,26+math.sin(math.radians(g))*r); q_=lambda g,h: (n_(g,h),(26-n_(g,h))*a27(0,0,1)+n_(g,h)*a27(-1,0,0)); sd=unione_(tronco_((0,0,26),(0,1,0),P.R+.36,y-3.3,y+3.4),tronco_((0,0,26),(0,1,0),3.5,40.2,56.))
    QL=presa27(L_,'panno_s3',dict(i=q_(139,46.3),m=q_(158,46.8),t=q_(97,43.6)),(.42,.80,-.42),(.62,.0,-.60),(-6.6,40.5,32.6),sd,(-26,18,52),storta=.25,g0=np.array([-12,60,56,20, -5,48,70,16, -6,56,54,32, -6,60,56,36, -34,14,4,6,-6],float),prove=5)
    D=lambda i: a27(9.,-16.,27.)*(1-va27(i,-.6,8.))
    G=Gocce31([(1.5,41.2,30.2,3.2,.30),(4.6,41.,28.6,6.4,.32),(-.6,41.1,30.1,10.2,.30),(2.4,41.1,29.6,18.,.44),(.3,41.1,30.2,19.4,.42)])
    def anim(f):
        i=f/1.25; d=D(i); k=va27(i,8.,15.6); st=va27(i,16.4,18.)*(1-va27(i,21.,23.)); tc=95-282*k; ro=P.R+(9.-P.R)*(1-k)**1.2; P.posa(tc,ro,d,st); P.o.hide_render=bool(i<.6)
        c=a27((P.R-ro)*math.cos(math.radians(tc)),y-.4,26+(P.R-ro)*math.sin(math.radians(tc)))+d; h=2-52*k; r=ro+.46-.12*st; w=min(1.,max(0.,(8.6-r)/4.3)); g,T=fra31(A0,A1,w); o=va27(i,21.,22.8); v=va27(i,21.6,25.); u=va27(i,23.4,28.); g=g+APRE10*1.2*o; M=tra(*(c+a27(11*v+16*u,-9*u,-1.*v+12*u)))@rot((0,1,0),-h)
        si=.6<i<27.6; si and R_.posa(g,M@T,c+a27(20+13*k+11*v+18*u,-14+6*k-14*u,28-21*k+14*u)); vede31(R_.O,si)
        q=va_con27(QL,tra(*d),QL[2]+d); q=q if i<21 else esce27(L_,q,i,21.,28.,(-14,-16,18),L=(-.80,-.25,.55),R=3.); mano27(L_,q,si); G.posa(i,20.,D)
    return dict(n=36,anim=anim,camp=8,lastra=44,mobili=[P.o]+R_.O+L_.O+G.o,mar=.03,fuori_no=('panno','mano','goccia'))
# ---------- A4. I GUANTI E GLI OCCHIALI: è e04_guanti, con i guanti da lavoro di questa lezione (corti, scuri, con il bordo) al posto di quelli gialli di gomma
def lez31(l):
    k='_lez31_'+l
    if k not in G31: d={a:b for a,b in G31.items() if not a.startswith('_lez31_')}; r=type('R_',(dict,),{'__missing__':lambda s_,k_: R[k_]})(); d['R']=r; d['ripresa']=lambda f: (r.__setitem__(f.__name__,f),f)[1]; p=K31+l+'/riprese.py'; exec(compile(open(p).read(),p,'exec'),d); G31[k]=d
    return G31[k]
def guanto31(Mano4):
    class Mano31(Mano4):
        REL=(.12,.34,.59,.80,.835,.89,.95,.988,1.); RAG=(1.01,.965,.985,1.03,1.11,1.115,1.115,1.05,.93)
        def _giri4(s,c,d,q_):
            v=min(1.,max(0.,(s.cuff-4.6)/9.)); cu=1.3+3.6*v; gr=1-v; ax=np.array([0,1.,0]); th=np.linspace(0,2*math.pi,len(d),endpoint=False); pel=lambda q: float(np.interp(q,(0,3,6,8,10,12.6,16.4,21.,27.),(.90,.88,.88,.905,.955,1.03,1.12,1.21,1.27)))
            lung=[cu*k for k in s.REL]+[cu+.05,(cu+22.5)/2,22.5,22.6,24.4,27.,80.]; gon=[g*(1+gr*(.075*(k%2)+.05*(k>3))) for k,g in enumerate(s.RAG)]+[pel(cu),pel(lung[10]),pel(22.5),1.37,1.47,1.41,1.75]; p_=c.copy(); u0=0.; C,D_,L=[],[],[]
            for k,(q,g) in enumerate(zip(lung,gon)):
                h=0. if q_ is None else min(1.,max(0.,(q-1.)/s.lb)); v_=ax*(1-h)+(q_*h if q_ is not None else 0); v_=v_/np.linalg.norm(v_); p_=p_+v_*(q-u0); u0=q
                if k<9: w=.010+.030*gr; on=1+w*np.sin(3*th+q*1.9)+.6*w*np.sin(5*th-q*2.7+1.)
                elif k<12: on=s._forma4(q)
                else: on=1+.040*np.sin(3*th+q*1.9)+.026*np.sin(5*th-q*2.7+1.)+.014*np.sin(9*th+q)
                w3=np.cross(ax,v_); X=np.array([[0,-w3[2],w3[1]],[w3[2],0,-w3[0]],[-w3[1],w3[0],0]]); dd=(d*g*on[:,None])@(np.eye(3)+X+X@X/(1+max(-.9,ax@v_))).T; L.append(p_+dd); C.append(p_.copy()); D_.append(dd); k==8 and setattr(s,'_bo4',(p_.copy(),v_.copy()))
            return L,np.array(C),np.array(D_),np.array(lung)
        def materiali4(s):
            O=super().materiali4(); me=s.mo.data; n=len(s.S.V); m=len(s.orlo); f=lambda nm,v: (me.attributes.get(nm) or me.attributes.new(nm,'FLOAT','POINT')).data.foreach_set('value',np.asarray(v,np.float32)); vs=getattr(__import__('builtins'),'VESTI_MANO',None)
            f('manica',np.zeros(len(me.vertices))); f('manica_v',np.r_[np.zeros(n),np.repeat([.2]*4+[.5]*5+[1.]*(s.anelli-9),m)]); f('giro_v',np.r_[np.zeros(n),np.tile(np.abs(s.fi4)/math.pi,s.anelli)]); a=me.attributes.get('riposo_v') or me.attributes.new('riposo_v','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',s.rip4.astype(np.float32).ravel())
            O[0]=(bpy.data.materials.get('guanto_v') or vs.__globals__['_vveste_mano'](None,s)) if vs else G9['Mano']._guanto(s,(.020,.021,.023),(.105,.110,.118),(.040,.072,.140)); b=bpy.data.materials.get('manica31')
            if not b: b,q=mat('manica31',c=(.040,.072,.140),r=.92,spec=.2); t=q('ShaderNodeTexNoise',{'Vector':q('ShaderNodeAttribute',attribute_name='riposo4').outputs['Vector'],'Scale':40.,'Detail':5.}); h=q('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.4,'Distance':.01}); q.su('Normal',h.outputs[0])
            O[2]=b; return O
    return Mano31
C_GUA31=((0,64,43),(0,9,-4),38)
@ripresa
def e01_guanti():
    E=lez31('E04'); N=E['_N27']; G_=guanto31(E['Mano4']); N['Mano']=lambda lato='right',k=.1,**q: G_(lato,(0,-9,0),k=k); man,piega,punta,tappa,passa=[E[k] for k in ('man27','piega27','punta27','tappa27')]+[N['passa10']]
    E['tavolo_vero']((*C_GUA31,11,(0,8,-2)),tazza=False); prima=set(bpy.data.objects); E['_dpi_fila']('occhiali_dpi')(); bpy.context.view_layer.update(); OC=[o for o in bpy.data.objects if o not in prima and o.type=='MESH']; [o.__setitem__('nome','occhiali') for o in OC]; MO=[o.matrix_world.copy() for o in OC]
    L=man('left'); D=man('right'); gL=piega((4,14,18,10),(1,14,18,10),(-3,16,20,12),(-7,18,22,14),(14,6,-4,10,10)); TL=palmo_a(L,(.60,.12,-.79),(.10,-1.,.02),(-5.,15.,-3.)); goL=a27(-30.,9.,27.); gP=piega((0,36,42,18),(-4,42,46,20),(-4,58,62,34),(-6,64,66,38),(28,26,-16,22,28))
    Cc,Tc=a27(*C_GUA31[0]),a27(*C_GUA31[1]); dv=(Tc-Cc)/np.linalg.norm(Tc-Cc); xv=np.cross(dv,[0,1.,0]); xv/=np.linalg.norm(xv); uv=np.cross(xv,dv); Y180=rot((0,1,0),180); M0=tra(19.,0.,-11.5)@rot((0,1,0),180+12); R1=np.eye(4); R1[:3,:3]=np.c_[xv,uv,-dv]; M1=R1@Y180; M1[:3,3]+=Cc+dv*15.2-uv*.2-(M1[:3,:3]@a27(0,3.1,3.7)); H0={}
    for h,s_ in ((L,1),(D,-1)):
        q=(M0@a27(s_*6.9,4.9,-4.5,1.))[:3]; e=1 if h is D else -1; g=piega((0,22,30,12),(-3,40,44,20),(-4,58,60,32),(-6,62,64,36),(26*e,24,-12*e,20,24)); T=punta(h,g,(-.30*e,-.35,-.88),(-.85*e,-.50,.05),'i',q+a27(.9*e,.2,-.8)); H0[h]=(g,np.linalg.inv(M0)@T,q+a27(24.*e,6.,34.))
    def tira(i): b,v=L.H.bordo; b=a27(b[0]*10,b[2]*10,-b[1]*10); v=a27(v[0],v[2],-v[1]); v/=np.linalg.norm(v); n=a27(.44,.78,.44); n-=v*(n@v); n/=np.linalg.norm(n); P=b+n*(3.75+1.1*math.sin(math.pi*min(1.,max(0.,(i-7.)/2.))))+v*(.2-1.2*va27(i,7.,8.2)*(1-va27(i,8.2,9.))); return gP,punta(D,gP,(-.46,-.42,-.78),(-.34,-.80,.50),'i',P),P+a27(17.,3.,36.)
    def anim(f):
        i=f/1.25; L.H.cuff=tappa(i,(2,4.6),(7,9.4),(9,9.4),(15,13.6)); u=sm(fra(i,25,41)); M=slerpT(M0,M1,u); M[:3,3]+=a27(0,7.,5.)*math.sin(math.pi*u); X=nel(M); [setattr(o,'matrix_world',X@m) for o,m in zip(OC,MO)]
        gl,Tl,el=H0[L]; tL=(gl,M@Tl,el+(M[:3,3]-M0[:3,3])*a27(.6,.35,.5)); w=math.sin(math.pi*min(1.,max(0.,(i-9.)/6.))); A=(gL+w*np.r_[np.tile([0,-12,-14,-6],4),[0,-6,0,-4,-4]],TL,goL); kL=fra(i,16,25); g,T,e=A if kL<=0 else tL if kL>=1 else passa(kL,A,(gl,M0@Tl,el),arco=(0,5.,2.)); L.posa(g,T,e)
        gd,Td,ed=H0[D]
        if i<=15.01: D.posa(*tira(i))
        else:
            c=L.H.cuff; L.H.cuff=13.6; L.posa(*A); Z=tira(15.); L.H.cuff=c; L.posa(g,T,e); kD=fra(i,15,25); D.posa(*((gd,M@Td,ed+(M[:3,3]-M0[:3,3])*a27(.6,.35,.5)) if kD>=1 else passa(kD,Z,(gd,M0@Td,ed),arco=(2.,6.,3.))))
    return dict(n=58,anim=anim,camp=9,lastra=48,mobili=lambda f:L.O+D.O+(OC if f>24*1.25 else []),mar=.03,fuori_no=('mano','occhiali'))
# ---------- A1. GLI ATTREZZI: stanno fermi sul telo, e l'indice di una mano li tocca uno per volta. È la fila con il dito di E08, con in più: nei posti con due o tre cose il dito le tocca tutte
exec(compile(open(K31+'comuni/fila.py').read(),'fila.py','exec'),G31)
OM27=lambda *m: [o for h in m if h for o in h.O]; SM27=False
exec(pezzo31('E08/mani27b.py','PUNTA27=np.array(','# <<< DITO'),G31); exec(pezzo31('E08/mani27b.py','def gruppo27(','def fila_dito27('),G31)
exec(pezzo31('E05/nuove18.py','def detersivo18_cm(','fila_attrezzi('),G31); exec(pezzo31('E05/mani27b.py','def aceto5_cm(','fila_attrezzi('),G31)
def dito_dove31(i,T,fermi,fondo):
    n=len(T); k=int(min(n-1,max(0,i//12))); a=k
    while a not in fermi and a>0: a-=1
    b=k+1
    while b<n and b not in fermi: b+=1
    fu=lambda p: a27(p[0]*.55+7.,11.,fondo+24.); su=a27(0,1.5,0); N=[(12*a+.7,fu(T[a][0]))]
    for j in range(a,b):
        q=T[j]; m=len(q); te={1:(6.7,),2:(5.2,8.2),3:(4.6,6.7,8.8)}[m]; h={1:.8,2:.6,3:.42}[m]
        for l,(p,t) in enumerate(zip(q,te)): N+=[(12*j+t-h-.7,p+su),(12*j+t-h,p),(12*j+t+h,p)]+([(12*j+t+h+.6,p+su)] if l==m-1 or m<3 else [])
        if j+1<b: p,r=q[-1],T[j+1][0]; N.append((12*j+11.1,(p+r)/2+a27(0,2.6+.07*np.linalg.norm(r-p)+max(p[1],r[1])-(p[1]+r[1])/2,0)))
    N.append((12*b-.5,fu(T[b-1][-1]))); t=[q[0] for q in N]
    if not t[0]<i<t[-1]: return N[0][1],False
    P=np.array([q[1] for q in N]); j=int(np.searchsorted(t,i,'right'))-1; u=sm((i-t[j])/max(1e-6,t[j+1]-t[j])); return P[j]*(1-u)+P[j+1]*u,True
def fila_dito31(nome,L,fermi,**k):
    fila_attrezzi(nome,L,**k); F=tuple(fermi); come=lambda v: v if isinstance(v,str) else (v[0],repr(v[2:])); d={}; exec(compile(f"def {nome}():\n    {'dito: '+repr(([come(v) for v in L],F,sorted(k.items())))!r}\n    return _monta_dito31({nome!r},{F!r})",'dito_'+nome,'exec'),G31,d); return ripresa(d[nome])
def _monta_dito31(nome,fermi):
    d=_monta_fila(nome); an=d['anim']; P=dict(zip(an.__code__.co_freevars,[c.cell_contents for c in an.__closure__]))['P']; an(0.); bpy.context.view_layer.update(); fondo=max(p.z+p.d for p in P)+6.; R_=Man10('right',95.); NO=[]; dg=bpy.context.evaluated_depsgraph_get(); T=[]
    for p in P:
        G={}
        for o in p.O: G.setdefault(o.get('nome27',p.nome),[]).append(o)
        t=[]
        for n_,O in G.items():
            V=[]
            for o in O: e=o.evaluated_get(dg); me=e.to_mesh(); a=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',a); M=np.array(o.matrix_world); V.append((a.reshape(-1,3)@M[:3,:3].T+M[:3,3])/K); e.to_mesh_clear()
            V=np.concatenate(V); V=np.c_[V[:,0],V[:,2],-V[:,1]]; lo,hi=V.min(0),V.max(0); t.append((lo[0],np.array(tocco27(V,(lo[0]+hi[0])/2,(lo[2]+hi[2])/2,hi[0]-lo[0],hi[2]-lo[2]))+a27(0,.06,0)))
        T.append([q for _,q in sorted(t,key=lambda q: q[0])][:3])
    for o in bpy.data.objects:
        if 'nome27' in o: o['nome']=o['nome27']; NO.append(o['nome27'])
    def anim(f): p,v=dito_dove31(f/1.25,T,fermi,fondo); mano_dito27(R_,p,v)
    return dict(n=d['n'],anim=anim,camp=10,lastra=64,mobili=R_.O,mar=.03,fuori_no=tuple(p.nome for p in P)+tuple(dict.fromkeys(NO))+('mano',))
class Sacco31:
    NU,NV=260,62
    def __init__(s,r=7.6,h=17.,seme=14,nome='sacchetto',c=(.40,.57,.70)):
        s.r,s.h=r,h; m,n=mat('sacchetto31',c=c,r=.19,spec=.55); g=n('ShaderNodeTexCoord').outputs['Object']; u=n('ShaderNodeTexNoise',{'Vector':g,'Scale':7.,'Detail':5.,'Distortion':1.3}); b=n('ShaderNodeBump',{'Height':u.outputs[0],'Strength':.60,'Distance':.05}); n.su('Normal',b.outputs[0]); w=n('ShaderNodeLayerWeight',{0:.35}).outputs['Facing']; k=n('ShaderNodeMapRange',{'Value':w,'From Min':.10,'From Max':.90,'To Min':.40,'To Max':.95}); n.su('Alpha',k.outputs[0]); rg=np.random.default_rng(seme); nu,nv=s.NU,s.NV
        s.a=np.linspace(0,2*math.pi,nu,endpoint=False); s.t=np.r_[0,.004,np.linspace(.012,1,nv-2)]; s.fa=rg.uniform(0,6.28,12); s.c0=np.sort(rg.uniform(0,2*math.pi,24)); s.la=rg.uniform(.03,.11,24); s.pr=rg.uniform(.25,1.25,24); s.da=rg.uniform(-.35,.5,24); s.st=rg.uniform(-.5,.5,24); s.amm=np.array([[.75*rum(1.3*math.cos(x),1.3*math.sin(x),q*1.6+seme,2)+.34*rum(3.1*math.cos(x),3.1*math.sin(x),q*4.2+seme,2) for x in s.a] for q in s.t])
        s.o=oggetto(nome,[(0,0,0)]*(nu*nv),[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)],m); s.o['nome']=nome; q=s.o.modifiers.new('s','SOLIDIFY'); q.thickness=.006; q.offset=0.; s.posa((0,0,0))
    def punti(s,k=0.,giro=0.):
        t,a,r,h,f=s.t[:,None],s.a[None],s.r,s.h,s.fa; to=np.sqrt(np.maximum(0.,1-(1-np.minimum(1.,t/.05))**2)); sm_=lambda x: (lambda q: q*q*(3-2*q))(np.clip(x,0,1))
        ra=r*(.88+.20*t+.05*np.sin(3.2*t+.4))*to*(1+.045*np.cos(2*a+.5+.4*t)+.03*np.cos(3*a+2.1-.7*t)); ra=ra+1.3*sm_((t-.86)/.14)+to*s.amm*(.45+.75*t)
        for c,l,p,d,q in zip(s.c0,s.la,s.pr,s.da,s.st): e=(a-c-q*t+math.pi)%(2*math.pi)-math.pi; ra=ra-to*p*np.exp(-np.abs(e/l)**1.35)*sm_((t-d)/.7)
        ya=h*t+(.5*np.sin(2*a+f[0])+.34*np.sin(5*a+f[1])+.2*np.sin(9*a+f[2]))*t**3
        rc=np.interp(s.t,(0,.05,.16,.30,.44,.55,.62,.68,.80,1.),(1.,1.,1.06,1.02,.74,.34,.13,.15,.27,.36))[:,None]*r*to; yc=np.interp(s.t,(0,.05,.30,.44,.55,.62,.68,1.),(0,.15,.27,.385,.49,.56,.625,.86))[:,None]*h; w=sm_((t-.26)/.30); pi=.55*np.sin(15*a+f[3]+1.2*np.sin(3*a+f[4]))+.30*np.sin(26*a+f[5])+.2*np.sin(9*a+f[6]); rc=rc*(1+w*.30*pi)+.12*np.sin(7*a+9*t+f[7])*to; yc=yc+w*.35*np.sin(4*a+f[8])*sm_((t-.7)/.3)
        q=ra*(1-k)+rc*k; y=ya*(1-k)+yc*k; an=a+math.radians(giro)*sm_((t-.40)/.28)*np.ones_like(q); return np.stack([q*np.cos(an),y,q*np.sin(an)*(1-.05*(1-k))],2)
    def posa(s,p,k=0.,giro=0.): Q=s.punti(k,giro).reshape(-1,3)+np.array(p,float); s.o.data.vertices.foreach_set('co',(np.c_[Q[:,0],-Q[:,2],Q[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
_disponi31=disponi_fila
def disponi_fila(P,aria=3.6,fra=4.5,rapporto=1.50):
    if len(P)!=12: return _disponi31(P,aria,fra,rapporto)
    RR=[[P[k] for k in q] for q in ((2,3,9,11),(0,1,4,5,6,7,8,10))]; fra=5.5; W=max(sum(p.w for p in r)+aria*(len(r)-1) for r in RR); D=sum(max(p.d for p in r) for r in RR)+fra; z=-D/2
    for r in RR:
        d=max(p.d for p in r); w=sum(p.w for p in r); a=(W-w)/(len(r)-1); x=-W/2
        for p in r: p.x=x+p.w/2; p.z=z+(d-p.d if r is RR[0] and p.h<9.5 else d/2-p.d/2)+p.d/2; p.y=.20; x+=p.w+a
        z+=d+fra
    return W,D
_F31=dict(tilt=0); _FD31=dict(tilt=0,dritto=True)
def guanti31():
    if not getattr(__import__('builtins'),'VESTI_MANO',None): return fila_guanti()
    g=_dpi_fila('guanto_dpi')
    for s,x,a in ((1,-.95,.10),(-1,.95,-.10)): e=g((.017,.017,.019),(.60,.59,.56),s); e.matrix_world=Matrix.Translation((x,0,0))@Matrix.Rotation(a,4,'Z')@Matrix.Scale(.86,4)
fila_dito31('e01_attrezzi',[('guanti',guanti31,_FD31),('occhiali',None,_F31),('bacinella',bacinella18,_FD31),_GR27('secchio_brocca',('secchio',lambda: secchio('#2f6fb0'),_FD31),('brocca',None,_FD31),tilt=0),('straccio',None,_F31),('torcia',None,_F31),('pinza_becchi',None,_F31),('scovolino',None,_F31),('spazzolino',spazzolino18,_F31),('detersivo',_in_piedi_fila(detersivo18_cm),_FD31),
    _GR27('carta_sacchetto','carta',('sacchetto',lambda: Sacco31(6.4,14.) and None,dict(dritto=True)),'pennarello',tilt=0),_GR27('se_serve',('aceto',_in_piedi_fila(aceto5_cm),dict(dritto=True)),'panno',('ventosa',None,dict(dritto=True)),('chiave_nastro',chiave18,dict(lato='y',gira=90)),tilt=0)],fermi=(0,2,4,7,10,11))
# ---------- B3. LA GOCCIA: nasce in alto, sotto la ghiera sopra il corpo, scende lungo il metallo e pende sotto la tazza. Solo acqua, niente mani
class Riga31:
    def __init__(s,prof,gradi,m,cz=26.,nl=300,na=41,largo=.95,seme=4):
        P=np.array(prof,float); l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; q=np.linspace(0,l[-1],nl); g=np.exp(-.5*(np.arange(-9,10)/2.2)**2); g/=g.sum(); li=lambda y: np.convolve(np.pad(y,9,mode='edge'),g,'valid'); s.L,s.lu=q,l[-1]; s.R,s.Y=li(np.interp(q,l,P[:,0])),li(np.interp(q,l,P[:,1])); dR,dY=np.gradient(s.R,q),np.gradient(s.Y,q); k=np.hypot(dR,dY)+1e-9; s.nr,s.ny=-dY/k,dR/k; s.v=np.linspace(-largo,largo,na); s.a0,s.cz=math.radians(gradi),cz
        s.c=np.array([.20*rum(x*.33+seme,seme,.5,3)+.05*rum(x*1.3+seme,seme*2,.5,2) for x in q]); s.w=np.array([1+.32*rum(x*.9+seme*3,1.7,seme,3) for x in q]); rg=np.random.default_rng(seme); s.g=[(x,rg.uniform(.10,.20),rg.uniform(.10,.17)) for x in np.sort(rg.uniform(1.2,l[-1]-1.,9))]
        s.o=oggetto('riga_acqua',[(0,0,0)]*(nl*na),[(i*na+j,(i+1)*na+j,(i+1)*na+j+1,i*na+j+1) for i in range(nl-1) for j in range(na-1)],m); s.o['nome']='goccia'; s.n=(nl,na)
    def posto(s,x): i=lambda y: float(np.interp(x,s.L,y)); a=s.a0+i(s.c)/i(s.R); r=i(s.R); return a27(r*math.cos(a),i(s.Y),s.cz+r*math.sin(a))
    def posa(s,testa,alta=1.,coda=1.):
        L,v=s.L[:,None],s.v[None]; w=.24*s.w[:,None]*(.75+.25*coda); fr=np.clip((testa-L)/.5,0,1)**.5; h=.085*coda*np.sqrt(np.clip(1-(v/w)**2,0,1))*fr
        for x,r,z in s.g: h=np.maximum(h,(z*coda*(testa>x+.6))*np.sqrt(np.clip(1-((L-x)/(r*1.5))**2-(v/r)**2,0,1)))
        d=np.where(L>testa,(L-testa)/.50,(testa-L)/1.25); h=np.maximum(h,.34*alta*np.sqrt(np.clip(1-d**2-(v/(.50*(.6+.4*alta)))**2,0,1))); h=np.where(h>.004,h,-.40); a=s.a0+(s.c[:,None]+v)/np.maximum(s.R,1.)[:,None]; r=s.R[:,None]+h*s.nr[:,None]; y=s.Y[:,None]+h*s.ny[:,None]; C=np.stack([r*np.cos(a),-(s.cz+r*np.sin(a)),y],2)*K; s.o.data.vertices.foreach_set('co',C.reshape(-1,3).astype(np.float32).ravel()); s.o.data.update()
C_GOC31=((62,48.5,88),(-2.2,48.0,21.5),72,11,(0,50,26))
@ripresa
def e01_goccia():
    Z=bagno_e01(_cv27('GOC31',repr(C_GOC31)),tub=TUB); G=[goccia_mesh() for _ in range(3)]; m=G[0].data.materials[0]; g_=80.
    S=Riga31([(2.56,55.95),(2.60,55.60),(3.15,55.50),(3.58,55.40),(3.60,55.05),(3.42,54.80),(3.40,54.4),(3.40,45.75),(3.60,45.45),(3.60,45.10),(3.56,44.8),(3.60,44.5),(3.60,41.25),(3.36,40.82),(2.98,40.44),(2.62,40.24)],g_,m)
    corre=fila31((14,.55),(17,1.3),(23,5.2),(29,9.4),(31.5,10.6),(34,11.7),(40,S.lu-.55)); B=S.posto(S.lu-.25)
    def goc(o,p,r,al=1.): o.hide_render=bool(r<.03); o.location=v3(*p); o.scale=(r*K,r*K,r*K*al)
    a_=math.radians(g_-1.); NA=a27(math.cos(a_),0,math.sin(a_))
    def anim(f):
        i=f/1.25; p=va27(i,2.,13.); te=corre(i); S.posa(te if i>=14 else .9,va27(i,12.,15.)*(1-va27(i,38.,42.5)),va27(i,14.,20.)); S.o.hide_render=bool(i<12.2)
        r=.52*p**.6*(1-va27(i,14.2,18.)); goc(G[2],NA*(2.62+.62*r/.52)+a27(0,55.62+.55*r-.35*va27(i,12.,14.5)*p,26.),r if i>2 else 0.,.9)
        k=.12+.44*va27(i,39.6,51.) if i>=39.6 else 0.; w=max(0.,(i-52.)*1.25/24.); y=B[1]-k*(.75+.35*va27(i,44.,52.))-490*w*w; goc(G[0],(B[0],y,B[2]),k if y>8 else 0.,1.05+.18*va27(i,46.,52.)-.2*min(1.,w*8))
        q=.08+.42*va27(i,54.,63.) if i>53.5 else 0.; goc(G[1],(B[0],B[1]-q*.9,B[2]),q,1.08)
    return dict(n=81,anim=anim,camp=12,lastra=60,mobili=[S.o]+G,mar=.03,via_mappa=('schiuma','bolla_aria'))
# ---------- B1. IL FOGLIO ASCIUTTO SOTTO IL SIFONE, FINO A DOMANI: la destra lo porta, lo posa e lo stende con il palmo
class Foglio31:
    def __init__(s,c=(-.6,0,27.),w=27.,d=23.,gira=-5.,y=.10,seme=6,nome='carta'):
        nu,nv=76,66; s.y=y; s.u,s.v=[q.ravel() for q in np.meshgrid(np.linspace(-w/2,w/2,nu),np.linspace(-d/2,d/2,nv))]; s.R=rot((0,1,0),gira)[:3,:3]; s.P0=np.c_[s.u,0*s.u,s.v]@s.R.T+a27(c[0],0,c[2]); s.h0=a27(5.2,0,d/2-1.4)@s.R.T+a27(c[0],y,c[2]); s.E,s.LA=a27(0,0,-1)@s.R.T,a27(1,0,0)@s.R.T
        s.on=np.array([.55*rum(a*.13+seme,b*.11,seme,3)+.16*rum(a*.40,b*.37+seme,seme*2,2) for a,b in zip(s.u,s.v)]); s.on=np.abs(s.on); co=np.clip((np.abs(s.u)/(w/2)+np.abs(s.v)/(d/2)-1.55)/.45,0,1)**2; s.on=s.on*.9+co*np.where(s.u*s.v<0,.9,.35)
        s.o=oggetto('foglio31',[(0,0,0)]*(nu*nv),[(j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)],carta_mat_v()); s.o['nome']=nome; uv=s.o.data.uv_layers.new(name='UV'); L=np.empty(len(s.o.data.loops),int); s.o.data.loops.foreach_get('vertex_index',L); uv.data.foreach_set('uv',np.c_[s.u/22.,s.v/22.][L].ravel()); q=s.o.modifiers.new('s','SOLIDIFY'); q.thickness=.0035; q.offset=0
    def posa(s,h,g=0.,cala=0.,liscio=1.,storto=0.):
        Q=s.P0-s.h0*a27(1,0,1); a,t=Q@s.E,Q@s.LA; q=np.linspace(0,1,12)[None]*a[:,None]; f=np.radians(g-cala*np.abs(q)); X=np.trapezoid(np.cos(f),q,axis=1); Y=np.trapezoid(np.sin(f),q,axis=1); al=max(0.,h[1]-s.y); W=a27(*h)[None]+s.E[None]*X[:,None]+s.LA[None]*t[:,None]; W[:,1]+=Y-(.0062*t*t+storto*t)*min(1.,al/5.)
        fo=s.y+s.on*(1-.72*liscio); m=(W[:,1]-fo-.8*(1-min(1.,al/1.4)))/.25; W[:,1]=fo+.25*np.logaddexp(0.,m)
        s.o.data.vertices.foreach_set('co',(np.c_[W[:,0],-W[:,2],W[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
C_FOG31=((12,86,104),(1.2,21.9,27),38,11,(0,20,26))
@ripresa
def e01_foglio():
    Z=bagno_e01(_cv27('FOG31',repr(C_FOG31))); Z.mostra('bacinella',False); F=Foglio31(); R_=Man10('right'); h0=F.h0; piano=lambda P: P[:,1]-.16
    Qa=presa27(R_,'foglio_porta',dict(t=(h0+a27(.1,-.10,.2),(0,1,0)),i=(h0+a27(-.9,.08,-.5),(0,-1,0)),m=(h0+a27(1.2,.08,-.7),(0,-1,0))),(-.36,-.30,-.88),(-.10,-.90,.42),h0+a27(2.6,3.6,6.4),scatola27(h0+a27(-5.,0,-9.),(14.,.03,10.4)),h0+a27(15,18,38),storta=.25)
    Qb=presa27(R_,'foglio_liscia',{k:(a27(x,.16,z),(0,-1,0)) for k,x,z in (('i',-5.3,20.6),('m',-2.7,19.6),('a',-.2,20.3),('p',2.3,22.4))},(-.26,-.05,-.96),(0,-1,-.02),(1.6,1.6,29.),piano,(17,17,66),storta=.3,g0=np.array([-3,10,8,4, 0,8,8,4, 3,10,8,4, 6,12,10,5, 10,-6,0,6,6],float))
    def anim(f):
        i=f/1.25; v=1-va27(i,.4,12.5); s=va27(i,12.,16.6); d=a27(27.,11.,32.)*v**1.1+a27(0,7.5*(1-s)+1.2*math.sin(i*.7)*v,3.*(1-s)); h=h0+d; F.posa(h,(9.-3*math.sin(i*.8)*v)*(1-va27(i,11.5,14.))-13.*va27(i,11.5,14.)*(1-va27(i,14.6,16.8)),1.15*(1-va27(i,13.,16.6)),va27(i,17.6,20.6)); F.o.hide_render=bool(i<.6)
        A=va_con27(Qa,tra(*d),Qa[2]+d); st=va27(i,18.,20.8); B=va_con27(Qb,tra(-2.5+8.5*st,0,1.+3.*st),Qb[2]+a27(-1+5*st,0,2*st)); vi=.6<i<29.6
        if i<=16.6: q=A
        elif i<18.: k=va27(i,16.6,18.); o=math.sin(math.pi*min(1.,k*1.15)*.87); q=(A[0]*(1-k)+B[0]*k+APRE10*.8*o,slerpT(A[1],B[1],k),A[2]*(1-k)+B[2]*k,A[3],A[4]); q[1][:3,3]+=a27(.6,1.5,1.4)*math.sin(math.pi*k)
        elif i<=20.8: q=B
        else: k=va27(i,20.8,29.6); q=(B[0]+(G_MOLLE-B[0])*min(1.,k*2),B[1].copy(),B[2]+a27(26,14,34)*k**1.2,B[3],B[4]); q[1][:3,3]+=a27(30,15,36)*k**1.2+a27(0,2.6,0)*math.sin(math.pi*min(1.,k*2)*.5)
        mano27(R_,q,vi)
    return dict(n=41,anim=anim,camp=10,lastra=48,mobili=[F.o]+R_.O,mar=.03,fuori_no=('mano','carta'))
# ---------- B2. LA MELMA NEL SACCHETTO: la sinistra tiene aperto il sacchetto, la destra raccoglie la melma con la carta e la lascia cadere dentro; poi tutte e due lo chiudono con un giro. Il sacchetto sta a sinistra: così le braccia non si incrociano
C_SAC31=((6,57,97),(-12.,11.1,31),43.5,8,(-6,8,31)); XB31,ZB31=-27.,33.
class Pallina31:
    def __init__(s,r=3.1): s.o=carta_stropicciata(r*K,9,64); s.o['nome']='carta'
    def posa(s,p,g=0.,b=1.): s.o.matrix_world=W0@Matrix.Translation(tuple(p))@Matrix.Rotation(math.radians(g),4,'Y')@Matrix.Rotation(math.radians(.6*g),4,'X')@Matrix.Diagonal((1.06,b,1.06,1))@W9i
def carta_dove31(i):
    x=fila_s31(i,((0,31),(8,8.6),(12.6,-3.),(14.6,1.5),(16.,5.5),(20.,-9.6),(22.4,-10.2),(29,XB31+.8),(60,XB31+.8))); y=fila_s31(i,((0,21),(6.4,7.),(8,2.75),(12.6,2.7),(14.3,4.6),(16.,2.75),(20.,2.95),(24.6,22.4),(29,22.6),(60,22.6))); z=fila_s31(i,((0,50),(8,34.6),(12.6,32.2),(14.3,29.),(16.,26.6),(20.,29.2),(24,30.),(29,ZB31),(60,ZB31))); return a27(x,y,z)
def fila_s31(i,P):
    for (a,x),(b,y) in zip(P,P[1:]):
        if i<=b: return x+(y-x)*va27(i,a,b)
    return P[-1][1]
@ripresa
def e01_sacco():
    Z=bagno_e01(_cv27('SAC31',repr(C_SAC31)),tub=(0,0,30)); Z.mostra('sifone.acqua',False); B=Sacco31(); C=Pallina31(); R_,L_=Man10('right'),Man10('left'); b0=a27(XB31,0,ZB31); O=[zolla(rx,ry,rz,seme,peli=5 if k<3 else 2) for k,(x,h,z,rx,ry,rz,*_,seme,yf) in enumerate(ZOLLE)]; [c.__setitem__('nome','melma') for o in O for c in o.children]; P0=[]
    for k in range(8): m=zolla_posa(k,75.); p=m.to_translation(); P0.append((a27(p.x,.62+ZOLLE[k][4]*10*.72,p.z),m.to_3x3().to_4x4()))
    OF=[a27(*q) for q in ((-1.6,-1.35,.5),(-2.3,-1.0,-1.3),(.4,-1.5,.9),(-.9,-1.6,1.9),(-2.6,-.6,1.2),(.9,-1.5,-1.2),(-1.1,-1.5,-2.),(-2.9,-.9,0.))]
    rg=np.random.default_rng(8); ma=[]
    for k in range(34): x,z=rg.normal(-.5,5.),30+rg.normal(-.5,3.6); r=rg.uniform(.35,1.25); o=zolla(r*K,.010,r*K*rg.uniform(.5,.9),60+k,peli=0,sudd=4); o['nome']='melma'; o.matrix_world=W0@Matrix.Translation((max(-9,min(9,x)),.56+.0008*x*x,max(23.5,min(36.5,z))))@Matrix.Rotation(rg.uniform(0,6),4,'Y')@W9i; ma.append((o,max(-9,min(9,x)),max(23.5,min(36.5,z)),r))
    ti=np.arange(8.,20.2,.2); V=np.array([carta_dove31(q) for q in ti]); quando=lambda x,z,r: next((float(q) for q,w in zip(ti,V) if w[1]<3.6 and math.hypot(w[0]-x,w[2]-z)<r),99.); tz=[quando(p[0]+1.2,p[2],3.4+ZOLLE[k][3]*5) for k,(p,_) in enumerate(P0)]; tz=[min(q,19.) for q in tz]; tm=[quando(x,z,2.9) for _,x,z,_ in ma]

    pa=lambda P: np.linalg.norm(P,axis=1)-2.75; QC=presa27(R_,'sacco_carta',{k:(a27(*p)*2.78/np.linalg.norm(p),-a27(*p)) for k,p in (('t',(-1.5,-.2,2.2)),('i',(-2.3,-.6,-.7)),('m',(-1.3,-.6,-2.2)),('a',(.7,-.4,-2.5)))},(-.62,-.62,-.48),(-.45,-.80,.40),(2.2,3.6,2.4),pa,(20,20,22),storta=.3)
    pb=unione_(lambda P: np.abs(np.hypot(P[:,0],P[:,2])-9.1)+np.maximum(0,P[:,1]-16.2)-.10); QB=presa27(L_,'sacco_bordo',dict(t=(a27(-8.95,14.9,1.4),(-1,0,.1)),i=(a27(-8.75,14.7,-3.3),(.93,0,.36)),m=(a27(-8.8,12.7,-3.1),(.93,0,.34)),a=(a27(-8.9,10.8,-2.6),(.95,0,.3))),(.18,.16,-.97),(.98,-.05,.18),(-10.6,12.4,3.6),pb,(-26,4,34),storta=.3)
    pc=unione_(tronco_((0,0,0),(0,1,0),1.55,8.,16.5),lambda P: np.linalg.norm(P*a27(1,1.1,1)-a27(0,5.2,0),axis=1)-7.3); QN=presa27(L_,'sacco_collo3',dict(t=(a27(-.5,12.4,1.5),(.3,0,-.95)),i=(a27(-.5,12.9,-1.5),(.3,0,.95)),m=(a27(-1.3,12.2,-1.1),(.75,0,.65))),(.93,-.12,-.30),(.10,-.99,.05),(-6.4,14.2,1.2),pc,(-31,19,9),storta=.3)
    def anim(f):
        i=f/1.25; w=carta_dove31(i); ca=max(0.,(i-30.)*1.25/24.); y=w[1]-490*ca*ca; giu=y<=3.3; p=a27(w[0],max(3.3,y),w[2]); gi=22*math.sin(i*.9)*(8<i<20)+(140*min(1.,ca/.2)); pr=1-.18*va27(i,7.5,8.6)*(1-va27(i,20.,21.5)); C.posa(p,gi,pr); C.o.hide_render=bool(i<.6 or i>38.)
        for k,o in enumerate(O):
            a=va27(i,tz[k],tz[k]+1.7); q0,M0_=P0[k]; st=1-.22*va27(i,19.,20.5); q=q0*(1-a)+(p+OF[k]*st)*a; q[1]=max(q[1],(.62+ZOLLE[k][4]*10*.6) if not giu or a<1 else 1.1); o.matrix_world=W0@Matrix.Translation(tuple(q))@Matrix.Rotation(2.*a+2.5*min(1.,ca/.2)+k,4,Vector((.3,1,.2)))@M0_@W9i; o.hide_render=bool(i>38.); [setattr(c_,'hide_render',o.hide_render) for c_ in o.children]
        for (o,x,z,r),t in zip(ma,tm): o.hide_render=bool(i>t)
        k=va27(i,35.2,39.2); gr=va27(i,39.,43.2); B.posa(tuple(b0),k,150*gr)

        vi=.8<i<49.6; T=tra(*b0); e=max(1-va27(i,.8,7.4),0.); n=va27(i,36.6,39.); d=a27(6.6*k,-1.6*k,0.); QB_=va_con27(QB,tra(*(b0+d)),QB[2]+b0+d); gl=rot((0,1,0),-26+46*gr); QN_=(QN[0],tra(*b0)@tra(0,-1.1,0)@gl@QN[1],b0+gl[:3,:3]@QN[2],QN[3],tra(*b0)@tra(0,-1.1,0)@gl@QN[4]); q=misto27(QB_,QN_,n)
        if i<8: q=entra27(L_,q,i,.8,7.8,(-20,-4,26),L=(-.8,.3,.5),R=3.)
        if i>43.4: q=esce27(L_,q,i,43.4,49.6,(-24,6,24),L=(-.95,.15,.25),R=5.)
        mano27(L_,q,vi)

        MB,MN=specchio27(QB),specchio27(QN); MB_=va_con27(MB,tra(*(b0+a27(-6.6*k,-1.6*k,0.))),MB[2]+b0-a27(6.6*k,1.6*k,0)); g2=rot((0,1,0),-20+48*gr); MN_=(MN[0],tra(*b0)@tra(0,1.2,0)@g2@MN[1],b0+g2[:3,:3]@MN[2],MN[3],tra(*b0)@tra(0,1.2,0)@g2@MN[4])
        if i<=31.2: o_=va27(i,29.4,30.4); q=va_con27(QC,tra(*w),QC[2]+w*a27(.75,.6,.8)+a27(2,0,4)); q=(q[0]*(1-o_)+q[3]*o_+APRE10*.5*o_,slerpT(q[1],q[4],o_),q[2],q[3],q[4])
        else:
            wa=carta_dove31(31.2); A=va_con27(QC,tra(*wa),QC[2]+wa*a27(.75,.6,.8)+a27(2,0,4)); g_,T_,e_=passa10(fra(i,31.2,35.2),(A[3]+APRE10*.5,A[4],A[2]),(MB_[0],MB_[1],MB_[2]),arco=(7.,2.5,3.),da=-.2); q=(g_,T_,e_,A[3],A[4]) if i<35.2 else misto27(MB_,MN_,n)
        if i>43.4: q=esce27(R_,q,i,43.4,49.6,(30,10,26),L=(.95,.25,.2),R=5.)
        mano27(R_,q,vi)
    return dict(n=64,anim=anim,camp=10,lastra=52,mobili=[C.o,B.o]+O+[c for o in O for c in o.children]+[q[0] for q in ma]+R_.O+L_.O,mar=.03,fuori_no=('mano','sacchetto','carta','melma'))
# ---------- C1. IL LAVABO PIENO, CON IL SUO TAPPO: come prima (stessi numeri), ma sullo scarico c'è il tappo, alzato di mezzo centimetro: è il primo sospetto
@ripresa
def e01_piano():
    Z=bagno_e01(C_ALTO,acqua_=True); S=schiuma_lavabo(); T=Tappo9(Z); T.posa(.5,35)
    for o in Z.oggetti('lavabo.acqua'): o.material_slots[0].material=acqua(sporca=.52,nome='acqua_l',tinta=(.46,.47,.43))
    def anim(f): lavabo_livello(Z,.98-.13*f/70,S)
    return dict(n=62,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('lavabo.acqua')+[q[0] for q in S],mar=.03)
