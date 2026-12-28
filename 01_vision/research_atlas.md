# Global Research Atlas

Dated tracker of real-world institutions, breakthroughs, laws, and open-source tools informing Neural Halo (compiled and checked `2026-12-27`). Flag stale entries with a [Fact Correction Issue](https://github.com/Colorado-Startups/neural-halo/issues/new?template=2-fact-correction.yml).

## Neuron Basin and Colorado Front Range

| Institution / Policy | Verified Focus (`2026-12-27`) | Clock | Role in Neural Halo | Primary Source |
| --- | --- | --- | --- | --- |
| **CU Anschutz Medical Campus & UCHealth (NII)** | Department of Neurosurgery **Neuroscience Innovation Initiative (NII)** spans neural engineering and human-device interfaces; April 2026 performed Colorado's first implanted BCI surgery (Caltech/USC/Blackrock consortium). Cited strictly as clinical neuroengineering context contrasting with Neural Halo's zero-surgery mission | Clock 1/2 (clinical context) | Regional neuroscience anchor and neurorehabilitation context | [cuanschutz.edu](https://www.cuanschutz.edu/about) |
| **Fitzsimons Innovation Community (Aurora)** | 184-acre health and life sciences campus adjacent to CU Anschutz | Clock 1 | Startup, lab, and hardware translation hub | [fitzsimonsinnovation.com](https://www.fitzsimonsinnovation.com) |
| **CU Innovations & Children's Hospital Colorado** | Tech transfer office and flagship pediatric research hospital on the Anschutz campus | Clock 1 | Translation pathways and pediatric non-invasive research context | [innovations.cuanschutz.edu](https://innovations.cuanschutz.edu), [childrenscolorado.org](https://www.childrenscolorado.org/about/) |
| **NIST Boulder & JILA** | Foundational MEMS chip-scale optically pumped magnetometers (OPMs, including Svenja Knappe and John Kitching work) replacing cryogenic SQUIDs | Clock 1 | Scientific origin of room-temperature Halo Rig MEG (`CH-03`) | [nist.gov](https://www.nist.gov/pml) |
| **FieldLine Medical (Boulder, CO)** | Turn-key **HEDscan** wearable OPM-MEG platform (control electronics up to 512 channels; smart helmets up to 144 OPMs / 288 independent channels; `+/-150 nT` dynamic range; active panel coil compensation) | Clock 2 | Front Range reference architecture for Halo Rig OPM-MEG and active shielding | [fieldlinemedical.com](https://www.fieldlinemedical.com) |
| **QuSpin Inc. (Louisville, CO)** | Miniature zero-field atomic magnetometers (QZFM series) and integrated Neuro-1 OPM-MEG systems used worldwide | Clock 1/2 | Commercial OPM sensor benchmark for Halo Rig (`CH-03`) | [quspin.com](https://quspin.com) |
| **CU Boulder ICS, Mines & CSU** | CU Boulder Institute of Cognitive Science (Intermountain Neuroimaging Consortium), Colorado School of Mines quantitative bioengineering, CSU EEG BCI Laboratory | Clock 1 | Regional academic talent, cognitive benchmarks (`CH-09`), and signal processing | [colorado.edu/ics](https://www.colorado.edu/ics), [colostate.edu](https://www.colostate.edu) |
| **Colorado HB24-1058 (Neurorights Law)** | Signed **April 17, 2024**; effective **August 7, 2024**. Amends the Colorado Privacy Act to classify neural data and biological data (used for identification) as sensitive data. Enforced by CO AG and DAs | Clock 1 | Baseline for `CH-10` architectural alignment (non-legal) | [leg.colorado.gov](https://leg.colorado.gov/bills/hb24-1058) |

## Global quantum, optical, ultrasound, and neuromodulation leaders

| Institution / Company | Verified Focus (`2026-12-27`) | Clock | Role in Neural Halo | Primary Source |
| --- | --- | --- | --- | --- |
| **University of Nottingham (Matthew Brookes) & Cerca Magnetics** | Wearable OPM-MEG helmets and matrix-coil active shielding canceling ambient geomagnetic fields for moving-subject scans | Clock 2 | Blueprint for Halo Rig active nulling (`CH-03`) | [cercamagnetics.com](https://www.cercamagnetics.com) |
| **University of Oxford (OHBA)** | Wearable OPM-MEG scanner and open OPM-FLUX analysis toolkit | Clock 2 | Standardized OPM analysis pipeline | [ox.ac.uk](https://www.ox.ac.uk) |
| **Mag4Health (Grenoble)** | Metastable **helium-4 (`^4He`) OPMs**: room-temperature operation (`~10 mW` dissipation, no heavy insulation), `+/-200 nT` dynamic range | Clock 2 | Key candidate for low-heat Crown-adjacent quantum sensing (`CH-03`) | [brainbox-neuro.com](https://brainbox-neuro.com) |
| **NV-Diamond Quantum Magnetometry** | Solid-state nitrogen-vacancy diamond sensors operating at room temperature without alkali vapor heating | Clock 3 | 10 to 20 year unshielded Crown sensing horizon (`CH-03`) | [nist.gov](https://www.nist.gov) |
| **Gowerlabs (LUMO HD-DOT)** | Lightweight fiberless wearable high-density diffuse optical tomography bridging fNIRS and fMRI resolution | Clock 2 | Whole-head optical array reference for Halo Crown (`CH-04`) | [gowerlabs.co.uk](https://www.gowerlabs.co.uk) |
| **Boston University Neurophotonics (David Boas) & Meta Reality Labs** | Speckle Contrast Optical Spectroscopy (SCOS) and interferometric fNIRS for higher-SNR cerebral blood flow | Clock 2 | Next-gen optical blood-flow sensing (`CH-04`) | [bu.edu/neurophotonics](https://www.bu.edu/neurophotonics/) |
| **Kernel (Flow2 & Flow 2e)** | Wearable Time-Domain fNIRS (picosecond laser pulses) plus integrated EEG; Flow 2e announced for late 2027 | Clock 2 | Validates hybrid TD-fNIRS + EEG reliability for Halo Crown | [kernel.com](https://www.kernel.com) |
| **Openwater** | OSHWA-certified **Open-Motion (`p-SCOS`)** is **Clock 1/2 RUO hardware (`AGPL-3.0`: do NOT copy code or CAD)**. Phase-coherent laser + LIFU holographic whole-head imaging belongs in Clock 3 | Clock 1/2 (ref only) & Clock 3 | Scientific inspiration only; strict `AGPL-3.0` isolation in `LICENSING.md` | [openwater.health](https://www.openwater.health) |
| **NeuroField** | qEEG + ERP mapping synchronized with multi-modal tACS, tDCS, tRNS, pEMF, PBM, and tVNS | Clock 1/2 | Reference for Halo Crown synchronized multi-modal pod orchestration | [neurofield.com](https://neurofield.com) |
| **Attune Neurosciences, BrainSonix, Nudge & Forest / Arbor Neuroscience** | Low-intensity focused ultrasound (Attune ATTN201, BrainSonix BX Pulsar 1002, Nudge deep-brain roadmap, Forest 1 / Arbor wearable fUSI) | Clock 2/3 | tFUS deep-targeting and functional ultrasound roadmap (`CH-05`) | [attuneneuro.com](https://www.attuneneuro.com), [brainsonix.com](https://www.brainsonix.com), [nudge.com](https://www.nudge.com), [arborneuroscience.org](https://www.arborneuroscience.org) |
| **EPFL Neuro-X (Friedhelm Hummel) & Imperial (Nir Grossman)** | Transcranial Temporal Interference Stimulation (tTIS) targeting hippocampus and striatum in human trials (e.g., NIMBUS) | Clock 2 | Non-invasive deep-brain electrical targeting (`CH-05`) | [epfl.ch](https://www.epfl.ch) |
| **MIT Picower (Li-Huei Tsai), Cognito Therapeutics & MIT McGovern (Ed Boyden) / Media Lab** | `40 Hz` sensory gamma entrainment (GENUS; Cognito Spectris HOPE Phase 3 mild-subgroup findings); high-speed voltage imaging and wearable neurotech | Clock 1/2 | Sensory entrainment and cognitive-state decoding (`CH-08`) | [mit.edu](https://news.mit.edu) |
| **Vielight** | `810 nm` near-infrared transcranial-intranasal photobiomodulation pulsed at `40 Hz` | Clock 1/2 | Optical modulation reference requiring IEC 60825-1 / 62471 interlocks (`CH-01`) | [vielight.com](https://www.vielight.com) |
| **Jan Born, Northwestern & Elemind** | Closed-loop EEG acoustic phase-locked stimulation for slow-wave sleep memory consolidation and alpha-onset disruption | Clock 1/2 | Sub-20 ms Halo Band sensory-feedback blueprint (`CH-08`) | [elemindtech.com](https://www.elemindtech.com) |
| **Stanford Wu Tsai (Kim Butts Pauly) & Caltech (Mikhail Shapiro)** | Phased-array tFUS skull-aberration optimization; non-invasive functional ultrasound imaging and biomolecular contrast | Clock 2 | Deep acoustic physics and targeting (`CH-05`) | [stanford.edu](https://www.stanford.edu), [caltech.edu](https://www.caltech.edu) |
| **Allen Institute, ETH Zurich & Max Planck** | Open brain cell atlases, neuroengineering/robotics BCIs, cognitive neuroimaging baselines | Clock 1/2 | Ground-truth anatomy and benchmark design (`CH-07`, `CH-09`) | [alleninstitute.org](https://alleninstitute.org), [ethz.ch](https://ethz.ch), [mpg.de](https://www.mpg.de) |

## Open-source toolchain (Clock 1 operating today)

| Layer | Tools |
| --- | --- |
| **Electrophysiology & BCI** | `MNE-Python`, `BrainFlow`, `OpenBCI` (Cyton, Ganglion, Galea), `BIDS`, `Neurosity Crown` (developer reference) |
| **Photon & Acoustic Physics** | `MCX` (Monte Carlo eXtreme), `NIRFASTer`, `k-Wave`, `BabelBrain`, `SimNIBS` |
| **Digital Twins & Foundation Models** | `The Virtual Brain (TVB)`, `LaBraM`, `CBraMod` |
| **CAD, 3D & WebGL** | `build123d`, `FreeCAD`, `Blender`, vendored `Three.js` (`0.170.0`, MIT) |
