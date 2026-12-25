# IVMSystem API Documentation

Complete API documentation for the IVMSystem class.

## Overview

The `IVMSystem` class provides the main command-line interface and unified access to all IVM system functionality, serving as the primary entry point for users.

## Constructor

```python
IVMSystem()
```

Construction loads the coordinate catalog, the visualizer's JSON data and the default configuration. Importing `IVMSystem` also loads the plotting stack. [Coordinate-only API](README.md#coordinate-only-use)

## Core Methods

### `plot_polyhedron(polyhedron_type: str, frequency: str, show_vectors: bool = False, save_path: Optional[str] = None)`

Plot a polyhedron with optional vector display.

```python
ivm = IVMSystem()
ivm.plot_polyhedron('tetrahedron', '1')
ivm.plot_polyhedron('tetrahedron', '2', show_vectors=True)
```

**Parameters:**
- `polyhedron_type` (str): Type of polyhedron ('tetrahedron', 'octahedron', etc.)
- `frequency` (str): Frequency as string ('0', '1', '2', etc.)
- `show_vectors` (bool): Whether to show vector connections (default: False)
- `save_path` (str, optional): Custom save path. Uses config default if not provided.

### `animate_transformation(polyhedron_type: str, frequency: str, frames: Optional[int] = None, save_path: Optional[str] = None)`

This wrapper forwards the animation to `IVMVisualizer`. The visualizer creates a default figure when needed. [Visualizer method reference](visualizer.md#plotting-methods)

```python
ivm.animate_transformation('tetrahedron', '1', frames=3, save_path='tetrahedron.gif')
```

**Parameters:**
- `polyhedron_type` (str): Type of polyhedron
- `frequency` (str): Frequency as string
- `frames` (int, optional): Positive number of steps. The default comes from `ivm.config.visualization_config.animation_frames`.
- `save_path` (str, optional): Custom save path. Uses config default if not provided.

### `compare_polyhedrons(comparisons: List[tuple], save_path: Optional[str] = None)`

Create side-by-side comparison of multiple polyhedrons.

```python
comparisons = [('tetrahedron', '1'), ('octahedron', '1'), ('cube', '1')]
ivm.compare_polyhedrons(comparisons)
```

**Parameters:**
- `comparisons` (list of tuples): Pairs of shape and string frequency.
- `save_path` (str, optional): Custom save path. Uses config default if not provided.

## Documentation Methods

### `create_documentation(output_dir: Optional[str] = None)`

Write the coordinate index and shape pages to the configured documentation
directory, `outputs/docs/` by default. Pass an explicit directory to export
elsewhere.

```python
ivm.create_documentation('output/coordinate_docs')
```

**Parameters:**
- `output_dir` (str, optional): Destination directory for the generated Markdown.

### `create_comprehensive_visualizations()`

Create all conceptual visualizations from Noel Coughlin's IVM coordinate paper.

```python
ivm.create_comprehensive_visualizations()
```

### `create_comprehensive_animations()`

Create all animation sequences.

```python
ivm.create_comprehensive_animations()
```

### `create_additional_visualizations()`

Create advanced visualization types.

```python
ivm.create_additional_visualizations()
```

### `create_html_visualizations()`

Generate interactive HTML interface.

```python
ivm.create_html_visualizations()
```

### `create_comprehensive_output_package()`

Generate complete output package with all visualizations.

```python
ivm.create_comprehensive_output_package()  # Creates everything
```

## Utility Methods

### `run_tests()`

Execute complete test suite.

```python
results = ivm.run_tests()
if not results.wasSuccessful():
    print("Tests failed!")
```

**Returns:**
- `unittest.TestResult`: Test execution results

### `list_available_data()`

Display available polyhedrons and frequencies.

```python
ivm.list_available_data()
```

## Usage Examples

### Basic Usage
```python
from ivm_system import IVMSystem

ivm = IVMSystem()

# List available data
ivm.list_available_data()

# Plot polyhedron
ivm.plot_polyhedron('tetrahedron', '1')

# Compare polyhedrons
ivm.compare_polyhedrons([('tetrahedron', '1'), ('cube', '1')])
```

### Advanced Usage
```python
# Create complete output package
ivm.create_comprehensive_output_package()

# Generate documentation
ivm.create_documentation('output/coordinate_docs')

# Create HTML interface
ivm.create_html_visualizations()

# Run tests
ivm.run_tests()
```

### Custom Configuration
```python
from ivm_package.config import IVMConfig

config = IVMConfig('configs/ivm_coordinates_organized.json')
ivm = IVMSystem()
ivm.config = config
ivm.visualizer.config = config
ivm.visualizer.load_coordinates(config.config_file)

# Save using the assigned configuration's plot path.
ivm.plot_polyhedron('tetrahedron', '1')
```

## Integration

### With Individual Components
```python
from ivm_system import IVMSystem
from ivm_package.coordinates import IVMCoordinates
from ivm_package.visualizer import IVMVisualizer

ivm = IVMSystem()

# Access underlying components
coords = ivm.coordinates
viz = ivm.visualizer

# Use directly
data = coords.get_polyhedron('tetrahedron', 1)
viz.plot_polyhedron('tetrahedron', '1')
```

### With Configuration

`IVMConfig` supplies a JSON catalog and default output paths. Assign a custom configuration and load its catalog on the underlying visualizer as shown above. [Configuration API](config.md)

## Command Line Interface

The `run.py` CLI initializes `IVMSystem`. Run these examples from the checkout root after setup. [Current quickstart](../guides/quickstart-current.md)

```bash
.venv/bin/python run.py list
mkdir -p output
MPLBACKEND=Agg .venv/bin/python run.py plot tetrahedron 1 --output output/tetrahedron.png
MPLBACKEND=Agg .venv/bin/python run.py animate tetrahedron 1 --frames 3 --output output/tetrahedron.gif
MPLBACKEND=Agg .venv/bin/python run.py compare --comparisons tetrahedron 1 cube 1 --output output/compare.png
MPLBACKEND=Agg .venv/bin/python -m unittest discover -s tests -v
```

## Error Handling

### Common Exceptions

Coordinate lookup raises `ValueError` for an unknown shape or frequency. The plotting wrapper reports unavailable data and returns. File writes can raise `OSError`.

### Error Handling Patterns
```python
try:
    data = ivm.coordinates.get_polyhedron('tetrahedron', 1)
except ValueError as error:
    print(f"Coordinate lookup failed: {error}")
```

## Performance Considerations

Use the coordinate API for catalog lookups and exports with plotting imports deferred. Animation work grows with the chosen frame count and figure size. [Coordinate-only API](README.md#coordinate-only-use)

## Configuration Integration

The system stores an `IVMConfig` instance and loads the visualizer's coordinate data during initialization. Configure output paths on the visualizer or pass explicit destinations to plotting and animation methods. [Visualizer API](visualizer.md)

## Extension Points

### Custom Commands
```python
# Add custom commands to the system
class CustomIVMSystem(IVMSystem):
    def custom_visualization(self):
        # Custom visualization logic
        pass
```

### Integration with Other Systems
```python
# Use IVMSystem as component in larger system
ivm = IVMSystem()

# Integrate with other visualization tools
data = ivm.coordinates.get_polyhedron('tetrahedron', 1)
# Process with external tools
```

## Testing Integration

### Test Suite Integration
```python
ivm = IVMSystem()
results = ivm.run_tests()  # Runs complete test suite

if results.wasSuccessful():
    print("All tests passed!")
else:
    print(f"Tests failed: {len(results.failures)} failures")
```

### Individual Component Testing
```python
# Test individual components through the system
ivm.coordinates.get_polyhedron('tetrahedron', 1)  # Test coordinates
ivm.visualizer.plot_polyhedron('tetrahedron', '1')  # Test visualization
```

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

## Performance Optimization

### Batch Processing
```python
# Process multiple visualizations efficiently
ivm.create_comprehensive_output_package()  # Single call for everything
```

### Memory Management

The visualizer retains the animation's frame data until it finishes the save. [Visualizer API](visualizer.md)

### File I/O Optimization
```python
# Optimized for multiple file operations
ivm.create_all_polyhedron_visualizations()  # 30+ files efficiently
```

## Error Recovery

### Graceful Degradation
```python
try:
    model = ivm.coordinates.get_polyhedron('invalid_type', 1)
except ValueError:
    model = ivm.coordinates.get_polyhedron('tetrahedron', 1)
ivm.plot_polyhedron(model.polyhedron_type, str(model.frequency))
```

### Configuration Fallbacks
The default catalog resolves from the packaged data (`ivm_package/data/ivm_coordinates.json`) and falls back to `configs/ivm_coordinates.json` in a source checkout. A missing catalog raises `FileNotFoundError`; there is no built-in fallback record. [Visualizer catalog loading](visualizer.md)

## Educational Value

### Learning Tool
```python
# Explore different polyhedrons
ivm.list_available_data()
ivm.plot_polyhedron('tetrahedron', '1')
ivm.plot_polyhedron('tetrahedron', '2')
ivm.compare_polyhedrons([('tetrahedron', '1'), ('tetrahedron', '2')])
```

### Research Platform
```python
# Mathematical validation
ivm.coordinates.get_polyhedron('tetrahedron', 1)
# Analyze coordinate properties
```

### Visualization Reference
```python
# Complete visual documentation
ivm.create_comprehensive_output_package()
# All concepts visualized
```

---

*This API documentation provides complete reference for the IVMSystem class, the main interface for the IVM Polyhedron Visualization System.*

