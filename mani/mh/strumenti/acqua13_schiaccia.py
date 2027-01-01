import numpy as np,os,sys
D='/home/claude/corso/acqua/flussi/'; tot=0
for n in ('unico1h','unico2h'):
    o=D+n+'q/'; os.makedirs(o,exist_ok=True)
    for f in sorted(os.listdir(D+n)):
        d=np.load(D+n+'/'+f); V,F=d['V'].astype(float),d['F'].astype(np.int64)
        if not len(F): np.savez_compressed(o+f,Q=np.zeros((0,3),np.uint16),mi=np.zeros(3),ma=np.ones(3),dF=np.zeros((0,3),np.int32)); continue
        # i punti in ordine lungo una griglia, così si schiacciano bene
        mi,ma=V.min(0),V.max(0); q=np.round((V-mi)/(ma-mi+1e-12)*65535).astype(np.int64); k=np.lexsort((q[:,0]>>7,q[:,1]>>7,q[:,2]>>7)); inv=np.empty(len(k),int); inv[k]=np.arange(len(k)); q=q[k]; F=inv[F]; r=F.argmin(1); F=np.stack([F[np.arange(len(F)),(r+j)%3] for j in range(3)],1); F=F[np.argsort(F[:,0],kind='stable')]; dF=F.copy(); dF[:,1]-=F[:,0]; dF[:,2]-=F[:,0]; dF[1:,0]=F[1:,0]-F[:-1,0]
        np.savez_compressed(o+f,Q=q.astype(np.uint16),mi=mi,ma=ma,dF=dF.astype(np.int32)); tot+=os.path.getsize(o+f)
    print(n,round(tot/1e6,1),'MB')
