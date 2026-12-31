import sys,time; sys.path.insert(0,'/home/claude/corso/blender_prova'); from scena import *; from acque import *
pulisci(); motore(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])); C=bpy.context.scene.cycles; C.max_bounces=6; C.diffuse_bounces=1; C.glossy_bounces=3; C.transmission_bounces=5; C.denoising_quality='BALANCED'; C.adaptive_threshold=.05; C.adaptive_min_samples=4
ino,zf,scuro,tp=lavello(); cr=cromo(); e=rubinetto((-.75,.35),cr); cucina(); oggetti(); luce(); ce=cestello(ino,scuro); ce.location=(0,0,zf); c2=cestello(ino,scuro); c2.location=(-3.9,0,zf)
am=acqua(sporca=.05); annebbia(float(sys.argv[5]));  A=Vasca(0,am); B=Vasca(-3.9,am)
for i in range(20): A.passo(1/15,[(.9,.5,.2,3*math.sin(i))])
A.posa(-.95); B.posa(-.95)
sc=schiuma((0,-3.9)); galleggia(sc,{0:A,-3.9:B},-.95)
V={'A':((-1.3,-8.4,8.0),(-1.9,.05,-.62),40),'B':((1.5,-5.6,6.0),(0,.1,-.95),50),'C':((-3.0,-5.6,6.2),(-3.9,.05,-1.0),50),'D':((.7,-2.9,2.3),(0,1.9,-.55),50)}
for k in sys.argv[1]:
    p,v,mm=V[k]; o=camera(p,v,mm,4.0); t=time.time(); bpy.context.scene.render.filepath=TMP+f'v_{k}{sys.argv[5]}.png'; bpy.ops.render.render(write_still=True); print(k,round(time.time()-t,1),'s',flush=True)
