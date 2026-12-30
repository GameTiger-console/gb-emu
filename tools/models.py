"""Write the 3D model of the Game Boy icon as an OBJ file, built from cubes.

Usage: models.py
"""
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "sdk" / "tools"))
from objmodel import INK, RED, Model, write  # noqa: E402

OUTPUT_DIR = ROOT_DIR / "assets" / "models"


def gameboy():
    m = Model().round(0, 0, 0, 12, 18, 4, 0xe4e2dc).round(1, 9, 4, 10, 8, 1, 0x6c7088)
    m.box(3, 10, 5, 6, 6, 1, 0x8fce3c).art(["l.....", "ll...."], {"l": 0xc4ee78}, 3, 14, 5)
    m.box(1, 14, 5, 1, 1, 1, RED)
    m.box(2, 4, 4, 1, 3, 1, INK).box(1, 5, 4, 3, 1, 1, INK)
    m.box(9, 6, 4, 2, 2, 1, 0xd03468).box(6, 4, 4, 2, 2, 1, 0xd03468)
    return m.box(3, 1, 4, 2, 1, 1, 0x9a9cac).box(6, 1, 4, 2, 1, 1, 0x9a9cac)


if __name__ == "__main__":
    write(OUTPUT_DIR, "gameboy", gameboy())
