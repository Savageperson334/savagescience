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
print('Blender file reopened; named attributes, live geometry driver, timeline and diagnostics verified.')
