# Verification — godel_ivm

Run these checks from a clean checkout:

```bash
MPLBACKEND=Agg python -m unittest discover -s tests -v
```

| Surface | Verified by |
| --- | --- |
| Tests | CI (`.github/workflows/ci.yml`) installs the package and runs `python -m unittest discover -s tests -v` with `MPLBACKEND=Agg`. |
| Repository standard | `scripts/check_compliance.py --root .` from the docxology public repository standard tooling |
| Manuscript sources | every section listed in `docs/manuscript/config.yaml` exists, is non-empty, and contains no unresolved placeholders |
| Versioning | development version `2026.12.29` is aligned across `pyproject.toml`, `CITATION.cff`, `CHANGELOG.md`, and package metadata where present |

## Expected results

All commands above pass from a clean checkout. Record exact command output when
changing results, figures, or manuscript claims.
