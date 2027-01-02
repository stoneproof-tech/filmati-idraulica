# LE IMMAGINI PER L'ALLIEVO, com'è la pagina vera: a ogni frase la pagina intera (cerchi, nomi, foto vera), fra una frase e l'altra i fotogrammi del film.   python3 allievo13b.py CARTELLA_PAGINA ESCE
import sys,json,os; exec(open('/tmp/dl/prova_pag.py').read().split("with P() as p:")[0]); import cv2,numpy as np; from PIL import Image,ImageDraw,ImageFont
PA,ES=sys.argv[1:3]; os.makedirs(ES,exist_ok=True); s=open(PA+'/lezioni/E13/dati.js').read(); D=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]; P_=D['pezzi']; v=cv2.VideoCapture(PA+'/lezioni/E13/film.mp4'); fps=v.get(5); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20); C=[]; n=0
def quadro(t): v.set(cv2.CAP_PROP_POS_FRAMES,int(t*fps)); ok,a=v.read(); return cv2.resize(a,(700,394),interpolation=cv2.INTER_AREA)[...,::-1]
def carta(im,t): I=Image.new('RGB',(704,430),(246,246,240)); I.paste(im,(2,28)); ImageDraw.Draw(I).text((6,3),t,font=F,fill=(20,20,20)); C.append(I)
with P() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required','--mute-audio']); pg=b.new_page(viewport=dict(width=1440,height=824)); pg.goto('http://127.0.0.1:8765/index.html#muto-E13'); pg.wait_for_timeout(2500); pg.click('#via'); pg.wait_for_timeout(1200)
    for x in P_:
        if x['t']=='V':
            d=x['b']-x['a']; T=[x['a']+d*q for q in (.2,.45,.7)]+[x['b']-.35] if x.get('an') else [x['a']+d*.72]      # se mentre parla le mani lavorano, più immagini
            for t in T:
                n+=1; pg.evaluate("t=>{const v=document.querySelector('video');v.pause();v.currentTime=t-.3;v.play()}",t); pg.wait_for_timeout(1100); pg.screenshot(path='/tmp/_al.png'); I=Image.open('/tmp/_al.png').convert('RGB').resize((700,400)); carta(I,f'{n}. frase')
        else:
            d=x['b']-x['a']; k=max(1,min(6,int(d/2.6)+1))
            for j in range(k): n+=1; carta(Image.fromarray(quadro(x['a']+d*(j+.5)/k)),f'{n}. (nessuna voce)')
    b.close()
for j in range(0,len(C),9):
    S=Image.new('RGB',(708*3,434*3),(190,190,190)); [S.paste(c,(708*(i%3),434*(i//3))) for i,c in enumerate(C[j:j+9])]; S.save(f'{ES}/foglio_{j//9+1:02d}.jpg',quality=88)
print(n,'immagini',(len(C)+8)//9,'fogli')
