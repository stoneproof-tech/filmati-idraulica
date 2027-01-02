# LO SCIACQUONE a 24 fotogrammi al secondo. Dentro l'ambiente di F04:  python3 giri.py F04 esegui /home/claude/corso/lezioni/F04/acqua_p4.py
NP_=132; Z,S,fl=flusso_alto('f04_sch',NP_//2+1,23.2); c=S.c; i=c.k(.045)
for j in range(16): th=2*math.pi*j/16+.1; u,v,d=c.anello(i,th,-1.15); cu,cv=c.C[i]; e=np.array([u-cu,d]); e/=np.linalg.norm(e); p=S.P(u,v,d); ve=S.P.asse(S.P.u)*(-1.6*e[0]-2.2*e[1])+S.P.asse(S.P.d)*(-1.6*e[1]+2.2*e[0]); fl.fonte(tuple(p),.082,(ve.x,ve.y,-6.0),da=2,a=72,apre=10,agita=.10)
fl.lancia(); FX.pelli('f04_sch',ogni=1)
