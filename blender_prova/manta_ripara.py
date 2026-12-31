

import ctypes,gc,manta
P=ctypes.pythonapi; P.PyDescr_NewMethod.restype=ctypes.py_object; P.PyDescr_NewMethod.argtypes=[ctypes.py_object,ctypes.c_void_p]; P.PyType_Modified.argtypes=[ctypes.py_object]; P.PyDescr_NewGetSet.restype=ctypes.py_object; P.PyDescr_NewGetSet.argtypes=[ctypes.py_object,ctypes.c_void_p]
PADRI={'Grid_Real':['GridBase'],'Grid_Vec3':['GridBase'],'Grid_int':['GridBase'],'LevelsetGrid':['Grid_Real'],'MACGrid':['Grid_Vec3'],'FlagGrid':['Grid_int'],'Grid4d_int':['Grid4dBase'],'Grid4d_Real':['Grid4dBase'],'Grid4d_Vec3':['Grid4dBase'],'Grid4d_Vec4':['Grid4dBase'],
 'ParticleSystem_BasicParticleData':['ParticleBase'],'ParticleSystem_ParticleIndexData':['ParticleBase'],'ParticleSystem_TurbulenceParticleData':['ParticleBase'],'ParticleSystem_VortexParticleData':['ParticleBase'],'BasicParticleSystem':['ParticleSystem_BasicParticleData'],'ParticleIndexSystem':['ParticleSystem_ParticleIndexData'],'TurbulenceParticleSystem':['ParticleSystem_TurbulenceParticleData'],'VortexParticleSystem':['ParticleSystem_VortexParticleData'],
 'ParticleDataImpl_Real':['ParticleDataBase'],'ParticleDataImpl_Vec3':['ParticleDataBase'],'ParticleDataImpl_int':['ParticleDataBase'],'MeshDataImpl_Real':['MeshDataBase'],'MeshDataImpl_Vec3':['MeshDataBase'],'MeshDataImpl_int':['MeshDataBase'],'VortexSheetMesh':['Mesh'],'Box':['Shape'],'Cylinder':['Shape'],'Sphere':['Shape'],'Slope':['Shape'],'NullShape':['Shape'],'MovingObstacle':[]}
def tutti(n):
    o=[]
    for p in PADRI.get(n,[]): o+=[p]+tutti(p)
    return o
def ripara():
    k=0
    for n in PADRI:
        c=getattr(manta,n,None)
        if c is None: continue
        d=gc.get_referents(c.__dict__)[0]
        for p in tutti(n):
            b=getattr(manta,p,None)
            if b is None: continue
            for nome,x in list(vars(b).items()):
                if nome.startswith('_') or nome in d: continue
                t=type(x).__name__
                if t in('method_descriptor','getset_descriptor'): f=ctypes.c_void_p.from_address(id(x)+40).value; d[nome]=(P.PyDescr_NewMethod if t[0]=='m' else P.PyDescr_NewGetSet)(c,f); k+=1
        P.PyType_Modified(c)
    return k
