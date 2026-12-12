import importlib.util
import json
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("jrs_abrir", ROOT / "abrir.py")
abrir = importlib.util.module_from_spec(spec)
spec.loader.exec_module(abrir)


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return json.dumps(self.payload).encode("utf-8")


class LauncherVersionTests(unittest.TestCase):
    def test_ignores_v52_when_launching_v53(self):
        def fake_open(url, timeout=0):
            if url.endswith("/api/status"):
                return FakeResponse({"app": "JRS Prospector", "version": "5.2"})
            raise OSError
        with patch.object(abrir.urllib.request, "urlopen", side_effect=fake_open):
            self.assertIsNone(abrir.existing_jrs(8765, 8765))

    def test_reuses_only_v53(self):
        def fake_open(url, timeout=0):
            return FakeResponse({"app": "JRS Prospector", "version": "5.4"})
        with patch.object(abrir.urllib.request, "urlopen", side_effect=fake_open):
            self.assertEqual(abrir.existing_jrs(8765, 8765), "http://127.0.0.1:8765")


if __name__ == "__main__":
    unittest.main()
