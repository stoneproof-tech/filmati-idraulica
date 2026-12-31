import sys; A=sys.argv[1:]; sys.argv=['gira.py']; g=globals(); exec(compile(open('/home/claude/corso/blender_prova/gira.py').read().split("if __name__=='__main__':")[0],'gira.py','exec'),g)
for q in ('dopo.py','vera.py','vera_sez.py','vera_ferme.py','vera_sotto.py'): exec(compile(open(QUI+q).read(),q,'exec'),g)
def singolo(nomi,fs,w,camp,usc):
    I=[]
    for nome in nomi.split('+'):
        try:
            pulisci(); d=R[nome](); S=bpy.context.scene; motore_clip(w,w*9//16,camp); n=math.ceil(d['n']/PASSO)
            for f in ([0] if n==1 else fs): f=min(f,n-1); t=time.time(); d['anim'](f*PASSO); S.render.filepath=TMP+f'v_{usc}.png'; bpy.ops.render.render(write_still=True); z=cv2.imread(TMP+f'v_{usc}.png'); cv2.putText(z,f'{nome} {f}/{n}',(6,16),0,.5,(0,255,255),1); I.append(z); print(nome,f,round(time.time()-t,1),'s',flush=True)
        except Exception as e: import traceback; print('!!',nome,traceback.format_exc()[-600:],flush=True)
    c=3 if len(I)>4 else 2
    while len(I)%c and len(I)>1: I.append(I[-1]*0)
    if I: cv2.imwrite(f'/tmp/{usc}.jpg',I[0] if len(I)==1 else np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,92])
if A[0]=='acqua': [(pulisci(),R_ACQUA[x]()) for x in A[1:]]
elif A[0]=='prova': singolo(A[1],[int(x) for x in A[2].split(',')],int(A[3]),int(A[4]),A[5] if len(A)>5 else 'v')
else: [gira(x) for x in A]
