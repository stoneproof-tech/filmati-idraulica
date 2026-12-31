
import sys; A=sys.argv[1:]; sys.argv=['gira.py']; g=globals(); exec(compile(open('/home/claude/corso/blender_prova/gira.py').read().split("if __name__=='__main__':")[0],'gira.py','exec'),g); exec(compile(open(QUI+'dopo.py').read(),'dopo.py','exec'),g)
pulisci(); d=R[A[0]](); S=bpy.context.scene; motore_clip(W,H,int(A[3]) if len(A)>3 else d['camp'])
for i,f in enumerate(A[1].split(',')): d['anim'](float(f)*PASSO); S.render.filepath=TMP+'uno.png'; t=time.time(); bpy.ops.render.render(write_still=True); q=A[2] if i==0 else A[2].replace('.jpg',f'_{i}.jpg'); cv2.imwrite(q,cv2.imread(TMP+'uno.png'),[1,95]); print(f,round(time.time()-t,1),'s',flush=True)
