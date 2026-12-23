"""Rebuild all cases from any working directory, then verify the published evidence."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


if __name__ == "__main__":
    for script in sorted(ROOT.glob("[0-9][0-9]-*/analysis.py")):
        print(f"Building {script.parent.name}", flush=True)
        subprocess.run([sys.executable, str(script)], check=True)
    subprocess.run([sys.executable, str(ROOT / "dashboard" / "export.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "dashboard" / "ads_library.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "verify.py")], check=True)
