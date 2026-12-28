# CH-07: Rig-to-Band Multimodal Model Distillation

## Problem Statement

Sparse everyday wearables (Halo Band) capture far less spatial information than lab systems (Halo Rig OPM-MEG + HD-DOT). Training reliable decoders directly on sparse noisy data fails to generalize across users.

## Current State

Open standards (`BIDS`), biophysical whole-brain twins (`The Virtual Brain / TVB`), and self-supervised EEG foundation models (`LaBraM`, `CBraMod`) operate today (Clock 1). Cross-modal OPM-MEG + HD-DOT to dry-EEG/fNIRS distillation remains early research (Clock 2).

## Target Goal

Build an open, local-first training and distillation recipe where high-channel synthetic and BIDS-compliant Halo Rig data trains compact decoders deployable on Halo Band and Halo Crown with zero cloud neural telemetry.

## How to Contribute

- Define `BIDS` synthetic export schemas and `TVB` adapter interfaces on [Project Board #68](https://github.com/orgs/Colorado-Startups/projects/68).
- Help smoke-test pinned `mne` cloud CI exports ([Issue #14](https://github.com/Colorado-Startups/neural-halo/issues/14)).
