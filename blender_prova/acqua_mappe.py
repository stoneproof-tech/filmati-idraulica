
from cerchi_base import *
E={}; V_=lambda cx,z: [(cx+x,y,z) for x,y in rr(1.52,1.80,.6)][::2]
F={'sale':{73:(0,-3.9)},'soda':{0:(0,-3.9)},'cesto':{0:(0,-3.9),49:(0,-3.9)},'altro_cesto':{0:(0,-3.9),47:(0,-3.9)},'libera':{0:(-3.9,)},'prova_acqua':{0:(0,-3.9)},'straccio':{0:(0,-3.9),67:(0,-3.9)},'troppo_fermo':{0:(0,)},'troppo':{54:(0,)},'entra':{10:(0,-3.9),44:(0,-3.9),73:(0,-3.9)},'colpo':{0:(0,-3.9),30:(0,-3.9),60:(0,-3.9)},'colpi':{0:(0,-3.9)},'via':{0:(0,-3.9),89:(-3.9,)},'brocca':{0:(0,-3.9)},'svuota':{0:(0,-3.9)},'brocche':{0:(0,-3.9),88:(0,-3.9)},'riempi':{79:(0,-3.9)},
'sez_unione':{49:None},'sez_aperta':{0:None,5:None},'sez_chiusa':{0:None},'sez_copre':{33:None},'sez_rompe':{0:None,63:None}}
for c,L in F.items():
    pulisci(); d=R[c](); d['anim'](0)
    for i,cx in L.items():
        if cx is None: Q_=[[(x-1.9,0,LIV),(x+1.9,0,LIV),(x+1.9,0,-2.3),(x-1.9,0,-2.3)] for x in (0,-3.9)]
        else: Q_=[V_(x,LIV) for x in cx]
        O=[]
        for P in Q_:
            S=bpy.context.scene; bpy.context.view_layer.update(); W_c=[wcv(S,S.camera,Vector(p)) for p in P]
            if all(q.z>0 for q in W_c): O.append([[round(q.x,3),round(1-q.y,3)] for q in W_c])
        E[f'{c}{i}']=O
json.dump(E,open('/home/claude/corso/ventosa/acqua.json','w'),separators=(',',':')); print(len(E),{k:len(v) for k,v in E.items()})
