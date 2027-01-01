U=_U4; _az=214.; U['P_VER']=np.array([-5.6,-12.6,8.8]); U['P_LAT']=np.array([-5.,-10.8,7.]); _dv=np.array([math.cos(math.radians(_az)),0,-math.sin(math.radians(_az))]); PUL_BOC2=(-30.,50.); U['BOC']=U['_boc'](*PUL_BOC2); U['R_PUL']=U['rot3'](np.cross([0,1.,0],U['BOC']),90.-PUL_BOC2[1])@U['rot3']((0,1,0),U['PUL_SP']); U['R_VER']=U['rot3'](np.cross([0,1.,0],_dv),96.); N=int(U['TOT_'])*2+1; I=[];g=[];a=[];ap=[]
for k in range(N): q=U['coppa'](k/2); g.append(q[0]); I.append(q[1]); a.append(q[2]); ap.append(q[3])
K={k:float(U[k]) for k in U if k.endswith('_') and isinstance(U[k],(int,float)) and not k.startswith('__')}
np.savez('/home/claude/corso/mani/mh/moto13.npz',I=np.array(I),giri=np.array(g),ang=np.array(a),ap=np.array(ap),nomi=np.array(list(K)),val=np.array(list(K.values())),BOC=U['BOC'],R_PUL=U['R_PUL'],CENc=U['CENc'],P_PUL=U['P_PUL'],Q=np.array([U['Q'][k] for k in ('fondo','testa1')]))
A_,sc=attrezzo('scovolino'); bpy.context.view_layer.update()
for o in A_.oggetti('a.scovolino'): P=np.array([sc.matrix_world.inverted()@o.matrix_world@v.co for v in o.data.vertices]); print('SCOV',o.name,P.min(0).round(2),P.max(0).round(2))
print('FATTO',K)
