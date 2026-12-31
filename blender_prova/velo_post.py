
import sys,os,json,glob,re,shutil,math,cv2,numpy as np
F='/home/claude/corso/blender_prova/fot/'; W,H=1280,720; PASSO=1.25
src=open('/home/claude/corso/lezioni/comuni/spaccato.py').read(); i=src.index('class Velo:'); j=src.index('def dove_s'); g={'np':np,'cv2':cv2}

corpo=src[i:j]; a=corpo.index("        s.im=") if "        s.im=" in corpo else corpo.index("        m=bpy.data.materials.new('velo_'+nome)"); b=corpo.index("    def lungo"); c=corpo.index("    def metti"); exec(corpo[:a]+corpo[b:c],g); Velo=g['Velo']
sm=lambda x: x*x*(3-2*x); fra=lambda f,a,b: min(1.,max(0.,(f-a)/(b-a)))
nu=open('/home/claude/corso/lezioni/E10/nuove10.py').read(); E={}
for r in re.findall(r"^(XP=-5\..*?)\s+#",nu,re.M)+re.findall(r"^(STR10=.*)$",nu,re.M)+re.findall(r"^(ST3=.*)$",nu,re.M): exec(r,E)
XP,YT,RT,YB=E['XP'],E['YT'],E['RT'],E['YB']; FORI=[]; x=-82.
while x<107:
    a_,b_=x+10,min(107,x+50)
    if b_-a_>6: n=max(1,round((b_-a_)/10)); w=(b_-a_-1.1)/n; h=(15.9-1.1)/2; FORI+=[(a_+i*w+1.1,a_+(i+1)*w,-32.6+j*h+1.1,-32.6+(j+1)*h) for i in range(n) for j in range(2)]
    x+=50
def velo(tre=False):
    V=Velo(-14,72,-34.1,-1.2,.05,.16,buchi=FORI); d=np.abs(V.Y-(YT-(V.X-XP)*.016)); V.ok[(V.X>XP+5.4)&(d<RT+.12)]=0; V.ok[(np.abs(V.X-XP)<5.7)&(V.Y>YB-.1)]=0; V.ok[(V.X>XP+5.5)&(V.X<XP+10.4)&(d<RT+.85)]=0; V.ok[(V.Y>-3.5)&(V.X<35.3)]=0
    if tre: V.ok[(V.X>35.25)&(V.X<37.5)&(V.Y>-3.6)]=1
    return V
def bagnato(V,S,k,largo,q=0.):
    A=V.lungo(S,k,largo) if k>0 else np.zeros((V.h,V.w),np.float32)
    if q>0: A=np.maximum(A,np.clip(1.15-np.hypot((V.X-28.7)/(3+13*q),(V.Y+33.5)/(1.0+1.3*q))+V.N*.12,0,1)*(V.Y<-32.5))
    return A*V.ok
def omo(V,nome):
    L=[l for l in open('/home/claude/corso/coda/log/'+LOG[nome]).read().splitlines() if l.startswith('OMO')][-1]; Q=np.float32(eval(L[4:]))*np.float32([W,H]); P=np.float32([(0,0),(V.w,0),(V.w,V.h),(0,V.h)]); return cv2.getPerspectiveTransform(P,Q)
LOG=json.load(open('/home/claude/corso/coda/omo.json'))
leggi=lambda n,i=0: cv2.imread(F+f'{n}/{i:04d}.jpg').astype(np.float32)
def scurisce(asc,bag): r=(leggi(bag)+2)/(leggi(asc)+2); return cv2.GaussianBlur(np.clip(r,.25,1.02),(0,0),.8)
def fai(nome,base,asc,bag,S,largo,n,k,q=lambda f:0.,tre=False,gocce=None):
    V=velo(tre); T=omo(V,asc); R=scurisce(asc,bag); D=F+nome+'/'; os.makedirs(D,exist_ok=True); [os.remove(x) for x in glob.glob(D+'[0-9]*.jpg')]; src_=base[0][0]
    for x in ('nomi.json','lastra.png','id.png','m0000.png','mezzi','firma.txt','firma2.txt'):
        if os.path.exists(F+src_+'/'+x): shutil.copy(F+src_+'/'+x,D+x)
    J=json.load(open(D+'nomi.json')); J['n']=n; J['v2']=1; json.dump(J,open(D+'nomi.json','w')); m0=F+src_+'/m0000.png'
    for g_ in range(0,n,6):
        if g_: shutil.copy(m0,D+f'm{g_:04d}.png')
    for g_ in range(n):
        f=g_*PASSO; b,i=base[g_%len(base)]; I=leggi(b,i); M=cv2.warpPerspective(bagnato(V,S,k(f),largo,q(f)).astype(np.float32),T,(W,H),flags=cv2.INTER_LINEAR)[...,None]; I=I*(1-M+M*R)
        if gocce: I=gocce(I,f)
        cv2.imwrite(D+f'{g_:04d}.jpg',np.clip(I,0,255).astype(np.uint8),[1,95])
    open(D+'fatto','w').write('1'); open(D+'veri.json','w').write(json.dumps(list(range(n)))); print(nome,'FATTO',n)
if __name__=='__main__':
    C=sys.argv[1:] or ['cammina','prova1','prova3']
    if 'cammina' in C:
        V=velo(); T=omo(V,'e10_asc_b'); px=lambda x,y: cv2.perspectiveTransform(np.float32([[[(x+14)/.16,(y+34.1)/.16]]]),T)[0,0]
        def gocce(I,f):
            for i in range(6):
                f0=74+i*8
                if f<f0: continue
                u=(f-f0)%48; cr=min(1,u/20.); y=-34.6-(0 if u<20 else 330*((u-20)/24)**2)
                if y<-125: continue
                x0,y0=px(28.7,-34.4); x1,y1=px(28.7,y); s=abs(px(29.7,-34)[0]-px(28.7,-34)[0]); a,b=s*.42*(.4+.6*cr),s*.60*(.4+.6*cr)*(1 if u<20 else 1.5); q=np.zeros((H,W),np.float32); cv2.ellipse(q,(int(x1*16),int((y1+b*.5)*16)),(max(8,int(a*16)),max(8,int(b*16))),0,0,360,1.,-1,cv2.LINE_AA,4); l=np.zeros((H,W),np.float32); cv2.ellipse(l,(int((x1-a*.35)*16),int((y1+b*.15)*16)),(max(6,int(a*.28*16)),max(6,int(b*.28*16))),0,0,360,1.,-1,cv2.LINE_AA,4); I=I*(1-.45*q[...,None])+np.float32([150,140,120])*(.18*q[...,None])+255*(.75*l[...,None])
            return I
        fai('e10_cammina',[('e10_asc_b',0)],'e10_asc_b','e10_bag_b',E['STR10'],3.0,100,lambda f: sm(fra(f,4,74)),lambda f: sm(fra(f,66,104)),gocce=gocce)
    n1=len(glob.glob(F+'e10_prova1/[0-9]*.jpg')); 
    if 'prova1' in C: [shutil.copytree(F+'e10_prova1',F+'e10_prova1_base',dirs_exist_ok=True)] if not os.path.exists(F+'e10_prova1_base') else 0; b=[('e10_prova1_base',i) for i in range(len(glob.glob(F+'e10_prova1_base/[0-9]*.jpg')))]; fai('e10_prova1',b,'e10_asc_c','e10_bag_c',E['STR10'],3.0,60,lambda f: .08+.54*sm(fra(f,6,66)))
    if 'prova3' in C: [shutil.copytree(F+'e10_prova3',F+'e10_prova3_base',dirs_exist_ok=True)] if not os.path.exists(F+'e10_prova3_base') else 0; b=[('e10_prova3_base',i) for i in range(len(glob.glob(F+'e10_prova3_base/[0-9]*.jpg')))]; fai('e10_prova3',b,'e10_asc_c','e10_bag_c3',E['ST3'],2.3,60,lambda f: .10+.56*sm(fra(f,6,66)),tre=True)
