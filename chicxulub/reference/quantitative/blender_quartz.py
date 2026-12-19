"""Standalone Blender scene; never edits the existing impact simulation.
blender -b --python blender_quartz.py -- --output quartz.blend
"""
import argparse
import math
import sys
from pathlib import Path
import bpy
from mathutils import Vector
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_evidence import analyze

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    if args.output.exists():
        raise FileExistsError("Choose a new output file to avoid overwriting an existing scene")
    scene = bpy.data.scenes.new("Quartz — apparent impact-relative geometry")
    bpy.context.window.scene = scene
    scene["coordinate_frame"] = "Morgan 2006 apparent impact-relative; NOT absolute paleocoordinates"
    scene["source"] = "https://doi.org/10.1016/j.epsl.2006.09.009"
    scene["marker_encoding"] = "size: log grains per g; color: mean grain diameter (relative visible range)"
    def material(name, rgb):
        mat = bpy.data.materials.new(name)
        mat.diffuse_color = (*rgb, 1)
        return mat
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=10)
    globe = bpy.context.object
    globe.name = "Reference sphere (no inferred continents)"
    globe.data.materials.append(material("Dark reference", (.09,.13,.18)))
    globe.display_type = "SOLID"
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.35, location=(0,0,10.35))
    crater = bpy.context.object
    crater.name = "Impact origin"
    crater.data.materials.append(material("Origin", (1,.25,.06)))
    for row in analyze()["quartz"]["rows"]:
        n = Vector(row["relative_unit_xyz"])
        radius = .16 + .12*math.log10(row["mean_grains_per_g"])
        t = (row["mean_size_um"]-27)/(62-27)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12,
            radius=radius, location=n*(10+radius+.04))
        p = bpy.context.object
        p.name = row["location"]
        p.data.materials.append(material(row["location"], (.15+.8*t,.65-.3*t,.95-.7*t)))
        for k,v in row.items():
            if k != "relative_unit_xyz":
                p[k] = v
        p["marker_radius_visual_only"] = radius
    scene.display.shading.color_type = "MATERIAL"
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.spaces.active.shading.color_type = "MATERIAL"
                area.spaces.active.region_3d.view_distance = 35
    assert len(scene.objects) == 13
    bpy.ops.wm.save_as_mainfile(filepath=str(args.output.resolve()))

if __name__ == "__main__":
    main()
