import hmac
from fastapi import Header, HTTPException
from .config import get_settings


def require_api_key(x_api_key: str | None = Header(default=None)) -> None:
    expected = get_settings().api_key
    if not x_api_key or not hmac.compare_digest(expected, x_api_key):
        raise HTTPException(status_code=401, detail="A valid X-API-Key header is required.")


def validate_patch_paths(diff: str) -> list[str]:
    paths = []
    for line in diff.splitlines():
        if line.startswith(("+++ ", "--- ")):
            raw = line[4:].split("\t", 1)[0]
            if raw == "/dev/null":
                continue
            path = raw.removeprefix("a/").removeprefix("b/")
            if path.startswith("/") or ".." in path.split("/") or "\\" in path:
                raise ValueError(f"Unsafe patch path: {path}")
            if path.startswith((".github/workflows/", ".git/", ".env")):
                raise ValueError(f"Protected path cannot be modified: {path}")
            if path not in paths:
                paths.append(path)
    if not paths:
        raise ValueError("No valid file paths were found in the patch.")
    return paths
