
import os
for r_ in os.environ['CHI'].split(';'):
    n_,f_=r_.split(':')
    try:
        pulisci(); d=prendi(n_); d['anim'](float(f_)*PASSO); bpy.context.view_layer.update(); m=d.get('mobili'); m=m(float(f_)*PASSO) if callable(m) else m
        from collections import Counter
        C=Counter((o.get('nome') or '?') for o in (m or []) if getattr(o,'type','')=='MESH' and not o.hide_render); V=sorted({o.get('nome') for o in bpy.data.objects if o.type=='MESH' and not o.hide_render and o.get('nome')})
        print('CHI',n_,f_,'mobili:',dict(C),'| tutti:',' '.join(V)[:700],flush=True)
    except Exception as e: print('CHI',n_,'!!',repr(e)[:200],flush=True)
