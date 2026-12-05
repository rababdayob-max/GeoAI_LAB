import runpy
from pathlib import Path

BASE_DIR = Path(file).resolve().parent
runpy.run_path(str(BASE_DIR / "Src" / "Main.py"), run_name="main")
