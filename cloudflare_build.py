import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parent
requirements = root / "requirements.txt"
uv = shutil.which("uv")
uv_command = [uv] if uv else [sys.executable, "-m", "uv"]

with tempfile.TemporaryDirectory(dir=root.parent) as temp:
    backup = Path(temp)
    moved = []

    def move_out(path):
        if path.exists():
            target = backup / path.name
            shutil.move(str(path), str(target))
            moved.append((target, path))

    try:
        move_out(requirements)
        subprocess.run(
            [*uv_command, "run",
             "pywrangler", "sync"],
            cwd=root,
            check=True
        )

        move_out(root / ".venv")
        move_out(root / ".venv-workers")

        npx = "npx.cmd" if sys.platform == "win32" else "npx"
        subprocess.run(
            [npx, "--yes", "wrangler@4.177.0", "deploy"] + ([] if "--deploy" in sys.argv else ["--dry-run"]),
            cwd=root,
            check=True
        )
    finally:
        for source, destination in reversed(moved):
            shutil.move(str(source), str(destination))



