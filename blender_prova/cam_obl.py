
import json,fcntl
class Basta(Exception): pass
F_='/home/claude/corso/lezioni/comuni/oblique_cam.json'; X_={}
def sala_sez(cam,*a,**k): raise Basta(cam)
g['sala_sez']=sala_sez
for s_ in [k for k in R if k in OBLIQUE and k.split('_')[0].upper()==LEZ]:
    os.environ['RIPRESA_ORA']=s_
    try: pulisci(); R[s_](); print(s_,'non chiama sala_sez')
    except Basta as e: c_=e.args[0]; X_[s_]=dict(v=[list(map(float,c_[0])),list(map(float,c_[1])),float(c_[2])],n=[list(map(float,q)) for q in obliqua(c_)[:2]]+[float(c_[2])],g=OBLIQUE[s_]); print(s_,c_[:3],'->',[round(v,1) for v in obliqua(c_)[0]])
    except Exception as e: print('!!',s_,repr(e)[:200])
q_=open(F_+'.l','w'); fcntl.flock(q_,2); T_=json.load(open(F_)) if os.path.exists(F_) else {}; T_.update(X_); json.dump(T_,open(F_,'w'),indent=0)
