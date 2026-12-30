# 3D Vision Pipeline & Provenance

This folder tracks procedural concept geometry, GLB export pipelines, and provenance metadata for the three Neural Halo form factors (`Halo Band`, `Halo Crown`, `Halo Rig`).

## Approved open-source community tools

| Tool | Purpose | License Compatibility |
| --- | --- | --- |
| **Blender** (`blender/generate_halo_scenes.py`) | Procedural scenes and GLB exports for `halo_band`, `halo_crown`, `halo_rig` | CC0 1.0 OR 0BSD script; CC0 1.0 outputs |
| **`build123d`** (`03_hardware/mechanical_cad/halo_envelopes.py`) | Parametric S/M/L head-clearance envelopes (STEP/STL) | CC0 1.0 OR 0BSD script; CC0 1.0 outputs |
| **Three.js `0.170.0`** (`viewer/`) | Zero-CDN interactive browser 3D explorer on GitHub Pages | MIT vendored (`LICENSES/MIT-threejs.txt`) |

## Note on Meshy Pro

Colorado Startups maintains a Meshy Pro subscription for brand artwork (`Colorado-Startups/brand` `art/LICENSES.md`). Per Meshy ToS 2.6 ("Brand art only"), required FIBO 2.0 input rules, and pending training opt-out confirmation, this repository uses **100% open procedural tooling (`Blender`, `build123d`, `Three.js`)** for v1 (`$0` extra spend). Any future Meshy exploration waits for explicit ToS scope confirmation and completed opt-out verification.

## Provenance rule

Every new 3D, CAD, or simulation asset must be logged in `05_3d_vision/provenance.json` with `asset`, `tool`, `license`, `ai_generated`, and `source_notes`. `04_tools/check_repo_integrity.py` validates this schema in CI.
