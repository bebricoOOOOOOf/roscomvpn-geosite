#!/usr/bin/env python3
import contextlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


spec = importlib.util.spec_from_file_location("ru_direct", Path(__file__).with_name("check-ru-direct.py"))
importer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(importer)


class RefreshTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.data = Path(directory.name)
        self.target = self.data / "category-ru"
        self.initial = "domain:manual.example\n\n# ru-direct " + "a" * 40 + "\nfull:old.example\n"
        self.initial += "\n# >>> AUTO: itdog\ndomain:itdog.example\n"
        self.target.write_text(self.initial)
        (self.data / "category-ads").write_text("domain:ads.example\n")

    def refresh(self, groups, *args):
        with (
            patch.object(importer, "DATA", self.data),
            patch.object(importer, "CONFLICT_CATEGORIES", ("category-ads",)),
            patch.object(importer.subprocess, "check_output", return_value="b" * 40 + "\tHEAD\n"),
            patch.object(importer, "load_source", return_value=groups) as load,
            patch("sys.argv", ["check-ru-direct.py", "--refresh", *args]),
            contextlib.redirect_stdout(io.StringIO()),
        ):
            importer.main()
            load.assert_called_once_with("b" * 40)

    def test_refresh_updates_snapshot_and_preserves_local_rules(self):
        groups = {"banks": ["new.example"], "payments": [], "government": []}
        self.refresh(groups)
        _, revision, hosts, suffix = importer.current_snapshot(self.target.read_text())
        self.assertEqual(revision, "b" * 40)
        self.assertEqual(hosts, {"new.example"})
        self.assertTrue(self.target.read_text().startswith("domain:manual.example\n"))
        self.assertIn("domain:itdog.example", suffix)
        updated = self.target.read_bytes()
        self.refresh(groups)
        self.assertEqual(self.target.read_bytes(), updated)

    def test_conflict_leaves_previous_snapshot(self):
        with self.assertRaisesRegex(ValueError, "category-ads"):
            self.refresh({"banks": ["track.ads.example"]})
        self.assertEqual(self.target.read_text(), self.initial)

    def test_large_change_leaves_previous_snapshot(self):
        with self.assertRaisesRegex(ValueError, "25"):
            self.refresh({"banks": [f"new{i}.example" for i in range(25)]})
        self.assertEqual(self.target.read_text(), self.initial)

    def test_large_change_accepted_with_explicit_flag(self):
        groups = {"banks": [f"new{i}.example" for i in range(25)], "payments": [], "government": []}
        self.refresh(groups, "--accept-large")
        _, revision, hosts, suffix = importer.current_snapshot(self.target.read_text())
        self.assertEqual(revision, "b" * 40)
        self.assertEqual(hosts, set(groups["banks"]))
        self.assertTrue(self.target.read_text().startswith("domain:manual.example\n"))
        self.assertIn("domain:itdog.example", suffix)


if __name__ == "__main__":
    unittest.main()
