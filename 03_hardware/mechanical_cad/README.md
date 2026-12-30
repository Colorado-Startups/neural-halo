# Mechanical CAD: Parametric S/M/L Head Envelopes

Parametric `build123d` geometry starter (`CC0 1.0 OR 0BSD`) defining S/M/L anthropometric envelopes for Halo Band, Halo Crown, and Halo Rig (`CH-02`, `CH-06`).

> **Design goals only.** Mass targets (`< 60 g`, `< 250 g`, `0 g`) and millimeter dimensions are community v0.1 starter envelopes, not validated production tooling or medical-device drawings.

## Form factor envelopes

| Form Factor | On-Head Mass Goal | Clock | Key Mechanical Features |
| --- | --- | --- | --- |
| **Halo Band** | `< 60 g` | Clock 1 | Curved forehead-to-temple band arc, dry EEG comb seats, dual fNIRS pods |
| **Halo Crown** | `< 250 g` | Clock 2 to 3 | Open-frame cortical ring, sagittal bridge, 5 mechanically keyed pod bays |
| **Halo Rig** | `0 g` (counterbalanced) | Clock 2 to 3 | Overhead gimbal suspension ring, twin yoke clearance, OPM-MEG/HD-DOT sensor cradle |

## Commands

Run stdlib validation (CI default, zero external packages):

```bash
python3 03_hardware/mechanical_cad/halo_envelopes.py --dry-run
```

Run STEP/STL export (cloud runner or local `build123d` environment):

```bash
python3 03_hardware/mechanical_cad/halo_envelopes.py --out build/
```
