"""Report modules, functions, classes, and methods without docstrings."""

import ast
import sys
from pathlib import Path

DEFINITIONS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)

def find_undocumented(tree, module_name):
    """Yield (line, kind, name) for each definition without a docstring."""
    if ast.get_docstring(tree) is None:
        yield 1, "module", module_name

    def visit(parent, prefix, in_class):
        """Yield undocumented definitions below parent."""
        for node in ast.iter_child_nodes(parent):
            if isinstance(node, ast.expr):
                continue
            if not isinstance(node, DEFINITIONS):
                yield from visit(node, prefix, in_class)
                continue
            name = prefix + node.name
            if isinstance(node, ast.ClassDef):
                kind = "class"
            elif in_class:
                kind = "method"
            else:
                kind = "function"
            if ast.get_docstring(node) is None:
                yield node.lineno, kind, name
            yield from visit(node, name + ".", kind == "class")

    yield from visit(tree, "", False)
