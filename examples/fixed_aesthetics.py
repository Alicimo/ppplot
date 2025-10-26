"""
Scatter plot with fixed aesthetics example.

This demonstrates how to use fixed colors, sizes, and other properties
instead of mapping them to variables.
"""

import pandas as pd
import numpy as np
from ppplot import ggplot, aes, geom_point

# Create sample data
np.random.seed(42)
df = pd.DataFrame({
    'x': np.random.randn(50),
    'y': np.random.randn(50)
})

# Create plot with fixed color, size, and alpha
plot = (
    ggplot(df, aes(x='x', y='y')) +
    geom_point(color='red', size=12, alpha=0.6)
)

# Display the plot
plot.show()
