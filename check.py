import importlib
from pathlib import Path

for path in sorted(Path("parts").glob("*.py")):
    print(path.stem, importlib.import_module(f"parts.{path.stem}").TEXT)
