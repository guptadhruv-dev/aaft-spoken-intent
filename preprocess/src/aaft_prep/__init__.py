"""AAFT preprocessing for Fluent Speech Commands."""
import os
import sys
from pathlib import Path

# Windows: put the conda env's DLL / tool dirs on PATH so the env's python works without activation.
if sys.platform == "win32":
    _p = Path(sys.executable).parent
    _dirs = [_p, _p / "Library/mingw-w64/bin", _p / "Library/usr/bin", _p / "Library/bin", _p / "Scripts"]
    os.environ["PATH"] = os.pathsep.join(str(d) for d in _dirs if d.exists()) + os.pathsep + os.environ["PATH"]
