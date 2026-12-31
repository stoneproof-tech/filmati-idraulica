
import re
q_=os.environ['RIP'].split(',')
for n_,da_ in zip(q_[::2],q_[1::2]):
    D_=OUT+n_+'/'; da_,_,fi_=da_.partition('-'); da_=int(da_); fi_=int(fi_) if fi_ else 10**6; da_==0 and os.path.exists(D_+'lastra.png') and os.remove(D_+'lastra.png'); open(D_+'firma.txt','w').write(firma(R[n_])); open(D_+'firma2.txt','w').write(firma2(R[n_])); k_=0
    for f_ in os.listdir(D_):
        m_=re.match(r'^m?(\d{4})(m?)\.(jpg|png)$',f_)
        if m_ and da_-(1 if m_.group(2) else 0)<=int(m_.group(1))<=fi_: os.remove(D_+f_); k_+=1
        elif f_ in('fatto','mezzi'): os.remove(D_+f_)
    print(n_,'riparte da',da_,'tolti',k_)
