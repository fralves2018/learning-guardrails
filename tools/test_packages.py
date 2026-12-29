import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from shutil import copyfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class Distribution(unittest.TestCase):
    def test_github_plugin_layout(self):
        def manifest(relative):
            return json.loads((ROOT / relative).read_text(encoding="utf8"))

        plugin = manifest("plugin.json")
        self.assertEqual(plugin["name"], "learning-guardrails")
        for path in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json",
                     "gemini-extension.json"):
            client = manifest(path)
            for field in ("name", "version"):
                self.assertEqual(client[field], plugin[field])
        for path in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
            catalog = manifest(path)
            self.assertEqual(catalog["name"], "learning-guardrails-marketplace")
            entry, = catalog["plugins"]
            self.assertEqual(entry["name"], plugin["name"])
            source = entry["source"]
            folder = source["path"] if isinstance(source, dict) else source
            self.assertEqual((ROOT / folder).resolve(), ROOT)
        self.assertEqual((ROOT / manifest(".codex-plugin/plugin.json")["skills"]).resolve(),
                         ROOT / "skills")

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name) / "preview"
        for pattern in ("*.md", "LICENSE", "tools/*.py", "skills/**/*.md", "prompts/*.*",
                        "translations/pt-BR/README.md", "translations/pt-BR/.co-op-translator.json",
                        "docs/**/*.md", "adapters/**/*.md", "evals/preview/*.*"):
            for src in ROOT.glob(pattern):
                target = self.repo / src.relative_to(ROOT)
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(src, target)

    def test_stale_translation(self):
        with (self.repo / "README.md").open("a", encoding="utf8") as source:
            source.write("\nNew section\n")
        self.assertIn("Refresh the pt-BR README", self.run_check(expected=False))

    def run_check(self, *args, expected=True):
        result = subprocess.run([sys.executable, "tools/check.py", *args],
                                cwd=self.repo, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, expected, result.stderr)
        return result.stderr

    def test_no_repeated_rule_paragraphs(self):
        seen = {}
        for path in [self.repo / "skills/shared.md", *self.repo.glob("skills/*/SKILL.md")]:
            for paragraph in path.read_text(encoding="utf8").split("\n\n"):
                for line in paragraph.splitlines():
                    text = " ".join(line.lower().split())
                    if len(text) < 70 or "(references/shared.md)" in text:
                        continue
                    self.assertNotIn(text, seen, f"Repeated in {path} and {seen.get(text)}")
                    seen[text] = path

    def test_stale_reference(self):
        source = self.repo / "skills/shared.md"
        with source.open("a", encoding="utf8") as out:
            out.write("\nSynthetic change\n")
        self.assertIn("stale", self.run_check(expected=False))
        self.run_check("--generate")
        self.run_check()

    def test_sibling_dependency(self):
        skill = self.repo / "skills/adaptive-tutor/SKILL.md"
        with skill.open("a", encoding="utf8") as out:
            out.write("\n[external](../shared.md)\n")
        self.assertIn("../shared.md", self.run_check(expected=False))

    def test_text_distribution(self):
        self.run_check("--pack")
        names = sorted(p.parent.name for p in self.repo.glob("skills/*/SKILL.md"))
        files = {p.stem: p.read_bytes() for p in (self.repo / "prompts").glob("*.txt")}
        self.assertEqual(set(files), {"universal", "system", "compact", *names})
        with ZipFile(self.repo / "dist/learning-guardrails-prompts.zip") as package:
            self.assertEqual(set(package.namelist()), {"LICENSE", *(n + ".txt" for n in files)})
            for key, data in files.items():
                text = data.decode("utf8").replace("\r\n", "\n")
                self.assertEqual(text, package.read(key + ".txt").decode("utf8"))
                for fragment in ("references/", "SKILL.md", "skills/", "](http", "](..", "---\nname:"):
                    self.assertNotIn(fragment, text)
                if key == "compact":
                    self.assertLessEqual(len(text), 1500)
                    self.assertLess(len(text), len(files["universal"]) / 3)
                    for trigger in ("For guided practice only", "For assessment only",
                                    "For progress reviews", "When dividing work"):
                        self.assertIn(trigger, text)
                    continue
                self.assertEqual(text.count("# Shared Learning Guardrails rules"), 1)
                for name in names:
                    title = "# " + name.replace("-", " ").title()
                    self.assertEqual(text.splitlines().count(title), int(key == name or key not in names))
                    if key in names and key != name:
                        self.assertNotIn(title[2:], text)
                for fallback in ("Without browsing", "Without persistent memory",
                                 "Without scheduling", "Without editing", "Without a reliable meter"):
                    self.assertIn(fallback, text)

    def test_stale_prompt(self):
        self.run_check("--generate")
        path = self.repo / "prompts/universal.txt"
        path.write_text("stale", encoding="utf8")
        self.assertIn("universal.txt", self.run_check(expected=False))
        self.run_check("--generate")
        self.run_check()

    def test_clean_regeneration(self):
        originals = {p.name: p.read_text(encoding="utf8") for p in (self.repo / "prompts").glob("*.txt")}
        for filename in originals:
            (self.repo / "prompts" / filename).unlink()
        self.run_check("--generate", "--pack")
        for name, text in originals.items():
            self.assertEqual((self.repo / "prompts" / name).read_text(encoding="utf8"), text)
        archive = self.repo / "dist/learning-guardrails-prompts.zip"
        before = archive.read_bytes()
        self.run_check("--pack")
        self.assertEqual(before, archive.read_bytes())

    def test_independent_installations(self):
        self.run_check("--pack")
        for name in ("adaptive-tutor", "cognitive-guardian", "knowledge-tracker", "delegation-controller"):
            archive = self.repo / "dist" / (name + ".zip")
            first = archive.read_bytes()
            self.run_check("--pack")
            self.assertEqual(first, archive.read_bytes())
            with ZipFile(archive) as package:
                self.assertEqual(set(package.namelist()), {
                    name + "/" + part for part in ("LICENSE", "SKILL.md", "references/shared.md")
                })
                for host in (".agents", ".claude"):
                    dest = self.repo.parent / name / host / "skills"
                    package.extractall(dest)
                    for part in ("SKILL.md", "references/shared.md"):
                        self.assertEqual((dest / name / part).read_text(encoding="utf8"),
                                         (ROOT / "skills" / name / part).read_text(encoding="utf8"))
