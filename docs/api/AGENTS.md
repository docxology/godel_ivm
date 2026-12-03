# Contributor guide for API documentation

Use the [API index](README.md) to route readers. Check signatures and examples against the implementation before editing the reference. [Coordinates](../../src/ivm_package/coordinates.py) · [Configuration](../../src/ivm_package/config.py) · [Visualization](../../src/ivm_package/visualizer.py) · [System interface](../../src/ivm_system.py)

Use integer frequencies for `IVMCoordinates` and string keys for the JSON-backed `IVMConfig` catalog. State when a plotting example loads its coordinates and initializes its figure. In import examples, keep coordinate-only use and `IVMSystem` use consistent with the public exports. [Package exports](../../src/ivm_package/__init__.py)

Run updated examples from the repository root with the project environment. Use `MPLBACKEND=Agg` and a temporary destination for file output. Keep manuscript claims scoped to the checked frequency-one fixture. [Current setup](../guides/quickstart-current.md) · [Pinned reproduction](../reproduce.md)
