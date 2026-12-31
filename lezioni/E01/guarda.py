
import sys; sys.path.insert(0,'/home/claude/corso/blender_prova'); sys.argv=['gira.py']; g=globals(); exec(compile(open('/home/claude/corso/blender_prova/gira.py').read().split("if __name__=='__main__':")[0],'gira.py','exec'),g)
sys.path.insert(0,'/home/claude/corso/fabbrica'); exec(open('/home/claude/corso/lezioni/comuni/base.py').read(),g)
import importa as IM
importa=IM.importa
I=[]; CA={'tutto':((70,110,190),(0,55,15),38),'alto':((10,128,82),(0,76,20),40),'sotto':((34,44,120),(0,44,14),45),'sif':((20,40,84),(0,44,22),50),'sifb':((18,28,74),(0,42,24),50),'mob':((40,60,150),(0,40,20),40)}
for k,(a,b,mm) in CA.items():
    pulisci(); IM._MM.clear(); IM._IMG.clear(); Z=importa('E01',togli=(() if k=='mob' else ('mob','cas')))
    if k=='alto': Z.mostra('lavabo.acqua')
    luce_bagno(); cam_cm(a,b,mm,8); motore_clip(480,270,6); S=bpy.context.scene; S.render.filepath='/tmp/g_.png'; bpy.ops.render.render(write_still=True); q=cv2.imread('/tmp/g_.png'); cv2.putText(q,k,(6,16),0,.5,(0,255,255),1); I.append(q)
cv2.imwrite('/tmp/e01.jpg',np.vstack([np.hstack(I[i:i+3]) for i in (0,3)]),[1,90])
