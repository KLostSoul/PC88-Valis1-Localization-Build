"""Assemble the RAM-font Disk A and verify its IPS against the original."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tempfile

from .d88 import D88Image
from .ips import apply_ips, encode_ips
from .outputs import publish_outputs
from .logo import apply_logo_build, prepare_logo_build


def source_tree_hash(root: Path) -> str:
    digest = hashlib.sha256()
    source_root = root / "source"
    for path in sorted(p for p in source_root.rglob("*") if p.is_file()):
        digest.update(path.relative_to(root).as_posix().encode("utf-8"))
        digest.update(b"\0")
        content = path.read_bytes()
        if path.suffix.lower() in {".md", ".json", ".jsonl", ".csv", ".txt", ".asm"}:
            content = content.replace(b"\r\n", b"\n")
        digest.update(content)
    return digest.hexdigest()


def _baseline(root: Path) -> dict:
    return json.loads((root / "source/release-baseline.json").read_text(encoding="utf-8"))


def _write_build_outputs(output: Path, original: bytes, target: bytes, input_path: Path) -> dict:
    ips_bytes = encode_ips(original, target)
    if apply_ips(original, ips_bytes) != target:
        raise ValueError("IPS를 원본에 적용한 결과가 빌드 출력과 다릅니다")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".valis-build-", dir=output.parent) as directory:
        staging = Path(directory)
        image_path = staging / output.name
        ips_path = image_path.with_suffix(".ips")
        image_path.write_bytes(target)
        ips_path.write_bytes(ips_bytes)
        artifacts = {
            "output": {"path": str(image_path), "sha256": hashlib.sha256(target).hexdigest(), "size": len(target)},
            "ips": {"path": str(ips_path), "sha256": hashlib.sha256(ips_bytes).hexdigest(),
                    "size": len(ips_bytes), "reapplied_matches_output": True},
        }
        publish_outputs((artifacts,), output.parent, {input_path.resolve()})
    return artifacts

def build_disk(root: Path, input_path: Path, output_dir: Path) -> dict:
    baseline = _baseline(root)
    original = input_path.read_bytes()
    if (len(original) != baseline["input"]["d88_size"] or
            hashlib.sha256(original).hexdigest() != baseline["input"]["d88_sha256"]):
        raise ValueError("원본 디스크 A의 크기 또는 SHA-256이 다릅니다")
    image = D88Image.parse(original)
    logo_plan = prepare_logo_build(root)
    component_reports = []
    logo_report = apply_logo_build(image, logo_plan)
    if logo_report is not None:
        component_reports.append(logo_report)
    release = baseline["release"]
    if not release.startswith("V.") or not release[2:].isdecimal():
        raise ValueError("Invalid Disk A release identifier")
    name = f"valis_disk_a_{release}"
    from .ramfont import convert
    image = D88Image.parse(bytes(convert(image.data, root)))
    component_reports.append({"component": "event_ram_font"})
    output = output_dir / (name + ".d88")
    if output.resolve() == input_path.resolve():
        raise ValueError("D88 output would overwrite the original input")
    expected_hash = baseline["output"]["ram_sha256"]
    exact_release_match = image.sha256() == expected_hash
    D88Image.parse(image.data)
    artifacts = _write_build_outputs(output, original, bytes(image.data), input_path)
    log = {
        "schema": "valis-reproduction-log/v1",
        "kind": "d88",
        "release": release,
        "ips_release_match": artifacts["ips"]["sha256"] == baseline["output"]["ips_sha256"],
        "input": {"path": str(input_path), "sha256": hashlib.sha256(original).hexdigest()},
        "source_tree_sha256": source_tree_hash(root),
        "component_reports": component_reports,
        **artifacts,
        "structure": {"sectors": len(image.sectors), "flat_payload": len(image.flatten_payload())},
        "expected_output_sha256": expected_hash,
        "exact_release_match": exact_release_match,
        "status": "OK",
    }
    return log
