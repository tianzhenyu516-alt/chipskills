import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import installer


class CatalogTest(unittest.TestCase):
    def setUp(self):
        self.catalog = installer.load_catalog()

    def test_every_skill_has_skill_md_with_frontmatter(self):
        for skill in self.catalog["skills"]:
            path = installer.ROOT / skill["path"] / "SKILL.md"
            self.assertTrue(path.exists(), skill["name"])
            text = path.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"), skill["name"])
            self.assertIn(f"name: {skill['name']}", text)

    def test_presets_reference_known_skills(self):
        known = {s["name"] for s in self.catalog["skills"]}
        for preset in self.catalog["presets"].values():
            self.assertLessEqual(set(preset["skills"]), known)


class InstallTest(unittest.TestCase):
    def test_install_backup_and_uninstall(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            (dest / "stm32").mkdir(parents=True)
            (dest / "stm32" / "SKILL.md").write_text("old", encoding="utf-8")

            installed = installer.install(["stm32", "keil"], dest)
            self.assertEqual(installed, ["stm32", "keil"])
            self.assertIn("name: stm32", (dest / "stm32" / "SKILL.md").read_text(encoding="utf-8"))
            backups = list((dest / installer.BACKUP_DIR_NAME).rglob("SKILL.md"))
            self.assertEqual(len(backups), 1)
            self.assertEqual(backups[0].read_text(encoding="utf-8"), "old")

            manifest = json.loads((dest / installer.MANIFEST_NAME).read_text(encoding="utf-8"))
            self.assertEqual(manifest["installed"], ["keil", "stm32"])

            removed = installer.uninstall(dest)
            self.assertEqual(sorted(removed), ["keil", "stm32"])
            self.assertFalse((dest / "stm32").exists())
            self.assertFalse((dest / installer.MANIFEST_NAME).exists())

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            installer.install(["stm32"], dest, dry_run=True)
            self.assertFalse(dest.exists())

    def test_unknown_skill_rejected(self):
        catalog = installer.load_catalog()
        with self.assertRaises(SystemExit):
            installer.resolve_skills(catalog, None, "no-such-skill")


if __name__ == "__main__":
    unittest.main()
