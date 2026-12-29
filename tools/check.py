"""Build or check portable skills with Python 3.10+ and no dependencies."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile, ZipInfo
from render_prompts import render

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAMES = tuple(sorted(p.parent.name for p in SKILLS.glob("*/SKILL.md")))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8")


def check_skill(name, generated, write):
    folder = SKILLS / name
    target = folder / "references/shared.md"
    if write:
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(generated.encode())
    require(target.is_file() and read(target) == generated,
            f"{target} missing or stale. Run python tools/check.py --generate")
    source = read(folder / "SKILL.md")
    # Intentionally check our small metadata subset, not arbitrary YAML.
    match = re.match(r"^---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n", source)
    require(match and match[1] == name and len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(match[2]) <= 1024, f"Metadata in {name}")
    require(source.count("(references/shared.md)") == 1, f"Missing rules link in {name}")
    for link in re.findall(r"\]\(([^)]+)\)", source):
        path = (folder / link).resolve()
        require(path.is_relative_to(folder.resolve()) and path.is_file(), f"{name}: {link}")
    return {f"{name}/SKILL.md": source, f"{name}/references/shared.md": generated,
            f"{name}/LICENSE": read(ROOT / "LICENSE")}


def check_cases():
    def ids(file):
        lines = read(ROOT / "evals/preview" / file).splitlines()
        require(all(re.fullmatch(r"[A-Z]+ \| .+", line) for line in lines), file)
        return [line.split(" | ")[0] for line in lines]
    prompts = ids("prompts.txt")
    require(prompts and len(set(prompts)) == len(prompts) and prompts == ids("criteria.txt"),
            "Check case IDs and scoring criteria")
    return len(prompts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true", help="Refresh references and portable prompts")
    parser.add_argument("--pack", action="store_true", help="Create standalone ZIPs in dist/")
    args = parser.parse_args()
    require(NAMES, "No skills found")
    rules = read(SKILLS / "shared.md")
    require(rules.strip(), "No shared rules")
    generated = "<!-- Generated from skills/shared.md. Edit the source and regenerate. -->\n" + rules
    packages = {name: check_skill(name, generated, args.generate) for name in NAMES}
    prompts = render(rules, {n: files[n + "/SKILL.md"] for n, files in packages.items()},
                     read(ROOT / "AGENTS.md"))
    folder = ROOT / "prompts"
    if args.generate:
        folder.mkdir(exist_ok=True)
    for filename, text in prompts.items():
        path = folder / filename
        if args.generate:
            path.write_bytes(text.encode())
        require(path.is_file() and read(path) == text,
                f"{filename} missing or stale. Run python tools/check.py --generate")
    require({p.name for p in folder.glob("*.txt")} == set(prompts), "Unexpected prompt file")
    cases = check_cases()
    translation = "translations/pt-BR/README.md"
    metadata = json.loads(read((ROOT / translation).with_name(".co-op-translator.json")))
    source = ROOT / "README.md"
    require(hashlib.sha256(source.read_bytes()).hexdigest() == metadata["README.md"]["original_hash"],
            "Refresh the pt-BR README with Co-op Translator")
    def commands(path):
        return re.findall(r"^```.*?^```$", read(path), re.M | re.S)

    require(commands(source) == commands(ROOT / translation), "Translated README commands differ")
    for doc in ("README.md", translation, "AGENTS.md", "prompts/README.md",
                *(f"adapters/{host}/README.md" for host in
                  ("codex", "claude", "chatgpt", "gemini", "copilot", "local")),
                "docs/compatibility/platforms.md",
                "CONTRIBUTING.md", "evals/preview/README.md", "docs/evaluation/preview-results.md"):
        path = ROOT / doc
        for url in re.findall(r"\]\(([^)]+)\)", read(path)):
            if url.startswith("https://"):
                continue
            rel, _, anchor = url.partition("#")
            dest = path.parent / rel if rel else path
            require(dest.is_file(), f"{doc}: {rel}")
            if anchor:
                headings = re.findall(r"^#+ (.+)$", read(dest), re.M)
                require(anchor in [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                                   for h in headings], f"{doc}: {anchor}")
    if args.pack:
        out = ROOT / "dist"
        out.mkdir(exist_ok=True)
        archives = {**packages, "learning-guardrails-prompts": {**prompts, "LICENSE": read(ROOT / "LICENSE")}}
        for name, files in archives.items():
            with ZipFile(out / (name + ".zip"), "w") as archive:
                for rel, body in files.items():
                    archive.writestr(ZipInfo(rel), body.encode())
    print(f"OK: {len(packages)} skills, {len(prompts)} prompts, matching rules, links, {cases} cases")


if __name__ == "__main__":
    main()
