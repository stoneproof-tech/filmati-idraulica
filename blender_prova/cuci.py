
import sys,re,glob,os,cv2,numpy as np
W,H=1280,720; src=open('clip.py').read()+open('altre.py').read(); K=14
def zona(nome):
    m=re.search(r"def "+nome+r"\(\):.*?bordo=\(([^)]*)\)",src,re.S); b=[float(x) for x in m[1].split(',')]; return round(b[0]*W),round(b[1]*W),round((1-b[3])*H),round((1-b[2])*H)
def erosa(z,r):
    x0,x1,y0,y1=z; e=np.zeros((H,W),np.uint8); a=0 if x0<=0 else x0+r; b=W if x1>=W else x1-r; c=0 if y0<=0 else y0+r; d=H if y1>=H else y1-r; e[max(0,c):d,max(0,a):b]=1; return e
def campi(z):
    p=K+12; e=erosa(z,p-2).astype(np.float32); e=cv2.blur(cv2.copyMakeBorder(e,p,p,p,p,cv2.BORDER_REPLICATE),(K,K))[p:-p,p:-p]; fascia=(erosa(z,34)-erosa(z,60)).astype(np.float32); fuori=1-erosa(z,0); dist=cv2.distanceTransform(fuori.astype(np.uint8),cv2.DIST_L2,5); return e[...,None],fascia,np.clip(1-dist/190,0,1)[...,None]**1.5
def lastre(D): return [cv2.imread(D+q).astype(np.float32) for q in ('lastra.png','lastra2.png') if os.path.exists(D+q)]
def base(I,La,fa):
    if len(La)==1: return La[0],0.
    A,B=La; d=(B-A).mean(2); y=(I-A).mean(2); m=(fa>0)&(abs(d)>2)&(abs(y)<40); w=float(np.clip((d[m]*y[m]).sum()/max(1e-6,(d[m]**2).sum()),0,1)) if m.sum()>200 else 1.; return A*(1-w)+B*w,w
def scarto(I,L,fa):
    d=(I-L); g=np.abs(d).max(2); w=fa*(g<26); s=38; n=cv2.GaussianBlur(cv2.resize(d*w[...,None],(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),s/4,borderType=cv2.BORDER_REFLECT); q=cv2.GaussianBlur(cv2.resize(w,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),s/4,borderType=cv2.BORDER_REFLECT); return cv2.resize(n/np.maximum(q,1e-4)[...,None],(W,H),interpolation=cv2.INTER_CUBIC),cv2.resize(q,(W,H))
if __name__=='__main__':
    if sys.argv[1]=='misura':
        for D in sorted(glob.glob('fot/*/')):
            c=D.split('/')[1]; F=sorted(glob.glob(D+'[0-9]*.jpg')); La=lastre(D)
            if len(F)<2 or not La: continue
            z=zona(c); e,fa,_=campi(z); R=[]
            for f in F[::max(1,len(F)//12)]:
                I=cv2.imread(f).astype(np.float32); L,w=base(I,La,fa); E,q=scarto(I,L,fa); 

                fu=(erosa(z,-2)-erosa(z,-26)) if 0 else ((1-erosa(z,0))*(cv2.dilate(erosa(z,0),np.ones((41,41),np.uint8)))).astype(np.float32); Eo,_q=scarto(I,L,fu); v=(cv2.dilate(erosa(z,0),np.ones((9,9)))-erosa(z,6))>0; v&=(q>.02)&(_q>.02); R.append((float(np.percentile(np.abs((E-Eo).mean(2)[v]),97)) if v.any() else 0,int(f[-8:-4]),round(w,2)))
            m=max(R); print(f'{c:16s} salto massimo {m[0]:.1f} al fotogramma {m[1]}',' ' .join(f'{r[0]:.1f}' for r in R))
    else:
        for c in sys.argv[1:]:
            D=f'fot/{c}/'; P=f'fot_prima/{c}/'; os.makedirs(P,exist_ok=True)
            if not glob.glob(P+'[0-9]*.jpg'): [cv2.imwrite(P+os.path.basename(f),cv2.imread(f),[1,97]) for f in glob.glob(D+'[0-9]*.jpg')]
            z=zona(c); e,fa,cal=campi(z); fu=((1-erosa(z,4))*(cv2.dilate(erosa(z,0),np.ones((89,89),np.uint8)))).astype(np.float32); b=cv2.blur((cv2.dilate(erosa(z,0),np.ones((13,13),np.uint8))-erosa(z,42)).astype(np.float32),(13,13))[...,None]; La=lastre(D); F=sorted(glob.glob(P+'[0-9]*.jpg')); mp=ep=None
            for f in F:
                I=cv2.imread(f).astype(np.float32); L,w=base(I,La,fa); Ei,_=scarto(I,L,fa); Eo,_=scarto(I,L,fu); M=np.clip(Ei-Eo,-18,18); mp=M if mp is None else mp*.3+M*.7; ep=Ei if ep is None else ep*.3+Ei*.7
                O=I+mp*cal*(1-e); T=L+ep; ok=cv2.blur((np.abs(cv2.blur(O-T,(5,5))).max(2)<13).astype(np.float32),(9,9))[...,None]*b; O=O*(1-ok)+T*ok if c in('via','svuota') else O; cv2.imwrite(D+os.path.basename(f),np.clip(O+.5,0,255).astype(np.uint8),[1,95])
            print('cucito',c,len(F),flush=True)
