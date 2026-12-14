import tempfile
import unittest
from pathlib import Path

import app


class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def opts(self, *args):
        return app.parser().parse_args([str(self.folder), *args])

    def test_empty(self):
        with self.assertRaises(ValueError):
            app.execute(self.opts())

    def test_preview_change(self):
        self.sample()
        view, signature = app.execute(self.opts())
        self.assertIn("Preview only", view[0])
        self.assertFalse(any(p.is_dir() for p in self.folder.iterdir()))
        p = next(self.folder.iterdir())
        p.write_bytes(p.read_bytes() + b"extra")
        with self.assertRaisesRegex(ValueError, "changed"):
            app.execute(self.opts(), True, signature)


    def sample(self):
        for name in ("雪.jpg", "a.jpg"):
            (self.folder / name).write_text(name, encoding="utf-8")

    def test_conflict(self):
        self.sample()
        existing = app.make_plan(self.folder, self.opts())[0][1]
        existing.parent.mkdir(exist_ok=True)
        existing.write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            app.execute(self.opts(), True)
        self.assertEqual(existing.read_bytes(), b"keep")
        self.assertTrue((self.folder / "雪.jpg").exists())

    def test_rollback(self):
        from unittest.mock import patch
        self.sample()
        real_link = app.os.link
        calls = []

        def fail_second(src, dst):
            calls.append(src)
            if len(calls) == 2:
                raise PermissionError("simulated lock")
            return real_link(src, dst)

        with patch.object(app.os, "link", fail_second), self.assertRaises(OSError):
            app.execute(self.opts(), True)
        for name in ("雪.jpg", "a.jpg"):
            self.assertEqual((self.folder / name).read_text(encoding="utf-8"), name)

    def test_sort(self):
        self.sample()
        (self.folder / "unknown.xyz").touch()
        app.execute(self.opts(), True)
        self.assertTrue((self.folder / "unknown.xyz").exists())
        self.assertTrue((self.folder / "Images/雪.jpg").exists())

    def test_month(self):
        self.sample()
        app.execute(self.opts("--group", "month"), True)
        self.assertTrue(list(self.folder.glob("????-??/a.jpg")))


if __name__ == "__main__":
    unittest.main()
