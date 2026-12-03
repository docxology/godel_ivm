# Agent guide — docs/ (godel_ivm)

## Layout

- `README.md` is the entry point for setup, reference and manuscript documentation.
- The API directory covers coordinate data, configuration, plotting and the system interface. [Index](api/README.md) · [Contributor guide](api/AGENTS.md)
- `generated/` holds the retained reference pages. [Index](generated/README.md) ·
  [Contributor guide](generated/AGENTS.md)
- The guides directory covers setup, CLI usage, troubleshooting and development. [Index](guides/README.md) · [Contributor guide](guides/AGENTS.md)
- Coordinate guides at the top level (`cube_`, `tetrahedron_`, `octahedron_`,
  `cuboctahedron_`, `tetrakaidecahedron_`, `truncated_tetrahedron_coordinates.md`,
  `coordinates_index.md`).
- `original/` holds Noel Coughlin’s preserved source material.
  [Archive](original/README.md) · [Contributor guide](original/AGENTS.md)

## Conventions

- Follow the generated reference guide when exporting current coordinate
  pages or updating the maintained API routes. [Generated reference guidance](generated/AGENTS.md)
- Links from `docs/` into repo-level trees (`src/`, `tests/`, `configs/`, `outputs/`)
  must be repo-root-relative from the *linking file's* directory (i.e. `../` prefixes).

## Maintenance

- Keep this guide and `docs/README.md` consistent with the actual tree; every
  factual claim must be checkable against a file in the repo.
