"""Run a notebook in a fresh in-process IPython kernel when networking is unavailable."""

import sys
from pathlib import Path

import nbformat
from ipykernel.inprocess.manager import InProcessKernelManager

path = Path(sys.argv[1]).resolve()
book = nbformat.read(path, 4)
nbformat.validate(book)
manager = InProcessKernelManager()
manager.start_kernel()
try:
    for cell in book.cells:
        if cell.cell_type == "code":
            result = manager.kernel.shell.run_cell(cell.source)
            result.raise_error()
finally:
    manager.shutdown_kernel()
print(path.name, "PASS")
