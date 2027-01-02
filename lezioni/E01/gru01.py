# LA TELECAMERA SCENDE E SALE senza tagli fra sopra e sotto il lavabo. Ogni movimento si gira due volte, con la luce di sopra e con quella di sotto, e in mezzo si passa piano dall'una all'altra (fabbrica/e01/monta01.py).
# QUALE=giu1|su|giu2 LUCE=sopra|sotto SOLI=0,1,2… NOME=… python3 giri.py E13 esegui …/gru01.py
exec(compile(open('/home/claude/corso/lezioni/E13/mh13.py').read(),'mh13.py','exec'),_U4)
_G01='''
_s=open('/home/claude/corso/lezioni/E01/sopra01.py').read(); _s=_s[_s.index("_S01=\\'\\'\\'")+8:]; exec(compile(_s[:_s.index("\\'\\'\\'")],'sopra01_dentro','exec'))
N_GRU=int(os.environ.get('NGRU','46')); UC=((.10,-8.95,-1.05),(-.12,-.45,-5.36),41.5); QU=os.environ.get('QUALE','giu1'); LU=os.environ.get('LUCE','sopra')
def alto01(w): p,t,l=w[:3]; f=lambda q: (q[0]*.1,-q[2]*.1+2.6,q[1]*.1-9.18); return f(p),f(t),l
TC=alto01(CA01 if QU=='giu1' else CB01); _v=dict(n=0)
def gru01():
    d=e01_mh(); d['anim'](0 if QU=='giu1' else 2498); c=bpy.context.scene.camera
    if QU=='giu2':                                         # l'ultima volta il tappo è di nuovo al suo posto
        g=_e01(); CR=next(m for m in bpy.data.materials if m.name.startswith('cromo')); T=tappo_vero(CR,mat('gomma_t01',c=(.03,.03,.03),r=.5)[0]); C=np.array([[1.,0,0],[0,0,-1],[0,1,0]]); [setattr(o,'matrix_world',Matrix.Translation(SP01+Vector((C@OFF*.1).tolist()))) for o in T]
    def metti(u):                                          # u=0 sotto, u=1 sopra
        e=u*u*u*(u*(6*u-15)+10); P,T_=[[a*(1-e)+b*e for a,b in zip(UC[k],TC[k])] for k in (0,1)]; P[1]-=1.3*math.sin(math.pi*u); c.location=P; c.rotation_mode='QUATERNION'; c.rotation_quaternion=(Vector(T_)-Vector(P)).to_track_quat('-Z','Y'); c.data.lens=UC[2]*(1-e)+TC[2]*e; c.data.dof.use_dof=False; bpy.context.view_layer.update()
    def anim(i):
        _v['n']+=1; i=int(round(i)); metti((1. if LU=='sopra' else 0.) if _v['n']==1 else (1-i/(N_GRU-1) if QU.startswith('giu') else i/(N_GRU-1)))
    return dict(n=N_GRU,anim=anim,camp=8)
R['gru01']=gru01
'''
exec(compile(_G01,'gru01_dentro','exec'),_U4); R['gru01']=_U4['R']['gru01']; avvolgi_vero(R,'E01' if os.environ.get('LUCE','sopra')=='sopra' else 'E13')
_s=open('/home/claude/corso/lezioni/E13/gira13.py').read(); _s=_s[_s.index('import time'):].replace("prendi('e13_mh')","prendi('gru01')").replace("'SIFONE fotogramma'","'GRU fotogramma'"); exec(compile(_s,'gira_g01','exec'))
