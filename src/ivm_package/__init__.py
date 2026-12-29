"""
IVM Package - Isotropic Vector Matrix Visualization System

A comprehensive package for visualizing polyhedrons from the Isotropic Vector Matrix (IVM)
coordinate system based on R. Buckminster Fuller's Synergetics geometry.
"""

from typing import TYPE_CHECKING

from .coordinates import IVMCoordinates, PolyhedronData
from .config import IVMConfig, get_config

if TYPE_CHECKING:
    from .visualizer import IVMVisualizer

__version__ = "2026.12.29"
__author__ = "IVM Visualization Team"
__all__ = ["IVMCoordinates", "PolyhedronData", "IVMVisualizer", "IVMConfig", "get_config"]


def __getattr__(name: str) -> type:
    if name == "IVMVisualizer":
        # Coordinate callers do not need to initialize Matplotlib.
        from .visualizer import IVMVisualizer

        globals()[name] = IVMVisualizer
        return IVMVisualizer
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


def __dir__() -> list[str]:
    return sorted(set(globals()) | set(__all__))
