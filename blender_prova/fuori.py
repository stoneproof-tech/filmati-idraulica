

FLUIDI_=('acqua','goccia','gocce','polvere','fumo','bolla','bolle','aria','odore','spruzz','schizz','scintill','fiamma','grumo','schium','nebbia','vapore','sporco','trucioli','truciolo','segno','segni','puzza','freccia','luce','onda','getto','calore','briciol','calcare','pozza','filo_','pelo')
def _nmF(o): return str(o.get('nome') or o.name)
def _fluF(o): k=(_nmF(o)+' '+o.name).lower(); return any(x in k for x in FLUIDI_)
_NOMI={}
def nominati(nome,i0,i1):
    if not _NOMI:
        import json
        try: _NOMI.update(json.load(open('/home/claude/corso/fabbrica/nominati.json')))
        except Exception: _NOMI['_']={}
    r=set(); [r.update(v) for i,v in _NOMI.get(nome,{}).items() if i0-.01<=int(i)<=i1+.01]; return r
def _campioni(o,k=260):
    n=len(o.data.vertices); a=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',a); a=a.reshape(-1,3); a=a[::max(1,n//k)]; M=np.array(o.matrix_world); return a@M[:3,:3].T+M[:3,3]
def _vicino(P,nomi,limite=.9):
    lo,hi=P.min(0),P.max(0); best=limite; ip=None
    for o in bpy.context.scene.objects:
        if o.type!='MESH' or o.name in nomi or o.hide_render or _fluF(o) or not len(o.data.polygons): continue
        B=np.array([tuple(o.matrix_world@Vector(v)) for v in o.bound_box]); a,b=B.min(0),B.max(0)
        if (a>hi+best).any() or (b<lo-best).any(): continue
        I=o.matrix_world.inverted(); s=o.matrix_world.median_scale or 1.
        for i,p in enumerate(P):
            if ((p<a-best)|(p>b+best)).any(): continue
            try: ok,c,_,_=o.closest_point_on_mesh(I@Vector(p),distance=best/s)
            except Exception: break
            if ok:
                q=(o.matrix_world@c-Vector(p)).length
                if q<best: best,ip=q,i
        if best<.004: break
    return best/K,(P[ip] if ip is not None else None)
def _sotto(P,nomi):
    S=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get(); Q=P[np.argsort(P[:,2])][:60]; best=None
    for p in Q[::3]:
        o_=Vector(p)-Vector((0,0,.004))
        for _ in range(8):
            ok,loc,nn,_i,ob,_m=S.ray_cast(dg,o_,Vector((0,0,-1)),distance=2.2)
            if not ok: break
            if ob.name in nomi or ob.hide_render or _fluF(ob): o_=Vector(loc)-Vector((0,0,.004)); continue
            if abs(nn.z)>.7: best=min(best,(p[2]-loc.z)/K) if best is not None else (p[2]-loc.z)/K
            break
    return best
def fuori_quadro(d,nome,parla=True):
    mob=d.get('mobili'); S=bpy.context.scene; cam=S.camera; n=int(d['n']); an0=d['anim']
    if callable(mob): L0=[]; [L0.append(o) for f in range(0,n,4) for o in (mob(f) or []) if o not in L0]
    else: L0=list(mob or [])
    O=[o for o in dict.fromkeys(L0) if o is not None and o.type=='MESH' and not _fluF(o) and _nmF(o) not in d.get('fuori_no',())]
    if not O: return []
    G={}
    for o in O: G.setdefault(('a.' if o.name.startswith('a_') else '')+_nmF(o),[]).append(o)
    tx=cam.data.sensor_width/2/cam.data.lens; ty=tx*9/16; st=1; t0=time.time(); T={k:{} for k in G}; W={}; fs=[]; f=0
    def dentro(P,Mi,mar=1.):
        q=P@Mi[:3,:3].T+Mi[:3,3]; z=-q[:,2]; ok=z>.03; x=np.where(ok,q[:,0]/np.maximum(z,1e-3)/tx,9); y=np.where(ok,q[:,1]/np.maximum(z,1e-3)/ty,9); i=(abs(x)<mar)&(abs(y)<mar)
        return float(i.mean()),(float((x[i].max()-x[i].min())*(y[i].max()-y[i].min())/4) if i.any() else 0.)

    pos={}
    for f in (0,n//4,n//2,3*n//4,n-1): an0(f); bpy.context.view_layer.update(); [pos.setdefault(o,[]).append(np.array(o.matrix_world.translation)) for o in O]
    H={}
    for k,L in G.items():
        if len(L)<=6 and not k.startswith('a.'):
            q=[np.array(pos[o]) for o in L]
            if any(np.abs((x-x[:1])-(q[0]-q[0][:1])).max()>.05 for x in q[1:]): H.update({f'{k}#{i}':[o] for i,o in enumerate(L)}); continue
        H[k]=L
    G=H; T={k:{} for k in G}; f=0
    while f<n:
        an0(f); bpy.context.view_layer.update(); Mi=np.array(cam.matrix_world.inverted()); fs.append(f)
        for k,L in G.items():
            V=[o for o in L if not o.hide_render]
            if V: P=np.vstack([_campioni(o,60 if len(V)<12 else 12) for o in V[:80]]); a,b=dentro(P,Mi); T[k][f]=(P.mean(0),a,b)
        if len(fs)==8: st=max(1,min(4,int((time.time()-t0)/8*n/14)))
        f+=st

    Kp=[k for k in G if not k.startswith('a.') and len(T[k])>3]; capo={k:k for k in Kp}
    def su_(k):
        while capo[k]!=k: k=capo[k]
        return k
    def corsa(k): c=np.array([T[k][x][0] for x in sorted(T[k])]); return float(np.linalg.norm(c-c[0],axis=1).max())
    CO={k:corsa(k) for k in Kp}
    for i,x in enumerate(Kp):
        for y in Kp[i+1:]:
            if CO[x]<.12 or CO[y]<.12: continue
            X=[f_ for f_ in fs if f_ in T[x] and f_ in T[y]]
            if len(X)<4: continue
            A=np.array([T[x][f_][0] for f_ in X]); B_=np.array([T[y][f_][0] for f_ in X]); of=A-B_; dv=float(np.linalg.norm(of-of[0],axis=1).max())
            if dv<.06+.45*float(np.linalg.norm(of[0])) and dv<.45*max(CO[x],CO[y]): capo[su_(y)]=su_(x)
    for k in Kp:
        r=su_(k)
        if r==k: continue
        G[r]=G[r]+[o for o in G[k] if o not in G[r]]
        for f_,(c,a_,b_) in T[k].items(): q=T[r].get(f_); T[r][f_]=(c,a_,b_) if q is None else ((q[0]+c)/2,max(q[1],a_),q[2]+b_)
    INS={}; [INS.setdefault(su_(k),set()).add(k.split('#')[0]) for k in Kp]
    G={k:L for k,L in G.items() if k not in capo or capo[k]==k}
    EV=[]; F=np.array(fs)
    def moto(k,A,B,avanti,w=None):
        X=[x for x in fs if A<=x<=B]; c=np.array([T[k][x][0] for x in X]); 
        if len(X)<4: return None
        v=np.linalg.norm(np.diff(c,axis=0),axis=1)/np.diff(X); w=w or int(np.ceil(34/st))
        if avanti:
            u=v[:w]; m=u.max(); 
            if m<.006: return None
            i=int(np.argmax(u>.45*m)); a=i
            while a>0 and u[a-1]>.08*m: a-=1
            j=i
            while j<len(u) and u[j]>.16*m: j+=1
            return X[a],X[min(j,len(X)-1)],float(np.linalg.norm(c[a]-c[min(j,len(X)-1)]))
        r=moto_inv(X,v,w); return r and (*r,float(np.linalg.norm(T[k][r[0]][0]-T[k][r[1]][0])))
    def moto_inv(X,v,w):
        u=v[::-1][:w]; m=u.max()
        if m<.006: return None
        i=int(np.argmax(u>.45*m)); a=i
        while a>0 and u[a-1]>.08*m: a-=1
        j=i
        while j<len(u) and u[j]>.16*m: j+=1
        N=len(X)-1; return X[N-min(j,N)],X[N-a]
    for k,L in G.items():
        if not T[k]: continue
        att=k.startswith('a.'); base=k[2:] if att else k.split('#')[0]; X=sorted(T[k]); I=[]; a=X[0]
        for p,q in zip(X,X[1:]+[10**6]):
            if q-p>st*1.5: I.append((a,p)); a=q
        for a,b in I:
            if b-a<6: continue
            for lato in (1,0):
                f0=a if lato else b; c,fr,ar=T[k][f0]
                m=moto(k,a,b,bool(lato)) if fr>.01 and ar>=.0004 else None
                if fr>.01 and ar>=.0004 and att and (not m or m[2]<.10): m=moto(k,a,b,bool(lato),9999)
                if os.environ.get('FUORI_DBG'): print('   dbg',k,'entra' if lato else 'esce',a,b,'dentro %.2f area %.4f'%(fr,ar),m,flush=True)
                if fr<=.01 or ar<.0004: continue
                if not m or m[2]<(.10 if att else .30): continue
                s,e,_l=m
                if not att and (lato and s>a+24 or not lato and e<b-24): continue
                nomi={o.name for o in L}; giro_=[x for x in fs if s+3<=x<=min(b,s+28)] if lato else [x for x in fs if max(a,e-28)<=x<=e-3][::-1]; tocca=None
                presso=None
                for x in giro_[::max(1,2//st)]:
                    an0(x); bpy.context.view_layer.update(); V_=[o for o in L if not o.hide_render]
                    if not V_: continue
                    P_=np.vstack([_campioni(o,70 if len(V_)<8 else 10) for o in V_[:40]]); q_=_vicino(P_[::max(1,len(P_)//220)],nomi,.14)[0]
                    if q_<.45: tocca=x; break
                    if presso is None and q_<1.3: presso=x
                if tocca is None and not att: tocca=presso
                if tocca is not None: s,e=(s,tocca) if lato else (tocca,e)
                elif att and e-s>13: s,e=(s,s+12) if lato else (e-12,e)
                if e-s<8: s,e=(s,min(b,s+8)) if lato else (max(a,e-8),e)
                an0(f0); bpy.context.view_layer.update(); V=[o for o in L if not o.hide_render]; P=np.vstack([_campioni(o,90 if len(V)<8 else 12) for o in V[:60]]); di,_p=_vicino(P[::max(1,len(P)//260)],nomi)
                if os.environ.get('FUORI_DBG'): print('   dbg distanza',round(di,2),flush=True)
                if di<(.6 if att else 2.0) or not att and tocca is None: continue
                i0,i1=((0,s/PASSO) if a<1.5 else (a/PASSO,s/PASSO)) if lato else (e/PASSO,b/PASSO)
                if ({base} if att else INS.get(k,{base}))&nominati(nome,i0,i1): 
                    an0(f0); bpy.context.view_layer.update(); h=_sotto(P,nomi); Mi=np.array(cam.matrix_world.inverted())
                    if os.environ.get('FUORI_DBG'): print('   dbg sotto',h,flush=True)
                    if h is not None and .4<h<16:
                        fr2,_a2=dentro(P-np.array([0,0,h*K]),Mi)
                        if fr2>.55*fr: EV.append(dict(k=k,o=L,entra=bool(lato),a=s,b=e,v=Vector((0,0,-h*K)),cm=round(float(h),1),da=a,al=b,poggia=1)); continue
                    parla and print(nome,'fuori:',k,'è NOMINATO al','primo' if lato else 'ultimo','fotogramma: resta in quadro',flush=True); continue
                Mw=cam.matrix_world.copy(); Mi=np.array(Mw.inverted()); R3=np.array(Mw)[:3,:3]
                ff=e if lato else s; an0(ff); bpy.context.view_layer.update(); V2=[o for o in L if not o.hide_render] or V; P2=np.vstack([_campioni(o,120 if len(V2)<8 else 12) for o in V2[:60]]); h=None
                if att:
                    _d,tip=_vicino(P2[::max(1,len(P2)//320)],nomi,1.2)
                    if tip is not None: h=R3.T@(P2.mean(0)-tip)
                mv=R3.T@(P.mean(0)-P2.mean(0))
                if h is None or math.hypot(h[0],h[1])<.30*np.linalg.norm(h): h=mv if math.hypot(mv[0],mv[1])>.10 else np.array([.35,-1.,0])
                nx,ny=h[0]/math.hypot(h[0],h[1]),h[1]/math.hypot(h[0],h[1]); C=P@Mi[:3,:3].T+Mi[:3,3]; dist=float(-C[:,2].mean()); v_=.22 if dist>4 else .10; u=np.array([nx,ny,v_]); sp=None
                for x in np.arange(.2,16,.1):
                    q=C+u*x; z=-q[:,2]; ok=z>.05; xx=np.where(ok,q[:,0]/np.maximum(z,1e-3)/tx,9); yy=np.where(ok,q[:,1]/np.maximum(z,1e-3)/ty,9)
                    if not ((abs(xx)<1.04)&(abs(yy)<1.05)).any(): sp=x; break
                if sp is None: continue
                EV.append(dict(k=k,o=L,entra=bool(lato),a=s,b=e,v=Vector((R3@(u*sp)).tolist()),cm=round(sp/K),da=a,al=b))

    for e in EV:
        if e['k'].startswith('a.'): continue
        for g in EV:
            if g['k'].startswith('a.') and g['entra']==e['entra'] and abs(g['a']-e['a'])<14:
                X=[x for x in fs if (g['a']<=x<=g['b']) and x in T[g['k']] and x in T[e['k']]]
                if len(X)>3 and max(np.linalg.norm((T[g['k']][x][0]-T[e['k']][x][0])-(T[g['k']][X[0]][0]-T[e['k']][X[0]][0])) for x in X)<.12: e.update(v=g['v'],a=g['a'],b=g['b'])
    an0(0); bpy.context.view_layer.update()
    if not EV: return []
    ogg=[]; [ogg.append(o) for e in EV for o in e['o'] if o not in ogg]; B={o:o.matrix_basis.copy() for o in ogg}; att_={o:o for o in ogg}
    def ha_padre(o,L): p=o.parent; return bool(p) and (p in L or ha_padre(p,L))
    for e in EV: e['o']=[o for o in e['o'] if not ha_padre(o,e['o'])]
    def anim(f):
        for o in ogg: o.matrix_basis=B[o]
        an0(f)
        for o in ogg: B[o]=o.matrix_basis.copy()
        M={}
        for e in EV:
            if not (e['da']-.5<=f<=e['al']+st): continue
            if e['entra']: x=min(1.,max(0.,(f-e['a'])/max(1.,e['b']-e['a']))); w=(1-x)**2.2
            else: x=min(1.,max(0.,(f-e['a'])/max(1.,e['b']-e['a']))); w=x**2.2
            if w>1e-4:
                for o in e['o']: M[o]=M.get(o,Vector((0,0,0)))+e['v']*w
        if M:
            bpy.context.view_layer.update(); Q={o:Matrix.Translation(v)@o.matrix_world for o,v in M.items()}
            for o,q in Q.items(): o.matrix_world=q
    d['anim']=anim
    if d.get('bordo') and tuple(d['bordo'])!=(0,1,0,1): d['bordo']=(0,1,0,1)
    parla and print(nome,'fuori:',' · '.join(f"{e['k']} {('si alza dal piano' if e['entra'] else 'si appoggia sul piano') if e.get('poggia') else 'entra' if e['entra'] else 'esce'} {e['a']}-{e['b']} ({e['cm']} cm)" for e in EV),flush=True)
    d['_fuori']=[(e['k'],e['entra'],e['a'],e['b'],e['cm']) for e in EV]
    return d['_fuori']
def prendi(nome,scrivi=False):
    os.environ['RIPRESA_ORA']=nome; SC=globals().get('SCIAMI'); SC is not None and SC.clear(); d=R[nome](); D=OUT+nome+'/'
    if d.get('n',1)<2 or os.environ.get('SENZA_FUORI') or os.path.exists(D+'0000.jpg') and not os.path.exists(D+'fuori.json'): return d
    if SC:
        try: sciami_avvio(d)
        except Exception as e: print(nome,'sciami:',repr(e)[:200],flush=True)
    try: ev=fuori_quadro(d,nome)
    except Exception as e: import traceback; print(nome,'regola «da fuori» non riuscita:',traceback.format_exc()[-500:],flush=True); pulisci(); d=R[nome](); ev=[]
    if scrivi and os.path.isdir(D): import json; json.dump(ev,open(D+'fuori.json','w'))
    return d
