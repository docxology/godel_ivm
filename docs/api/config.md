# IVMConfig

`IVMConfig` loads JSON coordinate catalogs and manages visualization settings and output paths.

## Constructor

```python
IVMConfig(config_file: Optional[str] = None)
```

`config_file` defaults to the packaged catalog
`ivm_package/data/ivm_coordinates.json`, resolved with `importlib.resources`
so an installed wheel works from any working directory; the checkout copy
`configs/ivm_coordinates.json` is used only when the packaged resource is
unavailable. An explicitly supplied relative catalog path resolves from the
current working directory, and output paths resolve from the current working
directory.

Construction reads the catalog and raises `FileNotFoundError` when the file is
missing; it does not write a fallback record or file. Output directories are
created lazily by `ensure_output_dirs()`, which the visualizer calls before
writing artifacts. The save method calls
`os.makedirs(os.path.dirname(config_file))` before opening the file.

The `ivm_package.config` module does not construct a config during import. The
package-level `get_config()` helper lazily creates and reuses its own
`IVMConfig` instance. Calling `ivm_package.config.reset_config()` clears the
lazy instance.

## Configuration Access

### `visualization_config` (VisualizationConfig)

Visualization settings (figsize, elevation, azimuth, etc.).

### `output_paths` (OutputPaths)

Output directory paths for plots, animations, docs.

### `polyhedron_data` (Dict)

The loaded catalog maps polyhedron names to string frequency keys. Records in
the [default catalog](../../configs/ivm_coordinates.json) and the
[organized catalog](../../configs/ivm_coordinates_organized.json) have
`frequency` (integer), `sphere_count` (integer), `coordinates` (lists of
three numbers), `polyhedron_type` (string) and `orientation` (string) fields.
The loader keeps the JSON values as read. Use `len(record['coordinates'])`
to count coordinate triples. Every record in both shipped catalogs has
`len(record['coordinates']) == record['sphere_count']`.

### `constants` (Dict)

Mathematical constants used in calculations.

## Catalog methods

| Method | Return or effect |
| --- | --- |
| `list_polyhedron_types() -> list[str]` | Lists the keys in the loaded catalog. |
| `list_frequencies(polyhedron_type: str) -> list[str]` | Lists string frequency keys for the selected polyhedron. |
| `get_polyhedron_data(polyhedron_type: str, frequency: str) -> dict` | Returns the stored record, including its metadata, by reference. |
| `get_coordinates(polyhedron_type: str, frequency: str)` | Returns the stored coordinate sequence. JSON triples are lists. |
| `get_sphere_count(polyhedron_type: str, frequency: str) -> int` | Returns the record's declared sphere count. |
| `get_orientation(polyhedron_type: str, frequency: str) -> str` | Returns the record's orientation value. |
| `add_polyhedron_data(polyhedron_type: str, frequency: str, data: dict) -> None` | Inserts or replaces the entry in memory, then calls `save_coordinates()` to write the whole catalog. |
| `save_coordinates() -> None` | Rewrites the configured JSON file in place. |
| `cleanup_temp_files(older_than_hours: int = 24) -> None` | Uses a nonrecursive `*` glob in the configured temp directory and attempts to remove matches older than the cutoff by modification time. Removal errors are ignored. |
| `get_config_summary() -> dict` | Returns `config_file`, the number of `polyhedron_types`, the two settings dataclasses as dictionaries and `constants`. |

## Path Generation Methods

These methods join a filename to the configured output directory. They return
strings and leave file creation to the caller. `generate_index_path()` uses
`coordinates_index.md`, and `get_temp_path(filename)` joins that filename to
`temp_dir`.

### `generate_plot_path(polyhedron_type: str, frequency: str, show_vectors: bool = False) -> str`

Generate standardized plot file path.

```python
path = config.generate_plot_path('tetrahedron', '1', show_vectors=True)
# Returns: "outputs/plots/tetrahedron_f1_vectors.png"
```

### `generate_animation_path(polyhedron_type: str, frequency: str) -> str`

Generate standardized animation file path.

```python
path = config.generate_animation_path('tetrahedron', '1')
# Returns: "outputs/animations/tetrahedron_f1_animation.gif"
```

### `generate_comparison_path(polyhedrons: List[Tuple[str, str]]) -> str`

Generate standardized comparison file path.

```python
polyhedrons = [('tetrahedron', '1'), ('cube', '1')]
path = config.generate_comparison_path(polyhedrons)
# Returns: "outputs/plots/comparison_tetrahedron_f1_cube_f1.png"
```

### `generate_docs_path(polyhedron_type: str) -> str`

Generate standardized documentation file path.

```python
path = config.generate_docs_path('tetrahedron')
# Returns: "outputs/docs/tetrahedron_coordinates.md"
```

## Configuration Classes

### VisualizationConfig

```python
@dataclass
class VisualizationConfig:
    figsize: Tuple[int, int] = (12, 9)      # Figure size
    elevation: int = 20                     # Camera elevation
    azimuth: int = 45                       # Camera azimuth
    sphere_radius: float = 0.02             # Sphere display radius
    vector_length: float = 0.1              # Vector display length
    animation_frames: int = 30              # Default animation frames
    animation_interval: int = 100           # Animation frame interval
    output_dpi: int = 300                   # Output DPI
    grid_alpha: float = 0.3                 # Grid transparency
```

### OutputPaths

```python
@dataclass
class OutputPaths:
    plots_dir: str = "outputs/plots"           # Plot output directory
    animations_dir: str = "outputs/animations" # Animation output directory
    docs_dir: str = "outputs/docs"             # Documentation output directory
    temp_dir: str = "outputs/temp"             # Temporary files directory
```

## Usage Examples

### Basic Configuration Access
```python
from ivm_package.config import IVMConfig

config = IVMConfig()

# Access visualization settings
print(config.visualization_config.figsize)  # (12, 9)
print(config.visualization_config.elevation)  # 20

# Access output paths
print(config.output_paths.plots_dir)  # "outputs/plots"
print(config.output_paths.animations_dir)  # "outputs/animations"

# Access mathematical constants
print(config.constants['golden_ratio'])  # 1.618033988749895
```

### Custom Configuration
```python
# Load the alternate geometry catalog explicitly.
config = IVMConfig("configs/ivm_coordinates_organized.json")

# Modify settings
config.visualization_config.figsize = (16, 12)
config.output_paths.plots_dir = "custom_plots"

# Generate paths
plot_path = config.generate_plot_path('tetrahedron', '1')
anim_path = config.generate_animation_path('tetrahedron', '1')
```

The two JSON catalogs describe different coordinate sets. For example, the
default frequency-`'3'` tetrahedron is labelled `correct`, and the organized
record is labelled `first` and has different coordinates.

### Path Generation
```python
config = IVMConfig()

# Standard paths
plot_path = config.generate_plot_path('tetrahedron', '1')
# "outputs/plots/tetrahedron_f1.png"

plot_vector_path = config.generate_plot_path('tetrahedron', '1', show_vectors=True)
# "outputs/plots/tetrahedron_f1_vectors.png"

anim_path = config.generate_animation_path('tetrahedron', '1')
# "outputs/animations/tetrahedron_f1_animation.gif"

comparison_path = config.generate_comparison_path([('tetrahedron', '1'), ('cube', '1')])
# "outputs/plots/comparison_tetrahedron_f1_cube_f1.png"
```

### Data Access
```python
config = IVMConfig()

# Access polyhedron data
tetra_data = config.get_polyhedron_data('tetrahedron', '1')
coordinates = config.get_coordinates('tetrahedron', '1')
sphere_count = config.get_sphere_count('tetrahedron', '1')
orientation = config.get_orientation('tetrahedron', '1')
```

## Configuration Management

### Default Configuration

The system uses sensible defaults:

```python
config = IVMConfig()
print(config.visualization_config.figsize)  # (12, 9)
print(config.output_paths.plots_dir)        # "outputs/plots"
```

### Custom Configuration Files

```python
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    filename = Path(directory) / 'coordinates.json'
    copyfile('configs/ivm_coordinates.json', filename)
    config = IVMConfig(str(filename))
    record = config.get_polyhedron_data('tetrahedron', '1')
    config.add_polyhedron_data('example', '1', {**record, 'polyhedron_type': 'example'})
```

`add_polyhedron_data()` writes the updated catalog to its configured JSON file. Use a copy of the catalog when testing writes.

### Directory Management

```python
config = IVMConfig()

# Create configured output directories ahead of a write.
config.ensure_output_dirs()
config.cleanup_temp_files(older_than_hours=24)
```

## Integration

### With IVMCoordinates

`IVMCoordinates` uses integer frequencies and returns a `PolyhedronData`
object from its separate built-in catalog. Both the Section B (`first`) and
Section C (`correct`) tetrahedron records are preserved; select one with the
`orientation` argument of `get_polyhedron()`.

```python
from ivm_package.config import IVMConfig
from ivm_package.coordinates import IVMCoordinates

config = IVMConfig()
coords = IVMCoordinates()

json_record = config.get_polyhedron_data('tetrahedron', '1')
first_record = coords.get_polyhedron('tetrahedron', 1, orientation='first')
correct_record = coords.get_polyhedron('tetrahedron', 1, orientation='correct')
```

### With IVMVisualizer

Attach the config for default output filenames and load the catalog explicitly
to select the data being plotted. If the file is missing,
`IVMVisualizer.load_coordinates()` raises `FileNotFoundError`; there is no
in-memory or on-disk fallback. The system wrapper owns a separate built-in
`IVMCoordinates` instance and loads the visualizer's catalog independently.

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

## Error Handling

- Catalog access raises `ValueError` for an unknown shape or frequency.
  Accessors can raise `KeyError` if a parsed record lacks a required field.
- A missing catalog raises `FileNotFoundError` and no file is created. A
  malformed JSON file raises `json.JSONDecodeError`.
- File and directory failures can raise `OSError`. A failed catalog write can
  leave changed in-memory entries or a partially written file. Cleanup ignores
  errors from removal, while modification-time lookup errors can propagate.

## Configuration Extensions

### Custom Configuration Classes

```python
from dataclasses import dataclass
from ivm_package.config import IVMConfig

@dataclass
class CustomVisualizationConfig:
    # Extend with custom settings
    custom_setting: str = "default"
    advanced_feature: bool = False

class CustomIVMConfig(IVMConfig):
    def __init__(self, config_file=None):
        super().__init__(config_file)
        self.custom_config = CustomVisualizationConfig()
```

### Configuration Validation

```python
def validate_config(config):
    """Validate configuration settings"""
    if config.visualization_config.figsize[0] < 4:
        raise ValueError("Figure width too small")

    if config.output_paths.plots_dir == "":
        raise ValueError("Plots directory cannot be empty")

    return True
```
