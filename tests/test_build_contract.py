import argparse
from tools.valis_rebuild.outputs import publish_outputs
import hashlib
import json
from pathlib import Path
import shutil
import re
import subprocess
import struct
import tempfile
import unittest
from unittest.mock import patch
import zlib

from tools.valis_rebuild import cli
from tools.valis_rebuild.d88 import D88Image
from tools.valis_rebuild.errors import BuildError
from tools.valis_rebuild.logo import (
    lint_logo_inputs, _read_source_map, _read_ram_map, load_binary_png_rows,
    decode_061f_planes, decode_05ce_columns,
    EncodedLogo, LogoBuildPlan, apply_logo_build,
)
from tests.media_inputs import ROOT, original_media


ORIGINAL_D88 = original_media("d88")

def source_copy(destination):
    for folder in ("source", "tools"):
        shutil.copytree(ROOT / folder, destination / folder, ignore=shutil.ignore_patterns("__pycache__"))


def write_binary_png(path, rows):
    def chunk(kind, payload):
        return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", zlib.crc32(kind + payload) & 0xFFFFFFFF)
    width, height = len(rows[0]) * 8, len(rows)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" +
                    chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 1, 0, 0, 0, 0)) +
                    chunk(b"IDAT", zlib.compress(b"".join(b"\0" + bytes(row) for row in rows))) +
                    chunk(b"IEND", b""))


class SourceFailureTests(unittest.TestCase):

    def test_document_links_and_declared_repository_references_exist(self):
        for path in ROOT.rglob("*.md"):
            if any(part in {"archive", ".git", "import", "output", "결과", "build"} for part in path.relative_to(ROOT).parts):
                continue
            content = path.read_text(encoding="utf-8")
            references = re.findall(r"\[[^\]]*\]\(([^)]+)\)", content)
            references += re.findall(r'<img[^>]+src="([^"]+)"', content)
            for reference in references:
                if reference.startswith(("https://", "http://", "#", "mailto:")):
                    continue
                target = (path.parent / reference.strip("<>").split("#", 1)[0]).resolve()
                self.assertTrue(target.exists(), (path, reference))

    def test_local_media_and_outputs_are_ignored_in_all_suffix_casings(self):
        paths = ["fixture.d88", "fixture.D88", "fixture.rOm", "fixture.RoM", "fixture.IpS",
                 "fixture.zIp", "fixture.BIN", "import/fixture", "output/fixture", "결과/fixture"]
        result = subprocess.run(["git", "-c", "core.quotepath=false", "check-ignore", "--stdin"],
                                input=("\n".join(paths) + "\n").encode("utf-8"),
                                cwd=ROOT, capture_output=True, check=True)
        self.assertEqual(set(result.stdout.decode("utf-8").splitlines()), set(paths))

    def test_png_missing_iend_and_column_overflow_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            image = Path(directory) / "fixture.png"
            write_binary_png(image, [[0]])
            image.write_bytes(image.read_bytes()[:-12])
            with self.assertRaises(BuildError):
                load_binary_png_rows(image, 8, 1, 1)
        with self.assertRaises(BuildError):
            decode_05ce_columns(bytes([5, 2, 0, 255]), 1, 2)


@unittest.skipUnless(ORIGINAL_D88.is_file(), "original media is not supplied")
class MediaContractTests(unittest.TestCase):
    def test_logo_sector_mapping_must_match_actual_original_sector(self):
        group = _read_source_map(ROOT)[0]
        row = _read_ram_map(ROOT)[group.base]
        logo = EncodedLogo("sector-check", group.base, bytes([int(row["stored_byte"], 16)]), "061F", (), "png_encoded")
        original = ORIGINAL_D88.read_bytes()
        valid = apply_logo_build(D88Image.parse(original), LogoBuildPlan((logo,), {group.base: row}))
        self.assertEqual(valid["writes"], 1)
        for field in ("d88_c", "d88_h", "d88_r", "sector_raw_base", "raw_index"):
            corrupted = dict(row)
            corrupted[field] = f"{int(row[field], 16) + 1:X}"
            with self.subTest(field=field), self.assertRaisesRegex(BuildError, "disagrees with D88 sector"):
                apply_logo_build(D88Image.parse(original), LogoBuildPlan((logo,), {group.base: corrupted}))

    def test_failed_publication_rolls_back_first_output(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            output, staging = root / "output", root / "staging"
            output.mkdir()
            staging.mkdir()
            reports = []
            for filename in ("disk.d88", "disk.ips"):
                (output / filename).write_bytes(b"previous")
                (staging / filename).write_bytes(b"new")
                reports.append({"output": {"path": str(staging / filename)}})
            replace = Path.replace
            def fail_second(path, target):
                if path == staging / "disk.ips":
                    raise PermissionError("simulated locked output")
                return replace(path, target)
            with patch.object(Path, "replace", fail_second):
                with self.assertRaises(PermissionError):
                    publish_outputs(tuple(reports), output, set())
            self.assertTrue(all(path.read_bytes() == b"previous" for path in output.iterdir()))

    def test_original_resolution_uses_contents_and_accepts_identical_copies(self):
        with tempfile.TemporaryDirectory(prefix="final-") as directory:
            root = Path(directory)
            first = root / "completed.data"
            shutil.copyfile(ORIGINAL_D88, first)
            shutil.copyfile(first, root / "duplicate.unknown")
            data = first.read_bytes()
            selected = cli._resolve_hashed_input(root, expected_hash=hashlib.sha256(data).hexdigest(),
                                                  expected_size=len(data), label="D88", suffix=".d88")
            self.assertEqual(selected.read_bytes(), data)

    def test_corrupt_d88_header_and_duplicate_component_write_are_rejected(self):
        data = ORIGINAL_D88.read_bytes()
        for offset, replacement in ((0x1C, 1), (0x24, int.from_bytes(data[0x20:0x24], "little"))):
            corrupt = bytearray(data)
            struct.pack_into("<I", corrupt, offset, replacement)
            with self.assertRaises(BuildError):
                D88Image.parse(corrupt)
        image = D88Image.parse(data)
        offset = image.sectors[0].data_offset
        image.write_data(offset, b"\0")
        with self.assertRaises(BuildError):
            image.write_data(offset, b"\0")

    def test_every_logo_png_edit_builds_and_roundtrips_from_output(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source_copy(root)
            with patch.object(cli, "repo_root", return_value=root):
                baseline_result = cli.command_build_d88(argparse.Namespace(
                    d88=str(ORIGINAL_D88), out=str(root / "output")))
            baseline = Path(baseline_result["output"]["path"]).read_bytes()
            groups = _read_source_map(root)
            ram_map = _read_ram_map(root)
            saved_images = {}
            edited_rows = {}
            try:
                for group in groups:
                    for image in group.images:
                        saved_images[image.path] = image.path.read_bytes()
                        rows = load_binary_png_rows(image.path, group.width_pixels, group.height, group.width_bytes)
                        rows[0][0] ^= 0x80 >> (len(saved_images) - 1)
                        edited_rows[image.target] = rows
                        write_binary_png(image.path, rows)
                self.assertEqual(set(lint_logo_inputs(root)["edited_pngs"]), set(edited_rows))
                with patch.object(cli, "repo_root", return_value=root):
                    result = cli.command_build_d88(argparse.Namespace(
                        d88=str(ORIGINAL_D88), out=str(root / "output")))
                self.assertEqual(result["status"], "OK")
                self.assertFalse(result["exact_release_match"])
                built = Path(result["output"]["path"]).read_bytes()
                allowed = set()
                for group in groups:
                    encoded = bytearray()
                    for address in range(group.base, group.base + group.length):
                        mapping = ram_map[address]
                        offset = int(mapping["raw_file_offset"], 16)
                        allowed.add(offset)
                        de = 0x400 - int(mapping["raw_index"], 16)
                        encoded.append((built[offset] - (de >> 8) - (de & 255) +
                                        0x40 - int(mapping["d88_c"], 16)) & 255)
                    if group.encoder == "061F":
                        actual = decode_061f_planes(bytes(encoded), group.width_bytes, group.height,
                                                    tuple(item.plane for item in group.images))
                        for image in group.images:
                            self.assertEqual(actual[image.plane], edited_rows[image.target])
                    else:
                        actual = decode_05ce_columns(bytes(encoded), group.width_bytes, group.height)
                        self.assertEqual(actual, edited_rows[group.images[0].target])
                self.assertTrue({i for i, (a, b) in enumerate(zip(baseline, built)) if a != b} <= allowed)
                with patch.object(cli, "repo_root", return_value=root):
                    verified = cli.command_verify(argparse.Namespace(
                        d88=str(root / "output"),
                        original_d88=str(ORIGINAL_D88), report=None))
                self.assertTrue(verified["matches_current_source"])
                self.assertEqual(len(list((root / "output").iterdir())), 2)
            finally:
                for path, content in saved_images.items():
                    path.write_bytes(content)


if __name__ == "__main__":
    unittest.main()
