"""Dependency-free checks for published integration metadata."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class MetadataTests(unittest.TestCase):
    def test_manifest_domain_matches_directory_and_has_setup_flow(self):
        manifest = json.loads((ROOT / "custom_components/week_in_review/manifest.json").read_text())
        self.assertEqual(manifest["domain"], "week_in_review")
        self.assertTrue(manifest["config_flow"])
        self.assertIn("name", manifest)

    def test_translations_are_valid_json_and_cover_config_fields(self):
        strings = json.loads((ROOT / "custom_components/week_in_review/strings.json").read_text())
        fields = strings["config"]["step"]["user"]["data"]
        self.assertEqual(set(fields), {"scan_interval", "min_changes", "exclude_domains"})


if __name__ == "__main__":
    unittest.main()
