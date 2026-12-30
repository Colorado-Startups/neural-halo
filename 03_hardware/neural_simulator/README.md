# Open Neural Simulator: Safety Interlock Gate

Clock 1 deterministic safety threshold validator for Neural Halo (`CC0 1.0 OR 0BSD`, stdlib-only, zero `AGPL-3.0` code).

> **Research & Educational Concept Only.** This script screens synthetic simulation parameters against published standards and consensus bounds (`CH-01`). It is not medical advice, not FDA-cleared, and not a substitute for certified hardware interlocks or licensed IEC standards tables.

## Standards checked (`CH-01`)

| Domain | Rule in `safety_interlock_sim.py` | Reference |
| --- | --- | --- |
| **Non-invasive boundary** | Rejects surgical implants and biohazard materials across all tiers | Repo core rule |
| **Halo Band modality cap** | Rejects electromagnetic or ultrasound stimulation (`tACS`, `tTIS`, `pEMF`, `tFUS`); sensory feedback only | `CH-01` |
| **Sensory audio** | Strictly below `85 dB SPL` (warns at `>= 75 dB SPL`) | `CH-01`, `CH-08` |
| **Visual flicker (`40 Hz`)** | Inside `1` to `65 Hz` photosensitive epilepsy window: requires warning, opt-out control, and explicit opt-in | `CH-01`, `CH-08` |
| **Optical (`810 nm` / `400` to `1400 nm`)** | Checks declared `IEC 60825-1` Class 1 (laser) or `IEC 62471` RG0/RG1 (LED), recessed diffuser, skin-contact auto-shutoff, and skin `Delta T <= 2 C` | `CH-01`, `CH-04` |
| **Electrical / magnetic (`tACS`, `tTIS`, `pEMF`)** | Checks `IEC 60601-2-10` review, DC-blocking, runaway cutoff, starter current-density screen (`<= 2.0 mA/cm^2` simulation bound), active/metallic implant and seizure flags | `CH-01` |
| **Ultrasound (`tFUS`)** | Checks ITRUSST `MI <= 1.9`, `MItc <= 1.9`, `Delta T <= 2.0 C`, `T <= 39.0 C`, `CEM43 <= 2` brain / `16` bone / `21` skin; rejects microbubble contrast, vascular vulnerability, or impaired thermoregulation | `CH-01`, `CH-05` |
| **Local-first privacy** | Rejects default outbound cloud neural telemetry (`CH-10` technical alignment, not legal certification) | `CH-10` |

## Commands

```bash
python3 03_hardware/neural_simulator/safety_interlock_sim.py --dry-run
python3 03_hardware/neural_simulator/safety_interlock_sim.py --self-test
```

## Copyleft isolation

This implementation is original clean-room Python licensed `CC0 1.0 OR 0BSD`. Zero `AGPL-3.0` code from Openwater Open-Motion (`p-SCOS`) is copied or translated here.
