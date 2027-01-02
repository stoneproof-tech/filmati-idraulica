# LA PROVA NEL WATER (F04), tutta di seguito, dagli occhi di chi lavora. 24 fotogrammi al secondo.
# CHE=B: si versa una bacinella d'acqua pulita (i gesti sono quelli della lezione del sifone: mani/mh/posew.npz); CHE=P: si lascia cadere un po' di carta e si preme il tasto (mani/mh/gesti_p4.py)
# CHE=P SOLI=0,40,90 NOME=… CAMPI=30 RIS=1280x720 VERO=1 CONSEGNATA=1 python3 giri.py E13 esegui /home/claude/corso/lezioni/F04/prova_f4.py
_C=os.environ.setdefault('CHE','P')
exec(compile(open('/home/claude/corso/lezioni/E13/mh13.py').read(),'mh13.py','exec'),_U4)
_t=open('/home/claude/corso/lezioni/F04/ventosa_f4.py').read(); _i=_t.index("_VF='''")+7; _j=_t.index("'''\nexec",_i); _VF=eval("'''"+_t[_i:_j]+"'''"); _VF=_VF[:_VF.index('def ventosa_f4():')]
if _C=='B':
    os.environ['SPW']='.06'; _w=open('/home/claude/corso/lezioni/F04/versa_mh.py').read(); _i=_w.index("_VW='''")+7; _j=_w.index("'''\nexec",_i); _VW=eval("'''"+_w[_i:_j]+"'''"); _VW=_VW[:_VW.index("R['versa_mh']=versa_mh")]
    for a,b in (("IN=AcquaW(D['grigia']('acqua_in27',.45))","IN=AcquaW(D['acqua'](sporca=.05,nome='acqua_in27',tinta=(.86,.93,.96))); TL=TeloF(); TL.posa(9999); SE=SecchioF(); SE.posa(GA.SEC,100.); WS=AcquaQ('f04_broq',D['grigia']('acqua_sf4',.40)); WS.posa(int(GA.TA['fine']*24)+1-int((GA.TA['b0']+3.25)*24))"),("tinta=(.33,.31,.23)","tinta=(.86,.93,.96)"),("        k=int(round(k)); i=k/2.; w.posa(k); sporca(k);","        k=int(round(k)); i=k/2.; occhi_f4(k/24.,CAM_B); w.posa(k); sporca(k);"),("bacinella(); bpy.context","bacinella(); bpy.context")): assert a in _VW,a; _VW=_VW.replace(a,b)
    _VP="CAM_B=[(0.,CV_),(1.3,((10.,146.,64.),(6.,50.,47.),27.,(8,50,46))),(5.6,((10.,146.,64.),(6.,50.,47.),27.,(8,50,46))),(6.95,CV_)]\n"+_VW+"\nprova_f4=versa_mh\nR['prova_f4']=prova_f4\n"
else:
    _VP='''
import gesti_p4 as GP; CPL=((2.,140.,86.),(-1.,92.,18.),27.,(-2,104,4)); CAM_P=[(0.,CV_),(2.35,CV_),(3.75,CPL),(4.95,CPL),(6.1,((-3.,130.,68.),(-1.,37.,42.),31.,(0,34,42))),(8.6,((-3.,130.,68.),(-1.,37.,42.),31.,(0,34,42))),(10.1,CV_)]
def prova_f4():
    D=_lezF04(); Z,S=D['bagno_f04']('intero',CAMF); T=GP.TP; pul=lambda n: D['acqua'](sporca=.05,nome=n,tinta=(.86,.93,.96)); w=PeloWC(S,Z,pul('acqua_f4'),GF.LIVG); w2=AcquaQ('f04_schq',pul('acqua_v')); TL=TeloF(); TL.posa(9999); SE=SecchioF(); SE.posa(GA.SEC,100.); WS=AcquaQ('f04_broq',D['grigia']('acqua_sf4',.40)); WS.posa(int(GA.TA['fine']*24)+1-int((GA.TA['b0']+3.25)*24))
    PO=np.load(POSEF); NT=len(PO['t']); H=ManoPezzo('right'); ST=TrattiF('right'); st=dict(k=-1); LI={}; KA_=int(T['acqua']*24); NA_=133
    g=D['carta_bagnata'](.27,5); S0=g.scale.copy(); g['nome']='carta'; TA_=sorted([o for o in Z.oggetti('t.placca') if o.type=='MESH'],key=lambda o: min((o.matrix_world@Vector(c)).x for c in o.bound_box)); TS_=TA_[1]; MT=TS_.matrix_world.copy(); print('tasto',TS_.name)
    PC=np.array([GP.CAR[0],GP.CAR[2]]); PV=np.zeros(2); ca=T['lascia']+.12+math.sqrt((GP.CAR[1]-GF.LIVG)/490.)
    def conto(k):
        nonlocal PC,PV
        t=k/24.; FO=[]; l=GF.LIVG
        if 0<=t-ca<1/24.+1e-6: FO.append((GP.CAR[0],GP.CAR[2],2.3,-14.))
        w.passo(1/24,FO,l); b,c=w.bordo(l); u=t-T['acqua']-.35
        if t>ca:                                           # la carta galleggia nella pozza; poi lo sciacquone la gira e la porta via
            d=PC-c; r=max(.3,np.hypot(*d)); an=(math.degrees(math.atan2(d[1],d[0]))/360*w.NA)%w.NA; R_=b[int(an)]-2.; go=s5_(u/.8); ce=np.array([0.,32.2]); d2=PC-ce; r2=max(.4,np.hypot(*d2)); a=-PV*1.2
            if r>R_>0: a-=d/r*(r-max(.3,R_))*60
            if go>0: a+=(np.array([-d2[1],d2[0]])/r2*26.-d2/r2*12.*min(1.,r2)-PV)*6.*go
            PV=PV+a/24; PC=PC+PV/24
        LI[k]=(PC.copy(),w.h.copy())
    def mano(k):
        if k>=NT or PO['fuori'][0][k]: H.togli(); return
        t=k/24.; q=dict(R=PO['R'][0][k],W=PO['W'][0][k],p=_ang13(PO['v'][0][k],PO['po'][0][k]),E=PO['E'][0][k],Sp=PO['Sp'][0][k]); f=None
        if t<T['lascia']: p=GP.carta(t); f=lambda P,p=p: np.linalg.norm((np.asarray(P)-p)/np.array([1.,.85,1.]),axis=-1)*.93-2.3
        elif t>T['vic']-.2 and t<T['molla']+.5: p=GP.TZ-np.array([0,0,GP.tasto(t)]); f=lambda P,p=p: (lambda q: np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0))(np.abs(np.asarray(P)-p-np.array([0,0,-1.]))-np.array([6.,4.5,1.]))
        m_=False if os.environ.get('SENZA_MANICA') else ST.dai(k,q['W']); H.metti(q,f,m_)
        if os.environ.get('MISURE'): print('MANO',k,'destra',H.mis if f else '',flush=True)
    def anim(k):
        nonlocal PC,PV
        k=int(round(k)); t=k/24.
        if k<st['k']: st['k']=-1; w.h[:]=0; w.v[:]=0; PC=np.array([GP.CAR[0],GP.CAR[2]]); PV=np.zeros(2)
        while st['k']<k: st['k']+=1; conto(st['k'])
        P_,h_=LI[k]; w.h=h_.copy(); w.liv=GF.LIVG; w.posa(); occhi_f4(t,CAM_P); j=k-KA_; w.o.hide_render=0<=j<NA_; w2.posa(min(max(j,0),NA_-1)); w2.o.hide_render=not 0<=j<NA_
        TS_.matrix_world=Matrix.Translation((0,GP.tasto(t)*.1,0))@MT; u=t-T['acqua']
        if t<ca: q=GP.carta(t); g.location=v3(*q); g.scale=S0*.95; g.rotation_euler=(.5,.3,1.+max(0,t-T['lascia'])*3)
        else: y=GF.LIVG-.5+(1.0*s5_(u/.5)*(1-s5_((u-1.0)/.6)) if u>0 else 0)-10.*s5_((u-1.55)/.6); g.location=v3(P_[0],y,P_[1]); g.scale=(S0.x*1.05,S0.y*1.05,S0.z*.62); g.rotation_euler=(.2,.1,1.+max(0,u)*4.2)
        g.hide_render=bool(u>2.2 or t<T['ent']-.03); bpy.context.view_layer.update(); mano(k)
    return dict(n=int(T['fine']*24),anim=anim,camp=8)
R['prova_f4']=prova_f4
'''
exec(compile(_VF+_VP,'prova_f4_dentro','exec'),_U4); R['prova_f4']=_U4['R']['prova_f4']; avvolgi_vero(R,'F04')
_s=open('/home/claude/corso/lezioni/E13/gira13.py').read(); _s=_s[_s.index('import time'):].replace("prendi('e13_mh')","prendi('prova_f4')").replace("'SIFONE fotogramma'","'PROVA fotogramma'"); exec(compile(_s,'gira_w','exec'))
