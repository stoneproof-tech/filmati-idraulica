
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/corso/prova_foto/'; F=lambda n,g=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if g else ''),n)
def su(a,bg):
    a=cv2.imread(a,-1); f=a[...,3:]/255.; return (a[...,:3]*f+np.array(bg)*(1-f)).astype(np.uint8)
def foglio(a,b,nome,cred,largo=None):
    h=max(a.shape[0],b.shape[0]); g=24; W=a.shape[1]+b.shape[1]+g*3; H=h+g+96; I=Image.new('RGB',(W,H),'#11181d'); d=ImageDraw.Draw(I); I.paste(Image.fromarray(a[...,::-1]),(g,g)); I.paste(Image.fromarray(b[...,::-1]),(g*2+a.shape[1],g)); y=h+g+12
    d.text((g,y),'FOTO VERA',font=F(26,1),fill='#ff8a1f'); d.text((g*2+a.shape[1],y),'MODELLO FATTO DA ME',font=F(26,1),fill='#3fcf8e'); d.text((g,y+36),cred,font=F(17),fill='#a9b8c0'); I.save(D+nome,quality=93); print(nome,I.size)
v=cv2.imread(D+'ref/ventosa.png')[:900,:470]; V=su(D+'ventosa_modello.png',(255,255,255)); p=np.full((900,170,3),255,np.uint8); foglio(np.hstack([p,v,p]),np.hstack([p,V,p]),'Foto-e-modello-ventosa.jpg','Frank C. Müller, CC BY-SA 2.0 de, Wikimedia Commons')
s=cv2.imread(D+'ref/sifone.png')[:900,:1200]; Z=su(D+'sifone_modello.png',(190,190,190))[:,:1200]; k=.8; r=lambda x: cv2.resize(x,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); foglio(r(s),r(Z),'Foto-e-modello-sifone.jpg','Lukáš Malý, pubblico dominio, Wikimedia Commons')
