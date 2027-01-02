# Changelog

## Unreleased

- Reject stale manuscript renders when the configuration or bibliography changes.
- Report malformed render manifests and missing source or output digest maps.

- Split the [coordinate example](docs/api/README.md#coordinate-only-use) into
  shell and Python steps and documented the expected sphere count.

- Restored all eight Section C cube corners and the matching inner cube of
  the frequency-one tetrakaidecahedron. Corrected four Section B tetrahedral
  lattice sites at frequencies three and four, including the shared truncated
  tetrahedron sites. These software corrections follow the geometry of
  Noel Coughlin’s coordinate mapping of R. Buckminster Fuller’s Synergetics.
  The [archived paper](docs/original/xyz_clean.md) is unchanged.

- Marked backlog items IVM-001 through IVM-007 as completed; they were fixed by
  PR #30 (`c3a92da238848658ac4c130e114539f4b7f83c23`):
  - IVM-001: initialized animation figure state and added a GIF regression.
  - IVM-002: preserved the distinct Section B (`first`) and Section C
    (`correct`) tetrahedron orientations.
  - IVM-003: documented the loaded coordinate coverage without advertising
    unavailable datasets.
  - IVM-004: corrected the golden-ratio constant.
  - IVM-005: validated comparison CLI pairs consistently.
  - IVM-006: replaced silent fallbacks with explicit `FileNotFoundError` /
    `ValueError` failures and propagated batch failures.
  - IVM-007: removed import-time writes and implemented the configuration
    environment variables.
- Packaged the default coordinate catalog as `ivm_package/data/ivm_coordinates.json`
  and resolved it with `importlib.resources`.
- Routed comprehensive visualization, animation, HTML and documentation output
  through the configured output paths.
- Repaired the organized catalog's tetrakaidecahedron record (38 coordinates).
- Updated the installation, development, configuration and visualizer guides
  to match the packaged layout and current error contract.

## [2026.12.29] (planned)

### Changed

- Use calendar versions for development. Keep existing release identifiers.

## [1.0.0] - 2026-12-26

### Added

- Adopted the docxology public-repository standard documentation surfaces:
  guides, API reference index, verification record, compliance profile, and
  manuscript metadata.
- Aligned package, citation, changelog, and manuscript metadata at version
  `1.0.0`.
