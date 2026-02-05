"""Build script to package checklist_app.py into a Windows .exe using PyInstaller."""

import subprocess
import sys


def build():
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--windowed",
        "--name", "Checklist",
        "--clean",
        "checklist_app.py",
    ]
    print("Running:", " ".join(cmd))
    subprocess.check_call(cmd)
    print("\nBuild complete! Executable is in the dist/ folder.")


if __name__ == "__main__":
    build()
