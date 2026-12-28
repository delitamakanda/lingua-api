---
name: docstring-doctor
description: >-
  Writes and fixes Python docstrings in Google style with Args, Returns,
  and Raises sections. Use when the user asks to document, add docstrings
  to, or improve docstrings in a Python function, class, or module.
---

When adding or rewriting a docstring:

1. Open with a one-line summary in the imperative mood, ending with a
   period. Write "Return the total.", not "Returns the total."
2. Add `Args:`, `Returns:`, and `Raises:` sections in Google style. Leave
   out any section that doesn't apply.
3. Name the type of every parameter and return value. Skip `self` and
   `cls`.
4. Keep the code unchanged. Only add or replace docstrings.
5. Show the updated code, not a description of the changes.
