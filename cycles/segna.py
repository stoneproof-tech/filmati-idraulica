
import sys,os,json,glob,math,cv2,numpy as np,cairocffi as cairo
R,S,U=sys.argv[1:4]; os.makedirs(U,exist_ok=True); GIALLO=(1,.80,.18); NERO=(.05,.07,.08)
def tratto(c,larg,col,a=1): c.set_source_rgba(*col,a); c.set_line_width(larg); c.stroke_preserve()
def fai(p):
    n=os.path.basename(p)[:-4]; j=f'{S}/{n}.json'; o=f'{U}/{n}.jpg'
    if os.path.exists(o) and os.path.getmtime(o)>=os.path.getmtime(p): return 0
    im=cv2.imread(p); h,w=im.shape[:2]; s=json.load(open(j)) if os.path.exists(j) else {}
    su=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(su); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); u=h/504
    q=s.get('c'); r=s.get('r'); dentro=lambda a:a and a[0] is not None and -.05<a[0]<1.05 and -.05<a[1]<1.05
    f=s.get('freccia') or []; f=[a for a in f if a and a[0] is not None]
    if dentro(q) and r and r<.27:
        x,y,rr=q[0]*w,q[1]*h,max(r*h,20*u); c.new_path(); c.arc(x,y,rr+7*u,0,2*math.pi); c.set_source_rgba(*GIALLO,.16); c.set_line_width(12*u); c.stroke()
        c.arc(x,y,rr,0,2*math.pi); tratto(c,6.4*u,NERO,.55); tratto(c,3.4*u,GIALLO); c.new_path()
    if len(f)>4 and sum(1 for a in f if 0<=a[0]<=1 and 0<=a[1]<=1)>len(f)*.4:
        P=[(a[0]*w,a[1]*h) for a in f]; L=sum(math.hypot(P[i+1][0]-P[i][0],P[i+1][1]-P[i][1]) for i in range(len(P)-1))
        if L>34*u:
            e=P[-1]; k=len(P)-1; d=0; punta=min(24*u,L*.34)
            while k>0 and d<punta: d+=math.hypot(P[k][0]-P[k-1][0],P[k][1]-P[k-1][1]); k-=1
            b=P[k]; an=math.atan2(e[1]-b[1],e[0]-b[0]); 
            for lg,col,a in((13*u,NERO,.6),(8*u,GIALLO,1)):
                c.new_path(); c.move_to(*P[0]); [c.line_to(*t) for t in P[1:k+1]]; c.set_source_rgba(*col,a); c.set_line_width(lg); c.stroke()
            t=[(e[0]+math.cos(an)*5*u,e[1]+math.sin(an)*5*u)]+[(b[0]+math.cos(an+s_*math.pi/2)*punta*.62,b[1]+math.sin(an+s_*math.pi/2)*punta*.62) for s_ in(1,-1)]
            c.new_path(); c.move_to(*t[0]); c.line_to(*t[1]); c.line_to(*t[2]); c.close_path(); c.set_source_rgba(*NERO,.6); c.set_line_width(5*u); c.stroke_preserve(); c.set_source_rgba(*GIALLO,1); c.fill()
    a=np.frombuffer(su.get_data(),np.uint8).reshape(h,w,4); al=a[:,:,3:].astype(np.uint16); im=((im.astype(np.uint16)*(255-al)+127)//255+a[:,:,:3]).clip(0,255).astype(np.uint8); cv2.imwrite(o,im,[cv2.IMWRITE_JPEG_QUALITY,86]); return 1
print('segnate',sum(fai(p) for p in sorted(glob.glob(R+'/*.jpg'))))
