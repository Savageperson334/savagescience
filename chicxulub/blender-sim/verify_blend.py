"""Reopen generated scene in Blender and check saved mesh and live modifier.
blender -b Chicxulub.blend --python verify_blend.py
"""
import bpy
import math
scene=bpy.data.scenes['Chicxulub | editable experiment']
bpy.context.window.scene=scene
control=scene.objects['SIM CONTROLS — Object Properties']
terrain=scene.objects['Earth — original sampled elevation']
radius=terrain.data.vertices[0].co.length
assert 'native_elevation_m' in terrain.data.attributes
assert 'full_budget_fluence_J_m2' in terrain.data.attributes
assert scene['maximum_ballistic_energy_relative_drift']<1e-4
assert math.isclose(scene['heat_energy_integral_J'],control['initial_energy_J']*control['heat_fraction'],rel_tol=1e-6)
z=terrain.data.attributes['native_elevation_m'].data
index=max(range(len(z)),key=lambda i:z[i].value)
original=control['relief_exaggeration']
def evaluated_radius(value):
    control['relief_exaggeration']=value;control.update_tag()
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get()
    return terrain.evaluated_get(dg).data.vertices[index].co.length
r0=evaluated_radius(0.);r16=evaluated_radius(16.)
assert abs(r0-radius)<1e-4
assert abs(r16-radius*(1+16*z[index].value/6371000))<1e-4
evaluated_radius(original)
assert scene.frame_end>scene.frame_start
# Heat from the reports: attributes, controls, path drivers and timeline markers.
shell=scene.objects['Heat from the reports shell']
for name in ('heat_known','heat_onset_s','crater_frame_distance_km')+tuple(f'peak_kW_m2_{d}_{c}' for d in ('southwest','northwest','northeast') for c in ('low','high')):
    assert name in shell.data.attributes,name
for key in ('travel_direction','heat_estimate','heat_view','show_unknown_heat','evidence_pulse_s','evidence_display_kW_m2'):
    assert key in control.keys(),key
tanis=scene.objects['Tanis']
assert tanis['heat_known_here'] and 'Heat pulse begins' in tanis['first_day_timeline']
sw,nw=tanis['peak_heat_kW_m2_southwest'],tanis['peak_heat_kW_m2_northwest']
assert min(sw)<8<=min(nw) and max(sw)<min(nw),(list(sw),list(nw))   # first-day timeline: 3-17 kW/m2 if southwest, 44-55 if northwest
assert any(m.name=='Tanis · Heat pulse begins' for m in scene.timeline_markers)
paths=[o for o in scene.objects if o.name.startswith('Travel ')]
assert len(paths)==3
original=control['travel_direction']
for k in range(3):
    control['travel_direction']=k;control.update_tag();bpy.context.view_layer.update()
    lit=[o for o in paths if o.active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value>1]
    assert len(lit)==1 and lit[0]['travel_direction_index']==k
control['travel_direction']=original
# Site register markers: one collection per evidence type, each marker with its observations.
reg=[o for o in scene.objects if 'evidence_type' in o.keys()]
assert scene['register_markers']==len(reg)>100,len(reg)
assert {o['evidence_type'] for o in reg}>={'ejecta','shocked_quartz','fire','tsunami'}
poty=[o for o in reg if o['site_id']=='POTY' and o['evidence_type']=='shocked_quartz']
assert poty and poty[0].active_material.name.startswith('Register | searched')
print('Blender file reopened; named attributes, live geometry driver, timeline, diagnostics and the heat from the reports verified.')
