# Neural Halo

**An open-source community project from Neuron Basin designing a non-invasive optical and quantum brain-body interface across Halo Band, Halo Crown, and Halo Rig form factors, unified by one Open Neural Simulator.**

> **Research & Educational Concept Only.** Neural Halo is a public-domain open-science and hardware-design repository. It is not medical advice, not FDA-cleared, and not instructions for DIY human neuromodulation. Every mass target (`< 60 g`, `< 250 g`, `0 g`) and multi-year milestone below is a community design goal unless attributed to a dated published source.

```mermaid
flowchart TB
  SIM["Open Neural Simulator (Shared Clock 1 Engine)<br/>BIDS · BrainFlow · MNE-Python · TVB · MCX / NIRFASTer · SimNIBS · BabelBrain / k-Wave<br/>Safety Gate: IEC 60825-1 / 62471 · IEC 60601-2-10 · ITRUSST · HB24-1058"]
  SIM --> BAND["Halo Band (Everyday · Clock 1)<br/>&lt; 60 g goal · Dry EEG + fNIRS + PPG<br/>Capped acoustic / 40 Hz sensory feedback"]
  SIM --> CROWN["Halo Crown (Deep-Work · Clock 2/3)<br/>&lt; 250 g goal · Full cortical optical array<br/>Interlocked tACS / pEMF / 810 nm PBM / tTIS / tFUS"]
  SIM --> RIG["Halo Rig (Clinic / Lab Ground Truth · Clock 2/3)<br/>0 g counterbalanced gimbal · OPM-MEG + HD-DOT<br/>Distills LaBraM / CBraMod models to Band &amp; Crown"]
```

## Strategy: Rig-to-Band Distillation Ladder (Option A)

1. **Step 1 (Clock 1, 2026 operating today):** Ship the `$0` Open Neural Simulator, deterministic safety linter, and Halo Band sensing spec (dry EEG, dual-wavelength fNIRS, PPG) paired with non-electromagnetic sensory-only feedback (capped dB SPL well below 85 dB SPL; photosensitive epilepsy warning and opt-out for any 40 Hz visual flicker).
2. **Step 2 (Clock 2, 2026 to 2028 piloting and standing up):** Pair Colorado's room-temperature quantum magnetometry anchors (FieldLine Medical, QuSpin, NIST Boulder, JILA) and global `^4He` OPM / HD-DOT rigs with modular Halo Crown pods (hardware-interlocked tACS, pEMF, 810 nm 40 Hz tPBM, and Temporal Interference tTIS).
3. **Step 3 (Clock 3, 2031 to 2046 horizon):** Converge toward unshielded quantum magnetometry (`^4He` OPM and solid-state NV-diamond), miniaturized whole-head holographic SCOS optics, and skull-corrected closed-loop tFUS with hardware-enforced air-gapped neurorights.

## Three clocks (honesty first)

| Clock | Timeframe | Status | Key anchors and tools |
| --- | --- | --- | --- |
| **Clock 1: Operating today** | `2026` | Open source or operating now | `MNE-Python`, `BrainFlow`, `BIDS`, `MCX`, `NIRFASTer`, `SimNIBS`, `BabelBrain`, `k-Wave`, `TVB`, `build123d`, Blender, Three.js, Openwater Open-Motion `p-SCOS` (reference only, AGPL-3.0), Colorado HB24-1058 |
| **Clock 2: Piloting or standing up** | `2026` to `2028` | Early clinical / research rigs and pilots | FieldLine HEDscan (Boulder), QuSpin QZFM / Neuro-1 (Louisville), Mag4Health `^4He` OPM, Nottingham / Cerca Magnetics, Oxford OHBA, Gowerlabs LUMO HD-DOT, Kernel Flow2 / Flow 2e, EPFL/Imperial tTIS, Elemind / Jan Born SWS |
| **Clock 3: Horizon vision** | `2031` to `2046` | Open physics, ergonomics, and safety challenges | Digital-twin closed-loop Crown, unshielded NV-diamond / `^4He` OPM Crown, whole-head holographic SCOS, sovereign Mentat-grade everyday cognitive companion |

## Regional identity and community surfaces

Neural Halo is the flagship open-source project of **Neuron Basin** (spanning Fitzsimons Innovation Community and CU Anschutz Medical Campus in Aurora west toward central Denver). Repository: [`Colorado-Startups/neuron-basin`](https://github.com/Colorado-Startups/neuron-basin) (formerly `genome-basin`; `genomebasin.co` remains active until the separate Brand/Website cutover PR lands).

| Surface | Status | Link |
| --- | --- | --- |
| **Repository** | Live | [Colorado-Startups/neural-halo](https://github.com/Colorado-Startups/neural-halo) |
| **Project Board** | Provisioning | Linked after initial board setup |
| **Discussions** | Enabled | [Discussions](https://github.com/Colorado-Startups/neural-halo/discussions) |
| **Issues** | Enabled | [Issues](https://github.com/Colorado-Startups/neural-halo/issues) (bounded bugs, fact checks, quick fixes) |
| **Wiki** | Provisioning | Source in `wiki/` |

## Licensing

Everything owned by Colorado Startups in this repository is dedicated to the public domain under **CC0 1.0** (`LICENSE`), and code is dual-licensed **CC0 1.0 OR 0BSD**. Third-party exceptions (`voice_lint.py` under Apache 2.0, `CODE_OF_CONDUCT.md` under CC BY-SA 4.0, and vendored Three.js under MIT once added) and the Openwater `AGPL-3.0` isolation rule are documented in [LICENSING.md](LICENSING.md).

---

a Colorado Startups project
A joint effort with Colorado Compute
