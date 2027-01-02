# SOPRA IL LAVABO con le mani nuove (mani/mh/gesti01.py, corpo01.py), visto dagli occhi di chi lavora. 24 fotogrammi al secondo.
# CHE=A|B SOLI=0,40,90 NOME=… CAMPI=32 RIS=640x360 VERO=1 CONSEGNATA=1 python3 giri.py E13 esegui /home/claude/corso/lezioni/E01/sopra01.py
exec(compile(open('/home/claude/corso/lezioni/E13/mh13.py').read(),'mh13.py','exec'),_U4)
_S01='''
exec(compile(open('/home/claude/corso/lezioni/E01/bagno13.py').read(),'bagno13.py','exec'))
import lavabo13 as L1, prese01 as P1, gesti01 as G01
OFF=np.array([0.,74.,26.])                                 # da «centro del tappo» ai centimetri della scena del bagno
CA01=((-7,156,61),(.5,76,29.5),52.,9,(0,80,30)); CB01=((-3,159,62),(0,79,18.5),37.,9,(0,76,27))      # gli occhi: vicino al tappo; su tutto il lavabo
LATO=np.array([-17.,-6.,-7.])*float(os.environ.get('LATO','1'))      # la testa si sposta un poco a sinistra, così il braccio destro non copre il lavoro
def occhi(u,la=0.):                                        # u=0 tutto il lavabo, u=1 vicino al tappo
    u=liscio(u); f=[[a*(1-u)+b*u for a,b in zip(CB01[k],CA01[k])] for k in (0,1,4)]; f[0]=tuple(a+b*la for a,b in zip(f[0],LATO)); return f[0],f[1],1/((1-u)/CB01[2]+u/CA01[2]),9,f[2]
_cam=dict(n=0)
def guarda(u,la=0.):                                             # la prima volta (quando si misurano le luci) gli occhi stanno sempre nello stesso posto: così tutte le riprese hanno la stessa luce
    _cam['n']+=1; u,la=(0.,0.) if _cam['n']==1 else (u,la); (cam_cm if 'cam_cm' in globals() else _e01()['cam_cm'])(*occhi(u,la))
    if la>0:                                               # anche con la testa un poco di lato, il bordo del lavabo resta dritto: le braccia entrano dal basso
        c=bpy.context.scene.camera; bpy.context.view_layer.update(); q0=c.matrix_world.to_quaternion(); z=q0@Vector((0,0,1)); x=Vector((0,1,0)).cross(z).normalized(); y=z.cross(x); q1=Matrix((x,y,z)).transposed().to_quaternion(); c.rotation_mode='QUATERNION'; c.rotation_quaternion=q0.slerp(q1,la); bpy.context.view_layer.update()
def capelli_tappo(seme=5):                                 # la ciocca avvolta attorno al gambo del tappo e che pende: cm, dal centro del tappo, verso il basso
    rg=np.random.default_rng(seme); L=[]
    for i in range(330):
        n=46; lu=rg.uniform(4.,13.); t=np.linspace(0,1,n); f1,f2=rg.uniform(0,6.28,2); a1=rg.uniform(.2,1.15); w=rg.uniform(1.0,2.6); ap=.62*np.exp(-t*lu/3.)+a1*np.sin(np.pi*np.minimum(1,t*lu/10.))**.8*.55+.06; x=ap*np.sin(w*t*3.1+f1)+.16*np.sin(t*9+1.3)*t; z=ap*np.cos(w*t*2.7+f2)+.14*np.cos(t*7+.4)*t; y=-.85-lu*t; L.append([(p*.1,-q*.1,r*.1) for p,r,q in zip(x,y,z)])
    for i in range(200):                                   # giri stretti attorno al gambo
        n=40; t=np.linspace(0,1,n); a0=rg.uniform(0,6.28); gi=rg.uniform(.6,2.4)*(1 if i%3 else -1); r=.62+.42*rg.random()+.05*np.sin(t*11+a0); y=rg.uniform(-4.2,-1.2)+rg.uniform(-.8,.8)*t; L.append([(r[k]*math.cos(a0+gi*6.283*t[k])*.1,r[k]*math.sin(a0+gi*6.283*t[k])*.1,y[k]*.1) for k in range(n)])
    return L
def tappo_vero(cr,go):                                     # il tappo cromato con il gambo filettato e la guarnizione
    me=[]; PT=[(0,-.40),(2.74,-.40),(2.93,-.34),(3.0,-.20),(3.0,.18),(2.94,.32),(2.78,.41),(1.6,.48),(0,.50)]; n=96
    def tornito(nome,PR,m,liscia=True):
        V=[(r*math.cos(2*math.pi*i/n)*.1,r*math.sin(2*math.pi*i/n)*.1,y*.1) for r,y in PR for i in range(n)]; F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(PR)-1) for i in range(n)]; o=oggetto(nome,V,F,m); o['nome']='piletta.tappo'; [setattr(p,'use_smooth',True) for p in o.data.polygons]; return o
    O=[tornito('tap01',PT,cr),tornito('tap01_g',[(1.2,-.40),(2.62,-.40),(2.70,-.50),(2.62,-.62),(1.2,-.62)],go)]
    PR=[(0,-.40),(.62,-.40),(.62,-1.1)]; [PR.extend([(.62,-1.1-.16*k),(.50,-1.18-.16*k)]) for k in range(15)]; PR+=[(.55,-3.6),(.55,-4.3),(.35,-4.45),(0,-4.45)]; O.append(tornito('tap01_s',PR,cr)); return O
def sopra01(che):
    g=_e01(); Z=g['bagno_e01'](occhi(0.)); CAM0=bpy.context.scene.camera; FS=float(os.environ.get('OCCHI') or (1. if che=='A' else 0.)); senza=bool(os.environ.get('SENZACAPELLI')); CR=next(s.material for o in Z.oggetti('piletta') if o.type=='MESH' for s in o.material_slots if s.material and s.material.name.startswith('cromo')); GO=next((m for m in bpy.data.materials if m.name.startswith('gomma_n')),None) or mat('gomma_t01',c=(.03,.03,.03),r=.5)[0]
    for i in ('piletta.tappo','piletta.capelli','bacinella'): Z.mostra(i,False)
    T=tappo_vero(CR,GO); H_=None
    if che=='A' and not senza:
        H_=capelli(capelli_tappo(),'ciocca',.0024); H_['nome']='piletta.capelli'; M_=melma_vera(); GZ=[zolla(rx,ry,rz,40+i,sudd=4) for i,(rx,ry,rz) in enumerate(((.075,.080,.070),(.085,.11,.075),(.060,.085,.055),(.050,.085,.045)))]; PZ=[(.15,-2.1,.25),(-.2,-3.9,.15),(.12,-5.8,-.1),(-.05,-7.6,.08)]; [o.__setitem__('nome','piletta.capelli') for o in GZ]; VL=np.empty(len(H_.data.vertices)*3); H_.data.vertices.foreach_get('co',VL); VL=VL.reshape(-1,3)*10.; VL=np.c_[VL[:,0],VL[:,2],-VL[:,1]]; SV=np.clip(-VL[:,1],0,14.); LO=np.c_[VL[:,0],np.zeros(len(VL)),VL[:,2]]; ss_=lambda u: u*u*(3-2*u)
    PO=np.load(f'/home/claude/corso/mani/mh/pose01_{che}.npz'); NT=len(PO['t']); H=[ManoPezzo('right'),ManoPezzo('left')]; ST=[]
    import glob as _gl
    for l in ('right','left'):
        T_=Tratti13.__new__(Tratti13); T_.f=sorted(_gl.glob(f'/home/claude/corso/lezioni/E01/manica01{che}_{l}_*.npz')); T_.k=[int(x[-8:-4]) for x in T_.f]; T_.c={}; T_.N=[int(np.load(f)['nf']) for f in T_.f]; ST.append(T_ if T_.f else None)
    SCE=[lambda P: L1.ceramica(np.asarray(P)-OFF),lambda P: L1.ceramica(np.asarray(P)*np.array([-1.,1,1])-OFF)]; LEV=[o for o in Z.oggetti('mix.leva')]; LM=[o.matrix_world.copy() for o in LEV]; PL=Vector((0,-.655,9.95))
    def cap(k):                                            # -> matrice (cm) del tappo
        if che=='A': c=PO['cap'][k]; return c[:9].reshape(3,3),c[9:]
        return np.eye(3),np.array([0,PO['cap'][k][0],0.])
    def bl(R,t): C=np.array([[1.,0,0],[0,0,-1],[0,1,0]]); M=np.eye(4); M[:3,:3]=C@R@C.T; M[:3,3]=C@(t+OFF)*.1; return Matrix(M.tolist())      # dal sistema delle mani a Blender
    def mano(h,k):
        if k>=NT or PO['fuori'][h][k] or (senza and h==1): H[h].togli(); return
        sp=np.array([1.,1,1]) if h==0 else np.array([-1.,1,1]); R,W=PO['R'][h][k],PO['W'][h][k]+OFF; q=dict(R=R,W=W,p=_ang13(PO['v'][h][k],PO['po'][h][k]),E=PO['E'][h][k]+OFF,Sp=PO['Sp'][h][k]+OFF); m=None
        if os.environ.get('SENZA_MANICA'): m=False
        elif ST[h]: m=ST[h].dai(k,W)
        Kc,pc=cap(k); pc=pc+OFF; f=None
        if h==0: f=lambda P: L1.TAP((np.asarray(P)-pc)@Kc)
        if che=='B' and 2.4<k/24.<12.: al=float(PO['cap'][k][1]); f=lambda P,s=P1.leva_sdf(al): s(np.asarray(P)-OFF)
        H[h].metti(q,f,m); 
        if os.environ.get('MISURE'): print('MANO',k,('destra','sinistra')[h],H[h].mis if f else '',flush=True)
    if che=='B':                                           # l'acqua: il getto, il lavabo che si riempie a metà, e poi lo scarico che la porta via girando
        w=g['specchio1'](Z,.30); bo=g['Bolle'](w); spi=g['Spirali'](w); G=g['getto_dritto'](acqua(sporca=.30,nome='getto_g',tinta=(.74,.84,.90)),'getto',34,22); G[0]['nome']='acqua'; sp=g['Spruzzi'](54,5,(.05,.13)); fo=74.+float(L1.ceramica(np.array([[0.,0.,-6.85]]))[0])/-.80 if False else 74.+float(L1._f(np.array([[0.,-6.85]]))[0]); BOC=g['BOC1']; v3_=g['v3']; fr=g['fra']; sm_=g['sm']
        def acqua_b(k):
            f=k/2.; y=72.0 if k<106 else 72.7+5.0*fr(min(k,256),106,256)**.72; y1=77.7
            if k>=KSC: y=y1-(y1-71.9)*min(1.,max(0.,fr(k,KSC+2,KSC+92)))**1.12
            on=94<k<262; ca=max(y,fo) if y>fo else fo; getto_ca=ca*K-.01; g['getto_dritto_posa'](G,tuple(v3_(*BOC)),getto_ca,.062 if on else 0,f*1.3,testa=min(1,max(.03,fr(k,95,103))),coda=0 if k<252 else sm_(fr(k,252,260)),strozza=.18,trem=.05)
            if k<KSC: w.posa(y,f,getto=(0,19.4),forza=1. if 104<k<256 else max(0,1-(k-256)/16.)*.5 if k>=256 else 0,mare=.05); [setattr(o,'hide_render',True) for o in bo.o+spi.o]
            else: u=min(1.,max(0.,fr(k,KSC+2,KSC+92))); w.posa(y,f,vort=.97*sm_(fr(k,KSC+6,KSC+44)),fondo=71.4,r0=1.7+.9*u,mare=.05*(1-u)); giu=bool(w.o.hide_render); [setattr(o,'hide_render',giu) for o in bo.o+spi.o]; giu or (bo.posa(f),spi.posa(f,.97*sm_(fr(k,KSC+12,KSC+48))))
            sp.posa(f,(0,ca,19.3),forza=1. if 104<k<254 else 0)
    def anim(k):
        k=int(round(k)); guarda(FS,liscio(fra1(k,2,44))*(1-liscio(fra1(k,268,316))) if che=='A' else liscio(fra1(k,2,38))*(1-liscio(fra1(k,318,392)))); acqua_b(k) if che=='B' else None; kk=k; k=min(k,NT-1); Kc,pc=cap(k); M=bl(Kc,pc); [setattr(o,'matrix_world',M) for o in T]
        if H_:                                             # la ciocca segue il gambo, poi pende; quando la sinistra tira, va con lei
            C,Q,g=G01.ciocca(Kc,pc,SV); Q=np.array(Q); ix=np.clip(np.searchsorted(g,SV),0,len(g)-1); P=C+np.einsum('nij,nj->ni',Q[ix],LO)
            t=k/24.; u=ss_(min(1.,max(0.,(t-G01.TA['tira'])/.5)))
            if u>0: c0=G01.ciocca(Kc if t<G01.TA['r_via0'] else G01.capA(G01.TA['r_via0'])[0],pc if t<G01.TA['r_via0'] else G01.capA(G01.TA['r_via0'])[1],7.6)[0]; su=np.maximum(0,7.6-SV)[:,None]*np.array([.80,-.42,.25])*.8; gi=np.maximum(0,SV-7.6)[:,None]*np.array([-.12,-1.,.10])*.95; P2=c0+np.c_[VL[:,0]*.9,0*SV,VL[:,2]*.9]+su+gi; P=P*(1-u)+P2*u+PO['ciuffo'][k]
            P=P+OFF; H_.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*.1).astype(np.float32).ravel()); H_.data.update()
            for o,(x_,y_,z_) in zip(GZ,PZ): i_=int(np.argmin(np.abs(SV+y_)+.3*np.abs(VL[:,0]-x_)+.3*np.abs(VL[:,2]-z_))); o.location=(P[i_,0]*.1,-P[i_,2]*.1,P[i_,1]*.1)
        if che=='B':
            A=Matrix.Translation(PL)@Matrix.Rotation(math.radians(float(PO['cap'][k][1])),4,'X').inverted()@Matrix.Translation(-PL); [setattr(o,'matrix_world',A@m) for o,m in zip(LEV,LM)]
        bpy.context.view_layer.update(); mano(0,kk); mano(1,kk)
    return dict(n=NT if che=='A' else NB01,anim=anim,camp=8)
from tappi import slerpR, rot
KSC,NB01=299,400                                          # quando il tappo si apre; quanto dura B
def piano01():                                             # all'inizio: il lavabo è pieno d'acqua sporca che scende piano piano; poi, mentre ci si avvicina, finisce
    g=_e01(); Z=g['bagno_e01'](occhi(0.)); [Z.mostra(i,False) for i in ('piletta.tappo','piletta.capelli','bacinella')]; CR=next(s.material for o in Z.oggetti('piletta') if o.type=='MESH' for s in o.material_slots if s.material and s.material.name.startswith('cromo')); T=tappo_vero(CR,mat('gomma_t01',c=(.03,.03,.03),r=.5)[0]); C=np.array([[1.,0,0],[0,0,-1],[0,1,0]]); [setattr(o,'matrix_world',Matrix.Translation(C@OFF*.1)) for o in T]; S=g['schiuma_lavabo']()
    w=g['Specchio']([o for o in Z.oggetti('lavabo') if not o.hide_render],0,26,72.6,80.0,acqua(sporca=.62,nome='acqua_l',tinta=(.46,.47,.43)))
    def livello(k):
        y=77.3-.75*min(k,104)/104.-(4.75*fra1(k,104,168)**1.05 if k>104 else 0); w.posa(y,k/2.,vort=.10*fra1(k,60,104),fondo=72.,r0=1.2,mare=.03)
        for o,a,b in S:
            th=math.atan2(b,a); rr=min(.90,math.hypot(a,b)); R_=float(np.interp(-th%(2*math.pi),w.th,w.raggio(y),period=2*math.pi)); o.location=_v3(rr*R_*math.cos(th),y+.05,26+rr*R_*math.sin(th)); o.hide_render=y<72.9
    _v3=g['v3']
    def anim(k): k=int(round(k)); guarda(fra1(k,104,172)); livello(k); bpy.context.view_layer.update()
    return dict(n=176,anim=anim,camp=8)
R['sopra01_P']=piano01
R['sopra01_A']=lambda: sopra01('A')
R['sopra01_B']=lambda: sopra01('B')
'''
CHE_=os.environ.get('CHE','A'); exec(compile(_S01,'sopra01_dentro','exec'),_U4); R['sopra01']=_U4['R']['sopra01_'+CHE_]; R['sopra01'].__name__='sopra01'; avvolgi_vero(R,'E01')
_s=open('/home/claude/corso/lezioni/E13/gira13.py').read(); _s=_s[_s.index('import time'):].replace("prendi('e13_mh')","prendi('sopra01')").replace("'SIFONE fotogramma'","'LAVABO fotogramma'"); exec(compile(_s,'gira_01','exec'))
