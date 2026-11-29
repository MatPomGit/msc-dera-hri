from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class LayoutTests(unittest.TestCase):
    def test_isolated_site(self):
        self.assertFalse((ROOT / "pages").exists())
        self.assertTrue((ROOT / "site/index.md").is_file())
        settings = (ROOT / "mkdocs.yml").read_text()
        self.assertIn("docs_dir: site", settings)
        self.assertIn("site_dir: build/site", settings)

if __name__ == "__main__":
    unittest.main()
