# IVMCoordinates API Documentation

Complete API documentation for the IVMCoordinates class.

## Overview

The `IVMCoordinates` class manages all polyhedron coordinate data for the IVM system, providing access to coordinate specifications from Noel Coughlin's paper "Mapping the Vanishing and Reappearing Quanta Points of the IVM's 6 Axis Metric Upon the Cartesian Coordinate System's 3 x,y,z axis".

## Constructor

```python
IVMCoordinates()
```

The constructor loads the built-in coordinate catalog. Importing `IVMCoordinates` defers plotting imports. [Package exports](../../src/ivm_package/__init__.py)

## Core Methods

### `get_polyhedron(polyhedron_type: str, frequency: int, orientation: str = 'correct') -> PolyhedronData`

Get coordinate data for a specific polyhedron and frequency.

```python
tetra_data = coords.get_polyhedron('tetrahedron', 1)
```

**Parameters:**
- `polyhedron_type` (str): Type of polyhedron ('tetrahedron', 'octahedron', etc.)
- `frequency` (int): Numeric frequency such as `0`, `1` or `2`.
- `orientation` (str): Accepted by the signature. The selected record supplies the orientation in the result.

**Returns:**
- `PolyhedronData`: Complete polyhedron data structure

**Raises:**
- `ValueError`: If polyhedron type or frequency not found

### `list_polyhedrons() -> List[str]`

Get list of all available polyhedron types.

```python
types = coords.list_polyhedrons()
# Returns: ['tetrahedron', 'octahedron', 'cube', 'cuboctahedron', ...]
```

### `list_frequencies(polyhedron_type: str) -> List[int]`

Get list of all available frequencies for a polyhedron type.

```python
freqs = coords.list_frequencies('tetrahedron')
# Returns: [0, 1, 2, 3, 4]
```

### `save_to_json(filename: str)`

Save coordinate data to JSON file.

```python
coords.save_to_json('custom_coordinates.json')
```

## Data Structure

### PolyhedronData Class

```python
@dataclass
class PolyhedronData:
    frequency: int                    # Frequency number
    sphere_count: int                 # Number of spheres
    coordinates: List[Tuple[float, float, float]]  # Coordinate list
    polyhedron_type: str             # Polyhedron type name
    orientation: str                 # Orientation type ('first' or 'correct')
```

## Supported Polyhedron Types

### Tetrahedron
- **Frequencies**: 0, 1, 2, 3, 4
- **Orientations**: 'first' (Section B) and 'correct' (Section C), for every frequency
- **Sphere Counts**: 1, 4, 10, 20, 35

### Octahedron
- **Frequencies**: 1
- **Orientations**: 'correct'
- **Sphere Counts**: 6

### Cube
- **Frequencies**: 1
- **Orientations**: 'correct'
- **Sphere Counts**: 14

### Cuboctahedron (Vector Equilibrium)
- **Frequencies**: 1
- **Orientations**: 'correct'
- **Sphere Counts**: 13

### Truncated Tetrahedron
- **Frequencies**: 1
- **Orientations**: 'correct'
- **Sphere Counts**: 12

### Tetrakaidecahedron
- **Frequencies**: 1
- **Orientations**: 'correct'
- **Sphere Counts**: 38

## Coordinate Systems

### Section B (First Orientation)
Coordinates aligned with x,y,z axes for easy calculation and visualization of edge length increments.

### Section C (Correct Orientation)
45-degree rotated coordinates representing the true IVM orientation within the 3-axis Cartesian system.

## Mathematical Properties

The frequency-one tetrahedron has four points, a centroid at the origin and six pairwise distances within `2e-6` of one. [Geometry fixture](../reproduce_geometry.py)

## Usage Examples

### Basic Access
```python
from ivm_package.coordinates import IVMCoordinates

coords = IVMCoordinates()

# Get tetrahedron data
tetra_data = coords.get_polyhedron('tetrahedron', 1)
print(f"Sphere count: {tetra_data.sphere_count}")
print(f"Coordinates: {tetra_data.coordinates}")

# List all polyhedron types
types = coords.list_polyhedrons()
print(f"Available types: {types}")

# List frequencies for tetrahedron
freqs = coords.list_frequencies('tetrahedron')
print(f"Tetrahedron frequencies: {freqs}")
```

### Data Validation
```python
from itertools import combinations

import numpy as np

from ivm_package import IVMCoordinates

coords = IVMCoordinates()
points = np.asarray(coords.get_polyhedron('tetrahedron', 1).coordinates)

# Check the six edge distances and the centroid of this fixture.
edges = [np.linalg.norm(a - b) for a, b in combinations(points, 2)]
assert len(edges) == 6 and np.allclose(edges, 1, rtol=0, atol=2e-6)
assert np.allclose(points.mean(axis=0), 0, rtol=0, atol=1e-9)
```

### Custom Configuration
```python
from ivm_package.config import IVMConfig

config = IVMConfig()
data = config.get_polyhedron_data('tetrahedron', '2')
```

## Error Handling

### Common Exceptions

#### `ValueError`
- Raised when polyhedron type not found
- Raised when frequency not found for polyhedron type
- Raised when invalid parameters provided

### Error Handling Patterns
```python
try:
    data = coords.get_polyhedron('tetrahedron', 1)
except ValueError as e:
    print(f"Polyhedron not found: {e}")
    # Handle gracefully
```

## Performance Considerations

- **Large coordinate sets**: Frequency 4 tetrahedron has 35 spheres
- **Memory efficient**: Coordinates stored as tuples, not numpy arrays
- **Fast access**: Direct dictionary lookup for polyhedron data
- **Deferred plotting**: Coordinate-only imports defer loading the visualizer.

## Integration

### With IVMVisualizer
```python
from ivm_package.coordinates import IVMCoordinates
from ivm_package.visualizer import IVMVisualizer

coords = IVMCoordinates()
viz = IVMVisualizer()
viz.load_coordinates()

# Get coordinate data and visualize
data = coords.get_polyhedron('tetrahedron', 1)
viz.plot_polyhedron(data.polyhedron_type, str(data.frequency), save_path='tetrahedron.png')
```

### With IVMConfig
`IVMConfig` reads its own JSON catalog and uses string frequency keys. [Configuration API](config.md)

---

*This API documentation provides complete reference for the IVMCoordinates class, the core data management component of the IVM Polyhedron Visualization System.*

