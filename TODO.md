# godel_ivm — canonical backlog

Open, owner-local work only. Completed work belongs in `CHANGELOG.md` and Git history.

## Workflowz review — 2026-11-10

IVM-001 through IVM-007 were completed by PR #30
(`c3a92da238848658ac4c130e114539f4b7f83c23`) and are recorded in
[`CHANGELOG.md`](CHANGELOG.md).

- [ ] **IVM-008 — P2: Enable the CI workflow.** The packaging metadata,
  dependency constraints, setup docs and `.github/workflows/ci.yml` exist, but
  GitHub Actions is disabled for the repository (`enabled: false`), so the
  workflow has never run. Enable Actions so the `CI` workflow runs on push/PR
  to `main` and make it a required check, or record the decision to use the
  manual equivalent `python -m unittest discover -s tests -v`. Tracked in
  issue #33.
