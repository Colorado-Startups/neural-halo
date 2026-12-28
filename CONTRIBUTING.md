# Contributing to Neural Halo

Thank you for helping build an open, honest, community-designed **Neural Halo**. Everyone follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## Work tracking

- **Feature or improvement mini-plans:** track on the [Neural Halo Project Board](https://github.com/orgs/Colorado-Startups/projects/69).
- **Bugs, fact corrections, and quick fixes:** open a [GitHub Issue](https://github.com/Colorado-Startups/neural-halo/issues).
- **Research ideas, physics debate, and 3D showcases:** post in [Discussions](https://github.com/Colorado-Startups/neural-halo/discussions).

## Submitting a pull request

1. Fork and branch from `main`.
2. Enable local hooks once per clone: `git config core.hooksPath .githooks`.
3. Run fast checks:
   ```bash
   python3 04_tools/voice_lint.py --self-test
   bash .claude/hooks/pm-check-voice.sh --self-test
   bash .claude/hooks/pm-guard-bypass.sh --self-test
   bash .githooks/pre-commit --self-test
   ```
4. Sign off every commit (`git commit -s`) to certify the Developer Certificate of Origin.
5. Open a pull request. Complete honest verification notes and keep zero em dashes and zero spaced en dashes.

## Honesty rules

- Non-invasive first: no surgical implant instructions or clinical diagnosis claims.
- Every physiological safety limit cites peer-reviewed standards (e.g., IEC 60601 / IEEE C95.1) or is explicitly labeled a design target.
- Separate consumer wellness prototypes (Clock 1), lab benchmarks (Clock 2), and 5 to 20 year high-resolution non-invasive decoding goals (Clock 3).

## Licensing

Contributions enter under **CC0 1.0** for docs, specs, CAD, and 3D, and **CC0 1.0 OR 0BSD** for code. See [LICENSING.md](LICENSING.md).
