# Security

| Report | Where |
| --- | --- |
| Preferred | [GitHub private vulnerability reporting](https://github.com/Colorado-Startups/neural-halo/security/advisories/new) |
| Email | info@coloradostartups.org |
| Never | A public issue |

No bounty. Acknowledgement within seven days is the goal.

## Scope

Neural Halo (`Colorado-Startups/neural-halo`) contains public documentation, challenge specifications, parametric hardware and simulation code (`build123d`, `mne`, `k-Wave`, Blender), and a static Three.js 3D explorer. It stores no user neural data, accounts, or backend credentials.

Note: Neural Halo is a **Research & Educational Concept Only**. Do not treat any document or script in this repository as clinical guidance or instructions for DIY human neuromodulation.

## Posture

| Control | Status |
| --- | --- |
| Branch protection | Active rulesets protect `main` (no direct push or force-push; required checks pinned) |
| Required checks | `ci / ci-ok`, `voice-check`, `secret scan`, and `DCO` |
| Secret scanning | GitHub secret scanning, push protection, and `gitleaks 8.30.1` |
| Copyleft isolation | Zero `AGPL-3.0` Openwater source or CAD files copied into this `CC0 1.0 OR 0BSD` repository |
