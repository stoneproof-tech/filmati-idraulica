



def riduttore_vero12():
    O={}; C=object.__new__(Cambio12); C.B={}; C.riduttore('nuovo'); [bpy.data.objects.remove(o) for o in C.cart]; co,ca,vi=C.B['nuovo'][:3]; gu=C.B['nuovo'][3:]; bpy.data.objects.remove(vi); acc=tinta12('acciaioc12',(.56,.57,.585),.30,.85); fe=tinta12('ferron12',(.62,.63,.64),.22,1.); an=tinta12('dadoe12',(.225,.155,.068),.42,1.); cod=tinta12('codoloe12',(.40,.29,.115),.38,1.); cu=tinta12('ramee12',(.42,.165,.085),.40,1.); st=tinta12('stagnoe12',(.50,.50,.49),.45,.9); Z0=(0,0,0)
    def insieme(*L):
        for o in L[1:]: o.parent=L[0]
        return L[0]
    scava_corpo12c(co,chiaro12('tornito12',False)); co['nome']='riduttore_nuovo'; O['corpo']=co; calotta_vera12c(ca,ca.data.materials[0]); ins=inserto12c(acc); ins['nome']='calotta_nuovo'; O['calotta']=insieme(ca,ins); O['guarnizioni']=insieme(*gu)
    for nome,k in (('sopra',1),('sotto',-1)):
        f=[(r,k*y,'f') for r,y,_ in fila12(3.06,4.34,RF12,GAS12['passo'])]; pr=[(1.325,k*4.68),(1.325,k*4.92),(1.80,k*4.92),(2.12,k*4.80),(2.12,k*3.12),(1.80,k*3.0),(1.70,k*3.0)]+f+[(1.70,k*4.40),(1.70,k*4.64)]; d=vite12('dado12',pr,an,dict(GAS12,dentro=True,fase=.5),72); d['nome']='dado_'+nome; C.spigola(d,1.85,min(k*3.0,k*4.92),max(k*3.0,k*4.92)); liscio12(d.data,.5); O['dado_'+nome]=d
    T=[]
    for k in (1,-1): T+=[giro12('codolo12',[(.95,4.35),(1.46,4.35),(1.50,4.39),(1.50,4.61),(1.46,4.65),(1.30,4.67),(1.275,4.72),(1.275,6.26),(1.25,6.30),(1.106,6.30),(1.106,5.0),(.95,5.0)],cod,Z0,(0,k,0),64,'codolo'),giro12('rame12',[(.95,5.02),(1.10,5.02),(1.10,8.8),(.95,8.8)],cu,Z0,(0,k,0),64,'rame'),giro12('stagno12',[(1.11,6.31),(1.26,6.31),(1.22,6.40),(1.13,6.52),(1.11,6.52)],st,Z0,(0,k,0),64,'codolo')]
    O['tubo']=insieme(*T); fer,mob=cartuccia12c(tinte12c(),False); O['cartuccia']=insieme(*fer,*mob); M=Membrana12c; r=np.r_[0,np.linspace(M.R0*.5,M.R0,3),np.linspace(M.R0,M.R1,13)[1:],M.RB]; mo=object.__new__(M); x=mo.x(r,0.); O['membrana']=giro12('membrana12',[(a,b) for a,b in zip(r,x)]+[(a,b+M.SP) for a,b in zip(r[::-1],x[::-1])],ta12c('mem12',(.36,.080,.045),.62),Z0,(1,0,0),72,'membrana12')
    p1,p2=piattelli12c(acc); ml=Molla12c(acc,giri=8.5,n=300,k=8); ml.posa(XM12c+.26,8.58); O['molla']=insieme(ml.o,p1,p2); v=vite_x12c(fe,8.72,10.92,fe); O['vite']=insieme(*v)
    da=giro12('controdadoc12',[(0,10.0),(.52,10.0,'e'),(.577,10.04,'e'),(.577,10.30,'e'),(.52,10.34,'e'),(0,10.34)],fe,Z0,(1,0,0),72,'controdado12',ap=.5); fondi12(da,(),[filetto_x12c([(0,9.8),(.27,9.8)]+[(r_,y,'f') for r_,y,_ in fila12(9.82,10.52,.355,.20)]+[(.27,10.54),(0,10.54)],fe,dict(passo=.20,alto=.085),48)]); da['nome']='controdado12'; O['controdado']=da
    ar=ta12c('acqua_r12',(.10,.27,.36),.12); ac=ta12c('acqua_c12',(.36,.62,.72),.12)
    for m,a in ((ar,.45),(ac,.38)): next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Alpha'].default_value=a
    O['acqua_sotto']=insieme(giro12('acqua12',[(0,-8.7),(.93,-8.7),(.93,-1.44),(0,-1.44)],ar,Z0,(0,1,0),48,'acqua_rete'),giro12('acqua12',[(.74,-1.60),(1.13,-1.60),(1.13,-.42),(.74,-.42)],ar,Z0,(1,0,0),48,'acqua_rete')); O['acqua_sopra']=insieme(giro12('acqua12',[(0,1.44),(.93,1.44),(.93,8.7),(0,8.7)],ac,Z0,(0,1,0),48,'acqua_casa'),giro12('acqua12',[(.16,.30),(1.02,.30),(1.02,1.8),(1.6,2.7),(1.68,2.95),(.16,2.95)],ac,Z0,(1,0,0),48,'acqua_casa')); bpy.context.view_layer.update(); return O
