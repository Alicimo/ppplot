# ppplot

A ggplot2-like plotting library for Python using Plotly as the backend.

## Overview

`ppplot` brings the grammar of graphics approach popularized by R's ggplot2 to Python, but uses Plotly for rendering instead of matplotlib. This provides:

- **Familiar ggplot2 syntax**: If you know ggplot2, you'll feel at home
- **Interactive plots**: Leverages Plotly's interactive capabilities
- **Clean API**: Pythonic implementation of the grammar of graphics

While [plotnine](https://plotnine.readthedocs.io/) provides similar ggplot2-like syntax using matplotlib, `ppplot` uses Plotly for more interactive and modern visualizations.

## Installation

```bash
pip install -e .
```

Or install dependencies directly:

```bash
pip install -r requirements.txt
```

## Quick Start

### Basic Scatter Plot

```python
import pandas as pd
from ppplot import ggplot, aes, geom_point

# Create sample data
df = pd.DataFrame({
    'x': [1, 2, 3, 4, 5],
    'y': [1, 4, 9, 16, 25]
})

# Create and display plot
plot = ggplot(df, aes(x='x', y='y')) + geom_point()
plot.show()
```

### Scatter Plot with Color Mapping

```python
import pandas as pd
import numpy as np
from ppplot import ggplot, aes, geom_point

# Create sample data with categories
np.random.seed(42)
df = pd.DataFrame({
    'x': np.random.randn(100),
    'y': np.random.randn(100),
    'category': np.random.choice(['A', 'B', 'C'], 100)
})

# Map category to color
plot = ggplot(df, aes(x='x', y='y', color='category')) + geom_point()
plot.show()
```

### Scatter Plot with Size and Color

```python
import pandas as pd
import numpy as np
from ppplot import ggplot, aes, geom_point

# Create sample data
np.random.seed(42)
df = pd.DataFrame({
    'x': np.random.randn(50),
    'y': np.random.randn(50),
    'size_var': np.random.uniform(5, 30, 50),
    'category': np.random.choice(['Group A', 'Group B'], 50)
})

# Map multiple aesthetics
plot = (
    ggplot(df, aes(x='x', y='y', color='category', size='size_var')) +
    geom_point()
)
plot.show()
```

### Fixed Aesthetics

```python
import pandas as pd
import numpy as np
from ppplot import ggplot, aes, geom_point

# Create sample data
np.random.seed(42)
df = pd.DataFrame({
    'x': np.random.randn(50),
    'y': np.random.randn(50)
})

# Use fixed color, size, and transparency
plot = (
    ggplot(df, aes(x='x', y='y')) +
    geom_point(color='red', size=12, alpha=0.6)
)
plot.show()
```

## Core Concepts

### The Grammar of Graphics

`ppplot` follows the layered grammar of graphics approach:

1. **Data**: Start with a pandas DataFrame
2. **Aesthetic mappings**: Define how columns map to visual properties
3. **Geometric objects**: Add layers that represent data (points, lines, etc.)
4. **Build**: Combine everything into an interactive Plotly plot

### Building Blocks

#### `ggplot(data, mapping)`

The main plot object that holds your data and default aesthetic mappings.

**Parameters:**
- `data`: A pandas DataFrame
- `mapping`: An `aes()` object defining default aesthetic mappings

#### `aes(x, y, color, size, alpha, shape, ...)`

Define aesthetic mappings between data columns and visual properties.

**Common mappings:**
- `x`: Variable for x-axis
- `y`: Variable for y-axis
- `color`: Variable for color grouping
- `size`: Variable for point size
- `alpha`: Variable for transparency
- `shape`: Variable for marker shape

#### `geom_point(mapping, data, color, size, alpha, shape, ...)`

Create a scatter plot layer.

**Parameters:**
- `mapping`: Layer-specific aesthetic mappings (overrides plot defaults)
- `data`: Layer-specific data (overrides plot data)
- `color`, `size`, `alpha`, `shape`: Fixed values (not mapped to variables)

### Combining Layers

Use the `+` operator to add layers to your plot:

```python
plot = ggplot(df, aes(x='x', y='y')) + geom_point()
```

### Displaying and Saving

```python
# Display interactively
plot.show()

# Save to file
plot.save('output.html')  # Interactive HTML
plot.save('output.png')   # Static image (requires kaleido)
```

## Architecture

The package is structured as follows:

```
ppplot/
├── __init__.py      # Main API exports
├── ggplot.py        # Core ggplot class
├── aes.py          # Aesthetic mappings
├── layer.py        # Base Layer class
└── geoms.py        # Geometric objects (geom_point, etc.)
```

### Key Design Decisions

1. **Plotly Backend**: Uses Plotly for interactive, web-ready visualizations
2. **Pandas Integration**: Expects pandas DataFrames for data input
3. **Layered Approach**: Follows ggplot2's additive layer philosophy
4. **Pythonic**: Uses Python conventions while maintaining ggplot2's spirit

## Current Implementation Status

### Implemented Features

- Core `ggplot` class with layer system
- Aesthetic mappings via `aes()`
- Scatter plots via `geom_point()`
- Color grouping (automatic traces for categories)
- Size and alpha mappings
- Fixed aesthetics (color, size, alpha, shape)
- Plot display and saving

### Future Enhancements

This is the foundational implementation. Future additions could include:

- **More geoms**: `geom_line()`, `geom_bar()`, `geom_histogram()`, `geom_boxplot()`, etc.
- **Scales**: Custom color scales, axis transformations
- **Facets**: `facet_wrap()`, `facet_grid()` for small multiples
- **Themes**: Customizable plot themes
- **Statistics**: `stat_smooth()`, `stat_bin()`, etc.
- **Coordinate systems**: `coord_flip()`, `coord_polar()`, etc.
- **Labels**: `labs()`, `ggtitle()`, `xlab()`, `ylab()`

## Examples

See the `examples/` directory for more detailed examples:

- `basic_scatter.py`: Simple scatter plot
- `scatter_with_color.py`: Color mapping
- `scatter_with_size.py`: Size and color mapping
- `fixed_aesthetics.py`: Using fixed aesthetic values

## Comparison with plotnine

| Feature | ppplot | plotnine |
|---------|--------|----------|
| Backend | Plotly | matplotlib |
| Interactivity | Yes (native) | No (static plots) |
| Syntax | ggplot2-like | ggplot2-like |
| Web Integration | Excellent | Limited |
| Maturity | New (v0.1.0) | Mature |

## Contributing

Contributions are welcome! This is an early-stage project with lots of room for enhancement.

## License

MIT License

## Acknowledgments

- Inspired by R's [ggplot2](https://ggplot2.tidyverse.org/)
- Uses [Plotly](https://plotly.com/python/) for rendering
- Influenced by [plotnine](https://plotnine.readthedocs.io/)'s Python implementation
