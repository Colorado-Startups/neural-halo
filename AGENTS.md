# Neural Halo: Agent Instructions

Canonical guide for AI coding agents and automated contributors working in `Colorado-Startups/neural-halo`. [`CLAUDE.md`](CLAUDE.md) points here.

## Precedence

| Rule | Winner |
| --- | --- |
| House rules | Writing, gates, delegation, keys, and compute spend |
| Repo truth | `00_project_system/MASTER_PLAN.md` and `LICENSING.md` |
| Voice | Zero em dashes and zero spaced en dashes everywhere |

## Core rules

1. **No em dashes or spaced en dashes, ever.** Use commas, semicolons, periods, or parentheses.
2. **Never invent a figure, institution, status, or quote.** Cite a verified source or label the number a goal or horizon target.
3. **Keep the three clocks apart.** Clock 1 (operating today), Clock 2 (piloting or standing up), and Clock 3 (5 to 20 year horizon) never blur.
4. **Navy ink floor.** `#001970` is the darkest ink anywhere in `viewer/` and rendered docs. Never use `#000000`, `black`, or `#131A33`.
5. **Required footer lines.** Every public landing surface (`README.md`, `viewer/index.html`, `wiki/Home.md`) ends with `"a Colorado Startups project"` followed by `"A joint effort with Colorado Compute"`.
6. **Cloud-first compute and $0 spend.** Keep heavy CAD, simulation, and Blender jobs off local laptops.

## Project-specific guardrails

- Non-invasive first: no surgical implant instructions or clinical diagnosis claims.
- Every physiological safety limit cites peer-reviewed standards (e.g., IEC 60601 / IEEE C95.1) or is explicitly labeled a design target.
- Separate consumer wellness prototypes (Clock 1), lab benchmarks (Clock 2), and 5 to 20 year high-resolution non-invasive decoding goals (Clock 3).

## Work tracking split

| Item | Where it lives | Content rule |
| --- | --- | --- |
| **Features and improvements** | Org Project Board (`Ideas`, `Next`, `Doing`, `Done`) | Session-sized mini-plans: outcome, scope and non-goals, dependencies, acceptance checks |
| **Bugs, errors, quick fixes** | GitHub Issues (off-board) | Bounded reproduction or evidence, expected vs actual, acceptance |
| **Open vision and showcases** | GitHub Discussions | Announcements, Ideas, Q&A, Show and tell |

## Git and pull requests

- Work on a dedicated branch off `origin/main` and sign off every commit (`git commit -s`, DCO).
- Enable local hooks once per clone: `git config core.hooksPath .githooks`.
- Never push directly to `main`, force-push, use `--no-verify`, or commit secrets.
- Every pull request passes `ci / ci-ok`, `voice-check`, `secret scan`, and `DCO`, plus 1 fresh independent AI review at pinned head SHA before squash merge (`--match-head-commit <sha>`).
