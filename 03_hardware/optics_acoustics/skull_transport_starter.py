#!/usr/bin/env python3
"""Optical skull-scattering and acoustic skull-aberration parameter budget starter.

Original clean-room Python (CC0 1.0 OR 0BSD). Zero AGPL-3.0 code.

Generates validated starter configuration JSON for open-source physics solvers:
- Optics (CH-04): MCX and NIRFASTer (810 nm and dual-wavelength fNIRS)
- Acoustics (CH-05): BabelBrain and k-Wave (tFUS skull-aberration sweep)
- Electric field (CH-05): SimNIBS (tACS/tTIS metadata only; zero waveforms)

No PDE/Monte Carlo results are fabricated here; this script validates layer
budgets and exports solver-ready starter metadata.

Usage:
  python3 03_hardware/optics_acoustics/skull_transport_starter.py --dry-run
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class HeadLayer:
    """Generic adult-head layer thickness input (mm, starter simulation goal)."""

    name: str
    thickness_mm_min: float
    thickness_mm_nominal: float
    thickness_mm_max: float


HEAD_LAYERS: tuple[HeadLayer, ...] = (
    HeadLayer("scalp", 4.0, 6.0, 9.0),
    HeadLayer("skull", 4.0, 7.0, 12.0),
    HeadLayer("csf", 1.5, 3.0, 5.0),
    HeadLayer("gray_matter", 2.0, 3.0, 4.5),
    HeadLayer("white_matter", 20.0, 40.0, 60.0),
)

OPTICAL_CONFIG: dict[str, object] = {
    "target_solvers": ["MCX", "NIRFASTer"],
    "wavelengths_nm": [690, 810, 830, 850],
    "dual_wavelength_fnirs_pair_nm": [690, 830],
    "retinal_hazard_band_nm": [400, 1400],
    "source_detector_separations_mm": {
        "short_channel_superficial_regression": 8.0,
        "long_channel_cortical": 30.0,
    },
    "safety_gate_ref": "03_hardware/neural_simulator/safety_interlock_sim.py",
    "standards": ["IEC 60825-1 Class 1", "IEC 62471 RG0/RG1", "skin-contact auto-shutoff"],
    "note": "Starter input budget only; run MCX/NIRFASTer for real fluence and pathlength solves.",
}

ACOUSTIC_CONFIG: dict[str, object] = {
    "target_solvers": ["BabelBrain", "k-Wave"],
    "skull_thickness_sweep_mm": [4.0, 7.0, 10.0, 12.0],
    "incidence_angle_deg_max": 25.0,
    "starter_frequency_sweep_mhz": [0.25, 0.5, 0.65],
    "safety_gate_ref": "03_hardware/neural_simulator/safety_interlock_sim.py",
    "itrusst_limits": {
        "MI_max": 1.9,
        "MItc_max": 1.9,
        "delta_t_c_max": 2.0,
        "peak_temp_c_max": 39.0,
        "cem43_brain_max": 2.0,
        "cem43_bone_max": 16.0,
        "cem43_skin_max": 21.0,
    },
    "caveat": (
        "Healthy adults without microbubble contrast agents, vascular vulnerabilities, "
        "or impaired thermoregulation. Expert consensus, not regulatory clearance."
    ),
    "note": "Starter sweep metadata only; zero patient CT/MRI data and zero drive waveforms.",
}

EFIELD_CONFIG: dict[str, object] = {
    "target_solvers": ["SimNIBS"],
    "modalities": ["tACS", "tTIS"],
    "drive_waveforms_included": False,
    "safety_gate_ref": "03_hardware/neural_simulator/safety_interlock_sim.py",
    "standards": ["IEC 60601-2-10 principles"],
    "note": "Metadata only for synthetic head-model E-field sensitivity checks.",
}


def validate_configs() -> list[str]:
    errs: list[str] = []
    for layer in HEAD_LAYERS:
        if not (0.0 < layer.thickness_mm_min <= layer.thickness_mm_nominal <= layer.thickness_mm_max):
            errs.append(f"layer {layer.name}: invalid thickness range")

    wls = OPTICAL_CONFIG["wavelengths_nm"]
    if not isinstance(wls, list) or 810 not in wls:
        errs.append("OPTICAL_CONFIG must include 810 nm")
    else:
        for wl in wls:
            if not (400 <= wl <= 1400):
                errs.append(f"wavelength {wl} nm outside expected 400 to 1400 nm optical band")

    seps = OPTICAL_CONFIG["source_detector_separations_mm"]
    if not isinstance(seps, dict) or seps["short_channel_superficial_regression"] >= seps["long_channel_cortical"]:
        errs.append("short-channel separation must be smaller than long-channel separation")

    if EFIELD_CONFIG["drive_waveforms_included"]:
        errs.append("EFIELD_CONFIG must not ship human drive waveforms")

    return errs


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate optical and acoustic skull-transport starter budgets.")
    parser.add_argument("--dry-run", action="store_true", help="Print validated solver starter configs as JSON.")
    args = parser.parse_args()

    errs = validate_configs()
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    nominal_depth_to_cortex_mm = round(
        sum(l.thickness_mm_nominal for l in HEAD_LAYERS[:3]),
        2,
    )
    payload = {
        "status": "ok",
        "mode": "dry-run" if args.dry_run else "check",
        "license": "CC0-1.0 OR 0BSD",
        "nominal_scalp_to_cortex_mm": nominal_depth_to_cortex_mm,
        "head_layers": [asdict(l) for l in HEAD_LAYERS],
        "optics": OPTICAL_CONFIG,
        "acoustics": ACOUSTIC_CONFIG,
        "efield": EFIELD_CONFIG,
    }
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
