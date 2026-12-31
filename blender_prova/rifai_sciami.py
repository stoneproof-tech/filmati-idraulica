import re as re_SC,shutil
def rifai_SC():
    src=open(f'/home/claude/corso/lezioni/{LEZ}/riprese.py').read(); NN=re_SC.findall(r'@ripresa\s*\ndef (\w+)\(',src)
    for x_ in NN:
        D=OUT+x_+'/'; fatta=os.path.exists(D+'fatto')
        try: pulisci(); SCIAMI.clear(); d=R[x_]()
        except Exception as e: print('SC',LEZ,x_,'errore',repr(e)[:120]); continue
        if not SCIAMI or d.get('n',1)<2: continue
        sciami_avvio(d); q=[(round(e[0],2),round(e[1],2),e[2],e[3],round(e[4],1)) for s in SCIAMI for e in (s.epi or []) if e[2] or e[3]]
        L0=d.get('mobili'); L0=(L0(0) if callable(L0) else L0) or []; pia=all(piatto1(o) for o in L0)
        print('SC',LEZ,x_,'fatta' if fatta else '-','piatta' if pia else 'NO',len(SCIAMI),q[:4],flush=True)
        if q and fatta and pia and not os.environ.get('GUARDA'):
            shutil.rmtree(D); gira(x_); print('SC rifatta',x_,flush=True)
rifai_SC()
