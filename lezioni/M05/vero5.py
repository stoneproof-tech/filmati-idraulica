
def larga_vecchia5():
    n=anello5('guarnizione_parete',[(1.07,-.25),(1.13,-.245),(1.17,-.175),(1.27,-.165),(1.32,-.245),(1.86,-.25),(1.955,-.19),(1.985,-.12),(1.96,-.04),(1.91,0),(1.07,0)],gomma_vecchia5())
    for o in [q for q in bpy.context.scene.objects if q.get('nome')=='guarnizione_parete' and q is not n and q.type=='MESH']: o.data=n.data
    bpy.data.objects.remove(n)
def _vecchia5(f):
    def g(): d=f(); larga_vecchia5(); return d
    g.__wrapped__=f; g.__name__=f.__name__; return g
_dado2_nuova=R['m05_dado2']
@ripresa
def m05_infila():
    d=_dado2_nuova(); a0=d['anim']; d['anim']=lambda f: a0(f+127*1.25); d['n']=22; return d
for k_ in ('m05_dado2','m05_smonta','m05_palla2','m05_esploso','m05_rimonta','m05_misura'): R[k_]=_vecchia5(R[k_])
def _schiarita5(f):
    def g():
        d=f(); area('torcia_vera_su',v3(0,100.6,37),v3(0,80,11),(9.4,3.4),float(_evm('LUCE_SU','50')),(1,.975,.94)); o=bpy.data.objects.get('torcia_vera_su')
        for a in ('visible_camera','visible_glossy','visible_transmission'): setattr(o,a,False)
        return d
    g.__wrapped__=f; g.__name__=f.__name__; return g
R['m05_giusto']=_schiarita5(R['m05_giusto'])
def _luce5(f,q):
    def g(): d=f(); d['vero_luce']=q; return d
    g.__wrapped__=f; g.__name__=f.__name__; return g
R['m05_dita']=_luce5(R['m05_dita'],1.75)
def _stagno5(f):
    def g():
        d=f(); m=bpy.data.materials.get('stagno5v'); b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None) if m else None
        if b: b.inputs['Base Color'].default_value=(.215,.205,.195,1); b.inputs['Roughness'].default_value=.68; b.inputs['Metallic'].default_value=.45; b.inputs['Specular IOR Level'].default_value=.25
        return d
    g.__wrapped__=f; g.__name__=f.__name__; return g
for k_ in ('m05_smonta','m05_palla2'): R[k_]=_stagno5(R[k_])
