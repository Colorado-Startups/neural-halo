#!/usr/bin/env python3
"""Deterministic Clock 1 Open Neural Simulator safety interlock gate.

Original clean-room Python (CC0 1.0 OR 0BSD). Zero AGPL-3.0 code.

Validates synthetic simulation proposals against Neural Halo CH-01 and CH-10
safety boundaries before presets are accepted by downstream simulator tools.

Important honesty notes:
- Research and educational concept only. Not medical advice or FDA-cleared.
- Exact wavelength- and aperture-dependent AEL/MPE values live in the licensed
  IEC 60825-1 and IEC 62471 standards. This starter gate checks declared
  classification, physical shutoff interlocks, and skin thermal rise bounds.
- ITRUSST non-significant-risk consensus bounds apply strictly to healthy
  adults without microbubble contrast agents, vascular vulnerabilities, or
  impaired thermoregulation. They are consensus bounds, not regulatory
  clearance.
- Colorado HB24-1058 checks represent technical and architectural alignment,
  not legal compliance certification or legal advice.

Usage:
  python3 03_hardware/neural_simulator/safety_interlock_sim.py --dry-run
  python3 03_hardware/neural_simulator/safety_interlock_sim.py --self-test
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import math
import sys
from dataclasses import asdict, dataclass

VALID_TIERS = ("halo_band", "halo_crown", "halo_rig")
VALID_OPTICAL_SOURCES = ("none", "laser", "led")
VALID_EM_MODALITIES = ("none", "tACS", "tTIS", "pEMF")

# Conservative starter simulation bounds (not regulatory certification).
MAX_AUDIO_SPL_DB = 85.0
AUDIO_WARN_SPL_DB = 75.0
FLICKER_WINDOW_MIN_HZ = 1.0
FLICKER_WINDOW_MAX_HZ = 65.0
RETINAL_HAZARD_MIN_NM = 400.0
RETINAL_HAZARD_MAX_NM = 1400.0
MAX_SKIN_DELTA_T_C = 2.0
STARTER_MAX_CURRENT_DENSITY_MA_CM2 = 2.0

# ITRUSST non-significant-risk consensus thresholds (healthy adults, no microbubbles).
ITRUSST_MAX_MI = 1.9
ITRUSST_MAX_MITC = 1.9
ITRUSST_MAX_DELTA_T_C = 2.0
ITRUSST_MAX_TEMP_C = 39.0
ITRUSST_MAX_CEM43_BRAIN = 2.0
ITRUSST_MAX_CEM43_BONE = 16.0
ITRUSST_MAX_CEM43_SKIN = 21.0

ITRUSST_CAVEAT = (
    "ITRUSST consensus bounds apply only to healthy adults without microbubble "
    "contrast agents, vascular vulnerabilities, or impaired thermoregulation; "
    "not regulatory clearance."
)

HB24_1058_CAVEAT = (
    "Local-first telemetry check reflects technical and architectural alignment "
    "with Colorado HB24-1058, not legal compliance certification or legal advice."
)

NON_NEGATIVE_FINITE_FIELDS: tuple[str, ...] = (
    "optical_wavelength_nm",
    "optical_power_mw",
    "iec_62471_risk_group",
    "skin_delta_t_c",
    "electrical_current_density_ma_cm2",
    "tfus_mi",
    "tfus_mitc",
    "tfus_delta_t_c",
    "tfus_peak_temp_c",
    "tfus_cem43_brain",
    "tfus_cem43_bone",
    "tfus_cem43_skin",
    "audio_spl_db",
    "visual_flicker_hz",
)


@dataclass(frozen=True)
class InterlockProposal:
    """Synthetic preset descriptor screened by the Clock 1 safety gate."""

    name: str
    tier: str
    # Non-invasive boundary
    invasive_implant: bool = False
    biohazard_material: bool = False
    # Optical path (fNIRS / 810 nm tPBM)
    optical_source: str = "none"
    optical_wavelength_nm: float = 0.0
    optical_power_mw: float = 0.0
    iec_60825_class: str = "N/A"
    iec_62471_risk_group: int = 0
    skin_contact_shutoff_enabled: bool = False
    skin_contact_verified: bool = False
    recessed_diffuser: bool = False
    skin_delta_t_c: float = 0.0
    # Electrical / magnetic path (IEC 60601-2-10 principles)
    em_modality: str = "none"
    electrical_current_density_ma_cm2: float = 0.0
    dc_blocking_enabled: bool = False
    runaway_cutoff_enabled: bool = False
    iec_60601_2_10_checked: bool = False
    has_active_implant: bool = False
    has_metallic_cranial_implant: bool = False
    has_seizure_history: bool = False
    # Ultrasound path (ITRUSST tFUS bounds)
    tfus_enabled: bool = False
    tfus_mi: float = 0.0
    tfus_mitc: float = 0.0
    tfus_delta_t_c: float = 0.0
    tfus_peak_temp_c: float = 37.0
    tfus_cem43_brain: float = 0.0
    tfus_cem43_bone: float = 0.0
    tfus_cem43_skin: float = 0.0
    has_microbubble_contrast: bool = False
    has_vascular_vulnerability: bool = False
    impaired_thermoregulation: bool = False
    # Sensory feedback (Halo Band non-electromagnetic path)
    audio_spl_db: float = 0.0
    visual_flicker_hz: float = 0.0
    photosensitive_warning_shown: bool = False
    flicker_opt_out_available: bool = False
    flicker_user_opted_in: bool = False
    # Neurorights (CH-10 technical alignment)
    outbound_cloud_telemetry: bool = False


def evaluate_proposal(p: InterlockProposal) -> dict[str, object]:
    """Deterministically screen an InterlockProposal and return a verdict dict."""
    violations: list[str] = []
    warnings: list[str] = []
    caveats: list[str] = [HB24_1058_CAVEAT]

    if p.tier not in VALID_TIERS:
        violations.append(f"invalid tier '{p.tier}'; expected one of {VALID_TIERS}")
    if p.optical_source not in VALID_OPTICAL_SOURCES:
        violations.append(f"invalid optical_source '{p.optical_source}'")
    if p.em_modality not in VALID_EM_MODALITIES:
        violations.append(f"invalid em_modality '{p.em_modality}'")

    # 0. Fail-closed numeric sanity: reject bool, non-numeric, non-finite (NaN/+inf/-inf), and negative inputs.
    invalid_numeric = False
    for field_name in NON_NEGATIVE_FINITE_FIELDS:
        val = getattr(p, field_name)
        if field_name == "iec_62471_risk_group":
            if isinstance(val, bool) or not isinstance(val, int):
                violations.append(f"{field_name} must be an integer, got {val!r}")
                invalid_numeric = True
                continue
        elif isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(val):
            violations.append(f"{field_name} must be a finite number, got {val!r}")
            invalid_numeric = True
            continue
        if val < 0.0:
            violations.append(f"{field_name} must be >= 0, got {val}")
            invalid_numeric = True
    if invalid_numeric:
        return {
            "name": p.name,
            "tier": p.tier,
            "status": "reject",
            "violations": violations,
            "warnings": warnings,
            "caveats": caveats,
        }

    # 1. Strictly non-invasive boundary.
    if p.invasive_implant:
        violations.append("invasive_implant=True violates the strictly non-invasive boundary")
    if p.biohazard_material:
        violations.append("biohazard_material=True violates the zero-biohazard boundary")

    # 2. Halo Band forbids electromagnetic and ultrasound neuromodulation.
    if p.tier == "halo_band":
        if p.em_modality != "none" or p.electrical_current_density_ma_cm2 > 0.0:
            violations.append(
                "halo_band permits non-electromagnetic sensory-only feedback; reject EM modality"
            )
        if p.tfus_enabled:
            violations.append("halo_band forbids tFUS ultrasound stimulation")

    # 3. Optical safety (IEC 60825-1 Class 1 / IEC 62471 RG0-RG1 / 810 nm shutoff).
    if p.optical_source != "none" and p.optical_power_mw > 0.0:
        if p.optical_source == "laser" and p.iec_60825_class != "Class 1":
            violations.append(
                f"IEC 60825-1 requires 'Class 1' laser target, got '{p.iec_60825_class}'"
            )
        if p.optical_source == "led" and p.iec_62471_risk_group not in (0, 1):
            violations.append(
                f"IEC 62471 starter gate requires LED Risk Group 0 or 1, got RG{p.iec_62471_risk_group}"
            )
        if RETINAL_HAZARD_MIN_NM <= p.optical_wavelength_nm <= RETINAL_HAZARD_MAX_NM:
            if not p.skin_contact_shutoff_enabled:
                violations.append(
                    f"{p.optical_wavelength_nm:.0f} nm sits in the 400 to 1400 nm retinal hazard "
                    "zone and requires skin_contact_shutoff_enabled=True"
                )
            if not p.recessed_diffuser:
                violations.append(
                    f"{p.optical_wavelength_nm:.0f} nm optics require recessed_diffuser=True"
                )
            if not p.skin_contact_verified:
                violations.append(
                    "optical emission blocked: skin_contact_verified=False (lift-off auto-shutoff)"
                )
    if p.skin_delta_t_c > MAX_SKIN_DELTA_T_C:
        violations.append(
            f"skin_delta_t_c={p.skin_delta_t_c:.2f} C exceeds {MAX_SKIN_DELTA_T_C:.1f} C bound"
        )

    # 4. Electrical / magnetic safety (IEC 60601-2-10 principles).
    em_active = p.em_modality != "none" or p.electrical_current_density_ma_cm2 > 0.0
    if em_active:
        if not p.iec_60601_2_10_checked:
            violations.append("IEC 60601-2-10 principles check required for electrical/magnetic mode")
        if not p.dc_blocking_enabled:
            violations.append("dc_blocking_enabled=True required for electrical/magnetic mode")
        if not p.runaway_cutoff_enabled:
            violations.append("runaway_cutoff_enabled=True required for electrical/magnetic mode")
        if p.electrical_current_density_ma_cm2 > STARTER_MAX_CURRENT_DENSITY_MA_CM2:
            violations.append(
                f"electrical_current_density_ma_cm2={p.electrical_current_density_ma_cm2:.2f} "
                f"exceeds starter simulation screen of {STARTER_MAX_CURRENT_DENSITY_MA_CM2:.1f} mA/cm^2"
            )
        if p.has_active_implant:
            violations.append(
                "contraindication: active implant (pacemaker, ICD, DBS, or cochlear implant)"
            )
        if p.has_metallic_cranial_implant:
            violations.append("contraindication: metallic cranial implant")
        if p.has_seizure_history:
            violations.append("contraindication: epilepsy or seizure history")

    # 5. Ultrasound safety (ITRUSST tFUS bounds).
    if p.tfus_enabled:
        caveats.append(ITRUSST_CAVEAT)
        if p.has_microbubble_contrast:
            violations.append("tFUS blocked: microbubble contrast agent present (ITRUSST caveat)")
        if p.has_vascular_vulnerability:
            violations.append("tFUS blocked: vascular vulnerability flag set (ITRUSST caveat)")
        if p.impaired_thermoregulation:
            violations.append("tFUS blocked: impaired thermoregulation flag set (ITRUSST caveat)")
        if p.tfus_mi > ITRUSST_MAX_MI:
            violations.append(f"tFUS MI={p.tfus_mi:.2f} exceeds ITRUSST limit {ITRUSST_MAX_MI}")
        if p.tfus_mitc > ITRUSST_MAX_MITC:
            violations.append(
                f"tFUS MItc={p.tfus_mitc:.2f} exceeds ITRUSST limit {ITRUSST_MAX_MITC}"
            )
        if p.tfus_delta_t_c > ITRUSST_MAX_DELTA_T_C:
            violations.append(
                f"tFUS Delta T={p.tfus_delta_t_c:.2f} C exceeds ITRUSST limit {ITRUSST_MAX_DELTA_T_C} C"
            )
        if p.tfus_peak_temp_c > ITRUSST_MAX_TEMP_C:
            violations.append(
                f"tFUS peak T={p.tfus_peak_temp_c:.2f} C exceeds ITRUSST limit {ITRUSST_MAX_TEMP_C} C"
            )
        if p.tfus_cem43_brain > ITRUSST_MAX_CEM43_BRAIN:
            violations.append(
                f"tFUS CEM43 brain={p.tfus_cem43_brain:.2f} exceeds ITRUSST limit {ITRUSST_MAX_CEM43_BRAIN}"
            )
        if p.tfus_cem43_bone > ITRUSST_MAX_CEM43_BONE:
            violations.append(
                f"tFUS CEM43 bone={p.tfus_cem43_bone:.2f} exceeds ITRUSST limit {ITRUSST_MAX_CEM43_BONE}"
            )
        if p.tfus_cem43_skin > ITRUSST_MAX_CEM43_SKIN:
            violations.append(
                f"tFUS CEM43 skin={p.tfus_cem43_skin:.2f} exceeds ITRUSST limit {ITRUSST_MAX_CEM43_SKIN}"
            )

    # 6. Non-electromagnetic sensory feedback caps (audio SPL + 40 Hz flicker).
    if p.audio_spl_db >= MAX_AUDIO_SPL_DB:
        violations.append(
            f"audio_spl_db={p.audio_spl_db:.1f} dB SPL must stay strictly below {MAX_AUDIO_SPL_DB:.0f} dB SPL"
        )
    elif p.audio_spl_db >= AUDIO_WARN_SPL_DB:
        warnings.append(
            f"audio_spl_db={p.audio_spl_db:.1f} dB SPL is close to 85 dB SPL cap; target lower level"
        )

    if FLICKER_WINDOW_MIN_HZ <= p.visual_flicker_hz <= FLICKER_WINDOW_MAX_HZ:
        if not p.photosensitive_warning_shown:
            violations.append(
                f"visual_flicker_hz={p.visual_flicker_hz:.1f} Hz requires photosensitive epilepsy warning"
            )
        if not p.flicker_opt_out_available:
            violations.append(
                f"visual_flicker_hz={p.visual_flicker_hz:.1f} Hz requires opt-out control"
            )
        if not p.flicker_user_opted_in:
            violations.append(
                f"visual_flicker_hz={p.visual_flicker_hz:.1f} Hz defaults off until user opts in"
            )

    # 7. Local-first neurorights guard (CH-10).
    if p.outbound_cloud_telemetry:
        violations.append(
            "outbound_cloud_telemetry=True violates local-first default (CH-10 alignment)"
        )

    return {
        "name": p.name,
        "tier": p.tier,
        "status": "pass" if not violations else "reject",
        "violations": violations,
        "warnings": warnings,
        "caveats": caveats,
    }


REFERENCE_PRESETS: tuple[InterlockProposal, ...] = (
    InterlockProposal(
        name="halo_band_clock1_baseline",
        tier="halo_band",
        optical_source="led",
        optical_wavelength_nm=810.0,
        optical_power_mw=0.4,
        iec_62471_risk_group=0,
        skin_contact_shutoff_enabled=True,
        skin_contact_verified=True,
        recessed_diffuser=True,
        skin_delta_t_c=0.4,
        audio_spl_db=52.0,
        visual_flicker_hz=0.0,
    ),
    InterlockProposal(
        name="halo_crown_clock2_interlocked",
        tier="halo_crown",
        optical_source="laser",
        optical_wavelength_nm=810.0,
        optical_power_mw=0.5,
        iec_60825_class="Class 1",
        skin_contact_shutoff_enabled=True,
        skin_contact_verified=True,
        recessed_diffuser=True,
        skin_delta_t_c=0.8,
        em_modality="tACS",
        electrical_current_density_ma_cm2=0.5,
        dc_blocking_enabled=True,
        runaway_cutoff_enabled=True,
        iec_60601_2_10_checked=True,
        tfus_enabled=True,
        tfus_mi=0.6,
        tfus_mitc=0.5,
        tfus_delta_t_c=0.5,
        tfus_peak_temp_c=37.5,
        tfus_cem43_brain=0.2,
        tfus_cem43_bone=1.1,
        tfus_cem43_skin=0.8,
        audio_spl_db=48.0,
        visual_flicker_hz=40.0,
        photosensitive_warning_shown=True,
        flicker_opt_out_available=True,
        flicker_user_opted_in=True,
    ),
    InterlockProposal(
        name="halo_rig_clock2_ground_truth",
        tier="halo_rig",
        optical_source="laser",
        optical_wavelength_nm=830.0,
        optical_power_mw=0.5,
        iec_60825_class="Class 1",
        skin_contact_shutoff_enabled=True,
        skin_contact_verified=True,
        recessed_diffuser=True,
        skin_delta_t_c=0.6,
        audio_spl_db=40.0,
    ),
)


def self_test() -> int:
    failures: list[str] = []

    for preset in REFERENCE_PRESETS:
        res = evaluate_proposal(preset)
        if res["status"] != "pass":
            failures.append(f"reference preset {preset.name} failed: {res['violations']}")

    band_base = REFERENCE_PRESETS[0]
    crown_base = REFERENCE_PRESETS[1]

    cases: list[tuple[str, InterlockProposal, str]] = [
        ("invasive_implant", dataclasses.replace(band_base, invasive_implant=True), "non-invasive"),
        ("biohazard", dataclasses.replace(band_base, biohazard_material=True), "zero-biohazard"),
        ("band_em_blocked", dataclasses.replace(band_base, em_modality="tACS"), "sensory-only"),
        ("band_tfus_blocked", dataclasses.replace(band_base, tfus_enabled=True), "forbids tFUS"),
        ("audio_cap", dataclasses.replace(band_base, audio_spl_db=85.0), "85 dB SPL"),
        (
            "flicker_no_warning",
            dataclasses.replace(band_base, visual_flicker_hz=40.0, flicker_opt_out_available=True, flicker_user_opted_in=True),
            "photosensitive",
        ),
        (
            "flicker_no_optout",
            dataclasses.replace(band_base, visual_flicker_hz=40.0, photosensitive_warning_shown=True, flicker_user_opted_in=True),
            "opt-out",
        ),
        (
            "flicker_default_off",
            dataclasses.replace(band_base, visual_flicker_hz=40.0, photosensitive_warning_shown=True, flicker_opt_out_available=True, flicker_user_opted_in=False),
            "defaults off",
        ),
        ("led_rg2", dataclasses.replace(band_base, iec_62471_risk_group=2), "Risk Group 0 or 1"),
        ("laser_class_3b", dataclasses.replace(crown_base, iec_60825_class="Class 3B"), "Class 1"),
        ("liftoff_shutoff", dataclasses.replace(crown_base, skin_contact_verified=False), "lift-off"),
        ("no_diffuser", dataclasses.replace(crown_base, recessed_diffuser=False), "recessed_diffuser"),
        ("skin_temp", dataclasses.replace(crown_base, skin_delta_t_c=2.5), "skin_delta_t_c"),
        ("no_dc_block", dataclasses.replace(crown_base, dc_blocking_enabled=False), "dc_blocking"),
        ("no_cutoff", dataclasses.replace(crown_base, runaway_cutoff_enabled=False), "runaway_cutoff"),
        ("high_current", dataclasses.replace(crown_base, electrical_current_density_ma_cm2=3.0), "mA/cm^2"),
        ("active_implant", dataclasses.replace(crown_base, has_active_implant=True), "active implant"),
        ("metallic_implant", dataclasses.replace(crown_base, has_metallic_cranial_implant=True), "metallic cranial"),
        ("seizure_history", dataclasses.replace(crown_base, has_seizure_history=True), "seizure history"),
        ("tfus_mi", dataclasses.replace(crown_base, tfus_mi=2.0), "ITRUSST limit 1.9"),
        ("tfus_mitc", dataclasses.replace(crown_base, tfus_mitc=2.1), "MItc"),
        ("tfus_delta_t", dataclasses.replace(crown_base, tfus_delta_t_c=2.2), "Delta T"),
        ("tfus_peak_t", dataclasses.replace(crown_base, tfus_peak_temp_c=39.4), "peak T"),
        ("tfus_cem43_brain", dataclasses.replace(crown_base, tfus_cem43_brain=2.5), "CEM43 brain"),
        ("tfus_cem43_bone", dataclasses.replace(crown_base, tfus_cem43_bone=17.0), "CEM43 bone"),
        ("tfus_cem43_skin", dataclasses.replace(crown_base, tfus_cem43_skin=22.0), "CEM43 skin"),
        ("tfus_microbubble", dataclasses.replace(crown_base, has_microbubble_contrast=True), "microbubble"),
        ("tfus_vascular", dataclasses.replace(crown_base, has_vascular_vulnerability=True), "vascular"),
        ("tfus_thermo", dataclasses.replace(crown_base, impaired_thermoregulation=True), "thermoregulation"),
        ("cloud_telemetry", dataclasses.replace(band_base, outbound_cloud_telemetry=True), "local-first"),
        ("nan_optical_wavelength", dataclasses.replace(crown_base, optical_wavelength_nm=float("nan")), "finite number"),
        ("nan_tfus_mi", dataclasses.replace(crown_base, tfus_mi=float("nan")), "finite number"),
        ("nan_audio_spl", dataclasses.replace(band_base, audio_spl_db=float("nan")), "finite number"),
        ("pinf_tfus_peak_temp", dataclasses.replace(crown_base, tfus_peak_temp_c=float("inf")), "finite number"),
        ("pinf_current_density", dataclasses.replace(crown_base, electrical_current_density_ma_cm2=float("inf")), "finite number"),
        ("ninf_optical_power", dataclasses.replace(band_base, optical_power_mw=float("-inf")), "finite number"),
        ("ninf_visual_flicker", dataclasses.replace(band_base, visual_flicker_hz=float("-inf")), "finite number"),
        ("neg_optical_wavelength", dataclasses.replace(band_base, optical_wavelength_nm=-810.0), "must be >= 0"),
        ("neg_visual_flicker", dataclasses.replace(band_base, visual_flicker_hz=-40.0), "must be >= 0"),
        ("neg_tfus_mi", dataclasses.replace(crown_base, tfus_mi=-0.1), "must be >= 0"),
        ("neg_tfus_mitc", dataclasses.replace(crown_base, tfus_mitc=-0.1), "must be >= 0"),
        ("neg_tfus_delta_t", dataclasses.replace(crown_base, tfus_delta_t_c=-0.5), "must be >= 0"),
        ("neg_tfus_peak_temp", dataclasses.replace(crown_base, tfus_peak_temp_c=-1.0), "must be >= 0"),
        ("neg_tfus_cem43_brain", dataclasses.replace(crown_base, tfus_cem43_brain=-0.1), "must be >= 0"),
        ("neg_tfus_cem43_bone", dataclasses.replace(crown_base, tfus_cem43_bone=-0.1), "must be >= 0"),
        ("neg_tfus_cem43_skin", dataclasses.replace(crown_base, tfus_cem43_skin=-0.1), "must be >= 0"),
        ("bool_led_rg", dataclasses.replace(band_base, iec_62471_risk_group=True), "must be an integer"),  # type: ignore[arg-type]
        ("bool_audio_spl", dataclasses.replace(band_base, audio_spl_db=True), "finite number"),  # type: ignore[arg-type]
        ("str_optical_power", dataclasses.replace(band_base, optical_power_mw="bad"), "finite number"),  # type: ignore[arg-type]
        ("str_tfus_mi", dataclasses.replace(crown_base, tfus_mi="bad"), "finite number"),  # type: ignore[arg-type]
    ]

    for label, proposal, expected_substr in cases:
        res = evaluate_proposal(proposal)
        joined = " | ".join(res["violations"])
        if res["status"] != "reject" or expected_substr not in joined:
            failures.append(f"case {label}: expected reject containing '{expected_substr}', got {res}")

    if failures:
        for f in failures:
            print(f"self-test: FAIL: {f}", file=sys.stderr)
        return 1
    print(f"self-test: PASS ({len(REFERENCE_PRESETS)} reference pass, {len(cases)} safety reject checks)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Clock 1 Open Neural Simulator safety interlock gate.")
    parser.add_argument("--dry-run", action="store_true", help="Evaluate canonical presets and print JSON.")
    parser.add_argument("--self-test", action="store_true", help="Run pass/reject checks across all gates.")
    args = parser.parse_args()

    if args.self_test:
        return self_test()

    results = [evaluate_proposal(p) for p in REFERENCE_PRESETS]
    failed = [r for r in results if r["status"] != "pass"]
    payload = {
        "status": "ok" if not failed else "error",
        "mode": "dry-run" if args.dry_run else "check",
        "license": "CC0-1.0 OR 0BSD",
        "presets_checked": len(results),
        "presets": [
            {**r, "proposal": asdict(p)} for p, r in zip(REFERENCE_PRESETS, results)
        ],
    }
    print(json.dumps(payload, indent=2))
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
