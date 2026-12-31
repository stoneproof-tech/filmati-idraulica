
n_=os.environ['RIP']; a_,b_=int(os.environ['DA']),int(os.environ['A']); D_=OUT+n_+'/'
print('prima',len([q for q in os.listdir(D_) if q.endswith('.jpg')]))
for i in range(a_-1,b_+1):
    for q in ([f'{i:04d}.jpg',f'm{i:04d}.png'] if i>=a_ else [])+[f'{i:04d}m.jpg']:
        if os.path.exists(D_+q): os.remove(D_+q)
[os.remove(D_+q) for q in ('fatto','mezzi') if os.path.exists(D_+q)]
open(D_+'firma.txt','w').write(firma(R[n_])); open(D_+'firma2.txt','w').write(firma2(R[n_])); print('dopo',len([q for q in os.listdir(D_) if q.endswith('.jpg')])); gira(n_)
