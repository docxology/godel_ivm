# Python API reference

| Reference | Use it for |
| --- | --- |
| [Coordinates](coordinates.md) | Read the built-in catalog, list integer frequencies and export coordinate data. |
| [Configuration](config.md) | Read the JSON-backed catalog, configuration objects and generated paths. |
| [Visualizer](visualizer.md) | Load coordinates and save PNG plots, GIF animations and comparisons. |
| [System interface](system.md) | Use the wrapper that connects the coordinate and visualization components. |

## Coordinate-only use

From the repository root, start Python in the [project environment](../guides/quickstart-current.md).

```bash
PYTHONPATH=src .venv/bin/python
```

At the Python prompt, choose the tetrahedron and use the integer frequency
`1`. The example prints `4`, the number of spheres in this model.

```python
from ivm_package import IVMCoordinates

catalog = IVMCoordinates()
model = catalog.get_polyhedron("tetrahedron", 1)
print(model.sphere_count)
```

Use `catalog.list_frequencies("tetrahedron")` to see the other integer
frequencies. The [JSON configuration](config.md) uses string keys.

The coordinate import defers Matplotlib until the visualizer is requested. Importing `IVMSystem` requests `IVMVisualizer`, and `run.py` uses `IVMSystem` even for `list`. With the standalone `IVMVisualizer()`, call `load_coordinates()` to load the catalog before plotting. [Package exports](../../src/ivm_package/__init__.py) · [CLI entry point](../../run.py)

The pinned manuscript fixture checks the same four-point tetrahedron, including its centroid and six pairwise edge lengths. [Manuscript source](../manuscript/README.md) · [Reproduction](../reproduce.md)
