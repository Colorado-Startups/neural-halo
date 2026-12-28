# Neural Halo: Agent Instructions

Canonical guide for AI coding agents and automated contributors working in `Colorado-Startups/neural-halo`. [`CLAUDE.md`](CLAUDE.md) points here.

## Precedence

| Rule | Winner |
| --- | --- |
| House rules | Writing, gates, delegation, keys, and compute spend (`$0` cap) |
| Repo truth | `01_vision/three_clock_roadmap.md` and `LICENSING.md` win over older notes |
| Voice | Zero em dashes and zero en dashes (spaced or unspaced) everywhere |

## Core rules (non-negotiable)

1. **Zero em dashes and zero en dashes.** Replace with commas, semicolons, periods, parentheses, `to`, or ASCII `-`.
2. **Never invent a figure, institution, status, or quote.** Cite a dated verified source or label the number a goal or horizon target.
3. **Keep the three clocks strictly apart.** Clock 1 (`2026` operating today), Clock 2 (`2026` to `2028` piloting or standing up), and Clock 3 (`2031` to `2046` horizon) never blur.
4. **Strictly non-invasive and Research/Educational Concept Only.** Zero surgical implants, zero biohazards, zero DIY human neuromodulation instructions, and no medical efficacy claims.
5. **Safety standards accuracy (`CH-01`).** Never write "zero-energy-risk" or "zero-risk" for Halo Band sensory feedback. Specify non-electromagnetic sensory-only feedback capped well below `85 dB SPL`, with a photosensitive epilepsy warning and opt-out for any `40 Hz` visual flicker.
6. **Optical, electrical, and ultrasound thresholds (`CH-01`).** Cite IEC 60825-1 (Class 1 laser) and IEC 62471 (LED Risk Groups 0 to 3) with skin-contact auto-shutoff for `810 nm` retinal-hazard optics. Cite IEC 60601-2-10 principles plus active/metallic implant and seizure contraindications. Cite ITRUSST `MI`/`MItc <= 1.9`, `Delta T <= 2 C` / `T <= 39 C`, and `CEM43 <= 2` brain / `16` bone / `21` skin (healthy-adult, no-microbubble caveat).
7. **Legal accuracy (`CH-10`).** Frame Colorado HB24-1058 (signed April 17, 2024; effective August 7, 2024) as technical and architectural alignment, not legal compliance certification or legal advice.
8. **Copyleft isolation.** Never copy or vendor `AGPL-3.0` code or hardware files from Openwater Open-Motion (`p-SCOS`) into this `CC0 1.0 OR 0BSD` repository.
9. **Palette and WCAG 2.2 AA.** Use sunlit `#F6F7FB` ground and `#001970` navy floor (never `#000`, `#000000`, `#000f`, `rgb(0,0,0)`, `black`, or `#131A33`). Use Deep Cyan-Teal `#006B72` on light grounds (never `#001970` text on `#006B72`), plus `#C43C1C`, `#5636D6`, and `#8A6212`. Reserve Prism `#14DFE0` strictly for `#001970`-backed chips, outlines, and 3D glowing pathways.
10. **Required two-line footer.** Every public landing surface (`README.md`, `wiki/Home.md`, and future `viewer/index.html`) ends with `a Colorado Startups project` followed by `A joint effort with Colorado Compute`.
11. **Cloud-first compute and `$0` spend.** Keep heavy `build123d`, `mne`, `k-Wave`, and Blender jobs off local laptops; wire them into `.github/cloud-test.json`. Spend `$0` across all lanes (no paid Meshy credits).

## Work tracking split

| Item | Where it lives | Content rule |
| --- | --- | --- |
| **Features and improvements** | [Project Board #68 ("Neural Halo")](https://github.com/orgs/Colorado-Startups/projects/68) (`Ideas`, `Next`, `Doing`, `Done`, `P0` to `P3`) | Session-sized mini-plans: outcome, scope and non-goals, dependencies, acceptance checks |
| **Bugs, fact checks, quick fixes** | [GitHub Issues](https://github.com/Colorado-Startups/neural-halo/issues) (off-board) | Bounded reproduction or evidence, expected vs actual, acceptance |
| **Open vision and research debate** | [GitHub Discussions](https://github.com/Colorado-Startups/neural-halo/discussions) | Announcements, Ideas, Q&A, Show and tell |

## Commands

| Task | Command |
| --- | --- |
| Voice lint self-test | `python3 04_tools/voice_lint.py --self-test` |
| Integrity, footer, and navy-floor check | `python3 04_tools/check_repo_integrity.py --self-test && python3 04_tools/check_repo_integrity.py` |
| Voice hook self-test | `bash .claude/hooks/pm-check-voice.sh --self-test` |
| Bypass guard self-test | `bash .claude/hooks/pm-guard-bypass.sh --self-test` |
| Pre-commit self-test | `bash .githooks/pre-commit --self-test` |
| Cloud jobs | `gh workflow run cloud-test.yml --ref <branch> -f script=<name>` |
