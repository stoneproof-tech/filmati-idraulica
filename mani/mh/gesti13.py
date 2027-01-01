# IL FILMATO DEL SIFONE, UNA RIPRESA SOLA: dove sta ogni mano in ogni momento (i = «mezzi dodicesimi»: 12 al secondo; il filmato a 24 usa i mezzi passi). I pezzi si muovono come prima (moto13.npz): cambiano le mani e il corpo.
# Tutto «come mano destra»: la sinistra è allo specchio (x cambiata di segno). Un gesto = presa (R,W,v): R mano->scena, W polso (cm), v angoli (21 + conca)
import sys,pickle,math; sys.path.insert(0,'/home/claude/corso/mani/mh'); from sifone13 import *
Z=np.load('/home/claude/corso/mani/mh/moto13.npz'); K_=dict(zip(Z['nomi'],Z['val'])); globals().update({k[:-1]:v for k,v in K_.items()}); BOC=Z['BOC']; R_PUL=Z['R_PUL']; CENc=Z['CENc']; P_PUL=Z['P_PUL']; FONDO=Z['Q'][0]
SP=np.diag([-1.,1,1]); liscio=lambda t: (lambda t: t*t*t*(t*(6*t-15)+10))(min(1.,max(0.,t))); fra1=lambda i,a,b: min(1.,max(0.,(i-a)/max(1e-6,b-a))); passo_u=lambda i,a,b: liscio(fra1(i,a,b))
AT_2=-78.; AL_=float(Z['ang'][int(LIB*2)])                          # dove finisce davvero l'ultimo giro
def cop(i):
    x=min(len(Z['I'])-1,max(0,int(round(i*2)))); a=float(Z['ang'][x])
    if LIB<x/2<RIP: a=AL_+(AT_2-AL_)*liscio(fra1(x/2,LIB,RIP))
    elif RIP<=x/2<=AVV0: a=AT_2                            # mentre lo porta e lo versa la mano sta un poco più indietro: così il bicchiere si vede
    elif AVV0<x/2<AVV0+6: a=AT_2+(-150.-AT_2)*liscio(fra1(x/2,AVV0,AVV0+6))
    return float(Z['giri'][x]),Z['I'][x],a,float(Z['ap'][x])
vet=lambda p: np.r_[np.concatenate([np.array(p[k],float) for k in 'imagp']),p.get('conca',(4,8))]
def ang_(v,polso=(0,0)): d={k:tuple(v[j*4:j*4+4]) for j,k in enumerate('imag')}; d['p']=tuple(v[16:21]); d['conca']=(v[21],v[22]); d['polso']=(float(polso[0]),float(polso[1]),0.); return d
APRE=np.r_[4,-16,-12,-6, 1,-17,-12,-6, -2,-16,-12,-6, -6,-15,-11,-6, 6,8,0,-8,-10, 0,0].astype(float)
LARGA=np.r_[6,12,16,9, 1,14,18,10, -4,16,20,11, -10,18,22,12, 28,2,8,12,14, 3,6].astype(float)      # la mano aperta, a riposo
def spe(M4): D=np.eye(4); D[0,0]=-1; return D@M4@D                                     # una matrice della scena vista allo specchio
def con(M4,g): return M4[:3,:3]@g[0],M4[:3,:3]@g[1]+M4[:3,3],g[2]
def girad(g,a,c=(0,0,0),asse=(0,1,0)): R=rot(asse,a) if abs(a)>1e-9 else np.eye(3); c=np.array(c,float); return R@g[0],R@(g[1]-c)+c,g[2]
def su_di(g,d): return g[0],g[1]+np.array(d,float),g[2]
def scosta(g,d,apre=1.): R,W,v=g; return R,W+R@np.array([0,0,d]),v+APRE*apre                # la mano aperta un poco lontana dal pezzo, dalla parte del dorso
_bu=lambda k: liscio(min(1.,k/.45))*(1-liscio(max(0.,(k-.5)/.5)))      # quanto la mano sta staccata: prima si allontana dal percorso dritto, poi arriva sul pezzo dalla parte del palmo
def mezzo(a,b,k,arco=(0,0,0),apre=.8,arr=0.,via=0.):        # dalla presa a alla presa b. arr: di quanti cm la mano arriva staccata, dalla parte del dorso; via: lo stesso quando lascia
    k=min(1.,max(0.,k)); e=liscio(k); o=min(1.,k/.18)*min(1.,(1-k)/.22); R=TP.slerpR(a[0],b[0],e); g1,g2=_bu(k)*(arr>0),_bu(1-k)*(via>0); W=a[1]*(1-e)+b[1]*e+np.array(arco,float)*math.sin(math.pi*k)+b[0]@np.array([0,0,arr*g1])+a[0]@np.array([0,0,via*g2]); return R,W,a[2]*(1-e)+b[2]*e+APRE*min(1.15,.8*apre*o+.55*g1+.55*g2)
def asse_y(D,P,giro=0.,su=(0,0,1.)):
    y=nz(D); x=nz(np.cross(y,su)); z=np.cross(x,y); M=np.eye(4); M[:3,:3]=np.c_[x,y,z]; M[:3,3]=P
    if giro: M[:3,:3]=M[:3,:3]@rot((0,1,0),giro)
    return M
mat4=lambda R,p: np.block([[np.asarray(R),np.asarray(p,float)[:,None]],[np.zeros((1,3)),np.ones((1,1))]])
MAN,CORTO=21.8,.78; centro=lambda D,c: asse_y(nz(D),np.array(c,float)-nz(D)*MAN)
SCT=centro((.766,.045,-.643),(-26.,-69.1,9.)); SC_E=centro((.75,.20,-.60),(-22.,-65.,50.)); SCB=asse_y((-.707,.707,0.),(-6.9,-70.2,0.))      # dove si posa lo scovolino: per terra a sinistra; poi dentro la bacinella, appoggiato al bordo di sinistra
BASE=mat4(R_PUL,P_PUL+CENc-R_PUL@CENc); FON=(BASE@np.array([0,FONDO*10+.6,0,1.]))[:3]
bacinella=lambda i: 46.*(1-passo_u(i,BAC0,BAC1))+48.*passo_u(i,VB2,VB3)
def dentro(su,giro): return asse_y(BOC,FON+BOC*(.6+su),giro,su=(1.,0,0.))
def slerp4(A,B,u): M=np.eye(4); M[:3,:3]=TP.slerpR(A[:3,:3],B[:3,:3],u); M[:3,3]=A[:3,3]*(1-u)+B[:3,3]*u; return M
def scov(i):                                               # lo scovolino (scena vera, non allo specchio)
    if i<SC1: u=passo_u(i,SC0,SC1); M=slerp4(SC_E,SCT,u); M[:3,3]+=np.array([0,5.,0.])*math.sin(math.pi*u)**2; return M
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
GRIGLIA=[np.array([18.5,y,z]) for y in (-34,-41,-48) for z in (50,58,67,78,92)]
def costo_arm(M,g,S=None): return min((braccio_a(M,g[0],g[1],q,gg)[0]+.004*abs(q[2]-62),k,gg) for k,q in enumerate(GRIGLIA if S is None else [S]) for gg in (100,140,175))
class Gesti13:
    def __init__(s,M,parla=False):
        s.M=M; G=pickle.load(open('/home/claude/corso/mani/mh/prese13.pkl','rb')); f=lambda o: (o[2],o[3],vet(o[4])); s.bic=f(G['bic'][0]); s.corpo=f(G['corpo'][0]); s.orl=f([o for o in G['orlo'] if o[1]==(25,8.)][0]); s.sc=f(G['scov'][0]); s.ca=f(G['carta'][0]); s.fil=f(G['filetto'][0]); s.pes=f(G['pesca'][0]); s.fo=f([o for o in G['foglio'] if o[1]==(18,0)][0])
        zh=nz((0,.77,.62)); xh=nz((-.12,.62,-.77)); xh=nz(xh-zh*(xh@zh)); s.mostra=(np.c_[xh,np.cross(zh,xh),zh],np.array([12.5,-55.,27.]),LARGA.copy())
        zh=nz((.20,.93,.10)); xh=nz((-.15,-.15,-.97)); xh=nz(xh-zh*(xh@zh)); R=np.c_[xh,np.cross(zh,xh),zh]; s.via=(R,np.array([17.,-80.,64.]),LARGA.copy())
        F='/home/claude/corso/mani/mh/scelte13.pkl'; import os
        if os.path.exists(F): s.__dict__.update(pickle.load(open(F,'rb')))
        else:
            s.h2=s.scegli_roll(); s.h1=(0,s.h2[0]); s.psiC=s.scegli_carta(); s.dit=s.cerca_dito(); pickle.dump(dict(h1=s.h1,h2=s.h2,psiC=s.psiC,dit=s.dit),open(F,'wb'))
        F='/home/claude/corso/mani/mh/passa13.pkl'; s.PAS=pickle.load(open(F,'rb')) if os.path.exists(F) else {}
        if parla: print('scovolino porta',s.h1[:2],'pulisce',s.h2[:2],'carta',s.psiC,'dito',s.dit[3:])
    def manico(s,i,h):                                     # la mano sinistra sul manico dello scovolino
        fl,a=h[:2]; A=spe(scov(i)); c=A[:3,:3]@np.array([0,MAN,0])+A[:3,3]; g=s.sc if not fl else girad(s.sc,180,(0,0,0),(1,0,0)); g=girad(g,a); return A[:3,:3]@g[0],A[:3,:3]@g[1]+c,g[2]
    def scegli_sc(s,I): O=[]; [O.append((fl,a,sum(costo_arm(s.M,s.manico(i,(fl,a)))[0] for i in I))) for fl in (0,1) for a in range(0,360,20)]; O.sort(key=lambda o:o[2]); print('scovolino',I,[(a,b,round(c,1)) for a,b,c in O[:4]]); return O[0]
    def rollio(s,i,q): a0,a1,a2=q; return 0,a0+(a1-a0)*passo_u(i,PRO-4,PUL+2)+(a2-a1)*passo_u(i,FPU+2,POS-4)      # il manico gira un poco fra le dita mentre la mano lo porta: così il polso resta comodo
    def scegli_roll(s):
        def pav(g): P=(s.M.SPE@s.M.base(ang_(g[2])))@g[0].T+g[1]; return 6*max(0,-72.3-P[:,1].min())
        f=lambda i,a: (lambda g: costo_arm(s.M,g)[0]+pav(g))(s.manico(i,(0,a))); a0=min((f(PRO-6,a),a) for a in range(-40,61,10)); a1=min((sum(f(i,a) for i in (PUL+2,PUL+16,PUL+34,PUL+52,FPU)),a) for a in range(60,161,10)); a2=min((f(POS,a),a) for a in range(-40,61,10)); print('rollio',a0,a1,a2); return a0[1],a1[1],a2[1]
    def carta(s,i,c=None):
        c=s.psiC if c is None else c; t=fra1(i,CA2+2,CA3-2)*2; k=int(min(1,t)); u=liscio(t-k); y=[-46.,-49.6][k]+([-49.6,-46.6][k]-[-46.,-49.6][k])*u; a=[-84,-148][k]+([-148,-92][k]-[-84,-148][k])*u; return su_di(girad(s.ca,a+c),(0,y,0))
    def scegli_carta(s): return min((sum(costo_arm(s.M,s.carta(i,c))[0] for i in (CA2,CA2+12,CA2+24,CA3)),c) for c in range(70,151,10))[1]
    def orlo(s,i,dz=0.): return su_di(s.orl,(0,0,bacinella(i)+dz))
    def sulbic(s,i): g,I,a,ap=cop(i); return con(I,scosta(girad(s.bic,a+110.),1.5*ap,ap))
    def anello(s,th): a=spe(mat4(np.eye(3),BOC))[:3,3]; x=nz(np.cross(a,(0,1,0))); x=x if x[0]>0 else -x; y=np.cross(a,x); y=y if y[1]>0 else -y; return a,x,y,s.cen+(x*math.cos(th)+y*math.sin(th))*3.25
    def cerca_dito(s):                                     # l'indice sinistro che passa sulla sede della guarnizione, dentro la bocca del bicchiere (posa trovata provando tutti i versi: il polso è comodo e niente tocca il bicchiere)
        M=s.M; M.prepara(); s.cen=(spe(BASE)@np.array([0,-42.1,0,1.]))[:3]; v=np.r_[3,14,18,10, -2,84,92,55, -5,86,92,55, -9,82,88,52, 8,-30,0,45,55, 4,8].astype(float); p=ang_(v); c=(M.SPO['i']@M.base(p)).mean(0); n=M.matrici(p)[0][M.i['i'][2]]@M.pol['i'][2]; R=rot((0,1,0),-60)@rot((0,0,1),160)@rot((1,0,0),90); return R,-R@c-R@n*.12,v,'',s.cen
    def dito(s,i): s.cen=s.dit[4]; t=passo_u(i,GUA,FGU-3); return s.dit[0],s.anello(math.radians(200+140*t))[3]+s.dit[1],s.dit[2]
    def vivo(s,g,i): k=min(1,max(0,(i-GU1)/4.))*min(1,max(0,(GU2-i)/4.)); return g[0],g[1],g[2]+APRE*.45*k*math.sin((i-GU1)*.42)-APRE*.3*k
    def destra(s,i):
        B=s.sulbic(i); VIA=s.via
        if i<BAC0:
            if i<=GU1: return mezzo(s.via,s.mostra,fra1(i,GU0,GU1),(1,2,0),0.)
            if i<=GU2: return s.vivo(s.mostra,i)
            return mezzo(s.vivo(s.mostra,GU2),s.orlo(BAC0),fra1(i,GU2,GU2+26),(3,1,2),.5,arr=2.)
        if i<LAS-6: return s.orlo(i)
        if i<PRE: return mezzo(s.orlo(LAS),s.sulbic(PRE),fra1(i,LAS-6,PRE-3),(3,2,4),arr=4.5,via=2.)
        if i<=CA0: return B
        FC=(s.via[0],np.array([17.,-79.,64.]),s.ca[2])       # la mano torna con la carta già dentro
        if i<=CA1: return mezzo(s.sulbic(CA0),FC,fra1(i,CA0,CA1-1),(3,-1,2),via=4.)
        if i<=CA2: return mezzo(FC,s.carta(CA2),fra1(i,CA1,CA2),(2,2,2),0.,arr=5.)
        if i<=CA3: return s.carta(i)
        if i<=VB0: return mezzo(s.carta(CA3),FC,fra1(i,CA3,VB0),(2,2,2),0.,via=5.)
        if i<=VB1: return mezzo(FC,s.orlo(VB1),fra1(i,VB0+1,VB1),(1,4,2),arr=2.5)
        if i<=VB3: return s.orlo(i)
        fg=lambda k: (lambda u: su_di(s.fo,(3.*(1-u),50.*(1-u)*0+ (0 if k<=FO1 else 7.*liscio(fra1(k,FO1,FO2)))*.5,50.*(1-u)+(0 if k<=FO1 else 7.*liscio(fra1(k,FO1,FO2))))))(passo_u(k,FO0,FO1))
        if i<=FO0: return mezzo(s.orlo(VB3),fg(FO0),fra1(i,VB3,FO0),(0,2,2),.3)
        if i<=FO2: return fg(i)
        return mezzo(fg(FO2),s.via,fra1(i,FO2,FO3),(2,3,3),.3)
    def sinistra(s,i):
        P1=s.corpo; VIA=s.via
        if i<BAC0:
            if i<=GU1: return mezzo(s.via,s.mostra,fra1(i,GU0,GU1),(1,2,0),0.)
            if i<=GU2: return s.vivo(s.mostra,i)
            if i<=SC0: return mezzo(s.vivo(s.mostra,GU2),s.manico(SC0,s.h1),fra1(i,GU2,SC0),(3,-2,2),.3,arr=2.)
            if i<=SC2: return s.manico(i,s.h1)
            g=s.manico(SC2,s.h1); ap=(g[0],g[1]+np.array([0,1.2,.6]),g[2]+APRE)
            if i<=SC2+7: u=liscio(fra1(i,SC2,SC2+6)); return g[0],g[1]*(1-u)+ap[1]*u,g[2]*(1-u)+ap[2]*u
            return mezzo(ap,s.orlo(BAC0),fra1(i,SC2+7,BAC0),(1,7,4),0.)
        if i<LAS-6: return s.orlo(i)
        if i<PRE-2: return mezzo(s.orlo(LAS),P1,fra1(i,LAS-6,PRE-4),(3,2,4),arr=4.5,via=2.)
        if i<=LIB+8: return P1
        gT=s.orlo(LIB+34,3.)
        if i<=LIB+34: return mezzo(P1,gT,fra1(i,LIB+8,LIB+34),(3,2,4),via=4.,arr=2.5)
        if i<=SCO-4: return gT
        if i<=PRO-6: return mezzo(gT,s.manico(PRO-6,s.rollio(PRO-6,s.h2)),fra1(i,SCO-4,PRO-6),(2,4,3),arr=3.,via=2.)
        if i<=POS: return s.manico(i,s.rollio(i,s.h2))
        if i<GUA: return mezzo(s.manico(POS,s.rollio(POS,s.h2)),s.dito(GUA),fra1(i,POS,GUA),(3,3,3))
        if i<=FGU: return s.dito(i)
        if i<=AVV0-2: return mezzo(s.dito(FGU),P1,fra1(i,FGU,AVV0-3),(4,1,6),arr=4.5)
        if i<=CA3: return P1
        if i<=VB0+2: return mezzo(P1,s.via,fra1(i,CA3,VB0+2),(3,-1,3),via=4.)
        if i<=VB1: return mezzo(s.via,s.orlo(VB1),fra1(i,VB0+2,VB1),(1,4,2),arr=2.5)
        if i<=VB3: return s.orlo(i)
        return mezzo(s.orlo(VB3),s.via,fra1(i,VB3,VB3+18),(0,0,0),.5)
    # ---------- IL PEZZO IN MEZZO: dopo la spazzola e prima del dito, la sinistra prende la carta e pulisce il filetto e il tubo di mezzo; la destra tiene fermo il bicchiere. j = da 0 a CT
    def stro(s,j):
        u=liscio(fra1(j,C3,C4)); t0=fra1(j,C2+1,C3-1)*4 if j<=C3 else fra1(j,C4+1,C5-1)*4; k=min(3,int(t0)); w=liscio(t0-k); a0,a1=(20.,-26.) if k%2==0 else (-26.,20.); a=a0+(a1-a0)*w; y=-(.7*math.sin(math.pi*min(1,t0/4))**2 if j<=C3 else 1.0*t0/4); A=su_di(girad(s.fil,a),(0,y,0)); B=su_di(girad(s.pes,a),(0,y,0)); g=A if u<=0 else B if u>=1 else mezzo(A,B,fra1(j,C3,C4),(1.5,0,1.),.5); return g,a,-43.9*(1-u)-48.9*u+y,4.02*(1-u)+2.32*u
    def inserto(s,j):
        A=s.manico(POS,s.rollio(POS,s.h2)); F=s.via; FC=(s.via[0],s.via[1]+np.array([0,2.,0]),s.fil[2])
        if j<=C1: return mezzo(A,FC,fra1(j,1,C1),(2,3,3),.8,via=3.)
        if j<=C2: return mezzo(FC,s.stro(C2)[0],fra1(j,C1,C2),(3,1,3),0.,arr=5.)
        if j<=C5: return s.stro(j)[0]
        if j<=C6: return mezzo(s.stro(C5)[0],(s.via[0],s.via[1],s.pes[2]),fra1(j,C5,C6),(4,-2,3),0.,via=5.)
        return mezzo((s.via[0],s.via[1],s.pes[2]),s.dito(GUA),fra1(j,C6,CT),(4,4,4),.8)
    # il tempo del filmato intero: t = i fino a POS, poi CT passi di inserto, poi si riprende da POS
    def devia(s,lato,t,g):                                 # la deviazione calcolata da passa13.py: la mano gira attorno ai pezzi invece di attraversarli
        for a,b,C in s.PAS.get(lato,()):
            if a<t<b: k=(t-a)/(b-a); f=lambda p,c,d: liscio((k-p)/(c-p)) if k<c else liscio((d-k)/(d-c)); return g[0],g[1]+np.array([f(0,.22,.5),f(.15,.5,.85),f(.5,.78,1.)])@C,g[2]
        return g
    def D(s,t): return s.devia('right',t,s.destra(tempo(t)[0]))
    def S(s,t): i,j=tempo(t); return s.devia('left',t,s.inserto(j) if j is not None else s.sinistra(i))
    def carta_dove(s,t):                                   # il tampone di carta: matrice (scena vera), raggio; None = non c'è
        i,j=tempo(t)
        if j is not None:
            if not C1<=j<=C6: return None
            jj=min(max(j,C2),C5); g,a,y,r=s.stro(jj); M4=mat4(rot((0,1,0),a),(0,y,0)); H0=mat4(g[0],g[1]); H=s.inserto(j); return spe(mat4(H[0],H[1])@np.linalg.inv(H0)@M4),r
        if CA1<=i<=VB0:
            ii=min(max(i,CA2),CA3); c=s.carta(ii); R=c[0]@s.ca[0].T; t_=fra1(ii,CA2+2,CA3-2)*2; M4=mat4(R,(0,(c[1]-R@s.ca[1])[1],0)); H=s.destra(i); return mat4(H[0],H[1])@np.linalg.inv(mat4(c[0],c[1]))@M4,4.55
        return None
    def che(s,lato,t):                                     # che cosa sta toccando (o sta per toccare) la mano: nome e funzione distanza, nello stesso sistema della mano
        i,j=tempo(t); nz_=lambda z: sposta(ORLO,mat4(np.eye(3),(0,0,z))); I=cop(i)[1]
        if lato=='right':
            if i<GU2+8: return '',None
            if i<LAS+4: return 'orlo',nz_(bacinella(i))
            if i<=CA0+8: return 'bic',sposta(BIC,I)
            if i<CA1+10: return '',None
            if i<=CA3+10: q=s.carta(i); R=q[0]@s.ca[0].T; return 'carta',sposta(CARTA,mat4(np.eye(3),(0,(q[1]-R@s.ca[1])[1],0)))
            if i<VB0+8: return '',None
            if i<=VB3+3: return 'orlo',nz_(bacinella(i))
            if FO0<=i<=FO2+6: return 'foglio',lambda P: np.asarray(P)[...,1]+72.35
            return '',None
        if j is not None:
            if j<C1*.6: A=spe(scov(POS)); return 'manico',sposta(cilindro(.76,19.5,26.1),A)
            if C2-9<=j<=C5+7: return ('filetto',FILETTO) if j<(C3+C4)/2 else ('pesca',PESCA)
            if j>CT-9: return 'dito',sposta(BICV,spe(BASE))
            return '',None
        if i<GU2+6: return '',None
        if i<SC2+10: return 'manico',sposta(cilindro(.76,19.5,26.1),spe(scov(i)))
        if i<LAS+4: return 'orlo',nz_(bacinella(i))
        if i<=LIB+20: return 'corpo',CORPO
        if i<SCO+4: return 'orlo',nz_(3.)
        if i<=POS: return 'manico',sposta(cilindro(.76,19.5,26.1),spe(scov(i)))
        if i<=FGU+12: return 'dito',sposta(BICV,spe(BASE))
        if i<=CA3+10: return 'corpo',CORPO
        if VB0+8<i<=VB3+4: return 'orlo',nz_(bacinella(i))
        return '',None
POSi=float(int(POS))                                       # l'inserto comincia su un passo intero
def tempo(t): return (t,None) if t<=POSi else (POSi,t-POSi) if t<POSi+CT else (t-CT-POSi+GUAi,None)
GUAi=math.ceil(GUA); TFIN=1090.+CT-(GUAi-POSi)
if __name__=='__main__':
    import time; t=time.time(); np.set_printoptions(precision=1,suppress=True); M=PresaG(1); M.prepara(); G=Gesti13(M,True); print(round(time.time()-t),'s')
    for n,f in (('destra',G.D),('sinistra',G.S)):
        pr=None; mx=[]
        for i in np.arange(0,TFIN,.5):
            g=f(i)
            if pr is not None: v=np.linalg.norm(g[1]-pr[1])*24; w=math.degrees(math.acos(np.clip((np.trace(pr[0].T@g[0])-1)/2,-1,1)))*24; mx.append((round(v),i,round(w)))
            pr=g
        mx.sort(reverse=True); print(n,'più veloce (cm/s, quando, gradi/s)',mx[:8]); mx.sort(key=lambda a:-a[2]); print('   gira di più',mx[:6])
        print(n,[(int(i),round(costo_arm(M,f(i))[0],1)) for i in list(range(20,1270,20))])
