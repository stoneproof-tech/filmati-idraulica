

sys.path.insert(0,'/home/claude/corso/acqua'); import scene as SC; PELLE='/home/claude/corso/acqua/pelle/'
from scipy.spatial import cKDTree
CAM['V']=((.35,-5.35,6.35),(.02,.17,-.62),44,(0,0,-1.1))
class Vera:
    def __init__(s,nome,cx,m): s.nome=nome; s.cx=cx; s.o=oggetto('acqua_v',[(0,0,-9),(.01,0,-9),(0,.01,-9)],[(0,1,2)],m); s.o['nome']='acqua'; s.o.location=(cx,0,0); s.V=None
    def posa(s,k):
        q=f'{PELLE}{s.nome}/{int(k):04d}.npz'; d=np.load(q); V,F=d['V'],d['F']; s.V=V; o=s.o; o.hide_render=len(F)==0
        if len(F)==0: return
        me=bpy.data.meshes.new('acqua_v'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); v=o.data; me.materials.append(v.materials[0]); o.data=me; bpy.data.meshes.remove(v)
def galleggia_v(S,w,posto=None):
    su=w.V[:,2]>-1.92; T=cKDTree(w.V[su,:2]); Z=w.V[su,2]; L=[q for q in S if q[1]==w.cx]; P=np.array([(x,y) for _,_,x,y in L]) if posto is None else posto; d,j=T.query(P,k=3)
    for (o,cx,_,_),(x,y),d_,j_ in zip(L,P,d,j): z=float(np.median(Z[j_])); o.location=(cx+x,y,z+o.scale[2]*.25); o.hide_render=bool(d_[0]>.05)
def corrente(nome,P,n):
    import pelle as PE; d=SC.S[nome]; pr=d.get('prima',0); P=np.array(P,float); via_=np.zeros(len(P),bool); O=[]; Xn,Yn=74,88; ap=int(d['apri']/PASSO*2+pr*2) if 'apri' in d else 10**9
    for f in range(n):
        O.append((P.copy(),via_.copy()))
        for s in (0,1):
            q=f'/home/claude/corso/acqua/part/{nome}/{(f+pr)*2+s:04d}.vel'
            if not os.path.exists(q): continue
            D=np.fromfile(q,np.float32); tz=D[:Xn*Yn].reshape(Yn,Xn); v=D[Xn*Yn:].reshape(Yn,Xn,3); w=cv2.GaussianBlur(v,(0,0),1.1); U=w[...,:2]/(w[...,2:]+1e-3); i=np.clip(((P[:,0]+1.85)/.05).astype(int),0,Xn-1); j=np.clip(((P[:,1]+2.20)/.05).astype(int),0,Yn-1); u=U[j,i]; sp=np.hypot(u[:,0],u[:,1]); u*=np.minimum(1,14/(sp+1e-6))[:,None]; fo=PE.fondo(np.c_[P,tz[j,i]]); fermo=(fo<.035)&(np.hypot(P[:,0],P[:,1])>.5); N_=P+u/24*(~fermo)[:,None]; ok=PE.parete(np.c_[N_,np.full(len(N_),-1.2)])>.05; P=np.where(ok[:,None],N_,P)
            if (f+pr)*2+s>ap: via_|=(np.hypot(P[:,0],P[:,1])<.20)
    return O
def lavello_vero(nome,neb=.40,extra=()):
    B=cucina_piena(cesti=(False,True),acqua_si=(False,True),extra=(con_ventosa_n,stracci_messi)+tuple(extra),neb=neb); luce_cucina_n(); gocce_piano(150,4); cam('V'); B.W=Vera(nome,0,B.am); B.S=schiuma([0],n=110)+B.S if False else B.S; return B
def posa_v(B,P): x,y,z,inc,g=P; B.p.location=(x,y,z); B.p.rotation_euler=(0,inc,0); schiaccia_n(B,g)
def vera(nome,bordo,camp=8,da=0,quanti=0,**k):
    def r():
        d=SC.S[nome]; B=lavello_vero(nome); B.S+=schiuma([0],semi=11,n=120); C_=corrente(nome,[(x,y) for _,c,x,y in B.S if c==0],d['n']+1)
        for m in bpy.data.materials:
            if m.name.startswith(('schiuma','briciola')): m['nebbia']=1
        def anim(f): f=f+da*PASSO; B.W.posa(round(f/PASSO)); posa_v(B,d['p'](f)); B.V[-3.9].posa(LIV); k_=min(d['n'],round(f/PASSO)); galleggia_v(B.S,B.W,C_[k_][0]); [setattr(q[0],'hide_render',True) for q,v_ in zip([q for q in B.S if q[1]==0],C_[k_][1]) if v_]; galleggia([q for q in B.S if q[1]!=0],B.V,LIV)
        return dict(n=((quanti or d['n'])-1)*PASSO+.5,lastra=28,anim=anim,bordo=bordo,camp=camp,**k)
    r.__name__='vera_'+nome; R['vera_'+nome]=r
vera('colpo',(.205,.765,.06,1.0)); vera('colpi',(.205,.765,.06,1.0),da=12,quanti=28); vera('entra',(.19,1.0,.04,1.0)); vera('via',(.19,.90,.04,1.0))
