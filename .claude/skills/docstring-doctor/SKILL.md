---
name: docstring-doctor
description: >-
  Writes and fixes Python docstrings in Google, NumPy, or Sphinx style
  with argument, return, and exception sections. Use when the user asks
  to document, add docstrings to, find missing docstrings in, or improve
  docstrings in a Python function, class, module, or package.
---

When adding or rewriting a docstring:

1. Open with a one-line summary in the imperative mood, ending with a
   period. Write "Return the total.", not "Returns the total."
2. Document every parameter, the return value, and every exception that
   callers should expect. Leave out any section that doesn't apply.
3. Name the type of every parameter and return value. Skip `self` and
   `cls`.
4. Keep the code unchanged. Only add or replace docstrings.
5. Show the updated code, not a description of the changes.

## Choose the style

Pick the docstring style in this order:

1. The style the user names.
2. The style of existing docstrings in the same file or package.
3. Google style.

Then read exactly one of these files before writing:

- Google style: [references/google.md](references/google.md)
- NumPy style: [references/numpy.md](references/numpy.md)
- Sphinx style: [references/sphinx.md](references/sphinx.md)
