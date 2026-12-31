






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
    G=[zolla(rx,ry,rz,40+i,sudd=4) for i,(rx,ry,rz) in enumerate(((.040,.060,.036),(.052,.085,.045),(.036,.055,.034),(.046,.075,.040),(.030,.060,.028)))]; PZ=[(.05,-2.3,.05),(-.12,-4.6,.10),(.12,-7.0,-.06),(-.05,-9.4,.08),(.06,-11.8,0)]; [o.__setitem__('nome','piletta.capelli') for o in G]
    Q1=Matrix.Rotation(math.radians(-11),4,'Z')@Matrix.Rotation(math.radians(14),4,'X')@Matrix.Rotation(math.radians(78),4,'Y'); k=lambda *p: Q1.to_3x3()@Vector(p)
    su=fila31((0,0),(20,0),(26,1.6),(38,7.8),(50,18.),(56,28.),(62,52.),(64,58.)); GI=Vector((-.33,70.9,26.73))
    def anim(f):
        i=f/1.25; h=su(i); s=h/37.; g=va27(i,4.,16.); ch=va27(i,16.2,19.6)
        pc=Vector((.1+.5*math.sin(min(s,1)*7)*min(s,1),73.75+h+.85*(1-va27(i,16.2,20.5)),26.2+s*7)); d=(Vector((0,72.4,26.))-pc).normalized().lerp(Vector((.05*math.sin(i*.5),-1,.10)),va27(h,12.,20.)) if h>2 else Vector((0,-1,0)).lerp((Vector((0,72.4,26.))-pc).normalized(),va27(h,.8,2.)); H_.matrix_world=W0@Matrix.Translation(pc)@Vector((0,-1,0)).rotation_difference(d).to_matrix().to_4x4()@W9i; H_.hide_render=bool(i>62.4)
        for o,(x_,y_,z_) in zip(G,PZ): o.matrix_world=H_.matrix_world@Matrix.Translation((x_*.1,-z_*.1,y_*.1)); o.hide_render=bool(pc.y+y_<73.0 or i>62.4)
        po=GI+k(0,(1-va27(i,9.,16.))*7.,0)+Vector(((1-g)*15,(1-g)*19,(1-g)*4))+Vector((pc.x-.1,h,s*7)); P.posa(Matrix.Translation(po)@Q1,2.6*(1-ch)*va27(i,10.,15.)); R.tiene(po+k(0,12.8,0),k(0,1,0),(0,-.1,-1),(.84,.60,.42),lungo=120.); vede31(P.O+[R.H.mo],3.9<i<62.4)
        v=1-va27(i,.6,8.)+va27(i,56.5,62.6); t=.25*math.sin(i*.27)*va27(i,8.,14.); c,as_=T.posa((-11.-17*v+t,86.+6*v,31.+9*v),(.1+.3*t-6*v,72.4,26.5),18.*va27(i,2.,8.)*(1-va27(i,57.,61.))); vede31(T.O,.7<i<62.5); mano_torcia31(L,tuple(c-as_*2.4),tuple(as_),.7<i<62.5)
    return dict(n=80,anim=anim,camp=10,lastra=48,mobili=P.O+[H_]+G+T.O+[R.H.mo]+L.O,mar=.03,fuori_no=('mano','pinza','torcia'))
# ---------- A3. IL PANNO CON L'ACETO: due mani lo portano, la sinistra tiene un capo contro il metallo, la destra lo gira intorno alla riga e lo stringe
class Panno31:
    def __init__(s,R=3.84,T0=168.,giro=356.,H=6.4,y=44.7,c=(.035,.165,.36)):
        s.R,s.T0,s.L,s.y=R,T0,R*math.radians(giro),y; s.f=Fascia(R=R,L=s.L,H=H,nome='panno',ns=132,nh=28,seme=5); s.o=s.f.o; m,n=mat('panno31',c=c,r=.56,coat=.18); g=n('ShaderNodeTexCoord').outputs['UV']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':34.,'Detail':5.}); w=n('ShaderNodeTexWave',{'Vector':g,'Scale':26.,'Distortion':1.2}); b1=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.012}); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.16,'Distance':.006,'Normal':b1.outputs[0]}); n.su('Normal',b.outputs[0]); s.o.data.materials.clear(); s.o.data.materials.append(m); q=s.o.modifiers['s']; q.thickness=.30*K; q.offset=1.
    def posa(s,tc,ro,d=(0,0,0),stretto=0.):
        f=s.f; q=np.linspace(0,s.L,f.ns); R=s.R-.10*stretto; a0,ac=math.radians(s.T0),math.radians(tc); sc=R*(a0-ac); lib=q>sc; an=np.where(lib,ac-(q-sc)/ro,a0-q/R); r=np.where(lib,ro,R); cx=np.where(lib,(R-ro)*math.cos(ac),0.); cz=np.where(lib,(R-ro)*math.sin(ac),0.); u=np.clip((q-sc)/s.L,0,1)
        g=(.40+.45*u+.25*stretto)[:,None]*np.abs(f.B)+(.16*(1-np.abs(f.P1)/.16).clip(0,1)**1.5+.13*(1-np.abs(f.P2)/.13).clip(0,1)**1.5)*(1+.5*stretto); X=cx[:,None]+(r[:,None]+g)*np.cos(an)[:,None]; Z_=cz[:,None]+(r[:,None]+g)*np.sin(an)[:,None]; Y=s.y+f.Q[None]*(1+.05*np.sin(q*.9)[:,None])+.16*np.sin(q*.55+1.)[:,None]-1.1*(u**1.5)[:,None]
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
    def __init__(s,r=7.6,h=17.,seme=14,nome='sacchetto',c=(.16,.25,.33)):
        s.r,s.h=r,h; m,n=mat('sacchetto31',c=c,r=.26,spec=.55,coat=.25); g=n('ShaderNodeTexCoord').outputs['Object']; u=n('ShaderNodeTexNoise',{'Vector':g,'Scale':7.,'Detail':5.,'Distortion':1.3}); b=n('ShaderNodeBump',{'Height':u.outputs[0],'Strength':.42,'Distance':.04}); n.su('Normal',b.outputs[0]); rg=np.random.default_rng(seme); nu,nv=s.NU,s.NV
        s.a=np.linspace(0,2*math.pi,nu,endpoint=False); s.t=np.r_[0,.004,np.linspace(.012,1,nv-2)]; s.fa=rg.uniform(0,6.28,12); s.c0=np.sort(rg.uniform(0,2*math.pi,15)); s.la=rg.uniform(.04,.13,15); s.pr=rg.uniform(.20,.95,15); s.da=rg.uniform(-.2,.45,15); s.st=rg.uniform(-.35,.35,15)
        s.o=oggetto(nome,[(0,0,0)]*(nu*nv),[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)],m); s.o['nome']=nome; q=s.o.modifiers.new('s','SOLIDIFY'); q.thickness=.006; q.offset=0.; s.posa((0,0,0))
    def punti(s,k=0.,giro=0.):
        t,a,r,h,f=s.t[:,None],s.a[None],s.r,s.h,s.fa; to=np.sqrt(np.maximum(0.,1-(1-np.minimum(1.,t/.05))**2)); sm_=lambda x: (lambda q: q*q*(3-2*q))(np.clip(x,0,1))
        ra=r*(.88+.20*t+.05*np.sin(3.2*t+.4))*to*(1+.045*np.cos(2*a+.5+.4*t)+.03*np.cos(3*a+2.1-.7*t)); ra=ra+1.5*sm_((t-.86)/.14)
        for c,l,p,d,q in zip(s.c0,s.la,s.pr,s.da,s.st): e=(a-c-q*t+math.pi)%(2*math.pi)-math.pi; ra=ra-to*p*np.exp(-np.abs(e/l)**1.35)*sm_((t-d)/.7)
        ya=h*t+(.5*np.sin(2*a+f[0])+.34*np.sin(5*a+f[1])+.2*np.sin(9*a+f[2]))*t**3
        rc=np.interp(s.t,(0,.05,.16,.30,.44,.55,.62,.68,.80,1.),(1.,1.,1.06,1.02,.74,.34,.13,.15,.27,.36))[:,None]*r*to; yc=np.interp(s.t,(0,.05,.30,.44,.55,.62,.68,1.),(0,.15,.27,.385,.49,.56,.625,.86))[:,None]*h; w=sm_((t-.26)/.30); pi=.55*np.sin(15*a+f[3]+1.2*np.sin(3*a+f[4]))+.30*np.sin(26*a+f[5])+.2*np.sin(9*a+f[6]); rc=rc*(1+w*.30*pi)+.12*np.sin(7*a+9*t+f[7])*to; yc=yc+w*.35*np.sin(4*a+f[8])*sm_((t-.7)/.3)
        q=ra*(1-k)+rc*k; y=ya*(1-k)+yc*k; an=a+math.radians(giro)*sm_((t-.40)/.28)*np.ones_like(q); return np.stack([q*np.cos(an),y,q*np.sin(an)*(1-.05*(1-k))],2)
    def posa(s,p,k=0.,giro=0.): Q=s.punti(k,giro).reshape(-1,3)+np.array(p,float); s.o.data.vertices.foreach_set('co',(np.c_[Q[:,0],-Q[:,2],Q[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
fila_dito31('e01_attrezzi',['guanti','occhiali',('bacinella',bacinella18,dict(dritto=True)),_GR27('secchio_brocca',('secchio',lambda: secchio('#2f6fb0'),dict(dritto=True)),('brocca',None,dict(dritto=True))),'straccio','torcia','pinza_becchi','scovolino',('spazzolino',spazzolino18),('detersivo',_in_piedi_fila(detersivo18_cm),dict(dritto=True)),
    _GR27('carta_sacchetto','carta',('sacchetto',lambda: Sacco31(6.4,14.) and None,dict(dritto=True)),'pennarello'),_GR27('se_serve',('aceto',_in_piedi_fila(aceto5_cm),dict(dritto=True)),'panno','ventosa',('chiave_nastro',chiave18,dict(lato='y',gira=90)))],fermi=(0,2,4,7,10,11))
