
import sys,glob; LZ,*RR=sys.argv[1:]; sys.argv=['giri.py',LZ,'niente']; exec(compile(open('/home/claude/corso/blender_prova/giri.py').read(),'giri.py','exec'),globals()); import json
for nome in RR:
    D=FOT_+nome+'/' if 'FOT_' in globals() else '/home/claude/corso/blender_prova/fot/'+nome+'/'; F=sorted(int(os.path.basename(f)[1:5]) for f in glob.glob(D+'m[0-9]*.png'))
    if not F: print(nome,'senza mappe'); continue
    pulisci(); d=R[nome](); motore_clip(W,H,1); J=json.load(open(D+'nomi.json')); ids=J['nomi']; ids=ids+sorted({o['nome'] for o in bpy.data.objects if 'nome' in o}-set(ids)); via=d.get('via_mappa',('schiuma','schiuma_getto','bolla_aria','getto','getto_b','goccia'))
    if J.get('v2') is None: print(nome,'mappe vecchie: saltata'); continue
    for f in F: d['anim'](f*PASSO); bpy.context.view_layer.update(); A=maschera_di(ids,D,f,via)
    J['nomi']=ids; json.dump(J,open(D+'nomi.json','w')); print(nome,'mappe rifatte',len(F),{ids[v-1]:int((A==v).sum()) for v in np.unique(A) if v})
