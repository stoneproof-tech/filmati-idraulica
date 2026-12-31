


import sys,os,re
PR=[a[6:] for a in sys.argv[1:] if a.startswith('prova=')]; sys.argv=[sys.argv[0]]+[a for a in sys.argv[1:] if not a.startswith('prova=')]
s=open('/home/claude/corso/blender_prova/velo_post.py').read(); n0=len(s)
s=s.replace("    if tre: V.ok[","    V.ok[(V.X>XP-9.5)&(V.X<XP+17)&(V.Y>YM)]=0\n    if tre: V.ok[",1)
s=s.replace("XP,YT,RT,YB=E['XP'],E['YT'],E['RT'],E['YB']","XP,YT,RT,YB,YM=E['XP'],E['YT'],E['RT'],E['YB'],E['YM']",1)
s=s.replace("if __name__=='__main__':","""def giunto_goccia(asc,da=6.,a=1e9):                      # le gocce che escono dal giunto e cadono sul fondo del vuoto
    V=velo(); T=omo(V,asc); px=lambda x,y: cv2.perspectiveTransform(np.float32([[[(x+14)/.16,(y+34.1)/.16]]]),T)[0,0]; u1=abs(px(1,-10)[0]-px(0,-10)[0]); Pz=[(4.45,-9.86,0.),(4.9,-9.78,9.5),(4.1,-9.80,17.)]; per=24.
    def g(I,f):
        for x,y0,t0 in Pz:
            if f<da+t0 or f>a: continue
            u=(f-da-t0)%per; cr=min(1.,u/13.); y=y0-(0 if u<13 else 14.*((u-13)/6.)**2)
            if y<-12.35: continue
            p=px(x,y); a_,b_=u1*.27*(.45+.55*cr),u1*.38*(.45+.55*cr)*(1 if u<13 else 1.35); q=np.zeros((H,W),np.float32); cv2.ellipse(q,(int(p[0]*16),int((p[1]+b_*.6)*16)),(int(a_*16),int(b_*16)),0,0,360,1.,-1,cv2.LINE_AA,4); l=np.zeros((H,W),np.float32); cv2.ellipse(l,(int((p[0]-a_*.5)*16),int((p[1]+b_*.45)*16)),(int(a_*.30*16),int(b_*.30*16)),0,0,360,1.,-1,cv2.LINE_AA,4)
            I=I*(1-.62*q[...,None])+np.float32([190,150,96])*(.34*q[...,None])+255*(.80*l[...,None])
        return I
    return g
if __name__=='__main__':""",1)
s=s.replace("lambda f: sm(fra(f,66,104)),gocce=gocce)","lambda f: sm(fra(f,66,104)),gocce=lambda I,f,_g=giunto_goccia('e10_asc_b',2.): gocce(_g(I,f),f))",1)
s=s.replace("fai('e10_prova1',b,'e10_asc_c','e10_bag_c',E['STR10'],3.0,60,lambda f: .08+.54*sm(fra(f,6,66)))","fai('e10_prova1',b,'e10_asc_c','e10_bag_c',E['STR10'],3.0,60,lambda f: .08+.54*sm(fra(f,6,66)),gocce=giunto_goccia('e10_asc_c',4.))",1)
s=s.replace("cv2.ellipse(","ellisse_(")
s=s.replace("def velo(tre=False):",'''def ellisse_(q,c,ax,*_):
    cx,cy=c[0]/16.,c[1]/16.; a,b=max(1.1,ax[0]/16.*1.6),max(1.3,ax[1]/16.*1.6); x0,x1,y0,y1=max(0,int(cx-a-3)),min(q.shape[1],int(cx+a+4)),max(0,int(cy-b-3)),min(q.shape[0],int(cy+b+4))
    if x1<=x0 or y1<=y0: return
    X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1)); u=(Y-cy)/b; w=np.where(u<0,1-.55*np.clip(-u,0,1)**1.4,1.); d=np.hypot((X-cx)/(a*w),u); q[y0:y1,x0:x1]=np.maximum(q[y0:y1,x0:x1],np.clip((1-d)*min(a,b)*.9+.5,0,1).astype(np.float32))
def velo(tre=False):''',1)
assert "E['YM']" in s and 'def ellisse_' in s and 'YM)]=0' in s and "_g=giunto_goccia" in s and "gocce=giunto_goccia('e10_asc_c'" in s and 'def giunto_goccia' in s, 'velo_post.py è cambiato: guardarlo'
if PR:
    s=s.replace("D=F+nome+'/'; os.makedirs(D,exist_ok=True)","D=PROVA+nome+'/'; os.makedirs(D,exist_ok=True)",1).replace("    for g_ in range(n):\n        f=g_*PASSO; b,i=base","    for g_ in (0,n//2,n-1):\n        f=g_*PASSO; b,i=base",1); os.makedirs(PR[0],exist_ok=True)
exec(compile(s,'velo_post.py','exec'),{'__name__':'__main__','PROVA':(PR[0].rstrip('/')+'/') if PR else ''})
