# il cambio della guarnizione, ma nel bagno (da guarni13.py)
# CAMBIARE LA GUARNIZIONE: il dito aggancia l'anello vecchio, lo tira fuori e lo porta via; torna con quello nuovo, lo mette nella sede e ci passa sopra il dito per distenderlo. Comincia e finisce come il fotogramma 1562 della ripresa.
# SOLI=0,14,… NOME=gu_a CAMPI=32 RIS=640x360 ZOOM=.575,.54,2.4 VERO=1 CONSEGNATA=1 python3 giri.py E13 esegui /home/claude/corso/lezioni/E13/guarni13.py
exec(compile(open('/home/claude/corso/lezioni/E13/mh13.py').read(),'mh13.py','exec'),_U4); exec(compile(open('/home/claude/corso/lezioni/E01/bagno13.py').read(),'bagno13.py','exec'),_U4); _U4['R']['e01_mh'].__globals__.setdefault('bpy',bpy)
_GW='''
KF,NG=1562,190; T1,T2,T3,T4_,T5=(8,40),(40,64),(84,112),(112,140),(142,184)      # tira fuori, porta via, torna, mette, distende
def guarni():
    d=e01_mh(); an=d['anim']; M_=anim_M(); G=an.G; PO=np.load(POSE13); ent=dict(H=None)
    i=float(G13.tempo(KF/2.)[0]); D0=G.dito(G13.FGU); c0=G.cen; BO=G13.spe(G13.mat4(np.eye(3),G13.BOC))[:3,3]; Sp0=PO['Sp'][1][KF]; E0=PO['E'][1][KF]; W0_=PO['W'][1][KF]
    gg0=min(range(60,260,2),key=lambda g: np.linalg.norm(S13.gomito3(W0_,Sp0,g)[0]-E0)); print('gomito',gg0,'errore',round(float(np.linalg.norm(S13.gomito3(W0_,Sp0,gg0)[0]-E0)),2),'D0 contro PO',np.round(D0[1]-W0_,2))
    th=math.radians(340); a,x,y,p=G.anello(th); ce=p-(x*math.cos(th)+y*math.sin(th))*3.25; rad=x*math.cos(th)+y*math.sin(th); asse=np.cross(a,rad)
    def X(u):                                              # l'anello che esce dalla sede: prima si solleva dalla parte del dito, poi viene fuori tutto
        e1,e2=liscio(min(1.,u/.55)),liscio(max(0.,(u-.25)/.75)); far=ce-rad*3.6; R=S13.rot(asse,-float(os.environ.get('INCL','30'))*e1); M4=np.eye(4); M4[:3,:3]=R; M4[:3,3]=far-R@far+a*7.5*e2-rad*1.2*liscio(u); return M4
    XF=X(1.); HF=G13.con(XF,D0); VI=(HF[0],np.array([G.via[1][0]+2.,-80.,60.]),D0[2])
    def posa(q):                                           # -> mano, dove sta l'anello (None = non si vede), vecchio o nuovo
        if q<=T1[0]: return D0,np.eye(4),0
        if q<=T1[1]: u=(q-T1[0])/(T1[1]-T1[0]); M4=X(u); return G13.con(M4,D0),M4,0
        if q<=T2[1] or q>=T3[0] and q<T3[1]:
            k=(q-T2[0])/(T2[1]-T2[0]) if q<=T2[1] else 1-(q-T3[0])/(T3[1]-T3[0]); H=G13.mezzo(HF,VI,k,(2,2,2),0.); H=(H[0],H[1],D0[2]); M4=G13.mat4(H[0],H[1])@np.linalg.inv(G13.mat4(HF[0],HF[1]))@XF; return H,M4,int(q>=T3[0])
        if q<T3[0]: return VI,None,0
        if q<=T4_[1]: u=1-(q-T4_[0])/(T4_[1]-T4_[0]); M4=X(u); return G13.con(M4,D0),M4,1
        t=min(1.,max(0.,(q-T5[0])/(T5[1]-T5[0]))); w=liscio(1-abs(2*t-1)); pp=G.anello(math.radians(340-150*w))[3]; return (D0[0],pp+(D0[1]-p),D0[2]),np.eye(4),1
    an(KF); gu=[o for o in bpy.data.objects if o.get('nome')=='guarnizione' and not o.hide_render]; print('anelli',[(o.name,o.parent and o.parent.name) for o in gu]); G0=[o.matrix_world.copy() for o in gu]; A13=[h for h in H13_()]; mano=A13[1]; x0=[(0,0)]; MT=[]
    ve=mat('gomma_vecchia13',c=(.10,.095,.085),r=.72)[0]; nu=mat('gomma_nuova13',c=(.012,.012,.013),r=.34,coat=.15)[0]
    for o in gu: [setattr(s_,'link','OBJECT') for s_ in o.material_slots]
    SPE=np.diag([-1.,1,1,1])
    def anim(q):
        q=int(round(q)); h,M4,n=posa(q); R,W,v=h; E=S13.gomito3(W,Sp0,gg0)[0]; fh=R.T@S13.nz(E-W); a_=ANG13(M_,fh,x0[0]); x0[0]=a_; che=None
        if q<=T1[1] or q>=T4_[0]: che=G.che('left',KF/2.)[1]
        mano.metti(dict(R=R,W=W,p=_ang13(v,a_),E=E,Sp=Sp0),che,None)
        for o,g0 in zip(gu,G0):
            o.hide_render=M4 is None
            if M4 is not None: o.matrix_world=Matrix((np.linalg.inv(W0i27)@(SPE@M4@SPE)@W0i27).tolist())@g0
            for s_ in o.material_slots: s_.material=nu if n else ve
        bpy.context.view_layer.update(); os.environ.get('MISURE') and print('GUARNI',q,'polso',np.round(a_).tolist(),'teso',round(float(np.linalg.norm(W-Sp0)/59.2),2),flush=True)
    return dict(n=NG,anim=anim,camp=8)
def ANG13(M,fh,x):
    x=np.array(x,float); f=lambda x: (S13.rot((0,0,1),-x[1])@S13.rot((0,1,0),x[0])).T@M.fa-fh
    for _ in range(5): r=f(x); J=np.c_[(f(x+[.5,0])-r)/.5,(f(x+[0,.5])-r)/.5]; x=x-np.linalg.lstsq(J,r,rcond=None)[0]
    return x
_mm={}
def anim_M():
    if 'M' not in _mm: m=G13.PresaG(1); m.prepara(); _mm['M']=m
    return _mm['M']
def H13_(): return _mm['H']
R['e13_guarni']=guarni
'''
_U4['ManoPezzo_vera']=_U4['ManoPezzo']
exec(compile(_GW,'guarni_dentro','exec'),_U4)
def _regi(l,_f=_U4['ManoPezzo']): h=_f(l); _U4['_mm'].setdefault('H',[]).append(h); return h
_U4['ManoPezzo']=_regi
R['e13_guarni']=_U4['R']['e13_guarni']; avvolgi_vero(R,'E13')
_s=open('/home/claude/corso/lezioni/E13/gira13.py').read(); _s=_s[_s.index('import time'):].replace("prendi('e13_mh')","prendi('e13_guarni')").replace("'SIFONE fotogramma'","'GUARNI fotogramma'"); exec(compile(_s,'gira_g','exec'))
