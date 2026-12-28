# Neural Halo: Agent Instructions

Canonical guide for AI coding agents and automated contributors working in `Colorado-Startups/neural-halo`. [`CLAUDE.md`](CLAUDE.md) points here.

## Precedence

| Rule | Winner |
| --- | --- |
| House rules | Writing, gates, delegation, keys, and compute spend (`$0` cap) |
| Repo truth | `01_vision/three_clock_roadmap.md` and `LICENSING.md` win over older notes |
| Voice | Zero em dashes and zero spaced or unspaced en dashes everywhere |

## Core rules (non-negotiable)

1. **Zero em dashes and zero en dashes.** Replace with commas, semicolons, periods, parentheses, `to`, or ASCII `-`.
2. **Never invent a figure, institution, status, or quote.** Cite a dated verified source or label the number a goal or horizon target.
3. **Keep the three clocks strictly apart.** Clock 1 (operating today, `2026`), Clock 2 (piloting or standing up, `2026` to `2028`), and Clock 3 (`5`, `10`, and `20` year horizon, `2031` to `2046`) never blur.
4. **Strictly non-invasive and Research/Educational Concept Only.** Zero surgical implants, zero biohazards, zero DIY human neuromodulation instructions, and no medical-device efficacy claims.
5. **Safety standards accuracy (`CH-01`).** Never write "zero-energy-risk" or "zero-risk" for Halo Band sensory feedback; specify non-electromagnetic sensory-only feedback (capped dB SPL well below `85 dB SPL`; photosensitive epilepsy warning and opt-out for any `40 Hz` visual flicker). Always cite IEC 60825-1 (Class 1 laser target) + IEC 62471 (LED Risk Groups 0 to 3) with physical skin-contact auto-shutoff for `810 nm` retinal-hazard optics, IEC 60601-2-10 principles plus active/metallic implant and seizure contraindications for electrical/magnetic pods, and ITRUSST `MI`/`MItc <= 1.9`, `Delta T <= 2 C` / `T <= 39 C`, `CEM43 <= 2` brain / `16` bone / `21` skin (healthy-adult no-microbubble caveat).
6. **Legal accuracy (`CH-10`).** Frame Colorado HB24-1058 (signed April 17, 2024; effective August 7, 2024) as technical and architectural alignment, not legal compliance certification or legal advice.
7. **Copyleft isolation.** Never copy or vendor `AGPL-3.0` code or hardware files from Openwater Open-Motion (`p-SCOS`) into this `CC0 1.0 OR 0BSD` repository.
8. **Palette and WCAG 2.2 AA.** Light sunlit Colorado `#F6F7FB` ground and `#001970` navy ink floor (never `#000`, `#000000`, `#000f`, `rgb(0,0,0)`, `black`, or `#131A33`). On light grounds use Deep Cyan-Teal `#006B72` (never `#001970` text on `#006B72`), Alpenglow Deep `#C43C1C`, Violet Deep `#5636D6`, and Gold Deep `#8A6212`. Reserve Prism `#14DFE0` strictly for `#001970`-backed chips, outlines, and 3D glowing pathways.
9. **Required two-line footer.** Every public landing surface (`README.md`, `wiki/Home.md`, and future `viewer/index.html`) ends with `a Colorado Startups project` followed by `A joint effort with Colorado Compute`.
10. **Cloud-first compute and `$0` spend.** Keep heavy `build123d`, `mne`, `k-Wave`, and Blender jobs off local laptops; wire them into `.github/cloud-test.json`. Spend `$0` across all lanes (no paid Meshy credits).

## Work tracking split

| Item | Where it lives | Content rule |
| --- | --- | --- |
| **Features and improvements** | Org Project Board `"Neural Halo"` (`Ideas`, `Next`, `Doing`, `Done`, `Priority: P0-P3`) | Session-sized mini-plans: outcome, scope and non-goals, dependencies, acceptance checks |
| **Bugs, fact checks, quick fixes** | GitHub Issues (off-board) | Bounded reproduction or evidence, expected vs actual, acceptance |
| **Open vision and research debate** | GitHub Discussions | Announcements, Ideas, Q&A, Show and tell |

## Git and pull requests

- Branch off `origin/main` and sign off every commit (`git commit -s`, DCO).
- Enable local hooks once per clone: `git config core.hooksPath .githooks`.
- Never push directly to `main`, force-push, use `--no-verify`, or commit secrets.
- Every pull request passes `ci / ci-ok`, `voice-check`, `secret scan`, and `DCO`, plus 1 fresh independent AI review at pinned head SHA before squash merge (`--match-head-commit <sha>`). Poll checks via `gh pr view --json statusCheckRollup`.

## Commands

| Task | Command |
| --- | --- |
| Voice lint self-test | `python3 04_tools/voice_lint.py --self-test` |
| Integrity, footer, and navy-floor check | `python3 04_tools/check_repo_integrity.py --self-test && python3 04_tools/check_repo_integrity.py` |
| Voice hook self-test | `bash .claude/hooks/pm-check-voice.sh --self-test` |
| Bypass guard self-test | `bash .claude/hooks/pm-guard-bypass.sh --self-test` |
| Pre-commit self-test | `bash .githooks/pre-commit --self-test` |
| Cloud jobs | `gh workflow run cloud-test.yml --ref <branch> -f script=<name>` |
