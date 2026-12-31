import sys,time; sys.path.insert(0,'/home/claude/corso/blender_prova'); from scena import *
t=time.time(); pulisci(); motore(960,540,8); ino,zf=lavello(); cr=cromo(); rubinetto((-3.6,.6),cr); cucina(); oggetti(); luce()
c,h=ventosa(); base=zf+.02; c.location=(0,0,base); h.location=(0,0,base)
n=120; xs=np.linspace(-1.68,1.68,n); ys=np.linspace(-2.0,2.0,n); V=[(x,y,-.86+.012*math.sin(7*math.hypot(x,y))) for y in ys for x in xs]; F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; oggetto('acqua',V,F,acqua())
camera((2.6,-7.4,7.2),(-.35,.25,-.35),50,4.0,(0,-.5,-.6)); S=bpy.context.scene; C=S.cycles; print('scena',round(time.time()-t,1))
def resa(nome,**k):
    for a,v in k.items():
        if a=='bordo': S.render.use_border=v is not None; S.render.use_crop_to_border=False
        if a=='bordo' and v: S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=v
        if a!='bordo': setattr(C,a,v)
    c.data.shape_keys.key_blocks['giu'].value=(hash(nome)%100)/100; S.render.filepath=TMP+nome+'.png'; t=time.time(); bpy.ops.render.render(write_still=True); print(nome,round(time.time()-t,1),'s',flush=True)
resa('m0_8',samples=8,adaptive_threshold=.05,adaptive_min_samples=4)
resa('m1_8_bis')
resa('m2_8_veloce',max_bounces=5,diffuse_bounces=1,glossy_bounces=2,transmission_bounces=4,denoising_quality='BALANCED',denoising_prefilter='FAST')
resa('m3_8_fast',denoising_quality='FAST')
resa('m4_bordo',bordo=(.40,.68,.10,1.0))
resa('m5_bordo16',samples=16)
