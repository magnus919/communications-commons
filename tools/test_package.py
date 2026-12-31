import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
from package import build, verify


class ArchiveTests(unittest.TestCase):
    def test_wrong_layout_and_modified_content(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "skill.zip"
            build(path)
            with ZipFile(path) as archive:
                files = {name: archive.read(name) for name in archive.namelist()}
            key = "communications-commons/SKILL.md"
            self.assertIn(key, files)
            for name in ("SKILL.md", "../SKILL.md", key):
                with self.subTest(name=name):
                    with ZipFile(path, "w") as bad:
                        for entry, data in files.items():
                            if entry != key:
                                bad.writestr(entry, data)
                        bad.writestr(name, b"broken")
                    with self.assertRaises(ValueError):
                        verify(path)
