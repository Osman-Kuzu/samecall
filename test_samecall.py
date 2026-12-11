import subprocess
import tempfile
import unittest
from pathlib import Path


class SameTest(unittest.TestCase):
    def test_three_identical(self):
        here = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "calls.txt"
            p.write_text("read a.py\nread a.py\nread a.py\n", encoding="utf-8")
            proc = subprocess.run(
                ["python", str(here / "samecall.py"), str(p)],
                capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 1)

    def test_two_is_ok(self):
        here = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "calls.txt"
            p.write_text("read a.py\nread a.py\n", encoding="utf-8")
            proc = subprocess.run(
                ["python", str(here / "samecall.py"), str(p)],
                capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 0)


if __name__ == "__main__":
    unittest.main()
