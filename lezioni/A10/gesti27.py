

import numpy as np, math, json
PR27={k:(np.array(v[0],float),np.array(v[1],float)) for k,v in json.load(open('/home/claude/corso/lezioni/A10/prese27.json')).items() if k!='pad'}
APRE27=np.array([0,-13,-14,-6]*4+[-8,-12,0,-6,-6],float)
def S27(t): t=min(1.,max(0.,t)); return t*t*(3-2*t)
def tr27(v): M=np.eye(4); M[:3,3]=v; return M
def ro27(ax,g,c=(0,0,0)):
    v=np.array(ax,float); v/=np.linalg.norm(v); a=math.radians(g); Q=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); M=np.eye(4); M[:3,:3]=np.eye(3)+math.sin(a)*Q+(1-math.cos(a))*Q@Q; c=np.array(c,float); M[:3,3]=c-M[:3,:3]@c; return M
def quat27(m):
    t=np.trace(m[:3,:3])
    if t>0: s=math.sqrt(t+1)*2; return np.array((s/4,(m[2,1]-m[1,2])/s,(m[0,2]-m[2,0])/s,(m[1,0]-m[0,1])/s))
    i=int(np.argmax(np.diag(m)[:3])); j,k=(i+1)%3,(i+2)%3; s=math.sqrt(max(1e-12,1+m[i,i]-m[j,j]-m[k,k]))*2; q=np.zeros(4); q[0]=(m[k,j]-m[j,k])/s; q[i+1]=s/4; q[j+1]=(m[j,i]+m[i,j])/s; q[k+1]=(m[k,i]+m[i,k])/s; return q
def mat27(q): w,x,y,z=q/np.linalg.norm(q); return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def herm27(U,P,u,fermo=(0,1)):
    U=np.array(U,float); P=np.array(P,float); u=min(U[-1],max(U[0],u)); n=len(U); D=np.zeros_like(P)
    for k in range(n):
        if k in (0,n-1): D[k]=0 if fermo[0 if k==0 else 1] else (P[1]-P[0])/(U[1]-U[0]) if k==0 else (P[-1]-P[-2])/(U[-1]-U[-2])
        else: D[k]=(P[k+1]-P[k-1])/(U[k+1]-U[k-1])
    k=min(n-2,int(np.searchsorted(U,u,'right'))-1); h=U[k+1]-U[k]; t=(u-U[k])/h; return P[k]*(2*t**3-3*t*t+1)+D[k]*h*(t**3-2*t*t+t)+P[k+1]*(3*t*t-2*t**3)+D[k+1]*h*(t**3-t*t)
def strada27(K,u,fermo=(0,1)):
    p=herm27([k[0] for k in K],[k[1] for k in K],u,fermo)
    if len(K[0])<3: return tr27(p)
    return tr27(p)@ro27(K[0][2][0],float(herm27([k[0] for k in K],[[k[2][1]] for k in K],u,fermo)[0]),K[0][2][2])
def stradaT27(K,u,fermo=(1,1)):
    U=[k[0] for k in K]; M=np.eye(4); M[:3,3]=herm27(U,[k[1][:3,3] for k in K],u,fermo); u=min(U[-1],max(U[0],u)); k=min(len(U)-2,int(np.searchsorted(U,u,'right'))-1); t=S27((u-U[k])/(U[k+1]-U[k])); a,b=quat27(K[k][1]),quat27(K[k+1][1]); b=-b if a@b<0 else b; d=min(1.,float(a@b)); w=math.acos(d); q=a*(1-t)+b*t if w<1e-3 else (math.sin((1-t)*w)*a+math.sin(t*w)*b)/math.sin(w); M[:3,:3]=mat27(q); return M
def porta27(i,t0,tp,t3,K,presa,b,esce,lato='right',apre=1.):
    g,T=PR27[presa]
    if i<=t0: return None,None
    if i<=tp: u=(i-t0)/(tp-t0); M=strada27(K,1-(1-u)**1.55); return M,(lato,g,M@T,b)
    w=i-tp; o=S27(w/2.6); e=S27((w-1.3)/(t3-tp-1.3)); E=herm27(np.linspace(0,1,len(esce)),esce,e,(1,0)); return np.eye(4),(None if e>=.999 else (lato,g+APRE27*apre*o,tr27(E)@T,b))
# ---------- LA BORSA SI RIEMPIE: sei cose le mettono le mani; le altre, dopo ogni stacco, sono già al loro posto
RIE27=dict(livella=(0,10,18),dietro=19,giratubi=(19,29,36),croce=(37,47,54),teflon=(55,65,72),fuori=74,busta=(74,84,91),rullino=(92,102,109))
def riempie27(i):
    G={}; H=[]
    def q(n,*a,**k): M,h=porta27(i,*RIE27[n],*a,**k); G[n]=M; H.append(h) if h else None
    q('livella',[(0,(15,52,5)),(.55,(4,23,2)),(1,(0,0,0))],'liv',(.62,.77,.12),[(0,0,0),(3,14,1),(16,50,6)])
    q('giratubi',[(0,(3,50,2)),(.55,(.5,21,0)),(1,(0,0,0))],'gir',(.35,.86,.36),[(0,0,0),(.5,12,.5),(8,44,4)])
    q('croce',[(0,(-16,40,38),((1,0,0),30,(-17.5,-3,0))),(.58,(-1.5,15.5,8.5),((1,0,0),26,(-17.5,-3,0))),(.82,(0,8.2,.6),((1,0,0),9,(-17.5,-3,0))),(1,(0,0,0),((1,0,0),0,(-17.5,-3,0)))],'cacs',(-.42,.62,.66),[(0,0,0),(-.6,5.5,1.),(-6,12,12),(-22,30,42)],lato='left')
    q('teflon',[(0,(3,50,10)),(.55,(0,20,1.5)),(1,(0,0,0))],'sca',(.12,.90,.42),[(0,0,0),(.2,12,1),(4,48,10)])
    q('busta',[(0,(14,44,24)),(.55,(1.5,17,2.5)),(1,(0,0,0))],'bus',(.42,.62,.66),[(0,0,0),(.6,8,2),(18,40,28)])
    q('rullino',[(0,(3,50,2)),(.55,(.5,21,0)),(1,(0,0,0))],'rul',(.42,.85,.32),[(0,0,0),(.5,12,.5),(8,44,4)])
    for n,t in (('fondo',19),('chiavi',37),('mezzo',55),('scatole',73),('sinistra',74),('destra',92)): G[n]=np.eye(4) if i>=t-.01 else None
    G['straccio']=np.eye(4) if i>=73.99 else None
    if i>110: M,h=prende27(i,110.4,116.5,127,[(0,(0,0,0)),(.4,(-.5,9.,1.5)),(.7,(-12,19,14)),(1,(-46,34,44))],'str_s',(-.52,.52,.68),[(0,0,0),(-.4,4.5,1.5),(-30,30,34)],lato='left'); G['straccio']=M; H.append(h) if h else None
    return G,H
def prende27(i,ts,ta,tb,K,presa,b,entra,lato='right',apre=1.):
    g,T=PR27[presa]
    if i<=ts: return np.eye(4),None
    if i<ta: w=1-S27((i-ts)/(ta-ts-.9)); o=1-S27((i-ta+2.6)/2.6); E=herm27(np.linspace(0,1,len(entra)),entra,w,(1,0)); return np.eye(4),(lato,g+APRE27*apre*o,tr27(E)@T,b)
    if i>=tb: return None,None
    u=max(0.,(i-ta-.6)/(tb-ta-.6)); M=strada27(K,u**1.35,(1,0)); return M,(lato,g,M@T,b)
# ---------- LA BORSA SI SVUOTA: prima via il barattolo aperto; dopo lo stacco è rimasta solo la chiave, e la mano la tira fuori
SVU27=dict(barattolo=(.4,6,17),stacco=18,chiave=(18.4,25,38))
def svuota27(i):
    G={}; H=[]
    M,h=prende27(i,*SVU27['barattolo'],[(0,(0,0,0)),(.35,(1.5,6,7)),(.65,(16,16,13)),(1,(52,30,24))],'bar',(.80,.47,.38),[(0,0,0),(1.5,4,5),(34,20,27)]); G['pasta7']=M; H.append(h) if h else None
    M,h=prende27(i,*SVU27['chiave'],[(0,(0,0,0)),(.35,(4,10,9)),(.65,(18,17,16)),(1,(66,30,26))],'rulm',(.85,.38,.36),[(0,0,0),(1.5,6,4),(48,26,22)]); av=tr27((0,0,.8 if i>=17.99 else 0)); G['chiave_rullino']=None if M is None else av@M; H.append((h[0],h[1],av@h[2],h[3])) if h and i>18 else None
    G['altri']=np.eye(4) if i<SVU27['stacco']-.01 else None; return G,H
# ---------- IL CUTTER DA VICINO: il pollice scende sul cursore (1-6), lo tira indietro (7-21), si alza (22-27): la lama è dentro, e si vede
def chiude27(i):
    k=1-S27((i-7)/14.); a=1-S27((i-1)/5.); z=S27((i-22)/5.); f=(1-k)*4; j=min(3,int(f)); P=[PR27['chi_'+n][0] for n in ('100','75','50','25','0')]; t=P[j]*(1-(f-j))+P[j+1]*(f-j); t=t*(1-a)+PR27['chi_su1'][0]*a if a>0 else t*(1-z)+PR27['chi_su0'][0]*z; return k,('right',t,PR27['chi'][1],(.80,.45,-.35))
# ---------- IL FURGONE, visto da chi lavora: due mani mettono la cassetta sullo scaffale
def due27(i,t0,tp,t3,K,prese,bracci,esce):
    if i<=t0: return None,[]
    H=[]; M=np.eye(4); E=None; o=0.
    if i<=tp: u=(i-t0)/(tp-t0); M=strada27(K,1-(1-u)**1.55)
    else:
        w=i-tp; o=S27(w/2.4); e=S27((w-1.2)/(t3-tp-1.2)); E=herm27(np.linspace(0,1,len(esce)),esce,e,(1,0))
        if e>=.999: return M,[]
    for l,p,b in zip(('right','left'),prese,bracci): g,T=PR27[p]; d=np.zeros(3) if E is None else E*np.array((1,1,1 if l=='right' else -1)); H.append((l,g+APRE27*o,M@tr27(d)@T,b))
    return M,H
def carica27(i): return due27(i,0,11,18,[(0,(66,-34,3)),(.5,(30,12,1)),(.8,(3,7.5,0)),(1,(0,0,0))],('cas_d','cas_s'),((.88,.30,.16),(.88,.30,-.12)),[(0,0,0),(1.,.5,-2.4),(60,-26,-9)])
def sotto27(i):
    M,h=porta27(i,0,10,18,[(0,(62,16,-10)),(.55,(24,7,-4)),(.85,(2,3.6,0)),(1,(0,0,0))],'val',(.80,.24,-.50),[(0,0,0),(1.5,2.6,0),(60,14,-26)]); C,H=due27(i,20,31,38,[(0,(58,14,2)),(.5,(26,12,1)),(.82,(2.5,5.6,0)),(1,(0,0,0))],('chi_cd','chi_cs'),((.86,.46,.10),(.84,.46,-.28)),[(0,0,0),(1.4,1.4,-1.8),(56,18,-7)]); S=C
    if i>40: S,h2=prende27(i,40.4,47,57,[(0,(0,0,0)),(.35,(1.5,10.,.5)),(.62,(12,15.5,2)),(1,(64,22,8))],'spr_d',(.74,.60,-.30),[(0,0,0),(2.5,6,-1.),(40,30,-16)]); H=H+([h2] if h2 else [])
    return M,C,S,([h] if h else [])+H
# ---------- LE CINGHIE. La fibbia: centro nell'origine, il nastro corre lungo z; quello che tira arriva da z+ (a sinistra per chi lavora), la punta esce da z-; la faccia guarda x+. La linguetta da premere sta a sinistra
YS27,XS27,ZF27=79.5,-48.2,-84.; POSTI27=dict(uno=(.5,17),tira=(17,38),prova=(38,59),apre=(60,76))
def A27(X,Z,b=(0,0,0)): X=np.array(X,float)/np.linalg.norm(X); Z=np.array(Z,float); Z=Z-X*(Z@X); Z/=np.linalg.norm(Z); M=np.eye(4); M[:3,:3]=np.c_[X,np.cross(Z,X),Z]; M[:3,3]=b; return M
def cinghia27(i):
    N=np.array; Y,X,Z=YS27,XS27,ZF27; H=[]; t=S27((i-18)/16.); k=1-t; tira=sum(math.sin(math.pi*min(1.,max(0.,(i-x)/5.))) for x in (45.5,51.5)); lev=0.
    if i>=59.99: lev=S27((i-63)/3.); k=S27((i-65.5)/8.)
    GA=(molle_g27(k)[0]@np.r_[-44.0,Y,-46.6,1])[:3]
    b=N((X+.55+4.2*k,Y-2.2*k,Z)); LU=[GA+(b+N((-.05,0,5.4))-GA)*u+N((1.1,-9.4,0))*k*math.sin(math.pi*u)**1.15 for u in (0,.1,.25,.42,.6,.78,.92)]+[b+N((-.05-.5*k,-1.1*k,5.4)),b+N((.02,0,0))]; CO=[b+N((-.20,0,-2.5)),(X+3.6*k-.1,Y-4.5*k,Z-14),(X+2.6*k-.2,Y-3.6*k,Z-32),(-47.4,Y-.6*k,-128),(-45.4,Y,-134.4)]; M=tr27(b); CP=None; pu=None; W=lambda n: PR27[n]
    if i<17.5:
        e=S27((i-1.5)/14.); a=1-S27((i+3)/5.); d=N((2.2,-7.5,9.5))*(1-e)**1.5; h=b+N((0,0,16.2-11.2*e))+d; q=N((0,0,-1.))*.8+N((-.10,.22,0))*(1-e); q/=np.linalg.norm(q); g,T=W('pun_s'); A=A27((1,0,0),-q,h); H.append(('left',g,A@T,(.72,-.42,.55))); g,T=W('fib_d'); H.append(('right',g,M@T,(.70,-.28,-.62)))
        LU=[GA,GA+N((.1,-2.4,-3.)),(X+3.0,Y-11.,-54.),h+N((-.4,-3.2-2*(1-e),7.2-3*(1-e)))+N((0,0,0)),h-q*3.2,h,h+q*5.4,h+q*11.]; return dict(b=b,k=k,leva=14-6*S27((i-9)/3.),LU=LU,CO=CO,CP=None,pugno=None,tira=0.,mani=H)
    if i<59.99:
        la=S27((i-38)/6.); h=N((-36.5,Y-6.5,Z-16.5))*(1-t)+N((-29.5,Y-8.5,Z-24.5))*t; h=h*(1-la)+N((b[0]+4.6,b[1]-7.,Z-13.))*la; v=70*S27((i-38.5)/8.5); ap=S27((i-38)/3.)
        g,T=W('fib_s'); H.append(('left',g+APRE27*ap,tr27(N((.62*v,-.42*max(0,v-3),.66*v)))@M@T,(.70,-.28,.62))) if v<66 else None
        s_=S27((i-39)/5.6); r_=S27((i-44.6)/6.4) if i>=44.6 else 0
    else: la=1.; h=N((b[0]+4.6,b[1]-7.,Z-13.)); s_=1.; r_=1.; g,T=W('lev_s'); gs,Ts=W('fib_s'); a=1-S27((i-60)/2.5); H.append(('left',g*(1-a)+gs*a,M@(T if a<.001 else np.r_[np.c_[mat27(quat27(T)*(1-a)+quat27(Ts)*a*(1 if quat27(T)@quat27(Ts)>0 else -1)),T[:3,3]*(1-a)+Ts[:3,3]*a],[[0,0,0,1]]]),(.70,-.30,.62)))
    u=b+N((.3,0,-2.9)); d=h-u; d/=np.linalg.norm(d); q=h+d*4.8; CP=[b+N((.30,0,.6)),b+N((.34,0,-2.9)),(u+h)/2+N((0,-.25-1.6*la,0)),h,q+N((0,-1.1-2*la,0)),q+N((2.4-2*la,-9,-1.2)),q+N((2.2-2*la,-17,-.4))]; pu=(h,6.5,.58*(1-S27((i-38)/2.)) if i<59 else 0.)
    if i<44.6:
        a=-d; fo=N((.8,-.1,0)); fo=fo-a*(fo@a); fo/=np.linalg.norm(fo); ve=np.cross(a,fo); w=66*s_; vi=min(w,9.); g,T=W('tira_d'); B=A27(ve,a,h+ve*vi+N((.70,-.40,-.42))*(w-vi)); H.append(('right',g+APRE27*ap,B@T,(.72,-.44,-.50))) if w<64 else None
    elif i<59.99: g,T=W('cop_d'); H.append(('right',g+APRE27*.7*(1-S27((i-49)/2.5)),tr27(N((.55,.42,-.72))*46*(1-r_)+N((.28*tira,2.2*(1-S27((i-49)/2.5)),0)))@T,(.80,-.40,-.42)))
    return dict(b=b,k=k,leva=12-20*lev*(1-S27((i-75)/3.)*0),LU=LU,CO=CO,CP=CP,pugno=pu,tira=.28*tira,mani=H)

C27=np.array((-44.6,YS27,-38.0)); GAN27=[(-44.0,YS27,-46.2),(-44.0,YS27,-43.),(-44.0,YS27,-39.9)]+[(-44.6+.6*math.cos(a),YS27,-39.9+.6*math.sin(a)) for a in np.linspace(.35,math.pi-.35,7)]+[(-45.2,YS27,-39.9),(-45.2,YS27,-41.5)]
def anello27d(giu): a=math.radians(giu); return np.array((.158*math.cos(a),-math.sin(a),-.987*math.cos(a)))
def molle_g27(k):
    d=anello27d(15.*k); o=np.array((-45.2,YS27,-36.1)); p0=o+3.8*anello27d(0.); p=o+3.8*d; return tr27(p)@ro27((1,0,0),-27.*k)@tr27(-p0),d
def anello_i27(i): return anello27d(15.*(1-S27((i-9.8)/2.6)))
def aggancio27(i):
    N=np.array; d=herm27((0,.45,.62,.8,1.),[(11,-9,-13),(4.5,-1.,1.),(2.4,0,2.45),(0,0,2.45),(0,0,0)],min(1.,max(0.,(i+1.5)/14.5)),(1,1)); ti=.5*sum(math.sin(math.pi*min(1.,max(0.,(i-x)/2.8))) for x in (14.6,17.6)); v=S27((i-21.2)/5.3); o=S27((i-20.8)/2.); E=N((-44.0,YS27,-47.8))+d
    P=[E+N((0,0,1.2)),E,E+N((0,-.2,-3)),E+N((-.6,-3.2*(1-.6*(ti>0)*ti),-10.)),N((-46.,YS27-9.,-66.)),N((-46.,YS27-10.,-80.)),N((-45.5,YS27-5.,-96.))]; g,T=PR27['pun_d']; H=[('right',g+APRE27*.8*o,tr27(E+N((0,-.1,-1.6))+N((0,0,-.18))*ti+N((.55,-.42,-.72))*60*v)@T,(.72,-.36,-.58))] if v<.97 else []; return d,P,H
def lasciato27(i):
    d,P,H=aggancio27(i); k=S27((i-21.)/3.4); G=tr27(d); a=anello_i27(i)
    if k>0: G,a=molle_g27(k); R=G[:3,:3]; E=(G@np.r_[-44.0,YS27,-47.8,1])[:3]; T=R@np.array((0,0,-1.)); Q=[E-T*1.2,E,E+T*3.,E+T*7.+np.array((-.4,-1.0,-1.)),np.array((-46.,YS27-12.5,-64.)),np.array((-46.,YS27-12.,-80.)),np.array((-45.5,YS27-5.,-96.))]; P=[np.array(p)*(1-k)+q*k for p,q in zip(P,Q)]
    return G,a,P,H

def tubi27(i,xl=-15.3,xr=10.3,y0=150.25,z=-24.):
    N=np.array; t=S27((i-1.5)/13.); k=1-t; al=math.radians(24); X=N((0,-math.cos(al),math.sin(al))); b=N((-2.4,y0-.62-4.4*k,z+.3+.5*k)); M=A27(X,(-1,0,0),b); Yv=M[:3,1]; q=lambda x,y,zz: (M@np.r_[x,y,zz,1])[:3]; H=[]; la=S27((i-18)/4.); v=66*S27((i-18.2)/6.4); ap=S27((i-17.8)/2.4)
    LU=[N((xl-.1,y0+4.,z)),N((xl-.1-.9*k,y0+1.2-1.6*k,z)),N((xl+1.2-.6*k,y0-.25-3.2*k,z)),N((xl+5.5,y0-.32-4.6*k,z+.1)),q(-.05-.4*k,0,5.4),q(.02,0,0)]; CO=[q(-.20,0,-2.5),N((xr-4.,y0-.32-3.6*k,z+.1)),N((xr-.6+.5*k,y0-.25-2.*k,z)),N((xr+.1+.6*k,y0+1.2-.8*k,z)),N((xr+.1,y0+4.,z))]
    h=q(8.6,-3.4,-15.5)*(1-t)+q(13.2,-4.2,-21.5)*t; h=h*(1-la)+q(7.6,-2.,-11.)*la; u=q(.3,0,-2.9); d=h-u; d/=np.linalg.norm(d); e=h+d*4.6; giu=N((0,-1.,0)); CP=[q(.30,0,.6),q(.34,0,-2.9),(u+h)/2+giu*(.2+1.4*la),h,e+giu*1.2,e+giu*7+N((1.2,0,.6)),e+giu*15+N((1.0,0,.2))]
    g,T=PR27['fib_t']; H.append(('left',g+APRE27*ap,tr27(N((-.52,-.72,.46))*v)@M@T,(-.50,-.74,.45))) if v<63 else None
    a=-d; bd=N((.50,-.78,.38)); fo=bd-a*(bd@a); fo/=np.linalg.norm(fo); ve=np.cross(a,fo); g,T=PR27['tira_d']; vi=min(v,8.); H.append(('right',g+APRE27*ap,A27(ve,a,h+ve*vi+bd*(v-vi))@T,bd)) if v<63 else None
    return dict(M=M,leva=12.,LU=LU,CO=CO,CP=CP,pugno=(h,6.5,.58*(1-S27((i-18)/2.))),mani=H)
# ---------- LA BORSA NEL FURGONE: 0-14 la destra la porta dentro dal manico e la posa vicino alla porta; 14-20 lascia. Dopo lo stacco (22) la destra infila il gancio nell'anello del montante, dà due strappi, e se ne va (48). All'indietro (14-0) è la sera: la borsa si porta via
BOR27=tr27((-28,9.9,-38))@ro27((0,1,0),90); OCC27=np.array((-46.9,47.,-32.9)); TIR27=np.array((.70,-.34,.62)); TIR27/=np.linalg.norm(TIR27); MAN27=np.array((-28.,37.9,-13.6)); LUC27=29.
_z=-TIR27; _x=np.cross((0,1.,0),_z); _x/=np.linalg.norm(_x); AGG27=np.eye(4); AGG27[:3,:3]=np.c_[_x,np.cross(_z,_x),_z]; AGG27[:3,3]=OCC27-AGG27[:3,:3]@np.array((-45.2,YS27,-36.1))
def pancia27(a,b,l,n=13,giu=(0,-1.,0)):
    a,b=np.array(a,float),np.array(b,float); d=float(np.linalg.norm(b-a)); s=math.sqrt(max(0.,3*d*max(0.,l-d)/8)); g=np.array(giu,float); return [a+(b-a)*t+g*s*4*t*(1-t) for t in np.linspace(0,1,n)]
def borsa27(i):
    N=np.array; H=[]
    if i<21.99:
        M,h=porta27(i,-2.2,12.5,20,[(0,(42,18,78)),(.42,(25,19,42)),(.72,(8,13,13)),(.9,(.8,4.5,1.)),(1,(0,0,0))],'bor_d',(.70,.30,.65),[(0,0,0),(1.6,4.8,1.6),(50,26,60)]); H=[h] if h else []; p=(M@np.r_[MAN27,1])[:3]; dn=N((.02,-1.,.05)); dn/=np.linalg.norm(dn); q=p+N((0,0,3.6))+dn*(LUC27-4.); R=np.eye(4); z=-dn; x=N((.35,0,.94)); R[:3,:3]=np.c_[x,np.cross(z,x),z]; G=R; G[:3,3]=q-R[:3,:3]@N((-44.0,YS27,-47.8)); return M,G,[p+N((0,1.3,-.3)),p+N((0,1.2,1.2)),p+N((0,-.6,3.))]+[p+N((0,0,3.6))+dn*t for t in np.linspace(3.5,LUC27-4.,7)],H
    d,_,h=aggancio27(i-22.); G=AGG27@tr27(d); E=(G@np.r_[-44.0,YS27,-47.8,1])[:3]; T=G[:3,:3]@N((0,0,-1.)); P=[E-T*1.2,E,E+T*3.]+pancia27(E+T*4.2,MAN27+N((-.2,1.3,.4)),LUC27-4.2,9); return np.eye(4),G,P,[(l,g,AGG27@T_,AGG27[:3,:3]@np.array(b)) for l,g,T_,b in h]
# ---------- IL NASTRO SULLA LAMA BLOCCATA: la destra tiene il cutter dal manico, la sinistra tiene il rotolo con due dita nel buco e gli gira intorno. Il cutter è messo come in chiude27
CUT27=np.eye(4); CUT27[:3,:3]=np.c_[np.array((0,.74,.67))/math.hypot(.74,.67),(1.,0,0),np.array((0,.67,-.74))/math.hypot(.74,.67)]; CUT27[:3,3]=(-8.5,0,0)
ROT27=dict(xc=-7.68,re=3.30,ri=1.80,largo=1.9,D=8.2,giri=2.)
def nastro27(i):
    N=np.array; k=S27((i-7)/30.) if i<37 else 1.; k=.5*k+.5*min(1.,max(0.,(i-7)/30.)); th=360*ROT27['giri']*k; ar=1-S27((i+1.)/8.); va=S27((i-41)/7.); a0=70.; x=ROT27['xc']; X,Z=CUT27[:3,0],CUT27[:3,2]
    e=lambda a,r=1.: (Z*math.cos(math.radians(a))+X*math.sin(math.radians(a)))*r; bordo=lambda a: Z*math.cos(math.radians(a))*(.92+.03*a/360.)+X*math.sin(math.radians(a))*(.07+.035*max(0.,a)/360.)
    W=[bordo(a) for a in np.linspace(-60,th,int(th/9)+8)]; c=e(th+a0,ROT27['D']); p=W[-1]; d=c-p; L=float(np.linalg.norm(d)); u=d/L; t=N((1.,0,0)); n=np.cross(t,u); s=ROT27['re']/L; q=c-u*ROT27['re']*s+n*ROT27['re']*math.sqrt(max(0.,1-s*s))*(1 if np.dot(np.cross(p,c),t)>0 else -1); st=S27((i-37.5)/2.5); O=N((x,0,0)); lib=[p+(q-p)*w for w in np.linspace(.08,1,10)]; tl=[]
    if st>0: W2=[p+(q-p)*w for w in np.linspace(.03,.12,3)]; W=W+W2; lib=[q+(p-q)*w for w in np.linspace(0,.30,5)][::-1]
    giu=N((-34.,-9.,26.))*ar+N((-40.,-12.,26.))*va; g,T=PR27['rot_s']; M=tr27(O+c+giu); H=[('right',PR27['chi_100'][0],PR27['chi'][1],(.80,.45,-.35))]
    if ar<.99 and va<.99: H.append(('left',g,M@T,(-.90,-.12,.42)))
    return dict(th=th,rotolo=O+c+giu,giro=[O+w+(giu if ar>0 else 0) for w in W],libero=[O+w+(giu if (st>0 or ar>0) else 0) for w in lib],st=st,mani=H)
# ---------- LE FILE SUL TELO: la mano prende un pezzo, lo porta davanti alla telecamera, lo rimette giù, e passa al prossimo. 18 fotogrammi a pezzo: 0-4,5 arriva e chiude le dita, 4,8-10 lo porta su, fermo fino a 12, 12-16,4 lo rimette, 16,5 apre
PASSO27=18
def molle27(V,c,al,tipo):
    if al<=0: return V
    W=V.copy(); d=V-c
    if tipo=='guanto': s=np.maximum(0.,-d[:,2]-3.); W[:,1]-=al*.010*s*s; W[:,2]+=al*.0045*s*s
    elif tipo=='carta': s=np.hypot(d[:,0],d[:,2]); s=np.maximum(0.,s-4.); W[:,1]-=al*.018*s*s
    elif tipo=='straccio': r=np.hypot(d[:,0],d[:,2])+1e-6; a=np.arctan2(d[:,2],d[:,0]); k=al*np.clip((r-.7)/2.4,0,1)**1.0*np.clip(1-np.maximum(0,al*0)*0,0,1); r2=r*(1-.60*k)+.45*k*np.sin(5*a+.6)*np.clip(r/5.,0,1)+.25*k*np.sin(9*a)*np.clip(r/5.,0,1); W[:,0]=c[0]+d[:,0]/r*r2; W[:,2]=c[2]+d[:,2]/r*r2; W[:,1]-=k*(.86*r-.35)
    elif tipo=='tubo': W[:,1]-=al*.0050*np.maximum(0.,np.abs(d[:,0])-5.)**2
    return W
def alza27(S,e): return stradaT27([(0.,np.eye(4)),(.30,np.array([[1,0,0,S[0][3]*.12],[0,1,0,5.+S[1][3]*.10],[0,0,1,S[2][3]*.12],[0,0,0,1.]])),(1.,S)],e,(1,1))
def fila27(i,DD):
    N=np.array; n=len(DD); A=[]; H=[]
    def posto(q,u):
        if not q.get('porta'): e=S27((u-4.8)/5.2) if u<11.5 else 1-S27((u-12.)/4.4); return (np.eye(4),0.) if e<=0 else (alza27(N(q['S'],float),e),e)
        w=1-S27((u-.2)/9.4) if u<11.5 else S27((u-12.1)/5.6); return (None,1.) if w>.985 else (tr27(N(q["porta"],float)*28.*w)@N(q['S'],float),1.)
    for k,d in enumerate(DD): A.append([posto(q,i-PASSO27*k) for q in d['pezzi']])
    for lato in ('right','left'):
        U=[(k,h,bool(DD[k]['pezzi'][h.get('con',0)].get('porta'))) for k,d in enumerate(DD) for h in d['mani'] if h['lato']==lato]
        for j,(k,h,po) in enumerate(U):
            u=i-PASSO27*k; g,T,b=N(h['g'],float),N(h['T'],float),N(h['b'],float); fuori=tr27(b*46.+N((0,6.,0))); pr=U[j-1] if j and U[j-1][0]==k-1 and not U[j-1][2] else None; dp=U[j+1] if j+1<len(U) and U[j+1][0]==k+1 and not U[j+1][2] else None
            if po:
                M=A[k][h.get('con',0)][0]
                if M is None: continue
                H.append((lato,g,M@T,M[:3,:3]@b)); break
            if 4.5<=u<=16.5: M=A[k][h.get('con',0)][0]; H.append((lato,g,M@T,M[:3,:3]@b)); break
            if u<4.5 and u>(-1.5 if pr else 0.):
                if pr: w=S27((u+1.5)/5.4); g0,T0,b0=N(pr[1]['g'],float),N(pr[1]['T'],float),N(pr[1]['b'],float); M=stradaT27([(0.,T0),(.5,_mezzo27(T0,T)),(1.,T)],w); o=S27((u+1.5)/1.2)*(1-S27((u-3.1)/1.4)); H.append((lato,g0*(1-w)+g*w+APRE27*o,M,b0*(1-w)+b*w)); break
                w=1-S27((u+.8)/4.6); o=1-S27((u-3.)/1.5); H.append((lato,g+APRE27*o,tr27((fuori[:3,3])*w)@T,b)) if w<.99 else None; break
            if u>16.5 and not dp and u<23.:
                w=S27((u-17.3)/5.2); o=S27((u-16.5)/1.4); H.append((lato,g+APRE27*o,tr27(N((0,2.2,0))*S27((u-16.9)/1.6)*(1-w)+fuori[:3,3]*w)@T,b)) if w<.99 else None; break
    return A,H
def _mezzo27(a,b): M=np.array(b,float).copy(); M[:3,3]=(a[:3,3]+b[:3,3])/2+np.array((0,5.5,0)); q=quat27(a),quat27(b); q0,q1=q[0],q[1] if q[0]@q[1]>=0 else -q[1]; M[:3,:3]=mat27(q0+q1); return M
# ---------- IL TAGLIO: la sinistra col palmo in su, il panno piegato sul palmo; la destra arriva e preme con il pollice
_J27=json.load(open('/home/claude/corso/lezioni/A10/prese27.json')); PAD27=(np.array(_J27['pad'][0]),_J27['pad'][1]) if 'pad' in _J27 else None; PRE27=(1.4,8.,-.6)
def panno_mani27(i):
    g,T=PR27['pre_r']; w=1-S27((i+.6)/8.4); o=1-S27((i-6.6)/2.6); k=S27((i-9)/3.)*(1-.35*S27((i-14)/2.)*(1-S27((i-17)/2.))); H=[('left',PR27['pre_l'][0],PR27['pre_l'][1],(-.46,-.16,.87))]
    if w<.985: H.append(('right',g+APRE27*.9*o,tr27(np.array((40.,-3.,24.))*w+np.array((0,1.1*o-.36*k,0)))@T,(.84,-.10,.53)))
    return H,k

# ---------- LA SCATOLA DEI RICAMBI: la sinistra la tiene ferma. 0-10 la destra porta la bustina, e la lascia cadere dentro; 11-17 se ne va; 18-28 porta il coperchio, e lo preme; 31-41 lascia. Origine: centro del fondo della scatola
BUS27,COP27=tr27((0,8.0,.8)),tr27((0,5.9,0))
def scatola27(i):
    H=[('left',PR27['sca_s'][0],PR27['sca_s'][1],(-.80,.30,.52))]; M,h=porta27(i,.2,9.5,17.,[(0,(27,24,18)),(.5,(4.5,9.5,4.)),(1,(0,0,0))],'bst_d',(.78,.40,.48),[(0,0,0),(1.2,2.6,1.2),(27,20,20)]); H.append((h[0],h[1],BUS27@h[2],h[3])) if h else None; k=S27((i-10.2)/1.7); B=None if M is None else tr27((0,-2.2*k,-1.55*k))@BUS27@M@ro27((1,0,0),-25*k)
    C,h=porta27(i,18.,28.,41.,[(0,(22,22,12)),(.55,(4,8.5,3)),(.85,(.3,1.5,0)),(1,(0,0,0))],'cop_a',(.62,.50,.60),[(0,0,0),(.8,5.,.8),(26,26,18)]); H.append((h[0],h[1],COP27@tr27((0,-.10*math.sin(math.pi*min(1.,max(0.,(i-28)/3.))),0))@h[2],h[3])) if h else None
    return B,None if C is None else COP27@C,H
