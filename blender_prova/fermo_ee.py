import sys,time; sys.path.insert(0,'/home/claude/corso/blender_prova'); from scena import *
W,H,C=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); t=time.time(); pulisci(); motore(W,H,C); ino,zf=lavello(); cr=cromo(); rubinetto((-3.6,.6),cr); cucina(); oggetti(); luce()
c,h=ventosa(); base=zf+.02; c.location=(0,0,base); h.location=(0,0,base)
g=guanto(); mano('pugno_dx',g,pelle(),(0,0,base+3.15))
n=120; xs=np.linspace(-1.68,1.68,n); ys=np.linspace(-2.0,2.0,n); V=[(x,y,-.86+.012*math.sin(7*math.hypot(x,y))) for y in ys for x in xs]; F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; oggetto('acqua',V,F,acqua())
V=[(x-3.9,y,-1.2) for x,y in rr(.7,.6,.2)]
camera((2.6,-7.4,7.2),(-.35,.25,-.35),50,4.0,(0,-.5,-.6))

R=bpy.context.scene; R.render.engine='BLENDER_EEVEE'; e=R.eevee; e.taa_render_samples=int(sys.argv[4]); e.use_raytracing=True; e.use_shadows=True
print([p.identifier for p in e.bl_rna.properties][:80])
for i in range(2):
    t=time.time(); c.data.shape_keys.key_blocks['giu'].value=i*.8; R.render.filepath=sys.argv[1].replace('.png',f'{i}.png'); bpy.ops.render.render(write_still=True); print('eevee',i,round(time.time()-t,1))
