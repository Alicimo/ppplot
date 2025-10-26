"""
Scatter plot with size mapping example.

This demonstrates how to map a continuous variable to point size,
creating a bubble chart effect.
"""

import pandas as pd
import numpy as np
from ppplot import ggplot, aes, geom_point

# Create sample data with a size variable
np.random.seed(42)
df = pd.DataFrame({
    'x': np.random.randn(50),
    'y': np.random.randn(50),
    'size_var': np.random.uniform(5, 30, 50),
    'category': np.random.choice(['Group A', 'Group B'], 50)
})

# Create plot with both color and size mapping
plot = (
    ggplot(df, aes(x='x', y='y', color='category', size='size_var')) +
    geom_point()
)

# Display the plot
plot.show()
