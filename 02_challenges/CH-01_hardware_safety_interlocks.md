# CH-01: Hard Hardware Safety Interlocks and Zero-Surgery Boundary

## Problem Statement

Non-invasive optical, electrical, magnetic, acoustic, and sensory interfaces still carry real injury risks if misapplied. Without hardware-enforced physical interlocks, firmware bugs could cause retinal burns, skin heating, excessive current, acoustic cavitation, hearing damage, or photosensitive seizures.

## Current State

- **Strictly non-invasive rule:** Zero surgical implants and zero biohazards.
- **Sensory feedback (Halo Band):** Not zero-risk. Acoustic pulses must stay capped well below `85 dB SPL`. Any `40 Hz` visual flicker lies inside the `1` to `65 Hz` photosensitive epilepsy window and requires a clear warning and opt-out.
- **Optical (`690`, `810`, `830`, `850 nm` fNIRS and tPBM):** `810 nm` sits inside the `400` to `1400 nm` retinal hazard zone with a weak blink reflex. Applicable standards are **IEC 60825-1** (Class 1 laser target) and **IEC 62471** (LED Risk Groups 0 to 3). Skin thermal rise is kept under `1` to `2 C`.
- **Electrical and magnetic (`tACS`, `tTIS`, `pEMF`):** Guided by **IEC 60601-2-10** principles (DC-blocking, leakage and runaway current cutoffs). Contraindications include active implants (pacemakers, ICDs, DBS, cochlear implants), metallic cranial implants, and epilepsy or seizure history.
- **Ultrasound (`tFUS`):** **ITRUSST** non-significant-risk consensus limits require `MI` / `MItc <= 1.9` and any one of: `Delta T <= 2 C` (or `T <= 39 C` from `37 C` baseline); `CEM43 <= 2` brain / `16` bone / `21` skin; or duration-specific `TI`. These are expert consensus bounds for healthy adults without microbubble contrast agents, vascular vulnerabilities, or impaired thermoregulation, not regulatory clearance.

## Target Goal

Specify a deterministic safety linter inside the Open Neural Simulator plus mechanically keyed, hardware-interlocked Crown pod bays. Include physical skin-contact auto-shutoff and recessed diffusers for `810 nm` optics, hard analog current/thermal cutoffs, and locked ITRUSST gates for tFUS.

## How to Contribute

- Build the stdlib safety threshold validator tracked on [Project Board #68](https://github.com/orgs/Colorado-Startups/projects/68).
- Verify cited standards and update dates via [Fact Correction Issues](https://github.com/Colorado-Startups/neural-halo/issues/new?template=2-fact-correction.yml).
- Never submit DIY human neuromodulation build instructions.
