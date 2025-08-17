import json
import tempfile
import unittest
from pathlib import Path
import lint_dinesh


class TestDineshLinter(unittest.TestCase):
    def test_rejects_dependency_bloat(self):
        with tempfile.TemporaryDirectory() as td:
            pkg = Path(td) / "package.json"
            pkg.write_text(json.dumps({"dependencies": {f"pkg{i}": "1.0.0" for i in range(10)}}))
            self.assertEqual(lint_dinesh.check_package_json(pkg), 1)

    def test_allows_minimal_pkg(self):
        with tempfile.TemporaryDirectory() as td:
            pkg = Path(td) / "package.json"
            pkg.write_text(json.dumps({"dependencies": {"libsodium-wrappers": "0.7.13"}}))
            self.assertEqual(lint_dinesh.check_package_json(pkg), 0)


if __name__ == "__main__":
    unittest.main()
