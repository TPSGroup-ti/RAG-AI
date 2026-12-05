import py_compile
import unittest
from pathlib import Path


class SourceSyntaxTests(unittest.TestCase):
    def test_main_module_compiles(self):
        source = Path(__file__).resolve().parents[1] / "main.py"
        py_compile.compile(str(source), doraise=True)


if __name__ == "__main__":
    unittest.main()
