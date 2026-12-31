
import sys,re; LZ,*AA=sys.argv[1:]; sys.argv=['giri.py',LZ,'niente']; exec(compile(open('/home/claude/corso/blender_prova/giri.py').read(),'giri.py','exec'),globals())
T=open(f'/home/claude/corso/lezioni/{LZ}/riprese.py').read(); NO=[m.group(1) for m in re.finditer(r'def (\w+)\(\):((?:(?!\n@ripresa)[\s\S])*)',T) if "attrezzo('chiave_fissa')" in m.group(2) or "attrezzo('chiave_rullino')" in m.group(2) or 'Chiave(' in m.group(2) or 'dado2m' in m.group(2) or '_stringi' in m.group(2)]
for nome in (AA or [x for x in NO if x in R]):
    try:
        pulisci(); d=R[nome](); n=d['n']; BE={}
        for f in [float(x) for x in np.linspace(n*.25,n*.62,6)]:
            d['anim'](f); bpy.context.view_layer.update(); mob=d.get('mobili'); L=(mob(f) if callable(mob) else mob) or []; I=W0.inverted()
            for t in ('chiave_fissa','chiave_rullino'):
                O=[o for o in bpy.context.scene.objects if o.get('nome')==t and not o.hide_render]
                if not O: continue
                M=O[0].parent.matrix_world; k=M.to_scale()[0]/K; c=I@M.translation; ax=(I.to_3x3()@(M.to_3x3()@Vector((0,1,0)))).normalized(); zz=(I.to_3x3()@(M.to_3x3()@Vector((0,0,1)))).normalized(); ap=APRE[t]*k
                if t=='chiave_rullino': mo=[o for o in O if o.name.split('.')[-1]=='001' or o.name.endswith('.001')]; dz=(mo[0].matrix_basis.translation.z if mo else 0); 
                X=[]
                for o in bpy.context.scene.objects:
                    if o.type!='MESH' or o.hide_render or o.get('nome')==t or len(o.data.vertices)>6000: continue
                    e=esagono(o,ax)
                    if e and .5<e[0]<6 and (e[3]-c-ax*(e[3]-c).dot(ax)).length<1.6 and abs((e[3]-c).dot(ax))<2.2: X.append((e[0],e[1],e[2],str(o.get('nome') or o.name),(e[3]-c).length))
                E=[x for x in X if .84<x[1]<.945]; 
                if not E: BE.setdefault(t,[]).append((round(f),'nessun dado sotto le ganasce',[ (x[3],round(x[0],1),round(x[1],2)) for x in X][:3])); continue
                af,ra,fa,no,_=min(E,key=lambda x:x[4]); g=math.degrees(math.acos(min(1,abs(fa.dot(zz)))))%60; g=min(g,60-g); BE.setdefault(t,[]).append((round(f),f'{no}: dado {af:.1f} apertura {ap:.1f} storta {g:.0f}°'))
        for t,v in BE.items(): print(nome,t,*v,sep=' | ',flush=True)
    except Exception as e: print(nome,'ERRORE',repr(e)[:200],flush=True)
print('FINE',LZ,flush=True)
