#!/usr/bin/env python3
"""Parametric S/M/L anthropometric envelope starter for Neural Halo (build123d).

Original clean-room Python (CC0 1.0 OR 0BSD).

Defines starter S/M/L head-clearance envelopes for Halo Band (< 60 g goal),
Halo Crown (< 250 g goal), and Halo Rig (0 g counterbalanced gimbal goal).
All dimensions are millimeters and represent community v0.1 design goals.

Run stdlib validation (CI default):
  python3 03_hardware/mechanical_cad/halo_envelopes.py --dry-run

Run STEP/STL export (cloud runner or local build123d env):
  python3 03_hardware/mechanical_cad/halo_envelopes.py --out build/
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class HeadSizeSpec:
    """Starter S/M/L adult cranial envelope dimensions (mm, design goals)."""

    size: str
    circumference_mm: float
    breadth_mm: float
    length_mm: float
    ear_clearance_mm: float


@dataclass(frozen=True)
class FormFactorEnvelope:
    """Parametric mechanical envelope metadata for one Neural Halo tier."""

    name: str
    clock: str
    on_head_mass_goal_g: float
    wall_mm: float
    radial_padding_mm: float
    pod_bays: int
    sensor_sites: int


HEAD_SIZES: tuple[HeadSizeSpec, ...] = (
    HeadSizeSpec("S", circumference_mm=540.0, breadth_mm=144.0, length_mm=178.0, ear_clearance_mm=14.0),
    HeadSizeSpec("M", circumference_mm=570.0, breadth_mm=152.0, length_mm=190.0, ear_clearance_mm=16.0),
    HeadSizeSpec("L", circumference_mm=600.0, breadth_mm=160.0, length_mm=202.0, ear_clearance_mm=18.0),
)

FORM_FACTORS: tuple[FormFactorEnvelope, ...] = (
    FormFactorEnvelope(
        name="halo_band",
        clock="Clock 1",
        on_head_mass_goal_g=60.0,
        wall_mm=2.5,
        radial_padding_mm=4.0,
        pod_bays=0,
        sensor_sites=6,
    ),
    FormFactorEnvelope(
        name="halo_crown",
        clock="Clock 2 to 3",
        on_head_mass_goal_g=250.0,
        wall_mm=3.5,
        radial_padding_mm=8.0,
        pod_bays=5,
        sensor_sites=24,
    ),
    FormFactorEnvelope(
        name="halo_rig",
        clock="Clock 2 to 3",
        on_head_mass_goal_g=0.0,
        wall_mm=8.0,
        radial_padding_mm=45.0,
        pod_bays=12,
        sensor_sites=64,
    ),
)


def compute_ring_radii(head: HeadSizeSpec, env: FormFactorEnvelope) -> tuple[float, float]:
    """Return (inner_radius_mm, outer_radius_mm) using mean cranial radius + padding."""
    mean_cranial_r = (head.breadth_mm + head.length_mm) / 4.0
    inner_r = mean_cranial_r + env.radial_padding_mm
    outer_r = inner_r + env.wall_mm
    return round(inner_r, 2), round(outer_r, 2)


def validate_specs() -> list[str]:
    errs: list[str] = []
    if [h.size for h in HEAD_SIZES] != ["S", "M", "L"]:
        errs.append("HEAD_SIZES must define S, M, L in ascending order")
    for a, b in zip(HEAD_SIZES, HEAD_SIZES[1:]):
        if not (a.circumference_mm < b.circumference_mm and a.breadth_mm < b.breadth_mm and a.length_mm < b.length_mm):
            errs.append(f"HEAD_SIZES not strictly increasing between {a.size} and {b.size}")
    for env in FORM_FACTORS:
        if env.wall_mm <= 0.0:
            errs.append(f"{env.name}: wall_mm must be > 0")
        if env.on_head_mass_goal_g < 0.0:
            errs.append(f"{env.name}: on_head_mass_goal_g must be >= 0")
        if env.name == "halo_band" and env.on_head_mass_goal_g > 60.0:
            errs.append("halo_band mass goal must stay <= 60 g")
        if env.name == "halo_crown" and (env.on_head_mass_goal_g > 250.0 or env.pod_bays < 5):
            errs.append("halo_crown must stay <= 250 g goal and expose >= 5 keyed pod bays")
        if env.name == "halo_rig" and env.on_head_mass_goal_g != 0.0:
            errs.append("halo_rig on-head mass goal must be 0 g (counterbalanced gimbal)")
        for head in HEAD_SIZES:
            inner_r, outer_r = compute_ring_radii(head, env)
            if outer_r <= inner_r:
                errs.append(f"{env.name}/{head.size}: invalid ring thickness")
    return errs


def build_cad(out_dir: Path) -> dict[str, object]:
    import build123d as bd  # imported lazily so --dry-run stays stdlib-only

    bd_version = importlib.metadata.version("build123d")
    out_dir.mkdir(parents=True, exist_ok=True)
    exported: list[str] = []
    solids: list[dict[str, object]] = []

    def _validate_and_export(name: str, part: object) -> None:
        if not bool(getattr(part, "is_valid", False)):
            raise RuntimeError(f"{name}: exported B-Rep solid is invalid")
        vol = float(getattr(part, "volume", 0.0))
        if vol <= 0.0:
            raise RuntimeError(f"{name}: exported B-Rep solid has non-positive volume ({vol})")
        step_path = out_dir / f"{name}.step"
        stl_path = out_dir / f"{name}.stl"
        bd.export_step(part, str(step_path))
        bd.export_stl(part, str(stl_path))
        if step_path.stat().st_size <= 0 or stl_path.stat().st_size <= 0:
            raise RuntimeError(f"{name}: exported STEP or STL file is empty")
        exported.extend([str(step_path), str(stl_path)])
        solids.append(
            {
                "name": name,
                "is_valid": True,
                "volume_mm3": round(vol, 2),
                "step_bytes": step_path.stat().st_size,
                "stl_bytes": stl_path.stat().st_size,
            }
        )

    for env in FORM_FACTORS:
        for head in HEAD_SIZES:
            inner_r, outer_r = compute_ring_radii(head, env)
            band_h = 22.0 if env.name == "halo_band" else (30.0 if env.name == "halo_crown" else 42.0)
            with bd.BuildPart() as ring:
                bd.Cylinder(radius=outer_r, height=band_h)
                bd.Cylinder(radius=inner_r, height=band_h + 2.0, mode=bd.Mode.SUBTRACT)
                if env.name == "halo_band":
                    # Open rear arc leaving temple-to-forehead wearable C-band.
                    with bd.Locations((0.0, -outer_r * 0.72, 0.0)):
                        bd.Box(outer_r * 1.4, outer_r, band_h + 4.0, mode=bd.Mode.SUBTRACT)
            _validate_and_export(f"{env.name}_{head.size}", ring.part)

    return {"build123d_version": bd_version, "files": exported, "solids": solids}


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate or export parametric Neural Halo S/M/L CAD envelopes.")
    parser.add_argument("--dry-run", action="store_true", help="Validate dimensions without build123d.")
    parser.add_argument("--out", type=Path, default=Path("build"), help="Output directory for STEP/STL.")
    args = parser.parse_args()

    errs = validate_specs()
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    envelope_table = [
        {
            "form_factor": env.name,
            "clock": env.clock,
            "on_head_mass_goal_g": env.on_head_mass_goal_g,
            "pod_bays": env.pod_bays,
            "sizes": {
                head.size: {
                    "inner_radius_mm": compute_ring_radii(head, env)[0],
                    "outer_radius_mm": compute_ring_radii(head, env)[1],
                }
                for head in HEAD_SIZES
            },
        }
        for env in FORM_FACTORS
    ]

    if args.dry_run:
        payload = {
            "status": "ok",
            "mode": "dry-run",
            "license": "CC0-1.0 OR 0BSD",
            "note": "Starter anthropometric envelope goals; verify with ergonomic trials (CH-02).",
            "head_sizes": [asdict(h) for h in HEAD_SIZES],
            "form_factors": [asdict(f) for f in FORM_FACTORS],
            "computed_rings_mm": envelope_table,
        }
        print(json.dumps(payload, indent=2))
        return 0

    result = build_cad(args.out)
    print(json.dumps({"status": "ok", "mode": "build", **result}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
