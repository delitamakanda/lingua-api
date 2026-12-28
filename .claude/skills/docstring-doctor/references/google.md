# Google Style

Sections use a heading followed by an indented block. Names come first,
then the type in parentheses, then a description.

    def restock(items, name, quantity):
        """Add stock for one item and return its new count.

        Args:
            items (dict[str, int]): Current stock, keyed by item name.
            name (str): The item to restock.
            quantity (int): How many units to add. Must be positive.

        Returns:
            int: The item's count after restocking.

        Raises:
            ValueError: If quantity is zero or negative.
        """

Rules:

- Sections, in this order: `Args:`, then `Returns:` (or `Yields:` for
  generators), then `Raises:`.
- Indent section contents by four spaces.
- Describe class attributes in an `Attributes:` section of the class
  docstring, not in `__init__`.
- Google's guide accepts descriptive ("Adds stock.") or imperative
  ("Add stock.") summaries as long as a file is consistent. This skill
  always uses the imperative mood, following PEP 257.
