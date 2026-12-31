
import sys,time,shutil; ARG=sys.argv[1:]; sys.argv=sys.argv[:1]; from clip import *
import manta_ripara; print('comandi ricollegati',manta_ripara.ripara(),flush=True)
g=globals(); [exec(compile(open(QUI+n).read(),n,'exec'),g) for n in ('dopo.py',)]
RES=int(ARG[0]); pulisci(); S=bpy.context.scene; S.render.fps=24; NF=int(ARG[1]) if len(ARG)>1 else int((FI-F0)/(PASSO/2))+1; S.frame_start=1; S.frame_end=NF; S.gravity=(0,0,-98.1); S.use_gravity=True; fn=lambda n:F0+(n-1)*PASSO/2; C='/tmp/fluido/'; shutil.rmtree(C,ignore_errors=True); os.makedirs(C); os.makedirs(SIMD,exist_ok=True)
def fuori(o): bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
def mod(o,tipo): fuori(o); m=o.modifiers.new('Fluid','FLUID'); m.fluid_type=tipo; bpy.context.view_layer.update(); return {'DOMAIN':'domain_settings','FLOW':'flow_settings','EFFECTOR':'effector_settings'}[tipo] and getattr(m,{'DOMAIN':'domain_settings','FLOW':'flow_settings','EFFECTOR':'effector_settings'}[tipo])
dom=scatola('dominio',(0,BAC[1],-5.66),(3.6,2.6,3.24),None or mat('x')[0]); d=mod(dom,'DOMAIN'); d.domain_type='LIQUID'; d.resolution_max=RES; d.use_adaptive_timesteps=True; d.timesteps_min=1; d.timesteps_max=5; d.cfl_condition=4.0; d.time_scale=.5; d.cache_directory=C; d.cache_type='ALL'; d.cache_frame_start=1; d.cache_frame_end=NF; d.use_mesh=True; d.mesh_scale=2; d.flip_ratio=.95; d.use_fractions=True; d.particle_number=2; d.particle_radius=1.05; d.mesh_particle_radius=1.9; d.mesh_generator='IMPROVED'
for k,v in dict(mesh_concave_upper=3.2,mesh_concave_lower=.6,mesh_smoothen_pos=2,mesh_smoothen_neg=1).items():
    if hasattr(d,k): setattr(d,k,v)
def muro(o,sub=0): e=mod(o,'EFFECTOR'); e.effector_type='COLLISION'; e.surface_distance=0.0; e.subframes=sub; return e
def acq(o,tipo): q=mod(o,'FLOW'); q.flow_type='LIQUID'; q.flow_behavior=tipo; q.surface_distance=0.0; return q

R_=[rr(a,b,r,8,8) for a,b,r in ((2.3,1.8,.2),(2.3,1.8,.2),(1.715,1.215,.42),(1.615,1.115,.27))]; Z=(-7.7,-6.11,-6.11,-7.21); V,F=anelli([np.c_[p,np.full(len(p),z)] for p,z in zip(R_,Z)]); k=len(R_[0]); F.append(tuple(reversed(range(k)))); F.append(tuple(range(3*k,4*k))); st=oggetto('stampo',V,F,None,False); st.location=(BAC[0],BAC[1],0); muro(st)

V,F=tornio([(.44,0),(.44,-.285),(.385,-.33),(.385,-.70),(.33,-.91),(.14,-1.03),(.001,-1.03),(.001,-.87),(.12,-.865),(.24,-.80),(.312,-.66),(.312,0)],40,True); b=oggetto('bic_m',V,F); b.rotation_mode='YXZ'; muro(b,2)
V,F=tornio([(.001,-.04),(.285,-.04),(.285,-.66),(.21,-.78),(.10,-.84),(.001,-.84)],32,True); a0=oggetto('acqua_nel_bic',V,F); a0.rotation_mode='YXZ'; acq(a0,'GEOMETRY')
for n in range(1,NF+1):
    p,r=posa_bic(fn(n))
    for o in (b,a0): o.location=p; o.rotation_euler=r; o.keyframe_insert('location',frame=n); o.keyframe_insert('rotation_euler',frame=n)
V,F=tornio([(.001,-3.95),(.185,-3.95),(.185,Q['pesca']),(.001,Q['pesca'])],32,True); t_=oggetto('pescante_m',V,F); muro(t_)
V,F=tornio([(.001,Q['pesca']-.015),(.140,Q['pesca']-.015),(.140,Q['pesca']-.13),(.001,Q['pesca']-.13)],28,True); g=oggetto('getto_m',V,F); q=acq(g,'INFLOW'); q.use_initial_velocity=True
nf=lambda f:max(1,min(NF,round((f-F0)/(PASSO/2))+1))
for f,v in ((61,-5),(66,-12),(80,-15),(98,-13),(112,-6),(118,-3)): q.velocity_coord=(0,0,v); q.keyframe_insert('velocity_coord',frame=nf(f))
q.use_inflow=False; q.keyframe_insert('use_inflow',frame=1); q.use_inflow=True; q.keyframe_insert('use_inflow',frame=nf(61)); q.use_inflow=False; q.keyframe_insert('use_inflow',frame=nf(116))
bpy.context.view_layer.objects.active=dom; dom.select_set(True); t=time.time(); bpy.ops.fluid.bake_all(); print('simulata',RES,'passi',NF,round(time.time()-t),'s',flush=True)
for x in os.listdir(SIMD): x.endswith('.npz') and os.remove(SIMD+x)
tot=[]
for n in range(1,NF+1):
    S.frame_set(n); e=dom.evaluated_get(bpy.context.evaluated_depsgraph_get()); me=e.to_mesh(); V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3)@np.array(dom.matrix_world.to_3x3()).T.astype(np.float32)+np.array(dom.location,np.float32); me.calc_loop_triangles(); F=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',F); np.savez_compressed(f'{SIMD}a{n-1:04d}.npz',V=V,F=F.reshape(-1,3)); tot.append(len(F)//3); e.to_mesh_clear()
print('facce',tot[::12],'in tutto',round(sum(os.path.getsize(SIMD+x) for x in os.listdir(SIMD))/1e6),'MB',round(time.time()-t),'s'); ('tieni' in ARG) or shutil.rmtree(C,ignore_errors=True)
