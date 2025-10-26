"""
Geometric objects (geoms) for ppplot.

This module provides various geom classes for different types of plots.
"""

import plotly.graph_objects as go
import pandas as pd
from ppplot.layer import Layer


class geom_point(Layer):
    """
    Create a scatter plot layer.

    Parameters
    ----------
    mapping : aes, optional
        Aesthetic mappings for this layer
    data : DataFrame, optional
        Data for this layer (if different from the main plot data)
    color : str, optional
        Fixed color for all points (if not mapped in aes)
    size : float, optional
        Fixed size for all points (if not mapped in aes)
    alpha : float, optional
        Fixed transparency for all points (if not mapped in aes), 0-1
    shape : str, optional
        Fixed marker shape for all points (if not mapped in aes)
    **kwargs : dict
        Additional parameters passed to Plotly's Scatter trace

    Examples
    --------
    >>> from ppplot import ggplot, aes, geom_point
    >>> import pandas as pd
    >>> df = pd.DataFrame({'x': [1, 2, 3], 'y': [1, 4, 9]})
    >>> ggplot(df, aes(x='x', y='y')) + geom_point()

    >>> # With color mapping
    >>> df = pd.DataFrame({
    ...     'x': [1, 2, 3, 4],
    ...     'y': [1, 4, 9, 16],
    ...     'category': ['A', 'B', 'A', 'B']
    ... })
    >>> ggplot(df, aes(x='x', y='y', color='category')) + geom_point()
    """

    def __init__(self, mapping=None, data=None, color=None, size=None,
                 alpha=None, shape=None, **kwargs):
        super().__init__(mapping=mapping, data=data, **kwargs)
        self.fixed_color = color
        self.fixed_size = size
        self.fixed_alpha = alpha
        self.fixed_shape = shape

    def render(self, plot_data, plot_mapping):
        """
        Render the scatter plot layer to Plotly traces.

        Parameters
        ----------
        plot_data : DataFrame
            The data to plot
        plot_mapping : aes
            The aesthetic mappings

        Returns
        -------
        list
            List of Plotly Scatter trace objects
        """
        if plot_data is None:
            raise ValueError("No data available for plotting")

        if plot_mapping is None:
            raise ValueError("No aesthetic mappings specified")

        if plot_mapping.x is None or plot_mapping.y is None:
            raise ValueError("geom_point requires both x and y aesthetics")

        # Get x and y data
        x_data = plot_data[plot_mapping.x]
        y_data = plot_data[plot_mapping.y]

        # Handle color mapping
        if plot_mapping.color is not None:
            # Group by color variable and create separate traces
            color_var = plot_mapping.color
            groups = plot_data.groupby(color_var)
            traces = []

            for name, group in groups:
                trace = go.Scatter(
                    x=group[plot_mapping.x],
                    y=group[plot_mapping.y],
                    mode='markers',
                    name=str(name),
                    marker=self._build_marker_dict(group, plot_mapping),
                    **self.params
                )
                traces.append(trace)

            return traces
        else:
            # Single trace
            trace = go.Scatter(
                x=x_data,
                y=y_data,
                mode='markers',
                marker=self._build_marker_dict(plot_data, plot_mapping),
                **self.params
            )
            return [trace]

    def _build_marker_dict(self, data, mapping):
        """
        Build the marker dictionary for Plotly Scatter trace.

        Parameters
        ----------
        data : DataFrame
            The data for this trace
        mapping : aes
            The aesthetic mappings

        Returns
        -------
        dict
            Marker configuration dictionary
        """
        marker = {}

        # Handle size
        if mapping.size is not None:
            # Size is mapped to a variable
            marker['size'] = data[mapping.size]
        elif self.fixed_size is not None:
            marker['size'] = self.fixed_size
        else:
            marker['size'] = 8  # Default size

        # Handle color (only if not used for grouping)
        if mapping.color is None and self.fixed_color is not None:
            marker['color'] = self.fixed_color

        # Handle alpha/opacity
        if mapping.alpha is not None:
            marker['opacity'] = data[mapping.alpha]
        elif self.fixed_alpha is not None:
            marker['opacity'] = self.fixed_alpha

        # Handle shape/symbol
        if mapping.shape is not None:
            marker['symbol'] = data[mapping.shape]
        elif self.fixed_shape is not None:
            marker['symbol'] = self.fixed_shape

        return marker

    def __repr__(self):
        return "geom_point()"
