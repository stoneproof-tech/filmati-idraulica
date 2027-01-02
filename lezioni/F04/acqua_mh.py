# L'ACQUA DELLA BACINELLA NEL WATER, con la bacinella tenuta da chi sta davanti (24 fotogrammi al secondo). Il getto parte dal bordo vero, che scende mentre la bacinella si inclina. Dentro l'ambiente di F04:  python3 giri.py F04 esegui /home/claude/corso/lezioni/F04/acqua_mh.py
import sys as _sy; _sy.path.insert(0,'/home/claude/corso/mani/mh'); import water13 as _WA
_Zw=np.load('/home/claude/corso/mani/mh/posew.npz'); _g=_Zw['g']; _B=_Zw['B']; _an=math.radians(36.1-_g[0]); _d=np.array([-math.cos(_an),0,-math.sin(_an)]); _L=np.array([(b@np.r_[_WA.LAB,1])[:3] for b in _B]); _C=np.array([(b@np.array([0,4.2,0,1]))[:3] for b in _B]); _a=np.degrees(np.arccos(np.clip(_B[:,1,1],-1,1)))
_ks=int(np.argmax(_C[:,1]>=_L[:,1]-.3)); _ke=int(np.argmax(_a>82))+4; print('getto verso',_d,'comincia al fotogramma',_ks,'a',round(_a[_ks]),'gradi, bordo alto',_L[_ks,1].round(1),'finisce',_ke)
NW_=168; Z,S,fl=flusso_alto('f04_mh',NW_//2+1,23.2,8.0); _v=6.4; _p=3; _fe=max(_ks+12,72)
_lt=np.cross(_d,[0,1.,0])
for _k in range(_ks,_ke,_p):                               # una lama d'acqua larga tre dita: nasce dentro la bacinella, dietro il bordo, e lo scavalca
    _u=min(1.,(_k-_ks+_p)/16.); _w=min(1.,max(.25,(_ke-_k)/12.)); _vv=_v*(.50+.50*_u)
    for _j in (-1.,0,1.): _q=_L[min(_k+1,NW_-1)]-_d*2.6+_lt*_j*1.7*(.5+.5*_u)*_w+np.array([0,.55*_u,0]); fl.fonte(tuple(v3(*_q)),.15*(.55+.45*_u)*_w**.5,(_vv*_d[0],-_vv*_d[2],.25),da=_k,a=_k+_p,apre=0,agita=.05)
fl.lancia(); FX.pelli('f04_mh',ogni=1)
