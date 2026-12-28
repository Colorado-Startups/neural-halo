# CH-05: Acoustic Skull Aberration and Deep Targeting

## Problem Statement

Human skull bone varies dramatically in thickness, density, and acoustic impedance. Uncorrected ultrasound beams defocus or heat bone, and flat electrical montages blur deep subcortical targets.

## Current State

Stanford (Kim Butts Pauly), Attune Neurosciences, BrainSonix, Nudge, and Forest/Arbor develop phased-array tFUS and fUSI with CT/MRI-informed planning. EPFL (Friedhelm Hummel) and Imperial (Nir Grossman) advance Temporal Interference (tTIS) human trials targeting hippocampus and striatum. Open-source `k-Wave`, `BabelBrain`, and `SimNIBS` run today.

## Target Goal

Create CI-safe analytical sensitivity models and `BabelBrain` / `k-Wave` / `SimNIBS` config starters that estimate focal shifts across skull variance and enforce ITRUSST (`CH-01`) and IEC 60601-2-10 bounds.

## How to Contribute

- Contribute synthetic head-layer parameter sweeps and config validators (no patient CT/MRI data, no hardware drive waveforms).
- Track peer-reviewed tFUS and tTIS human trials in [Discussion #9](https://github.com/Colorado-Startups/neural-halo/discussions/9).
