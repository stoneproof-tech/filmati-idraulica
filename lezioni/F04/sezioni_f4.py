# LE VISTE TAGLIATE DEL WATER (F04), 24 fotogrammi al secondo.  SEZ=f04_colpo SOLI=0,12 NOME=… RIS=… CAMPI=… VERO=1 CONSEGNATA=1 python3 giri.py F04 esegui /home/claude/corso/lezioni/F04/sezioni_f4.py
SEZ=os.environ.get('SEZ','f04_dentro'); V15=1.6                # le scene vecchie vanno a 15 fotogrammi al secondo: qui si chiedono i tempi in mezzo
if SEZ=='f04_libero':                                        # l'acqua a 24 fotogrammi al secondo
    _q=open('/home/claude/corso/lezioni/F04/riprese.py').read(); _i=_q.index('def f04_libero():'); _q=_q[_i:_q.index('def macchinina',_i)].replace("'f04_lib'","'f04_li4'"); _v="w.posa(min(round(f/PASSO),math.ceil(LIB['n']/PASSO)-1))"; assert _v in _q; exec(compile(_q.replace(_v,"w.posa(min(round(f*V15),166))"),'lib24','exec'),globals()); R['f04_libero']=f04_libero
_vi=VentosaTaglio.__init__
def _rossa(s,P):                                           # la stessa ventosa di gomma rossa che tengono le mani
    _vi(s,P); N(s.go).su('Base Color',(.30,.055,.030,1)); [setattr(x.inputs['Base Color'],'default_value',(.42,.10,.06,1)) for x in s.gt.node_tree.nodes if 'Base Color' in x.inputs]; [setattr(x.inputs['Color'],'default_value',(.42,.10,.06,1)) for x in s.gt.node_tree.nodes if x.type=='EMISSION' and not x.inputs['Color'].is_linked]
VentosaTaglio.__init__=_rossa
_av=acqua_vaso
def acqua_vaso(S,liv=23.2,fino=.70):                        # quando il water è pieno, l'acqua arriva fino alla parete di ceramica dietro
    _av(S,liv,fino)
    if liv>31.5:
        Z_=np.load('/home/claude/corso/mani/mh/wc_bordo.npz'); i=int(Z_['B'].shape[1]*.75); ba=Z_['CE'][:,1]-Z_['B'][:,i]; l=np.arange(30.,38.,.25); b=np.interp(l,Z_['LV'],ba); S.zona=np.maximum(S.zona,S.F.zona([np.r_[np.c_[b-.10,l],np.c_[np.full(len(l),29.5),l][::-1]]])); acqua_vaso_posa(S,liv)
    return S
_ap=acqua_vaso_posa
def acqua_vaso_posa(S,liv,liv2=None,onda=None):
    _ap(S,liv,liv2,onda)
    if liv2 is not None and liv>31.5: F=S.F; u=F.u0+(np.arange(F.w)+.5)*F.r; v=F.v0+(np.arange(F.h)+.5)*F.r; sx=(u>26.9)[None,:]|((v>29.)[:,None]&(u>22.)[None,:]); F.mostra(np.where(sx,F.livello(S.zona,liv,onda),F.livello(S.zona,liv2)))
def sez_f4():
    d=R0_[SEZ](); a=d['anim']; return dict(n=max(1,int(math.ceil(d['n']*V15))),anim=lambda k: a(k/V15),camp=8)
R0_=dict(R); R['sez_f4']=sez_f4
_s=open('/home/claude/corso/lezioni/E13/gira13.py').read(); _s=_s[_s.index('import time'):].replace("prendi('e13_mh')","prendi('sez_f4')").replace("'SIFONE fotogramma'","'SEZIONE fotogramma'"); exec(compile(_s,'gira_w','exec'))
