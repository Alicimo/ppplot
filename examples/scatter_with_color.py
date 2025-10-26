"""
Scatter plot with color mapping example.

This demonstrates how to map a categorical variable to color,
which creates separate traces for each category.
"""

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

# Create plot with color mapping
plot = (
    ggplot(df, aes(x='x', y='y', color='category')) +
    geom_point()
)

# Display the plot
plot.show()
