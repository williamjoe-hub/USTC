"""Compatibility entry point for generating the updated register and survey."""
from pathlib import Path
import runpy

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).with_name("audit.py")), run_name="__main__")
