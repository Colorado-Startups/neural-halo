# Optics and Acoustics: Skull Transport Starter

Clean-room stdlib parameter-budget starter (`CC0 1.0 OR 0BSD`) for optical skull scattering (`CH-04`) and acoustic skull aberration (`CH-05`). Generates structured JSON configs targeting external open-source solvers (`MCX`, `NIRFASTer`, `BabelBrain`, `k-Wave`, and `SimNIBS`).

> **No fabricated solver outputs.** This script emits input parameter budgets and validation checks only. Run real Monte Carlo photon migration, acoustic wave propagation, and finite-element E-field solves inside the target open-source solvers.

## Scope

- **Optical (`MCX` / `NIRFASTer`):** Dual-wavelength fNIRS (`690`, `830`, `850 nm`) plus `810 nm` tPBM band with short-channel (`8 mm`) and long-channel (`30 mm`) separation targets and `CH-01` retinal-hazard flagging (`400` to `1400 nm`).
- **Acoustic (`BabelBrain` / `k-Wave`):** Starter skull-thickness and incidence-angle parameter sweep metadata with ITRUSST `CH-01` safety gate references (healthy adults, no microbubble contrast agents).
- **Electric-field (`SimNIBS`):** Metadata-only montage placeholders for tACS/tTIS sensitivity modeling (zero human drive waveforms, `IEC 60601-2-10` reference).

## Copyleft isolation

Zero `AGPL-3.0` code from Openwater Open-Motion (`p-SCOS`) is copied or translated here.

## Command

```bash
python3 03_hardware/optics_acoustics/skull_transport_starter.py --dry-run
```
