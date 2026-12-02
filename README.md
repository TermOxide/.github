# .github

This repository contains the community health files and default configurations for the **TermOxide** organization.

## What's in here

- [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) — expected behavior for everyone in the community
- [`LICENSE`](LICENSE) — BSD 2-Clause license
- [`profile/README.md`](profile/README.md) — the TermOxide organization profile page
- [`flake.nix`](flake.nix) — tooling shared by the organization's repositories, as Nix packages:
  - `check-commit-msg` ([`scripts/check_commit_msg.py`](scripts/check_commit_msg.py)) — checks a commit message against the commit convention, as a git commit-msg hook

These files apply to all repositories in the organization unless a repo provides its own.