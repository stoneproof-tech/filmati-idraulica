

if '_macqua' in globals() and LEZ=='E10':
    def acqua10v():
        m=bpy.data.materials.get('acq10_vera')
        if m is None: m=_macqua('acq10_vera'); [setattr(x.inputs['Density'],'default_value',1.0) for x in m.node_tree.nodes if x.type=='VOLUME_ABSORPTION']
        return m
    if 'mats10_prima27' not in globals(): mats10_prima27=mats10
    def mats10(): D=mats10_prima27(); D['aq']=acqua10v(); return D
