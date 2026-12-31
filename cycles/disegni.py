
import math, os, hashlib, json
from PIL import Image, ImageDraw, ImageFont
F=lambda s,b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',int(s))
def fai(d):
    p='/tmp/trame/d'+hashlib.md5(json.dumps(d,sort_keys=True).encode()).hexdigest()[:10]+'.png'
    if os.path.exists(p): return p
    os.makedirs('/tmp/trame',exist_ok=True); W,H=d.get('w',512),d.get('h',512); im=Image.new('RGB',(W,H),'#f5f3ec'); g=ImageDraw.Draw(im); k=W/256
    if d['tipo']=='quadrante':
        g.rectangle([58*k,70*k,158*k,100*k],fill='#111'); g.rectangle([158*k,70*k,202*k,100*k],fill='#b3261e')
        for i,c in enumerate('00347'): g.text((68*k+i*20*k,85*k),c,font=F(20*k),fill='#fff',anchor='mm')
        for i,c in enumerate('65'): g.text((170*k+i*20*k,85*k),c,font=F(20*k),fill='#fff',anchor='mm')
        g.text((222*k,86*k),'m³',font=F(17*k),fill='#222',anchor='mm'); g.text((128*k,48*k),'ACQUA FREDDA',font=F(11*k,False),fill='#222',anchor='mm')
        for x,y in((84,160),(128,178),(172,160)): g.ellipse([(x-17)*k,(y-17)*k,(x+17)*k,(y+17)*k],outline='#b3261e',width=int(2*k)); g.line([x*k,y*k,(x+9)*k,(y-11)*k],fill='#b3261e',width=int(2*k))
    elif d['tipo']=='manometro':
        f=d.get('fondo',10); n=8 if f<=1.7 else int(f) if f<=6 else 10; tot=n*5; P=lambda r,a:(W/2+math.cos(a)*r*k,H/2+math.sin(a)*r*k)
        for i in range(tot+1):
            a=math.radians(-225+270*i/tot); m=i%5==0; g.line([P(104,a),P(84 if m else 92,a)],fill='#17191b',width=int((4 if m else 2)*k))
            if m: g.text(P(64,a),str(round(f*i/tot,1)).replace('.0','').replace('.',','),font=F(20*k),fill='#17191b',anchor='mm')
        if d.get('rosso'): g.arc([W/2-98*k,H/2-98*k,W/2+98*k,H/2+98*k],-225+270*d['rosso']/f,45,fill='#c22a20',width=int(6*k))
        g.text((W/2,H/2+56*k),d.get('unita','bar'),font=F(19*k),fill='#17191b',anchor='mm')
    elif d['tipo']=='telefono':
        g.rectangle([0,0,W,H],fill='#0b0c0d'); C=[(0,(42,74,80)),(.55,(84,112,111)),(1,(165,154,134))]
        for y in range(int(H*.12),int(H*.76)):
            t=(y-H*.0)/H; a,b=(C[0],C[1]) if t<.55 else (C[1],C[2]); u=(t-a[0])/(b[0]-a[0]); g.line([0,y,W,y],fill=tuple(int(a[1][i]+(b[1][i]-a[1][i])*u) for i in range(3)))
        g.ellipse([W*.16,H*.23,W*.84,H*.37],fill='#e6e6e1'); g.rectangle([W*.46,H*.36,W*.54,H*.53],fill='#c9ccce')
        for i in range(40): x=W*(.12+.76*((i*37)%100)/100); y=H*(.52+.22*((i*61)%100)/100); r=4+(i*13)%12; g.ellipse([x-r,y-r,x+r,y+r],fill='#3f4a45')
        g.rectangle([W*.3,H*.4,W*.7,H*.57],outline='#ffd34d',width=5); g.ellipse([W*.5-H*.045,H*.835,W*.5+H*.045,H*.925],outline='#ffffff',width=6); g.ellipse([W*.5-H*.032,H*.848,W*.5+H*.032,H*.912],fill='#ffffff'); g.text((W*.5,H*.06),'21/12/2026  09:14',font=F(26),fill='#ffffff',anchor='mm')
    else:
        g.rectangle([0,0,W,H],fill=d.get('fondo','#e9e7df')); r=d['righe'] if isinstance(d['righe'],list) else [d['righe']]; a=H/(len(r)+.6)
        for i,t in enumerate(r): g.text((W/2,a*(i+.8)),str(t),font=F(min(a*.62,W/max(4,len(str(t)))*1.45*d.get('marg',1))),fill=d.get('inchiostro','#1a1c1e'),anchor='mm')
    im.save(p); return p
