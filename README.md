# IVM Polyhedron Visualization System

A Python toolkit for inspecting polyhedron coordinates and generating
static plots, animations, and interactive geometry views. The project
implements coordinate material credited to Noel Coughlin and uses the
Isotropic Vector Matrix as its geometric context.

- [Documentation](docs/README.md)
- [Install and plot a model](docs/guides/quickstart-current.md)
- [Coordinate index](docs/coordinates_index.md)
- [Geometry manuscript source](docs/manuscript/README.md) and [reproduction guide](docs/reproduce.md)
- [Citation](CITATION.cff) · [License](LICENSE)

## Testing

Run the unit test suite with:

```bash
MPLBACKEND=Agg python -m unittest discover -s tests -v
```
