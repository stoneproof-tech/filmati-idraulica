

import os
COME='Tieni premuto, e stringi. Quando si ferma, lascia.'
POCA='È ancora lenta: da qui gocciola. Continua.'
TIPI=dict(
plastica=dict(poca=POCA,troppa='Si è rotta. Hai stretto troppo, e la ghiera di plastica si è crepata. Adesso devi cambiare anche quella.',nuovo='Metti la ghiera nuova',regola='La plastica si stringe solo a mano. Quando si ferma, basta.'),
flessibile=dict(poca='È ancora lento: da qui gocciola. Continua.',troppa='Si è rotto. Hai stretto troppo, e il dado ha tagliato la gomma. Adesso il flessibile gocciola, e lo devi cambiare.',nuovo='Metti il flessibile nuovo',regola='Il dado del flessibile: a mano finché si ferma, poi un quarto di giro con la chiave.'),
ottone=dict(poca='È ancora lento: da qui gocciola. Continua.',troppa='Si è rotto. Hai stretto troppo, e il dado di ottone si è spaccato. Adesso devi cambiare anche quello.',nuovo='Metti il dado nuovo',regola='L’ottone sembra forte, ma si spacca: a mano finché si ferma, poi pochissimo con la chiave.'),
vaso=dict(poca='Il water si muove ancora. Continua.',troppa='Si è rotta. Hai stretto troppo la vite, e la ceramica si è spaccata. Adesso devi cambiare tutto il water.',nuovo='Metti il water nuovo',regola='Le viti sulla ceramica: un poco da una parte, un poco dall’altra. Quando il water non si muove più, basta.'),
lavabo=dict(poca='Il rubinetto si muove ancora. Continua.',troppa='Si è rotta. Hai stretto troppo, e la ceramica si è spaccata intorno al buco. Adesso devi cambiare il lavabo.',nuovo='Metti il lavabo nuovo',regola='Contro la ceramica: a mano, poi mezzo giro con la chiave. Quando non balla più, basta.'),
gomma=dict(poca=POCA,troppa='Troppo. La gomma è uscita di fianco, e si è tagliata. Adesso gocciola più di prima, e la devi cambiare.',nuovo='Metti la gomma nuova',regola='Chiude la gomma, non la forza.'),
vite=dict(poca='La vite è ancora lenta. Continua.',troppa='Troppo. La testa della vite si è rovinata: il cacciavite non fa più presa. Adesso devi cambiare anche la vite.',nuovo='Metti la vite nuova',regola='La vite si ferma da sola. Lì ti fermi anche tu.'),
ogiva=dict(poca='È ancora lento: da qui gocciola. Continua.',troppa='Troppo. L’anello ha strozzato il tubo, e adesso perde. Si taglia il tubo, e si rifà con un anello nuovo.',nuovo='Taglia, e metti l’anello nuovo',regola='A mano finché si ferma, poi un giro con la chiave. Non di più.'))
CARTELLA='/home/claude/corso/rotti/'
def risolvi(f):
    if isinstance(f,str): f=(f,{})
    if isinstance(f,dict): return f
    d=dict(come=COME,tipo=f[0],**TIPI[f[0]]); d.update(f[1]); return d
def _f(p):
    d=risolvi(p['forza']); d.setdefault('foto','r_'+p['film'][0] if p.get('film') else None); return d
def sistema(G):
    for p in (G or {}).get('passi',[]):
        if p.get('forza'): p['forza']=_f(p)
    return G
def testi(G): return [f[k] for p in (G or {}).get('passi',[]) if p.get('forza') for f in [risolvi(p['forza'])] for k in ('come','poca','troppa')]
def foto(G): return {f['foto']:CARTELLA+f['foto']+'.jpg' for p in (G or {}).get('passi',[]) if p.get('forza') for f in [_f(p)] if f.get('foto') and os.path.exists(CARTELLA+f['foto']+'.jpg')}
