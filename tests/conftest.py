import os
from pathlib import Path
import subprocess
import sys


def pytest_sessionstart(session):
    print('Building C extension before testing...')

    project_root = Path(__file__).parent.parent

    # Run: python -m build --wheel --no-isolation
    subprocess.run(
        [sys.executable, "-m", "build", "--wheel", "--no-isolation"],
        cwd=project_root,
        check=True
    )

    # Install the wheel into the current environment
    dist_dir = project_root / "dist"
    wheels = [f for f in dist_dir.iterdir() if str(f).endswith(".whl")]
    if wheels:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "--force-reinstall", os.path.join(dist_dir, wheels[-1])],
            check=True
        )
