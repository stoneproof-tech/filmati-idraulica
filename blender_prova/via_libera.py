
import numpy as np, sys, heapq
def cerca(H,r0,start,goal,forma,ost,zmin,zmax,ymin,ymax,dth=2.5,dd=.5,margine=.25):
    TH=np.arange(0,goal[0]+dth/2,dth); Y=np.arange(ymin,ymax+dd/2,dd); ZZ=np.arange(zmin,zmax+dd/2,dd)
    ok=np.ones((len(TH),len(Y),len(ZZ)),bool); YY,Z3=np.meshgrid(Y,ZZ,indexing='ij')
    for i,t in enumerate(np.radians(TH)):
        c,s=np.cos(t),np.sin(t); u=np.array([c,s]); v=np.array([-s,c])
        for (a0,a1,b0,b1) in forma:
            cx=(a0+a1)/2*u+(b0+b1)/2*v; hu,hv=(a1-a0)/2+margine,(b1-b0)/2+margine
            for (y0,y1,z0,z1) in ost:
                C=np.array([(y0+y1)/2,(z0+z1)/2]); e=np.array([(y1-y0)/2,(z1-z0)/2]); dy=YY+cx[0]-C[0]; dz=Z3+cx[1]-C[1]
                sep=(np.abs(dy)>e[0]+hu*abs(u[0])+hv*abs(v[0]))|(np.abs(dz)>e[1]+hu*abs(u[1])+hv*abs(v[1]))|(np.abs(dy*u[0]+dz*u[1])>hu+e[0]*abs(u[0])+e[1]*abs(u[1]))|(np.abs(dy*v[0]+dz*v[1])>hv+e[0]*abs(v[0])+e[1]*abs(v[1]))
                ok[i]&=sep
    q=lambda p:(int(round(p[0]/dth)),int(round((p[1]-ymin)/dd)),int(round((p[2]-zmin)/dd)))
    S,G=q(start),q(goal); print('partenza libera',ok[S],'arrivo libero',ok[G]); D={S:0}; P={}; Q=[(0,S)]
    while Q:
        d,n=heapq.heappop(Q)
        if n==G: break
        if d>D[n]: continue
        for a in (-1,0,1):
            for b in (-1,0,1):
                for c_ in (-1,0,1):
                    if a==b==c_==0: continue
                    m=(n[0]+a,n[1]+b,n[2]+c_)
                    if min(m)<0 or m[0]>=len(TH) or m[1]>=len(Y) or m[2]>=len(ZZ) or not ok[m]: continue
                    w=d+(a*a*4+b*b+c_*c_)**.5
                    if w<D.get(m,1e9): D[m]=w; P[m]=n; heapq.heappush(Q,(w,m))
    if G not in P: print('NIENTE STRADA; massimo angolo raggiunto',max(TH[n[0]] for n in D)); return None
    L=[G]
    while L[-1]!=S: L.append(P[L[-1]])
    return [(float(TH[a]),float(Y[b]),float(ZZ[c])) for a,b,c in L[::-1]]
OST=[(40,98,-3.9,-2.9),(40,99.5,-2.9,0),(114,140,-3.9,0),(118,130,-20,-3.9),(40,130,-20,-13.9),(40,61,-20,-3)]
if __name__=='__main__':
    for H in (32,27.5):
        for mg in (.3,.1):
            L=cerca(H,3.5,(0,63,-9),(70,104,12),[(0,27.5,-3.7,3.7)]+([(27.5,H,-1.3,1.3)] if H>27.5 else []),OST,-10,14,60,118,margine=mg)
            print(H,mg,None if L is None else (len(L),L[::6]))
            if L: break
