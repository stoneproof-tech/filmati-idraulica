# IL FILMATO DEL SIFONE, UNA RIPRESA SOLA: dove sta ogni mano in ogni momento (i = «mezzi dodicesimi»: 12 al secondo; il filmato a 24 usa i mezzi passi). I pezzi si muovono come prima (moto13.npz): cambiano le mani e il corpo.
# Tutto «come mano destra»: la sinistra è allo specchio (x cambiata di segno). Un gesto = presa (R,W,v): R mano->scena, W polso (cm), v angoli (21 + conca)
import sys,pickle,math; sys.path.insert(0,'/home/claude/corso/mani/mh'); from sifone13 import *
Z=np.load('/home/claude/corso/mani/mh/moto13.npz'); K_=dict(zip(Z['nomi'],Z['val'])); globals().update({k[:-1]:v for k,v in K_.items()}); BOC=Z['BOC']; R_PUL=Z['R_PUL']; CENc=Z['CENc']; P_PUL=Z['P_PUL']; FONDO=Z['Q'][0]
SP=np.diag([-1.,1,1]); liscio=lambda t: (lambda t: t*t*t*(t*(6*t-15)+10))(min(1.,max(0.,t))); fra1=lambda i,a,b: min(1.,max(0.,(i-a)/max(1e-6,b-a))); passo_u=lambda i,a,b: liscio(fra1(i,a,b))
def cop(i): x=min(len(Z['I'])-1,max(0,int(round(i*2)))); return float(Z['giri'][x]),Z['I'][x],float(Z['ang'][x]),float(Z['ap'][x])
vet=lambda p: np.r_[np.concatenate([np.array(p[k],float) for k in 'imagp']),p.get('conca',(4,8))]
def ang_(v,polso=(0,0)): d={k:tuple(v[j*4:j*4+4]) for j,k in enumerate('imag')}; d['p']=tuple(v[16:21]); d['conca']=(v[21],v[22]); d['polso']=(float(polso[0]),float(polso[1]),0.); return d
APRE=np.r_[4,-16,-12,-6, 1,-17,-12,-6, -2,-16,-12,-6, -6,-15,-11,-6, 6,8,0,-8,-10, 0,0].astype(float)
LARGA=np.r_[6,12,16,9, 1,14,18,10, -4,16,20,11, -10,18,22,12, 28,2,8,12,14, 3,6].astype(float)      # la mano aperta, a riposo
def spe(M4): D=np.eye(4); D[0,0]=-1; return D@M4@D                                     # una matrice della scena vista allo specchio
def con(M4,g): return M4[:3,:3]@g[0],M4[:3,:3]@g[1]+M4[:3,3],g[2]
def girad(g,a,c=(0,0,0),asse=(0,1,0)): R=rot(asse,a) if abs(a)>1e-9 else np.eye(3); c=np.array(c,float); return R@g[0],R@(g[1]-c)+c,g[2]
def su_di(g,d): return g[0],g[1]+np.array(d,float),g[2]
def scosta(g,d,apre=1.): R,W,v=g; return R,W+R@np.array([0,0,d]),v+APRE*apre                # la mano aperta un poco lontana dal pezzo, dalla parte del dorso
def mezzo(a,b,k,arco=(0,0,0),apre=.8):
    k=min(1.,max(0.,k)); e=liscio(k); o=min(1.,k/.18)*min(1.,(1-k)/.22); R=TP.slerpR(a[0],b[0],e); W=a[1]*(1-e)+b[1]*e+np.array(arco,float)*math.sin(math.pi*k); return R,W,a[2]*(1-e)+b[2]*e+APRE*.8*apre*o
def asse_y(D,P,giro=0.,su=(0,0,1.)):
    y=nz(D); x=nz(np.cross(y,su)); z=np.cross(x,y); M=np.eye(4); M[:3,:3]=np.c_[x,y,z]; M[:3,3]=P
    if giro: M[:3,:3]=M[:3,:3]@rot((0,1,0),giro)
    return M
mat4=lambda R,p: np.block([[np.asarray(R),np.asarray(p,float)[:,None]],[np.zeros((1,3)),np.ones((1,1))]])
SCT=asse_y((.58,.045,.81),(-41.,-70.3,-11.)); SCB=asse_y((-.46,.87,.16),(-12.6,-70.6,8.)); MAN,CORTO=22.6,.78
BASE=mat4(R_PUL,P_PUL+CENc-R_PUL@CENc); FON=(BASE@np.array([0,FONDO*10+.6,0,1.]))[:3]
bacinella=lambda i: 46.*(1-passo_u(i,BAC0,BAC1))+48.*passo_u(i,VB2,VB3)
def dentro(su,giro): return asse_y(BOC,FON+BOC*(.6+su),giro,su=(1.,0,0.))
def slerp4(A,B,u): M=np.eye(4); M[:3,:3]=TP.slerpR(A[:3,:3],B[:3,:3],u); M[:3,3]=A[:3,3]*(1-u)+B[:3,3]*u; return M
def scov(i):                                               # lo scovolino (scena vera, non allo specchio)
    if i<SC1: u=passo_u(i,SC0,SC1); M=slerp4(asse_y((.35,.55,.76),(-34.,-66.,40.)),SCT,u); M[:3,3]+=np.array([0,5.,0.])*math.sin(math.pi*u)**2; return M
    if i<=PRO-6: return SCT
    if i>=POS: M=SCB.copy(); M[2,3]+=bacinella(i) if i>VB2 else 0.; return M
    if i<=PUL+2: u=passo_u(i,PRO-6,PUL+2); M=slerp4(SCT,dentro(12.,0),u); M[:3,3]+=np.array([-5,-3.,4.])*math.sin(math.pi*u); return M
    if i<=FPU: t=(i-PUL-2)/12.; return dentro(12.*(1-liscio(t/.6)) if t<.6 else 3.2*(.5-.5*math.cos(2*math.pi*(t-.6))),40*math.sin(2*math.pi*max(0,t-.6)*.55))
    u=passo_u(i,FPU,POS)
    if u<.42: return dentro(13*u/.42,0)
    w=(u-.42)/.58; M=slerp4(dentro(13.,0),SCB,w); M[:3,3]+=np.array([-3,3.,2.])*math.sin(math.pi*w); return M
def comodo(M,g,Sp,asse,c,cand,peso=None):                  # gira la presa attorno a un asse (c = un punto dell'asse) finché il braccio sta comodo
    O=[]
    for a in cand: q=girad(g,a,c,asse); b=braccio_a(M,q[0],q[1],Sp); O.append((b[0]+(peso(q) if peso else 0),a,b)); 
    O.sort(key=lambda o:o[0]); return O[0]
if __name__=='__main__':
    np.set_printoptions(precision=1,suppress=True); M=PresaG(1); G=pickle.load(open('/home/claude/corso/mani/mh/prese13.pkl','rb')); S0=np.array([18.5,-41.,58.]); bic=(lambda o: (o[2],o[3],vet(o[4])))(G['bic'][0])
    for a in range(-60,61,10): q=girad(bic,a); b=braccio_a(M,q[0],q[1],S0); print('bic gira',a,'costo',round(b[0],2),'polso',b[2],'gomito',b[1])
    for i in (396,440,500,586,640): I=cop(i)[1]; print('bic',i,[(a,round(c,1)) for c,a in sorted((braccio_a(M,*con(I,girad(bic,a))[:2],S0)[0],a) for a in range(-80,81,10))[:5]])
    sc=(lambda o: (o[2],o[3],vet(o[4])))(G['scov'][0]); print('scov grip fingers axis', sc[0][:,1])
    for i in (66,90,98,430,450,470,500,540,560,566,1019):
        A=spe(scov(i)); cc=A[:3,:3]@np.array([0,MAN,0])+A[:3,3]; r=[]
        for fl in (0,1):
            for a in range(0,360,20):
                g=girad(sc,a) if not fl else girad(girad(sc,180,(0,0,0),(1,0,0)),a); q=(A[:3,:3]@g[0],A[:3,:3]@g[1]+cc,g[2]); b=braccio_a(M,q[0],q[1],S0); r.append((round(b[0],1),fl,a,np.round(b[2]).tolist(),np.round(b[1]).tolist()))
        r.sort(key=lambda o:o[0]); print('scov',i,'centro',cc,r[:3])
