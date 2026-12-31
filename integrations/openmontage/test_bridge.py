import json
from pathlib import Path
import shutil
import tempfile
import unittest

import bridge


class BridgeTests(unittest.TestCase):
    def test_alignment_conversion(self):
        data = {"words": [{"word": "Nếm", "start": 0.1, "end": 0.3}, {"word": "mật,", "start": 0.3, "end": 0.55}]}
        self.assertEqual(bridge.convert_words(data), [
            {"text": "Nếm", "type": "word", "start": 0.1, "end": 0.3},
            {"text": "mật,", "type": "word", "start": 0.3, "end": 0.55},
        ])

    def test_invalid_alignment(self):
        for values in ([], [{"word": "x", "start": 1, "end": 0}], [{"word": "x", "start": float("nan"), "end": 1}], [{"word": "x", "start": 1, "end": 2}, {"word": "y", "start": 0, "end": 1}]):
            with self.subTest(values=values), self.assertRaises(ValueError):
                bridge.convert_words(values)

    def test_link_conflict_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            source, checkout = p / "source", p / "om"
            for name in bridge.PROFILE["skills"]:
                d = source / name
                d.mkdir(parents=True)
                (d / "SKILL.md").touch()
            conflict = checkout / ".agents/skills" / bridge.PROFILE["skills"][0]
            conflict.mkdir(parents=True)
            with self.assertRaises(ValueError):
                bridge.link_skills(checkout, source)
            self.assertFalse(conflict.is_symlink())
            conflict.rmdir()
            bridge.link_skills(checkout, source)
            bridge.link_skills(checkout, source)
            for name in bridge.PROFILE["skills"]:
                self.assertEqual((checkout / ".agents/skills" / name).resolve(), (source / name).resolve())

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
    def test_import_and_select(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            inp = p / "source.mp3"
            bridge.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "anullsrc", "-t", "1", str(inp)])
            inp.with_name(inp.name + ".alignment.json").write_text(json.dumps({"words": [{"word": "thơ", "start": 0.1, "end": 0.5}]}))
            ep = p / "episode"
            bridge.import_voice(ep, "binh", "a", inp, None)
            self.assertFalse((ep / "audio/binh.mp3").exists())
            bridge.select_voice(ep, "binh", "a", False)
            self.assertTrue((ep / "audio/binh.mp3").is_file())
            self.assertEqual(json.loads((ep / "audio/binh.json").read_text())[0]["text"], "thơ")
            with self.assertRaises(ValueError):
                bridge.select_voice(ep, "binh", "a", False)
            with self.assertRaises(ValueError):
                bridge.import_voice(ep, "binh", "a", inp, None)


if __name__ == "__main__":
    unittest.main()
