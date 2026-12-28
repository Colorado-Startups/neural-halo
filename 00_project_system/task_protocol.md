# Task Protocol

Four-step lifecycle for every Neural Halo change.

```mermaid
flowchart LR
  P1["1 · Plan<br/>Card on Board #68 or off-board Issue"] --> P2["2 · Build<br/>Branch off main + commit -s"]
  P2 --> P3["3 · Verify<br/>voice_lint · integrity · CI · SHA review"]
  P3 --> P4["4 · Ship<br/>Squash merge + update tasks.md / Board #68"]
```

| Phase | Required actions |
| --- | --- |
| **1 · Plan** | Feature or improvement mini-plans go on [Project Board #68](https://github.com/orgs/Colorado-Startups/projects/68) (`Ideas`, `Next`, `Doing`, `Done`, `P0` to `P3`). Bugs, fact checks, and quick fixes go to GitHub Issues off-board. |
| **2 · Build** | Branch off `origin/main`. Keep heavy `build123d`, `mne`, `k-Wave`, and Blender jobs in `.github/cloud-test.json`. Sign off every commit (`git commit -s`). |
| **3 · Verify** | Run `voice_lint.py`, `check_repo_integrity.py`, and hook self-tests. Confirm Three-Clock separation, safety standards, `AGPL-3.0` isolation, `#001970` navy floor, and required two-line footer. Pass CI plus 1 fresh independent AI review at pinned head SHA. |
| **4 · Ship** | Squash merge with `--match-head-commit <sha>`. Move Board `#68` cards or close Issues, and add a dated row to [`tasks.md`](tasks.md). |
