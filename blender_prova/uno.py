
import sys; from clip import *; import clip
pulisci(); nome,f=sys.argv[1],int(sys.argv[2]); d=R[nome](); a=[int(x) for x in sys.argv[3:6]] or [960,540,10]; motore_clip(*a); [d['anim'](i*PASSO) for i in range(f+1)]; bpy.context.scene.render.filepath=TMP+f'uno_{nome}_{f}.png'; t=time.time(); bpy.ops.render.render(write_still=True); print(nome,f,round(time.time()-t,1),'s')
