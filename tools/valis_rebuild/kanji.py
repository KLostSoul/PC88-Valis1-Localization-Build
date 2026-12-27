"""Read 16x16 glyphs for the Disk A RAM font."""
from pathlib import Path

from .errors import BuildError

def read_visual_txt(path: Path) -> bytes:
    if not path.is_file():
        raise BuildError(f"missing KANJI visual TXT source: {path}")
    lines = [line.rstrip("\r\n") for line in path.read_text(encoding="utf-8").splitlines()
             if not line.startswith(";") and line.strip()]
    if len(lines) != 16 or any(len(line) != 16 for line in lines):
        raise BuildError(f"KANJI source must contain exactly 16x16 cells: {path}")
    if any(char not in "■□" for line in lines for char in line):
        raise BuildError(f"KANJI source contains a non-bitmap cell: {path}")
    output = bytearray()
    for line in lines:
        bits = int("".join("1" if char == "■" else "0" for char in line), 2)
        output.extend(((bits >> 8) & 0xFF, bits & 0xFF))
    return bytes(output)
