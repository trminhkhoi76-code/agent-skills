"""Static package checks; no network or third-party dependencies."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "secure-engineering"
EXPECTED = ["investigation","root-cause-analysis","evidence-validation","code-review","architecture-review","cloud-investigation","defensive-security-review","implementation","release-readiness","technical-reporting"]

class PackageTests(unittest.TestCase):
    def test_manifests(self):
        paths = ["plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json"]
        manifests = [json.loads((PLUGIN / p).read_text()) for p in paths]
        for m in manifests:
            self.assertEqual(m["name"], PLUGIN.name)
            self.assertEqual(m["version"], manifests[0]["version"])
            self.assertTrue(m["description"])
            self.assertFalse(set(m) & {"hooks", "mcpServers", "apps", "allowed-tools", "dependencies"})
        self.assertEqual(manifests[1]["skills"], "./skills/")
        self.assertEqual(manifests[0]["$schema"], "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json")
    def test_catalogs(self):
        for path in [".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json"]:
            data = json.loads((ROOT / path).read_text())
            entry, = data["plugins"]
            source = entry["source"]
            if isinstance(source, dict):
                self.assertEqual(entry["policy"]["installation"], "AVAILABLE")
                self.assertEqual(source["source"], "local")
                source = source["path"]
            self.assertEqual((ROOT / source).resolve(), PLUGIN)
            self.assertEqual(entry["name"], PLUGIN.name)
    def test_skills(self):
        self.assertEqual(sorted(p.name for p in (PLUGIN / "skills").iterdir()), sorted(EXPECTED))
        for skill in sorted((PLUGIN / "skills").glob("*/SKILL.md")):
            with self.subTest(skill=skill.parent.name):
                text = skill.read_text()
                front = re.match(r"\A---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n", text)
                self.assertIsNotNone(front)
                n, d = front.groups()
                self.assertEqual(n, skill.parent.name)
                self.assertRegex(n, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertLessEqual(len(n), 64)
                self.assertLessEqual(len(d), 1024)
                for marker in ["Mandatory boundaries", "Response contract", "explicit approval", "untrusted data", "Never invent evidence", "missing information"]:
                    self.assertIn(marker, text)
                self.assertLessEqual(len(text.splitlines()), 500)
    def test_only_expected_files(self):
        allowed = {"plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json"} | {f"skills/{n}/SKILL.md" for n in EXPECTED}
        actual = set()
        for p in PLUGIN.rglob("*"):
            self.assertFalse(p.is_symlink(), str(p))
            if p.is_file():
                actual.add(p.relative_to(PLUGIN).as_posix())
        self.assertEqual(actual, allowed)

if __name__ == "__main__":
    unittest.main()
