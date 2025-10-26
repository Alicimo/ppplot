"""
Core ggplot class for ppplot.
"""

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots


class ggplot:
    """
    Create a new ggplot object.

    This is the main class for creating plots using the grammar of graphics
    approach with Plotly as the backend.

    Parameters
    ----------
    data : DataFrame
        The data to be displayed in this plot
    mapping : aes, optional
        Default aesthetic mappings for the plot

    Examples
    --------
    >>> from ppplot import ggplot, aes, geom_point
    >>> import pandas as pd
    >>> df = pd.DataFrame({'x': [1, 2, 3], 'y': [1, 4, 9]})
    >>> (ggplot(df, aes(x='x', y='y')) + geom_point())
    """

    def __init__(self, data=None, mapping=None):
        if data is not None and not isinstance(data, pd.DataFrame):
            raise TypeError("data must be a pandas DataFrame")

        self.data = data
        self.mapping = mapping
        self.layers = []
        self.scales = []
        self.theme_settings = {}
        self.labels = {}

    def __add__(self, other):
        """
        Add a layer or other component to the plot.

        This implements the + operator that is central to ggplot's syntax.

        Parameters
        ----------
        other : Layer or other component
            The component to add to the plot

        Returns
        -------
        ggplot
            The plot object with the new component added
        """
        # Import here to avoid circular imports
        from ppplot.layer import Layer

        if isinstance(other, Layer):
            self.layers.append(other)
        else:
            raise TypeError(f"Cannot add object of type {type(other)} to ggplot")

        return self

    def __repr__(self):
        n_layers = len(self.layers)
        data_shape = self.data.shape if self.data is not None else (0, 0)
        return f"<ggplot: {n_layers} layers, data shape {data_shape}>"

    def build(self):
        """
        Build the Plotly figure from all layers.

        Returns
        -------
        plotly.graph_objects.Figure
            The rendered Plotly figure
        """
        if not self.layers:
            raise ValueError("Cannot build plot with no layers")

        # Create figure
        fig = go.Figure()

        # Render each layer
        for layer in self.layers:
            # Use layer data if provided, otherwise use plot data
            layer_data = layer.data if layer.data is not None else self.data

            # Combine plot mapping with layer mapping
            if self.mapping is not None:
                combined_mapping = self.mapping.update(layer.mapping)
            else:
                combined_mapping = layer.mapping

            # Render the layer and add traces to figure
            traces = layer.render(layer_data, combined_mapping)
            if not isinstance(traces, list):
                traces = [traces]

            for trace in traces:
                fig.add_trace(trace)

        # Apply labels if any
        if self.labels:
            fig.update_layout(**self.labels)

        # Apply theme settings
        if self.theme_settings:
            fig.update_layout(**self.theme_settings)
        else:
            # Apply default clean theme
            fig.update_layout(
                template='plotly_white',
                title_font_size=16,
                font_size=12
            )

        return fig

    def show(self):
        """
        Build and display the plot.
        """
        fig = self.build()
        fig.show()

    def save(self, filename, **kwargs):
        """
        Build and save the plot to a file.

        Parameters
        ----------
        filename : str
            The filename to save to. Format is inferred from extension.
            Supports: .html, .png, .jpg, .jpeg, .webp, .svg, .pdf
        **kwargs
            Additional arguments passed to plotly's write_image or write_html
        """
        fig = self.build()

        if filename.endswith('.html'):
            fig.write_html(filename, **kwargs)
        else:
            fig.write_image(filename, **kwargs)
