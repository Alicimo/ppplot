"""
Aesthetic mappings for ppplot.

This module provides the aes() function for defining aesthetic mappings
between data columns and visual properties.
"""


class aes:
    """
    Aesthetic mappings that describe how variables in the data are mapped to visual properties.

    Parameters
    ----------
    x : str, optional
        Variable mapped to x-axis
    y : str, optional
        Variable mapped to y-axis
    color : str, optional
        Variable mapped to color
    size : str, optional
        Variable mapped to size
    alpha : str, optional
        Variable mapped to transparency
    shape : str, optional
        Variable mapped to marker shape
    **kwargs : dict
        Additional aesthetic mappings

    Examples
    --------
    >>> aes(x='column1', y='column2')
    >>> aes(x='column1', y='column2', color='category')
    """

    def __init__(self, x=None, y=None, color=None, size=None, alpha=None, shape=None, **kwargs):
        self.x = x
        self.y = y
        self.color = color
        self.size = size
        self.alpha = alpha
        self.shape = shape

        # Store any additional mappings
        for key, value in kwargs.items():
            setattr(self, key, value)

    def __repr__(self):
        mappings = []
        for key, value in self.__dict__.items():
            if value is not None:
                mappings.append(f"{key}={value}")
        return f"aes({', '.join(mappings)})"

    def update(self, other):
        """
        Update aesthetic mappings with values from another aes object.

        Parameters
        ----------
        other : aes
            Another aes object to merge with this one

        Returns
        -------
        aes
            New aes object with combined mappings
        """
        if other is None:
            return self

        new_aes = aes()
        # Copy current mappings
        for key, value in self.__dict__.items():
            setattr(new_aes, key, value)

        # Override with other's mappings
        for key, value in other.__dict__.items():
            if value is not None:
                setattr(new_aes, key, value)

        return new_aes
