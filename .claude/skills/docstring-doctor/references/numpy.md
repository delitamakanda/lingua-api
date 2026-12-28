# NumPy Style

Sections use a heading underlined with hyphens. Each parameter gets its
own line in the form `name : type`, with the description indented below.

    def restock(items, name, quantity):
        """Add stock for one item and return its new count.

        Parameters
        ----------
        items : dict[str, int]
            Current stock, keyed by item name.
        name : str
            The item to restock.
        quantity : int
            How many units to add. Must be positive.

        Returns
        -------
        int
            The item's count after restocking.

        Raises
        ------
        ValueError
            If quantity is zero or negative.
        """

Rules:

- Sections, in this order: `Parameters`, then `Returns` (or `Yields`
  for generators), then `Raises`.
- Underline each section heading with hyphens of the same length.
- Put one space on each side of the colon in `name : type`.
- Describe class attributes in an `Attributes` section of the class
  docstring, not in `__init__`.
