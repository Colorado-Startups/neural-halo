#!/usr/bin/env python3
"""Headless Blender scene generator for Neural Halo form factors.

Original clean-room Python (CC0 1.0 OR 0BSD).

Builds procedural assemblies using the Neural Halo sunlit palette (#F6F7FB
ground, #001970 deep brand floor, #006B72 cyan-teal, #14DFE0 prism pathway
accents, #C43C1C alpenglow deep, #5636D6 violet deep, #8A6212 gold deep) and
exports GLB models for halo_band, halo_crown, and halo_rig.

Run stdlib validation (CI default):
  python3 05_3d_vision/blender/generate_halo_scenes.py --dry-run

Run in headless Blender (cloud runner or local Blender 4.x):
  blender --background --python 05_3d_vision/blender/generate_halo_scenes.py -- --out build/
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

PALETTE = {
    "brand_floor": "#001970",
    "ground": "#F6F7FB",
    "deep_teal": "#006B72",
    "prism_pathway": "#14DFE0",
    "alpenglow_deep": "#C43C1C",
    "violet_deep": "#5636D6",
    "gold_deep": "#8A6212",
}

# (major_radius_m, tube_radius_m, node_count, clock_label)
SCENE_SPECS: dict[str, dict[str, object]] = {
    "halo_band": {
        "major_radius_m": 0.095,
        "tube_radius_m": 0.011,
        "sensor_nodes": 6,
        "clock": "Clock 1",
    },
    "halo_crown": {
        "major_radius_m": 0.105,
        "tube_radius_m": 0.014,
        "pod_bays": 5,
        "sensor_nodes": 12,
        "clock": "Clock 2 to 3",
    },
    "halo_rig": {
        "major_radius_m": 0.195,
        "tube_radius_m": 0.016,
        "opm_barrels": 16,
        "clock": "Clock 2 to 3",
    },
}


def srgb_to_linear(channel: float) -> float:
    if channel <= 0.04045:
        return channel / 12.92
    return ((channel + 0.055) / 1.055) ** 2.4


def hex_to_linear_rgba(hex_color: str) -> tuple[float, float, float, float]:
    h = hex_color.lstrip("#")
    return (
        srgb_to_linear(int(h[0:2], 16) / 255.0),
        srgb_to_linear(int(h[2:4], 16) / 255.0),
        srgb_to_linear(int(h[4:6], 16) / 255.0),
        1.0,
    )


def validate_scenes() -> list[str]:
    errs: list[str] = []
    for name, spec in SCENE_SPECS.items():
        major = float(spec["major_radius_m"])
        tube = float(spec["tube_radius_m"])
        if major <= 0.0 or tube <= 0.0 or tube >= major:
            errs.append(f"{name}: invalid torus radii ({major}, {tube})")
    for required in ("halo_band", "halo_crown", "halo_rig"):
        if required not in SCENE_SPECS:
            errs.append(f"missing required scene spec: {required}")
    for token, hex_val in PALETTE.items():
        if hex_val.lower() in {"#000", "#000000", "#131a33"}:
            errs.append(f"palette token {token} uses forbidden dark ink {hex_val}")
    return errs


def build_blender_scenes(out_dir: Path) -> list[str]:
    import bpy  # imported lazily so --dry-run stays stdlib-only

    out_dir.mkdir(parents=True, exist_ok=True)
    exported: list[str] = []

    def make_mat(name: str, hex_c: str, metallic: float = 0.0, rough: float = 0.3, emission: float = 0.0):
        mat = bpy.data.materials.new(name=name)
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        rgba = hex_to_linear_rgba(hex_c)
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Roughness"].default_value = rough
        if emission > 0.0 and "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = rgba
            bsdf.inputs["Emission Strength"].default_value = emission
        return mat

    for scene_name, spec in SCENE_SPECS.items():
        bpy.ops.wm.read_factory_settings(use_empty=True)
        floor_mat = make_mat("BrandFloor", PALETTE["brand_floor"], metallic=0.6, rough=0.32)
        teal_mat = make_mat("DeepTeal", PALETTE["deep_teal"], metallic=0.35, rough=0.38)
        prism_mat = make_mat("PrismPathway", PALETTE["prism_pathway"], emission=3.5)
        violet_mat = make_mat("VioletDeep", PALETTE["violet_deep"], metallic=0.3, rough=0.3)
        alpenglow_mat = make_mat("AlpenglowDeep", PALETTE["alpenglow_deep"], metallic=0.25, rough=0.35)

        major = float(spec["major_radius_m"])
        tube = float(spec["tube_radius_m"])

        bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=tube, location=(0, 0, 0))
        frame = bpy.context.active_object
        frame.data.materials.append(floor_mat)

        if scene_name == "halo_band":
            nodes = int(spec["sensor_nodes"])
            for i in range(nodes):
                ang = -math.pi * 0.45 + (math.pi * 0.9) * (i / max(nodes - 1, 1))
                x = major * math.sin(ang)
                y = major * math.cos(ang)
                bpy.ops.mesh.primitive_cylinder_add(radius=0.009, depth=0.018, location=(x, y, 0.005))
                pod = bpy.context.active_object
                pod.data.materials.append(alpenglow_mat if i in (2, 3) else teal_mat)
        elif scene_name == "halo_crown":
            bpy.ops.mesh.primitive_torus_add(
                major_radius=major,
                minor_radius=tube * 0.72,
                rotation=(math.pi / 2.0, 0.0, 0.0),
                location=(0, 0, 0.03),
            )
            arch = bpy.context.active_object
            arch.data.materials.append(teal_mat)
            bays = int(spec["pod_bays"])
            for i in range(bays):
                ang = (2.0 * math.pi * i) / bays
                x = (major + 0.014) * math.cos(ang)
                y = (major + 0.014) * math.sin(ang)
                bpy.ops.mesh.primitive_cube_add(size=0.032, location=(x, y, 0.025))
                bay = bpy.context.active_object
                bay.data.materials.append(violet_mat if i % 2 == 0 else alpenglow_mat)
            bpy.ops.mesh.primitive_torus_add(major_radius=major * 0.98, minor_radius=0.003, location=(0, 0, 0.015))
            ring_path = bpy.context.active_object
            ring_path.data.materials.append(prism_mat)
        else:
            bpy.ops.mesh.primitive_torus_add(
                major_radius=major * 1.18,
                minor_radius=0.012,
                location=(0, 0, 0.14),
            )
            gantry = bpy.context.active_object
            gantry.data.materials.append(floor_mat)
            barrels = int(spec["opm_barrels"])
            for i in range(barrels):
                ang = (2.0 * math.pi * i) / barrels
                x = (major * 0.62) * math.cos(ang)
                y = (major * 0.62) * math.sin(ang)
                bpy.ops.mesh.primitive_cylinder_add(radius=0.010, depth=0.042, location=(x, y, 0.03))
                barrel = bpy.context.active_object
                barrel.data.materials.append(violet_mat if i % 2 == 0 else prism_mat)

        glb_path = out_dir / f"{scene_name}.glb"
        bpy.ops.export_scene.gltf(filepath=str(glb_path), export_format="GLB")
        exported.append(str(glb_path))

    return exported


def main() -> int:
    raw_argv = sys.argv
    if "--" in raw_argv:
        raw_argv = raw_argv[raw_argv.index("--") + 1 :]
    else:
        raw_argv = raw_argv[1:]

    parser = argparse.ArgumentParser(description="Validate or export headless Blender Neural Halo scenes.")
    parser.add_argument("--dry-run", action="store_true", help="Validate palette and scene specs without Blender.")
    parser.add_argument("--out", type=Path, default=Path("build"), help="Output directory for GLB exports.")
    args = parser.parse_args(raw_argv)

    errs = validate_scenes()
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if args.dry_run:
        print(
            json.dumps(
                {
                    "status": "ok",
                    "mode": "dry-run",
                    "license": "CC0-1.0 OR 0BSD",
                    "palette": PALETTE,
                    "linear_brand_floor": hex_to_linear_rgba(PALETTE["brand_floor"]),
                    "scenes": SCENE_SPECS,
                },
                indent=2,
            )
        )
        return 0

    exported = build_blender_scenes(args.out)
    print(json.dumps({"status": "ok", "mode": "build", "files": exported}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
