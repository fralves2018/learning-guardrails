import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from shutil import copyfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class Distribution(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name) / "preview"
        for pattern in ("*.md", "LICENSE", "tools/check.py", "skills/**/*.md",
                        "docs/**/*.md", "adapters/**/*.md", "evals/preview/*.*"):
            for src in ROOT.glob(pattern):
                target = self.repo / src.relative_to(ROOT)
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(src, target)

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
