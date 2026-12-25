# IVMVisualizer API Documentation

Complete API documentation for the IVMVisualizer class.

## Overview

The `IVMVisualizer` class handles 3D visualization and animation of polyhedrons in the IVM system, providing comprehensive plotting and animation capabilities.

## Constructor

```python
IVMVisualizer()
```

Call `load_coordinates()` to populate the catalog before plotting. Importing `IVMVisualizer` loads Matplotlib. [API index](README.md)

### `load_coordinates(filename: Optional[str] = None)`

Load the JSON coordinate catalog. The default resolves to the packaged
catalog when installed, and to `configs/ivm_coordinates.json` from a source
checkout. An attached `IVMConfig` supplies the catalog path. A missing file
raises `FileNotFoundError`; there is no built-in fallback record.

## Plotting Methods

### `plot_polyhedron(polyhedron_type: str, frequency: str, sphere_radius: float = 0.02, sphere_color: str = 'blue', show_vectors: bool = False, vector_length: float = 0.1, save_path: Optional[str] = None)`

Create static 3D plot of a polyhedron.

```python
viz.plot_polyhedron('tetrahedron', '1')
viz.plot_polyhedron('tetrahedron', '2', show_vectors=True)
```

**Parameters:**
- `polyhedron_type` (str): Polyhedron type
- `frequency` (str): Frequency as string
- `sphere_radius` (float): Scale used for the scatter marker size.
- `sphere_color` (str): Color used for the coordinate markers.
- `show_vectors` (bool): Whether to show vector connections
- `vector_length` (float): Accepted by the signature. Each drawn vector ends at its coordinate.
- `save_path` (str, optional): Destination PNG. The default path uses the attached configuration when available.

### `animate_sphere_to_vector(polyhedron_type: str, frequency: str, frames: int = 30, interval: int = 100, save_path: Optional[str] = None)`

The method creates a figure when needed. Call `setup_plot()` first to choose the figure size or viewing angle.

```python
viz.animate_sphere_to_vector('tetrahedron', '1', frames=3, save_path='tetrahedron.gif')
```

**Parameters:**
- `polyhedron_type` (str): Polyhedron type
- `frequency` (str): Frequency as string
- `frames` (int): Positive number of steps. The animation includes the initial frame.
- `interval` (int): Matplotlib animation interval in milliseconds. The GIF writer uses 30 frames per second.
- `save_path` (str, optional): Custom save path. Uses config default if not provided.

### `compare_polyhedrons(polyhedrons: List[Tuple[str, str]], save_path: Optional[str] = None)`

Create side-by-side comparison of multiple polyhedrons.

```python
comparisons = [('tetrahedron', '1'), ('octahedron', '1'), ('cube', '1')]
viz.compare_polyhedrons(comparisons)
```

## Documentation Methods

### `create_coordinate_documentation(output_dir: str = 'docs')`

Generate comprehensive coordinate documentation.

```python
viz.create_coordinate_documentation('custom_docs')
```

### `create_comprehensive_visualizations()`

Create all conceptual visualizations from Noel Coughlin's IVM coordinate paper.

### `create_comprehensive_animations()`

Create all animation sequences.

### `create_additional_visualizations()`

Create advanced visualization types (vector fields, energy flows, etc.).

### `create_html_visualizations()`

Generate interactive HTML interface.

### `create_comprehensive_output_package()`

Generate complete output package with all visualizations.

## Visualization Features

### 3D Plotting
- **Interactive 3D plots** with matplotlib
- **Vector display** showing connections to origin
- **Auto-scaling** for optimal viewing
- **Save/export** capabilities

### Animation System
- The visualizer includes sphere-to-vector, growth and rotation animation methods.

### Advanced Visualizations
- **Vector field visualizations** showing IVM structure
- **Particle interaction simulations**
- **Energy flow diagrams**
- **Transformation sequence diagrams**
- **3D surface plots** and cross-sections

## Configuration Integration

Attach an `IVMConfig` instance as `viz.config` to use its default output paths and filenames. Pass figure size and camera angles to `setup_plot()` when initializing an animation figure, and pass `frames` and `interval` to `animate_sphere_to_vector()`.

## Usage Examples

### Basic Plotting
```python
from ivm_package.visualizer import IVMVisualizer

viz = IVMVisualizer()
viz.load_coordinates()

# Simple tetrahedron plot
viz.plot_polyhedron('tetrahedron', '1')

# Plot with vectors
viz.plot_polyhedron('tetrahedron', '2', show_vectors=True)

# Custom save location
viz.plot_polyhedron('cube', '1', save_path='custom_cube.png')
```

### Animation Creation

See [Plotting Methods](#plotting-methods) for the sphere-to-vector GIF example and its parameters.

### Advanced Visualizations
```python
# Create all comprehensive visualizations
viz.create_comprehensive_visualizations()

# Create additional advanced visualizations
viz.create_additional_visualizations()

# Generate complete output package
viz.create_comprehensive_output_package()
```

### Documentation Generation
```python
# Generate coordinate documentation
viz.create_coordinate_documentation('custom_docs')

# Generate HTML interface
viz.create_html_visualizations()
```

## Integration

### With IVMCoordinates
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
```python
from ivm_package.config import IVMConfig
from ivm_package.visualizer import IVMVisualizer

config = IVMConfig()
viz = IVMVisualizer()
viz.config = config
viz.load_coordinates(config.config_file)

# Save using the configured default plot path.
viz.plot_polyhedron('tetrahedron', '1')
```

## Performance Considerations

### Animation Performance
- Frame data is prepared before saving the animation.
- The frame count and figure size affect the work required to encode a GIF.

### Large Polyhedron Handling
- The catalog includes 35 points for the frequency-four tetrahedron.

## Error Handling

The plot, animation and comparison methods raise `ValueError` when a requested
shape or frequency is unavailable, and a failed batch raises `RuntimeError`.
Create the parent directory for an explicit output path before saving.

## Output Management

### Automatic File Saving
- All plots saved as PNG files
- All animations saved as GIF files
- Documentation generated as Markdown and HTML
- Standardized file naming conventions

### Directory Structure
```
outputs/
├── plots/          # PNG visualization files
├── animations/     # GIF animation files
└── docs/          # Documentation and HTML
```

---

*This API documentation provides complete reference for the IVMVisualizer class, the visualization engine of the IVM Polyhedron Visualization System.*

