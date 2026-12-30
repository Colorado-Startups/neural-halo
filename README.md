# Neural Halo

**An open-source community project from Neuron Basin designing a non-invasive optical and quantum brain-body interface across Halo Band, Halo Crown, and Halo Rig.** One shared **Open Neural Simulator** powers all three physical form factors.

> **Research & Educational Concept Only.** Neural Halo is a public-domain open-science and hardware-design repository. It is not medical advice, not FDA-cleared, and not instructions for DIY human neuromodulation. Every mass target (`< 60 g`, `< 250 g`, `0 g`) and multi-year milestone is a community design goal unless attributed to a dated source.

```mermaid
flowchart TB
  SIM["Open Neural Simulator (Shared Clock 1 Engine)<br/>BIDS · BrainFlow · MNE-Python · TVB · MCX / NIRFASTer · SimNIBS · BabelBrain / k-Wave<br/>Safety Gate: IEC 60825-1 / 62471 · IEC 60601-2-10 · ITRUSST · HB24-1058"]
  SIM --> BAND["Halo Band (Everyday · Clock 1)<br/>&lt; 60 g goal · Dry EEG + fNIRS + PPG<br/>Capped acoustic / 40 Hz sensory feedback"]
  SIM --> CROWN["Halo Crown (Deep-Work · Clock 2/3)<br/>&lt; 250 g goal · Full cortical optical array<br/>Interlocked tACS / pEMF / 810 nm PBM / tTIS / tFUS"]
  SIM --> RIG["Halo Rig (Clinic / Lab Ground Truth · Clock 2/3)<br/>0 g counterbalanced gimbal · OPM-MEG + HD-DOT<br/>Distills LaBraM / CBraMod models to Band &amp; Crown"]
```

## Live surfaces

| Surface | Link | What lives there |
| --- | --- | --- |
| **3D Explorer** | [colorado-startups.github.io/neural-halo](https://colorado-startups.github.io/neural-halo/) | Zero-CDN interactive Three.js explorer for Halo Band, Halo Crown, and Halo Rig (`viewer/`, `.github/workflows/pages.yml`) |
| **Project Board** | [Project #68 ("Neural Halo")](https://github.com/orgs/Colorado-Startups/projects/68) | 14 session-sized mini-plans (`Ideas`, `Next`, `Doing`, `Done`, `P0` to `P3`) |
| **Discussions** | [#7 Welcome](https://github.com/Colorado-Startups/neural-halo/discussions/7) · [#8 Form Factors](https://github.com/Colorado-Startups/neural-halo/discussions/8) · [#9 Research Watch](https://github.com/Colorado-Startups/neural-halo/discussions/9) · [#10 Showcase](https://github.com/Colorado-Startups/neural-halo/discussions/10) | Open research, architecture debates, and showcases |
| **Issues** | [Issues #11 to #14](https://github.com/Colorado-Startups/neural-halo/issues) | Bounded bugs, fact checks, and quick fixes (off-board) |
| **Wiki** | [wiki/Home.md](wiki/Home.md) (mirrored to [GitHub Wiki](https://github.com/Colorado-Startups/neural-halo/wiki) after 1-click UI bootstrap) | Visual onboarding, research atlas, and safety guide |
| **Home Region** | [Colorado-Startups/neuron-basin](https://github.com/Colorado-Startups/neuron-basin) | Neuron Basin ([`neuron-basin.coloradostartups.org`](https://neuron-basin.coloradostartups.org)) |

## Strategy: Rig-to-Band Distillation Ladder (Option A)

1. **Step 1 (Clock 1, 2026 operating today):** Ship the `$0` Open Neural Simulator and deterministic safety linter. Spec the Halo Band with dry EEG, dual-wavelength fNIRS, PPG, and non-electromagnetic sensory-only feedback (capped dB SPL well below `85 dB SPL`; photosensitive epilepsy warning and opt-out for any `40 Hz` visual flicker).
2. **Step 2 (Clock 2, 2026 to 2028 piloting and standing up):** Pair Colorado quantum magnetometry anchors (FieldLine Medical, QuSpin, NIST Boulder, JILA) and global `^4He` OPM / HD-DOT rigs with Halo Crown pods. Pod bays enforce hardware interlocks across tACS, pEMF, `810 nm` `40 Hz` tPBM, and Temporal Interference tTIS.
3. **Step 3 (Clock 3, 2031 to 2046 horizon):** Converge toward unshielded `^4He` OPM and solid-state NV-diamond sensors, miniaturized whole-head holographic SCOS optics, and skull-corrected closed-loop tFUS with air-gapped neurorights.

## Planning repository structure

| Folder | Contents |
| --- | --- |
| [`00_project_system/`](00_project_system/MASTER_PLAN.md) | Master plan, task lifecycle protocol, and shipped ledger |
| [`01_vision/`](01_vision/three_clock_roadmap.md) | Three-Clock roadmap, architecture spec, dated global research atlas, and sci-fi inspirations |
| [`02_challenges/`](02_challenges/README.md) | Ten Grand Challenges (`CH-01` to `CH-10`) covering safety, ergonomics, physics, distillation, and neurorights |
| [`03_hardware/`](03_hardware/neural_simulator/README.md) | Clock 1 Open Neural Simulator safety interlock gate, parametric `build123d` S/M/L envelopes, and optical/acoustic skull-transport starter |
| [`04_tools/`](04_tools/check_repo_integrity.py) | Vendored `voice_lint.py` and stdlib `check_repo_integrity.py` |
| [`05_3d_vision/`](05_3d_vision/README.md) | Headless Blender procedural scene generator and asset provenance ledger (`provenance.json`) |
| [`viewer/`](viewer/index.html) | Zero-CDN interactive Three.js 3D Explorer deployed via `.github/workflows/pages.yml` |
| [`wiki/`](wiki/Home.md) | Visual wiki Markdown (manual mirror via `.github/workflows/wiki.yml` until GitHub Wiki Home page is initialized) |

## Licensing

Owned prose, specs, CAD, and 3D assets are dedicated to the public domain under **CC0 1.0** (`LICENSE`). Code is dual-licensed **CC0 1.0 OR 0BSD**. Third-party notices and the Openwater `AGPL-3.0` isolation rule live in [LICENSING.md](LICENSING.md).

---

a Colorado Startups project
A joint effort with Colorado Compute
