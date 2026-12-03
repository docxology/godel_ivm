# Python API reference

| Reference | Use it for |
| --- | --- |
| [Coordinates](coordinates.md) | Read the built-in catalog, list integer frequencies and export coordinate data. |
| [Configuration](config.md) | Read the JSON-backed catalog, configuration objects and generated paths. |
| [Visualizer](visualizer.md) | Load coordinates, save plots and comparisons, and check animation behavior. |
| [System interface](system.md) | Use the wrapper that connects the coordinate and visualization components. |

## Coordinate-only use

Use the project environment from the repository root. This example prints the sphere count for the frequency-one tetrahedron. [Setup](../guides/quickstart-current.md)

```bash
PYTHONPATH=src .venv/bin/python - <<'PY'
from ivm_package import IVMCoordinates

model = IVMCoordinates().get_polyhedron("tetrahedron", 1)
print(model.sphere_count)
PY
```

The coordinate import defers Matplotlib until the visualizer is requested. Importing `IVMSystem` requests `IVMVisualizer`, and `run.py` uses `IVMSystem` even for `list`. With the standalone `IVMVisualizer()`, call `load_coordinates()` to load the catalog before plotting. [Package exports](../../src/ivm_package/__init__.py) · [CLI entry point](../../run.py)

The pinned manuscript fixture checks the same four-point tetrahedron, including its centroid and six pairwise edge lengths. [Manuscript source](../manuscript/README.md) · [Reproduction](../reproduce.md)
