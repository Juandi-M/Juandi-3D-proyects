"""Render two collections in a prepared Blender studio without saving the scene."""

import argparse
from pathlib import Path
import sys

import bpy


def solid_paint(material):
    """Copy a painted finish without procedural dirt, AO or bump layers."""
    clean = material.copy()
    clean.use_nodes = True
    nodes = clean.node_tree.nodes
    nodes.clear()
    shader = nodes.new("ShaderNodeBsdfPrincipled")
    shader.inputs["Base Color"].default_value = material.diffuse_color
    shader.inputs["Roughness"].default_value = 0.465
    shader.inputs["Metallic"].default_value = 0.045
    shader.inputs["Coat Weight"].default_value = 0.14
    shader.inputs["Coat Roughness"].default_value = 0.34
    output = nodes.new("ShaderNodeOutputMaterial")
    output.location.x = 350
    clean.node_tree.links.new(shader.outputs[0], output.inputs["Surface"])
    return clean


def render_pair(left, right, output, clean=(), samples=40):
    scene = bpy.context.scene
    if not scene.camera or left == right or samples < 1:
        raise ValueError("Choose a camera, two distinct collections and positive samples")
    groups = [set(scene.collection.children[n].all_objects) for n in (left, right)]
    if any(not any(o.type == "MESH" and not o.hide_render for o in g) for g in groups):
        raise ValueError("Each collection needs a visible mesh")
    visible = groups[0] | groups[1]
    replacements = {name: solid_paint(bpy.data.materials[name]) for name in clean}
    for obj in scene.objects:
        if obj.type != "MESH" or obj.hide_render:
            continue
        if obj not in visible:
            obj.hide_render = True
            continue
        for slot in obj.material_slots:
            if slot.material and slot.material.name in replacements:
                new = replacements[slot.material.name]
                slot.link = "OBJECT"
                slot.material = new

    output = Path(output).resolve()
    if output.suffix.lower() != ".png" or output.exists():
        raise ValueError("Choose a new PNG filename")
    output.parent.mkdir(parents=True, exist_ok=True)
    scene.render.engine = "CYCLES"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = str(output)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left")
    parser.add_argument("right")
    parser.add_argument("output")
    parser.add_argument("--clean", action="append", default=[], metavar="MATERIAL")
    parser.add_argument("--samples", type=int, default=40)
    render_pair(**vars(parser.parse_args(sys.argv[sys.argv.index("--") + 1:])))
