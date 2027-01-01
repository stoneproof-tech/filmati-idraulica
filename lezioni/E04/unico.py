



import sys as _s
'/home/claude/corso/lezioni/comuni' in _s.path or _s.path.append('/home/claude/corso/lezioni/comuni')
import guanto_nitrile as GN
exec(compile(open('/home/claude/corso/lezioni/comuni/mano_vera.py').read(),'mano_vera.py','exec'),globals())
def roty(v,g): a=math.radians(g); return np.array([v[0]*math.cos(a)+v[2]*math.sin(a),v[1],-v[0]*math.sin(a)+v[2]*math.cos(a)])
def rot3(ax,g): ax=np.array(ax,float); ax/=np.linalg.norm(ax); K_=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); a=math.radians(g); return np.eye(3)+math.sin(a)*K_+(1-math.cos(a))*K_@K_
def liscio(t): t=min(1.,max(0.,t)); return t*t*t*(t*(6*t-15)+10)
def fra1(i,a,b): return min(1.,max(0.,(i-a)/max(1e-6,b-a)))
def passo_u(i,a,b): return liscio(fra1(i,a,b))
def mat4(R,p): M=np.eye(4); M[:3,:3]=R; M[:3,3]=p; return M
def asse_y(D,P,giro=0.,su=(0,0,1.)):
    y=np.array(D,float); y/=np.linalg.norm(y); x=np.cross(y,su); x/=np.linalg.norm(x)+1e-9; z=np.cross(x,y); M=mat4(np.c_[x,y,z],P); return M@_N27['rot']((0,1,0),giro) if giro else M
cmM=lambda M: Matrix((np.linalg.inv(W0i27)@M).tolist())
daB=lambda M: W0i27@np.array(M)@W0N27
inB=lambda M: Matrix((W0N27@M@W0i27).tolist())
def colpi(i0,gradi,da,a,ritmo):
    P=[]; t=float(i0); G=0.; k=0; pas=abs(a-da)
    while G<gradi-1e-6: n,m=ritmo[min(k,len(ritmo)-1)]; q=min(pas,gradi-G); P.append((t,t+n*max(.6,q/pas),t+n*max(.6,q/pas)+m,G,q)); t=P[-1][2]; G+=q; k+=1
    s_=1 if a>da else -1
    def f(i):
        if i<=P[0][0]: return 0.,da,0.
        for j,(t0,t1,t2,g0,q) in enumerate(P):
            if i<t2 or j==len(P)-1:
                if i<=t1 or j==len(P)-1: u=min(1.,max(0.,(i-t0)/(t1-t0))); u=.25*u+.75*liscio(u); return g0+q*u,da+s_*q*u,0.
                w=(i-t1)/(t2-t1); b=da+s_*q; return g0+q,b+(da-b)*liscio(w),math.sin(math.pi*min(1,max(0,w)))**.7
    f.fine=P[-1][1]; f.ultimo=P[-1]; return f
# ---------- I TEMPI (fotogrammi girati). Dove c'è scritto FERMO le mani stanno ferme: lì il filmato può aspettare la voce
A1_,A2_,AT_=-88.,-150.,-110.
GI_,PU_=2.,.054
GU0_,GU1_,GU2_=14.,34.,50.
SC0_,SC1_,SC2_=64.,96.,102.; SC3_=118.
BAC0_=120.; BAC1_=BAC0_+32; LAS_=BAC1_+10; PRE_=LAS_+22
SV_=colpi(PRE_+6,GI_*360.,A1_,A2_,[(9,6),(9,6),(8,6),(8,5)]); LIB_=SV_.fine; RIP_=LIB_+7
GIU_,LAT_,VERS_,SCO_=RIP_+13,RIP_+24,RIP_+46,RIP_+70
PRO_=SCO_+20; PUL_=PRO_+20; FPU_=PUL_+76; POS_=FPU_+28
GUA_=POS_+22; FGU_=GUA_+38
SU_=FGU_+6; AVV0_=SU_+30; AV_=colpi(AVV0_+7,GI_*360.-A1_+A2_,A2_,A1_,[(10,6),(9,6),(8,5)]); QU0_=AV_.fine+12; QU1_=QU0_+6; STR_=QU1_+18; FIN_=STR_+10

CA0_,CA1_,CA2_,CA3_=FIN_,FIN_+17,FIN_+38,FIN_+84
VB0_=CA3_+20; VB1_=VB0_+20; VB2_=VB1_+4; VB3_=VB2_+38
FO0_=VB3_+8; FO1_=FO0_+28; FO2_=FO1_+12; FO3_=FO2_+18
TR0_=FO3_+4; TR1_=TR0_+16; AP0_=TR1_+2; N0P_=100
TOT_=int(AP0_+N0P_)
C1_,C2_,C3_,C4_,C5_,C6_,CT_=16.,38.,82.,94.,138.,156.,182.
CEN4=np.array([0,0,ZE4-.50]); CENc=np.array([0,CEN4[2]*10,0])
def _spalle(i,v):
    k=[t for t,_ in v]; j=max(0,min(len(k)-2,int(np.searchsorted(k,i,side='right'))-1)); return np.array(v[j][1],float)+(np.array(v[j+1][1],float)-np.array(v[j][1],float))*passo_u(i,k[j],k[j+1])
SD_=lambda i: _spalle(i,[(0,(22,-42,96)),(GU0_,(22,-42,90)),(GU1_,(22,-42,68)),(GU2_,(22,-42,68)),(SC0_,(22,-44,100)),(BAC0_,(22,-38,104)),(BAC1_,(22,-40,64)),(LAS_,(21,-42,62)),(PRE_,(20,-46,57)),(RIP_,(20,-46,57)),(LAT_+8,(23,-32,58)),(SCO_,(23,-32,58)),(PRO_,(20,-42,62)),(SU_,(20,-42,62)),(AVV0_,(20,-46,57)),(CA3_,(20,-46,57)),(VB1_,(22,-40,64)),(VB2_,(22,-40,64)),(VB3_,(22,-38,106)),(FO0_,(22,-38,100)),(FO1_,(21,-34,66)),(FO2_,(21,-34,66)),(FO3_+4,(22,-44,98))])
SS_=lambda i: _spalle(i,[(0,(-22,-42,96)),(GU0_,(-22,-42,90)),(GU1_,(-22,-42,68)),(GU2_,(-22,-42,68)),(SC0_,(-24,-42,92)),(SC1_,(-23,-40,62)),(SC2_,(-23,-40,62)),(BAC0_,(-22,-38,104)),(BAC1_,(-22,-40,64)),(LAS_,(-22,-40,62)),(PRE_,(-22,-41,58)),(LIB_,(-22,-41,58)),(LIB_+34,(-23,-40,60)),(SCO_,(-23,-40,60)),(PRO_,(-22,-40,62)),(SU_,(-22,-40,62)),(AVV0_,(-22,-41,58)),(CA3_,(-22,-41,58)),(VB1_,(-22,-40,64)),(VB2_,(-22,-40,64)),(VB3_,(-22,-38,106)),(VB3_+20,(-22,-44,110))])
FD_=lambda i: (lambda u: (np.array([.8,-.55,.1])*(1-u)+np.array([.95,.10,0.])*u,.35+1.6*u))(passo_u(i,LAT_-6,VERS_-2)*(1-passo_u(i,SCO_+2,PRO_)))
FS_=lambda i: (lambda u: (np.array([-.8,-.55,.1])*(1-u)+np.array([-.95,.05,0.])*u,.35+1.6*u))(passo_u(i,FPU_-4,POS_-4)*(1-passo_u(i,FGU_+2,AVV0_-6)))
def _boc(az,el): return np.array([math.sin(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el)),math.cos(math.radians(az))*math.cos(math.radians(el))])
PUL_BOC,PUL_SP,PUL_C=(-42.,62.),-26.,(4.5,-50.,15.5)
_az=188.; _dv=np.array([math.cos(math.radians(_az)),0,-math.sin(math.radians(_az))]); R_VER=rot3(np.cross([0,1.,0],_dv),114.)
BOC=_boc(*PUL_BOC); R_PUL=rot3(np.cross([0,1.,0],BOC),90.-PUL_BOC[1])@rot3((0,1,0),PUL_SP)
from scipy.spatial.transform import Rotation as _Ro, Slerp as _Sl
def mescola(Ra,Rb,u): return _Sl([0,1],_Ro.from_matrix([Ra,Rb]))(min(1.,max(0.,u))).as_matrix()
P_LIB=np.array([0,-10*PU_*GI_,0]); P_GIU=np.array([0,-9.4,0.]); P_LAT=np.array([-5.,-9.4,7.]); P_VER=np.array([-5.6,-8.8,8.5]); P_PUL=np.array(PUL_C)-CENc; P_ALT=np.array([0,-10.4,.5])
def _sp(p,R=np.eye(3)): return mat4(R,np.array(p,float)+CENc-R@CENc)
def coppa(i):
    if i<=LIB_: G,a,ap=SV_(i); return G/360.,_sp((0,-10*PU_*G/360.,0)),a,ap
    if i<=PRO_:
        if i<=RIP_: w_=fra1(i,LIB_,RIP_); return GI_,_sp(P_LIB),A2_+(AT_-A2_)*liscio(w_),math.sin(math.pi*w_)**.7
        p=P_LIB+(P_GIU-P_LIB)*passo_u(i,RIP_,GIU_); p=p+(P_LAT-p)*passo_u(i,GIU_-3,LAT_); p=p+(P_VER-p)*passo_u(i,LAT_,VERS_); R=mescola(np.eye(3),R_VER,passo_u(i,LAT_-3,VERS_)); sc=math.sin((i-VERS_-3)*1.05)*.8*min(1,(i-VERS_-3)/3.)*min(1,max(0,(SCO_-5-i)/3.)) if VERS_+3<i<SCO_-5 else 0.
        u=passo_u(i,SCO_,PRO_); return GI_,_sp(p+(P_PUL-p)*u+np.array([0,sc,sc*.3]),mescola(R,R_PUL,u)),AT_,0.
    if i<=SU_: return GI_,_sp(P_PUL,R_PUL),AT_,0.
    if i<=AVV0_: u=passo_u(i,SU_,SU_+20); p=P_PUL+(P_ALT-P_PUL)*u; p=p+(P_LIB-p)*passo_u(i,SU_+18,AVV0_); return GI_,_sp(p,mescola(R_PUL,np.eye(3),u)),AT_,0.
    if i<=AVV0_+6: w_=fra1(i,AVV0_,AVV0_+6); return GI_,_sp(P_LIB),AT_+(A2_-AT_)*liscio(w_),math.sin(math.pi*w_)**.7
    if i>AV_.fine:
        a0=AV_(AV_.fine)[1]; w_=fra1(i,AV_.fine+3,QU0_)
        if i<QU1_: G=GI_*360.-(A1_-A2_); a,ap=a0+(A2_-a0)*liscio(w_),math.sin(math.pi*w_)**.7
        else: u=liscio(fra1(i,QU1_,STR_)); G=GI_*360.-(A1_-A2_)*(1-u); a,ap=A2_+(A1_-A2_)*u,0.
        return GI_-G/360.,_sp((0,-10*PU_*(GI_-G/360.),0)),a,ap
    G,a,ap=AV_(i); return GI_-G/360.,_sp((0,-10*PU_*(GI_-G/360.),0)),a,ap
def bic_mondo(i): g,I,_,_=coppa(i); return inB(I)@Matrix.Rotation(-2*math.pi*g,4,'Z')@T4
# ---------- L'ACQUA: il conto si fa con questo movimento. Comincia un poco prima che il bicchiere sia libero
I0A_=LIB_-26; N0A_=int(PRO_-I0A_+14)
def acqua_unico():
    S=sotto_v4(bac=BAC); bpy.context.view_layer.update(); T=[o for o in bpy.data.objects if o.type=='MESH' and o.get('nome') in ('sifone','ghiera','tubo') and o is not S.bic and o.parent is not S.bic]; print('pezzi fermi',[o.name for o in T],flush=True)
    fl=FX.Flusso('unico1',(-1.95,-1.60,-7.32),(1.95,1.30,-3.55),dx=.04,passi=2*N0A_-1,assesta=10,ss=4,flip=.90); fl.solido(*T); fl.solido(S.bac,spess=.012); fl.forma(lambda P: P[:,2]+7.26); fl.corpo(S.bic,lambda k: bic_mondo(I0A_+k/2.),spess=.012); fl.riempi((-.45,-.45,-5.12),(.45,.45,-3.92),lambda P: np.hypot(P[:,0],P[:,1])<.345); k1=2*(LIB_-I0A_); fl.fonte((0,0,-3.70),.12,(0,0,-5.2),da=k1+10,a=k1+76,apre=14,agita=.03); fl.lancia(fili=2); os.environ.get('SOLO') or FX.pelli('unico1')
R_ACQUA['unico1']=acqua_unico
# ---------- LE MANI
def fra_due(k,A,B,arco=(0,0,0),apre=.8):
    k=min(1.,max(0.,k)); e=liscio(k); T=_N27['slerpT'](A[1],B[1],e); T[:3,3]+=np.array(arco,float)*math.sin(math.pi*k); o=min(1.,k/.18)*min(1.,(1-k)/.22); return A[0]*(1-e)+B[0]*e+_N27['APRE10']*.55*apre*o,T
class Gesti:
    SCT=asse_y((.58,.045,.81),(-41.,-70.3,-11.)); SCB=asse_y((-.46,.87,.16),(-12.6,-70.6,8.)); MAN=20.6; CORTO=.78
    def __init__(s,D,L):
        s.D,s.L=D,L; s.pL=presa_cil(L,'bottiglia_tiene',3.45,parla=False); s.pD=presa_cil(D,'bottiglia_tiene',3.75,parla=False); s.vL=vera('bottiglia_tiene','left')[1]@s.pL[3]; s.vD=vera('bottiglia_tiene','right')[1]@s.pD[3]; s.pS=presa_cil(L,'scovolo3',.80,parla=False,palmo=False)
        c=min(((gomiti(L,s.pL[0],metti_cil(s.pL,(0,-38.6,0),(0,1,0),roty(s.vL,a)),SS_(PRE_),(-.8,-.55,.1),36)[2],a) for a in range(84,121,6))); s.TL0=metti_cil(s.pL,(0,-38.6,0),(0,1,0),roty(s.vL,c[1])); s.aL=c[1]
        s.BASE=mat4(R_PUL,P_PUL+CENc-R_PUL@CENc); s.fondo=(s.BASE@np.array([0,Q['fondo']*10+.6,0,1.]))[:3]
        M=s.dentro(1.5,0); s.alto=s.comodo(M,SS_(PUL_),np.array([-.63,.2,-.75])); s.giu=s.comodo(s.SCT,SS_(POS_),np.array([-.55,.7,.45])); s.giuB=s.comodo(s.SCB,SS_(POS_),np.array([-.4,.7,.5]),((-.95,.05,0.),1.9)); s._dito()
        s.mostra={k:(vera('vasca_sx',k)[0]*.6+vera('pizzico_sopra',k)[0]*.4,_N27['palmo_a'](m,(q*.20,.62,-.75),(q*.62,-.55,-.30),(-q*10.5,-58.,16.))) for k,m,q in (('left',L,1.),('right',D,-1.))}
        s.gT=s.bordo('left',5.,SCO_-20)
        g,T=s.bordo('left'); s.gB=dict(left=(g,T),right=s.bordo('right')); s.gB2=dict(left=s.bordo('left',-5.,VB1_),right=s.bordo('right',-5.,VB1_))
        s.pC=presa_cil(D,'bottiglia_tiene',4.80,parla=False); s.vC=vera('bottiglia_tiene','right')[1]@s.pC[3]; v=roty(s.vC,0); v/=np.linalg.norm(v); s.CAF=np.linalg.inv(metti_cil(s.pC,(0,0,0),(0,1,0),v))@mat4(np.c_[v-np.array([0,1.,0])*v[1],np.array([0,1.,0]),np.cross(v,(0,1.,0))]/np.linalg.norm(np.c_[v-np.array([0,1.,0])*v[1],np.array([0,1.,0]),np.cross(v,(0,1.,0))],axis=0),(0,0,0)); s.fuoriC=mat4(rot3((1,0,0),-25.),(0,0,0))@metti_cil(s.pC,(16,-78,46),(0,1,0),roty(s.vC,-100))
        s.pF=presa_cil(L,'bottiglia_tiene',4.02,parla=False); s.pT=presa_cil(L,'bottiglia_tiene',2.30,parla=False); s.vF=vera('bottiglia_tiene','left')[1]@s.pF[3]; s.vT=vera('bottiglia_tiene','left')[1]@s.pT[3]; s.fuoriF=metti_cil(s.pF,(-20,-80,44),(.2,.95,-.2),roty(s.vF,108)); s.fuoriT=metti_cil(s.pT,(-20,-80,44),(.2,.95,-.2),roty(s.vT,108))
        s.gF=s.sul_foglio()
    def vivo(s,A,i): k=min(1,max(0,(i-GU1_)/4.))*min(1,max(0,(GU2_-i)/4.)); return A[0]+_N27['APRE10']*.30*k*math.sin((i-GU1_)*.42),A[1]
    def bordo(s,lato,dz=0.,t=None):
        m=s.L if lato=='left' else s.D; _,R,_=vera('vasca_sx',lato); sg=-1. if lato=='left' else 1.; t=BAC1_ if t is None else t; A=np.array([[1.,0,0],[0,0,1.],[0,-1.,0]]); z=2.5+dz; w=lambda y: sg*(18.55-.19*(-61.6-y)); n=(-sg,-.15,0)
        cont=dict(i=((w(-63.0),-63.0,z-5.5),(1.6,.5,.12),n),m=((w(-64.8),-64.8,z-6.2),(1.6,.5,.12),n),a=((w(-66.6),-66.6,z-5.6),(1.6,.5,.12),n),p=((w(-68.2),-68.2,z-4.2),(1.6,.4,.12),n),t=((sg*17.75,-61.25,z-1.5),(1.6,1.6,.12),(sg*.6,-.8,0)))
        def fuori(P): y=np.clip(P[:,1],-72.6,-61.1); d=sg*P[:,0]-(18.55-.19*(-61.6-y)); return np.where(P[:,1]>-61.2,np.maximum(d,P[:,1]+61.2),d)
        S_=(SS_ if sg<0 else SD_)(t); g,T,no=appoggia(m,'vasca_sx',A@R,cont,None,palmo=fuori,giri=[(-sg*q,0,sg*r) for q in (30,55,80) for r in (-20,0,20)],polso=lambda g,T: min(9.,gomiti(m,g,T,S_,(sg*.8,-.55,.1),16)[2])); s.nota=getattr(s,'nota',[])+[(lato,'orlo',no,gomiti(m,g,T,S_,(sg*.8,-.55,.1),36)[1])]; return g,T
    def comodo(s,M,S_,prima,fu=((-.8,-.55,.1),.35)):
        a=M[:3,1]; c=M[:3,3]+a*s.MAN; u=np.cross(a,(.1,.2,1.)); u/=np.linalg.norm(u); v=np.cross(a,u); best=None; pr=np.array(prima,float); pr=pr-a*(pr@a); pr/=np.linalg.norm(pr)+1e-9
        for k in range(0,360,8):
            w=u*math.cos(math.radians(k))+v*math.sin(math.radians(k)); q=gomiti(s.L,s.pS[0],metti_cil(s.pS,c,a,w),S_,fu[0],18,peso=fu[1]); e=q[2]+1.2*(1-float(w@pr))
            if best is None or e<best[0]: best=(e,w)
        return best[1]
    def presaS(s,M,palmo): a=M[:3,1]; return s.pS[0],metti_cil(s.pS,M[:3,3]+a*s.MAN,a,palmo)
    def dentro(s,su,giro): return asse_y(BOC,s.fondo+BOC*(.6+su),giro,su=(1.,0,0.))
    def riposo(s,m,P,D,W): return vera('pizzico_sopra','right' if m.dx else 'left')[0],_N27['palmo_a'](m,D,W,P)
    def bacinella(s,i): return 46.*(1-passo_u(i,BAC0_,BAC1_))+48.*passo_u(i,VB2_,VB3_)
    def destra(s,i):
        gi,I,a,ap=coppa(i); v=roty(s.vD,a); v/=np.linalg.norm(v); T=I@metti_cil(s.pD,(0,-49.2,0),(0,1,0),v); g=s.pD[0]+_N27['APRE10']*.55*ap; T=T.copy(); T[:3,3]+=I[:3,:3]@v*ap; B=(g,T)
        if i<BAC0_: 
            E0=s.riposo(s.D,(17,-80,52),(-.30,.40,-.86),(-.75,-.45,-.2)); E1=s.mostra['right']; T=s.gB['right'][1].copy(); T[2,3]+=46.
            if i<=GU1_: return fra_due(fra1(i,GU0_,GU1_),E0,E1,(2,2,0),0.)
            if i<=GU2_: return s.vivo(E1,i)
            return fra_due(fra1(i,GU2_,GU2_+24),s.vivo(E1,GU2_),(s.gB['right'][0],T),(4,-2,2),0.)
        if i<LAS_-6: g,T=s.gB['right']; T=T.copy(); T[2,3]+=s.bacinella(i); return g,T
        if i<PRE_: return fra_due(fra1(i,LAS_-6,PRE_-3),s.gB['right'],B,(5,3,8))
        if i<=CA0_: return B
        FU=s.riposo(s.D,(17,-78,46),(-.30,.40,-.86),(-.75,-.45,-.2))
        FU=(s.pC[0],s.fuoriC)
        if i<=CA1_: return fra_due(fra1(i,CA0_,CA1_-1),B,FU,(3,-1,4))
        if i<=CA2_: return fra_due(fra1(i,CA1_,CA2_),(s.pC[0],s.fuoriC),s.carta(CA2_),(2,2,2),0.)
        if i<=CA3_: return s.carta(i)
        if i<=VB0_: return fra_due(fra1(i,CA3_,VB0_),s.carta(CA3_),(s.pC[0],s.fuoriC),(2,2,2),0.)
        g,T=s.gB2['right']
        if i<=VB1_: return fra_due(fra1(i,VB0_+1,VB1_),FU,(g,T),(3,4,2))
        if i<=VB3_: T=T.copy(); T[2,3]+=s.bacinella(i); return g,T
        g,T=s.gF
        if i<=FO0_: T2=s.gB2['right'][1].copy(); T2[2,3]+=48.; T3=T.copy(); T3[2,3]+=50.; return fra_due(fra1(i,VB3_,FO0_),(s.gB2['right'][0],T2),(g,T3),(0,0,0),0.)
        if i<=FO2_: T=T.copy(); T[2,3]+=s.foglio(i)[1]; T[0,3]+=s.foglio(i)[0]; return g,T
        return fra_due(fra1(i,FO2_,FO3_),(g,(lambda M: (M.__setitem__((2,3),M[2,3]+s.foglio(FO2_)[1]),M.__setitem__((0,3),M[0,3]+s.foglio(FO2_)[0]),M)[2])(T.copy())),FU,(2,5,3))
    def foglio(s,i): u=passo_u(i,FO0_,FO1_); return 5.5*math.sin(math.pi*fra1(i,FO1_,FO2_))*0+3.*(1-u),50.*(1-u)+7.*(liscio(fra1(i,FO1_,FO2_)))
    def carta(s,i):
        t=fra1(i,CA2_+2,CA3_-2)*2; k=int(min(1,t)); u=t-k; ca=lambda x: liscio(x); y=[-46.0,-49.6,-46.6][k]+([-49.6,-46.6][k]-[-46.0,-49.6][k])*ca(u); a=[-84,-148,-92][k]+([-148,-92][k]-[-84,-148][k])*ca(u); v=roty(s.vC,a); return s.pC[0],metti_cil(s.pC,(0,y,0),(0,1,0),v)
    def carta_dove(s,i):
        if not CA1_<=i<=VB0_: return None
        return s.destra(i)[1]@s.CAF
    def scov(s,i):
        if i<SC1_: u=passo_u(i,SC0_,SC1_); M=_N27['slerpT'](asse_y((.35,.55,.76),(-34.,-66.,40.)),s.SCT,u); M[:3,3]+=np.array([0,5.,0.])*math.sin(math.pi*u)**2; return M,s.giu
        if i<=PRO_-6: return s.SCT,s.giu
        if i>=POS_: M=s.SCB.copy(); M[2,3]+=s.bacinella(i) if i>VB2_ else 0.; return M,s.giuB
        if i<=PUL_+2: u=passo_u(i,PRO_-6,PUL_+2); M=_N27['slerpT'](s.SCT,s.dentro(12.,0),u); M[:3,3]+=np.array([-5,-3.,4.])*math.sin(math.pi*u); return M,s.giu*(1-u)+s.alto*u
        if i<=FPU_: t=(i-PUL_-2)/12.; return s.dentro(12.*(1-liscio(t/.6)) if t<.6 else 3.2*(.5-.5*math.cos(2*math.pi*(t-.6))),40*math.sin(2*math.pi*max(0,t-.6)*.55)),s.alto
        u=passo_u(i,FPU_,POS_)
        if u<.42: return s.dentro(13*u/.42,0),s.alto
        w=(u-.42)/.58; M=_N27['slerpT'](s.dentro(13.,0),s.SCB,w); M[:3,3]+=np.array([-3,3.,2.])*math.sin(math.pi*w); return M,s.alto*(1-w)+s.giuB*w
    def _anello(s,th): x_=np.cross(BOC,(0,1,0)); x_/=np.linalg.norm(x_); x_=x_ if x_[0]>0 else -x_; y_=np.cross(BOC,x_); y_=y_ if y_[1]>0 else -y_; bo=(s.BASE@np.array([0,(Q['testa1']+.06)*10,0,1.]))[:3]+BOC*s.alg; return bo+(x_*math.cos(th)+y_*math.sin(th))*3.3
    def _dito(s):
        g,R0,_=vera('dito_bordo','left'); P,_,C,r=s.L.punti(g,np.eye(4)); P={k:np.array(v) for k,v in P.items()}; C=np.array(C); M=s.L.giunti(g); no=np.array(M[s.L.ix['index-finger-phalanx-proximal']])[:3,3]*100; best=None; pt=s._anello(math.radians(170)); S_=SS_(GUA_)
        for rx in range(20,111,15):
            for ry in range(-60,61,20):
                for rz in range(-70,21,15):
                    R=rot3((0,1,0),ry)@rot3((0,0,1),rz)@rot3((1,0,0),rx)@R0; T=mat4(R,pt-R@P['i']); v=R@(P['i']-no); v/=np.linalg.norm(v); giu=float(v@-BOC)
                    if giu<.45: continue
                    X=(C-0)@R.T+T[:3,3]; h=(X-pt)@BOC; q=X-pt; ax=np.linalg.norm(q-np.outer(h,BOC),axis=1); c=gomiti(s.L,g,T,S_,(-.95,.05,0.),24,peso=1.9); e=c[2]+3*max(0,.75-giu)+.4*float(np.maximum(0,.8-((R@s.L.palmo.T).T+T[:3,3]-pt)@BOC).max())
                    if best is None or e<best[0]: best=(e,R,(rx,ry,rz),c[1],round(giu,2))
        s.Rd,s.gd,s.Pd=best[1],g,P['i']; s.nota=getattr(s,'nota',[])+[('dito',*best[2:],round(best[0],2))]
    def dito(s,i): t=passo_u(i,GUA_,FGU_-3); return s.gd,mat4(s.Rd,s._anello(math.radians(215-110*t))-s.Rd@s.Pd)
    alg=0.
    def sinistra(s,i):
        P1=(s.pL[0],s.TL0)
        if i<BAC0_:
            E0=s.riposo(s.L,(-17,-80,52),(.30,.40,-.86),(.75,-.45,-.2)); E1=s.mostra['left']; T=s.gB['left'][1].copy(); T[2,3]+=46.; M0=s.scov(SC0_)
            if i<=GU1_: return fra_due(fra1(i,GU0_,GU1_),E0,E1,(-2,2,0),0.)
            if i<=GU2_: return s.vivo(E1,i)
            if i<=SC0_: return fra_due(fra1(i,GU2_,SC0_),s.vivo(E1,GU2_),s.presaS(*M0),(-4,-2,2),0.)
            if i<=SC2_: return s.presaS(*s.scov(i))
            if i<=SC2_+7: g,T1=s.presaS(*s.scov(SC2_)); return g+_N27['APRE10']*.55*liscio(fra1(i,SC2_,SC2_+6)),T1
            g,T1=s.presaS(*s.scov(SC2_)); return fra_due(fra1(i,SC2_+7,BAC0_),(g+_N27['APRE10']*.55,T1),(s.gB['left'][0],T),(-2,5,4),0.)
        if i<LAS_-6: g,T=s.gB['left']; T=T.copy(); T[2,3]+=s.bacinella(i); return g,T
        if i<PRE_-2: return fra_due(fra1(i,LAS_-6,PRE_-4),s.gB['left'],P1,(-5,3,8))
        if i<=LIB_+8: return P1
        if i<=LIB_+34: return fra_due(fra1(i,LIB_+8,LIB_+34),P1,s.gT,(-5,3,7))
        if i<=SCO_-4: return s.gT
        if i<=PRO_-6: return fra_due(fra1(i,SCO_-4,PRO_-6),s.gT,s.presaS(s.SCT,s.giu),(-2,4,3))
        if i<=POS_: M,w=s.scov(i); return s.presaS(M,w)
        if i<GUA_: return fra_due(fra1(i,POS_,GUA_),s.presaS(s.SCB,s.giuB),s.dito(GUA_),(-3,3,3))
        if i<=FGU_: return s.dito(i)
        if i<=AVV0_-2: return fra_due(fra1(i,FGU_,AVV0_-3),s.dito(FGU_),P1,(-6,0,9))
        FU=s.riposo(s.L,(-20,-78,46),(.40,.40,-.82),(.75,-.45,-.2))
        if i<=CA3_: return P1
        if i<=VB0_+2: return fra_due(fra1(i,CA3_,VB0_+2),P1,FU,(-3,-1,4))
        g,T=s.gB2['left']
        if i<=VB1_: return fra_due(fra1(i,VB0_+2,VB1_),FU,(g,T),(-3,4,2))
        if i<=VB3_: T=T.copy(); T[2,3]+=s.bacinella(i); return g,T
        T=T.copy(); T[2,3]+=48.; return fra_due(fra1(i,VB3_,VB3_+18),(g,T),s.riposo(s.L,(-26,-86,70),(.40,.40,-.82),(.75,-.45,-.2)),(0,0,0))
    def sul_foglio(s):
        m=s.D; _,R,_=vera('carta','right'); A=np.array([[1.,0,0],[0,0,1.],[0,-1.,0]]); y=-72.35; cont={k:((x,y,z),(.15,1.6,.15),(0,-1,0)) for k,x,z in (('i',3.,-6.),('m',5.5,-7.2),('a',8.,-6.4),('p',10.4,-4.),('t',.5,.5))}
        g0=vera('carta','right')[0].copy(); g0[0:4]=[8.,g0[5]*.9,g0[6]+4,g0[7]+2]; g0[12:16]=[-9.,g0[9]*.8,g0[10]+6,g0[11]+3]; g,T,no=appoggia(m,'carta',A@R,cont,None,g0=g0,libera=9.,gira=30.,palmo=lambda P: P[:,1]-(y-.1),giri=[(q,0,0) for q in (-20,0,20)],polso=lambda g,T: min(9.,gomiti(m,g,T,SD_(FO1_),(.8,-.4,.1),16)[2])); s.nota=getattr(s,'nota',[])+[('foglio',no,gomiti(m,g,T,SD_(FO1_),(.8,-.4,.1),36)[1])]; T=T.copy(); T[2,3]+=6.; return g,T
    def sin_c(s,j):
        A=s.presaS(s.SCB,s.giuB); F=(s.pF[0],s.fuoriF)
        if j<=C1_: g,T=A; k=liscio(fra1(j,0,5)); return fra_due(fra1(j,3,C1_),(g+_N27['APRE10']*.55*k,T),F,(-4,4,3),0.) if j>3 else (g+_N27['APRE10']*.55*k,T)
        if j<=C2_: return fra_due(fra1(j,C1_,C2_),F,s.stro(C2_)[:2],(-3,2,3),0.)
        if j<=C5_: return s.stro(j)[:2]
        if j<=C6_: g,T=s.stro(C5_)[:2]; return fra_due(fra1(j,C5_,C6_),(g,T),(s.pT[0],s.fuoriT),(-4,-2,3),0.)
        return fra_due(fra1(j,C6_,CT_),(s.pT[0],s.fuoriT),s.dito(GUA_),(-4,4,4),.8)
    def stro(s,j):
        u=liscio(fra1(j,C3_,C4_)); g=s.pF[0]*(1-u)+s.pT[0]*u; y=-43.9+(-48.4+43.9)*u; t0=fra1(j,C2_+1,C3_-1)*4 if j<=C3_ else fra1(j,C4_+1,C5_-1)*4; k=min(3,int(t0)); w=liscio(t0-k); a0,a1=(84.,132.) if k%2==0 else (132.,84.); a=a0+(a1-a0)*w; y-=(.7*math.sin(math.pi*min(1,t0/4))**2 if j<=C3_ else 1.0*t0/4); r=3.86*(1-u)+2.12*u
        TF=metti_cil(s.pF,(0,y,0),(0,1,0),roty(s.vF,a)); TT=metti_cil(s.pT,(0,y,0),(0,1,0),roty(s.vT,a)); return g,_N27['slerpT'](TF,TT,u),r,y,a
    def carta_c(s,j):
        if not C1_<=j<=C6_: return None
        if j<=C2_: g,T,r,y,a=s.stro(C2_)
        elif j>=C5_: g,T,r,y,a=s.stro(C5_)
        else: g,T,r,y,a=s.stro(j)
        v=roty(s.vF*(1-liscio(fra1(j,C3_,C4_)))+s.vT*liscio(fra1(j,C3_,C4_)),a); v=np.array([v[0],0,v[2]]); v/=np.linalg.norm(v); M=mat4(np.c_[v,np.array([0,1.,0]),np.cross(v,(0,1.,0))],(0,y,0)); return s.sin_c(j)[1]@np.linalg.inv(T)@M,r
    def braccia(s,i0,i1,ins=False):
        from scipy.ndimage import gaussian_filter1d as gf; s.i0=int(i0)-14; N=int(i1)+15-s.i0; s.E={}; s.pol={}
        MU=lambda E_: 30*max(0.,(E_[0]-21.8)/4.)**2
        for k,m,f,S_,fu in (('d',s.D,s.destra,SD_,FD_),('s',s.L,s.sinistra,SS_,FS_)):
            T_=[min(TOT_+10,max(0,s.i0+j)) for j in range(N)]
            if ins: T_=[min(CT_,max(0,s.i0+j)) for j in range(N)]; SC_=lambda i: _spalle(i,[(0,SS_(POS_)),(C1_-2,(-24,-46,100)),(C2_-4,(-22,-41,59)),(C5_,(-22,-41,59)),(C6_-1,(-24,-46,100)),(CT_-5,SS_(GUA_))]); s.SC_=SC_; f,S_,fu=(lambda i: s.destra(POS_),lambda i: SD_(POS_),lambda i: FD_(POS_)) if k=='d' else (s.sin_c,SC_,lambda i: (lambda u: (np.array([-.8,-.55,.1])*(1-u)+np.array([-.95,.05,0.])*u,.35+1.6*u))(max(1-passo_u(i,2,C1_-2),passo_u(i,C6_+4,CT_-2))))
            E,po=strada_gomito(m,[(*f(i),S_(i)) for i in T_],lambda j: fu(T_[j]),muro=MU if k=='d' else None); s.E[k]=gf(E,2.2,axis=0,mode='nearest'); s.pol[k]=po
        return s
    def gom(s,k,i): x=min(len(s.E[k])-1.001,max(0,i-s.i0)); j=int(x); return s.E[k][j]*(1-x+j)+s.E[k][j+1]*(x-j)
def carta_mano():
    nu,nv=170,110; U_,V_=[a.ravel() for a in np.meshgrid(np.linspace(-1,1,nu),np.linspace(-1,1,nv))]; cre=lambda a,b,s_,k: np.array([1-min(1.,abs(rum(u*a+4,v*b+k,s_,3))*3.2) for u,v in zip(U_,V_)]); c1=cre(2.6,1.3,.8,1.7); c2=cre(6.5,3.1,.8,7.3); c3=cre(13.,8.,.8,3.1); lar=np.array([rum(u*2.2,v*1.2+9,.8,3) for u,v in zip(U_,V_)])
    al=np.clip(np.abs(V_)-.55,0,1)/.45; th=U_*(2.55+.10*np.sin(V_*3))+.06*np.sin(V_*7+U_*3); r=4.56+.04+.26*c1**4+.13*c2**3+.05*c3**2+al**1.6*(.42+1.1*np.maximum(0,lar))*(V_<0)+al**1.6*(.18+.5*np.maximum(0,lar))*(V_>0)+1.6*np.clip(np.abs(U_)-.82,0,1)**1.1; y=V_*4.5+.40*np.sin(U_*4)+.30*al*np.sign(V_)*np.sin(U_*11+1)
    m,n=mat('carta_u',c=(.90,.90,.885),r=.93); tc=n('ShaderNodeTexCoord'); v=n('ShaderNodeTexVoronoi',{'Vector':tc.outputs['Object'],'Scale':1.7}); b=n('ShaderNodeBump',{'Height':v.outputs[0],'Strength':.35,'Distance':.025}); n.su('Normal',b.outputs[0]); T=m.node_tree; mk=T.nodes.new('ShaderNodeValue'); mk.name='macchia_u'; mk.outputs[0].default_value=0.; t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':.62,'Detail':6.0,'Roughness':.62}); q=n('ShaderNodeMapRange',{'Value':n('ShaderNodeMath',{0:t.outputs[0],1:mk.outputs[0]},operation='ADD').outputs[0],'From Min':.70,'From Max':.90}); x=n('ShaderNodeMix',{0:q.outputs[0]},data_type='RGBA'); x.inputs[6].default_value=(.90,.90,.885,1); x.inputs[7].default_value=(.23,.17,.085,1); n.su('Base Color',x.outputs[2])
    o=oggetto('tampone',np.c_[r*np.cos(th),y,r*np.sin(th)].tolist(),[(b_*nu+a,b_*nu+a+1,(b_+1)*nu+a+1,(b_+1)*nu+a) for b_ in range(nv-1) for a in range(nu-1)],m); o['nome']='carta'; q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.05; q.offset=1; carta_mano.macchia=lambda k: setattr(mk.outputs[0],'default_value',.42*k); return o
def foglio_u():
    m=bpy.data.materials.get('carta_pulita_u') or mat('carta_pulita_u',c=(.90,.90,.885),r=.92)[0]; nx,ny=60,50      # il foglio sotto al sifone è pulito: non prende le macchie della carta che strofina
    X=np.linspace(-14.,14.,nx); Z=np.linspace(-12.,12.,ny); V=[(x,.36+.16*math.sin(x*.22+.5)*math.cos(z*.17)+.10*math.sin(z*.5+x*.1)+.10*abs(rum(x*.25,z*.25,.3,3)),z) for z in Z for x in X]; F=[(j*nx+i,(j+1)*nx+i,(j+1)*nx+i+1,j*nx+i+1) for j in range(ny-1) for i in range(nx-1)]; o=oggetto('foglio',V,F,m); o['nome']='carta'; return o
def chiari_u(S):
    O=[o for o in bpy.data.objects if o.type=='MESH' and o.get('nome') in ('bicchiere','sifone','pescante','segno') and o.name!='guarnizione']+[S.V[k] for k in ('pescante',) if isinstance(S.V,dict) and k in S.V]; M=[]; vs=[]
    for o in {o.name:o for o in O}.values():
        for j,m in enumerate(o.data.materials):
            if m is None or 'gomma' in m.name or m.name in M: continue
            M.append(m.name); T=m.node_tree; ou=next(x for x in T.nodes if x.type=='OUTPUT_MATERIAL' and x.inputs[0].links); a=ou.inputs[0].links[0].from_socket; N_=lambda t: T.nodes.new('ShaderNode'+t); tr=N_('BsdfTransparent'); tr.inputs[0].default_value=(.93,.95,.96,1); gl=N_('BsdfGlossy'); gl.inputs['Roughness'].default_value=.06; lw=N_('LayerWeight'); lw.inputs[0].default_value=.30; q=N_('MapRange'); q.inputs['From Min'].default_value=0.; q.inputs['From Max'].default_value=1.; q.inputs['To Min'].default_value=.035; q.inputs['To Max'].default_value=.55; T.links.new(lw.outputs['Facing'],q.inputs['Value']); x=N_('MixShader'); T.links.new(q.outputs[0],x.inputs[0]); T.links.new(tr.outputs[0],x.inputs[1]); T.links.new(gl.outputs[0],x.inputs[2]); y=N_('MixShader'); v=N_('Value'); T.links.new(v.outputs[0],y.inputs[0]); T.links.new(a,y.inputs[1]); T.links.new(x.outputs[0],y.inputs[2]); T.links.new(y.outputs[0],ou.inputs[0]); v.outputs[0].default_value=0.; vs.append(v)
    def posa(k): [setattr(v.outputs[0],'default_value',.94*k) for v in vs]
    posa.pezzi=[o for o in {o.name:o for o in O}.values()]; return posa
def acqua_passa():
    def forma(P):
        x,y,z=P[:,0],P[:,1],P[:,2]; r=np.hypot(x,y); fo=-5.06; rb=np.minimum(.312,.17+np.sqrt(np.maximum(0,(z-fo)*.30))); A=np.minimum.reduce([rb-r,z-fo,-3.50-z]); U=np.minimum.reduce([.158-np.hypot(y,z+3.70),x-.10]); T1=np.minimum(.162-r,z+4.86); parete=np.minimum.reduce([r-.162,.196-r,z+4.85]); pieno=np.maximum.reduce([np.minimum(A,-np.where(z>-4.85,.196-r,-(z+4.85)-0*r)),np.minimum(U,r-.196),T1]); return pieno
    fl=FX.Flusso('unico2',(-.40,-.40,-5.16),(1.22,.40,-2.10),dx=.026,passi=2*N0P_-1,assesta=8,ss=5,flip=.90,nmax=600000); fl.forma(forma); fl.riempi((-.38,-.38,-5.14),(.38,.38,-3.86),None); fl.fonte((0,0,-2.25),.105,(0,0,-9.),da=8,a=2*(N0P_-26),apre=14,agita=.05); fl.buco((1.12,-.4,-4.2),(1.3,.4,-3.2)); fl.lancia(fili=2); os.environ.get('SOLO') or FX.pelli('unico2')
R_ACQUA['unico2']=acqua_passa
def melma_u():
    m,n=mat('melma_u',c=(.085,.066,.036),r=.20,coat=.7); tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':7.0,'Detail':7.0,'Roughness':.62}); x=n('ShaderNodeMix',{0:n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.40,'From Max':.62}).outputs[0]},data_type='RGBA'); x.inputs[6].default_value=(.30,.25,.16,1); x.inputs[7].default_value=(.050,.038,.020,1); n.su('Base Color',x.outputs[2]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.5,'Distance':.03}); n.su('Normal',b.outputs[0])
    T=m.node_tree; ou=next(q for q in T.nodes if q.type=='OUTPUT_MATERIAL'); a=ou.inputs[0].links[0].from_socket; N_=lambda t_: T.nodes.new('ShaderNode'+t_); v=N_('Value'); n2=N_('TexNoise'); n2.inputs['Scale'].default_value=4.2; n2.inputs['Detail'].default_value=5.; T.links.new(tc.outputs['Object'],n2.inputs['Vector']); s=N_('Math'); s.operation='SUBTRACT'; T.links.new(v.outputs[0],s.inputs[0]); T.links.new(n2.outputs[0],s.inputs[1]); q=N_('MapRange'); q.inputs['From Min'].default_value=-.03; q.inputs['From Max'].default_value=.03; T.links.new(s.outputs[0],q.inputs['Value']); y=N_('MixShader'); T.links.new(q.outputs[0],y.inputs[0]); T.links.new(N_('BsdfTransparent').outputs[0],y.inputs[1]); T.links.new(a,y.inputs[2]); T.links.new(y.outputs[0],ou.inputs[0]); O=[]
    for nome,r0,z0,z1,sp,dz in (('melma_tubo',.199,-4.865,-4.05,.036,.0),('melma_filetto',.3655,-4.375,-4.235,.0045,.0)):
        nu,nv=120,60; V=[(lambda th,z: (lambda r: (r*math.cos(th),r*math.sin(th),z+.035*rum(math.cos(th)*2.1+3,math.sin(th)*2.1,.8,3)*(1. if j==0 else 0.)))(r0+sp*max(.06,.55+1.3*rum(math.cos(th)*1.6+1.3*z,math.sin(th)*1.6+2.1*z,.9,4))*(1. if j else .35)))(2*math.pi*i/nu,z0+(z1-z0)*j/(nv-1)) for j in range(nv) for i in range(nu)]; F=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)]; o=oggetto(nome,V,F,m); o['nome']='melma'; O.append(o)
    def posa(k): v.outputs[0].default_value=.14+.80*k; [setattr(o,'hide_render',k<=.001) for o in O]
    posa.O=O; return posa
def velo_u(b):
    m=next(x for x in b.data.materials if x and x.name.startswith('grasso_d')); T=m.node_tree; o=next(x for x in T.nodes if x.type=='OUTPUT_MATERIAL'); a=o.inputs[0].links[0].from_socket; N_=lambda t: T.nodes.new('ShaderNode'+t); c=N_('BsdfPrincipled'); c.inputs['Base Color'].default_value=(.72,.72,.70,1); c.inputs['Roughness'].default_value=.36; tc=N_('TexCoord'); n=N_('TexNoise'); n.inputs['Scale'].default_value=5.; n.inputs['Detail'].default_value=6.; T.links.new(tc.outputs['Object'],n.inputs['Vector']); v=N_('Value'); s=N_('Math'); s.operation='SUBTRACT'; T.links.new(v.outputs[0],s.inputs[0]); T.links.new(n.outputs[0],s.inputs[1]); q=N_('MapRange'); q.inputs['From Min'].default_value=-.05; q.inputs['From Max'].default_value=.06; T.links.new(s.outputs[0],q.inputs['Value']); x=N_('MixShader'); T.links.new(q.outputs[0],x.inputs[0]); T.links.new(a,x.inputs[1]); T.links.new(c.outputs[0],x.inputs[2]); T.links.new(x.outputs[0],o.inputs[0])
    def posa(k): v.outputs[0].default_value=.20+.66*k
    return posa
def unico(da=0.,n=None,ins=False):
    S=sotto_v4(bac=BAC,sporco=True); anta(S); cam_bac(); bpy.context.view_layer.update(); D,L=man27('right'),man27('left'); D.H.cuff=L.H.cuff=5.0; tot=TOT_-da if n is None else n; G=Gesti(D,L).braccia(da,da+tot,ins); mel=melma_u(); mel(1. if ins or da<POS_ else 0.); w=FX.AcquaF('unico1',acqua_grigia()); w.o['nome']='acqua_bacinella'; pul=velo_u(S.bic)
    pb=contorno4([S.bic],np.eye(4)); pa=contorno4([S.corpo],None,lambda P: P[:,0]<.03); MT=[np.array(T4)]; D.H.duri=[lambda W: tondo4(D.H,W,pb,MT[0])]; L.H.duri=[lambda W: tondo4(L.H,W,pa,np.eye(4))]; MA=[Manica(m,m.H.materiali4()[2]) for m in (D,L)]
    for x in MA: x.O0=np.array(W0N27)[:3,3]
    cm_=carta_mano(); RCM=np.array([v.co[:] for v in cm_.data.vertices]); BCM=abs(RCM[:,2]).max()<abs(RCM[:,1]).max()*0; fg=foglio_u(); chi=chiari_u(S); w2=FX.AcquaF('unico2',acqua(sporca=.06,nome='acqua_p')); w2.o['nome']='acqua'; WB=w.o.matrix_world.copy()
    def calma(u):
        if not hasattr(calma,'V'):
            from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc
            w.posa(N0A_-1); me=w.o.data; V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); F=np.empty(len(me.polygons)*3,int); me.polygons.foreach_get('vertices',F); F=F.reshape(-1,3); N=len(V); k,l=cc(coo_matrix((np.ones(len(F)*2),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),(N,N)),directed=False); b=np.bincount(l).argmax(); F=F[l[F[:,0]]==b]; a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); nz=np.zeros(N); [np.add.at(nz,F[:,i],a[:,2]/(np.linalg.norm(a,axis=1)+1e-12)) for i in range(3)]; ct=np.bincount(F.ravel(),minlength=N); nz/=np.maximum(1,ct); su=ct>0; z=np.median(V[su&(nz>.8),2]); calma.V,calma.F,calma.z=V,F,z; calma.p=np.where(su&(V[:,2]>z-.07),1.,0.)
            m2=bpy.data.meshes.new('acqua_ferma'); m2.from_pydata([(0,0,0)]*N,[],F.tolist()); m2.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); m2.materials.append(me.materials[0]); calma.m=m2
        V=calma.V.copy(); V[:,2]+=(calma.z-V[:,2])*calma.p*liscio(u); calma.m.vertices.foreach_set('co',V.astype(np.float32).ravel()); calma.m.update(); w.o.data=calma.m; w.o.hide_render=False
    A_,sc=attrezzo('scovolino'); scO=A_.oggetti('a.scovolino'); bacO=[o for o in bpy.data.objects if o.get('nome')=='bacinella']; B0=[o.matrix_world.copy() for o in bacO]
    def anim(f):
        j_=f/1.25+da; i=POS_ if ins else j_; giri,I,_,_=coppa(i); S.bic.matrix_world=inB(I)@Matrix.Rotation(-2*math.pi*giri,4,'Z')@T4; MT[0]=np.array(inB(I)@T4)
        for m,k,h,S_,x in ((D,'d',G.destra,SD_,MA[0]),(L,'s',G.sinistra,SS_,MA[1])): g,T=G.sin_c(j_) if ins and k=='s' else h(i); E=G.gom(k,j_); m.posa(g,T,E); d_,p_=braccio_v(m,g,T); x.posa(p_+(E-p_)/np.linalg.norm(E-p_)*22.4,p_,G.SC_(j_) if ins and k=='s' else S_(i))
        q=G.bacinella(i); [setattr(o,'matrix_world',Matrix.Translation((0,-q*.1,0) if i>BAC0_-1 else (0,-9.,-3.))@M) for o,M in zip(bacO,B0)]; sc.matrix_world=cmM(G.scov(i)[0]@np.diag([1.,G.CORTO,1.,1.])); pul(fra1(i,PUL_+8,FPU_-6))
        k=int(round(i-I0A_)); setattr(w.o,'hide_render',True) if k<0 else w.posa(k) if k<N0A_-1 else calma((k-N0A_+1)/22.); w.o.matrix_world=Matrix.Translation((0,-q*.1,0) if i>VB2_ else (0,0,0))@WB
        c_=G.carta_c(j_) if ins else G.carta_dove(i); cm_.hide_render=c_ is None
        if ins and c_ is not None: Q_=RCM.copy(); q_=np.hypot(Q_[:,0],Q_[:,2]); z_=(c_[1]+q_-4.56)/q_; Q_[:,0]*=z_; Q_[:,2]*=z_; cm_.data.vertices.foreach_set('co',(np.c_[Q_[:,0],-Q_[:,2],Q_[:,1]*.86]*.1 if BCM else Q_).astype(np.float32).ravel()); cm_.data.update(); c_=c_[0]
        if c_ is not None: cm_.matrix_world=cmM(c_)
        carta_mano.macchia((.55*passo_u(j_,C2_+4,C3_)+.45*passo_u(j_,C4_+2,C5_-4)) if ins else .30*passo_u(i,CA2_+6,CA3_-4))
        if ins: mel(1-.55*passo_u(j_,C2_+4,C3_)-.45*passo_u(j_,C4_+2,C5_-4) if j_<C5_-3 else 0.)
        fg.hide_render=i<FO0_-2; fg.matrix_world=cmM(mat4(np.eye(3),(1.5+(3.*(1-passo_u(i,FO0_,FO1_))),-72.55,1.5+50.*(1-passo_u(i,FO0_,FO1_)))))
        chi(passo_u(i,TR0_,TR1_)); k2=int(round(i-AP0_)); w2.posa(min(max(0,k2),N0P_-1)) if i>=TR0_-1 else setattr(w2.o,'hide_render',True)

    tocca=lambda *T: any(a_<da+tot-1+.6 and b_>da-.6 for a_,b_ in T); via_=(VB2_-1,VB3_+2); chiaro_=(TR0_-2,TOT_+9); mob_=list(D.O+L.O if tocca((GU0_-1,VB3_+20),(VB3_,FO3_+2)) else [])
    if tocca((PRE_+5,FIN_+1),chiaro_): mob_+=[S.bic]+list(S.bic.children)
    if tocca((I0A_-1,I0A_+N0A_+25),via_): mob_+=[w.o]
    if tocca((SC0_-2,SC1_+1),(PRO_-7,POS_+1),via_): mob_+=scO
    if tocca((BAC0_-2,BAC1_+1),via_): mob_+=bacO
    if tocca((CA1_-1,VB0_+1)): mob_+=[cm_]
    if tocca((FO0_-3,FO1_+1)): mob_+=[fg]
    if tocca(chiaro_): mob_+=[w2.o]+[o for o in chi.pezzi if o not in mob_]
    if ins: mob_=list(L.O)+[cm_]+mel.O+[S.bic]*0
    d=dict(n=(tot-1)*PASSO+.01,anim=anim,camp=8,lastra=36,mobili=lambda f: list(mob_),mar=.03,fuori_no=('mano','bicchiere','guarnizione','acqua','acqua_bacinella','scovolino','bacinella','carta','sifone','pescante')); anim(0); GN.metti_nitrile(d,[L.H,D.H]); d['G']=G; return d
R['e04_unico']=unico
# ---------- LE FETTE: lo stesso filmato in pezzi da meno di quaranta fotogrammi, per farli girare insieme su tanti computer. L'ultimo fotogramma di una fetta è il primo di quella dopo
FETTE_=(lambda N: [(round(k*(TOT_-1)/N),round((k+1)*(TOT_-1)/N)) for k in range(N)])(int(math.ceil((TOT_-1)/36.)))
def _fetta(k,a,b):
    def r(): return unico(a,b-a+1)
    r.__name__=f'e04_u{k:02d}'; R[r.__name__]=r
[_fetta(k,a,b) for k,(a,b) in enumerate(FETTE_)]
def _fetta_c(k,a,b):
    def r(): return unico(a,b-a+1,True)
    r.__name__=f'e04_c{k:02d}'; R[r.__name__]=r
FETTC_=(lambda N: [(round(k*CT_/N),round((k+1)*CT_/N)) for k in range(N)])(5); [_fetta_c(k,a,b) for k,(a,b) in enumerate(FETTC_)]
R['e04_cx']=lambda: unico(0,int(CT_)+1,True)
