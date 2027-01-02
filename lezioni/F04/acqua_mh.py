# L'ACQUA DELLA BACINELLA NEL WATER, con la bacinella tenuta da chi sta davanti (24 fotogrammi al secondo). Dentro l'ambiente di F04:  python3 giri.py F04 esegui /home/claude/corso/lezioni/F04/acqua_mh.py
_Zw=np.load('/home/claude/corso/mani/mh/posew.npz'); _g=_Zw['g']; _an=math.radians(36.1-_g[0]); _d=(-math.cos(_an),-math.sin(_an)); print('getto verso',_d)
NW_=168; Z,S,fl=flusso_alto('f04_mh',NW_//2+1,23.2,6.3); _q=np.array([13.0,59.8,47.]); _v=6.4
fl.fonte(tuple(v3(*_q)),.26,(_v*_d[0],-_v*_d[1]+.6*0,-1.6),da=24,a=int(50.5*2)+4,apre=10,agita=.06); fl.lancia(); FX.pelli('f04_mh',ogni=1)
