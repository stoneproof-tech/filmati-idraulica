# LA BACINELLA VERSATA NEL WATER con le mani nuove e un corpo solo (mani/mh/versa13.py), vista dagli occhi di chi la tiene. 24 fotogrammi al secondo.
# SOLI=0,40,90 NOME=w_a CAMPI=32 RIS=640x360 VERO=1 CONSEGNATA=1 python3 giri.py E13 esegui /home/claude/corso/lezioni/F04/versa_mh.py
exec(compile(open('/home/claude/corso/lezioni/E13/mh13.py').read(),'mh13.py','exec'),_U4)
_VW='''
POSEW='/home/claude/corso/mani/mh/posew.npz'; import pickle as _pk, water13 as WA
CAMW=eval(os.environ.get('CAMW') or '((13,141,78),(9,52,44),30.,9,(9,52,44))')
a27=lambda *a: np.array(a,float)
LAB27=a27(-15.1*.93,7.75,-12.0*.93)
_s8=open('/home/claude/corso/lezioni/E08/mani27b.py').read(); exec(compile(_s8[_s8.index('class AcquaBac27'):_s8.index('def versa_dove27')],'AcquaBac27','exec'),globals())
def _lezF04():
    g=globals(); d={a:b for a,b in g.items()}; d['R']=r=type('R_',(dict,),{'__missing__':lambda s_,k_: g['R'][k_]})(); d['ripresa']=lambda f: (r.__setitem__(f.__name__,f),f)[1]; exec(compile(open('/home/claude/corso/lezioni/F04/riprese.py').read(),'F04','exec'),d); return d
def versa_mh():
    D=_lezF04(); Z,S=D['bagno_f04']('intero',CAMW); w=AcquaQ('f04_mhq',D['acqua'](sporca=.34,nome='acqua_v',tinta=(.50,.47,.35))); prima=set(bpy.data.objects); bacinella(); bpy.context.view_layer.update()
    BO=[o for o in bpy.data.objects if o not in prima and o.type=='MESH' and not o.hide_render]; C=np.concatenate([np.array([tuple(o.matrix_world@Vector(c)) for c in o.bound_box]) for o in BO]); lo,hi=C.min(0),C.max(0); T0=Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2])); print('bacinella: larga',((hi-lo)*10).round(1))
    az=mat('bac_azz27',c=(.0423,.3663,.4621),r=.33,coat=.3)[0]
    for o in BO:
        o['nome']='bacinella'; o['m27']=[float(v) for r in (T0@o.matrix_world) for v in r]; o.parent=None
        for k in o.material_slots: k.link='OBJECT'; k.material=az
    IN=AcquaBac27(D['grigia']('acqua_in27',.45)); PO=np.load(POSEW); NT=len(PO['t']); H=[ManoPezzo('right'),ManoPezzo('left')]; ST=[]
    for l in ('right','left'):
        q=f'/home/claude/corso/lezioni/F04/manicaw_{l}.npz'
        if not os.path.exists(q): ST.append(None); continue
        Q=np.load(q); I=(np.cumsum(Q['I'].astype(np.int64),axis=0)%65536).astype(np.uint16); ST.append((I,{k:Q[k] for k in ('mi','ma','F','rip','n','nt')}))
    SD=WA.sdf_bacinella()
    def mano(h,k):
        R,W=PO['R'][h][k],PO['W'][h][k]; q=dict(R=R,W=W,p=_ang13(PO['v'][h][k],PO['po'][h][k]),E=PO['E'][h][k],Sp=PO['Sp'][h][k]); m=None
        if os.environ.get('SENZA_MANICA'): m=False
        elif ST[h]: I,Q=ST[h]; m=(I[k]/65535.*(Q['ma']-Q['mi'])+Q['mi']+W,Q['F'],Q['rip'],int(Q['n']),int(Q['nt']))
        X=PO['B'][k]@WA.BAC; X=X if h==0 else WA.SPEC@X@WA.SPEC; Xi=np.linalg.inv(X); f=SD[h]; H[h].metti(q,lambda P,Xi=Xi,f=f: f(np.asarray(P)@Xi[:3,:3].T+Xi[:3,3]),m)
        for o in H[h].O[:4]:                               # gomma e polsino non entrano nella bacinella: dove toccano si schiacciano
            me=o.data; V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); Y=np.c_[V[:,0],V[:,2],-V[:,1]]*10.*(np.array([1.,1,1]) if h==0 else np.array([-1.,1,1])); Y=Y@Xi[:3,:3].T+Xi[:3,3]; mg=.05 if o.name.startswith('mh_guanto') else .07 if o.name.startswith('mh_orlo') else .16; e_=0.
            for _ in range(4): Dd=f(Y); e_=max(e_,-float(Dd.min())); Y=Y+np.maximum(0,mg-Dd)[:,None]*PG.grad(f,Y) if (Dd<mg).any() else Y
            Y=(Y@X[:3,:3].T+X[:3,3])*(np.array([1.,1,1]) if h==0 else np.array([-1.,1,1])); me.vertices.foreach_set('co',(np.c_[Y[:,0],-Y[:,2],Y[:,1]]*.1).astype(np.float32).ravel()); me.update(); os.environ.get('MISURE') and print('   schiacciato',o.name,round(e_,2),'cm',flush=True)
        if os.environ.get('MISURE'): print('MANO',k,('destra','sinistra')[h],H[h].mis,flush=True)
    def anim(k):
        k=int(round(k)); i=k/2.; w.posa(k); M=PO['B'][k]; X=Matrix(np.array(W0)@M@np.linalg.inv(np.array(W0)))
        for o in BO: v=o['m27']; o.matrix_world=X@Matrix([list(v[4*j:4*j+4]) for j in range(4)])
        IN.posa(M); IN.o.hide_render=bool(IN.o.hide_render or i>50.6); bpy.context.view_layer.update(); mano(0,k); mano(1,k)
    return dict(n=NT,anim=anim,camp=8)
R['versa_mh']=versa_mh
'''
exec(compile(_VW,'versa_mh_dentro','exec'),_U4); R['versa_mh']=_U4['R']['versa_mh']; avvolgi_vero(R,'F04')
_s=open('/home/claude/corso/lezioni/E13/gira13.py').read(); _s=_s[_s.index('import time'):].replace("prendi('e13_mh')","prendi('versa_mh')").replace("'SIFONE fotogramma'","'WATER fotogramma'"); exec(compile(_s,'gira_w','exec'))
