# Neural Halo Architecture

**Three modular physical form factors powered by one shared Open Neural Simulator (Option A: Rig-to-Band Distillation Ladder).**

> **Research & Educational Concept Only.** All masses, power envelopes, and latency targets below are community design goals, not shipping medical devices.

```mermaid
flowchart TB
  subgraph SIM["Shared Open Neural Simulator (Clock 1)"]
    SIG["BIDS · BrainFlow · MNE-Python · TVB"]
    PHY["MCX / NIRFASTer Optics · SimNIBS E-Field · BabelBrain / k-Wave Acoustics"]
    SAFE["Safety & Sovereignty Gate<br/>IEC 60825-1 / 62471 · IEC 60601-2-10 · ITRUSST · HB24-1058"]
    SIG --> PHY --> SAFE
  end

  RIG["Halo Rig (0 g counterbalanced goal)<br/>OPM-MEG + HD-DOT ground truth"]
  CROWN["Halo Crown (< 250 g goal)<br/>Full optical array + interlocked pods"]
  BAND["Halo Band (< 60 g goal)<br/>Dry EEG + fNIRS + PPG + sensory feedback"]

  SIM --> RIG
  SIM --> CROWN
  SIM --> BAND
  RIG -->|"Distills LaBraM / CBraMod<br/>local encoders"| CROWN
  RIG -->|"Distills sparse<br/>wearable decoders"| BAND
```

## Three physical form factors

| Form Factor | On-Head Mass (Goal) | Primary Modality Stack | Role in Option A Ladder | Clock |
| --- | --- | --- | --- | --- |
| **Halo Band (Everyday)** | `< 60 g` | Forehead/temple dry EEG, dual-wavelength fNIRS, PPG, non-electromagnetic sensory-only feedback (capped `< 85 dB SPL` acoustic sleep phase locking; optional `40 Hz` flicker with photosensitive epilepsy opt-out), local cryptographic vault | Everyday focus, flow, sleep recovery, and zero-telemetry personal baseline | Clock 1 (`2026`) |
| **Halo Crown (Deep-Work)** | `< 250 g` | S/M/L open-frame cortical TD-fNIRS / HD-DOT + dry EEG + mechanically keyed, hardware-interlocked modular pod bay (synchronized tACS/pEMF, `810 nm` `40 Hz` tPBM, Temporal Interference tTIS, gated ITRUSST tFUS) | Accelerated learning, memory consolidation, and neuroplasticity studio | Clock 2 to 3 (`2026` to `2036`) |
| **Halo Rig (Clinic / Lab Ground Truth)** | `0 g` (counterbalanced gimbal) | Room-temperature quantum OPM-MEG magnetometers (alkali or `^4He` OPMs with active matrix-coil nulling) + high-density optical/acoustic calibration | Ground-truth trainer distilling compact open foundation models (`LaBraM`/`CBraMod` + `TVB`) to Band and Crown | Clock 2 to 3 (`2026` to `2046`) |

## Shared Open Neural Simulator

Every physical tier connects to one open software layer so contributors worldwide can work at `$0` cost without clinical hardware:

1. **Standardized data contract:** `BIDS` format for synthetic and open-access EEG, MEG, and fNIRS recordings processed through `MNE-Python` and `BrainFlow`.
2. **Whole-brain digital twins:** `The Virtual Brain (TVB)` forward models pairing individual connectomes with synthetic sensor observables.
3. **Physics-based targeting:** `MCX` and `NIRFASTer` for scalp/skull/CSF photon migration, `SimNIBS` for tTIS/tACS electric fields, and `BabelBrain`/`k-Wave` for acoustic skull aberration.
4. **Deterministic safety interlock engine:** Pre-validates optical (`IEC 60825-1`, `IEC 62471`), electrical (`IEC 60601-2-10`), acoustic (`ITRUSST`), and sensory (`< 85 dB SPL` cap, epilepsy opt-out) bounds before any preset is accepted.

## Visual palette and WCAG 2.2 accessibility

| Token | Hex | Usage and Verified Contrast |
| --- | --- | --- |
| **Ground** | `#F6F7FB` | Bright sunlit Colorado viewport and page canvas |
| **Navy floor** | `#001970` | Darkest ink anywhere (zero pure black `#000`, `#000000`, `rgb(0,0,0)`, `black`, `#131A33`) |
| **Deep Cyan-Teal** | `#006B72` | Light-ground text, links, and UI icons (`6.28:1` on white, `5.86:1` on `#F6F7FB`; never `#001970` text on `#006B72`) |
| **Prism Cyan** | `#14DFE0` | Strictly reserved for `#001970`-backed chips, outlines, and 3D glowing pathways (`9.22:1` AAA on navy; fails WCAG 1.4.11 bare on light grounds) |
| **Alpenglow Deep** | `#C43C1C` | Optical / warning text accent (`4.89:1` on `#F6F7FB`) |
| **Violet Deep** | `#5636D6` | Quantum / neural text accent (`6.78:1` on `#F6F7FB`) |
| **Gold Deep** | `#8A6212` | Safety / ergonomic text accent (`5.11:1` on `#F6F7FB`) |

## Required hardware safety layers (`CH-01`)

- **Physical pod keying:** Only compatible, single-modality pods lock into Halo Crown bays.
- **Skin-contact optical auto-shutoff:** Recessed diffusers and hardware interlocks stop `810 nm` emission instantly on lift-off to protect the retina (`400` to `1400 nm` hazard zone).
- **Electrical/magnetic protection:** DC-blocking capacitors, hardware runaway current cutoffs, and mandatory screening for active implants (pacemakers, ICDs, DBS, cochlear implants), metallic cranial implants, and seizure history.
- **Ultrasound gate:** Low-intensity tFUS remains locked behind ITRUSST bounds (`MI`/`MItc <= 1.9`, `Delta T <= 2 C` / `T <= 39 C`, `CEM43 <= 2` brain / `16` bone / `21` skin) for healthy adults without microbubble contrast agents.
