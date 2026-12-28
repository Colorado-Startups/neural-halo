# CH-04: Skull-Scattering Optical Physics (TD-fNIRS, HD-DOT, SCOS)

## Problem Statement

Near-infrared photons scatter heavily through scalp, skull, and cerebrospinal fluid before reaching cortex, mixing superficial blood-flow noise with neural signals.

## Current State

Time-domain fNIRS (Kernel Flow2 / Flow 2e), fiberless HD-DOT (Gowerlabs LUMO), and Speckle Contrast Optical Spectroscopy (SCOS; BU Neurophotonics, Meta Reality Labs) improve depth selectivity and SNR. Openwater's Open-Motion (`p-SCOS`) is Clock 1/2 OSHWA hardware (`AGPL-3.0`: reference only, never copy code or CAD). Open solvers `MCX` and `NIRFASTer` operate today.

## Target Goal

Build a clean-room stdlib optical attenuation budget and `MCX` / `NIRFASTer` input generator covering `690`, `810`, `830`, and `850 nm` paths while tracking Clock 3 miniaturized whole-head holographic SCOS.

## How to Contribute

- Contribute `MCX` / `NIRFASTer` config starters (under `CC0 1.0 OR 0BSD`, zero `AGPL-3.0` code) via [Project Board #68](https://github.com/orgs/Colorado-Startups/projects/68).
- Keep ocular and skin safety margins synchronized with `CH-01`.
