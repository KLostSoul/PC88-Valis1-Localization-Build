from pathlib import Path
import hashlib
import unittest

from tests.media_inputs import original_media



class RamFontTests(unittest.TestCase):
    def test_verified_event_images(self):
        root = Path(__file__).resolve().parents[1]
        from tempfile import TemporaryDirectory
        from tools.valis_rebuild.cli import build_parser
        source = original_media("d88")
        expected = "8481cbc1e9345288ad745b4dd7e5126e4528112e131ccaaf047c310ab90a5878"
        with TemporaryDirectory() as out:
            args = build_parser().parse_args(["build", "--d88", str(source), "--out", out])
            report = args.handler(args)
            self.assertEqual(report["command"], "build")
            self.assertEqual(report["release"], "V.103")
            self.assertEqual(report["ips"]["sha256"],
                             "7664aa952449f5c0c1f2bb9b0f0723fe6c5cfbcfd92b8907c3580e2d407c73fa")
            self.assertEqual(Path(report["output"]["path"]), Path(out) / "valis_disk_a_V.103.d88")
            self.assertEqual(Path(report["ips"]["path"]), Path(out) / "valis_disk_a_V.103.ips")
            self.assertEqual({p.name for p in Path(out).iterdir()},
                             {"valis_disk_a_V.103.d88", "valis_disk_a_V.103.ips"})
            self.assertEqual(report["expected_output_sha256"], expected)
            self.assertTrue(report["exact_release_match"])
            self.assertTrue(report["ips_release_match"])
            args = build_parser().parse_args(["verify", "--d88", out,
                                              "--original-d88", str(source)])
            verified = args.handler(args)
            self.assertEqual(verified["release"], report["release"])
            self.assertTrue(verified["matches_current_source"])
            self.assertTrue(verified["ips"]["reapplied_matches_output"])
            built = (Path(out) / "valis_disk_a_V.103.d88").read_bytes()
        self.assertEqual(hashlib.sha256(built).hexdigest(), expected)

    def test_disk_only_cli(self):
        from tools.valis_rebuild.cli import build_parser
        parser = build_parser()
        for cmd in ("build", "build-d88", "verify"):
            args = parser.parse_args([cmd, "--d88", "import"])
            self.assertEqual(set(vars(args)) - {"handler", "command", "d88", "out", "report",
                                                "original_d88", "ram_font"}, set())


    def test_speech_and_bounds(self):
        from tempfile import TemporaryDirectory
        from tools.valis_rebuild.assembly import script
        import shutil
        with TemporaryDirectory() as folder:
            root = Path(folder)
            src = root / "source/asm/scripts"
            shutil.copytree(Path(__file__).resolve().parents[1] / "source/asm", root / "source/asm")
            shutil.copytree(Path(__file__).resolve().parents[1] / "tools/wla_dx_v10.8",
                            root / "tools/wla_dx_v10.8")
            path = src / "event1.asm"
            path.write_text('SPEECH "가"\nTEXT "가 "\nPUNCT "。"\nREST\nEND_EVENT', encoding="utf8")
            data, chars = script(root, "event1", {"가"}, 11)
            self.assertEqual(data.hex(), "008008801812301210110f")
            self.assertEqual(chars, ["가"])
            with self.assertRaisesRegex(ValueError, "11 / 10"):
                script(root, "event1", {"가"}, 10)
            with self.assertRaisesRegex(ValueError, "missing glyph"):
                script(root, "event1", set(), 11)
            path.write_text("LOAD $00\nEND_EVENT")
            with self.assertRaisesRegex(ValueError, "event1.asm:1"):
                script(root, "event1", set(), 11)
            for arg in ("$40", "abc"):
                path.write_text(f"REST {arg}\nEND_EVENT")
                with self.assertRaisesRegex(ValueError, "event1.asm:1"):
                    script(root, "event1", set(), 11)

    def test_asm_controls_and_resource_table(self):
        import shutil
        from tempfile import TemporaryDirectory
        from tools.valis_rebuild.assembly import script, resource_table
        project = Path(__file__).resolve().parents[1]
        with TemporaryDirectory() as folder:
            root = Path(folder)
            for name in ("source/asm", "tools/wla_dx_v10.8"):
                shutil.copytree(project / name, root / name)
            asm = root / "source/asm"
            (asm / "scripts/event1.asm").write_text("CLEAR $01\nREST\nEND_EVENT")
            commands = asm / "commands.asm"
            commands.write_text(commands.read_text("utf8").replace("OP_CLEAR $15", "OP_CLEAR $35")
                                .replace("REST_TOKEN $1110", "REST_TOKEN $1234"), "utf8")
            self.assertEqual(script(root, "event1", {}, 5)[0], bytes.fromhex("35 01 34 12 0f"))
            layout = asm / "layout.asm"
            layout.write_text(layout.read_text("utf8").replace("EventLoad $6000", "EventLoad $6100"), "utf8")
            table = bytearray(1024)
            resource_table(root, table, [0] * 15)
            self.assertEqual(table[0x2b8:0x2c0], bytes.fromhex("0e 03 0c 00 00 61 00 00"))

    def test_overlay_edits(self):
        import shutil
        from tempfile import TemporaryDirectory
        from tools.valis_rebuild.assembly import engine, script
        project = Path(__file__).resolve().parents[1]
        with TemporaryDirectory() as folder:
            root = Path(folder)
            for name in ("source/asm", "tools/wla_dx_v10.8"):
                shutil.copytree(project / name, root / name)
            scripts = root / "source/asm/scripts"
            glyphs = {chr(int(f.name.split("+")[1][:4], 16))
                      for f in (project / "source/kanji").glob("glyph*.txt")}
            with self.subTest("error number"):
                path = scripts / "error07.asm"
                text = path.read_text("utf8").replace("ERROR 0", "ERR 0")
                path.write_text(text, "utf8")
                overlay = bytearray(1024)
                engine(root, "error07", overlay, 0xbb63, error_glyphs=sorted(set(text) & glyphs))
                self.assertEqual(overlay[0x1a3:0x1a5], bytes.fromhex("96 be"))
                self.assertEqual(overlay[0x333:0x338], bytes.fromhex("10 17 d0 23 02"))
            with self.subTest("gameover boundary"):
                path = scripts / "gameover.asm"
                text = path.read_text("utf8").replace("    END_PAGE", "", 1)
                path.write_text(text + "\n    END_PAGE\n", "utf8")
                with self.assertRaisesRegex(ValueError, "gameover.asm"):
                    script(root, "gameover", glyphs, 3341)
