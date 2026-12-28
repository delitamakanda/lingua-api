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


def python_files(paths, on_error):
    """Yield the .py files behind each path, skipping hidden folders."""
    for path in map(Path, paths):
        if path.is_file():
            yield path
        elif path.is_dir():
            for root, dirs, files in path.walk(on_error=on_error):
                dirs[:] = sorted(d for d in dirs if not d.startswith("."))
                for name in sorted(files):
                    if name.endswith(".py"):
                        yield root / name
        else:
            on_error(f"{path}: not found")

def main(paths):
    """Print every undocumented definition and return an exit status."""
    total = 0
    skipped = []

    def skip(problem):
        """Report a path that couldn't be scanned."""
        print(f"skipped: {problem}")
        skipped.append(problem)

    for path in python_files(paths, skip):
        try:
            tree = ast.parse(path.read_bytes(), str(path))
        except (OSError, SyntaxError, ValueError) as error:
            skip(f"{path}: {error}")
            continue
        for line, kind, name in find_undocumented(tree, path.stem):
            print(f"{path}:{line}: {kind} {name}")
            total += 1
    print(f"{total} undocumented, {len(skipped)} skipped")
    return 1 if total or skipped else 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: find_undocumented.py <file or folder> ...")
    sys.exit(main(sys.argv[1:]))
