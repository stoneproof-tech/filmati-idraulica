import shutil,time
U=_U4; _az=214.; U['P_VER']=np.array([-5.6,-12.6,8.8]); U['P_LAT']=np.array([-5.,-10.8,7.]); _dv=np.array([math.cos(math.radians(_az)),0,-math.sin(math.radians(_az))]); PUL_BOC2=(-30.,50.); U['BOC']=U['_boc'](*PUL_BOC2); U['R_PUL']=U['rot3'](np.cross([0,1.,0],U['BOC']),90.-PUL_BOC2[1])@U['rot3']((0,1,0),U['PUL_SP']); U['R_VER']=U['rot3'](np.cross([0,1.,0],_dv),96.); FX=U['FX']; old=FX.pelli; t0=time.time()
def nuovo(n,*a,**k): old(n,0,None,1,22,False); print('PELLI',n,round(time.time()-t0),'s',flush=True)
FX.pelli=nuovo; D=FX.D
for n in ('unico1','unico2'):
    q=D+n
    if n=='unico2': continue
    os.makedirs(q,exist_ok=True); shutil.rmtree(D+n+'h',ignore_errors=True)
    pulisci(); U['R_ACQUA'][n](); shutil.move(q,D+n+'h'); print('FATTO',n,len(os.listdir(D+n+'h')),round(time.time()-t0),'s',flush=True)
