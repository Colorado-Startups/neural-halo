# Contributing to Neural Halo

Thank you for helping build an open-source, strictly non-invasive optical and quantum brain-body interface from Neuron Basin.

## Before you open a pull request

1. Enable local hooks once per clone: `git config core.hooksPath .githooks`.
2. Branch off `origin/main` and sign off every commit with DCO (`git commit -s`).
3. Keep prose plain and direct with zero em dashes and zero en dashes.
4. Keep the Three Clocks strictly apart (`Clock 1` `2026`, `Clock 2` `2026` to `2028`, `Clock 3` `2031` to `2046`).
5. Never submit surgical designs, DIY human neuromodulation instructions, unattributed figures, or Openwater `AGPL-3.0` files.
6. Run the local self-tests before pushing:
   ```bash
   python3 04_tools/voice_lint.py --self-test
   python3 04_tools/check_repo_integrity.py --self-test
   python3 04_tools/check_repo_integrity.py
   bash .claude/hooks/pm-check-voice.sh --self-test
   bash .claude/hooks/pm-guard-bypass.sh --self-test
   bash .githooks/pre-commit --self-test
   ```

## Where work belongs

- **Features and improvements:** mini-plan cards on [Project Board #68](https://github.com/orgs/Colorado-Startups/projects/68).
- **Bugs, fact checks, and quick fixes:** off-board [GitHub Issues](https://github.com/Colorado-Startups/neural-halo/issues).
- **Open architecture, research, and sci-fi concepts:** [GitHub Discussions](https://github.com/Colorado-Startups/neural-halo/discussions).

## Licensing of contributions

By opening a pull request, you dedicate owned prose, specs, CAD, and 3D assets under **CC0 1.0**. You dual-license owned code under **CC0 1.0 OR 0BSD**. See [LICENSING.md](LICENSING.md).
