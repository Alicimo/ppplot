"""
ppplot: A ggplot2-like plotting library for Python using Plotly backend.

This package provides a grammar of graphics implementation in Python,
similar to R's ggplot2, but using Plotly for rendering instead of matplotlib.
"""

from ppplot.ggplot import ggplot
from ppplot.aes import aes
from ppplot.geoms import geom_point

__version__ = "0.1.0"

__all__ = [
    'ggplot',
    'aes',
    'geom_point',
]
