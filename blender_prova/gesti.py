

import runpy
m=runpy.run_path(f'/home/claude/corso/lezioni/{LEZ}/scaletta.py'); U={}
for _,Q in m['CAPITOLI']:
    for r in Q:
        if r['t']=='A': U.setdefault(r['img'],set()).update((int(r['a']),int(r['b'])))
FLUIDI=('acqua','goccia','gocce','polvere','fumo','bolla','bolle','aria','odore','spruzz','schizz','scintill','fiamma','grumo','schium','nebbia','vapore','sporco','trucioli','segno','puzza','freccia','luce','onda','getto','calore','briciol')
def vivo_GS(o):
    try: o.name; return True
    except ReferenceError: return False
def nm_GS(o): return str(o.get('nome') or o.name)
def attr_GS(o): k=nm_GS(o); return k.startswith('a.') or o.name.startswith('a_')
def flu_GS(o): k=(nm_GS(o)+' '+o.name).lower(); return any(x in k for x in FLUIDI)
_VV={}
def punti_GS(o,cam_inv,tx,ty):
    me=o.data; n=len(me.vertices)
    if n==0: return None
    a=np.empty(n*3,np.float32); me.vertices.foreach_get('co',a); a=a.reshape(-1,3)
    if n>240: a=a[::n//240]
    M=np.array(cam_inv@o.matrix_world); p=a@M[:3,:3].T+M[:3,3]; z=-p[:,2]; ok=z>.02
    if not ok.any(): return 0.,(0,0,0,0),9e9
    q=p[ok]; x=q[:,0]/z[ok]/tx; y=q[:,1]/z[ok]/ty; d=(abs(x)<1)&(abs(y)<1); f=float(d.sum())/len(a)
    if f==0: return 0.,(0,0,0,0),float(z[ok].min())
    x=np.clip(x[d],-1,1); y=np.clip(y[d],-1,1); return f,(float(x.min()),float(y.min()),float(x.max()),float(y.max())),float(z[ok].min())
def area_GS(b): return max(0,b[2]-b[0])*max(0,b[3]-b[1])/4
def mondo_GS(o): c=[o.matrix_world@Vector(v) for v in o.bound_box]; a=np.array([tuple(v) for v in c]); return a.min(0),a.max(0)
def in_aria_GS(L,tutti):
    nomi={o.name for o in L}; P=[]; lo=np.full(3,9e9); hi=-lo
    for o in L:
        a=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',a); a=a.reshape(-1,3); a=a[::max(1,len(a)//160)]; M=np.array(o.matrix_world); q=a@M[:3,:3].T+M[:3,3]; P.append(q); lo=np.minimum(lo,q.min(0)); hi=np.maximum(hi,q.max(0))
    P=np.vstack(P); P=P[::max(1,len(P)//260)]; best=9.
    for o in tutti:
        if o.name in nomi or o.hide_render or o.type!='MESH' or flu_GS(o) or not len(o.data.polygons): continue
        a,b=mondo_GS(o)
        if (a>hi+best).any() or (b<lo-best).any(): continue
        I=o.matrix_world.inverted(); s=o.matrix_world.median_scale or 1.
        for p in P:
            try: ok,c,_,_=o.closest_point_on_mesh(I@Vector(p),distance=best/s)
            except Exception: break
            if ok: best=min(best,(o.matrix_world@c-Vector(p)).length)
            if best<.02: return best/K
    return best/K
SOLO_=os.environ.get('NOMI','').split('+') if os.environ.get('NOMI') else None
for nome in (SOLO_ or U):
    if nome not in R: print('manca',nome); continue
    if not SOLO_ and not os.environ.get('TUTTE') and os.path.exists(OUT+nome+'/fatto'): continue
    try:
        pulisci(); d=prendi(nome); S=bpy.context.scene; motore_clip(480,270,4); n=math.ceil(d['n']/PASSO); mob=d.get('mobili'); usi=sorted(x for x in U.get(nome,{0,n-1})); a0,b0=min(usi),max(usi); av=[]
        if b0>n-1: av.append(f'!! usa il fotogramma {b0} ma l’ultimo è {n-1}')
        cam=S.camera; St={}; prec={}; veloci={}
        for f in range(min(a0,n-1),min(b0,n-1)+1):
            d['anim'](f*PASSO); bpy.context.view_layer.update(); L=[o for o in ((mob(f*PASSO) if callable(mob) else mob) or []) if o.type=='MESH']; ci=cam.matrix_world.inverted(); tx=cam.data.sensor_width/2/cam.data.lens; ty=tx*9/16; G={}
            for o in L+[o for q in prec.values() for o in q[2] if vivo_GS(o) and o not in L]:
                k=nm_GS(o); 
                if o.hide_render: r=(0.,(0,0,0,0),9e9)
                else: r=punti_GS(o,ci,tx,ty) or (0.,(0,0,0,0),9e9)
                g=G.setdefault(k,[0.,[9,9,-9,-9],[],False,o]); g[2].append(o); g[3]|=not o.hide_render
                if r[0]>0: g[0]=max(g[0],r[0]); b=g[1]; g[1]=[min(b[0],r[1][0]),min(b[1],r[1][1]),max(b[2],r[1][2]),max(b[3],r[1][3])]
            for k,g in G.items():
                A_=area_GS(g[1]) if g[0]>0 else 0.; o=g[4]; c=((g[1][0]+g[1][2])/2,(g[1][1]+g[1][3])/2); pr=prec.get(k)
                if pr and not flu_GS(o):
                    if g[0]>.12 and A_>.0006 and not pr[3]: av.append(f'COMPARE {k} al {f} ({A_*100:.1f}% del quadro, in {c[0]:+.2f},{c[1]:+.2f})')
                    if pr[0]>.12 and pr[1]>.0006 and not g[3]: av.append(f'SPARISCE {k} al {f} ({pr[1]*100:.1f}% del quadro, in {pr[4][0]:+.2f},{pr[4][1]:+.2f})')
                    if g[0]>.5 and pr[0]>.5: v=math.hypot((c[0]-pr[4][0])/2,(c[1]-pr[4][1])/2*9/16); veloci[k]=max(veloci.get(k,(0,0)),(v,f))
                G[k]=(g[0],A_,g[2],g[3],c,o)
            for q,dove in ((min(a0,n-1),'INIZIO'),(min(b0,n-1),'FINE')):
                if f==q:
                    tutti=[o for o in S.objects if o.type=='MESH' and not o.hide_render]
                    for k,g in G.items():
                        if g[0]<=.01 or g[1]<.0004 or flu_GS(g[5]): continue
                        if attr_GS(g[5]): di=in_aria_GS([o for o in g[2] if not o.hide_render],tutti); av.append(f'{dove} attrezzo in quadro: {k} ({g[1]*100:.1f}%, in {g[4][0]:+.2f},{g[4][1]:+.2f}) a {di:.1f} cm da tutto')
                        else:
                            di=in_aria_GS([o for o in g[2] if not o.hide_render],tutti)
                            if di>.5: av.append(f'{dove} pezzo in aria: {k} a {di:.1f} cm da tutto ({g[1]*100:.1f}%, in {g[4][0]:+.2f},{g[4][1]:+.2f})')
            prec=G
        for k,(v,f) in veloci.items():
            if v>.10: av.append(f'VELOCE {k} al {f}: {v*100:.0f}% della larghezza in un fotogramma')
        for k,en,x0,x1,_c in d.get('_fuori',[]):
            if en and x0<4 and a0*PASSO>x0+3: av.append(f'TAGLIA L’ENTRATA di {k}: la lezione parte da {a0}, l’attrezzo entra fra {x0/PASSO:.0f} e {x1/PASSO:.0f}')
            if not en and b0*PASSO<x1-3: av.append(f'TAGLIA L’USCITA di {k}: la lezione finisce a {b0}, l’attrezzo esce fra {x0/PASSO:.0f} e {x1/PASSO:.0f} (ultimo {n-1})')
        print('##',nome,f'{a0}-{b0} di {n-1}','OK' if not av else '',flush=True); [print('    ',x,flush=True) for x in dict.fromkeys(av)]
    except Exception as e: import traceback; print('!!',nome,traceback.format_exc()[-700:],flush=True)

def fig_GS(o): return nm_GS(o).replace('a.','')
for k,v in (m.get('ICONE') or {}).items():
    try:
        im,i,rit=(list(v)+[None,None])[:3]
        if im not in R or os.path.exists(OUT+im+'/fatto') and not os.environ.get('TUTTE') or SOLO_: continue
        pulisci(); d=prendi(im); S=bpy.context.scene; motore_clip(480,270,4); nmax=math.ceil(d['n']/PASSO)-1; d['anim'](min(i,nmax)*PASSO); bpy.context.view_layer.update(); cam=S.camera; ci=cam.matrix_world.inverted(); tx=cam.data.sensor_width/2/cam.data.lens; ty=tx*9/16; c=rit or (0,0,1,1); T_=[o for o in S.objects if o.type=='MESH' and not o.hide_render and (fig_GS(o)==k or fig_GS(o).split('#')[0]==k)]
        if i>nmax: print('     ICONA',k,'usa il fotogramma',i,'ma l’ultimo di',im,'è',nmax,flush=True)
        if not T_: continue
        b=[9,9,-9,-9]; fmax=0
        for o in T_:
            f_,q,_=punti_GS(o,ci,tx,ty) or (0,(0,0,0,0),0)
            if f_>0: fmax=max(fmax,f_); b=[min(b[0],q[0]),min(b[1],q[1]),max(b[2],q[2]),max(b[3],q[3])]
        x0,x1,y0,y1=(b[0]+1)/2,(b[2]+1)/2,1-(b[3]+1)/2,1-(b[1]+1)/2
        if fmax<=0: print('     ICONA',k,'vuota:',im,i,'la cosa non è nel quadro',flush=True); continue
        ox=max(0,min(x1,c[2])-max(x0,c[0])); oy=max(0,min(y1,c[3])-max(y0,c[1])); q_=ox*oy/max(1e-6,(x1-x0)*(y1-y0))
        if q_<.5: print('     ICONA',k,f'ritaglio sbagliato: {im} {i} la cosa sta in ({x0:.2f},{y0:.2f},{x1:.2f},{y1:.2f}), il ritaglio è {tuple(c)}',flush=True)
    except Exception as e: import traceback; print('!! ICONA',k,traceback.format_exc()[-300:],flush=True)
