




if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
if 'DitoMT' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mano_telefono.py').read(),'mano_telefono.py','exec'),globals())
class Indice27:
    def __init__(s,manica=120.,esce=(14,34,104),gomito=(9,27,50),nuda=False): s.d=DitoMT(type('piano27',(),dict(M=_sistema_mt((0,0,0),(0,1,0),(0,0,-1)))),manica=manica,nuda=nuda); s.O=s.d.O; s.esce=Vector(esce); s.go=Vector(gomito)
    def su(s,p,alto=0.,via=0.):
        q=Vector(p)+Vector((0,alto,0))+s.esce*via; D=np.eye(4); D[:3,3]=np.array((q.x,-q.z,q.y))-np.array((0,-4.,.86)); s.d.H.posa(s.d.g,s.d.t.M@D@s.d.P,tuple(q+s.go+Vector((-.10*q.x,0,0)))); s.d.H.mo.hide_render=bool(via>.985)
FILE_INDICA={}
def _monta_indica(nome):
    d=_monta_fila(nome); P=next(c.cell_contents for c in d['anim'].__closure__ if isinstance(c.cell_contents,list) and c.cell_contents and isinstance(c.cell_contents[0],Pezzo_fila)); [p.alza(0.) for p in P]; bpy.context.view_layer.update(); H=Indice27(**FILE_INDICA[nome][1]); Q=[]
    for k,p in enumerate(P):
        x,z,*alt=FILE_INDICA[nome][0].get(k,(0.,.16*p.d)); x+=p.x; z+=p.z; h=None
        if alt: Q.append(Vector((x,alt[0],z))); continue
        try: h=bvh_mondo([o for o in p.O if o.type=='MESH']).ray_cast(v3(x,90,z),Vector((0,0,-1)),95)[0]
        except Exception: pass
        Q.append(Vector((x,(h.z/K if h else p.y+p.h)+.12,z)))
    n=len(P); print('dito:',[tuple(round(c,1) for c in q) for q in Q],flush=True)
    def anim(f):
        i=f/1.25; k=min(n-1,max(0,int(i//12))); u=i-12*k; via=0.; alto=0.
        if u<4 and k==0: p=Q[0]; e=1-(1-min(1.,max(0.,u/4.)))**1.6; via=1-e; alto=2.5*(1-e)
        elif u<4: e=sm((u+3)/7.); a,b=Q[k-1],Q[k]; p=a.lerp(b,e); alto=(5.+.10*(b-a).length+max(0.,max(a.y,b.y)-(a.y+(b.y-a.y)*e))*.5)*math.sin(math.pi*e)
        elif u<9: p=Q[k]; alto=.9*max(0.,math.sin(math.pi*(u-4.6)/1.4)) if 4.6<u<6. else 0.
        elif k<n-1: e=sm((u-9)/7.); a,b=Q[k],Q[k+1]; p=a.lerp(b,e); alto=(5.+.10*(b-a).length+max(0.,max(a.y,b.y)-(a.y+(b.y-a.y)*e))*.5)*math.sin(math.pi*e)
        else: p=Q[k]; e=min(1.,(u-9)/3.); via=e**1.6; alto=3.*e
        if i>=12*n: via=1.; p=Q[-1]
        H.su(p,alto,via)
    d.update(anim=anim,mobili=H.O,fuori_no=('mano',)+tuple(p.nome for p in P),lastra=52); return d
def indica_fila(nome,L,tocca=None,mano=None,**k):
    fila_attrezzi(nome,L,**k); FILE_INDICA[nome]=(dict(tocca or {}),dict(mano or {})); v=FILE_FILA[nome]; come=lambda v: v if isinstance(v,str) else (v[0],getattr(getattr(v[1],'__code__',None),'co_code',b'').hex()[:80],repr(v[2:])); d={}; exec(compile(f"def {nome}():\n    {'indica: '+repr(([come(q) for q in v[0]],v[1:],tocca,mano))!r}\n    return _monta_indica({nome!r})",'indica_'+nome,'exec'),globals(),d); return ripresa(d[nome])
