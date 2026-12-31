
import re
class Tagli_(BaseException): pass
SFASA_=0
_PEZZI={}
def gruppi_di(d,n):
    S=bpy.context.scene; G=[]; prima=None
    for f in range(n):
        d['anim'](f*PASSO); bpy.context.view_layer.update(); c=S.camera; q=(c.name,)+tuple(round(float(v),5) for v in np.array(c.matrix_world).ravel())+(round(c.data.lens,4),)
        if q!=prima: G.append([f,f]); prima=q
        G[-1][1]=f
    return G if 2<=len(G)<=6 and min(b-a+1 for a,b in G)>=8 else []
_fermi_v=fermi_di
def _fermi_0(nome,C_={}):
    import ast,glob
    r=set(_fermi_v(nome))
    for q in glob.glob('/home/claude/corso/lezioni/*/scaletta.py'):
        try:
            if q not in C_: s=open(q).read(); C_[q]=s
            if "'"+nome+"'" not in C_[q]: continue
            T=ast.parse(C_[q]); K={}
            def va(e):
                if isinstance(e,ast.Constant) and isinstance(e.value,(int,float)) and not isinstance(e.value,bool): return e.value
                if isinstance(e,ast.Name): return K.get(e.id)
                if isinstance(e,ast.Subscript): v,i=va(e.value),va(e.slice); return v[i] if isinstance(v,tuple) and isinstance(i,int) and -len(v)<=i<len(v) else None
                if isinstance(e,(ast.Tuple,ast.List)): return tuple(va(x) for x in e.elts)
                if isinstance(e,ast.BinOp) and isinstance(e.op,(ast.Add,ast.Sub)): x,y=va(e.left),va(e.right); return None if not isinstance(x,(int,float)) or not isinstance(y,(int,float)) else x+y if isinstance(e.op,ast.Add) else x-y
            for n in T.body:
                if isinstance(n,ast.Assign):
                    for g in n.targets:
                        if isinstance(g,ast.Name): K[g.id]=va(n.value)
                        elif isinstance(g,ast.Tuple) and isinstance(n.value,ast.Tuple): K.update({x.id:va(y) for x,y in zip(g.elts,n.value.elts) if isinstance(x,ast.Name)})
            io=lambda e: isinstance(e,ast.Constant) and e.value==nome
            for n in ast.walk(T):
                L=n.args if isinstance(n,ast.Call) else n.elts if isinstance(n,(ast.List,ast.Tuple)) else []
                for i,e in enumerate(L):
                    if io(e):
                        for y in L[i+1:i+3]:
                            v=va(y)
                            if not isinstance(v,(int,float)): break
                            r.add(int(v))
                if isinstance(n,ast.Call):
                    kw={k.arg:k.value for k in n.keywords if k.arg}
                    if 'img' in kw and io(kw['img']):
                        for k in ('i','im'):
                            v=va(kw[k]) if k in kw else None
                            if isinstance(v,(int,float)): r.add(int(v))
        except Exception as e: print('fotogrammi fermi non letti da',q,repr(e)[:120],flush=True)
    return r
def fermi_di(nome,*k):
    if nome not in _PEZZI: return _fermi_0(nome,*k)
    base,a,b=_PEZZI[nome]; return {x-a for x in _fermi_0(base,*k) if a<=x<=b}
def _pezzo(f,a,b):
    def g():
        d=f(); a0,m0=d['anim'],d.get('mobili'); s=a*PASSO0_; d['anim']=lambda t: a0(t+s); d['n']=(b-a+.5)*PASSO0_
        if callable(m0): d['mobili']=lambda t: m0(t+s)
        d['anim'](0); return d
    g.__wrapped__=f; g.__name__=f.__name__; return g
PASSO0_=PASSO
def gira_a_pezzi(nome,G):
    global SFASA_
    import shutil; D=OUT+nome+'/'; print(nome,'cambia inquadratura: si gira a pezzi',G,flush=True)
    for k,(a,b) in enumerate(G):
        x=f'{nome}__{k}'; _PEZZI[x]=(nome,a,b); R[x]=_pezzo(R[nome],a,b); SFASA_=a
        try:
            gira_(x)
            if not os.environ.get('SENZA_MEZZI') and not os.path.exists(OUT+x+'/mezzi'):
                try: q0,q1=usati_di(nome); q1=b if q1 is None else q1; in_mezzo(x,max(0,q0-a),max(0,min(b,q1)-a),130,subito=True); open(OUT+x+'/mezzi','w').write('1')
                except Exception as e: import traceback; print(x,'in mezzo non riuscito:',traceback.format_exc()[-400:],flush=True)
        finally: SFASA_=0
    V=[]
    for k,(a,b) in enumerate(G):
        X=OUT+f'{nome}__{k}/'; V+=[f+a for f in (json.load(open(X+'veri.json')) if os.path.exists(X+'veri.json') else range(b-a+1))]
        for q in sorted(os.listdir(X)):
            s=q.split('.')[0]; m=re.fullmatch(r'(m?)(\d{4})(m?)',s)
            if m and q.endswith(('.jpg','.png')): shutil.copy2(X+q,D+f'{m[1]}{int(m[2])+a:04d}{m[3]}.'+q.split('.')[1])
            elif k==0 and q in('lastra.png','nomi.json','id.png'): shutil.copy2(X+q,D+q)
    json.dump(sorted(set(V)),open(D+'veri.json','w')); open(D+'fatto','w').write('1'); open(D+'mezzi','w').write('1'); [shutil.rmtree(OUT+f'{nome}__{k}',ignore_errors=True) for k in range(len(G))]; print(nome,'FATTO a pezzi',len(G),flush=True)
