"""Run inside Blender 4.3+; no external pip dependencies within Blender.
CLI: blender -b --python build_scene.py -- --output Chicxulub.blend
In GUI: open script from its folder in the Text Editor, Run Script (new scene).
"""
import argparse,base64,gzip,json,math,sys
from pathlib import Path
import numpy as np
import bpy
from mathutils import Vector

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import model

def options():
    p=argparse.ArgumentParser()
    p.add_argument('--config',type=Path,default=HERE/'scenario.json')
    p.add_argument('--data',type=Path,default=HERE/'data.json.gz')
    p.add_argument('--evidence',type=Path,default=HERE/'evidence.json')
    p.add_argument('--register',type=Path,default=HERE.parent/'reference'/'site-register')
    p.add_argument('--output',type=Path,default=HERE/'Chicxulub.blend')
    return p.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])

def coll(scene,name):
    c=bpy.data.collections.new(name);scene.collection.children.link(c);return c

def mesh_obj(name,verts,faces,c):
    mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update()
    obj=bpy.data.objects.new(name,mesh);c.objects.link(obj)
    if len(mesh.polygons):
        mesh.polygons.foreach_set('use_smooth',[True]*len(mesh.polygons))
    return obj

def scalar(mesh,name,values):
    a=mesh.attributes.new(name,'FLOAT','POINT');a.data.foreach_set('value',np.asarray(values,dtype=np.float32).ravel())

def color(mesh,name,colors):
    a=mesh.color_attributes.new(name=name,type='FLOAT_COLOR',domain='POINT')
    colors=np.asarray(colors,dtype=np.float32)
    a.data.foreach_set('color',np.c_[colors,np.ones(len(colors),dtype=np.float32)].ravel())

def palette(x,stops,colors):
    return np.stack([np.interp(x,stops,np.asarray(colors)[:,j]) for j in range(3)],axis=-1)

def ramp_terrain(z):
    return palette(z,[-7000,-4000,-1500,-1,0,400,1600,3500,9000],
                   [[.007,.021,.047],[.015,.07,.13],[.035,.19,.24],[.10,.30,.32],
                    [.16,.25,.12],[.23,.37,.19],[.40,.38,.19],[.48,.30,.16],[.83,.80,.65]])

def material(name,col,emission=0):
    mat=bpy.data.materials.new(name);mat.diffuse_color=(*col,1.);mat.use_nodes=True
    p=mat.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*col,1.)
    p.inputs['Roughness'].default_value=.55
    p.inputs['Emission Color'].default_value=(*col,1.);p.inputs['Emission Strength'].default_value=emission
    return mat

def attr_mat(name,attribute):
    m=material(name,(.15,.3,.3));n=m.node_tree.nodes;l=m.node_tree.links
    a=n.new('ShaderNodeVertexColor');a.layer_name=attribute;a.label=attribute
    l.new(a.outputs['Color'],n.get('Principled BSDF').inputs['Base Color'])
    return m

def prop(obj,key,value,lo,hi,desc):
    obj[key]=value
    obj.id_properties_ui(key).update(min=lo,max=hi,description=desc)

def driver(socket,ctrl,key):
    d=socket.driver_add('default_value').driver;d.type='AVERAGE'
    v=d.variables.new();v.name='x';v.type='SINGLE_PROP';v.targets[0].id=ctrl;v.targets[0].data_path=f'["{key}"]'

def driven_value(n,ctrl,key,label=None):
    node=n.new('ShaderNodeValue');node.label=label or key;driver(node.outputs[0],ctrl,key);return node.outputs[0]

def time_value(n,ctrl):
    node=n.new('ShaderNodeValue');node.label='Elapsed seconds (timeline)'
    d=node.outputs[0].driver_add('default_value').driver;d.type='SCRIPTED'
    v=d.variables.new();v.name='spf';v.type='SINGLE_PROP';v.targets[0].id=ctrl;v.targets[0].data_path='["seconds_per_frame"]'
    d.expression='max(0,frame-1)*spf';return node.outputs[0]

def mathnode(n,l,op,a,b=None,label=''):
    x=n.new('ShaderNodeMath');x.operation=op;x.label=label
    for i,y in enumerate((a,b)):
        if y is None:continue
        if isinstance(y,(float,int)):x.inputs[i].default_value=y
        else:l.new(y,x.inputs[i])
    return x.outputs[0]

def attr(n,name):
    a=n.new('ShaderNodeAttribute');a.attribute_name=name;a.label=name;return a.outputs['Fac']

def layout_nodes(n):
    # A simple depth layout; inputs to the left, outputs to the right.
    deps={}
    for x in n:deps[x.name]=[i.links[0].from_node.name for i in x.inputs if i.is_linked]
    def depth(x,visited=()):
        if x in visited:return 0
        return 0 if not deps[x] else 1+max(depth(y,visited+(x,)) for y in deps[x])
    rows={}
    for x in n:
        k=depth(x.name);i=rows.get(k,0);rows[k]=i+1;x.location=(k*210,-i*200)

def pulse_mat(ctrl,kind):
    m=bpy.data.materials.new(kind+' | procedural shader');m.use_nodes=True
    if hasattr(m,'surface_render_method'):m.surface_render_method='DITHERED'
    n=m.node_tree.nodes;n.clear();l=m.node_tree.links
    t=time_value(n,ctrl);d=attr(n,'distance_km')
    speed=driven_value(n,ctrl,'heat_speed_km_s' if kind=='Heat' else ('surface_speed_km_s' if kind=='Seismic front' else 'air_speed_km_s'))
    speed=mathnode(n,l,'MAXIMUM',speed,.001)
    arrival=mathnode(n,l,'DIVIDE',d,speed)
    if kind=='Heat':
        arrival=mathnode(n,l,'ADD',arrival,driven_value(n,ctrl,'heat_delay_s'))
        duration=mathnode(n,l,'MAXIMUM',driven_value(n,ctrl,'heat_duration_s'),1.)
        u=mathnode(n,l,'DIVIDE',mathnode(n,l,'SUBTRACT',t,arrival),duration)
        pulse=mathnode(n,l,'MAXIMUM',0.,mathnode(n,l,'SUBTRACT',1.,mathnode(n,l,'ABSOLUTE',mathnode(n,l,'SUBTRACT',mathnode(n,l,'MULTIPLY',u,2.),1.))))
        fluence=mathnode(n,l,'MULTIPLY',attr(n,'full_budget_fluence_J_m2'),driven_value(n,ctrl,'heat_fraction'))
        peak=mathnode(n,l,'DIVIDE',mathnode(n,l,'MULTIPLY',fluence,2.),duration)
        W=mathnode(n,l,'MULTIPLY',peak,pulse,label='Incident flux W/m²')
        value=mathnode(n,l,'MINIMUM',1.,mathnode(n,l,'DIVIDE',W,mathnode(n,l,'MAXIMUM',driven_value(n,ctrl,'heat_display_W_m2'),1.)))
        opacity=mathnode(n,l,'MULTIPLY',value,.65)
        col=(1.,.12,.012,1.);strength=1.6
    else:
        w=mathnode(n,l,'MAXIMUM',driven_value(n,ctrl,'front_width_s'),1.)
        value=mathnode(n,l,'MAXIMUM',0.,mathnode(n,l,'SUBTRACT',1.,mathnode(n,l,'DIVIDE',mathnode(n,l,'ABSOLUTE',mathnode(n,l,'SUBTRACT',t,arrival)),w)))
        opacity=mathnode(n,l,'MULTIPLY',value,.65)
        col=(.1,.7,1.,1.) if kind=='Seismic front' else (.58,.22,1.,1.);strength=2.
    em=n.new('ShaderNodeEmission');em.inputs['Color'].default_value=col;em.inputs['Strength'].default_value=strength
    tr=n.new('ShaderNodeBsdfTransparent');mix=n.new('ShaderNodeMixShader')
    l.new(opacity,mix.inputs[0]);l.new(tr.outputs[0],mix.inputs[1]);l.new(em.outputs[0],mix.inputs[2])
    out=n.new('ShaderNodeOutputMaterial');l.new(mix.outputs[0],out.inputs[0])
    layout_nodes(n);return m

DIRECTIONS=['southwest','northwest','northeast']   # travel_direction 0, 1, 2

def evidence_mat(ctrl,litter):
    """Peak heat from the reports (kW/m2) for the chosen path and estimate, as a timed pulse or a map."""
    m=bpy.data.materials.new('Heat from the reports | procedural shader');m.use_nodes=True
    if hasattr(m,'surface_render_method'):m.surface_render_method='DITHERED'
    n=m.node_tree.nodes;n.clear();l=m.node_tree.links
    direction=driven_value(n,ctrl,'travel_direction');e=mathnode(n,l,'MINIMUM',mathnode(n,l,'MAXIMUM',driven_value(n,ctrl,'heat_estimate'),0.),1.)
    peak=None
    for k,name in enumerate(DIRECTIONS):
        w=mathnode(n,l,'COMPARE',direction,float(k),label=f'{name} chosen');w.node.inputs[2].default_value=.5
        lo,hi=attr(n,f'peak_kW_m2_{name}_low'),attr(n,f'peak_kW_m2_{name}_high')
        v=mathnode(n,l,'ADD',lo,mathnode(n,l,'MULTIPLY',e,mathnode(n,l,'SUBTRACT',hi,lo)))
        v=mathnode(n,l,'MULTIPLY',w,v);peak=v if peak is None else mathnode(n,l,'ADD',peak,v)
    t=time_value(n,ctrl);duration=mathnode(n,l,'MAXIMUM',driven_value(n,ctrl,'evidence_pulse_s'),1.)
    u=mathnode(n,l,'DIVIDE',mathnode(n,l,'SUBTRACT',t,attr(n,'heat_onset_s')),duration)
    tri=mathnode(n,l,'MAXIMUM',0.,mathnode(n,l,'SUBTRACT',1.,mathnode(n,l,'ABSOLUTE',mathnode(n,l,'SUBTRACT',mathnode(n,l,'MULTIPLY',u,2.),1.))))
    flux=mathnode(n,l,'MULTIPLY',peak,tri,label='Incident flux kW/m² (display pulse)')
    view=mathnode(n,l,'MINIMUM',mathnode(n,l,'MAXIMUM',driven_value(n,ctrl,'heat_view'),0.),1.)
    shown=mathnode(n,l,'ADD',flux,mathnode(n,l,'MULTIPLY',view,mathnode(n,l,'SUBTRACT',peak,flux)),label='Shown kW/m²')
    value=mathnode(n,l,'MINIMUM',1.,mathnode(n,l,'DIVIDE',shown,mathnode(n,l,'MAXIMUM',driven_value(n,ctrl,'evidence_display_kW_m2'),.1)))
    ramp=n.new('ShaderNodeValToRGB');l.new(value,ramp.inputs[0]);cr=ramp.color_ramp
    cr.elements[0].position=0.;cr.elements[0].color=(.30,.02,.0,1.);cr.elements[1].position=1.;cr.elements[1].color=(1.,.86,.42,1.)
    mid=cr.elements.new(.45);mid.color=(1.,.24,.02,1.)
    ignite=mathnode(n,l,'GREATER_THAN',shown,litter-1e-6,label=f'≥ {litter:g} kW/m²: passes Report 12 ignition screen (Report 14 fuel fits are stricter)')
    strength=mathnode(n,l,'ADD',1.2,mathnode(n,l,'MULTIPLY',ignite,2.5))
    em=n.new('ShaderNodeEmission');l.new(ramp.outputs['Color'],em.inputs['Color']);l.new(strength,em.inputs['Strength'])
    known=attr(n,'heat_known')
    opacity=mathnode(n,l,'MULTIPLY',mathnode(n,l,'MULTIPLY',value,.8),known)
    tr=n.new('ShaderNodeBsdfTransparent');mix=n.new('ShaderNodeMixShader')
    l.new(opacity,mix.inputs[0]);l.new(tr.outputs[0],mix.inputs[1]);l.new(em.outputs[0],mix.inputs[2])
    grey=n.new('ShaderNodeEmission');grey.inputs['Color'].default_value=(.42,.44,.48,1.);grey.inputs['Strength'].default_value=.5;grey.label='No published estimate'
    unknown=mathnode(n,l,'MULTIPLY',mathnode(n,l,'MULTIPLY',driven_value(n,ctrl,'show_unknown_heat'),.22),mathnode(n,l,'SUBTRACT',1.,known))
    mix2=n.new('ShaderNodeMixShader');l.new(unknown,mix2.inputs[0]);l.new(mix.outputs[0],mix2.inputs[1]);l.new(grey.outputs[0],mix2.inputs[2])
    out=n.new('ShaderNodeOutputMaterial');l.new(mix2.outputs[0],out.inputs[0])
    layout_nodes(n);return m

def path_mat(ctrl,k,name):
    m=material(f'Travel path | {name}',(.95,.95,.9),1.)
    bsdf=m.node_tree.nodes.get('Principled BSDF');bsdf.inputs['Base Color'].default_value=(.03,.03,.03,1.)
    socket=bsdf.inputs['Emission Strength']
    d=socket.driver_add('default_value').driver;d.type='SCRIPTED'
    v=d.variables.new();v.name='d';v.type='SINGLE_PROP';v.targets[0].id=ctrl;v.targets[0].data_path='["travel_direction"]'
    d.expression=f'6.0 if abs(d-{k})<0.5 else 0.15';return m

REGISTER_TYPES=[('ejecta','14a · Register: ejecta layer',(.62,.36,.9)),('shocked_quartz','14b · Register: shocked quartz',(.95,.95,.95)),
                ('fire','14c · Register: fire evidence',(1.,.45,.08)),('tsunami','14d · Register: tsunami and surge beds',(.15,.55,1.)),
                ('iridium','14e · Register: iridium',(.85,.8,.2))]

def add_register(scene,folder,plate_model,Rb):
    """Markers for the K-Pg site register: filled colour where the type is reported, dark red where it was searched
    and not found (or charcoal below background). Each type is its own collection, so they can be shown one at a time."""
    import csv
    if plate_model!='scotese2016_m15g60_v2d3' or not (folder/'sites.csv').exists():return 0
    sites={r['site_id']:r for r in csv.DictReader(open(folder/'sites.csv',encoding='utf-8'))}
    obs=list(csv.DictReader(open(folder/'observations.csv',encoding='utf-8')))
    absent=material('Register | searched, none found',(.55,.03,.03),1.2);n=0
    for k,(typ,name,col) in enumerate(REGISTER_TYPES):
        c=coll(scene,name)
        if typ=='iridium':c.hide_viewport=True;c.hide_render=True
        found=material(f'Register | {typ}',col,1.0);by={}
        for o in obs:
            if o['type']==typ:by.setdefault(o['site_id'],[]).append(o)
        for sid,rows in sorted(by.items()):
            s=sites[sid]
            if not s['paleomap_66ma_lat']:continue
            neg=all(r['status'] in ('absent','below_background') for r in rows) or (typ=='fire' and any(r['status']=='below_background' for r in rows) and not any(r['quantity'] in ('charcoal','charred_wood') and r['status']=='present' for r in rows))
            u=model.unit(float(s['paleomap_66ma_lat']),float(s['paleomap_66ma_lon']))
            m=sphere(f'{s["name"]} · {typ}',u*(Rb+.17+.04*k),.055,absent if neg else found,c)
            m['site_id']=sid;m['name_full']=s['name'];m['evidence_type']=typ
            m['crater_frame_km']=s['crater_frame_km'];m['crater_frame_bearing_deg']=s['crater_frame_bearing_deg'];m['coordinate_quality']=s['coord_quality']
            m['observations']='\n'.join(f"{r['quantity']}: {r['value'] or ''}{(' ('+r['low']+'-'+r['high']+')') if r['low'] else ''} {r['units']} [{r['status']}] {r['source_id']}, {r['locator']}".replace('  ',' ') for r in rows)
            n+=1
    return n

def timeline_text(rows,site):
    fmt=lambda r:(f"{r['start_min']:g}" if r['start_min'] is not None else '?')+('' if r['end_min'] is None else f"-{r['end_min']:g}")
    return '\n'.join(f"{fmt(r)} min · {r['hazard']}: {r['event']} · {r['strength'] or 'strength unknown'} [{r['strength_class']}]" for r in rows if r['site']==site)

def relief_nodes(ctrl,radius):
    g=bpy.data.node_groups.new('Radial relief from native elevation_m','GeometryNodeTree')
    g.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry')
    s=g.interface.new_socket(name='Exaggeration',in_out='INPUT',socket_type='NodeSocketFloat');s.default_value=16.;s.min_value=0;s.max_value=100
    s=g.interface.new_socket(name='Offset BU',in_out='INPUT',socket_type='NodeSocketFloat');s.default_value=0.
    g.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    n=g.nodes;l=g.links;i=n.new('NodeGroupInput');o=n.new('NodeGroupOutput')
    a=n.new('GeometryNodeInputNamedAttribute');a.data_type='FLOAT';a.inputs['Name'].default_value='native_elevation_m'
    pos=n.new('GeometryNodeInputPosition');norm=n.new('ShaderNodeVectorMath');norm.operation='NORMALIZE';l.new(pos.outputs[0],norm.inputs[0])
    mag=mathnode(n,l,'MULTIPLY',a.outputs['Attribute'],radius/model.R)
    mag=mathnode(n,l,'MULTIPLY',mag,i.outputs['Exaggeration'])
    mag=mathnode(n,l,'ADD',mag,i.outputs['Offset BU'])
    v=n.new('ShaderNodeVectorMath');v.operation='SCALE';l.new(norm.outputs[0],v.inputs[0]);l.new(mag,v.inputs['Scale'])
    setp=n.new('GeometryNodeSetPosition');l.new(i.outputs['Geometry'],setp.inputs['Geometry']);l.new(v.outputs[0],setp.inputs['Offset']);l.new(setp.outputs[0],o.inputs['Geometry'])
    layout_nodes(n);return g

def apply_relief(obj,g,ctrl,offset):
    m=obj.modifiers.new('Editable radial relief','NODES');m.node_group=g
    inputs={x.name:x.identifier for x in g.interface.items_tree if x.item_type=='SOCKET' and x.in_out=='INPUT'}
    m[inputs['Exaggeration']]=float(ctrl['relief_exaggeration']);m[inputs['Offset BU']]=offset
    d=m.driver_add(f'["{inputs["Exaggeration"]}"]').driver;d.type='AVERAGE'
    v=d.variables.new();v.name='x';v.type='SINGLE_PROP';v.targets[0].id=ctrl;v.targets[0].data_path='["relief_exaggeration"]'

def relocate(obj,c):
    for cc in list(obj.users_collection):cc.objects.unlink(obj)
    c.objects.link(obj)

def sphere(name,loc,rad,mat,c):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=rad,location=loc)
    o=bpy.context.object;o.name=name;relocate(o,c);o.data.materials.append(mat);return o

def orbit_curve(name,coords,c,mat):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.bevel_depth=.008;cu.resolution_u=1
    s=cu.splines.new('POLY');s.points.add(len(coords)-1)
    for point,co in zip(s.points,coords):point.co=(*co,1)
    o=bpy.data.objects.new(name,cu);c.objects.link(o);cu.materials.append(mat);return o

def light(scene,name,location,power,color,size):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.color=color;d.shape='DISK';d.size=size
    o=bpy.data.objects.new(name,d);scene.collection.objects.link(o);o.location=location;o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler()

def build(args):
    cfg=json.loads(args.config.read_text());data=json.loads(gzip.open(args.data,'rt',encoding='utf8').read())
    # Create a new scene; do not delete the user's existing scene or objects.
    scene=bpy.data.scenes.new('Chicxulub | editable experiment')
    bpy.context.window.scene=scene
    scene.render.engine='CYCLES';scene.cycles.samples=32;scene.cycles.use_denoising=False
    scene.render.resolution_x=1100;scene.render.resolution_y=900;scene.render.resolution_percentage=100
    scene.world=bpy.data.worlds.new('Deep space');scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.025,.035,.045,1);scene.world.node_tree.nodes['Background'].inputs[1].default_value=.35
    scene.view_settings.view_transform='AgX'
    Rb=cfg['globe_radius_BU'];step=cfg['grid_step_deg'];lat,lon,area,faces=model.grid(step);verts=model.unit(lat,lon)*Rb
    impact=next(s for s in data['sites'] if s['id']=='CR')
    source=impact['paleo'][cfg['plate_model']]['66']['lat_lon']
    if source is None:raise ValueError('Missing impact paleo position')
    dem=np.frombuffer(base64.b64decode(data['grids'][str(cfg['dem_file_age_Ma'])]['values']),dtype='<i2').reshape(181,361)
    z=dem[np.rint(lat+90).astype(int),np.rint(lon+180).astype(int)].astype(float)
    f=model.fields(lat,lon,area,source,cfg)
    ev=json.loads(args.evidence.read_text());E=model.evidence_fields(lat,lon,ev,cfg['plate_model'])
    c0=coll(scene,'00 · EDIT SIM CONTROLS');ctrl=bpy.data.objects.new('SIM CONTROLS — Object Properties',None);c0.objects.link(ctrl);ctrl.empty_display_size=.5
    h=cfg['heat'];front=cfg['fronts']
    for key,value,lo,hi,desc in [
        ('relief_exaggeration',float(cfg['relief_exaggeration']),0.,80.,'Visual radial relief multiplier'),
        ('seconds_per_frame',float(cfg['seconds_per_frame']),1.,120.,'Shader timeline seconds/frame; baked ejecta must be rebuilt if changed'),
        ('heat_fraction',h['surface_energy_fraction'],0.,1.,'Illustrative globally integrated incident heat / source kinetic energy'),
        ('heat_speed_km_s',h['pattern_speed_km_s'],.01,50.,'Illustrative outward heat pattern speed, not radiative transfer'),
        ('heat_delay_s',float(h['delay_s']),0.,10000.,'Delay before pulse'),
        ('heat_duration_s',float(h['duration_s']),1.,10000.,'Triangular pulse length; normalization retained'),
        ('heat_display_W_m2',float(h['display_scale_W_m2']),1.,1e6,'Color/opacity display scale; no physics change'),
        ('surface_speed_km_s',front['surface_speed_km_s'],.01,20.,'Illustrative constant surface propagation speed'),
        ('air_speed_km_s',front['air_speed_km_s'],.01,5.,'Illustrative constant air propagation speed'),
        ('front_width_s',float(front['display_width_s']),1.,3000.,'Display half-width only'),
        ('travel_direction',0,0,2,'Asteroid travel direction for the heat from the reports: 0 southwest (best supported), 1 northwest, 2 northeast'),
        ('heat_estimate',0.,0.,1.,'0 low, 1 high estimate of heat behind the impact (Report 12); values between blend'),
        ('heat_view',0.,0.,1.,'0 heat pulse over time, 1 map of peak heat'),
        ('show_unknown_heat',1.,0.,1.,'1 shows grey where no published heat estimate exists (under 2000 km or over 8000 km from the crater)'),
        ('evidence_pulse_s',float(ev['pulse']['display_triangle_s']),10.,2000.,'Display pulse length: triangle with the published curves\' median peak and dose; not a modelled duration'),
        ('evidence_display_kW_m2',50.,1.,500.,'Colour scale for the heat from the reports; no physics change')]:
        prop(ctrl,key,value,lo,hi,desc)
    ctrl['travel_direction_names']='0 southwest (Collins et al. 2020, best supported) | 1 northwest (Schultz & D\'Hondt 1996) | 2 northeast (Hildebrand et al. 1998)'
    ctrl['evidence_status']='Heat from the reports: Report 12 peak heat by distance and angle off the path (Morgan et al. 2013 curves, 45 degree impact), 2000-8000 km only; onset when ejecta re-enters at 30 degree launch; pulse shape is display only'
    ctrl['science_status']='Exploratory forcing; no coupled hydrocode or predicted global fire map'
    ctrl['plate_frame']=cfg['plate_model'];ctrl['terrain_age_note']='PaleoDEM filename 65/70 Ma; internal 66/69 age labels; provisional overlay'
    ctrl['initial_energy_J']=cfg['impact_energy_J'];ctrl['baked_ejecta_seconds_per_frame']=cfg['seconds_per_frame']
    ctrl['source_lat_lon']=source
    g=relief_nodes(ctrl,Rb)
    c=coll(scene,'01 · Terrain | native PaleoDEM')
    terrain=mesh_obj('Earth — original sampled elevation',verts,faces,c)
    scalar(terrain.data,'native_elevation_m',z);color(terrain.data,'terrain_color',ramp_terrain(z))
    for name,arr in f.items():scalar(terrain.data,name,arr)
    scalar(terrain.data,'area_weight_m2',area)
    terrain.data.materials.append(attr_mat('Terrain | bathymetry and elevation','terrain_color'));apply_relief(terrain,g,ctrl,0.)
    terrain['note']='Native PaleoDEM labels, not validated registration with reconstructed sites.'
    # Optional water skin: faces entirely below sea level only; missing coastline slivers intentional.
    c=coll(scene,'02 · Water surface (optional)');wet_faces=[face for face in faces if all(z[i]<0 for i in face)]
    water=mesh_obj('Sea-level skin — negative grid cells',verts,wet_faces,c)
    water.data.materials.append(material('Ocean surface',(.015,.10,.15)));c.hide_viewport=True;c.hide_render=True
    for i,kind in enumerate(['Heat','Seismic front','Air front']):
        c=coll(scene,f'{3+i:02d} · {kind} | illustrative')
        obj=mesh_obj(kind+' shell',verts,faces,c);scalar(obj.data,'native_elevation_m',z)
        scalar(obj.data,'distance_km',f['distance_km']);scalar(obj.data,'full_budget_fluence_J_m2',f['full_budget_fluence_J_m2'])
        apply_relief(obj,g,ctrl,.018+i*.01);obj.data.materials.append(pulse_mat(ctrl,kind))
        c.hide_viewport=True;c.hide_render=True   # superseded by the heat from the reports; kept for sensitivity tests
    c=coll(scene,'12 · Heat | from the reports (Reports 12-15)')
    obj=mesh_obj('Heat from the reports shell',verts,faces,c);scalar(obj.data,'native_elevation_m',z)
    for name,arr in E.items():scalar(obj.data,name,arr)
    for name,arr in E.items():scalar(terrain.data,'evidence_'+name,arr)
    apply_relief(obj,g,ctrl,.02);obj.data.materials.append(evidence_mat(ctrl,ev['heat']['litter_ignites_kW_m2']))
    M=ev['frame'][cfg['plate_model']]['matrix'];c=coll(scene,'13 · Proposed travel directions')
    for k,name in enumerate(DIRECTIONS):
        p=ev['paths']['proposals'][name]
        la,lo=model.to_scene(*model.destination(ev['paths']['crater_modern'],p['bearing_deg'],np.linspace(0,1800,46)),M)
        o=orbit_curve(f'Travel {name} ({p["source"]})',model.unit(la,lo)*(Rb+.14),c,path_mat(ctrl,k,name))
        o.data.bevel_depth=.022;o['travel_direction_index']=k;o['bearing_in_crater_frame_deg']=p['bearing_deg']
    c=coll(scene,'06 · Ejecta tracers | gravity-only');paths=coll(scene,'07 · Ejecta paths (future trajectories)');paths.hide_viewport=True;paths.hide_render=True
    mat=material('Ejecta warm tracer',(1,.42,.06),3);pathmat=material('Trajectory line',(.5,.20,.05),.6)
    ballistic_summary=[];e=cfg['ejecta'];spf=cfg['seconds_per_frame']
    for speed in e['speeds_km_s']:
        for bearing in e['bearings_deg']:
            result=model.ballistic(source,bearing,speed,e['elevation_deg'],e['launch_height_m'],e['integration_step_s'],e['sample_interval_s'],cfg['end_time_s'])
            traj=result.pop('trajectory');ballistic_summary.append(dict(**result,end_s=traj[-1][0]))
            coords=[p/model.R*Rb for t,p in traj];name=f'Ejecta {speed:g} km/s · {bearing:g}°'
            o=sphere(name,coords[0],.043,mat,c)
            for (t,_),co in zip(traj,coords):
                o.location=co;o.keyframe_insert('location',frame=1+t/spf)
            # After return, hide the tracer (scale animation; path remains inspectable).
            if result['status']=='returned':
                last=1+traj[-1][0]/spf;o.scale=(1,1,1);o.keyframe_insert('scale',frame=last)
                o.scale=(0,0,0);o.keyframe_insert('scale',frame=last+.01)
            if o.animation_data and o.animation_data.action:
                for curve in o.animation_data.action.fcurves:
                    for point in curve.keyframe_points:point.interpolation='LINEAR'
            orbit_curve(name+' path',coords,paths,pathmat)
            o['status']=result['status'];o['energy_relative_drift']=result['energy_relative_drift']
    sites=coll(scene,'08 · Reconstructed geological evidence');labs=coll(scene,'09 · Labels (optional)');labs.hide_viewport=True;labs.hide_render=True
    colors={'Impact':(.95,.65,.18),'Wood & charcoal':(.9,.24,.08),'Marine drill sites':(.12,.7,.85),'Vegetation':(.25,.8,.24),'Sulfur':(.9,.8,.12),'Boundary':(.6,.3,.85)}
    mats={k:material('Site | '+k,col,.8) for k,col in colors.items()}
    for s in data['sites']:
        p=s['paleo'].get(cfg['plate_model'],{}).get('66',{}).get('lat_lon')
        if not p:continue
        n=model.unit(*p);o=sphere(s['name'],n*(Rb+.20),.11 if s['id']=='CR' else .065,mats[s['category']],sites)
        for key,val in [('site_id',s['id']),('lat_lon',p),('observation',s['observation']),('location_status',s['accuracy']),('timing',s['timing']),('source_links','\n'.join(x['url'] for x in s['sources']))]:o[key]=val
        cu=bpy.data.curves.new(s['name']+' label','FONT');cu.body=s['name'];cu.size=.16;cu.align_x='CENTER'
        label=bpy.data.objects.new(s['name']+' label',cu);labs.objects.link(label);label.location=n*(Rb+.36)
        label.rotation_euler=Vector(n).to_track_quat('Z','Y').to_euler();cu.materials.append(mats[s['category']])
    # First-day timeline on Tanis and the antipode; heat there for each path from the evidence layer.
    anti=(-source[0],(source[1]+360)%360-180);amat=material('Site | Antipode',(.85,.85,.95),.8)
    o=sphere('Antipode of the crater',model.unit(*anti)*(Rb+.20),.075,amat,sites);o['lat_lon']=list(anti)
    for site,objname in (('Tanis','Tanis'),('Antipode','Antipode of the crater')):
        o=scene.objects[objname];o['first_day_timeline']=timeline_text(ev['timeline'],site)
        here=model.evidence_fields(np.atleast_1d(o['lat_lon'][0]),np.atleast_1d(o['lat_lon'][1]),ev,cfg['plate_model'])
        o['heat_known_here']=bool(here['heat_known'][0])
        for name in DIRECTIONS:o[f'peak_heat_kW_m2_{name}']=[round(float(here[f'peak_kW_m2_{name}_{c}'][0]),1) for c in ('low','high')]
        scene[f'{site.lower()}_crater_frame_km']=float(here['crater_frame_distance_km'][0])
    # Site register (../reference/site-register): one marker per site and evidence type, at the site's PALEOMAP 66 Ma position.
    reg_count=add_register(scene,args.register,cfg['plate_model'],Rb)
    scene['register_markers']=reg_count
    # Separate native field globe for Range. No site alignment or simultaneity claimed.
    c=coll(scene,'10 · Range tsunami native grid — solo view');c.hide_render=True;c.hide_viewport=True
    vs=[];fs=[];cs=[]
    for tile in data['range_tiles']:
        for a in range(tile['south'],tile['south']+10,2):
            for b in range(tile['west'],tile['west']+10,2):
                idx=len(vs);vs.extend(model.unit(np.array([a,a,a+2,a+2]),np.array([b,b+2,b+2,b]))*Rb)
                fs.append((idx,idx+1,idx+2,idx+3));cs.extend([tile['fraction_speed']]*4)
    tileobj=mesh_obj('Range | wet-area fraction ≥ 0.2 m/s',vs,fs,c)
    scalar(tileobj.data,'wet_fraction_speed_ge_0p2_m_s',cs)
    color(tileobj.data,'range_color',palette(np.array(cs),[0,.25,.5,.75,1],[[.02,.06,.12],[.05,.25,.42],[.16,.50,.40],[.75,.55,.12],[.95,.12,.04]]))
    tileobj.data.materials.append(attr_mat('Range native | speed threshold','range_color'));tileobj['note']='48h extrema tile fractions; native frame; hide other globes and markers before viewing.'
    # Native Tabor control temperature (equal record mean, not impact heating).
    c=coll(scene,'11 · Tabor climate native grid — solo view');c.hide_render=True;c.hide_viewport=True
    temp=np.frombuffer(base64.b64decode(data['climate']['values']),dtype='<i2').reshape(96,145)/100.
    # Display at native point coordinates with seam closed and poles collapsed.
    ll=np.linspace(-90,90,96);bb=np.linspace(-180,180,145)[:-1]
    la=np.r_[-90,np.repeat(ll[1:-1],len(bb)),90];lo=np.r_[0,np.tile(bb,94),0]
    vals=np.r_[temp[0,:-1].mean(),temp[1:-1,:-1].ravel(),temp[-1,:-1].mean()]
    nn=len(bb);ff=[(0,1+(j+1)%nn,1+j) for j in range(nn)]
    for i in range(93):
        a=1+i*nn;b=a+nn
        ff.extend((a+j,a+(j+1)%nn,b+(j+1)%nn,b+j) for j in range(nn))
    p=len(la)-1;a=p-nn;ff.extend((a+j,a+(j+1)%nn,p) for j in range(nn))
    o=mesh_obj('Tabor | pre-impact reference height air temperature',model.unit(la,lo)*Rb,ff,c)
    scalar(o.data,'TREFHT_K',vals);color(o.data,'climate_color',palette(vals,[230,250,270,290,315],[[.03,.13,.55],[.04,.42,.65],[.4,.7,.65],[.92,.5,.1],[.70,.05,.02]]));o.data.materials.append(attr_mat('Tabor native | baseline K','climate_color'))
    # Camera / illumination. Open in material preview with controller selected.
    camd=bpy.data.cameras.new('Atlas camera');cam=bpy.data.objects.new('Atlas camera',camd);scene.collection.objects.link(cam)
    cam.location=Vector(model.unit(27,-75))*37;cam.rotation_euler=(-cam.location).to_track_quat('-Z','Y').to_euler();camd.type='ORTHO';camd.ortho_scale=25.5;scene.camera=cam
    light(scene,'Warm key',Vector(model.unit(38,-105))*30,4800,(1.,.88,.7),18)
    light(scene,'Cool fill',Vector(model.unit(-15,-35))*28,2100,(.48,.7,1.),20)
    scene.frame_start=1;scene.frame_end=1+math.ceil(cfg['end_time_s']/spf);scene.render.fps=24
    for sec in (0,60,300,600,900,1800,3600,7200,10800):
        if sec<=cfg['end_time_s']:scene.timeline_markers.new(f'T+{sec/60:g} min',frame=round(1+sec/spf))
    for r in ev['timeline']:
        if r['start_min'] is not None and r['start_min']*60<=cfg['end_time_s']:
            scene.timeline_markers.new(f"{r['site']} · {r['event']}",frame=round(1+r['start_min']*60/spf))
    scene.frame_set(round(1+cfg['start_view_time_s']/spf))
    bpy.ops.object.select_all(action='DESELECT');ctrl.select_set(True);bpy.context.view_layer.objects.active=ctrl
    for screen in bpy.data.screens:
        for ar in screen.areas:
            if ar.type=='VIEW_3D':
                sp=ar.spaces.active;sp.region_3d.view_distance=30;sp.region_3d.view_location=(0,0,0);sp.region_3d.view_rotation=cam.rotation_euler.to_quaternion();sp.shading.type='MATERIAL';sp.shading.color_type='MATERIAL';sp.overlay.show_floor=False
    # Embedded configuration and source metadata are inspectable in Text Editor.
    for name,body in [('SCENARIO.json',json.dumps(cfg,indent=2)),('PROVENANCE.json',json.dumps(data['provenance'],indent=2)),('EJECTA_DIAGNOSTICS.json',json.dumps(ballistic_summary,indent=2)),
                      ('FIRST_DAY_TIMELINE.txt','\n\n'.join(s+'\n'+timeline_text(ev['timeline'],s) for s in ('Tanis','Antipode'))),
                      ('EVIDENCE.json',json.dumps({k:v for k,v in ev.items() if k in ('paths','pulse','checks')}|dict(heat_basis=ev['heat']['basis'],frame=ev['frame'][cfg['plate_model']]),indent=2)),('READ ME.txt',(HERE/'README.md').read_text())]:
        bpy.data.texts.new(name).write(body)
    # Explicit validation before saving.
    assert math.isclose(float(np.sum(f['heat_fluence_J_m2']*area)),cfg['impact_energy_J']*h['surface_energy_fraction'],rel_tol=1e-12)
    assert len(terrain.data.vertices)==len(lat)
    assert max(x['energy_relative_drift'] for x in ballistic_summary)<1e-4
    scene['heat_energy_integral_J']=float(np.sum(f['heat_fluence_J_m2']*area))
    known=E['heat_known']>0
    assert np.all(E['peak_kW_m2_southwest_low'][~known]==0) and np.all(E['peak_kW_m2_southwest_low'][known]>0)
    scene['heat_known_area_fraction']=float(np.sum(area[known])/np.sum(area))
    scene['maximum_ballistic_energy_relative_drift']=max(x['energy_relative_drift'] for x in ballistic_summary)
    args.output.parent.mkdir(parents=True,exist_ok=True);bpy.ops.wm.save_as_mainfile(filepath=str(args.output.resolve()),compress=True)
    print('Built',len(lat),'terrain nodes;',len(ballistic_summary),'tracers;',len(sites.objects),'mapped evidence markers.')

if __name__=='__main__':build(options())
