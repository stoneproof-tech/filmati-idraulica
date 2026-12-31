
P_=json.load(open(f'/home/claude/corso/lezioni/{LEZ}/uscita/dati.json'))['pezzi']; U_={}
for p_ in P_:
    if (p_['t']=='A' or p_.get('anima')) and not p_['img'].startswith('foto:'): a_,b_=(p_['da'],p_['al']) if p_['t']=='A' else p_['anima']; q_=U_.setdefault(p_['img'],[a_,b_]); q_[0]=min(q_[0],a_,b_); q_[1]=max(q_[1],a_,b_)
for x_,(a_,b_) in U_.items():
    if os.environ.get('SOLO') and x_ not in os.environ['SOLO'].split('+'): continue
    if x_ not in R: print(x_,'non è di questa lezione'); continue
    try: in_mezzo(x_,int(a_),int(b_),int(os.environ.get('SOGLIA',130)))
    except Exception as e: import traceback; print('!!',x_,traceback.format_exc()[-500:],flush=True)
