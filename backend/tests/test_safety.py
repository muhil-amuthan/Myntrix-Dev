import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pytest
from app.security import validate_patch_paths


def test_accepts_source_file():
    patch = "--- a/src/main.py\n+++ b/src/main.py\n"
    assert validate_patch_paths(patch) == ["src/main.py"]


@pytest.mark.parametrize("path", ["../secret", "/etc/passwd", ".env", ".github/workflows/deploy.yml"])
def test_rejects_protected_paths(path):
    patch = f"--- a/{path}\n+++ b/{path}\n"
    with pytest.raises(ValueError):
        validate_patch_paths(patch)
