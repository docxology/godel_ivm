# Testing

CI (`.github/workflows/ci.yml`) installs the package and runs `python -m unittest discover -s tests -v` with `MPLBACKEND=Agg`.

Run the local test checks with:

```bash
MPLBACKEND=Agg python -m unittest discover -s tests -v
```

Keep tests deterministic, offline, and based on real files or crafted temporary fixtures.
