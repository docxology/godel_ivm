# Agent guide — docs/ (godel_ivm)

## Layout

- `README.md` is the entry point for setup, reference and manuscript documentation.
- The API directory covers coordinate data, configuration, plotting and the system interface. [Index](api/README.md) · [Contributor guide](api/AGENTS.md)
- `generated/` — generated reference pages (`api_reference.md`, `test_coverage.md`,
  `mathematical_foundation.md`) plus this tree's own `README.md`.
- The guides directory covers setup, CLI usage, troubleshooting and development. [Index](guides/README.md) · [Contributor guide](guides/AGENTS.md)
- Coordinate guides at the top level (`cube_`, `tetrahedron_`, `octahedron_`,
  `cuboctahedron_`, `tetrakaidecahedron_`, `truncated_tetrahedron_coordinates.md`,
  `coordinates_index.md`).
- `original/` — preserved source material.

## Conventions

- Generated pages describe produced outputs; regenerate them rather than hand-editing.
- Links from `docs/` into repo-level trees (`src/`, `tests/`, `configs/`, `outputs/`)
  must be repo-root-relative from the *linking file's* directory (i.e. `../` prefixes).

## Maintenance

- Keep this guide and `docs/README.md` consistent with the actual tree; every
  factual claim must be checkable against a file in the repo.
