# Getting started

A Python toolkit for inspecting polyhedron coordinates and generating static plots, animations, and interactive geometry views in the Isotropic Vector Matrix (IVM) context, with coordinate material credited to Noel Coughlin.

## Install and run local checks

```bash
python -m pip install .
```

## Verification

```bash
MPLBACKEND=Agg python -m unittest discover -s tests -v
```

Inspect [../verification.md](../verification.md) for what each check proves and
[../repository-standard.md](../repository-standard.md) for the repository
contract. See [../README.md](../README.md) for the documentation front door.
