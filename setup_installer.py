import os
import sys
from pathlib import Path

from setuptools import setup

APP_NAME = "OutfitPresentationGenerator"
APP_MAIN = "main.py"

if os.name == "nt":
    try:
        import pyinstaller_mock  # type: ignore
    except Exception:
        pass

setup(
    name=APP_NAME,
    version="1.0.0",
    py_modules=["main"],
)
