# Grand Challenges (`CH-01` to `CH-10`)

Ten open safety, ergonomics, physics, distillation, validation, and neurorights walls across Halo Band, Halo Crown, Halo Rig, and the Open Neural Simulator.

```mermaid
flowchart LR
  CH01["CH-01<br/>Safety Interlocks"] --> CH05["CH-05<br/>Acoustic Aberration"]
  CH01 --> CH08["CH-08<br/>Phase Locking"]
  CH02["CH-02<br/>Ergonomics S/M/L"] --> CH06["CH-06<br/>Dry Sensor Coupling"]
  CH03["CH-03<br/>Magnetic Nulling"] --> CH07["CH-07<br/>Rig-to-Band Distill"]
  CH04["CH-04<br/>Optical Scattering"] --> CH07
  CH06 --> CH07
  CH07 --> CH09["CH-09<br/>Blind Benchmarks"]
  CH08 --> CH09
  CH10["CH-10<br/>Neurorights Vault"] --> CH07
```

| ID | Challenge | Clock | Primary Form Factors |
| --- | --- | --- | --- |
| [`CH-01`](CH-01_hardware_safety_interlocks.md) | Hard hardware safety interlocks and zero-surgery boundary | Clock 1 to 3 | All |
| [`CH-02`](CH-02_ergonomics_anthropometry.md) | Head-worn ergonomics and S/M/L anthropometric comfort | Clock 1 to 2 | Band, Crown, Rig |
| [`CH-03`](CH-03_ambient_magnetic_cancellation.md) | Ambient magnetic-field cancellation (OPM-MEG) | Clock 2 to 3 | Rig, Crown |
| [`CH-04`](CH-04_skull_optical_scattering.md) | Skull-scattering optical physics (TD-fNIRS, HD-DOT, SCOS) | Clock 1 to 3 | Band, Crown, Rig |
| [`CH-05`](CH-05_acoustic_skull_aberration.md) | Acoustic skull aberration (tFUS) and TI E-field targeting | Clock 2 to 3 | Crown, Rig |
| [`CH-06`](CH-06_dry_sensor_hair_coupling.md) | Dry EEG and hair-penetrating optical comb coupling | Clock 1 to 2 | Band, Crown |
| [`CH-07`](CH-07_rig_to_band_distillation.md) | Rig-to-Band multimodal model distillation | Clock 2 to 3 | All |
| [`CH-08`](CH-08_closed_loop_phase_locking.md) | Millisecond closed-loop oscillation phase locking | Clock 1 to 2 | Band, Crown |
| [`CH-09`](CH-09_cognitive_benchmark_validation.md) | Reproducible double-blind cognitive benchmark validation | Clock 1 to 3 | All |
| [`CH-10`](CH-10_cryptographic_neurorights.md) | Local-first cryptographic neurorights and HB24-1058 alignment | Clock 1 to 3 | All |
