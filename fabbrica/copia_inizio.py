
import shutil,os
da,a_,fino=os.environ['DA'],os.environ['A'],int(os.environ['FINO']); D0,D1=OUT+da+'/',OUT+a_+'/'
if os.path.exists(D0+'fatto'):
    shutil.rmtree(D1,ignore_errors=True); os.makedirs(D1); open(D1+'firma.txt','w').write(firma(R[a_])); open(D1+'firma2.txt','w').write(firma2(R[a_])); k=0
    for q in sorted(os.listdir(D0)):
        s=q.split('.')[0]; n=s[1:] if s[:1]=='m' else s
        if q=='lastra.png' or n.isdigit() and int(n)<=fino and q.endswith(('.jpg','.png')): shutil.copy2(D0+q,D1+q); k+=1
    print('copiati',k,'file da',da,'a',a_)
else: print(da,'non è finita: non copio niente')
