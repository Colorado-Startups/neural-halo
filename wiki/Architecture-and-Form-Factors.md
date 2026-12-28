# Architecture and Form Factors

Neural Halo follows **Option A: Rig-to-Band Distillation Ladder** across three physical tiers powered by one shared **Open Neural Simulator**.

| Form Factor | Mass Goal | Clock | Modalities |
| --- | --- | --- | --- |
| **Halo Band** | `< 60 g` | Clock 1 (`2026`) | Dry EEG, dual-wavelength fNIRS, PPG, non-electromagnetic sensory-only feedback (`< 85 dB SPL` cap; `40 Hz` visual epilepsy opt-out) |
| **Halo Crown** | `< 250 g` | Clock 2 to 3 | S/M/L cortical TD-fNIRS / HD-DOT, dry EEG, interlocked pods (tACS/pEMF, `810 nm` `40 Hz` tPBM, tTIS, gated ITRUSST tFUS) |
| **Halo Rig** | `0 g` (counterbalanced) | Clock 2 to 3 | Room-temp OPM-MEG + HD-DOT ground truth distilling local `LaBraM`/`CBraMod` models to Band and Crown |

Canonical source: [`01_vision/architecture.md`](https://github.com/Colorado-Startups/neural-halo/blob/main/01_vision/architecture.md) and [`01_vision/three_clock_roadmap.md`](https://github.com/Colorado-Startups/neural-halo/blob/main/01_vision/three_clock_roadmap.md).
