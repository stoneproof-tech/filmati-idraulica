# LA BACINELLA VERSATA NEL WATER con le mani nuove e un corpo solo (mani/mh/versa13.py), vista dagli occhi di chi la tiene. 24 fotogrammi al secondo.
# SOLI=0,40,90 NOME=w_a CAMPI=32 RIS=640x360 VERO=1 CONSEGNATA=1 python3 giri.py E13 esegui /home/claude/corso/lezioni/F04/versa_mh.py
exec(compile(open('/home/claude/corso/lezioni/E13/mh13.py').read(),'mh13.py','exec'),_U4)
_VW='''
POSEW='/home/claude/corso/mani/mh/posew.npz'; import pickle as _pk, water13 as WA
CAMW=eval(os.environ.get('CAMW') or '((13,151,62),(10.8,54,45.5),30.,9,(10.8,54,45.5))')
a27=lambda *a: np.array(a,float)
LAB27=WA.LAB
class AcquaW:                                              # l'acqua ferma dentro la bacinella: una superficie piana, tagliata dalle pareti vere
    RG=(.0,.22,.42,.6,.76,.89,1.)                          # anelli dal centro al bordo: ogni punto sa quant'acqua ha sotto, e dove è bassa si vede il fondo
    def __init__(s,m,liv=4.2,n=120):
        s.n,s.liv=n,liv; q=len(s.RG)-1; F=[(0,1+(i+1)%n,1+i) for i in range(n)]+[(1+j*n+i,1+j*n+(i+1)%n,1+(j+1)*n+(i+1)%n,1+(j+1)*n+i) for j in range(q-1) for i in range(n)]; s.o=oggetto('acqua_in27',[(0,0,0)]*(1+q*n),F,m); s.o['nome']='acqua'; s.o.data.attributes.new('fondo','FLOAT','POINT')
        T=m.node_tree; u=[x for x in T.nodes if x.type=='OUTPUT_MATERIAL'][0]; v=u.inputs[0].links[0].from_socket; at=T.nodes.new('ShaderNodeAttribute'); at.attribute_name='fondo'; tr=T.nodes.new('ShaderNodeBsdfTransparent'); mx=T.nodes.new('ShaderNodeMixShader'); T.links.new(at.outputs['Fac'],mx.inputs[0]); T.links.new(tr.outputs[0],mx.inputs[1]); T.links.new(v,mx.inputs[2]); T.links.new(mx.outputs[0],u.inputs[0])
    def dentro(s,Q): y=np.clip(Q[:,1],0,11.6); r=2.6+.15*y; q=np.c_[np.abs(Q[:,0])-(16.05+.128*y-r),np.abs(Q[:,2])-(11.05+.133*y-r)]; return (np.hypot(np.maximum(q[:,0],0),np.maximum(q[:,1],0))+np.minimum(q.max(1),0)-r<-.02)&(Q[:,1]>.45)&(Q[:,1]<11.45)
    def posa(s,M):
        I=np.linalg.inv(M); le=min((M@a27(0,s.liv,0,1))[1],(M@np.r_[LAB27,1])[1]-.12); G=np.array([(x,y,z,1.) for y in np.linspace(.6,11.2,9) for x in np.linspace(-17,17,23) for z in np.linspace(-12,12,17)]); G=G[s.dentro(G)]; W=G@M.T; d=np.abs(W[:,1]-le); J=np.where(d<.7)[0]; s.o.hide_render=len(J)<2
        if len(J)<2: return
        c=W[J,:3].mean(0); c[1]=le
        if not s.dentro((np.r_[c,1]@I.T)[None,:3])[0]: k=J[int(np.argmin(d[J]))]; c=W[k,:3].copy(); c[1]=le
        th=np.arange(s.n)*2*math.pi/s.n; D=np.c_[np.cos(th),0*th,np.sin(th)]; a,b=np.zeros(s.n),np.full(s.n,60.)
        for _ in range(24): m=(a+b)/2; ok=s.dentro((np.c_[c+D*m[:,None],np.ones(s.n)]@I.T)[:,:3]); a=np.where(ok,m,a); b=np.where(ok,b,m)
        P=np.concatenate([[c]]+[c+D*(a*r)[:,None] for r in s.RG[1:]]); pr=np.zeros(len(P)); vivo=np.ones(len(P),bool)
        for h in np.arange(.15,9.,.3): ok=s.dentro((np.c_[P-np.array([0,h,0]),np.ones(len(P))]@I.T)[:,:3])&vivo; pr[ok]=h; vivo&=ok|(h<.5)
        f_=.10+.90*(1-np.exp(-pr/1.15)); s.o.data.attributes['fondo'].data.foreach_set('value',f_.astype(np.float32)); s.o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
def _lezF04():
    g=globals(); d={a:b for a,b in g.items()}; d['R']=r=type('R_',(dict,),{'__missing__':lambda s_,k_: g['R'][k_]})(); d['ripresa']=lambda f: (r.__setitem__(f.__name__,f),f)[1]; exec(compile(open('/home/claude/corso/lezioni/F04/riprese.py').read(),'F04','exec'),d); return d
SPW=float(os.environ.get('SPW','.561'))
def stesso_bagno(Z):                                       # lo stesso bagno della lezione del lavabo: pavimento di graniglia e piastrelle verdi
    print('PEZZI F04',{k:len(Z.oggetti(k)) for k in Z.P},flush=True); g=dict(globals()); exec(compile(open('/home/claude/corso/lezioni/E01/riprese.py').read(),'riprese01.py','exec'),g); via=[o for k in Z.P for o in Z.oggetti(k) if k.split('.')[0] in ('pavimento','muro','piastrelle','parete','battiscopa','muro_dx','muro_sx') and o.type=='MESH']; BB=[[round(v,1) for v in (np.array([tuple(o.matrix_world@Vector(c)) for c in o.bound_box]).min(0).tolist()+np.array([tuple(o.matrix_world@Vector(c)) for c in o.bound_box]).max(0).tolist())]+[o.name] for o in via]; print('VIA',BB,flush=True)
    nomi={o.name for o in via}; [bpy.data.objects.remove(bpy.data.objects[n]) for n in nomi]; prima={o.name for o in bpy.data.objects}; Z2=g['importa']('E01',togli=('asciugamano','mob','cas')); bpy.context.view_layer.update(); tieni={o.name for k in ('pavimento','muro') for o in Z2.oggetti(k)}
    for n in tieni: o=bpy.data.objects[n]; M=o.matrix_world.copy(); o.parent=None; o.matrix_world=M
    [bpy.data.objects.remove(bpy.data.objects[n]) for n in [o.name for o in bpy.data.objects if o.name not in prima and o.name not in tieni]]; [o.__setitem__('nome','muro' if o.name.startswith('muro') else 'pavimento') for o in bpy.data.objects if o.name in tieni]
def versa_mh():
    D=_lezF04(); Z,S=D['bagno_f04']('intero',CAMW); stesso_bagno(Z); w=AcquaQ('f04_mhq',D['acqua'](sporca=SPW,nome='acqua_v',tinta=(.33,.31,.23))); prima=set(bpy.data.objects); bacinella(); bpy.context.view_layer.update()
    BO=[o for o in bpy.data.objects if o not in prima and o.type=='MESH' and not o.hide_render]; C=np.concatenate([np.array([tuple(o.matrix_world@Vector(c)) for c in o.bound_box]) for o in BO]); lo,hi=C.min(0),C.max(0); T0=Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2])); print('bacinella: larga',((hi-lo)*10).round(1))
    az=mat('bac_azz27',c=(.0423,.3663,.4621),r=.52,coat=0.)[0]
    for o in BO:
        o['nome']='bacinella'; o['m27']=[float(v) for r in (T0@o.matrix_world) for v in r]; o.parent=None
        for k in o.material_slots: k.link='OBJECT'; k.material=az
    IN=AcquaW(D['grigia']('acqua_in27',.45)); PO=np.load(POSEW); NT=len(PO['t']); H=[ManoPezzo('right'),ManoPezzo('left')]; ST=[]
    for l in ('right','left'):
        q=f'/home/claude/corso/lezioni/F04/manicaw_{l}.npz'
        if not os.path.exists(q): ST.append(None); continue
        Q=np.load(q); I=(np.cumsum(Q['I'].astype(np.int64),axis=0)%65536).astype(np.uint16); ST.append((I,{k:Q[k] for k in ('mi','ma','F','rip','n','nt')}))
    KV=int(np.argmax(np.degrees(np.arccos(np.clip(PO['B'][:,1,1],-1,1)))>84)); SD=WA.sdf_bacinella()      # da qui in poi la bacinella è vuota
    def mano(h,k):
        R,W=PO['R'][h][k],PO['W'][h][k]; q=dict(R=R,W=W,p=_ang13(PO['v'][h][k],PO['po'][h][k]),E=PO['E'][h][k],Sp=PO['Sp'][h][k]); m=None
        if os.environ.get('SENZA_MANICA'): m=False
        elif ST[h]: I,Q=ST[h]; m=(I[k]/65535.*(Q['ma']-Q['mi'])+Q['mi']+W,Q['F'],Q['rip'],int(Q['n']),int(Q['nt']))
        X=PO['B'][k]@WA.BAC; X=X if h==0 else WA.SPEC@X@WA.SPEC; Xi=np.linalg.inv(X); f=SD[h]; H[h].metti(q,lambda P,Xi=Xi,f=f: f(np.asarray(P)@Xi[:3,:3].T+Xi[:3,3]),m)
        for o in H[h].O[:4]:                               # gomma e polsino non entrano nella bacinella: dove toccano si schiacciano
            me=o.data; V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); Y=np.c_[V[:,0],V[:,2],-V[:,1]]*10.*(np.array([1.,1,1]) if h==0 else np.array([-1.,1,1])); Y=Y@Xi[:3,:3].T+Xi[:3,3]; mg=.05 if o.name.startswith('mh_guanto') else .07 if o.name.startswith('mh_orlo') else .16; e_=0.
            for _ in range(4): Dd=f(Y); e_=max(e_,-float(Dd.min())); Y=Y+np.maximum(0,mg-Dd)[:,None]*PG.grad(f,Y) if (Dd<mg).any() else Y
            if h==0: Y[:,1]=np.minimum(Y[:,1],-72.6-(.05 if o.name.startswith('mh_guanto') else .06 if o.name.startswith('mh_orlo') else .13 if o.name.startswith('mh_fodera') else .24)+np.maximum(0,Y[:,2]-14.9)*1.1)      # il polsino largo sta tutto sotto il fondo, e risale solo davanti
            Y=(Y@X[:3,:3].T+X[:3,3])*(np.array([1.,1,1]) if h==0 else np.array([-1.,1,1])); me.vertices.foreach_set('co',(np.c_[Y[:,0],-Y[:,2],Y[:,1]]*.1).astype(np.float32).ravel()); me.update(); os.environ.get('MISURE') and print('   schiacciato',o.name,round(e_,2),'cm',flush=True)
        if os.environ.get('MISURE'): print('MANO',k,('destra','sinistra')[h],H[h].mis,flush=True)
    def sporca(k):                                         # l'acqua del water comincia pulita e si sporca mentre arriva quella della bacinella; il getto è sempre sporco
        m=w.o.data.materials[0]; T=m.node_tree; n=T.nodes.get('quanto_sporca')
        if n is None:
            X=[x for x in T.nodes if x.type=='MIX_SHADER' and not x.inputs[0].is_linked and abs(x.inputs[0].default_value-SPW)<1e-4]; print('acqua: nodo trovato',len(X),m.name,flush=True)
            g=T.nodes.new('ShaderNodeNewGeometry'); z=T.nodes.new('ShaderNodeSeparateXYZ'); n=T.nodes.new('ShaderNodeMapRange'); n.name='quanto_sporca'; T.links.new(g.outputs['Position'],z.inputs[0]); T.links.new(z.outputs[2],n.inputs[0]); n.inputs[1].default_value=2.34; n.inputs[2].default_value=2.75; n.inputs[4].default_value=SPW
            for x in X: T.links.new(n.outputs[0],x.inputs[0])
            # il getto nasce piano: dietro il bordo è trasparente, sopra il bordo diventa pieno
            U=[x for x in T.nodes if x.type=='OUTPUT_MATERIAL'][0]; v=U.inputs[0].links[0].from_socket; vm=T.nodes.new('ShaderNodeVectorMath'); vm.operation='SUBTRACT'; vm.name='dal_bordo'; T.links.new(g.outputs['Position'],vm.inputs[0]); dt=T.nodes.new('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; T.links.new(vm.outputs[0],dt.inputs[0]); an=math.radians(36.1-float(PO['g'][0])); dt.inputs[1].default_value=(-math.cos(an),math.sin(an),0.)
            mr=T.nodes.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; T.links.new(dt.outputs['Value'],mr.inputs[0]); mr.inputs[1].default_value=-.20; mr.inputs[2].default_value=.14; tr=T.nodes.new('ShaderNodeBsdfTransparent'); mx=T.nodes.new('ShaderNodeMixShader'); T.links.new(mr.outputs[0],mx.inputs[0]); T.links.new(tr.outputs[0],mx.inputs[1]); T.links.new(v,mx.inputs[2]); T.links.new(mx.outputs[0],U.inputs[0])
        b=(PO['B'][k]@np.r_[WA.LAB,1])[:3]; T.nodes['dal_bordo'].inputs[1].default_value=(b[0]*.1,-b[2]*.1,b[1]*.1)
        u=min(1.,max(0.,(k-27)/50.)); n.inputs[3].default_value=.06+(SPW*.85-.06)*u*u*(3-2*u)
    def anim(k):
        k=int(round(k)); i=k/2.; w.posa(k); sporca(k); M=PO['B'][k]; X=Matrix(np.array(W0)@M@np.linalg.inv(np.array(W0)))
        for o in BO: v=o['m27']; o.matrix_world=X@Matrix([list(v[4*j:4*j+4]) for j in range(4)])
        IN.posa(M); IN.o.hide_render=bool(IN.o.hide_render or k>=KV); bpy.context.view_layer.update(); mano(0,k); mano(1,k)
    return dict(n=NT,anim=anim,camp=8)
R['versa_mh']=versa_mh
'''
exec(compile(_VW,'versa_mh_dentro','exec'),_U4); R['versa_mh']=_U4['R']['versa_mh']; avvolgi_vero(R,'F04')
_s=open('/home/claude/corso/lezioni/E13/gira13.py').read(); _s=_s[_s.index('import time'):].replace("prendi('e13_mh')","prendi('versa_mh')").replace("'SIFONE fotogramma'","'WATER fotogramma'"); exec(compile(_s,'gira_w','exec'))
