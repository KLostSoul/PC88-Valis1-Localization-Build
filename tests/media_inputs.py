import hashlib
import json
import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def original_media(kind: str) -> Path:
    baseline = json.loads((ROOT / "source/release-baseline.json").read_text(encoding="utf-8"))["input"]
    if kind != "d88":
        raise ValueError(kind)
    override = os.environ.get("VALIS_ORIGINAL_D88")
    candidates = [Path(override)] if override else sorted((ROOT / "import").glob("*"))
    for path in candidates:
        if path.is_file() and path.stat().st_size == baseline["d88_size"]:
            if hashlib.sha256(path.read_bytes()).hexdigest() == baseline["d88_sha256"]:
                return path
    if override:
        raise ValueError(f"original {kind} override does not match the baseline")
    return ROOT / "import" / f".missing-{kind}"
