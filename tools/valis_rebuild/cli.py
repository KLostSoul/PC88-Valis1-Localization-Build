"""Disk A RAM-font build and verification."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import tempfile

from .d88 import D88Image
from .errors import BuildError
from .ips import apply_ips
from .pipeline import build_disk


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _resolve_hashed_input(path: Path, *, expected_hash: str, expected_size: int,
                          label: str, suffix: str) -> Path:
    """Accept a file path or locate one matching input in a directory by content hash."""
    path = path.resolve()
    if path.is_file():
        if path.stat().st_size != expected_size or _sha256(path) != expected_hash:
            raise BuildError(f"{label}가 기준 크기·SHA-256과 다릅니다: {path}")
        return path
    if not path.is_dir():
        raise BuildError(f"{label} 입력 파일이나 폴더를 찾을 수 없습니다: {path}")

    candidates = sorted(
        item for item in path.iterdir()
        if item.is_file()
    )
    matches = []
    for candidate in candidates:
        try:
            if candidate.stat().st_size == expected_size and _sha256(candidate) == expected_hash:
                matches.append(candidate.resolve())
        except OSError as exc:
            raise BuildError(f"{label} 후보를 읽을 수 없습니다: {candidate}") from exc
    if not matches:
        raise BuildError(
            f"{path}에서 기준 {label}을 찾지 못했습니다 "
            f"(크기={expected_size}, sha256={expected_hash})"
        )
    return matches[0]


def _resolve_unique_file(path: Path, *, label: str, suffix: str) -> Path:
    """Accept a file or the only matching extension in a directory."""
    path = path.resolve()
    if path.is_file():
        return path
    if not path.is_dir():
        raise BuildError(f"{label} 파일이나 폴더를 찾을 수 없습니다: {path}")
    candidates = sorted(
        item.resolve() for item in path.iterdir()
        if item.is_file() and item.suffix.lower() == suffix.lower()
    )
    if len(candidates) != 1:
        raise BuildError(f"{path}에서 {label} 파일을 하나로 특정할 수 없습니다: {len(candidates)}개")
    return candidates[0]


def command_export_original(args: argparse.Namespace) -> dict:
    baseline = json.loads((repo_root() / "source/release-baseline.json").read_text(encoding="utf-8"))
    source = _resolve_hashed_input(
        Path(args.d88), expected_hash=baseline["input"]["d88_sha256"],
        expected_size=baseline["input"]["d88_size"], label="D88", suffix=".d88",
    )
    image = D88Image.read(source)
    output = Path(args.out).resolve()
    image.export(output)
    result = {
        "command": "export-original",
        "source_sha256": image.sha256(),
        "source_size": len(image.data),
        "sector_count": len(image.sectors),
        "flat_payload_size": len(image.flatten_payload()),
        "output": str(output),
        "source_rows_created": 0,
        "status": "OK",
    }
    _write_json(output / "export-report.json", result)
    return result


def command_build_d88(args: argparse.Namespace) -> dict:
    root = repo_root()
    baseline = json.loads((root / "source/release-baseline.json").read_text(encoding="utf-8"))
    source = _resolve_hashed_input(
        Path(args.d88), expected_hash=baseline["input"]["d88_sha256"],
        expected_size=baseline["input"]["d88_size"], label="D88", suffix=".d88",
    )
    return {"command": getattr(args, "command", "build"), **build_disk(root, source, Path(args.out).resolve())}


def _verify_ips(image_path: Path, original_path: Path, *, required: bool) -> dict | None:
    patch_path = image_path.with_suffix(".ips")
    if not patch_path.exists() and not required:
        return None
    if not patch_path.is_file():
        raise BuildError(f"IPS 파일을 찾을 수 없습니다: {patch_path}")
    patch_bytes = patch_path.read_bytes()
    if apply_ips(original_path.read_bytes(), patch_bytes) != image_path.read_bytes():
        raise BuildError(f"IPS 재적용 결과가 출력 이미지와 다릅니다: {patch_path}")
    return {"path": str(patch_path), "sha256": hashlib.sha256(patch_bytes).hexdigest(),
            "size": len(patch_bytes), "reapplied_matches_output": True}


def command_verify(args: argparse.Namespace) -> dict:
    root = repo_root()
    baseline = json.loads((root / "source/release-baseline.json").read_text(encoding="utf-8"))
    source = _resolve_unique_file(Path(args.d88), label="D88 output", suffix=".d88")
    image = D88Image.read(source)
    result = {"command": "verify", "release": baseline["release"], "path": str(source), "sha256": image.sha256(),
              "size": len(image.data), "sector_count": len(image.sectors),
              "flat_payload_size": len(image.flatten_payload()), "status": "OK"}
    original_d88 = _resolve_hashed_input(
        Path(args.original_d88), expected_hash=baseline["input"]["d88_sha256"],
        expected_size=baseline["input"]["d88_size"], label="original D88", suffix=".d88",
    )
    with tempfile.TemporaryDirectory(prefix="valis-verify-") as directory:
        expected = build_disk(root, original_d88, Path(directory))
        if result["sha256"] != expected["output"]["sha256"]:
            raise BuildError("D88 출력이 현재 소스의 빌드 결과와 다릅니다")
    result["matches_current_source"] = True
    disk_ips = _verify_ips(source, original_d88, required=Path(args.d88).is_dir())
    if disk_ips is not None:
        result["ips"] = disk_ips
    if args.report:
        _write_json(Path(args.report).resolve(), result)
    return result


def command_compare(args: argparse.Namespace) -> dict:
    built = _resolve_unique_file(Path(args.built), label="built D88", suffix=".d88")
    reference = _resolve_unique_file(Path(args.reference), label="reference D88", suffix=".d88")
    built_image = D88Image.read(built)
    reference_image = D88Image.read(reference)
    if len(built_image.data) != len(reference_image.data):
        raise BuildError("빌드 결과와 비교용 D88의 크기가 다릅니다")
    changed = sum(a != b for a, b in zip(built_image.data, reference_image.data))
    result = {"command": "compare", "reference_role": "comparison_only",
              "built_sha256": built_image.sha256(), "reference_sha256": reference_image.sha256(),
              "different_file_bytes": changed, "status": "OK"}
    if args.fail_on_diff and changed:
        raise BuildError(f"비교에 실패했습니다. 다른 바이트 수: {changed}")
    if args.report:
        _write_json(Path(args.report).resolve(), result)
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="valis-rebuild",
        description="바리스 1 디스크 A RAM 한글판",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    export = sub.add_parser("export-original", help="원본 D88 구조를 읽기 전용으로 내보내기")
    export.add_argument("--d88", required=True, help="원본 D88 파일 또는 SHA-256으로 찾을 후보 폴더")
    export.add_argument("--out", default="build/export-original", help="구조 보고서 출력 디렉터리")
    export.set_defaults(handler=command_export_original)
    build_d88 = sub.add_parser("build", aliases=["build-d88"], help="디스크 A 한글판과 IPS 생성")
    build_d88.add_argument("--d88", required=True, help="원본 D88 파일 또는 SHA-256으로 찾을 후보 폴더")
    build_d88.add_argument("--out", default="output", help="출력 디렉터리")
    build_d88.add_argument("--ram-font", action="store_true", help=argparse.SUPPRESS)
    build_d88.set_defaults(handler=command_build_d88)
    verify = sub.add_parser("verify", help="출력 D88과 IPS 재적용 검증")
    verify.add_argument("--d88", required=True, help="검증할 D88 경로")
    verify.add_argument("--ram-font", action="store_true", help=argparse.SUPPRESS)
    verify.add_argument("--original-d88", default="import", help="검증에 사용할 원본 D88 입력")
    verify.add_argument("--report", help="검증 보고서 JSON 경로")
    verify.set_defaults(handler=command_verify)
    compare = sub.add_parser("compare", help="로컬 비교용 완료본과 바이트 차이 확인")
    compare.add_argument("--built", required=True, help="빌드한 D88 경로")
    compare.add_argument("--reference", required=True, help="로컬에만 존재하는 비교용 D88 경로")
    compare.add_argument("--report", help="비교 보고서 JSON 경로")
    compare.add_argument("--fail-on-diff", action="store_true", help="차이가 있으면 실패 코드 반환")
    compare.set_defaults(handler=command_compare)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = args.handler(args)
    except (BuildError, OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
