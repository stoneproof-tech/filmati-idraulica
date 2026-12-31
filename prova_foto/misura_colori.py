import cv2,numpy as np
D='/home/claude/corso/prova_foto/'
def su(a,bg):
    a=cv2.imread(a,-1); f=a[...,3:]/255.; return (a[...,:3]*f+np.array(bg)*(1-f)).astype(np.uint8)
v=cv2.imread(D+'ref/ventosa.png')[:900,:470]; V=su(D+'ventosa_modello.png',(255,255,255)); s=cv2.imread(D+'ref/sifone.png')[:900,:1200]; Z=su(D+'sifone_modello.png',(190,190,190))[:,:1200]
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def m(a,b): x0,y0,x1,y1=b; return np.median(a[y0:y1,x0:x1].reshape(-1,3),0)[::-1]
for t,A,B,q in (('VENTOSA',v,V,dict(cupola_sx=(180,740,220,770),cupola_centro=(270,715,330,745),cupola_dx=(370,720,410,745),collo=(225,650,280,680),dentro_scuro=(200,790,240,810),dentro_chiaro=(330,790,390,815),legno_alto=(45,80,75,120),legno_mezzo=(120,320,150,350),legno_basso=(200,560,235,600))),('SIFONE',s,Z,dict(corpo=(735,430,765,520),corpo_dx=(830,430,855,520),tazza=(740,640,770,700),tazza_dx=(835,640,858,700),tubo_su=(740,240,770,310),ghiera_t=(730,580,770,600),piastrella=(950,360,1050,450),piastrella_giu=(330,650,560,760),scarico=(480,430,580,470),grigio=(560,235,600,270)))):
    print(t)
    for n,b in q.items(): a,c=m(A,b),m(B,b); print(n.ljust(14),a.astype(int),c.astype(int),np.round(lin(a/255)/np.maximum(lin(c/255),.001),2))
