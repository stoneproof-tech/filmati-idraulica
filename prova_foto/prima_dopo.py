
import os,sys,subprocess,wave,numpy as np,cv2; os.chdir('/home/claude/corso/ventosa'); sys.path[:0]=['/home/claude/corso/fabbrica','/home/claude/corso/ventosa']; import film as M; from film import mezzo,fot,DUR,chiave,VOCI,HZ
from PIL import Image,ImageDraw,ImageFont
FPS=24; W,H=1280,720; U='/home/claude/corso/prova_foto/Prima-e-dopo.mp4'; F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',40)
def targa(t,c):
    w=int(F.getlength(t))+44; I=Image.new('RGBA',(w,66),(0,0,0,0)); d=ImageDraw.Draw(I); d.rounded_rectangle((0,0,w-1,65),12,fill=(17,24,29,235)); d.text((22,8),t,font=F,fill=c); return np.array(I)
TA={'PRIMA':targa('PRIMA','#ff8a1f'),'DOPO':targa('DOPO','#3fcf8e')}
def metti(i,t,x,y): z=TA[t]; h,w=z.shape[:2]; a=z[...,3:]/255.; i[y:y+h,x:x+w]=(i[y:y+h,x:x+w]*(1-a)+z[...,2::-1]*a).astype(np.uint8)
VEL=1.05; frase="Svita il bicchiere del sifone con le mani, piano."; fine="Ecco a che serve la bacinella: ha raccolto l’acqua rimasta."
S=[]; A=[]; t=0
def parla(x,q): A.append((x,q+.3))
def giro(img,nome,n,da=0):
    global t
    d1=max(DUR[chiave(frase)]['d']+.65,2.6); parla(frase,t); S.append((d1,lambda s,i=img: fot(i,da),nome)); t+=d1; m=(n-da)/12/VEL; S.append((m+.4,lambda s,i=img: mezzo(i,min(n,da+s*12*VEL)),nome)); t+=m+.4; d2=max(DUR[chiave(fine)]['d']+.65,2.6); parla(fine,t); S.append((d2,lambda s,i=img: fot(i,n),nome)); t+=d2
N=113; giro('sotto_svita','PRIMA',N); giro('dopo_svita','DOPO',N)
def due(s): x=min(N,s*12*VEL*.8+30); a,b=mezzo('sotto_svita',x),mezzo('dopo_svita',x); o=np.empty((H,W,3),np.uint8); o[:,:640]=a[:,338:978]; o[:,640:]=b[:,338:978]; o[:,638:642]=255; return o
m=(N-30)/12/VEL/.8+2.0; S.append((m,due,None)); t+=m
if os.path.exists(M.FOT+'dopo_entra/0073.jpg'):
    for im,no in (('entra','PRIMA'),('dopo_entra','DOPO')): S.append((1.0,lambda s,i=im: fot(i,0),no)); S.append((73/12/1.1+.8,lambda s,i=im: mezzo(i,min(73,s*12*1.1)),no)); t+=1.8+73/12/1.1
a=np.zeros(int((t+.3)*HZ),np.float32)
for x,q in A: w=wave.open(VOCI+chiave(x)+'.wav'); y=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32767; p=int(q*HZ); a[p:p+len(y)]+=y[:len(a)-p]
w=wave.open('/tmp/pd.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(HZ); w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes()); w.close()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/pd.wav','-c:v','libx264','-preset','slow','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',U],stdin=subprocess.PIPE); k=0; t0=0
for d,f,no in S:
    while k/FPS<t0+d-1e-6:
        i=f(k/FPS-t0).copy()
        if no: metti(i,no,24,24)
        else: metti(i,'PRIMA',24,24); metti(i,'DOPO',664,24)
        p.stdin.write(i.tobytes()); k+=1
    t0+=d
p.stdin.close(); p.wait(); print('fatto',round(t,1),'s',round(os.path.getsize(U)/1e6,1),'MB')
