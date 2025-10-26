"""
Basic scatter plot example using ppplot.

This demonstrates the simplest use case: creating a scatter plot
with x and y variables.
"""

import pandas as pd
from ppplot import ggplot, aes, geom_point

# Create sample data
df = pd.DataFrame({
    'x': [1, 2, 3, 4, 5],
    'y': [1, 4, 9, 16, 25]
})

# Create plot
plot = ggplot(df, aes(x='x', y='y')) + geom_point()

# Display the plot
plot.show()
