


exec(compile(open(QUI+'tavolavera.py').read().split("nome_=os.environ['TAV']")[0],'tavolavera.py','exec'),globals())
import json, xml.etree.ElementTree as ET
from svgelements import Path as SPath, Matrix as SMat, Line as SLine, Move as SMove, Close as SClose
from shapely.geometry import Polygon,MultiPolygon,LineString,box
from shapely.ops import unary_union
from shapely import affinity
from scipy.ndimage import distance_transform_edt
COL_={'url(#tM)':'muro','url(#tB)':'mattone','url(#tT)':'terra','url(#tA)':'acciaio','#d5dce0':'acciaio','rgba(213,220,224,.75)':'acciaio','#8d9aa3':'scuro','url(#tO)':'ottone','#ecd08a':'ottone','#3a4247':'gomma','#4a4f52':'gomma','#f3f5f6':'ceram','#f5f7f8':'ceram','#f4f7f9':'ceram','#dfe4e7':'ceram','#e6ecef':'plast','url(#tP)':'plast','#dfe5e8':'plast','#dfe9ee':'plast','#dfe8ee':'plast','#bfe0f5':'acqua','#a9d2ef':'acqua','#cfe6f6':'acqua','#d7e9f6':'acqua','#eaf5fc':'acqua','#eef6fb':'acqua','#d9c7a3':'sporca','#fff':'vuoto','#fcfbf5':'vuoto','#ffffff':'vuoto','url(#tR)':'rame','#d8925f':'rame','url(#tL)':'legno','#e3c9a0':'legno','#5a4632':'melma','#c9cdd0':'pp','#1d2a33':'nero','#66757f':'scuro','#f6c9bf':'acquac','#f1a99a':'acquac','#f3b7a4':'acquac','#f0b4c0':'acquac'}
LIQ={'acqua':((.10,.34,.44),(.55,.80,.87)),'sporca':((.20,.15,.08),(.62,.52,.38)),'acquac':((.50,.13,.08),(.90,.62,.56))}
lin=lambda h: tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255. for i in (1,3,5)))
def punti(p):
    R=[]; q=[]; ch=False; p=abs(p)
    for s in p:
        if isinstance(s,SMove):
            if len(q)>1: R.append((q,ch))
            q=[(s.end.x,s.end.y)]; ch=False
        elif isinstance(s,(SLine,SClose)):
            if s.end is not None: q.append((s.end.x,s.end.y))
            ch=ch or isinstance(s,SClose)
        else: n=max(6,min(40,int(s.length(error=1e-2)/4))); q+=[(s.point(i/n).x,s.point(i/n).y) for i in range(1,n+1)]
    if len(q)>1: R.append((q,ch))
    return R
def leggi(f):
    E=[]
    def el(n,M,pid,cls):
        t=n.tag.split('}')[-1]; T_=n.get('transform'); M=(SMat(T_)*M) if T_ else M; pid=n.get('data-id') or pid; c=n.get('class')
        if c in('fr','qu','tr') or t in('text','style','defs'): return
        if c=='tubo':
            for q,ch in punti(SPath(n.get('data-d'))*M): k=math.sqrt(abs(M.a*M.d-M.b*M.c)); w=float(n.get('data-w'))*k; R_t=(w/2+1.7)*U; c_=[(p.x/U,p.z/U) for p in curva([Vector((x*U,0,y*U)) for x,y in q],max(.02,R_t*.35),min(.95,R_t*2.2))] if len(q)>2 else q; E.append(dict(tipo='tubo',linea=q,w=w,col=n.get('data-c'),id=pid,poly=LineString(c_).buffer(w/2+1.7,cap_style=2,join_style=1)))
            return
        if t=='path' and (n.get('d') or '').startswith('M500 300Q500 236 530 220'):
            g=unary_union([Polygon(q).buffer(0) for q,_ in punti(SPath(n.get('d')+'Q410 380 390 334L446 354Q499 352 500 300Z')*M)]); a_,b_=(SPath('M446 270L547 382')*M).bbox()[:2],(SPath('M446 270L547 382')*M).bbox()[2:]; E.append(dict(tipo='forma',poly=g,col='#fff',id=pid,fil=False,tondo=False,pieno=True)); E.append(dict(tipo='forma',poly=g.intersection(box(a_[0]-70,a_[1],b_[0],b_[1]+20)),col='#bfe0f5',id='acqua',fil=False,tondo=False,pieno=True)); return
        if t in('rect','circle','ellipse','path'):
            fi=n.get('fill') or 'none'; op=float(n.get('fill-opacity') or 1); st=n.get('stroke'); sw=float(n.get('stroke-width') or 1); k=math.sqrt(abs(M.a*M.d-M.b*M.c))
            if t=='rect': x,y,w,h=[float(n.get(a) or 0) for a in('x','y','width','height')]; p=SPath(f'M{x} {y}H{x+w}V{y+h}H{x}Z')
            elif t=='circle': x,y,r=[float(n.get(a) or 0) for a in('cx','cy','r')]; p=SPath('M'+'L'.join(f'{x+r*math.cos(a)} {y+r*math.sin(a)}' for a in np.linspace(0,2*math.pi,49)[:-1])+'Z') if r>.6 else None
            elif t=='ellipse': x,y,r,s=[float(n.get(a) or 0) for a in('cx','cy','rx','ry')]; p=SPath('M'+'L'.join(f'{x+r*math.cos(a)} {y+s*math.sin(a)}' for a in np.linspace(0,2*math.pi,49)[:-1])+'Z')
            else: p=SPath(n.get('d'))
            if p is None: return
            Q=punti(p*M)
            if fi!='none' and op>=.45:
                P=[Polygon(q).buffer(0) for q,_ in Q if len(q)>2]; g=unary_union([a for a in P if a.area>1.5]) if P else None
                if g is not None and not g.is_empty: E.append(dict(tipo='forma',poly=g,col=fi,id=pid,fil=cls=='fil',tondo=t=='circle',pieno=op>.9))
            elif st=='#1d2a33' and 2.2<=sw*k<3.4 and len(Q)==2 and all(len(q)==2 and not ch for q,ch in Q) and not n.get('stroke-dasharray') and (lambda a,b:(abs(a[0][0]-a[1][0])<.3 and abs(b[0][0]-b[1][0])<.3 and abs(a[0][1]-b[0][1])<4) or (abs(a[0][1]-a[1][1])<.3 and abs(b[0][1]-b[1][1])<.3 and abs(a[0][0]-b[0][0])<4))(Q[0][0],Q[1][0]):
                a_,b_=Q[0][0],Q[1][0]; q=[((a_[j][0]+b_[j][0])/2,(a_[j][1]+b_[j][1])/2) for j in (0,1)]; w=math.hypot(a_[0][0]-b_[0][0],a_[0][1]-b_[0][1])-1; E.append(dict(tipo='tubo',linea=q,w=w,col='#c9cdd0',id=pid,poly=LineString(q).buffer(w/2+1.7,cap_style=2,join_style=1)))
            elif st and st!='none' and not n.get('stroke-dasharray') and sw*k>=3.4:
                for q,ch in Q:
                    if ch: q=q+[q[0]]
                    E.append(dict(tipo='linea',linea=q,w=sw*k,col=st,id=pid,poly=LineString(q).buffer(sw*k/2,cap_style=2,join_style=1)))
            return
        for a in n: el(a,M,pid,c or cls)
    TX=[]
    def tx(n,M):
        T_=n.get('transform'); M=(SMat(T_)*M) if T_ else M
        if n.tag.endswith('}text') and n.get('x') and (n.get('class') not in('fr','qu')): b=(SPath(f"M{n.get('x').split()[0]} {(n.get('y') or '0').split()[0]}h.01")*M).bbox(); TX.append((b[0],b[1]-4,n.get('text-anchor') or 'start'))
        for a in n: tx(a,M)
    R_=ET.parse(f).getroot(); tx(R_,SMat()); el(R_,SMat(),None,None); O=[]
    for i,e in enumerate(E):
        if e['tipo']=='forma' and COL_.get(e['col'])=='vuoto' or e['col'] in('#fffbe8','#fff7d6','#fdf6d8'):
            a,b,c,d=e['poly'].bounds; ret=abs(e['poly'].area-(c-a)*(d-b))<.05*(c-a)*(d-b); dentro=[1 for x,y,k in TX if b<y<d and (a<=x<=c)]
            if ret and dentro and not any(q is not e and q['tipo']!='linea' and q['poly'].intersection(e['poly']).area>.12*e['poly'].area for q in E[i+1:]): continue
        O.append(e)
    return O
def semplici(g):
    out=[]
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.geom_type!='Polygon' or p.area<2.: continue
        if not p.interiors: out.append(p); continue
        c=Polygon(p.interiors[0]).representative_point(); a,b,d,e=p.bounds; out+=semplici(p.difference(box(c.x-.02,b-1,c.x+.02,e+1)))
    return out
def simm(g,v):
    a,b,c,d=g.bounds; m=(a+c)/2 if v else (b+d)/2; s=affinity.scale(g,-1 if v else 1,1 if v else -1,origin=(m,0) if v else (0,m)); u=g.union(s).area; return (g.intersection(s).area/u if u else 0),m
def piatto(nome,g,m,mezzo,smusso,y):
    O=[]
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.geom_type!='Polygon' or p.area<2.: continue
        p=p.simplify(.12); c=bpy.data.curves.new(nome,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=mezzo; c.bevel_depth=smusso; c.bevel_resolution=1; c.offset=-smusso
        for r in [p.exterior]+list(p.interiors):
            q=list(r.coords)[:-1]
            if len(q)<3: continue
            z=c.splines.new('POLY'); z.points.add(len(q)-1); z.use_cyclic_u=True
            for t,(x,y_) in zip(z.points,q): t.co=(X(x),Y(y_),0,1)
        o=bpy.data.objects.new(nome,c); bpy.context.scene.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,0); o.location=(0,y,0); c.materials.append(m); o['nome']=nome; O.append(o)
    return O
def estruso(nome,g,m,fondo,da=0.,sm=.006,mt=None):
    sm=min(sm,fondo*.3); return piatto(nome,g,m,fondo/2-sm,sm,da+fondo/2)
def girato(nome,g,v,a,m,mt,da=0.):
    O=[]; h=g.intersection(box(a,-2000,3000,3000) if v else box(-2000,a,3000,3000))
    for p in semplici(h):
        q=list(p.simplify(.12).exterior.coords)[:-1]
        if len(q)<3: continue
        P=[(max(0.,(x-a) if v else (y-a)),y if v else x) for x,y in q]; o=(tornito if v else coricato)(nome,a,P,m,mt,72); o.location.y+=da; O.append(o)
    return O
def gonfio(nome,g,m,da=0.,passo=1.5,k=1.):
    a,b,c,d=g.bounds; a-=4; b-=4; c+=4; d+=4; nx=int((c-a)/passo)+1; ny=int((d-b)/passo)+1; I=np.zeros((ny,nx),np.uint8)
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        cv2.fillPoly(I,[np.round((np.array(p.exterior.coords)-(a,b))/passo*16).astype(np.int32)],1,shift=4); [cv2.fillPoly(I,[np.round((np.array(r.coords)-(a,b))/passo*16).astype(np.int32)],0,shift=4) for r in p.interiors]
    D=distance_transform_edt(I); F=np.where(I>0,-D*D,1e9); x=np.arange(nx); y=np.arange(ny); DX=(x[:,None]-x[None,:])**2.; DY=(y[:,None]-y[None,:])**2.; G=np.stack([(DX+r[None,:]).min(1) for r in F]); H=np.stack([(DY+G[:,i][None,:]).min(1) for i in range(nx)],1); H=np.sqrt(np.maximum(0,-H))*passo*k; ok=I>0; N_=-np.ones(I.shape,int); im=cv2.dilate(I,np.ones((3,3),np.uint8))>0; N_[im]=np.arange(im.sum()); yy,xx=np.where(im); V=[(X(a+i*passo),da+float(H[j,i])*U,Y(b+j*passo)) for j,i in zip(yy,xx)]; F_=[(N_[j,i],N_[j,i+1],N_[j+1,i+1],N_[j+1,i]) for j in range(ny-1) for i in range(nx-1) if im[j,i] and im[j,i+1] and im[j+1,i+1] and im[j+1,i]]; o=oggetto(nome,V,F_,m,True); o['nome']=nome; return [o]
def materiali_a():
    S=materiali(); from types import SimpleNamespace; D={}
    c=lambda n,**k: mat('ta_'+n,**k)[0]; pl=lambda n,col,r=.38: c(n,c=col,r=r,coat=.15)
    D['acciaio']=(S.cromo,S.cromot); D['scuro']=(c('scuro',c=(.20,.22,.24),m=.9,r=.32),)*2; D['ottone']=(S.ottone,S.ottonet); D['gomma']=(S.gomma,)*2; D['ceram']=(S.ceram,S.ceramt); D['plast']=(pl('plast',(.72,.73,.73)),pl('plast_t',(.60,.62,.63),.55)); D['pp']=(S.pp,S.ppt); D['rame']=(c('rame',c=(.78,.36,.20),m=1.,r=.26),c('rame_t',c=(.62,.27,.14),m=.8,r=.4)); D['nero']=(pl('nero',(.018,.02,.022)),)*2; D['melma']=(melma_vera(),)*2; D['legno']=(legno_v(),)*2; D['muro']=(S.malta,)*2; D['mattone']=(S.mattone,)*2; t,n=mat('ta_terra',c=(.20,.13,.075),r=1.); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':9.,'Detail':9.,'Roughness':.7}); w=n('ShaderNodeValToRGB',{0:g.outputs[0]}); e=w.color_ramp.elements; e[0].position=.35; e[0].color=(.10,.062,.035,1); e[1].position=.68; e[1].color=(.30,.205,.125,1); n.su('Base Color',w.outputs[0]); b=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':1.,'Distance':.05}); n.su('Normal',b.outputs[0]); D['terra']=(t,)*2
    for k,(a,b_) in LIQ.items(): D[k]=(acqua_tagliata_l('ta_'+k,1.15 if k!='sporca' else 1.7,a,b_),)*2
    return S,D
def legno_v():
    m,n=mat('ta_legno',r=.5,coat=.1); g=n('ShaderNodeNewGeometry'); v=n('ShaderNodeVectorMath',{0:g.outputs['Position'],1:(9.,9.,.9)},operation='MULTIPLY'); t=n('ShaderNodeTexNoise',{'Vector':v.outputs[0],'Scale':1.5,'Detail':8.,'Distortion':.8}); w=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=w.color_ramp.elements; e[0].position=.35; e[0].color=(.22,.12,.055,1); e[1].position=.66; e[1].color=(.50,.33,.18,1); n.su('Base Color',w.outputs[0]); return m
def muro_auto(S,x0,x1,y0,y1,tubi,lato):
    a,b=(x0+9,x1-3) if lato>0 else (x0+3,x1-9); O=[]; T=lambda p,n,m,f=1.35,da=0.: O.extend(piatto(n,p if tubi is None else p.difference(tubi.buffer(.3)),m,f/2,0,da+f/2)); T(box(x0,y0,x0+3.2,y1) if lato>0 else box(x1-3.2,y0,x1,y1),'piastrella',S.pia); T(box(x0+3.2,y0,x0+9,y1) if lato>0 else box(x1-9,y0,x1-3.2,y1),'muro',S.malta); T(box(x1-3,y0,x1,y1) if lato>0 else box(x0,y0,x0+3,y1),'muro',S.malta); y=y0
    while y<y1-6:
        z=min(y1,y+42)
        if tubi is not None and tubi.intersects(box(a,y-3,b,z+3)): T(box(a,y,b,z),'muro',S.malta)
        else: n=len(O); O.extend(muro_tagliato_fila(S,a,b,y,z))
        y=z
    return O
def muro_tagliato_fila(S,a,b,y,z):
    O=[blocco('muro',a,y,b,y+3,S.malta)]; w=4.2; h=z-y-3
    for k in (0,.5,1): x=a+(b-a-w)*k; O.append(blocco('muro',x,y+3,x+w,z,S.mattone))
    for k in (0,.5,1): v=y+3+(h-w)*k; O.append(blocco('muro',a+.05,v+.05,b-.05,v+w-.05,S.mattone,da=-.0012))
    O.append(blocco('muro',a+1,y+4,b-1,z-1,S.buio,fondo=.05,da=1.3)); return O
FORTI={'rgba(150,120,70,.45)':(.40,.27,.12),'#c9332b':(.36,.035,.022),'#d2452f':(.36,.035,.022),'#2f7fc1':(.022,.10,.30),'#2f8a57':(.022,.15,.06),'#ffd24a':(.62,.36,.03)}
TUBI_={'#2f7fc1':('intero',(.022,.10,.30)),'#d2452f':('intero',(.36,.035,.022)),'#c9332b':('intero',(.36,.035,.022)),'#8d9aa3':('intero','scuro'),'#d8925f':('intero','rame'),'#7dbb8b':('intero',(.05,.24,.09)),'#d5dce0':('intero','acciaio'),'#ecd08a':('intero','ottone'),'#d9c7a3':('taglio','sporca'),'#a06f38':('taglio','sporca'),'#bfe0f5':('taglio','acqua'),'#fff':('taglio',None),'#c9cdd0':('taglio',None),'#e6ecef':('taglio',None),'#d9782f':('taglio_a',None)}
def costruisci(E):
    S,D=materiali_a(); ar,_=mat('ta_arancio',c=(.50,.16,.030),r=.42); art,_=mat('ta_arancio_t',c=(.62,.26,.08),r=.55); GEN={}
    def coppia(col):
        k=COL_.get(col)
        if k and k in D: return D[k]
        if col not in GEN: q=FORTI[col] if col in FORTI else lin(col) if col.startswith('#') and len(col)==7 else (.35,.36,.37); GEN[col]=(mat('ta_c'+col,c=q,r=.40,coat=.12)[0],)*2
        return GEN[col]
    kind=lambda e: COL_.get(e['col'],'altro')

    sopra=None; 
    for e in E[::-1]: e['vis']=e['poly'] if sopra is None else e['poly'].difference(sopra); sopra=e['poly'] if sopra is None else sopra.union(e['poly'])

    for i,e in enumerate(E):
        e['k']=kind(e)
        if e['tipo']=='forma' and e['k']=='vuoto':
            c=[q for q in E[:i] if q['tipo']!='linea' and q.get('k') not in('vuoto',) and q['poly'].intersection(e['poly']).area>.62*e['poly'].area]
            if c: e['buco']=1
            else: e['k']='plast'

    VO={1:[],0:[]}
    for e in E:
        if e['tipo']=='tubo':
            for (x,y),(z,w) in zip(e['linea'],e['linea'][1:]):
                if abs(x-z)<.5 and abs(y-w)>14: VO[1].append(x)
                if abs(y-w)<.5 and abs(x-z)>14: VO[0].append(y)
        elif e['k'] not in('muro','mattone','terra'):
            for v in (1,0):
                s,m=simm(e['poly'],v)
                if s>.95: VO[v].append(m)
    voti=lambda v,m: sum(abs(q-m)<1.6 for q in VO[v])
    def forma(e):
        g=e['poly']; a,b,c,d=g.bounds; w,h=c-a,d-b
        if e['k'] in('muro','mattone','terra'): return ('blocco',)
        if e.get('tondo'): return ('disco',)
        C=[]
        for v in (1,0):
            s,m=simm(e['vis'] if e['vis'].area>.2*g.area else g,v); s0,m0=simm(g,v)
            if s>.93 and abs(m-m0)<2.5: C.append((voti(v,m0),(h/w if v else w/h)>1.9,v,m0))
        C.sort(key=lambda q:(-q[0],-q[1])); ret=Polygon(g.convex_hull).area<1.02*g.area
        if C and (C[0][0]>=2 or C[0][1]) and not(e['k']=='ceram' and min(w,h)>170 and ret): return ('tondo',C[0][2],C[0][3])
        r=abs(g.area-w*h)<.04*w*h or all(abs(x-z)<.4 or abs(y-q)<.4 for p in semplici(g) for (x,y),(z,q) in zip(p.exterior.coords,list(p.exterior.coords)[1:]))
        return ('scatola',) if r else ('gonfio',)
    N=len(E); D_=.0016
    for i,e in enumerate(E):
        av=-i*D_; nome=e['id'] or e['k']; m,mt=coppia(e['col']); vis=e['vis']
        if vis.is_empty or vis.area<2: continue
        if e['tipo']=='linea':
            if e['k']=='ceram' or (e['w']>8.5 and e['k'] not in('scuro','acciaio')): e['tipo']='forma'
            else: q=[Vector((X(x),0,Y(y))) for x,y in e['linea']]; o=tubo(q if len(q)<3 else curva(q,.05,.02),e['w']/2*U,20,m,nome); o.location.y=av-e['w']/2*U*.2; o['nome']=nome; continue
        if e['tipo']=='tubo':
            t,q=TUBI_.get(e['col'],('intero',lin(e['col']) if e['col'].startswith('#') and len(e['col'])==7 else (.4,.4,.4))); L=[(X(x),Y(y)) for x,y in e['linea']]; R=(e['w']/2+1.7)*U; pw=max(.02,R*.35)
            if t=='intero':
                mm=D[q][0] if isinstance(q,str) else GEN.setdefault('t'+e['col'],(mat('ta_t'+e['col'],c=q,r=.42,coat=.12)[0],))[0]; P=[Vector((x,0,z)) for x,z in L]; o=tubo(curva(P,pw,min(.95,R*2.2)) if len(P)>2 else P,R,28,mm,nome); o.location.y=av-R*.15; o['nome']=nome
            else:
                a,b=(ar,art) if t=='taglio_a' else (S.pp,S.ppt); r=R*.80; o=mezzo_tubo(nome,L,R,r,a,b,18,pw,min(.95,R*2.2)); o.location.y=av; o['nome']=nome
                if q: w=mezzo_tubo(nome,L,r*.995,0,D[q][0],D[q][0],18,pw,min(.95,R*2.2)); w.location.y=av+.003; w['nome']='acqua'
            continue
        if e.get('buco'): continue
        if e['k'] in LIQ:
            piatto(nome,vis,m,0,0,av+.004)
            for p in (vis.geoms if hasattr(vis,'geoms') else [vis]):
                if p.geom_type!='Polygon' or p.area<2: continue
                q=list(p.exterior.coords)[:-1]; y0=min(y for _,y in q); xs=[x for x,y in q if abs(y-y0)<1.2]
                if len(xs)>1 and max(xs)-min(xs)>8: x0,x1=min(xs),max(xs); w=min(1.1,(x1-x0)*U*.49); o=oggetto('pelo',[(X(x0),av+.004,Y(y0)),(X(x1),av+.004,Y(y0)),(X(x1),w,Y(y0)),(X(x0),w,Y(y0))],[(0,1,2,3)],m,False); o['nome']=nome
            continue
        f=forma(e); cav=e['poly'].difference(vis).buffer(-.3).buffer(.3)
        if f[0]=='blocco':
            a,b,c,d=e['poly'].bounds
            BU=[q for q in E[i+1:] if q.get('buco') and q['poly'].intersection(e['poly']).area>.5*q['poly'].area]
            if BU: gb=unary_union([q['poly'] for q in BU]).intersection(e['poly']); piatto(nome,gb.buffer(3),m,.02,0,av+1.15)
            if e['k']!='terra' and d-b>2.1*(c-a) and 18<c-a<=112 and not BU and abs(e['poly'].area-(c-a)*(d-b))<4: 
                TB=[q for q in E[i+1:] if q['tipo']!='linea' and q['poly'].intersection(box(a,b,c,d)).bounds and (lambda t:t[2]-t[0]>.45*(c-a))(q['poly'].intersection(box(a,b,c,d)).bounds)]; [setattr(o.location,'y',av) for o in muro_auto(S,a,c,b,d,unary_union([q['poly'] for q in TB]) if TB else None,1 if a>480 or a>.5*(min(q['poly'].bounds[0] for q in E)+max(q['poly'].bounds[2] for q in E)) else -1)]; continue
            a,b,c,d=e['poly'].bounds
            if e['k']=='mattone' and c-a>112 and not BU:
                nc=max(2,round((c-a)/60)); w=(c-a)/nc
                for i_ in range(nc):
                    y=b-(21 if i_%2 else 0)
                    while y<d-4:
                        y0,y1,x0,x1=max(b,y),min(d,y+42),a+i_*w,a+(i_+1)*w; q=box(x0,y0,x1,y1); y+=42
                        if y1-y0<14 or not vis.buffer(.5).contains(q): piatto(nome,q.intersection(vis),S.malta,1.35/2,0,av+1.35/2) if not q.intersection(vis).is_empty else None; continue
                        O_=muro_tagliato_fila(S,x0+1.5,x1-1.5,y0,y1)+[blocco('muro',x0,y0,x0+1.5,y1,S.malta),blocco('muro',x1-1.5,y0,x1,y1,S.malta)]; [setattr(o,'location',o.location+Vector((0,av,0))) for o in O_]
                continue
            estruso(nome,vis,m,1.35,av,.004)
        elif f[0]=='tondo': girato(nome,vis.buffer(4.5,join_style=2).buffer(-4.5,join_style=2).intersection(e['poly']),f[1],f[2],m,mt,.002)
        elif f[0]=='disco': a,b,c,d=e['poly'].bounds; r=(c-a)/2; estruso(nome,vis,m,min(.35,max(.03,r*U*.5)),av-min(.10,r*U*.25),min(.03,r*U*.18))
        elif f[0]=='scatola':
            a,b,c,d=e['poly'].bounds; w=min(c-a,d-b)*U; fo=min(1.3,max(.05,w*(.95 if cav.is_empty or cav.area<9 else .62))); estruso(nome,vis,mt if not cav.is_empty and cav.area>9 else m,fo,av,min(.02,w*.08))
            if not cav.is_empty and cav.area>9: estruso(nome,e['poly'].buffer(-.4),m,.03,fo-.03+av,0)
        else:
            estruso(nome,vis,mt if cav.area>9 else m,.012 if cav.area>9 else min(.5,max(.05,min(e['poly'].bounds[2]-e['poly'].bounds[0],e['poly'].bounds[3]-e['poly'].bounds[1])*U*.6)),av,.004)
            VL=[q['poly'] for q in E[i+1:] if q.get('buco') or q['k'] in LIQ]; c2=unary_union(VL).intersection(e['poly']) if VL else cav; c2=c2 if c2.area>9 else cav
            if cav.area>9: gonfio(nome,c2.buffer(.7),m,av+.004)
if 'tavola_auto' in (A[0] if A else ''):
    pv_=os.environ.get('PROVA'); w_,h_=(840,525) if pv_ else (1344,840)
    for nome_ in os.environ['TAV'].split(','):
        gr_=[g for g in json.load(open('/home/claude/corso/slide/tavole/uguali.json')) if nome_ in g][0]; T_='/home/claude/corso/slide/tavole/'
        if not pv_ and not os.environ.get('RIFAI'):
            if os.path.exists(T_+nome_+'_vero.jpg'): continue
            c_=[x for x in gr_ if os.path.exists(T_+x+'_vero.jpg')]
            if c_: import shutil; shutil.copy(T_+c_[0]+'_vero.jpg',T_+nome_+'_vero.jpg'); print('TAVOLA',nome_,'uguale a',c_[0],flush=True); continue
        try:
            t_=time.time(); pulisci(); [bpy.data.materials.remove(m) for m in list(bpy.data.materials) if m.name.startswith(('tv_','ta_'))]; E_=leggi(f'/home/claude/corso/slide/tavole/{nome_}_f.svg'); costruisci(E_); scena_tavola(); S_=bpy.context.scene; motore_clip(w_,h_,8 if pv_ else 16); S_.cycles.denoising_quality='HIGH'; S_.cycles.denoising_prefilter='ACCURATE'; S_.cycles.adaptive_threshold=.02; f_=TMP+'ta.png'; S_.render.filepath=f_; bpy.ops.render.render(write_still=True); z_=cv2.imread(f_); d_=cv2.resize(cv2.imread(f'/home/claude/corso/slide/tavole/{nome_}.png'),(w_,h_),interpolation=cv2.INTER_AREA)
            if pv_: cv2.imwrite(f'/tmp/ta_{nome_}.jpg',np.hstack([z_,d_]),[1,90])
            else: [cv2.imwrite(T_+x+'_vero.jpg',z_,[1,93]) for x in gr_ if x==nome_ or os.environ.get('RIFAI')]
            print('TAVOLA',nome_,len(E_),'forme, in',round(time.time()-t_),'s',flush=True)
        except Exception as e_: import traceback; print('!! TAVOLA',nome_,traceback.format_exc()[-900:],flush=True)
