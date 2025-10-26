"""
Base layer class for ppplot geometric objects.
"""


class Layer:
    """
    Base class for all geometric objects (geoms).

    A layer represents a geometric representation of data, such as points,
    lines, bars, etc.

    Parameters
    ----------
    mapping : aes, optional
        Aesthetic mappings for this layer
    data : DataFrame, optional
        Data for this layer (if different from the main plot data)
    **kwargs : dict
        Additional parameters for the layer
    """

    def __init__(self, mapping=None, data=None, **kwargs):
        self.mapping = mapping
        self.data = data
        self.params = kwargs

    def render(self, plot_data, plot_mapping):
        """
        Render this layer to a Plotly trace.

        Parameters
        ----------
        plot_data : DataFrame
            The main plot data
        plot_mapping : aes
            The main plot aesthetic mappings

        Returns
        -------
        list
            List of Plotly trace objects
        """
        raise NotImplementedError("Subclasses must implement render()")

    def __repr__(self):
        return f"{self.__class__.__name__}()"
